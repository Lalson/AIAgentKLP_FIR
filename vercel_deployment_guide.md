# 🚀 Simple Global Deployment with Vercel

## 🌍 **Quick Global Deployment (Recommended)**

Vercel is the easiest way to deploy your app globally. It's free and takes just a few minutes!

---

## 📋 **Prerequisites**

1. **GitHub Account** (free)
2. **Vercel Account** (free) - Sign up at https://vercel.com

---

## 🚀 **Step 1: Prepare Your Code**

### **1.1 Update Frontend API Configuration**

Edit `kerala-police-fir-webapp/src/services/api.ts`:

```typescript
// Replace the localhost URL with a placeholder
const API_BASE_URL = process.env.REACT_APP_API_URL || 'https://your-backend-url.vercel.app';

export const apiConfig = {
  baseURL: API_BASE_URL,
  endpoints: {
    classify: '/classify_fir',
    health: '/health',
    docs: '/docs'
  }
};
```

### **1.2 Create Vercel Configuration**

Create `vercel.json` in the root directory:

```json
{
  "version": 2,
  "builds": [
    {
      "src": "main.py",
      "use": "@vercel/python"
    },
    {
      "src": "kerala-police-fir-webapp/package.json",
      "use": "@vercel/static-build",
      "config": {
        "distDir": "build"
      }
    }
  ],
  "routes": [
    {
      "src": "/api/(.*)",
      "dest": "/main.py"
    },
    {
      "src": "/(.*)",
      "dest": "/kerala-police-fir-webapp/build/$1"
    }
  ]
}
```

---

## 🚀 **Step 2: Deploy to Vercel**

### **Option A: Deploy via Vercel Dashboard (Easiest)**

1. **Push to GitHub:**
   ```bash
   git add .
   git commit -m "Ready for global deployment"
   git push origin main
   ```

2. **Deploy on Vercel:**
   - Go to https://vercel.com
   - Click "New Project"
   - Import your GitHub repository
   - Vercel will automatically detect and deploy both frontend and backend

### **Option B: Deploy via Vercel CLI**

1. **Install Vercel CLI:**
   ```bash
   npm install -g vercel
   ```

2. **Deploy:**
   ```bash
   vercel
   ```

3. **Follow the prompts:**
   - Link to existing project or create new
   - Set project name
   - Deploy

---

## 🌐 **Step 3: Access Your Global App**

After deployment, you'll get URLs like:
- **Frontend**: `https://your-app.vercel.app`
- **Backend API**: `https://your-app.vercel.app/api`
- **API Docs**: `https://your-app.vercel.app/api/docs`

---

## 🧪 **Step 4: Test Global Access**

### **Test API:**
```bash
curl -X POST "https://your-app.vercel.app/api/classify_fir" \
  -H "Content-Type: application/json" \
  -d '{"text": "A person was caught driving under the influence of alcohol"}'
```

### **Test Frontend:**
Open `https://your-app.vercel.app` in any browser worldwide!

---

## 💰 **Costs**

- **Vercel Hobby Plan**: FREE
  - 100GB bandwidth/month
  - 100 serverless function executions/day
  - Perfect for your use case

---

## 🎯 **Benefits of Vercel Deployment**

✅ **Global CDN**: Your app loads fast worldwide  
✅ **Automatic HTTPS**: SSL certificates included  
✅ **Zero Configuration**: Works out of the box  
✅ **Free Tier**: No cost for moderate usage  
✅ **Automatic Deployments**: Deploy on every git push  
✅ **Custom Domains**: Add your own domain later  

---

## 🔧 **Alternative: Railway Deployment**

If you prefer a different platform:

### **Railway Setup:**
1. Go to https://railway.app
2. Connect your GitHub account
3. Deploy your repository
4. Get global URLs instantly

---

## 🎉 **Your App is Now Global!**

Once deployed, your Kerala Police FIR Classification System will be accessible to users worldwide at:
- **Web Interface**: `https://your-app.vercel.app`
- **API**: `https://your-app.vercel.app/api`

**No more localhost restrictions!** 🌍 