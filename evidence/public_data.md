# German Public Health Statistics: CGM & Diabetes BU Evidence Base

*Public-source extraction, working draft v1.0 (2026-11-29). Figures should be verified against the source before citation.*

---

## Source 1: RKI Diabetes Surveillance — Erwerbsminderungsrente

**URL:** https://diabsurv.rki.de/Webs/Diabsurv/DE/diabetes-in-deutschland/4-35_Erwerbsminderungsrente.html  
**Supplementary PDF:** https://edoc.rki.de/bitstream/handle/176904/12640/DiabSurv_Erwerbsminderungsrente_E.pdf

**Indicator definition:** Number of new Erwerbsminderungsrenten per 100,000 actively insured persons (DRV) with diabetes (ICD-10: E10–E14) as primary or secondary granting diagnosis in a given calendar year.

### Table 1A: National Trend — Disability Pension Rate with Diabetes Diagnosis (per 100,000 actively insured)

| Year | Rate (per 100,000) | Notes |
|------|-------------------|-------|
| 2013 | 12.7 | Baseline |
| 2014–2019 | Continuous decline | Intermediate values in interactive chart on diabsurv.rki.de |
| 2020 | 10.5 | COVID-19 rebound |
| 2022 | 9.1 | Most recent published value |

**Relative decline 2013–2022: −28%**

### Table 1B: Disability Pension Rate by Sex (per 100,000), 2022

| Sex | Rate |
|-----|------|
| Men | 11.9 |
| Women | 6.1 |
| Both sexes | 9.1 |

### Table 1C: Regional Variation — Selected Bundesländer (per 100,000), 2022

| Bundesland | Women | Men |
|-----------|-------|-----|
| Saarland | 10.4 | 23.0 |
| Mecklenburg-Vorpommern | 10.9 | 21.8 |
| Hamburg | 5.0 | 9.5 |
| Baden-Württemberg | 4.9 | 9.1 |
| Bayern | 4.3 | 8.6 |

*Regional variation correlates strongly with socioeconomic deprivation.*

### Table 1D: Absolute Scale

| Indicator | Value |
|-----------|-------|
| Approx. new diabetes-related EM-Renten per year | ~4,500 |
| ICD scope | E10–E14 (all diabetes types) as primary or secondary diagnosis |

**Key caveats:**
- No public breakdown by ICD E10 (T1D) vs. E11 (T2D) — FDZ-RV microdata needed for this split
- "Secondary diagnosis" inclusion means diabetes may be a comorbidity, not the primary driver
- COVID-19 disrupted the downward trend in 2020

---

## Source 2: RKI Diabetes Surveillance — Prevalence & HbA1c Indicators

### Table 2A: Diabetes Prevalence in Germany

| Indicator | Value | Year |
|-----------|-------|------|
| Adults with diagnosed diabetes (self-report) | 10.3% | 2024 |
| Share attributable to T2D | >90% | — |
| Share attributable to T1D | ~5.5% | — |
| Total persons with T1D in Germany (all ages) | ~370,000 (DDG 2025: ~340,000 adults + ~32,000 children/adolescents; the adult figure is the upper end of the IDF/DPV range, see `mortality_public_data.md`); an older DDG/RKI estimate was ~300,000 | DDG 2025 / DDG/RKI estimate |

### Table 2B: Type 1 Diabetes in Children & Youth (0–17 years)

| Indicator | Value | Year |
|-----------|-------|------|
| Prevalence (per 100,000) | 243 | 2022 |
| Absolute estimated cases | 34,567 | 2022 |
| Incidence (per 100,000 person-years) | 29.2 | 2020 |
| Median HbA1c | 7.5% (58 mmol/mol) | 2020 |

### Table 2C: HbA1c Care Quality (Type 2 Diabetes, DMP cohort data)

| Indicator | Value | Year |
|-----------|-------|------|
| Adults meeting graduated HbA1c target | ~80% | Recent |
| Patients with HbA1c ≤8.5% | 91.0% | 2022 |
| HbA1c measured in past 12 months (T2D, 45+) | 95.7% | Recent |

**Key caveat:** HbA1c quality data covers T2D DMP cohorts. National data on HbA1c distribution or TIR for adult T1D patients is not publicly summarised — would require DPV/BMBF registry access.

---

## Source 3: DRV (Deutsche Rentenversicherung) — Erwerbsminderungsrenten

