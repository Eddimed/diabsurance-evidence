# AI/ML in diabetes — landscape for the CRS's optional AI-report component

**Why this file:** the author's process description gives the CRS an optional **AI/ML-based report** layer ("KI-basierte Reports"; AI aspects *may* be considered but matter more for the patient-facing reports than for the score itself — `../knowledge/actuarial/crs_calibration.md` §4-item-5). Six AI/ML-in-diabetes papers were reviewed (full texts consulted, not redistributed) to scope that component. **Bottom line: they support the *feasibility + validation discipline* of an AI layer, but none is evidence for the CRS score, the mortality thesis, or the BU thesis** — all are reviews, mostly T2D-weighted, with no CGM-biomarker→outcome mappings and no hazard ratios. Cite them for "AI-on-CGM prediction is a mature, regulator-recognised field that must be prospectively validated," never as risk evidence.

## The two most useful (methodology / honesty for the AI layer)

- **Jacobs PG, Herrero P, Facchinetti A, … Mosquera-Lopez C. *AI and ML for Improving Glycemic Control in Diabetes: Best Practices, Pitfalls, and Opportunities.* IEEE Rev Biomed Eng 2024;17:19–41** (open-access; the academic diabetes-tech who's-who; synthesises 189 papers). A **consensus best-practice guide** for ML on CGM data: algorithm families (ARX, RF, LSTM/CNN, RL for dosing), a standard feature set (CGM history, IOB, COB, HR/accelerometry), **~12 best practices + 23 pitfalls** (data leakage from interpolated CGM, mixing one individual across train/test, synthetic-data over-reliance, physiologically-impossible imputation), clinical evaluation metrics (RMSE/MAE + **Clarke/Parkes error grids**), and explainability (SHAP/LIME) for FDA-style scrutiny. → **The reference for building a *defensible, auditable* CRS-AI layer for reinsurer/DAV review.**
- **Yin J, Ngiam KY, Teo HH. *Role of AI Applications in Real-Life Clinical Practice: Systematic Review.* JMIR 2021;23(4):e25759** (PRISMA; 51 of 17,945 records). General-medicine, not diabetes: of real-world-deployed AI, only **26% were RCTs**, 1 economic study; mean RCT risk-of-bias 3.84/7; AI helped junior > senior clinicians and *harmed* accuracy on wrong predictions. → The **research-to-deployment validation-gap anchor**: honest support that an AI report component must show prospective, comparison-grounded, real-world performance — not in-silico metrics. (Explicitly excluded AID/automation.)

## Four as background / context (no CRS-usable evidence)

- **Kulzer B. *Wie profitieren Menschen mit Diabetes von Big Data und künstlicher Intelligenz?* Der Diabetologe 2021** (narrative review). AI taxonomy incl. "predictive population risk-stratification by mortality/complications" as a lead field; **glycaemic variability (CV) discriminates normal/IGT/T2D at 86.6%** (Acciaroli) — loosely supports the CRS's CV element; digital-health acceptance (68% public; diabetologist ranking of glucose-data-analysis #1). Opinion/uptake context only; T2D-weighted; sponsor-funded (Berlin-Chemie D.U.T-Report).
- **Kulzer B. *Künstliche Intelligenz in der Diabetologie – jetzt und in der Zukunft.* Die Diabetologie 2023;19:35–43** (Leitthema/narrative). Documents CGM/AID AI prediction (hypoglycaemia: 903 papers/5 yrs) is mature + **regulator-recognised** (endo.digital = first FDA-cleared AI diabetes DSS; Nimri 2020 RCT); "500,000 CGM data points/user/year." All-diabetes, no metric thresholds.
- **Makroum MA, Adda M, Bouzouane A, Ibrahim H. *Machine Learning and Smart Devices for Diabetes Management: Systematic Review.* Sensors 2022;22(5):1843** (PRISMA; **19** operative studies — abstract's "89" is a mismatch). CGM-based glucose + **hypoglycaemia prediction at 15–60 min horizons** (RF sens ~91% at 45–60 min; smartwatch-HRV hypo detection ~82.7%) — feasibility relevant to the **TBR/acute axis**. Methods-focused, mixed T1D/T2D/GDM, single small cohorts.
- **Ellahham S. *Artificial Intelligence: The Future for Diabetes Care.* Am J Med 2020;133(8):895–900** (single-author narrative review). Four AI domains (retinal screening, decision support, risk stratification, self-management); IDx-DR; digital-therapeutics HbA1c −0.49%. **T2D-centric, no CGM metrics, dated.** Weakest of the six.

## What this means for the CRS

1. **AI is a *report/UX* layer, not the score.** Consistent with the author's process description: the graded pricing score is the guideline-anchored biomarker set (ATTD/DDG) + GRI (`crs_calibration.md` §4.2, §4-item-5); AI adds patient-/physician-facing analytics + optional hypo-prediction. These papers reinforce keeping AI *out* of the load-bearing relativity.
2. **If AI ever enters the score, the IEEE 2024 rules govern its defensibility** (no leakage, per-individual splits, error-grid + prospective validation, SHAP explainability) and the Yin 2021 gap sets the honesty bar (real-world, RCT-grade evidence before any rating credit).
3. **Regulator precedent exists** (FDA-cleared AI diabetes DSS — endo.digital; IDx-DR) — relevant to the acceptability of AI in this setting, but is *diagnostic/therapeutic* precedent, not *underwriting* precedent.

## Honest bounds

- **None is T1D-mortality or BU evidence.** No hazard ratios, no CGM-metric→outcome mapping, no actuarial content. Do **not** cite any of these in the mortality (`../evidence_brief_mortality.md`) or BU (`../evidence_brief_reinsurance.md`) evidence chains.
- All six are reviews/opinion (only Yin, IEEE, Makroum are systematic); the two Kulzer pieces and Ellahham are narrative/opinion.
- Population skew is **T2D-heavy**; the CRS target is T1D.

## Cross-links

- `../knowledge/actuarial/crs_calibration.md` §4-item-5 (score construction — AI aspects).
