# German Public Data: T1D Mortality, CGM/AID Reimbursement, Risikoleben Market

*Public-source extraction, working draft v1.0 (2026-11-29). Figures should be verified against the source before reuse.*

---

## Source 1: G-BA and HMV — CGM and AID Reimbursement Pathways

**Key structural finding**: There is **no standalone G-BA Methodenbewertung for AID/closed-loop systems**. AID is reimbursed via the GKV-Spitzenverband Hilfsmittelverzeichnis (HMV), not via G-BA HTA. The 2016 rtCGM decision (Beschluss 2623) is the only formal G-BA evidence statement covering CGM components of AID.

| Item | Decision/Action | Date | Scope | Source |
|---|---|---|---|---|
| **rtCGM Methodenbewertung** | G-BA Beschluss 2623 (MVV-RL Anlage I §20a) | 16 Jun 2016 (in force 7 Sep 2016) | Insulin-dependent diabetes (T1D + insulin-treated T2D) on ICT/CSII; therapy goals not met without rtCGM; prescription by qualified diabetologist; alarm function required | https://www.g-ba.de/beschluesse/2623/ |
| **HMV Produktgruppe 30 "Hilfsmittel zum Glukosemanagement"** | New product group restructured by GKV-SV | 1 Jun 2023 | Replaces older PG 21; covers CGM and AID-relevant components | https://www.gkv-spitzenverband.de/media/dokumente/krankenversicherung_1/hilfsmittel/fortschreibungen_aktuell/06_2023/20230601_Produktgruppe_30_Hilfsmittel_zum_Glukosemanagement.pdf |
| **AID systems** (Omnipod 5, t:slim X2 Control-IQ, mylife CamAPS FX) | Listed in HMV (PG 03 pumps + PG 30 sensors); first AID listed Sep 2023 | 2023 onward | Patients ≥7 yrs with insulin-dependent diabetes meeting prescribing criteria; no separate G-BA decision required | https://diabetes-technologie.de/bericht_insulinpumpen-als-kassenleistung/ |
| **Insulin icodec (T1D) Nutzenbewertung** | G-BA Beschluss 7071 | 20 Feb 2025 | Adults with T1D | https://www.g-ba.de/beschluesse/7071/ |

**Caveat**: The German pathway is structurally different from NICE TA943 (UK) — there is no equivalent formal HTA decision specifically endorsing AID. This is a regulatory gap.

---

## Source 2: RKI / Destatis — Diabetes Mortality and T1D Burden

| Indicator | Value | Year | Notes |
|---|---|---|---|
| Total diabetes deaths (E10–E14, Germany) | 25,558 (women 12,874; men 12,684) | 2023 | Underlying cause |
| Age-standardised mortality rate (overall) | 25.4 / 100,000 | 2023 | |
| ASR men | 31.3 / 100,000 | 2023 | |
| ASR women | 20.6 / 100,000 | 2023 | |
| ASR age 45–64 | 8.6 / 100,000 | 2023 | |
| ASR age 80+ | 305 / 100,000 | 2023 | |
| Trend women 1998 → 2023 | 31.1 → 20.6 / 100,000 (significant decline) | 1998–2023 | |
| Trend men 1998 → 2023 | No significant decline | 1998–2023 | |
| High vs low deprivation gap | 30.2 vs 20.4 / 100,000 (~48% excess) | 2023 | |
| **T1D prevalence, 0–17 yrs** | 243 / 100,000; ~34,567 cases | 2022 | Boys 251; girls 233 |
| **T1D incidence, 0–17 yrs** | 33.2 / 100,000 person-years; ~4,727 new cases | 2022 | Boys 35.9; girls 30.3 |
| T1D prevalence age <3 yrs | 23.5 / 100,000 | 2022 | |
| T1D prevalence age 14–17 yrs | 463 / 100,000 | 2022 | |
| Burden of disease (DALY, all diabetes) | 794,940 DALY | 2017 | BURDEN 2020 study |
| YLL all diabetes | 324.4 / 100,000 (men 370.0; women 280.0) | 2017 | |
| **T1D YLL share of total burden** | **54.3% of T1D burden is YLL (death-driven)** vs T2D where YLD dominates | 2017 | RKI BURDEN 2020 |

