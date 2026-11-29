# DAV BU Tables (C2)

The DAV-published BU actuarial framework that German BU insurers and reinsurers use as the substrate for occupational-disability pricing. Numerical content integrated 2026-05 from the full DAV-Hinweis BU-RGen 2021 text (consulted, not redistributed). Working draft v1.0, 2026-11-29.

## Identifier

| Item | Detail |
|---|---|
| Issuing body | Deutsche Aktuarvereinigung (DAV); Arbeitsgruppe "Biometrische Rechnungsgrundlagen", Unterarbeitsgruppe "BU-Rechnungsgrundlagen" (commissioned end-2018) |
| Table produced | **DAV 2021 I** — BU reserving table, successor to **DAV 1997 I** |
| Publication | DAV-Hinweis "Herleitung der DAV 2021 I" (BU-RGen 2021) |
| Publication date | 26 January 2022 |
| Source URL | `aktuar.de/content/PDF/Fachwissen/2022-01-26_DAV-Hinweis-BU-RGen-2021.pdf` |
| Status | **retrieved + extracted** (166 pp.; full text consulted, not redistributed) |
| Predecessor | DAV 1997 I (based on 1989–1991 data; >30 yrs old by 2021); interim review table ÜT 2012 I |

## Construction methodology

DAV 2021 I is a **sex-dependent** four-decrement BU table set. The four Ausscheideordnungen (decrements):

1. **Inzidenzen** (disablement probabilities / Invalidisierungswahrscheinlichkeiten) — §2.
2. **Aktivensterblichkeit** (active-life mortality) — §3. *Not* separately pool-derived; the DAV 2008 T-Aggregat 2. Ordnung mortality table was adjusted by a sex-specific, age-independent factor, since active mortality has limited net-premium influence.
3. **Reaktivierungen** (reactivation / recovery from disability) — §4.
4. **Invalidensterblichkeit** (disabled-life mortality) — §5.

**Data basis**: pooled individual-business BU data from **Gen Re, Munich Re, and Swiss Re** (§1), plausibilised against GDV Invaliditätsversicherung data and DRV Erwerbsminderung statistics. Incidence derivation restricted to policies with ≥5 years elapsed duration; standalone "Selbständige Berufsunfähigkeitsversicherung" now included alongside BU riders. Number-weighted (not annuity-weighted) analysis throughout.

**Three table layers** (§6) — the distinction matters for the CRS-loading mapping:

| Layer | German | What it is |
|---|---|---|
| Raw | rohe Eintrittswahrscheinlichkeiten | observed pool probabilities, age-smoothed |
| **2. Ordnung** (2nd order) | Tafel 2. Ordnung | best-estimate-leaning; smoothed/extrapolated + late-claim correction; contains *some* implicit, partly-unquantifiable safety |
| **1. Ordnung** (1st order) | Tafel 1. Ordnung | 2. Ordnung + **explicit Sicherheitszu-/-abschläge**; this is the HGB-reserving table |
| Best Estimate | — | no explicit *or* implicit margins; company-specific; the Solvency II / IFRS / Embedded-Value concept (§6.6) |

**Purpose split (which layer serves what):** the **1. Ordnung** (prudent, *with* Sicherheitszuschläge) is the **HGB-Deckungsrückstellung** table, and the same prudent basis anchors **Prämienkalkulation** (Bruttoprämie) — the "premium / statutory-reserving" world. The **Best Estimate** (margin-free, realistic) is the **Solvency II / IFRS 17 / MCEV valuation** world (technische Rückstellungen + SCR), *not* pricing. The CRS is **first a pricing instrument**; whether it is expressed as a margin-free best-estimate modifier (with a capital-efficiency upside) or **carries its own safety margins** is a **reinsurer-treaty design choice**, not fixed. Full distinction + the CRS bridge: `dav_best_estimate_lv.md` §"Purpose — which table serves which valuation world".

The actual age-by-age table grids are in **Anhang 1 "Tafelwerk" (p.105+)** of the source PDF — not transcribed here; the knowledge-tier file records structure + headline magnitudes, with the full grids in the source PDF for a future granular pass.

## Diabetes-relevant content

| Finding | Detail | Confidence |
|---|---|---|
| No diabetes-specific stratification | DAV 2021 I is population-aggregate; diabetes loading is a per-insurer underwriting choice, not built into the DAV table | registry-derived (confirmed in source) |
| **Substandard lives are in the pool** | Unlike earlier tables, policies *with loadings and exclusions* (Zuschläge und Ausschlüsse) were NOT excluded from the DAV 2021 I derivation (§6.6.2) → the aggregate already contains some impaired-life experience as an implicit margin | registry-derived |
| Occupational dimension exists | Anhang 6 analyses the 25 most common 2-digit KldB-1992 occupation codes (79% of occupation-coded Bestandsjahre); A/E analysis by occupation in Abbildung 12 | registry-derived; per-class relativities are in chart form, not text-extractable |
| No published DAV diabetes BU-table | Confirmed; numerical diabetes rating tables remain reinsurer IP (`reinsurer_methodologies.md`) | registry-derived |

