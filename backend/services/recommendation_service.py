"""Calculate reorder, regional and basket recommendations from scoped orders."""
from collections import defaultdict
from datetime import date, datetime, timezone
from statistics import mean

from backend.database.connection import execute_query, execute_update, rows_to_dicts


HISTORY = """
    FROM orders o
    JOIN customers c ON c.id = o.customer_id AND c.company_id = o.company_id
    JOIN order_items oi ON oi.order_id = o.id
    JOIN products p ON p.id = oi.product_id AND p.company_id = o.company_id
    WHERE o.company_id = ? AND o.status <> 'CANCELLED' AND oi.quantity > 0
"""


def get_customer(company_id: int, customer_id: int) -> dict | None:
    rows = execute_query(
        "SELECT id, district, province, customer_tier FROM customers WHERE company_id = ? AND id = ?",
        (company_id, customer_id),
    )
    return dict(rows[0]) if rows else None


def get_product(company_id: int, product_id: int) -> bool:
    return bool(execute_query("SELECT id FROM products WHERE company_id = ? AND id = ?", (company_id, product_id)))


def recommend_for_customer(company_id: int, customer: dict) -> list[dict]:
    orders = rows_to_dicts(execute_query(
        f"""SELECT o.id, o.created_at, p.id AS product_id, p.name, p.sku, p.unit, SUM(oi.quantity) AS quantity
            {HISTORY} AND c.id = ?
            GROUP BY o.id, o.created_at, p.id, p.name, p.sku, p.unit
            ORDER BY o.created_at, o.id""",
        (company_id, customer["id"]),
    ))
    if not orders:
        return _regional_trend(company_id, customer)

    by_product = defaultdict(list)
    for order in orders:
        by_product[order["product_id"]].append(order)

    order_count = len({order["id"] for order in orders})
    today = datetime.now(timezone.utc).date()
    result = []
    for product_orders in by_product.values():
        count = len(product_orders)
        dates = [date.fromisoformat(str(order["created_at"])[:10]) for order in product_orders if order["created_at"]]
        cycle = (dates[-1] - dates[0]).days / (len(dates) - 1) if len(dates) > 1 else None
        elapsed = max(0, (today - dates[-1]).days) if dates else None
        due = bool(cycle and elapsed >= 0.8 * cycle)
        result.append({
            **_product_fields(product_orders[0]),
            "order_count": count,
            "suggested_quantity": int(mean(int(order["quantity"]) for order in product_orders) + 0.5),
            "avg_cycle_days": round(cycle, 2) if cycle is not None else None,
            "days_since_last_order": elapsed,
            "reorder_due": due,
            "algorithm_type": "CUSTOMER_AFFINITY",
            "confidence_score": round(100 * count / order_count, 2),
            "reason_vi": f"Khách đã đặt {count} lần" + (" · Sắp đến kỳ đặt lại" if due else ""),
        })
    result.sort(key=lambda item: (-item["reorder_due"], -item["order_count"], item["product_id"]))
    return _add_warehouses(company_id, result[:3])


def _regional_trend(company_id: int, customer: dict) -> list[dict]:
    for column in ("district", "province"):
        area = customer[column]
        if not area:
            continue
        region_clause = " AND c.province = ?" if column == "district" and customer["province"] else ""
        params = (company_id, area, customer["province"]) if region_clause else (company_id, area)
        rows = rows_to_dicts(execute_query(
            f"""SELECT p.id AS product_id, p.name, p.sku, p.unit, SUM(oi.quantity) AS units,
                       COUNT(DISTINCT o.id) AS order_count
                {HISTORY} AND c.{column} = ? {region_clause}
                GROUP BY p.id, p.name, p.sku, p.unit ORDER BY units DESC, p.id LIMIT 3""",
            params,
        ))
        if rows:
            return _add_warehouses(company_id, [{
                **_product_fields(row),
                "suggested_quantity": int(int(row["units"]) / row["order_count"] + 0.5),
                "algorithm_type": "REGIONAL_TREND",
                "confidence_score": round(100 * row["units"] / rows[0]["units"], 2),
                "reason_vi": f"Bán chạy tại {area}",
            } for row in rows])
    return []


def recommend_cross_sell(company_id: int, customer: dict, product_id: int) -> list[dict]:
    rows = rows_to_dicts(execute_query(
        f"""SELECT o.id, p.id AS product_id, p.name, p.sku, p.unit, SUM(oi.quantity) AS quantity
            {HISTORY} AND (
                (c.district = ? AND c.province = ?) OR c.customer_tier = ?
            )
            GROUP BY o.id, p.id, p.name, p.sku, p.unit""",
        (company_id, customer["district"], customer["province"], customer["customer_tier"]),
    ))
    source_orders = {row["id"] for row in rows if row["product_id"] == product_id}
    if not source_orders:
        return []
    order_count = len({row["id"] for row in rows})
    by_product = defaultdict(list)
    for row in rows:
        if row["product_id"] != product_id:
            by_product[row["product_id"]].append(row)
    result = []
    for orders in by_product.values():
        together = [row for row in orders if row["id"] in source_orders]
        if not together:
            continue
        confidence = len(together) / len(source_orders)
        result.append({
            **_product_fields(together[0]),
            "suggested_quantity": int(mean(int(row["quantity"]) for row in together) + 0.5),
            "algorithm_type": "MARKET_BASKET",
            "confidence_score": round(confidence * 100, 2),
            "confidence_pct": round(confidence * 100, 2),
            "lift_score": round(confidence * order_count / len(orders), 3),
            "reason_vi": f"Đặt cùng trong {len(together)} đơn của nhóm khách hàng tương tự",
        })
    result.sort(key=lambda item: (-item["confidence_pct"], -item["lift_score"], item["product_id"]))
    return _add_warehouses(company_id, result[:3])


def _product_fields(row: dict) -> dict:
    return {key: row[key] for key in ("product_id", "name", "sku", "unit")}


def _add_warehouses(company_id: int, recommendations: list[dict]) -> list[dict]:
    for item in recommendations:
        rows = execute_query(
            """SELECT w.id FROM inventory i JOIN warehouses w ON w.id = i.warehouse_id
               WHERE w.company_id = ? AND i.product_id = ? AND i.quantity >= ?
               ORDER BY i.quantity DESC, w.id LIMIT 1""",
            (company_id, item["product_id"], item["suggested_quantity"]),
        )
        item["recommended_warehouse_id"] = rows[0]["id"] if rows else None
    return recommendations


def record_feedback(company_id: int, customer_id: int, product_id: int, quantity: int, algorithm: str, confidence: float) -> bool:
    return bool(execute_update(
        """INSERT INTO product_recommendations_log
               (company_id, customer_id, recommended_product_id, recommended_qty, algorithm_type, confidence_score, is_accepted)
           SELECT c.company_id, c.id, p.id, ?, ?, ?, 1
           FROM customers c JOIN products p ON p.company_id = c.company_id
           WHERE c.company_id = ? AND c.id = ? AND p.id = ?""",
        (quantity, algorithm, confidence, company_id, customer_id, product_id),
    ))
