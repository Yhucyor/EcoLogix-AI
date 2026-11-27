"""
EcoLogix AI - Vehicle & Fleet Management Service
Quản lý phương tiện vận tải, hiệu suất chạy xe & thống kê phát thải theo xe (Full CRUD).
"""
import math
from typing import Optional, Tuple

from backend.database.connection import (
    execute_query, execute_insert, execute_update, get_db, get_db_dialect, rows_to_dicts,
)
from backend.utils.helpers import log_activity
from backend.utils.validators import validate_non_empty, validate_positive


def _remaining_capacity(max_load_kg, current_load_kg):
    return max(0.0, (max_load_kg or 0.0) - (current_load_kg or 0.0))


def get_vehicles_with_stats(company_id: Optional[int] = None) -> list:
    query = """
    SELECT v.*,
           COALESCE(COUNT(r.id), 0) as total_routes,
           COALESCE(ROUND(SUM(r.total_distance_km), 1), 0) as total_distance_km,
           COALESCE(ROUND(SUM(r.co2_emission_kg), 1), 0) as total_co2_kg,
           COALESCE(ROUND(SUM(r.fuel_consumed_liters), 1), 0) as total_fuel_liters,
           COALESCE(ROUND(SUM(r.total_cost_vnd), 0), 0) as total_cost_vnd
    FROM vehicles v
    LEFT JOIN routes r ON v.id = r.vehicle_id
    WHERE (? IS NULL OR v.company_id = ?)
    GROUP BY v.id
    ORDER BY v.id ASC;
    """
    vehicles = rows_to_dicts(execute_query(query, (company_id, company_id)))
    for vehicle in vehicles:
        # Seed and onboarding inserts can rely on the schema's fixed default.
        vehicle["available_capacity_kg"] = _remaining_capacity(
            vehicle["max_load_kg"], vehicle["current_load_kg"],
        )
    return vehicles


def add_vehicle(plate_number: str, vehicle_name: str, vehicle_type: str, max_load_kg: float, fuel_type: str, fuel_consumption: float, cost_per_km: float, company_id: int = 1, user_id: int = 1) -> Tuple[bool, str]:
    ok, msg = validate_non_empty(plate_number, "Biển số xe")
    if not ok:
        return False, msg
    ok, msg = validate_non_empty(vehicle_name, "Tên phương tiện")
    if not ok:
        return False, msg
    ok, msg = validate_positive(max_load_kg, "Tải trọng tối đa")
    if not ok:
        return False, msg
    max_load_kg = float(max_load_kg)
    if not math.isfinite(max_load_kg):
        return False, "Tải trọng tối đa phải là số hữu hạn."

    if execute_query("SELECT id FROM vehicles WHERE LOWER(plate_number) = LOWER(?);", (plate_number.strip(),)):
        return False, f"Biển số xe `{plate_number}` đã tồn tại."

    v_id = execute_insert(
        """
        INSERT INTO vehicles (company_id, plate_number, vehicle_name, vehicle_type, max_load_kg,
                              fuel_type, fuel_consumption_per_100km, operational_cost_per_km,
                              status, available_capacity_kg)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'Available', ?);
        """,
        (company_id, plate_number.strip().upper(), vehicle_name.strip(), vehicle_type, max_load_kg,
         fuel_type, float(fuel_consumption), float(cost_per_km), max_load_kg),
    )
    log_activity(user_id, "CREATE_VEHICLE", "vehicles", v_id, f"Thêm xe {vehicle_name} ({plate_number})")
    return True, f"Đã thêm phương tiện `{vehicle_name}`!"


def _vehicle_for_update(cursor, vehicle_id, company_id):
    lock_clause = " FOR UPDATE"
    if get_db_dialect() == "sqlite":
        cursor.execute("BEGIN IMMEDIATE;")
        lock_clause = ""
    cursor.execute(
        "SELECT * FROM vehicles WHERE id = ? AND (? IS NULL OR company_id = ?)" + lock_clause,
        (vehicle_id, company_id, company_id),
    )
    return cursor.fetchone()


