"""CURB-65 community-acquired pneumonia severity score.

Reference: Lim WS et al. *Defining community acquired pneumonia
severity on presentation to hospital: an international derivation and
validation study.* Thorax 2003; 58:377-382.

Each criterion contributes 1 point if present:

| Criterion                                        | Threshold                           |
|--------------------------------------------------|-------------------------------------|
| **C** — Confusion (new)                          | AMTS <= 8 or new confusion          |
| **U** — Urea (blood urea nitrogen)               | > 7 mmol/L                          |
| **R** — Respiratory rate                         | >= 30 / min                         |
| **B** — Blood pressure                           | systolic < 90 mmHg or diastolic <= 60 |
| **65** — Age                                     | >= 65 years                         |

Total 0-2 → outpatient consideration; 3-5 → admit, consider ICU at 4-5.
"""
from __future__ import annotations
from dataclasses import dataclass


@dataclass(frozen=True)
class CURB65Inputs:
    confusion_new: bool
    urea_mmol_per_l: float
    respiratory_rate: int
    systolic_bp: int
    diastolic_bp: int
    age_years: int


def curb65(i: CURB65Inputs) -> int:
    """Compute the CURB-65 score (integer 0..5)."""
    score = 0
    if i.confusion_new:
        score += 1
    if i.urea_mmol_per_l > 7.0:
        score += 1
    if i.respiratory_rate >= 30:
        score += 1
    if i.systolic_bp < 90 or i.diastolic_bp <= 60:
        score += 1
    if i.age_years >= 65:
        score += 1
    return score
