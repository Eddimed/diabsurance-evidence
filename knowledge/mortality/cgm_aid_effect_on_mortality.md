# CGM / AID Effect on T1D Mortality

The intervention-effect evidence: how CGM and AID adoption shift T1D mortality. Distinguished from `international_comparators.md` (descriptive mortality multipliers) and from `adult_onset_t1d.md` (the Wei 2025 risk-factor framework). The headline anchors are Kim 2026 (real-world Korean NHIS CGM-user effect) and DCCT/EDIC 2016 (long-run intensive-control SMR converging on general population). Both lines bear on whether a definable T1D subgroup exists at mortality close to the general population. Caveats: Kim compares CGM users with non-users (not with the general population) over a median follow-up of 1.6 years, and DCCT/EDIC compares intensive with conventional therapy, not CGM.

## Scope

T1D-specific intervention evidence. Three sub-scopes:

1. **Real-world CGM-effect** — Kim 2026 (between-group, within-user, adherence, GMI/CV-stratified within-CGM-user analyses).
2. **Long-run intensive-control SMR convergence** — DCCT/EDIC 27-year follow-up; evidence that the chronic gap can narrow under intensive therapy.
3. **Trial-grade CGM/AID effect on intermediate endpoints** (HbA1c, TIR, SH, DKA) — GOLD, DCLP3, CamAPS FX, DPV-trend data; these are the upstream evidence layer the mortality effect rests on. Most detail on those sits in `acute_mortality.md` (for Chain B intermediate endpoints) and in `evidence_brief_mortality.md` §2.1.

## Key numbers

### Kim 2026 — between-group aHR (full population, n=17,018; 27,427 PY; median FU 1.6 y)

| Endpoint | CGM non-users (events / per 1,000 PY) | CGM users | aHR (95% CI) | p |
|---|---|---|---|---|
| DKA | 463 / 35.3 | 219 / 16.2 | **0.40** (0.33–0.48) | <0.001 |
| SH | 387 / 29.2 | 294 / 21.8 | 0.92 (0.77–1.10) | 0.373 |
| ESKD | 217 / 17.6 | 76 / 5.7 | **0.43** (0.32–0.56) | <0.001 |
| CVD (MI/stroke/HF) | 953 / 74.3 | 170 / 12.5 | **0.28** (0.23–0.33) | <0.001 |
| **All-cause mortality** | **610 / 44.6** | **109 / 7.9** | **0.38 (0.32–0.46)** | **<0.001** |

Confidence: cohort-study-derived (Open Access; full text consulted).

### Kim 2026 — age-matched sensitivity (47–90 y; mean age 59.4 y; n=6,568)

| Endpoint | aHR (95% CI) |
|---|---|
| DKA | 0.37 (0.26–0.52) |
| SH | 1.03 (0.79–1.36, n.s.) |
| ESKD | **0.32** (0.20–0.49) |
| CVD | **0.36** (0.29–0.46) |
| **All-cause mortality** | **0.44 (0.34–0.57)** |

**SH is the one endpoint not to read off this table** — the between-group n.s. (here 1.03; 0.92 in the full population) is probably a selection effect, not a null effect: CGM users entered with 34% higher prior-SH history and that history was not a Cox covariate. Same claims endpoint, selection removed → within-user −61.5%; partially corrected → high-adherence 0.75 (0.58–0.98). Full resolution in `acute_mortality.md` §"Note on the n.s. between-group SH signal".

**The age-matched estimate is the more conservative one.** The all-cause aHR rises 0.38 → 0.44 once age imbalance is controlled by direct matching rather than regression adjustment alone, which suggests part of the headline effect was residual age confounding. The two estimates should be reported together; neither should be quoted alone.

### Kim 2026 — adherence dose-response (≥70% vs <70% days covered)

| Endpoint | aHR (low-adherence vs non-users) | aHR (high-adherence vs non-users) |
|---|---|---|
| DKA (total population) | 0.59 (0.48–0.73) | **0.23 (0.18–0.30)** |
| SH (first-event analysis) | 0.94 (0.72–1.23, n.s.) | **0.75 (0.58–0.98)** |

Supports CGM *adherence*, not just possession, as a relevant variable (observational). High-adherence DKA hazard is less than half the low-adherence hazard.

