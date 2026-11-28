"""Generate detailed database statistics"""
import sys
import os
from datetime import datetime

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from database.connection import get_db


def generate_stats():
    with get_db() as conn:
        cur = conn.cursor()
        
        print("\n" + "="*70)
        print("🎯 ECOLOGIX AI - DATABASE STATISTICS REPORT")
        print("="*70)
        print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*70 + "\n")
        
        # 1. OVERVIEW
        print("📊 TABLE OVERVIEW")
        print("-" * 70)
        
        tables = [
            ('companies', 'Companies'),
            ('users', 'Users'),
            ('warehouses', 'Warehouses'),
            ('products', 'Products'),
            ('inventory', 'Inventory Records'),
            ('customers', 'Customers'),
            ('suppliers', 'Suppliers'),
            ('vehicles', 'Vehicles'),
            ('orders', 'Orders'),
            ('order_items', 'Order Items'),
            ('routes', 'Routes'),
            ('route_stops', 'Route Stops'),
            ('forecasts', 'Forecasts'),
            ('ai_agents', 'AI Agents'),
            ('expenses', 'Expenses'),
            ('notifications', 'Notifications'),
            ('esg_reports', 'ESG Reports'),
            ('system_settings', 'System Settings'),
            ('ai_conversations', 'AI Conversations'),
            ('ai_messages', 'AI Messages'),
            ('carbon_emissions', 'Carbon Emissions'),
            ('inventory_transactions', 'Inventory Transactions'),
            ('international_hubs', 'International Hubs'),
            ('international_shipments', 'International Shipments'),
            ('coload_listings', 'Co-Loading Listings'),
            ('coload_requests', 'Co-Loading Requests'),
            ('coload_matches', 'Co-Loading Matches'),
            ('product_recommendations_log', 'AI Product Recommendations'),
            ('delivery_points', 'Delivery Points (100-pt VRP)'),
            ('agent_checkpoints', 'LangGraph Agent Checkpoints'),
            ('agent_proposals', 'Agent Proposals (HITL)'),
        ]
        
        total_records = 0
        for table_name, display_name in tables:
            try:
                cur.execute(f"SELECT COUNT(*) FROM {table_name}")
                count = cur.fetchone()[0]
                total_records += count
                status = "✓" if count > 0 else "✗"
                print(f"{status} {display_name:.<40} {count:>6} records")
            except:
                print(f"✗ {display_name:.<40} ERROR")
        
        print("-" * 70)
        print(f"{'TOTAL RECORDS':.>46} {total_records:>6}")
        print()
        
        # 2. BUSINESS METRICS
        print("💼 BUSINESS METRICS")
        print("-" * 70)
        
        # Orders
        cur.execute("SELECT COUNT(*), SUM(total_amount) FROM orders")
        result = cur.fetchone()
        order_count = result[0] if result else 0
        total_revenue = float(result[1]) if result and result[1] else 0
        
        print(f"Total Orders: {order_count}")
        print(f"Total Revenue: {total_revenue:,.0f} VNĐ")
        
        cur.execute("SELECT status, COUNT(*) FROM orders GROUP BY status")
        print("\nOrders by Status:")
        for row in cur.fetchall():
            status, count = row[0], row[1]
            count = int(count) if count else 0
            pct = (count / order_count * 100) if order_count > 0 else 0
            print(f"  - {status:.<20} {count:>4} ({pct:>5.1f}%)")

        # Routes
        cur.execute("""
            SELECT COUNT(*), 
                   SUM(saved_distance_km), 
                   SUM(saved_co2_kg), 
                   SUM(saved_cost_vnd)
            FROM routes WHERE is_optimized = 1
        """)
        r_row = cur.fetchone()
        route_count, total_km_saved, total_co2_saved, total_cost_saved = r_row[0], r_row[1], r_row[2], r_row[3]

        print(f"\nOptimized Routes: {route_count}")
        if route_count and route_count > 0:
            print(f"Total Distance Saved: {float(total_km_saved or 0):,.2f} km")
            print(f"Total CO2 Saved: {float(total_co2_saved or 0):,.2f} kg")
            print(f"Total Cost Saved: {float(total_cost_saved or 0):,.0f} VNĐ")

            cur.execute("""
                SELECT AVG(saved_distance_km / baseline_distance_km * 100)
                FROM routes 
                WHERE is_optimized = 1 AND baseline_distance_km > 0
            """)
            avg_savings_pct = cur.fetchone()[0]
            if avg_savings_pct:
                print(f"Average Savings: {float(avg_savings_pct):.1f}%")

        # Products
        cur.execute("SELECT COUNT(DISTINCT category) FROM products")
        categories = cur.fetchone()[0]
        print(f"\nProduct Categories: {categories}")

        cur.execute("SELECT category, COUNT(*) FROM products GROUP BY category")
        for row in cur.fetchall():
            category, count = row[0], row[1]
            print(f"  - {category:.<25} {count:>3} products")

        print()

        # 3. AI PERFORMANCE
        print("🤖 AI AGENT PERFORMANCE")
        print("-" * 70)

        cur.execute("SELECT agent_name, status FROM ai_agents ORDER BY id")
        agents = cur.fetchall()
        print(f"Active AI Agents: {len(agents)}")
        for row in agents:
            agent_name, status = row[0], row[1]
            status_icon = "🟢" if status == "Active" else "🔴"
            print(f"  {status_icon} {agent_name}")

        # Forecasts
        cur.execute("""
            SELECT COUNT(*), AVG(accuracy_pct)
            FROM forecasts
            WHERE accuracy_pct IS NOT NULL
        """)
        fc_row = cur.fetchone()
        forecast_count, avg_accuracy = fc_row[0], fc_row[1]
        if forecast_count and forecast_count > 0:
            print(f"\nForecasts Generated: {forecast_count}")
            print(f"Average Accuracy: {float(avg_accuracy):.2f}%" if avg_accuracy else "Average Accuracy: N/A")

            cur.execute("""
                SELECT COUNT(DISTINCT product_id) FROM forecasts
            """)
            products_forecasted = cur.fetchone()[0]
            print(f"Products Forecasted: {products_forecasted}")

        print()

        # 4. OPERATIONS
        print("🚚 OPERATIONS METRICS")
        print("-" * 70)

        # Vehicles
        cur.execute("SELECT status, COUNT(*) FROM vehicles GROUP BY status")
        print("Vehicles by Status:")
        for row in cur.fetchall():
            status, count = row[0], row[1]
            print(f"  - {status:.<20} {count:>3} vehicles")

        cur.execute("SELECT fuel_type, COUNT(*) FROM vehicles GROUP BY fuel_type")
        print("\nVehicles by Fuel Type:")
        for row in cur.fetchall():
            fuel_type, count = row[0], row[1]
            icon = "⚡" if fuel_type == "Electric" else "⛽"
            print(f"  {icon} {fuel_type:.<18} {count:>3} vehicles")

        # Customers
        cur.execute("SELECT customer_tier, COUNT(*) FROM customers GROUP BY customer_tier")
        print("\nCustomers by Tier:")
        for row in cur.fetchall():
            tier, count = row[0], row[1]
            icon = "⭐" if tier == "VIP" else "👤"
            print(f"  {icon} {tier:.<18} {count:>3} customers")
        
        cur.execute("""
            SELECT SUM(total_spent) FROM customers
        """)
        total_customer_value = cur.fetchone()[0]
        if total_customer_value:
            print(f"\nTotal Customer Lifetime Value: {total_customer_value:,.0f} VNĐ")
        
        print()
        
        # 5. INVENTORY
        print("📦 INVENTORY HEALTH")
        print("-" * 70)
        
        cur.execute("SELECT SUM(quantity) FROM inventory")
        total_inventory = cur.fetchone()[0]
        print(f"Total Inventory Units: {total_inventory:,}" if total_inventory else "Total Inventory Units: 0")
        
        cur.execute("""
            SELECT COUNT(*) 
            FROM inventory 
            WHERE quantity < safety_stock
        """)
        low_stock_count = cur.fetchone()[0]
        print(f"Low Stock Alerts: {low_stock_count} items")
        
        cur.execute("""
            SELECT COUNT(*) 
            FROM inventory 
            WHERE quantity < reorder_point
        """)
        reorder_count = cur.fetchone()[0]
        print(f"Reorder Required: {reorder_count} items")
        
        # Warehouses utilization
        cur.execute("""
            SELECT AVG(current_utilization_pct), 
                   MIN(current_utilization_pct),
                   MAX(current_utilization_pct)
            FROM warehouses
        """)
        u_row = cur.fetchone()
        avg_util, min_util, max_util = u_row[0], u_row[1], u_row[2]
        if avg_util:
            print(f"\nWarehouse Utilization:")
            print(f"  Average: {float(avg_util):.1f}%")
            print(f"  Range: {float(min_util):.1f}% - {float(max_util):.1f}%")

        print()

        # 6. FINANCIAL
        print("💰 FINANCIAL OVERVIEW")
        print("-" * 70)

        cur.execute("""
            SELECT category, SUM(amount_vnd), COUNT(*)
            FROM expenses
            GROUP BY category
            ORDER BY SUM(amount_vnd) DESC
        """)

        expenses = cur.fetchall()
        if expenses:
            print("Expenses by Category:")
            total_expenses = 0
            for row in expenses:
                category, amount, count = row[0], float(row[1] or 0), row[2]
                total_expenses += amount
                print(f"  - {category:.<20} {amount:>15,.0f} VNĐ ({count:>3} records)")
            print(f"  {'TOTAL':.<20} {total_expenses:>15,.0f} VNĐ")

        print()

        # 7. ESG IMPACT
        print("🌱 ESG & SUSTAINABILITY")
        print("-" * 70)

        cur.execute("""
            SELECT COUNT(*), 
                   SUM(total_co2_kg), 
                   SUM(co2_saved_kg),
                   AVG(green_logistics_score)
            FROM esg_reports
        """)
        e_row = cur.fetchone()
        report_count, total_co2, co2_saved, avg_green_score = e_row[0], e_row[1], e_row[2], e_row[3]

        if report_count and report_count > 0:
            print(f"ESG Reports: {report_count}")
            if total_co2:
                print(f"Total CO2 Emissions: {float(total_co2):,.2f} kg")
            if co2_saved:
                print(f"Total CO2 Saved: {float(co2_saved):,.2f} kg")
                reduction_pct = (float(co2_saved) / float(total_co2) * 100) if total_co2 else 0
                print(f"CO2 Reduction: {reduction_pct:.1f}%")
            if avg_green_score:
                print(f"Average Green Score: {float(avg_green_score):.1f}/100")

        # Carbon from routes
        cur.execute("SELECT SUM(co2_emission_kg) FROM routes")
        route_co2 = cur.fetchone()[0]
        if route_co2:
            print(f"\nRoute CO2 Emissions: {float(route_co2):,.2f} kg")

        cur.execute("SELECT SUM(saved_co2_kg) FROM routes")
        route_co2_saved = cur.fetchone()[0]
        if route_co2_saved:
            print(f"Route CO2 Saved by AI: {float(route_co2_saved):,.2f} kg")

        print()

        # 8. USER ENGAGEMENT
        print("👥 USER ENGAGEMENT")
        print("-" * 70)

        cur.execute("SELECT COUNT(*) FROM users")
        user_count = cur.fetchone()[0]
        print(f"Total Users: {user_count}")

        cur.execute("SELECT role, COUNT(*) FROM users GROUP BY role")
        print("\nUsers by Role:")
        for row in cur.fetchall():
            role, count = row[0], row[1]
            print(f"  - {role:.<20} {count:>3} users")
        
        cur.execute("SELECT COUNT(*) FROM notifications")
        notif_count = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM notifications WHERE is_read = 0")
        unread_count = cur.fetchone()[0]
        
        print(f"\nNotifications:")
        print(f"  Total: {notif_count}")
        print(f"  Unread: {unread_count}")
        
        cur.execute("SELECT COUNT(*) FROM ai_conversations")
        conv_count = cur.fetchone()[0]
        cur.execute("SELECT COUNT(*) FROM ai_messages")
        msg_count = cur.fetchone()[0]
        
        if conv_count:
            print(f"\nAI Conversations: {conv_count}")
            print(f"AI Messages: {msg_count}")
            if conv_count > 0:
                print(f"Avg Messages per Conversation: {msg_count / conv_count:.1f}")
        
        print()
        
        # 9. DATA QUALITY
        print("✅ DATA QUALITY CHECK")
        print("-" * 70)
        
        checks = [
            ("Orders with items", "SELECT COUNT(*) FROM orders WHERE id IN (SELECT DISTINCT order_id FROM order_items)"),
            ("Routes with stops", "SELECT COUNT(*) FROM routes WHERE id IN (SELECT DISTINCT route_id FROM route_stops)"),
            ("Products with inventory", "SELECT COUNT(*) FROM products WHERE id IN (SELECT DISTINCT product_id FROM inventory)"),
            ("Customers with orders", "SELECT COUNT(*) FROM customers WHERE id IN (SELECT DISTINCT customer_id FROM orders)"),
            ("Vehicles with routes", "SELECT COUNT(*) FROM vehicles WHERE id IN (SELECT DISTINCT vehicle_id FROM routes)"),
        ]
        
        for check_name, query in checks:
            try:
                cur.execute(query)
                count = cur.fetchone()[0]
                status = "✓" if count > 0 else "✗"
                print(f"{status} {check_name:.<40} {count:>5}")
            except:
                print(f"✗ {check_name:.<40} ERROR")
        
        print()
        print("="*70)
        print("✅ DATABASE STATISTICS REPORT COMPLETE")
        print("="*70)


if __name__ == "__main__":
    generate_stats()