**Caveats**: Destatis aggregates E10 (T1D) and E11–E14 (T2D + other). T1D-specific mortality requires DPV register or research studies.

Sources:
- https://www.gbe.rki.de/DE/Themen/Gesundheitszustand/KoerperlicheErkrankungen/DiabetesMellitus/DiabetesSterblichkeit/diabetesSterblichkeit_node.html
- https://www.gbe.rki.de/DE/Themen/Gesundheitszustand/KoerperlicheErkrankungen/DiabetesMellitus/Typ1DiabetesPraevalenzU18/typ1DiabetesPraevalenzU18_node.html
- https://www.gbe.rki.de/DE/Themen/Gesundheitszustand/KoerperlicheErkrankungen/DiabetesMellitus/Typ1DiabetesInzidenzU18/typ1DiabetesInzidenzU18_node.html
- https://diabsurv.rki.de/Webs/Diabsurv/DE/startseite/artikel/2022-03-09_daten_burden.html

---

## Source 2b: Excess Mortality (Schipf et al. — German SHI claims data)

| Indicator | Value (95% CI) | Notes |
|---|---|---|
| Age-adjusted MRR women (all diabetes) | 1.52 (1.51–1.52) | SHI claims, ~47.3M |
| Age-adjusted MRR men (all diabetes) | 1.56 (1.56–1.56) | |
| **MRR age 30–34, women / men** | **6.76 / 6.87** | **Most relevant for life-insurance underwriting ages** |
| MRR age 50–54, women / men | 3.12 / 2.46 | |
| MRR age 95+, women / men | 1.13 / 1.11 | |
| Share of all German deaths attributable to diabetes | 21% (all diabetes), 16% (T2D) | Jacobs et al., Diabetes Care 2017 |

**Caveat**: Combines T1D and T2D. T1D-specific MRRs at younger ages would be even higher in absolute terms but smaller in absolute population size.

Sources:
- https://pmc.ncbi.nlm.nih.gov/articles/PMC7789443/
- https://diabetesjournals.org/care/article/40/12/1703/36916/

---

## Source 2c: DPV Register — Severe Hypoglycemia and Technology Uptake (T1D)

| Indicator | Value | Period | Notes |
|---|---|---|---|
| **DKA** inpatient incidence, adults T1D ≥18 | **2.5 / 100 py (95% CI 2.1–3.0)** | 2000–2016 | Kalscheuer 2019, n=46,966. ⚠ These are DKA rates, not severe hypoglycemia |
| **DKA** inpatient incidence, T1D age 18–30 | **4.03 / 100 patient-years** | 2000–2016 | Kalscheuer 2019 — highest age band, declining monotonically with age |
| **DKA by HbA1c** | **0.88 (<7%) vs 6.04 (≥9%)** per 100 py, P<0.001 | 2000–2016 | Kalscheuer 2019 — a ~6.9× gradient, roughly twice as steep as the mortality gradient in Lind 2014 |
| DKA, pump vs MDI | pump **not** higher; ages 31–50 **2.21 vs 3.12**, adj. P<0.05 | 2000–2016 | Kalscheuer 2019 — answers the infusion-set-failure objection at n=46,966 |
| **SH incidence, T1D 21–40 / 41–60 yrs** | **29.9 / 38.1** per 100 py | DPV, **pre-CGM (Sept 2010)** | **Schütt 2012 Table 1** (n=8,464 / 6,823) — the adult German SH figures |
| SH incidence, T1D 61–80 / >80 yrs | 40.3 / 37.8 per 100 py | DPV, pre-CGM | Schütt 2012 Table 1 |
| SH incidence, T1D ≤20 yrs | 21.8 / 100 patient-years | DPV, pre-CGM | Schütt 2012 Table 1 (n=45,335) |
| *Pooled* ≤60 vs >60 | 24.3 vs 40.1 | DPV, pre-CGM | Schütt 2012 — ≤60 is 74.8% aged ≤20; **superseded by the per-band rates above** |
| Insulin pump use T1D | 1% (1995) → 53% (2017) | DPV/Austria | van den Boom 2019 |
| CGM use T1D | 3% (2006) → 38% (2017); adults 15% in 2017 | DPV/Austria | van den Boom 2019. (Now substantially higher post-2016 G-BA decision) |
| Share of patients with HbA1c >9% | 27.6% (1995) → 16.6% (2017) | DPV | van den Boom 2019 |
| Share of patients with ≥1 severe hypoglycemia per year | 13.3% → 6.0% | 1995–2017 | van den Boom 2019. More than halved with technology rollout. **Denominator = patients, not events** |
| Share of patients with hypoglycemic coma per year | 4.4% → 2.1% | 1995–2017 | van den Boom 2019 |

