# 🚀 Hướng Dẫn Deploy EcoLogix-AI Lên Render.com (5 Phút)

## 🎯 Mục Tiêu
Deploy full-stack EcoLogix-AI (FastAPI + React) lên Render.com **MIỄN PHÍ** cho cuộc thi AI in Economics 2026.

**Thời gian:** 5-10 phút  
**Chi phí:** $0 (Free tier)  
**Kết quả:** `https://ecologix-ai.onrender.com` (hoặc tên bạn chọn)

---

## 📋 Yêu Cầu Trước Khi Deploy

- [x] Tài khoản GitHub với repo EcoLogix-AI
- [x] Code đã push lên `main` branch
- [x] Backend + Frontend chạy được local
- [ ] Tài khoản Render.com (sẽ tạo ở bước 1)

---

## 🔧 Bước 1: Chuẩn Bị File Deploy

### 1.1. Tạo File `render.yaml`

Tạo file này ở thư mục gốc dự án:

```yaml
services:
  - type: web
    name: ecologix-ai
    runtime: python
    region: singapore
    plan: free
    branch: main
    buildCommand: |
      pip install --upgrade pip
      pip install -r requirements.txt
      cd frontend && npm install && npm run build
    startCommand: python run.py
    healthCheckPath: /
    autoDeploy: true
    envVars:
      - key: PORT
        value: 3000
      - key: PYTHON_VERSION
        value: 3.12.0
      - key: TI_DB_ENABLED
        value: false
      - key: ECOLOGIX_SECRET_KEY
        generateValue: true
    disk:
      name: ecologix-data
      mountPath: /app/backend/database
      sizeGB: 1
```

### 1.2. Cập Nhật `.gitignore` (Nếu Chưa Có)

```gitignore
# Python
__pycache__/
*.py[cod]
.venv/
venv/

# Node
node_modules/
frontend/dist/
frontend/.vite/

# Database (local only)
*.db-journal
*.db-wal
*.db-shm

# Env
.env
.env.local

# IDE
.vscode/
.idea/
```

### 1.3. Commit & Push

```bash
git add render.yaml .gitignore
git commit -m "chore: add Render deployment config"
git push origin main
```

---

## 🌐 Bước 2: Tạo Tài Khoản Render

### 2.1. Sign Up
1. Truy cập: https://render.com
2. Click **"Get Started"**
3. Chọn **"Sign Up with GitHub"**
4. Authorize Render truy cập GitHub

### 2.2. Grant Access
- Chọn **"Only select repositories"**
- Chọn `Yhucyor/EcoLogix-AI`
- Click **"Install"**

---

## 🚀 Bước 3: Deploy Web Service

### 3.1. Create Web Service
1. Dashboard → Click **"New +"** → **"Web Service"**
2. Connect repository: `Yhucyor/EcoLogix-AI`
3. Click **"Connect"**

### 3.2. Configure Service

**Basic Settings:**
- **Name:** `ecologix-ai` (hoặc tên bạn muốn)
- **Region:** `Singapore` (gần Việt Nam nhất)
- **Branch:** `main`
- **Runtime:** `Python 3` (auto-detect)

**Build & Deploy:**
- **Build Command:** 
  ```bash
  pip install --upgrade pip && pip install -r requirements.txt && cd frontend && npm install && npm run build
  ```
- **Start Command:** 
  ```bash
  python run.py
  ```

**Instance Type:**
- **Plan:** `Free` (512 MB RAM, shared CPU)

### 3.3. Environment Variables

Click **"Advanced"** → **"Add Environment Variable"**:

| Key | Value |
|-----|-------|
| `PORT` | `3000` |
| `PYTHON_VERSION` | `3.12.0` |
| `TI_DB_ENABLED` | `false` |
| `ECOLOGIX_SECRET_KEY` | `your-random-secret-key-here` |

