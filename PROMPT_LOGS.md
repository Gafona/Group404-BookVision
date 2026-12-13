# Prompt Logs — BookVision

Tài liệu lưu lại các prompt người dùng trong quá trình phát triển, thử nghiệm và hoàn thiện BookVision.

- **Phạm vi:** 79 prompt thuộc 4 phiên làm việc có nhắc đến thư mục dự án `KHMT` hoặc thư mục con.
- **Thứ tự:** theo timestamp UTC.
- **Bảo mật:** API key trong prompt gốc đã được thay bằng `[REDACTED: API key]`. Đường dẫn tuyệt đối trên máy cá nhân được chuẩn hóa thành `<PROJECT_PATH>` hoặc `<LOCAL_IMAGE_PATH>` để tránh công khai thông tin máy người dùng. Nội dung yêu cầu được giữ lại.
- **Lưu ý:** Đây là prompt/log đầu vào của người dùng, không phải nhật ký đầy đủ các câu trả lời hoặc mọi thay đổi mã nguồn.

## Session 1 — OCR metrics and ground truth

Session ID: `46563b2b-4b51-4c48-8a5a-5d159ce6f1aa`

### 2026-11-29 (UTC)

**15:17:13 — Turn 0**

> có cách nào đánh giá measure của ocr không, tôi được đề xuất dùng CER và WER nhưng 2 cái đó yếu quá và giá trị của nó từ 0 -> vô cùng lận

**15:18:12 — Turn 1**

> vậy kết luận của bạn là gì

**15:19:23 — Turn 2**

> extract match là sao, mỗi ảnh tôi ra 1 dữ liệu text thôi mà

**15:20:04 — Turn 3**

> nhưng chắc gì OCR lấy được tác phẩm đầu tiên rồi tác giả kế tiếp?

**15:20:57 — Turn 4**

> nêu rõ 2 ý bạn nói ra đi

**15:21:19 — Turn 5**

> tôi dùng ANLS chuẩn hóa được không

**15:22:11 — Turn 6**

> làm sao biết được nó sẽ lấy vùng nào mà chuẩn hóa theo từng vùng nhỉ =)))

**15:25:32 — Turn 7**

> bạn nhìn ảnh ở <PROJECT_PATH>\OCR\30_images\image_1.jpg và ở <PROJECT_PATH>\OCR\30_images\image_2.jpg thử đi, nó rất khó để phân vùng và phân cụm và gán cho nó nhãn

**15:46:28 — Turn 8**

> kết thúc phiên env

**15:49:44 — Turn 9**

> còn cách nào không quan tâm thứ tự không nhỉ

**15:52:23 — Turn 10**

> vậy nó phù hợp với bìa sách hơn đúng không tại bìa sách nội dung lộn xộn hơn văn bản

**15:57:33 — Turn 11**

> giờ bạn trích xuất tất cả nội dung trong này ra 1 file <PROJECT_PATH>\OCR\30_images nhé, tất cả 30 ảnh luôn và đọc từng ảnh một, trích xuất nội dung ra 1 file để tôi làm ground truth đánh giá theo F1

**18:00:23 — Turn 12**

> giờ chạy 5 cái OCR của tôi để so sánh với 30 ảnh với ground truth và đưa ra độ chính xác

**18:03:07 — Turn 13**

> tải lại cho tesseract đi

**18:03:32 — Turn 14**

> macro f1 micro f1 là gì

**18:04:57 — Turn 15**

> cái file ocr_f1_report chia ra làm 5 file riêng với 5 cái ocr giùm tôi đi chứ dài quá

**18:08:18 — Turn 16**

> định nghĩa và cách chấm điểm macro và micro f1

**18:08:38 — Turn 17**

> bạn bị lỗi latex kìa, coi và sửa lại đi

**18:12:20 — Turn 18**

> là macro là từng cái và có trọng số như nhau, còn micro là so sánh tất cả, lấy toàn diện á hả

## Session 2 — VietOCR application and RAKE iteration

