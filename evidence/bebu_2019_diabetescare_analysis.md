# Bebu et al., Diabetes Care 2019 — Detailed Analysis (DCCT/EDIC glycaemia→CVD mediation)

**Citation**: Bebu I, Schade D, Braffett B, Kosiborod M, Lopes-Virella M, Soliman EZ, Herman WH, Nathan DM, Lachin JM; DCCT/EDIC Research Group. *Mediation of the Effect of Glycemia on the Risk of CVD Outcomes in Type 1 Diabetes: The DCCT/EDIC Study.* Diabetes Care 2019;42(7):1284–1289. DOI 10.2337/dc18-1613; PMID 30894365; PMCID PMC6609964. (Bylined authors: Bebu I, Braffett BH, Orchard TJ, Lorenzi GM, Lachin JM, DCCT/EDIC Research Group.)

**Source/licence**: Full text consulted (PMC6609964); ADA educational-use terms — free-to-read, not redistributed here. Numbers verified against full text 2026-07.

**Role**: the **mechanistic "why"** behind the Gubitosi-Klug 2016 finding that HbA1c mediates the whole treatment effect. It decomposes the glycaemia→CVD pathway: how much of HbA1c's CV effect runs *through* traditional risk factors (BP, lipids, pulse, AER) versus how much is a **direct, glucose-per-se effect**. Dossier relevance: the large unmediated residual suggests that glycaemia (here: updated mean HbA1c, not CGM) carries **CV-risk information beyond conventional lab panels**, which is consistent with, but does not prove, an added value of CGM-derived glycaemic metrics. Pair with Nathan 2005 (`evidence/nathan_2005_nejm_analysis.md`) and Gubitosi-Klug 2016. Note: EDIC portion is observational, so mediation percentages are association-based decompositions, not randomised causal fractions.

## 1. Cohort and design
Same DCCT/EDIC cohort — **1,441** T1D participants randomised (n=711 intensive / 730 conventional); 96% of survivors enrolled in EDIC, 94% still active after >27 years. Median baseline age 27, 53% male, 19% smokers, median diabetes duration ~4 years, median HbA1c 8.8%. Exposure of interest: **updated mean HbA1c** (time-dependent). CVD composite (through 31 Dec 2013): CV death, nonfatal MI, nonfatal stroke, silent MI, confirmed angina, revascularisation, CHF; MACE = CV death + nonfatal MI + nonfatal stroke. **184 any-CVD events; 88 MACE events**, median follow-up 27 years. Mediation quantified as the percent change (PC) in the HbA1c hazard ratio when each candidate mediator (also time-dependent) is added to an age-adjusted Cox model.

## 2. Headline findings
Age-adjusted, per 1% higher mean HbA1c:
| Outcome | HR (95% CI), P |
|---|---|
| Any-CVD | 1.495 (1.327, 1.685), <0.0001 |
| MACE | 1.677 (1.419, 1.982), <0.0001 |

**Single-mediator PC** (any-CVD; % of the HbA1c effect explained): mean pulse 27.5%, AER 22.6%, mean total cholesterol 20.2%, mean LDL 16.5%, triglycerides 14.3%, SBP 10.1%. No single factor mediated >~30%.

**Multivariable mediation (Table 2, relative to age-only model 1)** — maximal combined mediation:
| Model | Any-CVD HR | % mediated | MACE HR | % mediated |
|---|---|---|---|---|
| 1: HbA1c + age | 1.495 | — | 1.677 | — |
| 4: + traditional factors + mean pulse | 1.275 | 44.3% | 1.413 | 38.9% |
| 6: HbA1c, age, pulse, AER, total chol. | 1.229 | **53.7%** | 1.334 | **50.7%** |

Traditional risk factors together mediated **up to ~50%** of glycaemia's CV effect; in every model the HbA1c–CVD association **remained highly significant** (P ≤ 0.0035). Time-course sub-finding: single-factor mediation *grew* with follow-up — e.g. SBP mediated only 2.7% of the HbA1c effect over EDIC years 10–20 but 26% over years 20–30.

## 3. Implications for the dossier
**What it adds.** Even after adjusting for the full conventional risk panel (BP, lipids, pulse, renal markers), roughly **half of glycaemia's CV effect is a direct, glucose-per-se effect** not captured by those labs. That residual is the glycaemic information not captured by a standard lab panel; whether CGM metrics capture more of it than HbA1c is not tested here.

**Boundary conditions / caveats.** The paper's own framing is *up to ~50% mediated* (max 53.7% any-CVD / 50.7% MACE in model 6), which leaves **~46–50% (about half) as the direct residual**; "roughly half remains a direct glycaemic effect" is the faithful summary (not "~40% direct"). Mediation fractions rise with follow-up duration, so the "direct" share is larger in younger/shorter-duration applicants. EDIC is observational → residual confounding possible; the DCCT entry exclusions (no baseline CVD/HTN/dyslipidaemia; largely Caucasian) and near-normal baseline renal function apply. This is a decomposition of association, resting on the randomised glycaemia→CVD causality established by Nathan 2005 / Gubitosi-Klug 2016.

> **Recommended brief language**: "In DCCT/EDIC (n=1,441 T1D), each 1% higher mean HbA1c raised CVD risk (HR 1.50; 95% CI 1.33–1.69) and MACE risk (HR 1.68; 1.42–1.98). Traditional CV risk factors — blood pressure, lipids, pulse, albumin excretion — together mediated **only up to ~50%** of this effect; the HbA1c–CVD association stayed highly significant after full adjustment. Roughly **half of glycaemia's cardiovascular effect is therefore direct**, not reducible to a standard lab panel — consistent with a role for glycaemic biomarkers (HbA1c in this study) beyond conventional labs; CGM metrics were not measured in DCCT/EDIC."

---
*Verified against full text 2026-07. Free-to-read, not OA-redistributable.*
