# ESP32 Hardware Setup

## Pin Mapping

| Component | ESP32 GPIO | Direction |
| --- | --- | --- |
| Green Safe LED | `GPIO 2` | Output |
| Red Danger LED | `GPIO 4` | Output |
| HC-SR04 `TRIG` | `GPIO 5` | Output |
| HC-SR04 `ECHO` | `GPIO 18` | Input |

## Serial Protocol (`115200` baud)

- **Host → ESP32:** `DANGER\n` (Red LED on) or `SAFE\n` (Green LED on)
- **ESP32 → Host:** JSON telemetry line, e.g. `{"dist_cm": 24.9, "danger": true}`

Flash `hardware/esp32_blindzone_warning/esp32_blindzone_warning.ino` via Arduino IDE. If no USB board is detected, `ESP32Interface` falls back to `SIMULATOR` mode automatically.
