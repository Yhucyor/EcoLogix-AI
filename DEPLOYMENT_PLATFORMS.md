# 🚀 Hướng Dẫn Deploy EcoLogix-AI - So Sánh Các Nền Tảng

## 📊 Phân Tích Yêu Cầu Dự Án

### Tech Stack Hiện Tại:
- **Backend:** FastAPI (Python 3.12) + SQLite
- **Frontend:** React 18 + Vite (SPA)
- **ML Models:** LightGBM (pickle files)
- **Database:** SQLite (188 KB) - có thể nâng cấp MySQL/PostgreSQL
- **Static Files:** 1,907 files (Python, JSX, JSON)
- **Port:** Backend 3000, Frontend 5173

### Yêu Cầu Deploy:
1. ✅ Hỗ trợ Python 3.12
2. ✅ Serve cả Backend API + Frontend SPA
3. ✅ Persistent storage cho SQLite database
4. ✅ Đủ RAM để chạy LightGBM models (~500MB)
5. ✅ HTTPS và custom domain
6. ✅ Chi phí thấp (Free tier hoặc <$10/tháng)
7. ✅ Phù hợp cho cuộc thi/demo

---

## 🏆 TOP 5 NỀN TẢNG KHUYÊN DÙNG

### 1. ⭐ **Render.com** (KHUYÊN DÙNG NHẤT)

**Điểm Mạnh:**
- ✅ **Free tier:** 750 giờ/tháng (đủ cho demo)
- ✅ **Zero config:** Auto-detect FastAPI
- ✅ **Build tự động:** Git push → auto deploy
- ✅ **HTTPS miễn phí:** SSL certificates
- ✅ **Custom domain:** Free subdomain `.onrender.com`
- ✅ **Persistent disk:** 1GB free (đủ cho SQLite)
- ✅ **Logs:** Real-time logging

**Điểm Yếu:**
- ⚠️ Free tier spin down sau 15 phút không dùng (cold start ~30s)
- ⚠️ RAM 512MB (hơi hạn chế cho LightGBM)

**Chi Phí:**
- 🆓 **Free:** $0/tháng (đủ cho demo)
- 💰 **Starter:** $7/tháng (1GB RAM, no cold start)

**Cách Deploy:**
```yaml
# render.yaml
services:
  - type: web
    name: ecologix-ai
    env: python
    buildCommand: "pip install -r requirements.txt && cd frontend && npm install && npm run build"
    startCommand: "python run.py"
    envVars:
      - key: PORT
        value: 3000
      - key: PYTHON_VERSION
        value: 3.12.0
```

**Link:** https://render.com

---

### 2. 🔷 **Railway.app**

**Điểm Mạnh:**
- ✅ **$5 credit miễn phí mỗi tháng**
- ✅ **Easy setup:** Connect GitHub → Deploy
- ✅ **Persistent volumes:** Lưu trữ SQLite
- ✅ **Environment variables:** Quản lý dễ dàng
- ✅ **1GB RAM free tier**
- ✅ **Custom domains:** Free

**Điểm Yếu:**
- ⚠️ Hết $5 credit → phải trả thêm
- ⚠️ $5/tháng ~ 100 giờ uptime (ít hơn Render)

**Chi Phí:**
- 🆓 **Free:** $5 credit/tháng (~100 giờ)
- 💰 **Pay-as-you-go:** $0.000231/GB-hour

**Cách Deploy:**
```toml
# railway.toml
[build]
builder = "NIXPACKS"

[deploy]
startCommand = "python run.py"
healthcheckPath = "/api/health"
```

**Link:** https://railway.app

---

### 3. ☁️ **Vercel + Render (Hybrid)**

**Mô hình:**
- **Frontend (React):** Deploy trên Vercel (miễn phí, CDN toàn cầu)
- **Backend (FastAPI):** Deploy trên Render (miễn phí)

**Điểm Mạnh:**
- ✅ **Frontend cực nhanh:** Edge CDN toàn cầu
- ✅ **Unlimited bandwidth:** Vercel không giới hạn
- ✅ **Auto SSL:** Cả 2 platform đều có
- ✅ **Tách biệt:** Frontend không bị ảnh hưởng khi backend restart

**Điểm Yếu:**
- ⚠️ Phải config CORS giữa 2 domains
- ⚠️ Phức tạp hơn single deployment

**Chi Phí:**
- 🆓 **Vercel Free:** Unlimited (hobby projects)
- 🆓 **Render Free:** 750 giờ/tháng

**Cách Deploy:**

