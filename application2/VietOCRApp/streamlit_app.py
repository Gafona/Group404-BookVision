import hashlib
import io
import sys
import tempfile
from pathlib import Path

import streamlit as st
from PIL import Image, UnidentifiedImageError

APP_ROOT = Path(__file__).resolve().parent
if str(APP_ROOT) not in sys.path:
    sys.path.insert(0, str(APP_ROOT))

from google_books import (
    GoogleBooksAPIError,
    rerank_google_books,
    search_google_books,
)
from ocr_pipeline import load_ocr_models, recognize_cover


st.set_page_config(
    page_title="Nhận diện và tra cứu sách",
    page_icon=":material/menu_book:",
    layout="wide",
)

st.session_state.setdefault("active_upload_hash", None)
st.session_state.setdefault("ocr_result", None)
st.session_state.setdefault("google_books_results", None)
st.session_state.setdefault("google_books_error", None)
st.session_state.setdefault("book_query", "")


@st.cache_resource
def get_ocr_models():
    return load_ocr_models()


@st.cache_data(ttl=600, show_spinner=False)
def cached_google_books_search(query, max_results):
    return search_google_books(query, max_results)


st.title("Nhận diện và tra cứu sách")
st.caption(
    "PaddleOCR phát hiện vùng chữ · VietOCR nhận dạng · "
    "Underthesea NER + noun phrases trích từ khóa"
)
uploaded_file = st.file_uploader(
    "Tải ảnh bìa sách",
    type=["jpg", "jpeg", "png", "webp", "bmp"],
    key="cover_upload",
)

if uploaded_file is None:
    st.info("Tải ảnh bìa lên để nhận dạng nội dung và tra cứu Google Books.")
    st.stop()

uploaded_bytes = uploaded_file.getvalue()
upload_hash = hashlib.sha256(uploaded_bytes).hexdigest()
if st.session_state.active_upload_hash != upload_hash:
    st.session_state.active_upload_hash = upload_hash
    st.session_state.ocr_result = None
    st.session_state.google_books_results = None
    st.session_state.google_books_error = None
    st.session_state.book_query = ""

try:
    with Image.open(io.BytesIO(uploaded_bytes)) as opened_image:
        opened_image.load()
        cover_image = opened_image.convert("RGB")
except (UnidentifiedImageError, OSError, Image.DecompressionBombError) as error:
    st.error(f"Không thể mở ảnh đã tải lên: {error}", title="Ảnh không hợp lệ")
    st.stop()

image_col, result_col = st.columns([1, 1], gap="large")
with image_col:
    st.image(
        cover_image,
        caption=uploaded_file.name,
        alt="Ảnh bìa sách được tải lên để nhận dạng",
        width="stretch",
    )
    run_ocr = st.button(
        "Nhận dạng và trích từ khóa",
        type="primary",
        icon=":material/document_scanner:",
        key="run_ocr",
    )

if run_ocr:
    try:
        with st.spinner(
            "Đang chạy OCR và trích từ khóa Underthesea NER + noun phrases..."
        ):
            models = get_ocr_models()
            with tempfile.TemporaryDirectory(prefix="vietocr-cover-") as temp_dir:
                image_path = Path(temp_dir) / "cover.png"
                cover_image.save(image_path, format="PNG")
                result = recognize_cover(image_path, models)
    except (ImportError, OSError, RuntimeError, ValueError) as error:
        st.error(f"Không thể xử lý ảnh: {error}", title="Lỗi OCR")
    else:
        st.session_state.ocr_result = result
        st.session_state.book_query = " ".join(result["search_terms"])
        st.session_state.google_books_results = None
        st.session_state.google_books_error = None

ocr_result = st.session_state.ocr_result
if ocr_result is None:
    with result_col:
        st.info("Nhấn **Nhận dạng và trích từ khóa** để xem kết quả tại đây.")
    st.stop()

with result_col:
    st.divider()
    st.header("Kết quả nhận dạng")
    field_col, keyword_col = st.columns(2)
    with field_col.container(border=True):
        st.subheader("Thông tin từ ảnh")
        fields = ocr_result["fields"]
        st.write("**Tên sách:**", fields.get("title") or "Chưa nhận diện được")
        st.write("**Tác giả:**", fields.get("author") or "Chưa nhận diện được")
        st.write(
            "**Nhà xuất bản:**",
            fields.get("publisher") or "Chưa nhận diện được",
        )
    with keyword_col.container(border=True):
        st.subheader("Từ khóa Underthesea NER + noun phrases")
        st.caption(
            "Cụm xếp hạng cao nhất được dùng làm truy vấn; các cụm còn lại "
            "giúp xếp hạng kết quả."
        )
        if ocr_result["keywords"]:
            st.text(" · ".join(ocr_result["keywords"]))
        else:
            st.info("Chưa tìm thấy từ khóa trong văn bản OCR.")

    with st.expander("Văn bản OCR"):
        st.text(ocr_result["full_text"] or "Không phát hiện được văn bản.")
        if ocr_result["lines"]:
            st.dataframe(
                [
                    {
                        "Văn bản": line["text"],
                        "Tin cậy OCR": round(line["recognition_confidence"], 3),
                        "Tin cậy phát hiện": round(
                            line["detection_confidence"],
                            3,
                        ),
                    }
                    for line in ocr_result["lines"]
                ],
                alt="Các dòng văn bản được nhận dạng cùng độ tin cậy OCR.",
                hide_index=True,
            )

    st.header("Tra cứu Google Books")
    with st.form("google_books_search", border=True):
        st.text_input("Cụm chữ tìm kiếm", key="book_query")
        max_results = st.number_input(
            "Số kết quả tối đa",
            min_value=1,
            max_value=40,
            value=8,
            step=1,
            key="books_max_results",
        )
        search_submitted = st.form_submit_button(
            "Tìm trên Google Books",
            type="primary",
            icon=":material/search:",
        )

    if search_submitted:
        st.session_state.google_books_results = None
        st.session_state.google_books_error = None
        try:
            books = cached_google_books_search(
                st.session_state.book_query,
                int(max_results),
            )
            st.session_state.google_books_results = rerank_google_books(
                books,
                ocr_result["keywords"],
                st.session_state.book_query,
            )
        except (GoogleBooksAPIError, ValueError) as error:
            st.session_state.google_books_error = str(error)

    if st.session_state.google_books_error:
        st.error(
            st.session_state.google_books_error,
            title="Không thể tra cứu Google Books",
        )
    elif st.session_state.google_books_results is not None:
        books = st.session_state.google_books_results
        if not books:
            st.info("Google Books không tìm thấy kết quả phù hợp.")
        else:
            st.caption(f"Tìm thấy {len(books)} kết quả.")
            for book in books:
                with st.container(border=True):
                    cover_col, details_col = st.columns([1, 4])
                    with cover_col:
                        if book.thumbnail:
                            st.image(
                                book.thumbnail,
                                alt=f"Bìa sách {book.title}",
                                width=120,
                            )
                    with details_col:
                        st.subheader(book.title)
                        if book.authors:
                            st.write("**Tác giả:**", ", ".join(book.authors))
                        if book.publisher or book.published_date:
                            details = " · ".join(
                                part
                                for part in (book.publisher, book.published_date)
                                if part
                            )
                            st.caption(details)
                        if book.description:
                            st.text(book.description[:700])
                        if book.info_link.startswith("https://"):
                            st.link_button(
                                "Mở trên Google Books",
                                book.info_link,
                                icon=":material/open_in_new:",
                            )
