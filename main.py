#!/usr/bin/env python3
"""
AI Contest Object Detection - Standardized Version
"""
import sys
import os
import json
import argparse
import importlib
from typing import List, Dict

# Add project root to path
project_root = os.path.dirname(__file__)
sys.path.append(project_root)

from detector import Detector
from src.data.frame_loader import FrameLoader


class ContestProcessor:
    """Main processor for AI Contest"""
    
    def __init__(self, team_code: str = "N1"):
        self.team_code = team_code
        self.detector = Detector()
        os.makedirs("output", exist_ok=True)
    
    def load_question_function(self, question_id: int):
        """Load question function dynamically"""
        try:
            module_name = f"questions.question_{question_id}"
            module = importlib.import_module(module_name)
            function_name = f"process_question_{question_id}"
            return getattr(module, function_name)
        except (ImportError, AttributeError) as e:
            print(f"❌ Error loading question {question_id}: {e}")
            return None
    
    def process_question(self, question_id: int, video_names: List[str]) -> Dict[str, List[int]]:
        """
        Process a specific question for multiple videos
        
        Args:
            question_id: Question ID (1-8)
            video_names: List of video names
            
        Returns:
            Dict with video names as keys and frame lists as values
        """
        print(f"\n🚀 PROCESSING QUESTION {question_id}")
        print("=" * 60)
        
        # Load question function
        question_func = self.load_question_function(question_id)
        if question_func is None:
            return {}
        
        results = {}
        
        for video_name in video_names:
            print(f"\n📁 Processing video: {video_name}")
            
            try:
                # Load frames
                frame_loader = FrameLoader(video_name)
                frames = frame_loader.load_frames()
                
                if not frames:
                    print(f"❌ No frames found for {video_name}")
                    results[video_name] = []
                    continue
                
                print(f"📁 Found {len(frames)} frames")
                
                valid_frames = []
                for i, (frame_index, frame_path) in enumerate(frames):
                    if i % 100 == 0:
                        print(f"⏳ Processing frame {i}/{len(frames)}")
                    
                    try:
                        # Load and detect
                        image = frame_loader.load_frame_image(frame_path)
                        detections = self.detector.detect(image)
                        
                        # Apply question logic
                        if question_func(detections):
                            valid_frames.append(frame_index)
                            
                    except Exception as e:
                        print(f"❌ Error processing frame {frame_index}: {e}")
                        continue
                
                results[video_name] = valid_frames
                print(f"✅ Found {len(valid_frames)} valid frames")
                
            except Exception as e:
                print(f"❌ Error processing {video_name}: {e}")
                results[video_name] = []
        
        return results
    
    def process_multiple_questions(self, question_ids: List[int], video_names: List[str]) -> Dict[str, Dict[str, List[int]]]:
        """
        Process multiple questions for multiple videos
        
        Args:
            question_ids: List of question IDs
            video_names: List of video names
            
        Returns:
            Dict with question IDs as keys
        """
        print(f"🏆 AI CONTEST OBJECT DETECTION")
        print("=" * 80)
        print(f"📋 Questions: {question_ids}")
        print(f"🎬 Videos: {video_names}")
        print(f"👥 Team: {self.team_code}")
        print("=" * 80)
        
        all_results = {}
        
        for question_id in question_ids:
            results = self.process_question(question_id, video_names)
            all_results[str(question_id)] = results
        
        return all_results
    
    def save_results(self, results: Dict[str, Dict[str, List[int]]], filename: str = None):
        """Save results to JSON file"""
        if filename is None:
            filename = f"output/{self.team_code}.json"
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"\n💾 Results saved to: {filename}")
        return filename
    
    def print_summary(self, results: Dict[str, Dict[str, List[int]]]):
        """Print results summary"""
        print(f"\n📊 RESULTS SUMMARY")
        print("=" * 80)
        print(f"{'Question':<10} {'Video':<15} {'Frames':<10} {'Rate':<10}")
        print("-" * 60)
        
        for question_id, question_results in results.items():
            for video_name, frames in question_results.items():
                rate = len(frames)/630*100 if frames else 0  # Assuming 630 frames per video
                print(f"{question_id:<10} {video_name:<15} {len(frames):<10} {rate:.1f}%")


def main():
    """Main function"""
    parser = argparse.ArgumentParser(description="AI Contest Object Detection")
    parser.add_argument("--question", type=int, help="Question ID (1-8)")
    parser.add_argument("--questions", nargs='+', type=int, help="Multiple question IDs")
    parser.add_argument("--video", type=str, help="Single video name")
    parser.add_argument("--videos", nargs='+', type=str, help="Multiple video names")
    parser.add_argument("--all-questions", action="store_true", help="Process all questions")
    parser.add_argument("--all-videos", action="store_true", help="Process all videos")
    parser.add_argument("--team", type=str, default="N1", help="Team code")
    
    args = parser.parse_args()
    
    # Determine questions to process
    if args.all_questions:
        question_ids = list(range(1, 9))  # 1-8
    elif args.questions:
        question_ids = args.questions
    elif args.question:
        question_ids = [args.question]
    else:
        question_ids = [1]  # Default to question 1
    
    # Determine videos to process
    if args.all_videos:
        video_names = [f"File_{i}" for i in range(1, 12)]  # File_1 to File_11
    elif args.videos:
        video_names = args.videos
    elif args.video:
        video_names = [args.video]
    else:
        video_names = ["File_1"]  # Default to File_1
    
    # Process
    processor = ContestProcessor(args.team)
    results = processor.process_multiple_questions(question_ids, video_names)
    
    # Save and print results
    processor.save_results(results)
    processor.print_summary(results)


if __name__ == "__main__":
    main()