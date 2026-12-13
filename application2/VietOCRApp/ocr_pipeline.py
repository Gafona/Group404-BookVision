import os
import threading
from dataclasses import dataclass
from pathlib import Path
from _thread import LockType

os.environ.setdefault("FLAGS_use_mkldnn", "0")
os.environ.setdefault("PADDLE_PDX_ENABLE_MKLDNN_BYDEFAULT", "False")
os.environ.setdefault("PADDLE_PDX_DISABLE_MODEL_SOURCE_CHECK", "True")

MIN_RECOGNITION_CONFIDENCE = 0.65


@dataclass
class OcrModels:
    detector: object
    recognizer: object
    inference_lock: LockType


def load_ocr_models():
    # On Windows, load Torch before Paddle so Paddle's DLLs don't block torch/lib/shm.dll.
    import torch
    import paddle
    import yaml

    paddle.set_flags({
        "FLAGS_enable_pir_api": False,
        "FLAGS_use_onednn": False,
        "FLAGS_use_mkldnn": False,
    })

    from paddleocr import TextDetection
    from vietocr.tool.config import Cfg
    from vietocr.tool.predictor import Predictor

    device = "cuda:0" if paddle.device.is_compiled_with_cuda() else "cpu"
    config_dir = Path(__file__).resolve().parent / "configs"
    config = Cfg.load_config_from_file(config_dir / "base.yml")
    with (config_dir / "vgg-transformer.yml").open(encoding="utf-8") as file:
        config.update(yaml.safe_load(file))
    config["device"] = device
    config["cnn"]["pretrained"] = False
    config["predictor"]["beamsearch"] = False

    return OcrModels(
        detector=TextDetection(model_name="PP-OCRv5_server_det"),
        recognizer=Predictor(config),
        inference_lock=threading.Lock(),
    )


def crop_polygon(image_bgr, polygon, pad=4):
    import cv2
    import numpy as np

    polygon = np.asarray(polygon, dtype=np.float32).reshape(-1, 2)
    if len(polygon) != 4:
        polygon = cv2.boxPoints(cv2.minAreaRect(polygon)).astype(np.float32)

    coordinate_sum = polygon.sum(axis=1)
    coordinate_difference = np.diff(polygon, axis=1).ravel()
    top_left = polygon[np.argmin(coordinate_sum)]
    bottom_right = polygon[np.argmax(coordinate_sum)]
    top_right = polygon[np.argmin(coordinate_difference)]
    bottom_left = polygon[np.argmax(coordinate_difference)]
    ordered = np.asarray(
        [top_left, top_right, bottom_right, bottom_left],
        dtype=np.float32,
    )

    center = ordered.mean(axis=0)
    vectors = ordered - center
    norms = np.linalg.norm(vectors, axis=1, keepdims=True) + 1e-6
    ordered = ordered + vectors / norms * pad

    width = int(max(
        np.linalg.norm(ordered[0] - ordered[1]),
        np.linalg.norm(ordered[2] - ordered[3]),
    ))
    height = int(max(
        np.linalg.norm(ordered[0] - ordered[3]),
        np.linalg.norm(ordered[1] - ordered[2]),
    ))
    width, height = max(width, 1), max(height, 1)

    destination = np.asarray(
        [[0, 0], [width, 0], [width, height], [0, height]],
        dtype=np.float32,
    )
    transform = cv2.getPerspectiveTransform(ordered, destination)
    crop = cv2.warpPerspective(
        image_bgr,
        transform,
        (width, height),
        borderMode=cv2.BORDER_REPLICATE,
        flags=cv2.INTER_CUBIC,
    )
    if height >= width * 1.5:
        crop = cv2.rotate(crop, cv2.ROTATE_90_COUNTERCLOCKWISE)
    return crop


