# Human Identification in Disaster Conditions

AI project that identifies humans in disaster scene images using YOLOv8.

## 🌐 Deploy to Cloud (Share with Anyone!)

**Want to deploy this so anyone can access it?** See **[DEPLOYMENT.md](./DEPLOYMENT.md)** for step-by-step instructions!

### Quick Deploy to Render.com (FREE - Recommended):

1. **Push code to GitHub**
2. **Sign up at [Render.com](https://render.com)** (free)
3. **Create Web Service** → Connect GitHub repo
4. **Build Command**: `pip install -r requirements.txt`
5. **Start Command**: `uvicorn app:app --host 0.0.0.0 --port $PORT`
6. **Deploy!** Your app will be live at `https://your-app.onrender.com`

📖 **Full deployment guide**: See [DEPLOYMENT.md](./DEPLOYMENT.md)

---

## 🚀 Local Quick Start

### Server is Currently Running!

The server is already running on **http://127.0.0.1:8000**

### How to Use:

1. **Open your web browser** and go to:
   ```
   http://127.0.0.1:8000
   ```

2. **Upload an image** of a disaster scene (earthquake, flood, collapsed buildings, etc.)

3. **Click "Detect Humans"** button

4. **View results**:
   - Original image (left)
   - Processed image with bounding boxes (right)
   - Detection count
   - Confidence scores for each detected human

## 📁 Project Structure

```
.
├── app.py              # FastAPI backend server
├── model.py            # YOLO model loading and inference
├── static/
│   └── index.html      # Web UI frontend
├── requirements.txt    # Python dependencies
├── uploads/           # Uploaded images (auto-created)
└── outputs/           # Processed images with boxes (auto-created)
```

## 🔧 Manual Start (if server stops)

### Option 1: Using Python
```bash
python app.py
```

### Option 2: Using Uvicorn directly
```bash
uvicorn app:app --host 127.0.0.1 --port 8000 --reload
```

## 📦 Dependencies

All dependencies are installed. If you need to reinstall:
```bash
pip install -r requirements.txt
```

## 🎯 Features

- ✅ Automatic human detection using YOLOv8
- ✅ Bounding boxes around detected humans
- ✅ Confidence scores for each detection
- ✅ Human count display
- ✅ Modern web UI
- ✅ Real-time image processing

## 🛑 Stop Server

To stop the server, press `Ctrl+C` in the terminal where it's running, or:
```bash
# Find the process
netstat -ano | findstr :8000

# Kill the process (replace PID with actual process ID)
taskkill /PID <PID> /F
```

## 📝 Notes

- First run will download YOLOv8 model weights automatically (~6MB)
- GPU acceleration is used automatically if CUDA is available
- Supported image formats: JPG, JPEG, PNG, BMP, WEBP
- The model filters for "person" class only (class ID 0 in COCO dataset)

