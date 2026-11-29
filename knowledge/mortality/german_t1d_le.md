# German T1D Life Expectancy

Population-anchored evidence on the T1D mortality and life-expectancy gap *in Germany specifically*. Distinguished from `international_comparators.md` (Scandinavian / Scottish / Korean cohorts) and from `cgm_aid_effect_on_mortality.md` (intervention-effect evidence). T1D scope — all numbers here describe T1D as defined in the cited German registry / federal source, except where marked as all-diabetes or non-German.

## Scope

This file collects the *resident-German T1D population* mortality and life-expectancy figures the briefs cite when grounding the case in German demographics rather than international evidence. The German evidence is structurally aggregate (Destatis E10–E14 combined) or partial (DPV ~25% adult coverage); the file therefore mixes:

- DDG Gesundheitsbericht 2025 headline figures (population size, LE gap, AID uptake).
- Schipf-et-al German SHI MRR (all-diabetes, T1D not separated — used as upper-bound proxy).
- DPV register-derived SH and technology-uptake trends (T1D-specific, ~25% adult coverage).
- Destatis Todesursachenstatistik (E10–E14 aggregate).

## Key numbers

| Number | Value | Confidence | Source |
|---|---|---|---|
| Adults with T1D in Germany | ~340,000 | registry-derived | DDG Gesundheitsbericht 2025 p.11 |
| Children/adolescents with T1D | ~32,000 | registry-derived | DDG Gesundheitsbericht 2025 |
| **T1D LE shortening at age 25 — men** | **−8.1 years** | cohort-study-derived; **DANISH figure, not German** (see note) | DDG 2025 p.11 ref [28] = **Carstensen et al., BMJ Open Diab Res Care 2021** (Denmark 2016/17) |
| **T1D LE shortening at age 25 — women** | **−8.2 years** | cohort-study-derived; **DANISH figure, not German** (see note) | DDG 2025 p.11 ref [28] = Carstensen et al. 2021 (as above) |

