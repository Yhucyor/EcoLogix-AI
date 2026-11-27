"""Dev 1 route and backend workflow smoke tests."""
from tests.support import LiveApiTestCase, http_json, http_request


class Dev1WorkflowTests(LiveApiTestCase):
    def test_international_page_is_served_at_its_plugin_path(self):
        status, _, _ = http_request(self.base_url, "GET", "/international")
        self.assertEqual(status, 200)
        status, _, source = http_request(self.base_url, "GET", "/pages/InternationalPage.jsx")
        self.assertEqual(status, 200)
        self.assertIn(b"Object.assign(window, { InternationalView })", source)

    def test_both_dev1_api_plugins_load_together(self):
        status, data = http_json(self.base_url, "GET", "/api/recommendations/customer/1")
        self.assertEqual(status, 200)
        self.assertTrue(data["recommendations"])
        status, data = http_json(self.base_url, "GET", "/api/international/overview")
        self.assertEqual(status, 200)
        self.assertGreaterEqual(len(data["shipments"]), 5)
        self.assertTrue(data["is_reference_estimate"])

    def test_apply_recommendation_then_create_and_clear_shipment(self):
        status, recommend = http_json(self.base_url, "GET", "/api/recommendations/customer/1")
        self.assertEqual(status, 200)
        item = recommend["recommendations"][0]
        feedback = {key: item[key] for key in ("product_id", "suggested_quantity", "algorithm_type", "confidence_score")}
        status, _ = http_json(self.base_url, "POST", "/api/recommendations/feedback", {"customer_id": 1, **feedback})
        self.assertEqual(status, 201)

        _, overview = http_json(self.base_url, "GET", "/api/international/overview")
        hubs = {hub["hub_code"]: hub["id"] for hub in overview["hubs"]}
        cargo = {"origin_hub_id": hubs["VNCLI"], "destination_hub_id": hubs["NLRTM"], "cargo_weight_tons": 10}
        status, comparison = http_json(self.base_url, "POST", "/api/international/quote-compare", cargo)
        self.assertEqual(status, 200)
        selected = comparison["quotes"][0]
        status, shipment = http_json(
            self.base_url, "POST", "/api/international/shipments", {**cargo, "transport_mode": selected["transport_mode"]},
        )
        self.assertEqual(status, 201)
        self.assertEqual(shipment["total_cost_usd"], selected["total_cost_usd"])
        for next_status in ("IN_CUSTOMS", "CLEARED"):
            status, updated = http_json(
                self.base_url, "PATCH", f"/api/international/shipments/{shipment['id']}/customs",
                {"customs_status": next_status},
            )
            self.assertEqual(status, 200)
            self.assertEqual(updated["customs_status"], next_status)
