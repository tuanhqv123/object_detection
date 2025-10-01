"""
Base class cho object detection
"""
from abc import ABC, abstractmethod
from typing import List, Dict, Any
import numpy as np


class BaseDetector(ABC):
    """Abstract base class cho tất cả detector"""
    
    @abstractmethod
    def detect(self, image: np.ndarray) -> List[Dict[str, Any]]:
        """
        Detect objects trong ảnh
        
        Args:
            image: OpenCV image array
            
        Returns:
            List of detections với format:
            [{"class": "person", "confidence": 0.9, "bbox": [x1, y1, x2, y2]}, ...]
        """
        pass
    
    @abstractmethod
    def load_model(self):
        """Load model"""
        pass