**Caveats**: DPV is a voluntary register (not full population), but the largest available T1D dataset in DACH. Improvement coincides with technology rollout but is observational. The van den Boom cohort is **n=96,547, median age 17.9 y** — predominantly paediatric; the trend figures are not adult-specific (**adult 2017 values: pump 37%, CGM 15%**). ⚠ **The CGM series counts any use ≥1 day/year**, and the authors state that between 2007 and 2015 CGM was *"predominantly used short term (<30 days/year), mainly for diagnostic purposes"*; sustained use in 2015–2017 was **25% at ≥30 d/y and 19% at ≥100 d/y**. Do not read 38% as therapeutic CGM uptake.

**Sources** (the same numbers are reported secondhand in Kordonouri & Kerner, *Internist* 2021, a narrative review; chain in [`kordonouri_2021_internist_analysis.md`](kordonouri_2021_internist_analysis.md)):
- van den Boom L, Karges B, … Holl RW. *Diabetes Care* 2019;42(11):2050–2056. https://doi.org/10.2337/dc19-0345
- Schütt M, Fach E, Seufert J, et al. *Diabet Med* 2012;29:e176–e179
- Kalscheuer H, Seufert J, Lanzinger S, et al. *Diabetes Care* 2019;42:e34–e36

---

## Source 3: DAV — Substandard Risk Guidance for Diabetes

**No publicly accessible DAV "Hinweis" or "Fachgrundsatz" specifically on diabetes underwriting was found.** DAV publishes general actuarial standards (e.g., 2025-01-27 Hinweis Risikobewertung); diabetes underwriting tables are, to our knowledge, held in reinsurer manuals and not public.

Observations from broker/insurer web pages (NOT from DAV; not systematically sourced [unverified]):
- T1D applicants typically receive Risikozuschlag or are declined
- Surcharge depends on type of diabetes, age, HbA1c, complications, duration
- Age >20 at application + diagnosis ≤10 years ago + good metabolic control + no complications can lead to acceptance with surcharge
- HbA1c thresholds appear dominant in recent diabetes-specific products

General DAV reference (not diabetes-specific): https://aktuar.de/content/PDF/Fachwissen/2025-01-27_DAV-Hinweis_Risikobewertung.pdf

**Caveat**: The absence of a public DAV diabetes guideline is itself a finding — risk-assessment tables are reinsurer IP, so the rating logic for CGM-based metrics cannot be checked from public sources.

---

## Source 4: GDV — Risikolebensversicherung Market Data

