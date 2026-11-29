# Braffett et al., Diabetes 2020 — Detailed Analysis (DCCT/EDIC neuropathy risk factors)

**Citation**: Braffett BH, Gubitosi-Klug RA, Albers JW, Feldman EL, Martin CL, White NH, Orchard TJ, Lopes-Virella M, Lachin JM, Pop-Busui R; DCCT/EDIC Research Group. *Risk Factors for Diabetic Peripheral Neuropathy and Cardiovascular Autonomic Neuropathy in the DCCT/EDIC Study.* Diabetes 2020;69(5):1000–1010. DOI 10.2337/db19-1046; PMID 32051148; PMCID PMC7171957. **⚠ Journal is *Diabetes*, NOT *Diabetes Care*** — cite the correct journal.
**Source/licence**: Full text consulted (ADA author-reuse licence, PMC7171957); free-to-read, not redistributed here. Numbers verified against full text 2026-07.
**Role**: The **risk-factor-structure** input for a BU/CRS complication-progression model. Shows which measurable factors co-load onto neuropathy — the complication class most directly tied to occupational disability (foot ulceration/amputation, falls, autonomic instability). Cross-ref `evidence/dcct_edic_longterm_effects.md` (deep memo for the "Braffett 2020" row), `knowledge/actuarial/crs_calibration.md`, and `evidence/cgm_metric_correlations.md` (glycaemia + albuminuria + eGFR collinearity). **This is risk-factor *identification* (GEE associations), NOT a treatment-effect study** — DCCT arm assignment was non-significant once glycaemia was in the model (DPN OR 1.05, 95% CI 0.83–1.32; CAN OR 1.12, 0.91–1.38), because mean HbA1c mediates the treatment effect.

## 1. Cohort and design
- DCCT/EDIC cohort, participants with **≥2 DPN assessments (n=1,386)** or **≥2 CAN assessments (n=1,434)**; mean total DCCT/EDIC period **~23 years**, through EDIC year 16/17 (2009/10).
- DPN = confirmed clinical neuropathy: ≥2 abnormal findings (symptoms/signs/reflexes) *plus* abnormal nerve conduction in ≥2 nerves. CAN = standardized cardiovascular reflex tests (R-R variation, Valsalva, postural BP).
- **Generalized estimating equation (GEE)** models, individual risk factors measured repeatedly (baseline / current / updated-mean / cumulative-incidence forms). Final multivariable models built block-wise (P<0.10 to enter, P<0.05 retained).

## 2. Headline findings
Over ~23 y: **33% developed DPN, 44% developed CAN**. (For reference, DCCT itself reduced DPN by 64% and CAN by 45% over its 6.5-y intensive window — reported in the same paper's intro, ref 11.)

**Final multivariable GEE model — DPN** (Table 4, ordered by importance):

| Factor | OR (95% CI) | Z |
|---|---|---|
| **Mean HbA1c (per 1%)** — dominant | **1.63 (1.51, 1.77)** | 11.81 |
| Age (per 5 y) | 1.42 (1.30, 1.55) | 8.05 |
| Duration of T1D (per 1 y) | 1.10 (1.08, 1.13) | 7.66 |
| Height (per 5 cm) | 1.27 (1.19, 1.35) | 7.31 |
| Any AER ≥300 mg/24h (macroalbuminuria) | 2.44 (1.60, 3.73) | 4.12 |
| Mean pulse rate (per 1 bpm) | 1.03 (1.01, 1.04) | 3.92 |
| β-blocker use | 2.50 (1.47, 4.24) | 3.38 |
| Any sustained AER ≥30 (microalbuminuria) | 1.48 (1.12, 1.96) | 2.76 |

**Final multivariable GEE model — CAN** (Table 4, ordered by importance):

| Factor | OR (95% CI) | Z |
|---|---|---|
| **Age (per 5 y)** — dominant | **1.50 (1.39, 1.62)** | 10.43 |
| Mean HbA1c (per 1%) | 1.27 (1.17, 1.37) | 6.04 |
| Any sustained AER ≥30 (microalbuminuria) | 1.95 (1.57, 2.43) | 5.96 |
| Duration of T1D (per 1 y) | 1.07 (1.05, 1.10) | 5.73 |
| Mean pulse rate (per 1 bpm) | 1.04 (1.02, 1.06) | 4.62 |
| Mean SBP (per 5 mmHg) | 1.11 (1.05, 1.17) | 3.75 |
| β-blocker use | 2.01 (1.37, 2.93) | 3.60 |
| eGFR <60 mL/min/1.73m² | 2.88 (1.59, 5.19) | 3.51 |
| Pulse rate (per 1 bpm) | 1.02 (1.00, 1.03) | 2.84 |
| Cigarette smoker | 1.31 (1.04, 1.66) | 2.28 |

(Isolated minimally-adjusted eGFR<60→CAN association was even stronger: OR 5.95, 95% CI 3.36–10.52, Table 3.)

## 3. Implications for the dossier

### 3.1 Risk-factor structure for a BU/CRS progression model
Glycaemia (mean HbA1c) is the **dominant modifiable factor for DPN** and the **second-strongest for CAN** (after age, which is non-modifiable). Crucially, **kidney markers co-load with glycaemia**: albuminuria (micro *and* macro) and eGFR<60 independently predict both neuropathies *after* HbA1c adjustment. This is the empirical basis for treating glycaemia + albuminuria + eGFR as a coupled complication-progression axis in the CRS calibration — and a caution against double-counting near-duplicate renal metrics (see `cgm_metric_correlations.md`).

### 3.2 Ordering nuance
For CAN, age, mean HbA1c, sustained albuminuria, duration and eGFR<60 are all retained and significant, **but eGFR<60 ranks 8th** (Z=3.51) — mean pulse rate, mean SBP and β-blocker use rank above it. State the exact Table-4 order when quoting.

> **Recommended brief language**: "In the DCCT/EDIC cohort followed ~23 years, 33% developed distal peripheral neuropathy and 44% cardiovascular autonomic neuropathy (Braffett 2020, *Diabetes*). In multivariable models, mean HbA1c was the dominant modifiable risk factor for DPN (OR 1.63 per 1%, 95% CI 1.51–1.77) and second only to age for CAN (OR 1.27, 1.17–1.37); albuminuria and eGFR<60 were independent predictors of both, confirming a coupled glycaemia–renal–neuropathy axis relevant to occupational-disability risk."

### 3.3 Caveats to carry
- **Association, not causation / not a treatment-effect study** — GEE identifies correlates; DCCT arm was non-significant after glycaemia adjustment.
- **β-blocker signal is likely confounding-by-indication** (the authors note β-blockers are not first-line in T1D and would not be expected to *cause* DPN) — do not read as a modifiable lever.
- Smoking was NOT a significant DPN factor here (contra other cohorts); the DCCT/EDIC smoking measure lacked pack-year granularity.
- Favourably-selected cohort (see de Boer/Orchard memos); 96.5% White.

---
*Verified against full text 2026-07. Not OA-redistributable.*