> **Note: the −8.1/−8.2y figure is Danish.** Ref [28] behind it is **Carstensen B, Rønn PF, Jørgensen ME. *Lifetime risk and years lost to type 1 and type 2 diabetes in Denmark, 1996–2016.* BMJ Open Diab Res Care 2021;9(1):e001065** (DOI 10.1136/bmjdrc-2019-001065; PMID 33653710; PMC7929801; open access). The −8.1 (men) / −8.2 (women) values are the exact Jan-2017 (end-of-period) cells of its Table 1 (T1D lifetime-lost at age 25). The DDG report cites a **Danish** register figure because no comparable German T1D life-table exists. This is therefore **not a German-resident-T1D number** — it is a Danish estimate printed in a German report. Full time series (men/women): 1996 9.6/10.9 → 2008 peak 13.6/12.6 → **2017 8.1/8.2** (~35% decline over the period). The primary home for this datapoint is `international_comparators.md`; it is retained here because it is printed in the DDG report. Verified against Table 1 of the primary source.
| All-diabetes (E10–E14) deaths, Germany | 25,558 (W 12,874 / M 12,684) | registry-derived | Destatis 2023 |
| ASR all-diabetes mortality | 25.4 / 100,000 | registry-derived | Destatis 2023 |
| ASR trend women 1998 → 2023 | 31.1 → 20.6 (significant decline) | registry-derived | Destatis |
| ASR trend men 1998 → 2023 | no significant decline | registry-derived | Destatis |
| Diabetes share of all German deaths | ~21% (all diabetes) / ~16% (T2D) | cohort-study-derived | Jacobs et al., Diabetes Care 2017 |
| **MRR all-diabetes age 30–34 (women / men)** | **6.76 / 6.87** | cohort-study-derived; all-diabetes (T1D not separated) | Schipf et al., PMC7789443 (2013–14 data) |
| MRR all-diabetes age 50–54 (women / men) | 3.12 / 2.46 | cohort-study-derived; all-diabetes | Schipf et al. |
| MRR all-diabetes age 95+ (women / men) | 1.13 / 1.11 | cohort-study-derived; all-diabetes | Schipf et al. |
| **SH incidence T1D 21–40 y** (German DPV, pre-CGM) | **29.9 / 100 patient-years** | registry-derived, full text consulted | Schütt et al., *Diabet Med* 2012, Table 1 (n=8,464) |
| **SH incidence T1D 41–60 y** (German DPV, pre-CGM) | **38.1 / 100 patient-years** | registry-derived, full text consulted | Schütt 2012, Table 1 (n=6,823) |
| SH incidence T1D 61–80 y / >80 y | 40.3 / 37.8 per 100 py | registry-derived, full text consulted | Schütt 2012, Table 1 |
| SH incidence T1D ≤20 y | 21.8 / 100 patient-years | registry-derived, full text consulted | Schütt 2012, Table 1 (n=45,335) |
| *Pooled* ≤60 vs >60 | 24.3 vs 40.1 / 100 py | registry-derived, full text consulted | Schütt 2012 — ≤60 group is 74.8% aged ≤20; **do not quote 24.3 as an adult rate** |
| **DKA** requiring inpatient treatment, adults ≥18 y, 2000–2016 | **2.5 / 100 py (95% CI 2.1–3.0)**; **4.03 / 100 py age 18–30**; 0.88 (<7% HbA1c) vs 6.04 (≥9%) | registry-derived, **full text consulted**; memo `../../evidence/kalscheuer_2019_diabetescare_analysis.md` | Kalscheuer et al., *Diabetes Care* 2019;42:e34–e36 |
| Share of DPV patients with ≥1 SH per year, 1995 → 2017 | 13.3% → 6.0% | registry-derived, **full text consulted** — "percentage of patients" confirmed verbatim; memo `../../evidence/van_den_boom_2019_diabetescare_analysis.md` (DPV, median age 17.9 y) | van den Boom, Karges, … Holl, *Diabetes Care* 2019;42:2050–2056 |
| Share of DPV patients with hypoglycemic coma per year, 1995 → 2017 | 4.4% → 2.1% | registry-derived, **full text consulted** — "percentage of patients" confirmed verbatim; memo `../../evidence/van_den_boom_2019_diabetescare_analysis.md` (DPV, median age 17.9 y) | van den Boom et al. 2019 |
| T1D YLL share of T1D disease-burden | 54.3% (death-driven) | registry-derived | RKI BURDEN 2020 |
| Pediatric DKA at manifestation — deprived regions | 4.5% | registry-derived | DDG 2025 p.107 |
| Pediatric DKA at manifestation — better-off regions | 2.4% | registry-derived | DDG 2025 p.107 |

## Reconciling the −8y LE gap with MRR ≈ 1 for the CGM-using subgroup

A reviewer comparing the DDG −8.1/−8.2y figure with `cgm_aid_effect_on_mortality.md` (illustrative subgroup MRR ≈ 0.9–1.7 at the well-controlled CGM/AID end) may see a contradiction. There isn't one — the two numbers describe different populations on different time horizons. A four-part reconciliation is in `evidence_brief_mortality.md` §4.1c; in short:

1. **Population vs. subgroup**: the −8y LE gap is averaged over the whole German T1D adult population (340,000); an MRR near 1 (the lower end of the illustrative 0.9–1.7 range) is a projection for the well-controlled CGM/AID-using subgroup only (share of German T1D adults not established).
2. **Backward-looking vs. forward-looking**: LE-at-age-25 is computed from current period mortality tables — today's age-60 T1D adult was diagnosed in the 1990s under pre-CGM care.
3. The MRR ≈ 1 figure is a 2026 projection (Kim 2026 aHR × secular-trend MRR range 2.3–4.0), not a measured German outcome.
4. MRR-to-LE conversion is not 1:1; even with current MRR exactly 1.0, the LE gap is reduced but not eliminated (Wei 2025 zero-factor cohort: no measured excess; a residual LE gap of 1–3y rather than 0 is an unverified expectation).

The point is the gradient across subgroups, not a point estimate of LE for a subgroup.

## Source extraction

