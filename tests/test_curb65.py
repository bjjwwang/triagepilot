from triagepilot.scores.curb65 import curb65, CURB65Inputs


def _i(**kw):
    base = dict(confusion_new=False, urea_mmol_per_l=4.0, respiratory_rate=16,
                systolic_bp=120, diastolic_bp=78, age_years=40)
    base.update(kw); return CURB65Inputs(**base)


def test_curb65_low_risk():
    assert curb65(_i()) == 0


def test_curb65_high_risk_elderly_septic():
    assert curb65(_i(confusion_new=True, urea_mmol_per_l=12.0,
                     respiratory_rate=32, systolic_bp=84, age_years=78)) == 5
