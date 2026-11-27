"""Marketplace queries, corridor scoring, and transactional co-loading."""

import math
import re
from decimal import Decimal
from uuid import uuid4

from backend import config
from backend.database.connection import get_db, get_db_dialect
from backend.database.migrations_dev2 import DEMO_REQUEST_PREFIX
from backend.services.routing_service import calculate_distance
from backend.utils.helpers import time_to_minutes


BOOKABLE_STATUSES = ("OPEN", "PARTIALLY_BOOKED")
WINDOW_PATTERN = re.compile(r"([01][0-9]:[0-5][0-9]|2[0-3]:[0-5][0-9])\s*-\s*([01][0-9]:[0-5][0-9]|2[0-3]:[0-5][0-9])")
MIN_DISTANCE_KM = 1e-9


class ColoadNotFound(Exception):
    pass


class ColoadConflict(Exception):
    pass


def normalize_window(value):
    match = WINDOW_PATTERN.fullmatch(value.strip())
    if not match or match[1] == match[2]:
        raise ValueError("Khung giờ phải có dạng HH:MM - HH:MM với hai mốc khác nhau.")
    return f"{match[1]} - {match[2]}"


def _window_intervals(window):
    start, end = map(time_to_minutes, normalize_window(window).split(" - "))
    if start < end:
        return [(start, end)]
    return [(start, 1440), (0, end)]


def _windows_overlap(first, second):
    return any(
        max(start_a, start_b) < min(end_a, end_b)
        for start_a, end_a in _window_intervals(first)
        for start_b, end_b in _window_intervals(second)
    )


def _is_other_company(request, company_id):
    shipper_id = request["shipper_company_id"]
    if shipper_id is None:
        return request["request_code"].startswith(DEMO_REQUEST_PREFIX)
    return shipper_id != company_id


def _waiting_requests(conn, company_id, max_weight=None):
    query = """
        SELECT * FROM coload_requests
        WHERE status = 'WAITING_MATCH'
          AND ((shipper_company_id IS NOT NULL AND (? IS NULL OR shipper_company_id <> ?)) OR
               (shipper_company_id IS NULL AND request_code LIKE ?))
    """
    params = [company_id, company_id, DEMO_REQUEST_PREFIX + "%"]
    if max_weight is not None:
        query += " AND weight_kg > 0 AND weight_kg <= ?"
        params.append(max_weight)
    return conn.execute(query + " ORDER BY id DESC;", tuple(params)).fetchall()


def _host_energy_settings(conn, listing):
    consumption = config.FUEL_CONSUMPTION_PER_100KM
    if listing["vehicle_id"] is not None:
        vehicle = conn.execute("""
            SELECT fuel_consumption_per_100km FROM vehicles WHERE id = ? AND company_id = ?;
        """, (listing["vehicle_id"], listing["company_id"])).fetchone()
        if vehicle and vehicle["fuel_consumption_per_100km"] is not None:
            actual_consumption = vehicle["fuel_consumption_per_100km"]
            if math.isfinite(actual_consumption) and actual_consumption > 0:
                consumption = actual_consumption

    fuel_price = config.FUEL_PRICE_PER_LITER
    setting = conn.execute("""
        SELECT setting_value FROM system_settings
        WHERE company_id = ? AND setting_key = 'FUEL_PRICE_PER_LITER';
    """, (listing["company_id"],)).fetchone()
    if setting:
        try:
            actual_price = float(setting["setting_value"])
        except (ValueError, TypeError):
            actual_price = 0.0
        if math.isfinite(actual_price) and actual_price > 0:
            fuel_price = actual_price
    return consumption, fuel_price


