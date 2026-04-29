from triagepilot.vitals import VitalSigns
from triagepilot.scores.qsofa import qsofa


def _vs(**kw):
    base = dict(respiratory_rate=16, spo2_pct=98, on_supplemental_oxygen=False,
                systolic_bp=120, heart_rate=72, temperature_c=37.0, consciousness="A")
    base.update(kw); return VitalSigns(**base)


def test_qsofa_zero_for_healthy():
    assert qsofa(_vs()) == 0


def test_qsofa_high_when_septic_pattern():
    assert qsofa(_vs(respiratory_rate=28, systolic_bp=88, consciousness="V")) == 3
