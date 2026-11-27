"""Migrate vehicle co-loading settings and the B2B marketplace."""

from backend.database.connection import get_db
from backend.database.models import _ensure_column


DEMO_HOST_TAX_CODE = "0317892345"
DEMO_REQUEST_PREFIX = "DEMO-CL-REQ-"
DEMO_LISTING_PREFIX = "DEMO-CL-TRIP-"


def run_migrations(conn, dialect):
    cursor = conn.cursor()
    if dialect == "sqlite":
        if not conn.in_transaction:
            cursor.execute("BEGIN IMMEDIATE;")
        cursor.execute("PRAGMA table_info(vehicles);")
        existing = {row[1] for row in cursor.fetchall()}
        location_type = "TEXT"
    else:
        cursor.execute(
            "SELECT COLUMN_NAME FROM information_schema.COLUMNS "
            "WHERE TABLE_SCHEMA = DATABASE() AND TABLE_NAME = 'vehicles';"
        )
        existing = {row[0] for row in cursor.fetchall()}
        # TiDB does not support literal defaults on TEXT columns.
        location_type = "VARCHAR(255)"

    definitions = {
        "coloading_mode": "VARCHAR(32) DEFAULT 'DISABLED'",
        "current_load_kg": "REAL DEFAULT 0",
        "available_capacity_kg": "REAL DEFAULT 1500",
        "origin_location": f"{location_type} DEFAULT 'Biên Hòa, Đồng Nai'",
        "origin_lat": "REAL",
        "origin_lng": "REAL",
        "dest_location": f"{location_type} DEFAULT 'Kho Tổng TP. Thủ Đức'",
        "dest_lat": "REAL",
        "dest_lng": "REAL",
        "coload_rate_per_ton_km": "REAL DEFAULT 11000",
    }
    for name, definition in definitions.items():
        if dialect == "sqlite":
            _ensure_column(cursor, "vehicles", name, definition, dialect, {"vehicles": existing})
        elif name not in existing:
            cursor.execute(f"ALTER TABLE vehicles ADD COLUMN IF NOT EXISTS {name} {definition};")

    capacity = (
        "CASE WHEN COALESCE(max_load_kg, 0) > COALESCE(current_load_kg, 0) "
        "THEN max_load_kg - COALESCE(current_load_kg, 0) ELSE 0 END"
    )
    cursor.execute(
        f"UPDATE vehicles SET available_capacity_kg = {capacity} "
        f"WHERE available_capacity_kg IS NULL OR available_capacity_kg <> {capacity};"
    )

    _create_marketplace_tables(cursor, dialect)
    _seed_marketplace(cursor, dialect)


def _create_marketplace_tables(cursor, dialect):
    sqlite = dialect == "sqlite"
    primary_key = "INTEGER PRIMARY KEY AUTOINCREMENT" if sqlite else "INT AUTO_INCREMENT PRIMARY KEY"
    real = "REAL" if sqlite else "DOUBLE"
    listing_index = "" if sqlite else ", INDEX idx_coload_listings_status (status)"
    request_index = "" if sqlite else ", INDEX idx_coload_requests_status (status)"
    match_index = "" if sqlite else ", INDEX idx_coload_matches_listing (listing_id)"

    cursor.execute(f"""
        CREATE TABLE IF NOT EXISTS coload_listings (
            id {primary_key},
            listing_code VARCHAR(100) UNIQUE,
            company_id INTEGER,
            host_company_name TEXT NOT NULL,
            vehicle_id INTEGER,
            plate_number VARCHAR(64),
            vehicle_type TEXT,
            fuel_type VARCHAR(32) NOT NULL DEFAULT 'Diesel',
            trip_mode VARCHAR(32) NOT NULL DEFAULT 'BACKHAUL_EMPTY',
            origin_name TEXT NOT NULL,
            origin_lat {real} NOT NULL,
            origin_lng {real} NOT NULL,
            dest_name TEXT NOT NULL,
            dest_lat {real} NOT NULL,
            dest_lng {real} NOT NULL,
            max_load_kg DECIMAL(12, 3) NOT NULL,
            available_load_kg DECIMAL(12, 3) NOT NULL,
            departure_window VARCHAR(64) NOT NULL DEFAULT '13:00 - 17:00',
            rate_per_ton_km {real} NOT NULL DEFAULT 11000,
            discount_pct {real} NOT NULL DEFAULT 35.0,
            status VARCHAR(32) NOT NULL DEFAULT 'OPEN',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            {listing_index}
        );
    """)
    cursor.execute(f"""
        CREATE TABLE IF NOT EXISTS coload_requests (
            id {primary_key},
            request_code VARCHAR(100) UNIQUE NOT NULL,
            shipper_company_id INTEGER,
            shipper_company_name TEXT NOT NULL,
            cargo_description TEXT NOT NULL,
            weight_kg DECIMAL(12, 3) NOT NULL,
            pickup_name TEXT NOT NULL,
            pickup_lat {real} NOT NULL,
            pickup_lng {real} NOT NULL,
            dropoff_name TEXT NOT NULL,
            dropoff_lat {real} NOT NULL,
            dropoff_lng {real} NOT NULL,
            time_window VARCHAR(64) NOT NULL DEFAULT '13:30 - 16:30',
            standalone_cost_vnd {real},
            offered_coload_fee_vnd {real},
            status VARCHAR(32) NOT NULL DEFAULT 'WAITING_MATCH',
            matched_listing_id INTEGER,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            {request_index}
        );
    """)
    cursor.execute(f"""
        CREATE TABLE IF NOT EXISTS coload_matches (
            id {primary_key},
            match_code VARCHAR(100) UNIQUE NOT NULL,
            listing_id INTEGER NOT NULL,
            request_id INTEGER UNIQUE NOT NULL,
            host_company_name TEXT,
            shipper_company_name TEXT,
            match_score_pct {real},
            detour_distance_km {real},
            host_revenue_vnd {real},
            shipper_saved_vnd {real},
            co2_saved_kg {real},
            status VARCHAR(32) NOT NULL DEFAULT 'CONFIRMED',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            {match_index}
        );
    """)
    if sqlite:
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_coload_listings_status ON coload_listings (status);")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_coload_requests_status ON coload_requests (status);")
        cursor.execute("CREATE INDEX IF NOT EXISTS idx_coload_matches_listing ON coload_matches (listing_id);")


