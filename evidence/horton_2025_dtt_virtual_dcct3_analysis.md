# Horton et al., Diabetes Technology & Therapeutics 2025 — Detailed Analysis (virtual-CGM metrics vs cardiovascular outcomes)

**Citation**: Horton WB, Kovatchev BP, Kanapka LG, Beck RW. "The Virtual DCCT #3: Relationship of HbA1c and CGM Metrics with Cardiovascular Outcomes." *Diabetes Technol Ther* 2025;27(12):981–988. DOI 10.1177/15209156251369538. **Corrigendum**: DTT 2026;28(4):407, DOI 10.1177/15209156251373043.

**Source/licence**: Full text and corrigendum consulted. Open Access, CC-BY 4.0 (Mary Ann Liebert). Numbers verified against full text 2026-07.

**Role**: The macrovascular counterpart to Lachin 2022 on the CGM-metric strand. Supports CGM metrics as *legitimate prognostic endpoints on a par with HbA1c* for CV outcomes in T1D — but on **reconstructed** (not measured) CGM, so it does not close the real-CGM→hard-endpoint gap. Cross-ref `evidence/dcct_edic_longterm_effects.md`, `evidence/cgm_metric_correlations.md`, and the `study_durations.md` gap.

## 1. Attribution and design (read this first)

**NOT a DCCT/EDIC Research Group paper.** It is an independent secondary analysis by Horton/Kovatchev (UVA Center for Diabetes Technology) with Kanapka/Beck (JAEB Center), using original DCCT data obtained from the NIDDK Central Repository under a data-use agreement. The **corrigendum's sole change** is adding a funding/acknowledgment paragraph stating verbatim that the article "was not prepared under the auspices of the DCCT/EDIC study and does not represent analyses or conclusions of the DCCT/EDIC study group, NIDDK-CR, or NIH." **No numbers, tables, or conclusions changed in the corrigendum** — it is an acknowledgment addition only.

Design: machine-learning "virtual CGM" traces reconstructed for each of the 1,441 original DCCT participants (method per Kovatchev 2025 DTT 27:209–216), from which CGM metrics were computed. Discrete-time Cox proportional-hazard models (glycaemic metric as time-dependent covariate; adjusted for age, sex, diabetes duration) against **three CV-outcome definitions** — #1 all recorded DCCT CV events (154 events / 91 participants); #2 restricted "hard" endpoints (30 / 15); #3 major CV + major peripheral-vascular (108 / 52). DCCT-period only (ended 1993), no EDIC follow-up. Cohort means: HbA1c 8.2%, TIR 50%, TITR 31%, TAR 47%, TBR 2.9%. CIs uncorrected for multiplicity.

## 2. Headline findings (Tables 3–6, exact)

Participants with a CV outcome had **higher** HbA1c/mean glucose/TAR and **lower** TIR/TITR (Def. #1: TIR 47% vs 50%, TITR 29% vs 32%, HbA1c 8.4% vs 8.2%). Hypoglycaemia metrics (TBR, time <54, CV) were near-identical between groups.

**Adjusted HR per 1-SD change (Table 4):**

| Metric | Def #1 (all CV) | Def #2 (hard) | Def #3 (major CV+PVD) |
|---|---|---|---|
| HbA1c | 1.29 (1.06–1.57) | 1.86 (1.15–3.02) | 1.25 (0.96–1.63) |
| TIR 70–180 | 1.29 (1.05–1.60) | 1.61 (0.95–2.72) | 1.24 (0.94–1.65) |
| TITR 70–140 | 1.29 (1.03–1.60) | 1.51 (0.89–2.57) | 1.25 (0.94–1.67) |
| Mean glucose | 1.31 (1.06–1.60) | 1.77 (1.07–2.94) | 1.26 (0.96–1.65) |
| TAR >180 | 1.29 (1.04–1.60) | 1.60 (0.95–2.71) | 1.24 (0.94–1.65) |
| Time >250 | 1.31 (1.07–1.59) | 1.81 (1.11–2.95) | 1.25 (0.95–1.63) |

Key read: for the all-CV definition, **CGM metrics carry ~the same CV-predictive signal as HbA1c (≈1.29 vs 1.29–1.31), not a stronger one.** For Defs #2 and #3 many CIs are wide and cross 1.0 (3/5 CGM HRs in #2; all 5 in #3) owing to small event counts — the authors note this and caution against ruling associations in or out. Hard-endpoint counts are small: **24 major CV events in 12 participants; 84 major peripheral-vascular events in 44.** Hypoglycaemia (Table 6): TBR **not** associated with CV harm — a slight *protective* trend (Def #1 adjusted HR 0.79, 95% CI 0.63–0.99 per 1-SD TBR rise), consistent across definitions and the 0.5-SD supplement. Authors' conclusion: CGM metrics "support the case for CGM metrics to be included as primary end points in type 1 diabetes clinical trials."

## 3. Implications for the dossier

### 3.1 What it genuinely supports
CGM metrics are *legitimate prognostic endpoints, statistically interchangeable with HbA1c* for CV risk in a T1D cohort. This supports CGM-derived metrics as defensible prognostic inputs (on reconstructed data, see limits).

### 3.2 The three limits (to be stated with any use)
1. **Reconstructed, not measured, CGM.** Virtual traces from 1980s–90s sparse fingerstick data; the authors concede "not every individual reconstructed CGM data point can be considered accurate." This is an in-silico proof-of-concept.
2. **Not superiority.** CGM ≈ HbA1c (≈1.29 vs 1.29–1.31), so this is *parity*, not a case that CGM out-predicts HbA1c for CV outcomes — the same directional message as Lachin 2022 on the microvascular side.
3. **Does not show CGM *use* reduces hard endpoints,** and does not close the `study_durations.md` "no long-term real-CGM→hard-endpoint (mortality/BU)" gap. It links *reconstructed metric levels* to CV events; it says nothing about a device-use intervention. Small hard-endpoint counts (24 CV events / 12 people) further limit magnitude claims.

### 3.3 Direction/structure, not magnitude
Use as directional support that (a) hyperglycaemia-axis CGM metrics track macrovascular risk like HbA1c and (b) hypoglycaemia/TBR shows no CV-harm signal here — compatible with loading the hyperglycaemia axis and treating TBR separately in a composite (`cgm_metric_correlations.md`). Do not import the HR magnitudes into T1D calibration as real-CGM effect sizes.

**Recommended brief language:**
> An independent virtual-CGM re-analysis of DCCT (Horton 2025; explicitly *not* a DCCT/EDIC Research Group paper) found reconstructed CGM metrics predicted cardiovascular outcomes about as well as HbA1c (adjusted HR ≈1.29 per SD for both), with no CV-harm signal from time-below-range. This supports CGM metrics as legitimate prognostic endpoints on a par with HbA1c, but rests on reconstructed — not measured — CGM and small event counts, and does not show that CGM use lowers hard endpoints.

---
*Verified against full text 2026-07.*