**Primary:** "Rentenversicherung in Zeitreihen" (DRV-Schriften Band 22, data status October 2025)

### Table 3A: DRV ICD Chapter Breakdown for EM-Renten

| ICD Chapter | Diagnosis Group |
|-------------|----------------|
| F | Mental and behavioural disorders (dominant category nationally) |
| M | Musculoskeletal & connective tissue |
| C/D | Neoplasms |
| I | Circulatory system |
| E | Endocrine, nutritional & metabolic (incl. diabetes E10–E14) |
| G | Nervous system |

### Table 3B: Overall EM-Renten Reference Values

| Indicator | Value | Year |
|-----------|-------|------|
| Average monthly EM-Rente (all diagnoses) | €977.69 | 2023 |
| Average monthly EM-Rente (all diagnoses) | €933 | 2022 |
| 10-year trend | Significantly increased | RVaktuell 03/2023 |

**Key caveat:** DRV Zeitreihen does not publicly disaggregate E10 vs. E11 from the E-chapter. ICD-specific (T1D-only) breakdowns require FDZ-RV scientific use file access.

---

## Source 4: myLife Diabetes-BU — Product Eligibility

**URL:** https://www.mylife-leben.de/mylife-diabetes-bu/  
*Per the product page: reviewed by Stiftung Warentest; SCOR named as reinsurer. Policy conditions (AVB) were not checked.*

### Table 4A: Eligibility Criteria

| Criterion | Specification |
|-----------|--------------|
| Diabetes type | T1D (per the product page) |
| Minimum age | 18 years |
| Employment status | Employed; not in vocational training |
| HbA1c eligibility window | 4.5–7.5% at application |
| Complications | Zero allowed (complication-free required) |
| Ongoing health monitoring | Not required post-issuance |

### Table 4B: Coverage Features

| Feature | Detail |
|---------|--------|
| Preventive bonus | +30% Rente if annual diabetologist check-up maintained |
| Eligibility logic | Entry limited to complication-free applicants within an HbA1c window |
| Market position | A BU product designed for T1D exists; per the author it is very expensive, so the open question is better premium surcharges that reflect CGM/AID progress, not whether any product exists |
| Reinsurer | SCOR, as named on the product page |

**Key caveat:** No public premium schedule or claims data available; all actuarial assumptions proprietary.

**Biomarker resolution:** according to the author's reading of the product's Risikovoranfrage, it requests **HbA1c only, not CGM/AID data** [not independently verified]. Risk selection would then be HbA1c-gated (entry window 4.5–7.5%) without glucose-trace granularity, so a well-controlled-by-TIR subgroup that CGM metrics could identify would not be resolved. A CGM-based score (CRS) would address that gap in principle; whether it improves pricing is untested.

---

## Source 5: IQWiG D12-01 Abschlussbericht (2015) — rtCGM + BGSM vs. BGSM

**Verified against the full text** (IQWiG-Berichte Nr. 289, Version 1.0, **Stand 25.03.2015**; German primary text). This is the evidence report grounding the G-BA rtCGM-reimbursement Beschluss of **16 June 2016**. **Full deep-dive analysis memo: [`iqwig_d12-01_2015_analysis.md`](iqwig_d12-01_2015_analysis.md).**

**URL:** https://www.iqwig.de/projekte/d12-01.html  
**Commission:** G-BA, 23 November 2012 | **Abschlussbericht Stand:** 25 March 2015

### Table 5A: Study Corpus (primary-source verified)

| Characteristic | Value |
|----------------|-------|
| Study design | RCTs only |
| Studies included | **15 studies (22 publications) across 3 comparisons** |
| Main comparison (rtCGM+BGSM vs BGSM) | **13 studies, n = 1,952** (the other 2 comparisons: rtCGM-wear-variants, 2 studies; rtCGM+LGS, 1 study — both *kein Anhaltspunkt*) |
| Inclusion duration | ≥ 24 weeks minimum |
| Actual study durations | ~6–12 months; **conclusions explicitly valid only "für einen Zeitraum von 6 bis 12 Monaten"** |
| Primary population | Type 1 diabetes (a few endpoints also apply to T2D) |
| Comparator | BGSM (SMBG) alone |
| Intervention | rtCGM + BGSM |

### Table 5B: Key Outcomes — exact IQWiG evidence grades (Beleg > Hinweis > Anhaltspunkt)