| Indicator | Value | Year |
|---|---|---|
| Life insurance contracts in force (Germany, all types) | 80.3 million (−1.4% YoY) | 2024 |
| Gross premiums life insurance (incl. Pension) | EUR 94.6 bn (+2.8%) | 2024 |
| Gross premiums life insurance (without Pensionskassen) | EUR 91.8 bn (+3.1%) | 2024 |
| Recurring premiums | EUR 66.3 bn | 2024 |
| Single premiums | EUR 28 bn (+10%) | 2024 |

**Risikoleben-specific volumes**: not publicly disaggregated in indexed pages. Detailed "Die deutsche Lebensversicherung in Zahlen 2024" Tables 32–34 contain the granular split (not extracted here).

Source: https://www.gdv.de/gdv/statistik/jahresmedienkonferenz-zahlen-und-daten/lebensversicherung-2024-165748

---

## Source 5: IQWiG — AID Assessment Status

**No standalone IQWiG benefit assessment of AID/Closed-Loop systems exists.** Closest items:
- **IQWiG V22-05**: "Leitliniensynopse für die Aktualisierung des DMP Diabetes mellitus Typ 1" — final report v1.1, 6 Mar 2024. Reviewed 1,271 recommendations; identified update needs incl. CGM/pumps, but no primary benefit assessment of AID.
- **IQWiG D12-01** (rtCGM, 2015) — referenced in 2016 G-BA decision; covered in the BU evidence brief.
- **IQWiG A24-90/A24-91** — Insulin icodec assessments (2024–25), unrelated to AID.

Source: https://www.iqwig.de/en/projects/v22-05.html

**Caveat**: The German market relies on international AID evidence (NICE TA943 UK 2023, ADA Standards 2024/2026) and DPV register data, without a domestic HTA-grade public statement. This is a gap in the public evidence base.

---

## Source 6: DDG Gesundheitsbericht 2025

**Source URL**: https://www.ddg.info/fileadmin/user_upload/Gesundheitsbericht_2025_final.pdf (144 pp.)

### 6.1 Diabetes population (DDG 2025 headline figures)

| Indicator | Value | Notes |
|---|---|---|
| **Adults with T1D in Germany** | **~340,000** | DDG 2025 ("Wichtige Aussagen und Fakten", p.11) |
| Children/adolescents with T1D | ~32,000 | |
| **Adults with T2D (total)** | **≥9.1 million** | DDG 2025 p.11 — alternate DDG figure of ~8.6 million quoted in [`cgm_uptake_global.md`](cgm_uptake_global.md); both reference the DDG 2025 Gesundheitsbericht with slight version drift |
| Children/adolescents with T2D | <1,000 | |
| **Adults with T2D — insulin-treated (total)** | **~1.8–2.0 million** | **estimate** — derived from typical DDG-/Tönnies-DDZ-/SHI-claim-data published proportion of ~21 % of T2D adults on any insulin regimen. **Requires primary-source verification** against the DDG 2025 §Insulintherapie sub-table or a Tönnies/Rathmann DDZ extraction. |
| — of which T2D-BOT (basal-insulin only, often + GLP-1 RA / SGLT2i) | ~1.0–1.3 million | **estimate** — T2D on basal insulin; corresponds to the Wilmot 2026 FreeDM2 inclusion criteria (basal insulin + SGLT2i / GLP-1 RA — see [`wilmot_2026_freedm2_analysis.md`](wilmot_2026_freedm2_analysis.md)) |
| — of which T2D-ICT (intensified, multi-injection or pump) | ~0.5–0.7 million | **estimate** |
| Adults with T2D — non-insulin-treated | ~6.8–7.3 million | derived as residual (T2D total − insulin-treated total) |

*The adult T1D figure (340,000) is the upper bound of the IDF/DPV estimate range.*

*The T2D-insulin-treated subgroup numbers are **estimates** of unverified provenance (proportion of T2D adults on insulin taken from general German claims-data literature) and are flagged `requires-verification`; they should be replaced by a primary-source extraction from the DDG 2025 report or DDZ/claims-data publications before any use.*

