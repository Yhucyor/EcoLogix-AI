"""Add Dev 1 feature tables on SQLite and TiDB."""


def run_migrations(conn, dialect):
    primary_key = "INTEGER PRIMARY KEY AUTOINCREMENT" if dialect == "sqlite" else "INT NOT NULL AUTO_INCREMENT PRIMARY KEY"
    conn.cursor().execute(f"""
        CREATE TABLE IF NOT EXISTS product_recommendations_log (
            id {primary_key},
            company_id INTEGER NOT NULL,
            customer_id INTEGER NOT NULL,
            recommended_product_id INTEGER NOT NULL,
            recommended_qty INTEGER NOT NULL,
            algorithm_type VARCHAR(64) NOT NULL,
            confidence_score REAL NOT NULL,
            is_accepted INTEGER NOT NULL DEFAULT 0,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    _migrate_international(conn, dialect, primary_key)


def _migrate_international(conn, dialect, primary_key):
    from backend.services.international_service import build_quote

    conn.executescript(f"""
        CREATE TABLE IF NOT EXISTS international_hubs (
            id {primary_key},
            hub_code VARCHAR(32) UNIQUE NOT NULL,
            name TEXT NOT NULL,
            country VARCHAR(64) NOT NULL,
            region VARCHAR(64) NOT NULL,
            hub_type VARCHAR(32) NOT NULL,
            lat REAL NOT NULL,
            lng REAL NOT NULL,
            customs_clearance_hours REAL DEFAULT 24,
            handling_fee_usd REAL DEFAULT 150
        );
        CREATE TABLE IF NOT EXISTS international_shipments (
            id {primary_key},
            company_id INTEGER NOT NULL,
            shipment_code VARCHAR(100) UNIQUE NOT NULL,
            order_id INTEGER,
            origin_hub_id INTEGER,
            destination_hub_id INTEGER,
            transport_mode VARCHAR(32) NOT NULL,
            incoterm VARCHAR(16) DEFAULT 'FOB',
            hs_code VARCHAR(32) DEFAULT '8471.30',
            cargo_weight_tons REAL NOT NULL,
            cargo_volume_cbm REAL DEFAULT 20,
            cargo_value_usd REAL DEFAULT 25000,
            distance_km REAL,
            estimated_transit_days REAL,
            freight_cost_usd REAL,
            customs_duty_usd REAL,
            insurance_usd REAL,
            cbam_carbon_tax_usd REAL DEFAULT 0,
            total_cost_usd REAL,
            total_cost_vnd REAL,
            co2_emission_kg REAL,
            co2_saved_vs_air_kg REAL DEFAULT 0,
            customs_status VARCHAR(32) DEFAULT 'DECLARATION_READY',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE SET NULL,
            FOREIGN KEY (origin_hub_id) REFERENCES international_hubs(id),
            FOREIGN KEY (destination_hub_id) REFERENCES international_hubs(id)
        );
    """)
    cursor = conn.cursor()
    ignore = "INSERT OR IGNORE" if dialect == "sqlite" else "INSERT IGNORE"
    cursor.executemany(
        f"{ignore} INTO international_hubs (hub_code,name,country,region,hub_type,lat,lng) VALUES (?,?,?,?,?,?,?)",
        HUBS,
    )
    cursor.execute("SELECT id,hub_code,region,lat,lng,customs_clearance_hours,handling_fee_usd FROM international_hubs")
    hubs = {row["hub_code"]: dict(row) for row in cursor.fetchall()}
    for number, (origin, destination, mode) in enumerate(DEMO_ROUTES, start=1):
        source, target = hubs[origin], hubs[destination]
        quote = build_quote(source, target, mode, "FOB", "8471.30", 10, 25000)
        values = {
            "company_id": 1, "shipment_code": f"DEMO-INTL-{number:02}", "origin_hub_id": source["id"],
            "destination_hub_id": target["id"], "incoterm": "FOB", "hs_code": "8471.30",
            "cargo_weight_tons": 10, **quote,
        }
        placeholders = ", ".join("?" for _ in values)
        cursor.execute(
            f"{ignore} INTO international_shipments ({', '.join(values)}) VALUES ({placeholders})",
            tuple(values.values()),
        )


HUBS = (
    ("VNCLI", "Cảng Cát Lái", "VN", "ASEAN", "SEAPORT", 10.755, 106.791),
    ("VNCMP", "Cảng Cái Mép - Thị Vải", "VN", "ASEAN", "SEAPORT", 10.505, 107.012),
    ("VNSGN", "Sân bay Tân Sơn Nhất", "VN", "ASEAN", "AIRPORT", 10.818, 106.652),
    ("VNMBA", "Cửa khẩu Mộc Bài", "VN", "ASEAN", "BORDER_GATE", 11.071, 106.180),
    ("VNHNG", "Cửa khẩu Hữu Nghị", "VN", "ASEAN", "BORDER_GATE", 21.970, 106.713),
    ("SGSIN", "Cảng Singapore", "SG", "ASEAN", "SEAPORT", 1.265, 103.817),
    ("CNSHA", "Cảng Thượng Hải", "CN", "EAST_ASIA", "SEAPORT", 30.630, 122.065),
    ("KRPUS", "Cảng Busan", "KR", "EAST_ASIA", "SEAPORT", 35.101, 129.041),
    ("KHPNH", "Phnom Penh", "KH", "ASEAN", "BORDER_GATE", 11.574, 104.939),
    ("THLCH", "Cảng Laem Chabang", "TH", "ASEAN", "SEAPORT", 13.083, 100.884),
    ("NLRTM", "Cảng Rotterdam", "NL", "EU", "SEAPORT", 51.952, 4.142),
    ("DEHAM", "Cảng Hamburg", "DE", "EU", "SEAPORT", 53.522, 9.953),
    ("USLAX", "Cảng Los Angeles", "US", "NORTH_AMERICA", "SEAPORT", 33.740, -118.263),
)
DEMO_ROUTES = (
    ("VNCLI", "SGSIN", "SEA_FCL"),
    ("VNCMP", "CNSHA", "SEA_LCL"),
    ("VNCLI", "KRPUS", "SEA_FCL"),
    ("VNCMP", "NLRTM", "SEA_FCL"),
    ("VNCMP", "USLAX", "SEA_FCL"),
    ("VNMBA", "KHPNH", "ROAD_CROSS_BORDER"),
    ("VNSGN", "SGSIN", "AIR_CARGO"),
)
