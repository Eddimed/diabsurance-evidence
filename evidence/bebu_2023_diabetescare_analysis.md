# Bebu et al., Diabetes Care 2023 — Detailed Analysis

**Citation**: Bebu I, Braffett BH, de Boer IH, Aiello LP, Bantle JP, Lorenzi GM, Herman WH, Gubitosi-Klug RA, Perkins BA, Lachin JM, Molitch ME, on behalf of the DCCT/EDIC Research Group. *Relationships Between the Cumulative Incidences of Long-term Complications in Type 1 Diabetes: The DCCT/EDIC Study.* Diabetes Care 2023;46(2):361–368. DOI 10.2337/dc22-1744. PMID 36520643; PMC9887612. Corresponding author: Ionut Bebu (George Washington University Biostatistics Center). Received 6 Sep 2022 / accepted 15 Nov 2022.

**Licence note**: same ADA educational-use terms as the 2016 paper — free-to-read, **NOT open access / not redistributable** (contrast CC-BY Kim 2026, Wei 2025).

**Source**: full text consulted (9 pp). Same DCCT/EDIC cohort as the 2016 mortality paper (`evidence/dcct_edic_2016_diabetescare_analysis.md`); this one maps how the complications co-occur and predict death, rather than benchmarking mortality against the general population.

---

## 1. What the paper does

Not a general-population-SMR paper. It describes, within the DCCT/EDIC cohort over ~30 years, **how six long-term outcomes predict one another** — proliferative diabetic retinopathy (PDR), clinically significant macular edema (CSME), reduced eGFR (<60 mL/min/1.73 m² on ≥1 occasion or ESRD), lower-extremity amputation, cardiovascular disease (CVD composite), and **all-cause mortality** — and asks whether the associations survive adjustment for **age, diabetes duration, and mean updated HbA1c**.

- **Cohort**: full DCCT/EDIC n=1,441 (711 intensive / 730 conventional), data through 30 April 2018. Baseline 53% men, median age 27, median T1D duration 4 y, median HbA1c 8.7%. Same favourably-selected, CVD-free-at-entry, older-dx cohort caveats as the 2016 paper.
- **Methods**: marginal cumulative incidence by Kaplan–Meier; joint incidence by the Dabrowska estimator; pairwise associations by Cox PH with the *other* complication as a time-varying covariate, unadjusted then adjusted for age/duration/mean-updated-HbA1c.

## 2. 30-year cumulative incidence (marginal)

| Outcome | 30-y cumulative incidence | Events (n; rate /1,000 PY) |
|---|---|---|
| CSME | 36.6% | 448 (14.2) |
| PDR | 33.4% | 394 (12) |
| CVD | 17.1% | 261 (6.3) |
| Reduced eGFR | 14.1% | 204 (5.1) |
| Mortality | 10.4% | 173 (4) |
| Amputation | 3.2% | 47 (1.1) |

**Complication burden**: 639 (44%) had none of the six; 367 had 1; 247 had 2; 110 had 3; 59 had 4; 14 had 5; 5 had all six.

## 3. The load-bearing numbers — complication → death

**Adjusted HRs** (age, duration, mean updated HbA1c), Table 3 "Risk of death":

| Prior complication | Adjusted HR (95% CI) | P | (Unadjusted HR) |
|---|---|---|---|
| Reduced eGFR → death | **3.40 (2.35–4.92)** | <0.0001 | 5.40 |
| Amputation → death | **2.97 (1.70–5.22)** | 0.0001 | 6.14 |
| CVD → death | **1.95 (1.32–2.90)** | 0.0009 | 2.95 |
| CSME → death | 1.25 (0.89–1.75) | 0.19 (n.s.) | 1.95 |
| PDR → death | 1.03 (0.72–1.48) | 0.88 (n.s.) | 1.72 |

> **Note**: the published *abstract* prints amputation→death as "HR 2.97; 95% CI 1.70, 2.90" — an impossible interval (upper bound below the point estimate). **Table 3 of the full text gives 2.97 (1.70, 5.22)**; cite the full-text value.

**Key read**: after adjusting for glycaemia and duration, the complications that *independently* predict death are **renal (reduced eGFR), amputation, and CVD** — the eye outcomes (PDR, CSME) do **not** (both lose significance on adjustment). For a mortality/Risikoleben model the load-bearing complication flags are therefore **nephropathy, amputation, macrovascular disease**; retinopathy is a clustering marker, not an independent mortality driver.

**Absolute anchors** (30-y cumulative mortality, with vs without the prior complication):
- prior reduced eGFR: **21.5% vs 8.5%**
- prior amputation: **35.1% vs 8.3%**
- prior CVD: **24.6% vs 7.5%**

## 4. Complication clustering (the crosswalk backbone)