| Source | Year | Type | What it provides | Confidence |
|---|---|---|---|---|
| **DDG Gesundheitsbericht 2025** | 2025 | annual society report | T1D population size; AID uptake; pediatric DKA gradient | registry-derived. The age-25 LE-gap it prints (−8.1/−8.2y) is its ref [28] = Carstensen 2021, a Danish figure — not German. |
| **Carstensen B, Rønn PF, Jørgensen ME (BMJ Open Diab Res Care 2021, PMC7929801)** | 2021 | Danish national-register multistate model 1996–2016 | T1D lifetime-lost at age 25: men 8.1 / women 8.2 (Jan-2017) — the source behind DDG ref [28] | cohort-study-derived; **Danish**, open access; verified against the primary source |
| Destatis Todesursachenstatistik | 2023 | federal statistics | All-diabetes mortality counts + ASR (E10–E14 aggregate) | registry-derived |
| Schipf S et al., PMC7789443 | 2017 | SHI claims analysis (~47.3M lives) | German all-diabetes MRR by age band | cohort-study-derived; T1D not separated |
| **van den Boom L, Karges B, … Holl RW, *Diabetes Care* 2019;42:2050–2056** (PMID 31488568) | 2019 | DPV register DE+AT, n=96,547 T1D, **median age 17.9 y** | Technology-uptake trends 1995–2017 + per-year patient shares with SH / hypo-coma / HbA1c >9% | registry-derived. Note: PMC8024935 is Kordonouri & Kerner, *Internist* 2021, a narrative review that reports these figures secondhand; the primary is van den Boom et al. Predominantly paediatric — the qualifier must travel. |
| Schütt M, Fach EM, Seufert J, … Holl RW, *Diabet Med* 2012;29(8):e176–e179 (PMID 22506989) | 2012 | DPV, n=64,609 T1D, 350 centres; >60 y n=3,987 | SH incidence 24.3 (≤60 y) / 40.1 (>60 y) per 100 py, **pre-CGM era**; plus the complication gradient (retinopathy 45.2 vs 8.3%, MI 9.0 vs 0.4%) | registry-derived, **full text consulted**. **Table 1 gives per-band SH: ≤20 21.8 · 21–40 29.9 · 41–60 38.1 · 61–80 40.3 · >80 37.8 /100 py** — the adult German figures. The pooled "≤60" figure (24.3) is 74.8% aged ≤20 and should not be used as an adult rate |
| Kalscheuer H, Seufert J, Lanzinger S, et al., *Diabetes Care* 2019;42:e34–e36 | 2019 | DPV adults ≥18 y, n=46,966, 2000–2016 | **DKA** inpatient-treatment incidence — source of the 4.03/100py figure (a DKA rate, not an SH rate) | registry-derived, secondary-reported |
| Jacobs E et al., Diabetes Care 2017 | 2017 | analysis of Destatis data | Diabetes share of all German deaths | cohort-study-derived |
| RKI BURDEN 2020 | 2020 | RKI national-burden study | T1D YLL share of disease burden | registry-derived |

## Methodology notes

- **Destatis aggregates E10 (T1D) with E11–E14 (T2D + other)**. T1D-specific mortality is not separately published; DPV register or research studies (Schipf) are the workarounds.
- **DPV adult coverage is partial (~25%)** per DDG 2025 p.105; pediatric coverage >90%. Adult DPV data is the largest single DACH T1D dataset but is not population-wide.
- **Schipf et al. MRRs combine T1D and T2D**. T1D-specific MRRs at younger ages would be even higher in absolute terms but smaller in absolute population size — the published number is therefore a lower bound for T1D-specific excess at age 30–34.
- **The −8.1/−8.2y figure is Danish (Carstensen 2021, Denmark 2016/17), not German** — the DDG report imported it as ref [28] for want of a German T1D life-table. It sits between Livingstone 2015 Scotland (−11.1/−12.9y at age 20; pre-CGM) and the projected zero-or-small gap for a perfectly-controlled subgroup. The gap-vs-Scotland difference reflects age basis (25 vs 20), period (2016/17 vs 2008–10), and country, **not** German-cohort care quality (there is no German cohort here). The primary source was retrieved and checked.

## Computing T1D life expectancy from a base mortality table

