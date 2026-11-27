# 🚀 KẾ HOẠCH PHÁT TRIỂN & PHÂN BỔ GITHUB ISSUES CHO 2 DEV (ZERO-CONFLICT ARCHITECTURE)
**Dự án:** EcoLogix AI (`AIinEco`) — Nền tảng Multi-Agent AI Tối ưu Chuỗi cung ứng & Logistics Xanh  
**Mục tiêu:** Phát triển 3 tính năng nâng cao giải quyết bài toán thực tế về kinh tế - xã hội cho **2 Developers làm việc song song trên GitHub** mà **tuyệt đối không xảy ra xung đột code (0% Merge Conflict)**.

---

## 📌 1. TỔNG QUAN 3 TÍNH NĂNG MỚI & GIÁ TRỊ KINH TẾ - XÃ HỘI

| Tính năng | Tên phân hệ | Bài toán Kinh tế - Xã hội giải quyết |
| :--- | :--- | :--- |
| **Tính năng 1** | **AI Đề xuất Hàng hóa từ Lịch sử Đơn hàng** (*Historical Order-Based Product Recommendation*) | Giúp doanh nghiệp B2B dự đoán chính xác mặt hàng khách sắp đặt lại, gợi ý sản phẩm thường mua kèm (Cross-sell/Market Basket) và số lượng đặt tối ưu từ lịch sử `orders` & `order_items`, giảm thời gian lên đơn và tránh thiếu hụt tồn kho cục bộ. |
| **Tính năng 2** | **Mở rộng Vận chuyển Quốc tế Đa phương thức** (*International Cross-Border & Multimodal Freight*) | Mở rộng chuỗi cung ứng từ nội địa ra quốc tế (Đường biển FCL/LCL, Hàng không, Đường bộ xuyên biên giới ASEAN, Đường sắt liên vận). Tích hợp Incoterms 2020, quy đổi ngoại tệ, hải quan và tính thuế carbon biên giới **CBAM / ISO 14083** khi xuất khẩu. |
| **Tính năng 3** | **Sàn Ghép chuyến & Chia sẻ Tải trọng Rỗng Liên Doanh nghiệp** (*B2B Co-Loading & Empty Backhaul Marketplace*) | Giải quyết bài toán lãng phí lớn nhất của ngành vận tải (40-50% xe tải chạy rỗng chiều về hoặc chưa đầy tải). Khi **Công ty A** có xe đi về rỗng hoặc còn dư tải trọng, có thể **bật chế độ Ghép chuyến** để nhận chở thêm đơn hàng cùng tuyến của **Công ty B** → Công ty A tăng thêm doanh thu, Công ty B giảm 30-45% phí ship, xã hội cắt giảm phát thải $CO_2$ từ các chuyến xe rỗng. |

---

## 🛡️ 2. CHIẾN LƯỢC PHÂN VÙNG CHỐNG XUNG ĐỘT CODE 100% (ZERO-CONFLICT STRATEGY)

### 2.1. Đặc thù kiến trúc dự án hiện tại cần lưu ý
Qua phân tích mã nguồn hiện tại của `AIinEco`:
1. **Backend (`backend/`)**: Sử dụng FastAPI + SQLite/TiDB (`backend/database/models.py` khởi tạo 26 bảng trong `init_database()`, `backend/main.py` đăng ký các routers).
2. **Frontend (`frontend/`)**: Sử dụng kiến trúc **Single-Page App biên dịch trực tiếp bằng `@babel/standalone`** trong `frontend/index.html`.
   - ⚠️ **Quy tắc sống còn của Frontend**: Các file `.jsx` trong `frontend/pages/` và `frontend/components/` **TUYỆT ĐỐI KHÔNG dùng từ khóa `import` hoặc `export`** (nếu có sẽ báo lỗi `compiled with unexpected import statement`). Mọi component đều lấy `const { useState, useEffect, useRef, useMemo } = React;` và xuất ra toàn cục bằng `Object.assign(window, { ComponentName });`.

### 2.2. Ma trận Sở hữu File Độc quyền (Exclusive File Ownership Matrix)
Để 2 Dev code song song trên 2 nhánh mà **không bao giờ chạm chung bất kỳ dòng code nào**, toàn bộ dự án được chia theo **Lát cắt dọc (Vertical Slices)**:

* **👨‍💻 DEV 1** phụ trách **Tính năng 1 (Đề xuất hàng hóa AI)** + **Tính năng 2 (Vận chuyển quốc tế)**.
* **👨‍💻 DEV 2** phụ trách **Tính năng 3 Toàn diện (Chế độ ghép chuyến đội xe + Thuật toán AI khớp lộ trình chiều về rỗng + Sàn ghép đơn liên công ty + Đối soát doanh thu & Carbon ESG chia sẻ)**.

```mermaid
flowchart LR
    subgraph MAIN["Bước 0: Foundation Commit trên nhánh main (10 phút)"]
        M1["backend/main.py (Auto-mount hooks)"]
        M2["backend/database/models.py (Auto-migration hooks)"]
        M3["frontend/index.html & App.jsx (Safe dynamic views)"]
    end

    subgraph DEV1["Nhánh Dev 1: feat/dev1-reco-and-intl (4 Issues)"]
        D1_DB["backend/database/migrations_dev1.py"]
        D1_SVC["backend/services/recommendation_service.py\nbackend/services/international_service.py\nbackend/services/order_service.py"]
        D1_API["backend/routers/recommendations.py\nbackend/routers/international.py\nbackend/routers/orders.py"]
        D1_FE["frontend/pages/OrdersPage.jsx\nfrontend/pages/PartnersPage.jsx\nfrontend/pages/InternationalPage.jsx"]
    end

    subgraph DEV2["Nhánh Dev 2: feat/dev2-coloading-marketplace (4 Issues)"]
        D2_DB["backend/database/migrations_dev2.py"]
        D2_SVC["backend/services/coloading_service.py\nbackend/services/vehicle_service.py\nbackend/services/routing_service.py"]
        D2_API["backend/routers/coloading.py\nbackend/routers/vehicles.py"]
        D2_FE["frontend/pages/VehiclesPage.jsx\nfrontend/pages/RoutingPage.jsx\nfrontend/pages/ColoadingPage.jsx"]
    end

    MAIN --> DEV1
    MAIN --> DEV2
```

