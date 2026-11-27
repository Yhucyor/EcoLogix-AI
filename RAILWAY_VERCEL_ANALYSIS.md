# 🚂 Railway + Vercel: Phân Tích Chi Tiết Cho EcoLogix-AI

## 🎯 Câu Hỏi

1. **Railway + Vercel có oke không?**  
   → ✅ **CỰC KỲ OKE!** Đây là combo tối ưu cho production

2. **Railway có duy trì 10 ngày không?**  
   → ✅ **ĐƯỢC!** $5 credit đủ cho ~15-20 ngày (nếu config đúng)

---

## 💡 Tại Sao Railway + Vercel Tốt?

### ✅ Ưu Điểm Combo Này:

| Thành Phần | Platform | Vai Trò | Lợi Ích |
|------------|----------|---------|---------|
| **Frontend** | Vercel | React SPA | ⚡ Cực nhanh (Edge CDN), Unlimited bandwidth |
| **Backend** | Railway | FastAPI + SQLite | 💪 1GB RAM, No cold start, Persistent storage |

### 🏆 So Sánh Với Phương Án Khác:

| Phương Án | Speed | Cost | Stability | Complexity |
|-----------|-------|------|-----------|------------|
| **Railway + Vercel** | ⭐⭐⭐⭐⭐ | $5/month | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| Render Full-stack | ⭐⭐⭐ | $0 | ⭐⭐⭐ | ⭐ |
| Vercel Full-stack | ⭐⭐⭐⭐⭐ | ❌ Serverless | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |

**Kết luận:** Railway + Vercel = **Best of both worlds** 🏆

---

## 💰 Railway: Tính Toán $5 Credit Cho 10 Ngày

### 📊 Railway Pricing Model:

Railway tính theo **Resource Usage** (không phải thời gian uptime):

```
Cost = (RAM-GB × Hours) + (CPU × Hours) + (Storage-GB × Hours)
```

### 🔢 Tính Toán Cụ Thể:

**Config cho EcoLogix-AI Backend:**
- **RAM:** 1GB (512MB cũng đủ)
- **CPU:** Shared (0.1 vCPU)
- **Storage:** 1GB (SQLite database)
- **Uptime:** 24/7

**Công thức:**
```
Daily Cost = (RAM × 24h × $0.000463/GB-hour) 
           + (CPU × 24h × $0.000231/hour)
           + (Storage × 24h × $0.0001/GB-hour)
```

**Tính toán:**

#### Plan 1: 512MB RAM (Tiết kiệm)
```
RAM:     0.5GB × 24h × $0.000463 = $0.00556/day
CPU:     0.1 × 24h × $0.000231   = $0.00055/day
Storage: 1GB × 24h × $0.0001     = $0.00240/day
---
TOTAL: ~$0.0085/day = $0.26/month

$5 credit = 588 giờ = 24.5 ngày ✅
```

#### Plan 2: 1GB RAM (Khuyên dùng)
```
RAM:     1GB × 24h × $0.000463   = $0.01111/day
CPU:     0.1 × 24h × $0.000231   = $0.00055/day
Storage: 1GB × 24h × $0.0001     = $0.00240/day
---
TOTAL: ~$0.014/day = $0.42/month

$5 credit = 357 giờ = 14.9 ngày ✅
```

### ✅ Kết Luận Chi Phí:

| RAM | Chi Phí/Ngày | $5 Credit Dùng Được | Đủ 10 Ngày? |
|-----|--------------|---------------------|-------------|
| 512MB | $0.0085 | **24.5 ngày** | ✅ **Dư** |
| 1GB | $0.014 | **14.9 ngày** | ✅ **Vừa đủ** |

**→ Railway $5 credit ĐỦ cho 10 ngày (thậm chí 15-25 ngày)!** 🎉

---

## 🚀 Hướng Dẫn Deploy Railway + Vercel

### PHẦN 1: Deploy Backend Lên Railway (5 phút)

#### Bước 1: Tạo Tài Khoản Railway

