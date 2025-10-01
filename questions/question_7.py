"""
Question 7: More than one motorcycle
"""
from typing import List, Dict


def process_question_7(detections: List[Dict]) -> bool:
    """
    Question 7: More than one motorcycle
    
    Args:
        detections: List of detections from detector
        
    Returns:
        True if frame contains more than 1 motorcycle
    """
    motorcycle_count = sum(1 for d in detections if d["class"] == "motorcycle")
    
    return motorcycle_count > 1

