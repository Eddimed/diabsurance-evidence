# van den Boom 2019 (*Diabetes Care*) — pump and glucose-monitoring trends 1995–2017 (DPV)

**van den Boom L, Karges B, Auzanneau M, Rami-Merhar B, Lilienthal E, von Sengbusch S, Datz N, Schröder C, Kapellen T, Laimer M, Schmid SM, Müller H, Wolf J, Holl RW.** "Temporal Trends and Contemporary Use of Insulin Pump Therapy and Glucose Monitoring Among Children, Adolescents, and Adults With Type 1 Diabetes Between 1995 and 2017." *Diabetes Care* 2019;42(11):2050–2056.
DOI [10.2337/dc19-0345](https://doi.org/10.2337/dc19-0345) · PMID 31488568

**Verified against the full text** (consulted; not redistributed). Figures below were read from the paper's text and figures.

This is the primary source for numbers that are often cited secondhand via the Kordonouri & Kerner narrative review (PMC8024935); Karges is the *second* author here. It supplies the German CGM/pump uptake trajectory *and* the three outcome shares.

---

## 1. Design

| | |
|---|---|
| Source | DPV database, **Germany and Austria**, 1995–2017 |
| N | **96,547** T1D patients |
| Median age | **17.9 y** (IQR 14.8; 34.0) — **predominantly paediatric** |
| Sex | 53% male |
| Contemporary subgroup (2015–2017) | 41,597 patients — 38,324 Germany / 3,273 Austria; 19% migration background; median age 16.4 y (12.4; 20.7); median duration **6.8 y** (3.5; 12.1); median HbA1c **7.7%** (7.0; 8.7) |
| Age groups | preschoolers 1.5–4.9 y · children 5–9.9 y · adolescents <15 y · adolescents ≥15 y · adults |

**Definitions (Methods):**
- **CGM** covers intermittent-scanning *and* real-time monitoring, analysed at three thresholds: **any use (≥1 day/year)**, **≥30 days/year**, **≥100 days/year**.
- **SAP** = simultaneous pump + CGM ≥30 days/year; LGS/PLGS documented as a SAP subgroup.
- **Severe hypoglycaemia** = requiring assistance from another person to actively administer carbohydrate, glucagon or IV glucose (**ISPAD**).
- **Hypoglycaemic coma** = loss of consciousness or seizures (**ISPAD**).

---

## 2. Uptake trajectory

| | 1995 | 2017 |
|---|---|---|
| Insulin pump | 1% | **53%** |
| | | preschool 92% · children 74% · adol <15y 56% · adol ≥15y 46% · **adults 37%** |

| | 2006 | 2016 | 2017 |
|---|---|---|---|
| CGM | 3% | **17%** | **38%** |
| | | | preschool 58% · children 52% · adol <15y 45% · adol ≥15y 33% · **adults 15%** |

---

## 3. ⚠ The CGM series is "any use ≥1 day/year", and the early part is diagnostic

This is the most important caveat for use of the series.

> "The percentage of patients using CGM increased from 3% in 2006 to 17% in 2016 and 38% in 2017. **Between 2007 and 2015, CGM was predominantly used short term (<30 days/year), mainly for diagnostic purposes.**" … "Approximately **10% of adult patients** conducted CGM between 2007 and 2015."

So:

1. **The headline series counts anyone who wore a sensor for ≥1 day in the year.** Sustained use is much lower — in the 2015–2017 subgroup, CGM ≥30 days/year was **25%** and ≥100 days/year **19%**, against a headline 38%.
2. **The pre-2016 portion is mostly diagnostic, not therapeutic** — short-term wear to inform a clinical decision, which is not the CGM relevant to a CGM-based risk score.
3. The 17% → 38% jump in a single year (2016→2017) reflects nonadjunctive-use approval of isCGM/rtCGM (2014/2015) and the G-BA decision, not a gradual diffusion.

**Consequence**: `cgm_uptake_global.md` and Fig 5 in the mortality brief plot 3% (2006) → 38% (2017) as "CGM uptake". That series is definitionally loose at the low end and conflates diagnostic with therapeutic use. It should carry the ≥1-day qualifier, and the ≥30/≥100-day figures should be shown alongside where the argument depends on sustained wear.

### 3.1 The curve has two inflections, and the authors attribute them to two different causes

> "A sharp increase of CGM use was observed **since 2015**… This development is likely related to the **approval of intermittent scanning and real-time CGM systems for nonadjunctive use in 2014 and 2015**, respectively, **as well as to the coverage of both CGM systems by health insurance since 2016 in Germany**."

The authors name *both* drivers, and the timing separates them cleanly:

| Period | Move | Most consistent driver |
|---|---|---|
| 2007–2015 | flat at ~10%, predominantly short-term diagnostic | — |
| **2015 → 2016** | rise begins, reaching **17%** | **Regulatory**: nonadjunctive-use approval of isCGM (2014) and rtCGM (2015); FreeStyle Libre reached the German market late 2014. This is *before* the G-BA decision took effect. |
| **2016 → 2017** | **17% → 38%**, a near-doubling in one year | **Reimbursement**: G-BA Beschluss 2623, decided 16 June 2016, **in force 7 September 2016** — so 2017 is the first full year of statutory coverage. |
| 2015 → 2017 | SAP **2% → 23%** | both, compounding |

**Why this is useful beyond the uptake series itself.** The G-BA decision also serves as a natural experiment: registry evidence that the reimbursement decision coincided with roughly doubled uptake in its first full year (association, not proof of causation).

It also means **Fig 5's G-BA-2016 milestone guide is empirically supported by this series**, not merely a contextual annotation — worth stating in the caption rather than leaving implicit.

**The honest counterweight**: the G-BA effect is visible in the headline series but **adult sustained use stayed low**. In 2017 — the first full year of coverage — CGM ≥100 days/year among adults (**≥20 y**) was **8%**, against 40% in preschoolers and children. Reimbursement moved the any-use number sharply; it had not, by the end of this series, produced widespread sustained adult CGM. Do not let the 3% → 38% curve imply that it did.

### 3.2 But "adults in 2017" is a *period* statement, and underwriting cares about *cohorts*

The 8% figure describes the people who were ≥20 in 2017. It says nothing about who is applying for cover now, and the two are different populations.

van den Boom's age bands are exact: **10–14.9 y ("young adolescents")** and **≥20 y ("adults")**. So:

| Cohort | Age in 2016/17 | **Age in 2026** | Their CGM prevalence at the time |
|---|---|---|---|
| "Young adolescents" | 10–14.9 | **20–24.9** | **45% any use · 33% ≥100 days/year** (2017) |
| "Adolescents" | 15–19.9 | 25–29.9 | 33% any use · 23% ≥100 days/year (2017) |
| "Adults" (the 8% figure) | ≥20 | ≥30, mostly ≥40 | 15% any use · 8% ≥100 days/year |

**The cohort now entering the Risikoleben/BU applicant pool had roughly 4× the sustained-CGM prevalence of the 2017 adult population**, and that is a floor: uptake kept climbing after 2017 (DDG 2025 describes paediatric CGM as near-universal by 2024), so this cohort's prevalence by the time it reached 18–20 is probably well above 33% [unverified; see `cgm_uptake_global.md`].

*(Related figure, different cut: for **all** patients <20 y in the 2015–2017 cross-section, Germany showed any-use 35%, **≥30 days/year 32%**, ≥100 days/year 25% — statistically indistinguishable from Austria. Year-by-year values **by band** exist only in Fig 1C/1D and are not readable to the digit from the render; the 2017 cross-sectional values above are from the text and are exact.)*

**Why this matters structurally.** A CRS needs applicants who arrive with a CGM history to be scored. Read as a period statement, the 2017 adult figures make that look thin. Read as a cohort process, the picture inverts: the applicant pool is refreshed annually by cohorts with several times the CGM prevalence of their predecessors, each carrying years of accumulated sensor data by the time they apply. **CGM-data availability among applicants improves by cohort turnover, not by converting existing adults** — which is both slower to start and far more durable than an adoption-curve reading suggests. Note that **Germany already shows high CGM coverage on 2024 data (>80% of T1D adults on CGM, ~96% paediatric — `cgm_uptake_global.md` §1–2)**, so the cohort argument is not needed to explain coverage. What it explains is **history depth**: coverage is flat across adult ages, scoreable history is strongly graded by cohort. ⚠ **Do not quote this paper's 2017 adult figures (15% / 8%) as current German uptake** — the series ends in 2017 and is a historical baseline.

---

## 4. The three outcome shares — denominator confirmed verbatim

> "From 1995 to 2017, **the percentage of patients** with HbA1c values >9% decreased in the entire study population from **27.6% to 16.6%**. Similarly, **the percentage of patients with severe hypoglycemia** decreased from **13.3% to 6.0%**, and the percentage of patients with hypoglycaemic coma decreased from **4.4% to 2.1%**."

All three confirmed. **"Percentage of patients"** is the denominator; there is no event denominator, so "SH share of T1D events" would be a misreading.

### Pump vs injection therapy, 2017

| Outcome | Pump | Injection |
|---|---|---|
| HbA1c >9% (poor control) | **13.6%** | 20.1% |
| ≥1 severe hypoglycaemia | **5.1%** | 7.0% |
| ≥1 hypoglycaemic coma | **1.3%** | 3.0% |

The improvement across 1995–2017 was **more prominent in the pump group** for all three outcomes. Observational and confounded by indication and by centre, so this is an association — but it runs in the same direction as Kalscheuer's DKA finding (pump not associated with higher DKA; lower than MDI at ages 31–50). Together they speak against a higher acute-event risk with pumps from both the hypoglycaemia and the ketoacidosis side, in the same registry, though neither is adjusted for confounding.

---

## 5. Population qualifier

Median age **17.9 years**. This is a predominantly paediatric/adolescent cohort, and the qualifier must travel with:

- the uptake trajectory (**the adult 2017 values are pump 37%, CGM 15%** — not 53% and 38%);
- all three outcome shares;
- anything drawn from it into `cgm_uptake_global.md`, Fig 5, or the DDG-comparison rows.

---

## 6. Limitations

Registry-based (specialist care, not population-representative); Germany + Austria combined; observational; no outcome adjustment for confounders in the trend series; CGM definitional issue in §3; the trend endpoints are **per-year patient prevalences**, not incidence rates.

---

## 7. Numbers to use

| Use | Number |
|---|---|
| Pump uptake 1995 → 2017 | 1% → **53%** (adults **37%**) |
| CGM uptake 2006 → 2017 | 3% → **38%** — ⚠ **any use ≥1 day/year**; adults **15%** |
| Sustained CGM, 2015–2017 | **≥30 d/y 25%**, **≥100 d/y 19%** |
| CGM **≥100 d/y in 2017**, by age | preschool 40% · children 40% · young adol 33% · adol 23% · **adults 8%** |
| SAP (pump + CGM ≥30 d/y) | **2% (2015) → 23% (2017)**; 2017 adults 5% |
| Share with HbA1c >9%, 1995 → 2017 | 27.6% → 16.6% |
| **Share of patients with ≥1 SH per year** | **13.3% → 6.0%** |
| Share with hypoglycaemic coma per year | 4.4% → 2.1% |
| Pump vs injection, 2017 | poor control 13.6 vs 20.1% · SH 5.1 vs 7.0% · coma 1.3 vs 3.0% |

**Do not use for**: adult-specific uptake without substituting the adult values; sustained/therapeutic CGM use without the ≥30- or ≥100-day figures; event rates (these are patient prevalences); causal claims about pump therapy.