The German population figures above are registry-published outputs; the −8.1/−8.2 y LE shortening at age 25 printed in DDG 2025 is a Danish figure (Carstensen 2021), not a German one. The CRS-band-stratified life-expectancy calculation — needed to translate Kim 2026 aHR 0.38–0.44 or Wei 2025 0/1/2/≥3-risk-factor HR sequences into LE-difference per CRS band — uses the same machinery applied to a DAV-2008-T-style base table (see `../actuarial/dav_mortality_tables.md`). This section records the formal machinery once so downstream calibration documents can reference it.

### Standard discrete formula (lx / qx-based)

From a mortality table with `lx` = survivors at exact age x out of initial cohort `l_0`:

$$
\mathring{e}_x = \frac{1}{l_x}\,\sum_{k=0}^{\infty} L_{x+k}
\approx \frac{1}{l_x}\,\sum_{k=0}^{\infty} \frac{l_{x+k} + l_{x+k+1}}{2}
$$

with the trapezoidal convention `L_x ≈ (l_x + l_(x+1))/2` (average half-year lived in the death interval). Using `l_(x+1) = l_x (1 − q_x) = l_x · p_x`, this rewrites as a cumulative-survival series:

$$
\mathring{e}_x = \tfrac{1}{2} + \sum_{k=1}^{\infty} \prod_{j=0}^{k-1} \bigl(1 - q_{x+j}\bigr)
= \tfrac{1}{2} + \sum_{k=1}^{\infty} {}_k p_x
$$

The ½ is the *half-year-of-death* convention. The product ∏ over (1 − q) is the cumulative survival probability `k p_x` from age x to x+k.

