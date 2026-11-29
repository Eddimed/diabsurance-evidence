# `knowledge/invalidity/bu_ursachen/` — Axis B

BU-Hauptursachen view of the invalidity evidence. One file per GDV/DAV-standard BU claim-cause bucket. Each file holds the bucket's baseline incidence (general population), the T1D-attributable fraction (literature-derived where direct; inferred where indirect), and the mechanisms by which T1D pathways feed into the bucket.

For the file template see [`../../ARCHITECTURE.md` §6.3](../../ARCHITECTURE.md). For the two-axis design rationale see [`../README.md`](../README.md). For the crosswalk-to-Axis-A discipline see [`../crosswalk/README.md`](../crosswalk/README.md).

## File inventory

| File | Hauptursache bucket | GDV/DAV ICD coverage | Status |
|---|---|---|---|
| `krebs.md` | Krebs / bösartige Neubildungen | C00–C97 (+ select D-codes) | populated (working draft v1.0, 2026-11-29); baseline share from GDV / M&M / F&B (see table below); T1D-attributable fraction inferential |
| `psychisch.md` | Psychische Erkrankungen — depression, anxiety, burnout, eating disorders | F00–F99 | populated (working draft v1.0, 2026-11-29); baseline share from GDV / M&M / F&B (see table below); T1D-attributable fraction inferential |
| `nervensystem.md` | Erkrankungen des Nervensystems und der Sinnesorgane (incl. Augen) | G00–G99, H00–H59 | populated (working draft v1.0, 2026-11-29); baseline share from GDV / M&M / F&B (see table below); T1D-attributable fraction inferential |
| `herz_kreislauf.md` | Herz-Kreislauf-Erkrankungen | I00–I99 | populated (working draft v1.0, 2026-11-29); baseline share from GDV / M&M / F&B (see table below); T1D-attributable fraction inferential |
| `muskuloskelett.md` | Erkrankungen des Skelett- und Bewegungsapparates | M00–M99 | populated (working draft v1.0, 2026-11-29); baseline share from GDV / M&M / F&B (see table below); T1D-attributable fraction inferential |
| `unfaelle.md` | Unfälle und sonstige äußere Ursachen | S00–T98, V01–Y98 | populated (working draft v1.0, 2026-11-29); baseline share from GDV / M&M / F&B (see table below); T1D-attributable fraction inferential |
| `uebrige.md` | Übrige — endocrine (incl. diabetes itself as claim-cause), respiratory, GI, GU, dermatology, etc. | residual buckets (E, J, K, L, N …) | populated (working draft v1.0, 2026-11-29); baseline share from GDV / M&M / F&B (see table below); T1D-attributable fraction inferential |

> **Source-split note:** the per-Hauptursache *share* is a **GDV** quantity, not a DAV one. The DAV-Hinweis BU-RGen 2021 was read in full and is **confirmed aggregate-only** (four decrements: incidence / active-mortality / reactivation / disabled-life-mortality — *not* cause-stratified). So DAV supplies the aggregate BU denominator the Hauptursachen partition; the bucket shares come from the GDV/M&M/F&B splits below. **GDV figures verified at the primary source** (gdv.de "5 Fakten zur BU", 2024): the GDV publishes **only the coarse 5-category 2024 aggregate** (Psyche+Nervensystem bundled 38 %, Krebs 19 %, Bewegungsapparat 16 %, Unfälle 8 %, Rest 19 %; 44 % coverage) — **there is no standalone granular public GDV dataset**, so GDV cannot resolve the pure-Psyche-vs-Nervensystem or a clean Herz-Kreislauf figure; those stay F&B-sourced / inferred, pending the DPV × DRV route. See `../../actuarial/dav_bu_tables.md` for the integrated DAV content.

## What the DAV-Hinweis contributed to this strand

Reading the DAV-Hinweis BU-RGen 2021 in full reached the Axis-B strand at the **aggregate / cross-cutting** level only — it did *not* fill any per-bucket baseline. Two things it did contribute:

1. **The aggregate BU denominator** — DAV 2021 I is the population-aggregate four-decrement table the Hauptursachen shares partition. Full detail in `../../actuarial/dav_bu_tables.md`.
2. **A cross-cutting finding relevant to every bucket**: under DAV 2021 I vs the old DAV 1997 I, **disability annuity present values for young-onset disability rose +80% to +126%** (e.g. invalidisation age 15, end-age 65: men +96%, women +126%) — the disabled now stay disabled / live longer as disabled. This raises the cost of *every* young-onset BU claim regardless of cause, which raises the value of correctly identifying low-disability-risk young T1D applicants. It is recorded once here rather than repeated in all seven bucket files.

## Hauptursachen baseline — multi-source comparison

Three reputable German sources publish BU claim-cause (Hauptursachen) splits. They are integrated **side by side** because their groupings and reference years differ — and the differences are themselves informative (above all the psyche-vs-nervous-system boundary).

One row per Hauptursache; **where a source bundles two buckets, its column shows the combined % once (marked `↓ combined`) and the partner row points back with `↑ within`** — so each source column's merges are explicit.

