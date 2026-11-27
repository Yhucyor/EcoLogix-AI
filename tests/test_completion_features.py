"""
Test Suite for Newly Completed Features (Phần Hoàn Thiện Dự Án)
Kiểm tra Live-Code API, Edit Modals, RBAC Enforcement và các tính năng mới bổ sung.
"""
import unittest
from tests.support import LiveApiTestCase, http_json


class TestCompletionFeatures(LiveApiTestCase):
    """Test các tính năng vừa hoàn thiện: Live-Code API, Edit APIs, RBAC."""

    def test_live_code_api_with_admin_token(self):
        """
        LIVE-CODE API Test (Priority P0):
        - Admin có thể cập nhật config trực tiếp
        - Reload config.py thành công
        - Log activity vào database
        """
        # 1. Login as Admin
        login_status, login_body = http_json(
            self.base_url,
            "POST",
            "/api/auth/login",
            {"email": "admin@ecologix.vn", "password": "password123"},
        )
        self.assertEqual(login_status, 200)
        admin_token = login_body["access_token"]
        self.assertEqual(login_body["user"]["role"], "Admin")

        # 2. Update Live-Code config
        live_code_status, live_code_body = http_json(
            self.base_url,
            "PUT",
            "/api/settings/live-code",
            {
                "fuel_price": 28000,
                "carbon_tax": 800,
                "max_load_kg": 2000,
                "restricted_start": "15:00",
                "restricted_end": "19:00",
            },
            token=admin_token,
        )
        self.assertEqual(live_code_status, 200)
        self.assertTrue(live_code_body["ok"])
        self.assertIn("cập nhật Live-Code thành công", live_code_body["message"])
        
        # 3. Verify config was updated
        new_config = live_code_body["new_config"]
        self.assertEqual(new_config["fuel_price"], 28000)
        self.assertEqual(new_config["carbon_tax"], 800)
        self.assertEqual(new_config["max_load_kg"], 2000)
        self.assertEqual(new_config["restricted_time_window"], ["15:00", "19:00"])

    def test_live_code_rbac_dispatcher_forbidden(self):
        """
        RBAC ENFORCEMENT Test:
        - Dispatcher không được phép cập nhật Live-Code
        - Trả về 403 Forbidden
        """
        # 1. Login as Dispatcher
        login_status, login_body = http_json(
            self.base_url,
            "POST",
            "/api/auth/login",
            {"email": "thuy.nguyen@abc.com", "password": "password123"},
        )
        self.assertEqual(login_status, 200)
        disp_token = login_body["access_token"]
        self.assertEqual(login_body["user"]["role"], "Dispatcher")

        # 2. Try to update Live-Code (should fail)
        forbidden_status, forbidden_body = http_json(
            self.base_url,
            "PUT",
            "/api/settings/live-code",
            {
                "fuel_price": 25000,
                "carbon_tax": 500,
                "max_load_kg": 1500,
                "restricted_start": "16:00",
                "restricted_end": "18:00",
            },
            token=disp_token,
        )
        self.assertEqual(forbidden_status, 403)
        self.assertIn("không có quyền", forbidden_body["detail"])

    def test_live_code_validation_fuel_price_range(self):
        """
        VALIDATION Test:
        - Giá xăng phải trong khoảng 10,000 - 50,000 VNĐ/lít
        - Nếu vượt quá sẽ trả về 400 Bad Request
        """
        # Login as Admin first
        _, login_body = http_json(
            self.base_url,
            "POST",
            "/api/auth/login",
            {"email": "admin@ecologix.vn", "password": "password123"},
        )
        admin_token = login_body["access_token"]

        # Try invalid fuel price (too low)
        low_status, low_body = http_json(
            self.base_url,
            "PUT",
            "/api/settings/live-code",
            {
                "fuel_price": 5000,  # Too low
                "carbon_tax": 500,
                "max_load_kg": 1500,
                "restricted_start": "16:00",
                "restricted_end": "18:00",
            },
            token=admin_token,
        )
        self.assertEqual(low_status, 400)
        self.assertIn("10,000 - 50,000", low_body["detail"])

        # Try invalid fuel price (too high)
        high_status, high_body = http_json(
            self.base_url,
            "PUT",
            "/api/settings/live-code",
            {
                "fuel_price": 60000,  # Too high
                "carbon_tax": 500,
                "max_load_kg": 1500,
                "restricted_start": "16:00",
                "restricted_end": "18:00",
            },
            token=admin_token,
        )
        self.assertEqual(high_status, 400)
        self.assertIn("10,000 - 50,000", high_body["detail"])

    def test_edit_product_sku_api(self):
        """
        EDIT SKU API Test:
        - PUT /api/inventory/products/{id} hoạt động đúng
        - Cập nhật được name, unit_price, category, weight_kg
        """
        # Login
        _, login_body = http_json(
            self.base_url,
            "POST",
            "/api/auth/login",
            {"email": "admin@ecologix.vn", "password": "password123"},
        )
        token = login_body["access_token"]

        # Get first product
        inv_status, inv_body = http_json(self.base_url, "GET", "/api/inventory", token=token)
        self.assertEqual(inv_status, 200)
        products = inv_body.get("products", [])
        if not products:
            self.skipTest("No products to edit")
        
        product_id = products[0]["id"]
        original_name = products[0]["name"]

        # Update product
        updated_name = f"{original_name} (Updated Test)"
        edit_status, edit_body = http_json(
            self.base_url,
            "PUT",
            f"/api/inventory/products/{product_id}",
            {
                "name": updated_name,
                "category": "Test Category",
                "unit": "Thùng",
                "unit_price": 250000,
                "weight_kg": 15.5,
                "min_stock": 50,
                "max_stock": 400,
            },
            token=token,
        )
        self.assertEqual(edit_status, 200)
        self.assertTrue(edit_body.get("ok") or "message" in edit_body)

        # Verify update
        verify_status, verify_body = http_json(self.base_url, "GET", "/api/inventory", token=token)
        updated_product = next((p for p in verify_body["products"] if p["id"] == product_id), None)
        self.assertIsNotNone(updated_product)
        self.assertEqual(updated_product["name"], updated_name)
        self.assertEqual(updated_product["unit_price"], 250000)

    def test_edit_vehicle_api(self):
        """
        EDIT VEHICLE API Test:
        - PUT /api/vehicles/{id} hoạt động đúng
        - Cập nhật được vehicle_name, max_load_kg, fuel_type, etc.
        """
        # Login
        _, login_body = http_json(
            self.base_url,
            "POST",
            "/api/auth/login",
            {"email": "admin@ecologix.vn", "password": "password123"},
        )
        token = login_body["access_token"]

        # Get first vehicle
        veh_status, veh_body = http_json(self.base_url, "GET", "/api/vehicles", token=token)
        self.assertEqual(veh_status, 200)
        vehicles = veh_body.get("vehicles", [])
        if not vehicles:
            self.skipTest("No vehicles to edit")
        
        vehicle_id = vehicles[0]["id"]
        original_name = vehicles[0]["vehicle_name"]

        # Update vehicle
        updated_name = f"{original_name} (Test Updated)"
        edit_status, edit_body = http_json(
            self.base_url,
            "PUT",
            f"/api/vehicles/{vehicle_id}",
            {
                "plate_number": vehicles[0].get("plate_number", "51D-TEST"),
                "vehicle_name": updated_name,
                "vehicle_type": "Tải trung Test",
                "max_load_kg": 3000,
                "fuel_type": "Diesel",
                "fuel_consumption_per_100km": 14.5,
                "operational_cost_per_km": 4500,
                "status": "Available",
            },
            token=token,
        )
        self.assertEqual(edit_status, 200)
        self.assertTrue(edit_body.get("ok") or "message" in edit_body)

        # Verify update
        verify_status, verify_body = http_json(self.base_url, "GET", "/api/vehicles", token=token)
        updated_vehicle = next((v for v in verify_body["vehicles"] if v["id"] == vehicle_id), None)
        self.assertIsNotNone(updated_vehicle)
        self.assertEqual(updated_vehicle["vehicle_name"], updated_name)
        self.assertEqual(updated_vehicle["max_load_kg"], 3000)

    def test_edit_customer_api(self):
        """
        EDIT CUSTOMER API Test:
        - PUT /api/partners/customers/{id} hoạt động đúng
        - Cập nhật được name, phone, email, customer_tier
        """
        # Login
        _, login_body = http_json(
            self.base_url,
            "POST",
            "/api/auth/login",
            {"email": "admin@ecologix.vn", "password": "password123"},
        )
        token = login_body["access_token"]

        # Get first customer
        partners_status, partners_body = http_json(self.base_url, "GET", "/api/partners", token=token)
        self.assertEqual(partners_status, 200)
        customers = partners_body.get("customers", [])
        if not customers:
            self.skipTest("No customers to edit")
        
        customer_id = customers[0]["id"]
        original_name = customers[0]["name"]

        # Update customer
        updated_name = f"{original_name} (Test VIP)"
        edit_status, edit_body = http_json(
            self.base_url,
            "PUT",
            f"/api/partners/customers/{customer_id}",
            {
                "name": updated_name,
                "phone": "0909123456",
                "email": "test@example.com",
                "address": "Test Address 123",
                "district": "Quận 1",
                "province": "TP.HCM",
                "customer_tier": "VIP",
            },
            token=token,
        )
        self.assertEqual(edit_status, 200)
        self.assertTrue(edit_body.get("ok") or "message" in edit_body)

        # Verify update
        verify_status, verify_body = http_json(self.base_url, "GET", "/api/partners", token=token)
        updated_customer = next((c for c in verify_body["customers"] if c["id"] == customer_id), None)
        self.assertIsNotNone(updated_customer)
        self.assertEqual(updated_customer["name"], updated_name)
        self.assertEqual(updated_customer["customer_tier"], "VIP")

    def test_api_key_masking_in_settings(self):
        """
        API KEY SECURITY Test:
        - /api/settings trả về api_key_masked thay vì plaintext
        - Chỉ hiển thị 4 ký tự đầu và cuối
        """
        # Login
        _, login_body = http_json(
            self.base_url,
            "POST",
            "/api/auth/login",
            {"email": "admin@ecologix.vn", "password": "password123"},
        )
        token = login_body["access_token"]

        # Get settings
        settings_status, settings_body = http_json(self.base_url, "GET", "/api/settings", token=token)
        self.assertEqual(settings_status, 200)
        
        ai_config = settings_body.get("ai_config", {})
        self.assertIn("api_key_masked", ai_config)
        
        # Nếu có API key, phải được mask
        masked_key = ai_config["api_key_masked"]
        if masked_key and masked_key != "••••••••":
            # Phải có pattern: xxxx••••xxxx hoặc ••••••••
            self.assertTrue("••••" in masked_key or masked_key == "••••••••")
            # Không được là plaintext full key
            self.assertLess(len(masked_key), 32)  # Gemini keys thường > 32 chars


if __name__ == "__main__":
    unittest.main()
