# DCCT/EDIC, Diabetes Care 2016 — Detailed Analysis

**Citation**: DCCT/EDIC Study Research Group (Writing Group: Lachin JM, Bebu I, Nathan DM, Zinman B, Brillon D, Backlund J-YC, Cleary PA, Orchard TJ). *Mortality in Type 1 Diabetes in the DCCT/EDIC Versus the General Population*. Diabetes Care 2016;39(8):1378–1383. DOI 10.2337/dc15-2399. PMID 27411699; PMC4955932. Corresponding author: John M. Lachin (George Washington University Biostatistics Center). Trial reg. NCT00360815, NCT00360893. Received 4 Nov 2015 / accepted 14 Apr 2016.

**Licence note**: *free-to-read on PMC but NOT open access.* ADA educational-use terms only ("Readers may use this article as long as the work is properly cited, the use is educational and not for profit, and the work is not altered") — do **not** treat as CC-BY / redistributable (contrast Kim 2026, Wei 2025, both true Open Access).

**Source**: full text consulted (6 pp). This is the **27-year mortality** paper — distinct from the same group's *N Engl J Med* 2015;372:1722–1733 (Orchard et al., ref 14 here) which reported the 33% mortality reduction, and from Bebu 2023 (complication-stratified mortality HRs; see `bebu_2023_diabetescare_analysis.md`).

---

## 1. Cohort and design

- **DCCT (1983–1993)**: RCT enrolling **1,441 T1D** patients aged 13–39, randomised to **intensive** (pump or ≥3 injections/day; mean HbA1c ~7%) vs **conventional** therapy (then-standard care; mean HbA1c ~9%) over avg 6.5 years.
- **EDIC (1994–present)**: observational follow-up; 1,394 (97%) of the cohort joined. Both arms converged to mean HbA1c ~8% during EDIC, with little between-arm difference — so the arm contrast in mortality is a **metabolic-memory** effect of the differential glycaemic exposure during DCCT, not concurrent control.
- **Vital status ascertained for 97.5%** of the original 1,441 after a **mean 27 years** follow-up. **125 deaths** through 31 Oct 2014; **39,082 patient-years**.
- **Expected mortality**: indirect standardisation against **2013 U.S. age-, sex-, and race-specific** population life tables (NCHS). SMR = observed / expected; RMR (relative mortality ratio) from Poisson models compares two SMRs / gives the SMR change per unit covariate.

**Entry selection (matters for underwriting read-across)**: excluded prior CVD, hypertension, hypercholesterolaemia. Mean age at **diagnosis 21 y** — older than typical T1D onset, so the cohort **omits childhood acute-complication (SH/DKA) mortality**. High socioeconomic status (55% professionals, Hollingshead categories 1–2). These make DCCT/EDIC a **favourably-selected, CVD-free-at-entry** cohort — closer to an insurable-lives population than a general T1D registry, but not representative of unselected T1D.

## 2. Headline SMRs (Table 1)

| Group | Obs/Exp deaths | Rate /100,000 PY (95% CI) | SMR (95% CI) |
|---|---|---|---|
| **Total** (n=1,441) | 125/114 | 320 (269–380) | **1.09 (0.92–1.30)** — n.s. |
| **Intensive** (n=711) | 51/58 | 263 (200–345) | **0.88 (0.67–1.16)** — n.s., ≤ general pop |
| **Conventional** (n=730) | 74/56 | 376 (301–470) | **1.31 (1.05–1.65)** — sig. > general pop |
| Primary cohort (n=726) | 61/54 | 315 | 1.13 (0.88–1.45) |
| Secondary cohort (n=715) | 64/60 | 324 | 1.07 (0.83–1.36) |
| Females (n=680) | 47/39 | 252 | 1.19 (0.90–1.59) |
| Males (n=761) | 78/75 | 382 | 1.04 (0.83–1.30) |

- **RMR conventional vs intensive = 1.49 (1.04–2.14), P=0.028** — the causal core: randomised allocation to tighter control cut relative mortality ~one-third.
- Sharpest within-cohort contrast in the **secondary** intervention cohort: intensive SMR **0.75 (0.50–1.13)** vs conventional **1.42 (1.04–1.93)**, RMR 1.88, P=0.015.
- Males had higher absolute mortality than females (Cox HR 1.61) but **lower SMR** (1.04 vs 1.19) — because the general-population male comparator rate is itself higher.

## 3. The HbA1c–mortality gradient (load-bearing for banded pricing)

- **Each 1% higher updated mean HbA1c → 74% higher mortality** relative to age/sex/race general-population rates (95% CI 53–98%; P<0.0001).
- Relationship is **flat (RMR ≤1) for mean HbA1c <9%**, then rises **exponentially above 9%**, significantly more steeply among **females** (sex×HbA1c interaction P=0.016).
- Concentration in the tail: only **7.8%** of mean-HbA1c values were >10%, yet **31 deaths (24.8%)** occurred in subjects whose updated mean HbA1c was then >10%.
- **Age was not associated with relative mortality (P=0.42)** — as absolute mortality rose with age, the SMR stayed flat. Relative excess is driven by glycaemia, not age (within 13–39-at-entry / now-~55).
- Companion framing (from ref 14, Orchard 2015): a 10% higher HbA1c (8.8 vs 8.0%) → 56% higher mortality risk.