def evaluate_match(listing, request, consumption, fuel_price):
    """Evaluate one request against the listing's current capacity and route."""
    weight = request["weight_kg"]
    capacity = listing["available_load_kg"]
    if not 0 < weight <= capacity:
        return None

    origin = (listing["origin_lat"], listing["origin_lng"])
    destination = (listing["dest_lat"], listing["dest_lng"])
    pickup = (request["pickup_lat"], request["pickup_lng"])
    dropoff = (request["dropoff_lat"], request["dropoff_lng"])
    standalone_distance = calculate_distance(*pickup, *dropoff)
    if standalone_distance <= MIN_DISTANCE_KM:
        return None
    base_distance = calculate_distance(*origin, *destination)
    merged_distance = calculate_distance(*origin, *pickup) + standalone_distance + calculate_distance(*dropoff, *destination)
    detour = max(0.0, merged_distance - base_distance)

    corridor_score = max(0.0, 1.0 - detour / standalone_distance)
    load_score = weight / capacity
    time_overlap = _windows_overlap(listing["departure_window"], request["time_window"])
    score = round(100.0 * (0.55 * corridor_score + 0.30 * load_score + 0.15 * time_overlap), 1)

    standalone_cost = request["standalone_cost_vnd"]
    if standalone_cost is None:
        standalone_cost = standalone_distance * (weight / 1000.0) * listing["rate_per_ton_km"]
    fee = request["offered_coload_fee_vnd"]
    if fee is None:
        fee = standalone_cost * (1.0 - listing["discount_pct"] / 100.0)

    standalone_co2 = standalone_distance / 100.0 * config.FUEL_CONSUMPTION_PER_100KM * config.CO2_FACTOR_PER_LITER
    if listing["fuel_type"].casefold() == "electric":
        energy_cost = config.update_operational_cost(distance_km=detour, is_electric=True)["fuel_cost_vnd"]
        detour_co2 = 0.0  # Tailpipe emissions (Scope 1).
    else:
        detour_liters = detour / 100.0 * consumption
        energy_cost = detour_liters * fuel_price
        detour_co2 = detour_liters * config.CO2_FACTOR_PER_LITER

    return {
        "listing_id": listing["id"],
        "request_id": request["id"],
        "request_code": request["request_code"],
        "shipper_company_name": request["shipper_company_name"],
        "cargo_description": request["cargo_description"],
        "weight_kg": weight,
        "match_score_pct": score,
        "detour_distance_km": round(detour, 2),
        "time_window_overlaps": time_overlap,
        "standalone_cost_vnd": round(standalone_cost),
        "offered_coload_fee_vnd": round(fee),
        "host_extra_revenue_vnd": round(fee - energy_cost),
        "shipper_saved_vnd": round(standalone_cost - fee),
        "co2_saved_kg": round(standalone_co2 - detour_co2, 2),
    }


def _match_payload(row):
    match = dict(row)
    match["host_extra_revenue_vnd"] = match.pop("host_revenue_vnd")
    return match


def get_company_for_user(user_id):
    with get_db() as conn:
        company = conn.execute("""
            SELECT c.id, c.name FROM users u JOIN companies c ON c.id = u.company_id WHERE u.id = ?;
        """, (user_id,)).fetchone()
        return dict(company) if company else None


def get_marketplace(company_id):
    with get_db() as conn:
        if get_db_dialect() == "sqlite":
            conn.execute("BEGIN;")
        listings = conn.execute("""
            SELECT * FROM coload_listings
            WHERE status IN (?, ?) AND available_load_kg > 0 ORDER BY id DESC;
        """, BOOKABLE_STATUSES).fetchall()
        requests = _waiting_requests(conn, company_id)
        history = conn.execute("""
            SELECT m.* FROM coload_matches m
            JOIN coload_listings l ON l.id = m.listing_id
            JOIN coload_requests r ON r.id = m.request_id
            WHERE m.status = 'CONFIRMED' AND (l.company_id = ? OR r.shipper_company_id = ?)
            ORDER BY m.id DESC;
        """, (company_id, company_id)).fetchall()

    return {
        "listings": [dict(listing) for listing in listings],
        "requests": [dict(request) for request in requests],
        "matches": [_match_payload(match) for match in history],
        "kpis": {
            "open_listings_count": len(listings),
            "waiting_requests_count": len(requests),
            "confirmed_matches_count": len(history),
            "host_extra_revenue_vnd": sum(match["host_revenue_vnd"] for match in history),
            "shipper_saved_vnd": sum(match["shipper_saved_vnd"] for match in history),
            "co2_saved_kg": round(sum(match["co2_saved_kg"] for match in history), 2),
        },
    }