The "substandard lives retained in pool" point is doubly relevant: it means the DAV aggregate is *not* a clean standard-lives baseline, and it means the reinsurers (Gen Re/Munich Re/Swiss Re) already hold the loaded-life BU experience that a T1D-specific analysis would need — the proprietary data a T1D-specific analysis would need.

## Numerical baseline

### The headline DAV 2021 I vs DAV 1997 I comparison (§7.2; 1. Ordnung, 0.25% discount, monthly annuity)

The single most dossier-relevant finding — **disability annuity present values rose dramatically for young-onset disability**, because under modern experience the disabled stay disabled / live longer as disabled (the Invalidenausscheideordnungen changed most):

| Invalidisation age | Disability-PV change DAV 2021 I vs 1997 I (men) | (women) |
|---|---|---|
| 15 (end-age 65) | **+96%** (16.42 vs 8.36) | **+126%** (20.67 vs 9.13) |
| 20 (end-age 65) | +61% | +82% |
| 25 (end-age 65) | +32% | +46% |
| 35 (end-age 65) | +3% | +7% |
| 40+ (end-age 65) | ≈0% to slightly negative | similar |

Net premiums (§7.2, Tabelle 12): **mostly lower** under DAV 2021 I, *but higher for young entry ages + short end-ages* — e.g. end-age 55, entry age 15, 40-yr term: men +25%, women +42%.

**Interpretation for the dossier**: modern actuarial experience now recognises that a young person who becomes occupationally disabled carries a much larger reserve/cost than the 1997 table assumed. That *raises the value of correctly identifying low-disability-risk young applicants* — precisely the young, well-controlled T1D applicant the CRS targets. Mispricing a young T1D life in either direction is now more consequential than under the old table.

### Illustrative incidence example (NOT the published baseline)

The source uses an **illustrative example** (§ around Tabelle 3) to show how splitting an aggregate table into risk groups steepens incidence — these are *not* the published DAV 2021 I incidence values:

| Tafel | i₁₅ | i₇₀ | i₇₀/i₁₅ | mean rise/yr |
|---|---|---|---|---|
| Aggregat (illustrative) | 2‰ | 50‰ | 25 | 6.0% |
| Above-average risk (illustrative) | 2.73‰ | 83.43‰ | 30.6 | 6.4% |
| Below-average risk (illustrative) | 0.91‰ | 27.81‰ | 30.6 | 6.4% |

The takeaway is structural, not numerical: **both split tables are significantly steeper than the aggregate** — i.e. risk-group differentiation widens the incidence gradient with age. This is the exact actuarial logic the CRS Green/Amber/Red banding applies. The real age-by-age incidence values are in Anhang 1.

## Application to T1D + CGM-band thresholds

The CRS-band loading structure maps onto DAV 2021 I as follows:

| CRS Band | Treatment relative to DAV baseline | Empirical anchor |
|---|---|---|
| Green (TIR ≥70%, TBR <4%, CV <30%, no complications, AID, ≥70% adherence) | Indicative "Standard ± 25%" — ⚠ not supported against the insurer's standard class once re-based (`hr_to_premium_bridge.md` §2.1: parity anchors land at ≈1.03–2.10× DAV 2008 T; BU not re-based at all) | Wei 2025 zero-factor → no excess vs general population (mortality, T1D); Kim 2026 CGM users vs non-users aHR 0.38–0.44 (mortality, 1.6-y median follow-up) |
| Amber (intermediate) | +50–100% (indicative) | Kim 2026 suboptimal-within-CGM-user aHR 1.82; Wei 1–2 factors HR 1.41–1.90 (all mortality anchors; no BU anchor) |
| Red (poor control / complications) | +150–200% or decline (indicative) | Wei ≥3 factors HR 2.86 |

