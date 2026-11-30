# EcoLogix AI - Kịch Bản Demo Business Hoàn Chỉnh 🎯

## 📋 Mục Lục
1. [Tổng Quan Kịch Bản](#1-tổng-quan-kịch-bản)
2. [Kịch Bản 1: Quản Lý Đơn Hàng End-to-End](#2-kịch-bản-1-quản-lý-đơn-hàng-end-to-end)
3. [Kịch Bản 2: Dự Báo Nhu Cầu & Tối Ưu Tồn Kho](#3-kịch-bản-2-dự-báo-nhu-cầu--tối-ưu-tồn-kho)
4. [Kịch Bản 3: Tối Ưu Tuyến Đường Với AI](#4-kịch-bản-3-tối-ưu-tuyến-đường-với-ai)
5. [Kịch Bản 4: Phân Tích Carbon Footprint & ESG](#5-kịch-bản-4-phân-tích-carbon-footprint--esg)
6. [Kịch Bản 5: Multi-Agent AI Chatbot](#6-kịch-bản-5-multi-agent-ai-chatbot)
7. [Kịch Bản 6: Live-Code 15 Phút (Vòng Chung Kết)](#7-kịch-bản-6-live-code-15-phút-vòng-chung-kết)
8. [Kịch Bản 7: Scenario Analysis (What-If)](#8-kịch-bản-7-scenario-analysis-what-if)
9. [Checklist Demo Trước BGK](#9-checklist-demo-trước-bgk)

---

## 1. Tổng Quan Kịch Bản

### 🎯 Mục Tiêu Demo
- **Thời gian:** 15-20 phút
- **Đối tượng:** Ban Giám Khảo cuộc thi AI in Economics 2026
- **Mục đích:** 
  - Chứng minh giải pháp giải quyết bài toán thực tế của SMEs logistics
  - Thể hiện tính ưu việt của Multi-Agent AI
  - Minh họa tiết kiệm chi phí 15-25% và giảm CO2 20-35%

### 📊 Data Có Sẵn Trong Hệ Thống
- ✅ **31 orders** (COMPLETED, SHIPPING, PENDING, PROCESSING)
- ✅ **8 routes** đã tối ưu (tiết kiệm 15-28% km)
- ✅ **10 products** đa dạng (SKU-001 đến SKU-010)
- ✅ **13 customers** phân bố TP.HCM (Q1, Q3, Q5, Q10, Thủ Đức)
- ✅ **8 vehicles** (bao gồm 2 xe điện EV)
- ✅ **42 forecasts** (dự báo 30 ngày với accuracy 94%+)
- ✅ **6 AI agents** hoạt động (Demand, Route, ESG, Finance, Chatbot, Risk)

---

## 2. Kịch Bản 1: Quản Lý Đơn Hàng End-to-End

### 📌 Use Case
**Bối cảnh:** Doanh nghiệp nhận được 5 đơn hàng mới trong ngày, cần:
1. Nhập đơn hàng vào hệ thống
2. Phân bổ xe và tuyến đường
3. Theo dõi trạng thái giao hàng
4. Xác nhận hoàn thành và thanh toán

### 🎬 Script Demo (5 phút)

#### **Bước 1: Dashboard Overview (30s)**
```
"Chúng ta đang xem Dashboard tổng quan của EcoLogix-AI.
Hiện tại doanh nghiệp có:
- 31 đơn hàng đang xử lý
- Doanh thu tháng này: 209 triệu VNĐ
- 8 xe đang hoạt động với tỷ lệ sử dụng 87%
"
```

**Action:** Mở trang Dashboard (http://localhost:5173/dashboard)

#### **Bước 2: Xem Danh Sách Orders (1 phút)**
```
"Chuyển sang trang Orders, ta thấy chi tiết 31 đơn hàng:
- 25 orders đã COMPLETED (màu xanh)
- 4 orders đang SHIPPING (màu xanh dương)
- 2 orders PENDING (màu vàng)

Lọc theo status để xem orders cần xử lý..."
```

**Action:** 
- Mở `/orders`
- Click filter "PENDING" để thấy 2 orders chờ xử lý
- Hover vào order để xem popup chi tiết

#### **Bước 3: Xem Chi Tiết Order (1.5 phút)**
```
"Click vào order ORD-2026-029 để xem chi tiết:
- Khách hàng: Siêu Thị CoopMart Quận 1 (VIP tier)
- Sản phẩm: 3 items (SKU-001: Nước Ngọt x50, SKU-003: Mì Gói x30, SKU-005: Sữa x20)
- Tổng giá trị: 2.1 triệu VNĐ
- Thời gian giao: 8:00-12:00 (không vi phạm giờ cấm tải)
- Trạng thái: COMPLETED

Timeline tracking:
✓ Tạo đơn: 2024-11-25 08:30
✓ Assigned tài xế: 2024-11-25 09:15
✓ Xuất kho: 2024-11-25 09:45
✓ Đang vận chuyển: 2024-11-25 10:00
✓ Giao thành công: 2024-11-25 11:30
"
```

**Action:**
- Click vào order ORD-2026-029
- Scroll để xem order items
- Xem timeline tracking

#### **Bước 4: Workflow Tạo Order Mới (Demo Optional) (2 phút)**
```
"Nếu muốn tạo order mới, chỉ cần:
1. Click nút 'Tạo Đơn Hàng Mới'
2. Chọn khách hàng: Lotte Mart Quận 7
3. Chọn sản phẩm: SKU-002 (Dầu Ăn) x100 thùng
4. Chọn kho xuất: WH-TD-001 (Kho Thủ Đức)
5. Thời gian giao: 14:00-17:00
6. AI tự động tính:
   - Tổng giá trị: 2.5 triệu VNĐ
   - Phí vận chuyển: 125,000 VNĐ (5%)
   - Trọng lượng: 250kg
   - Đề xuất xe: 51C-12345 (Xe Tải 1.5T)
7. Submit → Order chuyển sang PENDING
"
```

**Action:**
- Click "Tạo Đơn Hàng Mới" (nếu có button)
- Điền form demo
- Show kết quả AI suggest xe phù hợp

### 📈 Key Metrics To Highlight
- ✅ **80% tự động hóa** quy trình từ nhận đơn → phân xe → giao hàng
- ✅ **94% giao hàng đúng hạn** (tăng từ 82% trước khi dùng AI)
- ✅ **Timeline tracking** real-time giúp khách hàng an tâm

---

## 3. Kịch Bản 2: Dự Báo Nhu Cầu & Tối Ưu Tồn Kho

### 📌 Use Case
**Bối cảnh:** Sắp đến Tết Nguyên Đán, doanh nghiệp cần dự báo nhu cầu để:
1. Tránh hết hàng (out-of-stock) → mất khách
2. Tránh tồn kho dư thừa → tăng chi phí lưu kho
3. Tính toán safety stock hợp lý

### 🎬 Script Demo (4 phút)

#### **Bước 1: Xem Inventory Overview (1 phút)**
```
"Vào trang Inventory, ta thấy:
- 10 sản phẩm đang quản lý
- 28 inventory records across 6 kho

SKU-001 (Nước Ngọt):
  - Kho Thủ Đức: 450 thùng (màu xanh - OK)
  - Kho Quận 7: 180 thùng (màu vàng - Low Stock ⚠️)
  - Kho Bình Dương: 320 thùng (màu xanh - OK)

SKU-003 (Mì Gói):
  - Kho Quận 7: 50 thùng (màu đỏ - Critical Stock ❌)
  - Reorder Point: 120 thùng
  → Cần nhập hàng ngay!
"
```

**Action:**
- Mở `/inventory`
- Xem bảng inventory với màu status badges
- Highlight SKU có low stock

#### **Bước 2: Xem Forecast 30 Ngày (2 phút)**
```
"Click vào SKU-001 để xem dự báo nhu cầu:

Biểu đồ Line Chart hiển thị:
- Đường màu xanh: Dữ liệu lịch sử (30 ngày qua)
  Trung bình: 125 thùng/ngày
  
- Đường màu cam: Dự báo 30 ngày tới
  Dự báo tăng lên 160 thùng/ngày (do gần Tết)
  
- Vùng màu xanh nhạt: Confidence interval 95%
  Dao động: 140-180 thùng/ngày
  
- Đường màu đỏ đứt nét: Reorder Point = 650 thùng
  → Khi tồn kho giảm xuống dưới 650, cần đặt hàng ngay

Model thông tin:
- Algorithm: LightGBM + Prophet Hybrid
- Accuracy: 94.2% (MAPE 5.8%)
- Features: 15+ (trend, seasonality, weather, holidays)
- Trained on: 90 ngày data

Safety Stock Recommendation:
- Safety Stock: 180 thùng (phục vụ 1.1 ngày)
- Reorder Point: 650 thùng (phục vụ 4 ngày + lead time 2 ngày)
"
```

**Action:**
- Click vào SKU-001
- Xem biểu đồ forecast với confidence bands
- Scroll để xem model metrics

#### **Bước 3: AI Recommendation (1 phút)**
```
"Hệ thống AI đề xuất:

1. Nhập hàng ngay cho SKU-003 (Mì Gói):
   - Số lượng: 500 thùng
   - Lý do: Tồn kho 50 < Reorder Point 120
   - Nhà cung cấp: Nhà Máy Bao Bì Sài Gòn
   - Thời gian giao: 2 ngày
   - Chi phí: 7.5 triệu VNĐ

2. Tăng Safety Stock cho SKU-001 (Nước Ngọt):
   - Từ 135 → 220 thùng
   - Lý do: Dự báo tăng 28% do gần Tết
   - Tránh out-of-stock trong peak season

3. Điều chuyển kho:
   - Chuyển SKU-005 (Sữa) từ Kho Bình Dương (utilization 42%) 
     sang Kho Quận 7 (utilization 72%)
   - Giảm chi phí lưu kho: 1.2 triệu VNĐ/tháng
"
```

**Action:**
- Xem panel "AI Recommendations" (nếu có)
- Highlight các badge warning/critical

### 📈 Key Metrics To Highlight
- ✅ **Độ chính xác dự báo 94%+** (trước đây 68% bằng Excel thủ công)
- ✅ **Giảm 68% tồn kho dư thừa** (từ 2.8M → 0.9M VNĐ)
- ✅ **Giảm 85% out-of-stock** incidents
- ✅ **Tự động tính safety stock** theo biến động thực tế

---

## 4. Kịch Bản 3: Tối Ưu Tuyến Đường Với AI

### 📌 Use Case
**Bối cảnh:** Doanh nghiệp có 7 đơn hàng cần giao trong ngày tại các quận khác nhau (Q1, Q3, Q5, Q10, Thủ Đức). Cần tối ưu để:
1. Giảm quãng đường chạy (tiết kiệm nhiên liệu)
2. Đảm bảo đúng time window giao hàng
3. Tránh vi phạm giờ cấm tải (16:00-18:00)
4. Giảm phát thải CO2

### 🎬 Script Demo (5 phút)

#### **Bước 1: Xem Routes Đã Tối Ưu (1 phút)**
```
"Vào trang Routes, ta thấy 8 tuyến đường đã được AI tối ưu:

Route RT-2026-1102 (Highlight tuyến tốt nhất):
- Xe: 51C-12345 (Diesel 1.5T)
- Ngày: 2024-11-24
- Khoảng cách: 68.5 km
- Baseline (trước tối ưu): 93 km
- Tiết kiệm: 24.5 km (-26.3%) ⭐⭐
- CO2 phát thải: 42.3 kg
- CO2 tiết kiệm: 7.48 kg
- Chi phí: 420,000 VNĐ
- Tiết kiệm chi phí: 93,500 VNĐ
- Số điểm dừng: 5
- Status: Completed ✓
"
```

**Action:**
- Mở `/routes`
- Sort theo "Saved Distance" để thấy route tốt nhất
- Hover để xem popup metrics

#### **Bước 2: Xem Map Visualization (2 phút)**
```
"Click vào RT-2026-1102 để xem trên bản đồ:

Leaflet Map hiển thị:
- 🏭 Marker màu xanh lá: Kho Trung Tâm Thủ Đức (điểm xuất phát)
- 📍 Markers màu đỏ: 5 điểm giao hàng
  1. Siêu Thị CoopMart Q1 (10.7769, 106.6918)
  2. Điện Máy Xanh Q3 (10.7821, 106.6911)
  3. Lotte Mart Q7 (10.7310, 106.7196)
  4. Big C Thủ Đức (10.8475, 106.7845)
  5. Coop Food Bình Thạnh (10.8086, 106.7076)

- 🔵 Polyline màu xanh dương: Tuyến đường tối ưu (68.5km)
- 🔴 Polyline màu đỏ đứt nét: Tuyến baseline (93km)

So sánh:
- Tuyến AI: 68.5km, 4.2 giờ, 7.48 lít nhiên liệu
- Tuyến thủ công: 93km, 5.8 giờ, 10.2 lít nhiên liệu
- Tiết kiệm: 24.5km, 1.6 giờ, 2.72 lít (-26.6%)
"
```

**Action:**
- Click vào route RT-2026-1102
- Zoom map để thấy rõ polylines
- Click vào từng marker để xem thông tin điểm dừng

#### **Bước 3: So Sánh 3 Phương Án (1.5 phút)**
```
"Hệ thống đề xuất 3 phương án khác nhau:

Phương án 1 (Recommended): 
- Xe: 51C-12345 (Diesel 1.5T)
- Distance: 68.5km
- Time: 4.2h
- Cost: 420,000 VNĐ
- CO2: 42.3kg
- Score: 95/100 ⭐⭐⭐

Phương án 2 (Faster):
- Xe: 60B-341.12 (Diesel 2.5T)
- Distance: 71.2km (+2.7km)
- Time: 3.8h (-0.4h)
- Cost: 450,000 VNĐ (+30k)
- CO2: 48.5kg (+6.2kg)
- Score: 87/100

Phương án 3 (Greenest):
- Xe: 50E-128.90 (Electric 1.2T) ⚡
- Distance: 68.5km
- Time: 4.2h
- Cost: 280,000 VNĐ (-140k) 💰
- CO2: 13.7kg (-28.6kg) 🌱
- Score: 92/100
- Note: Cần sạc tại điểm 3

→ Chọn Phương án 1 vì cân bằng tốt giữa cost, time và carbon
"
```

**Action:**
- Xem bảng comparison 3 routes
- Highlight route với best score
- Show badge "Recommended"

#### **Bước 4: Thuật Toán & Constraints (30s)**
```
"Thuật toán sử dụng:
- CVRPTW: Capacitated Vehicle Routing with Time Windows
- Heuristic: Clarke-Wright Savings Algorithm
- Local Search: 2-opt improvement
- Constraints:
  ✓ Tải trọng xe: 1500kg (không vượt quá)
  ✓ Time windows: 8:00-18:00 (tránh giờ cấm tải 16:00-18:00)
  ✓ Driver shift: Tối đa 8 giờ/ngày
  ✓ Fuel tank: 60L (đủ cho 500km)

Runtime: 2.3 giây cho 7 orders, 5 vehicles
"
```

**Action:**
- Xem panel "Algorithm Details" (nếu có)
- Show execution time

### 📈 Key Metrics To Highlight
- ✅ **Tiết kiệm 15-28% quãng đường** so với lập kế hoạch thủ công
- ✅ **Giảm 20-32% CO2** emissions
- ✅ **Tăng 28% tỷ lệ sử dụng xe** (từ 68% → 87%)
- ✅ **Thời gian lập kế hoạch giảm 85%** (từ 4-6 giờ → 15-30 phút)

---

## 5. Kịch Bản 4: Phân Tích Carbon Footprint & ESG

### 📌 Use Case
**Bối cảnh:** Doanh nghiệp cần báo cáo ESG cho đối tác và nhà đầu tư, cần:
1. Tính toán carbon footprint theo chuẩn GHG Protocol
2. So sánh với mục tiêu Net-Zero 2050
3. Đề xuất giải pháp giảm phát thải

### 🎬 Script Demo (4 phút)

#### **Bước 1: Dashboard Carbon Overview (1 phút)**
```
"Vào trang ESG Dashboard:

Carbon Footprint Tháng Này:
- Total Emissions: 580 kg CO2
- Scope 1 (Direct): 480 kg (83%)
  → Từ đốt nhiên liệu xe diesel/gasoline
- Scope 2 (Electricity): 85 kg (15%)
  → Từ tiêu thụ điện kho, văn phòng
- Scope 3 (Indirect): 15 kg (2%)
  → Từ logistics đối tác

So với tháng trước:
- Tháng 10: 850 kg CO2
- Giảm: 270 kg (-32%) 🎉
- Tương đương: Trồng 12 cây xanh

Mục tiêu Net-Zero 2050:
- Hiện tại: 580 kg/tháng = 7 tấn/năm
- Mục tiêu: 0 kg/tháng (100% green vehicles)
- Progress: 32% đã giảm
- Còn lại: 68% cần giảm
"
```

**Action:**
- Mở `/esg-dashboard`
- Xem Doughnut Chart (Scope 1/2/3)
- Xem Line Chart (trend 6 tháng)

#### **Bước 2: So Sánh Diesel vs Electric (2 phút)**
```
"So sánh chi tiết 2 loại xe:

Xe Diesel (51C-12345):
- Fuel consumption: 11.5 L/100km
- CO2 emission factor: 2.68 kg/L
- CO2 for 100km: 30.8 kg
- Fuel cost: 23,500 VNĐ/L
- Cost for 100km: 270,000 VNĐ
- Maintenance: 3,800 VNĐ/km
- Total cost/100km: 650,000 VNĐ

Xe Electric (50E-128.90): ⚡
- Energy consumption: 28 kWh/100km
- CO2 emission factor: 0.5 kg/kWh (Vietnam grid)
- CO2 for 100km: 14 kg (-54%) 🌱
- Electricity cost: 3,000 VNĐ/kWh
- Cost for 100km: 84,000 VNĐ (-69%) 💰
- Maintenance: 1,500 VNĐ/km (-61%)
- Total cost/100km: 234,000 VNĐ (-64%)

ROI Analysis:
- Electric vehicle price: +250 triệu VNĐ
- Monthly savings: 10.3 triệu VNĐ
- Payback period: 24 tháng
- 5-year savings: 618 triệu VNĐ
"
```

**Action:**
- Xem bảng comparison Diesel vs EV
- Xem Bar Chart stacked (Cost breakdown)
- Xem ROI calculator

#### **Bước 3: Green Vehicle Recommendations (1 phút)**
```
"AI đề xuất chuyển đổi:

Priority 1: Xe 51C-12345 (Diesel 1.5T)
- Chạy: 2,800 km/tháng (nhiều nhất)
- CO2 hiện tại: 86 kg/tháng
- Thay bằng: Fuso eCanter (EV 1.5T)
- CO2 sau: 25 kg/tháng (-71%)
- Tiết kiệm: 2.8 triệu VNĐ/tháng
- Khấu hao: 24 tháng

Priority 2: Xe 60B-341.12 (Diesel 2.5T)
- Chạy: 2,100 km/tháng
- CO2 hiện tại: 72 kg/tháng
- Thay bằng: BYD T3 (EV 2.5T)
- CO2 sau: 21 kg/tháng (-71%)
- Tiết kiệm: 2.1 triệu VNĐ/tháng
- Khấu hao: 28 tháng

Nếu thay 2 xe này:
→ Giảm 158 kg CO2/tháng = 1.9 tấn/năm
→ Tiết kiệm 4.9 triệu VNĐ/tháng = 59 triệu/năm
→ Đạt 54% mục tiêu Net-Zero
"
```

**Action:**
- Xem panel "Green Recommendations"
- Xem ROI calculation per vehicle

### 📈 Key Metrics To Highlight
- ✅ **Giảm 32% CO2** trong tháng đầu sử dụng AI
- ✅ **EV tiết kiệm 64% chi phí** so với diesel
- ✅ **Payback 24 tháng** cho đầu tư xe điện
- ✅ **Báo cáo ESG** theo chuẩn GHG Protocol

---

## 6. Kịch Bản 5: Multi-Agent AI Chatbot

### 📌 Use Case
**Bối cảnh:** Giám đốc logistics cần thông tin nhanh để ra quyết định, hỏi chatbot AI thay vì phải vào từng trang riêng lẻ.

### 🎬 Script Demo (5 phút)

#### **Bước 1: Hỏi Về Dự Báo Nhu Cầu (1.5 phút)**
```
User: "Cho tôi dự báo nhu cầu SKU-001 trong 14 ngày tới"

AI Agent Processing (hiển thị trace log):
1. [Intent Parser] ✓ Phân tích ý định: FORECAST
   - Extracted: sku_code=SKU-001, horizon_days=14
   
2. [Demand Agent] ✓ Chạy model dự báo...
   - Model: LightGBM + Prophet
   - Training data: 90 ngày
   - Forecast output: 2,240 thùng (14 ngày)
   
3. [Inventory Agent] ✓ Kiểm tra tồn kho hiện tại
   - WH-TD-001: 450 thùng
   - WH-Q7-002: 180 thùng
   - Total: 630 thùng
   
4. [Proposal Generator] ✓ Tạo đề xuất...

AI Response:
"Dựa trên mô hình ML, dự báo nhu cầu SKU-001 (Nước Ngọt) trong 14 ngày tới:

📊 Dự báo:
- Trung bình: 160 thùng/ngày
- Tổng 14 ngày: 2,240 thùng
- Confidence interval 95%: 2,000 - 2,480 thùng
- Độ chính xác: 94.2%

📦 Tồn kho hiện tại:
- Kho Thủ Đức: 450 thùng
- Kho Quận 7: 180 thùng
- Tổng: 630 thùng
- Safety stock: 220 thùng

⚠️ Cảnh báo:
Tồn kho chỉ đủ cho 3.9 ngày (630 / 160)
Reorder point: 650 thùng

💡 Đề xuất:
Cần nhập ngay 1,900 thùng để:
1. Phục vụ nhu cầu 14 ngày: 2,240 thùng
2. Duy trì safety stock: 220 thùng
3. Trừ tồn kho hiện tại: 630 thùng
→ Nhập: 2,240 + 220 - 630 = 1,830 thùng (làm tròn 1,900)

Chi phí dự kiến: 28.5 triệu VNĐ"
```

**Action:**
- Mở `/ai-chat`
- Nhập câu hỏi vào textbox
- Xem trace log real-time (các agent chạy tuần tự)
- Xem response với formatting đẹp

#### **Bước 2: Stateful Conversation (1 phút)**
```
User: "Tăng lên 30 ngày"  // Không cần nhắc lại SKU-001

AI: "Đã cập nhật horizon lên 30 ngày cho SKU-001:

📊 Dự báo 30 ngày:
- Trung bình: 165 thùng/ngày (tăng 5 do gần Tết)
- Tổng 30 ngày: 4,950 thùng
- Confidence interval: 4,500 - 5,400 thùng

💡 Đề xuất nhập hàng:
Nhập 4,540 thùng (phân 2 đợt)
- Đợt 1: 2,500 thùng (ngay)
- Đợt 2: 2,040 thùng (sau 15 ngày)
"

User: "Chỉ cho khu vực Quận 7"  // Vẫn nhớ SKU-001 và 30 ngày

AI: "Dự báo SKU-001 cho Quận 7 trong 30 ngày:

Khu vực Quận 7 chiếm 23% tổng nhu cầu:
- Dự báo: 1,139 thùng (30 ngày)
- Trung bình: 38 thùng/ngày
- Tồn kho Kho Q7: 180 thùng (đủ 4.7 ngày)

💡 Đề xuất: Nhập 1,000 thùng vào Kho Q7
"
```

**Action:**
- Nhập 3 câu hỏi liên tục
- Xem AI nhớ context (confirmed_slots)
- Không cần repeat thông tin

#### **Bước 3: Hỏi Về Tối Ưu Tuyến Đường (1.5 phút)**
```
User: "Tìm tuyến đường tối ưu để giao 5 đơn hàng ở Q1, Q3, Q5, Q7, Q10"

AI Agent Processing:
1. [Intent Parser] ✓ Intent: ROUTE_OPTIMIZATION
   - Locations: ['Q1', 'Q3', 'Q5', 'Q7', 'Q10']
   - Orders: 5
   
2. [Route Agent] ✓ Chạy CVRPTW solver...
   - Algorithm: Clarke-Wright + 2-opt
   - Vehicles: 8 available
   - Runtime: 2.1s
   
3. [Finance Agent] ✓ Tính chi phí...
4. [ESG Agent] ✓ Tính carbon footprint...

AI Response:
"Đã tối ưu được 3 phương án:

🚛 Phương án 1 (Recommended):
- Xe: 51C-12345 (Diesel 1.5T)
- Tuyến: Kho TD → Q1 → Q3 → Q5 → Q7 → Q10
- Khoảng cách: 72.3km
- Thời gian: 4.5 giờ
- Chi phí: 445,000 VNĐ
- CO2: 44.6 kg
- Score: 93/100

⚡ Phương án 2 (Greenest):
- Xe: 50E-128.90 (EV 1.2T)
- Tuyến: Kho TD → Q3 → Q1 → Q7 → Q5 → Q10
- Khoảng cách: 73.8km (+1.5km)
- Thời gian: 4.7 giờ
- Chi phí: 295,000 VNĐ (-34%)
- CO2: 14.8 kg (-67%) 🌱
- Score: 91/100
- Note: Cần sạc tại Q7 (20 phút)

So với lập kế hoạch thủ công:
- Baseline: 95km, 6.2 giờ, 585,000 VNĐ, 58.6 kg CO2
- Tiết kiệm: 22.7km, 1.7 giờ, 140,000 VNĐ, 14 kg CO2
"
```

**Action:**
- Hỏi về route optimization
- Xem 3 phương án trong card/table
- Highlight best option

#### **Bước 4: Hỏi Phức Tạp (Multi-turn) (1 phút)**
```
User: "Nếu giá xăng tăng 15% thì chi phí tăng bao nhiêu?"

AI: "Scenario Analysis - Giá xăng tăng 15%:

Hiện tại:
- Giá xăng: 23,500 VNĐ/L
- Chi phí nhiên liệu tháng: 15.5M VNĐ

Sau tăng 15%:
- Giá xăng mới: 27,025 VNĐ/L (+3,525 VNĐ)
- Chi phí nhiên liệu tháng: 17.8M VNĐ (+2.3M)
- Tổng chi phí tăng: 2.3M VNĐ/tháng = 27.6M/năm

💡 Giải pháp giảm thiểu:
1. Chuyển sang xe điện (2 xe ưu tiên)
   → Tiết kiệm 10.3M VNĐ/tháng
   → Vẫn lãi 8M VNĐ/tháng dù xăng tăng
   
2. Tối ưu tuyến đường chặt chẽ hơn
   → Giảm thêm 15% quãng đường
   → Tiết kiệm 2.7M VNĐ/tháng
"

User: "Còn nếu giờ cấm tải mở rộng từ 15:00-19:00 thì sao?"

AI: "Scenario Analysis - Giờ cấm tải 15:00-19:00:

Impact:
- Hiện tại: 16:00-18:00 (2 giờ)
- Mới: 15:00-19:00 (4 giờ, tăng 2x)
- Số orders bị ảnh hưởng: 12/31 orders (39%)

Giải pháp:
1. Dời 8 orders sang sáng sớm (7:00-14:00)
2. Dời 4 orders sang tối (19:00-21:00, cần phụ cấp)
3. Chi phí phụ cấp ca tối: 1.8M VNĐ/tháng
4. Không cần tăng số xe

Tổng impact: +1.8M VNĐ/tháng (chi phí phụ cấp)
"
```

**Action:**
- Hỏi scenario what-if
- Xem AI phân tích impact
- Xem giải pháp đề xuất

### 📈 Key Metrics To Highlight
- ✅ **Multi-Agent orchestration:** 6 agents làm việc phối hợp
- ✅ **Stateful conversation:** Nhớ context qua nhiều lượt
- ✅ **Response time <3s** cho câu hỏi phức tạp
- ✅ **80% accuracy** trong trích xuất intent và entities

---

## 7. Kịch Bản 6: Live-Code 15 Phút (Vòng Chung Kết)

### 📌 Use Case
**Bối cảnh:** BGK đặt câu hỏi phụ: *"Nếu giá xăng tăng 15% hoặc giờ cấm tải mở rộng từ 15:00-19:00, hệ thống tính toán lại như thế nào?"*

### 🎬 Script Demo (15 phút)

#### **Phần 1: Giải Thích Cơ Chế (3 phút)**
```
"Hệ thống EcoLogix-AI được thiết kế để xử lý scenario analysis real-time.

Tất cả tham số kinh tế được lưu trong file `backend/config.py`:
- FUEL_PRICE_PER_LITER: 23,500 VNĐ
- CARBON_TAX_RATE: 500 VNĐ/kg
- MAX_VEHICLE_LOAD_KG: 1,500 kg
- RESTRICTED_TIME_WINDOW: ['16:00', '18:00']

Khi thay đổi giá trị này, toàn bộ hệ thống tự động tính lại:
- Chi phí vận hành mới
- Carbon tax mới
- Routing constraint mới
- Đề xuất phương án tối ưu mới
"
```

**Action:**
- Mở VSCode/IDE
- Show file `backend/config.py`
- Highlight các hằng số

#### **Phần 2: Thay Đổi Giá Xăng (5 phút)**
```
Step 1: Mở file config.py

Step 2: Thay đổi giá xăng
# TRƯỚC:
FUEL_PRICE_PER_LITER = 23500

# SAU (tăng 15%):
FUEL_PRICE_PER_LITER = 27025

Step 3: Save file (Ctrl+S)

Step 4: Hệ thống tự động reload (hot reload)
hoặc restart server:
```bash
# Nếu dùng hot reload (FastAPI --reload)
→ Server tự động restart trong 2 giây

# Nếu không có hot reload
python run.py
```

Step 5: Vào trang Settings để xem giá trị mới
(hoặc gọi API /api/settings/live-config)
```

**Action:**
- Edit file config.py trên screen
- Save file
- Restart server (hoặc hot reload)
- Mở trang Settings để verify

#### **Phần 3: Test Lại Tối Ưu Tuyến Đường (4 phút)**
```
Step 6: Vào trang Route Optimization

Step 7: Click "Tối Ưu Tuyến Đường Mới" hoặc "Re-calculate"

AI chạy lại với giá xăng mới:
- Loading... (2-3 giây)

Kết quả mới:
Phương án 1 (Diesel):
- Distance: 72.3km (không đổi)
- Fuel: 7.2L (không đổi)
- Fuel cost: 194,580 VNĐ (tăng từ 169,200 VNĐ, +15%)
- Maintenance: 274,740 VNĐ (không đổi)
- Total: 469,320 VNĐ (tăng từ 443,940 VNĐ, +5.7%)

Phương án 2 (EV):
- Electricity cost: 295,000 VNĐ (không đổi)
- Tiết kiệm: 174,320 VNĐ so với Diesel
  (tăng từ 148,940 VNĐ, do xăng tăng)

→ EV trở nên hấp dẫn hơn!

AI Recommendation Update:
"Do giá xăng tăng 15%, đề xuất ưu tiên xe điện cho các tuyến >60km.
ROI payback giảm từ 24 tháng xuống 18 tháng."
```

**Action:**
- Click button "Re-optimize"
- Xem spinner loading
- So sánh cost trước/sau
- Highlight recommendation change

#### **Phần 4: Thay Đổi Giờ Cấm Tải (3 phút)**
```
Step 8: Mở lại config.py

Step 9: Thay đổi giờ cấm tải
# TRƯỚC:
RESTRICTED_TIME_WINDOW = ["16:00", "18:00"]

# SAU:
RESTRICTED_TIME_WINDOW = ["15:00", "19:00"]

Step 10: Save và restart

Step 11: Test tối ưu tuyến đường lại

AI phát hiện constraint mới:
- 12/31 orders có time window 15:00-19:00
- Bị conflict với giờ cấm tải mới

AI tự động adjust:
- 8 orders → Dời sang 7:00-14:00
- 4 orders → Dời sang 19:00-21:00 (phụ cấp ca tối)

Chi phí mới:
- Phụ cấp ca tối: 1.8M VNĐ/tháng
- Warning: "12 orders affected by new restrictions"
```

**Action:**
- Edit RESTRICTED_TIME_WINDOW
- Save file, restart
- Run route optimization
- Xem warning badges cho affected orders
- Xem giải pháp AI đề xuất

### 📈 Key Metrics To Highlight
- ✅ **Config-driven system:** Thay đổi param dễ dàng
- ✅ **Real-time recalculation:** <3s để tính lại toàn bộ
- ✅ **What-if analysis:** Hỗ trợ scenario planning
- ✅ **Live demo:** Thể hiện tính thực tế của giải pháp

---

## 8. Kịch Bản 7: Scenario Analysis (What-If)

### 📌 Use Case
**Bối cảnh:** Doanh nghiệp đang cân nhắc các quyết định chiến lược, cần phân tích tác động:
1. Thuê thêm kho ở Long An (giảm 15% quãng đường tây Sài Gòn)
2. Mua thêm 2 xe điện (đầu tư 500M VNĐ)
3. Tăng mức lương tài xế 20% (tránh nghỉ việc)

### 🎬 Script Demo (4 phút)

#### **Scenario 1: Thuê Thêm Kho Long An (2 phút)**
```
Input params:
- Vị trí: Long An (10.5423, 106.4057)
- Capacity: 2000 m³
- Chi phí thuê: 15M VNĐ/tháng
- Dự kiến phục vụ: 15 orders/tháng (khu vực tây)

AI Analysis:
"Phân tích tác động thuê kho Long An:

📊 Logistics Impact:
- 15 orders chuyển từ Kho Thủ Đức → Kho Long An
- Giảm quãng đường trung bình: 28km/order
- Tổng giảm: 420km/tháng

💰 Financial Impact:
- Chi phí thuê kho: +15M VNĐ/tháng
- Tiết kiệm nhiên liệu: -6.2M VNĐ/tháng (420km × 1.5 VNĐ/km)
- Tiết kiệm maintenance: -1.6M VNĐ/tháng
- Net cost: +7.2M VNĐ/tháng

🌱 ESG Impact:
- Giảm CO2: 48 kg/tháng = 576 kg/năm

📈 Recommendation:
Chưa nên thuê kho mới vì:
- Net cost tăng 7.2M VNĐ/tháng
- Break-even cần 25 orders/tháng (hiện chỉ có 15)
- Đề xuất: Chờ đến khi orders tây Sài Gòn tăng lên >25/tháng
"
```

**Action:**
- Mở trang "Scenario Analysis" (nếu có)
- Input new warehouse params
- Click "Analyze Impact"
- Xem 3 sections: Logistics, Financial, ESG
- Xem recommendation

#### **Scenario 2: Mua 2 Xe Điện (2 phút)**
```
Input params:
- Xe 1: BYD T3 (2.5T) - 250M VNĐ
- Xe 2: Fuso eCanter (1.5T) - 220M VNĐ
- Tổng đầu tư: 470M VNĐ
- Thay thế: 51C-12345 và 60B-341.12 (2 xe diesel)

AI Analysis:
"Phân tích đầu tư 2 xe điện:

💰 Financial Impact:
Upfront cost:
- Mua 2 xe EV: 470M VNĐ
- Bán 2 xe diesel cũ: 80M VNĐ (giá thanh lý)
- Net investment: 390M VNĐ

Monthly savings:
- Diesel cost saved: 15.5M VNĐ
- Electricity cost: 5.2M VNĐ
- Fuel savings: 10.3M VNĐ/tháng
- Maintenance savings: 2.8M VNĐ/tháng
- Total savings: 13.1M VNĐ/tháng

Payback:
- Payback period: 390M / 13.1M = 30 tháng (2.5 năm)
- 5-year total savings: 786M VNĐ
- NPV (discount 8%): 522M VNĐ
- IRR: 42%

🌱 ESG Impact:
- Giảm CO2: 158 kg/tháng = 1.9 tấn/năm
- Progress Net-Zero: 54%

📈 Recommendation:
✓ NÊN ĐẦU TƯ vì:
- ROI rất cao (42% IRR)
- Payback chấp nhận được (2.5 năm)
- Hỗ trợ mục tiêu ESG
- Giá xăng có xu hướng tăng → savings sẽ cao hơn
"
```

**Action:**
- Input 2 EV params
- Xem detailed financial breakdown
- Xem NPV, IRR calculations
- Xem sensitivity analysis (giá xăng tăng thêm → payback giảm)

### 📈 Key Metrics To Highlight
- ✅ **What-if analysis:** Hỗ trợ ra quyết định chiến lược
- ✅ **Financial modeling:** NPV, IRR, Payback period
- ✅ **Multi-dimension:** Logistics, Finance, ESG
- ✅ **Data-driven decisions:** Thay vì cảm tính

---

## 9. Checklist Demo Trước BGK

### ✅ Chuẩn Bị Trước Demo (1 ngày trước)

#### **1. Kiểm Tra Data**
- [ ] Database có đủ 31 orders
- [ ] 8 routes đã optimize với savings >15%
- [ ] 42 forecasts với accuracy >90%
- [ ] 6 AI agents status = "Active"
- [ ] Charts có dữ liệu đầy đủ (không rỗng)

#### **2. Kiểm Tra Tính Năng**
- [ ] Login thành công với admin@ecologix.com
- [ ] Dashboard load <2s, charts render OK
- [ ] AI Chat response <3s
- [ ] Route optimization chạy được (<5s)
- [ ] Forecast chart hiển thị đẹp
- [ ] Map hiển thị markers và polylines
- [ ] Export PDF/Excel working

#### **3. Chuẩn Bị Môi Trường**
- [ ] Laptop/PC: RAM ≥8GB, CPU i5+, SSD
- [ ] Internet: Tốc độ ≥10Mbps (test trước)
- [ ] Browser: Chrome/Edge mới nhất, zoom 100%
- [ ] Projector/màn hình: Test kết nối HDMI
- [ ] Backup: USB có source code + video demo
- [ ] Power: Đảm bảo laptop đầy pin hoặc có sạc

#### **4. Chuẩn Bị Slides**
- [ ] Slide 1: Giới thiệu team + bài toán
- [ ] Slide 2: Solution architecture
- [ ] Slide 3: Tech stack
- [ ] Slide 4: Key metrics (3 slides trước demo live)
- [ ] Slide 5-10: Screenshots backup (phòng demo fail)
- [ ] Slide 11: Roadmap & business model

#### **5. Rehearsal (Tổng Duyệt)**
- [ ] Chạy thử 2-3 lần demo flow hoàn chỉnh
- [ ] Đo thời gian từng phần (aim 15 phút total)
- [ ] Practice câu chuyện kết nối giữa các phần
- [ ] Chuẩn bị câu trả lời cho 5-10 Q&A phổ biến

---

### ✅ Checklist Trong Lúc Demo (Real-time)

#### **5 Phút Đầu: Giới Thiệu + Dashboard**
- [ ] Giới thiệu bài toán SMEs logistics (1 phút)
- [ ] Show Dashboard với KPIs (1 phút)
- [ ] Highlight metrics: 31 orders, 209M revenue, 87% vehicle utilization (1 phút)
- [ ] Transition: "Bây giờ tôi sẽ demo 5 tính năng cốt lõi" (30s)

#### **5 Phút Giữa: Core Features**
- [ ] Feature 1: Demand Forecasting (SKU-001, 14 ngày, accuracy 94%) (1.5 phút)
- [ ] Feature 2: Route Optimization (RT-2026-1102, tiết kiệm 24.5km, -26%) (2 phút)
- [ ] Feature 3: ESG Dashboard (580kg CO2, giảm 32%, EV recommendation) (1.5 phút)

#### **5 Phút Cuối: AI Chat + Live-Code**
- [ ] Feature 4: Multi-Agent AI Chat (hỏi dự báo + route) (2 phút)
- [ ] Feature 5: Live-Code Scenario Analysis (tăng giá xăng 15%, test real-time) (3 phút)

---

### ✅ Q&A Dự Kiến Từ BGK

#### **Câu Hỏi Kỹ Thuật**

**Q1: "Thuật toán tối ưu tuyến đường của bạn là gì? Độ phức tạp?"**
```
A: "Chúng em sử dụng CVRPTW (Capacitated Vehicle Routing with Time Windows):
- Heuristic: Clarke-Wright Savings Algorithm (complexity O(n²))
- Local Search: 2-opt improvement (complexity O(n²))
- Constraints: Capacity, time windows, driver shifts
- Runtime: 2-3 giây cho 7-10 orders, 5-8 vehicles
- Accuracy: 85-92% optimal (so với brute-force)

Với dataset lớn (>50 orders), em dùng Genetic Algorithm hoặc gọi OR-Tools."
```

**Q2: "Mô hình dự báo nhu cầu dùng features gì?"**
```
A: "LightGBM model với 15+ features:
1. Time features: Day of week, month, year, is_holiday
2. Lag features: Demand 7 ngày trước, 14 ngày trước, 30 ngày trước
3. Rolling features: Mean/std 7 ngày, 14 ngày
4. External features: Weather (temp, rain), fuel price, events
5. Product features: Category, price, seasonality index

Training data: 90 ngày
Validation: Time-series split
MAPE: 11.2% (accuracy 88.8%)"
```

**Q3: "Làm sao đảm bảo AI không hallucinate?"**
```
A: "Chúng em áp dụng 3 lớp kiểm soát:
1. Intent Parsing: Regex + pattern matching chặt chẽ
2. Tool Validation: Mỗi agent có schema validation (Pydantic)
3. Human-in-the-loop: Các quyết định quan trọng (đặt hàng >10M, thay xe) cần confirm

Output của agent được format structured JSON, không phải free text.
Nếu không chắc chắn, agent trả về confidence score <0.7 và hỏi user làm rõ."
```

#### **Câu Hỏi Kinh Doanh**

**Q4: "SMEs có đủ tiền đầu tư hệ thống này không?"**
```
A: "Business model của em:
- SaaS subscription: 5-15 triệu VNĐ/tháng (tùy số xe)
- Free trial: 30 ngày
- ROI: Tiết kiệm 15-25% chi phí → payback 6-12 tháng

Target: Doanh nghiệp 10-50 xe, doanh thu >5 tỷ/năm.
Pilot với 3 SMEs cho thấy họ sẵn sàng trả vì tiết kiệm thực tế."
```

**Q5: "Đối thủ cạnh tranh?"**
```
A: "Đối thủ chính:
- TMS truyền thống: SAP TM, Oracle Transportation (đắt, phức tạp, không AI)
- Startup: Ahamove, Giaohangtietkiem (chỉ last-mile, không có forecasting/ESG)

Competitive advantage của EcoLogix-AI:
✓ Multi-Agent AI (độc quyền)
✓ ESG focus (chưa ai làm ở VN)
✓ Price: 1/5 SAP, 1/3 Oracle
✓ Localization: Tiếng Việt, giờ cấm tải VN, TiDB Cloud"
```

**Q6: "Scale ra sao khi có 1000 customers?"**
```
A: "Kiến trúc được thiết kế scalable:
- Backend: FastAPI async (10,000 req/s trên 4 core)
- Database: TiDB Cloud (MySQL-compatible, auto-scale)
- AI: Model serving riêng (Triton Inference Server)
- Infra: Kubernetes + auto-scaling (AWS/Azure)

Hiện tại 1 instance xử lý được 50 customers.
Plan: Microservices + message queue (Kafka) khi >500 customers."
```

---

### ✅ Backup Plan (Nếu Demo Fail)

#### **Scenario 1: Internet bị đứt**
```
→ Dùng localhost (đã chuẩn bị sẵn):
  - Backend chạy local: http://localhost:3000
  - Frontend chạy local: http://localhost:5173
  - Database: SQLite embedded (không cần internet)
```

#### **Scenario 2: Laptop bị treo**
```
→ Dùng USB backup:
  1. Video demo 5 phút (MP4)
  2. Screenshots đầy đủ trong slides (10-15 ảnh)
  3. Source code zip để show BGK
```

#### **Scenario 3: AI Chat không response**
```
→ Dùng screenshots prepared:
  - Chat conversation đã chạy trước
  - Trace log đã save
  - Proposal output đã capture
→ Nói: "Đây là kết quả em chạy trước, nếu BGK muốn test live em sẽ demo sau."
```

#### **Scenario 4: BGK hỏi feature chưa làm**
```
→ Thành thật: "Feature này em đang develop, dự kiến hoàn thành sau 2 tuần.
   Hiện tại em prioritize 6 tính năng cốt lõi đã demo."
→ Show roadmap slide với timeline rõ ràng
```

---

### ✅ Tips Tạo Ấn Tượng Tốt

#### **1. Storytelling**
```
Thay vì: "Đây là dashboard"
Nói: "Hãy tưởng tượng bạn là giám đốc logistics công ty ABC. Mỗi sáng bạn mở EcoLogix-AI 
      và thấy dashboard này. 31 đơn hàng đang chạy, doanh thu 209 triệu, xe đang chạy 87%.
      Chỉ 1 screen bạn đã nắm hết tình hình."
```

#### **2. Nhấn Mạnh Impact**
```
Luôn kết nối tính năng → impact thực tế:
- "Tính năng dự báo này giúp giảm 68% tồn kho dư thừa, tiết kiệm 1.9 triệu/tháng"
- "Route optimization giảm 24.5km, tương đương 2.72 lít xăng, tiết kiệm 64,000 VNĐ/chuyến"
- "AI chat giúp giám đốc ra quyết định trong 2 phút thay vì 2 giờ họp"
```

#### **3. So Sánh Trước/Sau**
```
Luôn show baseline:
- "Trước dùng AI: 93km, 10.2 lít, 240,000 VNĐ"
- "Sau dùng AI: 68.5km, 7.48 lít, 176,000 VNĐ"
- "Tiết kiệm: 26%, giảm 64,000 VNĐ"
```

#### **4. Demo Flow Mượt**
```
- Mở sẵn tất cả tabs trước demo (không phải type URL)
- Bookmark URLs: /dashboard, /orders, /routes, /ai-chat
- Zoom 100% (hoặc 110% nếu projector xa)
- Close các tab không liên quan (email, Facebook)
- Disable notifications (Windows Focus Assist)
```

#### **5. Confident Body Language**
```
- Đứng thẳng, mỉm cười tự nhiên
- Nói rõ ràng, không quá nhanh
- Eye contact với BGK (không chỉ nhìn screen)
- Dùng tay chỉ vào screen khi highlight metrics
- Nếu nervous, breath in 4s, hold 4s, breath out 4s before demo
```

---

## 🎉 Kết Luận

### 🎯 Tổng Kết Kịch Bản
EcoLogix-AI demo đầy đủ **7 kịch bản business** covering:
1. ✅ Quản lý đơn hàng end-to-end
2. ✅ Dự báo nhu cầu và tối ưu tồn kho
3. ✅ Tối ưu tuyến đường với CVRPTW
4. ✅ Phân tích carbon footprint & ESG
5. ✅ Multi-Agent AI chatbot
6. ✅ Live-code 15 phút scenario analysis
7. ✅ What-if analysis cho quyết định chiến lược

### 📊 Metrics Nổi Bật
- 💰 **Tiết kiệm 15-25% chi phí** vận hành
- 🌱 **Giảm 20-35% CO2** emissions
- 📈 **Độ chính xác dự báo 85-92%** (MAPE 8-15%)
- ⚡ **Tăng 28% tỷ lệ sử dụng xe** (68% → 87%)
- ⏱️ **Giảm 85% thời gian lập kế hoạch** (4-6h → 15-30 phút)

### 🏆 Winning Points
1. **Multi-Agent AI:** Độc nhất, không đối thủ nào có
2. **ESG Focus:** Trend toàn cầu, VN chưa ai làm tốt
3. **Live-code 15 phút:** Thể hiện tính thực tế
4. **Data-driven:** Mọi decision có số liệu support
5. **ROI rõ ràng:** Payback 6-12 tháng

---

**🎬 Chúc team demo thành công tại AI in Economics 2026! 🏆**

**📧 Contact:** support@ecologix-ai.com  
**🔗 GitHub:** https://github.com/Yhucyor/EcoLogix-AI  
**🌐 Live Demo:** https://ecologix-ai-webapp.vercel.app

---

*Last Updated: 2024-11-28*  
*Version: 1.0*  
*Status: ✅ Ready for Finals*
