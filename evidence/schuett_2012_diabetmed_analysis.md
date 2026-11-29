# Schütt 2012 (*Diabetic Medicine*) — severe hypoglycaemia and complications by age band (DPV)

**Schütt M, Fach EM, Seufert J, Kerner W, Lang W, Zeyfang A, Welp R, Holl RW; DPV Initiative and the German BMBF Competence Network Diabetes Mellitus.** "Multiple complications and frequent severe hypoglycaemia in 'elderly' and 'old' patients with Type 1 diabetes." *Diabet Med* 2012;29(8):e176–e179.
DOI [10.1111/j.1464-5491.2012.03681.x](https://doi.org/10.1111/j.1464-5491.2012.03681.x) · PMID 22506989

**Verified against the full text** (paywalled; not redistributed). Table 1 values were checked against the page image. The abstract alone supports the pooled ≤60 vs >60 comparison but not the per-band reading in §2.

---

## 1. Design

| | |
|---|---|
| Source | DPV registry, all T1D patients as of **September 2010**; **350** diabetes treatment centres |
| N | **64,609** |
| Age bands | ≤20 · 21–40 · 41–60 · 61–80 · >80 y (WHO Expert Committee: >60 = "elderly", >80 = "old") |
| **SH definition** | event requiring assistance of another person to actively administer carbohydrate, glucagon or other resuscitative actions (**ADA Workgroup on Hypoglycemia**) |
| Hypertension | majority of prior-year BP >140 systolic or >90 diastolic, or on antihypertensive medication |
| SH rate model | **Poisson regression** on individual period under risk, per 100 patient-years |
| Multiplicity | **Bonferroni step-down (Holm)** |
| Significance | all ≤60 vs >60 differences significant (P<0.05) |

---

## 2. Table 1 — per-band rates

**Data points used here (selected rows of Table 1): [`schuett_2012_table1.csv`](schuett_2012_table1.csv).** The remaining rows of the published table are not reproduced; see the paper.

*Provenance and confidence*: values were transcribed from the page image. Internal checks support the transcription:

- **`n` reconciles exactly** — 45,335 + 8,464 + 6,823 = 60,622; 3,610 + 377 = 3,987; 60,622 + 3,987 = 64,609. Three independent exact hits; this is the row the "74.8% aged ≤20" claim rests on.
- **Complete-data rows reconstruct to within rounding** when the pooled columns are recomputed as n-weighted means of the bands: Age and Duration (and the Male share, in the full table) all land within 0.06.
- **Two rows deliberately do not reconcile, for known reasons, not transcription error.** *Severe hypoglycaemia* (24.77 reconstructed vs 24.3 stated) is a Poisson rate over person-time at risk, not a patient-count-weighted mean. *Diabetic retinopathy* (7.55 vs 8.3) almost certainly has **row-specific denominators** — registry tables report complication percentages over patients with documented status, which differs per row and per band; note the >60 column does reconcile (45.11 vs 45.2), consistent with missing-data rates differing most in the paediatric band.

Cells worth spot-checking against the paper if reusing: the **>80 column** (n=377, small).

The paper carries per-age-band rates; the pooled ≤60 vs >60 comparison is **misleading** because the ≤60 group is mostly children.

| | Total | ≤20 y | 21–40 y | 41–60 y | 61–80 y | >80 y | ≤60 y | >60 y |
|---|---|---|---|---|---|---|---|---|
| **n** | 64,609 | **45,335** | 8,464 | 6,823 | 3,610 | 377 | 60,622 | 3,987 |
| Duration (y) | 9.0 | 5.2 | 11.7 | 19.4 | 27.5 | 30.2 | 7.7 | 27.7 |
| HbA1c % | 8.3 | 8.3 | 8.4 | 8.0 | 7.6 | 7.6 | 8.3 | 7.6 |
| **SH / 100 py** | **25.2** | **21.8** | **29.9** | **38.1** | **40.3** | **37.8** | **24.3** | **40.1** |
| Retinopathy % | 10.9 | 1.4 | 18.3 | 35.1 | 45.5 | 41.4 | 8.3 | 45.2 |
| Microalbuminuria % | 17.0 | 12.0 | 21.4 | 27.6 | 33.6 | 42.5 | 15.6 | 34.5 |
| MI % | 1.0 | 0.0 | 0.5 | 3.2 | 8.9 | 10.1 | 0.4 | 9.0 |
| Stroke % | 0.7 | 0.0 | 0.3 | 2.6 | 6.7 | 7.7 | 0.3 | 6.8 |

### 2.1 Adult German SH rates (pre-CGM)

[`mortality_public_data.md`](mortality_public_data.md) §6.10 records that no contemporary German adult-T1D severe-hypoglycaemia incidence exists; **Table 1 supplies 2010 rates by band:**

- **21–40 y → 29.9 / 100 patient-years**
- **41–60 y → 38.1 / 100 patient-years**

Those are the Risikoleben/BU applicant bands.

### 2.2 And **24.3 understates adult SH by ~25–55%**

The pooled "≤60 y" figure is **74.8% children and adolescents** (45,335 of 60,622 are ≤20, at 21.8 / 100 py). Pooling drags the number down. The adult bands sit at 29.9 and 38.1.

The paediatric dilution is visible from the 7.7-year mean duration; the remedy is to **use the per-band numbers instead of the pooled one**.

### 2.3 The real age gradient is smooth, and it is not 1.65×

| Framing | Gradient |
|---|---|
| 4.03 (a DKA rate) → 40.1 (an SH rate) | ~10× — **invalid**, mixes endpoints |
| Pooled ≤60 → >60 (24.3 → 40.1) | 1.65× — **diluted** |
| **Per band, ≤20 → 61–80** (21.8 → 40.3) | **1.85×**, monotonic, then a slight fall at >80 (37.8) |
| **Adult only, 21–40 → 61–80** (29.9 → 40.3) | **1.35×** |

The adult-onset age gradient in SH is therefore *shallower* than the pooled comparison suggests. What actually separates the bands is **duration** (11.7 → 27.5 y) and complication load, not age as such.

---

## 3. The HbA1c decoupling — now visible band by band

The >60 group has nearly double the SH rate at a **lower** HbA1c (7.6% vs 8.3%). Table 1 shows this is not an artefact of the pooled split: HbA1c falls monotonically across bands (8.3 → 8.4 → 8.0 → 7.6 → 7.6) while SH rises monotonically (21.8 → 29.9 → 38.1 → 40.3).

**Two variables moving in opposite directions across five bands** is a stronger illustration than the two-group comparison. In this 64,609-patient German register, **mean HbA1c does not track severe-hypoglycaemia rate across age bands**, which illustrates why an HbA1c-only criterion would not capture the acute-event axis (the axis a CRS's TBR/CV component would address). This applies to any HbA1c-only gate, including the Allianz-Diabetikertarif (Tarif LD0U) as described on Allianz's product page; the policy conditions were not checked.

**Honesty constraint, unchanged**: cross-sectional, unadjusted, and duration-confounded by construction (duration rises 5.2 → 30.2 y across the same bands). This is descriptive. For the within-population claim that variability adds information beyond mean glycaemia, the load-bearing evidence remains Kim 2026's within-CGM-user GMI **and** CV stratification (mortality aHR 1.82). Cross-check [`cgm_metric_correlations.md`](cgm_metric_correlations.md) before co-loading CV with GRI.

---

## 4. Era caveat (unchanged)

Data as of **September 2010** — a **pre-CGM baseline**, and pump use in the >60 group was only 12.2%. Both the SH rates and the complication percentages describe care before current CGM/AID technology. Compare against Pratley 2020's randomised 22.4 → 1.9 / 100 py in over-60s (US, 2017–18) only as *different populations*, never as a trend.

---

## 5. The complication gradient (invalidity strand)

Used in `../knowledge/invalidity/folgeerkrankungen/` (retinopathie, nephropathie, kardiovaskulaer). The per-band numbers above are finer than the ≤60/>60 pairs and are preferable where a band structure is useful — retinopathy 1.4 → 18.3 → 35.1 → 45.5%, MI 0.0 → 0.5 → 3.2 → 8.9%, stroke 0.0 → 0.3 → 2.6 → 6.7%.

Note the **21–40 band** specifically: retinopathy already 18.3%, microalbuminuria 21.4%, MI 0.5%, stroke 0.3%. That is the applicant band, and it is not complication-free.

---

## 6. Numbers to use

| Use | Number |
|---|---|
| **Adult German SH incidence** | **29.9 / 100 py (21–40 y)**; **38.1 (41–60 y)** |
| Elderly SH | 40.3 (61–80 y); 37.8 (>80 y) |
| Paediatric/adolescent SH | 21.8 (≤20 y) |
| Whole-cohort SH | 25.2 / 100 py |
| Pooled comparison (use only with the dilution caveat) | 24.3 (≤60) vs 40.1 (>60) |
| HbA1c decoupling | SH rises 21.8→40.3 while HbA1c falls 8.3→7.6 across bands |
| Complication gradient | see §2 table |

**Do not use for**: contemporary rates (2010 data, pre-CGM); adjusted or causal claims; the pooled 24.3 as an adult figure.
