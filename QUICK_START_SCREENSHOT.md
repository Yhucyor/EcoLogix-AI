# 📸 Hướng Dẫn Nhanh: Chụp Ảnh Demo

## 🚀 Bước 1: Khởi Chạy Dự Án (5 phút)

### Terminal 1 - Backend:
```powershell
# Từ thư mục D:\Web\AIinEco
python run.py
```
✅ Backend chạy tại: **http://localhost:3000**

### Terminal 2 - Frontend:
```powershell
cd frontend
npm run dev
```
✅ Frontend chạy tại: **http://localhost:5173**

---

## 📸 Bước 2: Đăng Nhập & Chụp Ảnh (30 phút)

### 2.1. Mở Trình Duyệt
- URL: **http://localhost:5173**
- Đăng nhập:
  - Username: `admin`
  - Password: `admin123`

### 2.2. Chuẩn Bị Chụp
- **Zoom:** 100% (Ctrl + 0)
- **Toàn màn hình:** F11
- **Công cụ:** Win + Shift + S (Windows)

---

## 📋 Danh Sách 21 Ảnh Cần Chụp

### 🏠 Dashboard (3 ảnh)
1. **Dashboard Tổng Quan**
   - URL: `/dashboard`
   - Lưu: `docs/images/dashboard-overview.png`

2. **Dashboard Carbon**
   - URL: `/analytics` (tab Carbon)
   - Lưu: `docs/images/dashboard-carbon.png`

3. **Dashboard Performance**
   - URL: `/analytics` (tab Performance)
   - Lưu: `docs/images/dashboard-performance.png`

---

### 🤖 AI Chat (3 ảnh)
4. **AI Chat với Trace Log**
   - Chat: "Dự báo nhu cầu SKU-002 trong 14 ngày"
   - Lưu: `docs/images/ai-chat-multiagent.png`

5. **AI Proposal**
   - Scroll xuống xem proposal card
   - Lưu: `docs/images/ai-proposal-card.png`

6. **Stateful Conversation**
   - Chat 3 lượt liên tiếp
   - Lưu: `docs/images/ai-stateful-conversation.png`

---

### 📦 Inventory (4 ảnh)
7. **Bản Đồ Kho**
   - URL: `/inventory`
   - Lưu: `docs/images/warehouse-map.png`

8. **Form Tạo Kho**
   - Click "Add Warehouse"
   - Lưu: `docs/images/warehouse-create-form.png`

9. **Danh Sách SKU**
   - Tab "SKUs"
   - Lưu: `docs/images/sku-list.png`

10. **Biểu Đồ Dự Báo**
    - URL: `/forecasting`
    - Lưu: `docs/images/demand-forecast-chart.png`

---

### 🚛 Routing & Vehicles (3 ảnh)
11. **Danh Sách Xe**
    - URL: `/vehicles`
    - Lưu: `docs/images/vehicle-fleet.png`

12. **Bản Đồ Tuyến Đường**
    - URL: `/routing`
    - Lưu: `docs/images/route-optimization-map.png`

13. **So Sánh Routes**
    - Xem bảng comparison
    - Lưu: `docs/images/route-comparison-table.png`

---

### 🌱 Carbon (2 ảnh)
14. **Carbon Dashboard**
    - URL: `/analytics`
    - Lưu: `docs/images/carbon-footprint-dashboard.png`

15. **So Sánh Xe Xanh**
    - Tab "Green Vehicle"
    - Lưu: `docs/images/green-vehicle-comparison.png`

---

### 📋 Orders & Partners (2 ảnh)
16. **Danh Sách Đơn Hàng**
    - URL: `/orders`
    - Lưu: `docs/images/order-list.png`

17. **Danh Sách Đối Tác**
    - URL: `/partners`
    - Lưu: `docs/images/partner-list.png`

---

### 📊 Analytics (3 ảnh)
18. **Báo Cáo Tổng Hợp**
    - URL: `/analytics`
    - Lưu: `docs/images/analytics-reports.png`

19. **Biểu Đồ Doanh Thu**
    - Tab "Revenue"
    - Lưu: `docs/images/revenue-chart.png`

20. **Phân Tích Lợi Nhuận**
    - Tab "Profit"
    - Lưu: `docs/images/profit-analysis.png`

---

### 🔐 Login (1 ảnh)
21. **Trang Đăng Nhập**
    - Logout trước, sau đó chụp
    - Lưu: `docs/images/login-page.png`

---

## ✅ Bước 3: Lưu Ảnh

### Quy Tắc:
- **Thư mục:** `D:\Web\AIinEco\docs\images\`
- **Format:** PNG (không JPG)
- **Tên file:** Chữ thường, dấu gạch ngang (ví dụ: `dashboard-overview.png`)

### Kiểm Tra:
```powershell
# Xem danh sách ảnh đã chụp
Get-ChildItem docs\images\*.png | Format-Table Name
```

---

## 📤 Bước 4: Push Lên GitHub

```powershell
# Add ảnh
git add docs/images/*.png

# Commit
git commit -m "docs: Add screenshots for README"

# Push
git push origin main
```

---

## 🌐 Bước 5: Kiểm Tra Trên GitHub

1. Truy cập: https://github.com/Yhucyor/EcoLogix-AI
2. Scroll README.md
3. Xác nhận ảnh hiển thị đúng

---

## 🎯 Tips Chụp Ảnh Đẹp

✅ **NÊN:**
- Zoom 100%
- Toàn màn hình (F11)
- Dữ liệu đầy đủ
- File PNG

❌ **KHÔNG NÊN:**
- Có thanh trình duyệt
- Zoom sai
- Dữ liệu trống
- File JPG

---

## 📞 Khắc Phục Sự Cố

**Backend không chạy:**
```powershell
pip install -r requirements.txt
python run.py
```

**Frontend không chạy:**
```powershell
cd frontend
npm install
npm run dev
```

**Không có dữ liệu:**
```powershell
python -c "from backend.database.seed import seed_all; seed_all()"
```

---

**Chúc bạn chụp ảnh thành công! 📸✨**
