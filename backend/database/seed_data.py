"""
EcoLogix AI - Seed Data Generator
Tạo dữ liệu mẫu hoàn chỉnh cho demo và testing
"""
import hashlib
import random
import sys
import os
from datetime import datetime, timedelta

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.connection import get_db


def hash_password(password: str) -> str:
    """Hash password using SHA256"""
    return hashlib.sha256(password.encode()).hexdigest()


def seed_all_data():
    """Seed toàn bộ dữ liệu mẫu vào database"""
    with get_db() as conn:
        cur = conn.cursor()
        
        # Xóa dữ liệu cũ (nếu có) - theo thứ tự dependency
        print("🗑️  Xóa dữ liệu cũ...")
        tables_to_clear = [
            'activity_logs', 'agent_proposals', 'agent_checkpoints', 'notifications',
            'esg_reports', 'carbon_emissions', 'expenses', 'ai_messages', 
            'ai_conversations', 'forecasts', 'route_stops', 'routes',
            'order_items', 'orders', 'vehicles', 'suppliers', 'customers',
            'inventory_transactions', 'inventory', 'products', 'warehouses',
            'users', 'roles', 'companies', 'ai_agents', 'system_settings'
        ]
        for table in tables_to_clear:
            try:
                cur.execute(f"DELETE FROM {table}")
            except:
                pass
        
        # 1. COMPANIES
        print("🏢 Tạo Companies...")
        companies = [
            ("EcoLogix Logistics Hub", "0123456789", "Logistics & Supply Chain", "SME", 
             "Khu Công Nghệ Cao, Quận 9", "TP. Hồ Chí Minh", "0283456789", "contact@ecologix.vn"),
            ("Green Transport Co.", "0987654321", "Green Transportation", "SME",
             "Khu Công Nghiệp Tân Bình", "TP. Hồ Chí Minh", "0281234567", "info@greentransport.vn"),
        ]
        cur.executemany("""
            INSERT INTO companies (name, tax_code, industry, size, address, city, phone, email)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, companies)
        
        # Get inserted company IDs
        cur.execute("SELECT id FROM companies ORDER BY id")
        company_ids = [row[0] for row in cur.fetchall()]
        company_id_1 = company_ids[0] if len(company_ids) > 0 else 1
        company_id_2 = company_ids[1] if len(company_ids) > 1 else 2
        
        # 2. ROLES
        print("👥 Tạo Roles...")
        roles = [
            ("Admin", "Quản trị viên hệ thống", "all"),
            ("Manager", "Quản lý doanh nghiệp", "read,write,optimize"),
            ("Staff", "Nhân viên vận hành", "read"),
        ]
        cur.executemany("""
            INSERT INTO roles (name, description, permissions)
            VALUES (?, ?, ?)
        """, roles)
        
        # 3. USERS
        print("👤 Tạo Users...")
        users = [
            (company_id_1, "Admin EcoLogix", "admin@ecologix.com", hash_password("admin123"), "Admin", 
             "https://i.pravatar.cc/150?img=1", "0901234567", 1, 1, None),
            (company_id_1, "Nguyễn Văn An", "manager@ecologix.com", hash_password("manager123"), "Manager",
             "https://i.pravatar.cc/150?img=2", "0902345678", 1, 1, None),
            (company_id_1, "Trần Thị Bình", "staff@ecologix.com", hash_password("staff123"), "Staff",
             "https://i.pravatar.cc/150?img=3", "0903456789", 1, 1, None),
            (company_id_2, "Lê Minh Cường", "cuong@greentransport.vn", hash_password("demo123"), "Manager",
             "https://i.pravatar.cc/150?img=4", "0904567890", 1, 1, None),
        ]
        cur.executemany("""
            INSERT INTO users (company_id, name, email, password_hash, role, avatar_url, phone, is_verified, has_company, reset_token)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, users)
        
        # Get user IDs
        cur.execute("SELECT id FROM users ORDER BY id")
        user_ids = [row[0] for row in cur.fetchall()]
        
        # 4. WAREHOUSES
        print("🏭 Tạo Warehouses...")
        warehouses = [
            (1, 1, "Kho Trung Tâm Thủ Đức", "WH-TD-001", "Khu Công Nghệ Cao, TP. Thủ Đức",
             10.8505, 106.7718, 5000.0, 68.5, 1),
            (2, 1, "Kho Quận 7", "WH-Q7-002", "Phú Mỹ Hưng, Quận 7",
             10.7325, 106.7198, 3000.0, 55.2, 0),
            (3, 1, "Kho Bình Dương", "WH-BD-003", "KCN VSIP, Bình Dương",
             11.0532, 106.6398, 8000.0, 42.8, 0),
            (4, 2, "Kho Green Transport", "WH-GT-001", "KCN Tân Bình",
             10.8142, 106.6438, 2500.0, 72.0, 1),
        ]
        cur.executemany("""
            INSERT INTO warehouses (id, company_id, name, code, address, lat, lng, capacity_m3, current_utilization_pct, is_central_hub)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, warehouses)
        
        # 5. PRODUCTS
        print("📦 Tạo Products...")
        products = [
            (1, 1, "PROD-001", "Thùng carton 40x30x20cm", "Bao bì", "Thùng", 15000, 2.5, 100, 1000),
            (2, 1, "PROD-002", "Pallet gỗ 120x100cm", "Vật tư", "Cái", 250000, 25.0, 50, 500),
            (3, 1, "PROD-003", "Băng keo OPP 48mm", "Vật tư", "Cuộn", 25000, 0.5, 200, 2000),
            (4, 1, "PROD-004", "Túi PE 50x70cm", "Bao bì", "Kg", 35000, 0.3, 150, 1500),
            (5, 1, "PROD-005", "Màng PE cuộn lớn", "Bao bì", "Cuộn", 450000, 15.0, 30, 300),
            (6, 1, "PROD-006", "Thùng foam cách nhiệt", "Bao bì đặc biệt", "Thùng", 65000, 1.8, 80, 800),
            (7, 1, "PROD-007", "Băng dính trong 2 mặt", "Vật tư", "Cuộn", 18000, 0.2, 300, 3000),
            (8, 1, "PROD-008", "Giấy A4 Double A", "Văn phòng phẩm", "Ream", 95000, 2.3, 100, 1000),
            (9, 2, "GT-PROD-001", "Container 20ft rỗng", "Logistics", "Cái", 2500000, 2200.0, 5, 50),
            (10, 2, "GT-PROD-002", "Pallet nhựa tái chế", "Vật tư xanh", "Cái", 180000, 18.0, 100, 1000),
        ]
        cur.executemany("""
            INSERT INTO products (id, company_id, sku, name, category, unit, unit_price, weight_kg, min_stock, max_stock)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, products)
        
        # 6. INVENTORY
        print("📊 Tạo Inventory...")
        inventory_data = []
        for wh_id in [1, 2, 3, 4]:
            company_id = 1 if wh_id <= 3 else 2
            product_range = range(1, 9) if company_id == 1 else range(9, 11)
            for prod_id in product_range:
                qty = random.randint(150, 800)
                inventory_data.append((wh_id, prod_id, qty, 50, 120))
        cur.executemany("""
            INSERT INTO inventory (warehouse_id, product_id, quantity, safety_stock, reorder_point)
            VALUES (?, ?, ?, ?, ?)
        """, inventory_data)
        
        # 7. CUSTOMERS
        print("🛒 Tạo Customers...")
        customers = [
            (1, 1, "Siêu Thị CoopMart Quận 1", "0283847123", "coop.q1@coopmart.vn",
             "189 Nguyễn Đình Chiểu, Quận 1", "Quận 1", "TP. Hồ Chí Minh", 10.7769, 106.6918, "Premium", 125000000),
            (2, 1, "Cửa Hàng Điện Máy Xanh Q3", "0283945678", "q3@dienmayxanh.com",
             "234 Võ Văn Tần, Quận 3", "Quận 3", "TP. Hồ Chí Minh", 10.7821, 106.6911, "Premium", 95000000),
            (3, 1, "Big C Miền Đông", "0283512345", "miendog@bigc.vn",
             "123 Xa Lộ Hà Nội, Thủ Đức", "TP. Thủ Đức", "TP. Hồ Chí Minh", 10.8475, 106.7845, "Standard", 68000000),
            (4, 1, "Lotte Mart Quận 7", "0283698745", "q7@lottemart.vn",
             "469 Nguyễn Hữu Thọ, Quận 7", "Quận 7", "TP. Hồ Chí Minh", 10.7310, 106.7196, "Premium", 142000000),
            (5, 1, "Coop Food Bình Thạnh", "0283345612", "binhthanhfood@coopmart.vn",
             "1 Đinh Bộ Lĩnh, Bình Thạnh", "Bình Thạnh", "TP. Hồ Chí Minh", 10.8086, 106.7076, "Standard", 52000000),
            (6, 1, "Mini Stop Thủ Đức", "0283741258", "thuduc@ministop.vn",
             "50 Võ Văn Ngân, Thủ Đức", "TP. Thủ Đức", "TP. Hồ Chí Minh", 10.8502, 106.7719, "Standard", 38000000),
            (7, 1, "Circle K Quận 10", "0283512789", "q10@circlek.vn",
             "123 Ba Tháng Hai, Quận 10", "Quận 10", "TP. Hồ Chí Minh", 10.7723, 106.6672, "Standard", 42000000),
            (8, 1, "Vinmart+ Quận 5", "0283698123", "q5@vinmart.vn",
             "234 Trần Hưng Đạo, Quận 5", "Quận 5", "TP. Hồ Chí Minh", 10.7549, 106.6753, "Standard", 55000000),
            (9, 2, "Nhà Máy Unilever Củ Chi", "0283951753", "cuchi@unilever.com",
             "KCN Tây Bắc Củ Chi", "Củ Chi", "TP. Hồ Chí Minh", 10.9774, 106.4937, "Premium", 350000000),
            (10, 2, "Trung Tâm Phân Phối Lazada", "0283654789", "hcm@lazada.vn",
             "KCN Tân Bình", "Tân Bình", "TP. Hồ Chí Minh", 10.8142, 106.6438, "Premium", 280000000),
        ]
        cur.executemany("""
            INSERT INTO customers (id, company_id, name, phone, email, address, district, province, lat, lng, customer_tier, total_spent)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, customers)
        
        # 8. SUPPLIERS
        print("🏭 Tạo Suppliers...")
        suppliers = [
            (1, 1, "Nhà Máy Bao Bì Sài Gòn", "0283123456", "saigon@packaging.vn",
             "KCN Tân Bình Hiệp, Bình Dương", "Thùng carton, Màng PE, Túi PE", 0),
            (2, 1, "Công Ty Pallet Việt", "0283234567", "pallet@vietnam.vn",
             "KCN Vsip 1, Bình Dương", "Pallet gỗ, Pallet nhựa", 0),
            (3, 1, "Xưởng Vật Tư Đông Nam Á", "0283345678", "sea@materials.vn",
             "Quận 12, TP.HCM", "Băng keo, Vật tư đóng gói", 0),
            (4, 2, "Green Pallet Manufacturing", "0283456789", "green@pallet.vn",
             "KCN Nhơn Trạch, Đồng Nai", "Pallet tái chế, Container sửa chữa", 0),
        ]
        cur.executemany("""
            INSERT INTO suppliers (id, company_id, name, phone, email, address, products_supplied, debt_vnd)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, suppliers)
        
        # 9. VEHICLES
        print("🚚 Tạo Vehicles...")
        vehicles = [
            (1, 1, "51C-12345", "Xe Tải Eco 1.5T #01", "Tải nhẹ Thaco Towner", 1500, "Diesel", 11.5, 3800, "Available"),
            (2, 1, "51C-23456", "Xe Tải Eco 2.5T #02", "Tải trung Isuzu Forward", 2500, "Diesel", 13.2, 4200, "Available"),
            (3, 1, "51C-34567", "Xe Điện Eco Electric 1.2T #03", "EV Van GreenSpeed", 1200, "Electric", 0, 2800, "Available"),
            (4, 1, "51C-45678", "Xe Tải Eco 3.5T #04", "Tải trung Hino 300", 3500, "Diesel", 14.5, 4500, "Available"),
            (5, 1, "51C-56789", "Xe Van Eco 800kg #05", "Van Suzuki Carry Pro", 800, "Diesel", 9.8, 3200, "Available"),
            (6, 2, "59C-11111", "Green Truck GT-01", "Tải nặng Hyundai HD120", 5000, "Diesel", 16.5, 5500, "Available"),
            (7, 2, "59C-22222", "Green Truck GT-02", "Tải trung Kia K250", 2400, "Diesel", 12.8, 4000, "Available"),
        ]
        cur.executemany("""
            INSERT INTO vehicles (id, company_id, plate_number, vehicle_name, vehicle_type, max_load_kg, fuel_type, fuel_consumption_per_100km, operational_cost_per_km, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, vehicles)
        
        # 10. ORDERS (30 đơn hàng trong 7 ngày gần đây)
        print("📋 Tạo Orders...")
        orders_data = []
        order_items_data = []
        order_id = 1
        
        statuses = ["COMPLETED", "COMPLETED", "COMPLETED", "SHIPPING", "PROCESSING", "PENDING"]
        
        for day_offset in range(7):
            orders_per_day = random.randint(3, 6)
            for _ in range(orders_per_day):
                company_id = random.choice([1, 1, 1, 2])  # 75% company 1, 25% company 2
                customer_ids = list(range(1, 9)) if company_id == 1 else [9, 10]
                customer_id = random.choice(customer_ids)
                warehouse_ids = [1, 2, 3] if company_id == 1 else [4]
                warehouse_id = random.choice(warehouse_ids)
                
                status = random.choice(statuses)
                total_weight = round(random.uniform(50, 500), 2)
                total_amount = round(random.uniform(500000, 5000000), 0)
                shipping_fee = round(total_amount * 0.05, 0)
                
                hour_start = random.randint(8, 15)
                hour_end = hour_start + random.randint(2, 4)
                time_window_start = f"{hour_start:02d}:00"
                time_window_end = f"{hour_end:02d}:00"
                is_urban_restricted = 1 if 16 <= hour_start <= 18 else 0
                
                order_date = (datetime.now() - timedelta(days=day_offset)).strftime("%Y-%m-%d %H:%M:%S")
                
                orders_data.append((
                    order_id, company_id, f"ORD-{order_id:05d}", customer_id, warehouse_id,
                    status, total_weight, total_amount, shipping_fee,
                    time_window_start, time_window_end, is_urban_restricted, order_date
                ))
                
                # Order items (2-4 sản phẩm mỗi đơn)
                num_items = random.randint(2, 4)
                product_ids = list(range(1, 9)) if company_id == 1 else [9, 10]
                selected_products = random.sample(product_ids, min(num_items, len(product_ids)))
                
                for prod_id in selected_products:
                    quantity = random.randint(5, 50)
                    unit_price = random.randint(15000, 250000)
                    order_items_data.append((order_id, prod_id, quantity, unit_price))
                
                order_id += 1
        
        cur.executemany("""
            INSERT INTO orders (id, company_id, order_code, customer_id, warehouse_id, status, 
                              total_weight_kg, total_amount, shipping_fee, time_window_start, 
                              time_window_end, is_urban_restricted, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, orders_data)
        
        cur.executemany("""
            INSERT INTO order_items (order_id, product_id, quantity, unit_price)
            VALUES (?, ?, ?, ?)
        """, order_items_data)
        
        # 11. ROUTES (15 tuyến đường đã tối ưu)
        print("🗺️  Tạo Routes...")
        routes_data = []
        route_stops_data = []
        route_id = 1
        
        for day_offset in range(5):
            routes_per_day = random.randint(2, 4)
            for _ in range(routes_per_day):
                company_id = random.choice([1, 1, 1, 2])
                vehicle_ids = list(range(1, 6)) if company_id == 1 else [6, 7]
                vehicle_id = random.choice(vehicle_ids)
                
                route_date = (datetime.now() - timedelta(days=day_offset)).strftime("%Y-%m-%d")
                
                # Baseline (trước tối ưu)
                baseline_distance = round(random.uniform(80, 150), 2)
                # Sau tối ưu (tiết kiệm 15-25%)
                total_distance = round(baseline_distance * random.uniform(0.75, 0.85), 2)
                saved_distance = round(baseline_distance - total_distance, 2)
                
                total_time = round(total_distance / 35, 2)  # Avg 35 km/h
                
                # Fuel calculation
                fuel_consumption_rate = 11.5 if company_id == 1 else 14.5
                fuel_consumed = round((total_distance / 100) * fuel_consumption_rate, 2)
                baseline_fuel = round((baseline_distance / 100) * fuel_consumption_rate, 2)
                fuel_saved = round(baseline_fuel - fuel_consumed, 2)
                
                # CO2 calculation
                co2_emission = round(fuel_consumed * 2.68, 2)
                baseline_co2 = round(baseline_fuel * 2.68, 2)
                saved_co2 = round(baseline_co2 - co2_emission, 2)
                
                # Cost calculation
                fuel_cost = fuel_consumed * 23500
                maintenance_cost = total_distance * 3800
                total_cost = round(fuel_cost + maintenance_cost, 0)
                
                baseline_cost = round((baseline_fuel * 23500) + (baseline_distance * 3800), 0)
                saved_cost = round(baseline_cost - total_cost, 0)
                
                routes_data.append((
                    route_id, company_id, f"ROUTE-{route_id:05d}", vehicle_id, route_date,
                    "Completed", total_distance, baseline_distance, saved_distance,
                    total_time, fuel_consumed, fuel_saved, co2_emission, saved_co2,
                    total_cost, saved_cost, 1
                ))
                
                # Route stops (3-6 điểm dừng)
                num_stops = random.randint(3, 6)
                for stop_seq in range(1, num_stops + 1):
                    # Random lat/lng trong khu vực TP.HCM
                    lat = round(10.7 + random.uniform(0, 0.15), 6)
                    lng = round(106.6 + random.uniform(0, 0.15), 6)
                    
                    hour = 8 + stop_seq
                    arrival = f"{hour:02d}:{random.randint(0, 59):02d}"
                    departure = f"{hour:02d}:{random.randint(0, 59):02d}"
                    
                    route_stops_data.append((
                        route_id, random.randint(1, min(order_id - 1, 30)), stop_seq,
                        arrival, departure, lat, lng, f"Điểm giao {stop_seq}"
                    ))
                
                route_id += 1
        
        cur.executemany("""
            INSERT INTO routes (id, company_id, route_code, vehicle_id, route_date, status,
                              total_distance_km, baseline_distance_km, saved_distance_km,
                              total_time_hours, fuel_consumed_liters, fuel_saved_liters,
                              co2_emission_kg, saved_co2_kg, total_cost_vnd, saved_cost_vnd, is_optimized)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, routes_data)
        
        cur.executemany("""
            INSERT INTO route_stops (route_id, order_id, stop_sequence, arrival_time, departure_time, lat, lng, address)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, route_stops_data)
        
        # 12. FORECASTS (Dự báo nhu cầu 30 ngày cho 8 sản phẩm)
        print("📈 Tạo Forecasts...")
        forecasts_data = []
        base_date = datetime.now()
        
        for prod_id in range(1, 9):
            base_demand = random.randint(100, 500)
            for day_offset in range(30):
                forecast_date = (base_date + timedelta(days=day_offset)).strftime("%Y-%m-%d")
                # Add seasonality and trend
                trend = day_offset * 2
                seasonality = int(50 * random.uniform(-1, 1))
                predicted = max(50, base_demand + trend + seasonality)
                
                # Actual demand (chỉ có cho past data)
                actual = predicted + random.randint(-20, 20) if day_offset < 7 else None
                
                confidence_lower = int(predicted * 0.85)
                confidence_upper = int(predicted * 1.15)
                
                safety_stock = int(predicted * 0.3)
                reorder_point = int(predicted * 1.5)
                
                forecasts_data.append((
                    prod_id, forecast_date, predicted, actual, confidence_lower, confidence_upper,
                    30, safety_stock, reorder_point, round(random.uniform(92, 96), 1), "LightGBM Regressor"
                ))
        
        cur.executemany("""
            INSERT INTO forecasts (product_id, forecast_date, predicted_demand, actual_demand,
                                 confidence_lower, confidence_upper, horizon_days, safety_stock,
                                 reorder_point, accuracy_pct, model_name)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, forecasts_data)
        
        # 13. AI AGENTS
        print("🤖 Tạo AI Agents...")
        agents = [
            (1, "Demand Forecaster", "AI Agent dự báo nhu cầu và tối ưu tồn kho", 
             "Dự báo nhu cầu sản phẩm 30-90 ngày, tính toán safety stock và reorder point", "LightGBM + Prophet", "Active"),
            (2, "Route Optimizer", "AI Agent tối ưu tuyến đường vận tải",
             "Tối ưu hóa tuyến đường giao hàng tiết kiệm 20-30% chi phí và phát thải", "OR-Tools CVRPTW", "Active"),
            (3, "ESG Analyst", "AI Agent phân tích báo cáo ESG và Net-Zero",
             "Tính toán carbon footprint, đề xuất giải pháp giảm phát thải", "Carbon Accounting Model", "Active"),
            (4, "Cost Analyst", "AI Agent phân tích chi phí vận hành",
             "Phân tích chi phí nhiên liệu, nhân công, khấu hao và đề xuất tối ưu", "Financial Analytics", "Active"),
            (5, "Chatbot Assistant", "AI Chatbot hỗ trợ người dùng",
             "Trả lời câu hỏi, hướng dẫn sử dụng hệ thống, cung cấp insights", "GPT-4o-mini", "Active"),
            (6, "Risk Manager", "AI Agent quản lý rủi ro chuỗi cung ứng",
             "Dự báo rủi ro gián đoạn, thiên tai, giá cả biến động", "Risk Assessment Model", "Active"),
            (7, "Inventory Optimizer", "AI Agent tối ưu tồn kho đa kho",
             "Tối ưu phân bổ hàng hóa giữa các kho, giảm overstock/understock", "Multi-Echelon Optimization", "Active"),
        ]
        cur.executemany("""
            INSERT INTO ai_agents (id, agent_name, role, description, model_name, status)
            VALUES (?, ?, ?, ?, ?, ?)
        """, agents)
        
        # 14. EXPENSES (Chi phí 30 ngày gần đây)
        print("💰 Tạo Expenses...")
        expenses_data = []
        categories = ["fuel", "labor", "storage", "maintenance", "carbon_tax"]
        
        for day_offset in range(30):
            expense_date = (datetime.now() - timedelta(days=day_offset)).strftime("%Y-%m-%d")
            for category in categories:
                if random.random() < 0.6:  # 60% chance có expense
                    if category == "fuel":
                        amount = random.uniform(2000000, 8000000)
                    elif category == "labor":
                        amount = random.uniform(3000000, 10000000)
                    elif category == "storage":
                        amount = random.uniform(1000000, 5000000)
                    elif category == "maintenance":
                        amount = random.uniform(500000, 3000000)
                    else:  # carbon_tax
                        amount = random.uniform(200000, 1000000)
                    
                    expenses_data.append((
                        1, category, round(amount, 0), expense_date, 
                        f"Chi phí {category} ngày {expense_date}"
                    ))
        
        cur.executemany("""
            INSERT INTO expenses (company_id, category, amount_vnd, expense_date, note)
            VALUES (?, ?, ?, ?, ?)
        """, expenses_data)
        
        # 15. NOTIFICATIONS
        print("🔔 Tạo Notifications...")
        notifications = [
            (1, "Chào mừng đến với EcoLogix AI!", 
             "Hệ thống Multi-Agent AI tối ưu chuỗi cung ứng xanh đã sẵn sàng", "success", 1),
            (1, "Dự báo nhu cầu đã được cập nhật",
             "AI Agent đã dự báo nhu cầu 30 ngày tới cho 8 sản phẩm", "info", 1),
            (2, "Tuyến đường mới đã được tối ưu",
             "ROUTE-00001 tiết kiệm 25.5km và giảm 68kg CO2", "success", 0),
            (2, "Cảnh báo: Tồn kho sản phẩm PROD-003 thấp",
             "Số lượng tồn kho dưới safety stock, đề xuất nhập thêm 500 cuộn", "warning", 0),
            (3, "Xe 51C-12345 cần bảo dưỡng định kỳ",
             "Xe đã chạy 15,000km kể từ lần bảo dưỡng cuối", "warning", 0),
        ]
        cur.executemany("""
            INSERT INTO notifications (user_id, title, message, type, is_read)
            VALUES (?, ?, ?, ?, ?)
        """, notifications)
        
        # 16. ESG REPORTS
        print("🌱 Tạo ESG Reports...")
        esg_reports = []
        for month_offset in range(6):
            report_date = datetime.now() - timedelta(days=30 * month_offset)
            month = report_date.month
            year = report_date.year
            
            total_co2 = round(random.uniform(5000, 15000), 2)
            co2_saved = round(total_co2 * random.uniform(0.15, 0.25), 2)
            green_score = round(70 + random.uniform(0, 25), 1)
            
            esg_reports.append((
                1, month, year, total_co2, co2_saved, green_score,
                f"/reports/esg-{year}-{month:02d}.pdf"
            ))
        
        cur.executemany("""
            INSERT INTO esg_reports (company_id, month, year, total_co2_kg, co2_saved_kg, 
                                    green_logistics_score, report_url)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, esg_reports)
        
        # 17. SYSTEM SETTINGS
        print("⚙️  Tạo System Settings...")
        settings = [
            (1, "fuel_price_per_liter", "23500", "Giá nhiên liệu hiện tại (VNĐ/lít)"),
            (1, "carbon_tax_rate", "500", "Thuế carbon (VNĐ/kg CO2)"),
            (1, "max_vehicle_load_kg", "1500", "Tải trọng tối đa xe tiêu chuẩn (kg)"),
            (1, "restricted_time_start", "16:00", "Giờ bắt đầu cấm tải"),
            (1, "restricted_time_end", "18:00", "Giờ kết thúc cấm tải"),
            (1, "optimization_enabled", "true", "Bật tối ưu hóa tự động"),
            (1, "ai_agents_enabled", "true", "Bật Multi-Agent AI"),
        ]
        cur.executemany("""
            INSERT INTO system_settings (company_id, setting_key, setting_value, description)
            VALUES (?, ?, ?, ?)
        """, settings)
        
        conn.commit()
        print("\n✅ Đã seed thành công toàn bộ dữ liệu!")
        print(f"   - {len(companies)} companies")
        print(f"   - {len(roles)} roles")
        print(f"   - {len(users)} users")
        print(f"   - {len(warehouses)} warehouses")
        print(f"   - {len(products)} products")
        print(f"   - {len(inventory_data)} inventory records")
        print(f"   - {len(customers)} customers")
        print(f"   - {len(suppliers)} suppliers")
        print(f"   - {len(vehicles)} vehicles")
        print(f"   - {len(orders_data)} orders")
        print(f"   - {len(order_items_data)} order items")
        print(f"   - {len(routes_data)} routes")
        print(f"   - {len(route_stops_data)} route stops")
        print(f"   - {len(forecasts_data)} forecasts")
        print(f"   - {len(agents)} AI agents")
        print(f"   - {len(expenses_data)} expenses")
        print(f"   - {len(notifications)} notifications")
        print(f"   - {len(esg_reports)} ESG reports")
        print(f"   - {len(settings)} system settings")


if __name__ == "__main__":
    print("🌱 EcoLogix AI - Seed Data Generator")
    print("=" * 60)
    seed_all_data()
    print("\n🎉 Hoàn tất! Bạn có thể đăng nhập với:")
    print("   Email: admin@ecologix.com")
    print("   Password: admin123")
