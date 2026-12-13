import re

import numpy as np

from app.text_grouping import group_text_boxes_with_bounds


def clean_text(text):
    return re.sub(r"\s+", " ", str(text)).strip()


def _bounds_and_area(polygon):
    points = np.asarray(polygon, dtype=float).reshape(-1, 2)
    left = float(points[:, 0].min())
    top = float(points[:, 1].min())
    right = float(points[:, 0].max())
    bottom = float(points[:, 1].max())
    return (left, top, right, bottom), max(0.0, right - left) * max(0.0, bottom - top)


def sort_boxes_by_area(items):
    """Sort largest boxes first, then top-to-bottom and left-to-right."""
    def key(item):
        bounds, area = _bounds_and_area(item["poly"])
        return -area, bounds[1], bounds[0]

    return sorted(items, key=key)


def group_ocr_texts(polygons, texts, distance_factor=0.5):
    """Merge touching/nearby OCR boxes and keep their text in reading order."""
    return group_text_boxes_with_bounds(polygons, texts, distance_factor)


def rank_text_groups(text_groups):
    """Rank merged groups by bounding-box area, with reading order as tie-breaker."""
    def key(group):
        _, bounds = group
        if bounds is None:
            return float("inf"), float("inf"), float("inf")
        left, top, right, bottom = bounds
        area = max(0.0, right - left) * max(0.0, bottom - top)
        return -area, top, left

    return sorted(text_groups, key=key)