def recommend_matches(listing_id):
    with get_db() as conn:
        if get_db_dialect() == "sqlite":
            conn.execute("BEGIN;")
        listing = conn.execute("SELECT * FROM coload_listings WHERE id = ?;", (listing_id,)).fetchone()
        if listing is None:
            raise ColoadNotFound("Không tìm thấy chuyến ghép.")
        if listing["status"] not in BOOKABLE_STATUSES or listing["available_load_kg"] <= 0:
            return []
        requests = _waiting_requests(conn, listing["company_id"], listing["available_load_kg"])
        energy = _host_energy_settings(conn, listing)

    recommendations = []
    for request in requests:
        match = evaluate_match(listing, request, *energy)
        if match is not None:
            recommendations.append(match)
    recommendations.sort(key=lambda match: (-match["match_score_pct"], match["detour_distance_km"], match["request_id"]))
    return recommendations


def create_listing(company, data):
    if data["available_load_kg"] > data["max_load_kg"]:
        raise ValueError("Tải trọng còn trống phải nhỏ hơn hoặc bằng tải trọng tối đa.")

    with get_db() as conn:
        plate_number, vehicle_type, fuel_type = data["plate_number"], data["vehicle_type"], data["fuel_type"]
        if data["vehicle_id"] is not None:
            vehicle = conn.execute("""
                SELECT plate_number, vehicle_type, fuel_type, max_load_kg
                FROM vehicles WHERE id = ? AND company_id = ?;
            """, (data["vehicle_id"], company["id"])).fetchone()
            if vehicle is None:
                raise ColoadNotFound("Không tìm thấy phương tiện thuộc doanh nghiệp.")
            if vehicle["max_load_kg"] is None or data["max_load_kg"] > Decimal(str(vehicle["max_load_kg"])):
                raise ValueError("Tải trọng đăng chuyến vượt tải trọng tối đa của phương tiện.")
            plate_number, vehicle_type = vehicle["plate_number"], vehicle["vehicle_type"]
            fuel_type = vehicle["fuel_type"] or fuel_type

        cursor = conn.execute("""
            INSERT INTO coload_listings (
                listing_code, company_id, host_company_name, vehicle_id, plate_number, vehicle_type,
                fuel_type, trip_mode, origin_name, origin_lat, origin_lng, dest_name, dest_lat, dest_lng,
                max_load_kg, available_load_kg, departure_window, rate_per_ton_km, discount_pct
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
        """, (
            f"CLL-{uuid4().hex}", company["id"], company["name"], data["vehicle_id"], plate_number, vehicle_type,
            fuel_type, data["trip_mode"], data["origin_name"], data["origin_lat"], data["origin_lng"],
            data["dest_name"], data["dest_lat"], data["dest_lng"], float(data["max_load_kg"]),
            float(data["available_load_kg"]), data["departure_window"], data["rate_per_ton_km"], data["discount_pct"],
        ))
        return dict(conn.execute("SELECT * FROM coload_listings WHERE id = ?;", (cursor.lastrowid,)).fetchone())


