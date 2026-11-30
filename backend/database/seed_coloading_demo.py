"""Seed coloading demo data for presentation step 6"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.connection import get_db

with get_db() as conn:
    cur = conn.cursor()
    
    # Lấy vehicle_id và company_id của xe 51C-892.45
    cur.execute("SELECT id, company_id FROM vehicles WHERE plate_number='51C-892.45'")
    veh = cur.fetchone()
    if not veh:
        print("❌ Xe 51C-892.45 không tồn tại. Chạy seed_all() trước.")
        sys.exit(1)
    
    vehicle_id = int(veh[0])
    company_id = int(veh[1])
    
    # Xóa data cũ nếu có
    cur.execute("DELETE FROM coload_matches WHERE listing_id IN (SELECT id FROM coload_listings WHERE plate_number='51C-892.45')")
    cur.execute("DELETE FROM coload_listings WHERE plate_number='51C-892.45'")
    cur.execute("DELETE FROM coload_requests WHERE request_code='REQ-VEGGIE-001'")
    
    # 1. Tạo LISTING: chuyến xe 51C-892.45 chiều về KCN Long Thành → KCN Sóng Thần, Dĩ An
    # Tải trọng xe 1.5T = 1500kg, đã chở đơn hàng chiều đi nên tải trống chiều về
    listing_id = cur.execute("""
        INSERT INTO coload_listings (
            listing_code, company_id, host_company_name,
            vehicle_id, plate_number, vehicle_type, fuel_type, trip_mode,
            origin_name, origin_lat, origin_lng,
            dest_name, dest_lat, dest_lng,
            max_load_kg, available_load_kg,
            departure_window, rate_per_ton_km, discount_pct, status
        ) VALUES (
            'LIST-51C-892-RET', ?, 'EcoLogix AI Logistics',
            ?, '51C-892.45', 'Xe Tải 1.5T', 'Diesel', 'RETURN_EMPTY',
            'KCN Long Thành (Đồng Nai)', 10.7850, 106.9420,
            'KCN Sóng Thần, Dĩ An (Bình Dương)', 10.9010, 106.7510,
            1500.0, 1500.0,
            '14:00-17:00', 8500.0, 40.0, 'OPEN'
        )
    """, (company_id, vehicle_id))
    listing_id = cur.lastrowid
    
    # 2. Tạo REQUEST: lô hàng Rau củ đóng thùng 1.400 kg của Nông sản Long Thành
    request_id = cur.execute("""
        INSERT INTO coload_requests (
            request_code, shipper_company_id, shipper_company_name,
            cargo_description, weight_kg,
            pickup_name, pickup_lat, pickup_lng,
            dropoff_name, dropoff_lat, dropoff_lng,
            time_window,
            standalone_cost_vnd, offered_coload_fee_vnd,
            status, matched_listing_id
        ) VALUES (
            'REQ-VEGGIE-001', NULL, 'Nông Sản Long Thành',
            'Rau củ đóng thùng', 1400.0,
            'KCN Long Thành, Đồng Nai', 10.7850, 106.9420,
            'KCN Sóng Thần, Dĩ An, Bình Dương', 10.9010, 106.7510,
            '14:30-17:30',
            1200000.0, 780000.0,
            'WAITING_MATCH', NULL
        )
    """, ())
    request_id = cur.lastrowid
    
    # 3. Tạo MATCH giữa listing và request
    # Tính toán số liệu:
    # - Detour: đi vòng thêm 4.96 km (so với tuyến thẳng)
    # - Host revenue: 780.000đ (phí mà host nhận được)
    # - Shipper saved: 385.000đ = 1.200.000 - (780.000 + phí dịch vụ 35.000)
    # - CO2 saved: 7.49 kg (tránh phải thuê xe riêng chạy 1 chuyến)
    # - Match score: 94.2% (AI tính dựa trên tương thích lộ trình, thời gian, trọng tải)
    cur.execute("""
        INSERT INTO coload_matches (
            match_code, listing_id, request_id,
            host_company_name, shipper_company_name,
            match_score_pct, detour_distance_km,
            host_revenue_vnd, shipper_saved_vnd, co2_saved_kg,
            status
        ) VALUES (
            'MATCH-51C-VEGGIE', ?, ?,
            'EcoLogix AI Logistics', 'Nông Sản Long Thành',
            94.2, 4.96,
            780000.0, 385000.0, 7.49,
            'PENDING'
        )
    """, (listing_id, request_id))
    
    conn.commit()
    
    print("✅ Đã seed data sàn ghép chuyến B2B cho demo:")
    print(f"   - Listing: xe 51C-892.45 chiều về (1.500kg tải trống)")
    print(f"   - Request: Rau củ 1.400kg từ Nông Sản Long Thành")
    print(f"   - Match: AI Score 94.2%, tiết kiệm 385.000đ (35%), CO2 saved 7.49kg")
    print(f"   - Sau khi nhận ghép: tải trống còn 1500 - 1400 = 100kg (93.3% lấp đầy)")
