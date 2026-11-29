# DAV Mortality Tables (C1)

The DAV-published mortality table framework used for German Lebensversicherung (life insurance / Risikoleben) — the mortality counterpart to `dav_bu_tables.md`. Primary sources consulted (Original 2008 Richtlinie + 2022 re-affirmation + the Raucher/Nichtraucher companion + DGVFM-Band-4 teaching material with the DAV 2008 T table in Anhang B; full texts consulted, not redistributed). The qx grid has been extracted (`dav_2008_t_qx.csv`); trend/generation factors are not extracted. Working draft v1.0, 2026-11-29.

## Identifier

| Item | Detail |
|---|---|
| Issuing body | Deutsche Aktuarvereinigung (DAV); Arbeitsgruppe Sterblichkeit |
| Current table | **DAV 2008 T** — Sterbetafel for Lebensversicherungen mit Todesfallcharakter (term-life / death-benefit products including Risikoleben) |
| Older / parallel | DAV 1994 T (the predecessor; used in the construction of the DAV 1997 I BU table — see `dav_bu_tables.md`); superseded for new business |
| Trend / generation modelling | DAV 2008 T includes a generation adjustment (sex-dependent age-shift) for secular mortality improvement |
| Smoker / non-smoker variant | **DAV 2008 T R** (Raucher) + **DAV 2008 T NR** (Nichtraucher) — published companion to the aggregate DAV 2008 T; derivation methodology + Raucheranteile (DE + international) + Übersterblichkeit Raucher; first published 2008-12-04 alongside the base Richtlinie |
| Adjacent | DAV "Hinweis Risikobewertung" (27 Jan 2025) — general substandard guidance (not diabetes-specific); referenced in `../../evidence_brief_mortality.md` §5.2 |
| Aktuar.de event-page entry point | `aktuar.de/de/veranstaltungen/angebot-und-buchung/detail/herleitung-der-sterbetafel-dav-2008-t-fuer-lebensversicherungen-mit-todesfallcharakter/` (the original event-listing entry) |
| Aktuar.de R/NR Fachinformation entry | `aktuar.de/de/wissen/fachinformationen/detail/raucher-und-nichtrauchersterbetafeln-fuer-lebensversicherungen-mit-todesfallcharakter/` (the R/NR detail page) |

### Source documents consulted

| Document | Original / pub. date | Pages | Role |
|---|---|---|---|
| DAV 2008 T Richtlinie (original) | 8 Jul 2008 (Original-Richtlinie der DAV-Lebensversicherung-AG) | 55 | The original *Herleitung der Sterbetafel DAV 2008 T für Lebensversicherungen mit Todesfallcharakter*. Beobachtungszeitraum **2001–2004**. Datenbasis: Versichertenbestände mit Todesfallrisiko bei öffentlichen Versicherern (sowie Folgematerial; s. §1) |
| DAV 2008 T Richtlinie (2022 re-affirmation) | 29 Nov 2022 (Re-Affirmation durch DAV-Vorstand) | 49 | Wortgleiche Re-Affirmation des Original-2008-Richtlinientexts; ersetzt die Versionen vom 4.12.2008 und 5.10.2018. Beobachtungszeitraum unverändert 2001–2004. Bestätigt die fortgesetzte fachliche Aktualität. |
| R/NR Richtlinie (2022) | 29 Nov 2022 (Re-Affirmation durch DAV-Vorstand) | 59 | *Raucher- und Nichtrauchersterbetafeln für Lebensversicherungen mit Todesfallcharakter* — die R/NR-Companion-Richtlinie. Enthält die getrennten Tafeln **DAV 2008 T R** + **DAV 2008 T NR**, Methodik zur Herleitung aus der Aggregat-Tafel, Raucheranteile DE + international, Übersterblichkeit Raucher, Anhänge mit Netto-Beiträgen für Raucher und Nichtraucher. |
| DGVFM Band 4 | (DGVFM-Schriftenreihe, Band 4, *Lebensversicherungsmathematik*) | 56 | DGVFM-Lehrbuch (Schulmaterial / Kopiervorlage) mit der DAV 2008 T-Tafel als Anhang B. Nicht primäre Aktuarsquelle, aber die einzige der vier hier mit den **tabellierten qx-Werten in zugänglicher Form**; nützlich für die spätere Numerik-Extraktion. |
| R/NR Richtlinie Anlage (XLSX; not re-obtained) | 29 Nov 2022 (Begleit-Anlage zur 2022er R/NR-Richtlinie) | — (Excel-Mappe) | **Maschinenlesbare numerische Anlage zur R/NR-Richtlinie**: qx-Grids für DAV 2008 T R und DAV 2008 T NR, Raucheranteile, Übersterblichkeits-Faktoren. **Direkter Numerik-Einstieg** — kein Umweg über das DGVFM-Lehrbuch-Anhang-B nötig, sobald die XLSX-Strukturen kartiert sind. |

