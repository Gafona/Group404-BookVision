# BookVision — Nhận diện và tra cứu thông tin sách từ ảnh bìa

> Đồ án học phần **Nhập môn Công nghệ Thông tin** — Lớp 26C04, Nhóm 404  
> Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM · Học kỳ 1, năm học 2026–2027

## 1. Giới thiệu

**BookVision** là ứng dụng nhận diện nội dung trên ảnh bìa sách, trích xuất thông tin và từ khóa, sau đó tra cứu các đầu sách liên quan trên Google Books.

Repository lưu mã nguồn phiên bản **application2**. Đây là phiên bản làm lại, trong đó thay đổi quan trọng là cơ chế trích xuất từ khóa bằng **Underthesea NER + noun phrases** và nguyên tắc chọn cụm truy vấn từ kết quả trích xuất, thay vì đưa toàn bộ văn bản OCR vào truy vấn.

## 2. Chức năng hiện có trong source

- Tải ảnh bìa sách (JPG, JPEG, PNG, WEBP, BMP).
- Phát hiện vùng văn bản bằng PaddleOCR và nhận dạng bằng VietOCR.
- Gom các vùng OCR gần nhau, sắp xếp theo thứ tự đọc và xếp hạng cụm theo diện tích bounding box.
- Trích xuất tên sách, tác giả, nhà xuất bản và ISBN bằng quy tắc.
- Trích xuất thực thể và cụm danh từ bằng Underthesea.
- Dùng cụm từ khóa xếp hạng cao nhất làm truy vấn Google Books; các cụm còn lại hỗ trợ xếp hạng lại kết quả.
- Cho phép người dùng xem/chỉnh cụm truy vấn trước khi tìm kiếm và hiển thị metadata sách.

## 3. Nguyên tắc chọn dữ liệu và truy vấn

Theo mã nguồn application2:

1. Văn bản OCR được gom thành các nhóm dựa trên vị trí bounding box.
2. Các nhóm được xếp hạng theo diện tích bounding box; nhóm lớn hơn được ưu tiên khi suy ra trường tiêu đề.
3. Khi tạo nguồn đầu vào cho KWE, các dòng mang nhãn tác giả, nhà xuất bản, người dịch và ISBN bị loại khỏi tập ứng viên.
4. UndertheseaNerExtractor trích xuất named entities và noun phrases, ưu tiên thực thể, loại trùng và giới hạn số lượng từ khóa.
5. search_terms chỉ lấy phần tử đầu tiên của danh sách keywords. Nếu KWE không trả về từ khóa, truy vấn không tự động fallback sang toàn bộ OCR text.
6. Sau một lần gọi Google Books API, các từ khóa còn lại được dùng để rerank kết quả cục bộ; không tạo thêm truy vấn API cho từng từ khóa.

Chi tiết nằm trong VietOCRApp/ocr_pipeline.py, VietOCRApp/app/kwe/, VietOCRApp/app/text_grouping.py, VietOCRApp/google_books.py và các file test.

## 4. Công nghệ

| Thành phần | Công nghệ trong source |
|---|---|
| Ngôn ngữ | Python |
| Giao diện | Streamlit |
| OCR detection | PaddleOCR |
| OCR recognition | VietOCR |
| Keyword extraction | Underthesea NER + noun phrases |
| Tra cứu sách | Google Books Volumes API |
| Xử lý ảnh | OpenCV, Pillow, NumPy |
| Cấu hình OCR | YAML |

README này mô tả source application2 đã kiểm tra; không mô tả FastAPI, Google Custom Search hoặc GPT API là thành phần đang được triển khai trong source này.

## 5. Cấu trúc repository

```text
Group404-BookVision/
├── README.md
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

## 6. Cài đặt và chạy trên Windows

Yêu cầu: Windows, Python 3.10 hoặc 3.11 và Internet để tải model OCR ở lần chạy đầu tiên cũng như tra cứu Google Books.

Mở PowerShell tại thư mục application2/VietOCRApp:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

Mở địa chỉ local Streamlit hiển thị trong terminal, tải ảnh bìa và chọn **Nhận dạng và trích từ khóa**. Tham khảo thêm application2/VietOCRApp/README.md.

Hai file BAT ở thư mục gốc được thiết kế cho bản portable có kèm Python runtime; bản source-only trong repository không bao gồm runtime đó.

### Google Books API key (không bắt buộc)

Ứng dụng có thể gọi Google Books API không cần API key. Nếu gặp HTTP 429 hoặc muốn dùng quota của dự án Google Cloud, đặt biến môi trường trước khi chạy:

```powershell
$env:GOOGLE_BOOKS_API_KEY = "your-api-key"
python -m streamlit run streamlit_app.py
```

Không commit API key hoặc thông tin bí mật vào repository.

## 7. Kiểm thử

Tại thư mục application2/VietOCRApp, sau khi cài dependency:

```powershell
python -m unittest discover -s . -p "test_*.py"
```

Các test hiện có kiểm tra nguyên tắc dùng KWE output làm search terms, không fallback sang OCR text khi KWE rỗng, và hành vi của Underthesea NER extractor.

## 8. Prompts và nhật ký phát triển

Các prompt đã sử dụng trong quá trình phát triển, thử nghiệm OCR, đánh giá KWE và hoàn thiện application2 được lưu riêng tại **[PROMPT_LOGS.md](PROMPT_LOGS.md)**. Tài liệu gồm 79 prompt thuộc 4 phiên làm việc, sắp xếp theo thời gian; thông tin nhạy cảm và đường dẫn máy cá nhân đã được che/chuẩn hóa.

## 9. Dữ liệu và tài liệu đồ án

- [Thư mục tài liệu và kết quả dự án](https://drive.google.com/drive/folders/1Qtj13t-NRBFRT3NRsuiEvU0yjL82Zu4L)
- [Thư mục bộ dữ liệu](https://drive.google.com/drive/folders/1ep8QhrWKkkgUMjiLY1K9qmxFmUHF_amT)

Báo cáo đồ án chứa thông tin học thuật, danh sách thành viên, phân công và kết quả thực nghiệm chi tiết.

## 10. Lưu ý

Bản source-only không bao gồm Python runtime, site-packages, DLL, cache hoặc trọng số model. Các thành phần này được cài đặt/tải riêng theo hướng dẫn. Không đưa môi trường ảo, cache, API key, token hoặc dữ liệu không được phép công khai vào repository.

Repository phục vụ mục đích học tập và trình bày đồ án của Nhóm 404.
