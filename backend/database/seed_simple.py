"""
EcoLogix AI - Simple Seed Data
Tạo dữ liệu mẫu cơ bản cho demo
"""
import hashlib
import random
import sys
import os
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.connection import get_db


def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode()).hexdigest()


def seed_data():
    with get_db() as conn:
        cur = conn.cursor()
        
        print("🌱 Bắt đầu seed data...")
        
        # 1. Check existing data
        cur.execute("SELECT COUNT(*) FROM companies")
        company_count = cur.fetchone()[0]
        
        if company_count > 0:
            print(f"⚠️  Database đã có {company_count} companies. Bỏ qua seed để tránh trùng lặp.")
            print("   Nếu muốn reset, hãy xóa database và chạy lại.")
            return
        
        # 2. COMPANIES
        print("🏢 Tạo companies...")
        cur.execute("""
            INSERT INTO companies (name, tax_code, industry, size, address, city, phone, email)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, ("EcoLogix Logistics Hub", "0123456789", "Logistics & Supply Chain", "SME",
              "Khu Công Nghệ Cao, TP. Thủ Đức", "TP. Hồ Chí Minh", "0283456789", "contact@ecologix.vn"))
        company_id = cur.lastrowid
        
        # 3. USERS
        print("👤 Tạo users...")
        users = [
            ("Admin EcoLogix", "admin@ecologix.com", hash_password("admin123"), "Admin"),
            ("Nguyễn Văn An", "manager@ecologix.com", hash_password("manager123"), "Manager"),
            ("Trần Thị Bình", "staff@ecologix.com", hash_password("staff123"), "Staff"),
        ]
        for name, email, pwd_hash, role in users:
            cur.execute("""
                INSERT INTO users (company_id, name, email, password_hash, role, is_verified, has_company)
                VALUES (?, ?, ?, ?, ?, 1, 1)
            """, (company_id, name, email, pwd_hash, role))
        
        # 4. WAREHOUSES
        print("🏭 Tạo warehouses...")
        warehouses = [
            ("Kho Trung Tâm Thủ Đức", "WH-TD-001", "Khu Công Nghệ Cao", 10.8505, 106.7718, 5000.0, 68.5, 1),
            ("Kho Quận 7", "WH-Q7-002", "Phú Mỹ Hưng, Quận 7", 10.7325, 106.7198, 3000.0, 55.2, 0),
            ("Kho Bình Dương", "WH-BD-003", "KCN VSIP, Bình Dương", 11.0532, 106.6398, 8000.0, 42.8, 0),
        ]
        wh_ids = []
        for wh_data in warehouses:
            cur.execute("""
                INSERT INTO warehouses (company_id, name, code, address, lat, lng, capacity_m3, current_utilization_pct, is_central_hub)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (company_id,) + wh_data)
            wh_ids.append(cur.lastrowid)
        
        # 5. PRODUCTS
        print("📦 Tạo products...")
        products = [
            ("PROD-001", "Thùng carton 40x30x20cm", "Bao bì", "Thùng", 15000, 2.5, 100, 1000),
            ("PROD-002", "Pallet gỗ 120x100cm", "Vật tư", "Cái", 250000, 25.0, 50, 500),
            ("PROD-003", "Băng keo OPP 48mm", "Vật tư", "Cuộn", 25000, 0.5, 200, 2000),
            ("PROD-004", "Túi PE 50x70cm", "Bao bì", "Kg", 35000, 0.3, 150, 1500),
            ("PROD-005", "Màng PE cuộn lớn", "Bao bì", "Cuộn", 450000, 15.0, 30, 300),
            ("PROD-006", "Thùng foam cách nhiệt", "Bao bì đặc biệt", "Thùng", 65000, 1.8, 80, 800),
            ("PROD-007", "Băng dính trong 2 mặt", "Vật tư", "Cuộn", 18000, 0.2, 300, 3000),
            ("PROD-008", "Giấy A4 Double A", "Văn phòng phẩm", "Ream", 95000, 2.3, 100, 1000),
        ]
        prod_ids = []
        for prod_data in products:
            cur.execute("""
                INSERT INTO products (company_id, sku, name, category, unit, unit_price, weight_kg, min_stock, max_stock)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (company_id,) + prod_data)
            prod_ids.append(cur.lastrowid)
        
        # 6. INVENTORY
        print("📊 Tạo inventory...")
        for wh_id in wh_ids:
            for prod_id in prod_ids:
                qty = random.randint(150, 800)
                cur.execute("""
                    INSERT INTO inventory (warehouse_id, product_id, quantity, safety_stock, reorder_point)
                    VALUES (?, ?, ?, 50, 120)
                """, (wh_id, prod_id, qty))
        
        # 7. CUSTOMERS
        print("🛒 Tạo customers...")
        customers = [
            ("Siêu Thị CoopMart Quận 1", "0283847123", "coop.q1@coopmart.vn", "189 Nguyễn Đình Chiểu, Quận 1", 
             "Quận 1", 10.7769, 106.6918, "Premium", 125000000),
            ("Cửa Hàng Điện Máy Xanh Q3", "0283945678", "q3@dienmayxanh.com", "234 Võ Văn Tần, Quận 3",
             "Quận 3", 10.7821, 106.6911, "Premium", 95000000),
            ("Big C Miền Đông", "0283512345", "miendong@bigc.vn", "123 Xa Lộ Hà Nội, Thủ Đức",
             "TP. Thủ Đức", 10.8475, 106.7845, "Standard", 68000000),
            ("Lotte Mart Quận 7", "0283698745", "q7@lottemart.vn", "469 Nguyễn Hữu Thọ, Quận 7",
             "Quận 7", 10.7310, 106.7196, "Premium", 142000000),
            ("Coop Food Bình Thạnh", "0283345612", "binhthanhfood@coopmart.vn", "1 Đinh Bộ Lĩnh, Bình Thạnh",
             "Bình Thạnh", 10.8086, 106.7076, "Standard", 52000000),
        ]
        cust_ids = []
        for cust_data in customers:
            cur.execute("""
                INSERT INTO customers (company_id, name, phone, email, address, district, lat, lng, customer_tier, total_spent)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (company_id,) + cust_data)
            cust_ids.append(cur.lastrowid)
        
        # 8. VEHICLES
        print("🚚 Tạo vehicles...")
        vehicles = [
            ("51C-12345", "Xe Tải Eco 1.5T #01", "Tải nhẹ Thaco Towner", 1500, "Diesel", 11.5, 3800),
            ("51C-23456", "Xe Tải Eco 2.5T #02", "Tải trung Isuzu Forward", 2500, "Diesel", 13.2, 4200),
            ("51C-34567", "Xe Điện Eco Electric 1.2T #03", "EV Van GreenSpeed", 1200, "Electric", 0, 2800),
            ("51C-45678", "Xe Tải Eco 3.5T #04", "Tải trung Hino 300", 3500, "Diesel", 14.5, 4500),
            ("51C-56789", "Xe Van Eco 800kg #05", "Van Suzuki Carry Pro", 800, "Diesel", 9.8, 3200),
        ]
        vehicle_ids = []
        for veh_data in vehicles:
            cur.execute("""
                INSERT INTO vehicles (company_id, plate_number, vehicle_name, vehicle_type, max_load_kg, 
                                    fuel_type, fuel_consumption_per_100km, operational_cost_per_km, status)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'Available')
            """, (company_id,) + veh_data)
            vehicle_ids.append(cur.lastrowid)
        
        # 9. ORDERS (20 orders recent)
        print("📋 Tạo orders...")
        order_ids = []
        for i in range(20):
            order_code = f"ORD-{i+1:05d}"
            cust_id = random.choice(cust_ids)
            wh_id = random.choice(wh_ids)
            status = random.choice(["COMPLETED", "COMPLETED", "SHIPPING", "PROCESSING", "PENDING"])
            weight = round(random.uniform(50, 500), 2)
            amount = round(random.uniform(500000, 5000000), 0)
            shipping = round(amount * 0.05, 0)
            
            order_date = (datetime.now() - timedelta(days=random.randint(0, 7))).strftime("%Y-%m-%d %H:%M:%S")
            
            cur.execute("""
                INSERT INTO orders (company_id, order_code, customer_id, warehouse_id, status,
                                  total_weight_kg, total_amount, shipping_fee, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (company_id, order_code, cust_id, wh_id, status, weight, amount, shipping, order_date))
            order_ids.append(cur.lastrowid)
            
            # Order items
            num_items = random.randint(2, 4)
            selected_prods = random.sample(prod_ids, num_items)
            for prod_id in selected_prods:
                cur.execute("""
                    INSERT INTO order_items (order_id, product_id, quantity, unit_price)
                    VALUES (?, ?, ?, ?)
                """, (cur.lastrowid, prod_id, random.randint(5, 50), random.randint(15000, 250000)))
        
        # 10. ROUTES (10 optimized routes)
        print("🗺️  Tạo routes...")
        for i in range(10):
            route_code = f"ROUTE-{i+1:05d}"
            vehicle_id = random.choice(vehicle_ids)
            route_date = (datetime.now() - timedelta(days=random.randint(0, 5))).strftime("%Y-%m-%d")
            
            baseline_dist = round(random.uniform(80, 150), 2)
            total_dist = round(baseline_dist * random.uniform(0.75, 0.85), 2)
            saved_dist = round(baseline_dist - total_dist, 2)
            
            fuel_consumed = round((total_dist / 100) * 11.5, 2)
            fuel_saved = round((saved_dist / 100) * 11.5, 2)
            
            co2_emission = round(fuel_consumed * 2.68, 2)
            saved_co2 = round(fuel_saved * 2.68, 2)
            
            total_cost = round((fuel_consumed * 23500) + (total_dist * 3800), 0)
            saved_cost = round((fuel_saved * 23500) + (saved_dist * 3800), 0)
            
            cur.execute("""
                INSERT INTO routes (company_id, route_code, vehicle_id, route_date, status,
                                  total_distance_km, baseline_distance_km, saved_distance_km,
                                  total_time_hours, fuel_consumed_liters, fuel_saved_liters,
                                  co2_emission_kg, saved_co2_kg, total_cost_vnd, saved_cost_vnd, is_optimized)
                VALUES (?, ?, ?, ?, 'Completed', ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
            """, (company_id, route_code, vehicle_id, route_date, total_dist, baseline_dist, saved_dist,
                  round(total_dist / 35, 2), fuel_consumed, fuel_saved, co2_emission, saved_co2, total_cost, saved_cost))
            route_id = cur.lastrowid
            
            # Route stops
            num_stops = random.randint(3, 6)
            for stop_seq in range(1, num_stops + 1):
                lat = round(10.7 + random.uniform(0, 0.15), 6)
                lng = round(106.6 + random.uniform(0, 0.15), 6)
                hour = 8 + stop_seq
                
                cur.execute("""
                    INSERT INTO route_stops (route_id, order_id, stop_sequence, arrival_time, departure_time, lat, lng, address)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, (route_id, random.choice(order_ids), stop_seq, 
                      f"{hour:02d}:{random.randint(0, 59):02d}", 
                      f"{hour:02d}:{random.randint(0, 59):02d}",
                      lat, lng, f"Điểm giao {stop_seq}"))
        
        # 11. FORECASTS (30 days for first 3 products)
        print("📈 Tạo forecasts...")
        base_date = datetime.now()
        for prod_id in prod_ids[:3]:
            base_demand = random.randint(200, 500)
            for day_offset in range(30):
                forecast_date = (base_date + timedelta(days=day_offset)).strftime("%Y-%m-%d")
                predicted = max(100, base_demand + day_offset * 2 + random.randint(-50, 50))
                
                cur.execute("""
                    INSERT INTO forecasts (product_id, forecast_date, predicted_demand, 
                                         confidence_lower, confidence_upper, horizon_days,
                                         safety_stock, reorder_point, accuracy_pct, model_name)
                    VALUES (?, ?, ?, ?, ?, 30, ?, ?, 94.5, 'LightGBM Regressor')
                """, (prod_id, forecast_date, predicted, int(predicted * 0.85), int(predicted * 1.15),
                      int(predicted * 0.3), int(predicted * 1.5)))
        
        # 12. AI AGENTS
        print("🤖 Tạo AI agents...")
        agents = [
            ("Demand Forecaster", "AI Agent dự báo nhu cầu và tối ưu tồn kho", 
             "Dự báo nhu cầu sản phẩm 30-90 ngày", "LightGBM + Prophet"),
            ("Route Optimizer", "AI Agent tối ưu tuyến đường vận tải",
             "Tối ưu hóa tuyến đường tiết kiệm 20-30%", "OR-Tools CVRPTW"),
            ("ESG Analyst", "AI Agent phân tích báo cáo ESG",
             "Tính toán carbon footprint và Net-Zero", "Carbon Accounting"),
            ("Chatbot Assistant", "AI Chatbot hỗ trợ người dùng",
             "Trả lời câu hỏi và hướng dẫn", "GPT-4o-mini"),
        ]
        for agent_data in agents:
            cur.execute("""
                INSERT INTO ai_agents (agent_name, role, description, model_name, status)
                VALUES (?, ?, ?, ?, 'Active')
            """, agent_data)
        
        # 13. NOTIFICATIONS
        print("🔔 Tạo notifications...")
        cur.execute("SELECT id FROM users WHERE company_id = ? LIMIT 1", (company_id,))
        user_id = cur.fetchone()[0]
        
        notifications = [
            ("Chào mừng đến với EcoLogix AI!", 
             "Hệ thống Multi-Agent AI đã sẵn sàng", "success", 1),
            ("Tuyến đường mới đã được tối ưu",
             "ROUTE-00001 tiết kiệm 25.5km và 68kg CO2", "success", 0),
            ("Dự báo nhu cầu đã cập nhật",
             "AI đã dự báo nhu cầu 30 ngày tới", "info", 0),
        ]
        for notif_data in notifications:
            cur.execute("""
                INSERT INTO notifications (user_id, title, message, type, is_read)
                VALUES (?, ?, ?, ?, ?)
            """, (user_id,) + notif_data)
        
        conn.commit()
        
        print("\n✅ Seed data hoàn tất!")
        print(f"   - 1 company")
        print(f"   - 3 users (admin@ecologix.com / admin123)")
        print(f"   - 3 warehouses")
        print(f"   - 8 products")
        print(f"   - {len(wh_ids) * len(prod_ids)} inventory records")
        print(f"   - 5 customers")
        print(f"   - 5 vehicles")
        print(f"   - 20 orders")
        print(f"   - 10 routes with stops")
        print(f"   - 90 forecasts (30 days × 3 products)")
        print(f"   - 4 AI agents")
        print(f"   - 3 notifications")
        print("\n🎉 Login: admin@ecologix.com / admin123")


if __name__ == "__main__":
    print("🌱 EcoLogix AI - Simple Seed Data")
    print("=" * 60)
    seed_data()
