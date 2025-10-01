"""
Question 1: Person + Motorcycle
"""
from typing import List, Dict


def process_question_1(detections: List[Dict]) -> bool:
    """
    Question 1: Person + Motorcycle
    
    Args:
        detections: List of detections from detector
        
    Returns:
        True if frame contains person AND motorcycle
    """
    has_person = any(d["class"] == "person" for d in detections)
    has_motorcycle = any(d["class"] == "motorcycle" for d in detections)
    
    return has_person and has_motorcycle

