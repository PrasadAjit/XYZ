from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
import uvicorn
import os
import shutil
from typing import List

from model import HumanDetector, DetectionResult


# Create required directories if they don't exist
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UPLOAD_DIR = os.path.join(BASE_DIR, "uploads")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
STATIC_DIR = os.path.join(BASE_DIR, "static")

os.makedirs(UPLOAD_DIR, exist_ok=True)
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(STATIC_DIR, exist_ok=True)


app = FastAPI(title="Human Identification in Disaster Conditions", version="1.0.0")

# Allow local frontend access (file:// or localhost dev)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Serve static assets (frontend)
app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")


# Initialize model once on startup
detector = HumanDetector()


@app.get("/", response_class=HTMLResponse)
def index():
    """Serve the minimal HTML frontend."""
    index_path = os.path.join(STATIC_DIR, "index.html")
    if not os.path.exists(index_path):
        return HTMLResponse("<h2>Frontend not found. Please ensure static/index.html exists.</h2>")
    return FileResponse(index_path)


@app.post("/predict")
async def predict(image: UploadFile = File(...)):
    """Accept an image upload, run human detection, and return results."""
    try:
        # Validate content type
        if not image.content_type or not image.content_type.startswith("image/"):
            raise HTTPException(status_code=400, detail="Please upload a valid image file.")

        # Save original upload
        filename = image.filename or "upload.jpg"
        basename, ext = os.path.splitext(filename)
        safe_ext = ext if ext.lower() in [".jpg", ".jpeg", ".png", ".bmp", ".webp"] else ".jpg"
        upload_path = os.path.join(UPLOAD_DIR, f"{basename}{safe_ext}")

        with open(upload_path, "wb") as buffer:
            shutil.copyfileobj(image.file, buffer)

        # Run inference and draw boxes
        output_filename = f"{basename}_detected{safe_ext}"
        output_path = os.path.join(OUTPUT_DIR, output_filename)
        detections: List[DetectionResult] = detector.detect_humans(
            image_path=upload_path,
            output_path=output_path,
            draw_labels=True,
        )

        # Construct response
        public_original = f"/files/original/{os.path.basename(upload_path)}"
        public_processed = f"/files/processed/{os.path.basename(output_path)}"

        return JSONResponse(
            {
                "success": True,
                "count": len(detections),
                "detections": [d._asdict() for d in detections],
                "original_image_url": public_original,
                "processed_image_url": public_processed,
            }
        )
    except HTTPException:
        raise
    except Exception as exc:
        raise HTTPException(status_code=500, detail=f"Inference failed: {exc}")


@app.get("/files/original/{filename}")
def get_original(filename: str):
    """Serve original uploaded images."""
    file_path = os.path.join(UPLOAD_DIR, filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(file_path)


@app.get("/files/processed/{filename}")
def get_processed(filename: str):
    """Serve processed images with bounding boxes."""
    file_path = os.path.join(OUTPUT_DIR, filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="File not found")
    return FileResponse(file_path)


if __name__ == "__main__":
    # Get port from environment variable (for cloud deployment) or use default
    port = int(os.environ.get("PORT", 8000))
    # Run with: python app.py (or: uvicorn app:app --reload)
    uvicorn.run("app:app", host="0.0.0.0", port=port, reload=False)

