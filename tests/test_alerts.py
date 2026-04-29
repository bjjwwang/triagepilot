from triagepilot.alerts import alert_for_news2


def test_alert_low_score_returns_none():
    """Patient with NEWS2 of 0 should not trigger any alert."""
    assert alert_for_news2(0) == "NONE"