### 6.2 Life expectancy gap — German T1D-specific

| Indicator | Value | Source ref |
|---|---|---|
| **Men with T1D age 25: LE shortening vs no-diabetes** | **−8.1 years** | DDG 2025 p.11 ref [28] = **Carstensen 2021 (Danish, PMC7929801)** — ⚠ not German, see note |
| **Women with T1D age 25: LE shortening vs no-diabetes** | **−8.2 years** | DDG 2025 p.11 ref [28] = Carstensen 2021 (Danish) — ⚠ not German |

> ⚠ **Scope**: DDG ref [28] is **Carstensen B et al., *Lifetime risk and years lost to type 1 and type 2 diabetes in Denmark, 1996–2016*, BMJ Open Diab Res Care 2021;9(1):e001065** (PMID 33653710). The −8.1/−8.2y are its Danish 2016/17 values at age 25; the DDG report imported them for want of a German T1D life-table. **This is a Danish figure, not German-resident-T1D evidence** — do not present it as domestic. Detail: [`../knowledge/mortality/german_t1d_le.md`](../knowledge/mortality/german_t1d_le.md).
| Men with all-diabetes age 20: remaining LE | 50.6 vs 59.6 yrs (gap −9.0y) | DDG 2025 p.11 ref [26] |
| Women with all-diabetes age 20: remaining LE | 56.2 vs 64.0 yrs (gap −7.8y) | DDG 2025 p.11 ref [26] |
| All-T2D attributable deaths in Germany | 137,000 (16% of all deaths) | DDG 2025 p.11 ref [25] |

**Note**: the 8.1/8.2y gap at age 25 is a **Danish** register figure (Carstensen 2021, DDG ref [28]; see the scope note above), not a German one. It is narrower than the Scottish gap from Livingstone 2015 (11.1/12.9y at age 20), but the two differ by age basis (25 vs 20), period (2016/17 vs 2008–10) and country, so the difference cannot be attributed to care quality or to a better-controlled German cohort — there is no German cohort in the comparison.

### 6.3 Cardiovascular mortality trend (DDG 2025 p.12)

> "Die kardiovaskuläre Mortalität ist bei Menschen mit Diabetes in den letzten Jahrzehnten deutlich gesunken. Krebserkrankungen sind für einen größeren Anteil der Todesfälle verantwortlich als Gefäßerkrankungen."

CV mortality has fallen significantly; cancer now accounts for a larger share of deaths than vascular disease in people with diabetes. Strengthens the case that the chronic mortality gap is closing in the modern era.

### 6.4 AID adoption in Germany (DDG 2025 pp.77–78)

| Indicator | Value | Notes |
|---|---|---|
| **Adults with T1D using AID in Germany** | **~23%** (incl. 1.7% DIY-AID) | DDG 2025 p.77 |
| Pediatric T1D: would benefit from AID (diabetologist estimate) | 90% | |
| Adult T1D: would benefit from AID (diabetologist estimate) | 86% | |
| Adults with T2D + ICT: would benefit from CGM-AID | 50.7% | |

### 6.5 AID is now declared standard of care for pediatric T1D in Germany

DGPAED (Deutsche Gesellschaft für Pädiatrische Endokrinologie und Diabetologie), DDG 2025 p.55, "Wichtige Aussagen und Fakten":

> "Automatisierte Insulindosierungssysteme (AID-Pumpen) sind der Therapiestandard für Kinder und Jugendliche mit Typ-1-Diabetes. Für Kinder unter 2 Jahren gibt es noch kein zertifiziertes AID-System."

Although there is no formal G-BA Methodenbewertung for AID, the German paediatric diabetes society has declared AID the therapy standard for children and adolescents. This is a professional-society position, not a regulatory decision.

### 6.6 DDG-endorsed AID effects (p.77)

