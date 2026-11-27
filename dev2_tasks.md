# Developer 2 – Frontend & UX Engineer

## 🎯 Primary Responsibility
Drive **Phase 3 (UX & Sustainability)**: redesign the UI, implement dashboards, map & traffic integration, role‑based access, and accessibility.

## 📅 Timeline (4 weeks)
| Week | Goal |
|------|------|
| 1 | Responsive layout, Tailwind theming, navigation scaffolding. |
| 2 | Build Carbon‑Footprint & Scenario dashboards, integrate chart library. |
| 3 | Add real‑time routing with OSRM/Leaflet, traffic overlay, and map UI enhancements. |
| 4 | Implement RBAC, i18n (Vietnamese/English), accessibility fixes, and export/report features. |

## ✅ Detailed Tasks
### 1️⃣ Responsive UI Refactor (Week 1)
- Convert existing pages to **React functional components** with hooks.
- Apply **Tailwind CSS** design system; create a shared UI component library (`components/ui/`).
- Set up **React Router** with protected routes based on user role.
- Add a **layout component** (`AppShell`) handling header, sidebar, and theme.

### 2️⃣ Dashboards & Analytics (Week 2)
- Create `components/CarbonDashboard.jsx` showing emissions per vehicle/route using **Chart.js** (or Recharts).
- Build `components/ScenarioSelector.jsx` allowing users to pick fuel‑price / carbon‑tax scenarios; send `scenario` query param to backend forecast API.
- Show confidence intervals from quantile forecasts.
- Export dashboard as PDF/Excel (use `html2canvas` + `jsPDF`).

### 3️⃣ Map & Routing Enhancements (Week 3)
- Integrate **OSRM** (hosted locally via Docker) for routing calculations.
- Extend `EcoLeafletMap` to display **traffic overlay** (Mapbox traffic tiles) and **restricted‑window shading**.
- Add draggable waypoints & live route recompute when address input changes.
- Use the existing `WarehouseMap` component for location selection.

### 4️⃣ Security, i18n & Accessibility (Week 4)
- Implement **role‑based UI** using JWT token payload (`role` claim) – hide manager‑only screens from others.
- Add **react-i18next** for multilingual support; create `locales/vi/translation.json` and `en/`.
- Conduct an **accessibility audit**: ARIA labels, colour contrast, keyboard navigation, focus management.
- Provide **export/report** button on inventory and vehicle pages (CSV/PDF).
- Write UI unit tests with **Testing Library** and visual regression tests.

## 📦 Deliverables
- Fully responsive UI with Tailwind; mobile‑first breakpoints.
- New pages: `DashboardPage.jsx`, `CarbonDashboard.jsx`, `ScenarioPage.jsx`.
- Integrated map component with traffic and routing.
- Role‑based navigation and protected routes.
- i18n files and language switcher.
- Export functionality (CSV/PDF) for inventory, fleet, and reports.
- UI test suite (≥ 80 % coverage).

## 🔗 Dependencies / Coordination
- Consumes **backend APIs** for forecasts (Dev 1) – ensure endpoint `/api/forecast/{product_id}?scenario=` works.
- Needs **Redis cache** details for fast forecast retrieval.
- Works with **Dev 3** for deployment of OSRM container and CDN for map tiles.
- Aligns UI design with **branding** guidelines (provided by product owner).

---
*Prepared for Developer 2 on 2026‑11‑25.*