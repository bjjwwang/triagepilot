# TriagePilot

> Clinical decision-support service for emergency-department triage.
> Risk scoring · weight-based dosing · alert escalation.

[![tests](https://img.shields.io/badge/tests-passing-success)](./.github/workflows/test.yml)
[![python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org)
[![license](https://img.shields.io/badge/license-MIT-informational)](./LICENSE)

---

## What it does

TriagePilot ingests a patient's vitals + presentation and produces:

- **Risk scores** (NEWS2, qSOFA, CURB-65, …) → triage category
- **Weight-based dose calculations** for time-critical paediatric drugs
- **Alert escalation rules** that fire when a parameter crosses a guideline boundary

It is **not** a diagnostic device. Outputs are decision *support* for a credentialed clinician.

## Modules

| Module | What's in it |
|---|---|
| `triagepilot.vitals`            | `VitalSigns` dataclass; range/quality validators |
| `triagepilot.scores.news2`      | National Early Warning Score 2 (NEWS2) |
| `triagepilot.dosing.pediatric`  | Weight-based mg/kg helpers, max-per-dose ceilings |
| `triagepilot.alerts`            | Escalation thresholds (sepsis, respiratory failure, hypovolemia) |

## Quickstart

```python
from triagepilot.vitals import VitalSigns
from triagepilot.scores.news2 import news2

vs = VitalSigns(
    respiratory_rate=24,
    spo2_pct=92,
    on_supplemental_oxygen=True,
    systolic_bp=98,
    heart_rate=118,
    temperature_c=38.6,
    consciousness="A",
)
print(news2(vs))   # → 7  (high risk; consider sepsis pathway)
```

## Clinical references

- NEWS2 — *Royal College of Physicians, 2017*
- qSOFA — *Singer et al., JAMA 2016*
- CURB-65 — *Lim et al., Thorax 2003*
- Paediatric dosing — *BNFc, 2024*

## Testing

```
pip install -e .[dev]
pytest -q
```

## License

MIT.

---

This repository is a **demo target** for [HoarePrompt-style automated PR review](https://hoare.bjjwwangs.win/pr.html). The pull requests opened against it are deliberately curated — some clean, some carrying the kind of subtle clinical-software bugs that real reviewers face — to showcase a structural review pipeline.
