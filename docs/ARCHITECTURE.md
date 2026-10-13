# Architecture Overview

```mermaid
flowchart LR
  Cam["Camera / Webcam"] --> Det["YOLOv8 / ONNX Detector"]
  Det --> Zone["DangerZone Polygon"]
  Zone --> Alert["AlertManager (Cooldown + Audio)"]
  Alert --> ESP["ESP32 Serial / Simulator"]
  ESP --> HW["HC-SR04 + Red/Green LEDs"]
  Zone --> Tel["SessionTelemetry"]
  Det --> UI["Streamlit / Vercel Web UI"]
```

## Components

- `config.py` — Thresholds, ESP32 pin map, colors, and normalized zone presets.
- `detector.py` / `utils/onnx_detector.py` — PyTorch YOLOv8 and lightweight ONNXRuntime inference.
- `danger_zone.py` — Polygon mapping, point-in-polygon collision check, and HUD rendering.
- `alert_manager.py` — Debounced audio alerts with cooldown timers and hardware signaling.
- `esp32_interface.py` — USB serial bridge with automatic hardware simulator fallback.
- `utils/geometry.py` & `utils/telemetry.py` — Bounding-box math and session metrics tracking.
- `api/index.py` & `app.py` — Vercel serverless web demo and local Streamlit dashboard.