**Frontend (Vercel):**
```bash
cd frontend
npm run build
vercel --prod
```

**Backend (Render):**
```yaml
# render.yaml (chỉ backend)
services:
  - type: web
    name: ecologix-api
    env: python
    startCommand: "uvicorn backend.main:app --host 0.0.0.0 --port $PORT"
```

**Link:** https://vercel.com + https://render.com

---

### 4. 🐳 **Fly.io**

**Điểm Mạnh:**
- ✅ **Global edge:** Deploy gần user (Việt Nam: Singapore region)
- ✅ **Persistent volumes:** 3GB miễn phí
- ✅ **256MB RAM free tier**
- ✅ **Docker-based:** Flexible deployment
- ✅ **HTTPS & IPv6:** Mặc định

**Điểm Yếu:**
- ⚠️ 256MB RAM (rất hạn chế)
- ⚠️ Phải viết Dockerfile

**Chi Phí:**
- 🆓 **Free:** 3 shared-cpu-1x VMs (256MB RAM)
- 💰 **Paid:** $1.94/tháng (1GB RAM)

**Cách Deploy:**
```dockerfile
# Dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
RUN cd frontend && npm install && npm run build
CMD ["python", "run.py"]
```

```bash
fly launch
fly deploy
```

**Link:** https://fly.io

---

### 5. 💚 **Heroku** (Có phí)

**Điểm Mạnh:**
- ✅ **Mature platform:** Ổn định, nhiều tài liệu
- ✅ **Add-ons:** PostgreSQL, Redis dễ dàng
- ✅ **CLI mạnh mẽ:** Heroku CLI
- ✅ **Logging & monitoring:** Built-in

**Điểm Yếu:**
- ❌ **Không còn free tier** (từ 2022)
- ❌ **$7/tháng tối thiểu**

**Chi Phí:**
- 💰 **Eco Dynos:** $5/tháng (512MB RAM)
- 💰 **Basic:** $7/tháng (512MB RAM, no sleep)

**Cách Deploy:**
```bash
heroku create ecologix-ai
git push heroku main
```

**Link:** https://heroku.com

---

## 📊 Bảng So Sánh Tổng Quan

| Nền Tảng | Free Tier | RAM | Persistent Storage | Cold Start | Độ Khó | Khuyên Dùng |
|----------|-----------|-----|-------------------|------------|---------|-------------|
| **Render** | ✅ 750h/month | 512MB | ✅ 1GB | ⚠️ 30s | ⭐ Dễ | 🏆 **NHẤT** |
| **Railway** | ✅ $5 credit | 1GB | ✅ Yes | ❌ No | ⭐ Dễ | 🥈 Tốt |
| **Vercel + Render** | ✅ Unlimited + 750h | 512MB | ✅ 1GB | ⚠️ 30s (backend) | ⭐⭐ Trung bình | 🥉 Nhanh nhất |
| **Fly.io** | ✅ 3 VMs | 256MB | ✅ 3GB | ❌ No | ⭐⭐⭐ Khó | 🌍 Global |
| **Heroku** | ❌ No | 512MB | ✅ Add-on | ❌ No ($7) | ⭐ Dễ | 💰 Có phí |
| **AWS EC2** | ✅ 750h (1 năm) | 1GB | ✅ 30GB | ❌ No | ⭐⭐⭐⭐⭐ Rất khó | 🏢 Doanh nghiệp |
| **Google Cloud Run** | ✅ 2M requests | 512MB | ⚠️ Stateless | ⚠️ Cold start | ⭐⭐⭐ Khó | ☁️ Serverless |
| **Azure App Service** | ❌ No | 1.75GB | ✅ Yes | ❌ No | ⭐⭐⭐ Khó | 🏢 Doanh nghiệp |

---

## 🎯 Khuyến Nghị Theo Mục Đích

### 🏆 Cho Cuộc Thi / Demo (AI in Economics 2026):
**→ RENDER.COM** (Miễn phí, dễ dùng, đủ tính năng)

**Lý do:**
- ✅ Miễn phí hoàn toàn (750 giờ/tháng = 24/7)
- ✅ Setup cực nhanh (5 phút)
- ✅ HTTPS + custom domain
- ✅ Persistent SQLite
- ✅ Auto deploy từ GitHub
- ✅ Logs & monitoring
- ⚠️ Cold start 30s chấp nhận được cho demo

---

### 🚀 Cho Production / Startup:
**→ RAILWAY.APP hoặc VERCEL + RENDER**

**Lý do:**
- ✅ Railway: $5 credit → ~100 giờ uptime, nâng cấp dễ
- ✅ Vercel + Render: Frontend cực nhanh (CDN), backend ổn định
- ✅ Scalable khi cần