**Where CRS plugs in**: the CRS is first a **pricing** instrument (better, differentiated premiums for the well-controlled subgroup). Actuarially it maps most naturally to the company-specific **best-estimate modifier** slot — DAV 2021 I explicitly lists *Berufsgruppe, underwriting conditions, and Karenzzeiten* as such modifiers, and a CRS glycaemic-quality factor would sit alongside occupation there — **but that placement is not fixed**: safety margins can be built into the CRS relativities themselves rather than left to the surrounding table, and the margin-free-best-estimate-vs-prudent-loading split is a **reinsurer-treaty decision**. Expressing it at the best-estimate layer has the *upside* of also lowering Solvency II technische Rückstellungen / SCR (capital efficiency), but that is not the CRS's home — pricing is. The mortality-side analogue is in `dav_mortality_tables.md`.

### Rating axes: occupation, not smoker — the mortality ⇄ BU asymmetry

**Verified against the primary source (DAV-BU-RGen 2021):** the basis differentiates by **Alter, Geschlecht, Invaliditäts-/Selektionsjahr**, and — as the company-specific Best-Estimate risk factors (**§6.6.2**) — **Abstrakte Verweisbarkeit · zugrundeliegende Hauptversicherung · Berufsgruppe · Underwriting-Bedingungen · vereinbarte Karenzzeiten**. **Smoker status is *not* a differentiation axis:** "Raucher"/"Nichtraucher" appears **zero times** as a risk factor in the document (the only three "…raucher" hits are all *Ver­braucher­schutz*). Smoking, if it enters at all, does so only *inside* individual **Underwriting-Bedingungen** at application — never as a systematic tariff/table axis.

This is the actuarial confirmation of a **mortality ⇄ BU asymmetry**:

| | First-order tariff axis (table split) | Where the *other* factor sits |
|---|---|---|
| **Mortality (Risikoleben)** | **smoker / non-smoker** — standard, near-universal rate split (smoking ≈ doubles mortality; clean, occupation-independent) | occupation ≈ irrelevant → no split |
| **BU (Invalidität)** | **Berufsgruppe** — BU is *occupation-defined* (§6.6.2 + berufsgruppendifferenzierte Tafeln, Anhang 6) | smoking → only individual Underwriting-Bedingungen, no table axis |

**Why:** each product splits on its *causally first-order* axis — for mortality that is smoking (a direct, occupation-independent driver); for BU it is occupation (BU is defined relative to the specific job). Smoking's BU effect is diffuse (via COPD/CVD/cancer → BU) and confounded with occupation, so it never earned its own BU table axis.

**CRS implication (the smoker/non-smoker analogy resolves *per product*):**
- **Risikoleben:** the CRS slots in *like a smoker/non-smoker split* — an additional table-level rating factor alongside it; the analogy is direct.
- **BU:** the CRS is *not* a smoker-style table split but a **Best-Estimate modifier on the Berufsgruppe base table** (the §6.6.2 slot, alongside occupation/underwriting/Karenz). The occupation-independent-modifier framing (`../../evidence/occupational_class_bu_analysis.md`; `../../evidence_brief_reinsurance.md` §2.3) is the correct BU form.

The tariff mechanics are also simpler on the mortality side, which supports a mortality-first sequencing of calibration work.

**Operational precedent for a CRS BU modifier — the smoker BU surcharge (now evidenced: Gen Re RC 2023-3, verified at source).** Smoker/non-smoker differentiation in German BU is **not** a niche feature — a 2026-07 targeted verification confirmed it is a market majority. Per Gen Re's NetLetter *„Risikomerkmal Raucherstatus – gesellschaftlich akzeptiert, aber von der Branche vernachlässigt?"* (RC 2023-3, Dec 2023; full text consulted, not redistributed; **full analysis: [`genre_rc23_3_raucherstatus_analysis.md`](genre_rc23_3_raucherstatus_analysis.md)**): **„Etwa drei Viertel der BU-Anbieter differenzieren inzwischen nach dem Raucherstatus"** — a market *majority* — though spreads vary widely (single-digit % to >20%; per-insurer figures as reported in a **Pfefferminzia trade-press analysis dated April 2020 (Dialog ~8%, Basler ~18%, Canada Life ~19%; InterRisk *SBU XL* and AXA *BU SBV* reported as non-differentiators) — about six years old, not independently checked, tariffs may have changed**, so treat them as illustrative, not current; the Gen Re "~¾ differentiate" market share is the more current (Dec 2023) anchor). The surcharge is still **not** a DAV table axis — there is no published smoker BU incidence table; it is a **company-specific multiplicative loading applied in the §6.6.2 *Underwriting-Bedingungen* slot**.

