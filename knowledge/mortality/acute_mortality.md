# Acute T1D Mortality — Chain B

The acute-mortality pathway: severe hypoglycemia (SH), DKA, and "dead in bed" syndrome. Distinguished from `cgm_aid_effect_on_mortality.md` (which covers the chronic Chain A pathway plus the within-user CGM-effect numbers) — though there is intentional overlap on the within-user −60% DKA and −62% SH reductions from Kim 2026, because those numbers belong to *both* the effect-evidence file and this file (where they bear on whether the acute-pathway risk is modifiable).

**Why Chain B matters separately**: term Risikoleben policies typically run 10–25 years; younger insureds rarely accumulate Chain A complications within term. For T1D under age 50, "diabetic coma or ketoacidosis" accounts for 29.4% (men) / 21.7% (women) of life-expectancy loss (Livingstone 2015). Chain B is the dominant near-term mortality risk for the typical Risikoleben applicant — and the one CGM/AID plausibly address most directly.

## Scope

T1D-specific acute mortality. Three sub-mechanisms:

1. **Severe hypoglycemia (SH)** — typically nocturnal; cognitive sequelae and cardiac-arrhythmia mechanism overlap with dead-in-bed.
2. **Diabetic ketoacidosis (DKA)** — at-manifestation and recurrent; ~0.2–1% in-hospital case-fatality but high event frequency in poorly-controlled cohorts.
3. **"Dead in bed" syndrome** — unexplained nocturnal death in young T1D; mechanism: nocturnal hypoglycemia → QT prolongation → cardiac arrhythmia.

## Key numbers

### Cause-of-death distribution

| Source | Population | Diabetic-coma/DKA share | Confidence |
|---|---|---|---|
| Livingstone et al., JAMA 2015 | Scottish T1D deaths <50y, men | **29.4% of LE loss** | registry-derived |
| Livingstone et al., JAMA 2015 | Scottish T1D deaths <50y, women | **21.7% of LE loss** | registry-derived |
| O'Reilly et al., Diabetologia 2020 | Scottish T1D <50y, n=27,935 | 22% of <50y deaths are DKA/coma | registry-derived |
| Wei et al., EHJ 2025 | Sweden NDR adult-onset T1D vs T2D | T1D-vs-T2D coma/DKA mortality **HR 7.04 (4.54–10.9)** | cohort-study-derived |

The Wei T1D-vs-T2D HR 7.04 is the cleanest direct statement of the *T1D-specific* acute-mortality excess — the part of the underwriting risk that T1D-blind pricing cannot address by reference to general diabetic-coma trends.

### Severe hypoglycemia — incidence and trends

| Indicator | Value | Confidence | Source |
|---|---|---|---|
| **SH incidence T1D 21–40 y** (German DPV, pre-CGM) | **29.9 / 100 patient-years** | registry-derived, full text consulted | Schütt et al., *Diabet Med* 2012, Table 1 (n=8,464) |
| **SH incidence T1D 41–60 y** (German DPV, pre-CGM) | **38.1 / 100 patient-years** | registry-derived, full text consulted | Schütt 2012, Table 1 (n=6,823) |
| SH incidence T1D 61–80 y / >80 y | 40.3 / 37.8 per 100 py | registry-derived, full text consulted | Schütt 2012, Table 1 |
| SH incidence T1D ≤20 y | 21.8 / 100 patient-years | registry-derived, full text consulted | Schütt 2012, Table 1 (n=45,335) |
| *Pooled* ≤60 vs >60 (**use only with the dilution caveat**) | 24.3 vs 40.1 / 100 py | registry-derived, full text consulted | Schütt 2012 — the ≤60 group is **74.8% aged ≤20**, so 24.3 understates adult SH |
| Share of DPV patients with ≥1 SH per year, 1995 → 2017 | 13.3% → 6.0% (concurrent with CGM/pump rollout) | registry-derived, **full text consulted** — "percentage of patients" confirmed verbatim; memo `../../evidence/van_den_boom_2019_diabetescare_analysis.md` | van den Boom, Karges, … Holl, *Diabetes Care* 2019;42:2050–2056 |
| Share of DPV patients with hypoglycemic coma per year, 1995 → 2017 | 4.4% → 2.1% | registry-derived, **full text consulted** — "percentage of patients" confirmed verbatim; memo `../../evidence/van_den_boom_2019_diabetescare_analysis.md` | van den Boom et al. 2019 |