## ✅ qx grid extracted (2026-08-11) — `dav_2008_t_qx.csv`

**Two construction facts from the Richtlinie that constrain any use of this table** (verified against the 2022 re-affirmation of the Richtlinie): **(1)** it is a **Schlusstafel** — built from **policy year 6+** *"zur Eliminierung von Selektionseffekten"*, hence post-selection by design, with **no select variant**; **(2)** insured data underlie only the **zentraler Altersbereich, ages 15–75** — *"die Sterbewahrscheinlichkeiten der Randbereiche basieren auf Bevölkerungsdaten"*, with extrapolation above 100. Any insured-vs-population comparison is therefore **meaningless outside 15–75** (it becomes population ÷ population) and **understates the gap for newly underwritten lives**. Incidental but telling: raw insured data at high ages showed mortality *above* population, driven by **Sterbegeldversicherungen** written largely without Risikoprüfung — which is why those ages were excluded.

**[`dav_2008_t_qx.csv`](dav_2008_t_qx.csv)** — 244 rows (ages **0–121 × male/female**), 11 columns, parse-clean.

| Column | Content |
|---|---|
| `sex`, `age` | `m`/`f`, 0–121 |
| `raucheranteil`, `raucheruebersterblichkeit`, `nichtraucherfaktor` | the R/NR derivation inputs (%, %, factor) |
| `q2_aggregat`, `q2_nichtraucher`, `q2_raucher` | **Sterblichkeit 2. Ordnung** |
| `q1_aggregat`, `q1_nichtraucher`, `q1_raucher` | **Sterblichkeit 1. Ordnung** (Zuschlag 34% aggregate / 45% R-NR) |

**Source**: Anhang 1a (Männer) and 1b (Frauen) of the **DAV-Fachgrundsatz (Richtlinie) *„Raucher- und Nichtrauchersterbetafeln für Lebensversicherungen mit Todesfallcharakter"*, Köln, 29. November 2022** — 59 pp. Every `§` reference in this section is to *that* document, **not** to the base DAV 2008 T Richtlinie. Available from aktuar.de (`/content/PDF/Fachwissen/2022-11-29_DAV-Richtlinie_Herleitung_DAV2008T_R_NR.pdf`).

**The aggregate DAV 2008 T is in this document** — the R/NR annexes carry the Aggregat column alongside the R and NR columns, in both orders. No separate extraction from the base Richtlinie or the DGVFM Anhang B was needed.

**Verification**: every row satisfies `q1 = min(1, q2 × factor)` to <5×10⁻⁶ — **0 of 244 rows fail**, with the terminal-age cap (qx = 1 at ages 119–121 m / 120–121 f) accounted for. Two independent arithmetic relations per row, so a parse error would almost certainly have surfaced.

### The finding worth carrying: sub-tables cost 10 extra points of Irrtumszuschlag

