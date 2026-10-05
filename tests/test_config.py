import config


def test_zone_presets_normalized_bounds():
    assert "Front Blind Spot" in config.ZONE_PRESETS
    for name, points in config.ZONE_PRESETS.items():
        assert len(points) >= 3, f"{name} must have at least 3 vertices"
        for x, y in points:
            assert 0.0 <= x <= 1.0
            assert 0.0 <= y <= 1.0


def test_default_thresholds_and_pins():
    assert 0.0 < config.DEFAULT_CONF_THRESHOLD <= 1.0
    assert config.ULTRASONIC_DANGER_THRESHOLD_CM > 0
    for pin in ("GREEN_LED", "RED_LED", "TRIG", "ECHO"):
        assert pin in config.ESP32_PIN_MAP
