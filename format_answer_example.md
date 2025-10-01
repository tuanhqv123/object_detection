# AI CONTEST

# DẠNG CÂU HỎI VÀ ĐỊNH DẠNG FILE BÀI LÀM

Ban Tổ Chức (BTC) gửi thí sinh tập file video có phần mở rộng là mp4 và bộ câu hỏi về
các đối tượng cần xác định.

Các thí sinh chạy chương trình để trả lời câu hỏi và gửi file kết quả về BTC theo định dạng
sau:

1. Loại file: json
2. Tên file: mã số nhóm
3. Nội dung file:
    {mã_câu_hỏi:
       {tên_video: [frame_1, frame_2, frame_3, ...]
       }
    }
    Trong đó:
       mã_câu_hỏi: thứ tự của câu hỏi
       tên_video: tên video có chứa đối tượng
       [frame_1, frame_2, frame_3, ...]: danh sách các frame chứa đối tượng.

**Kết quả được đánh giá bằng 2 độ đo: F1 và Accuracy.**

**Lưu ý:** BTC không cung cấp thông tin về FPS (Frames Per Second), chỉ cung cấp video,
các đội thi tự xác định.

Ví dụ:
BTC gửi tập file video gồm:

1. istockphoto- 528460032 - 640_adpp_is.mp4.
2. cam8 - test.mp4.

Câu hỏi:

1. Liệt kê các video và các khung hình của chúng có chứa đối tượng xe ô tô, không
    phân biệt chủng loại xe cũng như màu sắc của xe.
2. Liệt kê các video và các khung hình của chúng có chứa đối tượng xe ô tô màu trắng.


**File nộp bài của nhóm N1 như sau:**

- Tên file: N1.json
- Nội dung file N1.json
{
"1": {
"istockphoto- 528460032 - 640_adpp_is": [0, 1, 2, 3, 4],
"cam8 - test": [2, 3, 4, 20, 21]
},
"2": {
"cam8 - test": [9, 10, 11, 12]
},
}

**Nếu đáp án của BTC là:**

```
STT Tên video Tổng số frame
1 "istockphoto- 528460032 - 640_adpp_is" 10
```
```
2 "cam8 - test" 30
```
## {

## "1": {

"istockphoto- 528460032 - 640_adpp_is": [0, 1, 2],
"cam8 - test": [2, 3, 4, 20, 21, 22]
},
"2": {
"cam8 - test": [9, 10, 11]
},
}


**Khi đó điểm của nhóm N1 được tính như sau:**
Câu 1:

```
Kết quả của nhóm N1 Kết quả của BTC
"istockphoto- 528460032 - 640_adpp_is":
[0, 1, 2, 3, 4],
"cam8 - test": [2, 3, 4, 20, 21]
```
```
"istockphoto- 528460032 - 640_adpp_is":
[0, 1, 2],
"cam8 - test": [2, 3, 4, 20, 21, 22]
```
```
Precision = (3 + 5) / ( 5 + 5) = 0.
Recall = (3 + 5) / (3 + 6) = 0.
F1 = 2 * Precision * Recall / (Precision + Recall) = 2 * 0.8 * 0.889 / (0.8 + 0.889)
= 0.
Accuracy = (8 + 29) / (10 + 30) = 0.
```
Câu 2:

```
Kết quả của nhóm N1 Kết quả của BTC
"2": {"cam8 - test": [9, 10, 11, 12]
}
```
```
"2": {"cam8 - test": [9, 10, 11]
}
```
```
Precision = (0 + 3) / (0 + 4) = 0.
Recall = (0 + 3) / (0 + 3) = 1
F1 = 2 * Precision * Recall / (Precision + Recall) = 2 * 0.75 * 1 / (0.75 + 1) = 0.
Accuracy = (3 + 36) / (10 + 30) = 0.
```
Kết quả chung bài thi của nhóm N1:
F1 = (0.842 + 0.857) / 2 = 0.
Accuracy = (0.925 + 0.975) / 2 = 0.
