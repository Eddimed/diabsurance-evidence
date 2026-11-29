# Solvency II (C6)

The European insurance regulatory-capital framework (EIOPA / BaFin). Relevant to the dossier because the **Best Estimate** concept (DAV 2021 I §6.6, see `dav_bu_tables.md`) is the Solvency II construct, and a CRS-identified well-controlled T1D subgroup feeds *lower* best-estimate mortality and morbidity assumptions → *lower* SCR contribution from those policies. Partial scaffold (2026-05) from DAV BU-RGen 2021 content + general Solvency II framing; the specific SCR sub-module shock parameters were not retrieved from EIOPA / BaFin. Working draft v1.0, 2026-11-29.

## Identifier

| Item | Detail |
|---|---|
| Framework | Solvency II — EU Directive 2009/138/EC, ongoing technical revisions |
| German supervisor | BaFin (Bundesanstalt für Finanzdienstleistungsaufsicht) |
| EU supervisor | EIOPA (European Insurance and Occupational Pensions Authority) |
| Pillars | I (capital requirements: SCR + MCR), II (governance / ORSA), III (disclosure: SFCR / RSR) |
| Source URLs | `eiopa.europa.eu` (technical standards); `bafin.de` (German interpretation) |
| Status | partial scaffold — specific SCR sub-module calibrations not retrieved |

## Construction methodology

Solvency II governs how German Lebens- und Krankenversicherer compute regulatory capital. The dossier's interest is **Pillar I — the Solvency Capital Requirement (SCR)** — and within Pillar I, the **life-underwriting risk** sub-module (for Risikoleben) and the **health-underwriting risk** sub-module (for BU).

**The Best Estimate concept** — referenced in `dav_bu_tables.md` §"Three table layers", which restates the DAV BU-RGen 2021 §6.6 framing:

- The DAV publishes **Tafeln 1. Ordnung** with explicit *Sicherheitszu-/-abschläge*, for HGB reserving.
- **Tafeln 2. Ordnung** embed *some* implicit margins, partly unquantifiable.
- The **Best Estimate** — required by Solvency II for technical-provision calculation — must contain **no explicit or implicit margins**; it is *company-specific*.
- The DAV BU-RGen 2021 explicitly lists **Berufsgruppe, underwriting conditions, Karenzzeiten** as company-specific Best-Estimate modifiers — and the dossier's argument is that a **CRS-derived glycaemic-quality modifier** slots in exactly that position alongside Berufsgruppe (`dav_bu_tables.md` §"Application to T1D + CGM-band").

## Diabetes-relevant content — SCR sub-module mapping

Solvency II SCR life-underwriting + health-underwriting sub-modules and how diabetes interacts:

| Sub-module | Mechanism (approximate; specific shocks pending EIOPA retrieval) | Diabetes-relevant interaction |
|---|---|---|
| **Mortality risk** | Permanent shock to base mortality on death-benefit business (Risikoleben) | T1D base-mortality assumption: Kim 2026 reports aHR **0.38–0.44** for CGM users vs non-users (adjusted association, 1.6-y median follow-up, Korean cohort) → if a well-controlled CGM-using subgroup has a lower Best-Estimate base assumption than the unsegmented T1D population, *lower base + same shock = lower SCR contribution*. This is the Solvency II argument for a CRS; the size of the effect is not established. |
| **Longevity risk** | Permanent shock to base mortality on annuity-type business | Less directly relevant for Risikoleben (term-life); would matter for whole-life and BU-with-pension-conversion products |
| **Disability / morbidity risk** | Shock to disability incidence + recovery / reactivation rates | BU side: same logic as mortality risk — CRS-identified well-controlled subgroup → lower Best-Estimate disability-incidence assumption → lower SCR contribution. Most directly relevant to `../../evidence_brief_reinsurance.md` |
| **Lapse risk** | Shock to lapse rate (±50% standing rate or 40% mass-lapse) | Not diabetes-specific |
| **Expense risk** | Shock to expenses and inflation | Not diabetes-specific |
| **Cat (catastrophe) risk** | Pandemic-style mass-mortality shock (life cat); workplace-accident cat (health cat) | Not diabetes-specific — though a T1D-heavy portfolio's COVID experience (Holman/Barron 2020 OR **3.51** for in-hospital COVID death, England NHS) is relevant context for pandemic-shock interaction |