1. Truy cập: https://railway.app
2. Click **"Start a New Project"**
3. Sign up with GitHub
4. Authorize Railway

#### Bước 2: Tạo File Config

**Tạo `railway.json` trong thư mục gốc:**

```json
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "python run.py",
    "healthcheckPath": "/api/health",
    "healthcheckTimeout": 100,
    "restartPolicyType": "ON_FAILURE"
  }
}
```

**Hoặc tạo `Procfile`:**

```
web: python run.py
```

#### Bước 3: Deploy

1. Railway Dashboard → **"New Project"**
2. **"Deploy from GitHub repo"**
3. Select: `Yhucyor/EcoLogix-AI`
4. Railway tự động detect Python và build

#### Bước 4: Configure

**Variables (Settings → Variables):**

```bash
PORT=3000
PYTHON_VERSION=3.12.0
TI_DB_ENABLED=false
ECOLOGIX_SECRET_KEY=your-random-secret-key
CORS_ORIGINS=["https://ecologix-ai.vercel.app", "http://localhost:5173"]
```

**Generate CORS_ORIGINS domain:** Vercel sẽ cấp sau (bước tiếp theo)

#### Bước 5: Setup Persistent Volume

1. Settings → **"Volumes"**
2. Click **"New Volume"**
3. Mount Path: `/app/backend/database`
4. Click **"Add"**

**Update `backend/database/connection.py`:**

```python
import os

DATABASE_PATH = os.path.join(
    os.environ.get("RAILWAY_VOLUME_MOUNT_PATH", "."),
    "ecologix.db"
)

# Fallback cho local dev
if not os.path.exists(os.path.dirname(DATABASE_PATH)):
    DATABASE_PATH = "backend/database/ecologix.db"
```

#### Bước 6: Get Backend URL

Sau khi deploy xong:
- Railway sẽ cấp URL: `https://ecologix-api.up.railway.app`
- Copy URL này để config Vercel

---

### PHẦN 2: Deploy Frontend Lên Vercel (3 phút)

#### Bước 1: Tạo Tài Khoản Vercel

1. Truy cập: https://vercel.com
2. Sign up with GitHub
3. Import project: `Yhucyor/EcoLogix-AI`

#### Bước 2: Configure Build

**Root Directory:** `frontend`

**Build Settings:**
```bash
# Build Command
npm run build

# Output Directory
dist

# Install Command
npm install
```

#### Bước 3: Environment Variables

**Settings → Environment Variables:**

```bash
VITE_API_URL=https://ecologix-api.up.railway.app
VITE_API_VERSION=v1
```

**Update `frontend/src/config.js` (tạo mới nếu chưa có):**

```javascript
export const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:3000';
export const API_VERSION = import.meta.env.VITE_API_VERSION || 'v1';

export const config = {
  apiUrl: `${API_BASE_URL}/api`,
  timeout: 30000,
};
```

**Update các API calls trong frontend:**

```javascript
// Trước:
fetch('/api/dashboard')

// Sau:
import { config } from './config';
fetch(`${config.apiUrl}/dashboard`)
```

#### Bước 4: Deploy

1. Click **"Deploy"**
2. Vercel build (1-2 phút)
3. URL: `https://ecologix-ai.vercel.app`

#### Bước 5: Update CORS trên Railway

Quay lại Railway → Variables:

```bash
CORS_ORIGINS=["https://ecologix-ai.vercel.app"]
```

Redeploy Railway service để apply CORS mới.

---

## 🔧 Cấu Hình Backend Serve ONLY API

### Update `backend/main.py`:

Vì frontend giờ ở Vercel, backend chỉ cần serve API:

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

app = FastAPI(title="EcoLogix AI API", version="2.1.0")

