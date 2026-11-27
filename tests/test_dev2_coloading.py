"""Live HTTP tests for the B2B marketplace and per-vehicle co-loading APIs."""

from concurrent.futures import ThreadPoolExecutor

from backend import config
from backend.database.connection import get_db
from backend.database.migrations_dev2 import DEMO_LISTING_PREFIX, DEMO_REQUEST_PREFIX
from backend.services.routing_service import calculate_distance
from backend.utils.helpers import create_access_token
from tests.support import LiveApiTestCase, http_json, http_request


MARKETPLACE = "/api/coloading/marketplace"
RECOMMEND = "/api/coloading/recommend-matches"
LISTINGS = "/api/coloading/listings"
REQUESTS = "/api/coloading/requests"
ACCEPT = "/api/coloading/accept-match"
OFFERS = "/api/vehicles/coloading/offers"

TRIP = {
    "plate_number": "59C-001.23",
    "vehicle_type": "Xe tải thử nghiệm",
    "fuel_type": "Diesel",
    "trip_mode": "BACKHAUL_EMPTY",
    "origin_name": "Kho Bắc",
    "origin_lat": 11.0,
    "origin_lng": 106.75,
    "dest_name": "Kho Nam",
    "dest_lat": 10.8,
    "dest_lng": 106.75,
    "max_load_kg": 1500.25,
    "available_load_kg": 1500.25,
    "departure_window": "13:00 - 17:00",
    "rate_per_ton_km": 11000,
    "discount_pct": 35,
}
CARGO = {
    "cargo_description": "Thực phẩm đóng gói",
    "weight_kg": 450.125,
    "pickup_name": "Điểm lấy Bình Dương",
    "pickup_lat": 10.98,
    "pickup_lng": 106.75,
    "dropoff_name": "Điểm giao Thủ Đức",
    "dropoff_lat": 10.83,
    "dropoff_lng": 106.75,
    "time_window": "13:30 - 16:30",
    "standalone_cost_vnd": 1_400_000,
    "offered_coload_fee_vnd": 920_000,
}