Specific shock parameter values are EIOPA-defined; the structural mapping above is registry-derived from the Directive, but per-shock numerics are `requires-verification` against the current EIOPA Delegated Regulation.

## Numerical baseline

Not populated (EIOPA / BaFin values not retrieved). Placeholder framework:

| Indicator | Value | Confidence |
|---|---|---|
| Mortality-risk shock — life-insurance side | pending | requires-verification (EIOPA Delegated Regulation) |
| Longevity-risk shock | pending | requires-verification |
| Disability / morbidity stresses (life and health modules) | pending | requires-verification |
| German-market average SCR ratio for typical Lebensversicherer | pending | requires-verification (BaFin aggregate statistics) |
| Correlations across CRS bands for diversification benefit | pending | requires-verification (calibration question) |

## Application to T1D + CGM-band thresholds

Two distinct Solvency II angles for the CRS proposition:

1. **Best-Estimate input refinement**: a CRS-identified Green-band T1D applicant feeds a lower Best-Estimate mortality and morbidity assumption than an unsegmented T1D applicant. The SCR shock then operates on a lower base → lower capital charge per policy. **This is the primary Solvency II argument for a CRS.** The RGA publication (Rengachary & Garfield 2021; TIR >80% → a crediting adjustment could be considered — see `reinsurer_methodologies.md`) and the Kim 2026 aHR 0.38–0.44 association (CGM users vs non-users) are the empirical inputs; neither by itself sets a Best-Estimate value.
2. **Diversification within underwriting risk**: a CGM-stratified T1D portfolio with multiple CRS bands may yield diversification benefits within the life-underwriting risk sub-module — provided correlations across CRS bands are calibrated (currently pending; the Wei 2025 dose-response across risk-factor counts and the Kim 2026 within-CGM-user GMI/CV gradient inform the band-correlation structure).

The natural deliverable that would *materialise* the Solvency II argument: a worked example of SCR contribution from a hypothetical T1D Green-band cohort vs an unsegmented T1D cohort, holding the rest of the portfolio constant. This is an obvious next quantification.

## Sourcing classification

| Sub-source | Classification |
|---|---|
| EIOPA technical standards / Delegated Regulation | **Publiziert** — public; not retrieved |
| BaFin interpretive guidance | **Publiziert** — public; not retrieved |
| Per-insurer SCR calculations (ORSA, SFCR) | **Proprietär** for the calculations; SFCRs are public summaries but reveal limited diabetes-specific detail |
| DAV BU-RGen 2021 §6.6 Best-Estimate framing | **Publiziert** — summarised in `dav_bu_tables.md` |

## Confidence tag

- Best-Estimate framing tying to DAV 2021 I §6.6: **registry-derived**.
- SCR sub-module structure (mortality / longevity / disability / lapse / expense / cat): **registry-derived** from the Solvency II Directive structure.
- Specific shock parameter values: **requires-verification** (EIOPA Delegated Regulation not retrieved).
- Application to T1D CRS-band SCR refinement: **author's judgement** (the framework supports it; specific calibration is contingent on the Best-Estimate base-assumption choice and the EIOPA shock values).

## Open questions / pending verifications

- **Current EIOPA Delegated Regulation shock parameters** for life-underwriting and health-underwriting modules — open.
- **BaFin German interpretive guidance** specific to diabetes-stratified or biometric-overlay portfolios — open.
- **Reinsurer SFCRs** (Munich Re / Gen Re / Hannover Re) for any diabetes-portfolio context — open.
- **Worked SCR example**: hypothetical T1D Green-band cohort vs unsegmented T1D — the deliverable that would materialise the Solvency II argument.

## Consumed by

- `../../evidence_brief_reinsurance.md` §1.2 (Actuarial basis is undifferentiated — the Solvency II framing of why under-stratified T1D produces unnecessarily high SCR per policy).
- `../../evidence_brief_mortality.md` §5.2 (DAV actuarial framework — Solvency II Best-Estimate angle).
- `crs_calibration.md`.

## Cross-links

- DAV BU-RGen Best-Estimate source: `dav_bu_tables.md` (§"Three table layers" + §"Application to T1D + CGM-band").
- DAV mortality base (the other Best-Estimate input): `dav_mortality_tables.md`.
- Reinsurer Best-Estimate methodologies: `reinsurer_methodologies.md`.
- The precedent product whose pricing implicitly embeds a per-band Best-Estimate: `allianz_tarif_ld0u.md`.