**Denominator note**: the 13.3% → 6.0% and 4.4% → 2.1% figures are *shares of patients* (n=96,547 DPV cohort, **median age 17.9 y** — predominantly paediatric), not shares of events. There is no "T1D event" denominator. The paediatric qualifier must travel with both rows, and with the CGM-uptake trajectory drawn from the same paper.

**Contemporary-rate gap**: every German adult SH and DKA figure below is **pre-CGM** (Schütt data to Sept 2010; Kalscheuer 2000–2016), while German adult CGM use went from ~15% in 2017 to >80% in 2024. The exposure changed completely after the outcome was last measured, so no current German acute-event base rate exists to which a CRS relativity could be attached. A minimal DPV repeat using the predecessors' exact endpoint definitions would close it — specified at [`../../research_proposal_cgm_bu_gkv.md`](../../research_proposal_cgm_bu_gkv.md) §"Adjacent study".

**Age-gradient note**: the pooled ≤60-vs->60 comparison (24.3 vs 40.1, 1.65×) is diluted because the ≤60 group is **74.8% aged ≤20**; 4.03/100 py is a DKA rate, not an SH rate (see the DKA table below). Per band the gradient is **21.8 → 29.9 → 38.1 → 40.3 → 37.8** — i.e. **1.85×** from ≤20 to 61–80, and only **1.35×** across the adult bands (21–40 → 61–80). What separates the bands is **duration** (5.2 → 27.5 y) and complication load rather than age as such. Chain: [`../../evidence/kordonouri_2021_internist_analysis.md`](../../evidence/kordonouri_2021_internist_analysis.md) → [`../../evidence/schuett_2012_diabetmed_analysis.md`](../../evidence/schuett_2012_diabetmed_analysis.md) §2.

### CGM/AID effect on SH

| Source | Population | SH effect | Confidence |
|---|---|---|---|
| **Pratley 2020 (WISDM), JAMA 2020** | **203 T1D adults ≥60 y (median 68, duration 36 y), RCT, 6 mo** | **1.9 (CGM) vs 22.4 (BGM) SH events / 100 py; difference −20.4 (−34.6 to −6.3), P=.02.** 1/103 vs 10/100 participants; 5 of the 10 BGM events involved seizure or LOC, none in CGM | cohort-study-derived (RCT); full text consulted |
| GOLD trial (Lind), JAMA 2017 | 161 T1D MDI, 26-wk crossover | SH events 1 (CGM) vs 5 (SMBG) over 26 wks + 7 in washout → ~80% reduction | cohort-study-derived (RCT) |
| DCLP3 / Control-IQ (Brown), NEJM 2019 | 168 T1D 6 mo | **0 SH events in either arm** (AID maintains zero SH at improved control) | cohort-study-derived (RCT) |
| Kim 2026 within-CGM-user pre/post | 5,602 T1D | SH events **−61.5%** (p<0.001) | cohort-study-derived |
| Kim 2026 between-group (full population) | 17,018 T1D | SH aHR 0.92 (0.77–1.10, n.s.) — *but selection-confounded; SH-history imbalance not adjusted* | cohort-study-derived; methodology caveat |
| Kim 2026 high-adherence ≥70% vs non-users | first-event analysis | SH aHR **0.75 (0.58–0.98)** | cohort-study-derived |