### 2.3. Bảng kiểm tra giao thoa File giữa Dev 1 và Dev 2 (Giao nhau = 0%)

| Tầng (Layer) | Các File Độc Quyền của **DEV 1** | Các File Độc Quyền của **DEV 2** | Trùng lặp? |
| :--- | :--- | :--- | :---: |
| **Database Migration** | `backend/database/migrations_dev1.py` *(Mới)* | `backend/database/migrations_dev2.py` *(Mới)* | ❌ **0%** |
| **Backend Services** | `backend/services/recommendation_service.py` *(Mới)*<br>`backend/services/international_service.py` *(Mới)*<br>`backend/services/order_service.py` *(Sửa)*<br>`backend/services/partner_service.py` *(Sửa)* | `backend/services/coloading_service.py` *(Mới)*<br>`backend/services/vehicle_service.py` *(Sửa)*<br>`backend/services/routing_service.py` *(Sửa)* | ❌ **0%** |
| **Backend Routers** | `backend/routers/recommendations.py` *(Mới)*<br>`backend/routers/international.py` *(Mới)*<br>`backend/routers/orders.py` *(Sửa)*<br>`backend/routers/partners.py` *(Sửa)* | `backend/routers/coloading.py` *(Mới)*<br>`backend/routers/vehicles.py` *(Sửa)* | ❌ **0%** |
| **Frontend Pages** | `frontend/pages/InternationalPage.jsx` *(Mới)*<br>`frontend/pages/OrdersPage.jsx` *(Sửa)*<br>`frontend/pages/PartnersPage.jsx` *(Sửa)* | `frontend/pages/ColoadingPage.jsx` *(Mới)*<br>`frontend/pages/VehiclesPage.jsx` *(Sửa)*<br>`frontend/pages/RoutingPage.jsx` *(Sửa)* | ❌ **0%** |
| **Automated Tests** | `tests/test_dev1_reco_intl.py` *(Mới)* | `tests/test_dev2_coloading.py` *(Mới)* | ❌ **0%** |

---

## ⚙️ 3. BƯỚC 0 (PRE-SPRINT FOUNDATION COMMIT TRÊN `main`)
> **Quan trọng:** Trước khi 2 Dev tạo nhánh, Team Lead thực hiện **1 commit khởi tạo duy nhất (10 phút)** vào `main` để mở sẵn các "cổng cắm (plugin hooks)". Nhờ đó trong suốt quá trình làm việc, **cả 2 Dev không ai phải sửa `main.py`, `models.py`, `index.html`, hay `App.jsx`!**

1. **Trong `backend/database/models.py` (cuối hàm `init_database()`):**
   ```python
   for mig_mod in ("backend.database.migrations_dev1", "backend.database.migrations_dev2"):
       try:
           mod = __import__(mig_mod, fromlist=["run_migrations"])
           mod.run_migrations(conn, dialect)
       except ImportError:
           pass
   ```
2. **Trong `backend/main.py` (sau vòng lặp `app.include_router`):**
   ```python
   for opt_router_mod in ("backend.routers.recommendations", "backend.routers.international", "backend.routers.coloading"):
       try:
           mod = __import__(opt_router_mod, fromlist=["router"])
           app.include_router(mod.router)
       except ImportError:
           pass
   ```
   Và thêm `"/international"`, `"/coloading"` vào `SPA_ROUTES`.
3. **Trong `frontend/index.html` & `frontend/pages/App.jsx`:**
   - Thêm `/pages/InternationalPage.jsx` và `/pages/ColoadingPage.jsx` vào danh sách tải nếu tồn tại (hoặc dùng `fetch` bỏ qua nếu 404).
   - Trong `App.jsx`, thêm 2 mục menu: **"🌐 Vận tải Quốc tế"** (`id: 'international'`) và **"🤝 Sàn Ghép chuyến B2B"** (`id: 'coloading'`).

---

## 📋 4. CHI TIẾT 8 GITHUB ISSUES PHÂN CÔNG CHO 2 DEV

---

# 👨‍💻 PHẦN CỦA DEV 1: THƯƠNG MẠI THÔNG MINH & VẬN TẢI QUỐC TẾ (TÍNH NĂNG 1 & 2)

---

### 🟢 ISSUE #1: [Dev 1 - Backend] Xây dựng AI Order Recommendation Engine (Đề xuất hàng hóa dựa trên lịch sử đơn hàng)
* **Labels:** `enhancement`, `backend`, `ai-recommendation`, `dev-1`
* **Branch:** `feat/dev1-order-recommendations`
* **File được phép tạo/sửa:**
  * `backend/database/migrations_dev1.py` *(Tạo mới)*
  * `backend/services/recommendation_service.py` *(Tạo mới)*
  * `backend/routers/recommendations.py` *(Tạo mới)*
  * `backend/services/order_service.py` *(Cập nhật nhẹ)*

