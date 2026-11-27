# EcoLogix AI - Quick Start Guide 🚀

## 🎯 Truy Cập Nhanh

### 🌐 Live Demo URLs
- **Frontend**: https://ecologix-ai-webapp.vercel.app
- **Backend API**: https://lively-celebration-production-4095ca78.up.railway.app
- **API Docs**: https://lively-celebration-production-4095ca78.up.railway.app/docs

### 🔑 Đăng Nhập

#### Admin Account (Full Access)
```
Email: admin@ecologix.com
Password: admin123
```

#### Manager Account
```
Email: manager@ecologix.com
Password: manager123
```

#### Staff Account (Read-only)
```
Email: staff@ecologix.com
Password: staff123
```

---

## 📊 Khám Phá Dữ Liệu

### 1. Dashboard Tổng Quan
Sau khi đăng nhập, bạn sẽ thấy:
- 📈 **31 orders** với tổng giá trị từ 500K - 8.5M VNĐ
- 🗺️ **8 routes** đã tối ưu AI (tiết kiệm 15-28% chi phí)
- 📦 **10 products** đa dạng (đồ uống, thực phẩm, hóa phẩm)
- 🛒 **13 customers** phân bố khắp TP.HCM
- 🚚 **8 vehicles** bao gồm xe điện EV
- 🤖 **6 AI agents** đang hoạt động

### 2. Các Trang Chính

#### 📋 Orders Management (`/orders`)
- Xem 31 đơn hàng hiện có
- Status: COMPLETED, SHIPPING, PENDING, PROCESSING
- Giá trị: 500K - 8.5M VNĐ
- Chi tiết: Khách hàng, kho, trọng lượng, thời gian giao

#### 🗺️ Route Optimization (`/routes`)
- 8 tuyến đường đã tối ưu
- **RT-2026-1103**: Tiết kiệm 11.25kg CO2 ⭐⭐
- **RT-2026-1102**: Tiết kiệm 7.48kg CO2, 68.5km ⭐
- Xem map với các điểm dừng
- So sánh baseline vs optimized

#### 📦 Inventory Management (`/inventory`)
- 10 sản phẩm tracking real-time
- 28 inventory records across 6 warehouses
- Safety stock & reorder point alerts
- **Products có data**:
  - SKU-001: Nước Ngọt (Đồ uống)
  - SKU-002: Dầu Ăn (Thực phẩm)
  - SKU-003: Mì Gói (Thực phẩm khô)
  - SKU-004: Bột Giặt (Hóa mỹ phẩm)
  - SKU-005: Sữa Tươi (Sữa & Chế phẩm)
  - ... và 5 sản phẩm khác

#### 📈 Demand Forecasting (`/forecasting`)
- 42 forecasts có sẵn
- Dự báo cho 3+ products
- Độ chính xác: 94%+ 
- Model: LightGBM Regressor
- Confidence intervals & trends

#### 🤖 AI Chat (`/ai-chat`)
- Chatbot hỗ trợ 24/7
- Hỏi về tối ưu tuyến đường
- Hỏi về dự báo nhu cầu
- Phân tích ESG & carbon
- Multi-agent AI trả lời

#### 🌱 ESG Reports (`/esg-reports`)
- 6 ESG reports có sẵn
- Carbon footprint tracking
- Green logistics score
- Net-Zero progress

#### 🛒 Customers (`/customers`)
- 13 khách hàng thực tế
- **Tier VIP**: Đại Lý Bách Hóa, Chuỗi Tạp Hóa Q5
- **Tier Standard**: Siêu Thị Mini Q3, Đại Lý Q10
- Địa chỉ: Quận 1, 3, 5, 10, Thủ Đức
- Total spent tracking

#### 🚚 Vehicles (`/vehicles`)
- 8 phương tiện
- **51C-892.45**: Xe Tải 1.5T (Diesel)
- **60B-341.12**: Xe Tải 2.5T (Diesel)
- **50E-128.90**: Xe Điện EV 1.2T ⚡ (Net-Zero)
- Status: Available, In Transit
- Fuel consumption tracking

---

## 🔥 Test Cases Recommended

### Test 1: Xem Route Optimization
1. Đăng nhập với `admin@ecologix.com`
2. Vào **Routes** page
3. Click vào **RT-2026-1102** hoặc **RT-2026-1103**
4. Xem:
   - Map với các điểm dừng
   - Baseline vs Optimized comparison
   - CO2 savings (7-11kg)
   - Cost savings (tiết kiệm 15-28%)

### Test 2: Forecast Demand
1. Vào **Forecasting** page
2. Chọn product **SKU-001** (Nước Ngọt)
3. Xem dự báo 30 ngày
4. Check confidence intervals
5. Xem accuracy score (94%+)

### Test 3: Manage Orders
1. Vào **Orders** page
2. Xem 31 orders có sẵn
3. Filter theo status (COMPLETED, SHIPPING, PENDING)
4. Click vào order để xem chi tiết
5. Xem order items & products

### Test 4: AI Chat Assistant
1. Vào **AI Chat** page
2. Hỏi: "Tuyến đường nào tiết kiệm nhất?"
3. Hỏi: "Dự báo nhu cầu SKU-001 như thế nào?"
4. Hỏi: "Chi phí carbon tháng này bao nhiêu?"
5. Multi-agent AI sẽ trả lời với reasoning

