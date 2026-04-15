# 🚀 Medical Chatbot - Deployment Guide

Deploy your medical chatbot to FREE cloud platforms for testing!

---

## Table of Contents

1. [Render (Recommended)](#1-render-recommended)
2. [Railway](#2-railway)
3. [PythonAnywhere](#3-pythonanywhere)
4. [Fly.io](#4-flyio)
5. [Vercel](#5-vercel)
6. [Comparison](#comparison)

---

## 1. Render (Recommended) ⭐

**Best for:** Beginners, demos, testing
**Website:** https://render.com

### Why Render?
- ✅ 750 free hours/month
- ✅ Auto-deploy from GitHub
- ✅ Free SSL
- ✅ Easy setup
- ⚠️ Sleeps after 15min inactivity

### Prerequisites
- GitHub account
- Your code on GitHub

### Step-by-Step Deployment

#### Step 1: Prepare Your Project

Create `render.yaml` in project root:

```yaml
services:
  - type: web
    name: medical-chatbot
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: gunicorn app:app
    envVars:
      - key: PYTHON_VERSION
        value: 3.13.0
      - key: PINECONE_API_KEY
        sync: false
      - key: GOOGLE_API_KEY
        sync: false
```

#### Step 2: Update requirements.txt

Add `gunicorn` to `requirements.txt`:

```txt
flask==3.1.1
gunicorn==21.2.0
langchain==1.2.15
langchain-community==0.4.1
langchain-pinecone==0.2.13
sentence-transformers==4.1.0
pypdf==5.6.1
python-dotenv==1.1.0
google-genai==1.73.0
pinecone-client
```

#### Step 3: Create Procfile (optional)

```
web: gunicorn app:app
```

#### Step 4: Update app.py

Change the last line in `app.py`:

```python
# OLD (for local development)
if __name__ == '__main__':
    if initialize_chatbot():
        app.run(debug=True, host='0.0.0.0', port=5000)

# NEW (for production)
if __name__ == '__main__':
    initialize_chatbot()
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
```

#### Step 5: Push to GitHub

```bash
git add .
git commit -m "Prepare for Render deployment"
git push origin main
```

#### Step 6: Deploy on Render

1. Go to https://render.com
2. Sign up (free)
3. Click **"New +"** → **"Web Service"**
4. Connect your GitHub repository
5. Fill in:
   - **Name:** medical-chatbot
   - **Environment:** Python 3
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn app:app`
6. Add Environment Variables:
   - `PINECONE_API_KEY` = your_key
   - `GOOGLE_API_KEY` = your_key
7. Click **"Create Web Service"**

#### Step 7: Wait for Deployment

- First deployment: ~5-10 minutes
- Render will build and deploy automatically
- You'll get a URL: `https://medical-chatbot-xxxx.onrender.com`

### ✅ Done! Your chatbot is live!

**Note:** Free tier sleeps after 15 min of inactivity. First request after sleep takes ~30 seconds to wake up.

---

## 2. Railway ⭐

**Best for:** Active testing, no sleep required
**Website:** https://railway.app

### Why Railway?
- ✅ $5 free credit/month
- ✅ No sleep/shutdown
- ✅ Easy deployment
- ✅ Auto-deploy from GitHub

### Step-by-Step Deployment

#### Step 1: Prepare Project

Update `requirements.txt` (add gunicorn):

```txt
gunicorn==21.2.0
```

#### Step 2: Create railway.json

```json
{
  "$schema": "https://railway.app/railway.schema.json",
  "build": {
    "builder": "NIXPACKS"
  },
  "deploy": {
    "startCommand": "gunicorn app:app",
    "restartPolicyType": "ON_FAILURE",
    "restartPolicyMaxRetries": 10
  }
}
```

#### Step 3: Create Procfile

```
web: gunicorn app:app
```

#### Step 4: Deploy on Railway

1. Go to https://railway.app
2. Sign up with GitHub
3. Click **"New Project"**
4. Select **"Deploy from GitHub repo"**
5. Choose your repository
6. Railway auto-detects Python and Flask
7. Add Environment Variables:
   - Go to **Variables** tab
   - Add `PINECONE_API_KEY`
   - Add `GOOGLE_API_KEY`
8. Click **"Deploy"**

#### Step 5: Get Your URL

- Go to **Settings** tab
- Click **"Generate Domain"**
- Your app: `https://medical-chatbot-production.up.railway.app`

### ✅ Done! No sleep, always active!

**Cost:** Uses ~$3-4 of your $5 monthly credit

---

## 3. PythonAnywhere

**Best for:** Python beginners, always-on apps
**Website:** https://www.pythonanywhere.com

### Why PythonAnywhere?
- ✅ Python-specific platform
- ✅ Always-on (no sleep)
- ✅ Very beginner-friendly
- ✅ No credit card required

### Step-by-Step Deployment

#### Step 1: Sign Up

1. Go to https://www.pythonanywhere.com
2. Create free account
3. Verify email

#### Step 2: Upload Your Code

**Option A: Using Git**
1. Open **Bash console**
2. Clone your repo:
```bash
git clone https://github.com/yourusername/medical-chatbot.git
cd medical-chatbot
```

**Option B: Upload Files**
1. Go to **Files** tab
2. Upload your project folder

#### Step 3: Create Virtual Environment

In Bash console:
```bash
cd ~/medical-chatbot
python3.10 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

#### Step 4: Configure Web App

1. Go to **Web** tab
2. Click **"Add a new web app"**
3. Choose **"Flask"**
4. Python version: **3.10**
5. Path to Flask app: `/home/yourusername/medical-chatbot/app.py`

#### Step 5: Configure WSGI File

Click on **WSGI configuration file** link, replace content:

```python
import sys
import os

# Add your project directory
project_home = '/home/yourusername/medical-chatbot'
if project_home not in sys.path:
    sys.path = [project_home] + sys.path

# Load environment variables
from dotenv import load_dotenv
load_dotenv(os.path.join(project_home, '.env'))

# Import Flask app
from app import app as application
```

#### Step 6: Set Environment Variables

In Bash console:
```bash
cd ~/medical-chatbot
nano .env
```

Add:
```env
PINECONE_API_KEY=your_key_here
GOOGLE_API_KEY=your_key_here
```

Save: `Ctrl+O`, `Enter`, `Ctrl+X`

#### Step 7: Configure Static Files

In **Web** tab:
- URL: `/static/`
- Directory: `/home/yourusername/medical-chatbot/static/`

#### Step 8: Reload Web App

Click **"Reload"** button

### ✅ Done! Your app is at:
`https://yourusername.pythonanywhere.com`

---

## 4. Fly.io

**Best for:** Docker users, global deployment
**Website:** https://fly.io

### Why Fly.io?
- ✅ Modern platform
- ✅ Good free tier
- ✅ Global edge deployment
- ⚠️ Requires Docker

### Step-by-Step Deployment

#### Step 1: Install Fly CLI

```bash
# Windows (PowerShell)
iwr https://fly.io/install.ps1 -useb | iex

# Mac
curl -L https://fly.io/install.sh | sh

# Linux
curl -L https://fly.io/install.sh | sh
```

#### Step 2: Create Dockerfile

Create `Dockerfile` in project root:

```dockerfile
FROM python:3.13-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy application
COPY . .

# Expose port
EXPOSE 8080

# Run application
CMD ["gunicorn", "--bind", "0.0.0.0:8080", "app:app"]
```

#### Step 3: Create .dockerignore

```
venv-medibot/
__pycache__/
*.pyc
.env
.git/
.vscode/
research/
*.md
```

#### Step 4: Login to Fly.io

```bash
fly auth login
```

#### Step 5: Initialize Fly App

```bash
fly launch
```

Answer questions:
- App name: `medical-chatbot` (or your choice)
- Region: Choose closest to you
- Deploy now? `No` (we need to set env vars first)

#### Step 6: Set Environment Variables

```bash
fly secrets set PINECONE_API_KEY=your_key_here
fly secrets set GOOGLE_API_KEY=your_key_here
```

#### Step 7: Deploy

```bash
fly deploy
```

#### Step 8: Open Your App

```bash
fly open
```

Your app: `https://medical-chatbot.fly.dev`

### ✅ Done! Global deployment!

---

## 5. Vercel (Serverless)

**Best for:** Serverless deployment
**Website:** https://vercel.com

### Why Vercel?
- ✅ Instant deployment
- ✅ Always-on
- ✅ Great free tier
- ⚠️ Requires serverless adaptation

### Step-by-Step Deployment

#### Step 1: Create vercel.json

```json
{
  "version": 2,
  "builds": [
    {
      "src": "app.py",
      "use": "@vercel/python"
    }
  ],
  "routes": [
    {
      "src": "/(.*)",
      "dest": "app.py"
    }
  ]
}
```

#### Step 2: Create api/index.py

Create `api/index.py`:

```python
from app import app

# Export for Vercel
app = app
```

#### Step 3: Update requirements.txt

Make sure it's lightweight for serverless:

```txt
flask==3.1.1
google-genai==1.73.0
pinecone-client
python-dotenv==1.1.0
```

#### Step 4: Deploy to Vercel

```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel
```

Follow prompts, add environment variables when asked.

### ✅ Done! Serverless deployment!

---

## 📊 Comparison Table

| Feature | Render | Railway | PythonAnywhere | Fly.io | Vercel |
|---------|--------|---------|----------------|--------|--------|
| **Free Tier** | 750h/month | $5 credit | Always-on | 3 VMs | Generous |
| **Always-On** | ❌ Sleeps | ✅ | ✅ | ❌ Sleeps | ✅ |
| **Setup Difficulty** | ⭐⭐ Easy | ⭐⭐ Easy | ⭐⭐⭐ Medium | ⭐⭐⭐⭐ Hard | ⭐⭐⭐ Medium |
| **Auto-Deploy** | ✅ GitHub | ✅ GitHub | ❌ Manual | ✅ CLI | ✅ Git |
| **Custom Domain** | ✅ Free | ✅ Free | ✅ Paid | ✅ Free | ✅ Free |
| **SSL Certificate** | ✅ Auto | ✅ Auto | ✅ Auto | ✅ Auto | ✅ Auto |
| **Best For** | Demos | Testing | Learning | Production | Serverless |

---

## 🎯 My Recommendation

### For Your Medical Chatbot:

**🥇 First Choice: Render**
- Easiest to deploy
- Perfect for testing/demos
- Free SSL
- Wakes from sleep in 30 seconds

**🥈 Second Choice: Railway**
- Better if you need always-on
- $5/month credit is enough
- No sleep delays

**🥉 Third Choice: PythonAnywhere**
- Great for Python beginners
- Always-on
- Simple interface

---

## 📝 Pre-Deployment Checklist

Before deploying to any platform:

### 1. Update app.py
```python
# Change to production-ready
if __name__ == '__main__':
    initialize_chatbot()
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
```

### 2. Add gunicorn to requirements.txt
```txt
gunicorn==21.2.0
```

### 3. Create .gitignore
```
venv-medibot/
__pycache__/
*.pyc
.env
.vscode/
research/
data/
*.egg-info/
```

### 4. Test locally first
```bash
gunicorn app:app
```

### 5. Push to GitHub
```bash
git add .
git commit -m "Ready for deployment"
git push origin main
```

---

## 🔒 Security Notes

### Environment Variables
Never commit these to GitHub:
- `PINECONE_API_KEY`
- `GOOGLE_API_KEY`

Always set them in platform's environment variables.

### Update .gitignore
```
.env
*.env
.env.local
```

---

## 🐛 Common Issues

### Issue: App crashes on startup
**Solution:** Check logs for missing dependencies
```bash
# Render: View logs in dashboard
# Railway: railway logs
# Fly.io: fly logs
```

### Issue: Environment variables not working
**Solution:** Restart the app after setting variables

### Issue: Static files not loading
**Solution:** Check static file paths in platform settings

### Issue: App sleeps (Render/Fly.io)
**Solution:**
- Use Railway (no sleep)
- Or use a ping service: https://uptimerobot.com (free)

---

## 🎉 Success!

Your medical chatbot is now deployed and accessible worldwide!

**Next Steps:**
1. Share your live URL
2. Test from different devices
3. Monitor usage
4. Upgrade if needed

---

**Need Help?**
- Render Docs: https://render.com/docs
- Railway Docs: https://docs.railway.app
- PythonAnywhere Help: https://help.pythonanywhere.com
- Fly.io Docs: https://fly.io/docs

---

**Created:** April 2026
**Updated:** April 2026
**Status:** ✅ Tested & Working
