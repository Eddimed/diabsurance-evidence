# CGM metric correlations & collinearity — what carries *independent* information

**Purpose.** CGM produces a dozen glycaemic metrics (TIR, TAR, TBR, mean glucose, GMI, CV, GRI, HbA1c…), but they are **not independent** — most are transforms or near-duplicates of two underlying signals. A score that combines biomarkers by *summing or co-loading correlated metrics double-counts one signal* and mis-weights it. This file collects the correlation/collinearity structure recorded across the dossier so that composite construction can weight by *information*, not by *metric count*. It is the third methodological reference alongside `ratio_reference.md` (which population each ratio compares) and `study_durations.md` (what each follow-up window can detect).

**The one-sentence rule:** almost all routine CGM metrics collapse onto **two axes** — a *chronic / mean-hyperglycaemia* axis and an *acute / hypoglycaemia-variability* axis — plus HbA1c, which overlaps but carries *some* distinct information. Load one representative per axis; do not co-load near-duplicates.

## The two independent-information axes

| Axis | Members (highly intercorrelated within) | What it captures | Representative for a composite |
|---|---|---|---|
| **Chronic / mean-hyperglycaemia** | **TIR, TAR, mean glucose, GMI** (and HbA1c, partly) | average exposure → microvascular / chronic risk | GMI or TIR (one, not all) |
| **Acute / hypoglycaemia-variability** | **TBR (VLow + Low), CV** — and **GRI** collapses hypo+hyper excursions | dangerous lows / instability → acute-event & mortality risk | GRI (or TBR+CV, but not GRI *and* CV) |

## Collinearity ledger (values in the dossier)

| Metric pair / relation | Correlation / structure | Source |
|---|---|---|
| **TIR ↔ TAR ↔ TITR** | mutually correlated **≥0.97** — one collinear glucose-exposure signal, not three | Shah/Beck 2024 (`cgm_complication_effect_synthesis.md` §retinopathy) |
| **TITR ↔ TIR** | r_s = **0.88** | Cai 2025 (`cai_2025_dom_analysis.md`) |
| **TIR ↔ VHigh (>250)** | r = **−0.91** (so TIR redundant in the GRI, dropped) | Klonoff 2022 Fig 1 (`klonoff_2022_jdst_analysis.md`) |
| **GMI ↔ mean glucose** | **≈ 1 by construction** — GMI is a linear transform of mean glucose (CGM's estimated HbA1c) | glossary; Battelino 2019 |
| **TITR ↔ HbA1c** | r_s = **−0.46** — moderate, so HbA1c and CGM-time metrics are *not* interchangeable | Cai 2025 |
| **CV (variability)** | sits in the **hypoglycaemia cluster** (VIF **13.7** → redundant *within* that cluster); drives the low excursions | Klonoff 2022 Fig 1 |
| **CV ↔ GRI** | CV becomes **non-significant when co-modelled with GRI (p = 0.09)** — GRI already embeds the variability/hypo signal | Okuno 2025 (`okuno_2025_dc_analysis.md`; `crs_calibration.md` §4.1) |
| **7-metric AGP matrix** (VLow, Low, CV, VHigh, High, TIR, mean glucose) | PCA → **two clusters**: hypo (VLow, Low, CV) + hyper (VHigh, High, TIR, mean glucose) | Klonoff 2022 **Fig 1** (see the paper: DOI 10.1177/19322968221085273, PMC10563532) |

The Klonoff **GRI** is the worked example of collinearity-aware combination: it discards TIR, mean glucose and CV as redundant and keeps only the four excursion times, weighted `3.0·VLow + 2.4·Low + 1.6·VHigh + 0.8·High` — two components, not seven metrics.

## Rules for composite construction (CGM Risk Score, CRS)

1. **One representative per axis.** TIR / TAR / mean glucose / GMI are ~one signal (r ≥ 0.88–0.97) — pick **one** (GMI or TIR) for the chronic axis; loading several does not add information, it inflates that axis's weight.
2. **Do not co-load CV *and* GRI as independent.** GRI embeds variability (Okuno: CV n.s. given GRI). Use GRI **or** TBR+CV, not GRI **and** CV.
3. **HbA1c is *not* redundant with the CGM metrics.** TITR–HbA1c is only r_s ≈ −0.46, and the "beyond-HbA1c" findings (De Meulemeester 2024, Cai 2025 (**T2D**), Okuno 2025 (mixed population), Kim 2026) show CGM-time metrics surviving HbA1c adjustment for some endpoints (not nephropathy or neuropathy; see `cgm_complication_effect_synthesis.md`). HbA1c and a CGM metric can both enter — they carry partly distinct information.
4. **A two-axis score is the collinearity-respecting design** (`crs_calibration.md` §4-item-5 / §4.2): a chronic axis (GMI/TIR-TITR — De Meulemeester, Cai) + an acute axis (GRI, or TBR+CV — Klonoff, Kim). It maps the ~dozen metrics onto the *two* underlying signals, which avoids double-counting by construction (a design proposal, not a validated model).
5. **Interpretation caveat carries into thresholds.** Because TIR/TAR/MG move together, a band cutpoint on one implies the others — do not treat "off on 3 of 4 chronic metrics" as 3 independent strikes.

## Consumed by

- `../knowledge/actuarial/crs_calibration.md` §4-item-5 (GRI axis) + §4.2 (biomarker set) — the composite-construction rules this file backs.
- `klonoff_2022_jdst_analysis.md` (the source correlation matrix + GRI derivation).
- `ratio_reference.md` (denominators), `study_durations.md` (durations) — the sibling methodology references.

## Cross-links

- Source figure: Klonoff 2022 Fig 1, in the paper (DOI 10.1177/19322968221085273).
- Beyond-HbA1c evidence (why HbA1c ≠ CGM metrics): `de_meulemeester_2024_diabetologia_analysis.md`, `cai_2025_dom_analysis.md`, `okuno_2025_dc_analysis.md`.