Session ID: `1843836a-3fc3-403d-8360-f156d0a8475c`

### 2026-12-02 (UTC)

**09:20:31 — Turn 0**

> cái việt ocr có chạy được application rồi á, giờ thì gom tất cả các thứ cần thiết cho application đó để vào folder riêng cho tôi

**09:21:13 — Turn 1**

> ủa quên vietOCR của toi có xử lí ảnh chưa, kiểu xử lí nghiêng, xử lí mờ đồ á

**09:23:21 — Turn 2**

> ừ vậy cần xử lí gì để tăng độ chính xác thì xử lí cho tôi, nhớ ghi chú lại trong file đó

**09:24:11 — Turn 3**

> _stopword trong rake.py là cái gì vậy

**09:25:04 — Turn 4**

> nhưng làm sao bạn biết được tập từ phổ biến đó, lấy ở đâu?

**09:55:10 — Turn 5**

> [Pasted Image: lỗi trong VS Code — ảnh gốc nằm ở đường dẫn cục bộ]

**09:58:48 — Turn 6**

> **Lỗi OCR**
>
> Không thể xử lý ảnh: [WinError 127] The specified procedure could not be found. Error loading `torch\lib\shm.dll` or one of its dependencies.

**10:07:24 — Turn 7**

> **Không thể tra cứu Google Books**
>
> Không thể kết nối Google Books: 429 Client Error: Too Many Requests. Với tôi muốn ảnh bên trái và tra cứu hiện kết quả bên phải.

**10:16:41 — Turn 8**

> **Không thể tra cứu Google Books**
>
> Google Books đang giới hạn số lượt tra cứu (HTTP 429). Vui lòng đợi một lúc rồi thử lại.
>
> sao không tra được nhỉ

**10:17:21 — Turn 9**

> tôi lấy api key ở đâu =)))

**13:43:42 — Turn 10**

> api của tôi là [REDACTED: API key]

**13:44:06 — Turn 11**

> tại sao không được gửi nhỉ

**13:57:11 — Turn 12**

> sao chạy lâu thế nhỉ

**13:59:47 — Turn 13**

> lần 2 3 còn lâu nữa cơ =)))

**14:07:34 — Turn 14**

> từ nha, bạn dùng RAKE cho KWE mà bạn dùng gì để đánh giá vậy

**14:08:51 — Turn 15**

> cho tôi lại kết quả đánh giá đi, sao tôi thấy RAKE xài không hiệu quả lắm nhỉ

**14:11:46 — Turn 16**

> Precision recall là gì

**14:22:20 — Turn 17**

> nếu RAKE trích xuất keyword rồi thì phải ném hết keyword để tìm chứ nhỉ

**14:24:07 — Turn 18**

> vậy trước mắt là lấy bounding box to nhất và nhì để search, rồi dùng các từ khóa còn lại để xếp hạng lại kết quả được không?

**15:04:08 — Turn 19**

> rồi vậy bạn làm cho tôi cái gì bạn thấy hợp lí nhất đi, nhưng mà giải thích cho tôi bạn làm cái gì để tôi đồng ý hay không

**15:25:48 — Turn 20**

> tôi thấy vẫn nên lấy cụm to nhất, nhưng chỉ lấy 1 để tra ưu tiên ở đầu thôi còn lại là RAKE, nhưng sao tôi cảm giác RAKE nó lấy hết chứ không lấy theo keyword ta

**15:33:51 — Turn 21**

> bạn chắc bạn gom cụm và lấy bounding box đúng không vậy

**15:38:03 — Turn 22**

> [Pasted Image: thắc mắc về tiêu đề lớn nhất chưa được gom cụm]

**15:51:22 — Turn 23**

> tôi không hiểu cách RAKE lấy KWE lắm, như [Pasted Image] ảnh này thì lấy kwe kiểu gì nhỉ

**15:55:55 — Turn 24**

