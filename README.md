# BookVision — Nhận diện và tra cứu thông tin sách từ ảnh bìa

> Đồ án học phần **Nhập môn Công nghệ Thông tin** — Lớp 26C04, Nhóm 404  
> Trường Đại học Khoa học Tự nhiên, ĐHQG-HCM · Học kỳ 1, năm học 2026–2027

## 1. Giới thiệu

**BookVision** là ứng dụng hỗ trợ nhận diện sách và tra cứu thông tin thư mục từ hình ảnh bìa sách. Người dùng cung cấp ảnh bìa; hệ thống xử lý ảnh, trích xuất văn bản, xác định các thông tin quan trọng như tên sách và tác giả, sau đó sử dụng các dịch vụ tìm kiếm để truy xuất thông tin liên quan.

Đề tài tập trung khảo sát và kết hợp các kỹ thuật **OCR (Optical Character Recognition)**, **trích xuất từ khóa (Keyword Extraction — KWE)** và **tìm kiếm thông tin** trong một ứng dụng có giao diện trực quan.

## 2. Chức năng chính

- Nhận ảnh bìa sách làm đầu vào.
- Phát hiện vùng chứa văn bản và nhận diện ký tự trên ảnh.
- Trích xuất từ khóa, ưu tiên những vùng văn bản có khả năng là tiêu đề sách.
- Tìm kiếm và tổng hợp thông tin sách từ các nguồn dữ liệu trực tuyến.
- Hiển thị kết quả thông qua giao diện ứng dụng.

## 3. Công nghệ và phương pháp

| Thành phần | Công nghệ / phương pháp |
|---|---|
| Ngôn ngữ | Python |
| Backend | FastAPI |
| Frontend | Streamlit |
| Phát hiện vùng văn bản (OCR Detection) | PaddleOCR — DBNet |
| Nhận diện văn bản (OCR Recognition) | VietOCR |
| Trích xuất từ khóa | Underthesea (NER), cụm danh từ và trọng số theo vùng văn bản |
| Tra cứu thông tin | Google Custom Search JSON API, Google Books API |
| Hỗ trợ xử lý bổ sung | GPT API (tùy chọn) |

Hệ thống sử dụng thông tin vị trí/kích thước vùng văn bản trên ảnh để hỗ trợ xác định nội dung nổi bật, đặc biệt là tiêu đề sách.

## 4. Quy trình xử lý tổng quát

1. **Tiếp nhận ảnh:** người dùng tải ảnh bìa sách lên ứng dụng.
2. **Phát hiện văn bản:** mô hình DBNet xác định các vùng có chứa văn bản.
3. **Nhận diện ký tự:** VietOCR đọc nội dung văn bản từ các vùng đã phát hiện.
4. **Trích xuất từ khóa:** Underthesea và các quy tắc xử lý cụm danh từ xác định những cụm từ quan trọng; thông tin vùng ảnh được dùng để ưu tiên tiêu đề.
5. **Tra cứu:** hệ thống sử dụng các từ khóa để tìm thông tin qua Google Custom Search và Google Books; GPT API có thể được dùng như một phương án hỗ trợ tùy cấu hình.
6. **Hiển thị:** kết quả tra cứu được trả về giao diện Streamlit.

## 5. Dữ liệu và đánh giá

Trong quá trình thực nghiệm, nhóm xây dựng bộ dữ liệu gồm **30 ảnh bìa sách**, kèm Ground Truth phục vụ đánh giá OCR và trích xuất từ khóa.

Các tiêu chí được sử dụng trong báo cáo gồm:

- **Character Multiset F1:** đánh giá mức độ khớp của nội dung ký tự được nhận diện.
- **Token Fuzzy F1:** đánh giá mức độ khớp của các token, có xét độ tương đồng chuỗi.
- Khi đánh giá thông tin sách, điểm khớp được tính theo trọng số **70% tiêu đề** và **30% tác giả**, với ngưỡng tương đồng Levenshtein được nêu trong báo cáo là **0.75**.

Dữ liệu, Ground Truth và kết quả thực nghiệm được lưu tại thư mục Google Drive dùng chung của nhóm:

- [Thư mục tài liệu và kết quả dự án](https://drive.google.com/drive/folders/1Qtj13t-NRBFRT3NRsuiEvU0yjL82Zu4L)
- [Thư mục bộ dữ liệu](https://drive.google.com/drive/folders/1ep8QhrWKkkgUMjiLY1K9qmxFmUHF_amT)

## 6. Cài đặt và chạy chương trình

Mã nguồn dự án đang được nhóm tập hợp vào repository này. Hướng dẫn cài đặt và chạy chi tiết sẽ được cập nhật đồng bộ với cấu trúc mã nguồn thực tế.

Ứng dụng sử dụng một số dịch vụ API bên ngoài. Khi thiết lập môi trường chạy, người dùng cần tự cấu hình các API key tương ứng; **không đưa API key, mật khẩu hoặc thông tin bí mật vào repository**. GPT API là thành phần hỗ trợ tùy chọn.

## 7. Cấu trúc repository dự kiến

Cấu trúc thư mục sẽ được hoàn thiện theo đúng mã nguồn được đưa lên:

```text
Group404-BookVision/
├── README.md
├── .gitignore
├── .env.example
├── requirements.txt
├── backend/              # FastAPI và xử lý nghiệp vụ
├── frontend/             # Giao diện Streamlit
├── data/                 # Chỉ chứa dữ liệu mẫu được phép công khai
└── docs/                 # Tài liệu kỹ thuật và hướng dẫn
```

> Đây là cấu trúc định hướng; tên thư mục và tệp sẽ được điều chỉnh theo source code thực tế, tránh tạo các thư mục rỗng hoặc hướng dẫn không khớp với dự án.

## 8. Thông tin học thuật

- **Tên đề tài:** Xây dựng ứng dụng nhận diện và tìm kiếm thông tin sách từ ảnh bìa.
- **Học phần:** Nhập môn Công nghệ Thông tin.
- **Lớp:** 26C04.
- **Nhóm:** Group 404.
- **Đơn vị:** Trường Đại học Khoa học Tự nhiên, Đại học Quốc gia Thành phố Hồ Chí Minh.
- **Năm học:** 2026–2027, Học kỳ 1.

Danh sách thành viên, phân công công việc và tài liệu báo cáo chi tiết được trình bày trong báo cáo đồ án của nhóm.

## 9. Lưu ý

- Repository này phục vụ mục đích học tập và trình bày đồ án của Nhóm 404.
- Không commit file môi trường `.env`, API key, token, dữ liệu cá nhân hoặc dữ liệu có hạn chế chia sẻ.
- Thông tin cài đặt chỉ được xem là hoàn chỉnh khi đã được kiểm tra trên source code thực tế.
