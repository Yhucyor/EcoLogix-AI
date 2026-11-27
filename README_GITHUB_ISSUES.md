# 📋 README: BỘ TEMPLATE SAO CHÉP GITHUB ISSUES CHO 2 DEV (CHUẨN FORMAT GITHUB)

Tài liệu này được thiết kế tối ưu để bạn **sao chép (Copy & Paste) trực tiếp lên GitHub Issues** mà **không bị lỗi hiển thị** (đã loại bỏ các ký tự LaTeX phức tạp, thẻ HTML lỗi, và chuẩn hóa Checklist `- [ ]` để GitHub tự động tạo thanh tiến độ công việc).

---

## 💡 HƯỚNG DẪN SAO CHÉP LÊN GITHUB KHÔNG LỖI FORMAT
1. Mở file này trong VS Code (ở chế độ soạn thảo bình thường hoặc chế độ Preview `Ctrl + Shift + V`).
2. Với mỗi Issue bên dưới:
   - **Bước 1:** Copy dòng trong khung **Tiêu đề (Issue Title)** dán vào ô `Add a title` trên GitHub.
   - **Bước 2:** Copy toàn bộ nội dung bên trong khung **Nội dung (Issue Body)** (từ dòng `## 🎯 Mục tiêu...` đến hết phần `## ✅ Checklist Nghiệm thu`) dán vào ô `Add a description` trên GitHub.
   - **Bước 3:** Gắn **Labels** và phân công **Assignee** (Dev 1 hoặc Dev 2).

---

## 🗺️ BẢNG TỔNG HỢP PHÂN CÔNG 2 DEV (0% XUNG ĐỘT CODE)

| Mã Issue | Phụ trách | Nhánh Git (Branch) | Tính năng | Các File Độc Quyền (Không trùng lặp) |
| :--- | :--- | :--- | :--- | :--- |
| **Issue #0** | **Team Lead** | `main` | Khởi tạo Hook chống xung đột | `backend/main.py`, `backend/database/models.py`, `frontend/index.html`, `frontend/pages/App.jsx` |
| **Issue #1** | **Dev 1** | `feat/dev1-order-recommendations` | Tính năng 1 (Backend AI) | `backend/database/migrations_dev1.py`, `backend/services/recommendation_service.py`, `backend/routers/recommendations.py`, `backend/services/order_service.py` |
| **Issue #2** | **Dev 1** | `feat/dev1-order-recommendations` | Tính năng 1 (Frontend UI) | `frontend/pages/OrdersPage.jsx`, `frontend/pages/PartnersPage.jsx` |
| **Issue #3** | **Dev 1** | `feat/dev1-international-shipping` | Tính năng 2 (Backend Quốc tế) | `backend/database/migrations_dev1.py`, `backend/services/international_service.py`, `backend/routers/international.py` |
| **Issue #4** | **Dev 1** | `feat/dev1-international-shipping` | Tính năng 2 (Frontend Quốc tế) | `frontend/pages/InternationalPage.jsx`, `tests/test_dev1_reco_intl.py` |
| **Issue #5** | **Dev 2** | `feat/dev2-vehicle-coloading` | Tính năng 3 (Đội xe Ghép chuyến) | `backend/database/migrations_dev2.py`, `backend/services/vehicle_service.py`, `backend/routers/vehicles.py`, `frontend/pages/VehiclesPage.jsx` |
| **Issue #6** | **Dev 2** | `feat/dev2-coloading-engine` | Tính năng 3 (AI Khớp lệnh Ghép) | `backend/database/migrations_dev2.py`, `backend/services/coloading_service.py`, `backend/routers/coloading.py` |
| **Issue #7** | **Dev 2** | `feat/dev2-coloading-ui` | Tính năng 3 (Sàn Ghép chuyến UI) | `frontend/pages/ColoadingPage.jsx`, `tests/test_dev2_coloading.py` |
| **Issue #8** | **Dev 2** | `feat/dev2-coloading-ui` | Tính năng 3 (Tích hợp VRP Ghép) | `backend/services/routing_service.py`, `frontend/pages/RoutingPage.jsx` |

---
---

# 🛠️ ISSUE #0 (DÀNH CHO TEAM LEAD TRƯỚC KHI 2 DEV TÁCH NHÁNH)

### 📌 Tiêu đề (Copy dán vào Title):
```text
[Foundation] Khởi tạo Plugin Hooks tự động nạp Migration, Router & View để chống xung đột code cho 2 Dev
```

### 🏷️ Labels gợi ý:
`architecture`, `foundation`, `zero-conflict`

### 📄 Nội dung (Copy toàn bộ khung bên dưới dán vào Description):
````markdown
## 🎯 Mục tiêu
Thiết lập cơ chế tự động nạp (Auto-discovery Hooks) trong 4 file trung tâm trên nhánh `main` trước khi 2 Dev tách nhánh. Nhờ commit này, trong suốt quá trình phát triển 3 tính năng mới, **Dev 1 và Dev 2 không ai phải chỉnh sửa 4 file dùng chung**, đảm bảo tỉ lệ xung đột khi Merge Pull Request bằng 0%.

## 🛠️ Các thay đổi cần thực hiện trên nhánh `main`

### 1. Tự động chạy Migration riêng của từng Dev (`backend/database/models.py`)
Thêm đoạn nạp động vào cuối hàm `init_database()`:
```python
for mig_mod in ("backend.database.migrations_dev1", "backend.database.migrations_dev2"):
    try:
        mod = __import__(mig_mod, fromlist=["run_migrations"])
        mod.run_migrations(conn, dialect)
    except ImportError:
        pass
```

### 2. Tự động gắn Router mới của từng Dev (`backend/main.py`)
Thêm đoạn nạp động sau vòng lặp `app.include_router(router)` và mở rộng `SPA_ROUTES`:
```python
for opt_router_mod in (
    "backend.routers.recommendations",
    "backend.routers.international",
    "backend.routers.coloading",
):
    try:
        mod = __import__(opt_router_mod, fromlist=["router"])
        app.include_router(mod.router)
    except ImportError:
        pass
```
- Bổ sung `"/international"` và `"/coloading"` vào `SPA_ROUTES` trong `backend/main.py`.

### 3. Khai báo sẵn View tùy chọn (`frontend/index.html` & `frontend/pages/App.jsx`)
- Trong `frontend/index.html`: Cho phép nạp tùy chọn `/pages/InternationalPage.jsx` và `/pages/ColoadingPage.jsx` (nếu file chưa tồn tại thì bỏ qua không báo lỗi).
- Trong `frontend/pages/App.jsx`: Thêm đường dẫn `/international` (`InternationalView`) và `/coloading` (`ColoadingView`) với kiểm tra an toàn `typeof InternationalView !== 'undefined'`.

