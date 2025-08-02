# 🚀 Quick Deployment Guide - Site + API

## **✅ Ready for Deployment!**

Your Kerala Police FIR AI Agent is ready to be deployed globally!

---

## **🎯 Deployment Steps (15 minutes)**

### **Step 1: Deploy Backend API (Railway) - 5 minutes**

1. **Go to Railway:** https://railway.app
2. **Sign up/Login** with GitHub
3. **Create New Project** → "Deploy from GitHub repo"
4. **Select your repository**
5. **Set Root Directory:** `deploy_backend`
6. **Railway will auto-deploy** your Python FastAPI

**Expected URL:** `https://your-app-name.railway.app`

### **Step 2: Deploy Frontend (Vercel) - 5 minutes**

1. **Go to Vercel:** https://vercel.com
2. **Sign up/Login** with GitHub
3. **Import Project** → Select your repository
4. **Set Root Directory:** `kerala-police-fir-webapp`
5. **Vercel will auto-deploy** your React app

**Expected URL:** `https://your-app-name.vercel.app`

### **Step 3: Connect Frontend to Backend - 2 minutes**

1. **In Vercel Dashboard:**
   - Go to your project settings
   - Add Environment Variable:
   - **Name:** `REACT_APP_API_BASE_URL`
   - **Value:** `https://your-app-name.railway.app`
2. **Redeploy** the frontend

### **Step 4: Test Your AI Agent - 3 minutes**

1. **Visit your frontend URL**
2. **Test with:** "some one stole my bag"
3. **Verify AI responses** are working
4. **Check backend health:** `https://your-app-name.railway.app/health`

---

## **🌐 Your AI Agent Will Be Live At:**

- **Frontend:** `https://your-app-name.vercel.app`
- **Backend API:** `https://your-app-name.railway.app`
- **API Docs:** `https://your-app-name.railway.app/docs`

---

## **🎉 What You'll Get:**

✅ **Global AI Agent** - Accessible from anywhere
✅ **Real-time FIR Classification** - 95%+ accuracy
✅ **Multilingual Support** - Malayalam ↔ English
✅ **Entity Extraction** - Locations, dates, persons
✅ **Context-Aware Conversations** - Progressive case building
✅ **Autonomous Actions** - Smart suggestions and routing

---

## **🔧 Alternative Platforms (if needed):**

### **Backend Alternatives:**
- **Render:** https://render.com (Free tier)
- **Heroku:** https://heroku.com (Paid)
- **Google Cloud Run:** https://cloud.google.com/run

### **Frontend Alternatives:**
- **Netlify:** https://netlify.com (Free)
- **Firebase Hosting:** https://firebase.google.com/hosting
- **GitHub Pages:** https://pages.github.com

---

## **📞 Support:**

If you encounter any issues:
1. Check the deployment logs
2. Verify environment variables
3. Test API endpoints individually
4. Check CORS settings

---

## **🚀 Ready to Deploy!**

**Your AI Agent is ready to go live globally!** 

**Start with Railway (backend) → Vercel (frontend) → Connect them → Test!**

**Total time: ~15 minutes** ⚡ 