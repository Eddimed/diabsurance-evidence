# Adult-Onset T1D — Mortality Predictors

The Wei 2025 EHJ adult-onset T1D cohort is broken out into its own file because of its load-bearing role for the CRS band structure (`evidence_brief_mortality.md` §3.2, §4.1c). It is the clearest empirical indication that a structured risk-factor classification can identify a T1D subgroup with no mortality excess over population controls — without any reference to CGM or AID. T1D-scope; specifically the adult-onset subset (dx age ≥18).

## Scope

This file concentrates on the Wei et al. 2025 publication and the demographic for which it is the strongest evidence: the *adult-onset T1D* applicant (dx age 18+), which is the BU/Risikoleben underwriting demographic. Childhood-onset evidence sits in `international_comparators.md` (Livingstone, O'Reilly, Pittsburgh EDC) and `german_t1d_le.md` (DPV cohort). The Wei 2025 *eight modifiable risk factors* framework also defines the empirical anchor for the CRS Green/Amber/Red banding structure; the dose-response across factor count is the empirical map used for the band structure.

## Key numbers

### Headline mortality and MACE in adult-onset T1D

| Number | Value (95% CI) | Confidence | Source |
|---|---|---|---|
| **Adult-onset T1D vs population controls — all-cause mortality** | **HR 1.71** (1.60–1.84) | cohort-study-derived | Wei 2025 (n=10,184; median FU 10.2 y) |
| Adult-onset T1D vs population controls — MACE | HR 1.30 (1.17–1.45) | cohort-study-derived | Wei 2025 |
| Adult-onset T1D vs T2D — MACE | HR 0.67 (0.60–0.75) | cohort-study-derived | Wei 2025 |
| **Adult-onset T1D vs T2D — diabetic coma / DKA mortality** | **HR 7.04** (4.54–10.9) | cohort-study-derived | Wei 2025 |

Excess risk seen across all three age strata (18–29 / 30–39 / ≥40); no attenuation with age; largest absolute risk difference in the oldest stratum (dx ≥40 y).

### Dose-response by modifiable-risk-factor count

| Risk-factor count | All-cause mortality HR (95% CI) | Interpretation |
|---|---|---|
| **0 of 8** | **No excess vs. general-population controls** | anchor for a low-risk band |
| 1 | 1.41 (1.17–1.71) | |
| 2 | 1.90 (1.55–2.32) | |
| **≥3** | **2.86 (2.53–3.22)** | anchor for a high-risk band |

The eight modifiable risk factors:

1. Smoking
2. Underweight or obese (BMI off-target)
3. Physical inactivity
4. **HbA1c off-target** (≥53 mmol/mol ≈ ≥7%)
5. Blood pressure off-target
6. Triglycerides off-target
7. eGFR off-target (kidney function)
8. Albuminuria

### Population attributable risk fractions (PAR%)

What fraction of T1D excess could be eliminated if the risk factor were brought to target?

| Outcome | Factor | PAR% overall | PAR% dx ≥40 |
|---|---|---|---|
| Mortality | Smoking | 10.7% | 12.0% |
| Mortality | HbA1c ≥53 mmol/mol | 10.4% | 6.8% |
| MACE | Overweight/obesity | 19.8% | 20.8% |
| MACE | HbA1c off-target | 8.8% | 7.3% |
| MACE | Smoking | 8.4% | 8.9% |

Smoking and HbA1c-off-target jointly account for ~21% of excess T1D mortality in this cohort.

### Care-pattern signals from the cohort

| Indicator | Value | Interpretation |
|---|---|---|
| Insulin pump uptake by end of follow-up — dx ≥40 y | 14% | older-onset cohort systematically under-equipped |
| Insulin pump uptake by end of follow-up — dx 18–29 y | 26% | younger-onset cohort closer to current standard |
| Fraction NOT reaching HbA1c target after 12 yrs — dx ≥40 y | 77% | older-onset cohort consistently undermanaged |
| Fraction NOT reaching HbA1c target after 12 yrs — dx 18–29 y | 67% | younger-onset cohort better but still majority off-target |
| Men and lower-education individuals | Less likely to use pumps | confirms equity gradient seen elsewhere |

## Source extraction

| Study | Year | Population | Design | Outcome | Value (95% CI) | Confidence |
|---|---|---|---|---|---|---|
| Wei Y, Andersson T, Tuomi T, Nyström T, Carlsson S — Eur Heart J | 2025 | Sweden NDR adult-onset T1D, n=10,184; T2D comparator n=375,523; population controls n=509,172 (matched on age, sex, county at dx) | Cohort, dx 2001–2020, mortality FU to 2022, MACE FU to 2021; **median FU 10.2 y**; 816 deaths in T1D; 361 MACE | All-cause mortality vs controls | HR **1.71** (1.60–1.84) | cohort-study-derived; Open Access (CC-BY); full text consulted |
| Wei et al. (same) | 2025 | Same | Same | Zero-risk-factor mortality vs controls | No excess (HR not separately reported with CI; main text statement) | cohort-study-derived |
| Wei et al. (same) | 2025 | Same | Same | T1D-vs-T2D diabetic coma / DKA mortality | HR **7.04** (4.54–10.9) | cohort-study-derived |

DOI 10.1093/eurheartj/ehaf304; PMID 40364641. Full deep-dive analysis: `../../evidence/wei_2025_ehj_analysis.md`.

## Methodology notes

- **Cohort design**: Sweden NDR linkage to civil-registration mortality + Patient Register MACE outcomes. Matching on age, sex, county at diabetes diagnosis. Exclusion of prevalent CVD at cohort entry — the underwriting-relevant entry condition.
- **Adult-onset definition**: diabetes diagnosed at age ≥18. Stratification within into 18–29 / 30–39 / ≥40.
- **Risk-factor definitions** are dichotomised at clinical thresholds (e.g., HbA1c ≥53 mmol/mol; BP target per guidelines current at study period). Not continuous exposure metrics; a CGM-based score could refine them.
- **Median follow-up 10.2 years** is the substantive chronic-mortality window — much longer than Kim 2026's 1.6 years. The two evidence packages are complementary: Wei = long-run chronic predictors; Kim = short-run CGM-effect signal.
- **Glycaemic risk factor is HbA1c-only** in this cohort — predates routine CGM-data integration into NDR. TIR/TBR/CV refinement of the Wei 8-factor framework is an untested open step.
- **Generalisability to Germany** requires the standard caveat (similar care infrastructure, similar T1D prevalence demographics; but smoking and pump-uptake patterns differ).

## Implications for CRS banding

The Wei dose-response can be mapped onto a Green/Amber/Red band structure (a design hypothesis; the mapping has not been validated against CGM data):

| CRS band | Wei mapping | Wei mortality multiplier (vs population controls; HbA1c-based, not CGM-based) |
|---|---|---|
| Green | 0 factors | no excess vs general population |
| Amber | 1–2 factors | 1.41–1.90× general population |
| Red | ≥3 factors | 2.86× general population |

A CGM-based score would extend the Wei framework's *HbA1c-only* glycaemic dimension with TIR/TBR/CV granularity, converting one discrete factor ("HbA1c off-target") into a continuous glycaemic-quality construct. The Kim 2026 within-CGM-user GMI/CV stratification (aHR 1.82 suboptimal vs better-managed; 1.6-year median follow-up, Korean cohort) is the only CGM-specific gradient on file.

## Open questions / pending verifications

- **DPV adult-onset equivalent** in Germany — Wei 2025's adult-onset stratum is Sweden-specific; a DPV/FDZ-linked analogue would be needed (see `../../research_proposal_cgm_bu_gkv.md`).
- **Diabetes-duration adjustment** is acknowledged as a limitation in Wei 2025 (2001–2020 dx window vs FU to 2022 means duration varies substantially); a duration-stratified re-analysis is not in the published paper.
- **Sex-stratified mortality** is not separately reported in the Wei publication.

## Consumed by

- `evidence_brief_mortality.md` §1.3 (actuarial gradient table — zero-factor → no excess line; 1/2/≥3 ladder), §2.3 (combined effect — Wei zero-factor anchor), §3.2 (CRS bands — anchor for a low-risk band), Appendix sources table (full Wei verification block).
- `evidence_brief_reinsurance.md` §2.2 (Link 2 — adult-onset complication trajectory), §3 (CRS biomarker rationale).

## Cross-links

- Wei 2025 full-text deep analysis: `../../evidence/wei_2025_ehj_analysis.md`.
- International comparators (incl. childhood-onset Scottish / Pittsburgh): `international_comparators.md`.
- CGM/AID intervention effect: `cgm_aid_effect_on_mortality.md`.
- Acute mortality pathway (Wei's T1D-vs-T2D DKA HR 7.04): `acute_mortality.md`.
