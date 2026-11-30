"""Test road geometry API endpoint"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from services.routing_service import get_road_route_geometry

# Test với 4 điểm: Kho Thủ Đức → 3 điểm giao hàng → về kho
waypoints = [
    (10.8505, 106.7718),  # Kho Thủ Đức
    (10.7420, 106.7030),  # Điểm 1
    (10.8015, 106.7110),  # Điểm 2
    (10.9480, 106.8350),  # Điểm 3
    (10.8505, 106.7718),  # Về kho
]

print("Testing get_road_route_geometry with 5 waypoints...")
result = get_road_route_geometry(waypoints)

print(f"\n✅ Result:")
print(f"  snapped: {result.get('snapped')}")
print(f"  points count: {len(result.get('points', []))}")
print(f"  distance_km: {result.get('distance_km')}")

if result.get('snapped') and len(result.get('points', [])) > 2:
    print(f"\n✅ SUCCESS: Got {len(result['points'])} geometry points from OSRM")
    print(f"  First 3 points: {result['points'][:3]}")
else:
    print(f"\n❌ FAILED: No snapped geometry returned")
    print(f"  Full result: {result}")
