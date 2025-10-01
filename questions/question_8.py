"""
Question 8: Exactly three people
"""
from typing import List, Dict


def process_question_8(detections: List[Dict]) -> bool:
    """
    Question 8: Exactly three people
    
    Args:
        detections: List of detections from detector
        
    Returns:
        True if frame contains exactly 3 people
    """
    person_count = sum(1 for d in detections if d["class"] == "person")
    
    return person_count == 3

