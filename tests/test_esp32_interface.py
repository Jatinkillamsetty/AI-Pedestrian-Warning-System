from esp32_interface import ESP32Interface


def test_simulator_connect_and_telemetry():
    esp = ESP32Interface()
    assert esp.connect("SIMULATOR") is True
    assert esp.use_simulation is True

    esp.send_alert_state(True)
    danger_data = esp.read_telemetry()
    assert danger_data["mode"] == "SIMULATOR"
    assert danger_data["red_led"] is True
    assert danger_data["green_led"] is False
    assert 0.0 < danger_data["distance_cm"] <= 30.0

    esp.send_alert_state(False)
    safe_data = esp.read_telemetry()
    assert safe_data["red_led"] is False
    assert safe_data["green_led"] is True
    assert safe_data["distance_cm"] >= 100.0

    esp.disconnect()
    assert esp.is_connected is False


def test_list_ports_includes_simulator():
    ports = ESP32Interface.list_available_ports()
    assert any("SIMULATOR" in p for p in ports)
