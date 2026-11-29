# Psychische Erkrankungen — Axis B

The single largest BU-Hauptursache bucket in the German market. Disproportionately important for the dossier because (a) T1D adults have elevated depression / Diabetes-Distress prevalence and (b) any T1D-attributable fraction within Psychisch claims feeds directly into the largest claim-share bucket.

## Bucket definition

| Item | Detail |
|---|---|
| GDV/DAV Hauptursache | Psychische Erkrankungen |
| ICD coverage | F00–F99 (mental and behavioural disorders) |
| Typical claim presentations | Depression (F32–F33); anxiety (F40–F41); stress / adjustment (F43); somatoform (F45); burnout (Z73.0 as adjunct) |
| Primary diagnosis vs. secondary | German BU contracts typically respond to primary medical determination; the F-code primacy issue is a matter of case law [not verified here] |

Bucket definition mirrors the GDV BU-Markt and DAV-BU-RGen 2021 grouping conventions.

## Baseline incidence (general population)

| Indicator | Value | Confidence | Source |
|---|---|---|---|
| Share of all BU-claims (German market) | **Largest single bucket.** F&B 2020 **26.64%** (pure psyche, F-codes — the only clean figure); GDV 2024 38% & M&M 2023 34.5% both bundle psyche+Nervensystem. F&B 26.64% is the clean pure-psyche figure. F&B also: 35.95% of BU *applications* are psychiatric (recognised below average). | F&B cohort-study-derived; GDV survey; M&M rating | F&B / GDV / M&M — see [README](README.md) |
| Munich Re corroboration (independent reinsurer source) | Munich Re's public medical-risk-research page states psychiatric disorders are the **#1 BU *Leistungsauslöser***, with **~30% of German BU *Anträge*** psychiatric — consistent with F&B's pure-psyche 26.64% once the application-vs-recognition gap is allowed | industry-channel (Munich Re, read 2026-05-28) | Munich Re *Medizinische Risikoforschung*; see `../../actuarial/reinsurer_methodologies.md` |
| Age distribution of psychisch BU claims | weighted toward 30–50 range | expert-estimate; requires-verification | DAV publications |
| Share growth trend (multi-decade) | rising secular trend; psychisch share has grown over the past 2 decades while orthopaedic-pattern claims have receded | expert-estimate; requires-verification | DAV/GDV trend publications |

The qualitative ordering (Psychisch as largest) is widely-cited industry consensus. The DAV-Hinweis BU-RGen 2021 is aggregate-only (not cause-stratified), so age curves and trend coefficients by cause are not available from it.

## T1D-attributable fraction

**Inferred**, not directly measured in German public data — the data-availability gap discussed in `evidence_brief_reinsurance.md` §2.3 applies. Components of the inference:

| Component | Value | Confidence | Source |
|---|---|---|---|
| Depression prevalence T1D vs general | OR 2–3× | cohort-study-derived; international | classical literature (see `../folgeerkrankungen/mental_health.md`) |
| Diabetes-Distress in T1D | ~30–40% clinically elevated | expert-estimate; requires-verification | DDG-Praxisempfehlung + DAWN/DAWN2 |
| Diabulimia in young female T1D | substantial; precise prevalence range varies | expert-estimate; requires-verification | classical literature |
| Ervasti comorbidity stratification | diabetes + depression → 23.6/1,000 PY disability-pension incidence vs 9.5 for diabetes-alone | cohort-study-derived; **full text consulted, verified** | Ervasti et al., Scand J Work Environ Health 2016 |

The Ervasti +depression incidence (23.6/1,000 PY) is the cleanest existing anchor — diabetes-with-depression has ~2.5× the disability-pension rate of diabetes alone, in the Swedish cohort. Direct T1D-specific German numbers would require a linkage of DPV/GKV diabetes data to Deutsche Rentenversicherung disability data (FDZ Gesundheit; see `../../../research_proposal_cgm_bu_gkv.md`).