## ✅ Checklist Nghiệm thu
- [ ] Ứng dụng vẫn chạy bình thường tại `http://localhost:3000` khi các file của Dev 1 và Dev 2 chưa được tạo.
- [ ] Khi Dev 1 hoặc Dev 2 thêm file mới vào đúng đường dẫn, hệ thống tự động nhận diện DB, API và Giao diện mà không cần sửa `main.py` hay `models.py`.
````

---
---

# 👨‍💻 PHẦN CỦA DEV 1: THƯƠNG MẠI THÔNG MINH & VẬN TẢI QUỐC TẾ (ISSUES #1 → #4)

---

## 🟢 ISSUE #1 (DEV 1 - BACKEND)

### 📌 Tiêu đề (Copy dán vào Title):
```text
[Feat 1 - Backend] Xây dựng AI Order Recommendation Engine (Đề xuất hàng hóa dựa vào dữ liệu lịch sử đơn hàng)
```

### 🏷️ Labels gợi ý:
`enhancement`, `backend`, `ai-recommendation`, `dev-1`

### 📄 Nội dung (Copy toàn bộ khung bên dưới dán vào Description):
````markdown
## 🎯 Mục tiêu Nghiệp vụ
Phát triển hệ thống AI đề xuất hàng hóa (SKU), số lượng đặt tối ưu và kho xuất hàng dựa trên dữ liệu lịch sử từ bảng `orders`, `order_items`, `customers`, `products` và `inventory`. Giúp nhân viên điều phối và khách hàng B2B lên đơn nhanh chóng, tăng giá trị đơn hàng (Cross-sell) và dự đoán chu kỳ đặt lại hàng.

## 📁 Phạm vi File được phép tạo/sửa (Độc quyền Dev 1)
- `backend/database/migrations_dev1.py` *(Tạo mới)*
- `backend/services/recommendation_service.py` *(Tạo mới)*
- `backend/routers/recommendations.py` *(Tạo mới)*
- `backend/services/order_service.py` *(Cập nhật bổ sung)*

> ⚠️ **Lưu ý chống xung đột:** Không chỉnh sửa `vehicle_service.py`, `routing_service.py` hoặc các file thuộc phạm vi của Dev 2.

## 🧠 Chi tiết Thuật toán & Logic Xử lý

### 1. Phân tích Hành vi Mua lặp lại của Khách hàng (Customer Affinity & Reorder Cycle)
- Truy vấn lịch sử `orders` (`status != 'CANCELLED'`) và `order_items` theo `customer_id`.
- Tính toán cho từng `product_id`:
  - `order_count`: Số lần khách hàng đã đặt SKU này.
  - `suggested_quantity`: Trung bình số lượng mỗi lần đặt `ROUND(AVG(oi.quantity))`.
  - `avg_cycle_days`: Chu kỳ trung bình giữa các lần đặt hàng và `days_since_last_order` (số ngày từ lần đặt cuối).
  - Gắn nhãn cảnh báo `"Sắp đến kỳ đặt lại"` nếu `days_since_last_order >= 0.8 * avg_cycle_days`.

### 2. Phân tích Giỏ hàng & Sản phẩm Mua kèm (Market Basket Co-occurrence)
- Phân tích các cặp sản phẩm `(product_A, product_B)` thường xuất hiện cùng nhau trong cùng một đơn hàng hoặc được mua bởi các khách hàng có cùng `district` / `customer_tier`.
- Tính điểm tương quan (`confidence_pct`, `lift_score`) để gợi ý Top 3 sản phẩm mua kèm khi người dùng đang chọn một sản phẩm.

### 3. Xử lý Khách hàng mới (Cold-Start Regional Trend) & Gợi ý Kho xuất
- Nếu khách hàng chưa có lịch sử đơn hàng, tự động lấy **Top 3 SKU bán chạy nhất tại Quận/Tỉnh (`district`/`province`)** của khách hàng đó.
- Đối chiếu bảng `inventory` để đề xuất luôn `recommended_warehouse_id` đang còn đủ tồn kho khả dụng.

