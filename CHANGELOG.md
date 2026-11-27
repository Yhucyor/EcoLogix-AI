# Changelog

All notable changes to EcoLogix-AI project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.1.0] - 2026-11-27

### 🚀 Deployed
- **Frontend:** Deployed to Vercel (https://ecologix-ai-webapp.vercel.app)
- **Backend:** Deployed to Railway (https://lively-celebration-production-4095ca78.up.railway.app)
- **Database:** Connected to TiDB Cloud Serverless

### ✨ Added
- Auto-deploy workflow via GitHub webhooks
- API URL configuration via `window.ECOLOGIX_API_URL`
- Post-build script to copy .jsx files to dist/
- Comprehensive deployment documentation
- Live demo badges in README

### 🐛 Fixed
- Fixed `import.meta` error in non-module scripts
- Fixed 404 errors for .jsx files on Vercel
- Fixed Dockerfile requirements.txt path
- Fixed API_BASE_URL in common.jsx and EcoLeafletMap.jsx
- Fixed libgomp.so.1 missing error in Docker build

### 📚 Documentation
- Added DEPLOY_STATUS.md for tracking deployments
- Added deployment platform comparison guides
- Added Railway + Vercel step-by-step guide
- Updated README with live demo links

---

## [2.0.0] - 2026-11-25

### ✨ Added
- Multi-Agent AI system with LangGraph stateful workflow
- 6 specialized agents: Demand, Warehouse, Routing, Coloading, International, Auditor
- LightGBM forecasting models for demand prediction
- CVRPTW routing optimization algorithm
- Carbon footprint calculation and ESG analytics
- International shipping management
- Coloading optimization for cost reduction

### 🎨 UI/UX
- Complete React 18 SPA frontend
- 17 responsive pages with Tailwind CSS
- Interactive Leaflet maps for routing visualization
- Real-time dashboard with KPIs
- Multi-language support (Vietnamese/English)

### 🗄️ Database
- Dual-mode database support (SQLite + TiDB Cloud)
- Automatic fallback mechanism
- 15+ normalized tables with foreign keys
- Seed data for demo environment

### 🔐 Security
- JWT authentication with refresh tokens
- Role-based access control (Admin, Manager, Staff)
- Password hashing with bcrypt
- CORS configuration
- SQL injection prevention

---

## [1.0.0] - 2026-11-01

### 🎉 Initial Release
- FastAPI backend with 50+ API endpoints
- Basic CRUD operations for warehouses, orders, vehicles
- SQLite database setup
- Simple frontend with HTML/CSS/JS
- Basic authentication system

---

## 📝 Notes

### Deployment Architecture
```
GitHub (main) 
  ↓
  ├─→ Railway (Backend API)
  │   └─→ TiDB Cloud (Database)
  └─→ Vercel (Frontend SPA)
```

### Technology Stack
- **Backend:** Python 3.11, FastAPI 0.165+, Uvicorn
- **Frontend:** React 18, Tailwind CSS, Leaflet
- **AI/ML:** LangGraph, LightGBM, scikit-learn
- **Database:** TiDB Cloud (MySQL-compatible), SQLite
- **Deployment:** Railway, Vercel, Docker

### Team
- **Lead Developer:** Nguyen Trong Thanh (@Yhucyor)
- **Institution:** Ho Chi Minh University of Technology and Education (HCMUTE)
- **Competition:** AI in Economics 2026

---

[2.1.0]: https://github.com/Yhucyor/EcoLogix-AI/compare/v2.0.0...v2.1.0
[2.0.0]: https://github.com/Yhucyor/EcoLogix-AI/compare/v1.0.0...v2.0.0
[1.0.0]: https://github.com/Yhucyor/EcoLogix-AI/releases/tag/v1.0.0
