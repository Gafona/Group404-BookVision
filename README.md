# BookVision — Đọc và tìm kiếm bìa sách

> Đồ án 2 · Khoa học Máy tính · Nhập môn Công nghệ Thông tin · Kỳ 1, năm học 2026–2027  
> Nhóm 404 · Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM

## 1. Giới thiệu

**BookVision** là ứng dụng đọc nội dung trên ảnh bìa sách, nhận dạng văn bản (OCR), trích xuất từ khóa (KWE) và sử dụng thông tin đó để tìm kiếm sách.

Dự án tập trung vào hai bài toán:
- **OCR:** nhận dạng chữ trên bìa sách trong điều kiện bố cục, phông chữ và nền khác nhau.
- **KWE:** chọn những cụm từ có khả năng đại diện cho tên tác phẩm và tác giả, thay vì dùng toàn bộ văn bản OCR làm truy vấn.

Repository hiện lưu mã nguồn phiên bản **application2**. Mã nguồn này sử dụng **Underthesea NER + noun phrases** cho KWE.

## 2. Luồng xử lý

Theo sơ đồ trình bày đồ án:

`Ảnh bìa sách → OCR → KWE → Search`

1. **Ảnh đầu vào:** người dùng tải ảnh bìa sách lên.
2. **OCR:** PaddleOCR phát hiện vùng văn bản (text detection), VietOCR nhận dạng nội dung trong các vùng đó.
3. **KWE:** Underthesea NER kết hợp trích xuất cụm danh từ để lấy các cụm từ khóa.
4. **Search:** dùng cụm truy vấn để tra cứu sách, sau đó hiển thị kết quả.

**Lưu ý về tên dịch vụ tìm kiếm:** slide thuyết trình mô tả bước Search là *Google Search API*. Tuy nhiên, mã nguồn `application2` hiện có trong repository gọi **Google Books Volumes API** trực tiếp. Vì vậy README phân biệt rõ nội dung đã trình bày với dịch vụ thực sự được triển khai trong source; không xem hai API là một.

## 3. Dataset

Theo slide thuyết trình, bộ dữ liệu đánh giá gồm **30 ảnh bìa sách**, được thiết kế có chủ đích:

- **6 nhóm nội dung:** Chính trị–Pháp luật; SGK–Giáo trình–CNTT; Văn học–Nghệ thuật; Kinh doanh–Kỹ năng–Tâm lý; Thiếu nhi; Ngoại ngữ–Luyện thi.
- **3 mức độ khó:** dễ 9 ảnh, trung bình 10 ảnh, khó 11 ảnh.
- **Ngôn ngữ:** 27/30 ảnh tiếng Việt hoặc song ngữ Việt–Anh; 3 ảnh đa ngữ (Đức, Trung, Nhật).
- Có các trường hợp gây khó cho KWE/Search như tác giả là tổ chức, nhiều vai trò trên bìa, tên gốc song song tên Việt, thông tin phiên bản và slogan dễ nhầm với tiêu đề.
- Slide nêu loại trừ ảnh mờ, mất nét, bị che hoặc cắt chữ; ground truth tập trung vào chữ xuất bản và nội dung chính, không tính họa tiết nền.
- Bộ 30 ảnh được dùng để **đánh giá**, không dùng để huấn luyện, theo slide kết luận.

## 4. Kết quả thực nghiệm được trình bày

Các số liệu dưới đây được chép theo slide thuyết trình. Đây là kết quả báo cáo của đồ án, không phải kết quả benchmark được chạy lại trong lần cập nhật README này.

### 4.1. So sánh OCR

Slide báo cáo F1 score trên 30 ảnh:

| OCR | F1 score |
|---|---:|
| Tesseract | 60,49% |
| EasyOCR | 69,74% |
| PaddleOCR | 72,94% |
| RapidOCR | 72,97% |
| **VietOCR + PaddleOCR** | **82,39%** |

Slide chọn VietOCR kết hợp PaddleOCR làm cấu hình OCR chính.

### 4.2. Cách đánh giá OCR

Đánh giá theo ký tự trên từng ảnh:

- Precision = số ký tự khớp / số ký tự OCR dự đoán.
- Recall = số ký tự khớp / số ký tự ground truth.
- F1 = (2PR/(P+R)); nếu (P+R=0), F1 bằng 0.
- **Macro F1:** trung bình F1 của 30 ảnh, mỗi ảnh có trọng số như nhau.

Slide giải thích không chọn CER vì có thể vượt 100% khi OCR sinh thêm nhiều ký tự; WER có thể phóng đại lỗi khi sai một dấu tiếng Việt khiến cả từ bị tính sai; Exact Match quá nghiêm ngặt với bìa sách có nhiều chữ.

### 4.3. So sánh Keyword Extractor

Slide báo cáo **Token Fuzzy F1** như sau:

| Phương pháp KWE | Token Fuzzy F1 |
|---|---:|
| YAKE | 13,07% |
| TextRank | 19,88% |
| KeyBERT | 20,33% |
| RAKE | 24,86% |
| **Underthesea NER + cụm danh từ** | **26,66%** |

