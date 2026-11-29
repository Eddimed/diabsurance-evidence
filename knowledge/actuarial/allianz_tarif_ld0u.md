# Allianz-Tarif-LD0U (C3) — the precedent product

The existing German specialised Risikolebensversicherung for people with diabetes — the **Allianz-Diabetikertarif**. It is the existing precedent product that a CRS-type CGM-resolved overlay would extend or compete with. Populated from `../../evidence_brief_mortality.md` §1.1, §6.1, §4.5, the Appendix sources table, and the product page. Working draft v1.0, 2026-11-29.

## Identifier

| Item | Detail |
|---|---|
| Trade name | **Allianz-Diabetikertarif** — *Allianz Risikolebensversicherung für Menschen mit Diabetes* |
| Technical tariff code | **Tarif LD0U** |
| Issuer | Allianz Lebensversicherungs-AG |
| Source URL | `allianz.de/vorsorge/risikolebensversicherung/diabetiker/` |
| Reinsurer | Not publicly disclosed |
| Status | structure + sample pricing on file; full rate grid not public |

## Construction methodology

Tariff structure (extracted from `../../evidence_brief_mortality.md` §1.1, §6.1, and the §4.5 Appendix row):

1. **Base**: standard DAV-2008-T-style life-insurance mortality, population-aggregate (see `dav_mortality_tables.md`).
2. **Risk overlay**: HbA1c band at inception (six discrete bands) plus a diabetes-duration adjustment.
3. **Annual adjustment mechanism**: *Beitragssenkungsoption* — re-submit HbA1c each year (value must be **no older than 3 months**; submission is voluntary). See §"The premium corridor" below — ⚠ **this is not a one-way ratchet**.
4. **No CGM resolution**: HbA1c-only; TIR / TBR / CV / AID status are *not* underwriting inputs. This is the biomarker-resolution gap a CRS-type overlay would address.

Structurally, Tarif LD0U represents the **per-applicant rating** instantiation of diabetes-related mortality differentiation — the "DAV 2008 T × HbA1c-band-loading factor" form. The conceptual alternative — a published derived sub-table set (a *Diabetiker-Companion* analogous to DAV 2008 T R / DAV 2008 T NR for smokers) — would shift the same information into a different actuarial container. See `dav_mortality_tables.md` §"Methodological precedent — R/NR as template for biomarker-stratified sub-tables" for why a binary Diabetiker/Nicht-Diabetiker sub-table would average away the relevant variance, and how the CRS-Green/Amber/Red sub-band structure could in time form a multi-stratum-companion analogue of R/NR.

## Diabetes-relevant content

The product accepts **all diabetes types** (T1D, T2D, prediabetes) — a broader population than the CRS scope (people with diabetes who use a CGM).

| Feature | Specification |
|---|---|
| Eligibility — diabetes types | All (T1D, T2D, prediabetes) |
| Eligibility — entry age | ≤ 74 years |
| Required documentation | Lab result or physician certification, ≤ 3 months old |

## Numerical baseline — the six HbA1c bands

The published HbA1c-band stratification (`../../evidence_brief_mortality.md` §6.1):

| Band colour | HbA1c range |
|---|---|
| White | < 7.00% |
| Green | 7.00 – 7.99% |
| Yellow | 8.00 – 8.99% |
| Orange | 9.00 – 9.99% |
| Red | 10.00 – 10.99% |
| Violet | ≥ 11.00% |

Plus: **disease-duration adjustment** at inception. **Annual *Beitragssenkungsoption*** — up to ~7.5% premium reduction per year, **bidirectional within a capped corridor** (below).

## The measured diabetes loading — four matched quote pairs, 2026-08

**The dossier's most direct pricing observation.** For each of four profiles the author obtained **two quotes from Allianz on the same day**: the standard product (*RLV Plus*) for a healthy non-diabetic, and the Diabetestarif for the same age, sum and term. **The ratio is the diabetes loading with essentially everything else cancelled** — same carrier, same moment, both *Zahlbeiträge*, identical age/sum/term. No expense assumption, no Brutto/Zahl uplift, no mortality-trend assumption, and [A2](hr_to_premium_bridge.md#a2) never enters.

