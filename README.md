# BookVision — Nhận diện và tìm kiếm sách từ ảnh bìa

> Đồ án 2 · Khoa học Máy tính · Kỳ 1, năm học 2026–2027  
> Nhóm 404 · Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM

## Giới thiệu

**BookVision** là ứng dụng xử lý ảnh bìa sách theo luồng:

`Ảnh bìa → OCR → KWE → Search`

Mục tiêu là nhận dạng văn bản trên bìa sách, trích xuất thông tin quan trọng như tiêu đề và tác giả, sau đó dùng thông tin đó để tra cứu ấn phẩm.

Repository này lưu mã nguồn **application2** cùng nhật ký prompt trong quá trình phát triển.

## Công nghệ trong source application2

| Thành phần | Công nghệ |
|---|---|
| Ngôn ngữ | Python |
| Giao diện | Streamlit |
| OCR detection | PaddleOCR |
| OCR recognition | VietOCR |
| KWE | Underthesea NER + noun phrases |
| Tra cứu sách | Google Books Volumes API |
| Xử lý ảnh | OpenCV, Pillow, NumPy |
| Cấu hình | YAML |

## Cấu trúc repository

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

## Cài đặt và chạy trên Windows

Yêu cầu Python 3.11. Mở PowerShell tại thư mục `application2/VietOCRApp`:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

Sau khi Streamlit khởi động, mở địa chỉ local được hiển thị trong terminal và tải ảnh bìa sách lên giao diện.

### Google Books API key

Ứng dụng có thể gọi Google Books API mà không cần API key. Nếu gặp HTTP 429 hoặc cần dùng quota của dự án Google Cloud, có thể cấu hình biến môi trường:

```powershell
$env:GOOGLE_BOOKS_API_KEY = "your-api-key"
python -m streamlit run streamlit_app.py
```

Không commit API key hoặc thông tin bí mật vào repository.

## Kiểm thử

Tại thư mục `application2/VietOCRApp`:

```powershell
python -m unittest discover -s . -p "test_*.py"
```

## Tài liệu đồ án và prompt

- [PROMPT_LOGS.md](PROMPT_LOGS.md): các prompt được ghi lại trong quá trình phát triển và thử nghiệm.
- [Thư mục tài liệu, báo cáo và kết quả thực nghiệm](https://drive.google.com/drive/folders/1Qtj13t-NRBFRT3NRsuiEvU0yjL82Zu4L)
- [Thư mục dataset 30 ảnh bìa sách](https://drive.google.com/drive/folders/1ep8QhrWKkkgUMjiLY1K9qmxFmUHF_amT)

Báo cáo đã trình bày danh sách thành viên, phân công, dataset, phương pháp đánh giá, bảng kết quả OCR/KWE, phân tích và kết luận. Vì vậy repository không lặp lại các bảng và nội dung báo cáo trong một tài liệu kết quả riêng.

## Phạm vi phiên bản mã nguồn

Trong repository này, nhóm chia sẻ phiên bản **application2** mà nhóm đã phát triển. Ở phiên bản này, nhóm sử dụng Streamlit cho giao diện, PaddleOCR và VietOCR cho OCR, Underthesea cho KWE và Google Books API để tra cứu sách.

Trong báo cáo, nhóm có trình bày thêm kiến trúc FastAPI, Google Search/Google Books và GPT API dự phòng. Tuy nhiên, các thành phần FastAPI, Google Custom Search JSON API và GPT API chưa nằm trong phần mã nguồn application2 được đưa lên repository lần này. Nhóm ghi rõ điểm này để người đọc phân biệt giữa nội dung trình bày trong báo cáo và phiên bản mã nguồn được chia sẻ tại đây.

Để giảm dung lượng, nhóm không đưa Python runtime, các thư viện đã cài (site-packages), DLL, cache và trọng số model vào repository. Khi chạy dự án, người dùng cài các thư viện và tải model theo hướng dẫn ở trên.