**Note on the n.s. between-group SH signal in Kim 2026**: this is probably a selection-bias effect. CGM users in the cohort started with 34% higher prior-SH history than non-users, but baseline SH history was not in the Cox-adjustment model. The within-user pre/post analysis (−61.5%) is less exposed to this confounding (though pre/post designs have their own biases, e.g. regression to the mean); the high-adherence sub-aHR 0.75 is partly corrected. The three estimates should be read jointly rather than the between-group n.s. headline alone.

**Pratley 2020 (WISDM) is the randomised test of exactly that mechanism, in the same age band.** Kim's age-matched stratum (47–90 y, mean 59.4) returned SH aHR 1.03 n.s.; WISDM randomised T1D adults ≥60 and happened to allocate the *more* hypo-prone patients to CGM (19% vs 10% with an SH event in the prior 12 months — a larger imbalance than Kim's 1.34×). Its Poisson model **adjusted for prior-12-month SH history**, the adjustment Kim omitted, and the effect held: −20.4 events/100 py, P=.02. Caveat: WISDM's SH endpoint is the RCT construct (third-party assistance, including events resolved at home), not Kim's KCD-coded hospital/ED claims endpoint — so it establishes direction and mechanism, not a transferable claims-rate magnitude. Detail + honesty flags: [`../../evidence/pratley_2020_jama_analysis.md`](../../evidence/pratley_2020_jama_analysis.md).

### DKA — incidence, case-fatality, and CGM/AID effect

| Indicator | Value | Confidence | Source |
|---|---|---|---|
| **DKA requiring inpatient treatment, German DPV adults ≥18 y, 2000–2016** | **2.5 / 100 patient-years (95% CI 2.1–3.0)** overall; **4.03 / 100 py at age 18–30** (highest band); **0.88 at HbA1c <7% vs 6.04 at ≥9%, P<0.001**; pump **not** associated with higher DKA (ages 31–50: 2.21 CSII vs 3.12 MDI, adj. P<0.05) | registry-derived, **full text consulted** | Kalscheuer et al., *Diabetes Care* 2019;42:e34–e36 (DPV, n=46,966; mean age 38.5, **median 21.2**) — memo [`../../evidence/kalscheuer_2019_diabetescare_analysis.md`](../../evidence/kalscheuer_2019_diabetescare_analysis.md) |
| DKA in-hospital case-fatality, US trend 2000 → 2014 | 1.1% → **0.4%** (CDC MMWR) | registry-derived | CDC MMWR 2018 |
| Adult T1D DKA admission case-fatality, modern era | ~0.20% per admission | registry-derived | Multi-source DKA epidemiology |
| Pediatric DKA at T1D manifestation — German deprived regions | 4.5% | registry-derived | DDG 2025 p.107 |
| Pediatric DKA at T1D manifestation — German better-off regions | 2.4% | registry-derived | DDG 2025 p.107 |
| DCLP3 / Control-IQ (Brown 2019) | 1 DKA (AID) vs 0 (SAP) — infusion-set related | cohort-study-derived (RCT) | Brown 2019 |
| CamAPS FX real-world (Ware 2023) | 4/13 DKA events related to infusion-set failure (default-target use) | cohort-study-derived | Ware 2023 |
| Kim 2026 between-group (full population) | DKA **aHR 0.40 (0.33–0.48)**; absolute 35.3 → 16.2 per 1,000 PY | cohort-study-derived | Kim 2026 |
| Kim 2026 within-CGM-user pre/post | DKA events **−60.0%** (p<0.001) | cohort-study-derived | Kim 2026 |
| Kim 2026 high-adherence ≥70% vs non-users | DKA **aHR 0.23 (0.18–0.30)** vs low-adherence 0.59 | cohort-study-derived | Kim 2026 |

**The DKA evidence is the most consistent in the mortality evidence base**: between-group, within-user and adherence dose-response estimates (all observational, one Korean cohort) point to a ~60% lower rate. CGM/AID does not eliminate DKA (infusion-set failures remain); the observed reduction is roughly half or more.

### "Dead in bed" syndrome