**Result: n = 4 matched quote pairs, one tool, one day, HbA1c band not recorded.** All €100,000, monthly Zahlbeitrag, non-smoker; different ages, terms and diabetes durations. **Diabetes loading 1.92× to 2.84×; implied HR vs the general population 0.89–1.33** (A3 ≈ 1). Individual quotes (ages, terms, prices) are not reproduced.

*Implied HR = loading ÷ k(NR) over that policy's own age span, from [`dav_2008_t_vs_population_k.csv`](dav_2008_t_vs_population_k.csv).*

### The denominator behaves as the framework assumes

Modelled net level premium on **DAV 2008 T NR, 2. Ordnung, unisex, i = 1%**, divided by the observed standard premium, should be roughly constant if *RLV Plus* is a conventional DAV-based unisex tariff:

| | 30/30y | 35/25y | 40/20y |
|---|---|---|---|
| Gross factor | 16.94 | 17.25 | **16.79** |

**Under 3% spread across three age/term combinations** — and across a male and a female quote, which independently confirms the product is unisex. The comparison is measuring what it claims to measure.

### Two rating axes, separated

**Duration, cleanly isolated.** Two of the four pairs share age, term, sum and standard premium — only duration differs:

> **5 y → 10 y = ×1.14 (+14%)**

**Age at fixed duration**, comparing the two pairs with 10 y duration:

> **age 30 → 40 = ×0.94, i.e. −6% per decade**

The loading **falls** with attained age. That matches Schipf's German MRR (6.76 at 30–34 → 3.12 at 50–54) and is a direct market confirmation of [A1](hr_to_premium_bridge.md#a1): the T1D relativity is **not flat across a policy term**.

**Duration accelerates.** Age-adjusting the 30/dx-10y → 35/dx-20y step by the age factor gives **duration 10 y → 20 y ≈ ×1.25 (+25%)**, against +14% for 5→10.

| Duration step | Loading effect |
|---|---|
| 5 → 10 y | +14% *(measured, controlled)* |
| 10 → 20 y | ≈ +25% *(age-adjusted estimate)* |

### The duration gradient inverts for acute risk — but the effect is small

Allianz charges **most at long duration**, while **Kalscheuer 2019** finds the DKA–duration relationship **non-monotonic**: **5–10 y highest**, **>20 y *lower* than ≤2 y** (1.62 vs 2.03 per 100 py).

⚠ **Do not overstate this.** Put beside the other DKA rating factors in the same study, duration is weak:

| DKA risk factor (Kalscheuer, n=46,966) | Range / 100 py | Fold |
|---|---|---|
| **HbA1c** | 0.88 → 6.04 | **6.9 ×** |
| Age | 4.03 at 18–30, declining *(adult mean 2.5)* | ≥1.6 × |
| Migration background | 2.47 → 3.40 | 1.38 × |
| **Duration** | 1.62 → 2.03, peak at 5–10 y | **~1.25 ×** |
| Sex | 2.46 / 2.59 | 1.05 × (n.s.) |

**Duration barely moves DKA.** The 5–10 y peak has no number on file, only *"highest"*, so even that bound is soft. And duration *is* a strong driver of the **chronic** pathway, which is where most of the mortality burden sits — acute causes are **~20–30% of LE loss under 50** (Livingstone). A monotonic duration loading therefore prices the ~75% correctly and mis-prices the ~25% slightly. **Net, it is defensible.**

The mismatch with the acute-risk pattern is real, but on a factor that is doing little work; it is not a specific, quantified mispricing.

### What this settles, and what it does not