## 4. Cause of death (n=125)

CVD 29 (23.2%) · cancer 25 (20%) · T1D-attributable 14 (11.2%) · accident 11 (8.8%) · suicide 8 (6.4%) · renal 5.6% (n=7) · other 25 (20%) · 2 pending / 4 nonadjudicable. Mixed chronic (CVD, renal) and acute/behavioural (accident, suicide) pathways — the cohort's older dx age suppresses the acute-hypoglycaemia/DKA share seen in childhood-onset registries.

## 5. Author-stated limitations

1. **2013 U.S. rates** used as comparator across 1983–2013 follow-up → likely *understates* earlier-year general-population mortality, biasing SMRs *upward*; i.e. the true relative position may be somewhat more favourable than reported.
2. **Favourable selection**: CVD/HTN/dyslipidaemia excluded at entry, high SES, high-compliance selection, older dx age. Not a general-T1D SMR.
3. **Not CGM-defined.** Glycaemic exposure is HbA1c / treatment-arm — a *proxy* for the control that CGM/AID now delivers, not TIR/TBR/CV. The bridge to CRS is external (Kim 2026 supplies the real-world CGM analogue).
4. **Adherence-adjusted models embargoed** until ≥100 conventional-arm deaths — so the HbA1c–mortality association is not yet disentangled from a general **"unhealthy nonadherer"** effect (poor HbA1c correlating with smoking, lipids, BP nonadherence).
5. **Tension with Lind 2014 (Swedish NDR)**, which found residual excess mortality even at HbA1c <7%. DCCT/EDIC authors qualify Lind by its short (~8 y) HbA1c-observation window vs their 20+-year exposure; the two are not directly reconcilable and both should be cited when claiming "gap closes."

## 6. Implications for the dossier

### What this citation uniquely provides
- The **only randomised-allocation** evidence in the mortality triad: randomisation to intensive vs conventional therapy was followed by lower relative mortality (RMR 1.49); the mortality comparison itself comes from the observational EDIC follow-up. Kim 2026 (observational, CGM) and Wei 2025 (observational, risk-factor strata) are non-randomised.
- The **SMR 0.88 intensive-arm** figure (CI 0.67–1.16, includes 1): mortality in the intensively treated, favourably selected subgroup was not statistically different from the 2013 US general population. It answers a different question from Kim's aHR 0.38–0.44 (CGM users vs non-users, 1.6-year median follow-up) and the two are not interchangeable.
- A **continuous HbA1c–mortality gradient (74%/1%)** with a **flat region below 9%** — consistent with HbA1c-banded pricing: the lower HbA1c bands of existing diabetes tariffs (e.g. the Allianz-Diabetikertarif, per its product page; the policy conditions were not checked) sit in DCCT/EDIC's flat/≤1 zone, and the steepening above 9% is consistent with higher loadings in the upper bands. A CGM-based score would aim to resolve *within* the flat HbA1c region using TIR/TBR/CV; that is untested.

### The unhealthy-nonadherer caveat favours multi-factor models
The embargoed-confounding point (§5.4) is an argument for a Wei-style multi-factor model over HbA1c alone: if HbA1c-mortality partly proxies general nonadherence, a model that also captures smoking/BP/lipids/CGM adherence would be better specified than any single-biomarker gate.

### Ratio-reference note
SMR comparator = **2013 U.S. general population** (indirect age/sex/race standardisation), not a diabetes-free matched cohort within a registry. When combining with Kim's aHR (within-T1D CGM-user-vs-non-user) or Wei's HR (T1D-vs-population-controls), retain the distinct denominators — see `ratio_reference.md`. Cross-study "SMR 0.88 ≈ aHR 0.44" equivalences are directional, not arithmetic.

### Recommended brief language (already substantially in place)
> In intensive-control T1D, long-run mortality is statistically indistinguishable from the general population: **SMR 0.88 (0.67–1.16) intensive vs. 1.31 (1.05–1.65) conventional after 27 years** *(DCCT/EDIC, Diabetes Care 2016; N=1,441; 125 deaths; RMR conventional-vs-intensive 1.49, P=0.028)*. Relative mortality rises **74% per 1% HbA1c**, flat below 9% and exponential above — — consistent with the gap narrowing with control (randomised allocation, observational mortality follow-up). Caveats: favourably-selected, CVD-free-at-entry, high-SES cohort; HbA1c/arm proxy rather than CGM-defined; adherence-adjusted models embargoed.

---

*Prepared 2026-07 from full text. Free-to-read (ADA educational-use licence), not open access.*