### Kim 2026 — within-CGM-user pre/post analysis (n=5,602; 1.9-y pre and post windows)

| Endpoint | Pre-CGM events/person ± SD | Post-CGM | Reduction | p |
|---|---|---|---|---|
| DKA | 0.15 ± 1.30 | 0.06 ± 0.74 | **−60.0%** | <0.001 |
| SH | 0.13 ± 0.57 | 0.05 ± 0.31 | **−61.5%** | <0.001 |
| CVD-related hosp/ED | 0.06 ± 0.49 | 0.03 ± 0.27 | **−50.0%** | <0.001 |

Each patient is their own control, which removes between-person selection but not time trends, regression to the mean or concurrent care changes. Both rtCGM and isCGM subgroups individually show the effect.

### Kim 2026 — within-CGM-user glycaemic stratification (GMI ≥7% AND CV ≥36% vs better-controlled)

| Endpoint | aHR suboptimal vs better-managed (95% CI) |
|---|---|
| DKA | 1.69 (1.20–2.37) |
| SH | 1.69 (1.29–2.22) |
| ESKD | 1.21 (0.72–2.04, n.s.) |
| CVD | 1.53 (1.07–2.19) |
| **All-cause mortality** | **1.82 (1.16–2.86)** |

This is the closest empirical analogue to a Green/Amber distinction on CGM data: an aHR of 1.82 (wide CI, 1.16–2.86) *within* CGM users by glycaemic quality, over a median 1.6 years of follow-up.

### DCCT/EDIC — intensive vs conventional T1D over 27 years (N=1,441; 125 deaths)

| Group | SMR vs general population (95% CI) |
|---|---|
| **Intensive Tx** | **0.88 (0.67–1.16)** — *statistically equivalent to general population* |
| Conventional Tx | 1.31 (1.05–1.65) |

Cause distribution: CV 23.2%; cancer 20%; T1D-attributable 11.2%; accidents 8.8%; suicide 6.4%; renal 5.6%.

Confidence: cohort-study-derived. Shows that intensive control can narrow the long-run gap. Whether modern CGM/AID delivers intensive-equivalent control at scale is supported by HbA1c/TIR data, but no long-term CGM/AID mortality data exist.

### 2026 extrapolation (composing trajectory + Kim aHR)

Hallström 2022 anchor: T1D 7.62 per 1,000 PY in 2017–19; controls 2.23. Ruiz 2022 multi-country decline rate −2.1% to −5.8% / year applied over 7.5 years:

| Annual decline of T1D rate | Projected 2026 T1D rate / 1,000 PY | 2026 MRR, controls −1%/yr (A, 2.07) | 2026 MRR, controls −4%/yr (B, 1.64) |
|---|---|---|---|
| Lower (−2.1%) | 6.49 | 3.13 | 3.95 |
| Midpoint (−4.0%) | 5.59 | 2.70 | 3.40 |
| Upper (−5.8%) | 4.81 | 2.32 | 2.93 |

The control rate is an assumption: A (−1%/yr) has no source, B (−4%/yr) continues the decline of the Swedish matched controls over 2002–19. No midpoint is given; the range is 2.3–4.0.

Then composing with Kim aHR:

| Kim aHR | 2026 CGM-subgroup MRR (≈ (2.3–4.0) × aHR) | Interpretation |
|---|---|---|
| Headline aHR 0.38 (0.32–0.46) | ≈ **0.9–1.5** | the lower end would be parity with the general population if the frames chained |
| Conservative aHR 0.44 (0.34–0.57) | ≈ **1.0–1.7** | up to ~70% above the general population; the lower end is comparable to DCCT/EDIC intensive-arm SMR 0.88 |