| Hauptursache (ICD) | GDV 2024¹ | M&M 2023² | F&B 2020³ | Source of record |
|---|---|---|---|---|
| **Psychisch** (F) | **38 %** ↓ combined *(F + G/H)* | **34.5 %** ↓ combined *(F + G/H)* | **26.64 %** | F&B (only clean pure-F) |
| **Nervensystem + Sinnesorgane** (G, H) | ↑ within the 38 % | ↑ within the 34.5 % | *(within Sonstige)* | **inferred ≈ 8–11 pp** (F+G+H − F); the H-half = diabetic eye disease → blindness (H35/H54), a strong CGM lever (DCCT retinopathy −76 %) |
| **Muskuloskelett** (M) | 16 % | 20.05 % | 23.76 % | range 16–24 % |
| **Krebs** (C) | 19 % | 17.35 % | 19.11 % | consensus ~17–19 % (firmest) |
| **Herz-Kreislauf** (I) | **19 %** ↓ combined *(residual, + Übrige)*⁴ | n/a | **7.22 %** | F&B (only clean I) |
| **Übrige / Sonstige** | ↑ within the 19 %⁴ | n/a | 16.95 % | F&B Sonstige |
| **Unfälle** (S/T/V–Y) | 8 % | ~10 % (under-40) | ~6.3 % | 6–8 % (higher in young) |

¹ GDV member survey, ~44% market coverage, 2024 reference — **survey-derived**; **verified at primary source** (gdv.de „5 Fakten zur BU"). Coarse 5-category only (Psyche+Nervensystem bundled) — no granular public GDV dataset exists.
² MORGEN & MORGEN Rating BU 2023 (2021 business data; >1M data points) — **industry-rating-derived**.
³ Franke und Bornberg BU-Leistungspraxisstudie 2020 (2018 data; 21,722 new claims; 5 named insurers; 3.90M insured) — **cohort-study-derived**; oldest of the three.
⁴ GDV residual by subtraction (100 − 38 − 19 − 16 − 8); includes Herz-Kreislauf + Sonstige, since neither is broken out separately.

**Commonalities:**
- Same rank order in all three: Psychisch #1, then Muskuloskelett and Krebs neck-and-neck, then Herz-Kreislauf / Unfälle / Sonstige.
- **Krebs is the most stable figure across all three (~17–19%)** — the firmest single number in the table.
- Unfälle small and consistent (~6–8%), elevated in younger claimants (M&M ~10% under-40).

**Conflicts — mostly definitional, not real disagreement:**
- **The large Psychisch spread (26.6% → 38%) is a grouping artefact, not a data conflict.** F&B isolates *psychische Erkrankungen* (F-codes) at 26.64%; GDV and M&M bundle psyche **with nervous-system disease** (F+G) at 34.5–38%. The ~8–11 pp gap approximates the Nervensystem contribution — which is how `nervensystem.md` gets an *inferred* standalone magnitude (no source publishes a clean F-vs-G split).
- **Herz-Kreislauf is published cleanly only by F&B (7.22%)** — GDV folds it into the residual; M&M's summary omits it. F&B is therefore the source of record for `herz_kreislauf.md`.
- **Muskuloskelett spread (16–24%)** is partly reference-year (F&B 2018 → GDV 2024) and partly sample; treat as a range, not a point.
- **Reference years differ** (F&B 2018 ← oldest, most granular; M&M 2021; GDV 2024 ← newest, coarsest). GDV is the most current but the coarsest grouping; F&B the most granular but the oldest data.

All three are **industry-channel** sources per `../../ARCHITECTURE.md` §7.1 — citable, but none is registry-grade census data. The per-bucket figures below feed each Axis-B file's "Baseline incidence" section; the T1D-*attributable fraction* within each bucket is a separate, mostly-inferential quantity (see each file).

## Sourcing entry points

- **GDV BU-Markt statistics** Hauptursachen split retrieved (GDV "5 Fakten zur BU" page, 2024); see comparison table above. The interactive version on the GDV "Häufigste Ursachen" page was not usable; the prose "Fakten" page carries the numbers.
- **MORGEN & MORGEN** Rating BU + **Franke und Bornberg** BU-Leistungspraxisstudie retrieved — the granular cross-checks alongside GDV.
- **DAV-Hinweis BU-RGen 2021** retrieved and integrated → `../../actuarial/dav_bu_tables.md` (aggregate four-decrement table; *not* cause-stratified — see source-split note above).
- **DAV "Europas Plan gegen den Krebs — Auswirkungen auf die Lebensversicherung"** (`aktuar.de` event-detail page; not retrieved) — would be the primary input for `krebs.md`.
- Scandinavian/US work-disability comorbidity stratifications (the Ervasti et al. 2015/2016, Kivimäki 2007, Von Korff 2005 corroborator cluster — all predominantly T2D) for inferring T1D-attributable fractions where direct German data is unmaterialised — see `evidence_brief_reinsurance.md` §2.3 for the inferential-route discussion.