> cụm tìm kiếm đang là lấy bbox có diện tích lớn nhất đúng không, giờ lấy thêm 1 cụm điểm cao nhất của RAKE nữa đi

**16:46:17 — Turn 25**

> này tôi hỏi và bạn trả lời thôi, liệu có thể gộp thành file exe không, hay một số file nào khác để không cần chạy terminal phức tạp

**17:03:45 — Turn 26**

> ok làm ý này cho tôi (Nếu muốn phát cho máy khác, có thể đóng gói dạng thư mục kèm Python và model, nhưng dung lượng sẽ lớn hơn.) đóng gói tất cả ở đây <PROJECT_PATH>\application

## Session 3 — Ground truth, KWE evaluation and application2

Session ID: `1cc57622-d4dc-4557-af6c-5c2116072857`

### 2026-12-06 (UTC)

**03:45:44 — Turn 0**

> trong <PROJECT_PATH>\OCR\30_images hãy đánh số các ảnh là image_ số 1-> 30 cho tôi

**03:51:33 — Turn 1**

> giờ lấy lại groundtruth của 30 quyển sách ở 30_images/GT2 sao cho giống groundtruth ở 30_images/GT1

**05:16:42 — Turn 2**

> giờ chạy 5 cái OCR và đánh giá giựa trên GT, mỗi OCR rút ra ở 1 file khác nhau như trong thư mục GT1, rồi đánh giá dựa trên measure F1 score với công thức như vậy:
>
> **F1 score:**
>
> Chấm từng ảnh trước:
> - Precision = số ký tự khớp / số ký tự OCR dự đoán
> - Recall = số ký tự khớp / số ký tự ground truth
> - F1 = 2 × Precision × Recall / (Precision + Recall)
>
> Nếu Precision + Recall bằng 0 thì F1 được tính là 0.
>
> Macro F1: tính F1 riêng cho từng ảnh, rồi lấy trung bình. Với 30 ảnh:
>
> Macro F1 = (F1 ảnh 1 + F1 ảnh 2 + ... + F1 ảnh 30) / 30

**05:19:05 — Turn 3**

> còn microF1 thì sao

**05:19:55 — Turn 4**

> cho tôi 1 cái bảng có macro và cả micro xem nào

**05:30:39 — Turn 5**

> giờ dựa vào thư mục <PROJECT_PATH>\OCR\vietOCR hãy làm 1 cái ground truth là tên tác giả, tên tác phẩm giống như <PROJECT_PATH>\OCR\vietOCR\ground_truth_kwe.json và đặt tên là ground_truth_kwe2.json, rồi chạy KWE rồi cho tôi bảng kết quả

**05:33:54 — Turn 6**

> sao điểm trả về thấp thể nhỉ

**05:37:19 — Turn 7**

> cái KWE là bạn lấy ground_truth từ cái gì vậy?

**05:40:26 — Turn 8**

> [Pasted Image: lỗi ký tự trong ground truth của KWE]

**05:41:59 — Turn 9**

> Underthesea NER + noun phrases là làm gì

**05:46:22 — Turn 10**

> ok vậy dùng cách này cho tôi, hãy làm cho tôi 1 cái application call google book api như bạn làm trong <PROJECT_PATH>\application có điều thay đổi KWE sang **Underthesea NER + noun phrases** thôi

**05:57:27 — Turn 11**

> ok vậy dùng cách này cho tôi, hãy làm cho tôi 1 cái application call google book api như bạn làm trong <PROJECT_PATH>\application có điều thay đổi KWE sang **Underthesea NER + noun phrases** thôi, làm vô folder tên application2 nha

**08:22:26 — Turn 12**

> cứ sao chép đi không sao hết á, với tôi làm gì để call API google book

**08:25:39 — Turn 13**

> ủa bình thường phải cần API mới call được gg book chứ

**08:29:36 — Turn 14**

> **Không thể tra cứu Google Books**
>
> Google Books đang giới hạn quota (HTTP 429). Hãy thử lại sau hoặc cấu hình GOOGLE_BOOKS_API_KEY để dùng quota của dự án Google Cloud. đó không có API là bị vậy đấy

