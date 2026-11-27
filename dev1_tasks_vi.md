# Lập Trình Viên 1 – Backend & Kỹ Sư Dữ Liệu

## 🎯 Trách Nhiệm Chính
Dẫn đầu **Giai Đoạn 1 (Cơ Sở)** và **Giai Đoạn 2 (Dữ Liệu & AI)** cho backend, di chuyển cơ sở dữ liệu và mô hình dự báo.

## 📅 Lộ Trình (3 tuần)
| Tuần | Mục tiêu |
|------|----------|
| 1 | Tái cấu trúc cấu hình, thêm kiểu dữ liệu, thiết lập CI/CD, Docker hoá. |
| 2 | Xây dựng pipeline ETL, chuyển SQLite → PostgreSQL + TimescaleDB, tích hợp dữ liệu bên ngoài. |
| 3 | Thay thế LightGBM đơn thuần bằng mô hình Prophet + LightGBM, thêm dự báo phân vị và cache. |

## ✅ Các Nhiệm Vụ Chi Tiết
### 1️⃣ Cơ Sở (Tuần 1)
- **Tái cấu trúc cấu hình**: tạo `backend/config/settings.py` dùng `pydantic.BaseSettings` – tải từ `.env`.
- **Kiểu dữ liệu**: thêm annotation cho toàn bộ `backend/*` (services, routers, utils). Chạy `mypy`; mục tiêu < 0 lỗi.
- **Kiểm thử**: viết fixture pytest cho DB và API; đạt ≥ 80 % coverage cho các endpoint inventory.
- **Docker hoá**: `Dockerfile` cho FastAPI, `docker-compose.yml` với PostgreSQL (dev) và Redis cho cache.
- **CI/CD**: workflow GitHub Actions – lint → test → build image → push tới registry.

### 2️⃣ Dữ Liệu & AI (Tuần 2‑3)
- **Pipeline ETL bên ngoài** (`scripts/etl.py`):
  - Lấy chỉ số kinh tế (World Bank API), giá nhiên liệu, thuế carbon.
  - Lấy dữ liệu giao thông thời gian thực (HERE/Mapbox) và thời tiết (OpenWeather).
  - Lưu JSON thô vào `data/raw/` và các bảng đã xử lý vào PostgreSQL.
- **Di chuyển DB**:
  - Cài PostgreSQL + TimescaleDB (Docker).
  - Cập nhật `backend/database/connection.py` để chọn PostgreSQL khi `TI_DB_ENABLED=false`.
  - Di chuyển schema SQLite sang PostgreSQL bằng Alembic migrations.
- **Nâng cấp mô hình dự báo**:
  - Cài Prophet cho thành phần mùa vụ (`services/prophet_model.py`).
  - Huấn luyện LightGBM cho phần dư; kết hợp dự báo.
  - Thêm dự báo phân vị (5 %, 95 %) dùng LightGBM `objective='quantile'`.
  - Cache dự báo trong Redis (TTL 10 phút) – tạo `services/forecast_cache.py`.
- **Mở rộng API**:
  - Endpoint mới `GET /api/forecast/{product_id}?scenario=` trả về kịch bản baseline, giá nhiên liệu cao, thuế carbon thấp.
  - Cập nhật OpenAPI docs.
- **Tài liệu**: cập nhật README với nguồn dữ liệu và mô tả mô hình.

## 📦 Kết Quả Giao Nhận
- `backend/config/settings.py` (đọc env).
- Dockerfile & `docker-compose.yml`.
- Workflow CI/CD (`.github/workflows/ci.yml`).
- Schema PostgreSQL + script Alembic.
- `scripts/etl.py` (được lên lịch qua cron hoặc Airflow).
- Dịch vụ dự báo mới (`services/forecast_service.py`).
- Cập nhật routes API và spec OpenAPI.
- Bộ kiểm thử với coverage ≥ 80 %.

## 🔗 Phụ Thuộc / Phối Hợp
- Cần **frontend** để hiển thị bộ chọn kịch bản (Dev 2).
- Cung cấp **Redis** thông tin cache cho frontend.
- Yêu cầu **devops** (Dev 3) để cung cấp PostgreSQL trên staging/production.

---
*Chuẩn bị cho Lập Trình Viên 1 vào ngày 2026‑11‑25.*