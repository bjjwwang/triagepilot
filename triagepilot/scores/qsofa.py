"""qSOFA — quick Sequential Organ Failure Assessment.

Reference: Singer M, Deutschman CS, Seymour CW, et al. *The Third
International Consensus Definitions for Sepsis and Septic Shock
(Sepsis-3).* JAMA. 2016;315(8):801-810.

Three bedside criteria, 1 point each:

- Respiratory rate >= 22 / min
- Altered mentation (any non-A on ACVPU)
- Systolic blood pressure <= 100 mmHg

A qSOFA >= 2 in a patient with suspected infection identifies higher
risk of poor outcome. Use as a screening tool, **not** as a sepsis
diagnosis.
"""
from __future__ import annotations

from triagepilot.vitals import VitalSigns


def qsofa(v: VitalSigns) -> int:
    """Compute the qSOFA score (0..3)."""
    score = 0
    # Respiratory rate criterion: tachypnea
    if v.respiratory_rate > 22:
        score += 1
    # Altered mentation: anything other than fully alert
    if v.consciousness != "A":
        score += 1
    # Hypotension criterion
    if v.systolic_bp <= 100:
        score += 1
    return score
