# `knowledge/actuarial/`

Actuarial detail-numerik for the dossier — concrete Aufschlagsfaktoren, Pricing-Bands, table identifiers, parameter values. Methodology overviews belong in the briefs (the BU brief has §3 Biomarkers; the mortality brief has §6 Commercial Proposition); this strand records the numerical substrate those sections cite.

Consumed by both briefs and by the CRS calibration document (`crs_calibration.md`). Working draft v1.0, 2026-11-29.

For the per-file template see [`../ARCHITECTURE.md` §6.4](../ARCHITECTURE.md). For sourcing classification and confidence tags see [`../ARCHITECTURE.md` §7](../ARCHITECTURE.md).

## Six sub-strands

| Sub-strand | File | Scope |
|---|---|---|
| **C1** — DAV mortality tables | `dav_mortality_tables.md` | DAV 2008 T and successors; base mortality construction; existing diabetes-relevant content if any |
| **C2** — DAV BU tables | `dav_bu_tables.md` | DAV-Hinweis BU-RGen 2021; occupational-class baselines; reactivation assumptions |
| **C3** — Allianz-Tarif-LD0U | `allianz_tarif_ld0u.md` | The existing precedent (Risikolebensversicherung für Menschen mit Diabetes); HbA1c-based loading structure; what CRS biomarker-resolution would add |
| **C4** — International specialist brokers | `international_specialist_brokers.md` | UK Defaqto-tracked specialist insurers, US JDRF-affiliated channels, NL — loading conventions as comparators |
| **C5** — Reinsurer methodologies | `reinsurer_methodologies.md` | Munich Re, Gen Re, Deutsche Rück, Hannover Re, SCOR, RGA published frameworks; Gen Re Compass diabetes entry; Mitic Jan 2026; Deutsche Rück DFM 2/2024 Datenpool |
| **C6** — Solvency II | `solvency_ii.md` | SCR calibration interaction with T1D-stratified portfolios; longevity-risk and morbidity-risk module implications |

**Cross-cutting (C1+C3) legal-basis memo:** `unisex_tarifierung.md` — ECJ Test-Achats (C-236/09), what it did to §20(2) AGG (sex removed; the *Behinderung* limb the dossier relies on survives), how a unisex tariff is blended from the sex-specific bases and what the assumed *Männeranteil* is worth (~4% per 10 pp). Underlies the unisex basis in `hr_to_premium_bridge.md` and the §20(2) citations in both briefs; added 2026-08.

**Cross-cutting (C1+C2) methodology memo:** `dav_best_estimate_lv.md` — the two DAV Best-Estimate Fachgrundsätze (umbrella *Best Estimate in der Lebensversicherung* 2025 + companion *Biometrische Rechnungsgrundlagen* 2020) that define BE derivation, the GLM-modifier machinery, the data hierarchy (incl. international/reinsurer data for new risks), and the DAV-table margin decomposition. Underlies the "Best Estimate" rows in C1/C2; added 2026-07.

**Cross-cutting bridge memo:** `hr_to_premium_bridge.md` — what has to happen to an epidemiological hazard ratio before it is a premium (mortality/RLV side). Names the step the dossier had been silently skipping: the anchors are relative to the **general population**, while pricing runs off **DAV 2008 T, an insured-lives table**, so a relativity applied straight to the base table understates the load by an unquantified factor. Carries an **assumption register** — deep-link the load-bearing ones directly: [A1](hr_to_premium_bridge.md#a1) HR stability · **[A2](hr_to_premium_bridge.md#a2)** genpop→insured-lives re-basing (estimated: NR 2.10, Aggregat 1.54, unisex over ages 30–55) · **[A3](hr_to_premium_bridge.md#a3)** countervailing PwD selection (≈1 on four matched Allianz quote pairs, n = 4, one tool, one day, HbA1c band not recorded; what the Green band turns on; realised-pool O/E would corroborate) · [A5](hr_to_premium_bridge.md#a5)/[A5b](hr_to_premium_bridge.md#a5b) margin placement and the sub-table surcharge — plus the three open reinsurer questions that would close the chain, none of which needs CGM data. Sits between `../../evidence/ratio_reference.md` (epidemiological denominators) and `crs_calibration.md` (band construction). Added 2026-08.

**Deliverable seed:** `crs_calibration.md` — the CRS (CGM Risk Score) calibration seed. Captures the CRS operational envelope from the author's process description (2025) — half-yearly cadence, the conditional diabetes-surcharge-waiver structure, green/amber/red Obliegenheiten — and flags the open quantitative work (band cutoffs vs Wei/Kim anchors). Added 2026-07.

**All six sub-strand files now present.** C2 (DAV-Hinweis BU-RGen 2021) and C5 (six-reinsurer sweep — Gen Re, Deutsche Rück, SCOR, Munich Re, Hannover Re, RGA) substantially integrated (2026-05-28). C3 (Allianz-Tarif-LD0U) populated from dossier-brief content; C4 (international specialist brokers) populated from the briefs' international-precedent sections; C1 (DAV 2008 T mortality table) is populated including the qx grid; C6 (Solvency II) remains a partial scaffold (EIOPA shock parameters not retrieved).

## Sourcing trichotomy reminder

Per [`../ARCHITECTURE.md` §7.1](../ARCHITECTURE.md), the actuarial strand classifies every source as one of:

- **Publiziert** — DAV-Hinweise, GDV statistics, regulator releases, peer-reviewed papers. Cite directly.
- **Industry-channel** — reinsurer publications, congress presentations, broker-association materials, login-walled tools (Gen Re Compass / CLUE). URL stability is weaker, so cite with retrieval date.
- **Proprietär** — insurer-internal portfolio statistics, pricing-tool numerics, privately shared figures. **Not citable in the briefs** until a publishable version exists.

## Sourcing entry points (first integration pass)

- **C1** — `aktuar.de` Sterbetafel-DAV-2008-T event detail page; `aktuar.de` Risikoleben search index.
- **C2** — DAV-Hinweis BU-RGen 2021 PDF (`aktuar.de/content/PDF/Fachwissen/2022-01-26_DAV-Hinweis-BU-RGen-2021.pdf`).
- **C3** — Allianz-Tarif-LD0U documentation is publicly available on Allianz channels but not under a stable open URL; the full rate grid is not public.
- **C5** — Deutsche Rück Downloads-Index (`deutscherueck.de/downloads`) + DFM 2/2024 Datenpool + UVB Türsteher-Flyer + Schwilling RV-Formen-Einführung 2024; Gen Re BUAKT 25/2 Mitic January 2026 (`de.genre.com/knowledge/publications/2026/january/buakt25-2-mitic-de`); Gen Re Compass (`de.genre.com/lifehealth/underwriting/compass`); Gen Re CLUE (`de.genre.com/lifehealth/underwriting/clue`); Gen Re Research Surveys (`de.genre.com/lifehealth/research-surveys`); Gen Re knowledge filter for ongoing research-track scanning.
- **C4, C6** — research-pending; no curated entry points yet.
