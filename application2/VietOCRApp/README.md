# BookVision — application2

Đây là phiên bản ứng dụng Streamlit dùng để nhận dạng chữ trên ảnh bìa sách, trích xuất từ khóa bằng Underthesea NER + noun phrases và tra cứu sách qua Google Books.

## Công nghệ

- PaddleOCR: phát hiện vùng văn bản trên ảnh.
- VietOCR: nhận dạng chữ trong từng vùng.
- Underthesea NER + noun phrases: trích xuất các cụm từ khóa.
- Google Books Volumes API: tra cứu sách và trả về thông tin ấn phẩm.
- Streamlit: giao diện tải ảnh, xem kết quả OCR, chỉnh truy vấn và tra cứu.

## Cách hoạt động

1. Tải ảnh bìa sách lên ứng dụng.
2. PaddleOCR phát hiện các vùng có chữ.
3. VietOCR nhận dạng nội dung trong từng vùng; vùng có độ tin cậy thấp được thử nhận dạng lại sau khi tăng tương phản, làm nét và phóng to.
4. Các vùng OCR được gom nhóm theo khoảng cách và sắp xếp theo thứ tự đọc.
5. Underthesea NER + noun phrases trích xuất tối đa 5 cụm từ khóa.
6. Cụm từ khóa xếp hạng cao nhất được điền vào ô tìm kiếm. Các cụm còn lại được dùng để xếp hạng lại kết quả Google Books đã trả về.

## Cài đặt và chạy từ source trên Windows

Yêu cầu Python 3.11. Mở PowerShell tại thư mục này:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m streamlit run streamlit_app.py
```

Mở địa chỉ local mà Streamlit hiển thị trong terminal.

Lần chạy OCR đầu tiên có thể cần tải model của PaddleOCR và VietOCR, vì vậy cần kết nối Internet. Thiết bị có CUDA phù hợp có thể được dùng; nếu không, ứng dụng chạy trên CPU.

### Google Books API key

API key không bắt buộc cho các lượt gọi thông thường. Nếu gặp HTTP 429 hoặc muốn sử dụng quota của dự án Google Cloud, đặt biến môi trường trước khi chạy:

```powershell
$env:GOOGLE_BOOKS_API_KEY = "your-api-key"
python -m streamlit run streamlit_app.py
```

Không commit API key vào GitHub.

## Kiểm thử

```powershell
python -m unittest discover -s . -p "test_*.py"
```

## Lưu ý về bản source trên GitHub

Repository chỉ chứa mã nguồn và file cấu hình cần thiết. Python runtime, thư viện đã cài, DLL, cache và trọng số model không được đưa lên GitHub để tránh làm repository quá nặng.

Hai file `Start_VietOCR.bat` và `Install_Underthesea.bat` ở thư mục cha dành cho bản portable có kèm thư mục `application2/Python` và `application2/models`. Các thư mục đó không có trong bản source-only trên GitHub, nên hãy chạy theo hướng dẫn tạo môi trường ảo ở trên khi tải source.

Trong bản portable, `Install_Underthesea.bat` thực tế cài toàn bộ dependency trong `requirements.txt`, không chỉ riêng Underthesea.