Both loadings decompose multiplicatively onto the same Schwankungszuschlag, which the R/NR Richtlinie **§5.4.1** states explicitly is **identical (7.4%) for the aggregate and the R/NR tables** (*„Der Schwankungszuschlag unterscheidet sich mit 7,4% … nicht von dem Schwankungszuschlag der Aggregattafel"*):

| Tafel | Schwankung | **Irrtum** | Total 1. Ordnung |
|---|---|---|---|
| Aggregat DAV 2008 T | 7.4% | **25%** | 1.074 × 1.25 = **34%** |
| DAV 2008 T R / NR | 7.4% | **35%** | 1.074 × 1.35 = **45%** |

*(The 25% / 35% Irrtumszuschläge are **derived** from the printed totals and the stated 7.4% Schwankungszuschlag via the §2.4 formula `q^{1.Ord} = q × (1 + s_α) × (1 + r)`, not quoted directly — 1.074 × 1.25 = 1.3425 and 1.074 × 1.35 = 1.4499, matching the annex column headers' 34% and 45%.)*

**§5.4.2** of the same Richtlinie gives the reason: splitting the collective introduces three estimation risks the aggregate does not carry — that the Raucheranteil was set too high, and that the Übersterblichkeit is in reality either larger or smaller than assumed (each unsafe for one of the two tables).

**Direct CRS consequence.** This is a DAV-sanctioned, quantified precedent for what a **biomarker-stratified sub-table** would cost in prudence: **+10 percentage points of Irrtumszuschlag over the aggregate**, because you are splitting on an estimated share and an estimated relativity. It bears on the sub-table-vs-modifier choice in [`allianz_tarif_ld0u.md`](allianz_tarif_ld0u.md) and on assumptions [A5](hr_to_premium_bridge.md#a5) / [A5b](hr_to_premium_bridge.md#a5b) in [`hr_to_premium_bridge.md`](hr_to_premium_bridge.md) — and it is an argument *for* the §6.6.2 Underwriting-Bedingungen modifier route, which does not incur it.

### Which table an applicant is actually priced in — and why it matters upstream

*(Sex is **not** one of the axes — German life insurance has been unisex since Test-Achats, so the male/female columns below are inputs to a blend, not rating cells. See [`unisex_tarifierung.md`](unisex_tarifierung.md).)*

**Individually underwritten term life does not price off the Aggregat.** Smoking is asked on the health questionnaire, the applicant is classified, and they pay the **R** or the **NR** rate; the DAV published the companion tables because that is how the market works. The Aggregat is a *derived blend* under an assumed Raucheranteil (`raucheranteil` in `dav_2008_t_qx.csv` — ~31% male / 22% female at age 30), and its proper uses are **collective and no-underwriting business**, the DAV reference table, and **DAV 2021 I's active-life mortality basis on the BU side** (§ below).

This is load-bearing for the [A2](hr_to_premium_bridge.md#a2) re-basing. Measured against the Aggregat, the population-to-insured factor k is ≈1.54 over ages 30–55; against **Nichtraucher** it is **≈2.10**, because that comparison carries the smoking-mix difference as well as underwriting selection. Wei 2025's parity stratum is **non-smoking by construction** (smoking is one of its eight risk factors), so NR is its standard class and 2.10 is the applicable figure. Derivation and the three-class series: [`hr_to_premium_bridge.md`](hr_to_premium_bridge.md) §2.

⚠ Note the asymmetry in evidential status: the **Aggregat is observed**, the **R and NR tables are derived from it** under assumed Raucheranteil and Übersterblichkeit. k(NR) therefore inherits an assumption k(Aggregat) does not — the same estimation risk the DAV prices at +10 pp of Irrtumszuschlag above.

> The numerical XLSX Anlage to the R/NR Richtlinie was not re-obtained; it was not needed, since the PDF annexes carry the same grids.

## Construction methodology

DAV 2008 T is the German actuarial-society-derived **base mortality table** for term-life / death-benefit products — the Risikoleben analogue of DAV 2021 I on the BU side. Structure (verified from the source PDFs; qx numerics in `dav_2008_t_qx.csv`):

1. **Sex-dependent qx tables** by age (typically age 0 through 110+).
2. **Aggregate** vs **select** (typically a select period of ~5 years post-issue, reflecting underwriting selection effects).
3. **Tafeln 1. Ordnung** (with explicit safety margins — Sicherheitszu-/-abschläge, used for HGB reserving and premium calculation) vs **Tafeln 2. Ordnung** (best-estimate-*leaning* starting point — published with implicit margins from smoothing, extrapolation, late-claim correction; companies derive their formal Solvency II Best Estimate by backing out those implicit margins from 2. Ordnung — see derivation diagram in §"Derivation chain" below and `solvency_ii.md`).
4. **Trend / generation factors** modelling secular mortality improvement over time.
5. **Underlying data pool**: reinsurer pool data (Munich Re / Gen Re / Swiss Re — the same pool basis used in the DAV 2021 I BU derivation per the BU-RGen 2021 PDF; see `dav_bu_tables.md`). Beobachtungszeitraum 2001–2004 (Original 2008 Richtlinie, §1; verbatim verified in both the 2008 and the 2022 re-affirmation).
6. **Raucher / Nichtraucher** sub-tables (DAV 2008 T R + DAV 2008 T NR) — derived from the aggregate via a Raucheranteil-Übersterblichkeit decomposition; methodology in the 2022-11-29 R/NR Richtlinie. Raucheranteile sourced from the Herleitungsbestand selbst, deutsche Bevölkerungsdaten, und internationale Vergleichsquellen. Relevant für CRS sobald die T1D-CGM-Population einen vom Bevölkerungsdurchschnitt abweichenden Raucheranteil aufweist (DPV-Daten dazu wäre die natürliche Bezugsquelle).

DAV 2021 I (BU side) explicitly **uses DAV 2008 T-Aggregat 2. Ordnung as its active-life mortality basis**, adjusted by a sex-specific age-independent factor — so DAV 2008 T is also the active-mortality substrate for current BU pricing.

### Derivation chain — 2. Ordnung as the pivot

The 1. Ordnung / 2. Ordnung / Best Estimate triple is a common source of confusion because the derivation is **not linear**: the published 2. Ordnung tafel sits at the pivot, and *both* 1. Ordnung *and* the formal Solvency II Best Estimate are derived **from** it, in opposite margin-directions.

```
Pool-Rohdaten (DAV 2008 T: 2001–2004)
        │
        │   Glättung, Extrapolation, Spätschadenkorrektur  (Kapitel 2)
        ▼
   Sterbetafel 2. Ordnung   ←── enthält *implizite*, teilweise nicht
        │                        quantifizierbare Sicherheit aus den
        │                        Glättungs-/Extrapolationsschritten
        │                        — keine *expliziten* Zuschläge
        │
        ├──────────────────────────────────────────────────────┐
        │                                                       │
        │  + explizite Sicherheitszuschläge                     │  − implizite Margen aus
        │    (Schwankung 7,4 %; Irrtum 10 % bzw. 25 %;          │    Glättung etc. herausrechnen
        │    gesamt 18 % oder 34 %; Kapitel 4)                  │    (Unternehmens-individuell)
        ▼                                                       ▼
   Sterbetafel 1. Ordnung                              Best Estimate (Solvency II / IFRS)
        ↑                                                       ↑
        HGB-Reservierung;                              Solvency-II-Best-Estimate-Input;
        Prämienkalkulation;                            Embedded-Value-Konstruktion;
        verbindlich vorsichtig                         keine expliziten **und** keine
                                                       impliziten Margen
```

Verbatim aus der DAV-2008-T-Originalrichtlinie S. 24, §4 *"Sicherheitszuschläge und Tafel 1. Ordnung"*:

> *"Zur Konstruktion der Sterbetafel 1. Ordnung wird die in Kapitel 2 hergeleitete Sterbetafel 2. Ordnung mit Sicherheitszuschlägen versehen."*

#### Margen-Hierarchie

| Ebene | explizite Margen | implizite Margen | Wofür verwendet |
|---|---|---|---|
| **Sterbetafel 1. Ordnung** | ja (Schwankungs- + Irrtumszuschlag, 18 % bzw. 34 %) | ja (von 2. Ordnung geerbt) | HGB-Reservierung; Prämienkalkulation |
| **Sterbetafel 2. Ordnung** *(DAV-publizierter Pivot)* | nein | ja (aus Glättung / Extrapolation / Spätschadenkorrektur) | DAV-publizierte Basis; Ausgangspunkt sowohl für 1. Ordnung **als auch** für Best Estimate |
| **Best Estimate** *(Solvency II / IFRS / Embedded Value)* | nein | nein (vom Unternehmen herausgerechnet) | Solvency-II-Technical-Provisions Best-Estimate-Input; IFRS-17-Fulfilment-Cash-Flows-Best-Estimate; Embedded-Value-Realistic-Assumptions |

#### Terminologische Notiz

DAV-Dokumente sprechen umgangssprachlich von der 2. Ordnung als *"Best-Estimate-leaning"* — sie ist die **beste verfügbare DAV-publizierte Schätzung ohne explizite Margen**, aber **nicht** der formale **Solvency II Best Estimate**, weil sie noch implizite Margen aus Glättung etc. trägt. Diese Unterscheidung ist für Solvency-II-Best-Estimate-Konstruktionen (siehe `solvency_ii.md`) wesentlich: das Unternehmen muss die impliziten 2.-Ordnung-Margen identifizieren und herausrechnen, um einen formalen Best Estimate herzuleiten.

#### Konkrete Zahlen aus der DAV-2008-T-Originalrichtlinie (Kapitel 4, S. 24–34)

| Komponente | Höhe | Begründung |
|---|---|---|
| **Schwankungszuschlag** | **7,4 %** alters- und geschlechtsunabhängig | statistische Modellbestands-Schwankung bei 95 %-Sicherheitsniveau |
| **Irrtumszuschlag — Komponente 1** | **10 %** | Parameterschätzungs-Unsicherheit (immer anzusetzen) |
| **Irrtumszuschlag — Komponente 2** | zusätzliche **15 %** | Pandemie- / Außerordentliches-Szenario; bei Bestand mit geringer Pandemie-Exposition entbehrlich |
| **Gesamt-Sicherheitszuschlag 1. Ordnung über 2. Ordnung** | **18 %** (Komponente 1 nur) oder **34 %** (volle Komponenten) | alters- und geschlechtsunabhängig prozentual |

Diese Zahlen sind das, was die 1. Ordnung *über* die 2. Ordnung legt — und damit das, was beim Solvency-II-Best-Estimate-Vergleich gegen Reserven *aus* der 2. Ordnung *zusätzlich* zurückzurechnen wäre (zusammen mit den unternehmens-individuell zu identifizierenden impliziten 2.-Ordnung-Margen).

## Diabetes-relevant content

DAV 2008 T is **population-aggregate** — no diabetes-specific sub-table. Diabetes loading is a per-insurer / per-reinsurer underwriting overlay on top of the base mortality, analogous to the BU side:

- Standard mass-market Risikoleben surcharges for T1D: 100–200% above standard, or rejection (`../../evidence_brief_mortality.md` §1.1).
- The Allianz-Diabetikertarif (Tarif LD0U; see `allianz_tarif_ld0u.md`) applies HbA1c-band loadings on top of an unstated base mortality (the standard-product check in `hr_to_premium_bridge.md` §6.1 is consistent with a DAV 2008 T-based unisex tariff).
- A CRS-type overlay would extend the per-insurer loading with CGM-metric resolution within each HbA1c band.

## Numerical baseline

The qx grid (ages 0–121, sex-specific, Aggregat/NR/R, 1. and 2. Ordnung) is in [`dav_2008_t_qx.csv`](dav_2008_t_qx.csv); the Sicherheitszuschläge (7.4% Schwankung; 10% / +15% Irrtum; 18% or 34% total, 45% for R/NR) are stated above. Generation factors / annual trend assumptions are **not extracted** (`requires verification`).

## Application to T1D + CGM-band thresholds

The CRS-band mortality loading layers onto DAV 2008 T:

- **Base mortality**: DAV 2008 T (1. Ordnung for HGB reserving and premium; 2. Ordnung as the Solvency II Best-Estimate input — see `solvency_ii.md`).
- **× diabetes / HbA1c-band multiplier**: per-insurer; Allianz-Tarif-LD0U publishes this implicitly through its six HbA1c bands (see `allianz_tarif_ld0u.md`).
- **× CGM-band crediting / loading**: the indicative CRS Green ("standard ± 25%" — not supported against the insurer's standard class once re-based, see `hr_to_premium_bridge.md` §2.1) / Amber (+50–100%) / Red (+150–200%) structure (`../../evidence_brief_mortality.md` §3.2), with anchors Kim 2026 (CGM users vs non-users, aHR 0.38/0.44, 1.6-y median follow-up) and Wei 2025 zero-risk-factor → no excess vs the general population.
- The **RGA precedent** (Rengachary & Garfield, *CGM: Insurance Implications*, Dec 2021; see `reinsurer_methodologies.md` and `../../evidence_brief_mortality.md` §3.2) — TIR >80% → **crediting adjustment could be considered** — is a published reinsurer statement in the direction of a Green-band credit *on top of* the DAV 2008 T base.

## Methodological precedent — R/NR as template for biomarker-stratified sub-tables

The R/NR companion Richtlinie (DAV 2008 T R + DAV 2008 T NR; see Source documents on file) demonstrates that the DAV is willing to publish **derived sub-tables** based on observable, mortality-relevant attributes — not just to maintain the population-aggregate table. The decomposition is a binary mixture: given (a) the prevalence of the attribute in the underlying data pool, (b) its prevalence in the target population, and (c) the excess-mortality ratio between the two strata, the aggregate `q_x = w · q_x⁺ + (1−w) · q_x⁻` resolves into separate stratum tables under an Übersterblichkeits-Constraint `q_x⁺ = κ(x) · q_x⁻`. Mechanically the same decomposition applies to any binary observable attribute including "Diabetiker ja/nein".

### Why binary Diabetiker / Nicht-Diabetiker stratification is the wrong frame

Three structural differences from the R/NR case:

1. **Diabetes is not a binary attribute.** T1D and T2D have substantially different mortality profiles (reported T1D SMR ≈2–5×; T2D ≈1.5–2× at older ages — ranges quoted from general knowledge, [requires verification] against the mortality evidence files). Within T1D, the mortality spread by glycaemic-control quality (HbA1c <7 % vs ≥9 %) is itself a factor 2–3×. An aggregate "Diabetiker-Tafel" averaged across T1+T2 × all HbA1c bands × all complication states × all CGM-using/non-using would average away exactly the variance that underwriting needs to price. The Kim 2026 within-CGM-user GMI/CV-suboptimal aHR 1,82 spread (see `../../evidence/kim_2026_diabetologia_analysis.md` §1.5) is precisely this within-group variance.
2. **Diabetes excess mortality is modifier-dependent in a way smoking is not.** Smoker excess mortality is well-characterised and relatively stable across age, sex, and calendar time. Diabetes excess mortality depends heavily on type, duration, complications, control quality, and CGM/AID use — Kim 2026 reports an aHR of 0.38–0.44 for CGM users vs non-users (an adjusted association, 1.6-y median follow-up, Korean cohort), i.e. a large spread within the diabetes population associated with CGM use. A single excess-mortality factor κ would be a misleading aggregation.
3. **Pool prevalence and stratification stability.** In the DAV 2008 T 2001–2004 pool, diabetes prevalence at term-life underwriting ages (30–50) is small, especially T1D — sub-table estimation would be statistically fragile. Raucheranteile in the same pool are orders of magnitude more frequent and more stably measurable.

To our knowledge **no major actor publishes a DAV-style Diabetiker-Sub-Tafel.** The DAV "Hinweis Risikobewertung" (27 Jan 2025) gives general substandard-rating guidance covering diabetes among many conditions but does not derive a separate diabetes mortality table. Reinsurers (Munich Re, Hannover Re, Gen Re — see `reinsurer_methodologies.md`) reportedly maintain proprietary substandard-rating multipliers that operate as `DAV 2008 T × per-applicant diabetes-loading factor` — a per-applicant rating mechanism, not a population sub-table. Allianz-Tarif-LD0U (see `allianz_tarif_ld0u.md`) applies HbA1c-band loadings to each applicant individually rather than presenting itself as a derived Diabetiker-Tafel. The institutional structure appears to be per-applicant, which is where the priceable variance lives.

### Where the R/NR precedent does become load-bearing

The methodological precedent argument is **not** "DAV should publish a Diabetiker-Aggregat-Tafel" — that would average away the relevant variance. It is **forward-looking** along the biomarker-resolution axis:

> Once the CRS-using CGM population reaches sufficient size and consistent observation duration, a published companion sub-table set — provisionally **DAV 2008 T CRS-Green / CRS-Amber / CRS-Red**, analogous to R / NR but with continuous CGM-metric-binned strata rather than a single binary attribute — would be a possible successor structure to today's per-applicant rating practice. The strata are observable (CGM time-series), the excess-mortality multipliers are empirically anchored (Kim 2026 within-CGM-user aHR 1.82 suboptimal-vs-not; RGA TIR >80 % crediting remark in `reinsurer_methodologies.md`), and the institutional template exists (R/NR Richtlinie). The within-band question (does variability rank risk within a good mean?) is unevidenced — see `crs_calibration.md` §4.

This frames the CRS not just as an argument for better data but as pointing to the DAV-conforming form into which better data could flow. The CRS-band structure (`../../evidence_brief_mortality.md` §3.2) is a candidate for such a population table; the R/NR precedent is the institutional bridge from today's proprietary rating multipliers to a possible published companion.

### Caveats on the framing

- **Sample-size threshold matters.** Until the CRS-using population pool is large enough to support stratum-stable mortality estimates (in the spirit of the DAV 2001–2004 sample's adequacy for R/NR), the framing remains aspirational. The Korean Kim 2026 cohort (n = 17,018 with 27,427 person-years; see analysis memo) is in the right ballpark for an international precedent but not yet for a German DAV-quality derivation.
- **Continuous-binning vs binary attribute.** R/NR is a binary decomposition; CRS-bands are at minimum a 3-state quantisation of an underlying continuous biomarker score. The mixture decomposition generalises (a multinomial extension `q_x = Σ w_k · q_x^k`) but the DAV methodology document for such a multi-stratum derivation does not yet exist as a public Richtlinie.
- **The CRS-Red band may not benefit from the published-table form.** The strongest precedential case is for the Green band (per the RGA crediting-adjustment logic — see `reinsurer_methodologies.md`); the Amber and Red bands map onto existing substandard-rating practice and are arguably better served by per-applicant rating than by sub-tables.

## Sourcing classification

| Sub-source | Classification |
|---|---|
| DAV 2008 T documentation (aktuar.de) | **Publiziert** — public |
| Per-insurer diabetes loadings on top of DAV 2008 T | **Proprietär** |
| Underlying reinsurer pool data | **Proprietär** (pool); the derived table itself is publiziert |

## Confidence tag

Current file: **structural framing + source documents consulted**. Identifier set, source-document tracking, observation period (2001–2004), the R/NR companion structure and the qx grid are verbatim-verified against the source PDFs. Trend-/Generation-Faktoren remain `requires verification`.

## Open questions / pending verifications

- **Trend-/Generation-Faktoren** — not extracted; the DAV Richtlinien carry them in their Anhang.
- **DAV Hinweis Risikobewertung** (27 Jan 2025) — referenced in `../../evidence/mortality_public_data.md`; the PDF is not text-extractable and needs careful handling.
- **DAV 2008 T successor / refresh** — the 2022-11-29 Vorstand re-affirmation confirms the 2008 Richtlinie remains in force unchanged; no parallel "2021"-style refresh on the mortality side. The DGVFM-Band-4 continues to use DAV 2008 T as the reference table for Risikolebensversicherung.
- **Generation-mortality model details** — relevant for whole-life vs term-life pricing of the CRS-band cohort.

## Consumed by

- `../../evidence_brief_mortality.md` §3.2 (CRS bands — Risikoleben loading), §5.2 (DAV actuarial framework), §7.
- `crs_calibration.md`.

## Cross-links

- BU-side companion: `dav_bu_tables.md` (which uses DAV 2008 T-Aggregat as its active-mortality basis).
- Precedent product layering loadings on top of the base mortality: `allianz_tarif_ld0u.md`.
- Reinsurer methodologies (the loading-overlay layer): `reinsurer_methodologies.md`.
- Solvency II / Best-Estimate context: `solvency_ii.md`.