> "AID-Systeme führen zu einer deutlich verbesserten Glukoseeinstellung, weniger Hyper- und Hypoglykämien und für die Nutzenden zu geringeren Belastungen und einer erhöhten Autonomie und verbesserten Lebensqualität."

Translates: AID systems lead to substantially improved glucose control, fewer hyper- and hypoglycemic events, lower burden, increased autonomy, and improved quality of life.

### 6.7 DKA at T1D manifestation — deprivation gradient (DDG 2025 p.107)

| Setting | DKA rate at manifestation |
|---|---|
| Children/adolescents in socioeconomically disadvantaged regions | 4.5% |
| Children/adolescents in better-off regions | 2.4% |

Almost 2× gradient by deprivation. Relevant to risk underwriting if socioeconomic profile correlates with subsequent DKA event rate. Trend persists despite general care improvements 2014–2020.

### 6.8 DPV register coverage (DDG 2025 p.105)

| Population | Share captured by DPV register |
|---|---|
| Pediatric T1D | >90% (longitudinal) |
| Adult T1D | 25% |
| Adult T2D | 5% |

DPV pediatric data is near-population-coverage; adult T1D coverage is partial but the largest single dataset in DACH. Adult T1D-specific population-wide data would require GKV claims linkage (FDZ Gesundheit).

### 6.9 Diabetes economic burden (DDG 2025 pp.109–112)

| Indicator | Value | Year |
|---|---|---|
| Direct annual diabetes-related costs in Germany | EUR 38.5 bn (Platz 4 worldwide) | 2021 |
| PALY loss per T2D patient by age 69 | 2.6 years | 2020 |
| Diabetes DALY ranking (women) | Rank 6 (897 DALY/100,000) | 2017 |
| Diabetes DALY ranking (men) | Rank 5 (1,028 DALY/100,000) | 2017 |
| Direct cost per paediatric T1D patient (age <20) | **EUR 3,524/yr** (IQR 1,831–4,743), 2007; **+20%** per patient vs 2000 (inflation-adjusted), **+47%** in total | DDG ref [18] = **Bächle CC, Holl RW, … Rosenbauer J, Icks A; DPV Initiative.** "Costs of paediatric diabetes care in Germany: current situation and comparison with the year 2000." *Diabet Med* 2012;29(10):1327–34 (DOI 10.1111/j.1464-5491.2012.03645.x; PMID 22417295). **n=14,185**, DPV, statutory-health-insurance perspective. Paywalled — abstract-verified |
| Cost split, paediatric T1D 2007 | hospitalisation **32%** · glucose self-monitoring **29%** · insulin-pump therapy **18%** · insulin **15%** | Bächle 2012 — matches the DDG text exactly |
| Total German paediatric diabetes care cost | **>EUR 110 m** (2007), up from EUR 66.8 m (65.4–68.1) in 2000 | Bächle 2012 / Icks 2004 |
| Year-2000 baseline (the comparator study) | EUR **2,611**/patient-year (IQR 1,665–2,807); split SMBG 37% · hospitalisation 26% · insulin 21% · ambulatory 9% | **Icks A, Rosenbauer J, … Holl RW.** "Direct costs of pediatric diabetes care in Germany and their predictors." *Exp Clin Endocrinol Diabetes* 2004;112(6):302–9 (PMID 15216447). Costs rose with age, duration and HbA1c (p<0.01) |
| Families reporting moderate-to-severe financial losses in the first year after their child's T1D diagnosis | **46.4%** (of n=1,144) | Source is **Dehn-Hindenberg A, Saßmann H, … Lange K.** "Long-term Occupational Consequences for Families of Children With Type 1 Diabetes: The Mothers Take the Burden." *Diabetes Care* 2021;44(12):2656–2663 (DOI 10.2337/dc21-0740; PMID 34697032; **Open Access**) — the DDG Gesundheitsbericht's ref [19] at p.112. Abstract-verified |
| Mothers who **stopped working** after their child's T1D diagnosis | **15.1%** | Dehn-Hindenberg 2021. A further **11.5% reduced hours**; mothers of preschool children worst affected (p<0.001). **Fathers' working status hardly changed** (p=0.75) |
| Change in family occupational/financial burden, 2003 → 2018 | **none** (p=0.59 / p=0.31) | Dehn-Hindenberg 2021 — 15 years of technology and reimbursement progress did not reduce the household-level burden |

