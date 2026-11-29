# `knowledge/mortality/`

T1D-specific mortality evidence, organised by sub-topic. Consumed primarily by `evidence_brief_mortality.md` (the lead document of the dossier).

**Scope reminder**: T1D specifically. Generalisation beyond T1D requires explicit population qualifiers (the dossier distinguishes the T1D mortality evidence from the wider populations of people with diabetes and of CGM users).

**Relation to `evidence/`**: existing per-paper analyses in `evidence/` (e.g., `kim_2026_diabetologia_analysis.md`, `wei_2025_ehj_analysis.md`, `mortality_literature.md`, `mortality_public_data.md`) remain the source tier. The files here re-organise that material thematically and add headline-number summaries with confidence tags.

For the file template, see [`../ARCHITECTURE.md` §6.1](../ARCHITECTURE.md).

## File inventory

| File | Scope | Status |
|---|---|---|
| `german_t1d_le.md` | German T1D life-expectancy sources (DDG Gesundheitsbericht 2025; its ref [28] is Danish) | populated |
| `international_comparators.md` | Lind 2014 (NDR), Livingstone 2015 (Scotland), Huxley/Petrie 2016 (Sweden), Ruiz 2022 multicountry trends | populated |
| `adult_onset_t1d.md` | Wei 2025 EHJ — adult-onset T1D mortality predictors; 0/1/2/≥3 risk-factor HR ladder | populated |
| `cgm_aid_effect_on_mortality.md` | Kim 2026 Diabetologia aHR 0.38/0.44; DCCT/EDIC 2016 SMR 0.88 convergence; within-CGM-user GMI/CV → mortality aHR 1.82 | populated |
| `acute_mortality.md` | DKA + severe hypoglycemia + "dead in bed" (Chain B); CDC MMWR; Tu/Secrest 2011 | populated |

## Sourcing entry points

Existing evidence in `evidence/` covers most of the international and CGM/AID-effect material. Note on `german_t1d_le.md`: the DDG Gesundheitsbericht 2025 ref [28] is Carstensen et al. BMJ Open Diab Res Care 2021 (PMC7929801), a **Danish** study, so the −8.1/−8.2y age-25 LE figure is Danish, not German. A German T1D life-table is not available.