## 🗄️ Database Schema (`backend/database/migrations_dev1.py`)
```sql
CREATE TABLE IF NOT EXISTS product_recommendations_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_id INTEGER DEFAULT 1,
    customer_id INTEGER,
    recommended_product_id INTEGER,
    recommended_qty INTEGER,
    algorithm_type VARCHAR(64), -- 'CUSTOMER_AFFINITY', 'MARKET_BASKET', 'REGIONAL_TREND'
    confidence_score REAL,
    is_accepted INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## 🔌 Thiết kế REST API (`backend/routers/recommendations.py`)
- `GET /api/recommendations/customer/{customer_id}`
  - Trả về danh sách Top SKU đề xuất cho khách hàng kèm `suggested_quantity`, `confidence_score`, `recommended_warehouse_id`, `reason_vi`.
- `GET /api/recommendations/cross-sell?product_id={id}&customer_id={cid}`
  - Trả về danh sách các SKU thường được mua kèm với `product_id`.
- `POST /api/recommendations/feedback`
  - Ghi nhận sự kiện khi người dùng bấm "Áp dụng đề xuất" để lưu log cải thiện độ chính xác.

## ✅ Checklist Nghiệm thu
- [ ] Khởi tạo thành công bảng `product_recommendations_log` qua `migrations_dev1.py` tương thích cả SQLite và TiDB/MySQL.
- [ ] API `/api/recommendations/customer/{customer_id}` trả về kết quả chính xác cho cả khách hàng cũ và khách hàng mới (Cold-start).
- [ ] API `/api/recommendations/cross-sell` gợi ý đúng các mặt hàng liên quan kèm lý do tiếng Việt rõ ràng.
- [ ] Thời gian phản hồi các API dưới 150ms.
````

---

## 🟢 ISSUE #2 (DEV 1 - FRONTEND)

### 📌 Tiêu đề (Copy dán vào Title):
```text
[Feat 1 - Frontend] Tích hợp giao diện "AI Đề xuất Hàng hóa 1-Click & Mua kèm" vào OrdersPage và PartnersPage
```

### 🏷️ Labels gợi ý:
`enhancement`, `frontend`, `ui-ux`, `dev-1`

### 📄 Nội dung (Copy toàn bộ khung bên dưới dán vào Description):
````markdown
## 🎯 Mục tiêu Giao diện
Tích hợp trực tiếp hệ thống gợi ý hàng hóa AI vào quy trình tạo đơn hàng trên trang `OrdersPage.jsx` và trang quản lý khách hàng `PartnersPage.jsx`, giúp người dùng chỉ cần 1 cú click để điền tự động mặt hàng, số lượng tối ưu và kho xuất hàng.

## 📁 Phạm vi File được phép sửa (Độc quyền Dev 1)
- `frontend/pages/OrdersPage.jsx`
- `frontend/pages/PartnersPage.jsx`

> ⚠️ **Quy tắc bắt buộc của dự án:** Hệ thống Frontend biên dịch trực tiếp bằng `@babel/standalone` trong trình duyệt. **Tuyệt đối KHÔNG dùng câu lệnh `import` hoặc `export`** trong file `.jsx` (sử dụng `const { useState, useEffect, useRef, useMemo } = React;` và `Object.assign(window, { ... })`).

## 🖥️ Chi tiết Thiết kế UI/UX

### 1. Khung "🤖 AI Đề xuất Hàng hóa từ Lịch sử Đơn cũ" trên `OrdersPage.jsx`
- Trong form **"➕ Tạo Đơn Hàng Mới (Trừ Kho)"**, mỗi khi người dùng thay đổi **Khách hàng (`customer_id`)**:
  - Tự động gọi API `GET /api/recommendations/customer/{customer_id}`.
  - Hiển thị danh sách thẻ gợi ý ngay dưới ô chọn khách hàng, mỗi thẻ gồm:
    - Mã SKU & Tên sản phẩm.
    - Số lượng đặt trung bình gợi ý (VD: `Đề xuất: 45 Thùng`).
    - Huy hiệu độ khớp (VD: `94% Match` hoặc `🔥 Sắp đến kỳ đặt lại`).
    - Lý do gợi ý (VD: *"Khách đã đặt 5 lần trong 60 ngày qua"*).
    - Nút **"⚡ Áp dụng"**: Khi bấm vào sẽ tự động điền `product_id`, `quantity` và `warehouse_id` vào form tạo đơn và gọi `POST /api/recommendations/feedback`.

### 2. Gợi ý "💡 Sản phẩm thường đặt kèm (Cross-sell)" trên `OrdersPage.jsx`
- Khi người dùng chọn một `product_id` trong form tạo đơn, gọi `GET /api/recommendations/cross-sell?product_id=...` và hiển thị các chip gợi ý sản phẩm mua kèm ngay bên dưới.

### 3. Tab Dự báo Mua hàng trong Modal Khách hàng trên `PartnersPage.jsx`
- Khi bấm xem lịch sử đơn hàng của một khách hàng trong `PartnersPage.jsx`, hiển thị thêm mục **"📦 Đề xuất mặt hàng cho kỳ đặt tiếp theo"** của khách hàng đó.

## ✅ Checklist Nghiệm thu
- [ ] Không chứa bất kỳ từ khóa `import` hoặc `export` nào trong `OrdersPage.jsx` và `PartnersPage.jsx`.
- [ ] Khi đổi khách hàng trong dropdown, danh sách SKU gợi ý tự động cập nhật mượt mà.
- [ ] Bấm nút "Áp dụng" tự động điền đúng Sản phẩm, Số lượng và Kho xuất vào form tạo đơn.
- [ ] Giao diện đồng bộ với hệ màu Tailwind CSS (`brand-600`, `emerald-50`, `sky-100`) của EcoLogix AI.
````

---

## 🟢 ISSUE #3 (DEV 1 - BACKEND)

### 📌 Tiêu đề (Copy dán vào Title):
```text
[Feat 2 - Backend] Xây dựng hệ thống Vận chuyển Quốc tế Đa phương thức, Cảng quốc tế, Incoterms 2020 & Thuế Carbon CBAM
```

### 🏷️ Labels gợi ý:
`enhancement`, `backend`, `international-shipping`, `esg-cbam`, `dev-1`

### 📄 Nội dung (Copy toàn bộ khung bên dưới dán vào Description):
````markdown
## 🎯 Mục tiêu Nghiệp vụ
Mở rộng phạm vi hoạt động của EcoLogix AI từ vận tải nội địa ra **Vận chuyển Quốc tế Đa phương thức (Cross-Border & Multimodal Logistics)**. Hỗ trợ quản lý cảng biển/sân bay/cửa khẩu quốc tế, 4 phương thức vận tải (Tàu biển, Hàng không, Đường sắt liên vận, Đường bộ xuyên biên giới), điều kiện thương mại quốc tế **Incoterms 2020**, thông quan hải quan và tính toán phát thải CO₂ quốc tế kèm chi phí chứng chỉ **CBAM (Cơ chế điều chỉnh biên giới carbon của EU)**.

## 📁 Phạm vi File được phép tạo/sửa (Độc quyền Dev 1)
- `backend/database/migrations_dev1.py` *(Bổ sung bảng vận tải quốc tế & seed dữ liệu)*
- `backend/services/international_service.py` *(Tạo mới)*
- `backend/routers/international.py` *(Tạo mới)*

## 🌍 Chi tiết Nghiệp vụ & Công thức Tính toán

### 1. Danh mục Cảng biển, Sân bay & Cửa khẩu Quốc tế (`international_hubs`)
Seed sẵn tối thiểu 12 Hub quốc tế có tọa độ thực tế (`lat`, `lng`):
- **Việt Nam:** Cảng Cát Lái (`VNCLI`), Cảng Cái Mép - Thị Vải (`VNCMP`), Sân bay Tân Sơn Nhất (`VNSGN`), Cửa khẩu Mộc Bài (`VNMBA`), Cửa khẩu Hữu Nghị (`VNHNG`).
- **Châu Á & ASEAN:** Cảng Singapore (`SGSIN`), Cảng Thượng Hải (`CNSHA`), Cảng Busan (`KRPUS`), Phnom Penh (`KHPNH`), Laem Chabang - Thái Lan (`THLCH`).
- **Châu Âu & Bắc Mỹ:** Cảng Rotterdam - Hà Lan (`NLRTM`), Cảng Hamburg - Đức (`DEHAM`), Cảng Los Angeles - Mỹ (`USLAX`).

### 2. Bốn Phương thức Vận tải Quốc tế & Hệ số Phát thải (Chuẩn GLEC / ISO 14083)
| Phương thức (`transport_mode`) | Tốc độ TB | Hệ số nhân quãng đường | Hệ số phát thải CO₂ (kg CO₂ / tấn-km) | Đơn giá tham chiếu (USD / tấn-km) |
| :--- | :--- | :--- | :--- | :--- |
| `SEA_FCL` / `SEA_LCL` (Tàu biển) | 35 km/h | 1.35x Haversine | `0.016` | `0.018` |
| `RAIL_CROSS_BORDER` (Đường sắt liên vận) | 55 km/h | 1.25x Haversine | `0.028` | `0.045` |
| `ROAD_CROSS_BORDER` (Xe tải xuyên biên giới) | 50 km/h | 1.30x Haversine | `0.092` | `0.085` |
| `AIR_CARGO` (Đường hàng không) | 750 km/h | 1.05x Haversine | `0.602` | `0.480` |

### 3. Tính toán Cước phí theo Incoterms 2020 & Thuế Carbon CBAM
- Hỗ trợ 5 điều kiện Incoterms: `EXW`, `FOB`, `CIF`, `DAP`, `DDP`.
- Tính chi phí chi tiết (USD & quy đổi VNĐ theo tỷ giá cấu hình):
  - `freight_cost_usd`: Cước vận tải chính + Phụ phí nhiên liệu quốc tế (BAF/FSC).
  - `insurance_usd`: Phí bảo hiểm hàng hóa quốc tế (áp dụng cho `CIF`, `DDP`).
  - `customs_duty_usd`: Phí thủ tục hải quan & thuế xuất nhập khẩu theo mã `hs_code`.
  - `cbam_carbon_tax_usd`: Nếu cảng đích thuộc khu vực `EU` (VD: Rotterdam, Hamburg), tính phí phát thải CBAM dựa trên lượng CO₂ phát sinh (Đơn giá tham chiếu ~85 USD / tấn CO₂).

## 🗄️ Database Schema (`backend/database/migrations_dev1.py`)
```sql
CREATE TABLE IF NOT EXISTS international_hubs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    hub_code VARCHAR(32) UNIQUE NOT NULL,
    name TEXT NOT NULL,
    country VARCHAR(64) NOT NULL,
    region VARCHAR(64),
    hub_type VARCHAR(32), -- 'SEAPORT', 'AIRPORT', 'BORDER_GATE', 'RAIL_TERMINAL'
    lat REAL NOT NULL,
    lng REAL NOT NULL,
    customs_clearance_hours REAL DEFAULT 24.0,
    handling_fee_usd REAL DEFAULT 150.0
);

