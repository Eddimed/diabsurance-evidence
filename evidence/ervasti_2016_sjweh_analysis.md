# Ervasti et al. 2016 — Comorbidity as the driver of disability pension in diabetes (full-text analysis)

**Citation:** Ervasti J, Virtanen M, Lallukka T, Pentti J, Kjeldgård L, Mittendorfer-Rutz E, Tinghög P, Alexanderson K. *Contribution of comorbid conditions to the association between diabetes and disability pensions: a population-based nationwide cohort study.* Scand J Work Environ Health 2016;42(3):209–216. doi:10.5271/sjweh.3556 · PMID 26928337.

**Verification status:** ✅ **verified against full text** (Open Access CC BY 4.0; DiVA `diva2:1861054`). All figures below are read from the full text.

**Register in dossier:** BU / invalidity side. This is the main external anchor for **Link 3 (complications → disability incidence)** in `../evidence_brief_reinsurance.md` §2.3, and for the comorbidity-gradient anchors in `../knowledge/invalidity/bu_ursachen/` (psychisch, muskuloskelett, herz_kreislauf) and the crosswalk.

---

## TL;DR

In a nationwide Swedish register cohort, diabetes carried a **2.30× sociodemographic-adjusted** risk of all-cause disability pension (DP), but **41% of that excess is attributable to comorbid conditions** — after adjusting for them the HR falls to **1.63 (1.47–1.80)**. The absolute-incidence spread is the headline for the dossier: **diabetes without comorbidity = 9.5/1,000 person-years, versus 36.5 with >1 comorbidity** (and 5.8 in the diabetes-free population). The comorbidity-free diabetic sits near the bottom of a ~4× incidence range (9.5 vs 36.5). **Scope caveat: predominantly T2D, no glycemic-control data — it establishes the comorbidity mechanism, not a T1D- or CGM-specific effect.**

---

## Cohort & design

| Item | Value |
|---|---|
| Source | Insurance Medicine All-Sweden (IMAS) database; nationwide Swedish registers linked by personal identity number |
| Diabetes cohort | N=14,198 — **newly diagnosed** diabetes in 2006, alive/resident 2007, not on DP at 2006/2007 turn |
| Comparator | N=39,204 — 1% random population sample, no diabetes indication 2003–2010 |
| Age | 25–59 at baseline (31 Dec 2005); max 64 at end of follow-up (Swedish retirement age 65). Mean age: diabetes 48.5, no-diabetes 42.0 |
| Follow-up | 2007–2010; mean 46 mo (diabetes) / 48 mo (no diabetes) |
| Diabetes identification | ATC A10 medication **or** ICD-10 E10–E14. Composition: 7% insulin+oral, **11% insulin-only, 67% oral-only, 15% diagnosis-only** → predominantly T2D |
| Outcome | Disability pension (Erwerbsminderungsrente-equivalent), all-cause + cause-specific: mental F00–99, musculoskeletal M00–99, circulatory I00–99 |
| Comorbid covariates (time-dependent) | depression, other psychiatric, CVD, hypertension, musculoskeletal — from medication purchases + in/out-patient records |
| Model | Competing-risks Cox (death as competing event); comorbidities as time-dependent covariates |
| Deaths during FU | 3.4% (diabetes) vs 0.8% (no diabetes) |

---

## Key results

### Absolute incidence — all-cause DP (per 1,000 person-years)

| Group | IR |
|---|---|
| No diabetes | 5.8 |
| Diabetes, no comorbidity | **9.5** |
| + CVD | 15.0 |
| + hypertension | 19.8 |
| + other psychiatric | 19.9 |
| + depression | 23.6 |
| + musculoskeletal | 30.6 |
| + **>1 comorbidity** | **36.5** |

4-year cumulative DP: **4%** (diabetes, no comorbidity) → 6–14% (with comorbidity) → **2%** (no diabetes).

### All-cause DP hazard ratios (competing-risks Cox)

| Model | Diabetes HR (95% CI) | Attenuation vs crude |
|---|---|---|
| Model 1 — crude | **3.11 (2.84–3.40)** | — |
| Model 2 — + sociodemographic | **2.30 (2.09–2.54)** | −26% |
| Model 3 — + comorbid conditions | **1.63 (1.47–1.80)** | −57% total (−41% vs Model 2) |

