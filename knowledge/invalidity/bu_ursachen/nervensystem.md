# Erkrankungen des Nervensystems und der Sinnesorgane — Axis B

Nervous system + sensory organs BU-claims bucket — covers diabetic peripheral neuropathy, diabetic retinopathy / blindness, and (in some classification schemes) cerebrovascular sequelae routed to G-chapter rather than I-chapter. Smaller share of the BU market overall but with substantial T1D-attributable fraction in subgroups (particularly retinopathy → blindness).

## Bucket definition

| Item | Detail |
|---|---|
| GDV/DAV Hauptursache | Erkrankungen des Nervensystems und der Sinnesorgane |
| ICD coverage | G00–G99 (nervous system); H00–H59 (eye and adnexa); some classification schemes also bundle H60–H95 (ear) here |
| Typical claim presentations | Diabetic neuropathy (G60–G64); diabetic retinopathy / visual loss (H35.0, H54); stroke neurological sequelae (G81–G83 hemiparesis, in some groupings rather than I69) |

The G + H grouping convention varies by source; the H-chapter coverage particularly matters for diabetic retinopathy attribution.

## Baseline incidence (general population)

| Indicator | Value | Confidence | Source |
|---|---|---|---|
| Share of all BU-claims (German market) | **No clean standalone published figure** — inferred ~8–11 pp from the gap between GDV/M&M bundled psyche+Nervensystem (34.5–38%) and F&B pure-psyche (26.64%). Includes diabetic neuropathy + retinopathy/blindness sub-components. | inferred; requires-verification | derived (GDV/M&M − F&B) — see [README](README.md) |
| Age distribution | weighted toward 50+ | expert-estimate | DAV |
| Trend | broadly stable | expert-estimate; requires-verification | DAV/GDV |

## T1D-attributable fraction

T1D-attributable share is **substantial** within the diabetic-neuropathy and diabetic-retinopathy/blindness sub-components, **small** within stroke-neurological-sequelae:

| Indicator | Value | Confidence | Source |
|---|---|---|---|
| DCCT/EDIC neuropathy reduction (intensive vs conventional) | −60% | cohort-study-derived | DCCT/EDIC |
| DCCT/EDIC retinopathy reduction | −76% | cohort-study-derived | DCCT/EDIC |
| Kriska 2018 — neuropathy adds | +14 absent days/year (mixed T1D+T2D, US) | cohort-study-derived | Kriska et al., Diabetes in America Ch.34 |
| De Meulemeester 2024 TITR +10% → **DPN OR 0.837 (unadjusted; LOST after HbA1c adj, 0.915 n.s.)**; CVA OR 0.651 → 0.619 → 0.546 (survives); retinopathy OR 0.757 → 0.837 → 0.719 (survives) | per-complication ORs (unadjusted unless noted) | cross-sectional; verified, full text consulted | De Meulemeester et al., Diabetologia 2024 |

The T1D-specific incidence of severe diabetic retinopathy / blindness has fallen substantially in the modern era — both the prevention pathway (better glycemic control) and the treatment pathway (anti-VEGF therapy, panretinal photocoagulation) contribute. Modern German T1D blindness incidence is low; the BU-attributable share is correspondingly small but persistent in suboptimal-control subgroups.

## Mechanisms (T1D → Nervensystem)

1. **Diabetic peripheral neuropathy** — sensorimotor + autonomic; primary direct attribution.
2. **Diabetic retinopathy / blindness** — H-chapter; primary direct attribution within the eye sub-component.
3. **Cerebrovascular sequelae** — partial attribution depending on coding (I69 vs G81–G83).
4. **Cardiac autonomic neuropathy** (`../folgeerkrankungen/neuropathie.md`) — typically not BU-coded under nervous-system itself; mediates other risks.
5. **Cognitive sequelae of repeated SH** — F-chapter (Psychisch) rather than G-chapter typically.

## CGM / AID modifier