def _seed_marketplace(cursor, dialect):
    bien_hoa = ("KCN Amata, Biên Hòa", 10.9423, 106.8833)
    di_an = ("KCN Sóng Thần, Dĩ An", 10.9067, 106.7725)
    thu_duc = ("Kho Thủ Đức", 10.8505, 106.7718)
    long_thanh = ("KCN Long Thành", 10.7911, 106.9608)
    tan_uyen = ("KCN Nam Tân Uyên", 11.0635, 106.7518)
    long_an = ("Bến Lức, Long An", 10.6381, 106.4865)

    listings = [
        ("01", "60C-341.12", "BACKHAUL_EMPTY", bien_hoa, thu_duc, 1000, 1000),
        ("02", "61C-772.89", "PARTIAL_LOAD", tan_uyen, thu_duc, 2500, 1800),
        ("03", "51C-892.45", "BACKHAUL_EMPTY", long_thanh, di_an, 1500, 1500),
        ("04", "50H-128.91", "PARTIAL_LOAD", di_an, long_an, 2500, 900),
    ]
    green = "Công ty Thực phẩm Xanh Bình Dương"
    packaging = "Công ty Bao bì Đồng Nai"
    produce = "Nông sản Long Thành"
    requests = [
        ("01", green, "Thực phẩm đóng gói", 600, di_an, thu_duc, "13:30 - 16:30", 650000),
        ("02", packaging, "Thùng carton", 1000, bien_hoa, di_an, "13:00 - 15:00", 800000),
        ("03", produce, "Rau củ đóng thùng", 1400, long_thanh, thu_duc, "14:00 - 17:00", 1100000),
        ("04", green, "Ngũ cốc", 450, tan_uyen, di_an, "08:00 - 10:00", 700000),
        ("05", packaging, "Cuộn bao bì giấy", 400, long_an, thu_duc, "14:30 - 16:30", 900000),
        ("06", produce, "Trái cây đóng kiện", 800, long_thanh, bien_hoa, "13:00 - 16:00", 1000000),
    ]
    if dialect == "sqlite":
        listing_conflict = "ON CONFLICT(listing_code) DO NOTHING"
        request_conflict = "ON CONFLICT(request_code) DO NOTHING"
    else:
        listing_conflict = "ON DUPLICATE KEY UPDATE listing_code = listing_code"
        request_conflict = "ON DUPLICATE KEY UPDATE request_code = request_code"

    cursor.executemany(f"""
        INSERT INTO coload_listings (
            listing_code, host_company_name, plate_number, trip_mode,
            origin_name, origin_lat, origin_lng, dest_name, dest_lat, dest_lng,
            max_load_kg, available_load_kg
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?) {listing_conflict};
    """, [
        (DEMO_LISTING_PREFIX + code, "Công Ty TNHH Phân Phối & Logistics Xanh EcoLogix",
         plate, mode, *origin, *dest, max_load, available)
        for code, plate, mode, origin, dest, max_load, available in listings
    ])
    cursor.executemany(f"""
        INSERT INTO coload_requests (
            request_code, shipper_company_name, cargo_description, weight_kg,
            pickup_name, pickup_lat, pickup_lng, dropoff_name, dropoff_lat, dropoff_lng,
            time_window, standalone_cost_vnd
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?) {request_conflict};
    """, [
        (DEMO_REQUEST_PREFIX + code, company, cargo, weight, *pickup, *dropoff, window, cost)
        for code, company, cargo, weight, pickup, dropoff, window, cost in requests
    ])


def bind_demo_listings():
    """Link sample listings after the app has initialized its demo company."""
    with get_db() as conn:
        owner = conn.execute("SELECT id FROM companies WHERE tax_code = ?;", (DEMO_HOST_TAX_CODE,)).fetchone()
        owner_id = owner["id"] if owner else None
        conn.execute("""
            UPDATE coload_listings SET company_id = ?
            WHERE listing_code LIKE ?
              AND (company_id <> ? OR (company_id IS NULL AND ? IS NOT NULL)
                   OR (company_id IS NOT NULL AND ? IS NULL));
        """, (owner_id, DEMO_LISTING_PREFIX + "%", owner_id, owner_id, owner_id))
