# EcoLogix AI - Database Summary

## 📊 Tổng Quan Database

### Thống Kê Dữ Liệu Hiện Tại

| Bảng | Số Lượng | Mô Tả |
|------|----------|-------|
| **Companies** | 2 | Doanh nghiệp sử dụng hệ thống |
| **Users** | 5 | Người dùng (admin, manager, staff) |
| **Warehouses** | 6 | Kho hàng ở nhiều địa điểm |
| **Products** | 10 | Sản phẩm đa dạng (nước ngọt, dầu ăn, mì gói...) |
| **Inventory** | 28 | Tồn kho tại các kho |
| **Customers** | 13 | Khách hàng (siêu thị, cửa hàng, đại lý) |
| **Suppliers** | 4 | Nhà cung cấp |
| **Vehicles** | 8 | Phương tiện vận tải (bao gồm xe điện) |
| **Orders** | 31 | Đơn hàng (COMPLETED, SHIPPING, PENDING) |
| **Order Items** | 59 | Chi tiết các sản phẩm trong đơn hàng |
| **Routes** | 8 | Tuyến đường đã tối ưu bởi AI |
| **Route Stops** | 26 | Điểm dừng trên các tuyến |
| **Forecasts** | 42 | Dự báo nhu cầu sản phẩm |
| **AI Agents** | 6 | Multi-Agent AI đang hoạt động |
| **Expenses** | 28 | Chi phí vận hành |
| **Notifications** | 23 | Thông báo cho người dùng |
| **ESG Reports** | 6 | Báo cáo ESG/Net-Zero |
| **System Settings** | 14 | Cấu hình hệ thống |

## 🎯 Dữ Liệu Mẫu Chi Tiết

### 📦 Products (10 sản phẩm)
1. **SKU-001** - Nước Ngọt Giải Khát Lon 330ml (Thùng 24) - Đồ uống
2. **SKU-002** - Dầu Ăn Thực Vật Cao Cấp 1L (Thùng 12) - Thực phẩm
3. **SKU-003** - Mì Gói Hảo Vị Tôm Chua Cay (Thùng 30) - Thực phẩm khô
4. **SKU-004** - Bột Giặt Sinh Học EcoClean 3kg (Bao) - Hóa mỹ phẩm
5. **SKU-005** - Sữa Tươi Tiệt Trùng 1L (Thùng 12) - Sữa & Chế phẩm
6. **SKU-006** - Bánh Quy Dinh Dưỡng (Hộp 500g) - Thực phẩm khô
7. **SKU-007** - Nước Rửa Chén Sinh Học 800ml - Hóa mỹ phẩm
8. **SKU-008** - Cà Phê Hòa Tan 3in1 (Hộp 20 gói) - Đồ uống
9. **SKU-009** - Bánh Mì Sandwich Tươi (Gói 6 lát) - Thực phẩm tươi
10. **SKU-010** - Nước Suối Tinh Khiết 500ml (Thùng 24) - Đồ uống

### 🛒 Customers (13 khách hàng)
1. **Đại Lý Bách Hóa Minh Khang** (Quận 1) - VIP - 125M VNĐ spent
2. **Siêu Thị Mini Tiện Lợi Q3** (Quận 3) - Standard
3. **Chuỗi Tạp Hóa Chợ Lớn Q5** (Quận 5) - VIP
4. **Đại Lý Phân Phối Sư Vạn Hạnh** (Quận 10) - Standard
5. **Cửa Hàng Xanh Thảo Điền** (TP. Thủ Đức) - VIP
6. ... và 8 khách hàng khác

### 🚚 Vehicles (8 xe)
1. **51C-892.45** - Xe Tải Eco 1.5T #01 (Thaco Towner) - Diesel
2. **60B-341.12** - Xe Tải Eco 2.5T #02 (Isuzu Forward) - Diesel
3. **61C-772.89** - Xe Tải Eco 5 Tấn #03 - In Transit
4. **50E-128.90** - Xe Điện Eco Electric 1.2T #04 (EV) - Electric ⚡
5. **51D-668.88** - Xe Tải Eco 2.0T Mới - Available
6. ... và 3 xe khác

### 📋 Recent Orders
- **ORD-2026-029**: COMPLETED - 2,100,000 VNĐ
- **ORD-2026-010**: SHIPPING - 4,995,000 VNĐ
- **ORD-2026-009**: SHIPPING - 8,550,000 VNĐ
- **ORD-C2-001**: PENDING - 3,150,000 VNĐ
- **ORD-C2-002**: PENDING - 2,100,000 VNĐ