CREATE TABLE IF NOT EXISTS international_shipments (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_id INTEGER DEFAULT 1,
    shipment_code VARCHAR(100) UNIQUE NOT NULL,
    order_id INTEGER,
    origin_hub_id INTEGER,
    destination_hub_id INTEGER,
    transport_mode VARCHAR(32) NOT NULL,
    incoterm VARCHAR(16) DEFAULT 'FOB',
    hs_code VARCHAR(32) DEFAULT '8471.30',
    cargo_weight_tons REAL NOT NULL,
    cargo_volume_cbm REAL DEFAULT 20.0,
    cargo_value_usd REAL DEFAULT 25000.0,
    distance_km REAL,
    estimated_transit_days REAL,
    freight_cost_usd REAL,
    customs_duty_usd REAL,
    insurance_usd REAL,
    cbam_carbon_tax_usd REAL DEFAULT 0.0,
    total_cost_usd REAL,
    total_cost_vnd REAL,
    co2_emission_kg REAL,
    co2_saved_vs_air_kg REAL DEFAULT 0.0,
    customs_status VARCHAR(32) DEFAULT 'DECLARATION_READY',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(origin_hub_id) REFERENCES international_hubs(id),
    FOREIGN KEY(destination_hub_id) REFERENCES international_hubs(id)
);
```

## 🔌 Thiết kế REST API (`backend/routers/international.py`)
- `GET /api/international/overview`: Trả về danh sách `hubs`, `shipments`, và thống kê KPI vận tải quốc tế.
- `POST /api/international/quote-compare`: So sánh báo giá, thời gian hành trình (ngày), phát thải CO₂ và thuế CBAM giữa các phương thức (`SEA_FCL`, `RAIL_CROSS_BORDER`, `ROAD_CROSS_BORDER`, `AIR_CARGO`) cho cùng một cặp cảng Đi - Đến.
- `POST /api/international/shipments`: Tạo vận đơn quốc tế mới.
- `PATCH /api/international/shipments/{shipment_id}/customs`: Cập nhật trạng thái thông quan hải quan (`DECLARATION_READY`, `IN_CUSTOMS`, `CLEARED`, `IN_TRANSIT`, `ARRIVED`).

## ✅ Checklist Nghiệm thu
- [ ] Tự động seed 12+ cảng/cửa khẩu quốc tế và tối thiểu 5 vận đơn quốc tế mẫu khi khởi động ứng dụng.
- [ ] API `/api/international/quote-compare` tính toán rõ sự chênh lệch Chi phí - Thời gian - CO₂ giữa Tàu biển, Đường sắt, Đường bộ và Máy bay.
- [ ] Tính đúng thuế carbon biên giới CBAM cho các tuyến xuất khẩu sang Châu Âu.
````

---

## 🟢 ISSUE #4 (DEV 1 - FRONTEND & TESTS)

### 📌 Tiêu đề (Copy dán vào Title):
```text
[Feat 2 - Frontend] Xây dựng trang Vận chuyển Quốc tế Đa phương thức & Bản đồ Hải trình Toàn cầu (InternationalPage.jsx)
```

### 🏷️ Labels gợi ý:
`enhancement`, `frontend`, `international-ui`, `leaflet-map`, `dev-1`

### 📄 Nội dung (Copy toàn bộ khung bên dưới dán vào Description):
````markdown
## 🎯 Mục tiêu Giao diện
Xây dựng trang giao diện hoàn chỉnh `frontend/pages/InternationalPage.jsx` để quản lý vận tải quốc tế đa phương thức, trực quan hóa hải trình/đường bay xuyên biên giới trên bản đồ Leaflet và hỗ trợ công cụ so sánh báo giá Incoterms & thuế Carbon CBAM.

## 📁 Phạm vi File được phép tạo (Độc quyền Dev 1)
- `frontend/pages/InternationalPage.jsx` *(Tạo mới)*
- `tests/test_dev1_reco_intl.py` *(Tạo mới để kiểm thử toàn bộ API của Dev 1)*

> ⚠️ **Quy tắc bắt buộc của dự án:** Không sử dụng `import` / `export` trong `InternationalPage.jsx`. Khai báo `const { useState, useEffect, useRef, useMemo } = React;` ở đầu file và `Object.assign(window, { InternationalView });` ở cuối file.

## 🖥️ Các Thành phần Giao diện Chính trong `InternationalView`

### 1. Hàng Thẻ KPI Vận tải Quốc tế & CBAM
- **Tổng Vận đơn Quốc tế:** Số lô hàng XNK đang vận hành.
- **Tổng Sản lượng Quốc tế:** Tổng trọng lượng (Tấn) & Thể tích (CBM).
- **Chi phí Logistics Quốc tế:** Hiển thị song song bằng `USD` và quy đổi `VNĐ`.
- **Giảm phát thải Quốc tế & CBAM:** Tổng lượng CO₂ tiết kiệm được nhờ chuyển dịch từ Hàng không sang Đường biển/Đường sắt và ước tính phí chứng chỉ CBAM.

### 2. Bản đồ Hải trình & Tuyến Xuyên biên giới Toàn cầu (`EcoLeafletMap`)
- Hiển thị các cảng xuất phát tại Việt Nam kết nối tới các cảng quốc tế (Singapore, Thượng Hải, Busan, Rotterdam, Los Angeles, Mộc Bài - Phnom Penh...).
- Phân biệt màu tuyến theo phương thức vận tải (Tàu biển, Máy bay, Đường bộ/Đường sắt xuyên biên giới).

### 3. Công cụ So sánh Báo giá Đa phương thức (AI Multimodal Quote Comparator) & Tạo Vận đơn
- Cho phép chọn: Cảng xuất phát, Cảng đích, Trọng lượng (Tấn), Giá trị lô hàng (USD), Mã HS Code, Điều kiện Incoterms (`EXW`, `FOB`, `CIF`, `DAP`, `DDP`).
- Nút **"🔍 So sánh các phương thức vận tải"**: Hiển thị bảng so sánh trực quan giữa Tàu biển vs Đường sắt vs Đường bộ vs Hàng không (Cước phí USD, Số ngày vận chuyển, Lượng CO₂ phát thải, Phí CBAM) và cho phép chọn 1 phương thức để tạo vận đơn ngay.

### 4. Bảng Quản lý Vận đơn Quốc tế & Trạng thái Thông quan Hải quan
- Hiển thị danh sách vận đơn kèm bộ lọc theo Phương thức vận tải và Khu vực (`ASEAN`, `EAST_ASIA`, `EU`, `NORTH_AMERICA`).
- Cho phép đổi nhanh trạng thái Hải quan (`DECLARATION_READY` → `IN_CUSTOMS` → `CLEARED` → `IN_TRANSIT` → `ARRIVED`).

## ✅ Checklist Nghiệm thu
- [ ] File `frontend/pages/InternationalPage.jsx` nạp thành công qua `@babel/standalone` mà không có bất kỳ lỗi `unexpected import statement` nào.
- [ ] Bản đồ Leaflet hiển thị mượt mà các tuyến vận chuyển quốc tế từ Việt Nam đi thế giới.
- [ ] Viết bộ test `tests/test_dev1_reco_intl.py` kiểm thử đầy đủ cả Tính năng 1 (Recommendation) và Tính năng 2 (International) đạt 100% pass.
````

---
---

# 👨‍💻 PHẦN CỦA DEV 2: GHÉP CHUYẾN LIÊN DOANH NGHIỆP & CHIỀU VỀ RỖNG (ISSUES #5 → #8)

---

## 🔵 ISSUE #5 (DEV 2 - BACKEND & FLEET UI)

### 📌 Tiêu đề (Copy dán vào Title):
```text
[Feat 3 - Fleet Mode] Bổ sung Chế độ Ghép chuyến Đội xe (Co-Loading Mode) & Đăng ký Chiều về rỗng trên VehiclesPage
```

### 🏷️ Labels gợi ý:
`enhancement`, `backend`, `frontend`, `fleet-coloading`, `dev-2`

### 📄 Nội dung (Copy toàn bộ khung bên dưới dán vào Description):
````markdown
## 🎯 Mục tiêu Nghiệp vụ
Cho phép **Công ty A (Chủ xe)** khi có xe tải đi giao hàng xong quay về rỗng (*Empty Backhaul*) hoặc xe đi giao hàng nhưng vẫn còn dư tải trọng (*Partial Load*), có thể **bật chế độ Ghép chuyến (Co-Loading Mode)** ngay trên từng phương tiện để sẵn sàng nhận chở thêm đơn hàng từ các công ty khác.

## 📁 Phạm vi File được phép tạo/sửa (Độc quyền Dev 2)
- `backend/database/migrations_dev2.py` *(Tạo mới)*
- `backend/services/vehicle_service.py` *(Cập nhật)*
- `backend/routers/vehicles.py` *(Cập nhật)*
- `frontend/pages/VehiclesPage.jsx` *(Cập nhật)*

> ⚠️ **Lưu ý chống xung đột:** Không chỉnh sửa các file `order_service.py`, `OrdersPage.jsx`, `PartnersPage.jsx` của Dev 1. Trong `VehiclesPage.jsx` tuyệt đối không dùng `import` / `export`.

## 🛠️ Chi tiết Kỹ thuật

### 1. Mở rộng Schema Bảng `vehicles` (`backend/database/migrations_dev2.py`)
Sử dụng hàm kiểm tra cột an toàn để bổ sung các cột sau vào bảng `vehicles`:
- `coloading_mode` (`VARCHAR(32) DEFAULT 'DISABLED'`):
  - `'DISABLED'`: Chỉ chở hàng nội bộ công ty.
  - `'BACKHAUL_EMPTY'`: Xe đang đi về rỗng, mở nhận hàng ghép chiều về.
  - `'PARTIAL_LOAD'`: Xe còn dư tải trọng, mở nhận ghép thêm hàng cùng tuyến.
- `current_load_kg` (`REAL DEFAULT 0`): Trọng lượng hàng đang có trên xe (kg).
- `available_capacity_kg` (`REAL DEFAULT 1500`): Tải trọng còn trống có thể nhận thêm hàng của công ty khác (`max_load_kg - current_load_kg`).
- `origin_location` (`TEXT DEFAULT 'Biên Hòa, Đồng Nai'`), `origin_lat` (`REAL`), `origin_lng` (`REAL`): Điểm xuất phát chiều về / vị trí hiện tại của xe.
- `dest_location` (`TEXT DEFAULT 'Kho Tổng TP. Thủ Đức'`), `dest_lat` (`REAL`), `dest_lng` (`REAL`): Điểm đích xe đang hướng về.
- `coload_rate_per_ton_km` (`REAL DEFAULT 11000`): Đơn giá ưu đãi nhận ghép chuyến (VNĐ/tấn/km).

### 2. Bổ sung API trong `backend/routers/vehicles.py`
- `PATCH /api/vehicles/{vehicle_id}/coloading`:
  - Nhận `coloading_mode`, `current_load_kg`, `origin_location`, `dest_location`, `coload_rate_per_ton_km`.
  - Tự động tính `available_capacity_kg = max(0, max_load_kg - current_load_kg)` và đồng bộ chuyến xe lên Sàn Ghép chuyến Liên doanh nghiệp.

### 3. Nâng cấp Giao diện Đội xe (`frontend/pages/VehiclesPage.jsx`)
- Trên mỗi thẻ phương tiện (Vehicle Card), bổ sung:
  - **Thanh trạng thái tải trọng:** Hiển thị `Đang chở: X kg / Tải tối đa: Y kg (Còn trống: Z kg nhận ghép)`.
  - **Bộ chuyển đổi Chế độ Ghép chuyến (Co-Loading Toggle/Select):**
    - `🔒 Tắt ghép chuyến (Nội bộ)`
    - `🔄 Bật Ghép Chiều Về Rỗng (Empty Backhaul)`
    - `📦 Bật Ghép Tải Dư (Partial Co-Load)`
  - Modal hoặc khung cấu hình nhanh **Tuyến đường ghép chuyến (Điểm xuất phát → Điểm quay về)** và đơn giá ưu đãi khi xe bật chế độ ghép chuyến.

## ✅ Checklist Nghiệm thu
- [ ] Migration `migrations_dev2.py` nâng cấp bảng `vehicles` an toàn, không làm mất dữ liệu đội xe hiện có.
- [ ] Người dùng có thể bật/tắt chế độ ghép chuyến và cấu hình tuyến chiều về cho từng xe ngay trên `VehiclesPage.jsx`.
- [ ] Hiển thị rõ ràng huy hiệu trạng thái ghép chuyến và số kg tải trọng còn trống trên thẻ phương tiện.
````

---

## 🔵 ISSUE #6 (DEV 2 - BACKEND CORE ALGORITHM)

### 📌 Tiêu đề (Copy dán vào Title):
```text
[Feat 3 - Backend Core] Xây dựng Thuật toán AI Khớp lệnh Ghép chuyến Liên công ty (Corridor Proximity Matching Engine)
```

### 🏷️ Labels gợi ý:
`enhancement`, `backend`, `algorithm`, `coloading-matching`, `dev-2`

### 📄 Nội dung (Copy toàn bộ khung bên dưới dán vào Description):
````markdown
## 🎯 Mục tiêu Nghiệp vụ & Thuật toán
Xây dựng dịch vụ Backend cốt lõi cho **Sàn Ghép chuyến Liên Doanh Nghiệp (B2B Co-Loading & Backhaul Marketplace)**. Khi **Công ty A** có xe đi về rỗng hoặc còn dư tải trọng, thuật toán sẽ tự động tìm kiếm, chấm điểm tương thích (`AI Match Score 0-100%`) và đề xuất các đơn hàng của **Công ty B, Công ty C** nằm dọc theo hành lang tuyến đường của xe Công ty A, đồng thời tính toán lợi ích kinh tế và lượng phát thải CO₂ cắt giảm được.

## 📁 Phạm vi File được phép tạo/sửa (Độc quyền Dev 2)
- `backend/database/migrations_dev2.py` *(Bổ sung 3 bảng Sàn ghép chuyến & seed dữ liệu mẫu)*
- `backend/services/coloading_service.py` *(Tạo mới)*
- `backend/routers/coloading.py` *(Tạo mới)*

## 🧠 Mô hình Toán học & Thuật toán Khớp lệnh (`coloading_service.py`)

Giả sử xe của **Công ty A** có hành trình từ Điểm đi `O_A(lat, lng)` về Điểm đích `D_A(lat, lng)` với tải trọng còn trống là `W_avail`.
Một đơn hàng cần gửi ghép của **Công ty B** có điểm lấy hàng `P_B(lat, lng)`, điểm giao hàng `D_B(lat, lng)` và trọng lượng `W_B`:

1. **Kiểm tra Ràng buộc Tải trọng (Capacity Constraint):**
   - Điều kiện bắt buộc: `W_B <= W_avail`. Nếu `W_B > W_avail` thì không khớp.
2. **Tính Độ lệch Lộ trình Phát sinh (Detour Distance Δd):**
   - Quãng đường gốc của xe Công ty A: `L_base = distance(O_A, D_A)`
   - Quãng đường khi xe Công ty A ghé lấy hàng và giao hàng cho Công ty B:
     `L_merged = distance(O_A, P_B) + distance(P_B, D_B) + distance(D_B, D_A)`
   - Quãng đường phát sinh thêm (Detour): `Δd = max(0, L_merged - L_base)`
   - Quãng đường nếu Công ty B phải tự thuê 1 chuyến xe riêng: `L_standalone = distance(P_B, D_B)`
3. **Chấm điểm Tương thích AI (`match_score_pct` từ 0 đến 100):**
   - Điểm hành lang tuyến (`S_corridor`): Càng cao khi tỷ lệ lệch đường `Δd / L_standalone` càng nhỏ (nằm ngay trên đường về của xe A).
   - Điểm tối ưu lấp đầy thùng xe (`S_load = W_B / W_avail`).
   - Điểm khớp khung giờ (`S_time`): Kiểm tra giao thoa khung giờ nhận hàng.
   - Tổng hợp: `match_score_pct = round(0.55 * S_corridor + 0.30 * S_load + 0.15 * S_time, 1)`.
4. **Tính toán Lợi ích 3 Bên (Win-Win-Win Economics & ESG):**
   - **Doanh thu phụ thêm cho Công ty A (`host_extra_revenue_vnd`):** Tiền cước nhận được từ Công ty B sau khi trừ chi phí nhiên liệu của đoạn đường lệch `Δd`.
   - **Chi phí tiết kiệm cho Công ty B (`shipper_saved_vnd`):** Chênh lệch giữa chi phí tự thuê xe riêng nguyên chuyến và phí gửi ghép trên xe Công ty A (tiết kiệm 30% - 45%).
   - **Lượng phát thải CO₂ cắt giảm (`co2_saved_kg`):** Lượng CO₂ của chuyến xe riêng `L_standalone` trừ đi lượng CO₂ phát sinh thêm từ đoạn lệch `Δd`.

## 🗄️ Database Schema (`backend/database/migrations_dev2.py`)
```sql
CREATE TABLE IF NOT EXISTS coload_listings (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_id INTEGER DEFAULT 1,
    host_company_name TEXT NOT NULL,
    vehicle_id INTEGER,
    plate_number VARCHAR(64),
    vehicle_type TEXT,
    fuel_type VARCHAR(32) DEFAULT 'Diesel',
    trip_mode VARCHAR(32) DEFAULT 'BACKHAUL_EMPTY', -- 'BACKHAUL_EMPTY', 'PARTIAL_LOAD'
    origin_name TEXT NOT NULL,
    origin_lat REAL NOT NULL,
    origin_lng REAL NOT NULL,
    dest_name TEXT NOT NULL,
    dest_lat REAL NOT NULL,
    dest_lng REAL NOT NULL,
    max_load_kg REAL NOT NULL,
    available_load_kg REAL NOT NULL,
    departure_window VARCHAR(64) DEFAULT '13:00 - 17:00',
    rate_per_ton_km REAL DEFAULT 11000,
    discount_pct REAL DEFAULT 35.0,
    status VARCHAR(32) DEFAULT 'OPEN', -- 'OPEN', 'PARTIALLY_BOOKED', 'FULL', 'COMPLETED'
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS coload_requests (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    request_code VARCHAR(100) UNIQUE NOT NULL,
    shipper_company_name TEXT NOT NULL,
    cargo_description TEXT NOT NULL,
    weight_kg REAL NOT NULL,
    pickup_name TEXT NOT NULL,
    pickup_lat REAL NOT NULL,
    pickup_lng REAL NOT NULL,
    dropoff_name TEXT NOT NULL,
    dropoff_lat REAL NOT NULL,
    dropoff_lng REAL NOT NULL,
    time_window VARCHAR(64) DEFAULT '13:30 - 16:30',
    standalone_cost_vnd REAL,
    offered_coload_fee_vnd REAL,
    status VARCHAR(32) DEFAULT 'WAITING_MATCH', -- 'WAITING_MATCH', 'MATCHED', 'DELIVERED'
    matched_listing_id INTEGER,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS coload_matches (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    match_code VARCHAR(100) UNIQUE NOT NULL,
    listing_id INTEGER NOT NULL,
    request_id INTEGER NOT NULL,
    host_company_name TEXT,
    shipper_company_name TEXT,
    match_score_pct REAL,
    detour_distance_km REAL,
    host_revenue_vnd REAL,
    shipper_saved_vnd REAL,
    co2_saved_kg REAL,
    status VARCHAR(32) DEFAULT 'CONFIRMED',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## 🔌 Thiết kế REST API (`backend/routers/coloading.py`)
- `GET /api/coloading/marketplace`: Trả về toàn bộ chuyến xe đang mở ghép (`listings`), các đơn hàng từ công ty khác đang chờ ghép (`requests`), lịch sử ghép thành công (`matches`) và bộ chỉ số KPI tổng hợp.
- `GET /api/coloading/recommend-matches?listing_id={id}`: Chạy thuật toán AI Corridor Matching để xếp hạng các đơn hàng của công ty khác phù hợp nhất với chuyến xe `listing_id`.
- `POST /api/coloading/listings`: Công ty A đăng chuyến xe chiều về rỗng / dư tải lên sàn.
- `POST /api/coloading/requests`: Đăng đơn hàng từ công ty đối tác (Công ty B) cần tìm xe ghép.
- `POST /api/coloading/accept-match`: Công ty A xác nhận nhận đơn hàng của Công ty B lên xe → Trừ `available_load_kg` của xe, đổi trạng thái đơn sang `MATCHED`, lưu vào `coload_matches` và cộng dồn chỉ số giảm phát thải CO₂.

## ✅ Checklist Nghiệm thu
- [ ] Tự động seed tối thiểu 4 chuyến xe đang mở chế độ ghép chuyến và 6 đơn hàng từ các công ty đối tác (VD: *Công ty Thực phẩm Xanh Bình Dương*, *Công ty Bao bì Đồng Nai*, *Nông sản Long Thành*...) để demo ngay khi chạy app.
- [ ] Thuật toán `recommend-matches` tính đúng độ lệch km (`detour_distance_km`), điểm `match_score_pct`, doanh thu tăng thêm và số kg CO₂ tiết kiệm được.
- [ ] Khi gọi `POST /api/coloading/accept-match`, tải trọng trống của xe giảm tương ứng và cập nhật trạng thái tức thì.
````

---

## 🔵 ISSUE #7 (DEV 2 - FRONTEND MARKETPLACE UI & TESTS)

### 📌 Tiêu đề (Copy dán vào Title):
```text
[Feat 3 - Frontend] Xây dựng giao diện Sàn Giao dịch Ghép chuyến Liên Doanh Nghiệp & Bản đồ Hành lang Ghép tải (ColoadingPage.jsx)
```

### 🏷️ Labels gợi ý:
`enhancement`, `frontend`, `coloading-ui`, `leaflet-map`, `dev-2`

### 📄 Nội dung (Copy toàn bộ khung bên dưới dán vào Description):
````markdown
## 🎯 Mục tiêu Giao diện
Xây dựng trang giao diện `frontend/pages/ColoadingPage.jsx` trực quan hóa toàn bộ quy trình **Ghép chuyến & Tận dụng xe chiều về rỗng liên doanh nghiệp**. Giúp người dùng trải nghiệm cả 2 vai trò: **Công ty A** (Bật chế độ ghép chuyến cho xe đi về rỗng và chọn nhận đơn hàng từ công ty khác) và **Công ty B** (Đăng đơn hàng tìm xe ghép cùng tuyến để tiết kiệm chi phí).

## 📁 Phạm vi File được phép tạo (Độc quyền Dev 2)
- `frontend/pages/ColoadingPage.jsx` *(Tạo mới)*
- `tests/test_dev2_coloading.py` *(Tạo mới để kiểm thử toàn bộ API của Dev 2)*

> ⚠️ **Quy tắc bắt buộc của dự án:** Không sử dụng `import` / `export` trong `ColoadingPage.jsx`. Khai báo `const { useState, useEffect, useRef, useMemo } = React;` ở đầu file và `Object.assign(window, { ColoadingView });` ở cuối file.

## 🖥️ Các Thành phần Giao diện Chính trong `ColoadingView`

### 1. Bốn Thẻ KPI Kinh tế Chia sẻ & Giảm phát thải Xe rỗng
- **Chuyến xe đang mở Ghép chuyến:** Số xe đang bật chế độ `BACKHAUL_EMPTY` hoặc `PARTIAL_LOAD` & tổng tải trọng trống khả dụng (kg).
- **Doanh thu Tăng thêm (Chủ xe - Công ty A):** Tổng tiền cước thu thêm nhờ nhận chở hàng ghép trên chiều về.
- **Chi phí Tiết kiệm (Chủ hàng - Công ty B):** Tổng chi phí logistics tiết kiệm được so với thuê xe riêng nguyên chuyến.
- **CO₂ Cắt giảm nhờ Ghép chuyến:** Tổng lượng phát thải CO₂ (kg) cắt giảm nhờ xóa bỏ các chuyến xe tải chạy rỗng.

### 2. Bản đồ Trực quan hóa Hành lang Ghép chuyến (`EcoLeafletMap`)
- Vẽ lộ trình chuyến xe của Công ty A (Điểm xuất phát chiều về → Điểm đích kho Công ty A).
- Hiển thị các điểm Lấy hàng (`Pickup`) và Giao hàng (`Dropoff`) của các đơn hàng từ Công ty B nằm dọc trên hành lang tuyến đường đó.

### 3. Bảng Điều khiển "🤖 AI Khớp lệnh Ghép chuyến Liên Công ty"
- Cột trái: Danh sách **Chuyến xe đang bật chế độ Ghép chuyến của Công ty A** (hiển thị Biển số, Tuyến chiều về, Thanh tải trọng còn trống, Khung giờ, % Giảm giá ghép chuyến).
- Cột phải: Khi click chọn 1 chuyến xe, hiển thị danh sách **Đơn hàng từ các Công ty khác phù hợp nhất** do AI gợi ý:
  - Hiển thị rõ: Tên công ty gửi hàng (VD: *Công ty Thực phẩm Xanh Bình Dương*), Tên hàng, Trọng lượng (kg), Điểm lấy → Điểm giao.
  - Huy hiệu: **`95% AI Match`** • Độ lệch đường: **`+2.3 km`** • Doanh thu nhận thêm: **`+920,000 đ`** • Đối tác tiết kiệm: **`480,000 đ`** • Giảm phát thải: **`-15.4 kg CO₂`**.
  - Nút **"🤝 Nhận ghép đơn này lên xe"**: Click để duyệt nhận đơn, cập nhật ngay tải trọng xe và vẽ lộ trình ghép trên bản đồ.

### 4. Form Đăng Chuyến Xe Rỗng & Form Gửi Yêu Cầu Ghép Hàng
- Cho phép tạo mới chuyến xe mở ghép hoặc đóng vai công ty đối tác đăng đơn hàng mới cần tìm xe ghép chuyến.

## ✅ Checklist Nghiệm thu
- [ ] File `frontend/pages/ColoadingPage.jsx` tuân thủ chuẩn Babel Standalone (không dùng `import` / `export`).
- [ ] Demo đầy đủ luồng: Chọn xe đang đi về rỗng → Xem danh sách đơn của công ty khác được AI chấm điểm Match Score → Bấm "Nhận ghép đơn này" → Tải trọng xe, doanh thu, chỉ số CO₂ và bản đồ cập nhật tức thì.
- [ ] Bộ test `tests/test_dev2_coloading.py` kiểm thử toàn bộ API của Dev 2 đạt 100% pass.
````

---

## 🔵 ISSUE #8 (DEV 2 - VRP ROUTING INTEGRATION)

### 📌 Tiêu đề (Copy dán vào Title):
```text
[Feat 3 - VRP Integration] Tích hợp các điểm dừng Ghép chuyến B2B vào Lộ trình VRP trên RoutingPage
```

### 🏷️ Labels gợi ý:
`enhancement`, `routing-vrp`, `frontend`, `dev-2`

### 📄 Nội dung (Copy toàn bộ khung bên dưới dán vào Description):
````markdown
## 🎯 Mục tiêu Nghiệp vụ
Liên kết dữ liệu từ **Sàn Ghép chuyến Liên Doanh Nghiệp (`coload_matches`)** vào phân hệ **Tối ưu Lộ trình VRP (`RoutingPage.jsx` & `routing_service.py`)**, giúp điều phối viên (Dispatcher) nhìn thấy toàn bộ lịch trình giao hàng nội bộ kết hợp với các điểm dừng nhận/giao hàng ghép của công ty đối tác trên chiều về.

## 📁 Phạm vi File được phép sửa (Độc quyền Dev 2)
- `backend/services/routing_service.py`
- `frontend/pages/RoutingPage.jsx`

> ⚠️ **Lưu ý chống xung đột:** Không chỉnh sửa các file của Dev 1. Giữ nguyên tính tương thích của 4 thuật toán CVRPTW hiện hữu (`auto`, `simulated_annealing`, `clarke_wright`, `nn_or_opt`).

## 🛠️ Chi tiết Công việc
1. **Trong `backend/services/routing_service.py`:**
   - Trong dữ liệu trả về của `/api/routing`, bổ sung danh sách `coload_matched_stops` (các điểm dừng lấy và giao hàng ghép đã được xác nhận trong bảng `coload_matches`).
2. **Trong `frontend/pages/RoutingPage.jsx`:**
   - Trong tab **Lịch trình & Lộ trình (`schedule` / `orders`)**, hiển thị thêm khối **"🤝 Các chặng Ghép chuyến Liên doanh nghiệp (B2B Backhaul Stops)"** kèm huy hiệu tên công ty đối tác, doanh thu cộng thêm và lượng CO₂ tiết kiệm được.
   - Cho phép bật/tắt hiển thị các điểm dừng ghép chuyến trên bản đồ lộ trình VRP.

## ✅ Checklist Nghiệm thu
- [ ] Không chứa câu lệnh `import` / `export` trong `RoutingPage.jsx`.
- [ ] Các thuật toán tối ưu lộ trình hiện tại vẫn hoạt động ổn định 100%.
- [ ] Các đơn hàng ghép chuyến đã duyệt từ Sàn Ghép chuyến hiển thị đồng bộ bên trang Lộ trình VRP.
````
