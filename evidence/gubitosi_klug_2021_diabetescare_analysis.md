# Gubitosi-Klug et al., Diabetes Care 2021 — Detailed Analysis (DCCT/EDIC microvascular→CVD)

**Citation**: Gubitosi-Klug R, Gao X, Pop-Busui R, de Boer IH, White N, Aiello LP, Miller R, Palmer J, Tamborlane W, Wallia A, Kosiborod M, Lachin JM, Bebu I; DCCT/EDIC Research Group. *Associations of Microvascular Complications With the Risk of Cardiovascular Disease in Type 1 Diabetes.* Diabetes Care 2021;44(7):1499–1505. DOI 10.2337/dc20-3104; PMID 33980605; PMCID PMC8323173.

**Source/licence**: Full text consulted (PMC8323173); ADA educational-use terms — free-to-read, not redistributed here. Numbers verified against full text 2026-07.

**Role**: the **micro→macro axis** of the DCCT/EDIC evidence — it quantifies how established microvascular markers (retinopathy, kidney disease, cardiac autonomic neuropathy) predict *subsequent* CVD/MACE. Complements Bebu 2023 (complication clustering, `evidence/bebu_2023_diabetescare_analysis.md`) and Gubitosi-Klug 2016 (the glycaemia→CVD causal spine). This is a **risk-stratification substrate**: it identifies which observable complications carry independent CV-risk information beyond age/HbA1c/traditional factors — the strongest survivor being **albuminuria / reduced eGFR**. Note: this is an *observational within-cohort association* analysis (time-varying Cox), not a randomised contrast — direction and independence, not causal magnitude.

## 1. Cohort and design
Same DCCT/EDIC cohort (all **1,441** participants; aged 13–39 at entry; n=711 intensive / 730 conventional), followed **>35 years** — analyses use combined DCCT/EDIC data to EDIC year ~24 (~2017). No participant had CVD or MACE at DCCT enrolment. Microvascular exposures assessed as **time-varying covariates** (0 before onset, 1 after): PDR and/or CSME (retinopathy); sustained moderate albuminuria (AER ≥30 mg/24 h), severe albuminuria (AER ≥300), sustained eGFR <60 mL/min/1.73 m² (kidney); and CAN (cardiovascular reflex testing). Cox models were unadjusted, minimally adjusted (baseline age + mean updated HbA1c), and fully adjusted (traditional CVD risk factors). Outcomes: **239 CVD events (6.1/1,000 patient-years); 120 MACE (3.0/1,000 patient-years)**.

## 2. Headline findings
Unadjusted HRs spanned **1.86–3.18 for any CVD** and **2.09–3.63 for MACE** across microvascular markers; the strongest was **eGFR <60**. All remained significant after age+HbA1c adjustment. After **full adjustment** for traditional CVD risk factors, only sustained albuminuria (± reduced eGFR) and combined retinal+kidney disease survived for CVD.

| Marker | CVD unadj. HR (95% CI) | CVD fully-adj. HR (95% CI), P |
|---|---|---|
| eGFR <60 mL/min/1.73 m² | 3.18 (2.15, 4.69) | 1.48 (0.97, 2.23), 0.066 (n.s.) |
| Sustained AER ≥30 and/or eGFR <60 | 2.36 (1.82, 3.05) | **1.54 (1.15, 2.07), 0.0038** |
| Sustained AER ≥30 mg/24 h | 2.22 (1.71, 2.87) | **1.47 (1.09, 1.97), 0.0119** |
| AER ≥300 mg/24 h | 2.13 (1.51, 3.01) | 1.15 (0.78, 1.70), 0.49 (n.s.) |
| PDR and/or CSME | 1.98 (1.51, 2.58) | 1.13 (0.84, 1.53), n.s. |
| CSME | 1.86 (1.40, 2.46) | 1.03 (0.77, 1.40), n.s. |
| CAN | 1.91 (1.45, 2.51) | 1.11 (0.83, 1.49), n.s. |
| Retinal+kidney disease (0/1/2 burden) | 1.81 (1.54, 2.12) | **1.28 (1.05, 1.56), 0.0127** |

For MACE the unadjusted range ran PDR 2.09 (1.41, 3.11) → eGFR <60 3.63 (2.20, 5.97); no marker retained significance after full adjustment (smaller N: 120 MACE). Event rates were steeply higher with disease present — e.g. eGFR <60: 28.4 vs 5.5 CVD/1,000 PY; AER ≥300: 16.1 vs 5.4.

## 3. Implications for the dossier
**What it adds.** A ranked, within-T1D map of which microvascular complications carry CV-risk information *independent* of age and glycaemic history. **Kidney markers (albuminuria, eGFR <60) are the durable independent predictors** — retinopathy and CAN largely wash out once systolic BP and traditional factors are adjusted (systolic BP had the strongest attenuating effect). This supports a stratification layer that weights renal markers heavily.

**Boundary conditions / caveats.** Same DCCT entry exclusions (no baseline CVD/HTN/dyslipidaemia; largely Caucasian; younger and shorter-duration than e.g. FinnDiane — which likely explains why PDR was independently predictive there but not here). Retinopathy/CAN assessed less frequently than renal outcomes → reduced power to detect their associations. 220/239 CVD and all 120 MACE occurred during the observational EDIC phase — this is association, not randomised causation. MACE associations underpowered.

> **Recommended brief language**: "Within the DCCT/EDIC T1D cohort, microvascular complications predicted subsequent CVD with unadjusted HRs of 1.86–3.18 (MACE 2.09–3.63). After adjustment for traditional CV risk factors, **renal markers remained independently predictive** — sustained albuminuria (AER ≥30 mg/24 h) HR 1.47 (95% CI 1.09–1.97) and albuminuria and/or eGFR <60 HR 1.54 (1.15–2.07) — whereas retinopathy and cardiac autonomic neuropathy did not retain independent significance. This identifies albuminuria/eGFR as the microvascular marker with the most robust independent CV-risk information in this cohort, relevant as a stratifier alongside glycaemic metrics. (Observational within-cohort associations, not randomised contrasts; DCCT entry excluded baseline CVD/hypertension/dyslipidaemia.)"

---
*Verified against full text 2026-07. Free-to-read, not OA-redistributable.*
