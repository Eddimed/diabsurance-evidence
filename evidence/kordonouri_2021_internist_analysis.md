# Kordonouri & Kerner 2021 (*Der Internist*) — analysis and citation chain

**Kordonouri O, Kerner W. "Diabetes mellitus Typ 1 – Update."** *Internist (Berl)* 2021 Apr 7;62(6):627–637.
DOI [10.1007/s00108-021-01009-w](https://doi.org/10.1007/s00108-021-01009-w) · PMID 33825933 · **PMCID PMC8024935**

**Full text consulted** (PMC open-access HTML rendering, PMC8024935).

> **Source type.** A German-language narrative CME review (with a multiple-choice quiz at the end); it reports no original data. The numbers below that circulate as "Karges et al." or "DPV register analysis" belong to the four primary papers in section 1. Cite the primaries, not the review.

---

## 1. The citation chain, resolved

Every number taken from the review (PMC8024935) traces to one of these four primaries:

| Number in the review | Review's ref | True primary source | Endpoint as the primary defines it |
|---|---|---|---|
| Pump 1% (1995) → 53% (2017); CGM **3% (2006) → 38% (2017)**; age-band CGM 58/52/45/33/15%; HbA1c >9% **27.6% → 16.6%**; **SH 13.3% → 6.0%**; hypo-coma **4.4% → 2.1%** | [12] | **van den Boom L, Karges B, Auzanneau M, … Holl RW.** "Temporal Trends and Contemporary Use of Insulin Pump Therapy and Glucose Monitoring Among Children, Adolescents, and Adults With Type 1 Diabetes Between 1995 and 2017." *Diabetes Care* 2019;42(11):2050–2056. DOI 10.2337/dc19-0345 · **PMID 31488568** | n=96,547 T1D, DPV Germany + Austria, **median age 17.9 y, 53% male** |
| SH incidence **24.3** (≤60 y) / **40.1** (>60 y) per 100 patient-years | [15] | **Schütt M, Fach E, Seufert J, et al.** "Multiple complications and frequent severe hypoglycaemia in 'elderly' and 'old' patients with type 1 diabetes." *Diabet Med* 2012;29:e176–e179 | Severe hypoglycaemia, DPV, elderly-focused |
| DKA **2.5** /100 py (adults ≥18) and **4.03** /100 py (age 18–30) | [20] | **Kalscheuer H, Seufert J, Lanzinger S, et al.** "Event Rates and Risk Factors for the Development of Diabetic Ketoacidosis in Adult Patients With Type 1 Diabetes: Analysis From the DPV Registry Based on 46,966 Patients." *Diabetes Care* 2019;42:e34–e36 | **Ketoacidosis requiring inpatient treatment**, 2000–2016 |
| Paediatric CGM-initiation DKA/SH reduction, n=3,553 | [29] | Tauschmann M, Hermann JM, Freiberg C, et al. *Diabetes Care* 2020;43:e40–e42 | Primary paper cited correctly |

Karges B is second author on van den Boom 2019, but not an author of Schütt 2012 or Kalscheuer 2019; none of the four is a Karges-led paper.

---

## 2. The denominator question: "SH share of T1D events" — there is no event denominator

The review's sentence (German original):

> "Die Entwicklung der diabetesassoziierten Therapieergebnisse zeigte eine Reduktion **des prozentualen Anteils von Patienten** mit HbA1c >9 % von 27,6 % im Jahr 1995 auf 16,6 % im Jahr 2017 **sowie der schweren Hypoglykämien von 13,3 % auf 6 %** bzw. auch der Hypoglykämien mit Koma von 4,4 % auf 2,1 %."

The governing noun phrase is **"prozentualer Anteil von Patienten"** — *percentage of patients* — and it distributes across all three items in the list. So:

- **Denominator = patients** registered in DPV in that calendar year, out of the n=96,547 T1D cohort (Germany + Austria).
- **Numerator = patients recorded with ≥1 severe hypoglycaemia** in the respective year.
- 13.3% → 6.0% is therefore an **annual patient-level prevalence**, falling by rather more than half between 1995 and 2017.

**There is no "overall set of T1D events".** Describing the figure as a "share of T1D events" would invent an event-level denominator that the source does not have; it is a patient-level prevalence that fell outright, which is the stronger claim.

**Correct phrasing**: "share of DPV patients with ≥1 severe hypoglycaemia per year, 13.3% (1995) → 6.0% (2017)".

### Population caveat that must travel with the number

DPV median age is **17.9 years**. This is a predominantly paediatric/adolescent registry — `../knowledge/mortality/german_t1d_le.md` flags ~25 % adult coverage. The 13.3% → 6.0% trend is therefore **not an adult-T1D figure**, and the same applies to the 27.6% → 16.6% HbA1c >9% trend and the whole CGM-uptake trajectory in `cgm_uptake_global.md`. Any actuarial use needs the paediatric qualifier attached (as for the DPV DKA IRR 0.51).

---

## 3. Error found: 4.03 / 100 py is **DKA**, not severe hypoglycaemia

The review, verbatim:

> "Die Inzidenz von **Ketoazidosen**, die eine stationäre Behandlung erfordern, betrug bei Erwachsenen mit T1D (≥ 18 Jahre) in der letzten Auswertung des DPV-Registers von 2000 bis 2016 **2,5 pro 100 Patientenjahre**. Am höchsten war sie mit **4,03 pro 100 Patientenjahre bei 18- bis 30-Jährigen**."

Both are easily misread as **severe hypoglycaemia** incidence. They are ketoacidosis rates, from Kalscheuer 2019, 2000–2016, n=46,966 adults.

### The knock-on: a spurious age gradient

Placing 4.03 (DKA, 18–30) next to 40.1 (SH, >60) would suggest a spurious **~10× age gradient in severe hypoglycaemia**. The SH gradient in the source is:

| Age band | SH per 100 patient-years | Source |
|---|---|---|
| ≤ 60 years | **24.3** | Schütt 2012 [15] |
| > 60 years | **40.1** | Schütt 2012 [15] |

— a **1.65× gradient**, not 10×. The matching companion figure for 40.1 is 24.3.

> **Superseded.** With the Schütt full text, Table 1 carries per-age-band rates: ≤20 y 21.8 · 21–40 y 29.9 · 41–60 y 38.1 · 61–80 y 40.3 · >80 y 37.8. The pooled 24.3 is itself diluted (the ≤60 group is 74.8% aged ≤20), so the 1.65× figure below understates the paediatric-to-adult step and overstates the adult gradient. Use the per-band rates: [`schuett_2012_diabetmed_analysis.md`](schuett_2012_diabetmed_analysis.md) §2.

Note also that the absolute level matters: 24.3/100 py in the under-60s is a *high* baseline SH burden, which strengthens rather than weakens the CGM-benefit argument. Mistaking the 4.03 DKA rate for SH would make the young-adult T1D population look far safer on SH than the source says.

---

## 4. Two further findings in the review

Both are directly relevant to the Kim 2026 between-group SH `n.s.` discussion (see [`acute_mortality.md`](../knowledge/mortality/acute_mortality.md) §"Note on the n.s. between-group SH signal"):

**(a) Pratley 2020 / WISDM — RCT-grade CGM effect on SH in older adults.** Review ref [21]:

> "Eine randomisierte, kontrollierte Studie untersuchte … den Effekt der Verwendung eines CGM-Systems bei über 60-jährigen Patienten mit T1D. Das Ergebnis ist beeindruckend: Die Inzidenz schwerer Hypoglykämien sank von **22,2 auf 1,9 pro 100 Patientenjahre**."

→ **Pratley RE, Kanapka LG, Rickels MR, et al. "Effect of Continuous Glucose Monitoring on Hypoglycemia in Older Adults With Type 1 Diabetes: A Randomized Clinical Trial." *JAMA* 2020;323(23):2397–2406. DOI 10.1001/jama.2020.6928.**

This is the WISDM trial, and it lands in **exactly the age band where Kim 2026's age-matched analysis returned SH aHR 1.03** (47–90 y, mean 59.4). An RCT in older T1D adults showing a ~91% SH-rate reduction is a counterweight to reading Kim's between-group null as a real absence of effect, and a better anchor than GOLD (n=161, mean age ~44) for the older age range. Primary memo: [`pratley_2020_jama_analysis.md`](pratley_2020_jama_analysis.md).

**(b) Improving glycaemia does not raise SH risk — cross-registry.** Review ref [30], DPV (DE/AT) vs Western Australian Children's Diabetes Database, 1995–2016: *"eine Verbesserung der glykämischen Stoffwechsellage [geht] nicht mit einer Erhöhung des Risikos schwerer Hypoglykämien einher."* This decouples the classic underwriting worry that tighter control buys HbA1c improvement at the price of hypoglycaemia — the trade-off an actuary might raise against a TIR/HbA1c-banded CRS. Primary not retrieved [unverified].

Additional context from the review, useful for framing but not for pricing: **severe hypoglycaemia concentrates in a subgroup of 10–25% of T1D patients**, with long diabetes duration and hypoglycaemia unawareness as the principal risk factors, and *"bei den betroffenen Patienten treten die Ereignisse in der Regel wiederholt auf"* (recurrence within affected individuals). That is a concentration/recurrence structure a risk-stratification approach could exploit — and it is the clinical mechanism behind the confounding-by-indication problem in Kim 2026.

---

## 5. What this source is and is not good for

**Is:** a compact, current (2021), German-language orientation to adult T1D, useful for locating primaries and for DDG-register-adjacent framing. Its reference list is the value.

**Is not:** a citable primary for any number. It is a CME review. Every figure taken from it should be attributed to van den Boom 2019, Schütt 2012, Kalscheuer 2019 or Pratley 2020 and checked against those full texts.

**Confidence:** numbers read via the review are *registry-derived, secondary-reported* until checked against the primaries.

---