**Scope note on the Bächle/Icks cost rows.** Both are **paediatric** (age <20) and both are **DPV**-derived, so the register's paediatric skew applies as it does to the van den Boom rows. The 2007 data are now ~20 years old and entirely **pre-CGM** — note that *glucose self-monitoring was 29% of total cost via test strips* (37% in 2000), which is the line item CGM later replaced. That makes the pair useful as a **cost-structure baseline** for any CGM cost-offset argument, and unusable as a current cost figure. No adult-T1D German cost equivalent was identified.

**Scope note on the Dehn-Hindenberg rows.** This is a **paediatric-onset** study (child ≤14 y at diagnosis, mean 6.7 y), and the occupational/financial outcomes are measured on the **parents — overwhelmingly the mothers — not on the person with diabetes.** It is household-economics evidence, not mortality evidence and not BU evidence for the insured life, so it is kept in this economic-burden section and not used in the mortality or BU briefs.

### 6.10 What the Gesundheitsbericht does NOT contain

- ~~No T1D-specific severe hypoglycemia rate for German adults~~ — Schütt 2012 Table 1 gives it by band: **21–40 y = 29.9 / 100 patient-years, 41–60 y = 38.1**, 61–80 y = 40.3, ≤20 y = 21.8. The pooled 24.3 (≤60 y) is **74.8% children** and understates adult SH. Data are September 2010, i.e. **pre-CGM** — the open gap is that no *contemporary* German adult SH rate exists. A single-registry repeat of two published designs would close it; sketched in [`research_proposal_cgm_bu_gkv.md`](../research_proposal_cgm_bu_gkv.md) §"Adjacent study". (The 4.03/100 py figure for age 18–30 is a **DKA** rate from Kalscheuer 2019, not SH.)
- No T1D-specific cause-of-death distribution
- No before/after CGM or AID German mortality outcome data
- No DKA or SH hospitalisation rate by year for adults

These gaps remain open — DPV register or FDZ Gesundheit linkage would fill them.

---

## Cross-Source Summary Table

| Theme | Best public number (Germany) | Source | Year |
|---|---|---|---|
| T1D prevalence, children 0–17 | 243 / 100k; ~34,567 cases | RKI/diabsurv | 2022 |
| T1D incidence, children 0–17 | 33.2 / 100k py; ~4,727 new | RKI/diabsurv | 2022 |
| T1D prevalence, adults | Not directly published; estimate 0.3–0.4% (~250–340k) | DPV / IDF Atlas | 2023 |
| All-diabetes deaths | 25,558 | RKI/Destatis | 2023 |
| All-diabetes ASR | 25.4 / 100k | RKI | 2023 |
| Diabetes share of all German deaths | ~21% | Jacobs et al. Diabetes Care | 2010 data |
| MRR all-diabetes age 30–34 (women) | 6.76 | Schipf et al. PMC7789443 | 2013–14 |
| DKA inpatient incidence, T1D adults ≥18 | 2.5 / 100 py | DPV (Kalscheuer 2019) | 2000–2016 |
| Insulin pump use T1D | 53% | DPV | 2017 |
| CGM coverage decision | G-BA Beschluss 2623 | g-ba.de | 16 Jun 2016 |
| AID coverage pathway | HMV PG 03 + PG 30 (no G-BA decision) | GKV-SV | from 2023 |
| Life insurance contracts (all) | 80.3 million | GDV | 2024 |
| Life insurance gross premiums | EUR 94.6 bn | GDV | 2024 |
| Risikoleben specific market | Not publicly disaggregated | — | — |
| DAV diabetes underwriting guidance | No public document | — | — |
| IQWiG AID assessment | None published | — | — |