def create_request(company, data):
    if calculate_distance(data["pickup_lat"], data["pickup_lng"], data["dropoff_lat"], data["dropoff_lng"]) <= MIN_DISTANCE_KM:
        raise ValueError("Điểm lấy hàng và điểm giao hàng phải khác nhau.")
    with get_db() as conn:
        cursor = conn.execute("""
            INSERT INTO coload_requests (
                request_code, shipper_company_id, shipper_company_name, cargo_description, weight_kg,
                pickup_name, pickup_lat, pickup_lng, dropoff_name, dropoff_lat, dropoff_lng,
                time_window, standalone_cost_vnd, offered_coload_fee_vnd
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
        """, (
            f"CLR-{uuid4().hex}", company["id"], company["name"], data["cargo_description"], float(data["weight_kg"]),
            data["pickup_name"], data["pickup_lat"], data["pickup_lng"],
            data["dropoff_name"], data["dropoff_lat"], data["dropoff_lng"],
            data["time_window"], data["standalone_cost_vnd"], data["offered_coload_fee_vnd"],
        ))
        return dict(conn.execute("SELECT * FROM coload_requests WHERE id = ?;", (cursor.lastrowid,)).fetchone())


def _accept_response(match, listing, request):
    return {"match": _match_payload(match), "listing": dict(listing), "request": dict(request)}


def accept_match(company_id, listing_id, request_id):
    sqlite = get_db_dialect() == "sqlite"
    with get_db() as conn:
        conn.execute("BEGIN IMMEDIATE;" if sqlite else "BEGIN PESSIMISTIC;")
        lock = "" if sqlite else " FOR UPDATE"
        listing = conn.execute(
            f"SELECT * FROM coload_listings WHERE id = ? AND company_id = ?{lock};", (listing_id, company_id),
        ).fetchone()
        if listing is None:
            raise ColoadNotFound("Không tìm thấy chuyến ghép thuộc doanh nghiệp.")
        request = conn.execute(f"SELECT * FROM coload_requests WHERE id = ?{lock};", (request_id,)).fetchone()
        if request is None:
            raise ColoadNotFound("Không tìm thấy đơn cần ghép.")

        if request["status"] != "WAITING_MATCH":
            existing = conn.execute(
                f"SELECT * FROM coload_matches WHERE request_id = ? AND listing_id = ?{lock};", (request_id, listing_id),
            ).fetchone()
            if existing is not None:
                return _accept_response(existing, listing, request)
            raise ColoadConflict("Đơn hàng không còn chờ ghép chuyến.")
        if not _is_other_company(request, company_id):
            raise ColoadConflict("Chỉ có thể ghép đơn từ doanh nghiệp khác.")
        if listing["status"] not in BOOKABLE_STATUSES:
            raise ColoadConflict("Chuyến xe không còn mở ghép.")

        evaluation = evaluate_match(listing, request, *_host_energy_settings(conn, listing))
        if evaluation is None:
            raise ColoadConflict("Đơn vượt tải trọng còn trống hoặc có tuyến giao hàng không hợp lệ.")

        remaining = Decimal(str(listing["available_load_kg"])) - Decimal(str(request["weight_kg"]))
        listing_status = "FULL" if remaining == 0 else "PARTIALLY_BOOKED"
        conn.execute("UPDATE coload_listings SET available_load_kg = ?, status = ? WHERE id = ?;",
                     (float(remaining), listing_status, listing_id))
        conn.execute("UPDATE coload_requests SET status = 'MATCHED', matched_listing_id = ? WHERE id = ?;",
                     (listing_id, request_id))
        cursor = conn.execute("""
            INSERT INTO coload_matches (
                match_code, listing_id, request_id, host_company_name, shipper_company_name,
                match_score_pct, detour_distance_km, host_revenue_vnd, shipper_saved_vnd, co2_saved_kg
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?);
        """, (
            f"CLM-{uuid4().hex}", listing_id, request_id, listing["host_company_name"], request["shipper_company_name"],
            evaluation["match_score_pct"], evaluation["detour_distance_km"], evaluation["host_extra_revenue_vnd"],
            evaluation["shipper_saved_vnd"], evaluation["co2_saved_kg"],
        ))
        match = conn.execute("SELECT * FROM coload_matches WHERE id = ?;", (cursor.lastrowid,)).fetchone()
        updated_listing = dict(listing, available_load_kg=float(remaining), status=listing_status)
        updated_request = dict(request, status="MATCHED", matched_listing_id=listing_id)
        return _accept_response(match, updated_listing, updated_request)
