"""Threshold-driven alert rules.

These are intentionally simple and conservative. Any borderline case
should escalate up rather than down.
"""
from __future__ import annotations
from typing import Literal

from triagepilot.vitals import VitalSigns


AlertLevel = Literal["NONE", "WATCH", "URGENT", "CRITICAL"]


def alert_for_news2(score: int) -> AlertLevel:
    """Map a NEWS2 aggregate to an alert level."""
    if score >= 7:
        return "CRITICAL"
    if score >= 5:
        return "URGENT"
    if score >= 1:
        return "WATCH"
    return "NONE"
