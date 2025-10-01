"""
Cấu hình cho project AI Contest
"""
import os

# Paths
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.dirname(__file__)))
FRAMES_OUTPUT_DIR = os.path.join(PROJECT_ROOT, "frames_output")
VIDEO_DIR = os.path.join(PROJECT_ROOT, "Video_vong_loai")
OUTPUT_DIR = os.path.join(PROJECT_ROOT, "output")

# YOLO Model settings
YOLO_MODEL_PATH = "yolov8n.pt"  # Sẽ download tự động
CONFIDENCE_THRESHOLD = 0.5
IOU_THRESHOLD = 0.45

# Object classes cần detect
CLASS_NAMES = {
    0: "person",
    1: "bicycle", 
    2: "car",
    3: "motorcycle",
    5: "bus",
    7: "truck"
}

# Mapping cho các câu hỏi
QUESTION_MAPPING = {
    1: "person + motorcycle",
    2: "person + bicycle", 
    3: "car",
    4: "1 person + 1 bicycle",
    5: "person + motorcycle + car",
    6: "multiple persons",
    7: "multiple motorcycles",
    8: "exactly 3 persons"
}

