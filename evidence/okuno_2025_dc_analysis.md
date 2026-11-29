# Okuno 2025 (Diabetes Care) — CGM metrics predict all-cause mortality: analysis memo

**Citation**: Okuno T, et al. *Continuous Glucose Monitoring Metrics Predict All-Cause Mortality in Diabetes: A Real-world Long-term Study.* Diabetes Care 2025;48(10):1794–1802. **PMID 40768053**.
**Status**: verified against full text (PMC12451845; DOI 10.2337/dc25-0716). Per-metric HRs, 95% CIs and per-1-SD scaling checked against Table 2.
**Scope**: **mixed diabetes, contrast population** — US Veterans Affairs, **65% T2D / 35% T1D**, insulin-treated, male-predominant. **Not T1D-lead**; the population qualifier must travel. This is convergent support for the CRS band logic, *not* a T1D mortality anchor.

## Why it matters here

Okuno is the **within-CGM-user, metric→mortality** contrast — the same axis as Kim 2026's within-user "sub-optimal vs better-controlled" split (`ratio_reference.md` Family C; within-user all-cause aHR 1.82) and Cai 2025's T2D TITR→mortality gradient — but with the **longest follow-up of the family (5 years)** and **per-metric hazard ratios** for biomarkers of the kind CRS bands would use. It is the "wrong contrast" for the CGM-*exposure* mortality gap (`study_durations.md` §"Evidence gap") — it does **not** compare CGM users to non-users — but a relevant contrast for calibrating how *degree of control within CGM users* maps to mortality.

## Design

- **N = 2,752** adults (≥21 y), VA, CGM initiators; **407 all-cause deaths** over **5-year follow-up**; median CGM use ~3 years.
- **Landmark design**: CGM metrics measured over a **6-month landmark (LM) window**, then used to predict **5-year mortality** from the landmark. This mirrors the logic a CRS would use — *a snapshot of current control predicts downstream risk*.

## Key findings — LM CGM metrics → 5-year all-cause mortality

Hazard ratios per **1-SD increase** in the landmark metric → 5-y all-cause mortality (Table 2):

| CGM metric | Base-model HR | **+ HbA1c-adjusted HR (95% CI)** | p |
|---|---|---|---|
| **Time in Range (TIR)** | 0.83 | **0.77 (0.66–0.90)** | <0.001 |
| Mean Glucose (MG) | 1.18 | 1.27 (1.09–1.47) | 0.002 |
| Time Above Range (TAR) | 1.20 | 1.27 (1.09–1.48) | 0.002 |
| **Coefficient of Variation (CV)** | 1.18 | **1.17 (1.04–1.32)** | 0.01 |
| **Glycemic Risk Index (GRI)** | 1.23 | **1.34 (1.15–1.57)** | <0.001 |

