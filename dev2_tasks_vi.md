# Lập Trình Viên 2 – Frontend & Kỹ Sư UX

## 🎯 Trách Nhiệm Chính
Thực hiện **Giai Đoạn 3 (UX & Bền Vững)**: thiết kế lại giao diện, xây dựng bảng điều khiển, tích hợp bản đồ & giao thông, quản lý quyền truy cập và tính khả dụng.

## 📅 Lộ Trình (4 tuần)
| Tuần | Mục tiêu |
|------|----------|
| 1 | Giao diện đáp ứng, cấu hình Tailwind, xây dựng khung điều hướng. |
| 2 | Xây dựng bảng điều khiển Carbon & Kịch bản, tích hợp thư viện biểu đồ. |
| 3 | Thêm định tuyến thời gian thực với OSRM/Leaflet, lớp phủ giao thông, nâng cấp UI bản đồ. |
| 4 | Triển khai RBAC, i18n (Vi/En), cải thiện khả năng truy cập, chức năng xuất báo cáo. |

## ✅ Các Nhiệm Vụ Chi Tiết
### 1️⃣ Giao Diện Đáp Ứng (Tuần 1)
- Chuyển các trang hiện tại sang **React functional component** sử dụng hooks.
- Áp dụng **Tailwind CSS** tạo hệ thống UI chung (thư mục `components/ui/`).
- Cấu hình **React Router** với các route bảo vệ dựa trên vai trò người dùng.
- Tạo component `AppShell` quản lý header, sidebar và theme.

### 2️⃣ Bảng Điều Khiển & Phân Tích (Tuần 2)
- Tạo `components/CarbonDashboard.jsx` hiển thị lượng phát thải per‑vehicle / route bằng **Chart.js** (hoặc Recharts).
- Xây dựng `components/ScenarioSelector.jsx` cho phép người dùng chọn kịch bản giá nhiên liệu / thuế carbon; gửi tham số `scenario` tới API dự báo backend.
- Hiển thị khoảng tin cậy từ dự báo phân vị.
- Cho phép xuất bảng điều khiển dưới dạng PDF/Excel (sử dụng `html2canvas` + `jsPDF`).

### 3️⃣ Bản Đồ & Định Tuyến (Tuần 3)
- Tích hợp **OSRM** (chạy trong Docker) để tính toán định tuyến.
- Mở rộng `EcoLeafletMap` hiển thị **lớp giao thông** (Mapbox traffic tiles) và **đánh dấu giờ cấm tải**.
- Thêm các waypoint có thể kéo và tính lại lộ trình khi nhập địa chỉ thay đổi.
- Sử dụng component `WarehouseMap` hiện có cho việc chọn vị trí kho.

### 4️⃣ Bảo Mật, i18n & Khả Năng Truy Cập (Tuần 4)
- Thực hiện **quyền truy cập dựa trên vai trò** (RBAC) bằng JWT payload (`role` claim) – ẩn các màn hình chỉ dành cho Manager.
- Thêm **react-i18next** để hỗ trợ đa ngôn ngữ; tạo file `locales/vi/translation.json` và `en/`.
- Thực hiện **đánh giá khả năng truy cập**: ARIA labels, tương phản màu, navigation bằng bàn phím, quản lý focus.
- Cung cấp nút **xuất báo cáo** trên các trang inventory và vehicle (CSV/PDF).
- Viết các test UI với **Testing Library** và kiểm thử hồi quy trực quan.

## 📦 Kết Quả Giao Nhận
- Giao diện hoàn toàn đáp ứng, thiết kế mobile‑first.
- Các trang mới: `DashboardPage.jsx`, `CarbonDashboard.jsx`, `ScenarioPage.jsx`.
- Component bản đồ tích hợp giao thông và định tuyến.
- Điều hướng dựa trên vai trò và route bảo vệ.
- Các file i18n và công tắc ngôn ngữ.
- Chức năng xuất (CSV/PDF) cho inventory, fleet và báo cáo.
- Bộ test UI (coverage ≥ 80 %).

## 🔗 Phụ Thuộc / Phối Hợp
- Dùng **API backend** cho dự báo (Dev 1) – đảm bảo endpoint `/api/forecast/{product_id}?scenario=` hoạt động.
- Cần thông tin **Redis cache** để truy xuất dự báo nhanh.
- Làm việc với **Dev 3** để triển khai container OSRM và CDN cho các tiles bản đồ.
- Đảm bảo UI phù hợp với **guideline thương hiệu** do product owner cung cấp.

---
*Chuẩn bị cho Lập Trình Viên 2 vào ngày 2026‑11‑25.*