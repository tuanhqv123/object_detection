"""
Utilities cho việc xuất kết quả JSON
"""
import json
import os
from typing import Dict, Any
from src.config.settings import OUTPUT_DIR


class JSONExporter:
    """Class để xuất kết quả ra file JSON"""
    
    def __init__(self):
        # Tạo thư mục output nếu chưa có
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    def export_question_result(self, question_id: int, video_results: Dict[str, list], 
                             team_code: str = "N1") -> str:
        """
        Xuất kết quả một câu hỏi ra file JSON
        
        Args:
            question_id: ID câu hỏi
            video_results: Dict mapping video_name -> list of frame indices
            team_code: Mã nhóm (mặc định "N1")
            
        Returns:
            Đường dẫn file JSON đã tạo
        """
        # Tạo cấu trúc JSON theo format yêu cầu
        result = {
            str(question_id): video_results
        }
        
        # Tên file
        filename = f"{team_code}.json"
        filepath = os.path.join(OUTPUT_DIR, filename)
        
        # Ghi file
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Đã xuất kết quả câu {question_id} ra file: {filepath}")
        return filepath
    
    def export_all_questions(self, all_results: Dict[int, Dict[str, list]], 
                           team_code: str = "N1") -> str:
        """
        Xuất kết quả tất cả câu hỏi ra file JSON
        
        Args:
            all_results: Dict mapping question_id -> video_results
            team_code: Mã nhóm
            
        Returns:
            Đường dẫn file JSON đã tạo
        """
        # Convert question_id từ int sang string
        result = {str(k): v for k, v in all_results.items()}
        
        filename = f"{team_code}.json"
        filepath = os.path.join(OUTPUT_DIR, filename)
        
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(result, f, indent=2, ensure_ascii=False)
        
        print(f"✅ Đã xuất tất cả kết quả ra file: {filepath}")
        return filepath
    
    def load_result(self, filepath: str) -> Dict[str, Any]:
        """
        Load kết quả từ file JSON
        
        Args:
            filepath: Đường dẫn file JSON
            
        Returns:
            Dict chứa kết quả
        """
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def print_result_summary(self, result: Dict[str, Any]):
        """
        In tóm tắt kết quả
        
        Args:
            result: Dict chứa kết quả
        """
        print("\n📊 TÓM TẮT KẾT QUẢ:")
        print("=" * 50)
        
        for question_id, video_results in result.items():
            print(f"\nCâu {question_id}:")
            total_frames = 0
            for video_name, frames in video_results.items():
                print(f"  {video_name}: {len(frames)} frames {frames[:10]}{'...' if len(frames) > 10 else ''}")
                total_frames += len(frames)
            print(f"  Tổng: {total_frames} frames")
        
        print("=" * 50)

