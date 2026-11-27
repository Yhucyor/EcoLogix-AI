# Template Chèn Ảnh Vào README

## Cú Pháp Markdown

### Ảnh Đơn
```markdown
![Mô tả ngắn gọn](./docs/images/ten-file.png)
*Chú thích chi tiết bên dưới ảnh*
```

### Ảnh Cạnh Nhau (2 Cột)
```markdown
<div style="display: flex; gap: 10px;">
  <img src="./docs/images/image1.png" width="49%" alt="Ảnh 1"/>
  <img src="./docs/images/image2.png" width="49%" alt="Ảnh 2"/>
</div>
```

---

## Danh Sách Markdown Cho 21 Ảnh

Copy paste vào README.md tại vị trí tương ứng:

### Section 4.1: Dashboard
```markdown
![Dashboard Overview](./docs/images/dashboard-overview.png)
*Hình 4.1: Dashboard tổng quan với KPIs và biểu đồ phân tích*

![Carbon Dashboard](./docs/images/dashboard-carbon.png)
*Hình 4.1b: Dashboard Carbon Footprint với phân tích Scope 1, 2, 3*

![Performance Dashboard](./docs/images/dashboard-performance.png)
*Hình 4.1c: Dashboard hiệu suất giao hàng theo thời gian thực*
```

---

### Section 4.2: AI Multi-Agent
```markdown
![AI Multi-Agent Chat](./docs/images/ai-chat-multiagent.png)
*Hình 4.2: Trợ lý AI đa tác nhân với trace log chi tiết từng bước xử lý*

![AI Proposal Card](./docs/images/ai-proposal-card.png)
*Hình 4.2b: Card đề xuất chi tiết với phân tích chi phí và carbon*

![Stateful Conversation](./docs/images/ai-stateful-conversation.png)
*Hình 4.2c: Hội thoại stateful qua nhiều lượt, AI nhớ ngữ cảnh*
```

---

### Section 4.3: Inventory & Forecasting
```markdown
![Warehouse Map](./docs/images/warehouse-map.png)
*Hình 4.3: Quản lý kho với bản đồ tương tác Leaflet*

![Warehouse Create Form](./docs/images/warehouse-create-form.png)
*Hình 4.3b: Form tạo kho mới với bản đồ chọn vị trí*

![SKU List](./docs/images/sku-list.png)
*Hình 4.3c: Danh sách SKU với trạng thái tồn kho và cảnh báo*

![Demand Forecast Chart](./docs/images/demand-forecast-chart.png)
*Hình 4.4: Biểu đồ dự báo nhu cầu với confidence interval và safety stock*
```

---

### Section 4.4: Routing & Vehicles
```markdown
![Vehicle Fleet](./docs/images/vehicle-fleet.png)
*Hình 4.5: Quản lý đội xe với thông tin loại xe và trạng thái*

![Route Optimization Map](./docs/images/route-optimization-map.png)
*Hình 4.6: Tối ưu tuyến đường với CVRPTW và visualize trên bản đồ*

![Route Comparison Table](./docs/images/route-comparison-table.png)
*Hình 4.6b: Bảng so sánh các phương án tuyến đường tối ưu*
```

---

### Section 4.5: Carbon Analytics
```markdown
![Carbon Footprint Dashboard](./docs/images/carbon-footprint-dashboard.png)
*Hình 4.7: Dashboard phân tích carbon footprint theo Scope 1, 2, 3*

![Green Vehicle Comparison](./docs/images/green-vehicle-comparison.png)
*Hình 4.8: So sánh ROI giữa xe xăng và xe điện*
```

---

### Section 4.6: Orders & Partners
```markdown
![Order List](./docs/images/order-list.png)
*Hình 4.9: Quản lý đơn hàng với bộ lọc và trạng thái*

![Partner List](./docs/images/partner-list.png)
*Hình 4.10: Quản lý đối tác và đánh giá hiệu suất*
```

---

### Section 4.7: Analytics
```markdown
![Analytics Reports](./docs/images/analytics-reports.png)
*Hình 4.11: Báo cáo phân tích tổng hợp với nhiều loại biểu đồ*

![Revenue Chart](./docs/images/revenue-chart.png)
*Hình 4.11b: Biểu đồ doanh thu theo thời gian với trend line*

![Profit Analysis](./docs/images/profit-analysis.png)
*Hình 4.11c: Phân tích lợi nhuận với breakdown chi phí*
```

---

### Section 4.8: Authentication
```markdown
![Login Page](./docs/images/login-page.png)
*Hình 4.12: Giao diện đăng nhập với phân quyền người dùng*
```

---

## Checklist Trước Khi Push

- [ ] Tất cả 21 ảnh đã được chụp
- [ ] File PNG, không phải JPG
- [ ] Tên file đúng quy tắc (kebab-case)
- [ ] Ảnh rõ nét, full HD (1920x1080+)
- [ ] Không có thông tin nhạy cảm
- [ ] Đã test hiển thị trong markdown preview

---

## Lệnh Git

```bash
# Xem trước những file sẽ được add
git status

# Add tất cả ảnh
git add docs/images/*.png

# Hoặc add từng ảnh cụ thể
git add docs/images/dashboard-overview.png

# Commit
git commit -m "docs: Add high-quality screenshots for README (21 images)"

# Push
git push origin main
```

---

## Hiển Thị Trên GitHub

Sau khi push, ảnh sẽ tự động hiển thị trong README.md trên GitHub với đường dẫn:
```
https://raw.githubusercontent.com/Yhucyor/EcoLogix-AI/main/docs/images/dashboard-overview.png
```

GitHub tự động render markdown, bạn không cần làm gì thêm.

---

## Troubleshooting

**Ảnh không hiển thị:**
1. Kiểm tra đường dẫn: `./docs/images/` (phải có dấu chấm)
2. Kiểm tra tên file: đúng chính tả, case-sensitive
3. Đợi vài phút để GitHub cache update

**Ảnh bị mờ:**
- Chụp lại với độ phân giải cao hơn
- Zoom 100% trước khi chụp

**File quá lớn:**
- Compress PNG bằng TinyPNG.com
- Giữ dưới 2MB mỗi file

---

**Good Luck! 🚀**