# CORS cho Vercel frontend
ALLOWED_ORIGINS = os.environ.get(
    "CORS_ORIGINS",
    "https://ecologix-ai.vercel.app,http://localhost:5173"
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Chỉ expose API routes (không serve static files nữa)
for router in (
    auth.router,
    dashboard.router,
    inventory.router,
    orders.router,
    vehicles.router,
    partners.router,
    analytics.router,
    ai.router,
    system.router,
):
    app.include_router(router)

@app.get("/api/health")
def health_check():
    return {"status": "healthy", "version": "2.1.0"}
```

**Remove static file serving** (không cần nữa):

```python
# XÓA NHỮNG DÒNG NÀY:
# app.mount("/assets", StaticFiles(...))
# app.mount("/components", StaticFiles(...))
# @app.get("/")
# def serve_webapp(): ...
```

---

## 📊 Monitoring & Logs

### Railway Logs:

```bash
# CLI
npm install -g @railway/cli
railway login
railway logs

# Dashboard
https://railway.app/project/YOUR_PROJECT_ID/logs
```

### Vercel Logs:

```bash
# CLI
npm install -g vercel
vercel login
vercel logs

# Dashboard
https://vercel.com/YOUR_PROJECT/logs
```

---

## 💰 Chi Phí Chi Tiết

### Railway Backend:

| Resource | Usage | Cost/Hour | Cost/Day | Cost/10 Days |
|----------|-------|-----------|----------|--------------|
| RAM (1GB) | 24h | $0.000463 | $0.0111 | $0.111 |
| CPU (0.1) | 24h | $0.000231 | $0.0006 | $0.006 |
| Storage (1GB) | 24h | $0.0001 | $0.0024 | $0.024 |
| **TOTAL** | - | - | **$0.014** | **$0.141** |

**→ $5 credit = 357 giờ = 14.9 ngày**

### Vercel Frontend:

| Resource | Limit | Cost |
|----------|-------|------|
| Bandwidth | 100GB/month | 🆓 Free |
| Builds | 100/month | 🆓 Free |
| Serverless Functions | 100GB-Hours | 🆓 Free |
| Domains | 1 | 🆓 Free |

**→ Hoàn toàn miễn phí!**

### Tổng Chi Phí:

| Thời Gian | Railway | Vercel | Total |
|-----------|---------|--------|-------|
| **10 ngày** | $0.14 (từ $5 credit) | $0 | **$0.14** |
| **1 tháng** | $0.42 (từ $5 credit) | $0 | **$0.42** |

**→ $5 credit dư thừa cho 10 ngày cuộc thi!** ✅

---

## ⚡ Performance Comparison

### Render Full-Stack vs Railway + Vercel:

| Metric | Render | Railway + Vercel | Winner |
|--------|--------|------------------|--------|
| **Frontend Speed** | Good (CDN) | ⚡ **Excellent** (Edge) | 🏆 Vercel |
| **Backend Speed** | Good | ⚡ **Excellent** | 🏆 Railway |
| **Cold Start** | ⚠️ 30s | ✅ No cold start | 🏆 Railway |
| **RAM** | 512MB | 🎯 **1GB** | 🏆 Railway |
| **Cost (10 days)** | 🆓 $0 | $0.14 | 🏆 Render |
| **Setup Complexity** | ⭐ Easy | ⭐⭐⭐ Medium | 🏆 Render |
| **Overall Performance** | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | 🏆 Railway + Vercel |

**Kết luận:**
- **Nếu ưu tiên PERFORMANCE:** Railway + Vercel 🏆
- **Nếu ưu tiên ĐƠN GIẢN & MIỄN PHÍ:** Render 🎯

---

## 🔄 Auto Deploy Workflow

### Railway Backend:

```
Git push → Railway detect → Build → Deploy (2-3 phút)
```

### Vercel Frontend:

```
Git push → Vercel detect → Build → Deploy (1-2 phút)
```

**Lưu ý:** Push code 1 lần → Cả 2 platform tự động deploy!

---

## 🐛 Troubleshooting

### ❌ CORS Error

**Triệu chứng:**
```
Access to fetch at 'https://ecologix-api.up.railway.app/api/...' 
from origin 'https://ecologix-ai.vercel.app' has been blocked by CORS
```

**Giải pháp:**

**Railway → Variables:**
```bash
CORS_ORIGINS=https://ecologix-ai.vercel.app
```

**Backend `main.py`:**
```python
allow_origins=["https://ecologix-ai.vercel.app"]
```

---

### ❌ API Calls Fail

**Triệu chứng:** Frontend không gọi được backend

**Giải pháp:**

**Vercel → Environment Variables:**
```bash
VITE_API_URL=https://ecologix-api.up.railway.app
```

**Redeploy Vercel** sau khi thay đổi env variables.

---

### ❌ Database Bị Mất

**Triệu chứng:** Mỗi lần deploy lại, data bị xóa

**Giải pháp:**

**Railway → Volumes:**
- Mount Path: `/app/backend/database`
- Persistent: ✅ Enabled

**Code:**
```python
DATABASE_PATH = "/app/backend/database/ecologix.db"
```

---

## 📋 Checklist Deploy

### Railway Backend:

- [ ] Tạo tài khoản Railway
- [ ] Connect GitHub repo
- [ ] Deploy backend
- [ ] Add environment variables
- [ ] Setup persistent volume
- [ ] Get Railway URL: `https://ecologix-api.up.railway.app`
- [ ] Test API: `/docs`

### Vercel Frontend:

- [ ] Tạo tài khoản Vercel
- [ ] Import repo (root: `frontend/`)
- [ ] Add environment variable: `VITE_API_URL`
- [ ] Deploy
- [ ] Get Vercel URL: `https://ecologix-ai.vercel.app`
- [ ] Test frontend → backend connection

### CORS Config:

- [ ] Update Railway CORS_ORIGINS với Vercel URL
- [ ] Redeploy Railway
- [ ] Test CORS: Mở frontend → gọi API

---

## 🎯 Final URLs

**Production URLs:**
- **Frontend:** `https://ecologix-ai.vercel.app`
- **Backend API:** `https://ecologix-api.up.railway.app`
- **API Docs:** `https://ecologix-api.up.railway.app/docs`
- **Health Check:** `https://ecologix-api.up.railway.app/api/health`

**Cho Ban Giám Khảo:**
```
🌿 EcoLogix-AI - AI-Powered Sustainable Logistics Platform

🔗 Live Demo: https://ecologix-ai.vercel.app
📚 API Docs: https://ecologix-api.up.railway.app/docs
🐙 GitHub: https://github.com/Yhucyor/EcoLogix-AI

👤 Login: admin / admin123
```

---

## 💡 Tips & Best Practices

### 1. Railway:
- ✅ Dùng 512MB RAM nếu muốn tiết kiệm (đủ cho demo)
- ✅ Enable persistent volume cho SQLite
- ✅ Set health check: `/api/health`

### 2. Vercel:
- ✅ Root directory: `frontend/`
- ✅ Output directory: `dist`
- ✅ Set `VITE_API_URL` environment variable

### 3. CORS:
- ✅ Thêm Vercel domain vào Railway CORS
- ✅ Test thoroughly sau mỗi deploy

### 4. Monitoring:
- ✅ Check Railway logs cho backend errors
- ✅ Check Vercel logs cho frontend errors
- ✅ Setup alerts nếu cần

---

## 🎉 Kết Luận

### ✅ Railway + Vercel = Combo Hoàn Hảo!

**Lý do:**
- ⚡ **Performance cực cao** (Edge CDN + No cold start)
- 💰 **Chi phí thấp** ($0.14 cho 10 ngày)
- 🚀 **Dễ scale** khi cần nâng cấp
- 🔧 **Dễ maintain** (auto deploy)

**Đủ 10 ngày?**
- ✅ **DƯ THỪA!** $5 credit → 15-25 ngày (tùy RAM)

**So với Render?**
- Render: Đơn giản hơn, miễn phí, nhưng cold start
- Railway + Vercel: Nhanh hơn, không cold start, $0.14

**Khuyến nghị:**
- **Demo ngắn hạn (10 ngày):** Railway + Vercel 🏆
- **Demo dài hạn (1-3 tháng):** Render (vì free)

---

**Happy Deploying! 🚂⚡**

---

*Created by: Kiro AI Assistant*  
*Last Updated: 2026-01-10*
