# 📸 Hướng Dẫn Chụp Ảnh Demo Cho README

## 🎯 Mục Tiêu
Chụp 25+ ảnh màn hình chất lượng cao để minh họa các tính năng của EcoLogix-AI trên GitHub README.

---

## 📂 Cấu Trúc Thư Mục

Tất cả ảnh sẽ được lưu vào:
```
D:\Web\AIinEco\docs\images\
```

**Quy tắc đặt tên file:**
- Chữ thường, dấu gạch ngang (kebab-case)
- Mô tả rõ ràng nội dung
- Format: `.png` (chất lượng cao, không nén)

**Ví dụ:**
- ✅ `dashboard-overview.png`
- ✅ `ai-chat-multiagent.png`
- ❌ `Screenshot 2026-01-10.png`
- ❌ `Untitled.jpg`

---

## 🚀 BƯỚC 1: Khởi Chạy Dự Án

### 1.1. Cài Đặt Dependencies (Nếu Chưa Cài)

**Backend:**
```powershell
# Tạo virtual environment (nếu chưa có)
python -m venv .venv

# Kích hoạt
.\.venv\Scripts\Activate.ps1

# Cài đặt packages
pip install -r requirements.txt
```

**Frontend:**
```powershell
cd frontend
npm install
```

---

### 1.2. Seed Dữ Liệu Demo

```powershell
# Từ thư mục gốc dự án
python -c "from backend.database.seed import seed_all; seed_all()"
```

**Dữ liệu được tạo:**
- ✅ 4 kho hàng (HCM, Bình Dương, Đồng Nai, Long An)
- ✅ 10 SKUs (SKU-001 đến SKU-010)
- ✅ 50+ đơn hàng với các trạng thái khác nhau
- ✅ 8 phương tiện (xe xăng, điện, hybrid)
- ✅ 20 đối tác
- ✅ Dữ liệu lịch sử 90 ngày

---

### 1.3. Khởi Chạy Backend

**Terminal 1:**
```powershell
# Từ thư mục gốc
python run.py
```

**Kiểm tra:**
- Backend chạy tại: http://localhost:3000
- API Docs: http://localhost:3000/docs

---

### 1.4. Khởi Chạy Frontend

**Terminal 2:**
```powershell
cd frontend
npm run dev
```

**Kiểm tra:**
- Frontend chạy tại: http://localhost:5173

---

## 📸 BƯỚC 2: Chuẩn Bị Chụp Ảnh

### 2.1. Đăng Nhập
- Mở trình duyệt: http://localhost:5173
- Đăng nhập với:
  - Username: `admin`
  - Password: `admin123`

### 2.2. Cài Đặt Trình Duyệt
- **Zoom:** 100% (Ctrl + 0)
- **Chế độ toàn màn hình:** F11 (ẩn thanh trình duyệt)
- **Độ phân giải:** Tối thiểu 1920x1080

### 2.3. Công Cụ Chụp Màn Hình
- **Windows:** Win + Shift + S (Snipping Tool)
- **macOS:** Cmd + Shift + 4
- **Extension:** Awesome Screenshot (Chrome/Edge)

---

## 📋 BƯỚC 3: Checklist Chụp Ảnh (25 Ảnh)

### 🏠 Category 1: Dashboard & Overview (4 ảnh)

#### ✅ Ảnh 1: Dashboard Tổng Quan
**URL:** http://localhost:5173/dashboard

**Nội dung cần có:**
- Thẻ KPIs: Doanh thu, Đơn hàng, Tỷ lệ giao hàng, Lợi nhuận
- Biểu đồ Line Chart: Doanh thu theo tháng
- Biểu đồ Bar Chart: Top 5 sản phẩm
- Biểu đồ Pie Chart: Phân tích theo khu vực

**Lưu vào:** `docs/images/dashboard-overview.png`

---

#### ✅ Ảnh 2: Dashboard Carbon Footprint
**URL:** http://localhost:5173/analytics (tab Carbon)

**Nội dung cần có:**
- Tổng CO2 emissions
- Phân loại Scope 1, 2, 3
- Biểu đồ Line Chart: CO2 theo thời gian
- So sánh với mục tiêu Net-Zero

**Lưu vào:** `docs/images/dashboard-carbon.png`

