# Developer 3 – DevOps, Security & Operations Engineer

## 🎯 Primary Responsibility
Own **Phase 4 (Deploy & Operate)** and provide the infrastructure backbone that enables reliable, secure, and scalable delivery of AIinEco. This includes cloud provisioning, CI/CD pipelines, monitoring, logging, security hardening, and production support.

## 📅 Timeline (3 weeks)

| Week | Goal |
|------|------|
| 1 | Cloud environment setup (Azure App Service / Cloudflare Workers), CI/CD finalisation, container orchestration. |
| 2 | Observability stack (Prometheus + Grafana, Sentry), automated backups, disaster‑recovery scripts. |
| 3 | Security & compliance (TLS, JWT, rate‑limiting, secret management), public API docs, SDK publishing, hand‑off documentation. |

## ✅ Detailed Tasks

### 1️⃣ Cloud & Container Infrastructure (Week 1)
- **Select target platform** (Azure App Service with Docker or Cloudflare Workers with Docker support). Create resource group, VNet, and managed PostgreSQL (TimescaleDB) instance.
- **Compose production Docker images**:
  - `Dockerfile.backend` (Uvicorn + Gunicorn, multi‑stage build, non‑root user).
  - `Dockerfile.frontend` (Vite static build served by Nginx/Cloudflare).
- **Kubernetes (optional)**: If using AKS, define Helm charts for backend, redis, and OSRM routing service.
- **CI/CD Update**:
  - Extend GitHub Actions to push images to Azure Container Registry (ACR) or Docker Hub.
  - Add deployment jobs that run `kubectl apply` / `az webapp up` after successful tests.
- **Environment‑specific `.env`**:
  - Store secrets in **Azure Key Vault** or **Cloudflare Secrets**; inject at runtime.
  - Provide scripts to pull secrets (`az keyvault secret show`) for local dev.

### 2️⃣ Monitoring, Logging & Alerting (Week 2)
- **Metrics**:
  - Export FastAPI metrics via **Prometheus client** (`fastapi_prometheus`).
  - Deploy Prometheus server (Docker) and Grafana dashboard (import pre‑built dashboards for API latency, DB query time, Redis cache hits, OSRM routing latency).
- **Logging**:
  - Configure structured JSON logs (Loguru) and ship to **Azure Monitor** or **Cloudflare Logs**.
  - Integrate **Sentry** SDK for Python & JavaScript to capture unhandled exceptions.
- **Health & Liveness**:
  - Add `/healthz` endpoint returning DB & Redis connection status.
  - Configure Kubernetes liveness/readiness probes (if applicable).
- **Backup & DR**:
  - Schedule nightly PostgreSQL dumps to Azure Blob Storage (or Cloudflare R2) with retention policy (30 days).
  - Write a restore script (`scripts/restore_db.sh`) and test it in a staging environment.
- **Alerts**:
  - Set up Grafana alerts for CPU > 80 %, latency > 500 ms, error rate > 5 %, DB connection failures.
  - Route alerts to a Slack channel or email.

### 3️⃣ Security, Compliance & Production Readiness (Week 3)
- **TLS & HTTPS**:
  - Enforce HTTPS via Azure Front Door or Cloudflare SSL (auto‑renewal).
- **Authentication & Authorization**:
  - Ensure FastAPI JWT tokens are signed with a strong secret (rotate quarterly via Key Vault).
  - Add `slowapi` rate‑limiting middleware (e.g., 100 requests/min per IP).
- **CORS & CSP**:
  - Restrict `CORS_ORIGINS` to known domains (frontend URL, API consumers).
  - Add Content‑Security‑Policy headers in Nginx/Cloudflare.
- **Static Code Analysis**:
  - Integrate **Bandit** (Python security linter) into CI pipeline.
- **Compliance**:
  - Verify that only aggregated, non‑PII data is stored; add data‑retention flag for logs.
  - Draft a short **GDPR / PDPA** checklist and place it in `docs/compliance.md`.
- **Public API & SDK**:
  - Publish OpenAPI spec (`/openapi.json`) to GitHub Pages.
  - Generate a Python client using `openapi-generator-cli` and publish to PyPI under the name `aiineco-sdk`.
  - Add versioned documentation (`docs/api.md`).
- **Runbooks & Handover**:
  - Create `OPS_RUNBOOK.md` covering:
    - Deploy steps.
    - Rollback procedure.
    - Scaling guidelines (horizontal pod autoscaler / Azure App Service scaling).
    - Incident response flow.
  - Conduct a short walkthrough with Dev 1 & Dev 2 to ensure they know how to trigger deployments and view logs.

## 📦 Deliverables
- Production‑ready Docker images (backend, frontend, OSRM, Redis) stored in ACR/Docker Hub.
- GitHub Actions workflow (`ci.yml` + `deploy.yml`) with automated tests, lint, image build, and deployment.
- Azure resource group (or Cloudflare Workers) configuration scripts (`infra/azure_deploy.sh` or `infra/cloudflare.yml`).
- Helm chart (if K8s) under `helm/aiineco/` with values files for staging/production.
- Monitoring stack: Prometheus, Grafana dashboards (`dashboards/`), Sentry integration.
- Backup/restore scripts and retention policies.
- Security hardening checklist and implementation (TLS, JWT, rate limiting, CSP).
- Public API docs and SDK artifact.
- Operational runbook and knowledge‑transfer session notes.

## 🔗 Dependencies / Coordination
- **Dev 1**: Needs the production API endpoints (forecast, scenario) to be stable and documented for SDK generation.
- **Dev 2**: Requires the OSRM routing service endpoint and CORS configuration to allow map requests from the frontend.
- **All**: Share a single GitHub repository; use feature branches (`dev1/*`, `dev2/*`, `dev3/*`) and PR reviews to keep integrations smooth.

---
*Prepared for Developer 3 on 2026‑11‑25.*