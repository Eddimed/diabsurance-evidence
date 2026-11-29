# Detailed Analysis — Polonsky WH, Clark TL, Soriano EC et al., *Endocrinol Diabetes Metab* 2026

**Citation**: Polonsky WH, Clark TL, Soriano EC, Edgington A, Bennett CM, Fox AE, Grace T. *How CGM Use in Adults With Type 2 Diabetes Leads to Glycemic Benefits: The Role of Medication and Behaviour Change.* Endocrinology, Diabetes & Metabolism 2026;9(3):e70236. DOI [10.1002/edm2.70236](https://doi.org/10.1002/edm2.70236). **Open Access** (Creative Commons Attribution Licence). Received 2025-12-16, revised 2026-04-17, accepted 2026-04-25.

**Source for this memo**: open-access full text of the paper.

**Funding & COI**: Investigator-initiated study, supported by **Dexcom** (a different sponsor than Polonsky 2025, which was Abbott-funded). T. Grace is a Dexcom employee and co-author. W.H. Polonsky consults for Dexcom and Abbott Diabetes Care. The paper notes explicitly that *"Representatives of Dexcom had no role in the study design; in the collection, analysis and/or interpretation of the data; or in the decision to submit the manuscript for publication"* — a methodological-independence statement by the authors.

**Relationship to Polonsky 2025 and Soriano 2026**: Polonsky 2025 (IGMSS RCT, see [`polonsky_2025_jdst_analysis.md`](polonsky_2025_jdst_analysis.md)) and Soriano 2026 (qualitative companion, see [`soriano_2026_doc_analysis.md`](soriano_2026_doc_analysis.md)) examine the **Abbott FreeStyle Libre 3** CGM in a US online-recruited 3-month RCT (n = 110). The present 2026 EDM paper examines the **Dexcom G7** CGM in a real-world Ohio-semi-rural community programme (n = 115, 6 months observational). The three papers together triangulate the CGM-engagement-behaviour-HbA1c chain across two device platforms, two funders, two study designs, and two recruitment contexts. Together they give broader coverage than any single paper, though all three are T2D, short-term and partly sponsor-funded.

---

## 1. Headline findings

### 1.1 Study design and sample

| Item | Value |
|---|---|
| Design | **Prospective observational** — 6-month, 3 timepoints (baseline / 3 mo / 6 mo), no control group |
| Setting | **Dexcom Community Glucose Monitoring Project (DCGMP)**, Hancock County, Ohio — semi-rural community |
| Eligibility | Adults > 21 y with T2D > 6 mo, baseline HbA1c > 7.5 %, no fast-acting insulin (non-insulin or basal-only), no prior CGM experience (per screening) |
| Device | **Dexcom G7** sensors, provided free for 12 months, picked up quarterly at county Health Department (later at primary care practice) |
| Training | Minimal — setup assistance only; *"little guidance regarding interpretation and use of their CGM data"* |
| Recruitment | February 2023 – November 2024 |
| Sample size | **n = 115** at baseline; 103 (89.6 %) at 3 mo; 101 (87.8 %) at 6 mo |
| 19 participants discovered post-enrolment | with some prior CGM experience (incl. 3 regular users) — included in primary analysis; sensitivity analyses confirmed same pattern of results |
| ITT preserved | via latent change score modelling with full Bayesian estimation (Mplus 8.5; MCMC 10,000 iterations) |
| Primary outcome | HbA1c (quarterly at study visits) |
| Secondary outcomes | Diabetes engagement (new 4-item scale, α = 0.75–0.85; not yet externally validated); diabetes distress (T2-DDAS Core, validated); WHO-5 well-being (validated); 3 self-care behaviours (physical activity, perceived overeating, missed medication doses; adapted from SDSCA) |

### 1.2 Baseline characteristics (Table 1)

| Variable | Total (n = 115) |
|---|---|
| Age | 57.5 ± 12.9 y |
| Female | 42.6 % |
| Non-Hispanic White | **84.3 %** |
| Bachelor's degree+ | 19.1 % |
| Income < $50,000 | **46.3 %** (poorer than prior Polonsky-group samples) |
| Partnered | 78.3 % |
| T2D duration | All ≤ 5 years (relatively new diagnoses) |
| Used SMBG before study | 63.5 % |
| **Using insulin (basal-only)** | **45.2 %** (higher than Polonsky 2025 RCT's 23.6 %) |
| GLP-1 weekly injectable | 15.7 % |
| ≥1 symptomatic hypo episode in last week | 28.7 % |
| BMI | 35.6 ± 8.7 (higher than Polonsky 2025's typical T2D obesity baseline) |
| Baseline HbA1c | **9.4 ± 1.6 %** (79 ± 17 mmol/mol) |

### 1.3 Primary clinical and psychosocial outcomes (Table 2)

| Outcome | Baseline | 3 mo | 6 mo | Adjusted Δ (baseline → 6 mo) | p |
|---|---|---|---|---|---|
| **HbA1c (%)** | **9.4 ± 1.6** | **7.3 ± 1.3** | **7.3 ± 1.4** | **−2.09 (SE 0.17)** | **< 0.001** |
| Symptomatic hypo episodes (any) | 28.7 % | 27.2 % | 33.7 % | OR 1.07 | 0.84 (n.s.) |
| BMI | 35.6 ± 8.7 | 35.4 ± 9.0 | 35.4 ± 9.2 | −0.31 (SE 0.19) | 0.10 (n.s.) |
| **Diabetes engagement** (4-item, 1–10 scale) | 5.5 ± 1.6 | 6.8 ± 1.7 | 6.8 ± 1.6 | **+1.29 (SE 0.16)** | **< 0.001** |
| **Diabetes distress** (T2-DDAS) | 2.6 ± 1.0 | 2.3 ± 0.9 | 2.2 ± 1.0 | **−0.33 (SE 0.09)** | **< 0.001** |
| Overall well-being (WHO-5) | 52.0 ± 21.4 | 58.0 ± 18.6 | 55.6 ± 21.2 | +3.13 (SE 1.86) | 0.091 (marginal) |

### 1.4 Self-care behaviour changes (Table 3)

| Outcome | Baseline | 3 mo | 6 mo | Adjusted Δ (baseline → 6 mo) | p |
|---|---|---|---|---|---|
| Physical activity (days/week moderate) | 2.10 ± 2.32 | 2.93 ± 2.41 | 2.63 ± 2.31 | rate ratio 2.28 (SE 0.29) | **0.020** |
| Perceived overeating (days/week) | 2.70 ± 2.26 | 1.90 ± 1.76 | 2.02 ± 1.48 | rate ratio 0.75 (SE 0.10) | **0.020** |
| Missed medication doses (any in past week) | 27 % | 21 % | 24 % | OR 0.22 (SE 1.05) | 0.080 (n.s.) |

Physical activity and overeating effects sustained at 6 months; missed-dose effect attenuated but directionally consistent.

### 1.5 Medication starts — critical confounder

| Window | Started any new diabetes medication |
|---|---|
| **2–3 months BEFORE baseline (CGM initiation)** | **45 / 115 = 39.1 %** |
| Baseline → 3 mo | 11 / 115 = 9.6 % |
| 3 mo → 6 mo | 10 / 115 = 8.7 % |

**This is the load-bearing methodological caveat.** 39 % of participants had already started a new diabetes medication 2–3 months before CGM initiation. The paper itself states: *"local clinicians selected patients with elevated HbA1c levels (> 7.5 %) for referral to the DCGMP, we suspect that these were patients who had already been identified as requiring, and had been offered, treatment intensification. Though the baseline HbA1c values of these individuals met DCGMP's entry criteria (> 7.5 %), the glycemic impact of these additional medications would not become apparent until the subsequent HbA1c test at 3 months."*

The −2.1 % HbA1c drop is therefore a composite of:
- A pre-baseline medication-intensification effect that materialised in the 3-month HbA1c reading.
- A CGM-induced behaviour-change effect.

### 1.6 Predictors of HbA1c reduction (Table 4, multivariate model)

For 6-month HbA1c change, three independent significant predictors emerged in the combined multivariate model:

| Predictor | b (SE) | p |
|---|---|---|
| **Started new diabetes medication before baseline** | **−1.06 (0.35)** | **< 0.001** |
| Latent change in physical activity over first 3 mo | −0.13 (0.06) | **0.040** |
| Latent change in missed medication doses over first 3 mo | +2.33 (0.72) | **< 0.001** |
| Latent change in perceived overeating over first 3 mo | +0.10 (0.08) | 0.20 (n.s.) |

The medication-start effect is the largest single predictor — a 1 % HbA1c reduction attributable solely to the pre-baseline intensification, independent of any CGM contribution.

### 1.7 Moderation analysis — when behaviour change matters most (Table 5, Figure 1)

For the 61 % subgroup (n = 70) **who did NOT start a new medication before baseline**:

- Physical activity ↑ → HbA1c ↓ : significant slope (b = −0.13, p = 0.11 at 3 mo trend); pattern continues at 6 mo
- Overeating ↓ → HbA1c ↓ : significant slope at 3 mo (b = +0.26, p = 0.04 — i.e. eating less → bigger HbA1c drop)
- Missed medication doses ↓ → HbA1c ↓ : non-significant in this subgroup

For the 39 % subgroup (n = 45) **who DID start a new medication before baseline**:

- The medication effect dominates the HbA1c drop (−3.0 % vs −1.0 % in non-medication subgroup at 6 mo).
- Behaviour change effects on HbA1c are attenuated to non-significant — the medication is doing most of the glycaemic work.
- Exception: missed-medication-doses change → HbA1c change is **stronger** in this group (b = 2.42, p < 0.001) — *taking* the new medication more consistently obviously matters.

**Inference** (observational, uncontrolled): behaviour change is a plausible CGM-related mechanism for HbA1c improvement, but it is visible only in the subgroup that did not simultaneously have a pharmacological intensification.

---

## 2. Methods — what matters

### 2.1 Latent change score / latent growth-curve modelling with Bayesian estimation

Mplus 8.5; Markov Chain Monte Carlo with Gibbs sampling (10,000 iterations, thinning = 50); non-informative Bayesian priors; 95 % credibility intervals indicate significance (two-tailed p < 0.05) when CI excludes zero. Two model variants per outcome:

- **Two-wave (baseline → 3 mo)**: latent change score.
- **Three-wave (baseline → 3 mo → 6 mo)**: latent growth curves (intercept + slope across 3 time points, scaled to 6-month change).

ITT throughout; all available data included via FIML.

### 2.2 Covariates retained in all models

Preliminary analysis identified three covariates as predictors of HbA1c change at p ~ < 0.1:

- **Older age**: less HbA1c decline at 3 mo (b = 0.03, p = 0.08) and 6 mo (b = 0.03, p = 0.08).
- **Female sex**: somewhat lower HbA1c drops at 3 mo (b = 0.55, p = 0.11) and 6 mo (b = 0.69, p = 0.08).
- **Non-Hispanic White**: greater HbA1c declines (b = −0.97, p = 0.05 at 3 mo; b = −0.90, p = 0.02 at 6 mo) — **a within-sample ethnic-disparity signal**, possibly reflecting confounding with care access in this rural Ohio cohort, though not deeply interpreted.

Education, income, baseline insulin use: **not** retained (n.s. on HbA1c).

### 2.3 Sensitivity analyses for prior-CGM-experience participants

19 / 115 (16.5 %) had some prior CGM experience; 3 / 115 (2.6 %) were regular CGM users at study start (in violation of stated exclusion criteria, discovered post-enrolment). Two sensitivity analyses:

- Exclude 3 regular users → same pattern of results.
- Exclude all 19 with any prior experience → same pattern of results.

Reassuring; the headline findings are robust to this inclusion.

### 2.4 What is NOT in the study

- **No control group** — comparison is within-person over time, not against a non-CGM cohort.
- **No clinic-record validation of medication-start reports** — entirely self-report (recall-bias risk acknowledged).
- **No objective CGM-wear tracking** — adherence to "wear continuously" recommendation not measurable.
- **No accelerometer or device-validated physical-activity** — SDSCA self-report adaptation.
- **The diabetes-engagement scale is new and not yet validated** — internal consistency (Cronbach's α 0.75–0.85) is sufficient; external validity TBD.
- **Only 6 months** — durability ≥ 12 months remains open.

---

## 3. Strengths

1. **Real-world setting with semi-rural-community recruitment** — much closer to typical T2D population than online-recruited motivated-cohort designs (TCOYD / Thrivable in Polonsky 2025). External validity to the broader T2D population is probably better.
2. **High retention** (89.6 % at 3 mo, 87.8 % at 6 mo) for a 6-month observational study.
3. **Bayesian latent-growth-curve analysis** with ITT — methodologically sound for a multi-wave design with within-person change as the central question.
4. **Independent funder declaration** — Dexcom's role explicitly limited to one employee co-author; no design/analysis/publication veto rights.
5. **Open Access** (Creative Commons).
6. **Medication-start tracking is unusual and informative** — most CGM-observational studies do not separate the medication-intensification confound from the CGM-induced behaviour-change effect. This paper does, transparently.
7. **The moderation analysis directly addresses the most important confounder** — without it, the −2.1 % HbA1c drop would be confounded with the simultaneous medication intensifications. With it, the behaviour-change-only sub-effect is isolable.
8. **6-month observation window** — extends beyond the 3-month windows of Polonsky 2025 / Soriano 2026.

## 4. Limitations

The paper's own limitations (verbatim summary):

1. **CGM provided free** — out-of-pocket cost was zeroed; results may not transport to non-subsidised T2D populations.
2. **Sample skew**: 84.3 % non-Hispanic White, 57.4 % male, semi-rural Ohio. Generalisability to ethnically diverse or urban T2D populations limited.
3. **Self-report for non-clinical metrics**, no clinic-record validation. Recall-bias risk for medication-start reports.
4. **Some measures not yet validated** — particularly the new 4-item diabetes-engagement scale and the perceived-overeating item.
5. **Inadvertent inclusion of 19 prior-CGM-experience participants** (sensitivity analyses confirm robustness).
6. **No objective CGM-wear adherence tracking**.
7. **Only 6 months** — long-term durability and post-CGM-cessation persistence (the Soriano 2026 signal) open.

Additional assessments:

8. **No control group** (intrinsic to observational design). The −2.1 % HbA1c drop cannot be entirely attributed to CGM in the absence of a CGM-naive comparison cohort. The medication-start subgroup analysis is the closest within-paper substitute, and it directly demonstrates that the medication-intensification confound is real.
9. **Dexcom funding + Dexcom employee co-author** — the methodological-independence statement is strong but residual framing bias cannot be excluded, as the result direction (positive CGM effect) is relevant to the sponsor.
10. **Semi-rural Ohio cohort is not transportable to the German statutory-insurance context.** The DCGMP eligibility criteria (HbA1c > 7.5 %, T2D > 6 mo) align with European poorly-managed-T2D triggers, but the GKV-vs-PKV reimbursement landscape and the German DMP-T2D-care pathway differ structurally.
11. **The 6-month "maintained behaviour change" is not transportable to a post-CGM-cessation context** — CGM was still being provided throughout. The Soriano 2026 finding (52 % regress within weeks of cessation) and the Aleppo 2021 MOBILE-discontinuation paper (cited as ref [24] in this paper) remain the relevant evidence on the persistence-after-cessation question. The 6-month "still effective with CGM in hand" is not the same as "behaviour internalised after CGM removed".

---

## 5. Use in the briefs

### 5.1 Numbers to use

| Use | Number | Source |
|---|---|---|
| Real-world 6-month HbA1c reduction in T2D-on-CGM (with intensification confound) | 9.4 % → 7.3 %, Δ −2.1 % | Table 2 |
| HbA1c reduction in the subgroup without a new medication (n = 70; uncontrolled, not a causal CGM estimate) | ~ −1.0 % over 6 months | Figure 1A red line |
| HbA1c reduction in the subgroup with a new medication before baseline (n = 45) | ~ −3.0 % over 6 months | Figure 1A blue line |
| Diabetes engagement (new 4-item scale) Δ baseline → 6 mo | +1.29 / 10-pt scale, p < 0.001 | Table 2 |
| Diabetes distress reduction (T2-DDAS) Δ | −0.33, p < 0.001 | Table 2 |
| WHO-5 well-being Δ at 6 mo | +3.13 (n.s., p = 0.091) | Table 2 |
| Physical activity Δ (days/week) | +0.53 (2.10 → 2.63), p = 0.020 | Table 3 |
| Perceived overeating Δ (days/week) | −0.68 (2.70 → 2.02), p = 0.020 | Table 3 |
| Missed medication doses share (any in past week) | 27 % → 24 % (n.s. at 6 mo), p = 0.08 | Table 3 |

### 5.2 Suggested wording

> A 6-month real-world prospective observational study of Dexcom G7 initiation in a semi-rural Ohio T2D community (Polonsky et al., *Endocrinology, Diabetes & Metabolism* 2026; n = 115, free CGM via the Dexcom Community Glucose Monitoring Project) found significant improvements in HbA1c (9.4 → 7.3 %, Δ −2.1 %, p < 0.001), diabetes engagement (+1.29 on a 4-item 10-point scale, p < 0.001), diabetes distress (T2-DDAS Δ −0.33, p < 0.001), physical activity (+0.53 days/week, p = 0.02), and perceived overeating (−0.68 days/week, p = 0.02), all maintained at 6 months. A critical confound was that **39 % of participants had started a new diabetes medication 2–3 months before CGM initiation** (clinician-driven referrals for treatment intensification), accounting for an estimated ~ 1 percentage-point of the HbA1c improvement. In a moderation analysis, behaviour-change (physical activity, healthier eating) was significantly associated with HbA1c reduction **only in the 61 % subgroup that did not have a parallel medication intensification** — the HbA1c reduction in that subgroup was ~ 1 % over 6 months (uncontrolled; not a causal estimate of the CGM effect). Dexcom-funded; one Dexcom-employee co-author. Population qualifier: T2D, no fast-acting insulin, 84 % non-Hispanic White, semi-rural Ohio, free CGM provision. Population is **not** transportable to T1D or to the German statutory-insurance T2D-on-CGM context.

### 5.3 Fit with the other Polonsky-group papers

The behaviour-change-only subgroup reduction (~ 1 % over 6 months) is of similar size to the Polonsky 2025 RCT's within-CGM-arm 3-month change of −0.95 %, but the two are different designs and the comparison is descriptive. The finding that behaviour change is *maintained* at 6 months while CGM is still worn complements (does not replace) the Soriano 2026 post-cessation regression signal: gains may persist while the sensor is worn and degrade after sensor cessation, which bears on any design that scores live CGM data. Soriano 2026 is the qualitative companion of the Polonsky **2025** RCT; the present paper is a different study with a different sample, device and design.

### 5.4 Population qualifier

When citing Polonsky 2026 EDM:

> *"…in CGM-naive adults with type 2 diabetes not on fast-acting insulin from a free-CGM semi-rural Ohio community programme (Polonsky et al. *Endocrinol Diabetes Metab* 2026; n = 115 Dexcom-funded prospective observational; 84 % non-Hispanic White)"*

Different population from Polonsky 2025 (US online-recruited TCOYD/Thrivable sample, 73 % NHW) but both share the no-fast-acting-insulin, CGM-naive T2D criteria. Not generalisable to T1D, not generalisable to non-subsidised CGM contexts, not directly transportable to the German statutory-insurance T2D-on-CGM population.

---

## 6. The three Polonsky-group papers

The Polonsky 2025 IGMSS RCT + Soriano 2026 qualitative companion + the present 2026 EDM real-world replication together form a methodologically diverse cluster on the same mechanism question:

| Paper | Design | Strength contribution | Limitation |
|---|---|---|---|
| **Polonsky 2025 (JDST)** | RCT, n = 110, 3 mo | Randomisation eliminates self-selection confound; engagement effect significant | Underpowered for HbA1c between-group test; short window |
| **Soriano 2026 (DOC)** | Qualitative companion, n = 31 sub-sample | Mechanism: self-efficacy as operative mediator; reveals post-cessation regression risk | Concurrent assessment; not powered for theme→outcome tests |
| **Polonsky 2026 (EDM)** | Real-world observational, n = 115, 6 mo | External validity to semi-rural T2D; isolates behaviour-change-only effect via medication-start moderation; 6-month durability while CGM in hand | No control group; sample skew; 39 % parallel medication intensification |

For §2.1 Link 1 of the BU brief (CGM → glycaemic control + self-management mechanism), the three papers can be cited together; none of them is T1D, and none addresses hard endpoints.

---

*Based on full-text Polonsky et al., Endocrinology, Diabetes & Metabolism 2026;9(3):e70236.*
