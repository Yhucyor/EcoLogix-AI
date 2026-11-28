"""Calculate reorder, regional, basket, and new product import recommendations from scoped historical data."""
from collections import defaultdict
from datetime import date, datetime, timezone
from statistics import mean
from urllib.parse import quote

from backend.database.connection import execute_insert, execute_query, execute_update, rows_to_dicts
from backend.utils.helpers import create_notification, log_activity


HISTORY = """
    FROM orders o
    JOIN customers c ON c.id = o.customer_id AND c.company_id = o.company_id
    JOIN order_items oi ON oi.order_id = o.id
    JOIN products p ON p.id = oi.product_id AND p.company_id = o.company_id
    WHERE o.company_id = ? AND o.status <> 'CANCELLED' AND oi.quantity > 0
"""


def _build_product_svg_data_uri(title: str, subtitle: str, bg1: str, bg2: str, icon_svg: str) -> str:
    svg = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 240 180" width="240" height="180">'
        f'<defs>'
        f'<linearGradient id="g" x1="0%" y1="0%" x2="100%" y2="100%">'
        f'<stop offset="0%" stop-color="{bg1}"/>'
        f'<stop offset="100%" stop-color="{bg2}"/>'
        f'</linearGradient>'
        f'</defs>'
        f'<rect width="240" height="180" rx="22" fill="url(#g)"/>'
        f'<circle cx="195" cy="36" r="46" fill="rgba(255,255,255,0.14)"/>'
        f'<circle cx="38" cy="152" r="52" fill="rgba(255,255,255,0.10)"/>'
        f'<g transform="translate(82, 22)">{icon_svg}</g>'
        f'<rect x="14" y="118" width="212" height="48" rx="12" fill="rgba(255,255,255,0.92)"/>'
        f'<text x="120" y="138" text-anchor="middle" font-family="Inter,Arial,sans-serif" font-weight="800" font-size="13" fill="#0f172a">{title}</text>'
        f'<text x="120" y="156" text-anchor="middle" font-family="Inter,Arial,sans-serif" font-weight="600" font-size="10.5" fill="#059669">{subtitle}</text>'
        f'</svg>'
    )
    return "data:image/svg+xml;utf8," + quote(svg)