---

### 🌍 Cho Global Audience:
**→ FLY.IO** (nhiều regions gần user)

**Lý do:**
- ✅ Singapore region (gần Việt Nam)
- ✅ No cold start
- ✅ Edge deployment

---

### 🏢 Cho Doanh Nghiệp / Long-term:
**→ AWS EC2 + RDS hoặc GOOGLE CLOUD RUN**

**Lý do:**
- ✅ Scalability cao
- ✅ Full control
- ✅ Nhiều services (database, storage, CDN)
- ⚠️ Phức tạp, cần DevOps

---

## 📝 Hướng Dẫn Deploy Chi Tiết: Render.com

### Bước 1: Chuẩn Bị Dự Án

**1.1. Tạo file `render.yaml`:**
```yaml
services:
  # Backend + Frontend (unified)
  - type: web
    name: ecologix-ai
    env: python
    region: singapore
    plan: free
    buildCommand: |
      pip install -r requirements.txt
      cd frontend && npm install && npm run build
    startCommand: python run.py
    healthCheckPath: /api/health
    envVars:
      - key: PORT
        value: 3000
      - key: PYTHON_VERSION
        value: 3.12.0
      - key: TI_DB_ENABLED
        value: false
    disk:
      name: ecologix-data
      mountPath: /app/data
      sizeGB: 1

databases:
  # (Optional) PostgreSQL nếu muốn nâng cấp từ SQLite
  # - name: ecologix-db
  #   databaseName: ecologix
  #   user: ecologix_user
  #   plan: free
```

**1.2. Cập nhật `run.py` để serve static frontend:**
```python
# run.py (đã có sẵn trong project)
import os
import uvicorn

def main():
    host = os.environ.get("HOST", "0.0.0.0")
    port = int(os.environ.get("PORT", "3000"))
    
    # Backend serve cả frontend SPA
    uvicorn.run("backend.main:app", host=host, port=port, log_level="info")

if __name__ == "__main__":
    main()
```

**1.3. Đảm bảo frontend build output được serve:**
```python
# backend/main.py (đã có sẵn)
from fastapi.staticfiles import StaticFiles

# Serve frontend static files
app.mount("/assets", StaticFiles(directory="frontend/assets"), name="assets")
```

---

### Bước 2: Deploy Lên Render

**2.1. Tạo tài khoản:**
- Truy cập: https://render.com
- Sign up with GitHub

**2.2. Connect Repository:**
- Dashboard → New → Web Service
- Connect GitHub repo: `Yhucyor/EcoLogix-AI`
- Branch: `main`

**2.3. Configure:**
- **Name:** `ecologix-ai`
- **Region:** Singapore (gần Việt Nam nhất)
- **Branch:** `main`
- **Build Command:** (auto-detect từ `render.yaml`)
- **Start Command:** `python run.py`

**2.4. Environment Variables:**
```
PORT=3000
PYTHON_VERSION=3.12.0
TI_DB_ENABLED=false
ECOLOGIX_SECRET_KEY=your-secret-key-production
```

**2.5. Deploy:**
- Click "Create Web Service"
- Đợi 5-10 phút build
- URL: `https://ecologix-ai.onrender.com`

---

### Bước 3: Persistent Storage (SQLite)

**3.1. Tạo Disk:**
- Dashboard → Service → Environment
- Add Disk:
  - Name: `ecologix-data`
  - Mount Path: `/app/data`
  - Size: 1GB

**3.2. Cập nhật database path:**
```python
# backend/database/connection.py
import os

DATABASE_PATH = os.environ.get(
    "DATABASE_PATH", 
    "/app/data/ecologix.db"  # Persistent path
)
```

---

### Bước 4: Custom Domain (Optional)

**4.1. Thêm domain:**
- Dashboard → Settings → Custom Domains
- Add: `ecologix-ai.yourdomain.com`

**4.2. Configure DNS:**
```
Type: CNAME
Name: ecologix-ai
Value: ecologix-ai.onrender.com
```