Adjusted HRs among non-death outcomes that survive adjustment:
- **Eye axis**: CSME → PDR **3.94**; PDR → CSME **1.88** (strong bidirectional).
- **Cardio-renal axis**: reduced eGFR → CVD **2.09**; CVD → reduced eGFR **1.59** (bidirectional).
- **Micro→macro**: PDR → CVD 1.43; CSME → CVD 1.35; PDR → eGFR 1.41; CSME → eGFR 1.49.
- Amputation associations mostly lose significance after adjustment (n=47, underpowered) — **except** amputation → death.

Conclusion (authors): micro/macrovascular complications and mortality are highly correlated, and **age, duration, and glycaemia do not completely explain the associations** → a within-individual susceptibility to complications independent of glycaemic exposure.

**Figure 14**: the full adjusted Table 3 is rendered as a directed association-matrix heatmap (script `plots/bebu_complication_matrix.py`). Rows = prior complication, columns = subsequent outcome, cells = adjusted HR (log-scaled colour; * = p<0.05; diagonal N/A). It is deliberately labelled an *association matrix of hazard ratios*, **not** a correlation matrix — the cells are directed and asymmetric (e.g. eGFR<60→CVD 2.09 vs CVD→eGFR<60 1.59). The visual reading: the Death column is dark for renal/amputation/CVD predictors and pale for retinopathy, and the eye-axis (CSME↔PDR) and cardio-renal (eGFR↔CVD) clusters stand out.

![Figure 14 — Directed complication→outcome association matrix in T1D (DCCT/EDIC ~30 y; Bebu et al., Diabetes Care 2023, Table 3, adjusted models). Rows = prior complication, columns = subsequent outcome incl. all-cause death; cells = adjusted hazard ratio (age, T1D duration, mean updated HbA1c), log-scaled colour; * = p<0.05; diagonal N/A.](../plots/output/fig14_bebu_complication_association_matrix.png)

## 5. Limitations

- Low amputation count (n=47) → underpowered for most amputation associations.
- Underpowered for individual CVD-event types and cause-specific mortality.
- Same DCCT selection caveats (CVD/HTN/dyslipidaemia excluded at entry; older dx age; high SES) — see the 2016 memo.
- eGFR<60 on a single occasion is a lenient renal threshold; associations are within-cohort, not vs a diabetes-free comparator.

## 6. Implications for the dossier

### The guardrail on the "near-general-population mortality" claim (this is the primary use)
The near-general-population mortality observations (DCCT intensive-arm SMR 0.88; Wei zero-risk-factor subgroup; Kim aHR 0.38–0.44 is a CGM-users-vs-non-users comparison with 1.6-year median follow-up, not a comparison with the general population) apply specifically to the **complication-free** well-controlled subgroup. **Bebu quantifies exactly how far complication status moves mortality**: established reduced eGFR multiplies death risk **3.40×**, amputation **2.97×**, CVD **1.95×**, *after* adjusting for glycaemia — i.e. an applicant who is CGM-well-controlled **but already has nephropathy, prior amputation, or established CVD is not in the near-general-population risk class.** This is the cleanest citation for that boundary condition, and it names *which* complications carry it (renal/amputation/CVD, not retinopathy).

### Feeds the invalidity/crosswalk tier
The cardio-renal and micro→macro clustering HRs are direct inputs to `knowledge/invalidity/crosswalk/` — once one complication appears, conditional risk of the next (and of death) steps up. Supports complication status as a distinct stratifier alongside glycaemic metrics in any CGM-based score.

### Reinforces the multi-factor CRS
"Not fully explained by glycaemia" is the same signal as Wei's 8-factor model and DCCT 2016's unhealthy-nonadherer caveat: a score based on TIR/TBR/CV/HbA1c alone is underspecified; **complication status** must enter independently.

### Ratio-reference note
These are **within-T1D-cohort** complication→death HRs (time-varying-covariate Cox), i.e. "T1D-with-complication vs T1D-without" — a *different denominator* from the DCCT 2016 SMR (vs 2013 US population) or Kim's aHR (within-CGM-user-vs-non-user). Do not chain them arithmetically with those. See `evidence/ratio_reference.md`.

### Recommended brief language
> Complication status is the boundary on the near-general-population-mortality subgroup. In DCCT/EDIC over ~30 years (Bebu et al., *Diabetes Care* 2023; N=1,441), after adjustment for age, duration, and mean updated HbA1c, established **reduced eGFR raised all-cause mortality 3.40× (2.35–4.92), amputation 2.97× (1.70–5.22), and CVD 1.95× (1.32–2.90)**; retinopathy outcomes (PDR, CSME) did not independently predict death. 30-year cumulative mortality was 21.5% vs 8.5% (prior reduced eGFR), 35.1% vs 8.3% (amputation), 24.6% vs 7.5% (CVD). Near-general-population mortality in well-controlled T1D (DCCT/EDIC; the CGM-specific evidence is short-term) therefore applies specifically to the **complication-free** stratum — nephropathy, amputation, and macrovascular disease each move an applicant into a materially higher class independent of glycaemic control.

---

*Prepared 2026-07 from full text. Free-to-read (ADA educational-use licence), not open access.*
