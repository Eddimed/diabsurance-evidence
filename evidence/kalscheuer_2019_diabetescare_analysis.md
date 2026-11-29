# Kalscheuer 2019 (*Diabetes Care*) — DKA event rates and risk factors in adult T1D (DPV)

**Kalscheuer H, Seufert J, Lanzinger S, Rosenbauer J, Karges W, Bergis D, Mader JK, Zimny S, Schmid SM, Hummel M, Kerner W, Holl RW; DPV Initiative.** "Event Rates and Risk Factors for the Development of Diabetic Ketoacidosis in Adult Patients With Type 1 Diabetes: Analysis From the DPV Registry Based on 46,966 Patients." *Diabetes Care* 2019;42(3):e34–e36.
DOI [10.2337/dc18-1160](https://doi.org/10.2337/dc18-1160) · PMID 30655381

**Verified against the full text** (2026-08-10). A 3-page e-Letter/Observations piece; PubMed carries no abstract.

**Chain B.** This is the primary source for the **4.03 / 100 py** figure used in `../evidence_brief_mortality.md` §"Why Chain B is decisive for Risikoleben".

---

## 1. Design

| | |
|---|---|
| Source | DPV registry (Germany/Austria), data **2000–2016** |
| N | **46,966** patients with T1DM |
| Inclusion | T1DM diagnosis; age at onset ≥6 months; **age at follow-up ≥18 years**; **diabetes duration ≥1 year** (to exclude DKA at manifestation) |
| Mean age | **38.5 y** — but **median 21.2 y** (see §4) |
| Sex | 47.6% female |
| Median HbA1c | **7.7%** (61 mmol/mol) |
| Median duration | 13.6 y |
| Centre size | 58.3% treated in large centres (≥50 adult T1DM patients in 2016) |
| **DKA definition** | **serum pH < 7.3**, hospital admission |
| Model | Poisson regression accounting for **overdispersion**, stratified by sex, age, duration, HbA1c, treatment regimen, centre size, migration background |

---

## 2. The numbers the dossier uses — confirmed, with the CI it was missing

> "On average, **2.5** DKA-related hospital admissions per 100 patient-years (PY) were observed (**95% CI 2.1–3.0**). The rate was highest in patients aged **18–30 years (4.03/100 PY)** and gradually declined with increasing age."

✅ Both figures confirmed, with the **95% CI (2.1–3.0)** on the overall rate.

Note: these are **ketoacidosis** rates, not severe hypoglycaemia.

---

## 3. Risk-factor structure

| Factor | Rate / 100 PY | Note |
|---|---|---|
| **HbA1c <7%** (53 mmol/mol) | **0.88** | |
| **HbA1c ≥9%** (75 mmol/mol) | **6.04** | **P<0.001 — a ~6.9× gradient** |
| Age 18–30 y | **4.03** | highest band; declines monotonically with age |
| Male / female | 2.46 / 2.59 | **no significant difference** |
| Migration background | **3.40 vs 2.47** | P<0.05 |
| Duration ≤2 y | 2.03 | |
| Duration >20 y | 1.62 | |
| Duration 5–10 y | *highest* | the reference band in Fig 1D — **non-monotonic** |
| Insulin pump (CSII) | **not** associated with higher DKA | see §5 |
| CSII vs MDI, age 31–50 | **2.21 vs 3.12**, adjusted P<0.05 | pump **lower** |
| Large centre | lower DKA admissions | |

Authors' summary of the at-risk phenotype: *"high HbA1c, diabetes duration 5–10 years, migrants, age 30 years and younger."*

### 3.1 The HbA1c gradient is far steeper for DKA than for mortality

Worth putting beside Lind 2014 explicitly:

| Endpoint | HbA1c gradient across the range |
|---|---|
| **DKA** (Kalscheuer) | 0.88 → 6.04 / 100 py — **~6.9×** |
| All-cause mortality (Lind 2014) | 2.36 → 8.51 HR — ~3.6×, and **flat below 7.8%** |

DKA responds to glycaemic control roughly twice as sharply as mortality does, and without Lind's flat bottom segment. This suggests **the acute-event limb is where HbA1c- and CGM-based banding could discriminate most** — consistent with Kim 2026's DKA aHR 0.40 being the cleanest signal in that paper too, and with the dossier's existing position that DKA is the best-evidenced endpoint class.

---

## 4. The cohort qualifier that must travel

**Mean age 38.5 y, median 21.2 y.** Despite the ≥18 inclusion criterion this is an adult cohort **heavily skewed to young adults** — the median patient is 21. The 18–30 band carrying the peak rate is therefore also the modal band, and "adults" here does not mean a typical German life-insurance book's age distribution.

It remains, however, a genuine **adult** dataset — unlike van den Boom (median age 17.9, ~75% under 20) and unlike Schütt's ≤60 comparison group. On the DKA side this gives an adult German figure.

---

## 5. The finding with the most underwriting value

**Insulin-pump therapy was not associated with higher DKA rates**, and in ages 31–50 the pump group had *lower* rates than MDI (2.21 vs 3.12 / 100 PY, adjusted P<0.05).

This meets head-on the standard underwriting objection to pump and AID therapy — that infusion-set failure creates DKA exposure. The dossier already carries the counter-evidence in miniature (DCLP3: 1 DKA vs 0, infusion-set related; CamAPS FX: 4/13 DKA events infusion-set related). Kalscheuer answers it at **n=46,966 in routine German care**, which is a different order of evidence.

Constraint: this is pump therapy 2000–2016, **not AID**, and it is observational — pump users are selected. State it as "pump use was not associated with higher DKA rates in the DPV registry", not as "pumps reduce DKA".

---

## 6. Limitations

Authors': observational design precluding causal inference; possible reporting biases from registry structure.

Ours: (1) DKA ascertained as **hospital admissions with pH <7.3** — an inpatient-coded endpoint, so home-managed ketosis is invisible (the same construct-validity point as Kim's claims-coded SH); (2) 2000–2016, so **essentially pre-CGM and entirely pre-AID**; (3) median age 21.2 (§4); (4) DPV is a specialist-care registry, not population-representative; (5) the duration relationship is non-monotonic, so any duration term in a score must not assume linearity.

---

## 7. Numbers to use

| Use | Number |
|---|---|
| Adult T1D DKA admission rate, Germany | **2.5 / 100 py (95% CI 2.1–3.0)** |
| Peak age band | **4.03 / 100 py at 18–30 y** |
| **HbA1c gradient** | **0.88 (<7%) vs 6.04 (≥9%) / 100 py, P<0.001** |
| Pump vs MDI, age 31–50 | 2.21 vs 3.12 / 100 py, adj. P<0.05 |
| Migration background | 3.40 vs 2.47 / 100 py, P<0.05 |
| At-risk phenotype (authors') | high HbA1c, duration 5–10 y, migrant, age ≤30 |

**Do not use for**: severe hypoglycaemia (wrong endpoint); AID; a population-representative German rate; causal claims about pump therapy.