**Tạo SECRET_KEY random:**
```bash
# Chạy trong terminal
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

### 3.4. Persistent Disk (Cho SQLite)

**Scroll xuống "Disks":**
1. Click **"Add Disk"**
2. **Name:** `ecologix-data`
3. **Mount Path:** `/app/backend/database`
4. **Size:** `1 GB` (free)
5. Click **"Save"**

### 3.5. Deploy

1. Click **"Create Web Service"**
2. Render sẽ bắt đầu build (5-10 phút)
3. Xem logs real-time trong dashboard

---

## 📊 Bước 4: Theo Dõi Build

### 4.1. Build Logs

Bạn sẽ thấy logs như sau:

```
==> Cloning from https://github.com/Yhucyor/EcoLogix-AI...
==> Checking out commit c7e1234 in branch main
==> Running build command 'pip install -r requirements.txt...'
==> Collecting fastapi>=0.115.0
==> Installing collected packages: fastapi, uvicorn...
==> Successfully installed 42 packages
==> Building frontend...
==> npm install
==> npm run build
==> dist generated successfully
==> Build complete!
==> Starting service with 'python run.py'
==> Server is running on http://0.0.0.0:3000
==> Your service is live at https://ecologix-ai.onrender.com
```

### 4.2. Kiểm Tra Status

**Trong Dashboard:**
- **Status:** `Live` (màu xanh) ✅
- **Health Check:** Passing ✅
- **Last Deploy:** Just now
- **Build Time:** ~5-8 phút

---

## ✅ Bước 5: Kiểm Tra Deployment

### 5.1. Truy Cập URL

Mở trình duyệt:
```
https://ecologix-ai.onrender.com
```
(hoặc URL được Render tạo cho bạn)

### 5.2. Test Các Endpoint

**Frontend:**
```
✅ https://ecologix-ai.onrender.com
✅ https://ecologix-ai.onrender.com/dashboard
✅ https://ecologix-ai.onrender.com/inventory
```

**Backend API:**
```
✅ https://ecologix-ai.onrender.com/api/health
✅ https://ecologix-ai.onrender.com/docs (Swagger UI)
```

### 5.3. Test Login

1. Truy cập: `https://ecologix-ai.onrender.com/login`
2. Login với:
   - Username: `admin`
   - Password: `admin123`
3. Xác nhận dashboard hiển thị đúng

### 5.4. Test API

```bash
# Health check
curl https://ecologix-ai.onrender.com/api/health

# Response:
# {"status": "healthy", "version": "2.1.0"}
```

---

## 🔧 Bước 6: Cấu Hình Nâng Cao (Optional)

### 6.1. Custom Domain

**Nếu bạn có domain riêng:**

1. Dashboard → **Settings** → **Custom Domains**
2. Click **"Add Custom Domain"**
3. Nhập: `ecologix.yourdomain.com`
4. Configure DNS:
   ```
   Type: CNAME
   Name: ecologix
   Value: ecologix-ai.onrender.com
   ```
5. Đợi DNS propagate (5-30 phút)
6. Render tự động provision SSL certificate

### 6.2. Auto Deploy từ GitHub

**Mặc định đã bật, nhưng có thể tắt/bật:**

1. Dashboard → **Settings**
2. **Auto-Deploy:** `Enabled` ✅
3. **Branch:** `main`

**Từ giờ, mỗi lần push code:**
```bash
git push origin main
# → Render tự động deploy
```

### 6.3. Notifications

**Setup alerts qua Email/Slack:**

1. Dashboard → **Settings** → **Notifications**
2. Add email: `your-email@example.com`
3. Enable:
   - ✅ Deploy started
   - ✅ Deploy succeeded
   - ✅ Deploy failed
   - ✅ Service down

### 6.4. Environment Variables (Thêm)

**Nếu cần thêm biến môi trường:**

1. Dashboard → **Environment**
2. Click **"Add Environment Variable"**
3. Ví dụ:
   ```
   OPENWEATHER_API_KEY=your-api-key
   SMTP_HOST=smtp.gmail.com
   ```
4. Click **"Save Changes"**
5. Service sẽ tự động restart

---

## 🐛 Troubleshooting (Khắc Phục Lỗi)

### ❌ Build Failed: "Module not found"

**Nguyên nhân:** Thiếu dependency

**Giải pháp:**
```bash
# Thêm vào requirements.txt
echo "missing-package==1.0.0" >> requirements.txt
git add requirements.txt
git commit -m "fix: add missing dependency"
git push origin main
```

---

### ❌ Service Crashed: "Port already in use"

**Nguyên nhân:** Render set PORT tự động, không phải 3000

**Giải pháp:**
```python
# run.py
import os
port = int(os.environ.get("PORT", "3000"))  # Render set $PORT
uvicorn.run("backend.main:app", host="0.0.0.0", port=port)
```

---

### ❌ 502 Bad Gateway

**Nguyên nhân:** Service không start được

**Kiểm tra:**
1. Dashboard → **Logs**
2. Xem error message
3. Fix code → push lại

---

### ❌ Cold Start Slow (30s)

**Nguyên nhân:** Free tier spin down sau 15 phút không dùng

**Giải pháp:**
- **Option 1:** Chấp nhận (miễn phí)
- **Option 2:** Nâng lên Starter plan ($7/tháng)
- **Option 3:** Dùng cron job ping mỗi 10 phút:
  ```yaml
  # render.yaml - thêm cron job
  services:
    - type: cron
      name: keep-alive
      schedule: "*/10 * * * *"
      command: "curl https://ecologix-ai.onrender.com"
  ```

