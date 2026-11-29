# `knowledge/invalidity/folgeerkrankungen/` — Axis A

Diabetic-complication view of the invalidity evidence. One file per T1D-relevant complication category, following the DDG-Praxisempfehlungen / DDG-Leitlinien staging conventions.

For the file template see [`../../ARCHITECTURE.md` §6.2](../../ARCHITECTURE.md). For the two-axis design rationale see [`../README.md`](../README.md). For the crosswalk-to-Axis-B discipline see [`../crosswalk/README.md`](../crosswalk/README.md).

## File inventory

| File | Complication category | Status |
|---|---|---|
| `retinopathie.md` | Diabetic retinopathy — non-proliferative, proliferative, macular oedema, blindness endpoint | populated; DDG-Praxisempfehlung text not retrieved |
| `nephropathie.md` | Diabetic nephropathy — albuminuria stages, eGFR decline, ESRD / dialysis endpoint | populated; DDG-Praxisempfehlung text not retrieved |
| `neuropathie.md` | Peripheral neuropathy (sensorimotor + autonomic) — pain, gait, cardiac autonomic neuropathy | populated; DDG-Praxisempfehlung text not retrieved |
| `dfs.md` | Diabetisches Fußsyndrom — ulcer staging, amputation endpoint | populated; DDG-Praxisempfehlung text not retrieved |
| `kardiovaskulaer.md` | Cardiovascular complications — MI, stroke, heart failure, hypertension in T1D | populated; DDG-Praxisempfehlung text not retrieved |
| `akute_ereignisse.md` | DKA + severe hypoglycemia (Chain B mortality; also disability via cognitive sequelae) — cross-link to `../../mortality/acute_mortality.md` | populated |
| `mental_health.md` | Diabetes-Distress, depression, eating disorders (incl. diabulimia) — Psychisch BU-bucket dominant feeder | populated; DDG-Praxisempfehlung text not retrieved |
| `knochenpathologie.md` | (optional, lower-confidence) — T1D-associated bone density / fracture risk | not created — optional, deferred |

## Sourcing entry points

- **DDG Praxisempfehlungen index** (`ddg.info/behandlung-leitlinien`) — one Leitlinie per complication; canonical clinical-staging source. Use this for the "Clinical definition" section of each file; do not re-derive.
- Existing `evidence_brief_reinsurance.md` §2.2 chain of references — already integrated.
- For CGM/AID effect on each complication: the existing `evidence/mortality_literature.md` Chain A entries cover most pathways already (Lind 2014 by HbA1c band; DCCT/EDIC complication endpoints).
