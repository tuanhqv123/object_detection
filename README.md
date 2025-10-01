# AI Contest Object Detection

Hệ thống object detection cho cuộc thi AI Contest PTITHCM.

## 🏗️ Cấu trúc Project

```
object_detection/
├── src/
│   ├── main.py                 # Entry point
│   ├── config/
│   │   └── settings.py         # Cấu hình
│   ├── data/
│   │   └── frame_loader.py     # Load frames từ video
│   ├── models/
│   │   ├── detector.py         # Base detector
│   │   └── yolo_detector.py    # YOLO implementation
│   ├── questions/
│   │   ├── base_question.py    # Base class cho câu hỏi
│   │   └── question_1.py       # Câu hỏi 1: Người + xe gắn máy
│   └── utils/
│       ├── json_utils.py       # Xuất kết quả JSON
│       └── image_utils.py      # Xử lý ảnh
├── frames_output/              # Frames đã extract từ video
├── Video_vong_loai/           # Video gốc
├── output/                    # Kết quả JSON
└── requirements.txt
```

## 🚀 Cách sử dụng

### 1. Cài đặt dependencies

```bash
pip install -r requirements.txt
```

### 2. Extract frames từ video (nếu cần)

```bash
# Xem danh sách video có sẵn
python extract_frames.py

# Xem thông tin video
python extract_frames.py --video Video_vong_loai/File_1.mp4 --info

# Extract frames từ video cụ thể
python extract_frames.py --video Video_vong_loai/File_1.mp4

# Extract tất cả video
python extract_frames.py --all

# Extract với interval (lấy mỗi 5 frame)
python extract_frames.py --video Video_vong_loai/File_1.mp4 --interval 5
```

### 3. Chạy object detection

```bash
# Chạy mặc định (câu hỏi 1 + File_1)
python src/main.py

# Hoặc chỉ định rõ
python src/main.py --question 1 --video File_1 --team N1
```

### 4. Chạy với tất cả videos

```bash
python src/main.py --question 1 --all-videos --team N1
```

### 5. Enhanced Detection (Khuyến nghị)

```bash
# Chạy enhanced detection (cải thiện 11%+ accuracy)
python src/main_enhanced.py

# So sánh normal vs enhanced
python src/main_enhanced.py --compare

# Chạy enhanced với tất cả videos
python src/main_enhanced.py --all-videos --team N1
```

### 6. Visualization

```bash
# Xem detection real-time trên video
python visualize_detection.py --video Video_vong_loai/File_1.mp4

# Xem detection trên frame cụ thể
python visualize_detection.py --frame frames_output/File_1/frame_000000.jpg

# Test enhanced vs normal detection
python test_enhanced_detection.py --video Video_vong_loai/File_1.mp4
```

## 📋 Danh sách câu hỏi

1. **Câu 1**: Người + xe gắn máy ✅
2. **Câu 2**: Người + xe đạp
3. **Câu 3**: Xe ô tô
4. **Câu 4**: 1 người + 1 xe đạp
5. **Câu 5**: Người + xe gắn máy + xe ô tô
6. **Câu 6**: Nhiều hơn 1 người
7. **Câu 7**: Nhiều hơn 1 xe gắn máy
8. **Câu 8**: Chỉ 3 người

## 📊 Format kết quả

Kết quả được xuất ra file JSON theo format:

```json
{
  "1": {
    "File_1": [0, 15, 23, 45, 67, 89, 120, 156, 189, 234]
  }
}
```

## 🔧 Cấu hình

Các thông số có thể điều chỉnh trong `src/config/settings.py`:

- `CONFIDENCE_THRESHOLD`: Ngưỡng confidence cho detection
- `YOLO_MODEL_PATH`: Đường dẫn model YOLO
- `CLASS_NAMES`: Mapping class ID -> tên class

## 📝 Ghi chú

- Model YOLO sẽ được download tự động lần đầu chạy
- Frames đã được extract sẵn trong thư mục `frames_output/`
- Kết quả được lưu trong thư mục `output/`