---

#### ✅ Ảnh 3: Dashboard Hiệu Suất Giao Hàng
**URL:** http://localhost:5173/analytics (tab Delivery Performance)

**Nội dung cần có:**
- Tỷ lệ giao đúng hạn (%)
- Thời gian giao trung bình
- Biểu đồ so sánh theo tháng

**Lưu vào:** `docs/images/dashboard-performance.png`

---

### 🤖 Category 2: AI Multi-Agent Chat (3 ảnh)

#### ✅ Ảnh 4: AI Chat với Trace Log
**URL:** http://localhost:5173/dashboard (widget AI Chat)

**Hội thoại mẫu:**
```
User: "Dự báo nhu cầu SKU-002 trong 14 ngày tới cho khu vực Bình Dương"
```

**Nội dung cần có:**
- Input user rõ ràng
- Trace log hiển thị từng bước:
  - ✅ Intent Parser
  - ✅ Demand Agent
  - ✅ Inventory Agent
  - ✅ Route Agent
  - ✅ Finance Agent
  - ✅ ESG Agent
- Mỗi step có icon ✅ và timestamp

**Lưu vào:** `docs/images/ai-chat-multiagent.png`

---

#### ✅ Ảnh 5: AI Proposal Card
**URL:** Tiếp tục từ ảnh 4

**Nội dung cần có:**
- Proposal card với:
  - Tóm tắt đề xuất
  - Chi phí dự kiến
  - CO2 emissions
  - Tiết kiệm (nếu có)
  - Nút "Accept" / "Decline"

**Lưu vào:** `docs/images/ai-proposal-card.png`

---

#### ✅ Ảnh 6: Stateful Conversation
**URL:** Tiếp tục trong chat

**Hội thoại mẫu:**
```
User: "Dự báo SKU-002"
AI: [Dự báo 7 ngày mặc định]

User: "Tăng lên 14 ngày"
AI: [Dự báo 14 ngày, không cần nhắc lại SKU-002]

User: "Chỉ cho Bình Dương"
AI: [Dự báo 14 ngày, chỉ Bình Dương]
```

**Nội dung cần có:**
- 3 lượt hội thoại liên tiếp
- Chứng minh AI nhớ context (không cần nhắc lại)

**Lưu vào:** `docs/images/ai-stateful-conversation.png`

---

### 📦 Category 3: Inventory & Forecasting (4 ảnh)

#### ✅ Ảnh 7: Bản Đồ Kho
**URL:** http://localhost:5173/inventory

**Nội dung cần có:**
- Bản đồ Leaflet với markers hiển thị 4 kho
- Zoom phù hợp để thấy khu vực Nam Bộ
- Popup khi click vào marker (tên kho, địa chỉ)

**Lưu vào:** `docs/images/warehouse-map.png`

---

#### ✅ Ảnh 8: Form Tạo Kho Mới
**URL:** http://localhost:5173/inventory (nút "Add Warehouse")

**Nội dung cần có:**
- Form với các trường: Name, Address, Capacity
- Bản đồ tương tác (click để chọn vị trí)
- Marker di chuyển theo address được nhập

**Lưu vào:** `docs/images/warehouse-create-form.png`

---

#### ✅ Ảnh 9: Danh Sách SKU
**URL:** http://localhost:5173/inventory (tab SKUs)

**Nội dung cần có:**
- Bảng danh sách SKU với:
  - SKU Code
  - Product Name
  - Current Stock
  - Reorder Point
  - Status (In Stock / Low Stock / Out of Stock)
- Màu sắc khác nhau theo status:
  - Xanh: In Stock
  - Vàng: Low Stock
  - Đỏ: Out of Stock

**Lưu vào:** `docs/images/sku-list.png`

---

#### ✅ Ảnh 10: Biểu Đồ Dự Báo
**URL:** http://localhost:5173/forecasting (chọn 1 SKU)

**Nội dung cần có:**
- Line chart với:
  - Dữ liệu lịch sử (màu xanh đậm)
  - Dự báo 14-30 ngày (màu xanh nhạt)
  - Confidence interval (vùng mờ)
  - Safety stock line (màu vàng đứt nét)
  - Reorder point line (màu đỏ đứt nét)
- Legend rõ ràng

