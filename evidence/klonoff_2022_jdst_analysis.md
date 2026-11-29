# Klonoff et al. 2022/2023 — Glycemia Risk Index (GRI) — analysis

**Why this is load-bearing:** the GRI is the leading published, expert-validated **composite CGM risk score** — structurally already a risk score of the kind a CGM Risk Score (CRS) needs. It is a candidate architecture for the CRS's acute-risk axis (`../knowledge/actuarial/crs_calibration.md` §4-item-5). This memo captures what it is, its formula, and — critically — the outcome-validation gap that bounds how it can be used in underwriting.

## Identifier

| Item | Detail |
|---|---|
| Title | *A Glycemia Risk Index (GRI) of Hypoglycemia and Hyperglycemia for Continuous Glucose Monitoring Validated by Clinician Ratings* |
| Authors | Klonoff DC, Wang J, Rodbard D, Kohn MA, Li C, Liepmann D, Kerr D, Ahn D, Peters AL, Umpierrez GE, Seley JJ, … (92 international co-authors / experts) |
| Journal | J Diabetes Sci Technol — online-first 29 Mar 2022, **print 2023;17(5):1226–1242** |
| DOI / PMC | 10.1177/19322968221085273 · PMC10563532 |
| Source | Full text consulted (not redistributed); open access via PMC10563532 |
| Type | CGM-**metric methodology** (composite score construction), not a clinical-outcome study |

## What the paper does

- **Data:** 225 fourteen-day CGM tracings from **insulin-treated adults** (four types: T1D, T1D-MDI, pump, T2D-on-insulin). Not children / not pregnancy.
- **Ground truth:** **330 CGM-experienced clinicians** (6 continents) ranked the tracings best→worst on *quality of glycemia*, via a balanced incomplete block design.
- **Modelling:** PCA + multiple regression of the clinician ranking on **seven standard AGP metrics** — VLow, Low, VHigh, High, TIR, mean glucose, CV.
- **Finding:** the rankings collapse onto **two components** — a **hypoglycaemia** component (weights very-low > low) and a **hyperglycaemia** component (weights very-high > high). TIR, mean and CV drop out of the parsimonious formula — TIR because it is *r = −0.91* with VHigh (redundant).

Figure 1 of the paper (not reproduced here; see [the paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10563532/)) shows the pairwise correlations among the seven AGP metrics. PCA splits them into two highly correlated groups: a hypoglycaemia group (VLow, Low, CV) and a hyperglycaemia group (VHigh, High, TIR, mean glucose) — the basis for the GRI's two components. CV sits in the hypoglycaemia group (VIF 13.7, redundant, dropped): the GRI captures variability *through* its hypo component, not as a separate term; TIR is dropped as r = −0.91 with VHigh.

## The formula (verified, Table 2)

Glucose bands (AGP): **VLow < 54**, **Low 54–<70**, **TIR 70–180**, **High >180–250**, **VHigh > 250** mg/dl (all as % of time).

- **Hypoglycaemia Component** = VLow + 0.8·Low
- **Hyperglycaemia Component** = VHigh + 0.5·High
- **GRI** = 3.0·HypoComponent + 1.6·HyperComponent  = **3.0·VLow + 2.4·Low + 1.6·VHigh + 0.8·High** (capped at 100)

Weighting ratio **VLow : Low : VHigh : High = 3.75 : 3 : 2 : 1** — i.e. hypoglycaemia weighted **~2× hyperglycaemia**, and within each, the extreme level weighted more than the moderate. These weights are the **combined judgement of the 330 clinicians**, not an outcome regression.

**GRI Grid:** hypo component on the x-axis, hyper component on the y-axis; diagonal lines cut it into **five zones (quintiles)** — best (0–20th percentile) to worst (81–100th). Enables longitudinal tracking of one person and comparison across groups.

Figure 4 of the paper (not reproduced here; see [the paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10563532/)) shows the GRI Grid: hyperglycaemia component (y) vs hypoglycaemia component (x) for all 225 tracings, with diagonal lines cutting the grid into five zones (quintiles), best to worst. It is the closest published analogue of a green/amber/red banding.

## Key results

