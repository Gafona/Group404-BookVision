import sys
import types
import unittest
from unittest.mock import patch

from app.kwe.underthesea_ner import UndertheseaNerExtractor


class UndertheseaNerExtractorTests(unittest.TestCase):
    def test_prefers_entities_and_normalizes_joined_words(self):
        annotations = [
            ("Nguyễn", "Np", "B-NP", "B-PER"),
            ("Du", "Np", "I-NP", "I-PER"),
            ("đến", "V", "O", "O"),
            ("Hà_Nội", "Np", "B-NP", "B-LOC"),
        ]
        underthesea = types.ModuleType("underthesea")
        underthesea.ner = lambda text: annotations

        with patch.dict(sys.modules, {"underthesea": underthesea}):
            keywords = UndertheseaNerExtractor()("  Nguyễn   Du đến Hà Nội  ")

        self.assertEqual(keywords, ["Nguyễn Du", "Hà Nội"])

    def test_rejects_non_positive_result_limit(self):
        with self.assertRaisesRegex(ValueError, "top_n must be positive"):
            UndertheseaNerExtractor()("văn bản", top_n=0)


if __name__ == "__main__":
    unittest.main()