**Important full-text nuance (`../../../evidence/ervasti_2016_sjweh_analysis.md`):** in cause-specific analysis, diabetes is **not** an independent driver of *mental-disorder* disability pension once mental comorbidity is controlled (fully-adjusted HR 1.17, 95% CI 0.98–1.40, n.s.) — whereas depression itself is the single strongest all-cause DP predictor (HR 2.93). This *supports* the framing that the Psychisch bucket is background-/comorbidity-driven rather than a T1D-specific mechanism: the diabetes contribution to psychiatric BU runs through comorbid depression, not through diabetes per se. Consistent with the German picture (psychisch = #1 Leistungsauslöser) and Munich Re's public statement (`../../actuarial/reinsurer_methodologies.md`).

**Corroborating cohort cluster (Ervasti-2016 refs 6–8; all predominantly T2D):** the depression-as-independent-disability-driver signal recurs across three work-disability cohorts. **Von Korff 2005** (US HMO, N=1,642): depression predicts all three work-disability forms, and combined with ≥3 diabetes complications yields **>50% unemployment**, with ~half of the work-disabled meeting depression criteria; obesity/sedentary do *not* predict disability. **Kivimäki 2007** (Finnish Public Sector, N=638 diabetic): **55% of the diabetes sickness-absence excess is carried by non-CV comorbidity** (depression foremost), only 7% by CV. Both reinforce that mental-health comorbidity is a *distinct* BU/work-incapacity axis rather than a downstream of diabetes complications — the axis a complication-only underwriting gate would miss. Scope: predominantly-T2D, short-term work-disability/sickness-absence outcomes (not BU); Von Korff/Kivimäki abstract-level. See `../../../evidence/literature_data.md`.

## Mechanisms (T1D → Psychisch bucket)

1. **Diabetes-Distress** — chronic self-management burden; treatment fatigue.
2. **Depression** — bidirectional T1D-↔-depression; mechanism partly biological (chronic inflammation, glucose-mood interaction), partly psychosocial.
3. **Anxiety / hypoglycemia-fear** — fear-of-hypoglycemia is an established post-SH psychological sequela; CGM low-glucose alarms typically reduce it.
4. **Eating disorders** (diabulimia) — T1D-specific; intentional insulin omission for weight control; substantial co-morbidity and mortality.
5. **PTSD-style sequelae of severe acute events** (SH-induced loss-of-consciousness, DKA hospitalization).
6. **Burnout from treatment burden** — diagnosed under Z73.0 in German practice but typically with concurrent F-code.

## CGM / AID modifier

| Mechanism | Effect direction | Confidence |
|---|---|---|
| Reduction in acute-event burden → reduced hypoglycemia-fear → reduced anxiety | reducing | expert-estimate (DDG society endorsement); RCT-PRO arm signals (DCLP3, CamAPS FX) |
| Reduced treatment-burden / increased autonomy → reduced Diabetes-Distress | reducing | DDG Gesundheitsbericht 2025 p.77 explicit statement |
| Increased data-burden / alarm-fatigue → potential increase in distress (some subgroups) | competing increase | qualitative; under-quantified in literature |
| Net effect on Psychisch BU-incidence in T1D | **directionally reducing**, magnitude uncertain | inferential |

The net CGM/AID-effect on Psychisch BU-incidence is the **weakest** modifier estimate in the entire crosswalk — no quantitative number should be claimed here. Directionally favourable; quantitatively requires future research.

## Crosswalk attribution (from Axis A)

Feeders from Axis-A:

| Axis-A complication | Attribution to Psychisch | Confidence |
|---|---|---|
| **Mental Health** (`../folgeerkrankungen/mental_health.md`) | **Dominant feeder** — depression/anxiety/eating disorders | inferential; cell-value pending shared-attribution-table population |
| Akute Ereignisse (`../folgeerkrankungen/akute_ereignisse.md`) | Secondary — SH-induced PTSD/anxiety; DKA-recurrence stress | inferential |
| Neuropathie (`../folgeerkrankungen/neuropathie.md`) | Secondary — chronic-pain → depression pathway | inferential |
| DFS (`../folgeerkrankungen/dfs.md`) | Minor — recurrent-ulceration → chronic-pain + body-image → depression | inferential |

The Mental-Health × Psychisch cell is the **single highest-priority crosswalk cell** in the entire shared attribution table — it sits at the intersection of the largest Axis-B bucket and the most-attributable Axis-A complication. Until populated with sourced numbers, the BU-incidence inference for the largest claim bucket is the weakest link in the inferential chain.

## Source extraction

| Source | Year | Provides | Confidence | Status |
|---|---|---|---|---|
| **DAV-Hinweis BU-RGen 2021** | 2022 | Aggregate BU incidence (not cause-stratified) | see `../../actuarial/dav_bu_tables.md` | full text consulted (`aktuar.de/content/PDF/Fachwissen/2022-01-26_DAV-Hinweis-BU-RGen-2021.pdf`) |
| **GDV BU-Markt-Statistik** | 2024 | Psyche + Nervensystem bundled 38 % | verified | GDV "5 Fakten zur BU"; no age or trend breakdown published |
| Ervasti et al., Scand J Work Environ Health | 2016 | Diabetes + depression DP incidence 23.6/1,000 PY; diabetes not independent RF for mental-disorder DP (fully-adj HR 1.17, n.s.) | cohort-study-derived; **full text consulted, verified** | PubMed 26928337 → `../../../evidence/ervasti_2016_sjweh_analysis.md` |
| DDG-Praxisempfehlung Psychosoziales und Diabetes | annual | Clinical foundations | not retrieved | DDG-Leitlinien-Index |
| AWMF S3-Leitlinie Psychosoziales und Diabetes mellitus | multi-year | Treatment standards | not retrieved | AWMF |
| DAV "Europas Plan gegen den Krebs — Auswirkungen auf die Lebensversicherung" | (event) | Adjacent — bucket-trend modelling methodology | not retrieved | `aktuar.de` event-detail page |

## Open questions / pending verifications

- **Cause-specific baselines** — DAV 2021 is aggregate-only and GDV publishes only a coarse 5-category split; age distribution and trend curves by cause are not publicly available.
- **T1D-specific Psychisch-bucket BU-claim rate** — direct German data not available; an FDZ Gesundheit + DRV linkage (see `../../../research_proposal_cgm_bu_gkv.md`) would be the public-data route.
- **CGM/AID net-effect quantification on Psychisch BU-incidence** — research gap; any statement should be qualitative pending direct evidence.
- **The shared attribution table cell (Mental Health × Psychisch)** — highest-priority single cell.

## Consumed by

- `evidence_brief_reinsurance.md` §2.3 (Link 3 — disability incidence; the Psychisch bucket is the dominant claim source)
- `../crosswalk/from_complication_to_bu.md` walk (Mental Health → Psychisch row).
- `../crosswalk/from_bu_to_complication.md` walk (Psychisch column → upstream-complications breakdown).

## Cross-links

- Primary Axis-A feeder: `../folgeerkrankungen/mental_health.md`.
- Secondary feeders: `../folgeerkrankungen/akute_ereignisse.md`, `../folgeerkrankungen/neuropathie.md`.
- Crosswalk methodology: `../crosswalk/README.md`.
- Actuarial DAV-BU-table substrate: `../../actuarial/dav_bu_tables.md`.
