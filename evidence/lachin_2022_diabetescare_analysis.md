# Lachin et al., Diabetes Care 2022 — Detailed Analysis (eTIR vs HbA1c as microvascular-complication predictor)

**Citation**: Lachin JM, Bebu I, Gao X, Nathan DM, Zinman B; DCCT/EDIC Research Group. "Association of Estimated Time-in-Range Capillary Glucose Levels Versus HbA1c With Progression of Microvascular Complications in the Diabetes Control and Complications Trial." *Diabetes Care* 2022;45(10):2445–2448. DOI 10.2337/dc21-2298; PMID 35972222; PMCID PMC9643130.

**Source/licence**: Full text consulted (ADA "Novel Communications in Diabetes" note; free educational reuse if properly cited). Numbers verified against the full text.

**Role**: The load-bearing *caveat* on the CGM-metric strand. It is a genuine DCCT/EDIC Research Group re-analysis (first author Lachin; the paper **rebuts** Beck et al. 2019 Diabetes Care 42:400–405). It is a prominent published statement that HbA1c out-predicts TIR for microvascular endpoints — and its key limitation (eTIR ≠ sensor CGM TIR) is why it does **not** settle whether sensor-CGM metrics add information beyond HbA1c. Cross-ref `dcct_edic_longterm_effects.md`, `cgm_metric_correlations.md`, and the `study_durations.md` "no long-term real-CGM→hard-endpoint" gap.

## 1. Design

DCCT cohort, n = 1,441 (primary-prevention n = 726; secondary-intervention n = 715), average follow-up 6.5 years. **Exposure is *estimated* time-in-range (eTIR)** reconstructed from the quarterly DCCT **7-point capillary (fingerstick) SMBG profiles** (pre-/post-prandial + bedtime, central-lab calibrated) — **NOT sensor CGM TIR**. eTIR = % of the seven glucose values in 70–180 mg/dL; ~33% of profile data were missing and multiply-imputed. Discrete-time Cox models with time-dependent quarterly eTIR and mean HbA1c, fit separately and jointly, stratified by baseline ETDRS retinopathy level and adjusted for diabetes duration and cohort. Endpoints: sustained ≥3-step retinopathy progression; sustained microalbuminuria onset. P values uncorrected for multiple tests.

## 2. Headline findings (Table 1, exact)

| Endpoint / cohort | eTIR unadjusted HR (95% CI) | eTIR **adjusted for HbA1c + covariates** | HbA1c adjusted for eTIR + covariates |
|---|---|---|---|
| Retinopathy, full cohort (271/1,441) | 1.58 (1.46–1.71) | **1.12 (1.00–1.26), P = 0.042** | 1.31 (1.24–1.39), P < 0.001 |
| Microalbuminuria, full cohort (116/1,441) | 1.37 (1.23–1.53) | **1.11 (0.95–1.30), P = 0.191 (NS)** | 1.19 (1.09–1.29), P < 0.001 |
| Microalbuminuria, primary cohort (36/726) | 1.61 (1.31–1.97) | 1.39 (1.03–1.88), P = 0.032 | 1.11 (0.95–1.28), P = 0.193 (NS) |

HR for eTIR is expressed **per 10% lower eTIR**; for HbA1c **per 0.5% higher HbA1c**. Pattern: unadjusted eTIR associations are strong but collapse toward 1.0 once HbA1c is added; adjusted for HbA1c alone, eTIR is non-significant in **5 of 6** analyses, and after multiple-testing correction **all** eTIR P values become non-significant. HbA1c retains a significant association in 5 of 6 analyses when adjusted for eTIR. The lone surviving eTIR signal (primary-cohort microalbuminuria, 1.39) rests on just 36 events — the authors call it "inadequate for a definitive conclusion." Authors' verbatim conclusion:

> "HbA1c, not eTIR or continuous glucose monitoring TIR, remains the preferred outcome in clinical studies of type 1 diabetes complications."

## 3. Implications

### 3.1 What it genuinely establishes
For *microvascular* endpoints in DCCT, a range metric reconstructed from sparse fingersticks adds essentially nothing beyond mean HbA1c. This is the authors' own conclusion and should be quoted as such. It is a real check on any claim that "TIR beats HbA1c" for complication prediction.

### 3.2 Why it does not settle the question for sensor CGM (load-bearing caveat)
The exposure is **eTIR, not sensor CGM TIR**. The authors say so explicitly: eTIR is "an imperfect representation of TIR as would be provided by CGM," ~33% of data were imputed, and — critically — "The potential benefit of a treatment's effect on CGM-measured TIR is not known." A 7-point-per-quarter profile **cannot** capture glycaemic variability, nocturnal excursions, or hypoglycaemia the way real sensor CGM (288 readings/day) does. So the "HbA1c beats CGM TIR" reading is an **extrapolation** from a degraded surrogate: the paper shows eTIR ≈ HbA1c in information content, which is unsurprising because a mean-of-seven is close to a mean. It says nothing about whether *variability/hypoglycaemia metrics from real CGM* (CV, TBR, GRI) carry independent risk signal — the axis on which a CGM-based score (CRS) would have to add information. A CRS case does not rest on TIR out-predicting HbA1c for retinopathy; it rests on CGM resolving a *low-risk subgroup* via variability/hypo metrics that HbA1c averages away, which is a hypothesis, not a demonstrated result.

### 3.3 Endpoint scope
Microvascular only (retinopathy, microalbuminuria). Silent on mortality and on macrovascular/BU-relevant endpoints. Pair with Horton 2025 (CV outcomes, virtual CGM) for the macrovascular read; neither closes the real-CGM→hard-endpoint gap.

**Suggested wording:**
> A DCCT/EDIC re-analysis (Lachin 2022) found that estimated TIR from sparse fingerstick profiles added little to HbA1c for microvascular-complication prediction — the authors judge HbA1c "the preferred outcome." This bounds any TIR-supremacy claim, but the exposure was *reconstructed* eTIR, not sensor CGM; it does not test whether variability or hypoglycaemia metrics from real CGM carry independent risk, which is the resolution a CRS would rely on.

---
*Verified against the full text.*
