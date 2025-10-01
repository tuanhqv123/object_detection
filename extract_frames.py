#!/usr/bin/env python3
"""
Script để extract frames từ video
Sử dụng: python extract_frames.py [options]
"""
import sys
import os
import argparse
from src.data.video_processor import VideoProcessor

def main():
    """Main function để extract frames"""
    parser = argparse.ArgumentParser(description="Extract frames từ video cho AI Contest")
    
    # Options
    parser.add_argument("--video", type=str, help="Đường dẫn video cụ thể")
    parser.add_argument("--all", action="store_true", help="Extract tất cả video trong Video_vong_loai/")
    parser.add_argument("--interval", type=int, default=1, help="Lấy frame mỗi N frame (mặc định: 1)")
    parser.add_argument("--info", action="store_true", help="Chỉ hiển thị thông tin video")
    
    args = parser.parse_args()
    
    # Khởi tạo processor
    processor = VideoProcessor()
    
    print("🎬 AI CONTEST - VIDEO FRAME EXTRACTOR")
    print("=" * 50)
    
    try:
        if args.info:
            # Chỉ hiển thị thông tin
            if args.video:
                # Thông tin video cụ thể
                if not os.path.exists(args.video):
                    print(f"❌ Video không tồn tại: {args.video}")
                    return
                
                info = processor.get_video_info(args.video)
                print(f"📊 Thông tin video: {os.path.basename(args.video)}")
                print(f"   - FPS: {info['fps']:.2f}")
                print(f"   - Kích thước: {info['width']}x{info['height']}")
                print(f"   - Tổng frames: {info['total_frames']}")
                print(f"   - Thời lượng: {info['duration']:.2f}s")
                print(f"   - Dung lượng: {info['file_size']/1024/1024:.2f} MB")
                
                # Ước tính số frames sẽ extract
                estimated_frames = info['total_frames'] // args.interval
                print(f"   - Frames sẽ extract: ~{estimated_frames}")
                
            else:
                # Thông tin tất cả video
                videos = processor.list_videos()
                if not videos:
                    print("❌ Không tìm thấy video nào trong Video_vong_loai/")
                    return
                
                print(f"📁 Tìm thấy {len(videos)} video(s):")
                print("-" * 50)
                
                total_frames = 0
                total_duration = 0
                
                for video_path in videos:
                    info = processor.get_video_info(video_path)
                    estimated_frames = info['total_frames'] // args.interval
                    
                    print(f"📹 {os.path.basename(video_path)}")
                    print(f"   - Frames: {info['total_frames']} → {estimated_frames} (interval {args.interval})")
                    print(f"   - Thời lượng: {info['duration']:.2f}s")
                    print(f"   - Kích thước: {info['width']}x{info['height']}")
                    print()
                    
                    total_frames += estimated_frames
                    total_duration += info['duration']
                
                print(f"📊 Tổng kết:")
                print(f"   - Tổng frames sẽ extract: ~{total_frames}")
                print(f"   - Tổng thời lượng: {total_duration:.2f}s")
                print(f"   - Ước tính dung lượng: ~{total_frames * 0.1:.1f} MB")
        
        elif args.video:
            # Extract video cụ thể
            if not os.path.exists(args.video):
                print(f"❌ Video không tồn tại: {args.video}")
                return
            
            print(f"🎯 Extract video: {os.path.basename(args.video)}")
            print(f"📊 Interval: {args.interval}")
            print()
            
            frame_paths = processor.extract_frames(args.video, frame_interval=args.interval)
            print(f"\n✅ Hoàn thành! Đã extract {len(frame_paths)} frames")
            print(f"📁 Lưu tại: frames_output/{os.path.splitext(os.path.basename(args.video))[0]}/")
        
        elif args.all:
            # Extract tất cả video
            print("🎯 Extract tất cả video trong Video_vong_loai/")
            print(f"📊 Interval: {args.interval}")
            print()
            
            processor.extract_all_videos(frame_interval=args.interval)
        
        else:
            # Không có option nào được chọn
            print("❌ Vui lòng chọn một trong các options:")
            print("   --video PATH    : Extract video cụ thể")
            print("   --all          : Extract tất cả video")
            print("   --info         : Hiển thị thông tin video")
            print()
            print("📖 Ví dụ:")
            print("   python extract_frames.py --all")
            print("   python extract_frames.py --video Video_vong_loai/File_1.mp4")
            print("   python extract_frames.py --info --all")
            print("   python extract_frames.py --all --interval 2")
    
    except Exception as e:
        print(f"❌ Lỗi: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
