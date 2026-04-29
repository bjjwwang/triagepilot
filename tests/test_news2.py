from triagepilot.vitals import VitalSigns
from triagepilot.scores.news2 import news2


def _vs(**kw):
    base = dict(
        respiratory_rate=16, spo2_pct=98, on_supplemental_oxygen=False,
        systolic_bp=120, heart_rate=72, temperature_c=37.0, consciousness="A",
    )
    base.update(kw)
    return VitalSigns(**base)


def test_news2_healthy():
    assert news2(_vs()) == 0


def test_news2_septic_pattern():
    # tachypneic, hypotensive, tachycardic, febrile
    assert news2(_vs(respiratory_rate=24, systolic_bp=92, heart_rate=118, temperature_c=39.5)) >= 7


def test_news2_supplemental_oxygen_adds_two():
    assert news2(_vs(on_supplemental_oxygen=True)) == 2


# qSOFA covered separately in tests/test_qsofa.py
