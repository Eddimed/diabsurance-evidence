# Ratio reference — what each HR / aHR / MRR / SMR / OR actually compares

**Purpose:** every relative-risk statistic the dossier relies on has a *specific numerator and denominator population*, and they are **not the same across studies** — Kim's headline 0.44 (CGM users vs T1D non-users), Kim's 1.82 (suboptimal vs better-controlled *within* CGM users), and Wei's gradient (T1D-by-risk-factor-count vs the *general population*) sit on three different baselines. This file makes the numerator/denominator explicit per statistic and cites where in each publication it appears. It is the disambiguation reference behind `../knowledge/actuarial/crs_calibration.md` §4.1 ("reference frame") and the briefs.

**One step further downstream**: matching numerator to denominator across studies is necessary but not sufficient for pricing. A Family-A statistic (denominator = general population) still has to be re-based onto **DAV 2008 T, an insured-lives table**, before it becomes an O/E factor. That step is **[A2](../knowledge/actuarial/hr_to_premium_bridge.md#a2)** (now estimated, unisex over ages 30–55: **NR 2.10**, Aggregat 1.54, Raucher 0.91). ⚠ **Match the denominator to the ratio's own cohort on both axes** — sex *and smoking*. A mixed-sex result re-based on a male-only k, or a **non-smoking** stratum re-based on the smoker-blended Aggregat, is the same numerator/denominator mismatch this file exists to police, one step downstream. Wei's zero-risk-factor stratum is non-smoking by construction, so its standard class is **NR**, not the Aggregat. The countervailing PwD selection is **[A3](../knowledge/actuarial/hr_to_premium_bridge.md#a3)**, still unquantified. Full chain: [`../knowledge/actuarial/hr_to_premium_bridge.md`](../knowledge/actuarial/hr_to_premium_bridge.md).

**Population labels used below:** *Gen-pop* = general/background population controls · *T1D*, *T2D* = the diabetes type · *CGM-user* / *CGM-non-user* = T1D on vs not on CGM · *≥70%-adh* / *<70%-adh* = CGM days-covered · *within-user suboptimal* = CGM users with GMI ≥7% **AND** CV ≥36% · *within-user better* = CGM users with GMI <7% **OR** CV <36% · *AID* = automated insulin delivery · *Intensive/Conventional* = DCCT treatment arms.

Statistic types: **HR/aHR** hazard ratio (adjusted); **MRR** mortality-rate ratio; **SMR** standardised mortality ratio (observed/expected vs reference population); **OR** odds ratio; *rel.Δ* = within-patient relative change (not a population ratio).

---

## Family A — T1D vs the general population  (denominator = Gen-pop)

| Statistic | Numerator | Denominator | Value (95% CI) | Endpoint | Study · location |
|---|---|---|---|---|---|
| HR | T1D (overall) | Gen-pop controls | 1.71 (1.60–1.84) | all-cause mortality | Wei 2025 EHJ · main |
| HR | T1D (overall) | Gen-pop | 1.30 (1.17–1.45) | MACE | Wei 2025 · main |
| HR | T1D, **0** modifiable risk factors | Gen-pop | **≈1.0 (no significant excess)** | all-cause mortality | Wei 2025 · dose-response |
| HR | T1D, **1 / 2 / ≥3** risk factors | Gen-pop | 1.41 / 1.90 / 2.86 | all-cause mortality | Wei 2025 · dose-response |
| HR | T1D (overall) | Gen-pop | 3.52 (3.06–4.04) | all-cause mortality | Lind 2014 NEJM |
| HR | T1D, HbA1c **≤6.9%** | Gen-pop | 2.36 (1.97–2.83) | all-cause mortality | Lind 2014 · by-HbA1c |
| HR | T1D, HbA1c **7.0–7.8 / 7.9–8.7 / 8.8–9.6%** | Gen-pop | 2.38 / 3.11 / 3.65 | all-cause mortality | Lind 2014 · by-HbA1c |
| HR | T1D, **normoalbuminuria** | Gen-pop | **2.76 (2.33–3.27)** | all-cause mortality | Lind 2014 · Table 3 — the conservative bound on the Green band |
| HR | T1D, micro / macro / **stage-5 CKD** | Gen-pop | 4.87 / 9.82 / **28.09** | all-cause mortality | Lind 2014 · Table 3 |
| HR | T1D, **per +1% HbA1c** (continuous) | Gen-pop | 1.30 (1.27–1.34); **1.20** renally adjusted | all-cause mortality | Lind 2014 · model C / F |
| HR | T1D, HbA1c **≥9.7%** | Gen-pop | 8.51 (7.24–10.01) | all-cause mortality | Lind 2014 · by-HbA1c |
| HR | T1D, HbA1c ≤6.9% / ≥9.7% | Gen-pop | 2.92 / 10.46 | CV mortality | Lind 2014 · by-HbA1c |
| SMR | T1D, **Intensive** arm | general US pop | **0.88 (0.67–1.16)** | all-cause mortality | DCCT/EDIC 2016 |
| SMR | T1D, **Conventional** arm | general US pop | 1.31 (1.05–1.65) | all-cause mortality | DCCT/EDIC 2016 |
| SMR | T1D (multi-country) | Gen-pop | 2–5× (declining) | all-cause mortality | Ruiz 2022 Diabetologia |

## Family B — T1D CGM-user vs T1D non-CGM-user  (denominator = T1D CGM-non-user)  · Kim 2026

*Observational; Korean NHIS; median follow-up 1.6 y. These ratios compare CGM users with non-users, not with the general population.*

| Statistic | Numerator | Denominator | Value (95% CI) | Endpoint | Location |
|---|---|---|---|---|---|
| aHR | CGM-user | CGM-non-user | **0.38 (0.32–0.46)** | all-cause mortality | Table 2 (age+index-yr-matched + adj) |
| aHR | CGM-user (age-matched 47–90 y) | CGM-non-user | **0.44 (0.34–0.57)** | all-cause mortality | Table 3 (conservative) |
| aHR | CGM-user | CGM-non-user | 0.28 / 0.40 / 0.43 | CVD / DKA / ESKD | Table 2 |
| aHR | CGM-user | CGM-non-user | 0.92 (n.s.) | severe hypoglycaemia | Table 2 |
| aHR | **≥70%-adh** CGM-user | CGM-non-user | **0.23 (0.18–0.30)** | DKA | ESM Table 5 |
| aHR | **<70%-adh** CGM-user | CGM-non-user | 0.59 (0.48–0.73) | DKA | ESM Table 5 |

## Family C — within CGM-users, suboptimal vs better control  (both T1D CGM-users)  · Kim 2026 ESM Table 8

| Statistic | Numerator | Denominator | Value (95% CI) | Endpoint |
|---|---|---|---|---|
| aHR | within-user **suboptimal** (n=2,270) | within-user **better** (n=3,690) | **1.82 (1.16–2.86)** | all-cause mortality |
| aHR | suboptimal | better | 1.53 (1.07–2.19) | CVD |
| aHR | suboptimal | better | 1.69 / 1.69 | DKA / SH |

*Asymmetric: "suboptimal" fails **both** targets, "better" needs only **one** on-target — so 1.82 is a conservative proxy for a stricter meets-both-vs-fails-both split.*

## Family D — within-patient pre/post (each patient own control)  · Kim 2026 §1.4

| Statistic | Numerator | Denominator | Value | Endpoint |
|---|---|---|---|---|
| rel.Δ | same patient **post-CGM** | same patient **pre-CGM** | −60.0% / −61.5% / −50.0% | DKA / SH / CVD-hosp |

## Family E — intervention vs comparator (RCT effect sizes, not population ratios)

| Contrast | Population | Effect | Endpoint | Study |
|---|---|---|---|---|
| CGM vs SMBG | MDI-treated T1D | −0.43 pp; SH 1 vs 5 events | HbA1c / SH | GOLD (Lind) 2017 JAMA |
| **AID** vs SAP | T1D | +11 pp TIR (71% vs 59%); 0 vs 0 SH | TIR / SH | DCLP3 (Brown) 2019 NEJM |

## Family F — glycaemic-metric continuous / quantile (within one diabetes population)

| Statistic | Numerator | Denominator | Value (95% CI) | Endpoint | Study |
|---|---|---|---|---|---|
| HR | per **−10% TITR** | (continuous, HbA1c-adj) | 1.04 (1.01–1.06) | all-cause mortality, **T2D** | Cai 2025 DOM §1.4 |
| OR | per **+10% TITR** | (continuous) | **HbA1c-adjusted survivors:** any-micro 0.867, retinopathy 0.837 (0.719 fully), CVA 0.619. *Unadjusted only (LOST after HbA1c adj):* nephropathy 0.799→0.899 n.s., DPN 0.837→0.915 n.s. | microvascular + CVA, **T1D** | De Meulemeester 2024 (`cgm_complication_effect_synthesis.md` §4) |
| HR | per **1-SD** (6-mo landmark, HbA1c-adj) **CV / GRI / MG / TAR ↑, TIR ↓** | (within CGM users) | TIR 0.77 (0.66–0.90), CV 1.17 (1.04–1.32), MG 1.27 (1.09–1.47), TAR 1.27 (1.09–1.48), GRI 1.34 (1.15–1.57) | 5-y all-cause mortality, **mixed T1D/T2D (VA)** | Okuno 2025 DC (verified, `okuno_2025_dc_analysis.md`) |

## Family G — T1D vs matched T2D  (denominator = matched T2D)  · Wei 2025

| Statistic | Numerator | Denominator | Value (95% CI) | Endpoint |
|---|---|---|---|---|
| HR | T1D | matched **T2D** | 7.04 (4.54–10.9) | diabetic-coma / DKA mortality |

---

## Notes on gaps

- **No mortality/BU ratio yet has an *AID-user* numerator** — AID appears only in RCT efficacy contrasts (Family E, DCLP3 AID vs SAP); no study stratifies *mortality or BU incidence* by AID vs non-AID CGM use. A flagged evidence gap.
- **No study gives a BU / disability-incidence ratio by glycaemic band** — every ratio here is *mortality* (or complication OR). The BU side is inferential (`../knowledge/actuarial/crs_calibration.md` Item 3).
- **Reference frames do not chain trivially:** e.g. Kim's within-user 1.82 (Family C) and its CGM-user-vs-non-user 0.44 (Family B) share no common denominator with Wei's vs-general-population gradient (Family A); combining them onto one axis is the bridging assumption flagged in `../knowledge/actuarial/crs_calibration.md` §4.1.

## Consumed by

- `../knowledge/actuarial/crs_calibration.md` §4.1 (the band→relativity anchors + reference-frame note).
- `../evidence_brief_mortality.md`, `../evidence_brief_reinsurance.md` (headline ratios).
- Source detail: `kim_2026_diabetologia_analysis.md`, `wei_2025_ehj_analysis.md`, `cai_2025_dom_analysis.md`, `de_meulemeester_2024_diabetologia_analysis.md`, `mortality_literature.md`.
