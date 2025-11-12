# ⚡ Quick Deployment Guide

## 🎯 Deploy to Render.com in 5 Minutes

### Step 1: Push to GitHub (2 minutes)

```bash
# Initialize git (if not already done)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - Human Detection API"

# Create repo on GitHub.com, then:
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
git branch -M main
git push -u origin main
```

### Step 2: Deploy to Render (3 minutes)

1. **Go to**: https://render.com
2. **Sign up** (Free account, use GitHub login)
3. **Click**: "New +" → "Web Service"
4. **Connect**: Your GitHub repository
5. **Configure**:
   - **Name**: `human-detection` (or any name)
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app:app --host 0.0.0.0 --port $PORT`
   - **Plan**: Free
6. **Click**: "Create Web Service"
7. **Wait**: 5-10 minutes for first deployment
8. **Done!** Your app is live at: `https://your-app-name.onrender.com`

### Step 3: Share Your Link!

Share this URL with anyone: `https://your-app-name.onrender.com`

---

## ✅ That's It!

Your app is now publicly accessible. First request might take 30 seconds (cold start), but then it works normally.

---

## 🆘 Troubleshooting

**Build fails?**
- Check build logs in Render dashboard
- Ensure all files are committed to GitHub

**App crashes?**
- Check logs in Render dashboard
- Verify `static/index.html` exists

**Slow?**
- Normal for free tier
- First request is always slower (cold start)

---

## 📚 More Options

See [DEPLOYMENT.md](./DEPLOYMENT.md) for:
- Railway.app deployment
- Fly.io deployment
- Hugging Face Spaces
- Advanced configuration


