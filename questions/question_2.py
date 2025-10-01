"""
Question 2: Person + Bicycle
"""
from typing import List, Dict


def process_question_2(detections: List[Dict]) -> bool:
    """
    Question 2: Person + Bicycle
    
    Args:
        detections: List of detections from detector
        
    Returns:
        True if frame contains person AND bicycle
    """
    has_person = any(d["class"] == "person" for d in detections)
    has_bicycle = any(d["class"] == "bicycle" for d in detections)
    
    return has_person and has_bicycle

