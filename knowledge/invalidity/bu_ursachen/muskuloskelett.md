# Erkrankungen des Skelett- und Bewegungsapparates (Muskuloskelett) — Axis B

Historically one of the two largest BU-Hauptursachen alongside Psychisch; modern trend shows Psychisch overtaking but Muskuloskelett remains a major bucket. T1D-attribution operates primarily through three channels: amputation outcomes from DFS, retinopathy-associated falls, and *non-diabetes-attributable* musculoskeletal claims (the largest portion — i.e., applicants with T1D who develop unrelated muskuloskelett conditions).

## Bucket definition

| Item | Detail |
|---|---|
| GDV/DAV Hauptursache | Erkrankungen des Skelett- und Bewegungsapparates |
| ICD coverage | M00–M99 (musculoskeletal system + connective tissue); some Z89 (amputation status) |
| Typical claim presentations | Back conditions (M40–M54); osteoarthritis (M15–M19); other degenerative; post-traumatic limb conditions |

## Baseline incidence (general population)

| Indicator | Value | Confidence | Source |
|---|---|---|---|
| Share of all BU-claims (German market) | Range **16–24%** (GDV 2024 16%; M&M 2023 20.05%; F&B 2020 23.76%) — reference-year + sample variation; treat as a range | survey / rating / cohort-study-derived | GDV / M&M / F&B — see [README](README.md) |
| Age distribution | weighted toward 45+ | expert-estimate; requires-verification | DAV publications |
| Trend | declining share over past 2 decades while Psychisch rises | expert-estimate; requires-verification | DAV/GDV trend |
| Ervasti 2016: diabetes + muskuloskelett disability-pension incidence | **30.6 / 1,000 PY** vs 9.5 for diabetes-alone vs 5.8 for diabetes-free; diabetes remains an independent RF for musculoskeletal DP after full adjustment (HR **1.37**, 1.12–1.67) | cohort-study-derived; **full text consulted, verified** | Ervasti et al., 2016 (Sweden) |

The Ervasti +muskuloskelett figure (30.6/1,000 PY) is the cleanest existing anchor — diabetes-with-musculoskeletal-disease has ~3.2× the disability-pension rate of diabetes alone. This is also the figure cited in `evidence_brief_reinsurance.md` §2.3.

## T1D-attributable fraction

The fraction of Muskuloskelett claims that are *T1D-attributable* is **small** in absolute terms — most musculoskelett claims in T1D applicants are non-diabetic in origin. The directly T1D-attributable channels:

1. **Amputation outcomes from DFS** — coded under Z89 (amputation status) which falls within or adjacent to the M-chapter in some DRV groupings. T1D-specific share small but non-zero.
2. **Charcot arthropathy** — T1D-attributable osteopathy; recurrent ulceration / Charcot codes M14.6 fall in the chapter directly.
3. **Limited joint mobility (cheiroarthropathy)** — classical T1D complication; rarely BU-relevant in isolation.
4. **Indirect: post-fall fractures from SH-induced loss-of-consciousness** — usually coded under S-chapter / accident, not M-chapter.

The bulk of Muskuloskelett claims in T1D applicants reflect the *background* musculoskelett-disease rate, modified by the Ervasti-style comorbidity gradient (diabetes + muskuloskelett interaction; mechanism: inflammation, glycation-product cross-linking, obesity-comorbidity).

## Mechanisms (T1D → Muskuloskelett)

1. **DFS sequelae** — amputation, Charcot, recurrent ulceration; small absolute share.
2. **Glycation-product cross-linking** — chronic hyperglycemia accelerates connective-tissue glycation; mechanism for joint stiffness / cheiroarthropathy / accelerated osteoarthritis.
3. **Diabetic osteopathy** — partly autonomic-neuropathy-mediated; particularly Charcot.
4. **Body-composition / obesity comorbidity** — overweight is one of Wei 2025's 8 modifiable risk factors; obesity drives both T1D mortality (PAR% 19.8% for MACE in Wei) and musculoskelett claims.

## CGM / AID modifier

| Mechanism | Effect direction | Confidence |
|---|---|---|
| Reduction in DFS / amputation via upstream complication prevention | reducing | inferential (DCCT/EDIC neuropathy −60% + Kim 2026 CVD/ESKD signals; observational for CGM) |
| Reduction in body-composition risk via better glucose control | weakly reducing | inferential |
| Glycation-product cross-linking → joint stiffness | reducing | inferential from upstream HbA1c reduction |
| Net effect on Muskuloskelett BU-incidence in T1D | **small reducing**, mostly via DFS prevention channel | inferential |

The CGM/AID modifier on Muskuloskelett is small because the dominant contributor to T1D-applicant muskuloskelett claims is background-rate, not T1D-attributable.

## Crosswalk attribution (from Axis A)

| Axis-A complication | Attribution to Muskuloskelett | Confidence |
|---|---|---|
| **DFS** (`../folgeerkrankungen/dfs.md`) | Primary — amputation status, Charcot arthropathy | inferential; cell-value pending |
| Akute Ereignisse (`../folgeerkrankungen/akute_ereignisse.md`) | Indirect via SH-fall trauma (more typically routed to Unfälle, not Muskuloskelett — depends on coding) | inferential |
| Neuropathie | Indirect via Charcot (autonomic-neuropathy contribution) | inferential |

Most Muskuloskelett claims in T1D applicants have no Axis-A attribution at all — they are background-rate claims. The shared attribution table captures only the T1D-attributable share.

## Source extraction

| Source | Year | Provides | Confidence | Status |
|---|---|---|---|---|
| DAV-Hinweis BU-RGen 2021 | 2022 | Aggregate BU incidence (not cause-stratified) | see `../../actuarial/dav_bu_tables.md` | full text consulted |
| GDV BU-Markt-Statistik | 2024 | Bewegungsapparat 16 % (5-category aggregate) | verified | GDV "5 Fakten zur BU" |
| Ervasti et al., Scand J Work Environ Health | 2016 | Diabetes + muskuloskelett DP incidence 30.6/1,000 PY; diabetes independent RF fully-adj HR 1.37 (1.12–1.67) | cohort-study-derived; **full text consulted, verified** | PubMed 26928337 → `../../../evidence/ervasti_2016_sjweh_analysis.md` |

## Open questions / pending verifications

- DAV-Hinweis BU-RGen 2021 is aggregate-only; no cause-specific baseline.
- Cheiroarthropathy / limited-joint-mobility prevalence in modern German T1D cohort — classical literature; rare BU-relevance in isolation but a marker of poor long-run control.
- Charcot arthropathy German T1D incidence — sparse modern data.

## Consumed by

- `evidence_brief_reinsurance.md` §2.3 (Ervasti 30.6/1,000 PY cited).
- `../crosswalk/` walks.

## Cross-links

- Primary Axis-A feeder: `../folgeerkrankungen/dfs.md`.
- Secondary feeders: `../folgeerkrankungen/neuropathie.md`, `../folgeerkrankungen/akute_ereignisse.md`.
- Crosswalk methodology: `../crosswalk/README.md`.
