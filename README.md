# AI Contest Object Detection

Hệ thống object detection cho cuộc thi AI Contest PTITHCM.

## 🚀 Hướng dẫn nhanh

```bash
# 1. Cài đặt dependencies
pip install -r requirements.txt

# 2. Extract frames từ video (BẮT BUỘC)
python extract_frames.py --all --interval 2

# 3. Chạy object detection
python main.py --questions 1 2 --videos File_1 File_6 --team N1
```

**📁 Kết quả:** File JSON trong thư mục `output/`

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

### 2. Extract frames từ video (BẮT BUỘC)

**⚠️ QUAN TRỌNG**: Trước khi chạy object detection, bạn PHẢI extract frames từ video trước!

```bash
# 🔍 Xem thông tin tất cả video (khuyến nghị chạy trước)
python extract_frames.py --info --all

# 📹 Xem thông tin video cụ thể
python extract_frames.py --video Video_vong_loai/File_1.mp4 --info

# 🎯 Extract frames từ video cụ thể
python extract_frames.py --video Video_vong_loai/File_1.mp4

# 🚀 Extract tất cả video (khuyến nghị)
python extract_frames.py --all

# ⚡ Extract với interval (lấy mỗi 2 frame - nhanh hơn)
python extract_frames.py --all --interval 2

# 📊 Extract với interval cao (lấy mỗi 5 frame - rất nhanh)
python extract_frames.py --all --interval 5
```

**📝 Lưu ý:**
- **Interval 1**: Lấy tất cả frames (chất lượng cao nhất, chậm nhất)
- **Interval 2**: Lấy mỗi 2 frame (cân bằng tốc độ/chất lượng) ⭐ **Khuyến nghị**
- **Interval 5**: Lấy mỗi 5 frame (nhanh nhất, có thể bỏ sót)

**💾 Kết quả:**
- Frames được lưu trong `frames_output/File_X/frame_XXXXXX.jpg`
- Mỗi video sẽ có thư mục riêng

### 3. Chạy object detection

```bash
# 🎯 Chạy mặc định (câu hỏi 1 + File_1)
python main.py

# 📋 Chỉ định rõ câu hỏi và video
python main.py --question 1 --video File_1 --team N1

# 🚀 Chạy nhiều câu hỏi cùng lúc
python main.py --questions 1 2 --videos File_1 File_6 --team N1

# 🌟 Chạy tất cả câu hỏi với tất cả video
python main.py --all-questions --all-videos --team N1

# ⚡ Chạy câu hỏi cụ thể với tất cả video
python main.py --question 1 --all-videos --team N1
```

**📝 Các options:**
- `--question N`: Chạy câu hỏi N (1-8)
- `--questions N M`: Chạy nhiều câu hỏi
- `--video File_X`: Chạy video cụ thể
- `--videos File_X File_Y`: Chạy nhiều video
- `--all-questions`: Chạy tất cả 8 câu hỏi
- `--all-videos`: Chạy tất cả 11 video
- `--team CODE`: Mã đội (mặc định: N1)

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