class TestDev2Coloading(LiveApiTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        with get_db() as conn:
            host = conn.execute("SELECT id, company_id FROM users WHERE role = 'Manager'").fetchone()
            auditor = conn.execute("SELECT id FROM users WHERE role = 'Auditor'").fetchone()
            cls.host_company_id = host["company_id"]
            cls.host_token = create_access_token({"sub": host["id"]})
            cls.auditor_token = create_access_token({"sub": auditor["id"]})
            cls.shipper_name = "Công ty Thực phẩm Xanh kiểm thử"
            cls.shipper_company_id = conn.execute(
                "INSERT INTO companies (name, tax_code) VALUES (?, ?)", (cls.shipper_name, "0312345001")
            ).lastrowid
            observer_company_id = conn.execute(
                "INSERT INTO companies (name, tax_code) VALUES (?, ?)", ("Doanh nghiệp quan sát", "0312345002")
            ).lastrowid
            for attribute, company_id, has_company in (
                ("shipper_token", cls.shipper_company_id, 1),
                ("observer_token", observer_company_id, 1),
                ("unassigned_token", None, 0),
            ):
                user_id = conn.execute(
                    """INSERT INTO users (company_id, name, email, password_hash, role, has_company, is_verified)
                    VALUES (?, ?, ?, 'unused', 'Manager', ?, 1)""",
                    (company_id, attribute, f"{attribute}@example.test", has_company),
                ).lastrowid
                setattr(cls, attribute, create_access_token({"sub": user_id}))

    def api(self, method, path, status=200, *, token=None, payload=None):
        actual, body = http_json(
            self.base_url, method, path, payload=payload, token=self.host_token if token is None else token
        )
        self.assertEqual(actual, status, body)
        return body

    def listing(self, *, token=None, **overrides):
        return self.api("POST", LISTINGS, 201, token=token, payload={**TRIP, **overrides})

    def request(self, *, token=None, **overrides):
        return self.api("POST", REQUESTS, 201, token=token or self.shipper_token, payload={**CARGO, **overrides})

    def recommendations(self, listing_id, **kwargs):
        return self.api("GET", f"{RECOMMEND}?listing_id={listing_id}", **kwargs)["recommendations"]

    def accept_match(self, listing_id, request_id, status=200, *, token=None):
        return self.api(
            "POST", ACCEPT, status, token=token, payload={"listing_id": listing_id, "request_id": request_id}
        )

    def test_frontend_route_and_standalone_module_are_served(self):
        status, _, html = http_request(self.base_url, "GET", "/coloading")
        self.assertEqual(status, 200)
        self.assertIn(b"/pages/ColoadingPage.jsx", html)
        status, _, jsx = http_request(self.base_url, "GET", "/pages/ColoadingPage.jsx")
        self.assertEqual(status, 200)
        self.assertTrue(jsx.startswith(b"const { useState, useEffect, useRef, useMemo } = React;"))
        self.assertTrue(jsx.strip().endswith(b"Object.assign(window, { ColoadingView });"))
        self.assertNotRegex(jsx.decode("utf-8"), r"(?m)^\s*(?:import|export)\b")

    def test_marketplace_and_recommendations_have_demo_data(self):
        market = self.api("GET", MARKETPLACE, token=self.auditor_token)
        demo_trips = [item for item in market["listings"] if item["listing_code"].startswith(DEMO_LISTING_PREFIX)]
        self.assertEqual(len(demo_trips), 4)
        self.assertEqual({item["company_id"] for item in demo_trips}, {self.host_company_id})
        self.assertEqual({item["trip_mode"] for item in demo_trips}, {"BACKHAUL_EMPTY", "PARTIAL_LOAD"})
        self.assertTrue(any(item["request_code"].startswith(DEMO_REQUEST_PREFIX) for item in market["requests"]))
        self.assertEqual(market["kpis"]["open_listings_count"], len(market["listings"]))
        self.assertEqual(market["kpis"]["waiting_requests_count"], len(market["requests"]))
        self.assertEqual(market["kpis"]["confirmed_matches_count"], len(market["matches"]))
        selected = next(item for item in demo_trips if item["listing_code"] == DEMO_LISTING_PREFIX + "01")
        matches = self.recommendations(selected["id"])
        self.assertTrue(any(item["request_code"] == DEMO_REQUEST_PREFIX + "02" for item in matches))

    def test_all_marketplace_endpoints_require_a_company_and_writes_require_a_role(self):
        read_operations = [
            ("GET", MARKETPLACE, None),
            ("GET", f"{RECOMMEND}?listing_id=1", None),
        ]
        write_operations = [
            ("POST", LISTINGS, TRIP),
            ("POST", REQUESTS, CARGO),
            ("POST", ACCEPT, {"listing_id": 1, "request_id": 1}),
        ]
        for method, path, payload in read_operations + write_operations:
            with self.subTest(path=path):
                self.api(method, path, 401, token="", payload=payload)
                self.api(method, path, 403, token=self.unassigned_token, payload=payload)
        for method, path, payload in write_operations:
            with self.subTest(path=path):
                self.api(method, path, 403, token=self.auditor_token, payload=payload)

    def test_create_listings_and_validate_capacity_and_vehicle_ownership(self):
        fleet_vehicle = self.api("GET", "/api/vehicles")["vehicles"][0]
        vehicle_id = fleet_vehicle["id"]
        listing = self.listing(
            vehicle_id=vehicle_id, trip_mode="PARTIAL_LOAD", max_load_kg=1000, available_load_kg=600.125,
            departure_window=" 23:00-02:00 ",
        )
        self.assertEqual(listing["company_id"], self.host_company_id)
        self.assertEqual(listing["plate_number"], fleet_vehicle["plate_number"])
        self.assertEqual(listing["vehicle_type"], fleet_vehicle["vehicle_type"])
        self.assertEqual(listing["fuel_type"], fleet_vehicle["fuel_type"])
        self.assertEqual(listing["available_load_kg"], 600.125)
        self.assertEqual(listing["departure_window"], "23:00 - 02:00")
        self.assertEqual(listing["trip_mode"], "PARTIAL_LOAD")
        self.assertEqual(listing["status"], "OPEN")
        market = self.api("GET", MARKETPLACE, token=self.shipper_token)
        self.assertIn(listing, market["listings"])
        self.api("POST", LISTINGS, 404, token=self.shipper_token, payload={**TRIP, "vehicle_id": vehicle_id})
        for override in (
            {"max_load_kg": 100}, {"discount_pct": 101}, {"origin_lat": 91}, {"trip_mode": "DISABLED"},
            {"departure_window": "15:00 - 15:00"}, {"company_id": self.shipper_company_id},
            {"vehicle_id": vehicle_id, "max_load_kg": fleet_vehicle["max_load_kg"] + 100},
        ):
            with self.subTest(override=override):
                self.api("POST", LISTINGS, 422, payload={**TRIP, **override})

    def test_create_requests_and_show_them_to_other_companies(self):
        request = self.request(time_window=" 07:00-11:00 ", offered_coload_fee_vnd=0)
        self.assertEqual(request["shipper_company_id"], self.shipper_company_id)
        self.assertEqual(request["shipper_company_name"], self.shipper_name)
        self.assertEqual(request["pickup_name"], CARGO["pickup_name"])
        self.assertEqual(request["dropoff_name"], CARGO["dropoff_name"])
        self.assertEqual(request["time_window"], "07:00 - 11:00")
        self.assertEqual(request["offered_coload_fee_vnd"], 0)
        self.assertEqual(request["status"], "WAITING_MATCH")
        self.assertIn(request, self.api("GET", MARKETPLACE)["requests"])
        self.assertNotIn(request["id"], {
            item["id"] for item in self.api("GET", MARKETPLACE, token=self.shipper_token)["requests"]
        })
        for override in (
            {"weight_kg": 0}, {"weight_kg": 1.0001}, {"dropoff_lng": 181}, {"time_window": "07:00 - 25:00"},
            {"offered_coload_fee_vnd": -1}, {"dropoff_lat": CARGO["pickup_lat"], "dropoff_lng": CARGO["pickup_lng"]},
            {"shipper_company_id": self.host_company_id},
        ):
            with self.subTest(override=override):
                self.api("POST", REQUESTS, 422, token=self.shipper_token, payload={**CARGO, **override})

    def test_recommendations_rank_corridors_exclude_own_and_overweight_requests(self):
        listing = self.listing(max_load_kg=500, available_load_kg=500, departure_window="23:00 - 02:00")
        best = self.request(weight_kg=500, time_window="00:30 - 01:00")
        detour = self.request(weight_kg=500, pickup_lng=106.82, time_window="00:30 - 01:00")
        late = self.request(weight_kg=500, time_window="02:00 - 04:00")
        heavy = self.request(weight_kg=500.001, time_window="00:30 - 01:00")
        same_company = self.request(token=self.host_token, weight_kg=500, time_window="00:30 - 01:00")

        results = self.recommendations(listing["id"])
        self.assertEqual(results, sorted(results, key=lambda item: (
            -item["match_score_pct"], item["detour_distance_km"], item["request_id"]
        )))
        by_request_id = {item["request_id"]: item for item in results}
        self.assertNotIn(heavy["id"], by_request_id)
        self.assertNotIn(same_company["id"], by_request_id)
        top = by_request_id[best["id"]]
        self.assertEqual(top["match_score_pct"], 100)
        self.assertEqual(top["detour_distance_km"], 0)
        self.assertTrue(top["time_window_overlaps"])
        self.assertEqual(top["host_extra_revenue_vnd"], 920_000)
        self.assertEqual(top["shipper_saved_vnd"], 480_000)
        self.assertGreater(top["co2_saved_kg"], 0)
        self.assertGreater(by_request_id[detour["id"]]["detour_distance_km"], 0)
        self.assertLess(by_request_id[detour["id"]]["match_score_pct"], top["match_score_pct"])
        self.assertFalse(by_request_id[late["id"]]["time_window_overlaps"])
        self.assertEqual(by_request_id[late["id"]]["match_score_pct"], 85)
        self.api("GET", f"{RECOMMEND}?listing_id=2147483647", 404)
        self.api("GET", f"{RECOMMEND}?listing_id=0", 422)
        self.api("GET", RECOMMEND, 422)

    def test_accept_updates_capacity_kpis_and_visibility_without_double_booking(self):
        listing = self.listing()
        competing_listing = self.listing()
        request = self.request()
        remaining = 1050.125
        final_request = self.request(weight_kg=remaining)
        before = self.api("GET", MARKETPLACE)["kpis"]
        self.accept_match(listing["id"], request["id"], 404, token=self.shipper_token)
        self.accept_match(listing["id"], 2147483647, 404)
        self.api("POST", ACCEPT, 422, payload={"listing_id": listing["id"], "request_id": 0})

        result = self.accept_match(listing["id"], request["id"])
        self.assertEqual(result["listing"]["available_load_kg"], remaining)
        self.assertEqual(result["listing"]["status"], "PARTIALLY_BOOKED")
        self.assertEqual(result["request"]["status"], "MATCHED")
        self.assertEqual(result["request"]["matched_listing_id"], listing["id"])
        self.assertEqual(result["match"]["status"], "CONFIRMED")
        self.assertEqual(result["match"]["listing_id"], listing["id"])
        self.assertEqual(result["match"]["request_id"], request["id"])
        self.assertEqual(result["match"]["host_extra_revenue_vnd"], 920_000)
        self.assertEqual(result["match"]["shipper_saved_vnd"], 480_000)
        distance = calculate_distance(CARGO["pickup_lat"], CARGO["pickup_lng"], CARGO["dropoff_lat"], CARGO["dropoff_lng"])
        expected_co2 = distance / 100 * config.FUEL_CONSUMPTION_PER_100KM * config.CO2_FACTOR_PER_LITER
        self.assertEqual(result["match"]["co2_saved_kg"], round(expected_co2, 2))
        self.assertEqual(self.accept_match(listing["id"], request["id"]), result)
        self.accept_match(competing_listing["id"], request["id"], 409)

        after = self.api("GET", MARKETPLACE)
        self.assertIn(result["listing"], after["listings"])
        self.assertNotIn(request["id"], {item["id"] for item in after["requests"]})
        self.assertNotIn(request["id"], {item["request_id"] for item in self.recommendations(listing["id"])})
        self.assertEqual(after["kpis"]["confirmed_matches_count"], before["confirmed_matches_count"] + 1)
        self.assertEqual(after["kpis"]["waiting_requests_count"], before["waiting_requests_count"] - 1)
        for name in ("host_extra_revenue_vnd", "shipper_saved_vnd", "co2_saved_kg"):
            self.assertAlmostEqual(after["kpis"][name], before[name] + result["match"][name], places=2)
        for token, visible in ((self.host_token, True), (self.shipper_token, True), (self.observer_token, False)):
            with self.subTest(visible=visible):
                self.assertEqual(result["match"] in self.api("GET", MARKETPLACE, token=token)["matches"], visible)

        full = self.accept_match(listing["id"], final_request["id"])
        self.assertEqual(full["listing"]["available_load_kg"], 0)
        self.assertEqual(full["listing"]["status"], "FULL")
        self.assertEqual(self.recommendations(listing["id"]), [])
        final_market = self.api("GET", MARKETPLACE)
        self.assertEqual(final_market["kpis"]["open_listings_count"], before["open_listings_count"] - 1)
        self.assertNotIn(listing["id"], {item["id"] for item in final_market["listings"]})
        self.accept_match(listing["id"], self.request()["id"], 409)

    def test_accept_rejects_own_or_overweight_cargo_and_handles_concurrent_requests(self):
        listing = self.listing(max_load_kg=500, available_load_kg=500)
        same_company = self.request(token=self.host_token)
        heavy = self.request(weight_kg=501)
        for request in (same_company, heavy):
            self.accept_match(listing["id"], request["id"], 409)

        def attempt(request_id):
            return http_json(
                self.base_url, "POST", ACCEPT, {"listing_id": listing["id"], "request_id": request_id},
                token=self.host_token,
            )

        requests = [self.request(weight_kg=300) for _ in range(2)]
        with ThreadPoolExecutor(max_workers=2) as pool:
            results = list(pool.map(attempt, (request["id"] for request in requests)))
        self.assertEqual(sorted(status for status, _ in results), [200, 409])
        accepted = next(body for status, body in results if status == 200)
        self.assertEqual(accepted["listing"]["available_load_kg"], 200)
        market = self.api("GET", MARKETPLACE)
        self.assertIn(accepted["listing"], market["listings"])
        self.assertEqual(sum(match["listing_id"] == listing["id"] for match in market["matches"]), 1)

    def test_vehicle_coloading_opt_in_and_offers_are_scoped_by_company(self):
        vehicle = self.api("GET", "/api/vehicles")["vehicles"][0]
        vehicle_id = vehicle["id"]
        path = f"/api/vehicles/{vehicle_id}/coloading"
        form = {
            "coloading_mode": "BACKHAUL_EMPTY",
            "current_load_kg": 0,
            "origin_location": "Kho Bắc",
            "dest_location": "Kho Nam",
            "coload_rate_per_ton_km": 12345,
        }
        self.api("GET", OFFERS, 401, token="")
        self.api("GET", OFFERS, 403, token=self.unassigned_token)
        self.api("PATCH", path, 401, token="", payload=form)
        self.api("PATCH", path, 403, token=self.auditor_token, payload=form)
        self.api("PATCH", path, 403, token=self.unassigned_token, payload=form)
        self.api("PATCH", path, 404, token=self.shipper_token, payload=form)
        for override in (
            {"current_load_kg": 1}, {"coloading_mode": "PARTIAL_LOAD"}, {"coload_rate_per_ton_km": 0},
            {"origin_location": " "}, {"current_load_kg": vehicle["max_load_kg"] + 1},
        ):
            with self.subTest(override=override):
                self.api("PATCH", path, 422, payload={**form, **override})

        opened = self.api("PATCH", path, payload=form)["vehicle"]
        self.assertEqual(opened["available_capacity_kg"], vehicle["max_load_kg"])
        self.assertEqual(opened["coloading_mode"], "BACKHAUL_EMPTY")
        partner_offers = self.api("GET", OFFERS, token=self.shipper_token)["offers"]
        offer = next(item for item in partner_offers if item["vehicle_id"] == vehicle_id)
        self.assertEqual(offer["company_id"], self.host_company_id)
        self.assertEqual(offer["origin_location"], form["origin_location"])
        self.assertEqual(offer["dest_location"], form["dest_location"])
        self.assertEqual(offer["coload_rate_per_ton_km"], form["coload_rate_per_ton_km"])
        self.assertNotIn("plate_number", offer)
        self.assertNotIn(vehicle_id, {item["vehicle_id"] for item in self.api("GET", OFFERS)["offers"]})

        partial = self.api("PATCH", path, payload={"coloading_mode": "PARTIAL_LOAD", "current_load_kg": 100})["vehicle"]
        self.assertEqual(partial["coloading_mode"], "PARTIAL_LOAD")
        self.assertEqual(partial["available_capacity_kg"], vehicle["max_load_kg"] - 100)
        self.assertEqual(partial["coload_rate_per_ton_km"], form["coload_rate_per_ton_km"])
        self.api("PATCH", path, payload={"coloading_mode": "DISABLED"})
        self.assertNotIn(vehicle_id, {
            item["vehicle_id"] for item in self.api("GET", OFFERS, token=self.shipper_token)["offers"]
        })
