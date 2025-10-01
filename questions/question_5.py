"""
Question 5: Person + Motorcycle + Car
"""
from typing import List, Dict


def process_question_5(detections: List[Dict]) -> bool:
    """
    Question 5: Person + Motorcycle + Car
    
    Args:
        detections: List of detections from detector
        
    Returns:
        True if frame contains person AND motorcycle AND car
    """
    has_person = any(d["class"] == "person" for d in detections)
    has_motorcycle = any(d["class"] == "motorcycle" for d in detections)
    has_car = any(d["class"] == "car" for d in detections)
    
    return has_person and has_motorcycle and has_car

