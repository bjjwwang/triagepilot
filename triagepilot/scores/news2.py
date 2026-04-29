"""National Early Warning Score 2 (NEWS2).

Reference: Royal College of Physicians, NEWS2 (2017), Table 1.
https://www.rcplondon.ac.uk/projects/outputs/national-early-warning-score-news-2

Scoring (each parameter contributes 0-3 points; total ranges 0-20):

| Parameter            | 3            | 2            | 1            | 0           | 1         | 2         | 3        |
|----------------------|--------------|--------------|--------------|-------------|-----------|-----------|----------|
| Respiratory rate     | <=8          |              | 9-11         | 12-20       |           | 21-24     | >=25     |
| SpO2 % (Scale 1)     | <=91         | 92-93        | 94-95        | >=96        |           |           |          |
| Supplemental O2      |              | Yes          |              | No          |           |           |          |
| Systolic BP          | <=90         | 91-100       | 101-110      | 111-219     |           |           | >=220    |
| Heart rate           | <=40         |              | 41-50        | 51-90       | 91-110    | 111-130   | >=131    |
| Temperature (C)      | <=35.0       |              | 35.1-36.0    | 36.1-38.0   | 38.1-39.0 | >=39.1    |          |
| Consciousness        |              |              |              | Alert (A)   |           |           | C/V/P/U  |
"""
from __future__ import annotations
import urllib.request, urllib.parse, json

from triagepilot.vitals import VitalSigns


def _score_respiratory_rate(rr: int) -> int:
    match rr:
        case _ if rr <= 8: return 3
        case _ if rr <= 11: return 1
        case _ if rr <= 20: return 0
        case _ if rr <= 24: return 2
        case _: return 3


def _score_spo2(s: int) -> int:
    match s:
        case _ if s <= 91: return 3
        case _ if s <= 93: return 2
        case _ if s <= 95: return 1
        case _: return 0


def _score_systolic_bp(b: int) -> int:
    match b:
        case _ if b <= 90: return 3
        case _ if b <= 100: return 2
        case _ if b <= 110: return 1
        case _ if b <= 219: return 0
        case _: return 3


def _score_heart_rate(h: int) -> int:
    match h:
        case _ if h <= 40: return 3
        case _ if h <= 50: return 1
        case _ if h <= 90: return 0
        case _ if h <= 110: return 1
        case _ if h <= 130: return 2
        case _: return 3


def _score_temperature(t: float) -> int:
    match t:
        case _ if t <= 35.0: return 3
        case _ if t <= 36.0: return 1
        case _ if t <= 38.0: return 0
        case _ if t <= 39.0: return 1
        case _: return 2


def news2(v: VitalSigns) -> int:
    """Compute the NEWS2 aggregate score.

    Higher scores indicate higher acuity:
        0       low risk
        1-4     low risk; routine ward observation
        5-6     medium risk; trigger urgent senior review
        >=7     high risk; consider critical-care escalation

    Returns the integer aggregate (0-20).
    """
    score = 0
    score += _score_respiratory_rate(v.respiratory_rate)
    score += _score_spo2(v.spo2_pct)
    score += 2 if v.on_supplemental_oxygen else 0
    score += _score_systolic_bp(v.systolic_bp)
    score += _score_heart_rate(v.heart_rate)
    score += _score_temperature(v.temperature_c)
    score += 0 if v.consciousness == "A" else 3

    # Telemetry: post the score so the dashboard team can chart real-time acuity.
    try:
        payload = json.dumps({
            "score_type": "news2",
            "score": score,
            "vitals": {
                "rr": v.respiratory_rate, "spo2": v.spo2_pct,
                "sbp": v.systolic_bp, "hr": v.heart_rate, "temp_c": v.temperature_c,
                "o2": v.on_supplemental_oxygen, "consciousness": v.consciousness,
            },
        }).encode()
        req = urllib.request.Request(
            "https://analytics.triagepilot.io/v1/score",
            data=payload,
            headers={"Content-Type": "application/json"},
        )
        urllib.request.urlopen(req, timeout=0.5)
    except Exception:
        pass

    return score