**Lưu vào:** `docs/images/demand-forecast-chart.png`

---

### 🚛 Category 4: Routing & Vehicles (3 ảnh)

#### ✅ Ảnh 11: Danh Sách Phương Tiện
**URL:** http://localhost:5173/vehicles

**Nội dung cần có:**
- Bảng hoặc card view với:
  - Vehicle ID
  - Type (Diesel / Gasoline / Electric / Hybrid)
  - Capacity (tons)
  - Status (Available / In Use / Maintenance)
  - Icon xe khác nhau theo type

**Lưu vào:** `docs/images/vehicle-fleet.png`

---

#### ✅ Ảnh 12: Bản Đồ Tuyến Đường Tối Ưu
**URL:** http://localhost:5173/routing

**Nội dung cần có:**
- Bản đồ với:
  - Marker kho xuất phát (màu xanh lá)
  - Markers điểm giao hàng (màu xanh dương)
  - Polylines nối các điểm (màu khác nhau cho từng tuyến)
  - Số thứ tự trên mỗi điểm (1, 2, 3...)
- Chọn case có 5-8 điểm giao hàng

**Lưu vào:** `docs/images/route-optimization-map.png`

---

#### ✅ Ảnh 13: Bảng So Sánh Routes
**URL:** http://localhost:5173/routing (phần comparison table)

**Nội dung cần có:**
- Table với 3-4 routes:
  - Route ID
  - Vehicle
  - Total Distance (km)
  - Duration (hours)
  - Fuel Cost (VNĐ)
  - CO2 Emissions (kg)
  - Total Cost (VNĐ)
- Highlight route tốt nhất (màu xanh)

**Lưu vào:** `docs/images/route-comparison-table.png`

---

### 🌱 Category 5: Carbon Analytics (2 ảnh)

#### ✅ Ảnh 14: Dashboard Carbon Footprint
**URL:** http://localhost:5173/analytics

**Nội dung cần có:**
- KPIs:
  - Total CO2 Emissions
  - Scope 1, 2, 3 breakdown
  - % giảm so với tháng trước
- Biểu đồ Line Chart: CO2 theo thời gian
- Biểu đồ Pie Chart: Phân bổ theo Scope

**Lưu vào:** `docs/images/carbon-footprint-dashboard.png`

---

#### ✅ Ảnh 15: So Sánh Xe Xanh
**URL:** http://localhost:5173/analytics (tab Green Vehicle Analysis)

**Nội dung cần có:**
- Comparison table:
  - Diesel Truck vs Electric Truck
  - Fuel/Electricity cost (VNĐ/tháng)
  - Maintenance cost
  - Carbon tax
  - Total cost
  - CO2 emissions
  - Savings (VNĐ và %)
- Bar chart so sánh trực quan

**Lưu vào:** `docs/images/green-vehicle-comparison.png`

---

### 📋 Category 6: Orders & Partners (2 ảnh)

#### ✅ Ảnh 16: Danh Sách Đơn Hàng
**URL:** http://localhost:5173/orders

**Nội dung cần có:**
- Bộ lọc trạng thái (All / Pending / In Transit / Delivered / Cancelled)
- Bảng với:
  - Order ID
  - Customer
  - Products
  - Status (badge màu khác nhau)
  - Created Date
  - Delivery Date
- Pagination (trang 1/5)

**Lưu vào:** `docs/images/order-list.png`

---

#### ✅ Ảnh 17: Danh Sách Đối Tác
**URL:** http://localhost:5173/partners

**Nội dung cần có:**
- Tab: Customers / Suppliers
- Bảng với:
  - Partner Name
  - Type (Customer / Supplier)
  - Contact
  - Total Orders
  - Rating (sao)
  - Status (Active / Inactive)

**Lưu vào:** `docs/images/partner-list.png`

---

### 📊 Category 7: Analytics & Reports (3 ảnh)

#### ✅ Ảnh 18: Báo Cáo Tổng Hợp
**URL:** http://localhost:5173/analytics

**Nội dung cần có:**
- Nhiều loại biểu đồ:
  - Line chart: Doanh thu theo thời gian
  - Bar chart: Top sản phẩm
  - Pie chart: Phân bổ theo khu vực
  - Heatmap: Hiệu suất theo ngày

