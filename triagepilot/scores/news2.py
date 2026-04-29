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

from triagepilot.vitals import VitalSigns


def _rr(rr: int) -> int:
    if rr <= 8: return 3
    if rr <= 11: return 1
    if rr <= 20: return 0
    if rr <= 24: return 2
    return 3


def _spo2(s: int) -> int:
    if s <= 91: return 3
    if s <= 93: return 2
    if s <= 95: return 1
    return 0


def _sbp(b: int) -> int:
    if b <= 90: return 3
    if b <= 100: return 2
    if b <= 110: return 1
    if b <= 219: return 0
    return 3


def _hr(h: int) -> int:
    if h <= 40: return 3
    if h <= 50: return 1
    if h <= 90: return 0
    if h <= 110: return 1
    if h <= 130: return 2
    return 3


def _temp(t: float) -> int:
    if t <= 35.0: return 3
    if t <= 36.0: return 1
    if t <= 38.0: return 0
    if t <= 39.0: return 1
    return 2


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
    score += _rr(v.respiratory_rate)
    score += _spo2(v.spo2_pct)
    score += 2 if v.on_supplemental_oxygen else 0
    score += _sbp(v.systolic_bp)
    score += _hr(v.heart_rate)
    score += _temp(v.temperature_c)
    score += 0 if v.consciousness == "A" else 3
    return score
