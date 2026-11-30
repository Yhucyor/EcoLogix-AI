"""Verify exact numbers in database for presentation script"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.connection import get_db

with get_db() as conn:
    cur = conn.cursor()

    print("\n=== PRODUCTS ===")
    cur.execute("SELECT id, sku, name FROM products ORDER BY id")
    products = cur.fetchall()
    for p in products:
        print(f"  id={p[0]}  {p[1]}  {p[2]}")

    print("\n=== INVENTORY — SKU-003 (tất cả kho) ===")
    cur.execute("""
        SELECT w.name, w.code, i.quantity, i.safety_stock, i.reorder_point
        FROM inventory i
        JOIN products p ON p.id = i.product_id
        JOIN warehouses w ON w.id = i.warehouse_id
        WHERE p.sku = 'SKU-003'
        ORDER BY w.id
    """)
    for row in cur.fetchall():
        print(f"  {row[1]}  {row[0]}")
        print(f"    quantity={row[2]}  safety_stock={row[3]}  reorder_point={row[4]}")

    print("\n=== INVENTORY — SKU-001 (tất cả kho) ===")
    cur.execute("""
        SELECT w.name, w.code, i.quantity, i.safety_stock, i.reorder_point
        FROM inventory i
        JOIN products p ON p.id = i.product_id
        JOIN warehouses w ON w.id = i.warehouse_id
        WHERE p.sku = 'SKU-001'
        ORDER BY w.id
    """)
    for row in cur.fetchall():
        print(f"  {row[1]}  {row[0]}")
        print(f"    quantity={row[2]}  safety_stock={row[3]}  reorder_point={row[4]}")

    print("\n=== TẤT CẢ INVENTORY (mỗi SKU tại mỗi kho) ===")
    cur.execute("""
        SELECT p.sku, w.code, i.quantity, i.safety_stock, i.reorder_point
        FROM inventory i
        JOIN products p ON p.id = i.product_id
        JOIN warehouses w ON w.id = i.warehouse_id
        ORDER BY p.sku, w.id
    """)
    for row in cur.fetchall():
        flag = " ⚠️ LOW" if row[2] < row[3] else ""
        print(f"  {row[0]}  {row[1]}  qty={row[2]}  safety={row[3]}  rop={row[4]}{flag}")

    print("\n=== INVENTORY TRANSACTIONS ===")
    cur.execute("""
        SELECT p.sku, w.code, t.transaction_type, t.quantity, t.reference_code, t.note
        FROM inventory_transactions t
        JOIN products p ON p.id = t.product_id
        JOIN warehouses w ON w.id = t.warehouse_id
        ORDER BY t.id
    """)
    for row in cur.fetchall():
        print(f"  {row[2]:10s}  {row[0]}  {row[1]}  qty={row[3]}  ref={row[4]}")
        print(f"    note: {row[5]}")

    print("\n=== USERS & ROLES ===")
    cur.execute("SELECT id, name, email, role FROM users ORDER BY id")
    for row in cur.fetchall():
        print(f"  id={row[0]}  {row[3]:12s}  {row[2]}  ({row[1]})")

    print("\n=== VEHICLES ===")
    cur.execute("SELECT id, plate_number, vehicle_name, max_load_kg, fuel_type, status FROM vehicles ORDER BY id")
    for row in cur.fetchall():
        print(f"  {row[1]:15s}  {row[2]:35s}  {row[3]}kg  {row[4]:8s}  {row[5]}")

    print("\n=== ROUTES ===")
    cur.execute("""
        SELECT r.route_code, v.plate_number, r.route_date,
               r.total_distance_km, r.baseline_distance_km, r.saved_distance_km,
               r.fuel_consumed_liters, r.co2_emission_kg, r.saved_co2_kg,
               r.total_cost_vnd, r.saved_cost_vnd, r.status
        FROM routes r
        JOIN vehicles v ON v.id = r.vehicle_id
        ORDER BY r.id
    """)
    for row in cur.fetchall():
        print(f"  {row[0]}  xe={row[1]}  ngày={row[2]}  status={row[11]}")
        print(f"    dist: {row[3]}km (baseline {row[4]}km, saved {row[5]}km)")
        print(f"    fuel: {row[6]}L  CO2: {row[7]}kg  CO2_saved: {row[8]}kg")
        print(f"    cost: {row[9]:,.0f}đ  cost_saved: {row[10]:,.0f}đ")

    print("\n=== ORDERS (10 đơn gần nhất) ===")
    cur.execute("""
        SELECT o.order_code, c.name, o.status,
               o.total_weight_kg, o.total_amount, o.time_window_start, o.time_window_end,
               o.is_urban_restricted
        FROM orders o
        JOIN customers c ON c.id = o.customer_id
        ORDER BY o.id DESC LIMIT 10
    """)
    for row in cur.fetchall():
        restr = " 🚫 GIỜCẤM" if row[7] else ""
        print(f"  {row[0]}  {row[2]:12s}  {row[1][:35]}")
        print(f"    {row[5]}-{row[6]}  {row[3]}kg  {row[4]:,.0f}đ{restr}")

    print("\n=== FORECASTS (SKU-003, 7 ngày) ===")
    cur.execute("""
        SELECT f.forecast_date, f.predicted_demand, f.actual_demand,
               f.confidence_lower, f.confidence_upper,
               f.safety_stock, f.reorder_point, f.accuracy_pct
        FROM forecasts f
        JOIN products p ON p.id = f.product_id
        WHERE p.sku = 'SKU-003'
        ORDER BY f.forecast_date
        LIMIT 7
    """)
    for row in cur.fetchall():
        print(f"  {row[0]}  pred={row[1]}  actual={row[2]}  CI=[{row[3]},{row[4]}]  SS={row[5]}  ROP={row[6]}  acc={row[7]}%")

    print("\n=== ESG REPORTS ===")
    cur.execute("SELECT month, year, total_co2_kg, co2_saved_kg, green_logistics_score FROM esg_reports ORDER BY year, month")
    for row in cur.fetchall():
        print(f"  T{row[0]}/{row[1]}  total_co2={row[2]}kg  saved={row[3]}kg  score={row[4]}")

    print("\n=== EXPENSES (5 tháng tổng hợp) ===")
    cur.execute("""
        SELECT SUBSTR(expense_date,1,7) as mon, category, SUM(amount_vnd)
        FROM expenses
        GROUP BY mon, category
        ORDER BY mon, category
    """)
    for row in cur.fetchall():
        print(f"  {row[0]}  {row[1]:12s}  {row[2]:>12,.0f}đ")

    print("\n=== CUSTOMERS ===")
    cur.execute("SELECT name, district, province, customer_tier, total_spent FROM customers ORDER BY id")
    for row in cur.fetchall():
        print(f"  {row[3]:10s}  {row[1]}, {row[2]}  {row[0][:40]}  {row[4]:>12,.0f}đ")

    print()
