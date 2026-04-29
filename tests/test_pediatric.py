import pytest
from triagepilot.dosing.pediatric import paracetamol_oral_mg


def test_paracetamol_basic():
    assert paracetamol_oral_mg(20) == 300.0


def test_paracetamol_cap_at_1000():
    # Anyone heavy enough to exceed 1000mg should be capped.
    assert paracetamol_oral_mg(80) == 1000.0


def test_paracetamol_rejects_nonpositive():
    with pytest.raises(ValueError):
        paracetamol_oral_mg(0)


from triagepilot.dosing.pediatric import amoxicillin_oral_mg


def test_amoxicillin_basic():
    # 25 kg child: 30 * 25 = 750 mg per dose
    assert amoxicillin_oral_mg(25) == 750.0