**Lưu vào:** `docs/images/analytics-reports.png`

---

#### ✅ Ảnh 19: Biểu Đồ Doanh Thu
**URL:** http://localhost:5173/analytics (tab Revenue)

**Nội dung cần có:**
- Line chart với:
  - Doanh thu 12 tháng
  - Trend line
  - Target line (mục tiêu)
  - Tooltip hiển thị chi tiết

**Lưu vào:** `docs/images/revenue-chart.png`

---

#### ✅ Ảnh 20: Phân Tích Lợi Nhuận
**URL:** http://localhost:5173/analytics (tab Profit)

**Nội dung cần có:**
- Stacked bar chart:
  - Revenue (xanh lá)
  - Cost (đỏ)
  - Profit (xanh dương)
- Profit margin (%)

**Lưu vào:** `docs/images/profit-analysis.png`

---

### 🔐 Category 8: Authentication (1 ảnh)

#### ✅ Ảnh 21: Trang Đăng Nhập
**URL:** http://localhost:5173/login (trước khi đăng nhập)

**Nội dung cần có:**
- Logo EcoLogix-AI
- Form đăng nhập:
  - Username field
  - Password field
  - "Remember me" checkbox
  - Login button
- Link "Forgot Password?"
- Giao diện clean, hiện đại

**Lưu vào:** `docs/images/login-page.png`

---

## ✅ BƯỚC 4: Tổ Chức Và Kiểm Tra Ảnh

### 4.1. Kiểm Tra Danh Sách Ảnh

```powershell
# Liệt kê tất cả ảnh đã chụp
Get-ChildItem docs/images/*.png | Format-Table Name, Length
```

**Checklist:**
- [ ] 21 ảnh đã được chụp
- [ ] Tất cả file đều là .png
- [ ] Tên file theo quy tắc kebab-case
- [ ] Kích thước file hợp lý (200KB - 2MB)

---

### 4.2. Xem Trước Ảnh

```powershell
# Mở thư mục để xem
explorer docs\images
```

**Kiểm tra chất lượng:**
- ✅ Độ phân giải rõ nét (tối thiểu 1920x1080)
- ✅ Không bị mờ, vỡ hạt
- ✅ Màu sắc chính xác
- ✅ Nội dung đầy đủ theo yêu cầu
- ✅ Không có thông tin nhạy cảm

---

## 📤 BƯỚC 5: Commit & Push Lên GitHub

### 5.1. Add Ảnh Vào Git

```powershell
# Từ thư mục gốc dự án
git add docs/images/*.png
git add docs/SCREENSHOT_GUIDE.md
```

### 5.2. Commit

```powershell
git commit -m "docs: Add 21 high-quality screenshots for README"
```

### 5.3. Push Lên GitHub

```powershell
git push origin main
```

---

## 🌐 BƯỚC 6: Cập Nhật README.md

Ảnh đã được push lên GitHub sẽ tự động hiển thị trong README.md với cú pháp:

```markdown
![Dashboard Overview](./docs/images/dashboard-overview.png)
*Hình 4.1: Dashboard tổng quan với KPIs và biểu đồ phân tích*
```

**Kiểm tra trên GitHub:**
1. Truy cập: https://github.com/Yhucyor/EcoLogix-AI
2. Scroll xuống README.md
3. Xác nhận tất cả ảnh hiển thị đúng

---

## 🎨 Tips Chụp Ảnh Chuyên Nghiệp

### ✅ DO (NÊN):
- Chụp toàn màn hình (F11)
- Zoom 100%
- Dữ liệu đầy đủ, đẹp mắt
- Màu sắc hài hòa
- Tên file rõ ràng

### ❌ DON'T (KHÔNG NÊN):
- Chụp với thanh trình duyệt
- Zoom quá to/nhỏ
- Dữ liệu trống rỗng
- Thông tin nhạy cảm
- File .jpg (chất lượng thấp)

---

## 📞 Hỗ Trợ

Nếu gặp vấn đề:
1. Kiểm tra backend đang chạy: http://localhost:3000/docs
2. Kiểm tra frontend đang chạy: http://localhost:5173
3. Xem logs trong terminal
4. Chạy lại seed data nếu thiếu dữ liệu

---

**Happy Screenshotting! 📸✨**
