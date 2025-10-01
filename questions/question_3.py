"""
Question 3: Car only
"""
from typing import List, Dict


def process_question_3(detections: List[Dict]) -> bool:
    """
    Question 3: Car only
    
    Args:
        detections: List of detections from detector
        
    Returns:
        True if frame contains car
    """
    has_car = any(d["class"] == "car" for d in detections)
    
    return has_car

