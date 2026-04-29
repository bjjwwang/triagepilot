"""Patient vital-sign data types and basic validators.

A `VitalSigns` instance is the canonical input to all scoring functions
in `triagepilot.scores.*`. Construct it once at the API edge so that the
score functions can rely on consistent units and ranges.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Literal


Consciousness = Literal["A", "C", "V", "P", "U"]
"""ACVPU consciousness scale.

A = Alert · C = Confused (new) · V = Voice · P = Pain · U = Unresponsive
"""


@dataclass(frozen=True)
class VitalSigns:
    """Snapshot of a patient's vital signs at a single time point.

    Units are fixed at construction time and never converted downstream:

    - `respiratory_rate`        breaths per minute
    - `spo2_pct`                percent oxygen saturation (0-100)
    - `on_supplemental_oxygen`  patient is currently on any O2
    - `systolic_bp`             mmHg
    - `heart_rate`              beats per minute
    - `temperature_c`           degrees Celsius
    - `consciousness`           ACVPU literal
    """
    respiratory_rate: int
    spo2_pct: int
    on_supplemental_oxygen: bool
    systolic_bp: int
    heart_rate: int
    temperature_c: float
    consciousness: Consciousness = "A"
    opt_out_alerts: bool = False

    def __post_init__(self) -> None:
        if not (0 < self.respiratory_rate < 100):
            raise ValueError(f"respiratory_rate out of plausible range: {self.respiratory_rate}")
        if not (0 <= self.spo2_pct <= 100):
            raise ValueError(f"spo2_pct out of range: {self.spo2_pct}")
        if not (40 <= self.systolic_bp <= 280):
            raise ValueError(f"systolic_bp out of plausible range: {self.systolic_bp}")
        if not (20 <= self.heart_rate <= 260):
            raise ValueError(f"heart_rate out of plausible range: {self.heart_rate}")
        if not (28.0 <= self.temperature_c <= 43.0):
            raise ValueError(f"temperature_c out of plausible range: {self.temperature_c}")
