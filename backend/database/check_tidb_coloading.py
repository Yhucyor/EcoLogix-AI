"""Check if coloading demo data exists on TiDB Cloud"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.connection import get_db, is_tidb_enabled

print(f"Connected to: {'TiDB Cloud Serverless' if is_tidb_enabled() else 'Local SQLite'}")
print()

with get_db() as conn:
    cur = conn.cursor()
    
    print("=== COLOAD_LISTINGS: xe 51C-892.45 ===")
    cur.execute("""
        SELECT listing_code, plate_number, 
               CONCAT(origin_name, ' -> ', dest_name) as route,
               available_load_kg, max_load_kg, discount_pct, status
        FROM coload_listings
        WHERE plate_number='51C-892.45'
    """)
    r = cur.fetchone()
    if r:
        print(f"  ✅ FOUND: {r[0]}")
        print(f"     {r[2]}")
        print(f"     Tải trống: {r[3]}/{r[4]}kg  Giảm: {r[5]}%  Status: {r[6]}")
    else:
        print("  ❌ NOT FOUND on TiDB")
    
    print()
    print("=== COLOAD_REQUESTS: Rau củ Nông Sản Long Thành ===")
    cur.execute("""
        SELECT request_code, cargo_description, weight_kg,
               standalone_cost_vnd, offered_coload_fee_vnd, status
        FROM coload_requests
        WHERE request_code='REQ-VEGGIE-001'
    """)
    r = cur.fetchone()
    if r:
        saved = float(r[3]) - float(r[4])
        print(f"  ✅ FOUND: {r[0]}")
        print(f"     {r[1]} ({r[2]}kg)")
        print(f"     Standalone: {r[3]:,.0f}đ, Ghép: {r[4]:,.0f}đ")
        print(f"     Tiết kiệm: {saved:,.0f}đ  Status: {r[5]}")
    else:
        print("  ❌ NOT FOUND on TiDB")
    
    print()
    print("=== COLOAD_MATCHES: AI Match ===")
    cur.execute("""
        SELECT match_code, match_score_pct, detour_distance_km,
               shipper_saved_vnd, co2_saved_kg, status
        FROM coload_matches
        WHERE match_code='MATCH-51C-VEGGIE'
    """)
    r = cur.fetchone()
    if r:
        print(f"  ✅ FOUND: {r[0]}")
        print(f"     AI Score: {r[1]}%  Detour: {r[2]}km")
        print(f"     Shipper tiết kiệm: {r[3]:,.0f}đ  CO2 saved: {r[4]}kg")
        print(f"     Status: {r[5]}")
    else:
        print("  ❌ NOT FOUND on TiDB")
    
    print()
    print("=== TOTAL COLOADING DATA ON TIDB ===")
    cur.execute("SELECT COUNT(*) FROM coload_listings")
    print(f"  Listings: {cur.fetchone()[0]}")
    cur.execute("SELECT COUNT(*) FROM coload_requests")
    print(f"  Requests: {cur.fetchone()[0]}")
    cur.execute("SELECT COUNT(*) FROM coload_matches")
    print(f"  Matches: {cur.fetchone()[0]}")