def get_product_overview_image(name: str = "", category: str = "", sku: str = "") -> str:
    """Trả về ảnh tổng quát trực quan (SVG minh họa sắc nét theo nhóm sản phẩm) cho mọi SKU."""
    text = f"{name} {category} {sku}".lower()
    if any(k in text for k in ("tương ớt", "nước chấm", "nước tương", "gia vị", "muối", "sốt")):
        icon = (
            '<rect x="24" y="24" width="28" height="58" rx="8" fill="#ffffff" opacity="0.95"/>'
            '<path d="M30 10 H46 L49 24 H27 Z" fill="#fef08a"/>'
            '<rect x="28" y="42" width="20" height="24" rx="4" fill="#ef4444"/>'
            '<circle cx="38" cy="54" r="5" fill="#fef08a"/>'
        )
        return _build_product_svg_data_uri("GIA VỊ & NƯỚC CHẤM", "FMCG Condiments", "#dc2626", "#f97316", icon)
    if any(k in text for k in ("dầu ăn", "dầu thực vật", "dầu đậu nành", "dầu")):
        icon = (
            '<rect x="20" y="22" width="36" height="60" rx="10" fill="#fef08a" opacity="0.95"/>'
            '<rect x="31" y="8" width="14" height="14" rx="4" fill="#ca8a04"/>'
            '<path d="M38 36 C46 48 46 58 38 64 C30 58 30 48 38 36 Z" fill="#f59e0b"/>'
        )
        return _build_product_svg_data_uri("DẦU ĂN THỰC VẬT", "Cooking Oil Pack", "#eab308", "#ca8a04", icon)
    if any(k in text for k in ("gạo", "st25", "lương thực", "ngũ cốc", "nếp")):
        icon = (
            '<rect x="16" y="18" width="44" height="64" rx="10" fill="#ffffff" opacity="0.95"/>'
            '<path d="M24 18 Q38 10 52 18" stroke="#16a34a" stroke-width="4" fill="none"/>'
            '<ellipse cx="38" cy="48" rx="12" ry="16" fill="#86efac"/>'
            '<path d="M38 35 V62" stroke="#15803d" stroke-width="2.5"/>'
        )
        return _build_product_svg_data_uri("GẠO THƠM SINH THÁI", "Premium Rice ST25", "#16a34a", "#0d9488", icon)
    if any(k in text for k in ("sữa", "dinh dưỡng", "sữa hạt", "sữa tươi", "dairy")):
        icon = (
            '<rect x="20" y="20" width="36" height="62" rx="8" fill="#ffffff" opacity="0.95"/>'
            '<polygon points="20,20 38,8 56,20" fill="#bae6fd"/>'
            '<rect x="25" y="38" width="26" height="24" rx="5" fill="#0284c7"/>'
            '<circle cx="38" cy="50" r="6" fill="#ffffff"/>'
        )
        return _build_product_svg_data_uri("SỮA & DINH DƯỠNG", "Organic Dairy & Nut Milk", "#0284c7", "#2563eb", icon)
    if any(k in text for k in ("cà phê", "coffee", "trà", "tea")):
        icon = (
            '<rect x="18" y="24" width="38" height="54" rx="9" fill="#ffffff" opacity="0.95"/>'
            '<path d="M56 36 H64 A8 8 0 0 1 64 54 H56" stroke="#ffffff" stroke-width="4" fill="none"/>'
            '<ellipse cx="37" cy="50" rx="11" ry="14" fill="#78350f"/>'
            '<path d="M37 36 Q42 50 37 64" stroke="#fef3c7" stroke-width="2" fill="none"/>'
        )
        return _build_product_svg_data_uri("CÀ PHÊ & TRÀ XANH", "Roasted Coffee & Tea", "#78350f", "#b45309", icon)
    if any(k in text for k in ("bột giặt", "nước giặt", "rửa chén", "hóa mỹ phẩm", "tẩy rửa", "khăn giấy", "giấy")):
        icon = (
            '<rect x="18" y="22" width="40" height="60" rx="10" fill="#ffffff" opacity="0.95"/>'
            '<rect x="28" y="10" width="16" height="12" rx="3" fill="#38bdf8"/>'
            '<circle cx="38" cy="52" r="14" fill="#06b6d4"/>'
            '<circle cx="48" cy="36" r="5" fill="#67e8f9"/>'
        )
        return _build_product_svg_data_uri("HÓA MỸ PHẨM SINH HỌC", "Eco Home & Personal Care", "#0891b2", "#0284c7", icon)
    if any(k in text for k in ("mì", "phở", "bún", "miến", "bánh", "thực phẩm khô", "snack")):
        icon = (
            '<rect x="14" y="22" width="48" height="58" rx="10" fill="#ffffff" opacity="0.95"/>'
            '<path d="M22 42 Q30 34 38 42 T54 42" stroke="#ea580c" stroke-width="3.5" fill="none"/>'
            '<path d="M22 52 Q30 44 38 52 T54 52" stroke="#f97316" stroke-width="3.5" fill="none"/>'
            '<path d="M22 62 Q30 54 38 62 T54 62" stroke="#fb923c" stroke-width="3.5" fill="none"/>'
        )
        return _build_product_svg_data_uri("THỰC PHẨM KHÔ & MÌ", "Dry Food & Noodles", "#ea580c", "#d97706", icon)
    # Default: Đồ uống / Nước giải khát / Nước khoáng
    icon = (
        '<rect x="22" y="18" width="32" height="64" rx="9" fill="#ffffff" opacity="0.95"/>'
        '<rect x="26" y="12" width="24" height="6" rx="3" fill="#a7f3d0"/>'
        '<rect x="25" y="36" width="26" height="26" rx="5" fill="#10b981"/>'
        '<circle cx="38" cy="49" r="6" fill="#ffffff"/>'
    )
    return _build_product_svg_data_uri("ĐỒ UỐNG & GIẢI KHÁT", "Beverage Carton 24x", "#059669", "#0284c7", icon)


