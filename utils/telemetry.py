"""Lightweight in-memory telemetry tracker for pedestrian warning sessions."""

import time
from dataclasses import dataclass, field
from typing import Dict, List


@dataclass
class AlertEvent:
    timestamp: float
    person_count: int
    distance_cm: float
    zone_name: str
    triggered_audio: bool


@dataclass
class SessionTelemetry:
    """Collects frame-level detection metrics and computes session summaries."""

    started_at: float = field(default_factory=time.time)
    frames_processed: int = 0
    danger_frames: int = 0
    alerts_triggered: int = 0
    min_distance_cm: float = float("inf")
    events: List[AlertEvent] = field(default_factory=list)

    def record_frame(
        self,
        in_danger: bool,
        person_count: int = 0,
        distance_cm: float = -1.0,
        zone_name: str = "Front Blind Spot",
        triggered_audio: bool = False,
    ) -> None:
        self.frames_processed += 1
        if distance_cm > 0:
            self.min_distance_cm = min(self.min_distance_cm, distance_cm)
        if in_danger:
            self.danger_frames += 1
            if triggered_audio:
                self.alerts_triggered += 1
            self.events.append(
                AlertEvent(
                    timestamp=time.time(),
                    person_count=person_count,
                    distance_cm=distance_cm,
                    zone_name=zone_name,
                    triggered_audio=triggered_audio,
                )
            )
            if len(self.events) > 200:
                self.events.pop(0)

    def summary(self) -> Dict[str, object]:
        elapsed = max(0.001, time.time() - self.started_at)
        danger_rate = (
            round((self.danger_frames / self.frames_processed) * 100, 2)
            if self.frames_processed > 0
            else 0.0
        )
        return {
            "frames_processed": self.frames_processed,
            "danger_frames": self.danger_frames,
            "danger_rate_pct": danger_rate,
            "alerts_triggered": self.alerts_triggered,
            "min_distance_cm": None if self.min_distance_cm == float("inf") else round(self.min_distance_cm, 1),
            "avg_fps": round(self.frames_processed / elapsed, 2),
        }
