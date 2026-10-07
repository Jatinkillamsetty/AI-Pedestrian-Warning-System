import pytest

cv2 = pytest.importorskip("cv2")
from danger_zone import DangerZone


def test_point_and_person_inside_front_zone():
    zone = DangerZone("Front Blind Spot")
    shape = (480, 640, 3)
    assert zone.is_point_in_zone((320, 400), shape) is True
    assert zone.is_point_in_zone((10, 10), shape) is False

    in_danger, pt = zone.is_person_in_zone([260, 240, 380, 460], shape)
    assert in_danger is True
    assert pt[0] == 320


def test_custom_rectangle_preset():
    zone = DangerZone()
    zone.set_custom_rectangle(0.2, 0.8, 0.2, 0.8)
    assert zone.preset_name == "Custom Rectangular"
    assert zone.is_point_in_zone((320, 240), (480, 640, 3)) is True
    assert zone.is_point_in_zone((50, 50), (480, 640, 3)) is False