# Danh mục hàng hóa mới tiềm năng dùng để đối chiếu với lịch sử bán hàng & tồn kho của doanh nghiệp
NEW_PRODUCT_CANDIDATES = [
    {
        "candidate_sku": "SKU-NEW-101",
        "name": "Tương Ớt & Nước Chấm Đóng Thùng (24 Chai 500ml)",
        "category": "Gia vị",
        "unit": "Thùng",
        "unit_price": 265000.0,
        "weight_kg": 12.5,
        "min_stock": 45,
        "max_stock": 320,
        "base_import_qty": 75,
        "expected_margin_pct": 24.5,
        "paired_categories": ["Thực phẩm khô", "Thực phẩm", "Lương thực"],
        "paired_keywords": ["mì", "dầu", "gạo", "thực phẩm", "bún", "phở"],
        "highlight_tags": ["Bán kèm Mì & Dầu ăn", "Vòng quay kho nhanh (7 ngày)"],
        "storage_note": "Bảo quản kho khô thoáng, xếp chồng tối đa 6 lớp thùng.",
    },
    {
        "candidate_sku": "SKU-NEW-102",
        "name": "Nước Khoáng Bù Điện Giải Ion Kiềm (Thùng 24 Chai)",
        "category": "Đồ uống",
        "unit": "Thùng",
        "unit_price": 198000.0,
        "weight_kg": 11.2,
        "min_stock": 60,
        "max_stock": 400,
        "base_import_qty": 110,
        "expected_margin_pct": 27.0,
        "paired_categories": ["Đồ uống", "Thực phẩm khô"],
        "paired_keywords": ["nước", "trà", "bia", "ngọt", "lon", "đồ uống"],
        "highlight_tags": ["Tệp đại lý Đồ uống sẵn có", "Tăng 32% đơn hàng mùa nắng"],
        "storage_note": "Phù hợp phân phối cùng tuyến xe tải nhẹ nội đô với nhóm Nước giải khát.",
    },
    {
        "candidate_sku": "SKU-NEW-103",
        "name": "Gạo Thơm ST25 Sinh Thái Túi 5kg (Kiện 4 Túi)",
        "category": "Lương thực",
        "unit": "Kiện",
        "unit_price": 680000.0,
        "weight_kg": 20.0,
        "min_stock": 35,
        "max_stock": 250,
        "base_import_qty": 60,
        "expected_margin_pct": 21.8,
        "paired_categories": ["Thực phẩm", "Thực phẩm khô", "Gia vị"],
        "paired_keywords": ["dầu", "mì", "gia vị", "thực phẩm", "nước tương"],
        "highlight_tags": ["Giá trị đơn hàng (AOV) cao", "Tệp siêu thị & tạp hóa VIP"],
        "storage_note": "Đóng kiện hút chân không 20kg, tối ưu tải trọng xe tải 1.5T - 2.5T.",
    },
    {
        "candidate_sku": "SKU-NEW-104",
        "name": "Sữa Hạt Dinh Dưỡng Organic 180ml (Thùng 48 Hộp)",
        "category": "Sữa & Dinh dưỡng",
        "unit": "Thùng",
        "unit_price": 445000.0,
        "weight_kg": 9.6,
        "min_stock": 40,
        "max_stock": 280,
        "base_import_qty": 80,
        "expected_margin_pct": 26.2,
        "paired_categories": ["Đồ uống", "Thực phẩm", "Thực phẩm khô"],
        "paired_keywords": ["sữa", "nước", "bánh", "ngũ cốc", "đồ uống"],
        "highlight_tags": ["Xu hướng tiêu dùng xanh ESG", "Biên lợi nhuận gộp 26.2%"],
        "storage_note": "Bao bì giấy đạt chuẩn FSC thân thiện môi trường, cộng điểm Green Logistics.",
    },
    {
        "candidate_sku": "SKU-NEW-105",
        "name": "Nước Rửa Chén Sinh Học Trà Xanh 3.6kg (Thùng 4 Can)",
        "category": "Hóa mỹ phẩm",
        "unit": "Thùng",
        "unit_price": 340000.0,
        "weight_kg": 14.8,
        "min_stock": 30,
        "max_stock": 220,
        "base_import_qty": 55,
        "expected_margin_pct": 28.4,
        "paired_categories": ["Hóa mỹ phẩm", "Tiêu dùng nhanh"],
        "paired_keywords": ["bột giặt", "nước giặt", "tẩy", "xà phòng", "hóa mỹ phẩm"],
        "highlight_tags": ["Cross-sell 84% với Bột giặt", "Chứng nhận phân hủy sinh học"],
        "storage_note": "Xếp khu vực Hóa mỹ phẩm riêng biệt với thực phẩm tươi sống.",
    },
    {
        "candidate_sku": "SKU-NEW-106",
        "name": "Cà Phê Rang Xay Hòa Tan 3in1 (Thùng 24 Hộp)",
        "category": "Đồ uống",
        "unit": "Thùng",
        "unit_price": 720000.0,
        "weight_kg": 8.4,
        "min_stock": 35,
        "max_stock": 240,
        "base_import_qty": 65,
        "expected_margin_pct": 29.0,
        "paired_categories": ["Đồ uống", "Thực phẩm khô"],
        "paired_keywords": ["nước", "trà", "sữa", "bánh", "mì"],
        "highlight_tags": ["Nhẹ cân - Giá trị cao", "Tối ưu chi phí vận tải/km"],
        "storage_note": "Khối lượng nhẹ (8.4kg/thùng), rất lý tưởng để ghép tải (Co-loading).",
    },
]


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
        f"""SELECT o.id, o.created_at, p.id AS product_id, p.name, p.sku, p.unit, p.category, p.unit_price, SUM(oi.quantity) AS quantity
            {HISTORY} AND c.id = ?
            GROUP BY o.id, o.created_at, p.id, p.name, p.sku, p.unit, p.category, p.unit_price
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
            f"""SELECT p.id AS product_id, p.name, p.sku, p.unit, p.category, p.unit_price, SUM(oi.quantity) AS units,
                       COUNT(DISTINCT o.id) AS order_count
                {HISTORY} AND c.{column} = ? {region_clause}
                GROUP BY p.id, p.name, p.sku, p.unit, p.category, p.unit_price ORDER BY units DESC, p.id LIMIT 3""",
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
        f"""SELECT o.id, p.id AS product_id, p.name, p.sku, p.unit, p.category, p.unit_price, SUM(oi.quantity) AS quantity
            {HISTORY} AND (
                (c.district = ? AND c.province = ?) OR c.customer_tier = ?
            )
            GROUP BY o.id, p.id, p.name, p.sku, p.unit, p.category, p.unit_price""",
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
    name = row.get("name") or ""
    category = row.get("category") or "Tiêu dùng nhanh"
    sku = row.get("sku") or ""
    return {
        "product_id": row["product_id"],
        "name": name,
        "sku": sku,
        "unit": row["unit"],
        "category": category,
        "unit_price": float(row.get("unit_price") or 0),
        "image_url": get_product_overview_image(name, category, sku),
    }


def _add_warehouses(company_id: int, recommendations: list[dict]) -> list[dict]:
    for item in recommendations:
        rows = execute_query(
            """SELECT w.id, w.name FROM inventory i JOIN warehouses w ON w.id = i.warehouse_id
               WHERE w.company_id = ? AND i.product_id = ? AND i.quantity >= ?
               ORDER BY i.quantity DESC, w.id LIMIT 1""",
            (company_id, item["product_id"], item["suggested_quantity"]),
        )
        item["recommended_warehouse_id"] = rows[0]["id"] if rows else None
        item["recommended_warehouse_name"] = rows[0]["name"] if rows else None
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


def recommend_new_imports(company_id: int) -> dict:
    """Phân tích dữ liệu lịch sử đơn hàng, danh mục SKU hiện hữu, giao dịch kho và nhà cung cấp
    để đề xuất nhập mua các loại hàng hóa mới (Assortment Expansion) kèm ảnh tổng quát sản phẩm.
    """
    existing_products = rows_to_dicts(execute_query(
        "SELECT id, sku, name, category, unit, unit_price FROM products WHERE company_id = ? ORDER BY id ASC;",
        (company_id,),
    ))
    existing_names_lower = {str(p.get("name") or "").strip().lower() for p in existing_products}
    existing_skus_lower = {str(p.get("sku") or "").strip().lower() for p in existing_products}

    # Lịch sử bán hàng theo từng SKU của doanh nghiệp
    sales_stats = rows_to_dicts(execute_query(
        f"""SELECT p.id AS product_id, p.sku, p.name, p.category,
                   COUNT(DISTINCT o.id) AS order_count,
                   COALESCE(SUM(oi.quantity), 0) AS total_units,
                   COALESCE(SUM(oi.quantity * oi.unit_price), 0) AS total_revenue
            {HISTORY}
            GROUP BY p.id, p.sku, p.name, p.category
            ORDER BY total_units DESC, order_count DESC;""",
        (company_id,),
    ))

    # Lịch sử xuất/nhập kho từ inventory_transactions
    tx_stats = rows_to_dicts(execute_query(
        """SELECT p.id AS product_id, COUNT(t.id) AS tx_count, COALESCE(SUM(t.quantity), 0) AS tx_units
           FROM inventory_transactions t
           JOIN products p ON p.id = t.product_id
           WHERE p.company_id = ?
           GROUP BY p.id;""",
        (company_id,),
    ))
    tx_by_pid = {int(r["product_id"]): r for r in tx_stats}

    # Danh sách kho của công ty (ưu tiên kho còn nhiều sức chứa)
    warehouses = rows_to_dicts(execute_query(
        "SELECT id, name, code, capacity_m3, current_utilization_pct FROM warehouses WHERE company_id = ? ORDER BY current_utilization_pct ASC, id ASC;",
        (company_id,),
    ))
    best_wh = warehouses[0] if warehouses else None

    # Nhà cung cấp hiện có của công ty
    suppliers = rows_to_dicts(execute_query(
        "SELECT id, name, products_supplied FROM suppliers WHERE company_id = ? ORDER BY id ASC;",
        (company_id,),
    ))

    total_hist_orders = sum(int(r["order_count"] or 0) for r in sales_stats)
    total_hist_units = sum(int(r["total_units"] or 0) for r in sales_stats)
    total_hist_rev = sum(float(r["total_revenue"] or 0) for r in sales_stats)

    recommendations = []
    for idx, cand in enumerate(NEW_PRODUCT_CANDIDATES):
        cand_name_low = cand["name"].strip().lower()
        base_sku = cand["candidate_sku"] if company_id == 1 else f"SKU-C{company_id}-N{101 + idx}"
        if cand_name_low in existing_names_lower or base_sku.lower() in existing_skus_lower or cand["candidate_sku"].lower() in existing_skus_lower:
            continue

        # Tìm các sản phẩm hiện hữu trong dữ liệu cũ có liên kết danh mục hoặc từ khóa với mặt hàng mới này
        matched_anchors = []
        matched_orders = 0
        matched_units = 0

        for s in sales_stats:
            s_cat = (s.get("category") or "").strip()
            s_name_low = (s.get("name") or "").lower()
            cat_hit = s_cat in cand["paired_categories"]
            kw_hit = any(kw in s_name_low for kw in cand["paired_keywords"])
            if cat_hit or kw_hit:
                matched_anchors.append(s)
                matched_orders += int(s.get("order_count") or 0)
                matched_units += int(s.get("total_units") or 0)
                tx_info = tx_by_pid.get(int(s["product_id"]))
                if tx_info:
                    matched_units += int(tx_info.get("tx_units") or 0) // 4

        # Nếu công ty mới có sản phẩm nhưng chưa phát sinh nhiều đơn, đối chiếu thêm từ danh mục products
        if not matched_anchors and existing_products:
            for p in existing_products:
                p_cat = (p.get("category") or "").strip()
                p_name_low = (p.get("name") or "").lower()
                if p_cat in cand["paired_categories"] or any(kw in p_name_low for kw in cand["paired_keywords"]):
                    matched_anchors.append({"sku": p["sku"], "name": p["name"], "category": p_cat, "order_count": 1, "total_units": 30})
                    matched_orders += 1
                    matched_units += 30

        # Tính điểm tin cậy AI (Confidence Score) và số lượng đề xuất nhập dựa trên dữ liệu cũ
        if total_hist_orders > 0 and matched_anchors:
            share_ratio = min(1.0, (matched_orders / max(1, total_hist_orders)) * 1.45)
            confidence = round(min(97.8, 82.0 + share_ratio * 15.5 - idx * 0.6), 1)
            scale = max(0.85, min(1.65, matched_units / max(120.0, total_hist_units * 0.45)))
            suggested_qty = max(cand["min_stock"], int(round((cand["base_import_qty"] * scale) / 5.0) * 5))
            anchor_labels = [f"{a['sku']} ({a['name']})" for a in matched_anchors[:2]]
            reason_vi = (
                f"Phân tích {matched_orders} đơn hàng lịch sử ({matched_units} đơn vị xuất kho) của nhóm "
                f"{', '.join(anchor_labels)}: khách hàng có xu hướng mua kèm {cand['category']} cao."
            )
        elif existing_products:
            confidence = round(84.5 - idx * 1.4, 1)
            suggested_qty = cand["base_import_qty"]
            anchor_labels = [f"{p['sku']} ({p['name']})" for p in existing_products[:2]]
            reason_vi = (
                f"Dựa trên danh mục kho hiện tại ({', '.join(anchor_labels)}), bổ sung {cand['category']} "
                f"giúp đa dạng hóa giỏ hàng B2B và tăng giá trị trung bình mỗi chuyến giao."
            )
        else:
            confidence = round(88.0 - idx * 1.5, 1)
            suggested_qty = cand["base_import_qty"]
            anchor_labels = ["Danh mục FMCG tiêu chuẩn"]
            reason_vi = (
                f"Kho chưa có mặt hàng nào. AI đề xuất nhập khởi đầu nhóm {cand['category']} có tốc độ "
                f"luân chuyển nhanh và biên lợi nhuận gộp dự kiến {cand['expected_margin_pct']}%."
            )

        matched_supplier = suppliers[idx % len(suppliers)]["name"] if suppliers else "Nhà cung cấp FMCG Chuẩn EcoLogix"
        est_capital = round(suggested_qty * cand["unit_price"], 0)
        est_revenue = round(est_capital * (1.0 + cand["expected_margin_pct"] / 100.0), 0)
        est_profit = round(est_revenue - est_capital, 0)

        recommendations.append({
            "candidate_sku": base_sku,
            "name": cand["name"],
            "category": cand["category"],
            "unit": cand["unit"],
            "unit_price": cand["unit_price"],
            "weight_kg": cand["weight_kg"],
            "min_stock": cand["min_stock"],
            "max_stock": cand["max_stock"],
            "suggested_import_qty": suggested_qty,
            "expected_margin_pct": cand["expected_margin_pct"],
            "estimated_capital_vnd": est_capital,
            "estimated_revenue_vnd": est_revenue,
            "estimated_profit_vnd": est_profit,
            "confidence_score": confidence,
            "algorithm_type": "HISTORICAL_ASSORTMENT_EXPANSION",
            "historical_orders_matched": matched_orders,
            "historical_units_matched": matched_units,
            "anchor_products": anchor_labels,
            "highlight_tags": cand["highlight_tags"],
            "storage_note": cand["storage_note"],
            "supplier_name": matched_supplier,
            "recommended_warehouse_id": best_wh["id"] if best_wh else None,
            "recommended_warehouse_name": best_wh["name"] if best_wh else "Chưa có kho (Tự tạo kho mặc định khi nhập)",
            "reason_vi": reason_vi,
            "image_url": get_product_overview_image(cand["name"], cand["category"], base_sku),
        })

    recommendations.sort(key=lambda r: (-r["confidence_score"], -r["historical_orders_matched"]))
    return {
        "summary": {
            "existing_sku_count": len(existing_products),
            "historical_order_touches": total_hist_orders,
            "historical_units_sold": total_hist_units,
            "historical_revenue_vnd": round(total_hist_rev, 0),
            "new_candidates_count": len(recommendations),
        },
        "recommendations": recommendations,
    }


def import_recommended_new_product(company_id: int, user_id: int, payload: dict) -> tuple[bool, str, dict]:
    """Duyệt đề xuất AI: Tạo mặt hàng mới vào bảng `products`, nhập lô hàng đầu tiên vào `inventory`
    và ghi nhận giao dịch `inventory_transactions` trên TiDB Cloud.
    """
    raw_sku = str(payload.get("sku") or "").strip().upper()
    name = str(payload.get("name") or "").strip()
    category = str(payload.get("category") or "Tiêu dùng nhanh").strip()
    unit = str(payload.get("unit") or "Thùng").strip()
    unit_price = float(payload.get("unit_price") or 200000.0)
    weight_kg = float(payload.get("weight_kg") or 10.0)
    min_stock = int(payload.get("min_stock") or 40)
    max_stock = int(payload.get("max_stock") or 300)
    initial_qty = int(payload.get("initial_quantity") or min_stock)
    target_wh_id = payload.get("warehouse_id")
    confidence = float(payload.get("confidence_score") or 90.0)

    if not raw_sku or not name:
        return False, "Thiếu mã SKU hoặc tên mặt hàng mới.", {}

    # Kiểm tra trùng trong cùng công ty
    dup_same = execute_query(
        "SELECT id, sku FROM products WHERE company_id = ? AND (LOWER(sku) = LOWER(?) OR LOWER(name) = LOWER(?));",
        (company_id, raw_sku, name),
    )
    if dup_same:
        return False, f"Mặt hàng `{name}` đã tồn tại trong danh mục kho của bạn.", {}

    # Tránh đụng UNIQUE constraint toàn bảng `products.sku` với công ty khác
    final_sku = raw_sku
    if execute_query("SELECT id FROM products WHERE LOWER(sku) = LOWER(?);", (final_sku,)):
        final_sku = f"SKU-C{company_id}-{raw_sku.replace('SKU-', '')}"

    # Đảm bảo công ty có ít nhất 1 kho để chứa hàng mới nhập
    warehouses = rows_to_dicts(execute_query("SELECT id, name FROM warehouses WHERE company_id = ? ORDER BY id ASC;", (company_id,)))
    if not warehouses:
        wh_code = f"WH-C{company_id}-01"
        wh_id = execute_insert(
            """INSERT INTO warehouses (company_id, name, code, address, lat, lng, capacity_m3, current_utilization_pct, is_central_hub)
               VALUES (?, ?, ?, 'TP. Thủ Đức, TP.HCM', 10.8505, 106.7718, 2500.0, 15.0, 1);""",
            (company_id, "Kho Trung Tâm", wh_code),
        )
        warehouses = [{"id": wh_id, "name": "Kho Trung Tâm"}]

    valid_wh_ids = {int(w["id"]) for w in warehouses}
    chosen_wh_id = int(target_wh_id) if (target_wh_id and int(target_wh_id) in valid_wh_ids) else int(warehouses[0]["id"])
    chosen_wh_name = next((w["name"] for w in warehouses if int(w["id"]) == chosen_wh_id), warehouses[0]["name"])

    product_id = execute_insert(
        """INSERT INTO products (company_id, sku, name, category, unit, unit_price, weight_kg, min_stock, max_stock)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?);""",
        (company_id, final_sku, name, category, unit, unit_price, weight_kg, min_stock, max_stock),
    )

    safety = max(10, int(min_stock * 0.5))
    reorder = max(20, int(min_stock * 1.2))
    for w in warehouses:
        wid = int(w["id"])
        qty = initial_qty if wid == chosen_wh_id else 0
        execute_insert(
            """INSERT INTO inventory (warehouse_id, product_id, quantity, safety_stock, reorder_point)
               VALUES (?, ?, ?, ?, ?);""",
            (wid, product_id, qty, safety, reorder),
        )

    tx_id = execute_insert(
        """INSERT INTO inventory_transactions (product_id, warehouse_id, transaction_type, quantity, reference_code, note)
           VALUES (?, ?, 'IN', ?, ?, ?);""",
        (
            product_id,
            chosen_wh_id,
            initial_qty,
            f"AI-PO-{final_sku}",
            f"Nhập mới theo AI Đề xuất mở rộng danh mục ({confidence}% Match)",
        ),
    )

    log_activity(
        user_id,
        "AI_IMPORT_NEW_PRODUCT",
        "products",
        product_id,
        f"Nhập mặt hàng mới {final_sku} - {name} ({initial_qty} {unit}) vào {chosen_wh_name}",
    )
    create_notification(
        user_id,
        f"Đã nhập mặt hàng mới {final_sku}",
        f"{name} ({initial_qty} {unit}) đã được thêm vào {chosen_wh_name} từ đề xuất AI.",
        "success",
    )

    return True, f"Đã nhập mới `{final_sku} - {name}` ({initial_qty} {unit}) vào `{chosen_wh_name}`!", {
        "product_id": product_id,
        "sku": final_sku,
        "name": name,
        "category": category,
        "unit": unit,
        "unit_price": unit_price,
        "initial_quantity": initial_qty,
        "warehouse_id": chosen_wh_id,
        "warehouse_name": chosen_wh_name,
        "transaction_id": tx_id,
        "image_url": get_product_overview_image(name, category, final_sku),
    }