---

## Critical Data Gaps

1. **T1D-specific mortality in Germany.** Destatis aggregates E10–E14; T1D-only mortality requires DPV register access or claims-data studies.
2. **No G-BA Methodenbewertung or IQWiG benefit assessment of AID.** Structural gap relative to NICE TA943 (UK). German payers reimburse AID via HMV listing without an HTA-grade public evidence statement.
3. **No public DAV diabetes underwriting guideline.** Numerical rating tables are reinsurer IP, so how CGM-based metrics would be rated cannot be checked from public sources.
4. **GDV does not publish Risikoleben-specific volumes** in indexed online statistics. Tables 32–34 of the full PDF required.
5. **DKA/SH hospitalisation rates in Germany.** Available in DDG Gesundheitsbericht 2025 (binary PDF).
6. **No T1D adult prevalence figure on RKI public pages.** Adult numbers come from DPV/IDF estimates only.
7. **Time-in-range / GMI thresholds in underwriting.** Not addressed in any German public source — emerging international literature only.

---

## Sources

- [G-BA Beschluss 2623 (rtCGM)](https://www.g-ba.de/beschluesse/2623/)
- [G-BA Beschluss 7071 (Insulin icodec T1D)](https://www.g-ba.de/beschluesse/7071/)
- [GKV-SV Hilfsmittelverzeichnis PG 30](https://www.gkv-spitzenverband.de/media/dokumente/krankenversicherung_1/hilfsmittel/fortschreibungen_aktuell/06_2023/20230601_Produktgruppe_30_Hilfsmittel_zum_Glukosemanagement.pdf)
- [RKI Diabetes Sterblichkeit](https://www.gbe.rki.de/DE/Themen/Gesundheitszustand/KoerperlicheErkrankungen/DiabetesMellitus/DiabetesSterblichkeit/diabetesSterblichkeit_node.html)
- [RKI T1D Prävalenz U18](https://www.gbe.rki.de/DE/Themen/Gesundheitszustand/KoerperlicheErkrankungen/DiabetesMellitus/Typ1DiabetesPraevalenzU18/typ1DiabetesPraevalenzU18_node.html)
- [RKI T1D Inzidenz U18](https://www.gbe.rki.de/DE/Themen/Gesundheitszustand/KoerperlicheErkrankungen/DiabetesMellitus/Typ1DiabetesInzidenzU18/typ1DiabetesInzidenzU18_node.html)
- [RKI BURDEN 2020 / YLL](https://diabsurv.rki.de/Webs/Diabsurv/DE/startseite/artikel/2022-03-09_daten_burden.html)
- [Schipf et al. (Excess mortality)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7789443/)
- [van den Boom, Karges, … Holl — DPV technology + outcome trends 1995–2017, *Diabetes Care* 2019](https://doi.org/10.2337/dc19-0345) *(the primary; PMC8024935 = Kordonouri & Kerner, `Internist` 2021, is the narrative review that reports it secondhand)*
- [IQWiG V22-05 (DMP T1D)](https://www.iqwig.de/en/projects/v22-05.html)
- [GDV Lebensversicherung 2024](https://www.gdv.de/gdv/statistik/jahresmedienkonferenz-zahlen-und-daten/lebensversicherung-2024-165748)
- [DDG Gesundheitsbericht 2025 (PDF)](https://www.ddg.info/fileadmin/user_upload/Gesundheitsbericht_2025_final.pdf)
- [AGDT/diabetes-technologie.de](https://diabetes-technologie.de/bericht_insulinpumpen-als-kassenleistung/)
- [Destatis Todesursachen](https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Gesundheit/Todesursachen/Tabellen/_tabellen-innen-todesursachen.html)