#### 🎯 Mô tả Nghiệp vụ & Thuật toán
Xây dựng động cơ gợi ý hàng hóa thông minh từ dữ liệu lịch sử bảng `orders`, `order_items`, `customers`, `products` và `inventory`:
1. **Gợi ý theo Lịch sử Mua hàng của Khách hàng (Customer Affinity & Reorder Prediction):**
   - Với một `customer_id`, truy vấn lịch sử các đơn hàng (`status != 'CANCELLED'`) và `order_items`.
   - Tính toán cho từng `product_id`:
     - **Tần suất đặt hàng (`order_frequency`)**: Số lần sản phẩm xuất hiện trong các đơn cũ của khách.
     - **Số lượng đặt trung bình (`suggested_quantity`)**: Trung bình cộng số lượng (`AVG(oi.quantity)`) làm tròn theo quy cách đóng gói.
     - **Chu kỳ đặt lại hàng (`avg_reorder_cycle_days`)** và số ngày kể từ lần đặt gần nhất (`days_since_last_order`). Đánh nhãn `"🔥 Sắp đến kỳ đặt lại"` nếu `days_since_last_order >= 0.8 * avg_reorder_cycle_days`.
2. **Phân tích Giỏ hàng & Sản phẩm Mua kèm (Market Basket Co-occurrence Matrix):**
   - Xây dựng ma trận đồng xuất hiện (Co-occurrence / Lift Score) giữa các cặp sản phẩm $(P_A, P_B)$ xuất hiện cùng nhau trong cùng một `order_id` hoặc được mua bởi cùng một nhóm khách hàng (`district`, `customer_tier`).
   - Khi người dùng đang chọn sản phẩm $P_A$, trả về Top 3 sản phẩm $P_B$ có độ tương quan mua kèm cao nhất (`confidence_pct`, `lift_score`, `reason`).
3. **Gợi ý theo Xu hướng Khu vực & Tồn kho Khả dụng (Regional Hot SKUs & Smart Warehouse Selection):**
   - Nếu khách hàng mới chưa có lịch sử đơn hàng (Cold-start), tự động fallback sang **Top 3 SKU bán chạy nhất tại `district` / `province` của khách hàng đó**.
   - Kiểm tra bảng `inventory` để gợi ý luôn **Kho xuất hàng tối ưu (`recommended_warehouse_id`)** đang còn đủ tồn kho và gần khách hàng nhất.

