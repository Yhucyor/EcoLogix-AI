"""Check current database data"""
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.connection import get_db


def check_data():
    with get_db() as conn:
        cur = conn.cursor()
        
        tables = [
            'companies', 'users', 'warehouses', 'products', 'inventory',
            'customers', 'suppliers', 'vehicles', 'orders', 'order_items',
            'routes', 'route_stops', 'forecasts', 'ai_agents', 'expenses',
            'notifications', 'esg_reports', 'system_settings'
        ]
        
        print("📊 Database Data Summary")
        print("=" * 60)
        
        for table in tables:
            try:
                cur.execute(f"SELECT COUNT(*) FROM {table}")
                count = cur.fetchone()[0]
                print(f"   {table:.<30} {count:>5} records")
            except Exception as e:
                print(f"   {table:.<30} ERROR: {e}")
        
        print("=" * 60)
        
        # Check sample data
        print("\n🔍 Sample Data:")
        
        print("\n📦 Products:")
        cur.execute("SELECT sku, name, category FROM products LIMIT 5")
        for row in cur.fetchall():
            print(f"   - {row[0]}: {row[1]} ({row[2]})")
        
        print("\n🛒 Customers:")
        cur.execute("SELECT name, district, customer_tier FROM customers LIMIT 5")
        for row in cur.fetchall():
            print(f"   - {row[0]} ({row[1]}) - {row[2]}")
        
        print("\n🚚 Vehicles:")
        cur.execute("SELECT plate_number, vehicle_name, status FROM vehicles LIMIT 5")
        for row in cur.fetchall():
            print(f"   - {row[0]}: {row[1]} - {row[2]}")
        
        print("\n📋 Recent Orders:")
        cur.execute("SELECT order_code, status, total_amount FROM orders ORDER BY created_at DESC LIMIT 5")
        for row in cur.fetchall():
            print(f"   - {row[0]}: {row[1]} - {row[2]:,.0f} VNĐ")
        
        print("\n🗺️  Routes:")
        cur.execute("SELECT route_code, total_distance_km, saved_co2_kg FROM routes LIMIT 5")
        for row in cur.fetchall():
            print(f"   - {row[0]}: {row[1]}km, Saved {row[2]}kg CO2")


if __name__ == "__main__":
    check_data()
