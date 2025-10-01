"""
Question 4: One person + One bicycle
"""
from typing import List, Dict


def process_question_4(detections: List[Dict]) -> bool:
    """
    Question 4: One person + One bicycle
    
    Args:
        detections: List of detections from detector
        
    Returns:
        True if frame contains exactly 1 person AND 1 bicycle
    """
    person_count = sum(1 for d in detections if d["class"] == "person")
    bicycle_count = sum(1 for d in detections if d["class"] == "bicycle")
    
    return person_count == 1 and bicycle_count == 1

