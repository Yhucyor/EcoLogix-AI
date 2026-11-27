# 🚀 BẮT ĐẦU TẠI ĐÂY - Hướng Dẫn Chụp Ảnh Demo

## ⚡ Tóm Tắt Nhanh (5 Phút Đọc)

Bạn cần chụp **21 ảnh** để minh họa README.md trên GitHub.

---

## 📋 BƯỚC 1: Khởi Động Dự Án

### Terminal 1 (Backend):
```powershell
python run.py
```
✅ Mở: http://localhost:3000

### Terminal 2 (Frontend):
```powershell
cd frontend
npm run dev
```
✅ Mở: http://localhost:5173

---

## 📸 BƯỚC 2: Đăng Nhập

- URL: **http://localhost:5173**
- Username: **admin**
- Password: **admin123**

---

## 🎯 BƯỚC 3: Chụp 21 Ảnh

### Công Cụ Chụp:
- **Windows:** Win + Shift + S
- **F11:** Toàn màn hình (ẩn thanh trình duyệt)
- **Ctrl + 0:** Zoom 100%

### Danh Sách Ảnh:

| # | Trang | Lưu Vào File |
|---|-------|--------------|
| 1 | `/dashboard` | `dashboard-overview.png` |
| 2 | `/analytics` (Carbon) | `dashboard-carbon.png` |
| 3 | `/analytics` (Performance) | `dashboard-performance.png` |
| 4 | Chat: "Dự báo SKU-002 14 ngày" | `ai-chat-multiagent.png` |
| 5 | Scroll xuống xem proposal | `ai-proposal-card.png` |
| 6 | Chat 3 lượt liên tiếp | `ai-stateful-conversation.png` |
| 7 | `/inventory` | `warehouse-map.png` |
| 8 | Click "Add Warehouse" | `warehouse-create-form.png` |
| 9 | Tab "SKUs" | `sku-list.png` |
| 10 | `/forecasting` | `demand-forecast-chart.png` |
| 11 | `/vehicles` | `vehicle-fleet.png` |
| 12 | `/routing` | `route-optimization-map.png` |
| 13 | Xem bảng comparison | `route-comparison-table.png` |
| 14 | `/analytics` | `carbon-footprint-dashboard.png` |
| 15 | Tab "Green Vehicle" | `green-vehicle-comparison.png` |
| 16 | `/orders` | `order-list.png` |
| 17 | `/partners` | `partner-list.png` |
| 18 | `/analytics` | `analytics-reports.png` |
| 19 | Tab "Revenue" | `revenue-chart.png` |
| 20 | Tab "Profit" | `profit-analysis.png` |
| 21 | Logout → `/login` | `login-page.png` |

---

## 💾 BƯỚC 4: Lưu Ảnh

**Thư mục:** `D:\Web\AIinEco\docs\images\`

**Quy tắc:**
- Format: `.png` (KHÔNG dùng .jpg)
- Tên: chữ thường, dấu gạch ngang
- Ví dụ: `dashboard-overview.png` ✅

---

## ✅ BƯỚC 5: Kiểm Tra

```powershell
# Xem danh sách ảnh đã chụp
Get-ChildItem docs\images\*.png
```

**Checklist:**
- [ ] 21 ảnh PNG
- [ ] Tên file đúng
- [ ] Rõ nét, không mờ
- [ ] Không có thông tin nhạy cảm

---

## 📤 BƯỚC 6: Push Lên GitHub

```powershell
# Add ảnh
git add docs/images/*.png

# Add các file hướng dẫn
git add docs/*.md START_HERE.md QUICK_START_SCREENSHOT.md

# Commit
git commit -m "docs: Add 21 screenshots and guides"

# Push
git push origin main
```

---

## 🌐 BƯỚC 7: Kiểm Tra Trên GitHub

1. Truy cập: https://github.com/Yhucyor/EcoLogix-AI
2. Scroll README.md
3. Ảnh tự động hiển thị ✅

---

## 🆘 Khắc Phục Sự Cố

### Backend không chạy:
```powershell
pip install -r requirements.txt
python run.py
```

### Frontend không chạy:
```powershell
cd frontend
npm install
npm run dev
```

### Không có dữ liệu:
```powershell
python -c "from backend.database.seed import seed_all; seed_all()"
```

### Ảnh không hiển thị trên GitHub:
- Kiểm tra đường dẫn: `./docs/images/ten-file.png`
- Kiểm tra tên file: chính xác, không gõ sai
- Đợi 1-2 phút để GitHub update cache

---

## 📚 Tài Liệu Chi Tiết

Nếu cần hướng dẫn chi tiết hơn, xem:
- [QUICK_START_SCREENSHOT.md](./QUICK_START_SCREENSHOT.md) - Hướng dẫn từng bước
- [docs/SCREENSHOT_GUIDE.md](./docs/SCREENSHOT_GUIDE.md) - Chi tiết 25 trang
- [docs/IMAGE_TEMPLATE.md](./docs/IMAGE_TEMPLATE.md) - Template chèn ảnh

---

## 🎯 Tips Chụp Ảnh Đẹp

✅ **NÊN:**
- Zoom 100%
- Toàn màn hình (F11)
- Dữ liệu đầy đủ
- File PNG

❌ **KHÔNG:**
- Có thanh trình duyệt
- Zoom sai
- Dữ liệu trống
- File JPG

---

## 📊 Tiến Độ

Checklist tổng thể:

- [ ] Đọc hướng dẫn (5 phút)
- [ ] Khởi động backend & frontend (5 phút)
- [ ] Đăng nhập (1 phút)
- [ ] Chụp 21 ảnh (30 phút)
- [ ] Kiểm tra ảnh (5 phút)
- [ ] Push lên GitHub (2 phút)
- [ ] Kiểm tra trên GitHub (1 phút)

**Tổng thời gian:** ~50 phút

---

## 🎉 Hoàn Thành!

Sau khi push, README.md trên GitHub sẽ hiển thị đầy đủ 21 ảnh minh họa chuyên nghiệp! 🚀

---

**Bắt đầu ngay:** Mở Terminal và chạy `python run.py` 💪