| Endpoint | Population | IQWiG grade | Direction |
|---|---|---|---|
| **HbA1c** | Adults >18y | **Beleg** (proof) | superiority |
| **Combined severe-hypo + HbA1c** | Adults >18y | **Beleg** (proof) | benefit (HbA1c *Beleg* × severe-hypo *Anhaltspunkt*) |
| Combined severe-hypo + HbA1c | Children <18y | **Hinweis** (indication) | benefit |
| HbA1c | Children <18y | Hinweis | superiority |
| Severe hypoglycaemia | Adults & children | **Anhaltspunkt** | superiority (uncertain data) |
| Skin reactions | Adults & children | **Anhaltspunkt for HARM** | rtCGM worse |
| DKA, ketoacidotic/hyperosmolar coma, SAEs, quality of life, pregnancy outcomes | all | **kein Anhaltspunkt** | no evidence either way (n.s. or no data) |

**IQWiG Fazit:** for a 6–12-month horizon, rtCGM+BGSM vs BGSM yields a **Beleg for benefit in adults** on the combined severe-hypoglycaemia-and-HbA1c endpoint (driven by a *Beleg* for the HbA1c improvement plus an *Anhaltspunkt* for fewer severe hypos), a **Hinweis** in children, an **Anhaltspunkt for harm** (skin reactions), and **no evidence either way** on all other endpoints — including DKA, comas, SAEs and quality of life.

**Key caveats:**
- **Evidence grade:** the headline adult finding is a **Beleg**, IQWiG's highest certainty tier (not "Hinweis").
- **Duration ceiling (load-bearing):** the 6–12-month window means the report is silent on micro/macrovascular complications and mortality **by design, not by verdict** — it never carried a "blindness/renal/amputation" endpoint at all. Endpoint-latency reasoning: `study_durations.md`.
- Report predates Libre 2/3 and Dexcom G6/G7; current devices may perform differently (not assessed here).
- G-BA subsequently decided on reimbursement (16 June 2016).

---

## Cross-Source Summary Table

| Data Point | Value | Source |
|-----------|-------|--------|
| T1D population in Germany (all ages) | ~370,000 (DDG 2025: ~340,000 adults + ~32,000 children; older DDG/RKI estimate ~300,000) | DDG 2025 / DDG/RKI |
| Diabetes EM-Rente rate, 2013 | 12.7 per 100,000 | RKI DiabSurv |
| Diabetes EM-Rente rate, 2020 (COVID rebound) | 10.5 per 100,000 | RKI DiabSurv |
| Diabetes EM-Rente rate, 2022 | 9.1 per 100,000 | RKI DiabSurv |
| Relative decline 2013–2022 | −28% | Calculated |
| Gender gap (EM-Rente, 2022) | Men 11.9 vs. Women 6.1 | RKI DiabSurv |
| New diabetes EM-Renten per year (absolute) | ~4,500 | RKI/DRV synthesis |
| myLife HbA1c eligibility window | 4.5–7.5% | myLife product |
| myLife: complications allowed | None | myLife product |
| IQWiG studies reviewed | 15 studies (22 publications), n=1,952 | IQWiG D12-01 |
| IQWiG evidence level, CGM benefit (adults, HbA1c + combined) | **Beleg** (proof — highest tier) | IQWiG D12-01 |
| IQWiG evidence level, CGM benefit (children) | Hinweis (indication) | IQWiG D12-01 |
| HbA1c measured in last 12 months (T2D DMP) | 95.7% | RKI DiabSurv |
| Average monthly EM-Rente (all diagnoses) | €977.69 | DRV 2023 |

---

## Critical Data Gaps

| Gap | Impact | How to fill |
|-----|--------|-------------|
| No public E10 vs. E11 split for EM-Renten | Cannot isolate T1D disability pension rate | FDZ-RV microdata (scientific use file) |
| No adult T1D HbA1c distribution data for Germany | Cannot characterise the insurable subgroup size | DPV/BMBF registry or FDZ Gesundheit |
| IQWiG D12-01 predates modern CGM (2015) | Evidence base may underestimate current CGM benefit | Cite DIAMOND (2017), GOLD (2017), post-2020 trials additionally |
| myLife pricing not public | Cannot assess how the product is priced or what surcharges apply | Data or pool-level experience from the insurer or reinsurer |
