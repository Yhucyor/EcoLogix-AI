"""Check exact demo data state on TiDB Cloud"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.connection import get_db

with get_db() as conn:
    cur = conn.cursor()

    print("=== ORDERS ===")
    cur.execute("SELECT status, COUNT(*) FROM orders GROUP BY status ORDER BY status")
    total = 0
    for r in cur.fetchall():
        print(f"  {r[0]:12s}  {int(r[1])}")
        total += int(r[1])
    print(f"  {'TOTAL':12s}  {total}")

    print("\n=== SKU-003 inventory ===")
    cur.execute("""
        SELECT w.code, w.name, i.quantity, i.safety_stock, i.reorder_point
        FROM inventory i
        JOIN products p ON p.id=i.product_id
        JOIN warehouses w ON w.id=i.warehouse_id
        WHERE p.sku='SKU-003'
        ORDER BY w.id
    """)
    for r in cur.fetchall():
        flag = " *** LOW STOCK" if int(r[2]) < int(r[3]) else ""
        print(f"  {r[0]:12s}  qty={r[2]}  safety={r[3]}  rop={r[4]}{flag}")
        print(f"    {r[1]}")

    print("\n=== ALL INVENTORY (qty vs safety) ===")
    cur.execute("""
        SELECT p.sku, w.code, i.quantity, i.safety_stock, i.reorder_point
        FROM inventory i
        JOIN products p ON p.id=i.product_id
        JOIN warehouses w ON w.id=i.warehouse_id
        ORDER BY p.id, w.id
    """)
    for r in cur.fetchall():
        flag = " LOW" if int(r[2]) < int(r[3]) else ""
        print(f"  {r[0]:10s}  {r[1]:12s}  qty={r[2]:5}  safety={r[3]:5}  rop={r[4]:5}{flag}")

    print("\n=== VEHICLES ===")
    cur.execute("SELECT plate_number, vehicle_name, max_load_kg, fuel_type, status FROM vehicles ORDER BY id")
    for r in cur.fetchall():
        print(f"  {r[0]:15s}  {r[3]:8s}  {r[2]}kg  {r[4]}")

    print("\n=== ROUTES (first 5) ===")
    cur.execute("""
        SELECT r.route_code, v.plate_number,
               r.total_distance_km, r.baseline_distance_km,
               r.saved_co2_kg, r.total_cost_vnd, r.saved_cost_vnd, r.status
        FROM routes r JOIN vehicles v ON v.id=r.vehicle_id
        ORDER BY r.id LIMIT 5
    """)
    for r in cur.fetchall():
        saved_km = round(float(r[3]) - float(r[2]), 1)
        print(f"  {r[0]}  xe={r[1]}  dist={r[2]}km (saved {saved_km}km)  co2_saved={r[4]}kg  status={r[7]}")
        print(f"    cost={float(r[5]):,.0f}d  cost_saved={float(r[6]):,.0f}d")

    print("\n=== COLOADING TRIPS (OPEN) ===")
    try:
        cur.execute("""
            SELECT cl.trip_code, v.plate_number, cl.origin_name, cl.destination_name,
                   cl.available_load_kg, cl.max_load_kg, cl.discount_pct,
                   cl.time_window_start, cl.time_window_end
            FROM coloading_trips cl
            JOIN vehicles v ON v.id = cl.vehicle_id
            WHERE cl.status = 'OPEN'
            ORDER BY cl.id LIMIT 5
        """)
        trips = cur.fetchall()
        if trips:
            for r in trips:
                print(f"  {r[0]}  xe={r[1]}  giảm {r[6]}%")
                print(f"    {r[2]} -> {r[3]}")
                print(f"    tải trống={r[4]}/{r[5]}kg  {r[7]}-{r[8]}")
        else:
            print("  (không có chuyến OPEN)")
    except Exception as e:
        print(f"  ERROR: {e}")

    print("\n=== USERS ===")
    cur.execute("SELECT name, email, role FROM users ORDER BY id LIMIT 6")
    for r in cur.fetchall():
        print(f"  {r[2]:12s}  {r[1]}  ({r[0]})")

    print("\n=== TABLE COUNTS ===")
    tables = ["orders","order_items","customers","products","inventory",
              "vehicles","routes","route_stops","forecasts","ai_agents",
              "expenses","esg_reports","notifications","coloading_trips",
              "coloading_requests","international_shipments"]
    for t in tables:
        try:
            cur.execute(f"SELECT COUNT(*) FROM {t}")
            print(f"  {t:<30}  {int(cur.fetchone()[0]):>5}")
        except:
            print(f"  {t:<30}  (not found)")