def update_vehicle(vehicle_id: int, vehicle_name: str, vehicle_type: str, max_load_kg: float, fuel_type: str, fuel_consumption: float, cost_per_km: float, status: str, company_id: Optional[int] = None, user_id: int = 1) -> Tuple[bool, str]:
    ok, msg = validate_positive(max_load_kg, "Tải trọng tối đa")
    if not ok:
        return False, msg
    max_load_kg = float(max_load_kg)
    if not math.isfinite(max_load_kg):
        return False, "Tải trọng tối đa phải là số hữu hạn."

    with get_db() as conn:
        cursor = conn.cursor()
        vehicle = _vehicle_for_update(cursor, vehicle_id, company_id)
        if vehicle is None:
            return False, "Không tìm thấy phương tiện."
        current_load = vehicle["current_load_kg"] or 0.0
        if current_load > max_load_kg:
            return False, "Tải trọng tối đa không được thấp hơn tải đang chở."
        if vehicle["coloading_mode"] == "PARTIAL_LOAD" and current_load == max_load_kg:
            return False, "Xe đang mở ghép tải dư cần còn tải trống."

        cursor.execute(
            """
            UPDATE vehicles
            SET vehicle_name = ?, vehicle_type = ?, max_load_kg = ?, fuel_type = ?,
                fuel_consumption_per_100km = ?, operational_cost_per_km = ?, status = ?,
                available_capacity_kg = ?
            WHERE id = ? AND (? IS NULL OR company_id = ?);
            """,
            (vehicle_name.strip(), vehicle_type, max_load_kg, fuel_type, float(fuel_consumption),
             float(cost_per_km), status, _remaining_capacity(max_load_kg, current_load),
             vehicle_id, company_id, company_id),
        )
    log_activity(user_id, "UPDATE_VEHICLE", "vehicles", vehicle_id, f"Cập nhật xe #{vehicle_id} ({status})")
    return True, "Đã cập nhật thông tin phương tiện."


def get_coloading_company_id(user_id: int) -> Optional[int]:
    rows = execute_query(
        "SELECT c.id FROM users u JOIN companies c ON c.id = u.company_id WHERE u.id = ?;",
        (user_id,),
    )
    return rows[0]["id"] if rows else None


def get_coloading_offers(company_id: int) -> list:
    """Return the listing fields that vehicle owners have opted to share."""
    return rows_to_dicts(execute_query(
        """
        SELECT v.id AS vehicle_id, c.id AS company_id, c.name AS company_name,
               v.coloading_mode, v.available_capacity_kg, v.coload_rate_per_ton_km,
               v.origin_location, v.origin_lat, v.origin_lng,
               v.dest_location, v.dest_lat, v.dest_lng
        FROM vehicles v
        JOIN companies c ON c.id = v.company_id
        WHERE v.company_id <> ? AND v.coloading_mode IN ('BACKHAUL_EMPTY', 'PARTIAL_LOAD')
          AND v.available_capacity_kg > 0
        ORDER BY v.id;
        """,
        (company_id,),
    ))