| Mechanism | Effect direction | Confidence |
|---|---|---|
| Reduction in neuropathy incidence (DCCT/EDIC −60% for intensive therapy; De Meulemeester TITR-effect, cross-sectional, lost after HbA1c adjustment) | reducing (intensive-therapy RCT; CGM-specific effect not shown) | cohort-study-derived |
| Reduction in retinopathy incidence (DCCT/EDIC −76% for intensive therapy; De Meulemeester TITR-effect, cross-sectional) | reducing (intensive-therapy RCT; CGM-specific effect not shown) | cohort-study-derived |
| Reduction in cerebrovascular events (Kim 2026 CVD aHR 0.28 CGM users vs non-users, observational — includes stroke; De Meulemeester CVA OR 0.651, cross-sectional) | reducing (observational) | cohort-study-derived |
| Net effect on Nervensystem BU-incidence in T1D | **directionally reducing** in T1D-attributable sub-components; magnitude for CGM/AID not established | inferential |

## Crosswalk attribution (from Axis A)

| Axis-A complication | Attribution to Nervensystem | Confidence |
|---|---|---|
| **Neuropathie** (`../folgeerkrankungen/neuropathie.md`) | **Dominant feeder** for G-chapter component | cohort-study-derived; cell-value pending |
| **Retinopathie** (`../folgeerkrankungen/retinopathie.md`) | **Dominant feeder** for H-chapter component | cohort-study-derived |
| Kardiovaskulär (stroke sequelae) | Partial — depends on I69 vs G81–G83 coding | cohort-study-derived |
| Akute Ereignisse (SH-cognitive-impairment-sequelae) | Mostly routed to Psychisch (F-chapter); partial here | inferential |

Cleaner two-feeder structure than Psychisch — Neuropathie and Retinopathie cells dominate. Cross-coding ambiguity exists between G/H/F/I chapters for stroke and cognitive-sequelae.

## Source extraction

| Source | Year | Provides | Confidence | Status |
|---|---|---|---|---|
| DCCT/EDIC | 1993 / 2016 FU | Neuropathy −60%; Retinopathy −76% (intensive vs conventional) | cohort-study-derived | cited |
| De Meulemeester et al., Diabetologia | 2024 | TITR +10% → DPN OR 0.837 (**n.s. after HbA1c adj**); retinopathy 0.757→0.719 fully-adj; CVA 0.651→0.546 fully-adj | verified, full text consulted | cited |
| Kriska 2018 (Diabetes in America Ch.34) | 2018 | +14 absent days/yr from neuropathy | cohort-study-derived | cited |
| Kim 2026 | 2026 | CVD aHR 0.28 (includes stroke) | cohort-study-derived | cited |
| DAV-Hinweis BU-RGen 2021 | 2022 | Aggregate BU incidence (not cause-stratified) | see `../../actuarial/dav_bu_tables.md` | full text consulted |
| GDV BU-Markt-Statistik | 2024 | Psyche + Nervensystem bundled (38 %); no standalone share | verified | GDV "5 Fakten zur BU" |

## Open questions / pending verifications

- No public source gives a standalone Nervensystem share or a G/H split (DAV 2021 is aggregate-only; GDV bundles Psyche + Nervensystem).
- Modern German T1D blindness incidence — DDG/RKI data needed.
- Modern German T1D DSPN clinical-disability prevalence — DPV publications needed.
- DRV stroke-coding convention (I69 vs G81–G83) — affects crosswalk cell allocation.

## Consumed by

- `evidence_brief_reinsurance.md` §2.2 (Link 2 — complications).
- `evidence_brief_mortality.md` §2.1 (Chain A — retinopathy/neuropathy/CV strands).
- `../crosswalk/` walks — two cleanly-defined feeder cells.

## Cross-links

- Primary Axis-A feeders: `../folgeerkrankungen/neuropathie.md`, `../folgeerkrankungen/retinopathie.md`.
- Secondary feeders: `../folgeerkrankungen/kardiovaskulaer.md` (stroke), `../folgeerkrankungen/akute_ereignisse.md`.
- Crosswalk methodology: `../crosswalk/README.md`.