Gen Re's *published* method is the exact template for a CRS relativity and validates the dossier's model on three specifics (all verified verbatim against the source HTML):
1. **Incidence-only.** The split is applied **only to the BU-Eintrittswahrscheinlichkeiten (Inzidenzen)**; Gen Re examined reactivation, disabled-life and active-life mortality and found the premium effect small enough that *„bei Reaktivierung, Invaliden- und Aktivensterblichkeit weiterhin mit einer Aggregattafel kalkuliert werden"* kann — the whole effect is *auf die Inzidenzen umgelegt*. This is precisely the **i_smoker(x) = f · i(x)-on-incidence** form assumed here.
2. **Cause-decomposed, from the reinsurer's own pools.** The relativity is built from three BU-Ursachen — Herz-Kreislauf + Krebs (from Gen Re's **Critical-Illness** experience) + psychische Erkrankungen (an **age-/sex-independent factor of 1.2** as a conservative Übermorbidität estimate) — sourced from Gen Re's **BU-Pool + Sterblichkeitspool + CI-Versicherung**, not pure mortality analogy.
3. **Age-independent net factor.** Because the cancer (excess from ~age 40) and CVD (excess high at young ages) age-profiles offset, the net smoker relativity is representable *altersunabhängig*.

**This is the operational blueprint for the CRS on the BU side:** a reinsurer-derived, **incidence-only, cause-decomposed** relativity on the aggregate/occupation base — green/amber/red in place of smoker/non-smoker. It indicates a CRS would need *reinsurer-agreed relativities, not its own DAV table*, to be implementable — and that a public reinsurer precedent for this construction exists. *[Gen Re RC 2023-3 verified at source; full analysis in `genre_rc23_3_raucherstatus_analysis.md`; per-insurer spreads are trade-press datapoints.]*

## Sourcing classification

| Sub-source | Classification |
|---|---|
| DAV-Hinweis BU-RGen 2021 (the document) | **Publiziert** — public PDF |
| DAV 2021 I underlying pool (Gen Re/Munich Re/Swiss Re individual BU experience) | **Proprietär** — the pool itself is not public; only the derived DAV table + methodology are |
| Per-insurer applications + diabetes loadings | **Proprietär** — pricing-tool numerics |

## Confidence tag

- DAV 2021 I identity, methodology, four-decrement structure, data pool: **registry-derived** (published DAV methodology over a large reinsurer pool).
- Barwert / Nettobeitrag comparison figures (§7.2 Tables 10–12): **registry-derived** (published in the Hinweis; 1. Ordnung, stated assumptions).
- Illustrative incidence example: **labelled illustrative** — do not cite as the DAV baseline.
- Per-occupation relativities: **requires-verification** (in chart form, not text-extracted).

## Open questions / pending verifications

- **Full age-by-age incidence / reactivation / disabled-life-mortality grids** (Anhang 1, p.105+) — not transcribed here; a future granular pass can pull specific age-band values if the calibration document needs them.
- **Per-occupation A/E relativities** (Anhang 6 / Abbildung 12) — in chart form; would need careful figure reading or the underlying data.
- **GDV BU-Markt Hauptursachen split** — *not* in this document; DAV 2021 I is not cause-stratified. The per-Hauptursache shares the Axis-B files need are in `../invalidity/bu_ursachen/README.md` (GDV 2024 coarse aggregate; finer splits not published).
- **Diabetes-specific experience within the reinsurer pool** — held by Gen Re/Munich Re/Swiss Re; proprietary.
- **Mortality-side equivalent** — `dav_mortality_tables.md` (C1); DAV 2008 T is referenced here as the active-mortality basis.

## Consumed by

- `../../evidence_brief_reinsurance.md` §1.2 (Actuarial basis is undifferentiated — now sharpened: the public DAV substrate is DAV 2021 I, aggregate and occupation-aware but not diabetes- or glycaemic-stratified; the young-onset disability-PV finding strengthens the "mispricing young T1D is costly" argument).
- `../../evidence_brief_reinsurance.md` §3 (CRS bands) — the Best-Estimate insertion-point framing.
- `crs_calibration.md` — DAV 2021 I is the baseline the CRS bands modify.

## Cross-links

- Companion mortality tables: `dav_mortality_tables.md` (DAV 2008 T referenced here).
- Reinsurer methodologies (the pool contributors Gen Re/Munich Re/Swiss Re): `reinsurer_methodologies.md`.
- Allianz-Tarif-LD0U precedent: `allianz_tarif_ld0u.md`.
- Solvency II (Best Estimate is the SCR concept): `solvency_ii.md`.
- **Best-Estimate derivation methodology** (the two DAV Fachgrundsätze behind the "Best Estimate" rows above; §3.2.2 BU derivation, GLM-modifier machinery, data hierarchy, margin decomposition): `dav_best_estimate_lv.md`.
- Invalidity Axis-B baselines (the GDV Hauptursachen companion): `../invalidity/bu_ursachen/`.
