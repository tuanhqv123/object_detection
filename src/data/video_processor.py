"""
Module để extract frames từ video
"""
import cv2
import os
from typing import List, Tuple
from src.config.settings import FRAMES_OUTPUT_DIR, VIDEO_DIR


class VideoProcessor:
    """Class để xử lý video và extract frames"""
    
    def __init__(self):
        # Tạo thư mục frames_output nếu chưa có
        os.makedirs(FRAMES_OUTPUT_DIR, exist_ok=True)
    
    def extract_frames(self, video_path: str, output_dir: str = None, 
                      frame_interval: int = 1) -> List[str]:
        """
        Extract frames từ video
        
        Args:
            video_path: Đường dẫn video
            output_dir: Thư mục lưu frames (mặc định: frames_output/video_name)
            frame_interval: Lấy frame mỗi N frame (mặc định: 1 - lấy tất cả)
            
        Returns:
            List of frame paths đã extract
        """
        if not os.path.exists(video_path):
            raise FileNotFoundError(f"Video không tồn tại: {video_path}")
        
        # Lấy tên video (không có extension)
        video_name = os.path.splitext(os.path.basename(video_path))[0]
        
        # Tạo thư mục output
        if output_dir is None:
            output_dir = os.path.join(FRAMES_OUTPUT_DIR, video_name)
        
        os.makedirs(output_dir, exist_ok=True)
        
        print(f"🎬 Đang extract frames từ: {video_path}")
        print(f"📁 Lưu vào: {output_dir}")
        
        # Mở video
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            raise RuntimeError(f"Không thể mở video: {video_path}")
        
        # Lấy thông tin video
        fps = cap.get(cv2.CAP_PROP_FPS)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        duration = total_frames / fps if fps > 0 else 0
        
        print(f"📊 Thông tin video:")
        print(f"   - FPS: {fps:.2f}")
        print(f"   - Tổng frames: {total_frames}")
        print(f"   - Thời lượng: {duration:.2f}s")
        print(f"   - Interval: {frame_interval}")
        
        frame_paths = []
        frame_count = 0
        saved_count = 0
        
        try:
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                
                # Chỉ lưu frame theo interval
                if frame_count % frame_interval == 0:
                    # Tạo tên file frame
                    frame_filename = f"frame_{saved_count:06d}.jpg"
                    frame_path = os.path.join(output_dir, frame_filename)
                    
                    # Lưu frame
                    success = cv2.imwrite(frame_path, frame)
                    if success:
                        frame_paths.append(frame_path)
                        saved_count += 1
                        
                        # Progress indicator
                        if saved_count % 50 == 0:
                            print(f"⏳ Đã extract {saved_count} frames...")
                
                frame_count += 1
            
            print(f"✅ Hoàn thành! Đã extract {saved_count} frames")
            return frame_paths
            
        finally:
            cap.release()
    
    def extract_all_videos(self, video_dir: str = None, frame_interval: int = 1):
        """
        Extract frames từ tất cả video trong thư mục
        
        Args:
            video_dir: Thư mục chứa videos (mặc định: VIDEO_DIR)
            frame_interval: Lấy frame mỗi N frame
        """
        if video_dir is None:
            video_dir = VIDEO_DIR
        
        if not os.path.exists(video_dir):
            raise FileNotFoundError(f"Thư mục video không tồn tại: {video_dir}")
        
        # Tìm tất cả file video
        video_extensions = ['.mp4', '.avi', '.mov', '.mkv', '.wmv']
        video_files = []
        
        for file in os.listdir(video_dir):
            if any(file.lower().endswith(ext) for ext in video_extensions):
                video_files.append(os.path.join(video_dir, file))
        
        if not video_files:
            print(f"⚠️ Không tìm thấy video nào trong: {video_dir}")
            return
        
        print(f"🎬 Tìm thấy {len(video_files)} video(s)")
        
        # Extract từng video
        for video_path in sorted(video_files):
            try:
                print(f"\n{'='*50}")
                self.extract_frames(video_path, frame_interval=frame_interval)
            except Exception as e:
                print(f"❌ Lỗi extract {video_path}: {e}")
                continue
        
        print(f"\n🎉 Hoàn thành extract tất cả videos!")
    
    def get_video_info(self, video_path: str) -> dict:
        """
        Lấy thông tin chi tiết của video
        
        Args:
            video_path: Đường dẫn video
            
        Returns:
            Dict chứa thông tin video
        """
        if not os.path.exists(video_path):
            raise FileNotFoundError(f"Video không tồn tại: {video_path}")
        
        cap = cv2.VideoCapture(video_path)
        
        if not cap.isOpened():
            raise RuntimeError(f"Không thể mở video: {video_path}")
        
        try:
            fps = cap.get(cv2.CAP_PROP_FPS)
            total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
            width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
            height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
            duration = total_frames / fps if fps > 0 else 0
            
            return {
                "fps": fps,
                "total_frames": total_frames,
                "width": width,
                "height": height,
                "duration": duration,
                "file_size": os.path.getsize(video_path)
            }
        finally:
            cap.release()
    
    def list_videos(self, video_dir: str = None) -> List[str]:
        """
        Liệt kê tất cả video trong thư mục
        
        Args:
            video_dir: Thư mục chứa videos
            
        Returns:
            List of video paths
        """
        if video_dir is None:
            video_dir = VIDEO_DIR
        
        if not os.path.exists(video_dir):
            return []
        
        video_extensions = ['.mp4', '.avi', '.mov', '.mkv', '.wmv']
        video_files = []
        
        for file in os.listdir(video_dir):
            if any(file.lower().endswith(ext) for ext in video_extensions):
                video_files.append(os.path.join(video_dir, file))
        
        return sorted(video_files)

