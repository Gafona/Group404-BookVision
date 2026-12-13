import re

from .common import clean_text

_AUTHOR_LABEL = re.compile(
    r"(?:tác giả|tac gia|author|authors|chủ biên|biên soạn|biên tập)"
    r"\s*[:：-]\s*(.+)",
    re.IGNORECASE,
)
_PUBLISHER_LABEL = re.compile(
    r"(?:nhà xuất bản|n\s*x\s*b\.?)\s*[:：-]?\s*(.*)",
    re.IGNORECASE,
)
_ISBN = re.compile(
    r"\b(?:ISBN(?:-1[03])?\s*)?"
    r"((?:97[89][-\s]?)?(?:\d[-\s]?){9,12}[\dXx])\b",
    re.IGNORECASE,
)
_NON_TITLE_LABEL = re.compile(
    r"\b(?:tác giả|tac gia|author|authors|chủ biên|biên soạn|biên tập|"
    r"người dịch|dịch giả|nhà xuất bản|n\s*x\s*b)\b",
    re.IGNORECASE,
)


def extract_rule_based_fields(text_groups):
    """Extract likely book metadata from OCR text groups using label patterns."""
    groups = [
        (clean_text(text), bounds)
        for text, bounds in text_groups
        if clean_text(text)
    ]

    author = ""
    publisher = ""
    isbn = ""
    title_candidates = []

    for index, (text, bounds) in enumerate(groups):
        author_match = _AUTHOR_LABEL.search(text)
        if author_match and not author:
            author = clean_text(author_match.group(1))

        publisher_match = _PUBLISHER_LABEL.search(text)
        if publisher_match and not publisher:
            publisher = clean_text(publisher_match.group(1)) or text

        isbn_match = _ISBN.search(text)
        if isbn_match and not isbn:
            isbn = re.sub(r"[-\s]", "", isbn_match.group(1)).upper()

        if not _NON_TITLE_LABEL.search(text) and not _ISBN.search(text):
            if bounds is None:
                area = 0.0
            else:
                left, top, right, bottom = bounds
                area = max(0.0, right - left) * max(0.0, bottom - top)
            title_candidates.append((area, index, text))

    title = max(title_candidates, default=(0.0, 0, ""))[2]
    return {
        "title": title,
        "author": author,
        "publisher": publisher,
        "isbn": isbn,
    }


def build_keyword_text(text_groups):
    """Keep likely title/topic text while excluding labeled metadata and ISBNs."""
    candidates = []
    for text, _ in text_groups:
        text = clean_text(text)
        if not text:
            continue
        if (
            _AUTHOR_LABEL.search(text)
            or _PUBLISHER_LABEL.search(text)
            or _ISBN.search(text)
            or re.search(r"\b(?:người dịch|dịch giả)\b", text, re.IGNORECASE)
        ):
            continue
        candidates.append(text)
    return "\n".join(candidates)
