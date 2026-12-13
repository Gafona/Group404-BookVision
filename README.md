# BookVision — Nhận diện và tìm kiếm sách từ ảnh bìa

> Đồ án 2 · Khoa học Máy tính · Kỳ 1, năm học 2026–2027  
> Nhóm 404 · Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM

## Giới thiệu

**BookVision** là ứng dụng xử lý ảnh bìa sách theo luồng:

`Ảnh bìa → OCR → KWE → Search`

Ứng dụng nhận dạng văn bản trên bìa sách, trích xuất các cụm từ khóa quan trọng rồi dùng chúng để tra cứu thông tin sách.

Repository này lưu mã nguồn phiên bản **application2** và các prompt nhóm đã sử dụng trong quá trình phát triển.

## Công nghệ sử dụng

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
        ├── .gitignore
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

Ứng dụng có thể gọi Google Books API mà không cần API key. Nếu gặp HTTP 429 hoặc muốn dùng quota của dự án Google Cloud, có thể cấu hình biến môi trường:

```powershell
$env:GOOGLE_BOOKS_API_KEY = "your-api-key"
python -m streamlit run streamlit_app.py
```

Không đưa API key hoặc thông tin bí mật vào repository.

## Kiểm thử

Tại thư mục `application2/VietOCRApp`:

```powershell
python -m unittest discover -s . -p "test_*.py"
```

Hai file `.bat` được giữ lại cho bản đóng gói portable có kèm thư mục `Python` và `models`. Các thư mục này không nằm trong bản source đăng trên GitHub, vì vậy khi tải repository về, nhóm khuyến nghị chạy theo hướng dẫn tạo môi trường ảo ở trên thay vì chạy trực tiếp các file `.bat`.

## Tài liệu đồ án và prompt

- [PROMPT_LOGS.md](PROMPT_LOGS.md): prompt trong quá trình phát triển và thử nghiệm.
- [Thư mục tài liệu và báo cáo đồ án](https://drive.google.com/drive/folders/1Qtj13t-NRBFRT3NRsuiEvU0yjL82Zu4L)
- [Thư mục dataset 30 ảnh bìa sách](https://drive.google.com/drive/folders/1ep8QhrWKkkgUMjiLY1K9qmxFmUHF_amT)

Báo cáo đã trình bày danh sách thành viên, phân công, dataset, phương pháp đánh giá, bảng kết quả OCR/KWE và phần phân tích. Vì vậy nhóm không lặp lại các nội dung này trong README.

## Phạm vi phiên bản mã nguồn

Trong repository này, nhóm chia sẻ phiên bản **application2**. Phiên bản này sử dụng Streamlit cho giao diện, PaddleOCR và VietOCR cho OCR, Underthesea cho KWE và Google Books API để tra cứu sách.

Trong báo cáo, nhóm có trình bày thêm kiến trúc FastAPI, Google Search/Google Books và GPT API dự phòng. Các thành phần FastAPI, Google Custom Search JSON API và GPT API chưa nằm trong phần mã nguồn application2 được đưa lên repository lần này. Nhóm ghi rõ để người đọc phân biệt nội dung trình bày trong báo cáo với phiên bản mã nguồn được chia sẻ tại đây.

Để giảm dung lượng, nhóm không đưa Python runtime, các thư viện đã cài, DLL, cache và trọng số model vào repository. Khi chạy dự án, người dùng cài thư viện và tải model theo hướng dẫn ở trên.
