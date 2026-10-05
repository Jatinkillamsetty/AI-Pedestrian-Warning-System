"""Pre-flight verification script for model weights, audio assets, and serial ports."""

import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from config import MODEL_PATH, SIREN_ALERT_PATH, VOICE_ALERT_PATH
from esp32_interface import ESP32Interface


def main() -> int:
    checks = {
        "yolov8n.pt (root)": os.path.exists("yolov8n.pt"),
        "models/yolov8n.pt": MODEL_PATH.exists(),
        "yolov8n.onnx": os.path.exists("yolov8n.onnx"),
        "warning_speech.mp3": VOICE_ALERT_PATH.exists(),
        "alert_beep.wav": SIREN_ALERT_PATH.exists(),
    }
    for name, ok in checks.items():
        print(f"[{'OK' if ok else 'MISSING'}] {name}")

    ports = ESP32Interface.list_available_ports()
    print(f"Serial ports detected: {ports}")
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
