from backend.database.connection import execute_insert
from tests.support import LiveApiTestCase, http_json


class RecommendationsApiTests(LiveApiTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.customer = execute_insert(
            "INSERT INTO customers (company_id, name, district, province) VALUES (1, 'Repeat', 'Fixture', 'Fixture')"
        )
        cls.new_customer = execute_insert(
            "INSERT INTO customers (company_id, name, district, province) VALUES (1, 'New', 'Fixture', 'Fixture')"
        )
        company = execute_insert("INSERT INTO companies (name) VALUES ('Other Company')")
        cls.other_customer = execute_insert(
            "INSERT INTO customers (company_id, name) VALUES (?, 'Other Customer')", (company,)
        )
        cls.product = execute_insert("INSERT INTO products (company_id, sku, name) VALUES (1, 'FIX-A', 'Item A')")
        cls.companion = execute_insert("INSERT INTO products (company_id, sku, name) VALUES (1, 'FIX-B', 'Item B')")
        for product in (cls.product, cls.companion):
            execute_insert("INSERT INTO inventory (warehouse_id, product_id, quantity) VALUES (1, ?, 1000)", (product,))
        for date, quantity, status in (("2025-01-01", 10, "COMPLETED"), ("2025-01-11", 20, "PENDING"), ("2025-01-12", 999, "CANCELLED")):
            order = execute_insert(
                "INSERT INTO orders (company_id, order_code, customer_id, status, created_at) VALUES (1, ?, ?, ?, ?)",
                (f"FIX-{date}", cls.customer, status, date),
            )
            for product in (cls.product, cls.companion):
                execute_insert("INSERT INTO order_items (order_id, product_id, quantity) VALUES (?, ?, ?)", (order, product, quantity))

    def test_customer_affinity_and_cold_start(self):
        status, data = http_json(self.base_url, "GET", f"/api/recommendations/customer/{self.customer}")
        self.assertEqual(status, 200)
        match = next(item for item in data["recommendations"] if item["product_id"] == self.product)
        self.assertEqual((match["order_count"], match["suggested_quantity"], match["avg_cycle_days"]), (2, 15, 10))
        self.assertEqual(match["recommended_warehouse_id"], 1)
        self.assertIn("Sắp đến kỳ đặt lại", match["reason_vi"])

        status, data = http_json(self.base_url, "GET", f"/api/recommendations/customer/{self.new_customer}")
        self.assertEqual(status, 200)
        self.assertIn(self.product, {item["product_id"] for item in data["recommendations"]})
        self.assertTrue(all(item["algorithm_type"] == "REGIONAL_TREND" for item in data["recommendations"]))

    def test_cross_sell_reports_confidence_and_lift(self):
        status, data = http_json(self.base_url, "GET", f"/api/recommendations/cross-sell?product_id={self.product}&customer_id={self.customer}")
        self.assertEqual(status, 200)
        result = data["recommendations"][0]
        self.assertEqual((result["product_id"], result["confidence_pct"]), (self.companion, 100))
        self.assertGreaterEqual(result["lift_score"], 1)

    def test_feedback_validation_and_tenant_isolation(self):
        endpoint = "/api/recommendations/feedback"
        payload = dict(customer_id=self.customer, product_id=self.product, suggested_quantity=15,
                       algorithm_type="CUSTOMER_AFFINITY", confidence_score=100)
        for path in (f"/customer/{self.other_customer}", f"/cross-sell?product_id={self.product}&customer_id={self.other_customer}"):
            self.assertEqual(http_json(self.base_url, "GET", f"/api/recommendations{path}")[0], 404)
        self.assertEqual(http_json(self.base_url, "POST", endpoint, payload | {"customer_id": self.other_customer})[0], 404)
        self.assertEqual(http_json(self.base_url, "POST", endpoint, payload | {"suggested_quantity": 0})[0], 422)
        self.assertEqual(http_json(self.base_url, "POST", endpoint, payload)[0], 201)

    def test_order_rejects_cross_company_recommendation_inputs(self):
        payload = dict(order_code="FOREIGN-CUSTOMER", customer_id=self.other_customer,
                       warehouse_id=1, product_id=1, quantity=10)
        status, _ = http_json(self.base_url, "POST", "/api/orders", payload)
        self.assertEqual(status, 400)

    def test_ids_outside_database_range_are_rejected(self):
        huge_id = 2**63
        self.assertEqual(http_json(self.base_url, "GET", f"/api/recommendations/customer/{huge_id}")[0], 422)
        self.assertEqual(http_json(
            self.base_url, "GET",
            f"/api/recommendations/cross-sell?product_id={huge_id}&customer_id={self.customer}",
        )[0], 422)
