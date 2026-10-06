from utils.geometry import bbox_area, bbox_bottom_center, bbox_center, bbox_iou, scale_polygon


def test_bbox_helpers():
    box = [10, 20, 50, 100]
    assert bbox_center(box) == (30.0, 60.0)
    assert bbox_bottom_center(box) == (30.0, 100.0)
    assert bbox_area(box) == 3200.0


def test_bbox_iou_cases():
    assert bbox_iou([0, 0, 10, 10], [0, 0, 10, 10]) == 1.0
    assert bbox_iou([0, 0, 10, 10], [20, 20, 30, 30]) == 0.0
    assert 0.1 < bbox_iou([0, 0, 10, 10], [5, 0, 15, 10]) < 0.4


def test_scale_polygon_clamps_to_frame():
    pts = scale_polygon([[0.0, 0.5], [1.0, 1.0]], width=640, height=480)
    assert pts == [(0, 240), (639, 479)]
