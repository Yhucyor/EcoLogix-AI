# Developer 1 – Backend & Data Engineer

## 🎯 Primary Responsibility
Lead **Phase 1 (Foundations)** and **Phase 2 (Data & AI)** for the backend, database migration, and forecasting models.

## 📅 Timeline (3 weeks)
| Week | Goal |
|------|------|
| 1 | Refactor configuration, add type hints, set up CI/CD, Dockerisation. |
| 2 | Build ETL pipeline, migrate SQLite → PostgreSQL + TimescaleDB, integrate external data sources. |
| 3 | Replace LightGBM‑only forecast with Prophet + LightGBM ensemble, add quantile predictions and caching.

## ✅ Detailed Tasks
### 1️⃣ Foundations (Week 1)
- **Config Refactor**: create `backend/config/settings.py` using `pydantic.BaseSettings` – load from `.env`.
- **Type Hints**: add annotations across `backend/*` (services, routers, utils). Run `mypy`; target < 0 errors.
- **Testing**: write pytest fixtures for DB and API; achieve ≥ 80 % coverage on inventory endpoints.
- **Dockerisation**: `Dockerfile` for FastAPI, `docker-compose.yml` with PostgreSQL (dev) and Redis for caching.
- **CI/CD**: GitHub Actions workflow – lint → test → build images → push to registry.

### 2️⃣ Data & AI (Weeks 2‑3)
- **External Data ETL** (`scripts/etl.py`):
  - Pull economic indicators (World Bank API), fuel price, carbon tax.
  - Pull live traffic data (HERE/Mapbox) and weather (OpenWeather).
  - Store raw JSON in `data/raw/` and processed tables in PostgreSQL.
- **DB Migration**:
  - Install PostgreSQL + TimescaleDB locally (Docker service).
  - Update `backend/database/connection.py` to select PostgreSQL when `TI_DB_ENABLED=false`.
  - Migrate existing SQLite schema to PostgreSQL with Alembic migrations.
- **Forecast Model Upgrade**:
  - Implement Prophet model for seasonal component (`services/prophet_model.py`).
  - Train LightGBM on residuals; blend predictions.
  - Add quantile regression (5 % / 95 %) using LightGBM `objective='quantile'`.
  - Cache forecasts in Redis (10‑min TTL) – create `services/forecast_cache.py`.
- **API Extensions**:
  - New endpoint `GET /api/forecast/{product_id}?scenario=` returning baseline, high‑fuel, low‑tax scenarios.
  - Update OpenAPI docs.
- **Documentation**: update README with data sources and model description.

## 📦 Deliverables
- `backend/config/settings.py` (environment‑aware).
- Dockerfiles & `docker-compose.yml`.
- GitHub Actions workflow (`.github/workflows/ci.yml`).
- PostgreSQL schema + Alembic migration scripts.
- `scripts/etl.py` (scheduled via cron or Airflow).
- New forecast service (`services/forecast_service.py`).
- Updated API routes and OpenAPI spec.
- Test suite with >= 80 % coverage.

## 🔗 Dependencies / Coordination
- Needs **frontend** to expose new scenario selector (Dev 2).
- Will provide **Redis** connection details for caching.
- Requires **devops** (Dev 3) to provision PostgreSQL instance on staging/production.

---
*Prepared for Developer 1 on 2026‑11‑25.*