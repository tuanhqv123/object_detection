"""
Question 6: More than one person
"""
from typing import List, Dict


def process_question_6(detections: List[Dict]) -> bool:
    """
    Question 6: More than one person
    
    Args:
        detections: List of detections from detector
        
    Returns:
        True if frame contains more than 1 person
    """
    person_count = sum(1 for d in detections if d["class"] == "person")
    
    return person_count > 1