---

### ❌ Database Bị Mất Sau Mỗi Deploy

**Nguyên nhân:** Chưa mount persistent disk

**Giải pháp:**
1. Dashboard → **Disks**
2. Add disk: `/app/backend/database`
3. Update `connection.py`:
   ```python
   DATABASE_PATH = "/app/backend/database/ecologix.db"
   ```

---

## 📊 Giám Sát & Maintenance

### Xem Logs Real-time

**Dashboard:**
```
Dashboard → Logs
```

**Hoặc dùng CLI:**
```bash
# Cài đặt Render CLI
npm install -g @render/cli

# Login
render login

# Xem logs
render logs ecologix-ai
```

---

### Metrics

**Dashboard → Metrics:**
- CPU Usage
- Memory Usage
- Request count
- Response time
- Bandwidth

---

### Scaling (Nếu Cần Nâng Cấp)

**Dashboard → Settings → Instance Type:**

| Plan | RAM | CPU | Price |
|------|-----|-----|-------|
| Free | 512MB | Shared | $0 |
| **Starter** | 1GB | Shared | $7/month |
| Standard | 2GB | 1 CPU | $15/month |
| Pro | 4GB | 2 CPU | $30/month |

---

## 🎯 Checklist Hoàn Thành

- [ ] ✅ Tạo `render.yaml`
- [ ] ✅ Push code lên GitHub
- [ ] ✅ Tạo tài khoản Render
- [ ] ✅ Connect repository
- [ ] ✅ Configure environment variables
- [ ] ✅ Setup persistent disk
- [ ] ✅ Deploy service
- [ ] ✅ Test frontend: `https://ecologix-ai.onrender.com`
- [ ] ✅ Test backend API: `/docs`
- [ ] ✅ Test login với admin/admin123
- [ ] ✅ Setup notifications (optional)
- [ ] ✅ Configure custom domain (optional)

---

## 📝 URL Quan Trọng

**Production URLs:**
- **Frontend:** `https://ecologix-ai.onrender.com`
- **API Docs:** `https://ecologix-ai.onrender.com/docs`
- **Health Check:** `https://ecologix-ai.onrender.com/api/health`

**Dashboard:**
- **Render Dashboard:** https://dashboard.render.com
- **Service Logs:** https://dashboard.render.com/web/YOUR_SERVICE_ID/logs

**Docs:**
- **Render Docs:** https://render.com/docs
- **Python Guide:** https://render.com/docs/deploy-fastapi

---

## 🚀 Auto Deploy Workflow

**Từ giờ, workflow của bạn:**

```bash
# 1. Làm việc local
git checkout -b feature/new-feature
# ... code ...

# 2. Test local
python run.py
# http://localhost:3000 ✅

# 3. Commit & push
git add .
git commit -m "feat: add new feature"
git push origin feature/new-feature

# 4. Merge vào main
git checkout main
git merge feature/new-feature
git push origin main

# 5. Render tự động deploy (5-8 phút)
# → Check https://ecologix-ai.onrender.com ✅
```

---

## 💡 Tips & Best Practices

### 1. Environment Variables
- ❌ Không commit secret keys vào code
- ✅ Dùng Environment Variables trên Render

### 2. Database
- ✅ Dùng persistent disk cho SQLite
- ✅ Hoặc nâng cấp PostgreSQL (free tier)

### 3. Monitoring
- ✅ Bật email notifications
- ✅ Check logs thường xuyên
- ✅ Setup health check endpoint

### 4. Performance
- ✅ Enable gzip compression (FastAPI default)
- ✅ Cache static files
- ✅ Optimize frontend build

### 5. Security
- ✅ Dùng HTTPS (Render default)
- ✅ Set strong SECRET_KEY
- ✅ Disable debug mode in production

---

## 🎉 Hoàn Thành!

**Chúc mừng! Dự án EcoLogix-AI của bạn đã live! 🚀**

**URL:** `https://ecologix-ai.onrender.com`

**Chia sẻ với ban giám khảo cuộc thi:**
```
🌿 EcoLogix-AI - AI-Powered Sustainable Logistics Platform
🔗 Live Demo: https://ecologix-ai.onrender.com
📚 GitHub: https://github.com/Yhucyor/EcoLogix-AI
👤 Login: admin / admin123
```

---

## 📞 Support

**Nếu gặp vấn đề:**
1. Check logs: Dashboard → Logs
2. Xem troubleshooting section ở trên
3. Render Community: https://community.render.com
4. Render Support: support@render.com

---

**Happy Deploying! 🎊**

---

*Last Updated: 2026-01-10*  
*Author: Kiro AI Assistant*
