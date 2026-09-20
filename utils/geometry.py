"""Pure-Python geometry helpers for bounding boxes and blind-zone polygons."""

from typing import List, Sequence, Tuple

Point = Tuple[float, float]


def bbox_center(bbox: Sequence[float]) -> Point:
    """Return ``(cx, cy)`` for an ``[x1, y1, x2, y2]`` bounding box."""
    x1, y1, x2, y2 = bbox
    return ((x1 + x2) / 2.0, (y1 + y2) / 2.0)


def bbox_bottom_center(bbox: Sequence[float]) -> Point:
    """Return ground-contact point ``((x1 + x2) / 2, y2)``."""
    x1, _, x2, y2 = bbox
    return ((x1 + x2) / 2.0, float(y2))


def bbox_area(bbox: Sequence[float]) -> float:
    """Compute non-negative pixel area of an ``[x1, y1, x2, y2]`` box."""
    x1, y1, x2, y2 = bbox
    return max(0.0, float(x2 - x1)) * max(0.0, float(y2 - y1))


def bbox_iou(box_a: Sequence[float], box_b: Sequence[float]) -> float:
    """Compute Intersection-over-Union (IoU) between two bounding boxes."""
    ax1, ay1, ax2, ay2 = box_a
    bx1, by1, bx2, by2 = box_b
    ix1, iy1 = max(ax1, bx1), max(ay1, by1)
    ix2, iy2 = min(ax2, bx2), min(ay2, by2)
    inter = max(0.0, ix2 - ix1) * max(0.0, iy2 - iy1)
    union = bbox_area(box_a) + bbox_area(box_b) - inter
    return round(inter / union, 4) if union > 0 else 0.0


def scale_polygon(normalized_points: Sequence[Sequence[float]], width: int, height: int) -> List[Tuple[int, int]]:
    """Convert normalized ``[0..1]`` polygon points to clamped integer pixels."""
    scaled: List[Tuple[int, int]] = []
    for x, y in normalized_points:
        px = max(0, min(width - 1, int(round(x * width))))
        py = max(0, min(height - 1, int(round(y * height))))
        scaled.append((px, py))
    return scaled
