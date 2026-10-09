from utils.telemetry import SessionTelemetry


def test_session_telemetry_summary():
    t = SessionTelemetry()
    t.record_frame(in_danger=False, person_count=0, distance_cm=180.0)
    t.record_frame(in_danger=True, person_count=2, distance_cm=22.5, triggered_audio=True)
    t.record_frame(in_danger=True, person_count=1, distance_cm=28.0, triggered_audio=False)

    s = t.summary()
    assert s["frames_processed"] == 3
    assert s["danger_frames"] == 2
    assert s["alerts_triggered"] == 1
    assert s["min_distance_cm"] == 22.5
    assert s["danger_rate_pct"] == 66.67
