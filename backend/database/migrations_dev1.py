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
