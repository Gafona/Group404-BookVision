import os
import re
import unicodedata
from dataclasses import dataclass
from html import unescape

import requests


GOOGLE_BOOKS_URL = "https://www.googleapis.com/books/v1/volumes"


class GoogleBooksAPIError(RuntimeError):
    """Raised when Google Books returns an invalid or unsuccessful response."""


@dataclass(frozen=True)
class GoogleBook:
    title: str
    authors: tuple[str, ...]
    publisher: str
    published_date: str
    description: str
    thumbnail: str
    info_link: str


def _plain_text(value):
    text = re.sub(r"<[^>]*>", " ", value or "")
    return re.sub(r"\s+", " ", unescape(text)).strip()


def search_google_books(query, max_results=8):
    query = re.sub(r"\s+", " ", (query or "").strip())
    api_key = os.environ.get("GOOGLE_BOOKS_API_KEY", "").strip()
    if not query:
        raise ValueError("Nhập cụm từ tìm kiếm trước khi tra cứu.")
    if not 1 <= max_results <= 40:
        raise ValueError("Số kết quả phải nằm trong khoảng 1 đến 40.")

    params = {
        "q": query,
        "maxResults": max_results,
        "printType": "books",
    }
    if api_key:
        params["key"] = api_key

    try:
        response = requests.get(
            GOOGLE_BOOKS_URL,
            params=params,
            timeout=(5, 20),
        )
        response.raise_for_status()
    except requests.HTTPError as error:
        if (
            error.response is not None
            and error.response.status_code == 429
        ):
            if api_key:
                guidance = (
                    "Kiểm tra quota của API key trong Google Cloud hoặc "
                    "thử lại sau."
                )
            else:
                guidance = (
                    "Hãy thử lại sau hoặc cấu hình GOOGLE_BOOKS_API_KEY "
                    "để dùng quota của dự án Google Cloud."
                )
            raise GoogleBooksAPIError(
                f"Google Books đang giới hạn quota (HTTP 429). {guidance}"
            ) from error
        raise GoogleBooksAPIError(
            f"Không thể kết nối Google Books: {error}"
        ) from error
    except requests.RequestException as error:
        raise GoogleBooksAPIError(
            f"Không thể kết nối Google Books: {error}"
        ) from error

    try:
        payload = response.json()
    except ValueError as error:
        raise GoogleBooksAPIError(
            "Google Books trả về dữ liệu JSON không hợp lệ."
        ) from error
    if not isinstance(payload, dict):
        raise GoogleBooksAPIError("Dữ liệu trả về từ Google Books không hợp lệ.")

    items = payload.get("items", [])
    if not isinstance(items, list):
        raise GoogleBooksAPIError("Danh sách sách từ Google Books không hợp lệ.")

    books = []
    for item in items:
        if not isinstance(item, dict):
            continue
        volume_info = item.get("volumeInfo")
        if not isinstance(volume_info, dict):
            continue

        title_text = _plain_text(str(volume_info.get("title", "")))
        if not title_text:
            continue
        authors = volume_info.get("authors") or []
        image_links = volume_info.get("imageLinks") or {}
        if not isinstance(authors, list) or not isinstance(image_links, dict):
            raise GoogleBooksAPIError(
                "Google Books trả về metadata sách không hợp lệ."
            )
        thumbnail = str(
            image_links.get("thumbnail")
            or image_links.get("smallThumbnail")
            or ""
        )
        if thumbnail.startswith("http://"):
            thumbnail = "https://" + thumbnail[len("http://"):]

        books.append(GoogleBook(
            title=title_text,
            authors=tuple(
                _plain_text(str(author_name))
                for author_name in authors
            ),
            publisher=_plain_text(str(volume_info.get("publisher", ""))),
            published_date=_plain_text(
                str(volume_info.get("publishedDate", ""))
            ),
            description=_plain_text(
                str(volume_info.get("description", ""))
            ),
            thumbnail=thumbnail,
            info_link=str(volume_info.get("infoLink", "")),
        ))
    return books


def _keyword_tokens(text):
    normalized = unicodedata.normalize("NFC", str(text)).casefold()
    return set(re.findall(r"[^\W_]+", normalized, flags=re.UNICODE))


def rerank_google_books(books, keywords, query):
    """Rerank Google Books hits using remaining KWE keywords."""
    query_tokens = _keyword_tokens(query)
    keyword_token_sets = []
    for keyword in keywords:
        remaining_tokens = _keyword_tokens(keyword) - query_tokens
        if remaining_tokens:
            keyword_token_sets.append(remaining_tokens)
    if not keyword_token_sets:
        return list(books)

    def score(book):
        title_tokens = _keyword_tokens(book.title)
        author_tokens = _keyword_tokens(" ".join(book.authors))
        description_tokens = _keyword_tokens(
            " ".join((book.publisher, book.description))
        )
        total = 0.0
        for tokens in keyword_token_sets:
            denominator = len(tokens)
            total += 3 * len(tokens & title_tokens) / denominator
            total += 2 * len(tokens & author_tokens) / denominator
            total += len(tokens & description_tokens) / denominator
        return total

    return [
        book
        for _, _, book in sorted(
            (-score(book), index, book)
            for index, book in enumerate(books)
        )
    ]
