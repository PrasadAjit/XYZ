from typing import List, NamedTuple
import cv2
import os
import numpy as np

# Ultralytics provides YOLO models (we'll use YOLOv8 pretrained weights)
from ultralytics import YOLO


class DetectionResult(NamedTuple):
    """Structured result for a single detection."""
    x1: int
    y1: int
    x2: int
    y2: int
    confidence: float


class HumanDetector:
    """Loads a YOLO model and performs person-class detection on images."""

    def __init__(self, weights: str = "yolov8n.pt", person_class_id: int = 0, conf_threshold: float = 0.25):
        # Load a small, fast YOLOv8 model; swap to larger weights for higher accuracy if desired
        # If you have GPU (CUDA), Ultralytics will use it automatically when available
        self.model = YOLO(weights)
        self.person_class_id = person_class_id  # COCO class id for 'person'
        self.conf_threshold = conf_threshold

    def detect_humans(self, image_path: str, output_path: str, draw_labels: bool = True) -> List[DetectionResult]:
        """Run person detection and save an annotated image at output_path.

        Returns a list of structured detections.
        """
        if not os.path.exists(image_path):
            raise FileNotFoundError(f"Image not found: {image_path}")

        # Read image with OpenCV (BGR)
        image = cv2.imread(image_path)
        if image is None:
            raise ValueError("Failed to read image. Ensure the file is a valid image.")

        # Run model prediction
        # The model returns one result per image; each has .boxes with xyxy, cls, conf
        results = self.model.predict(source=image, conf=self.conf_threshold, verbose=False)
        result = results[0]

        detections: List[DetectionResult] = []

        if result.boxes is not None and len(result.boxes) > 0:
            boxes_xyxy = result.boxes.xyxy.cpu().numpy()  # shape: [N, 4]
            classes = result.boxes.cls.cpu().numpy().astype(int)  # shape: [N]
            confidences = result.boxes.conf.cpu().numpy()  # shape: [N]

            for (x1, y1, x2, y2), cls_id, conf in zip(boxes_xyxy, classes, confidences):
                if cls_id != self.person_class_id:
                    continue  # only keep 'person' detections
                det = DetectionResult(
                    x1=int(x1), y1=int(y1), x2=int(x2), y2=int(y2), confidence=float(conf)
                )
                detections.append(det)

        # Draw bounding boxes and confidence labels
        annotated = image.copy()
        for det in detections:
            cv2.rectangle(annotated, (det.x1, det.y1), (det.x2, det.y2), (0, 255, 0), 2)
            if draw_labels:
                label = f"Human {det.confidence:.2f}"
                # Background rectangle for text for better visibility
                (tw, th), baseline = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 1)
                cv2.rectangle(annotated, (det.x1, det.y1 - th - baseline - 4), (det.x1 + tw + 4, det.y1), (0, 255, 0), -1)
                cv2.putText(annotated, label, (det.x1 + 2, det.y1 - 4), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 0), 1, cv2.LINE_AA)

        # Ensure output directory exists and save annotated image
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        cv2.imwrite(output_path, annotated)

        return detections


