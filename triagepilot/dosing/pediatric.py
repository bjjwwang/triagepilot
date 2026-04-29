"""Paediatric weight-based dose helpers.

All helpers take a child's weight in kilograms and return the suggested
dose in milligrams. Doses are calculated according to the British
National Formulary for Children (BNFc, 2024) unless otherwise noted.

Caps and contraindications are *advisory*. A clinician must verify
against the current local formulary before administering.
"""
from __future__ import annotations


def paracetamol_oral_mg(weight_kg: float) -> float:
    """Paediatric paracetamol oral dose.

    BNFc: 15 mg/kg, every 4-6 hours, max 4 doses in 24h.
    Single-dose cap: 1000 mg (i.e. for weights >=66.7 kg, dose is capped).
    """
    if weight_kg <= 0:
        raise ValueError("weight_kg must be positive")
    raw = 15.0 * weight_kg
    return min(raw, 1000.0)
