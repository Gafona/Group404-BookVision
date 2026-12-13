import re


def _clean_text(text):
    return re.sub(r"\s+", " ", str(text)).strip()


class UndertheseaNerExtractor:
    """Extract named entities and noun phrases from OCR text."""

    def __call__(self, text, top_n=5):
        if top_n < 1:
            raise ValueError("top_n must be positive.")
        text = _clean_text(text)
        if not text:
            return []

        try:
            from underthesea import ner
        except ImportError as error:
            raise RuntimeError(
                "Thiếu Underthesea. Chạy Install_Underthesea.bat trong "
                "thư mục application2 để cài dependency."
            ) from error

        candidates = []
        current_phrase = []
        current_entity = []

        def append_candidate(words, priority):
            phrase = " ".join(words).replace("_", " ").strip()
            if phrase:
                candidates.append((priority, len(words), phrase))

        for annotation in ner(text):
            if not isinstance(annotation, (tuple, list)) or len(annotation) < 4:
                continue
            word, _, chunk, entity = annotation[:4]
            chunk = str(chunk)
            entity = str(entity)

            if chunk.startswith("B-NP"):
                append_candidate(current_phrase, 1)
                current_phrase = [str(word)]
            elif chunk.startswith("I-NP") and current_phrase:
                current_phrase.append(str(word))
            else:
                append_candidate(current_phrase, 1)
                current_phrase = []

            if entity.startswith("B-"):
                append_candidate(current_entity, 2)
                current_entity = [str(word)]
            elif entity.startswith("I-") and current_entity:
                current_entity.append(str(word))
            else:
                append_candidate(current_entity, 2)
                current_entity = []

        append_candidate(current_phrase, 1)
        append_candidate(current_entity, 2)
        candidates.sort(
            key=lambda item: (-item[0], -item[1], item[2].casefold())
        )

        results = []
        seen = set()
        for _, _, candidate in candidates:
            normalized = candidate.casefold()
            if normalized not in seen:
                seen.add(normalized)
                results.append(candidate)
                if len(results) >= top_n:
                    break
        return results
