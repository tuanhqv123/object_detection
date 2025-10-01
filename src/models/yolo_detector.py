"""
YOLO detector implementation với kỹ thuật xử lý nâng cao
"""
import cv2
import numpy as np
from typing import List, Dict, Any
from ultralytics import YOLO
from src.models.detector import BaseDetector
from src.config.settings import YOLO_MODEL_PATH, CONFIDENCE_THRESHOLD, CLASS_NAMES


class YOLODetector(BaseDetector):
    """YOLO detector với kỹ thuật xử lý nâng cao"""
    
    def __init__(self, use_enhanced=True):
        self.model = None
        self.use_enhanced = use_enhanced
        self.load_model()
    
    def load_model(self):
        """Load YOLO model"""
        try:
            self.model = YOLO(YOLO_MODEL_PATH)
            print(f"✅ Đã load YOLO model: {YOLO_MODEL_PATH}")
        except Exception as e:
            print(f"❌ Lỗi load YOLO model: {e}")
            raise
    
    def detect(self, image: np.ndarray) -> List[Dict[str, Any]]:
        """
        Detect objects trong ảnh với kỹ thuật nâng cao
        
        Args:
            image: OpenCV image array
            
        Returns:
            List of detections
        """
        if self.model is None:
            raise RuntimeError("Model chưa được load")
        
        try:
            if self.use_enhanced:
                return self._detect_enhanced(image)
            else:
                return self._detect_basic(image)
                
        except Exception as e:
            print(f"❌ Lỗi detect: {e}")
            return []
    
    def _detect_basic(self, image: np.ndarray) -> List[Dict[str, Any]]:
        """Detection cơ bản"""
        results = self.model(image, conf=CONFIDENCE_THRESHOLD, verbose=False)
        return self._extract_detections(results)
    
    def _detect_enhanced(self, image: np.ndarray) -> List[Dict[str, Any]]:
        """Detection nâng cao - tối ưu tốc độ"""
        all_detections = []
        
        # 1. Multi-scale detection (chỉ 2 scales để nhanh hơn)
        scales = [0.9, 1.1]  # Giảm từ 3 xuống 2
        for scale in scales:
            h, w = image.shape[:2]
            new_w, new_h = int(w * scale), int(h * scale)
            resized = cv2.resize(image, (new_w, new_h), interpolation=cv2.INTER_AREA)
            
            results = self.model(resized, conf=0.25, iou=0.4, max_det=50, verbose=False)
            detections = self._extract_detections(results, scale)
            all_detections.extend(detections)
        
        # 2. Chỉ 1 augmentation (brightness) để nhanh hơn
        bright = cv2.convertScaleAbs(image, alpha=1.2, beta=20)
        results = self.model(bright, conf=0.25, iou=0.4, max_det=50, verbose=False)
        detections = self._extract_detections(results)
        all_detections.extend(detections)
        
        # 3. Apply NMS nhẹ hơn
        final_detections = self._apply_nms(all_detections, iou_threshold=0.6)
        
        return final_detections
    
    def _extract_detections(self, results, scale=1.0) -> List[Dict[str, Any]]:
        """Extract detections từ YOLO results"""
        detections = []
        for result in results:
            boxes = result.boxes
            if boxes is not None:
                for box in boxes:
                    x1, y1, x2, y2 = box.xyxy[0].cpu().numpy()
                    confidence = box.conf[0].cpu().numpy()
                    class_id = int(box.cls[0].cpu().numpy())
                    
                    # Scale back bounding box
                    if scale != 1.0:
                        x1, y1, x2, y2 = x1/scale, y1/scale, x2/scale, y2/scale
                    
                    class_name = CLASS_NAMES.get(class_id, f"class_{class_id}")
                    
                    detection = {
                        "class": class_name,
                        "confidence": float(confidence),
                        "bbox": [int(x1), int(y1), int(x2), int(y2)]
                    }
                    detections.append(detection)
        
        return detections
    
    def _augment_image(self, image: np.ndarray) -> List[np.ndarray]:
        """Tạo các phiên bản augmented của ảnh"""
        augmented = []
        
        # Brightness adjustment
        bright = cv2.convertScaleAbs(image, alpha=1.2, beta=30)
        augmented.append(bright)
        
        # Contrast adjustment
        contrast = cv2.convertScaleAbs(image, alpha=1.3, beta=0)
        augmented.append(contrast)
        
        # Gaussian blur (light)
        blur = cv2.GaussianBlur(image, (3, 3), 0)
        augmented.append(blur)
        
        # Histogram equalization
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
        equalized = cv2.equalizeHist(gray)
        equalized_bgr = cv2.cvtColor(equalized, cv2.COLOR_GRAY2BGR)
        augmented.append(equalized_bgr)
        
        return augmented
    
    def _apply_nms(self, detections: List[Dict[str, Any]], iou_threshold: float = 0.5) -> List[Dict[str, Any]]:
        """Apply Non-Maximum Suppression"""
        if not detections:
            return []
        
        # Group by class
        class_groups = {}
        for det in detections:
            class_name = det["class"]
            if class_name not in class_groups:
                class_groups[class_name] = []
            class_groups[class_name].append(det)
        
        final_detections = []
        
        for class_name, class_detections in class_groups.items():
            if len(class_detections) <= 1:
                final_detections.extend(class_detections)
                continue
            
            # Sort by confidence
            class_detections.sort(key=lambda x: x["confidence"], reverse=True)
            
            # Apply NMS
            keep = []
            while class_detections:
                # Take the detection with highest confidence
                current = class_detections.pop(0)
                keep.append(current)
                
                # Remove overlapping detections
                remaining = []
                for det in class_detections:
                    iou = self._calculate_iou(current["bbox"], det["bbox"])
                    if iou < iou_threshold:
                        remaining.append(det)
                
                class_detections = remaining
            
            final_detections.extend(keep)
        
        return final_detections
    
    def _calculate_iou(self, box1: List[int], box2: List[int]) -> float:
        """Calculate Intersection over Union"""
        x1_1, y1_1, x2_1, y2_1 = box1
        x1_2, y1_2, x2_2, y2_2 = box2
        
        # Calculate intersection
        x1_i = max(x1_1, x1_2)
        y1_i = max(y1_1, y1_2)
        x2_i = min(x2_1, x2_2)
        y2_i = min(y2_1, y2_2)
        
        if x2_i <= x1_i or y2_i <= y1_i:
            return 0.0
        
        intersection = (x2_i - x1_i) * (y2_i - y1_i)
        
        # Calculate union
        area1 = (x2_1 - x1_1) * (y2_1 - y1_1)
        area2 = (x2_2 - x1_2) * (y2_2 - y1_2)
        union = area1 + area2 - intersection
        
        return intersection / union if union > 0 else 0.0
    
    def detect_batch(self, images: List[np.ndarray]) -> List[List[Dict[str, Any]]]:
        """
        Detect objects cho nhiều ảnh cùng lúc
        
        Args:
            images: List of OpenCV image arrays
            
        Returns:
            List of detection lists
        """
        if self.model is None:
            raise RuntimeError("Model chưa được load")
        
        try:
            results = self.model(images, conf=CONFIDENCE_THRESHOLD, verbose=False)
            
            all_detections = []
            for result in results:
                detections = []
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
                
                all_detections.append(detections)
            
            return all_detections
            
        except Exception as e:
            print(f"❌ Lỗi detect batch: {e}")
            return [[] for _ in images]