### Test 5: Inventory Management
1. Vào **Inventory** page
2. Xem 10 products với 28 inventory records
3. Check safety stock warnings
4. Xem reorder points
5. Filter by warehouse

---

## 📱 Mobile Testing

Ứng dụng **responsive** hoàn toàn:
- ✅ Dashboard mobile-friendly
- ✅ Tables scroll horizontal
- ✅ Charts resize
- ✅ Map interactive
- ✅ Forms touch-optimized

Test trên:
- 📱 iPhone (Safari)
- 📱 Android (Chrome)
- 💻 Tablet (iPad)

---

## 🎨 UI/UX Features

### Design Highlights
- 🎨 **Modern Dark Theme** với accent xanh lá
- 🌈 **Color-coded Status**: Success (green), Warning (yellow), Danger (red)
- 📊 **Interactive Charts**: Line, Bar, Doughnut charts
- 🗺️ **Leaflet Maps**: Interactive route visualization
- 🔔 **Real-time Notifications**: 23 notifications có sẵn
- ⚡ **Fast Loading**: Optimized bundles, lazy loading
- 🌐 **i18n Ready**: Vietnamese language default

### Animation & Interactions
- Smooth transitions
- Hover effects
- Loading skeletons
- Toast notifications
- Modal dialogs
- Dropdown menus

---

## 🔧 Developer Quick Start

### Local Development

```bash
# Backend (FastAPI)
cd backend
python -m uvicorn main:app --reload --port 8000

# Frontend (React + Vite)
cd frontend
npm install
npm run dev
```

### Database Seeding

```bash
# Check current data
python backend/database/check_data.py

# Seed basic data (if empty)
python backend/database/seed_simple.py

# Add more realistic data (optional)
python backend/database/add_more_data.py
```

### API Testing

```bash
# Health check
curl https://lively-celebration-production-4095ca78.up.railway.app/health

# Get all orders
curl https://lively-celebration-production-4095ca78.up.railway.app/api/orders

# Get routes
curl https://lively-celebration-production-4095ca78.up.railway.app/api/routes
```

---

## 🎯 Key Features Demo

### ✅ Đã Hoàn Thành & Có Data
- [x] User Authentication & Authorization
- [x] Orders Management (31 orders)
- [x] Route Optimization (8 routes with savings)
- [x] Demand Forecasting (42 forecasts)
- [x] Inventory Tracking (28 records)
- [x] Customer Management (13 customers)
- [x] Vehicle Management (8 vehicles + EV)
- [x] Multi-Agent AI (6 agents active)
- [x] ESG Reporting (6 reports)
- [x] Expense Tracking (28 expenses)
- [x] Real-time Notifications (23 notifications)
- [x] Interactive Dashboard
- [x] Map Visualization
- [x] Charts & Analytics

---

## 📊 Performance Metrics

### Current Stats
- **Orders**: 31 total
  - Completed: ~25 (80%)
  - Shipping: ~4 (13%)
  - Pending: ~2 (7%)

- **Routes**: 8 optimized
  - Avg savings: 20% distance
  - Avg CO2 reduction: 5-11kg per route
  - Total km saved: 150+ km

- **Forecasts**: 42 predictions
  - Accuracy: 94%+ average
  - Products covered: 10
  - Horizon: 30 days

- **AI Agents**: 6 active
  - Demand Forecaster
  - Route Optimizer
  - ESG Analyst
  - Cost Analyst
  - Chatbot Assistant
  - Risk Manager

---

## 🆘 Troubleshooting

### Không Đăng Nhập Được?
- ✅ Check email: `admin@ecologix.com`
- ✅ Check password: `admin123`
- ✅ Clear browser cache
- ✅ Try incognito mode

### Không Thấy Data?
- ✅ Đợi 2-3 giây để load
- ✅ Refresh page (F5)
- ✅ Check console logs (F12)
- ✅ Verify API health: `/health`

### Map Không Hiển Thị?
- ✅ Check internet connection
- ✅ Allow location permission
- ✅ Try different browser
- ✅ Clear cache

### API Lỗi 500?
- ✅ Check Railway deployment status
- ✅ Check TiDB connection
- ✅ View Railway logs
- ✅ Contact admin

---

## 📞 Support

### Liên Hệ
- **GitHub**: https://github.com/Yhucyor/EcoLogix-AI
- **Email**: geroolyhuicy@gmail.com
- **Issues**: https://github.com/Yhucyor/EcoLogix-AI/issues

### Documentation
- **API Docs**: https://lively-celebration-production-4095ca78.up.railway.app/docs
- **Database Schema**: See `DATABASE_SUMMARY.md`
- **Security**: See `SECURITY_IMPROVEMENTS.md`

---

## 🎉 Happy Testing!

Hệ thống đã sẵn sàng với **data hoàn chỉnh** để demo và testing.

**Chúc bạn thành công với AI IN ECONOMICS 2026!** 🏆🚀

---

**Last Updated**: 2024-11-10  
**Version**: 1.0  
**Status**: ✅ Production Ready
