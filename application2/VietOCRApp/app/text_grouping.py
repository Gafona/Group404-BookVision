from math import hypot
from statistics import median


def _reading_order(indices, boxes):
    valid_indices = [index for index in indices if boxes[index] is not None]
    missing_indices = [index for index in indices if boxes[index] is None]
    if not valid_indices:
        return missing_indices

    heights = [boxes[index][3] - boxes[index][1] for index in valid_indices]
    line_tolerance = median(heights) * 0.6
    lines = []
    for index in sorted(
        valid_indices,
        key=lambda item: (
            (boxes[item][1] + boxes[item][3]) / 2,
            boxes[item][0],
        ),
    ):
        center_y = (boxes[index][1] + boxes[index][3]) / 2
        matching_line = next(
            (
                line
                for line in lines
                if abs(
                    center_y
                    - sum(
                        (boxes[item][1] + boxes[item][3]) / 2
                        for item in line
                    ) / len(line)
                ) <= line_tolerance
            ),
            None,
        )
        if matching_line is None:
            lines.append([index])
        else:
            matching_line.append(index)

    ordered = []
    for line in lines:
        ordered.extend(sorted(line, key=lambda item: (boxes[item][0], item)))
    return ordered + missing_indices


def group_text_boxes_with_bounds(polygons, texts, distance_factor=0.5):
    """Gom các box gần nhau, trả về text và bounding box bao quanh từng cụm.

    `polygons` là các đa giác bounding box PaddleOCR trả về, `texts` là chữ
    nhận diện tương ứng. Ngưỡng khoảng cách bằng chiều cao box trung vị nhân
    với `distance_factor` (mặc định 0.5).
    """
    if polygons is None:
        polygons = []

    # Đổi mỗi đa giác thành hình chữ nhật bao quanh để tính khoảng cách dễ hơn.
    boxes = []
    for index in range(len(texts)):
        if index >= len(polygons):
            boxes.append(None)
            continue

        polygon = polygons[index]
        points = list(polygon)
        if not points:
            boxes.append(None)
            continue

        xs = [float(point[0]) for point in points]
        ys = [float(point[1]) for point in points]
        boxes.append((min(xs), min(ys), max(xs), max(ys)))

    # Dùng chiều cao chữ điển hình làm thước đo, để ngưỡng tự thích ứng theo ảnh.
    heights = [
        box[3] - box[1]
        for box in boxes
        if box is not None and box[3] > box[1]
    ]
    max_distance = median(heights) * distance_factor if heights else 0

    # Union-Find giúp gom cả các box chỉ nối với nhau gián tiếp (A gần B, B gần C).
    item_count = len(texts)
    parents = list(range(item_count))

    def find(index):
        """Tìm cụm của box và nén đường dẫn để các lần tìm sau nhanh hơn."""
        while parents[index] != index:
            parents[index] = parents[parents[index]]
            index = parents[index]
        return index

    def union(first, second):
        """Gộp hai box vào cùng một cụm."""
        first_root = find(first)
        second_root = find(second)
        if first_root != second_root:
            parents[second_root] = first_root

    # Khoảng cách giữa hai hình chữ nhật: giao nhau thì dx, dy đều bằng 0.
    for first in range(item_count):
        first_box = boxes[first]
        if first_box is None:
            continue

        for second in range(first + 1, item_count):
            second_box = boxes[second]
            if second_box is None:
                continue

            dx = max(
                second_box[0] - first_box[2],
                first_box[0] - second_box[2],
                0,
            )
            dy = max(
                second_box[1] - first_box[3],
                first_box[1] - second_box[3],
                0,
            )
            if hypot(dx, dy) <= max_distance:
                union(first, second)

    # Nhóm các chỉ số box theo cụm, rồi sắp cụm từ trên xuống dưới, trái sang phải.
    groups = {}
    for index in range(item_count):
        groups.setdefault(find(index), []).append(index)

    ordered_groups = sorted(
        groups.values(),
        key=lambda indices: (
            min(
                (boxes[index][1] for index in indices if boxes[index] is not None),
                default=float("inf"),
            ),
            min(
                (boxes[index][0] for index in indices if boxes[index] is not None),
                default=float("inf"),
            ),
            min(indices),
        ),
    )

    # Giữ text của box thiếu tọa độ; bbox cụm chỉ tính từ các box hợp lệ.
    return [
        (
            " ".join(
                str(texts[index])
                for index in _reading_order(indices, boxes)
                if str(texts[index]).strip()
            ),
            (
                (
                    min(boxes[index][0] for index in indices if boxes[index] is not None),
                    min(boxes[index][1] for index in indices if boxes[index] is not None),
                    max(boxes[index][2] for index in indices if boxes[index] is not None),
                    max(boxes[index][3] for index in indices if boxes[index] is not None),
                )
                if any(boxes[index] is not None for index in indices)
                else None
            ),
        )
        for indices in ordered_groups
    ]


def group_text_boxes(polygons, texts, distance_factor=0.5):
    """Gom box gần nhau và nối chữ theo thứ tự trên xuống dưới, trái sang phải."""
    return [
        text
        for text, _ in group_text_boxes_with_bounds(
            polygons,
            texts,
            distance_factor,
        )
    ]