def update_vehicle_coloading(
    vehicle_id: int, company_id: int, user_id: int, coloading_mode: str,
    current_load_kg: Optional[float] = None, origin_location: Optional[str] = None,
    dest_location: Optional[str] = None, coload_rate_per_ton_km: Optional[float] = None,
) -> Optional[dict]:
    with get_db() as conn:
        cursor = conn.cursor()
        vehicle = _vehicle_for_update(cursor, vehicle_id, company_id)
        if vehicle is None:
            return None

        max_load = vehicle["max_load_kg"] or 0.0
        current_load = current_load_kg if current_load_kg is not None else (vehicle["current_load_kg"] or 0.0)
        origin = origin_location if origin_location is not None else vehicle["origin_location"]
        dest = dest_location if dest_location is not None else vehicle["dest_location"]
        rate = coload_rate_per_ton_km if coload_rate_per_ton_km is not None else vehicle["coload_rate_per_ton_km"]
        available_capacity = _remaining_capacity(max_load, current_load)

        if current_load_kg is not None and current_load > max_load:
            raise ValueError("Tải đang chở không được vượt quá tải trọng tối đa.")
        if coloading_mode != "DISABLED":
            if coloading_mode == "BACKHAUL_EMPTY" and current_load != 0:
                raise ValueError("Xe ghép chiều về rỗng phải có tải đang chở bằng 0 kg.")
            if coloading_mode == "PARTIAL_LOAD" and current_load <= 0:
                raise ValueError("Xe ghép tải dư phải đang chở hàng.")
            if available_capacity <= 0:
                raise ValueError("Xe phải còn tải trọng trống để mở ghép chuyến.")
            if not origin or not origin.strip() or not dest or not dest.strip():
                raise ValueError("Vui lòng nhập điểm xuất phát và điểm đến.")
            if rate is None or not math.isfinite(rate) or rate <= 0:
                raise ValueError("Đơn giá ghép chuyến phải là số hữu hạn lớn hơn 0.")

        origin_lat = vehicle["origin_lat"] if origin == vehicle["origin_location"] else None
        origin_lng = vehicle["origin_lng"] if origin == vehicle["origin_location"] else None
        dest_lat = vehicle["dest_lat"] if dest == vehicle["dest_location"] else None
        dest_lng = vehicle["dest_lng"] if dest == vehicle["dest_location"] else None
        cursor.execute(
            """
            UPDATE vehicles
            SET coloading_mode = ?, current_load_kg = ?, available_capacity_kg = ?,
                origin_location = ?, origin_lat = ?, origin_lng = ?,
                dest_location = ?, dest_lat = ?, dest_lng = ?, coload_rate_per_ton_km = ?
            WHERE id = ? AND company_id = ?;
            """,
            (coloading_mode, current_load, available_capacity, origin, origin_lat, origin_lng,
             dest, dest_lat, dest_lng, rate, vehicle_id, company_id),
        )

    log_activity(user_id, "UPDATE_VEHICLE_COLOADING", "vehicles", vehicle_id, coloading_mode)
    return {
        "id": vehicle_id,
        "coloading_mode": coloading_mode,
        "current_load_kg": current_load,
        "max_load_kg": max_load,
        "available_capacity_kg": available_capacity,
        "origin_location": origin,
        "origin_lat": origin_lat,
        "origin_lng": origin_lng,
        "dest_location": dest,
        "dest_lat": dest_lat,
        "dest_lng": dest_lng,
        "coload_rate_per_ton_km": rate,
    }


def update_vehicle_status(plate_or_id, status: str, company_id: Optional[int] = None, user_id: int = 1) -> Tuple[bool, str]:
    if isinstance(plate_or_id, int) or str(plate_or_id).isdigit():
        cnt = execute_update(
            "UPDATE vehicles SET status = ? WHERE id = ? AND (? IS NULL OR company_id = ?);",
            (status, int(plate_or_id), company_id, company_id),
        )
    else:
        cnt = execute_update(
            "UPDATE vehicles SET status = ? WHERE plate_number = ? AND (? IS NULL OR company_id = ?);",
            (status, str(plate_or_id), company_id, company_id),
        )
    if cnt == 0:
        return False, "Không tìm thấy phương tiện."
    log_activity(user_id, "VEHICLE_STATUS", "vehicles", None, f"Xe {plate_or_id} -> {status}")
    return True, f"Đã đổi trạng thái xe `{plate_or_id}` thành `{status}`."


def delete_vehicle(vehicle_id: int, company_id: Optional[int] = None, user_id: int = 1) -> Tuple[bool, str]:
    check = execute_query("SELECT id FROM vehicles WHERE id = ? AND (? IS NULL OR company_id = ?);", (vehicle_id, company_id, company_id))
    if not check:
        return False, "Không tìm thấy phương tiện."
    used = execute_query("SELECT COUNT(*) as cnt FROM routes WHERE vehicle_id = ?;", (vehicle_id,))
    if used and used[0]["cnt"] > 0:
        return False, "Không thể xóa phương tiện đang có lịch sử tuyến vận tải (hãy chuyển sang Bảo trì)."
    cnt = execute_update("DELETE FROM vehicles WHERE id = ? AND (? IS NULL OR company_id = ?);", (vehicle_id, company_id, company_id))
    if cnt == 0:
        return False, "Không tìm thấy phương tiện."
    log_activity(user_id, "DELETE_VEHICLE", "vehicles", vehicle_id, f"Xóa xe #{vehicle_id}")
    return True, "Đã xóa phương tiện khỏi đội xe."