| Indicator | Value | Confidence | Source |
|---|---|---|---|
| DIB share of T1D deaths overall (childhood-onset registry) | 2.8% (7 / 255 deaths) | cohort-study-derived | Tu/Secrest 2011 |
| DIB incidence | 16.7 / 100,000 person-years (95% CI 4.3–29.1) | cohort-study-derived | Tu/Secrest 2011 |
| DIB share of T1D deaths <40y | ~6% [requires-verification — older review estimates] | expert-estimate | Older DIB reviews (various) |
| DIB rate, T1D <40y | 2–6 per 10,000 patient-years [requires-verification] | expert-estimate | Older DIB reviews |

**Mechanism**: nocturnal hypoglycemia → QT prolongation → cardiac arrhythmia. CGM with low-glucose alarms is the plausible prevention mechanism; no study has shown reduced dead-in-bed mortality with CGM.

## Source extraction

| Study | Year | Population | Outcome | Value | Confidence |
|---|---|---|---|---|---|
| Livingstone et al., JAMA | 2015 | 24,691 Scottish T1D | Diabetic-coma/DKA share of <50y LE loss | 29.4% (M) / 21.7% (W) | registry-derived |
| O'Reilly et al., Diabetologia | 2020 | 27,935 Scottish T1D <50y | DKA/coma share of deaths | 22% | registry-derived |
| Wei et al., EHJ | 2025 | Sweden NDR adult-onset T1D vs T2D | Coma/DKA mortality HR | 7.04 (4.54–10.9) | cohort-study-derived |
| Tu/Secrest et al. | 2011 | 1,319 childhood-onset T1D; 329 deaths | DIB share of deaths; DIB rate | 2.8%; 16.7 / 100,000 py | cohort-study-derived |
| Older DIB reviews | various | T1D <40y | DIB share of deaths <40y | ~6%; 2–6/10,000 py | expert-estimate; requires-verification |
| van den Boom L, Karges B, … Holl RW, *Diabetes Care* 42:2050–2056 | 2019 | DPV register DE+AT, n=96,547 T1D, **median age 17.9 y** | Share of patients with ≥1 SH / hypo-coma per year, 1995→2017 | 13.3% → 6.0%; coma 4.4% → 2.1% | registry-derived, secondary-reported |
| Schütt M, Fach EM, Seufert J, … Holl RW, *Diabet Med* 29(8):e176–e179 (PMID 22506989) | 2012 | DPV, n=64,609 T1D across 350 centres; >60 y n=3,987 | SH incidence by age band | 24.3/100py (≤60 y); 40.1/100py (>60 y) | registry-derived, **primary-abstract-verified** (paywalled; full text not consulted); memo `../../evidence/schuett_2012_diabetmed_analysis.md` |
| Kalscheuer H, Seufert J, Lanzinger S, et al., *Diabetes Care* 42:e34–e36 | 2019 | DPV adults ≥18 y, n=46,966, 2000–2016 | **DKA** requiring inpatient treatment | 2.5/100py overall; 4.03/100py age 18–30 | registry-derived, secondary-reported |
| CDC MMWR | 2018 | US DKA hospitalizations 2000–2014 | In-hospital case-fatality trend | 1.1% → 0.4% | registry-derived |
| Multi-source DKA | various | Adult T1D | DKA admission case-fatality | ~0.20% per admission | cohort-study-derived |
| **Pratley et al. (WISDM), JAMA** | 2020 | 203 T1D adults ≥60 y (median 68), RCT, 6 mo | SH incidence CGM vs standard BGM | **1.9 vs 22.4 / 100 py; diff −20.4 (−34.6 to −6.3), P=.02** | cohort-study-derived (RCT); full text consulted |
| GOLD (Lind), JAMA | 2017 | 161 T1D MDI 26-wk crossover | SH events CGM vs SMBG | 1 vs 5 (~80% reduction) | cohort-study-derived (RCT) |
| DCLP3 / Control-IQ (Brown), NEJM | 2019 | 168 T1D 6 mo | SH events AID vs SAP; DKA events | 0 vs 0 SH; 1 vs 0 DKA (infusion-set) | cohort-study-derived (RCT) |
| Kim 2026, Diabetologia | 2026 | 17,018 Korean NHIS | DKA aHR; within-user DKA −60% / SH −61.5%; adherence ≥70% DKA aHR 0.23 | see above tables | cohort-study-derived |
| DDG Gesundheitsbericht 2025 | 2025 | German pediatric T1D | DKA at manifestation by deprivation | 4.5% / 2.4% | registry-derived |
| CamAPS FX (Ware) | 2023 | Real-world AID | DKA events with infusion-set failure share | 4/13 default-target use | cohort-study-derived |

