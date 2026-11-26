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
