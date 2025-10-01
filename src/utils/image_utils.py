"""
Utilities cho xử lý ảnh
"""
import cv2
import numpy as np
from typing import List, Dict, Any, Tuple


class ImageUtils:
    """Class chứa các utility functions cho xử lý ảnh"""
    
    @staticmethod
    def resize_image(image: np.ndarray, max_size: int = 640) -> np.ndarray:
        """
        Resize ảnh với giữ nguyên tỷ lệ
        
        Args:
            image: OpenCV image array
            max_size: Kích thước tối đa (width hoặc height)
            
        Returns:
            Resized image
        """
        h, w = image.shape[:2]
        if max(h, w) <= max_size:
            return image
        
        if h > w:
            new_h = max_size
            new_w = int(w * max_size / h)
        else:
            new_w = max_size
            new_h = int(h * max_size / w)
        
        return cv2.resize(image, (new_w, new_h))
    
    @staticmethod
    def draw_detections(image: np.ndarray, detections: List[Dict[str, Any]], 
                       show_confidence: bool = True) -> np.ndarray:
        """
        Vẽ bounding boxes và labels lên ảnh
        
        Args:
            image: OpenCV image array
            detections: List of detections
            show_confidence: Có hiển thị confidence score không
            
        Returns:
            Image với bounding boxes được vẽ
        """
        result_image = image.copy()
        
        for detection in detections:
            bbox = detection.get("bbox", [])
            if len(bbox) != 4:
                continue
            
            x1, y1, x2, y2 = bbox
            class_name = detection.get("class", "unknown")
            confidence = detection.get("confidence", 0.0)
            
            # Màu sắc cho từng class
            color = ImageUtils._get_class_color(class_name)
            
            # Vẽ bounding box
            cv2.rectangle(result_image, (x1, y1), (x2, y2), color, 2)
            
            # Tạo label
            label = class_name
            if show_confidence:
                label += f" {confidence:.2f}"
            
            # Vẽ label background
            (text_width, text_height), _ = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, 0.5, 2)
            cv2.rectangle(result_image, (x1, y1 - text_height - 10), 
                         (x1 + text_width, y1), color, -1)
            
            # Vẽ text
            cv2.putText(result_image, label, (x1, y1 - 5), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 2)
        
        return result_image
    
    @staticmethod
    def _get_class_color(class_name: str) -> Tuple[int, int, int]:
        """
        Lấy màu sắc cho class
        
        Args:
            class_name: Tên class
            
        Returns:
            BGR color tuple
        """
        color_map = {
            "person": (0, 255, 0),      # Xanh lá
            "bicycle": (255, 0, 0),     # Xanh dương
            "car": (0, 0, 255),         # Đỏ
            "motorcycle": (255, 255, 0), # Cyan
            "bus": (255, 0, 255),       # Magenta
            "truck": (0, 255, 255)      # Vàng
        }
        return color_map.get(class_name.lower(), (128, 128, 128))  # Xám mặc định
    
    @staticmethod
    def save_image_with_detections(image: np.ndarray, detections: List[Dict[str, Any]], 
                                 output_path: str, show_confidence: bool = True):
        """
        Lưu ảnh với detections được vẽ
        
        Args:
            image: OpenCV image array
            detections: List of detections
            output_path: Đường dẫn file output
            show_confidence: Có hiển thị confidence score không
        """
        result_image = ImageUtils.draw_detections(image, detections, show_confidence)
        cv2.imwrite(output_path, result_image)
        print(f"💾 Đã lưu ảnh với detections: {output_path}")
    
    @staticmethod
    def count_objects_by_class(detections: List[Dict[str, Any]]) -> Dict[str, int]:
        """
        Đếm số lượng objects theo class
        
        Args:
            detections: List of detections
            
        Returns:
            Dict mapping class_name -> count
        """
        counts = {}
        for detection in detections:
            class_name = detection.get("class", "unknown")
            counts[class_name] = counts.get(class_name, 0) + 1
        return counts

