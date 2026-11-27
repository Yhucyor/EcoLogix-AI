# Kế Hoạch Nâng Cấp AIinEco (Tiếng Việt)

## 📈 Tổng Quan
AIinEco là một **ứng dụng full‑stack** kết hợp FastAPI (backend) và React + Vite (frontend) giúp các doanh nghiệp vừa và nhỏ (SMEs) quản lý tồn kho, kho bãi, định tuyến xe và dự báo nhu cầu.  Ứng dụng nhằm:
- Giảm phát thải carbon và tắc nghẽn giao thông đô thị.
- Cung cấp quyết định dựa trên dữ liệu cho việc đặt hàng và tồn kho.
- Hỗ trợ các nhà hoạch định chính sách thông qua các mô hình kịch bản (giá nhiên liệu, thuế carbon, khung giờ cấm tải).

## ✨ Các Tính Năng Chính
- **Quản lý tồn kho** – CRUD kho, SKU, giao dịch.
- **UI tạo kho mới** – Giao diện cho Manager với bản đồ Leaflet cập nhật theo địa chỉ nhập.
- **Quản lý đội xe** – Xem và chỉnh sửa thông tin xe tải nhẹ và xe điện.
- **Dự báo nhu cầu** – Mô hình LightGBM hiện đang dự báo hàng ngày, tính safety‑stock và điểm đặt lại.
- **Phân quyền** – Các vai trò `Admin`, `Manager`, `Dispatcher`, `Auditor`.
- **Cấu hình linh hoạt** – SQLite (local) hoặc TiDB Cloud qua biến môi trường.
- **Giao diện phản hồi** – Tailwind‑styled React components.

## 🛠️ Công Nghệ Sử Dụng
| Lớp | Công nghệ |
|------|-----------|
| Backend | FastAPI, Python 3.12, LightGBM, SQLite (mặc định) / TiDB Cloud |
| Frontend | React 18, Vite, Tailwind CSS, Leaflet |
| DevOps | Docker, Docker‑Compose, GitHub Actions (CI/CD) |
| Dữ liệu | Pandas, Numpy, LightGBM |
| Khác | `pymysql` cho TiDB, `dotenv` hỗ trợ môi trường |

## ⚙️ Cài Đặt & Chạy Ứng Dụng
### Yêu cầu
- **Python 3.12+**
- **Node.js 18+** (để chạy frontend)
- **Docker** (tùy chọn, để chạy toàn bộ môi trường)

### Bước 1: Clone repo
```bash
git clone <url‑repo>
cd AIinEco
```

### Bước 2: Cài backend
```bash
python -m venv .venv
source .venv/Scripts/activate   # PowerShell trên Windows
pip install -r requirements.txt
```
Nếu muốn dùng TiDB, cấu hình biến môi trường trong `.env` (xem dưới).

### Bước 3: Cài frontend
```bash
cd frontend
npm install   # cài React, Vite, Tailwind, Leaflet
```

### Bước 4: Tạo file `.env`
```text
# Dùng SQLite (false) hoặc TiDB Cloud (true)
TI_DB_ENABLED=false

# Secret key cho JWT FastAPI (thay thế khi triển khai thực tế)
ECOLOGIX_SECRET_KEY=your‑secret‑key

# Cấu hình email (nếu cần)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your@email.com
SMTP_PASSWORD=your‑password
SMTP_FROM=your@email.com
```
Backend sẽ tự đọc các biến này khi khởi chạy.

### 5. Chạy ứng dụng (development)
#### Backend
```bash
python run.py   # FastAPI chạy ở http://localhost:3000
```
#### Frontend
```bash
cd frontend
npm run dev   # Vite dev server, thường là http://localhost:5173
```
Mở URL frontend, đăng nhập (hoặc dùng tài khoản demo) và khám phá các trang Inventory, Warehouse, Vehicle.

## 📊 Lộ Trình Nâng Cấp (4 Giai Đoạn)
```mermaid
flowchart TD
    A[Phase 1 – Cơ Sở] --> B[Phase 2 – Dữ Liệu & AI]
    B --> C[Phase 3 – UX & Bền Vững]
    C --> D[Phase 4 – Triển khai & Vận hành]
```
| Giai Đoạn | Thời gian | Nội dung chính |
|------------|-----------|----------------|
| **1️⃣ Cơ Sở** | 2 tuần | Tái cấu trúc config, thêm type‑hint, tạo CI/CD, Docker, viết test. |
| **2️⃣ Dữ Liệu & AI** | 3 tuần | Tích hợp dữ liệu kinh tế & giao thông, di chuyển SQLite → PostgreSQL + TimescaleDB, thay LightGBM bằng Prophet + LightGBM, thêm dự báo phân vị, cache Redis. |
| **3️⃣ UX & Bền Vững** | 4 tuần | Thiết kế UI responsive, dashboard carbon, định tuyến thời gian thực (OSRM + traffic), RBAC, đa ngôn ngữ (VN/EN), cải thiện accessibility, xuất báo cáo. |
| **4️⃣ Triển khai & Vận hành** | 3 tuần | Deploy cloud (Azure hoặc Cloudflare), cấu hình CI/CD, giám sát (Prometheus, Grafana, Sentry), sao lưu DB, hardening bảo mật (TLS, JWT, rate‑limit), tài liệu API & SDK, runbook. |

## 📅 Lịch Trình Chi Tiết (Ước tính)
| Tuần | Milestone |
|------|-----------|
| 1‑2 | Hoàn thiện Cơ Sở – Docker, CI/CD, test, config. |
| 3‑5 | Xây dựng ETL, di chuyển DB, nâng cấp mô hình dự báo. |
| 6‑9 | Thiết kế UI responsive, dashboard carbon, tích hợp traffic & routing. |
| 10‑12 | Deploy cloud, thiết lập monitoring, bảo mật, tài liệu, SDK. |

## 🛡️ Rủi Ro & Giải Pháp
| Rủi ro | Giải pháp |
|--------|----------|
| Dữ liệu bên ngoài không ổn định | Dự phòng dữ liệu bằng cache, cảnh báo khi ETL thất bại. |
| Mô hình dự báo bị drift | Đặt lịch tái‑huấn luyện hàng tháng, giám sát MAE/WAPE, tự động retrain. |
| Tuân thủ pháp luật (GDPR/PDPA) | Lưu chỉ dữ liệu tổng hợp, không lưu PII, tạo checklist compliance. |
| Hiệu năng khi tải cao | Sử dụng Redis cache, scaling ngang (K8s hoặc Azure App Service). |
| Chấp nhận người dùng | Cung cấp hướng dẫn onboarding, webinar, hỗ trợ đa ngôn ngữ. |

## 📦 Đầu Ra
- **Mã nguồn** đã Docker hoá, CI/CD tự động.
- **Cơ sở dữ liệu** PostgreSQL + TimescaleDB (hoặc SQLite cho dev).
- **Mô hình dự báo** Prophet + LightGBM, hỗ trợ kịch bản và phân vị.
- **Giao diện** responsive, dashboard carbon, bản đồ traffic, export PDF/Excel.
- **Hạ tầng** cloud (Azure/Cloudflare), giám sát, backup, bảo mật.
- **Tài liệu** API, SDK Python (`aiineco-sdk`), runbook vận hành.

---
*Được tạo vào ngày 2026‑11‑25.*
