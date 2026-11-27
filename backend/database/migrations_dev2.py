"""Add vehicle co-loading settings to SQLite and TiDB."""

from backend.database.models import _ensure_column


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
