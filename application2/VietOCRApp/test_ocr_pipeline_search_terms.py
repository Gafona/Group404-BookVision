import sys
import tempfile
import threading
import types
import unittest
from pathlib import Path

from PIL import Image

from ocr_pipeline import recognize_cover


class _Detector:
    def predict(self, path):
        return [
            {
                "dt_polys": [
                    [[10, 10], [380, 10], [380, 100], [10, 100]],
                    [[10, 250], [250, 250], [250, 300], [10, 300]],
                ],
                "dt_scores": [0.99, 0.99],
            }
        ]


class _Recognizer:
    def __init__(self):
        self.texts = ["Largest OCR group", "Another OCR region"]

    def predict(self, image, return_prob=True):
        return self.texts.pop(0), 0.99


class OcrPipelineSearchTermsTests(unittest.TestCase):
    def _recognize(self, annotations):
        underthesea = types.ModuleType("underthesea")
        underthesea.ner = lambda text: annotations
        models = types.SimpleNamespace(
            detector=_Detector(),
            recognizer=_Recognizer(),
            inference_lock=threading.Lock(),
        )

        with tempfile.TemporaryDirectory() as directory:
            image_path = Path(directory) / "cover.png"
            Image.new("RGB", (400, 350), "white").save(image_path)
            had_underthesea = "underthesea" in sys.modules
            previous_underthesea = sys.modules.get("underthesea")
            sys.modules["underthesea"] = underthesea
            try:
                return recognize_cover(image_path, models)
            finally:
                if had_underthesea:
                    sys.modules["underthesea"] = previous_underthesea
                else:
                    del sys.modules["underthesea"]

    def test_search_terms_use_only_kwe_output(self):
        annotations = [
            ("book_name", "N", "B-NP", "O"),
            ("phrase", "N", "I-NP", "O"),
            ("secondary", "N", "B-NP", "O"),
            ("phrase", "N", "I-NP", "O"),
        ]

        result = self._recognize(annotations)

        self.assertIn("Largest OCR group", result["full_text"])
        self.assertGreater(len(result["keywords"]), 1)
        self.assertEqual(result["search_terms"], result["keywords"][:1])

    def test_empty_kwe_output_does_not_fall_back_to_ocr_text(self):
        result = self._recognize([])

        self.assertTrue(result["full_text"])
        self.assertEqual(result["search_terms"], [])


if __name__ == "__main__":
    unittest.main()