#### 🗄️ Database Schema (`backend/database/migrations_dev1.py`)
```sql
CREATE TABLE IF NOT EXISTS product_recommendations_log (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    company_id INTEGER,
    customer_id INTEGER,
    recommended_product_id INTEGER,
    recommended_qty INTEGER,
    algorithm_type VARCHAR(64), -- 'CUSTOMER_AFFINITY', 'MARKET_BASKET', 'REGIONAL_TREND'
    confidence_score REAL,
    is_accepted INTEGER DEFAULT 0,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### 🔌 API Endpoints (`backend/routers/recommendations.py`)
* `GET /api/recommendations/customer/{customer_id}`: Trả về danh sách Top SKU gợi ý riêng cho khách hàng (kèm `suggested_quantity`, `confidence_score`, `recommended_warehouse_id`, `reason_vi`).
* `GET /api/recommendations/cross-sell?product_id={id}&customer_id={cid}`: Trả về danh sách sản phẩm mua kèm (Market Basket) khi đang chọn 1 SKU.
* `POST /api/recommendations/feedback`: Ghi nhận khi người dùng bấm "Áp dụng gợi ý" để tăng điểm học thích nghi.

#### ✅ Tiêu chí Nghiệm thu (Acceptance Criteria)
- [ ] Xử lý mượt cả khách hàng cũ (có lịch sử `order_items`) lẫn khách hàng mới (Cold-start dùng xu hướng vùng `province`/`district`).
- [ ] Công thức tính `suggested_quantity` và `confidence_score` dựa trên dữ liệu SQL thực tế, không hardcode.
- [ ] Thời gian phản hồi API `< 150ms`.

---

### 🟢 ISSUE #2: [Dev 1 - Frontend] Giao diện "AI Đề xuất Hàng hóa & Giỏ hàng Thông minh 1-Click"
* **Labels:** `enhancement`, `frontend`, `ui-ux`, `dev-1`
* **Branch:** `feat/dev1-order-recommendations`
* **File được phép sửa:**
  * `frontend/pages/OrdersPage.jsx`
  * `frontend/pages/PartnersPage.jsx`

#### 🎯 Mô tả Giao diện & Trải nghiệm
1. **Trên trang Quản lý Đơn hàng (`frontend/pages/OrdersPage.jsx`):**
   - Trong khung **"➕ Tạo Đơn Hàng Mới (Trừ Kho)"**, ngay khi người dùng chọn **Khách hàng (`customer_id`)**:
     - Tự động gọi `GET /api/recommendations/customer/{customer_id}`.
     - Hiển thị Box **"🤖 Đề xuất hàng hóa từ lịch sử đơn cũ"** với các thẻ (chips/cards) trực quan:
       - Tên SKU, Số lượng thường đặt (VD: `SKU-002 • Trung bình: 45 Thùng`), Độ tin cậy (`92% Match`), Kho xuất đề xuất, và lý do (VD: *"Khách đã đặt 6 lần tại Quận 1, chu kỳ 14 ngày"*).
       - Nút **"⚡ Áp dụng ngay"**: Khi click sẽ tự động điền `product_id`, `quantity`, và `warehouse_id` vào form tạo đơn.
   - Khi người dùng chọn một `product_id`, hiển thị thêm dòng gợi ý nhỏ bên dưới: **"💡 Thường được đặt cùng:"** (gọi API `/api/recommendations/cross-sell`) cho phép thêm nhanh nhiều mặt hàng vào cùng đơn hàng.
2. **Trên trang Khách hàng & NCC (`frontend/pages/PartnersPage.jsx`):**
   - Trong Modal **"Lịch sử đơn hàng khách hàng"**, bổ sung thêm tab hoặc блок **"📊 Dự báo & Đề xuất Đặt hàng Tiếp theo"** hiển thị các mặt hàng khách hàng này có khả năng cao sắp đặt mua tiếp.

#### ✅ Tiêu chí Nghiệm thu (Acceptance Criteria)
- [ ] Tuyệt đối không dùng `import` / `export` trong `OrdersPage.jsx` và `PartnersPage.jsx`.
- [ ] Chọn khách hàng khác nhau sẽ cập nhật danh sách đề xuất hàng hóa theo thời gian thực.
- [ ] Click nút "Áp dụng" tự động điền chính xác SKU, số lượng gợi ý và kho xuất vào Form tạo đơn.

---

### 🟢 ISSUE #3: [Dev 1 - Backend] Hệ thống Vận chuyển Quốc tế Đa phương thức, Cảng Quốc tế & Thuế Carbon CBAM
* **Labels:** `enhancement`, `backend`, `international-logistics`, `esg-cbam`, `dev-1`
* **Branch:** `feat/dev1-international-shipping`
* **File được phép tạo/sửa:**
  * `backend/database/migrations_dev1.py` *(Bổ sung bảng vận tải quốc tế)*
  * `backend/services/international_service.py` *(Tạo mới)*
  * `backend/routers/international.py` *(Tạo mới)*

#### 🎯 Mô tả Nghiệp vụ & Mô hình Tính toán
Mở rộng năng lực của EcoLogix AI từ vận tải nội địa sang **Vận tải Quốc tế Đa phương thức (Cross-Border & Multimodal Freight)**:
1. **Danh mục Cảng biển, Sân bay & Cửa khẩu Quốc tế (`international_hubs`):**
   - Seed sẵn tối thiểu 12 Hub quốc tế trọng điểm kết nối với Việt Nam:
     - **Việt Nam:** Cảng Cát Lái (VNCLI), Cảng Cái Mép - Thị Vải (VNCMP), Sân bay Quốc tế Tân Sơn Nhất (SGN), Cửa khẩu Quốc tế Mộc Bài (VNMBA), Cửa khẩu Hữu Nghị (VNHNG).
     - **Châu Á & ASEAN:** Cảng Singapore (SGSIN), Cảng Thượng Hải (CNSHA), Cảng Busan (KRPUS), Cửa khẩu Phnom Penh (KHPNH), Bangkok / Laem Chabang (THLCH).
     - **Châu Âu & Mỹ:** Cảng Rotterdam - Hà Lan (NLRTM), Cảng Hamburg - Đức (DEHAM), Cảng Los Angeles - Mỹ (USLAX).
2. **4 Phương thức Vận tải Quốc tế & Hệ số Phát thải chuẩn GLEC / ISO 14083:**
   - `SEA_FCL` / `SEA_LCL` (Tàu biển Container): Chi phí thấp, tốc độ ~35 km/h, hệ số phát thải cực thấp **$0.016\text{ kg }CO_2/\text{tấn}\cdot\text{km}$**.
   - `RAIL_CROSS_BORDER` (Đường sắt liên vận quốc tế): Tốc độ ~55 km/h, hệ số phát thải **$0.028\text{ kg }CO_2/\text{tấn}\cdot\text{km}$**.
   - `ROAD_CROSS_BORDER` (Xe đầu kéo xuyên biên giới ASEAN/Trung Quốc): Tốc độ ~50 km/h, hệ số phát thải **$0.092\text{ kg }CO_2/\text{tấn}\cdot\text{km}$**.
   - `AIR_CARGO` (Vận tải hàng không quốc tế): Tốc độ ~750 km/h, chi phí cao, hệ số phát thải **$0.602\text{ kg }CO_2/\text{tấn}\cdot\text{km}$**.
3. **Tính toán Incoterms 2020, Phí Hải quan & Thuế Carbon Biên giới EU (CBAM):**
   - Hỗ trợ các điều kiện Incoterms: `EXW`, `FOB`, `CIF`, `DAP`, `DDP`.
   - Tính toán tổng chi phí quy đổi đa tiền tệ (`USD`, `EUR`, `VND`): Cước vận tải chính + Phụ phí nhiên liệu quốc tế (BAF/FSC) + Phí thông quan hải quan + Bảo hiểm hàng hóa (với CIF/DDP) + **Ước tính phí chứng chỉ Carbon CBAM** (khi tuyến đi tới các cảng Châu Âu như Rotterdam/Hamburg).
   - **So sánh Kịch bản Đa phương thức (Multimodal Comparison Engine):** Với cùng 1 lô hàng quốc tế (Origin → Destination, Trọng lượng tấn), hệ thống tự động so sánh giữa Đường biển vs Đường hàng không vs Kết hợp Đường biển - Đường sắt (Sea-Rail Multimodal) về: Thời gian (ngày), Chi phí (USD/VND) và Lượng $CO_2$ tiết kiệm.

#### 🗄️ Database Schema (`backend/database/migrations_dev1.py`)
```sql
CREATE TABLE IF NOT EXISTS international_hubs (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    hub_code VARCHAR(32) UNIQUE NOT NULL, -- VD: 'VNCLI', 'SGSIN', 'NLRTM'
    name TEXT NOT NULL,
    country VARCHAR(64) NOT NULL,
    region VARCHAR(64), -- 'ASEAN', 'EAST_ASIA', 'EU', 'NORTH_AMERICA'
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
    transport_mode VARCHAR(32) NOT NULL, -- 'SEA_FCL', 'SEA_LCL', 'AIR_CARGO', 'ROAD_CROSS_BORDER', 'RAIL_CROSS_BORDER'
    incoterm VARCHAR(16) DEFAULT 'FOB', -- 'EXW', 'FOB', 'CIF', 'DAP', 'DDP'
    hs_code VARCHAR(32) DEFAULT '8471.30',
    cargo_weight_tons REAL NOT NULL,
    cargo_volume_cbm REAL DEFAULT 15.0,
    cargo_value_usd REAL DEFAULT 25000.0,
    distance_km REAL,
    estimated_transit_days REAL,
    freight_cost_usd REAL,
    customs_Duty_usd REAL,
    insurance_usd REAL,
    cbam_carbon_tax_usd REAL DEFAULT 0.0,
    total_cost_usd REAL,
    total_cost_vnd REAL,
    co2_emission_kg REAL,
    co2_saved_vs_air_kg REAL DEFAULT 0.0,
    customs_status VARCHAR(32) DEFAULT 'DECLARATION_READY', -- 'DECLARATION_READY', 'IN_CUSTOMS', 'CLEARED', 'IN_TRANSIT', 'ARRIVED'
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY(origin_hub_id) REFERENCES international_hubs(id),
    FOREIGN KEY(destination_hub_id) REFERENCES international_hubs(id)
);
```

#### 🔌 API Endpoints (`backend/routers/international.py`)
* `GET /api/international/overview`: Trả về danh sách `hubs`, `shipments`, thống kê tổng sản lượng xuất nhập khẩu, tổng chi phí USD/VND, tổng $CO_2$ quốc tế và chỉ số tuân thủ CBAM.
* `POST /api/international/quote-compare`: Nhận `origin_hub_id`, `destination_hub_id`, `cargo_weight_tons`, `incoterm`, `cargo_value_usd` → Trả về bảng so sánh báo giá, thời gian & phát thải $CO_2$ của tất cả các phương thức vận tải khả thi.
* `POST /api/international/shipments`: Tạo vận đơn quốc tế mới (Bill of Lading / Air Waybill).
* `PATCH /api/international/shipments/{id}/customs`: Cập nhật trạng thái thông quan hải quan & hành trình quốc tế.

#### ✅ Tiêu chí Nghiệm thu (Acceptance Criteria)
- [ ] Tự động seed 12+ cảng/sân bay/cửa khẩu quốc tế với tọa độ thực tế và 4+ vận đơn quốc tế mẫu ngay khi khởi chạy.
- [ ] Tính khoảng cách hải trình/đường bay chuẩn xác và áp dụng hệ số nhân hải trình (Sea routing factor $\approx 1.35\times$ Great Circle Distance).
- [ ] Tính chính xác phí thuế carbon CBAM cho các chuyến hàng xuất sang khu vực `EU`.

---

### 🟢 ISSUE #4: [Dev 1 - Frontend] Trang Quản lý Vận chuyển Quốc tế & Bản đồ Hải trình/Đường bay Toàn cầu
* **Labels:** `enhancement`, `frontend`, `international-ui`, `leaflet-map`, `dev-1`
* **Branch:** `feat/dev1-international-shipping`
* **File được phép tạo:**
  * `frontend/pages/InternationalPage.jsx` *(Tạo mới hoàn toàn, xuất `Object.assign(window, { InternationalView })`)*

#### 🎯 Mô tả Giao diện (`InternationalView`)
1. **4 Thẻ KPI Vận tải Quốc tế:** Tổng lô hàng XNK, Tổng sản lượng (Tấn / CBM), Tổng cước Quốc tế (USD & quy đổi VNĐ), Lượng phát thải $CO_2$ tiết kiệm nhờ ưu tiên Hải vận/Đường sắt & Phí CBAM dự kiến.
2. **Bản đồ Hải trình & Tuyến Xuyên biên giới Toàn cầu (`EcoLeafletMap`):**
   - Hiển thị các điểm Cảng xuất phát (Việt Nam) nối tới các Cảng đích (Singapore, Thượng Hải, Busan, Rotterdam, Los Angeles, Phnom Penh...) với màu sắc phân biệt theo phương thức: Xanh dương (Tàu biển), Tím (Hàng không), Xanh lá (Đường bộ/Đường sắt xuyên biên giới).
3. **Công cụ So sánh Báo giá Đa phương thức & Tạo Vận đơn Quốc tế (Incoterms & CBAM Calculator):**
   - Chọn Cảng đi, Cảng đến, Phương thức (`SEA_FCL`, `AIR_CARGO`, `ROAD_CROSS_BORDER`, `RAIL_CROSS_BORDER`), Điều kiện Incoterms (`EXW`, `FOB`, `CIF`, `DDP`), Mã HS Code, Trọng lượng (Tấn).
   - Bấm **"🔍 So sánh Phương thức (AI Multimodal Quote)"** để xem bảng đối chiếu Chi phí (USD) - Thời gian (Ngày) - Phát thải ($CO_2$ & Thuế CBAM) trước khi bấm **"Tạo Vận Đơn Quốc Tế"**.
4. **Bảng Theo dõi Vận đơn & Trạng thái Thông quan Hải quan:**
   - Cho phép chuyển trạng thái thông quan (`DECLARATION_READY` → `IN_CUSTOMS` → `CLEARED` → `IN_TRANSIT` → `ARRIVED`).

#### ✅ Tiêu chí Nghiệm thu (Acceptance Criteria)
- [ ] File `frontend/pages/InternationalPage.jsx` viết hoàn toàn theo chuẩn Babel Standalone của dự án (không có `import`/`export`).
- [ ] Bản đồ Leaflet hiển thị rõ các tuyến vận tải xuyên quốc gia từ Việt Nam đi quốc tế.

---
---

# 👨‍💻 PHẦN CỦA DEV 2: SÀN GHÉP CHUYẾN LIÊN DOANH NGHIỆP & TỐI ƯU TẢI TRỌNG RỖNG (TÍNH NĂNG 3 TOÀN DIỆN)

---

### 🔵 ISSUE #5: [Dev 2 - Backend & Fleet UI] Chế độ Ghép chuyến Đội xe (Co-Loading Mode) & Đăng ký Chuyến chiều về rỗng (Empty Backhaul)
* **Labels:** `enhancement`, `backend`, `frontend`, `fleet-coloading`, `dev-2`
* **Branch:** `feat/dev2-vehicle-coloading-mode`
* **File được phép tạo/sửa:**
  * `backend/database/migrations_dev2.py` *(Tạo mới)*
  * `backend/services/vehicle_service.py` *(Mở rộng)*
  * `backend/routers/vehicles.py` *(Mở rộng)*
  * `frontend/pages/VehiclesPage.jsx` *(Mở rộng)*

#### 🎯 Mô tả Nghiệp vụ
Giải quyết bài toán từ góc nhìn của **Công ty A (Chủ xe)**: Khi xe của Công ty A đi giao hàng xong quay về rỗng (*Empty Backhaul*) hoặc xe đi giao hàng nhưng mới lấp đầy 40% tải trọng (*Partial Load / LTL*), Công ty A có thể **bật chế độ Ghép chuyến** ngay trên phương tiện để sẵn sàng nhận thêm hàng từ các công ty khác:
1. **Mở rộng thuộc tính Phương tiện (`vehicles`):**
   - Bổ sung các cột vào bảng `vehicles` (qua `migrations_dev2.py` an toàn):
     - `coloading_mode` (`VARCHAR(32)`): `'DISABLED'` (Chỉ chở nội bộ), `'BACKHAUL_EMPTY'` (Đang rỗng chiều về - Ưu tiên nhận ghép), `'PARTIAL_LOAD'` (Còn dư tải trọng chiều đi).
     - `current_load_kg` (`REAL DEFAULT 0`): Tải trọng hàng hiện tại trên xe.
     - `available_capacity_kg` (`REAL`): Tải trọng còn trống có thể nhận ghép (`max_load_kg - current_load_kg`).
     - `current_origin_name`, `current_origin_lat`, `current_origin_lng`: Điểm xuất phát chiều về / hiện tại của xe (VD: Biên Hòa, Đồng Nai hoặc Bình Dương).
     - `return_dest_name`, `return_dest_lat`, `return_dest_lng`: Điểm đích xe đang quay về (VD: Kho Tổng TP. Thủ Đức hoặc Quận 7).
     - `coload_rate_per_ton_km` (`REAL DEFAULT 12000`): Đơn giá ưu đãi nhận ghép chuyến (VNĐ/tấn/km — rẻ hơn 35% so với thuê xe riêng).
2. **Cập nhật Giao diện Quản lý Đội xe (`frontend/pages/VehiclesPage.jsx`):**
   - Trên mỗi thẻ phương tiện (Vehicle Card), hiển thị:
     - Thanh tiến trình tải trọng hiện tại (VD: `Đang chở: 800 / 2,500 kg • Còn trống: 1,700 kg có thể nhận ghép`).
     - Nút gạt / Dropdown **"🤝 Chế độ Ghép chuyến (Co-Loading)"**:
       - `🔒 Tắt ghép chuyến (Nội bộ)`
       - `🔄 Bật Ghép Chiều Về Rỗng (Empty Backhaul)`
       - `📦 Bật Ghép Tải Dư Chiều Đi (Partial Co-Load)`
     - Khi bật chế độ ghép chuyến, cho phép chọn nhanh **Điểm xuất phát chiều về → Điểm đích quay về** và khung giờ xe chạy để phát sóng lên Sàn Ghép chuyến Liên công ty.

#### 🔌 API Endpoints bổ sung trong `backend/routers/vehicles.py`
* `PATCH /api/vehicles/{vehicle_id}/coloading`: Bật/tắt chế độ ghép chuyến cho xe, cập nhật tải trọng còn trống (`available_capacity_kg`), điểm đi/điểm về và đơn giá ghép chuyến.

#### ✅ Tiêu chí Nghiệm thu (Acceptance Criteria)
- [ ] Migration tự động thêm cột vào bảng `vehicles` mà không làm mất dữ liệu xe hiện có.
- [ ] Người dùng có thể bật/tắt chế độ ghép chuyến cho bất kỳ xe nào ngay trên `VehiclesPage.jsx` với giao diện trực quan.

---

### 🔵 ISSUE #6: [Dev 2 - Backend Core] Thuật toán AI Khớp lệnh Ghép chuyến Liên công ty (Corridor Matching & Dynamic Waypoint Insertion)
* **Labels:** `enhancement`, `backend`, `algorithm`, `vrp-matching`, `dev-2`
* **Branch:** `feat/dev2-coloading-matching-engine`
* **File được phép tạo/sửa:**
  * `backend/database/migrations_dev2.py` *(Bổ sung bảng Sàn ghép chuyến)*
  * `backend/services/coloading_service.py` *(Tạo mới)*
  * `backend/routers/coloading.py` *(Tạo mới)*

#### 🎯 Mô tả Nghiệp vụ & Thuật toán Khớp lệnh (AI Backhaul & Co-Loading Matcher)
Xây dựng lõi thuật toán ghép nối giữa **Chuyến xe đang mở ghép của Công ty A (`coload_listings`)** và **Đơn hàng cần gửi ghép của Công ty B (`partner_cargo_requests`)**:
1. **Mô hình Dữ liệu Sàn Ghép chuyến Liên công ty (`migrations_dev2.py`):**
   - Bảng `coload_listings`: Lưu các chuyến xe (của Công ty A hoặc các doanh nghiệp đối tác trên hệ thống) đang bật chế độ ghép chuyến (`origin`, `destination`, `vehicle_id`, `host_company_name`, `available_weight_kg`, `departure_window`, `discount_pct`, `status`).
   - Bảng `coload_requests`: Lưu các đơn hàng từ các công ty khác (Công ty B, Công ty C...) muốn tìm xe ghép chuyến (`requester_company_name`, `cargo_Code`, `pickup_name`, `pickup_lat`, `pickup_lng`, `dropoff_name`, `dropoff_lat`, `dropoff_lng`, `weight_kg`, `time_window`, `offered_fee_vnd`, `status`).
   - Bảng `coload_matches`: Lưu các cặp ghép chuyến đã được khớp và duyệt thành công, kèm chỉ số kinh tế & môi trường.
2. **Thuật toán AI Chấm điểm Tương thích Hành lang Tuyến (`calculate_coload_match_score`):**
   Với một chuyến xe của Công ty A đi từ $O_A \to D_A$ và một đơn hàng của Công ty B cần giao từ $P_B \to D_B$:
   - **Bước 1 (Ràng buộc cứng về Tải trọng):** Kiểm tra $W_B \le W_{\text{available}}(A)$. Nếu vượt quá tải trọng trống → Loại.
   - **Bước 2 (Tính Độ lệch Lộ trình - Detour Distance $\Delta d$):**
     - Quãng đường gốc của xe A: $L_{\text{base}} = \text{dist}(O_A, D_A)$.
     - Quãng đường khi ghé lấy hàng của B và giao cho B trước khi về đích $D_A$:
       $$L_{\text{merged}} = \text{dist}(O_A, P_B) + \text{dist}(P_B, D_B) + \text{dist}(D_B, D_A)$$
     - Độ lệch quãng đường phát sinh: $\Delta d = L_{\text{merged}} - L_{\text{base}}$.
   - **Bước 3 (Tính Điểm Tương thích AI Match Score $0 - 100\%$):**
     - Điểm hành lang tuyến ($S_{\text{corridor}}$): Cao nhất khi $\Delta d$ nhỏ (điểm lấy và giao của B nằm dọc trên trục đường về của A).
     - Điểm tối ưu lấp đầy tải trọng ($S_{\text{utilization}} = \frac{W_B}{W_{\text{available}}(A)}$): Khuyến khích lấp đầy tải trọng rỗng.
     - Điểm tương thích khung giờ ($S_{\text{time}}$): Kiểm tra giao thoa khung giờ.
     - Tổng điểm: $\text{MatchScore} = 0.55 \cdot S_{\text{corridor}} + 0.30 \cdot S_{\text{utilization}} + 0.15 \cdot S_{\text{time}}$.
3. **Tính toán Hiệu quả Kinh tế & ESG Đôi bên cùng có lợi (Win-Win-Win Economics):**
   - **Nếu Công ty B tự thuê xe riêng chạy chuyến độc lập ($L_{\text{standalone}}$):** Tốn chi phí $C_{\text{standalone}}$ và thải ra $E_{\text{standalone}}\text{ kg }CO_2$.
   - **Khi ghép lên chuyến về rỗng của Công ty A:**
     - Chi phí phát sinh thực tế chỉ tính trên quãng đường lệch $\Delta d$.
     - **Công ty B tiết kiệm:** $30\% - 45\%$ cước vận chuyển.
     - **Công ty A thu thêm:** Doanh thu ròng từ chuyến xe vốn dĩ chạy không về kho.
     - **Xã hội & ESG cắt giảm:** $\Delta CO_2\text{ saved} = E_{\text{standalone}} - E(\Delta d)\text{ (kg }CO_2\text{)}$ nhờ loại bỏ hoàn toàn 1 chuyến xe tải chạy riêng!

#### 🔌 API Endpoints (`backend/routers/coloading.py`)
* `GET /api/coloading/marketplace`: Lấy toàn bộ danh sách chuyến xe đang mở ghép (`listings`), danh sách đơn hàng từ các công ty khác đang chờ ghép (`requests`), lịch sử ghép thành công (`matches`) và thống kê tổng doanh thu chia sẻ + $CO_2$ cắt giảm.
* `POST /api/coloading/listings`: Công ty A đăng chuyến xe chiều về rỗng / còn dư tải lên sàn.
* `POST /api/coloading/requests`: Đăng đơn hàng cần tìm xe ghép chuyến (hỗ trợ mô phỏng đóng vai Công ty B đăng đơn hoặc nhận đơn từ Công ty B).
* `GET /api/coloading/recommend-matches?listing_id={id}`: Chạy thuật toán AI Corridor Matching trả về các đơn hàng của công ty khác khớp nhất với chuyến xe của Công ty A (kèm `% Match Score`, `detour_km`, `extra_revenue_vnd`, `co2_saved_kg`).
* `POST /api/coloading/accept-match`: Công ty A bấm **"Nhận đơn ghép chuyến"** → Tự động trừ tải trọng trống trên xe, tạo bản ghi `coload_matches`, cập nhật trạng thái đơn và cộng tín chỉ $CO_2$ tiết kiệm.

#### ✅ Tiêu chí Nghiệm thu (Acceptance Criteria)
- [ ] Seed sẵn dữ liệu mẫu phong phú: 3+ chuyến xe đang bật chế độ ghép chuyến và 5+ đơn hàng từ các công ty đối tác (VD: *Công ty Thực phẩm Xanh Bình Dương*, *Công ty Bao bì Đồng Nai*, *Hợp tác xã Nông sản Long Khánh*...) để demo ngay lập tức.
- [ ] Thuật toán tính chính xác độ lệch lộ trình $\Delta d\text{ (km)}$ bằng tọa độ địa lý thực tế.

---

### 🔵 ISSUE #7: [Dev 2 - Frontend] Giao diện Sàn Giao dịch Ghép chuyến Liên Doanh Nghiệp (`ColoadingPage.jsx`)
* **Labels:** `enhancement`, `frontend`, `marketplace-ui`, `leaflet-map`, `dev-2`
* **Branch:** `feat/dev2-coloading-marketplace-ui`
* **File được phép tạo:**
  * `frontend/pages/ColoadingPage.jsx` *(Tạo mới hoàn toàn, xuất `Object.assign(window, { ColoadingView })`)*

#### 🎯 Mô tả Giao diện (`ColoadingView`)
1. **4 Thẻ KPI Kinh tế Chia sẻ & ESG:**
   - Số xe đang bật chế độ Ghép chuyến / Chiều về rỗng.
   - Tỷ lệ lấp đầy tải trọng tăng thêm (`+34.5% Fleet Utilization`).
   - Tổng Doanh thu phụ thêm thu được từ ghép chuyến (VNĐ) & Chi phí tiết kiệm cho đối tác.
   - Tổng lượng phát thải $CO_2$ cắt giảm nhờ triệt tiêu xe chạy rỗng (kg $CO_2$).
2. **Bản đồ Trực quan hóa Hành lang Ghép chuyến (`EcoLeafletMap`):**
   - Hiển thị tuyến đường chính của xe Công ty A (VD: Biên Hòa → TP. Thủ Đức) và các điểm lấy/giao hàng ghép của Công ty B nằm dọc theo hành lang tuyến đường đó.
3. **Khu vực Khớp lệnh AI (AI Co-Loading Matchmaker):**
   - Khi chọn 1 xe của Công ty A đang mở chế độ ghép chuyến (VD: *Xe 51C-889.20 đang từ Bình Dương về trống 1,800 kg*), hệ thống hiển thị danh sách **Đơn hàng từ công ty khác phù hợp nhất**:
     - Hiển thị Badge: **`94% AI Match`** • Độ lệch đường: **`+2.4 km`** • Tải trọng đơn: **`650 kg`** • Doanh thu nhận thêm: **`+850,000 đ`** • Giảm phát thải: **`-14.2 kg CO₂`**.
     - Nút **"🤝 Nhận ghép đơn này lên xe"**: Duyệt ghép chỉ với 1 cú click.
4. **2 Form Tương tác Hai chiều (Đóng vai Chủ xe A & Chủ hàng B):**
   - Tab 1: **Đăng chuyến xe rỗng / dư tải của công ty bạn** để nhận hàng từ công ty khác.
   - Tab 2: **Gửi yêu cầu ghép hàng sang xe công ty khác** khi đội xe nội bộ quá tải.

#### ✅ Tiêu chí Nghiệm thu (Acceptance Criteria)
- [ ] Không sử dụng `import` / `export` theo đúng chuẩn Babel Standalone của dự án.
- [ ] Luồng demo mượt mà: Bật chế độ ghép chuyến → Xem gợi ý đơn hàng từ công ty B kèm điểm AI Match Score → Bấm Nhận đơn ghép → Cập nhật tải trọng xe, doanh thu và bản đồ ngay lập tức.

---

### 🔵 ISSUE #8: [Dev 2 - Backend & Routing UI] Tích hợp Chèn Điểm dừng Ghép chuyến vào Lộ trình VRP & Báo cáo Chia sẻ Lợi ích
* **Labels:** `enhancement`, `routing-vrp`, `frontend`, `dev-2`
* **Branch:** `feat/dev2-coloading-marketplace-ui`
* **File được phép sửa:**
  * `backend/services/routing_service.py`
  * `frontend/pages/RoutingPage.jsx`

#### 🎯 Mô tả Nghiệp vụ
1. **Trong `backend/services/routing_service.py` & `frontend/pages/RoutingPage.jsx`:**
   - Bổ sung tuỳ chọn **"🤝 Bao gồm điểm dừng Ghép chuyến chiều về (Include Backhaul Co-loading Stops)"** khi tối ưu lộ trình hoặc hiển thị danh sách các chuyến xe đã ghép tải thành công trong tab Lịch trình (`schedule`).
   - Hiển thị huy hiệu **`[Ghép chuyến B2B]`** trên các chặng có kết hợp chở hàng cho công ty đối tác, giúp điều phối viên (Dispatcher) theo dõi trên cùng một bảng điều khiển VRP.

#### ✅ Tiêu chí Nghiệm thu (Acceptance Criteria)
- [ ] Không làm ảnh hưởng tới 4 thuật toán CVRPTW hiện hữu (`auto`, `simulated_annealing`, `clarke_wright`, `nn_or_opt`).
- [ ] Hiển thị rõ phần doanh thu cộng thêm và $CO_2$ tiết kiệm được từ các điểm dừng ghép chuyến.

---

## 🔄 5. QUY TRÌNH GIT WORKFLOW ĐỂ MERGE KHÔNG XUNG ĐỘT

1. **Bước 1:** Team Lead đẩy **Foundation Commit (Bước 0)** lên nhánh `main`.
2. **Bước 2:** Hai Dev kéo nhánh `main` mới nhất về máy:
   - **Dev 1** tạo nhánh: `git checkout -b feat/dev1-reco-and-intl`
   - **Dev 2** tạo nhánh: `git checkout -b feat/dev2-coloading-b2b`
3. **Bước 3:** Trong quá trình code, mỗi Dev **chỉ tạo và chỉnh sửa đúng các file trong danh sách File Độc Quyền của mình** (Mục 2.3).
4. **Bước 4:** Khi tạo Pull Request (PR) vào `main`:
   - Vì tập hợp file thay đổi của PR #1 (Dev 1) và PR #2 (Dev 2) rời nhau 100% ($\text{Files}(\text{Dev 1}) \cap \text{Files}(\text{Dev 2}) = \emptyset$), GitHub sẽ báo **`Able to merge. These branches can be automatically merged`** với **0 conflict**, bất kể ai merge trước hay sau!