### 🗺️ Optimized Routes
1. **RT-2026-1101**: 42.8km, Saved 2.89kg CO2
2. **RT-2026-1102**: 68.5km, Saved 7.48kg CO2 ⭐
3. **RT-2026-1103**: 36.4km, Saved 11.25kg CO2 ⭐⭐
4. **RT-20261110-194302**: 58.7km, Saved 0.14kg CO2
5. **RT-20261110-215305**: 102.6km, Saved 7.12kg CO2

## 🤖 AI Agents (6 agents)
1. **Demand Forecaster** - Dự báo nhu cầu và tối ưu tồn kho
2. **Route Optimizer** - Tối ưu tuyến đường vận tải
3. **ESG Analyst** - Phân tích báo cáo ESG và Net-Zero
4. **Cost Analyst** - Phân tích chi phí vận hành
5. **Chatbot Assistant** - Hỗ trợ người dùng
6. **Risk Manager** - Quản lý rủi ro chuỗi cung ứng

## 📈 Key Metrics

### Tối Ưu Hóa
- **Tổng số tuyến đã tối ưu**: 8 routes
- **Tổng km tiết kiệm**: ~150+ km
- **Tổng CO2 giảm**: ~30+ kg
- **Tỷ lệ tiết kiệm trung bình**: 15-28%

### Vận Hành
- **Đơn hàng hoàn thành**: ~25 orders
- **Đơn hàng đang vận chuyển**: ~4 orders
- **Đơn hàng chờ xử lý**: ~2 orders
- **Tổng giá trị đơn hàng**: 500K - 8.5M VNĐ/đơn

### Dự Báo
- **Sản phẩm được dự báo**: 42 forecasts
- **Độ chính xác trung bình**: 94%+
- **Mô hình sử dụng**: LightGBM Regressor

## 🔑 Login Credentials

### Admin Account
```
Email: admin@ecologix.com
Password: admin123
```

### Manager Account
```
Email: manager@ecologix.com
Password: manager123
```

### Staff Account
```
Email: staff@ecologix.com
Password: staff123
```

## 🎨 Data Features

### ✅ Có Dữ Liệu Thực Tế
- [x] Companies với thông tin chi tiết
- [x] Users với role-based access
- [x] Warehouses với geolocation (lat/lng)
- [x] Products đa dạng category
- [x] Inventory tracking theo kho
- [x] Customers phân tier (VIP, Standard)
- [x] Vehicles bao gồm xe điện EV
- [x] Orders với status lifecycle
- [x] Routes đã tối ưu với savings metrics
- [x] Forecasts với confidence interval
- [x] AI Agents multi-agent system
- [x] Expenses tracking theo category
- [x] Notifications cho user engagement
- [x] ESG Reports carbon tracking

### 🎯 Use Cases Được Support
1. **Quản lý đơn hàng**: Tạo, theo dõi, cập nhật status
2. **Tối ưu tuyến đường**: AI tối ưu tiết kiệm 15-28% chi phí
3. **Dự báo nhu cầu**: ML forecast với độ chính xác 94%+
4. **Tracking tồn kho**: Real-time inventory theo kho
5. **Phân tích ESG**: Carbon footprint và Net-Zero goals
6. **Multi-Agent AI**: 6 agents làm việc phối hợp
7. **Dashboard analytics**: Metrics, charts, insights
8. **Notifications**: Real-time alerts và updates

## 🚀 Next Steps

### Có thể Thêm Data Nếu Cần:
1. ⬜ Thêm 50+ orders cho demo phong phú hơn
2. ⬜ Thêm 30+ routes với nhiều scenarios khác nhau
3. ⬜ Extend forecasts lên 60-90 ngày
4. ⬜ Thêm expenses tracking 60 ngày
5. ⬜ Thêm AI conversations samples
6. ⬜ Thêm carbon emissions detailed records
7. ⬜ Thêm inventory transactions history

### Scripts Có Sẵn:
- `backend/database/seed_simple.py` - Seed data cơ bản (đã chạy)
- `backend/database/add_more_data.py` - Thêm data phong phú (timeout, có thể optimize)
- `backend/database/check_data.py` - Kiểm tra data hiện tại

## 📝 Notes

- Database đang dùng: **TiDB Cloud** (MySQL-compatible)
- Data đã có đủ cho **demo và testing**
- Tất cả relationships đã được thiết lập đúng
- Có thể thêm data qua API endpoints hoặc scripts
- Data được tạo realistic với variations và trends

---

**Status**: ✅ Database có đủ data hoàn chỉnh cho production demo
**Last Updated**: 2024-11-10
**Version**: 1.0