**Settles**: the market's own view of an underwritten White-band T1D life is an implied **HR of 0.89–1.33** vs the general population, centred near **1.0** — Wei's zero-of-eight-risk-factor stratum. Four quoted prices. See [`hr_to_premium_bridge.md`](hr_to_premium_bridge.md) §6 for what that does to [A3](hr_to_premium_bridge.md#a3).

**Does not settle** — three live caveats:

1. **HbA1c band was not recorded for any of the four.** If they differ, some of what is attributed to duration is band. **The cheapest next quote is two profiles identical but for HbA1c band.**
2. ***RLV Plus* is a different product** from the Diabetestarif. The gross-factor consistency argues the expense bases are comparable, but does not prove it.
3. **The implied HRs assume the loading is purely mortality.** A fixed policy-fee differential between the two products would distort them; the *loading ratios* themselves are unaffected.

**Provenance**: quotes obtained by the author from the Allianz quote tool, 2026-08. Primary, but **not a published rate grid** — a carrier could reprice.

---

### The premium corridor

⚠ **This is not a ratchet in which the premium cannot rise on HbA1c worsening.** The product page says, verbatim:

> *"Ihr Beitrag kann im Laufe der Jahre **auch wieder ansteigen**, wenn sich Ihr HbA1c‑Wert erhöht, Sie einen Ausgangswert von 8 Prozent oder höher halten oder wenn Sie uns Ihren aktuellen HbA1c‑Wert für die Überprüfung des Beitrags nicht mitteilen. **Allein aus den genannten Gründen** kann Ihr Beitrag jedoch **nicht über den anfangs zu zahlenden Beitrag hinaus ansteigen**."*

The actual structure is a **three-level corridor**:

```
Bruttobeitrag (Tarifbeitrag)          ← contractual ceiling, guaranteed for the term
     │  minus Überschussbeteiligung — guaranteed for year 1 only, can fall thereafter
     ▼
Anfänglicher Zahlbeitrag              ← the cap on the HbA1c mechanism
     ▲▼ HbA1c corridor: down up to ~7.5%/yr; back up, but NOT above the line above
Aktueller Zahlbeitrag
```

| Direction | Trigger |
|---|---|
| **Down** | HbA1c has fallen, **or stayed within a defined range**. Excluded if HbA1c is held **≥ 8%** |
| **Up** | HbA1c rises · an initial value **≥ 8%** is maintained · **the current HbA1c is not reported** |
| **Cap on "up"** | The **anfänglicher Zahlbeitrag** — the client can never pay more than they did at inception *from these causes* |

### Three features of the corridor

**1. The cap sits at the initial payable premium.** Because the corridor's ceiling is the *initial payable premium*, a client whose control deteriorates returns to what they contracted at and **never ends up worse off than they agreed to** from this mechanism. This keeps the mechanism's downside inside the client's original bargain. Consequence for a CRS design menu: [`../regulatory/crs_liability_and_ratchet_design.md`](../regulatory/crs_liability_and_ratchet_design.md) §3.

**2. ⚠ *"Allein aus den genannten Gründen"* is load-bearing — the cap is not a total premium cap.** It binds only the HbA1c mechanism. The *Überschussbeteiligung* is guaranteed for the first year only, and a reduction in surplus can push the Zahlbeitrag **above** the anfänglicher Zahlbeitrag by a different route, up to the Bruttobeitrag. **A statement that "your premium can never exceed what you pay today" would be inaccurate.**

**3. Non-reporting is itself an upward trigger** — and submission is voluntary. That addresses the obvious antiselection problem (people stop reporting once values deteriorate), and it has a data-protection consequence worth noting: because the penalty for not reporting is capped at *returning to the contracted premium*, the client is never punished below their starting position for withholding data. See the consent discussion in [`../regulatory/crs_liability_and_ratchet_design.md`](../regulatory/crs_liability_and_ratchet_design.md) §4.2.

**Source**: `allianz.de/vorsorge/risikolebensversicherung/diabetiker/`, read 2026-08-12. ⚠ Product-page wording; the policy conditions (AVB) were not checked.

**Sample premium** (published on the product page):

| Parameter | Value |
|---|---|
| Age at inception | 30 |
| Coverage amount | €100,000 |
| Term | 30 years |
| HbA1c at inception | 6.8% (i.e. White band) |
| Diabetes duration | 10 years |
| **Monthly premium** | **€16.07** |

Source: allianz.de product page, via `../../evidence_brief_mortality.md` §1.1 and Appendix.

The six bands × duration × age × sex × coverage implies a published rate grid; only the single sample point above is on file at present.

> **Note on basis.** The quoted figures are **Zahlbeiträge** — after Überschussbeteiligung, not Bruttobeiträge. A post-surplus premium cannot be compared against a pre-surplus table without double-counting the prudence margin away. The sample above is a **non-smoker** rate (the tariff is R/NR-differentiated, per the author's broker experience; not independently sourced), so the comparator is DAV 2008 T **Nichtraucher**, not the Aggregat.
>
> The rate grid is not needed for the loading: the matched-quote comparison above gives it directly. See [`hr_to_premium_bridge.md`](hr_to_premium_bridge.md) §6.

## Application to T1D + CGM-band thresholds

The CRS extends Allianz-Tarif-LD0U's HbA1c-only resolution with CGM-derived granularity:

- **Within-band differentiation** ⚠ *(asserted, not yet evidenced — see below)*: an HbA1c-6.8% applicant on Tarif LD0U is priced uniformly across all "White" applicants. CGM granularity distinguishes a TIR ≥70%, CV <30%, AID-using applicant from a same-HbA1c but TIR <50%, CV >36% applicant — empirically the Kim 2026 within-CGM-user GMI/CV-suboptimal **aHR 1.82** spread (`../../evidence/kim_2026_diabetologia_analysis.md` §1.5).
> ⚠ **The within-band claim is the CRS's central proposition and has no direct evidence.** Kim 2026's stratification is compound (GMI ≥7% **AND** CV ≥36% vs GMI <7% **OR** CV <36%), so mean and variability are confounded by construction and the 1.82 mortality aHR cannot say which axis produced it. Nobody has shown that CV predicts outcomes *within* good mean control — which is exactly what pricing inside an HbA1c band requires. A re-analysis that would answer it, using data Kim already holds, is specified in [`../../research_proposal_cgm_bu_gkv.md`](../../research_proposal_cgm_bu_gkv.md) §"Adjacent re-analysis". A null result would materially weaken this bullet.

- **CGM-using applicants with good control**: Kim 2026 compares CGM users with non-users (aHR 0.38 headline, 0.44 age-matched; 1.6-year median follow-up; Korean cohort), and RGA suggests considering a crediting adjustment for TIR >80% (see `reinsurer_methodologies.md`). No AID mortality data exist.
- **Recalibration cadence**: the annual Beitragssenkungsoption could be re-cadenced from annual-HbA1c-resubmission to monthly/quarterly CGM-derived score updates, supporting earlier reward for sustained control.

Framing (`../../evidence_brief_mortality.md` §6.1 + §7): a CGM-granular overlay could in principle be added to a tariff like LD0U or used by another carrier to identify the well-controlled CGM-using subgroup that an HbA1c-only structure cannot distinguish.

## Sourcing classification

| Sub-source | Classification |
|---|---|
| Tarif LD0U product page (allianz.de) | **Publiziert** — public web product page; no stable structured-data export |
| Full rate grid (HbA1c band × duration × age × sex × coverage) | **Not public** — would need the insurer |
| LD0U reinsurer relationship + treaty terms | **Proprietär** |

## Confidence tag

- Product identity, HbA1c bands, sample premium, Beitragssenkungsoption mechanism: **registry-derived from the product page** (verified in `../../evidence_brief_mortality.md` and the appendix sources table).
- Reinsurer identity: not publicly disclosed.
- Full rate-grid pricing: **requires verification** (not public).

## Open questions / pending verifications

- **Full HbA1c-band × duration × age × sex × coverage rate grid** — not public.
- **Reinsurer identity** — not publicly disclosed.
- **Launch date / version history** of Tarif LD0U.
- **The carrier's position on a CGM-resolution overlay** — unknown.

## Consumed by

- `../../evidence_brief_mortality.md` §1.1, §6.1, §7, Appendix.
- `../../evidence_brief_reinsurance.md` §1.1 (German market context — paralleled by myLife Diabetes-BU on the BU side).
- `crs_calibration.md`.

## Cross-links

- DAV mortality base: `dav_mortality_tables.md`. The §"Methodological precedent — R/NR as template for biomarker-stratified sub-tables" in that file articulates the population-table-vs-per-applicant-rating alternative that Tarif LD0U instantiates on the per-applicant side.
- Reinsurer methodologies: `reinsurer_methodologies.md`.
- BU-side German precedent (myLife Diabetes-BU, SCOR-reinsured): `reinsurer_methodologies.md` (SCOR row) + `../../evidence/public_data.md` Source 4.
- The CGM-overlay proposition: `../../evidence_brief_mortality.md` §7.
- Solvency II implications of within-band CRS differentiation: `solvency_ii.md`.
