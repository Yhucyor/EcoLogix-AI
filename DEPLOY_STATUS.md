# 🚀 Deployment Status

## 📊 Current Deployment

| Component | Platform | Status | URL | Auto-Deploy |
|-----------|----------|--------|-----|-------------|
| **Backend API** | Railway | ✅ Live | [lively-celebration-production-4095ca78.up.railway.app](https://lively-celebration-production-4095ca78.up.railway.app/docs) | ✅ Enabled |
| **Frontend** | Vercel | ✅ Live | [ecologix-ai-webapp.vercel.app](https://ecologix-ai-webapp.vercel.app) | ✅ Enabled |
| **Database** | TiDB Cloud | ✅ Connected | gateway01.ap-northeast-1.prod.aws.tidbcloud.com | N/A |

---

## 🔄 Auto-Deploy Workflow

### **Git Push → Auto Deploy**

```bash
git add .
git commit -m "feature: add new functionality"
git push origin main
```

**Triggers:**
1. ✅ **Railway** auto-builds backend (~3-4 minutes)
2. ✅ **Vercel** auto-builds frontend (~2-3 minutes)

---

## 📋 Deployment History

| Date | Commit | Backend | Frontend | Notes |
|------|--------|---------|----------|-------|
| 2026-11-27 | fa6ba22 | ✅ Deployed | ✅ Deployed | Added vite.config.js |
| 2026-11-27 | d723d39 | ✅ Deployed | ✅ Deployed | Fixed window.ECOLOGIX_API_URL |
| 2026-11-27 | c56c266 | ✅ Deployed | ✅ Deployed | Fixed API_BASE_URL in common.jsx |
| 2026-11-27 | 08fcdb6 | ✅ Deployed | N/A | Fixed Dockerfile requirements path |

---

## 🛠️ Manual Deploy (If Needed)

### **Railway (Backend):**
1. Go to: https://railway.app
2. Click project → "lively-celebration"
3. Deployments → Click ⋯ → "Redeploy"

### **Vercel (Frontend):**
1. Go to: https://vercel.com
2. Click project → "ecologix-ai-webapp"
3. Deployments → Click ⋯ → "Redeploy"

---

## 📊 Cost Tracking

| Service | Plan | Cost | Credit Remaining |
|---------|------|------|------------------|
| **Railway** | Trial | $5 credit | ~15-25 days left |
| **Vercel** | Hobby | Free | Unlimited |
| **TiDB Cloud** | Serverless | Free tier | 5GB storage |

**Total Monthly Cost:** ~$0 (using free tiers and trial credits)

---

## 🔧 Environment Variables

### **Railway Backend:**
```env
TI_DB_ENABLED=true
TIDB_HOST=gateway01.ap-northeast-1.prod.aws.tidbcloud.com
TIDB_PORT=4000
TIDB_USER=21GdZUnqxxxANRE.root
TIDB_PASSWORD=************
TIDB_DATABASE=ecologix
PORT=3000
ECOLOGIX_SECRET_KEY=************
ECOLOGIX_CORS_ORIGINS=*
```

### **Vercel Frontend:**
```env
VITE_API_URL=https://lively-celebration-production-4095ca78.up.railway.app
```

---

## ✅ Health Checks

### **Backend API:**
```bash
curl https://lively-celebration-production-4095ca78.up.railway.app/api/health
```

**Expected:**
```json
{
  "status": "healthy",
  "database": "connected"
}
```

### **Frontend:**
```bash
curl -I https://ecologix-ai-webapp.vercel.app
```

**Expected:** `200 OK`

---

## 🎯 Next Steps

1. ✅ Auto-deploy enabled on both platforms
2. ⏳ Waiting for current deployment to complete
3. 🧪 Test login: admin@ecologix.com / admin123
4. 📊 Monitor logs and performance

---

**Last Updated:** 2026-11-27 21:50 GMT+7
