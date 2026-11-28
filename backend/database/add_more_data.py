"""Add more realistic data to existing database"""
import sys
import os
import random
from datetime import datetime, timedelta

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.connection import get_db


def add_more_data():
    with get_db() as conn:
        cur = conn.cursor()
        
        print("🌱 Thêm dữ liệu bổ sung...")
        
        # Get existing IDs
        cur.execute("SELECT id FROM companies LIMIT 1")
        company_id = cur.fetchone()[0]
        
        cur.execute("SELECT id FROM warehouses")
        wh_ids = [row[0] for row in cur.fetchall()]
        
        cur.execute("SELECT id FROM products")
        prod_ids = [row[0] for row in cur.fetchall()]
        
        cur.execute("SELECT id FROM customers")
        cust_ids = [row[0] for row in cur.fetchall()]
        
        cur.execute("SELECT id FROM vehicles")
        vehicle_ids = [row[0] for row in cur.fetchall()]
        
        cur.execute("SELECT id FROM users WHERE company_id = ? LIMIT 1", (company_id,))
        user_id = cur.fetchone()[0]
        
        # 1. Add more orders (50 more orders trong 30 ngày gần đây)
        print("📋 Thêm 50 orders...")
        try:
            cur.execute("SELECT MAX(CAST(SUBSTRING(order_code, 10) AS UNSIGNED)) FROM orders WHERE order_code LIKE 'ORD-2026-%'")
            max_order_num = cur.fetchone()[0] or 0
        except:
            # Fallback for different SQL dialects
            cur.execute("SELECT order_code FROM orders WHERE order_code LIKE 'ORD-2026-%' ORDER BY order_code DESC LIMIT 1")
            last_code = cur.fetchone()
            max_order_num = int(last_code[0].split('-')[-1]) if last_code else 0
        
        order_ids = []
        for i in range(50):
            order_num = max_order_num + i + 1
            order_code = f"ORD-2026-{order_num:03d}"
            cust_id = random.choice(cust_ids)
            wh_id = random.choice(wh_ids)
            
            # 70% completed, 20% shipping, 10% processing/pending
            rand = random.random()
            if rand < 0.7:
                status = "COMPLETED"
            elif rand < 0.9:
                status = "SHIPPING"
            else:
                status = random.choice(["PROCESSING", "PENDING"])
            
            weight = round(random.uniform(50, 800), 2)
            amount = round(random.uniform(800000, 12000000), 0)
            shipping = round(amount * 0.05, 0)
            
            days_ago = random.randint(0, 30)
            order_date = (datetime.now() - timedelta(days=days_ago)).strftime("%Y-%m-%d %H:%M:%S")
            
            hour_start = random.randint(8, 15)
            hour_end = hour_start + random.randint(2, 4)
            is_restricted = 1 if 16 <= hour_start <= 18 else 0
            
            cur.execute("""
                INSERT INTO orders (company_id, order_code, customer_id, warehouse_id, status,
                                  total_weight_kg, total_amount, shipping_fee, 
                                  time_window_start, time_window_end, is_urban_restricted, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (company_id, order_code, cust_id, wh_id, status, weight, amount, shipping,
                  f"{hour_start:02d}:00", f"{hour_end:02d}:00", is_restricted, order_date))
            
            order_id = cur.lastrowid
            order_ids.append(order_id)
            
            # Order items (2-5 products per order)
            num_items = random.randint(2, 5)
            selected_prods = random.sample(prod_ids, min(num_items, len(prod_ids)))
            
            for prod_id in selected_prods:
                cur.execute("""
                    INSERT INTO order_items (order_id, product_id, quantity, unit_price)
                    VALUES (?, ?, ?, ?)
                """, (order_id, prod_id, random.randint(10, 100), random.randint(50000, 500000)))
        
        # 2. Add more routes (30 more optimized routes)
        print("🗺️  Thêm 30 routes tối ưu...")
        try:
            cur.execute("SELECT MAX(CAST(SUBSTRING(route_code, 9) AS UNSIGNED)) FROM routes WHERE route_code LIKE 'RT-2026-%'")
            max_route_num = cur.fetchone()[0] or 1103
        except:
            cur.execute("SELECT route_code FROM routes WHERE route_code LIKE 'RT-2026-%' ORDER BY route_code DESC LIMIT 1")
            last_code = cur.fetchone()
            max_route_num = int(last_code[0].split('-')[-1]) if last_code else 1103
        
        for i in range(30):
            route_num = max_route_num + i + 1
            route_code = f"RT-2026-{route_num}"
            vehicle_id = random.choice(vehicle_ids)
            
            days_ago = random.randint(0, 30)
            route_date = (datetime.now() - timedelta(days=days_ago)).strftime("%Y-%m-%d")
            
            # Realistic distance (40-180km)
            baseline_dist = round(random.uniform(60, 200), 2)
            # AI saves 15-28%
            savings_pct = random.uniform(0.15, 0.28)
            total_dist = round(baseline_dist * (1 - savings_pct), 2)
            saved_dist = round(baseline_dist - total_dist, 2)
            
            # Time calculation (avg 30-40 km/h in city)
            avg_speed = random.uniform(30, 40)
            total_time = round(total_dist / avg_speed, 2)
            
            # Fuel calculation
            fuel_rate = random.uniform(10.5, 14.5)
            fuel_consumed = round((total_dist / 100) * fuel_rate, 2)
            baseline_fuel = round((baseline_dist / 100) * fuel_rate, 2)
            fuel_saved = round(baseline_fuel - fuel_consumed, 2)
            
            # CO2 calculation (2.68kg per liter diesel)
            co2_emission = round(fuel_consumed * 2.68, 2)
            baseline_co2 = round(baseline_fuel * 2.68, 2)
            saved_co2 = round(baseline_co2 - co2_emission, 2)
            
            # Cost calculation
            fuel_price = 23500  # VND per liter
            operational_cost_per_km = 3800
            
            fuel_cost = fuel_consumed * fuel_price
            maintenance_cost = total_dist * operational_cost_per_km
            total_cost = round(fuel_cost + maintenance_cost, 0)
            
            baseline_fuel_cost = baseline_fuel * fuel_price
            baseline_maintenance = baseline_dist * operational_cost_per_km
            baseline_cost = round(baseline_fuel_cost + baseline_maintenance, 0)
            saved_cost = round(baseline_cost - total_cost, 0)
            
            cur.execute("""
                INSERT INTO routes (company_id, route_code, vehicle_id, route_date, status,
                                  total_distance_km, baseline_distance_km, saved_distance_km,
                                  total_time_hours, fuel_consumed_liters, fuel_saved_liters,
                                  co2_emission_kg, saved_co2_kg, total_cost_vnd, saved_cost_vnd, is_optimized)
                VALUES (?, ?, ?, ?, 'Completed', ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
            """, (company_id, route_code, vehicle_id, route_date, 
                  total_dist, baseline_dist, saved_dist, total_time,
                  fuel_consumed, fuel_saved, co2_emission, saved_co2,
                  total_cost, saved_cost))
            
            route_id = cur.lastrowid
            
            # Route stops (3-7 stops per route)
            num_stops = random.randint(3, 7)
            selected_orders = random.sample(order_ids, min(num_stops, len(order_ids)))
            
            for stop_seq, ord_id in enumerate(selected_orders, 1):
                # Random location in HCM area
                lat = round(10.7 + random.uniform(0, 0.18), 6)
                lng = round(106.6 + random.uniform(0, 0.18), 6)
                
                # Time progression
                hour = 8 + (stop_seq - 1)
                arrival_min = random.randint(0, 59)
                departure_min = random.randint(0, 59)
                
                cur.execute("""
                    INSERT INTO route_stops (route_id, order_id, stop_sequence, 
                                           arrival_time, departure_time, lat, lng, address)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, (route_id, ord_id, stop_seq,
                      f"{hour:02d}:{arrival_min:02d}",
                      f"{hour:02d}:{departure_min:02d}",
                      lat, lng, f"Điểm giao hàng #{stop_seq}"))
        
        # 3. Add more forecasts (extend to 60 days for all products)
        print("📈 Thêm forecasts 60 ngày cho tất cả products...")
        
        # Clear old forecasts
        cur.execute("DELETE FROM forecasts")
        
        base_date = datetime.now()
        for prod_id in prod_ids:
            # Base demand varies by product
            base_demand = random.randint(150, 600)
            
            for day_offset in range(60):
                forecast_date = (base_date + timedelta(days=day_offset)).strftime("%Y-%m-%d")
                
                # Add trend, seasonality, and randomness
                trend = day_offset * random.uniform(1.5, 3.5)
                seasonality = int(80 * random.uniform(-1, 1))
                noise = random.randint(-30, 30)
                
                predicted = max(80, int(base_demand + trend + seasonality + noise))
                
                # Actual demand only for past 7 days
                if day_offset < 7:
                    actual = predicted + random.randint(-25, 25)
                else:
                    actual = None
                
                confidence_lower = int(predicted * 0.82)
                confidence_upper = int(predicted * 1.18)
                
                safety_stock = int(predicted * 0.35)
                reorder_point = int(predicted * 1.6)
                accuracy = round(random.uniform(91.5, 96.8), 1)
                
                cur.execute("""
                    INSERT INTO forecasts (product_id, forecast_date, predicted_demand, actual_demand,
                                         confidence_lower, confidence_upper, horizon_days,
                                         safety_stock, reorder_point, accuracy_pct, model_name)
                    VALUES (?, ?, ?, ?, ?, ?, 60, ?, ?, ?, 'LightGBM + Prophet Hybrid')
                """, (prod_id, forecast_date, predicted, actual, confidence_lower, confidence_upper,
                      safety_stock, reorder_point, accuracy))
        
        # 4. Add more expenses (last 60 days)
        print("💰 Thêm expenses 60 ngày...")
        categories = [
            ("fuel", 1500000, 7000000),
            ("labor", 2500000, 12000000),
            ("storage", 800000, 4500000),
            ("maintenance", 400000, 2800000),
            ("carbon_tax", 150000, 900000),
        ]
        
        for day_offset in range(60):
            expense_date = (datetime.now() - timedelta(days=day_offset)).strftime("%Y-%m-%d")
            
            for category, min_amount, max_amount in categories:
                # 70% chance of having expense on any given day
                if random.random() < 0.7:
                    amount = round(random.uniform(min_amount, max_amount), 0)
                    
                    notes = {
                        "fuel": f"Chi phí nhiên liệu ngày {expense_date}",
                        "labor": f"Lương tài xế và nhân viên kho {expense_date}",
                        "storage": f"Chi phí thuê kho và bảo quản {expense_date}",
                        "maintenance": f"Bảo dưỡng xe và sửa chữa {expense_date}",
                        "carbon_tax": f"Thuế carbon và phí môi trường {expense_date}",
                    }
                    
                    cur.execute("""
                        INSERT INTO expenses (company_id, category, amount_vnd, expense_date, note)
                        VALUES (?, ?, ?, ?, ?)
                    """, (company_id, category, amount, expense_date, notes[category]))
        
        # 5. Add more notifications
        print("🔔 Thêm notifications...")
        notifications = [
            ("Tối ưu tuyến đường thành công", 
             "RT-2026-1104 tiết kiệm 32.5km và giảm 87kg CO2 so với baseline", "success", 0),
            ("Cảnh báo tồn kho thấp", 
             "Sản phẩm SKU-003 (Mì Gói) dưới safety stock tại Kho Quận 7", "warning", 0),
            ("Dự báo nhu cầu tăng cao", 
             "AI dự báo nhu cầu SKU-005 (Sữa) tăng 35% trong 7 ngày tới", "info", 0),
            ("Xe cần bảo dưỡng định kỳ",
             "Xe 51C-892.45 đã chạy 18,500km, đề xuất bảo dưỡng trong 3 ngày", "warning", 0),
            ("ESG Report tháng này",
             "Công ty đã giảm 2.8 tấn CO2 so với tháng trước (-22%)", "success", 0),
            ("Đơn hàng mới chờ xử lý",
             "5 đơn hàng mới từ khách hàng VIP cần phân công giao hàng", "info", 0),
            ("Tiết kiệm chi phí đáng kể",
             "Tháng này tiết kiệm 45.2 triệu VNĐ nhờ tối ưu AI", "success", 0),
        ]
        
        for title, message, notif_type, is_read in notifications:
            cur.execute("""
                INSERT INTO notifications (user_id, title, message, type, is_read)
                VALUES (?, ?, ?, ?, ?)
            """, (user_id, title, message, notif_type, is_read))
        
        # 6. Add AI conversation sample
        print("💬 Thêm AI conversation mẫu...")
        cur.execute("""
            INSERT INTO ai_conversations (user_id, title)
            VALUES (?, 'Hỏi về tối ưu tuyến đường và dự báo nhu cầu')
        """, (user_id,))
        conv_id = cur.lastrowid
        
        messages = [
            ("user", None, "Cho tôi biết tuyến đường nào tiết kiệm nhất tuần này?", None),
            ("assistant", "Route Optimizer", 
             "Dựa trên dữ liệu tuần này, tuyến RT-2026-1102 là tối ưu nhất với các chỉ số:\n" +
             "- Tiết kiệm: 68.5km (-25.2%)\n" +
             "- Giảm CO2: 7.48kg\n" +
             "- Tiết kiệm chi phí: 2.85 triệu VNĐ\n\n" +
             "Tuyến này phục vụ 5 khách hàng ở Q1, Q3, Q5 với tổng 450kg hàng hóa.",
             "Analyzed 8 routes, calculated savings using CVRPTW algorithm"),
            ("user", None, "Dự báo nhu cầu sản phẩm SKU-001 như thế nào?", None),
            ("assistant", "Demand Forecaster",
             "Dự báo nhu cầu SKU-001 (Nước Ngọt) cho 30 ngày tới:\n" +
             "- Nhu cầu trung bình: 385 thùng/ngày\n" +
             "- Xu hướng: Tăng 2.5% mỗi tuần\n" +
             "- Safety stock đề xuất: 135 thùng\n" +
             "- Reorder point: 616 thùng\n" +
             "- Độ chính xác: 94.2%\n\n" +
             "Khuyến nghị: Nhập thêm 3,000 thùng trong 5 ngày tới để tránh hết hàng.",
             "Used LightGBM + Prophet model, trained on 90 days historical data"),
        ]
        
        for sender, agent, content, reasoning in messages:
            cur.execute("""
                INSERT INTO ai_messages (conversation_id, sender, agent_name, content, reasoning_trace)
                VALUES (?, ?, ?, ?, ?)
            """, (conv_id, sender, agent, content, reasoning))
        
        # 7. Add carbon emissions records
        print("🌱 Thêm carbon emissions records...")
        cur.execute("SELECT id, co2_emission_kg, fuel_consumed_liters, route_date FROM routes ORDER BY id DESC LIMIT 20")
        for r in cur.fetchall():
            route_id, co2_kg, fuel_liters, route_date = r[0], r[1], r[2], r[3]
            cur.execute("""
                INSERT INTO carbon_emissions (route_id, co2_kg, fuel_liters, calculation_date, standard)
                VALUES (?, ?, ?, ?, 'GHG Protocol Scope 1 + ISO 14064')
            """, (route_id, co2_kg, fuel_liters, route_date))
        
        # 8. Update inventory transactions
        print("📦 Thêm inventory transactions...")
        for _ in range(100):
            prod_id = random.choice(prod_ids)
            wh_id = random.choice(wh_ids)
            trans_type = random.choice(["IN", "OUT", "OUT", "OUT", "TRANSFER", "ADJUST"])
            quantity = random.randint(10, 200)
            
            if trans_type == "OUT":
                quantity = -quantity
            elif trans_type == "ADJUST":
                quantity = random.randint(-50, 50)
            
            days_ago = random.randint(0, 30)
            created_at = (datetime.now() - timedelta(days=days_ago)).strftime("%Y-%m-%d %H:%M:%S")
            
            cur.execute("""
                INSERT INTO inventory_transactions (product_id, warehouse_id, transaction_type, 
                                                   quantity, reference_code, note, created_at)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (prod_id, wh_id, trans_type, abs(quantity), 
                  f"TXN-{random.randint(10000, 99999)}", 
                  f"Giao dịch {trans_type}", created_at))
        
        conn.commit()
        
        print("\n✅ Đã thêm dữ liệu bổ sung thành công!")
        print("   - 50 orders mới")
        print("   - 30 routes tối ưu mới")
        print(f"   - {len(prod_ids) * 60} forecasts (60 ngày × {len(prod_ids)} products)")
        print("   - ~210 expenses (60 ngày × 5 categories)")
        print("   - 7 notifications mới")
        print("   - 1 AI conversation với 4 messages")
        print("   - 20 carbon emissions records")
        print("   - 100 inventory transactions")


if __name__ == "__main__":
    print("🚀 EcoLogix AI - Add More Realistic Data")
    print("=" * 60)
    add_more_data()
    print("\n🎉 Hoàn tất! Database đã có dữ liệu phong phú cho demo!")