*(Scaling = per 1-SD increase, confirmed. "Base-model" = Model 2, risk-factor-adjusted [= the abstract's headline]; "+HbA1c" = Model 3. A fully-unadjusted Model 1 is stronger still — TIR 0.70 (0.63–0.78), MG 1.41, TAR 1.41, GRI 1.44 (1.30–1.59), CV 1.18. The HbA1c-adjusted estimates (Model 3) are **stronger** than the risk-factor-only model — HbA1c adjustment sharpens the CGM-metric associations rather than attenuating them, the beyond-HbA1c point.)*

Two results are load-bearing for the CRS:
1. **Beyond-HbA1c — and strengthening under adjustment.** All five associations **remained significant after adding landmark HbA1c to the model**, and the point estimates *sharpened* (TIR 0.83→0.77; GRI 1.23→1.34) rather than attenuating. In this cohort CGM metrics carried mortality-associated information beyond HbA1c — in line with the beyond-HbA1c argument (see also De Meulemeester 2024 for complications, Cai 2025 for T2D mortality, Kim 2026 within-user).
2. **CV is a near-independent predictor.** CV **remained significant when co-modelled with the other CGM metrics (p 0.01–0.03)** and did not attenuate their associations — support for treating glycaemic **variability (CV) as a distinct CRS axis**. The one exception: CV lost significance when combined with **GRI (p=0.09)**, consistent with GRI already embedding a variability/hypoglycaemia component (so CV and GRI partly overlap — do not double-count them).

## Relevance to the CRS calibration (sub-optimal vs well-controlled)

- Slots into the **within-user relativity family** alongside Kim (`../knowledge/actuarial/crs_calibration.md` §4.1 reference-frame; `ratio_reference.md` Family C/F). Where Kim gives one composite within-user contrast (suboptimal vs better, aHR 1.82) at ~1.9 y, Okuno gives **per-metric gradients (TIR/TAR/MG/CV/GRI)** at **5 y** — finer-grained and longer, in a broader insulin-treated population.
- **Supports the GRI composite** as a candidate acute-risk axis (`../knowledge/actuarial/crs_calibration.md` §4 item 5) — GRI carried the largest single HR (1.23 base model), the first hard-outcome association found for it, in a mixed population.
- **Supports the CV/variability axis** as partly independent (`../knowledge/actuarial/crs_calibration.md` temporal-dynamics / variability discussion).
- The **landmark design mirrors the underwriting act**: assess a fixed recent window of CGM control → price multi-year risk. This is a close published methodological analogue to what a CRS would do.

## Limitations / how to cite honestly

- **Mixed T1D/T2D (65/35), VA male-predominant, insulin-treated** — cannot be read as a T1D-specific result; use only as convergent, population-qualified support.
- **Observational / associational** (landmark cohort) — not causal; residual confounding by comorbidity plausible in a VA population.
- **Within-user only** — says nothing about CGM-vs-no-CGM (does not touch the exposure gap).
- **HRs are per 1-SD** — not per-10%/per-unit; keep the SD-scaling in mind when comparing to TIR/CV thresholds expressed in absolute units.
- Table 2 numbers checked against the full text.

## Summary (population-qualified)

> In a real-world VA cohort of 2,752 CGM-using adults with diabetes (65% type 2 / 35% type 1, insulin-treated; 407 deaths over 5 years), CGM metrics measured in a 6-month landmark window predicted 5-year all-cause mortality — lower time-in-range and higher mean glucose, time-above-range, coefficient of variation and Glycemic Risk Index each associated with higher mortality (per 1-SD, HbA1c-adjusted: TIR HR 0.77 [0.66–0.90], GRI 1.34 [1.15–1.57], MG/TAR 1.27, CV 1.17 [1.04–1.32]) — and **the associations strengthened rather than weakened after adjustment for HbA1c**, with **coefficient of variation near-independent of the other CGM metrics** (except GRI, with which it overlaps) (Okuno et al., Diabetes Care 2025;48(10):1794–1802). This is within-CGM-user evidence (not a CGM-vs-non-use comparison) and a mixed-diabetes population, but it is a 5-year observational association suggesting that the glycaemic metrics a CGM Risk Score would use — TIR, CV and a composite (GRI) — carry mortality-associated information beyond HbA1c.

## Consumed by

- `study_durations.md` §"Evidence gap" (listed as the 5-y within-user study — the right contrast for band calibration, wrong one for the exposure gap).
- `../knowledge/actuarial/crs_calibration.md` §4.1 (within-user relativity anchors — the second, longer-follow-up within-user anchor) and Item 5 (GRI — Okuno gives a first hard-outcome association + the CV–GRI overlap constraint).
- `ratio_reference.md` Family F (within-population glycaemic-metric → outcome).

## Cross-links

- Within-user T1D counterpart: `kim_2026_diabetologia_analysis.md` (Family C, aHR 1.82).
- T2D TITR→mortality counterpart: `cai_2025_dom_analysis.md`.
- Beyond-HbA1c complication counterpart: `de_meulemeester_2024_diabetologia_analysis.md`.
- Reference frames: `ratio_reference.md`; durations: `study_durations.md`.
