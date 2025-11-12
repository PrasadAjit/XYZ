# 🚀 Deployment Guide - Human Identification in Disaster Conditions

This guide will help you deploy your FastAPI application to the cloud so anyone can access it via a public URL.

## 🌟 Recommended: Deploy to Render.com (FREE)

Render.com offers a free tier perfect for this project. Follow these steps:

### Step 1: Prepare Your Code

1. **Create a GitHub account** (if you don't have one): https://github.com
2. **Create a new repository** on GitHub
3. **Push your code** to GitHub:
   ```bash
   git init
   git add .
   git commit -m "Initial commit - Human Detection API"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git push -u origin main
   ```

### Step 2: Deploy to Render

1. **Sign up for Render** (FREE): https://render.com
   - Click "Get Started for Free"
   - Sign up with GitHub (recommended)

2. **Create a New Web Service**:
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Select the repository you just created

3. **Configure the Service**:
   - **Name**: `human-detection-api` (or any name you like)
   - **Environment**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `uvicorn app:app --host 0.0.0.0 --port $PORT`
   - **Plan**: Free (or Starter if you need more resources)

4. **Advanced Settings** (Optional):
   - **Python Version**: `3.11.0`
   - **Auto-Deploy**: Yes (deploys automatically on git push)

5. **Click "Create Web Service"**

6. **Wait for Deployment**:
   - First deployment takes 5-10 minutes (downloading dependencies and model)
   - You'll see build logs in real-time
   - Your app will be live at: `https://your-app-name.onrender.com`

### Step 3: Access Your Deployed App

- Your app will be available at: `https://your-app-name.onrender.com`
- Share this link with anyone!
- First request might be slow (cold start), subsequent requests are faster

---

## 🔄 Alternative Deployment Options

### Option 2: Railway.app (FREE)

1. Sign up at https://railway.app
2. Click "New Project" → "Deploy from GitHub repo"
3. Select your repository
4. Railway auto-detects FastAPI and deploys
5. Your app will be at: `https://your-app-name.railway.app`

### Option 3: Fly.io (FREE)

1. Sign up at https://fly.io
2. Install Fly CLI: `curl -L https://fly.io/install.sh | sh`
3. Run: `fly launch`
4. Follow the prompts
5. Your app will be at: `https://your-app-name.fly.dev`

### Option 4: Hugging Face Spaces (FREE - Best for ML)

1. Sign up at https://huggingface.co
2. Create a new Space
3. Select "Docker" or "Python SDK"
4. Upload your files
5. Your app will be at: `https://your-username.hf.space`

---

## 📝 Important Notes

### Free Tier Limitations:

- **Render Free Tier**:
  - Service spins down after 15 minutes of inactivity
  - First request after spin-down takes ~30 seconds (cold start)
  - 750 hours/month free
  - 512MB RAM

- **Railway Free Tier**:
  - $5 free credit per month
  - Pay-as-you-go after credit

- **Fly.io Free Tier**:
  - 3 shared VMs
  - 3GB persistent volume

### Performance Tips:

1. **First Request**: May take 30-60 seconds (cold start + model download)
2. **Subsequent Requests**: Much faster (2-5 seconds)
3. **Model Size**: YOLOv8n is ~6MB, downloads automatically on first use
4. **Memory**: Free tier should handle small to medium images well

### Troubleshooting:

1. **Build Fails**:
   - Check build logs in Render dashboard
   - Ensure `requirements.txt` is correct
   - Verify Python version compatibility

2. **App Crashes**:
   - Check logs in Render dashboard
   - Verify all files are committed to GitHub
   - Ensure `static/index.html` exists

3. **Slow Performance**:
   - Normal for free tier (limited CPU)
   - Consider upgrading to paid plan for better performance
   - Optimize image sizes before upload

4. **Model Download Issues**:
   - Model downloads automatically on first request
   - If it fails, check internet connectivity in logs
   - Model is cached after first download

---

## 🔐 Environment Variables (Optional)

If you need to add environment variables in Render:

1. Go to your service settings
2. Click "Environment"
3. Add variables like:
   - `PYTHON_VERSION=3.11.0`
   - `MODEL_WEIGHTS=yolov8n.pt`

---

## 🎯 Quick Deployment Checklist

- [ ] Code pushed to GitHub
- [ ] Render account created
- [ ] Web service created on Render
- [ ] Build command: `pip install -r requirements.txt`
- [ ] Start command: `uvicorn app:app --host 0.0.0.0 --port $PORT`
- [ ] Service deployed successfully
- [ ] App accessible via public URL
- [ ] Tested image upload and detection

---

## 📞 Need Help?

- Render Docs: https://render.com/docs
- Render Community: https://community.render.com
- FastAPI Docs: https://fastapi.tiangolo.com

---

## 🎉 Success!

Once deployed, your app will be accessible to anyone via the public URL. Share it with friends, colleagues, or use it for your projects!

**Example URL**: `https://human-detection-api.onrender.com`

Enjoy your deployed AI application! 🚀


