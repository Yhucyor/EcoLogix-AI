"""
EcoLogix AI - Comprehensive Judge Demo Data Enrichment Script
Bổ sung dữ liệu vận hành phong phú, thực tế và đồng bộ 100% lên TiDB Cloud & SQLite cục bộ
để Ban Giám Khảo có thể thử nghiệm mọi tính năng, bộ lọc, thuật toán VRP, LightGBM, Đề xuất AI,
Sàn ghép chuyến B2B và Vận tải quốc tế nhiều lần liên tục.
"""
import json
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from backend.database.connection import get_db, is_tidb_enabled, rows_to_dicts


def enrich_demo_database(company_id: int = 1):
    with get_db() as conn:
        cur = conn.cursor()

        def q_rows(sql, params=()):
            cur.execute(sql, params)
            return rows_to_dicts(cur.fetchall())

        def q_ins(sql, params=()):
            cur.execute(sql, params)
            return cur.lastrowid

        def q_upd(sql, params=()):
            cur.execute(sql, params)
            return cur.rowcount

        engine_label = "TiDB Cloud Serverless" if is_tidb_enabled() else "SQLite Local"
        print(f"🚀 Bắt đầu làm giàu dữ liệu Demo cho company_id={company_id} trên [{engine_label}]...")

        # 1. Đảm bảo có đủ 4 kho hàng
        warehouses = q_rows("SELECT id, name, code FROM warehouses WHERE company_id = ? ORDER BY id ASC;", (company_id,))
        if not warehouses:
            print("⚠️ Chưa có kho hàng cho company_id=1, vui lòng chạy seed_all() trước.")
            return
        wh_ids = [int(w["id"]) for w in warehouses]

        # 2. Bổ sung Nhà cung cấp (Suppliers) lên 8 đơn vị
        extra_suppliers = [
            (company_id, "Công Ty CP Sữa & Dinh Dưỡng Xanh Việt Nam", "02838112233", "contact@greendairy.vn", "KCN Mỹ Phước 3, Bến Cát, Bình Dương", "Sữa tươi tiệt trùng, Sữa hạt dinh dưỡng", 18500000.0),
            (company_id, "Tập Đoàn Hóa Mỹ Phẩm Sinh Học EcoCare", "02839445566", "sales@ecocare.com.vn", "KCN Hiệp Phước, Nhà Bè, TP.HCM", "Bột giặt sinh học, Nước rửa chén, Khăn giấy", 12400000.0),
            (company_id, "Nhà Máy Chế Biến Thực Phẩm & Gia Vị Á Châu", "02513889900", "order@asiafood.vn", "KCN Amata, TP. Biên Hòa, Đồng Nai", "Mì ăn liền, Nước tương, Tương ớt, Gia vị", 27900000.0),
            (company_id, "Tổng Công Ty Nông Sản & Gạo Hữu Cơ ĐBSCL", "02837665544", "export@mekongrice.vn", "Quận 7, TP. Hồ Chí Minh", "Gạo ST25 hữu cơ, Ngũ cốc nguyên cám", 9200000.0),
            (company_id, "Công Ty TNHH Nước Giải Khát & Trà Thảo Mộc Nam Việt", "02743998877", "b2b@namvietbev.vn", "KCN VSIP 1, Thuận An, Bình Dương", "Nước ngọt, Trà Ô Long, Nước khoáng bù điện giải", 15600000.0),
        ]
        existing_sup_names = {r["name"] for r in q_rows("SELECT name FROM suppliers WHERE company_id = ?;", (company_id,))}
        for s in extra_suppliers:
            if s[1] not in existing_sup_names:
                q_ins(
                    """INSERT INTO suppliers (company_id, name, phone, email, address, products_supplied, debt_vnd)
                       VALUES (?, ?, ?, ?, ?, ?, ?);""",
                    s,
                )

        # 3. Bổ sung Danh mục Sản phẩm đang kinh doanh lên 10 SKU (SKU-001 -> SKU-010)
        extra_products = [
            (company_id, "SKU-007", "Trà Ô Long Không Đường 450ml (Thùng 24 Chai)", "Đồ uống", "Thùng", 195000.0, 11.4, 50, 380),
            (company_id, "SKU-008", "Nước Tương Đậu Nành Lên Men Tự Nhiên (Thùng 12 Chai)", "Gia vị", "Thùng", 230000.0, 9.2, 40, 300),
            (company_id, "SKU-009", "Khăn Giấy Lụa Sinh Học Không Tẩy Trắng (Kiện 30 Gói)", "Hóa mỹ phẩm", "Kiện", 310000.0, 6.5, 45, 320),
            (company_id, "SKU-010", "Bánh Quy Lúa Mạch Nguyên Cám Ít Đường (Thùng 20 Hộp)", "Thực phẩm khô", "Thùng", 460000.0, 7.5, 35, 260),
        ]
        existing_skus = {r["sku"] for r in q_rows("SELECT sku FROM products WHERE company_id = ?;", (company_id,))}
        for p in extra_products:
            if p[1] not in existing_skus:
                q_ins(
                    """INSERT INTO products (company_id, sku, name, category, unit, unit_price, weight_kg, min_stock, max_stock)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);""",
                    p,
                )

        products = q_rows("SELECT * FROM products WHERE company_id = ? ORDER BY id ASC;", (company_id,))
        existing_inv_pairs = {(int(r["warehouse_id"]), int(r["product_id"])) for r in q_rows("SELECT warehouse_id, product_id FROM inventory;")}

        rng = random.Random(20261130)
        inv_to_add = []
        tx_to_add = []
        for idx_p, p in enumerate(products):
            pid = int(p["id"])
            min_st = int(p["min_stock"] or 45)
            for idx_w, wid in enumerate(wh_ids):
                if (wid, pid) not in existing_inv_pairs:
                    safety = max(25, int(min_st * 0.75))
                    reorder = max(45, int(min_st * 1.25))
                    is_low_slot = (idx_p in (0, 2, 6, 8) and idx_w == 1)
                    target_qty = max(12, safety - rng.randint(5, 18)) if is_low_slot else rng.randint(reorder + 25, reorder + 190)
                    inv_to_add.append((wid, pid, target_qty, safety, reorder))
                    tx_to_add.append((pid, wid, target_qty, f"PO-INIT-{p['sku']}-W{wid}", f"Nhập bổ sung định kỳ {p['name']}"))

        if inv_to_add:
            cur.executemany(
                "INSERT INTO inventory (warehouse_id, product_id, quantity, safety_stock, reorder_point) VALUES (?, ?, ?, ?, ?);",
                inv_to_add,
            )
            cur.executemany(
                "INSERT INTO inventory_transactions (product_id, warehouse_id, transaction_type, quantity, reference_code, note) VALUES (?, ?, 'IN', ?, ?, ?);",
                tx_to_add,
            )

        # 4. Bổ sung Khách hàng B2B lên 24 đại lý/siêu thị phủ khắp TP.HCM, Bình Dương, Đồng Nai
        extra_customers = [
            (company_id, "Siêu Thị Co.opMart Xa Lộ Hà Nội", "0903112233", "coop.xlhn@retail.vn", "191 Quang Trung, Hiệp Phú", "TP. Thủ Đức", "TP.HCM", 10.8482, 106.7745, "VIP", 186000000.0),
            (company_id, "Chuỗi Bách Hóa Xanh Nguyễn Duy Trinh", "0908223344", "bhx.q2@retail.vn", "412 Nguyễn Duy Trinh, Bình Trưng Đông", "TP. Thủ Đức", "TP.HCM", 10.7894, 106.7689, "VIP", 154000000.0),
            (company_id, "Trung Tâm Phân Phối Mega Market An Phú", "0913445566", "mm.anphu@mega.vn", "Khu B, KĐT Mới An Phú - An Khánh", "TP. Thủ Đức", "TP.HCM", 10.8012, 106.7428, "VIP", 295000000.0),
            (company_id, "Đại Lý Tổng Hợp Chợ Lớn Bình Tây", "0918556677", "cholon.agency@gmail.com", "58 Tháp Mười, Phường 2", "Quận 6", "TP.HCM", 10.7495, 106.6512, "VIP", 142000000.0),
            (company_id, "Siêu Thị Lotte Mart Nam Sài Gòn", "0909667788", "lottemart.q7@lotte.vn", "469 Nguyễn Hữu Thọ, Tân Hưng", "Quận 7", "TP.HCM", 10.7412, 106.7018, "VIP", 238000000.0),
            (company_id, "Bách Hóa Tiêu Dùng Phan Xích Long", "0932778899", "pxl.mart@gmail.com", "182 Phan Xích Long, Phường 2", "Quận Phú Nhuận", "TP.HCM", 10.7996, 106.6882, "Standard", 74500000.0),
            (company_id, "Đại Lý Nước Giải Khát & Thực Phẩm Cộng Hòa", "0938889900", "conghoa.fmcg@gmail.com", "310 Cộng Hòa, Phường 13", "Quận Tân Bình", "TP.HCM", 10.8025, 106.6435, "Standard", 89000000.0),
            (company_id, "Cửa Hàng Tiện Lợi WinMart+ Điện Biên Phủ", "0945990011", "winmart.bt@masan.vn", "512 Điện Biên Phủ, Phường 25", "Quận Bình Thạnh", "TP.HCM", 10.8018, 106.7185, "Standard", 68200000.0),
            (company_id, "Trung Tâm Thương Mại Aeon Mall Bình Dương", "0962123456", "aeon.bd@aeon.com.vn", "Số 1 Đại lộ Bình Dương, Thuận Giao", "TP. Thuận An", "Bình Dương", 10.9325, 106.7128, "VIP", 264000000.0),
            (company_id, "Nhà Phân Phối FMCG Khu Công Nghiệp Sóng Thần", "0973234567", "songthan.dist@gmail.com", "Đại lộ Độc Lập, KCN Sóng Thần 1", "TP. Dĩ An", "Bình Dương", 10.8965, 106.7485, "VIP", 172000000.0),
            (company_id, "Đại Lý Bách Hóa Phú Cường Thủ Dầu Một", "0984345678", "phucuong.tdm@gmail.com", "215 Cách Mạng Tháng 8, Phú Cường", "TP. Thủ Dầu Một", "Bình Dương", 10.9805, 106.6518, "Standard", 93500000.0),
            (company_id, "Siêu Thị GO! Big C Tân Hiệp Biên Hòa", "0919456789", "go.bienhoa@central.vn", "1135 Nguyễn Ái Quốc, Khu phố 2, Tân Hiệp", "TP. Biên Hòa", "Đồng Nai", 10.9572, 106.8485, "VIP", 215000000.0),
            (company_id, "Tổng Đại Lý Hàng Tiêu Dùng Long Thành", "0939567890", "longthanh.fmcg@gmail.com", "88 Lê Duẩn, Thị trấn Long Thành", "Huyện Long Thành", "Đồng Nai", 10.7905, 106.9512, "Standard", 104000000.0),
            (company_id, "Chuỗi Cửa Hàng Bách Hóa KCN Nhơn Trạch", "0907678901", "nhontrach.supply@gmail.com", "Đường Tôn Đức Thắng, Hiệp Phước", "Huyện Nhơn Trạch", "Đồng Nai", 10.7385, 106.9125, "Standard", 81500000.0),
        ]
        existing_cust_names = {r["name"] for r in q_rows("SELECT name FROM customers WHERE company_id = ?;", (company_id,))}
        cust_to_add = [c for c in extra_customers if c[1] not in existing_cust_names]
        if cust_to_add:
            cur.executemany(
                """INSERT INTO customers (company_id, name, phone, email, address, district, province, lat, lng, customer_tier, total_spent)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);""",
                cust_to_add,
            )

        customers = q_rows("SELECT * FROM customers WHERE company_id = ? ORDER BY id ASC;", (company_id,))

        # 5. Bổ sung Đội xe vận tải (Vehicles) lên 8 xe
        extra_vehicles = [
            (company_id, "50E-288.99", "Xe Tải Điện VinFast-JAC Green EV #2", "Xe tải điện nội đô", 1400.0, "Electric", 0.0, 1900.0, "Available"),
            (company_id, "51D-668.12", "Xe Tải Hino 300 Series Euro-5 (2.5T)", "Tải trung liên tỉnh", 2500.0, "Diesel", 13.0, 4200.0, "Available"),
            (company_id, "60C-445.80", "Xe Tải Isuzu QKR270 Thùng Kín (1.9T)", "Tải nhẹ liên tỉnh", 1900.0, "Diesel", 11.8, 3750.0, "Available"),
        ]
        existing_plates = {r["plate_number"] for r in q_rows("SELECT plate_number FROM vehicles WHERE company_id = ?;", (company_id,))}
        veh_to_add = [v for v in extra_vehicles if v[1] not in existing_plates]
        if veh_to_add:
            cur.executemany(
                """INSERT INTO vehicles (company_id, plate_number, vehicle_name, vehicle_type, max_load_kg, fuel_type, fuel_consumption_per_100km, operational_cost_per_km, status)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);""",
                veh_to_add,
            )

        # 6. Bổ sung Đơn hàng (Orders) & Chi tiết đơn hàng (Order Items)
        existing_order_codes = {r["order_code"] for r in q_rows("SELECT order_code FROM orders WHERE company_id = ?;", (company_id,))}
        urban_districts = {"Quận 1", "Quận 3", "Quận 5", "Quận 6", "Quận 7", "Quận Phú Nhuận", "Quận Tân Bình", "Quận Bình Thạnh"}

        time_windows = [
            ("08:00", "11:00", 0),
            ("08:30", "11:30", 0),
            ("09:00", "12:00", 0),
            ("13:00", "16:00", 0),
            ("13:30", "16:30", 0),
            ("15:30", "18:00", 1),
            ("16:00", "18:30", 1),
        ]

        new_orders_spec = (
            [("PENDING", f"2026-11-{rng.randint(25, 29):02d} {rng.randint(7, 15):02d}:{rng.randint(10, 55):02d}:00") for _ in range(28)]
            + [("PROCESSING", f"2026-11-{rng.randint(24, 29):02d} {rng.randint(8, 16):02d}:{rng.randint(10, 55):02d}:00") for _ in range(12)]
            + [("SHIPPING", f"2026-11-{rng.randint(20, 28):02d} {rng.randint(8, 16):02d}:{rng.randint(10, 55):02d}:00") for _ in range(8)]
            + [("COMPLETED", f"2026-10-{rng.randint(1, 30):02d} {rng.randint(8, 17):02d}:{rng.randint(10, 55):02d}:00") for _ in range(12)]
            + [("COMPLETED", f"2026-11-{rng.randint(1, 24):02d} {rng.randint(8, 17):02d}:{rng.randint(10, 55):02d}:00") for _ in range(8)]
            + [("CANCELLED", f"2026-11-{rng.randint(5, 22):02d} {rng.randint(9, 17):02d}:00:00") for _ in range(4)]
        )

        basket_bundles = [
            [0, 2, 6],
            [1, 2, 7],
            [1, 5, 7],
            [0, 3, 9],
            [4, 8],
            [2, 5, 7, 9],
            [0, 3, 6],
        ]

        orders_to_insert = []
        items_by_ocode = {}
        for idx_ord, (status_val, created_ts) in enumerate(new_orders_spec, start=101):
            ocode = f"ORD-2026-{idx_ord:03d}"
            if ocode in existing_order_codes:
                continue
            cust = customers[(idx_ord * 3) % len(customers)]
            if cust["province"] == "Bình Dương" and len(wh_ids) > 1:
                wid = wh_ids[1]
            elif cust["province"] == "Đồng Nai" and len(wh_ids) > 3:
                wid = wh_ids[3]
            elif cust["district"] in ("Quận 7", "Quận 6") and len(wh_ids) > 2:
                wid = wh_ids[2]
            else:
                wid = wh_ids[0]

            tw_s, tw_e, is_curfew_tw = time_windows[idx_ord % len(time_windows)]
            is_urban = 1 if (cust["district"] in urban_districts and (is_curfew_tw or idx_ord % 3 == 0)) else 0

            bundle_indices = basket_bundles[idx_ord % len(basket_bundles)]
            chosen_prods = [products[i % len(products)] for i in bundle_indices]

            total_w = 0.0
            total_amt = 0.0
            line_items = []
            for p in chosen_prods:
                qty = rng.randint(5, 14) if status_val in ("PENDING", "PROCESSING") else rng.randint(10, 28)
                u_price = float(p["unit_price"])
                w_kg = float(p["weight_kg"])
                total_w += qty * w_kg
                total_amt += qty * u_price
                line_items.append((int(p["id"]), qty, u_price))

            ship_fee = 180000.0 if cust["province"] == "TP.HCM" else (240000.0 if cust["province"] == "Bình Dương" else 280000.0)
            total_amt += ship_fee

            orders_to_insert.append((
                company_id,
                ocode,
                int(cust["id"]),
                wid,
                status_val,
                round(total_w, 1),
                round(total_amt, 0),
                ship_fee,
                tw_s,
                tw_e,
                is_urban,
                created_ts,
            ))
            items_by_ocode[ocode] = line_items

        if orders_to_insert:
            cur.executemany(
                """INSERT INTO orders (company_id, order_code, customer_id, warehouse_id, status, total_weight_kg, total_amount, shipping_fee, time_window_start, time_window_end, is_urban_restricted, created_at)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);""",
                orders_to_insert,
            )
            ocode_to_id = {r["order_code"]: int(r["id"]) for r in q_rows("SELECT id, order_code FROM orders WHERE company_id = ?;", (company_id,))}
            all_order_items = []
            for ocode, l_items in items_by_ocode.items():
                oid = ocode_to_id.get(ocode)
                if oid:
                    for pid, qty, u_price in l_items:
                        all_order_items.append((oid, pid, qty, u_price))
            if all_order_items:
                cur.executemany(
                    "INSERT INTO order_items (order_id, product_id, quantity, unit_price) VALUES (?, ?, ?, ?);",
                    all_order_items,
                )

        pending_cnt = int(q_rows("SELECT COUNT(*) as c FROM orders WHERE company_id = ? AND status = 'PENDING';", (company_id,))[0]["c"])
        if pending_cnt < 15:
            q_upd(
                "UPDATE orders SET status = 'PENDING' WHERE company_id = ? AND order_code IN ('ORD-2026-001','ORD-2026-002','ORD-2026-003','ORD-2026-004','ORD-2026-005','ORD-2026-006','ORD-2026-007','ORD-2026-008');",
                (company_id,),
            )

        # CHUẨN HÓA DỮ LIỆU CA QUAY VIDEO DEMO (BƯỚC 2 -> BƯỚC 6 TRONG KỊCH BẢN)
        # 1) Xóa ORD-DEMO-001 nếu đã tạo từ lần quay thử trước
        q_upd("DELETE FROM order_items WHERE order_id IN (SELECT id FROM orders WHERE order_code = 'ORD-DEMO-001');")
        q_upd("DELETE FROM orders WHERE order_code = 'ORD-DEMO-001';")
        # 2) Đặt tồn kho SKU-003 tại Kho Tổng EcoLogix Thủ Đức Hub (warehouse_id=wh_ids[0]) đúng 280 thùng
        sku3_rows = q_rows("SELECT id FROM products WHERE company_id = ? AND sku = 'SKU-003';", (company_id,))
        if sku3_rows:
            q_upd("UPDATE inventory SET quantity = 280 WHERE warehouse_id = ? AND product_id = ?;", (wh_ids[0], int(sku3_rows[0]["id"])))
        # 3) Đảm bảo 3 đơn ORD-2026-013, ORD-2026-017, ORD-2026-024 luôn ở trạng thái PENDING để tích chọn ở Bước 4
        q_upd(
            "UPDATE orders SET status = 'PENDING' WHERE company_id = ? AND order_code IN ('ORD-2026-013', 'ORD-2026-017', 'ORD-2026-024');",
            (company_id,),
        )
        # 4) Đảm bảo xe 51C-892.45 ở trạng thái Available và chuyến ghép DEMO-CL-TRIP-03 + DEMO-CL-REQ-03 sẵn sàng ở Bước 6
        q_upd("UPDATE vehicles SET status = 'Available' WHERE company_id = ? AND plate_number = '51C-892.45';", (company_id,))
        q_upd("DELETE FROM coload_matches WHERE request_id IN (SELECT id FROM coload_requests WHERE request_code = 'DEMO-CL-REQ-03');")
        q_upd("UPDATE coload_listings SET status = 'OPEN', available_load_kg = 1500 WHERE listing_code = 'DEMO-CL-TRIP-03';")
        q_upd("UPDATE coload_requests SET status = 'WAITING_MATCH', matched_listing_id = NULL WHERE request_code = 'DEMO-CL-REQ-03';")

        # 7. Bổ sung Sàn Ghép Chuyến B2B (coload_listings, coload_requests, coload_matches)
        vehicles_all = q_rows("SELECT * FROM vehicles WHERE company_id = ? ORDER BY id ASC;", (company_id,))
        v0_id = int(vehicles_all[0]["id"]) if vehicles_all else None
        v1_id = int(vehicles_all[1]["id"]) if len(vehicles_all) > 1 else v0_id

        extra_listings = [
            ("CL-LST-2026-101", company_id, "Công Ty TNHH Phân Phối Hàng Tiêu Dùng Sài Gòn", v0_id, "50E-288.99", "Xe tải điện nội đô", "Electric", "BACKHAUL_EMPTY", "KCN Sóng Thần (Dĩ An, Bình Dương)", 10.8965, 106.7485, "Kho Tổng Thủ Đức (TP.HCM)", 10.8505, 106.7718, 1400.0, 1250.0, "13:00 - 17:00", 10500.0, 38.0, "OPEN"),
            ("CL-LST-2026-102", company_id, "Công Ty TNHH Phân Phối Hàng Tiêu Dùng Sài Gòn", v1_id, "51D-668.12", "Tải trung liên tỉnh", "Diesel", "PARTIAL_LOAD", "Kho Tổng Thủ Đức (TP.HCM)", 10.8505, 106.7718, "KCN Amata (TP. Biên Hòa, Đồng Nai)", 10.9572, 106.8485, 2500.0, 1600.0, "08:00 - 12:00", 11000.0, 35.0, "OPEN"),
            ("CL-LST-2026-103", company_id, "Công Ty TNHH Phân Phối Hàng Tiêu Dùng Sài Gòn", v0_id, "60C-445.80", "Tải nhẹ liên tỉnh", "Diesel", "BACKHAUL_EMPTY", "KCN Nhơn Trạch (Đồng Nai)", 10.7385, 106.9125, "Cảng Cát Lái / Quận 7 (TP.HCM)", 10.7412, 106.7018, 1900.0, 1750.0, "14:00 - 18:00", 11500.0, 40.0, "OPEN"),
            ("CL-LST-2026-104", company_id, "Công Ty TNHH Phân Phối Hàng Tiêu Dùng Sài Gòn", v1_id, "51C-889.12", "Tải nhẹ Thaco Towner", "Diesel", "PARTIAL_LOAD", "Kho Trung Chuyển Dĩ An (Bình Dương)", 10.9050, 106.7520, "Quận Tân Bình / Phú Nhuận (TP.HCM)", 10.8025, 106.6435, 1500.0, 950.0, "08:30 - 12:30", 10800.0, 32.0, "OPEN"),
        ]
        existing_lst_codes = {r["listing_code"] for r in q_rows("SELECT listing_code FROM coload_listings;")}
        lst_to_add = [lst for lst in extra_listings if lst[0] not in existing_lst_codes]
        if lst_to_add:
            cur.executemany(
                """INSERT INTO coload_listings (listing_code, company_id, host_company_name, vehicle_id, plate_number, vehicle_type, fuel_type, trip_mode, origin_name, origin_lat, origin_lng, dest_name, dest_lat, dest_lng, max_load_kg, available_load_kg, departure_window, rate_per_ton_km, discount_pct, status)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);""",
                lst_to_add,
            )

        extra_requests = [
            ("DEMO-REQ-101", None, "Công Ty CP Thực Phẩm Á Châu (Bình Dương)", "65 thùng Nước tương & Gia vị đóng kiện pallet chuẩn", 620.0, "KCN VSIP 1, Thuận An, Bình Dương", 10.9180, 106.7320, "Khu Công Nghệ Cao, TP. Thủ Đức", 10.8520, 106.7690, "13:30 - 16:30", 1450000.0, 890000.0, "WAITING_MATCH", None),
            ("DEMO-REQ-102", None, "Công Ty Bao Bì Sinh Thái Sài Gòn", "Kiện thùng carton FSC & Túi giấy phân hủy sinh học", 850.0, "KCN Tân Bình, TP.HCM", 10.8090, 106.6310, "KCN Amata, TP. Biên Hòa, Đồng Nai", 10.9510, 106.8420, "08:30 - 11:30", 2150000.0, 1380000.0, "WAITING_MATCH", None),
            ("DEMO-REQ-103", None, "Nhà Phân Phối Nông Sản Xanh Đồng Nai", "120 kiện Gạo ST25 & Ngũ cốc hút chân không", 1150.0, "Thị trấn Long Thành, Đồng Nai", 10.7850, 106.9420, "Lotte Mart Quận 7, TP.HCM", 10.7420, 106.7030, "14:30 - 17:30", 2680000.0, 1620000.0, "WAITING_MATCH", None),
            ("DEMO-REQ-104", None, "Công Ty TNHH Đồ Uống Thảo Mộc Nam Việt", "90 thùng Trà Ô Long & Nước khoáng đóng chai", 780.0, "KCN Sóng Thần 2, Dĩ An, Bình Dương", 10.9010, 106.7510, "Bình Thạnh / Phú Nhuận, TP.HCM", 10.8015, 106.7110, "09:00 - 12:00", 1680000.0, 1090000.0, "WAITING_MATCH", None),
            ("DEMO-REQ-105", None, "Hợp Tác Xã Nông Nghiệp Công Nghệ Cao Thủ Đức", "75 thùng Sữa hạt Organic & Bánh lúa mạch", 540.0, "Linh Trung, TP. Thủ Đức", 10.8650, 106.7610, "TP. Biên Hòa, Đồng Nai", 10.9480, 106.8350, "08:00 - 11:30", 1520000.0, 980000.0, "WAITING_MATCH", None),
        ]
        existing_req_codes = {r["request_code"] for r in q_rows("SELECT request_code FROM coload_requests;")}
        req_to_add = [rq for rq in extra_requests if rq[0] not in existing_req_codes]
        if req_to_add:
            cur.executemany(
                """INSERT INTO coload_requests (request_code, shipper_company_id, shipper_company_name, cargo_description, weight_kg, pickup_name, pickup_lat, pickup_lng, dropoff_name, dropoff_lat, dropoff_lng, time_window, standalone_cost_vnd, offered_coload_fee_vnd, status, matched_listing_id)
                   VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);""",
                req_to_add,
            )

        all_listings = q_rows("SELECT id, host_company_name FROM coload_listings ORDER BY id DESC;")
        all_requests = q_rows("SELECT id, shipper_company_name FROM coload_requests ORDER BY id DESC;")
        existing_match_rows = q_rows("SELECT match_code, request_id FROM coload_matches;")
        existing_match_codes = {r["match_code"] for r in existing_match_rows}
        existing_match_req_ids = {int(r["request_id"]) for r in existing_match_rows if r.get("request_id") is not None}
        free_requests = [r for r in all_requests if int(r["id"]) not in existing_match_req_ids]
        if all_listings and len(free_requests) >= 3:
            sample_matches = [
                ("CL-MTC-2026-001", all_listings[0]["id"], free_requests[0]["id"], "Công Ty TNHH Phân Phối Hàng Tiêu Dùng Sài Gòn", free_requests[0]["shipper_company_name"], 94.2, 2.4, 865000.0, 560000.0, 14.8, "CONFIRMED"),
                ("CL-MTC-2026-002", all_listings[min(1, len(all_listings) - 1)]["id"], free_requests[1]["id"], "Công Ty TNHH Phân Phối Hàng Tiêu Dùng Sài Gòn", free_requests[1]["shipper_company_name"], 91.6, 3.1, 1290000.0, 770000.0, 21.5, "CONFIRMED"),
                ("CL-MTC-2026-003", all_listings[min(2, len(all_listings) - 1)]["id"], free_requests[2]["id"], "Công Ty TNHH Phân Phối Hàng Tiêu Dùng Sài Gòn", free_requests[2]["shipper_company_name"], 88.9, 4.2, 1480000.0, 1060000.0, 28.4, "CONFIRMED"),
            ]
            mt_to_add = [mt for mt in sample_matches if mt[0] not in existing_match_codes]
            if mt_to_add:
                cur.executemany(
                    """INSERT INTO coload_matches (match_code, listing_id, request_id, host_company_name, shipper_company_name, match_score_pct, detour_distance_km, host_revenue_vnd, shipper_saved_vnd, co2_saved_kg, status)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);""",
                    mt_to_add,
                )

        # 8. Bổ sung Vận đơn Đa phương thức Quốc tế (international_shipments) lên 15 lô hàng
        hubs = q_rows("SELECT * FROM international_hubs ORDER BY id ASC;")
        if len(hubs) >= 6:
            h_ids = [int(h["id"]) for h in hubs]
            existing_ship_codes = {r["shipment_code"] for r in q_rows("SELECT shipment_code FROM international_shipments WHERE company_id = ?;", (company_id,))}
            extra_shipments = [
                (company_id, "INTL-2026-EU01", None, h_ids[0], h_ids[-1], "SEA_FCL", "CIF", "1006.30", 42.0, 66.0, 38500.0, 11450.0, 24.5, 9650.0, 1155.0, 192.5, 652.0, 11649.5, 291237500.0, 7694.4, 281450.0, "IN_TRANSIT"),
                (company_id, "INTL-2026-EU02", None, h_ids[1], h_ids[-2], "SEA_FCL", "DDP", "2103.90", 28.5, 45.0, 31200.0, 11200.0, 23.8, 6480.0, 936.0, 156.0, 434.0, 8006.0, 200150000.0, 5107.2, 189200.0, "IN_CUSTOMS"),
                (company_id, "INTL-2026-AS01", None, h_ids[0], h_ids[3 % len(h_ids)], "SEA_LCL", "FOB", "1902.30", 14.0, 24.0, 16800.0, 1420.0, 4.2, 1120.0, 504.0, 0.0, 0.0, 1624.0, 40600000.0, 318.1, 11650.0, "CLEARED"),
                (company_id, "INTL-2026-CN01", None, h_ids[2 % len(h_ids)], h_ids[4 % len(h_ids)], "RAIL_CROSS_BORDER", "DAP", "0901.21", 22.0, 38.0, 29400.0, 2350.0, 5.5, 2510.0, 882.0, 0.0, 0.0, 3392.0, 84800000.0, 1447.6, 29800.0, "IN_TRANSIT"),
                (company_id, "INTL-2026-KH01", None, h_ids[0], h_ids[5 % len(h_ids)], "ROAD_CROSS_BORDER", "DAP", "2202.10", 16.5, 28.0, 14200.0, 680.0, 2.1, 1050.0, 426.0, 0.0, 0.0, 1476.0, 36900000.0, 1032.2, 5840.0, "ARRIVED"),
                (company_id, "INTL-2026-JP01", None, h_ids[1], h_ids[6 % len(h_ids)], "AIR_CARGO", "CIF", "8471.30", 3.2, 12.0, 64000.0, 4320.0, 1.4, 7640.0, 1280.0, 320.0, 0.0, 9240.0, 231000000.0, 8322.0, 0.0, "DECLARATION_READY"),
                (company_id, "INTL-2026-KR01", None, h_ids[0], h_ids[7 % len(h_ids)], "SEA_FCL", "FOB", "2008.99", 34.0, 55.0, 27500.0, 3680.0, 9.2, 2520.0, 825.0, 0.0, 0.0, 3345.0, 83625000.0, 2001.9, 73200.0, "CLEARED"),
                (company_id, "INTL-2026-SG01", None, h_ids[0], h_ids[3 % len(h_ids)], "SEA_FCL", "CIF", "3402.20", 25.0, 42.0, 21800.0, 1380.0, 3.8, 1240.0, 654.0, 109.0, 0.0, 2003.0, 50075000.0, 552.0, 20200.0, "ARRIVED"),
            ]
            sh_to_add = [sh for sh in extra_shipments if sh[1] not in existing_ship_codes]
            if sh_to_add:
                cur.executemany(
                    """INSERT INTO international_shipments (company_id, shipment_code, order_id, origin_hub_id, destination_hub_id, transport_mode, incoterm, hs_code, cargo_weight_tons, cargo_volume_cbm, cargo_value_usd, distance_km, estimated_transit_days, freight_cost_usd, customs_duty_usd, insurance_usd, cbam_carbon_tax_usd, total_cost_usd, total_cost_vnd, co2_emission_kg, co2_saved_vs_air_kg, customs_status)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);""",
                    sh_to_add,
                )

        # 9. Bổ sung Lịch sử Đề xuất Sản phẩm & Đề xuất Hành động AI
        rec_cnt = int(q_rows("SELECT COUNT(*) as c FROM product_recommendations_log WHERE company_id = ?;", (company_id,))[0]["c"])
        if rec_cnt < 10 and customers and products:
            algos = ["CUSTOMER_AFFINITY", "MARKET_BASKET", "REGIONAL_TREND"]
            recs_to_add = []
            for i in range(15):
                c_rec = customers[i % len(customers)]
                p_rec = products[i % len(products)]
                recs_to_add.append((company_id, int(c_rec["id"]), int(p_rec["id"]), 15 + (i % 4) * 5, algos[i % 3], round(86.5 + (i % 10) * 1.1, 1)))
            cur.executemany(
                """INSERT INTO product_recommendations_log (company_id, customer_id, recommended_product_id, recommended_qty, algorithm_type, confidence_score, is_accepted)
                   VALUES (?, ?, ?, ?, ?, ?, 1);""",
                recs_to_add,
            )

        prop_cnt = int(q_rows("SELECT COUNT(*) as c FROM agent_proposals WHERE company_id = ?;", (company_id,))[0]["c"])
        if prop_cnt < 3:
            sample_proposals = [
                (
                    "PROP-2026-001", company_id, 1, "thread_demo_01", "run_demo_01", "CREATE_PO", "cand_po_01", "snap_2026_11", "APPROVED", 1, "2026-12-31 23:59:59",
                    "Đề xuất tạo Lệnh nhập kho PO 165 thùng SKU-001 (Nước Ngọt Giải Khát) vào Kho Trung Chuyển Dĩ An do tồn kho chạm ngưỡng Safety Stock.",
                    json.dumps({"sku": "SKU-001", "product_id": int(products[0]["id"]), "warehouse_id": wh_ids[min(1, len(wh_ids) - 1)], "quantity": 165}, ensure_ascii=False),
                    json.dumps({"approved_by": "Nguyễn Văn A", "status": "EXECUTED"}, ensure_ascii=False),
                    "req_demo_001",
                ),
                (
                    "PROP-2026-002", company_id, 1, "thread_demo_02", "run_demo_02", "DISPATCH_GREEN_VRP", "cand_vrp_02", "snap_2026_11", "PENDING", 1, "2026-12-31 23:59:59",
                    "Đề xuất điều phối Tuyến Green VRP Đa xe (Xe Điện VinFast EV + Xe Tải Hino Euro-5) cho 14 đơn hàng chờ giao, tiết kiệm 24.6% quãng đường & 18.4 kg CO2.",
                    json.dumps({"mode": "multi_vehicle", "algorithm": "auto", "order_count": 14, "saved_co2_kg": 18.4}, ensure_ascii=False),
                    "{}",
                    "req_demo_002",
                ),
                (
                    "PROP-2026-003", company_id, 1, "thread_demo_03", "run_demo_03", "IMPORT_NEW_ASSORTMENT", "cand_new_03", "snap_2026_11", "PENDING", 1, "2026-12-31 23:59:59",
                    "Đề xuất mở rộng danh mục nhập mới 80 thùng Sữa Hạt Dinh Dưỡng Organic (SKU-NEW-104, 93.9% AI Match) dựa trên 136 đơn hàng lịch sử.",
                    json.dumps({"candidate_sku": "SKU-NEW-104", "suggested_qty": 80, "expected_margin_pct": 26.2}, ensure_ascii=False),
                    "{}",
                    "req_demo_003",
                ),
            ]
            existing_prop_codes = {r["proposal_code"] for r in q_rows("SELECT proposal_code FROM agent_proposals;")}
            pr_to_add = [pr for pr in sample_proposals if pr[0] not in existing_prop_codes]
            if pr_to_add:
                cur.executemany(
                    """INSERT INTO agent_proposals (proposal_code, company_id, user_id, thread_id, run_id, proposal_type, candidate_id, snapshot_ref, status, version, expires_at, summary, payload_json, result_json, request_id)
                       VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);""",
                    pr_to_add,
                )

        conn.commit()

        status_breakdown = [(r["status"], r["c"]) for r in q_rows("SELECT status, COUNT(*) as c FROM orders WHERE company_id = ? GROUP BY status;", (company_id,))]
        total_orders = sum(c for _, c in status_breakdown)
        total_items = int(q_rows("SELECT COUNT(*) as c FROM order_items;")[0]["c"])
        total_cust = int(q_rows("SELECT COUNT(*) as c FROM customers WHERE company_id = ?;", (company_id,))[0]["c"])
        total_prod = int(q_rows("SELECT COUNT(*) as c FROM products WHERE company_id = ?;", (company_id,))[0]["c"])
        total_veh = int(q_rows("SELECT COUNT(*) as c FROM vehicles WHERE company_id = ?;", (company_id,))[0]["c"])
        total_intl = int(q_rows("SELECT COUNT(*) as c FROM international_shipments WHERE company_id = ?;", (company_id,))[0]["c"])
        total_coload_lst = int(q_rows("SELECT COUNT(*) as c FROM coload_listings;")[0]["c"])
        total_coload_req = int(q_rows("SELECT COUNT(*) as c FROM coload_requests;")[0]["c"])
        total_coload_mtc = int(q_rows("SELECT COUNT(*) as c FROM coload_matches;")[0]["c"])

        print(f"✅ Hoàn tất làm giàu dữ liệu trên [{engine_label}]!")
        print(f"   - Tổng đơn hàng (orders): {total_orders} đơn | Chi tiết: {status_breakdown}")
        print(f"   - Tổng dòng sản phẩm đơn hàng (order_items): {total_items}")
        print(f"   - Khách hàng B2B (customers): {total_cust} | Sản phẩm đang KD (products): {total_prod} | Đội xe (vehicles): {total_veh}")
        print(f"   - Vận đơn quốc tế (international_shipments): {total_intl}")
        print(f"   - Sàn ghép chuyến: {total_coload_lst} chuyến mở | {total_coload_req} yêu cầu hàng | {total_coload_mtc} cặp đã khớp")


if __name__ == "__main__":
    enrich_demo_database(company_id=1)
