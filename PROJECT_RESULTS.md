# Kết quả và phương pháp đánh giá — BookVision

> Tài liệu này tổng hợp các thông tin và số liệu được thể hiện trong slide thuyết trình 10 trang của Nhóm 404. Các số liệu được ghi nhận theo slide, không phải benchmark được chạy lại trong lần cập nhật tài liệu này.

## 1. Dataset đánh giá

Slide trang 4 mô tả bộ dữ liệu gồm 30 ảnh bìa sách được thiết kế có chủ đích:

| Thuộc tính | Mô tả |
|---|---|
| Quy mô | 30 ảnh bìa sách |
| Nhóm nội dung | 6 nhóm: Chính trị–Pháp luật; SGK–Giáo trình–CNTT; Văn học–Nghệ thuật; Kinh doanh–Kỹ năng–Tâm lý; Thiếu nhi; Ngoại ngữ–Luyện thi |
| Độ khó | Dễ: 9 ảnh; Trung bình: 10 ảnh; Khó: 11 ảnh |
| Ngôn ngữ | 27/30 ảnh tiếng Việt hoặc song ngữ Việt–Anh; 3 ảnh đa ngữ (Đức, Trung, Nhật) |
| Trường hợp thử thách | Tác giả là tổ chức, nhiều vai trò trên bìa, tên gốc song song tên Việt, thông tin phiên bản, slogan dễ nhầm tiêu đề |

Slide cũng ghi loại trừ ảnh mờ, mất nét, bị che hoặc cắt chữ. Ground truth tập trung vào chữ xuất bản và nội dung chính, bỏ các họa tiết nền như mã nhị phân hoặc công thức. Slide kết luận nêu 30 ảnh được dùng để đánh giá, không dùng để train.

## 2. Đánh giá OCR

### 2.1. Kết quả được trình bày

Slide trang 5 báo cáo F1 score:

| OCR | F1 score |
|---|---:|
| Tesseract | 60,49% |
| EasyOCR | 69,74% |
| PaddleOCR | 72,94% |
| RapidOCR | 72,97% |
| **VietOCR + PaddleOCR** | **82,39%** |

### 2.2. Công thức

Chấm riêng từng ảnh:

- Precision = số ký tự khớp / số ký tự OCR dự đoán.
- Recall = số ký tự khớp / số ký tự ground truth.
- F1 = `2 × Precision × Recall / (Precision + Recall)`.
- Nếu Precision + Recall bằng 0 thì F1 bằng 0.

Tổng hợp theo Macro F1: lấy trung bình F1 của 30 ảnh, mỗi ảnh có trọng số như nhau.

### 2.3. Lý do chọn độ đo theo slide

- **CER:** slide nêu có thể vượt 100% khi OCR sinh chữ thừa.
- **WER:** sai một dấu tiếng Việt có thể khiến cả từ bị tính là sai, làm điểm bị phóng đại.
- **Exact Match:** quá nghiêm ngặt; văn bản trên bìa sách có nhiều thành phần nên kết quả gần như luôn bằng 0.

## 3. Đánh giá Keyword Extractor (KWE)

### 3.1. Kết quả được trình bày

Slide trang 7 so sánh Token Fuzzy F1:

| KWE | Token Fuzzy F1 |
|---|---:|
| YAKE | 13,07% |
| TextRank | 19,88% |
| KeyBERT | 20,33% |
| RAKE | 24,86% |
| **Underthesea NER + cụm danh từ** | **26,66%** |

### 3.2. Ground truth và trọng số

Slide trang 8 xác định ground truth gồm:
- Tên tác phẩm (tiêu đề).
- Tên tác giả.

Điểm mỗi ảnh:

`Score_KWE(i) = 0.7 × F1_Title(i) + 0.3 × F1_Author(i)`

Điểm toàn bộ dataset:

`Score_KWE = (1/N) × Σ Score_KWE(i)`, với N là số ảnh đánh giá.

### 3.3. Fuzzy matching

- Chuẩn hóa văn bản và tách token.
- Tính độ tương đồng hai token theo Levenshtein:

`sim(p,g) = 1 - Levenshtein(p,g) / max(|p|, |g|)`

- Hai token được xem là khớp khi `sim(p,g) ≥ 0.75`.
- Mỗi token trong ground truth chỉ được khớp tối đa một lần.

Công thức F1 cho từng trường theo slide:

`F1 = 2 × Precision × Recall / (Precision + Recall)`

Trong đó Precision = `|TP|/|P|`, Recall = `|TP|/|G|`; P là tập token dự đoán, G là tập token chuẩn, TP là các cặp token được fuzzy-match một-một vượt ngưỡng.

## 4. Kết quả tổng kết

Slide trang 10 nêu ba con số chính:

| Hạng mục | Kết quả |
|---|---:|
| OCR — VietOCR + PaddleOCR, Macro F1 | **82,39%** |
| KWE — Underthesea NER + cụm danh từ, Token Fuzzy F1 | **26,66%** |
| Dataset đánh giá | **30 ảnh** |

## 5. Phạm vi Search: phân biệt slide và source code

Có khác biệt giữa phần trình bày và mã nguồn hiện được lưu trong repository:

- **Slide trang 3 và trang 9:** mô tả bước Search bằng Google Search API.
- **Source application2:** module `google_books.py` gọi endpoint Google Books Volumes API; giao diện Streamlit cũng ghi rõ “Tra cứu Google Books”.

Vì vậy, tài liệu GitHub ghi nhận cả hai thông tin và không khẳng định source hiện tại đã triển khai Google Search API. Nếu nhóm muốn mô tả đúng bản demo thực tế, cần xác nhận API đã dùng trong buổi thuyết trình và quyết định có cập nhật slide hay source hay không.

## 6. Ghi chú về ảnh ghi chú Excel

Ảnh ghi chú có các ý: dùng Precision/Recall và F1-score cho đánh giá; fuzzy matching từ khóa dựa trên khoảng cách Levenshtein; xem xét bounding box khi tìm bìa sách; và đặt câu hỏi về cách chia ảnh theo tiêu chí. Những ý có công thức hoặc số liệu cụ thể đã được đối chiếu với slide và ghi ở các mục trên. Riêng ghi chú “6 tiêu chí chia ảnh thành các tập theo tiêu chí” chưa đủ rõ để xác định đó là sáu nhóm thể loại hay sáu tiêu chí phân tập độc lập; tài liệu không tự suy diễn thêm ngoài mô tả dataset trên slide.
