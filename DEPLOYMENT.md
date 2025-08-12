# Deployment Guide for Student Stress Prediction App

## 🚀 Hosting Options

### 1. **Heroku** (Recommended - Free Tier Available)

#### Setup Steps:
1. **Install Heroku CLI**:
   ```bash
   # macOS
   brew tap heroku/brew && brew install heroku
   ```

2. **Deploy to Heroku**:
   ```bash
   cd myapp
   git init
   git add .
   git commit -m "Initial commit"
   
   heroku create your-stress-predictor-app
   git push heroku main
   ```

3. **Files needed** (✅ Already created):
   - `Procfile` - Tells Heroku how to run your app
   - `requirements.txt` - Python dependencies
   - `runtime.txt` - Python version

#### Pros:
- ✅ Free tier available
- ✅ Easy deployment
- ✅ Git-based deployment
- ✅ Automatic HTTPS

#### Cons:
- ❌ App sleeps after 30 minutes of inactivity
- ❌ Limited free hours per month

---

### 2. **Render** (Free & Fast)

#### Setup Steps:
1. **Create account** at [render.com](https://render.com)
2. **Connect GitHub repo** or upload files
3. **Configure**:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`

#### Pros:
- ✅ Always-on free tier
- ✅ Faster cold starts
- ✅ Easy GitHub integration
- ✅ Automatic HTTPS

#### Cons:
- ❌ Limited bandwidth on free tier

---

### 3. **Vercel** (Serverless)

#### Setup Steps:
1. **Install Vercel CLI**:
   ```bash
   npm i -g vercel
   ```

2. **Create vercel.json**:
   ```json
   {
     "functions": {
       "app.py": {
         "runtime": "python3.9"
       }
     },
     "routes": [
       {
         "src": "/(.*)",
         "dest": "app.py"
       }
     ]
   }
   ```

3. **Deploy**:
   ```bash
   cd myapp
   vercel
   ```

#### Pros:
- ✅ Serverless (scales automatically)
- ✅ Very fast global CDN
- ✅ Free tier generous

#### Cons:
- ❌ Cold start delays
- ❌ More complex setup for Flask

---

### 4. **Railway** (Modern Platform)

#### Setup Steps:
1. **Create account** at [railway.app](https://railway.app)
2. **Connect GitHub** or deploy directly
3. **Auto-detects** Flask app

#### Pros:
- ✅ Modern interface
- ✅ Auto-scaling
- ✅ Good free tier

---

### 5. **PythonAnywhere** (Python Specialist)

#### Setup Steps:
1. **Create account** at [pythonanywhere.com](https://pythonanywhere.com)
2. **Upload files** via web interface
3. **Configure web app** in dashboard

#### Pros:
- ✅ Python-focused hosting
- ✅ Web-based file manager
- ✅ Good for beginners

#### Cons:
- ❌ Limited free tier
- ❌ Slower than modern platforms

---

## 📋 Pre-Deployment Checklist

### Files Ready (✅ All completed):
- ✅ `Procfile` - Gunicorn configuration
- ✅ `requirements.txt` - All dependencies listed
- ✅ `runtime.txt` - Python version specified
- ✅ Model files - Copied to app directory
- ✅ App configured for production

### Quick Test:
```bash
cd myapp
pip install -r requirements.txt
gunicorn app:app
# Test at http://localhost:8000
```

---

## 🎯 Recommended Quick Start

### **Option 1: Heroku (5 minutes)**
```bash
cd myapp
git init
git add .
git commit -m "Deploy stress predictor"
heroku create my-stress-app
git push heroku main
```

### **Option 2: Render (3 minutes)**
1. Go to [render.com](https://render.com)
2. Create new Web Service
3. Upload your `myapp` folder
4. Set start command: `gunicorn app:app`
5. Deploy!

---

## 🔧 Environment Variables (if needed)

Some platforms may require:
```
FLASK_ENV=production
PORT=8000
```

---

## 📱 After Deployment

Your app will be available at:
- Heroku: `https://your-app-name.herokuapp.com`
- Render: `https://your-app-name.onrender.com`
- Vercel: `https://your-app-name.vercel.app`

Share your link and let people predict their stress levels! 🎉
