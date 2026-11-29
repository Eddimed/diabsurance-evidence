# Krebs / bösartige Neubildungen — Axis B

Cancer is a substantial and growing share of BU claims. The DDG Gesundheitsbericht 2025 notes that cardiovascular mortality in diabetes has declined and cancer now accounts for a larger share of deaths than vascular disease in diabetes generally — a structural shift that propagates to the BU-claim composition.

## Bucket definition

| Item | Detail |
|---|---|
| GDV/DAV Hauptursache | Krebs / bösartige Neubildungen |
| ICD coverage | C00–C97 (malignant neoplasms); selected D-codes (in-situ, uncertain-behaviour) |
| Typical claim presentations | Breast (C50); colorectal (C18–C21); lung (C33–C34); haematological (C81–C96); other |

## Baseline incidence (general population)

| Indicator | Value | Confidence | Source |
|---|---|---|---|
| Share of all BU-claims (German market) | **~17–19%** — the most stable figure across sources (GDV 2024 19%; M&M 2023 17.35%; F&B 2020 19.11%) | tight cross-source consensus (survey / rating / cohort) | GDV / M&M / F&B — see [README](README.md) |
| Age distribution | weighted toward 50+ | expert-estimate | DAV publications |
| Trend | rising share over past 2 decades alongside Psychisch | expert-estimate; requires-verification | DAV/GDV |
| **DAV "Europas Plan gegen den Krebs — Auswirkungen auf die Lebensversicherung"** | adjacent — bucket-trend modelling methodology for Lebensversicherung; extends to BU implications | not retrieved | `aktuar.de` event-detail page |

The DAV cancer-specific Lebensversicherung publication is the most directly relevant industry source — its methodology should map onto the BU-side bucket-trend modelling.

## T1D-attributable fraction

Cancer in T1D has a **mixed and incompletely-mapped** relationship to diabetes:

1. **Some cancers have elevated incidence in diabetes** (T2D particularly) — colorectal, pancreatic, liver, endometrial, breast (post-menopausal). T1D-specific signal weaker and partly age-confounded.
2. **Some cancers have decreased incidence in T1D** — prostate (T2D signal stronger; T1D mixed).
3. **DCCT/EDIC cause distribution** — cancer accounted for 20% of deaths in the long-run follow-up cohort.
4. **Insulin-pathway and cancer risk** — the IGF-1 / insulin-pathway literature has been a source of debate but no clear T1D-specific BU-relevant signal at population level.

The T1D-attributable fraction of cancer BU-claims is **small** — most cancer-BU claims in T1D applicants are background-rate (same incidence as general population) rather than T1D-mechanistically driven.

| Indicator | Value | Confidence | Source |
|---|---|---|---|
| Cancer share of DCCT/EDIC deaths | 20% | cohort-study-derived | DCCT/EDIC 2016 |
| Cancer share of T1D deaths in general | DDG 2025: cancer now larger share than vascular disease | registry-derived; aggregate | DDG Gesundheitsbericht 2025 p.12 |
| T1D-specific incidence rate ratio (vs general population) by cancer type | not separately on file; requires meta-analysis | requires-verification | pending literature scan |

## Claim dynamics — cancer as a chronic illness (Gen Re Mitic 2026)

Gen Re's BUAKT 25/2 (S. Mitic, Jan 2026; *"Krebs und Berufsunfähigkeit"*) frames a structural shift relevant to this bucket regardless of diabetes status: improved screening + therapy is turning cancer into a **chronic** rather than terminal illness, which reshapes the *shape* of BU claims rather than just their frequency.

| Finding | Value | Confidence | Source |
|---|---|---|---|
| Cancer patients returning to work within 1–2 yrs of diagnosis | ~62% | cohort-study-derived (Dt. Krebsgesellschaft, via Gen Re) | Gen Re BUAKT 25/2 Mitic 2026 |
| German annual cancer cases, 2022 → 2050 (projected) | 504,000 → 750,000 | expert-estimate (projection) | Gen Re BUAKT Mitic 2026 |
| Claim-progression pattern | shift toward dynamic / intermittent benefit periods + time-limited recognition phases (tied to treatment/remission cycles) | expert-estimate | Gen Re BUAKT Mitic 2026 |