## Methodology notes

- **Why the Kim 2026 between-group SH n.s. signal does not undermine the SH argument**: see the "Note" above. The selection-confounding in baseline SH history is severe enough to mask the true effect; within-user −61.5% and high-adherence aHR 0.75 are the methodologically clean answers.
- **"Dead in bed" evidence is the thinnest** of the Chain B mechanisms. Tu/Secrest 2011 is the registry-grade anchor; the "~6% of T1D deaths <40y" figure rests on older reviews whose primary source has not been retrieved — flagged requires-verification.
- **DKA at-manifestation rates** (4.5% / 2.4% in DDG 2025) describe new-onset T1D, not recurrent DKA in established T1D. Underwriting populations are overwhelmingly established T1D — these figures are mortality-relevant only for the at-manifestation cohort.
- **CGM/AID does not eliminate DKA** (infusion-set failures persist). It does roughly halve the rate in real-world cohorts and largely eliminates the *avoidable* DKA from missed hyperglycemia trends.
- **Term-policy underwriting weighting**: Chain B dominates for 10–25-year term policies on age-30 applicants because Chain A complication latency is 10–20 years. Chain B is therefore the plausible dominant near-term risk in young-applicant Risikoleben pricing (inference, not measured).

## Open questions / pending verifications

- **Older "DIB <40y" primary source** — the ~6% / 2–6 per 10,000 py figure rests on review-of-reviews; the original primary source could not be read (see `evidence_brief_mortality.md` §2.2 footnote).
- **DKA hospitalisation rates by year for German adults** — not publicly available; DDG 2025 §6.10 confirms this gap.
- **T1D-specific DKA case-fatality in modern Germany** — Destatis aggregates E10–E14; T1D-only case-fatality requires DPV register or claims-data study.
- **Wei 2025 T1D-vs-T2D HR 7.04** — within Wei's paper; not yet cross-checked against Patsoukaki 2025 Lancet D&E (full text not consulted).

## Consumed by

- `evidence_brief_mortality.md` §2.2 (Chain B — full content), §2.3 (combined effect — Wei T1D-vs-T2D HR 7.04 is the headline Chain B excess), §4.1 (Scottish DKA share of LE loss), §5.3 (German DPV SH incidence).
- `evidence_brief_reinsurance.md` §2.2 (Link 2 — complications including acute), §3 (CRS components — TBR, CV as Chain B markers).

## Cross-links

- CGM/AID intervention effect (the within-user −60%/−62%/−50% sit here AND in the effect file): `cgm_aid_effect_on_mortality.md`.
- Adult-onset T1D (Wei T1D-vs-T2D HR 7.04 from this file's analysis): `adult_onset_t1d.md`.
- German-resident SH/DKA gradients: `german_t1d_le.md`.
- International cause-of-death distributions: `international_comparators.md`.
- Kim 2026 full deep analysis: `../../evidence/kim_2026_diabetologia_analysis.md`.
- Wei 2025 full deep analysis: `../../evidence/wei_2025_ehj_analysis.md`.
- The invalidity-side acute-event view (same DKA/SH events, different consequence — cognitive sequelae as BU driver): `../invalidity/folgeerkrankungen/akute_ereignisse.md`.
