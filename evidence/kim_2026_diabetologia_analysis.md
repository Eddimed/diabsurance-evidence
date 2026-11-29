# Detailed Analysis — Kim JY, Kim S, Kim JH., *Diabetologia* 2026

**Citation**: Kim JY, Kim S, Kim JH. *Continuous glucose monitoring and risks of acute and chronic diabetes-related complications and mortality in adults with type 1 diabetes: a nationwide cohort study.* Diabetologia. 2026 Mar 21. DOI 10.1007/s00125-026-06709-2. PMID 41865177. **Open Access** (Springer / SungKyunKwan University).

**Source for this memo**: full text (open access; the paper's ESM tables were also consulted). All numbers and methodological detail below are verbatim or verbatim-derived from the published paper. **Design in one line: retrospective national claims-database cohort of CGM users vs non-users (not vs the general population), median follow-up 1.6 years.**

**Received** 24 Oct 2025 / **Accepted** 3 Feb 2026. **Funding**: Open Access fees only (SungKyunKwan University). Authors declare no relationships or activities that might bias the work. Some data presented at ATTD 2024, Florence.

---

## 1. Headline findings (Table 2 — full population)

| Endpoint | CGM non-users | CGM users | Crude HR (95% CI) | Adjusted HR (95% CI) | p |
|---|---|---|---|---|---|
| DKA | 463 events / 35.3 per 1,000 PY | 219 / 16.2 | 0.47 (0.40–0.55) | **0.40 (0.33–0.48)** | <0.001 |
| SH | 387 / 29.2 | 294 / 21.8 | 0.75 (0.65–0.88) | 0.92 (0.77–1.10) | 0.373 |
| ESKD | 217 / 17.6 | 76 / 5.7 | 0.43 (0.33–0.56) | **0.43 (0.32–0.56)** | <0.001 |
| CVD (MI / stroke / HF, hosp/ED) | 953 / 74.3 | 170 / 12.5 | 0.28 (0.23–0.34) | **0.28 (0.23–0.33)** | <0.001 |
| All-cause mortality | 610 / 44.6 | 109 / 7.9 | 0.23 (0.19–0.28) | **0.38 (0.32–0.46)** | <0.001 |

**Total follow-up: 27,427 person-years; median 1.6 years; mean 1.9 ± 0.9 years.**

Adjustment covariates: age, sex, hypertension, ESKD, CVD, cancer, lipid-lowering or antithrombotic agents, newly-diagnosed T1D, institution type. **Note**: socioeconomic status (income), region, and SH/DKA history were *not* adjustment variables in the final model — those were used in the descriptive matching and propensity-score steps but not carried into Cox.

### 1.1 First-event sensitivity analysis (excluding prior DKA / SH / CVD)

| Endpoint | aHR (95% CI) |
|---|---|
| DKA | 0.40 (0.30–0.53) |
| SH | 0.86 (0.69–1.08, n.s.) |
| CVD | 0.37 (0.30–0.47) |

The headline aHR for mortality, ESKD are not separately reported in this stratum but the consistency of DKA and CVD is reassuring.

### 1.2 Age-matched sensitivity analysis (47–90 years; mean age 59.4 y)

This is the cleanest test against age confounding — the matched-cohort age difference (51.6 vs 42.6 y) is closed in this restricted analysis.

| Endpoint | aHR (95% CI) |
|---|---|
| DKA | 0.37 (0.26–0.52) |
| SH | 1.03 (0.79–1.36, n.s.) |
| ESKD | **0.32 (0.20–0.49)** |
| CVD | **0.36 (0.29–0.46)** |
| **All-cause mortality** | **0.44 (0.34–0.57)** |

**This is the more conservative estimate.** The all-cause mortality aHR rises from 0.38 → 0.44 once age imbalance is addressed by restricting to an age-matched older subgroup rather than by regression adjustment alone (a difference consistent with some residual age confounding in the headline). The CVD aHR moves from 0.28 to 0.36 (confidence intervals overlap). **0.44 is the more conservative number to quote, and it is always to be quoted together with 0.38.**

### 1.3 CGM adherence dose-response (≥70% vs <70% days covered)

| Endpoint | aHR (95% CI), adherence <70% vs non-users | aHR ≥70% vs non-users |
|---|---|---|
| DKA (total population) | 0.59 (0.48–0.73) | **0.23 (0.18–0.30)** |
| SH (first-event analysis) | 0.94 (0.72–1.23, n.s.) | **0.75 (0.58–0.98)** |

**Dose-response**: high-adherence users have less than half the DKA hazard of low-adherence users (aHR 0.23 vs 0.59), and SH risk is significantly reduced only in the high-adherence subgroup. Adherence is itself confounded by motivation, so this supports **CGM adherence rather than mere possession** as the more informative exposure, without proving a causal dose-response.

### 1.4 Within-CGM-user pre/post analysis (5,602 prevalent T1D users with ≥180-day follow-up; pre and post windows matched at 1.9 ± 0.9 years each)

| Endpoint | Pre-CGM mean events/person ± SD | Post-CGM | Reduction | p |
|---|---|---|---|---|
| DKA | 0.15 ± 1.30 | 0.06 ± 0.74 | **−60.0%** | <0.001 |
| SH | 0.13 ± 0.57 | 0.05 ± 0.31 | **−61.5%** | <0.001 |
| CVD-related hosp/ED | 0.06 ± 0.49 | 0.03 ± 0.27 | **−50.0%** | <0.001 |

**Both rtCGM and isCGM** subgroups individually showed reduced frequencies (ESM Table 7). This within-user design removes time-invariant differences between people, but it has no concurrent control arm and does not control for co-interventions (e.g. a diabetes education programme), secular trend or regression to the mean.

### 1.5 Glycaemic-status-stratified outcomes within CGM users

**Group sizes (ESM Table 8; total population):** suboptimal (**GMI ≥7% AND CV ≥36%**) **n = 2,270**; reference/better-controlled (**GMI <7% OR CV <36%**) **n = 3,690** — i.e. ~5,960 CGM users with valid GMI/CV (fewer than the 8,509 total, since baseline metrics were unavailable → analysis from month 3). Note the **asymmetric definition**: "suboptimal" fails *both* targets, but the reference only needs *one* on-target — so the mortality aHR 1.82 (all-cause: **45 vs 35 deaths**; 12.5 vs 5.4 /1,000 PY) compares *fails-both* against a **lenient** reference, and is therefore a **conservative** proxy for a stricter green (meets-both) vs red (fails-both) partition.

Suboptimal glycaemic management (GMI ≥53 mmol/mol [7%] AND CV ≥36%) vs. better-controlled CGM users:

| Endpoint | aHR suboptimal vs not (95% CI) |
|---|---|
| DKA | 1.69 (1.20–2.37) |
| SH | 1.69 (1.29–2.22) |
| ESKD | 1.21 (0.72–2.04, n.s.) |
| CVD | 1.53 (1.07–2.19) |
| All-cause mortality | **1.82 (1.16–2.86)** |

The within-CGM-user comparison by GMI/CV thresholds shows a higher mortality hazard in the suboptimal group (aHR 1.82, wide CI 1.16–2.86, 45 vs 35 deaths). This is **consistent with** a GMI/CV-based partition within CGM users carrying mortality information; it is not a validation of a specific scoring model, and the follow-up is short.

### 1.6 Glycaemic trajectory after CGM initiation

| Time | HbA1c (mmol/mol [%]) ± SEM |
|---|---|
| Baseline | 67.2 ± 0.3 [8.3 ± 0.03%] |
| 3 months | 57.4 ± 0.2 [7.4 ± 0.02%] |
| 21 months | 55.2 ± 0.4 [7.2 ± 0.04%] |

CV from 37.5 ± 0.2% (3m) to 36.1 ± 0.3% (21m), p<0.001.

GMI stable around 55–56 mmol/mol (7.2–7.3%) throughout follow-up.

---

## 2. Methods — verbatim where it matters

### 2.1 Cohort assembly

**Source funnel**:
- 293,558 adults with KCD E10 ≥1× (2019–2022)
- → 92,289 with insulin ≥3× after E10 diagnosis
- → 53,143 met inclusion criteria (intensive insulin = rapid-acting analogue ≥3 prescriptions during study window)
- → 8,509 ever-CGM users + 44,634 never-CGM users
- → 1:1 propensity-matched on **index year + age** → 8,509 + 8,509 = **17,018 final analytical cohort**
- 38,922 excluded for <3 rapid-acting Rx; 224 excluded for uncertain CGM status

### 2.2 T1D operational definition (stricter than the DMJ companion)

The *Diabetologia* paper applies the **Korean NHIS reimbursement criteria for T1D**, which require insulin treatment AND ≥1 of:
- Fasting C-peptide ≤0.2 nmol/L (0.6 ng/mL)
- Glucagon- or meal-stimulated C-peptide ≤0.6 nmol/L (1.8 ng/mL)
- 24h urine C-peptide <30 µg/day
- Positive GAD or other islet autoantibodies
- History of DKA at diabetes diagnosis

**This is far more specific than ICD-E10 alone**. The paper notes that severe beta-cell-dysfunction patients (post-pancreatectomy, chronic pancreatitis) may also be classified as T1D — minor misclassification.

The intensive-insulin filter (rapid-acting analogue ≥3×) is a proxy because daily-injection counts are not in NHIS.

### 2.3 Devices in this cohort

- **rtCGM**: Dexcom G5/G6, Medtronic Guardian Sensor 3
- **isCGM**: FreeStyle Libre 1
- (No Libre 2, Libre 3, Dexcom G7 — Korean reimbursement window 2019–2022 predates broad rollout)

### 2.4 Propensity-matching strategy (the actual procedure, not the inferred one)

The matching procedure is:

1. Stratify by index year (2019/2020/2021/2022) — to control for the rapid uneven CGM rollout in 2021–2022
2. **Within each index-year stratum, propensity score on age only**
3. 1:1 nearest-neighbour matching without replacement
4. Age was *still* imbalanced after matching (51.6 y vs 42.6 y) — they then included age as a Cox covariate for residual adjustment

**Caveat**: the propensity match is index-year + age only, not a rich multi-covariate match. The richer baseline imbalance in **sex (58% vs 47% male), comorbidities (Hypertension 61% vs 35%; ESKD 8.7% vs 2.4%; CVD 15.8% vs 4.2%; cancer 15.9% vs 10.0%; lipid-lowering 75% vs 58%), prior DKA (12.5% vs 16.3%), prior SH (7.6% vs 10.2%), institution type (38.7% primary clinic vs 14.3%; 29.8% tertiary vs 56.8%), income (lowest 30%: 38.9% vs 24.1%; highest 30%: 26.8% vs 39.7%)** is handled only by Cox covariate adjustment, not by matching.

The matching is essentially restricted to age-and-calendar-year balance. The headline aHR 0.38 is therefore better described as "Cox-adjusted hazard ratio in age- and index-year-matched cohorts" rather than "fully propensity-matched". The **age-matched sensitivity analysis (47–90 y, mean 59.4 y), aHR 0.44**, is the more rigorous estimate.

### 2.5 Time-zero alignment

- **CGM users**: index date = first CGM prescription
- **Non-users**: index date = first KCD E10 code (2019–2022)
- Follow-up to 31 December 2022

This is asymmetric. CGM users have an index date contingent on their decision to start CGM — by definition they survived to that point, on insulin, with motivation to begin CGM. Non-users have an index date that is essentially the start of the study window. **There is potential for left-truncation / immortal-time bias** in the design, though the paper does not discuss it explicitly. The age-matched 47–90 y sensitivity analysis partially addresses this because both groups in that subset are older and longer-disease-duration.

### 2.6 What the Cox model adjusts for (final model)

Age (continuous), sex, hypertension, ESKD, CVD, cancer, lipid-lowering or antithrombotic agents, newly-diagnosed T1D (vs prevalent), institution type (primary/secondary/tertiary).

**Not adjusted**: BMI, smoking, physical activity, diet, education, income, region, baseline DKA/SH history (the last is striking given they explicitly imbalance — DKA history is 30% higher in CGM users, SH history 34% higher).

Whether adjusting for prior DKA/SH would change the estimates is not reported (speculatively, CGM users start with more event history; this is not tested here).

---

## 3. Strengths

1. **The within-user pre/post analysis** (each patient as own control) removes time-invariant motivation/health-literacy differences, but not co-interventions or secular trends; reductions: DKA −60%, SH −62%, CVD −50%. Both rtCGM and isCGM show the effect.
2. **Glycaemic-status stratification within CGM users** (Section 1.5): GMI ≥53 mmol/mol (7%) AND CV ≥36% → all-cause mortality aHR 1.82 (1.16–2.86) vs better-controlled CGM users.
3. **CGM adherence dose-response** (Section 1.3): high-adherence aHR for DKA 0.23 vs low-adherence 0.59; suggests adherence, not just possession, is the informative exposure.
4. **Strict T1D definition** (C-peptide / autoantibody / DKA-at-diagnosis criteria) substantially reduces the misclassification ceiling that haunts E10-based studies.
5. **Both CGM technology classes** independently produce the effect — relevant for the German market mix.
6. **Open Access and PMC-eligible** — citable and shareable without paywall complications.
7. **Authors declare no industry funding or COIs** (Open Access fees only).

## 4. Limitations and underwriting-relevant concerns

The paper's own limitations section lists nine points, paraphrased here: (1) retrospective population-level design, not individual-level causal inference; (2) unmeasured confounders (BMI, physical activity, diet, smoking, education), with SES and insulin regimen not adjusted; (3) age imbalance between groups, partly handled by the age-matched sensitivity analysis; (4) short follow-up (median 1.6 years); (5) outcomes ascertained from claims (KCD) codes, with SH likely under-ascertained; (6) within-group analyses cannot fully exclude concurrent interventions such as diabetes education; (7) standard errors may be underestimated relative to a stratified Cox model; (8) no sex-stratified analyses; (9) TIR/TBR/CV not in the dataset, and HbA1c/GMI/CV available only for CGM users.

Added here:

> 1. Retrospective design at population level, not individual-level causal inference.
> 2. **Unmeasured confounders** (BMI, physical activity, diet, smoking, education); SES and specific insulin regimens not adjusted.
> 3. Age imbalance between groups (partially handled by age-matched sensitivity analysis).
> 4. **Short follow-up (median 1.6 years)**.
> 5. Outcome ascertainment based on KCD codes; SH likely under-ascertained.
> 6. Within-group analyses don't fully exclude that CGM is part of broader concurrent interventions (e.g., diabetes education programme).
> 7. Standard errors may be underestimated vs stratified Cox.
> 8. No sex-stratified analyses.
> 9. TIR/TBR/CV not in dataset; HbA1c/GMI/CV available only for CGM users.

Adding our own assessments:

10. **Propensity matching is index-year + age only**, not a richer multivariate match. The headline aHR 0.38 should be interpreted as Cox-adjusted in roughly age-comparable cohorts; the **age-matched sensitivity analysis aHR 0.44 is the more conservative estimate**.
11. **Time-zero asymmetry** between CGM users (first-Rx date) and non-users (first-E10 date) → potential immortal-time bias; not explicitly addressed.
12. **Korean device mix** is dominated by Dexcom G5/G6, Medtronic Guardian 3 and Libre 1 — one generation behind the 2026 German market default (Libre 3, Dexcom G7); the effect of newer devices is not tested.
13. **AID prevalence in this cohort is essentially zero** (the DMJ companion shows 0.4% SAP or AID Korea-wide), whereas German T1D AID prevalence is 23%. The Kim 2026 numbers therefore do not describe a CGM+AID population, and no AID mortality data exist.
14. **Median follow-up 1.6 years is too short for a chronic-mortality story**. The CVD aHR 0.28 is real but is mostly **acute-event prevention** (hypoglycaemia-triggered MI, DKA-induced ACS, CKD acute decompensation) on this timescale, not slowed atherogenesis.

---

## 5. How the dossier uses this paper

### 5.1 Numbers to use

| Use | Number | Source |
|---|---|---|
| Headline real-world signal | aHR 0.38 (0.32–0.46) for all-cause mortality | Table 2 (between-group total population) |
| **Conservative number (to be quoted with 0.38)** | **aHR 0.44 (0.34–0.57)** | **Table 3 (age-matched 47–90 y, n=6,568)** |
| Within-user methodologically clean signal | DKA −60%, SH −61.5%, CVD −50% | Fig. 1 / ESM Table 6 |
| Adherence dose-response | DKA aHR 0.23 (high-adherence) vs 0.59 (low-adherence) vs 1.0 (non-user) | ESM Table 5 |
| Within-CGM-user gradient by GMI/CV | Mortality aHR 1.82 suboptimal vs not | ESM Table 8 |
| Glycaemic effect | HbA1c 8.3 → 7.2% over 21 months | Discussion / ESM Fig 1 |
| Absolute mortality rate | T1D non-CGM 44.6 / 1,000 PY; T1D CGM 7.9 / 1,000 PY | Table 2 |

### 5.2 Suggested wording

> A retrospective nationwide Korean NHIS claims cohort (Kim et al., *Diabetologia* 2026; n=17,018 age- and index-year-matched; 27,427 person-years; **median follow-up 1.6 years**) found CGM users had **38% of the all-cause mortality hazard of non-users** (this compares CGM users with non-users, not with the general population) (aHR 0.38, 95% CI 0.32–0.46), with similarly large reductions in DKA (aHR 0.40), ESKD (0.43), and CVD (0.28). The **age-matched sensitivity analysis (n=6,568, mean age 59.4) yielded aHR 0.44 (0.34–0.57)** — the more conservative figure that better controls for the residual age imbalance. Within CGM users, paired pre/post analyses (each patient their own control, n=5,602) showed DKA hospitalisations −60.0%, severe-hypoglycaemia events −61.5%, and CVD-related hospitalisations −50.0% (all p<0.001). A clear adherence dose-response was observed: **high-adherence (≥70% days covered) CGM users had aHR 0.23 (0.18–0.30) for DKA vs 0.59 for low-adherence vs 1.0 for non-users**. Within CGM users, those with suboptimal glycaemic management (GMI ≥7% AND CV ≥36%) had **all-cause mortality aHR 1.82 (1.16–2.86)** vs better-managed users — consistent with a gradient within CGM users. Unmeasured confounding (BMI, smoking, SES) and the short follow-up limit causal and long-term interpretation.

### 5.3 Use in the briefs

1. **Illustrative chaining only.** Kim's aHR compares CGM users with non-users; the T1D-vs-general-population MRR (2.3–4.0, 2026 secular-trend range in the mortality brief, depending on an unsourced assumption for the control rate) has a different denominator (see `ratio_reference.md`). Multiplying them (0.38 × 2.3–4.0 ≈ 0.9–1.5; 0.44 × 2.3–4.0 ≈ 1.0–1.7) assumes that the non-user T1D population has an MRR in that range, that the CGM effect is causal and transportable, and that a 1.6-year effect persists over a policy term. None of this is established; the product is an illustration, not a result, and the more conservative 0.44 should accompany any such figure. The main uncertainties of this product (transfer from Korea to Germany, possible double counting of CGM effects in the inputs, the control-rate assumption, the share of CGM users in the reference group) are tabulated in [`evidence_brief_mortality.md`](../evidence_brief_mortality.md) §4.5.
2. Kim 2026 provides CVD aHR 0.28 (between-group) and a −50% within-user CVD-hospitalisation reduction; with 1.6-year median follow-up these reflect mostly acute-event prevention (see limitation 14), relevant to both Risikoleben and BU only as such.
3. The GMI/CV-stratified mortality aHR 1.82 is cited in the CGM-band section as consistent with a gradient within CGM users, not as validation of band thresholds.
4. Verification status: full text read; numbers verified.

---

*Based on full-text Kim et al., Diabetologia 2026 (PMID 41865177).*