def _enhance_text_crop(crop_bgr):
    """Improve contrast and edges for a low-confidence text crop."""
    import cv2

    lab = cv2.cvtColor(crop_bgr, cv2.COLOR_BGR2LAB)
    lightness, channel_a, channel_b = cv2.split(lab)
    lightness = cv2.createCLAHE(
        clipLimit=2.0,
        tileGridSize=(8, 8),
    ).apply(lightness)
    enhanced = cv2.cvtColor(
        cv2.merge((lightness, channel_a, channel_b)),
        cv2.COLOR_LAB2BGR,
    )
    blurred = cv2.GaussianBlur(enhanced, (0, 0), sigmaX=1.0)
    enhanced = cv2.addWeighted(enhanced, 1.4, blurred, -0.4, 0)

    height, width = enhanced.shape[:2]
    if height < 32:
        scale = min(3.0, 32.0 / height)
        enhanced = cv2.resize(
            enhanced,
            None,
            fx=scale,
            fy=scale,
            interpolation=cv2.INTER_CUBIC,
        )
    return enhanced


def recognize_cover(image_path, models):
    import cv2
    import numpy as np
    from PIL import Image

    from app.kwe.common import (
        group_ocr_texts,
        rank_text_groups,
        sort_boxes_by_area,
    )
    from app.kwe.rule_based import (
        build_keyword_text,
        extract_rule_based_fields,
    )
    from app.kwe.underthesea_ner import UndertheseaNerExtractor

    image_path = Path(image_path)
    image_bgr = cv2.imdecode(
        np.fromfile(str(image_path), dtype=np.uint8),
        cv2.IMREAD_COLOR,
    )
    if image_bgr is None:
        raise OSError(f"Không đọc được ảnh: {image_path}")

    with models.inference_lock:
        detection_pages = models.detector.predict(str(image_path))
        boxes = []
        for page in detection_pages:
            polygons = page.get("dt_polys", [])
            scores = page.get("dt_scores", [1.0] * len(polygons))
            for polygon, score in zip(polygons, scores):
                if score >= 0.3:
                    boxes.append({
                        "poly": np.asarray(polygon),
                        "detection_confidence": float(score),
                    })

        recognized_lines = []
        recognized_polygons = []
        for box in sort_boxes_by_area(boxes):
            crop_bgr = crop_polygon(image_bgr, box["poly"])
            if crop_bgr.size == 0:
                continue
            crop_rgb = cv2.cvtColor(crop_bgr, cv2.COLOR_BGR2RGB)
            crop_image = Image.fromarray(crop_rgb)
            text, confidence = models.recognizer.predict(
                crop_image,
                return_prob=True,
            )
            confidence = float(confidence)
            # Keep the original result unless a low-confidence crop improves on retry.
            if confidence < MIN_RECOGNITION_CONFIDENCE or not text.strip():
                enhanced_bgr = _enhance_text_crop(crop_bgr)
                enhanced_rgb = cv2.cvtColor(enhanced_bgr, cv2.COLOR_BGR2RGB)
                enhanced_text, enhanced_confidence = models.recognizer.predict(
                    Image.fromarray(enhanced_rgb),
                    return_prob=True,
                )
                enhanced_confidence = float(enhanced_confidence)
                if enhanced_confidence > confidence:
                    text, confidence = enhanced_text, enhanced_confidence
            text = text.strip()
            if text:
                recognized_lines.append({
                    "text": text,
                    "recognition_confidence": confidence,
                    "detection_confidence": box["detection_confidence"],
                })
                recognized_polygons.append(box["poly"])

    text_groups = group_ocr_texts(
        recognized_polygons,
        [line["text"] for line in recognized_lines],
    )
    ranked_groups = rank_text_groups(text_groups)
    fields = extract_rule_based_fields(ranked_groups)
    keyword_source = build_keyword_text(text_groups)
    keywords = UndertheseaNerExtractor()(keyword_source, top_n=5)

    return {
        "full_text": "\n".join(text for text, _ in text_groups),
        "lines": recognized_lines,
        "fields": fields,
        "keywords": keywords,
        "search_terms": keywords[:1],
    }