Theo slide, ground truth KWE gồm **tên tác phẩm (tiêu đề) và tên tác giả**. Điểm tổng hợp của mỗi ảnh được tính:

`Score_KWE = 0.7 × F1_Title + 0.3 × F1_Author`

Điểm toàn bộ dataset là trung bình điểm của các ảnh.

Quy tắc fuzzy matching được trình bày:
- Chuẩn hóa văn bản và tách thành token.
- Độ tương đồng hai token dựa trên khoảng cách Levenshtein:  
  `sim(p,g) = 1 - Levenshtein(p,g) / max(|p|, |g|)`.
- Hai token được xem là khớp khi độ tương đồng từ **0,75** trở lên.
- Mỗi token ground truth chỉ được ghép tối đa một lần.

### 4.4. Kết luận theo số liệu trình bày

- OCR: VietOCR + PaddleOCR đạt **82,39% F1**.
- KWE: Underthesea NER + cụm danh từ đạt **26,66% Token Fuzzy F1**.
- Dataset: **30 ảnh bìa sách** dùng để đánh giá.

Chi tiết phương pháp và các số liệu được ghi tại [PROJECT_RESULTS.md](PROJECT_RESULTS.md).

## 5. Chức năng có trong source application2

- Tải ảnh bìa sách (JPG, JPEG, PNG, WEBP, BMP).
- PaddleOCR phát hiện vùng chữ; VietOCR nhận dạng văn bản.
- Gom nhóm vùng OCR theo vị trí và xếp hạng nhóm theo bounding box.
- Trích xuất các trường như tên sách, tác giả, nhà xuất bản và ISBN bằng quy tắc.
- Underthesea NER + noun phrases trích xuất từ khóa.
- Dùng từ khóa xếp hạng cao nhất làm truy vấn ban đầu; các từ khóa còn lại hỗ trợ xếp hạng lại kết quả.
- Cho phép xem/chỉnh truy vấn và xem metadata sách trả về.

## 6. Công nghệ trong source

| Thành phần | Công nghệ |
|---|---|
| Ngôn ngữ | Python |
| Giao diện | Streamlit |
| OCR detection | PaddleOCR |
| OCR recognition | VietOCR |
| Keyword extraction | Underthesea NER + noun phrases |
| Tra cứu trong source | Google Books Volumes API |
| Xử lý ảnh | OpenCV, Pillow, NumPy |
| Cấu hình | YAML |

Không mô tả FastAPI, Google Custom Search API hoặc GPT API là thành phần đang được triển khai trong source application2 hiện có.

## 7. Cấu trúc repository

```text
Group404-BookVision/
├── README.md
├── PROJECT_RESULTS.md
├── PROMPT_LOGS.md
└── application2/
    ├── README.txt
    ├── Start_VietOCR.bat
    ├── Install_Underthesea.bat
    └── VietOCRApp/
        ├── README.md
        ├── requirements.txt
        ├── streamlit_app.py
        ├── ocr_pipeline.py
        ├── google_books.py
        ├── app/
        │   ├── text_grouping.py
        │   └── kwe/
        ├── configs/
        └── test_*.py
```

## 8. Cài đặt và chạy trên Windows

Yêu cầu: Windows, Python 3.10 hoặc 3.11 và Internet để tải model OCR ở lần chạy đầu tiên cũng như tra cứu sách.

Mở PowerShell tại `application2/VietOCRApp`:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

Mở địa chỉ local Streamlit hiển thị trong terminal, tải ảnh bìa và chọn **Nhận dạng và trích từ khóa**.

### Google Books API key (không bắt buộc trong source hiện tại)

Ứng dụng có thể gọi Google Books API không cần API key. Nếu gặp HTTP 429 hoặc muốn dùng quota của dự án Google Cloud, đặt biến môi trường:

```powershell
$env:GOOGLE_BOOKS_API_KEY = "your-api-key"
python -m streamlit run streamlit_app.py
```

Không commit API key hoặc thông tin bí mật vào repository.

## 9. Kiểm thử

Tại thư mục `application2/VietOCRApp`, sau khi cài dependency:

```powershell
python -m unittest discover -s . -p "test_*.py"
```

## 10. Prompt và tài liệu đồ án

- [Prompt Logs](PROMPT_LOGS.md): prompt trong quá trình phát triển và thử nghiệm.
- [Kết quả và phương pháp đánh giá](PROJECT_RESULTS.md): dataset, OCR F1, Token Fuzzy F1 và các số liệu trong slide.
- [Thư mục tài liệu và kết quả dự án](https://drive.google.com/drive/folders/1Qtj13t-NRBFRT3NRsuiEvU0yjL82Zu4L)
- [Thư mục bộ dữ liệu](https://drive.google.com/drive/folders/1ep8QhrWKkkgUMjiLY1K9qmxFmUHF_amT)

Danh sách thành viên và phân công đã được trình bày trong báo cáo/slide của nhóm.

## 11. Lưu ý

Bản source-only không bao gồm Python runtime, site-packages, DLL, cache hoặc trọng số model. Các thành phần này được cài đặt/tải riêng theo hướng dẫn. Repository phục vụ mục đích học tập và trình bày đồ án của Nhóm 404.
