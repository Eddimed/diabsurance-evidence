# Wei et al., Eur Heart J 2025 — Detailed Analysis

**Citation**: Wei Y, Andersson T, Tuomi T, Nyström T, Carlsson S. *Adult-onset type 1 diabetes: predictors of major cardiovascular events and mortality*. Eur Heart J 2025;46(38):3776–3786. DOI 10.1093/eurheartj/ehaf304. PMID 40364641. **Open Access** (CC-BY).

**Source**: full text consulted (open access). Received 1 Dec 2024 / accepted 15 Apr 2025 / online 14 May 2025 / print 7 Oct 2025. Karolinska Institutet (corresponding: Y. Wei, S. Carlsson).

---

## 1. Cohort and design

- **Sweden NDR adult-onset T1D**, n=10,184 (40.4% dx 18–29 y; 21.3% 30–39 y; 38.3% ≥40 y, range 40–102)
- T2D comparator n=375,523; population controls n=509,172 (matched on age, sex, county at diabetes diagnosis)
- All diagnosed 2001–2020; followed until 2022 for mortality, until 2021 for MACE
- **Median follow-up 10.2 years** (much longer than Kim 2026's 1.6 y) → genuine chronic-pathway evidence
- 816 deaths in T1D (202 cardiovascular); 361 MACE events
- Exclusions: prevalent CVD at cohort entry

## 2. Headline findings

| Comparison | All-cause mortality HR (95% CI) | MACE HR (95% CI) |
|---|---|---|
| **T1D vs population controls** | **1.71 (1.60–1.84)** | **1.30 (1.17–1.45)** |
| T1D vs T2D | (not headline) | **0.67 (0.60–0.75)** |
| T1D vs T2D, **diabetic coma/DKA mortality** | — | **HR 7.04 (4.54–10.9)** |

Excess risk seen across all three age strata (18–29 / 30–39 / ≥40), no attenuation with age. Largest absolute risk difference in the oldest group.

## 3. The most consequential finding for a CGM-based score

> "**People with T1D without any of the eight risk factors did not have a higher incidence of mortality or MACE than population controls.**" *(Wei et al., Results section)*

The eight risk factors:
1. Smoking
2. Underweight or obese (BMI off-target)
3. Physical inactivity
4. **HbA1c off-target** (≥53 mmol/mol [≥7%])
5. Blood pressure off-target
6. Triglycerides off-target
7. eGFR off-target (kidney function)
8. Albuminuria

**Dose-response (vs. zero risk factors)**:

| Risk factor count | All-cause mortality HR (95% CI) |
|---|---|
| 0 | reference; no excess vs. population controls |
| 1 | 1.41 (1.17–1.71) |
| 2 | 1.90 (1.55–2.32) |
| ≥3 | 2.86 (2.53–3.22) |

This is **empirical support for a Green-band thesis**: a structured risk-factor classification can identify a subgroup of T1D adults whose mortality was not significantly higher than that of population controls, without any reference to CGM or AID. Three qualifiers apply: "not significantly higher" is not "proven equal" (the zero-factor stratum is small, so the confidence interval is wide); the comparator is the general population, not insured lives (re-basing is discussed in `../knowledge/actuarial/hr_to_premium_bridge.md`); and the zero-factor stratum is non-smoking by construction. Adding CGM/AID-derived metrics to an eight-factor framework like this is one possible refinement; it is untested here.

## 4. Population attributable risk fractions (PAR%)

What fraction of T1D excess mortality / MACE could be eliminated if the risk factor were brought to target?

### Mortality (overall T1D / dx ≥40 y)
| Factor | PAR% overall | PAR% dx ≥40 |
|---|---|---|
| Smoking | **10.7%** | 12.0% |
| HbA1c ≥53 mmol/mol | **10.4%** | 6.8% |

### MACE (overall T1D / dx ≥40 y)
| Factor | PAR% overall | PAR% dx ≥40 |
|---|---|---|
| Overweight/obesity | **19.8%** | 20.8% |
| HbA1c off-target | **8.8%** | 7.3% |
| Smoking | **8.4%** | 8.9% |

## 5. Insulin pump / care patterns

- Pump uptake by end of follow-up: **14% in dx ≥40 y vs. 26% in dx 18–29 y** — an age-stratified care gap
- Men and lower-education individuals less likely to use pumps
- 77% of dx ≥40 y did NOT reach HbA1c target after 12 years (vs. 67% of dx 18–29 y) — the older-onset subgroup is consistently undermanaged

## 6. Limitations

- Sweden NDR — generalisability to Germany requires explicit caveat (similar care infrastructure, similar T1D prevalence demographics; but smoking and pump-uptake patterns differ)
- Excludes prevalent CVD at entry → estimates apply to incident-CVD-free entry cohort, the typical underwriting population
- HbA1c-only glycaemic risk factor; no TIR/TBR/CV (predates routine CGM data integration into NDR)
- Not adjusted for diabetes duration in primary analyses; complicated by the 2001–2020 dx window vs follow-up to 2022 design
- "Risk factor" definitions are dichotomised at clinical thresholds — not continuous exposure metrics; a CGM-based score could in principle provide a continuous-scale refinement

## 7. Implications for the briefs

### Reinforces existing claims
- Adult-onset T1D demographic (the BU/Risikoleben target) carries excess mortality HR 1.71 — already cited in §1.3 and trajectory table
- Glycaemic control is the single most important mortality lever (PAR% 10.4%)

### Adds new claims
- **Zero-risk-factor T1D showed no significant excess mortality vs. general population — an empirical anchor for a CRS Green band (see qualifiers in §3)**
- Dose-response across 0/1/2/≥3 factors directly maps onto a multi-band structure (Green / Amber / Red)
- T1D-vs-T2D diabetic-coma/DKA mortality HR 7.04 is a striking number for the Chain B (acute pathway) argument — T1D-specific acute risk is 7× the T2D rate

### Suggested wording

> Wei et al. (*Eur Heart J* 2025; Sweden NDR adult-onset T1D, n=10,184; median FU 10.2 yrs) report all-cause mortality HR 1.71 (1.60–1.84) and MACE HR 1.30 (1.17–1.45) vs. population controls. **People with T1D without any of eight modifiable risk factors (smoking, BMI off-target, inactivity, HbA1c ≥53 mmol/mol, blood pressure, triglycerides, eGFR, albuminuria) had no significantly higher mortality than population controls**, with a dose-response across factor count (HR 1.41 / 1.90 / 2.86 for 1 / 2 / ≥3 factors). PAR% indicates that smoking (10.7%) and HbA1c off-target (10.4%) account for most excess deaths in T1D, with overweight/obesity (19.8%) the leading MACE attributable factor. Diabetic-coma/DKA mortality is **7.04× higher in T1D than T1D-matched T2D** (95% CI 4.54–10.9) — the Chain B excess-acute-mortality signature.

---

*Based on the open-access full text.*
