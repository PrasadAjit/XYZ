# ✅ Deployment Checklist

## 📦 Files Ready for Deployment

- ✅ `app.py` - FastAPI backend (updated for production)
- ✅ `model.py` - YOLO model inference
- ✅ `static/index.html` - Web UI frontend
- ✅ `requirements.txt` - Python dependencies
- ✅ `Procfile` - Render.com start command
- ✅ `render.yaml` - Render.com configuration
- ✅ `.gitignore` - Git ignore rules
- ✅ `runtime.txt` - Python version

## 🚀 Deployment Steps

### 1. Prepare Code (5 minutes)

- [ ] Install Git (if not installed): https://git-scm.com/download/win
- [ ] Create GitHub account: https://github.com
- [ ] Create new repository on GitHub
- [ ] Push code to GitHub:
  ```bash
  git init
  git add .
  git commit -m "Initial commit - Human Detection API"
  git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
  git branch -M main
  git push -u origin main
  ```

### 2. Deploy to Render.com (5 minutes)

- [ ] Sign up at Render.com: https://render.com
- [ ] Click "New +" → "Web Service"
- [ ] Connect your GitHub repository
- [ ] Configure service:
  - Name: `human-detection` (or any name)
  - Build Command: `pip install -r requirements.txt`
  - Start Command: `uvicorn app:app --host 0.0.0.0 --port $PORT`
  - Plan: Free
- [ ] Click "Create Web Service"
- [ ] Wait for deployment (5-10 minutes)

### 3. Test Deployment

- [ ] Visit your app URL: `https://your-app-name.onrender.com`
- [ ] Upload a test image
- [ ] Verify human detection works
- [ ] Check that bounding boxes appear
- [ ] Verify confidence scores display

### 4. Share Your App

- [ ] Copy your app URL
- [ ] Share with friends/colleagues
- [ ] Test from different devices

## 📝 Important Notes

### Free Tier Limitations:

- **Cold Start**: First request after 15 min inactivity takes ~30 seconds
- **Memory**: 512MB RAM (should be enough for this app)
- **CPU**: Limited (processing may be slower than local)
- **Disk**: 1GB (enough for this app)

### Performance Tips:

1. **First Request**: May take 30-60 seconds (cold start + model download)
2. **Subsequent Requests**: Much faster (2-5 seconds)
3. **Image Size**: Optimize images before upload for faster processing
4. **Model**: YOLOv8n is lightweight (~6MB), downloads automatically

### Troubleshooting:

- **Build Fails**: Check build logs in Render dashboard
- **App Crashes**: Check logs in Render dashboard
- **Slow Performance**: Normal for free tier, consider paid plan
- **Model Download**: Happens automatically on first request

## 🎉 Success!

Once deployed, your app will be accessible to anyone via the public URL!

**Example URL**: `https://human-detection-api.onrender.com`

## 📞 Need Help?

- Render Docs: https://render.com/docs
- Render Community: https://community.render.com
- FastAPI Docs: https://fastapi.tiangolo.com

---

## 🔄 Alternative Platforms

If Render.com doesn't work for you, try:

1. **Railway.app**: https://railway.app (Free $5 credit/month)
2. **Fly.io**: https://fly.io (Free tier available)
3. **Hugging Face Spaces**: https://huggingface.co/spaces (Best for ML apps)

See [DEPLOYMENT.md](./DEPLOYMENT.md) for detailed instructions for each platform.