**4.3. Enable HTTPS:**
- Render tự động provision SSL certificate (Let's Encrypt)

---

### Bước 5: Monitoring & Logs

**5.1. Xem logs real-time:**
```bash
# Dashboard → Logs
# Hoặc dùng Render CLI
render logs -f
```

**5.2. Health checks:**
- Render tự động ping `/api/health` mỗi 5 phút
- Nếu fail → auto restart

**5.3. Alerts:**
- Settings → Notifications
- Email/Slack alerts khi service down

---

## 🔄 CI/CD Tự Động

### Auto Deploy từ GitHub:

**1. Mỗi lần push lên `main`:**
```bash
git add .
git commit -m "feat: add new feature"
git push origin main
```

**2. Render tự động:**
- Detect changes
- Pull code
- Run build command
- Deploy new version
- Zero downtime (blue-green deployment)

**3. Rollback nếu cần:**
- Dashboard → Deploys
- Click "Rollback" về version trước

---

## 💰 Ước Tính Chi Phí

### Render.com (Khuyên dùng):

| Tier | RAM | Storage | Bandwidth | Cold Start | Giá |
|------|-----|---------|-----------|------------|-----|
| **Free** | 512MB | 1GB | Unlimited | ✅ 30s | 🆓 $0 |
| **Starter** | 1GB | 10GB | Unlimited | ❌ No | $7/tháng |
| **Standard** | 2GB | 20GB | Unlimited | ❌ No | $15/tháng |

**Cho cuộc thi:** Dùng **Free tier** (đủ cho demo)  
**Sau cuộc thi:** Nâng lên **Starter $7/tháng** (nếu muốn dùng lâu dài)

---

### Railway.app:

| Tier | Credit/Tháng | RAM | Storage | Giá |
|------|-------------|-----|---------|-----|
| **Free** | $5 | 1GB | 100GB | 🆓 $0 |
| **Developer** | $10 | 8GB | 100GB | $10/tháng |
| **Team** | $20 | 32GB | 100GB | $20/tháng |

**Cho cuộc thi:** Dùng **Free $5 credit** (~100 giờ uptime)

---

## 🛠️ Nâng Cấp Database (Nếu Cần)

### Từ SQLite → PostgreSQL:

**1. Trên Render:**
- New → PostgreSQL
- Plan: Free (1GB storage)

**2. Update `backend/database/connection.py`:**
```python
import os
from sqlalchemy import create_engine

DATABASE_URL = os.environ.get(
    "DATABASE_URL",  # Render tự động set
    "sqlite:///./ecologix.db"
)

engine = create_engine(DATABASE_URL)
```

**3. Environment variable:**
```
DATABASE_URL=postgresql://user:pass@hostname:5432/ecologix
```

**4. Migrate data:**
```bash
# Export SQLite
sqlite3 ecologix.db .dump > dump.sql

# Import PostgreSQL
psql $DATABASE_URL < dump.sql
```

---

## 📚 Tài Liệu Tham Khảo

### Render.com:
- Docs: https://render.com/docs
- Python Guide: https://render.com/docs/deploy-fastapi
- Persistent Disks: https://render.com/docs/disks

### Railway.app:
- Docs: https://docs.railway.app
- Python: https://docs.railway.app/guides/python

### Vercel:
- Docs: https://vercel.com/docs
- React Deploy: https://vercel.com/docs/frameworks/vite

---

## ✅ Checklist Deploy

- [ ] Tạo tài khoản Render/Railway
- [ ] Connect GitHub repository
- [ ] Thêm `render.yaml` hoặc `railway.toml`
- [ ] Configure environment variables
- [ ] Setup persistent disk (cho SQLite)
- [ ] Deploy và test
- [ ] Configure custom domain (optional)
- [ ] Setup monitoring & alerts
- [ ] Test cold start behavior
- [ ] Document deployment URL

---

## 🎯 Kết Luận

**Khuyến nghị cho EcoLogix-AI:**

### 🏆 Top Choice: **RENDER.COM**
- ✅ Free tier đủ dùng cho cuộc thi
- ✅ Setup nhanh nhất (5 phút)
- ✅ Auto deploy từ GitHub
- ✅ Persistent storage cho SQLite
- ✅ HTTPS miễn phí
- ⚠️ Cold start 30s (chấp nhận được)

**URL Demo:** `https://ecologix-ai.onrender.com`

---

### 🥈 Alternative: **RAILWAY.APP**
- ✅ $5 credit miễn phí
- ✅ 1GB RAM (nhiều hơn Render)
- ✅ No cold start với credit
- ⚠️ Hết credit sau ~100 giờ

---

### 🥉 Pro Setup: **VERCEL (Frontend) + RENDER (Backend)**
- ✅ Frontend cực nhanh (Edge CDN)
- ✅ Backend ổn định
- ⚠️ Phức tạp hơn setup

---

**Hãy chọn Render.com để deploy nhanh cho cuộc thi! 🚀**

---

*Last Updated: 2026-01-10*  
*Author: Kiro AI Assistant*
