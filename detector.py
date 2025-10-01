"""
Object Detection System
"""
import cv2
import numpy as np
from typing import List, Dict, Any
from ultralytics import YOLO
from src.config.settings import YOLO_MODEL_PATH, CONFIDENCE_THRESHOLD, CLASS_NAMES


class Detector:
    """YOLO Object Detector"""
    
    def __init__(self):
        self.model = None
        self.load_model()
    
    def load_model(self):
        """Load YOLO model"""
        self.model = YOLO(YOLO_MODEL_PATH)
        print("✅ Model loaded")
    
    def detect(self, image: np.ndarray) -> List[Dict[str, Any]]:
        """
        Detect objects in image
        
        Args:
            image: OpenCV image array
            
        Returns:
            List of detections: [{"class": "person", "confidence": 0.9, "bbox": [x1, y1, x2, y2]}, ...]
        """
        if self.model is None:
            raise RuntimeError("Model not loaded")
        
        try:
            # YOLO prediction with optimized settings
            results = self.model(image, 
                               conf=0.25,        # Lower confidence for more detections
                               iou=0.4,          # Lower IoU for more detections
                               max_det=100,      # Higher max detections
                               verbose=False)
            
            detections = []
            for result in results:
                boxes = result.boxes
                if boxes is not None:
                    for box in boxes:
                        x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                        confidence = box.conf[0].cpu().numpy()
                        class_id = int(box.cls[0].cpu().numpy())
                        
                        class_name = CLASS_NAMES.get(class_id, f"class_{class_id}")
                        
                        detection = {
                            "class": class_name,
                            "confidence": float(confidence),
                            "bbox": [int(x1), int(y1), int(x2), int(y2)]
                        }
                        detections.append(detection)
            
            return detections
            
        except Exception as e:
            print(f"❌ Detection error: {e}")
            return []

