from backend.database.connection import execute_insert
from tests.support import LiveApiTestCase, http_json


class InternationalApiTests(LiveApiTestCase):
    def test_seed_quote_and_vietnamese_currency(self):
        status, overview = http_json(self.base_url, "GET", "/api/international/overview")
        self.assertEqual(status, 200)
        hubs = {hub["hub_code"]: hub["id"] for hub in overview["hubs"]}
        self.assertGreaterEqual(len(hubs), 12)
        self.assertGreaterEqual(len(overview["shipments"]), 5)
        payload = dict(origin_hub_id=hubs["VNCLI"], destination_hub_id=hubs["NLRTM"],
                       cargo_weight_tons=10, incoterm="CIF", hs_code="8471.30")
        status, data = http_json(self.base_url, "POST", "/api/international/quote-compare", payload)
        self.assertEqual(status, 200)
        quotes = {item["transport_mode"]: item for item in data["quotes"]}
        self.assertEqual(set(quotes), {"SEA_FCL", "RAIL_CROSS_BORDER", "ROAD_CROSS_BORDER", "AIR_CARGO"})
        sea, air = quotes["SEA_FCL"], quotes["AIR_CARGO"]
        self.assertLess(sea["co2_emission_kg"], air["co2_emission_kg"])
        self.assertGreater(sea["estimated_transit_days"], air["estimated_transit_days"])
        self.assertAlmostEqual(sea["cbam_carbon_tax_usd"], sea["co2_emission_kg"] * .085, places=2)
        self.assertGreater(sea["insurance_usd"], 0)
        self.assertGreater(sea["total_cost_vnd"], sea["total_cost_usd"])

    def test_shipment_lifecycle_validation_and_tenant_isolation(self):
        base = "/api/international"
        _, overview = http_json(self.base_url, "GET", f"{base}/overview")
        source, target = overview["hubs"][:2]
        payload = dict(origin_hub_id=source["id"], destination_hub_id=target["id"],
                       cargo_weight_tons=5, transport_mode="ROAD_CROSS_BORDER", incoterm="FOB")
        for invalid in ({"origin_hub_id": target["id"]}, {"cargo_weight_tons": 0}, {"company_id": 2}):
            self.assertEqual(http_json(self.base_url, "POST", f"{base}/shipments", payload | invalid)[0], 422)
        company = execute_insert("INSERT INTO companies (name) VALUES ('Foreign freight company')")
        order = execute_insert("INSERT INTO orders (company_id, order_code) VALUES (?, 'OTHER-INTL')", (company,))
        self.assertEqual(http_json(self.base_url, "POST", f"{base}/shipments", payload | {"order_id": order})[0], 404)
        status, created = http_json(self.base_url, "POST", f"{base}/shipments", payload)
        self.assertEqual(status, 201)
        status_path = f"{base}/shipments/{created['id']}/customs"
        self.assertEqual(http_json(self.base_url, "PATCH", status_path, {"customs_status": "UNKNOWN"})[0], 422)
        self.assertEqual(http_json(self.base_url, "PATCH", status_path, {"customs_status": "IN_CUSTOMS"})[0], 200)
        foreign = execute_insert("""
            INSERT INTO international_shipments (company_id, shipment_code, transport_mode, cargo_weight_tons)
            VALUES (?, 'OTHER-INTL', 'SEA_FCL', 1)
        """, (company,))
        self.assertEqual(http_json(self.base_url, "PATCH", f"{base}/shipments/{foreign}/customs", {"customs_status": "IN_CUSTOMS"})[0], 404)
        current = http_json(self.base_url, "GET", f"{base}/overview")[1]["shipments"]
        self.assertNotIn(foreign, {shipment["id"] for shipment in current})