**Unicode fallback** (for renderers that don't process `$$...$$`):

```
                              ∞
e̊ₓ  =  (1 / lₓ) ·  Σ  L_{x+k}        with    Lₓ ≈ (lₓ + l_{x+1}) / 2
                            k=0

       =  ½  +  Σ (k=1 → ∞)  ∏ (j=0 → k−1) (1 − q_{x+j})
                              ─────────────────────────────────
                              cumulative survival probability  kpₓ
```

### Continuous form

$$
\mathring{e}_x = \int_0^{\infty} {}_t p_x \, dt
= \int_0^{\infty} \exp\!\Bigl(-\!\int_0^{t}\mu_{x+s}\,ds\Bigr)\,dt
$$

with `μ_x` the force of mortality. The discrete form above is the trapezoidal quadrature of this integral on a 1-year grid.

**Unicode fallback**:

```
                ∞                          ∞               t
e̊ₓ  =  ∫₀  tpₓ  dt    =    ∫₀  exp ( − ∫₀  μ_{x+s}  ds )  dt
```

### Period vs cohort life expectancy

The choice of which `q_x` values to plug into the formula determines whether the result is *period* or *cohort* LE:

| Variant | What varies in the formula | Meaning |
|---|---|---|
| **Period LE** | `q_x` from one calendar year, fixed for all k | "How long does an x-year-old live if today's mortality applies for ever?" — systematically underestimates future LE |
| **Cohort LE** (Generationen-Lebenserwartung) | `q_{x+j}` from the calendar year in which the cohort reaches age x+j, with trend/generation factor | "How long does today's x-year-old of birth-year K₀ live, accounting for future mortality improvement?" — the actuarially honest figure for Risikoleben pricing |

DAV 2008 T is constructed as a **cohort table** (includes generation adjustment, see `../actuarial/dav_mortality_tables.md` §Construction methodology point 4). Using it for LE computations therefore requires care: the `q_{x+j}` are not all from one calendar year.

### Which DAV layer to use (1. Ordnung / 2. Ordnung / Best Estimate)

For an LE estimate that is *actuarially honest* — answering "what is the expected remaining lifetime?" — the input is the **2. Ordnung** (or Best Estimate, if available). The **1. Ordnung** systematically *underestimates* LE by the safety-margin loading (DAV 2008 T: 18 % or 34 % above 2. Ordnung — see `../actuarial/dav_mortality_tables.md` §"Derivation chain") because its `q_x` carry the explicit margins that reservation rules require. 1. Ordnung is the correct input for a *prudent reserve estimate* of remaining lifetime, not for the expected-value LE.

### Diabetes excess mortality application

The CRS-band LE computation applies an excess-mortality multiplier κ to the base table's `q_x`. With a single age-independent κ (the simplest case — e.g. Kim 2026 within-CGM-user GMI/CV-suboptimal aHR 1.82):

$$
\mathring{e}_x^{\,\text{T1D}} = \tfrac{1}{2} + \sum_{k=1}^{\infty} \prod_{j=0}^{k-1} \bigl(1 - \kappa \cdot q_{x+j}\bigr)
$$

For an age-dependent multiplier κ_x (closer to the diabetes-excess-mortality reality — Wei 2025 and DCCT/EDIC show higher relative risks in younger ages, declining with age):

$$
\mathring{e}_x^{\,\text{T1D-band}} = \tfrac{1}{2} + \sum_{k=1}^{\infty} \prod_{j=0}^{k-1} \bigl(1 - \kappa_{x+j}^{\text{band}} \cdot q_{x+j}\bigr)
$$

**Unicode fallback** (the age-dependent form, the actuarially honest one):

```
e̊ₓᵀ¹ᴰ⁻ᵇᵃⁿᵈ  =  ½  +  Σ (k=1 → ∞)  ∏ (j=0 → k−1) (1 − κ_{x+j}^band · q_{x+j})
```

This is the formal bridge between the CRS-band mortality multiplier (Kim 2026 aHR 0.38–0.44; Wei 2025 ≥3-risk-factors HR 2.86; the Green/Amber/Red band structure) and **LE difference per CRS band** — a numerical target for CRS calibration.

### Constraint on the κ × q product

For the formula to remain well-defined, `κ_x · q_x ≤ 1` for all ages in the sum. With κ in the 2–5× range typical for T1D excess at younger ages, this is comfortably satisfied at term-life ages (q_30 ≈ 0.001 → κ·q ≈ 0.005). It becomes a binding constraint only at very high ages where base q itself approaches 1 — a region irrelevant to the working-age-T1D-BU calibration but a numerical caveat to flag for any full-population LE recomputation.

---

## Open questions / pending verifications

- ~~**DDG Gesundheitsbericht 2025 ref [28]**~~ ~~**DDG Gesundheitsbericht 2025 ref [28]**~~ Resolved: ref [28] = Carstensen et al., BMJ Open Diab Res Care 2021 (PMC7929801), a *Danish* register study. The −8.1/−8.2y at age 25 are its Table 1 Jan-2017 cells. This datapoint is **not** German-resident-T1D evidence. A German T1D LE-at-age-x figure remains unavailable (Destatis aggregates E10–E14; DPV has no life-table) — the open gap.
- **DPV adult T1D-specific cause-of-death distribution** — not publicly available; DDG 2025 §6.10 confirms this gap. An FDZ Gesundheit linkage (see `../../research_proposal_cgm_bu_gkv.md`) would be a public-data route.
- **T1D-specific SH/DKA hospitalisation rates by year for German adults** — also not publicly available; same data-availability constraint as cause-of-death.
- **Schipf et al. MRR refresh** — 2013–14 data; a 2020+ refresh would meaningfully update the underwriting-age MRR. Not known to exist publicly.

## Consumed by

- `evidence_brief_mortality.md` §1.1 (T1D population sizing), §4.1b (German T1D-specific LE gap), §4.1c (reconciliation with MRR ≈ 1 for CGM-using subgroup), §5.3 (German mortality data table).
- `evidence_brief_reinsurance.md` §1.1 (working-age T1D population estimate of 100,000–150,000 derived from the 340,000 adult total).

## Cross-links

- International comparators (Scandinavian / Scottish / multi-country): `international_comparators.md`.
- Adult-onset T1D specific predictors (Wei 2025 Sweden NDR): `adult_onset_t1d.md`.
- CGM/AID effect on mortality (Kim 2026, DCCT/EDIC convergence): `cgm_aid_effect_on_mortality.md`.
- Acute mortality pathway (Chain B — SH/DKA/dead-in-bed): `acute_mortality.md`.
- Source extracts: `../../evidence/mortality_public_data.md` (German public sources); `../../evidence/mortality_literature.md` (international literature table).