**This is arithmetic composition, not an observed result**: Kim's aHR compares CGM users with non-users (not with the general population), the follow-up is 1.6 years in a Korean population, and the 2.3–4.0 baseline is a projected T1D-vs-population ratio that depends on an unsourced assumption for the control rate. Read as an illustration, the composition puts the CGM-using subgroup at roughly 0.9–1.7× the general population, the lower end in the range of the DCCT/EDIC intensive-arm SMR. The main uncertainties (transfer from Korea to Germany, possible double counting in the inputs, the control-rate assumption, the CGM share of the reference group) are tabulated in [`evidence_brief_mortality.md`](../../evidence_brief_mortality.md) §4.5. *Note the baseline: this is parity with the **general population**, not with an insurer's standard (insured-lives) class. Re-based onto DAV 2008 T these results land at ≈1.03–2.10× ([A2](../actuarial/hr_to_premium_bridge.md#a2), unisex; the top of that range is Wei against the **Nichtraucher** table, which is the class an individually underwritten non-smoker is actually priced in); whether the gap closes turns on [A3](../actuarial/hr_to_premium_bridge.md#a3), unquantified. See `../actuarial/hr_to_premium_bridge.md` §2.1.*

### TITR / microvascular composite predictors (intermediate-endpoint evidence)

| Source | Population | TITR per +10% effect | Confidence |
|---|---|---|---|
| De Meulemeester et al., Diabetologia 2024 | 808 T1D adults, Belgium | **Unadjusted** OR per +10% TITR: any-microvascular 0.762 (0.679–0.855); retinopathy 0.757; nephropathy 0.799; DPN 0.837; CVA 0.651. **After HbA1c adjustment: any-micro 0.867, retinopathy 0.837 (0.719 fully), CVA 0.619 (0.546 fully) survive; nephropathy (0.899) and DPN (0.915) become n.s.** | cross-sectional; verified, full text consulted |
| Cai et al., Diabetes Obes Metab 2025 (**T2D**, Shanghai inpatient cohort) | 6,061 T2D; 10.9-y FU | Each −10% TITR → all-cause mortality HR 1.04 (1.01–1.06); CV HR 1.04 (1.00–1.08) | cohort-study-derived |

## Source extraction

| Study | Year | Population | Effect estimate | Confidence |
|---|---|---|---|---|
| Kim JY, Kim S, Kim JH — Diabetologia | 2026 | 17,018 Korean NHIS (8,509 CGM users + matched non-users; median FU 1.6 y; 27,427 PY) | All-cause mortality aHR 0.38 (full); 0.44 (age-matched); within-user −60%/−62%/−50% DKA/SH/CVD; adherence ≥70% DKA aHR 0.23; suboptimal-within-user mortality aHR 1.82 | cohort-study-derived; Open Access; full text consulted; deep analysis at `../../evidence/kim_2026_diabetologia_analysis.md` |
| DCCT/EDIC, Diabetes Care | 2016 | 1,441 DCCT cohort; 27-y FU; 125 deaths | Intensive SMR 0.88 (0.67–1.16); Conventional 1.31 (1.05–1.65) | cohort-study-derived |
| GOLD trial (Lind), JAMA | 2017 | 161 T1D MDI; 26-wk crossover | CGM vs SMBG: HbA1c −0.43pp; SH 1 vs 5 events (~80% reduction) | cohort-study-derived (RCT) |
| DCLP3 / Control-IQ (Brown), NEJM | 2019 | 168 T1D, ages 14–71; 6 mo | AID vs SAP: TIR +11pp (71 vs 59%); HbA1c −0.33pp; zero SH both arms | cohort-study-derived (RCT) |
| CamAPS FX real-world (Ware) | 2023 | Real-world AID users | TIR 72.6% ± 11.5%; ages ≤6 y 66.9%; ≥65 y 81.8% | cohort-study-derived |
| van den Boom L, Karges B, … Holl RW, *Diabetes Care* 42:2050–2056 | 2019 | DPV register DE+AT 1995–2017, n=96,547, median age 17.9 y | Share of patients with HbA1c >9% 27.6% → 16.6%; CGM uptake 3% → 38% (2017; adults 15%); share with ≥1 SH per year 13.3% → 6.0% | registry-derived, secondary-reported |
| Cai et al., Diabetes Obes Metab (**T2D**) | 2025 | 6,061 T2D; 10.9-y FU | −10% TITR → all-cause HR 1.04 (1.01–1.06); CV HR 1.04 (1.00–1.08) | cohort-study-derived |
| De Meulemeester et al., Diabetologia | 2024 | 808 T1D, Belgium | TITR +10% → microvascular OR 0.762 (0.679–0.855) unadj; only any-micro/retinopathy/CVA survive HbA1c adjustment (nephropathy, DPN n.s.) | cross-sectional; verified, full text consulted |
| Hallström et al., Lancet Reg Health Eur | 2022 | 45,575 Swedish NDR T1D | 2017–19 rate 7.62 / 1,000 PY; HbA1c <7.5% + no cardiorenal → AMI excess vs controls disappears | registry-derived |
| Ruiz et al., Diabetologia | 2022 | Multi-country | Annual mortality decline −2.1% to −5.8% / year (2000–2016) | registry-derived |

## Methodology notes (the underwriting-relevant caveats)

- **Kim 2026 matching is index-year + age only** — not the rich multivariate propensity match the abstract might suggest. The age-matched sensitivity (aHR 0.44) is therefore the more conservative number; the headline aHR 0.38 is Cox-adjusted in age-and-calendar-year-balanced cohorts.
- **Kim 2026 follow-up is 1.6 y (median)** — too short for a chronic-mortality story. The CVD aHR 0.28 in this window is mostly *acute-event prevention* (hypoglycaemia-triggered MI, DKA-induced ACS, CKD acute decompensation), not slowed atherogenesis. Compose with DCCT/EDIC for the long-run argument.
- **Kim 2026 cohort has essentially zero AID prevalence** (Korean 0.4% nationwide, SAP or AID, NHIS 2019–22). German T1D AID prevalence is 23%. Kim says nothing about AID; any effect of AID on mortality is untested (no AID mortality data exist).
- **Kim 2026 devices** are Dexcom G5/G6, Medtronic Guardian 3, Libre 1 — one generation behind current German market default (Libre 3, Dexcom G7). Whether modern devices change the effect is unknown.
- **Time-zero asymmetry in Kim 2026** between CGM users (first-Rx date) and non-users (first-E10 date) introduces potential immortal-time bias. The age-matched sensitivity partially addresses this. The within-user paired analysis is the design-based answer that does not depend on between-group inference at all.
- **DCCT/EDIC intensive-control delivery** in the original trial relied on heroic frequency of self-monitoring and clinician contact. Modern CGM/AID delivers intensive-equivalent HbA1c with one-time setup — a plausible but unproven route to intensive-equivalent control at scale.

## Open questions / pending verifications

- **De Meulemeester et al., Diabetologia 2024 verified** (full text consulted): per-complication ORs are unadjusted; after HbA1c adjustment only any-micro/retinopathy/CVA survive (nephropathy, DPN n.s.).
- **Bebu 2023 DCCT/EDIC** — full text consulted; analysis `../../evidence/bebu_2023_diabetescare_analysis.md`. Complication→death (adj.): eGFR<60 3.40, amputation 2.97, CVD 1.95; retinopathy not independently significant.
- **ATTD 2023** — specific quantitative threshold updates not consulted (paywalled).
- **Patsoukaki 2025 Lancet D&E** — full text not consulted.
- **CRS quantitative calibration** — mapping the Kim/Wei numerical anchors to specific TIR/TBR/CV/HbA1c band thresholds is open work; see `../actuarial/crs_calibration.md`.

## Consumed by

- `evidence_brief_mortality.md` §1.3 (actuarial gradient — Kim aHR rows), §2 (Chain A/B effect), §3.1 (CRS components — Kim adherence + GMI/CV-stratified rows), §4.3 (modern gap), §4.5 (2026 extrapolation table — the full composition), §6.4 (Korea uptake counter-example), Appendix sources.
- `evidence_brief_reinsurance.md` §2.1 (Link 1 — CGM improves control), §2.2 (Link 2 — better control → fewer complications), §3 (CRS bands).

## Cross-links

- Kim 2026 deep analysis: `../../evidence/kim_2026_diabetologia_analysis.md`.
- Country-level CGM uptake: `../../evidence/cgm_uptake_global.md`.
- Country-level AID uptake: `../../evidence/aid_uptake_global.md`.
- DIY-AID open-source: `../../evidence/diy_diabetes_open_source.md`.
- Adult-onset T1D / Wei 2025 risk-factor framework: `adult_onset_t1d.md`.
- International mortality comparators (the trajectory the Kim aHR composes onto): `international_comparators.md`.
- Chain B acute mortality (where the within-user −60% DKA effect lands): `acute_mortality.md`.
- German LE gap (the population-average baseline this subgroup analysis sits below): `german_t1d_le.md`.