**08:40:17 — Turn 15**

> [Pasted Image: cấu hình API key nhưng biến môi trường không hiển thị]

**08:54:29 — Turn 16**

> Search của <PROJECT_PATH>\application2 bỏ bounding box lớn nhất đi, chỉ dùng KWE để cho vòa khung search thôi

**08:54:59 — Turn 17**

> fallback toàn bộ OCR là sao

**08:57:12 — Turn 18**

> dùng từ xếp hạng cao nhất của KWE search thôi nha

**09:15:21 — Turn 19**

> ủa giờ coi lại 5 cái KWE dùng tôi đi, từ quan trọng nhất là tên tác phẩm, rồi tên tác giả sau, bạn nghĩ xem tên tác phẩm với tên tác giả chiếm bao nhiêu % trong tổng điểm 100 rồi trích xuất cho tôi lại cái bảng, đánh giá measure token fuzzy F1

**09:16:21 — Turn 20**

> cho tôi cái bảng có macro và micro thôi

**09:18:22 — Turn 21**

> nhưng sao tôi thấy kì lạ vậy ta, bạn đánh giá theo kiểu gì, token fuzzy F1 nếu KWE lấy càng nhiều hay càng ít thì kết quả trả về càng thấp đúng không?

**09:21:13 — Turn 22**

> làm theo từng bước cho tôi xem, cách bạn chấm KWE

**14:04:47 — Turn 23**

> ủa OCR của tôi có xử lí nghiêng r xử lí bóng tối, xử lí xoay các thứ chưa

**14:05:31 — Turn 24**

> không tôi chỉ hỏi trong thư mục application2 thôi

## Session 4 — KWE behavior and final application2 scope

Session ID: `c267b80c-4806-4617-9fda-5189a6443c7b`

### 2026-12-06 (UTC)

**15:35:06 — Turn 0**

> token fuzzy F1 mà bạn đánh giá cho KWE là gì, nó giống token-level F1 không?

**17:48:17 — Turn 1**

> [Pasted Image 1 and Pasted Image 2: thắc mắc về thứ hạng cụm “friends 8 influence people”, “đắc nhân tâm” và việc các cụm bị gộp]

**17:55:13 — Turn 2**

> [Pasted Image 1 and Pasted Image 2: cùng vấn đề về thứ hạng và gom cụm. Có gì không hiểu thì hỏi tôi, dữ liệu tôi trích xuất OCR cho lần kiểm thử này là <PROJECT_PATH>\OCR\30_images\testing\dntttttuntitled.webp trong thư mục dự án.]

**17:57:38 — Turn 3**

> ý là giờ bạn có cách nào tổng quát để tăng độ chính xác không?

**18:00:00 — Turn 4**

> ok không làm phẳng, thực hiện ý 1 cho tôi

**18:03:46 — Turn 5**

> ừ thêm luôn cho tôi đi

**18:09:03 — Turn 6**

> giờ tổng hợp lại tất cả và nói tôi trong đồ án tôi có những gì đi, từ OCR tới KWE, nó làm những việc gì. Nếu có gì không biết hơặc cần thêm thông tin thì cứ hỏi tôi

**18:11:13 — Turn 7**

> chỉ trong thư mục application2 thôi

---

## Prompt themes at a glance

The sessions document the project's progression through four broad stages:

1. **OCR evaluation:** choosing measures suitable for book-cover text, preparing ground truth, and comparing OCR engines with per-image, macro and micro F1.
2. **OCR application packaging:** improving VietOCR preprocessing and recognition, handling runtime errors, and organizing a runnable application.
3. **Keyword extraction and search:** evaluating RAKE, grouping OCR bounding boxes, selecting search terms, and reranking Google Books results.
4. **application2 refinement:** moving KWE to Underthesea NER + noun phrases, evaluating token fuzzy F1, refining grouping behavior, and limiting the documented scope to application2.