Underwriting implication for the bucket: rising cancer incidence pushes the Krebs share up, but higher return-to-work rates push average claim *duration* down — the net BU-cost effect is ambiguous and reserve-structure-dependent (it interacts with the disabled-life-mortality + reactivation decrements in `../../actuarial/dav_bu_tables.md`). This is bucket-level context, not T1D-attributable.

## Mechanisms (T1D → Krebs bucket)

The mechanisms are weaker / more contested than for Psychisch or Herz-Kreislauf:

1. **Hyperglycemia → tumor microenvironment** — molecular-mechanism literature; population-level translation modest.
2. **Insulin-signalling pathway** — endogenous and exogenous; predominantly T2D-relevant.
3. **Background-rate dominance** — most T1D applicant cancer-BU claims have no T1D-mechanistic attribution.

## CGM / AID modifier

| Mechanism | Effect direction | Confidence |
|---|---|---|
| Reduction in cancer incidence via improved glycemic control | weakly reducing; mechanism partly speculative | weak inferential |
| No direct CGM/AID-cancer-effect RCT | — | — |
| Net effect on Krebs BU-incidence in T1D | **minimal**, largely background-rate dominated | inferential |

## Crosswalk attribution (from Axis A)

The Axis-A → Krebs crosswalk is the **weakest** of the seven Hauptursachen columns:

| Axis-A complication | Attribution to Krebs | Confidence |
|---|---|---|
| (none of the Axis-A complications maps to Krebs in a directly attributable way) | — | — |
| Indirect via background-rate elevation | small | expert-estimate |

This column of the shared attribution table is likely to remain largely empty — i.e., most Krebs-bucket claims in T1D applicants are not T1D-attributable. That outcome is itself a finding.

## Source extraction

| Source | Year | Provides | Confidence | Status |
|---|---|---|---|---|
| **DAV "Europas Plan gegen den Krebs — Auswirkungen auf die Lebensversicherung"** | (event) | Industry-side methodology for cancer bucket modelling | not retrieved | `aktuar.de` event-detail page |
| DDG Gesundheitsbericht 2025 p.12 | 2025 | Cancer now larger share of deaths than vascular disease in diabetes | registry-derived (aggregate, all diabetes) | `../../../evidence/mortality_public_data.md` |
| DCCT/EDIC, Diabetes Care | 2016 | Cancer share of T1D deaths in long-run follow-up | cohort-study-derived | cited |
| DAV-Hinweis BU-RGen 2021 | 2022 | Aggregate BU incidence (not cause-stratified) | see `../../actuarial/dav_bu_tables.md` | full text consulted |
| GDV BU-Markt-Statistik | 2024 | Krebs 19 % (5-category aggregate) | verified | GDV "5 Fakten zur BU"; trend curve not published |

## Open questions / pending verifications

- **DAV "Europas Plan gegen den Krebs" publication** — the directly relevant industry source; primary source not retrieved.
- Cause-specific Krebs baseline from DAV 2021: not available (aggregate-only publication). GDV trend curve: not retrieved.
- **T1D-specific incidence rate ratios by cancer type** — meta-analysis literature scan; not covered in this repository.
- Insulin-pathway / cancer-risk T1D-specific evidence — open research-translation question; brief should remain cautious.

## Consumed by

- `evidence_brief_mortality.md` §4.1b (DDG 2025 vascular-vs-cancer share shift).
- `../crosswalk/` walks — the Krebs column is largely empty (a finding in itself).

## Cross-links

- Most Axis-A complications do NOT feed this bucket — the empty-cell pattern is itself informative.
- Crosswalk methodology: `../crosswalk/README.md`.
- Actuarial: `../../actuarial/dav_bu_tables.md`.