Comorbidity HRs in Model 3: **depression 2.93 (2.63–3.27)** and **other mental 2.04 (1.83–2.28)** are *larger* DP risk factors than diabetes itself; musculoskeletal 1.73, hypertension 1.50, CVD 1.35.

### Cause-specific DP — diabetes HR (sociodemographic-adjusted → fully adjusted)

| DP cause | Sociodemog-adj HR | Fully-adj HR | Read |
|---|---|---|---|
| Mental (F00–99) | 2.02 (1.70–2.41) | **1.17 (0.98–1.40) — n.s.** | Diabetes is **not** an independent driver of mental-disorder DP once mental comorbidity is controlled |
| Musculoskeletal (M00–99) | 1.59 (1.32–1.94) | **1.37 (1.12–1.67)** | Diabetes remains an independent RF (−65% attenuation) |
| Circulatory (I00–99) | 5.99 (4.25–8.44) | **3.30 (2.30–4.72)** | Strongest independent diabetes effect (−48% attenuation) |

Cause-specific comorbidity onset was ~2× more common in diabetes over 4 y: mental 4.7 vs 2.1, musculoskeletal 3.6 vs 1.5, circulatory 2.8 vs 0.5 (% of cohort).

---

## Why it matters for the dossier

1. **BU Link-3 backbone.** The 9.5 → 36.5 incidence spread is the cleanest published demonstration that diabetes DP risk is *comorbidity-graded*, not flat. The comorbidity-free subgroup sits near 9.5 (≈1.6× the diabetes-free 5.8), not at the 36.5 top. This is the empirical form of the argument that a complication- and comorbidity-aware score could stratify BU risk in diabetes (comorbidity here is not glycaemic control; no CGM or HbA1c data).
2. **Corroborates the German BU-cause structure.** Mental disorders are the strongest DP predictor overall, yet diabetes is **not** an independent driver of *mental-disorder* DP after adjustment (HR 1.17, n.s.) — consistent with the German picture (psychisch = #1 Leistungsauslöser, largely background-driven; see `../knowledge/actuarial/reinsurer_methodologies.md`). Diabetes' independent contribution is concentrated in the **circulatory** (HR 3.30) and **musculoskeletal** (HR 1.37) causes — exactly the diabetes-complication pathways.
3. **Supports the inferential-route calibration.** Combined with upstream German complication-trajectory data (DPV/DDZ) and the GDV BU baseline, the Ervasti comorbidity gradient lets a T1D-by-band BU-incidence estimate be *inferred* in the absence of direct FDZ×DRV linkage (`../evidence_brief_reinsurance.md` §2.4; design in `../research_proposal_cgm_bu_gkv.md`).

## Scope caveats (must travel with every citation)

- **Predominantly T2D**, not T1D: only ~18% on insulin, no diabetes-type split. Cite with a population qualifier ("in a predominantly T2D Swedish cohort").
- **No glycemic-control / severity data** — the authors flag this explicitly. The paper carries **no** HbA1c/CGM/TIR signal; it supports the *comorbidity mechanism*, not biomarker resolution directly.
- **Detection bias**: diabetics have more healthcare contact → more comorbidity diagnosed → the comorbidity contribution may be *over*estimated. No causal inference possible.
- Misses undiagnosed / lifestyle-only diabetes and cannot resolve neuropathy/retinopathy complications. Sweden 2006–2010; publicly funded (Academy of Finland, Swedish Research Council), no industry funding.

## Citation note

The incidence figures 23.6 / 30.6 / 36.5 are Ervasti Table 2 numbers (PMID 26928337); PMC4646666 is Virtanen 2015, not Ervasti. The "2.30 (2.09–2.54)" figure is the **sociodemographic-adjusted HR**, not a raw IRR.

## Consumed by

- `../evidence_brief_reinsurance.md` §2.3 (Link 3), §2.4 (data-availability / inferential route), Appendix.
- `../knowledge/invalidity/bu_ursachen/`: psychisch.md, muskuloskelett.md, herz_kreislauf.md (cause-specific HRs); crosswalk/from_bu_to_complication.md.
- `literature_data.md` (source-extraction row).
