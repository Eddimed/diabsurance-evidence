# Unfälle und sonstige äußere Ursachen — Axis B

Accidents and external causes BU-claims bucket. Modest share of German BU-claims; T1D-attribution is **indirect** — through SH-induced loss-of-consciousness causing traffic accidents, falls, or workplace injuries that are then coded as accident rather than diabetic-cause.

## Bucket definition

| Item | Detail |
|---|---|
| GDV/DAV Hauptursache | Unfälle und sonstige äußere Ursachen |
| ICD coverage | S00–T98 (injury, poisoning); V01–Y98 (external causes) |
| Typical claim presentations | Traffic accidents; falls; workplace injuries; post-traumatic disability sequelae |

## Baseline incidence (general population)

| Indicator | Value | Confidence | Source |
|---|---|---|---|
| Share of all BU-claims (German market) | **~6–8%** (GDV 2024 8%; F&B 2020 ~6.3%) — **elevated in young claimants** (M&M ~10% under-40), relevant to the SH-driving-accident channel | survey / cohort-study-derived | GDV / F&B / M&M — see [README](README.md) |
| Age distribution | broad; less age-concentrated than Krebs/Herz-Kreislauf | expert-estimate | DAV |
| Occupational gradient | strongly occupation-dependent (manual/physical occupations higher) | expert-estimate | DAV |

## T1D-attributable fraction

The T1D-attributable share is **small but mechanistically traceable**:

1. **SH-induced traffic accidents** — fenced by German Führerschein-Recht (KBA-regulated; T1D applicants on insulin face conditional licensing); residual but present.
2. **SH-induced workplace accidents** — particularly in safety-sensitive occupations.
3. **Falls during SH or hypoglycemia-unawareness** — secondary fractures coded under S-chapter rather than M-chapter.
4. **Cardiac autonomic neuropathy → syncope → accident** — indirect; rare population-level signal.

The most important *indirect* contribution: a T1D applicant with poor glycaemic control (high TBR, hypoglycemia-unawareness, low CGM-adherence) has elevated accident-risk that is largely invisible to non-CGM-aware pricing — this is the gap a CGM-derived risk score could address for safety-sensitive occupations (untested).

| Indicator | Value | Confidence | Source |
|---|---|---|---|
| Quantitative T1D excess accident-rate | not separately on file; classical SH-driving literature exists but is not part of this evidence base | requires-verification | German Führerschein-medizin literature; KBA publications |

## Mechanisms (T1D → Unfälle)

1. **SH-induced loss-of-consciousness / impaired-judgment** — traffic / machinery accidents.
2. **Hypoglycemia-unawareness** — masks the warning signs; particularly dangerous in older T1D adults.
3. **CAN-induced syncope** — orthostatic / arrhythmic mechanisms.
4. **DKA-induced cognitive impairment** — acute and post-recovery cognitive effects.
5. **Sleep-deprivation from CGM alarms or nocturnal management** — fatigue-related accident risk (small but present).

## CGM / AID modifier

| Mechanism | Effect direction | Confidence |
|---|---|---|
| Reduction in SH events (GOLD −80%; DCLP3 zero; Kim within-user −61.5%) → reduction in SH-driven accidents | reducing (SH-reduction evidence is RCT-based for GOLD and DCLP3; the accident link is inferential) | inferential |
| Reduction in hypoglycemia-unawareness via low-glucose alarms | reducing | expert-estimate; under-quantified directly |
| Sleep-deprivation from alarms in some subgroups | small competing increase | qualitative |
| Net effect on Unfälle BU-incidence in T1D | **directionally reducing**, magnitude inferential | inferential |

The CGM/AID-effect on Unfälle is the **most clearly mechanistically-attributable** of the inferential channels — SH-reduction is registry-grade evidence and SH is the dominant T1D-attributable accident pathway.

## Crosswalk attribution (from Axis A)

| Axis-A complication | Attribution to Unfälle | Confidence |
|---|---|---|
| **Akute Ereignisse** (`../folgeerkrankungen/akute_ereignisse.md`) | **Primary feeder** — SH-induced trauma | inferential; cell-value pending |
| Neuropathie (CAN → syncope) | Secondary | inferential |
| Mental Health (treatment-burden fatigue) | Minor | inferential |

The Akute-Ereignisse × Unfälle cell has a methodology subtlety: the same SH event can be coded under E10.0 (diabetic-cause; Übrige bucket) or under S/T-chapter (accident; Unfälle bucket) depending on the proximate coding. The shared attribution table should flag this with a methodological note.

## Source extraction

| Source | Year | Provides | Confidence | Status |
|---|---|---|---|---|
| GOLD trial, JAMA | 2017 | SH −80% with CGM | cohort-study-derived (RCT) | cited |
| DCLP3 / Control-IQ, NEJM | 2019 | Zero SH events under AID | cohort-study-derived (RCT) | cited |
| Kim 2026 within-user | 2026 | SH −61.5%; high-adherence aHR 0.75 | cohort-study-derived | cited |
| German Führerschein-medizin literature / KBA publications | various | T1D-specific accident-rate data | requires-verification | not retrieved |
| DAV-Hinweis BU-RGen 2021 | 2022 | Aggregate BU incidence (not cause-stratified) | see `../../actuarial/dav_bu_tables.md` | full text consulted |
| GDV BU-Markt-Statistik | 2024 | Unfälle 8 % | verified | GDV "5 Fakten zur BU" |

## Open questions / pending verifications

- DAV 2021 is aggregate-only; no cause-specific Unfälle baseline.
- **German T1D-specific traffic-accident rate** — Führerschein-medizin and KBA publications; not retrieved. Relevant to any risk score for safety-sensitive occupations.
- **DRV coding convention for SH-induced trauma** — E10.0 (Übrige) vs S-chapter (Unfälle); affects crosswalk allocation.
- **Workplace-accident SH-attribution** — DGUV statistics; not retrieved.

## Consumed by

- `evidence_brief_reinsurance.md` §3 (CRS components — TBR/CV for safety-sensitive occupation risk-stratification).
- `../crosswalk/` walks — methodology-sensitive cell.

## Cross-links

- Primary Axis-A feeder: `../folgeerkrankungen/akute_ereignisse.md`.
- Secondary feeders: `../folgeerkrankungen/neuropathie.md` (CAN), `../folgeerkrankungen/mental_health.md` (treatment-fatigue).
- Mortality view: `../../mortality/acute_mortality.md` (same SH/DKA events, different consequence).
- Crosswalk methodology: `../crosswalk/README.md`.
