"""
Module để load frames từ thư mục frames_output
"""
import os
import cv2
from typing import List, Tuple
from src.config.settings import FRAMES_OUTPUT_DIR


class FrameLoader:
    def __init__(self, video_name: str):
        """
        Khởi tạo FrameLoader cho một video cụ thể
        
        Args:
            video_name: Tên video (ví dụ: "File_1")
        """
        self.video_name = video_name
        self.frames_dir = os.path.join(FRAMES_OUTPUT_DIR, video_name)
        
    def load_frames(self) -> List[Tuple[int, str]]:
        """
        Load tất cả frames từ thư mục video
        
        Returns:
            List of tuples: (frame_index, frame_path)
        """
        if not os.path.exists(self.frames_dir):
            raise FileNotFoundError(f"Thư mục frames không tồn tại: {self.frames_dir}")
        
        frame_files = [f for f in os.listdir(self.frames_dir) if f.endswith('.jpg')]
        frame_files.sort(key=lambda x: int(x.split('_')[-1].split('.')[0]))
        
        frames = []
        for frame_file in frame_files:
            frame_path = os.path.join(self.frames_dir, frame_file)
            frame_index = int(frame_file.split('_')[-1].split('.')[0])
            frames.append((frame_index, frame_path))
            
        return frames
    
    def load_frame_image(self, frame_path: str) -> 'np.ndarray':
        """
        Load ảnh frame từ đường dẫn
        
        Args:
            frame_path: Đường dẫn đến file ảnh
            
        Returns:
            OpenCV image array
        """
        return cv2.imread(frame_path)
    
    def get_total_frames(self) -> int:
        """
        Lấy tổng số frames trong video
        
        Returns:
            Số lượng frames
        """
        frames = self.load_frames()
        return len(frames)