- GRI vs clinician ranking: **r = 0.95** (R² = 0.904, RMS = 8.95) — **beats every single AGP metric**, incl. TIR (R² = 0.824). At TIR ≈ 70 % the clinician percentile ranged **25–62** (TIR alone ambiguous); the GRI resolves that spread.
- Intended applications (per authors): (1) AGP-adjunct care management; (2) **identifying, within a population, the individuals most in need of glycaemic optimisation**; (3) AID-algorithm development; (4) predicting outcomes in long-term intervention studies.

## Limitations (explicit in the paper — load-bearing for underwriting)

1. **“The GRI is based on clinician rankings, not clinical outcomes. Subsequent studies will be needed to determine how well the GRI predicts outcomes.”** GRI↔complications is only *inferred* (via TIR↔complications + the high TIR↔GRI correlation), **not** directly demonstrated.
2. Developed on **insulin-treated adults**; explicitly **not applicable to children or pregnancy** until re-validated.
3. A **screening/summary** score, not a substitute for individual metrics; **no time-of-day** resolution.
4. Clinician-sample-dependent; a different expert panel might weight differently.

## What this means for the CRS

1. **GRI ≈ a ready-made CRS acute-risk axis.** A single validated 0–100 composite from CGM excursion times, with clinician-consensus **hypo-2×-hyper weighting**, maps almost directly onto green/amber/red (the five GRI-Grid zones). It **structurally solves the "good average, dangerous lows" blind spot** that a GMI+TIR-only score has — the reason it is the recommended acute-risk component in `../knowledge/actuarial/crs_calibration.md` §4-item-5.
2. **Application #2 *is* the CRS selection function.** "Identify, within a population, the individuals most in need of glycaemic optimisation" is precisely the green-band / *„gut eingestellt"* selection the CRS performs — a published metric designed for this task is relevant support, though not outcome-validated (see Limitations).
3. **But it does not remove the calibration work — it structures it.** The GRI is validated against *clinician judgement*, not mortality/BU outcomes. So it is a candidate **risk-ranking input axis**, yet the mapping **GRI zone → the Wei 2025 / Kim 2026 risk relativities** is still the quantitative calibration that must be done (`../knowledge/actuarial/crs_calibration.md` §4.1). Per the dossier's honesty conventions: cite GRI as an **expert-validated risk index**, not as an outcome-proven predictor.
4. **Complement, don't replace, the chronic axis.** The parsimonious GRI drops TIR, **mean glucose (GMI)** and CV. For a mortality/BU product the **chronic-hyperglycaemia / microvascular** pathway (GMI/TIR-TITR — De Meulemeester 2024; Cai 2025, which is a T2D cohort) still matters, so the CRS should pair GRI (acute-risk) with GMI/TIR (chronic axis) — the hybrid architecture. Note CV enters the GRI only indirectly (variability drives the hypo excursions it weights), so a GRI-based CRS partly, but not fully, captures Kim's CV mortality signal.
5. **Guideline vs metric.** GRI is a **Diabetes-Technology-Society metric**, *not* part of the DDG guideline (contrast the ATTD-2019 / DDG-S3 targets, which are German-guideline-adopted). Both are publishable/defensible; pairing them (ATTD/DDG targets as the *thresholds*, GRI as the *composite construction*) is the most defensible combination.

## Cross-links / sources

- CRS calibration home: `../knowledge/actuarial/crs_calibration.md` (§4-item-5 GRI; §4.2 ATTD/DDG target set).
- **Metric-collinearity ledger + composite-construction rules** (generalises this figure's correlation structure): `cgm_metric_correlations.md`. Fig 1 here is the source correlation matrix.
- Chronic-axis evidence: `de_meulemeester_2024_diabetologia_analysis.md` (TIR↔complications), and Cai 2025 (TITR↔mortality; T2D cohort, not T1D).
- Mortality anchors the GRI zones must map to: `kim_2026_diabetologia_analysis.md` (GMI/CV aHR 1.82), `wei_2025_ehj_analysis.md`.
- Source: Klonoff DC, et al. *J Diabetes Sci Technol* 2023;17(5):1226–1242, DOI 10.1177/19322968221085273 (PMC10563532); calculator/overview https://www.diabetestechnology.org/gri/.
