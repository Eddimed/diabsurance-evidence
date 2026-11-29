# From hazard ratio to rated premium — the bridge (RLV / mortality side)

The dossier holds epidemiological relativities (Wei, Kim, Lind, Hallström) on one side and the DAV pricing machinery (`dav_mortality_tables.md`, `dav_best_estimate_lv.md`, `allianz_tarif_ld0u.md`) on the other. **Nothing connected them.** This file is that connection: what has to happen to an HR before it becomes a premium, which steps the dossier can already evidence, and which need reinsurer-pool data.

Written 2026-08 to answer the question *"if the HR for PwD vs the general population is 1.41, what premium does that imply?"* (working draft v1.0, 2026-11-29).

**Section-reference convention**: a bare **§n** always means *this file*. `evidence_brief_mortality.md` also has a §6 and a §6.1 on a related subject (International Precedent / the Allianz tariff), so **every cross-file reference here names its file.**

**State as of 2026-08-11.** Steps ③–⑤ are evidenced from the DAV tables; step ② is estimated here for the first time ([A2](#a2)); step ① and [A3](#a3) remain open and need reinsurer-pool data (§8).

**Basis: unisex**, since German life insurance has been unisex since Test-Achats — see §2 and [`unisex_tarifierung.md`](unisex_tarifierung.md). Sex-split values are given throughout as a sensitivity.

**Scope**: mortality / Risikoleben. **Every number in this file is a mortality figure** — k is a ratio of two mortality tables, and the ≈1.03–2.10× results in §2.1 are Risikoleben-side only. The BU analogue is harder (incidence + reactivation + Karenzzeit) and is deliberately not attempted here — see `dav_bu_tables.md` and the Heider blueprint in `genre_rc23_3_raucherstatus_analysis.md`.

**Why the BU side cannot simply repeat this calculation.** The mortality re-basing works because *a death is the same event on both sides of the ratio* — Eurostat and DAV 2008 T count the same thing, so dividing one by the other isolates selection. BU has no such comparator. The private-insurance BU event (**VVG / ALB-BU: ≥50% unable to pursue the insured occupation**) is a *different construct* from the statutory one (**EM-Rente, SGB VI: <3h / 3–6h Restleistungsvermögen, assessed by DRV**) — two legal constructs that should not be conflated. Dividing DRV EM-Rente rates by DAV 2021 I Invalidisierungswahrscheinlichkeiten would compare two different events, not two measurements of one event, and the resulting "k" would be meaningless.

So on the BU side the [A2](#a2)-type question is **not posable in this form**, and that is before the upstream problem: there is no CGM-era BU incidence stratified by glycaemic band at all (`evidence_brief_reinsurance.md` §2.3, gap #1). The BU route runs through **reinsurer-pool experience** (the Heider method — a relativity built on the insurer's own base from adjacent pools) or **DPV × DRV linkage** (`research_proposal_cgm_bu_gkv.md`), not through a population-vs-insured ratio.

**Framing**: consistent with the standing position that the CRS is a **pricing instrument first**. Where the margin sits — best-estimate vs prudent — is reinsurer-dependent and is treated below as a placement question, not a fixed answer.

---

## 0. The headline

**HR 1.41 does not mean +41% premium.** It means, roughly and in this order:

```
HR 1.41  (vs general population)
   │  ① is it constant over the policy term?            → usually not
   ▼
q multiplier vs GENERAL POPULATION ≈ 1.41
   │  ② re-base onto the applicant's STANDARD CLASS         → THE GAP
   │     (insured lives, and NR or R — not the Aggregat:
   │      smoking is asked and priced)
   ▼
O/E vs DAV 2008 T NR   ≈ 1.41 × 2.10 ≈ 3.0   (non-smoker, ages 30–55; §2)
O/E vs DAV 2008 T Agg. ≈ 1.41 × 1.54 ≈ 2.2   (portfolio-level comparison only)
   │  ③ apply margin placement (2. Ordnung → 1. Ordnung, +18% or +34%)
   ▼
rated q used in pricing
   │  ④ risk premium scales; expense + profit loadings do NOT
   ▼
gross premium increase  <<  the mortality increase
```

And the euro amount is dominated by a fifth thing none of the above captures: **attained age**, because premium follows *absolute* excess mortality, while the HR describes *relative* risk — and in T1D the two run in opposite directions across the age range.

---

## 1. Step ① — is the HR stable across the term?

A single HR is an average over the study's follow-up. Wei 2025's 1.41 averages 10.2 years. A Risikoleben term runs 20–30 (the Allianz LD0U sample point is a **30-year** term from age 30).

The dossier's own evidence says a flat HR is wrong:

| Source | Pattern |
|---|---|
| Schipf (German SHI, all-diabetes) | MRR **6.76** at age 30–34 → 3.12 at 50–54 → 1.13 at 95+ |
| Patsoukaki 2025 | T1D-vs-T2D HR flips 0.89 → **1.47** at >60 y once diabetes *duration* enters |
| Hallström 2022 | Complication status, not age, is the main risk driver (35–50 with CVD ≥ 65+ without) |

Relative risk is **highest where absolute mortality is lowest**. These two errors do not cancel — they mis-state the premium in opposite directions at opposite ends of the term. A term-life rating needs an age-graded relativity vector, not a scalar.

**Status**: the dossier has the *shape* of the age dependence but no T1D-specific age-graded HR vector. This is the single biggest technical gap for pricing.

---

## 2. Step ② — the denominator problem (the gap this file exists to name)

Wei's 1.41 is **T1D vs general-population controls** (`../../evidence/ratio_reference.md` Family A). German term life prices off **DAV 2008 T**, whose data basis is *"Versichertenbestände mit Todesfallrisiko bei öffentlichen Versicherern"* plus reinsurer pool data — an **insured-lives** table, built from **policy year 6 onwards** so that underwriting selection is already stripped out of it (`dav_mortality_tables.md`; see the floor reasons below).

Insured lives are healthier than the general population. So:

```
q_PwD  = 1.41 × q_genpop
q_genpop = k × q_DAV2008T          with k > 1
q_PwD  = 1.41 × k × q_DAV2008T     → k = 2.10 (unisex NR, ages 30–55) ⇒ ≈ 3.0 × DAV 2008 T NR
```

### The estimate

Series at [`dav_2008_t_vs_population_k.csv`](dav_2008_t_vs_population_k.csv) — 255 rows, three sexes × three standard classes. Rebuild with [`../../scripts/build_k_table.py`](../../scripts/build_k_table.py); k is computed from the qx stored alongside it, so the file verifies from its own columns.

Method: DAV 2008 T 2. Ordnung against a **contemporaneous** German population life table — Eurostat `demo_mlifetable` (`PROBDEATH` = qx), Germany, **averaged over 2001–2004**, which is exactly DAV 2008 T's own observation window. Period-matching means the ratio carries no secular-trend component.

#### Which denominator: the standard class the applicant is actually priced in

**Individually underwritten German term life does not price off the Aggregat.** Smoking is asked on the health questionnaire, the applicant is classified, and they pay the **Raucher** or **Nichtraucher** rate. The DAV publishes the R/NR companion tables *because* that is how the market works. The Aggregat is a **derived blend** — decomposed under an assumed Raucheranteil (~31% male / 22% female at age 30, carried in `dav_2008_t_qx.csv`) — and its legitimate uses are collective and no-underwriting business, the DAV reference table, and **DAV 2021 I's active-life mortality basis on the BU side**. None of those is our case.

**k, unisex, by standard class:**

| Age | vs Aggregat | **vs Nichtraucher** | vs Raucher |
|---|---|---|---|
| 20 | 1.11 | **1.17** | 0.99 |
| 30 | 1.36 | **1.59** | 0.97 |
| 40 | 1.64 | **2.28** | 0.97 |
| 50 | 1.54 | **2.17** | 0.84 |
| 60 | 1.38 | **1.78** | 0.65 |
| 70 | 1.05 | **1.21** | 0.47 |
| **mean, ages 30–55** | **1.54** | **2.10** | **0.91** |

![Figure 15 — Re-basing factor k by age and standard class, Germany 2001–2004, unisex. k = q(German population, Eurostat, 2001–04 mean) ÷ q(DAV 2008 T, 2. Ordnung), plotted for Nichtraucher (blue circle, solid), Aggregat (grey square, solid) and Raucher (lime triangle, dashed) over attained ages 18–75, with the Risikoleben core band 30–55 shaded and the k=1.0 line marked. NR and Aggregat both trace an inverted-U peaking at age 43 — 2.39 and 1.68 respectively — and fall back toward 1.0 by 75. The Raucher curve runs at or below 1.0 throughout, declining to 0.47 by age 70. Means over ages 30–55: NR 2.10, Aggregat 1.54, Raucher 0.91. Generated by `plots/selection_factor_plot.py`.](../../plots/output/fig15_selection_factor_k.png)

**So the headline HR 1.41 re-bases to ≈ 1.41 × 2.10 ≈ 3.0 × DAV 2008 T NR** for a non-smoking applicant in the core band — not the 2.2× the Aggregat comparison suggests, and emphatically not 141%.

#### What k measures, and why it is no longer called a "selection factor"

The three columns decompose cleanly:

> **k(NR) = k(Aggregat) × smoking-mix = 1.54 × 1.36 = 2.10** over ages 30–55.

Against the **Aggregat**, k is approximately **underwriting selection alone**. Against **NR** it is selection **plus** the fact that the general population is ~30% smokers at these ages while the NR class is 0%. Both components are real for a non-smoking applicant and neither is double-counted: Wei's stratum has absolute mortality ≈ q_population, their benchmark is q_NR, and the ratio is what it is.

Against **R**, k runs *below* 1.0 — the general population has lower mortality than an insured smoker. That is arithmetic (the population is ~70% non-smokers), not negative selection, and it is why **"selection factor" is the wrong name**. The quantity is a **re-basing factor to a named standard class**.

⚠ **The NR and R columns carry one assumption the Aggregat column does not.** DAV 2008 T R and NR are **derived** from the Aggregat under an assumed Raucheranteil and Übersterblichkeit — the same data split under DAV's assumptions, not independently observed. That is precisely the estimation risk the DAV itself prices at **+10 pp of Irrtumszuschlag** for sub-tables ([A5b](#a5b)). **2.10 therefore deserves a wider error bar than 1.54**, even though the direction is not in doubt.

#### Why unisex, and the sex split as sensitivity

1. **German life insurance has been unisex since Test-Achats** (ECJ C-236/09, in force 21 Dec 2012). Sex is not a pricing axis; smoking is. That asymmetry is why the tables above lead with standard class and keep sex as a sensitivity. Judgment, the §20(2) AGG consequence, and how much the 50/50 weighting is actually worth (~4% per 10 pp of assumed mix): [`unisex_tarifierung.md`](unisex_tarifierung.md).
2. **It is the correct match to the numerator.** Wei's 1.41 is measured on a **mixed-sex cohort**. Multiplying it by a male-only k would be precisely the numerator/denominator mismatch `../../evidence/ratio_reference.md` exists to police — the same error one file down the chain.

**Construction**: the ratio of 50/50-**blended qx**, not the average of the two sexes' k values. Unisex pricing blends the mortality and *then* applies one relativity, so ratio-of-averages is the construction with pricing meaning; average-of-ratios has none. The 50/50 weighting is itself an assumption — a real tariff weights by portfolio composition, and a T1D book is not 50/50.

The sex split, on the Aggregat basis, kept because it is the method check (the inverted-U is what theory predicts) and the only way to see what the blend assumes:

| Band | male | female | unisex |
|---|---|---|---|
| **ages 30–55** | 1.64 (1.33–1.85) | 1.38 (1.29–1.45) | 1.54 (1.36–1.68) |
| ages 25–65 | 1.54 (1.15–1.85) | 1.33 (1.11–1.45) | 1.46 (1.15–1.68) |

#### Why these are floor values, not point estimates

1. **The table is *ultimate*, by design.** The Richtlinie builds DAV 2008 T from **policy year 6 onwards** *"zur Eliminierung von Selektionseffekten … die Tafel ist somit eine **Schlusstafel**"*, and calls it *"im Wesentlichen frei von durch die Risikoprüfung bei Versicherungsbeginn resultierenden Selektionseffekten"*. There is no "select" variant to substitute — the denominator is post-selection by construction. A **newly underwritten life sits below it for roughly five years**, so effective k in early policy years — the pricing case — is **higher** than these values.
2. **DAV 2008 T 2. Ordnung carries implicit margins** from smoothing, extrapolation and Spätschadenkorrektur. If the true insured-lives best estimate sits below the published 2. Ordnung, k is larger still.
3. **Eurostat runs ~1.2–1.8% *below* Destatis** over ages 18–80 (mean ratio 0.988 male / 0.982 female), so the population numerator is if anything too small. Direction is favourable: it makes k an under-estimate. ⚠ Validated at **2021/23**, the only period for which Destatis publishes qx by single age — **not** at 2001–2004. A systematic ~1.5% offset is more likely a smoothing-methodology difference (Destatis smooths over three years, Eurostat is annual) than a data-quality one, but that is an inference, not a check on the series actually used.
4. **Selection may have changed since 2001–04.** The period match buys freedom from trend confounding at the cost of currency.

#### Two figure variants — and which to use

| File | Caveats on the figure | Use |
|---|---|---|
| `fig15_selection_factor_k.png` | no | **Default** — because in this repo the figure is embedded in a memo that supplies the caption. Use only where the caption below is reproduced. |
| `fig15_selection_factor_k_w_note.png` | **yes** | When the figure **travels alone** — deck, email, anything with no caption attached. |

Both come from one code path (`with_note`), so they cannot drift apart, and the plot script prints a reminder on every run that the default carries no caveats.

⚠ **The risk is real and the naming does not carry it — the caption does.** The numbers on this chart (2.10 / 1.54 / 0.91) are the kind an actuary acts on, and every one of them is a **floor** for the four reasons above. A copy of the default variant with no caption attached is a misleading artefact.

**Caption block — reproduce in full wherever the default variant is used:**

> **Re-basing factor k by age and standard class, Germany 2001–2004, unisex.** k = q(German population, Eurostat `demo_mlifetable`, 2001–04 mean) ÷ q(DAV 2008 T, 2. Ordnung). Both sides are period-matched to DAV 2008 T's own observation window, so the ratio carries no secular-trend component. Means over ages 30–55: **Nichtraucher 2.10, Aggregat 1.54, Raucher 0.91**.
> **Read the standard class, not just the number.** Individually underwritten term life prices off NR or R — smoking is asked on the health questionnaire — so the Aggregat is not an applicant's benchmark. Against the Aggregat k is roughly underwriting selection; against NR it is selection **plus** the smoking-mix difference (1.54 × 1.36 = 2.10). Against R it falls below 1.0 because the general population has lower mortality than an insured smoker — arithmetic, not negative selection.
> **These are floor values, for four reasons.** (1) DAV 2008 T is an *ultimate* table (Schlusstafel, policy year 6+, built to eliminate selection effects), so a newly underwritten life sits below it and k in early policy years is higher. (2) Its 2. Ordnung carries implicit margins from smoothing and extrapolation. (3) Eurostat, validated against Destatis at 2021/23, runs 1.2–1.8% below it, so the population numerator is if anything too small. (4) Selection may have shifted since 2001–04. **The NR and R curves carry one further assumption**: both tables are *derived* from the Aggregat under an assumed Raucheranteil and Übersterblichkeit, not independently observed.
> **Cut at age 75** because DAV 2008 T uses insured data only for ages 15–75 and takes the edges from population data; beyond 75 the ratio is population ÷ population and is 1.0 by construction. Unisex is the ratio of 50/50-blended qx; a real tariff weights by portfolio composition. **k says nothing about the countervailing selection among underwritten people with diabetes** (assumption A3, unquantified).

#### What the shape confirms, and where it stops meaning anything

**The inverted-U is what actuarial theory predicts, which is a partial check on the method.** Both the NR and Aggregat curves peak at **age 43** — 2.39 and 1.68 — where mortality is dominated by screenable chronic disease, and fall toward 1.0 at the young end, where population mortality is accident-dominated and underwriting cannot screen it. The two curves peaking at the same age is itself reassuring: the smoking-mix component scales the curve rather than reshaping it.

⚠ **The curve stops carrying information at 75.** The DAV 2008 T Richtlinie §2 states the table uses insured data only for the *zentraler Altersbereich* **ages 15–75**, and that *"die Sterbewahrscheinlichkeiten der Randbereiche basieren auf Bevölkerungsdaten"*. **Above 75 the ratio is population ÷ population and is 1.0 by construction** — an artefact of the table, not a finding about selection. Figure 15 is cut at 75 for that reason, **and no mean quoted anywhere in this file may span past it.**

### 2.1 "Standard" does not mean the general population — and the dossier's parity results are stated against the wrong baseline

This is the consequence of [A2](#a2) that matters most, and it is not carried anywhere else in the dossier except by reference to here.

When an insurer says **standard rates**, it means its own standard class: **underwritten lives**, i.e. DAV 2008 T. When the dossier says a T1D subgroup sits at **"near-standard mortality"**, every underlying result is measured against the **general population**. Those are not the same baseline, and k is exactly the distance between them.

Run each parity result through the re-basing, over its **own** age span and against the standard class **matching its cohort's smoking composition** — 0% smokers → NR, population-typical mix → Aggregat:

| Result | As published | Cohort smoking | × k unisex (own span + class) | **vs DAV 2008 T** |
|---|---|---|---|---|
| **Wei 2025** — zero of 8 risk factors | no excess vs genpop (≈1.00) | **0% by construction** (smoking is factor 1 of 8) | **NR** 2.10 (ages 30–55) | **≈ 2.10 ×** |
| **DCCT/EDIC** — intensive arm | SMR **0.88** vs US genpop | unfiltered | Aggregat 1.49 (ages 30–65) | ≈ 1.31 × |
| **Hallström 2022** — no cardiorenal, ≥45 y | 5.55 / 7.08 = **0.78** vs controls | unfiltered | Aggregat 1.32 (ages 45–**75**) | ≈ 1.03 × |

**So "a T1D subgroup at general-population mortality" is a subgroup at roughly 1.03–2.10 × the insurer's standard table** — not at standard, and on the cleanest anchor not close to it.

Four things follow:

1. **The spread widened, and part of the widening is definitional, not substantive.** The three anchors are no longer answering the same question: Wei's rung is an **individual-pricing** statement (this non-smoking applicant vs the NR rate they would be charged), while DCCT and Hallström are **portfolio-level** (a mixed-smoking cohort vs a mixed-smoking book). Both are legitimate; they are not interchangeable, and the range 1.03–2.10 should never be quoted as though it were a confidence interval on one quantity.
2. **The rest of the spread is age.** Hallström's rung is ≥45 only, where k has already fallen to 1.32; Wei spans the younger band where k peaks. Comparing the three without their age spans attached overstates their disagreement.
3. **The most favourable rung is the flattered one.** Hallström is the only result that re-bases to approximately standard — and it is the one with the **comparator asymmetry** (filtered T1D against *unfiltered* controls ≥45). Wei, the cleanest design, is now the least favourable by a wide margin.
4. **The CRS Green band's indicative "Standard ± 25%" is supported only by the flattered, portfolio-level estimate.** On Wei, correctly classed, it would be **~210%**. That band figure predates this analysis and is labelled indicative, but it should not be repeated without the caveat.

#### Seven of Wei's eight are already available to pricing — which is why the count must not be used as a calibration scaffold

Wei's eight risk factors are not eight things the CRS would newly supply. **Seven of the eight are already priceable today** (`crs_calibration.md` §4.1):

| Wei factor | Where the insurer already has it |
|---|---|
| **Smoking** | Health questionnaire → **priced in the base table itself**, via R/NR |
| BMI, blood pressure, triglycerides, eGFR, albuminuria | Health questionnaire and accompanying labs → underwriting decision / loading |
| **HbA1c off-target** | The CRS axis — but as a *level*, HbA1c is already asked too |
| Physical inactivity | **Not meaningfully captured** — the one genuine gap |

So [A4](#a4) is not "the strata don't map onto observable variables". They largely do. The CRS's contribution is **not coverage** — the questionnaire fixes seven axes at issue, self-reported under §§19–22 VVG, while the CRS re-measures the glycaemic axis device-derived. ⚠ **Nor is it mainly *temporal resolution***: for a guaranteed-premium product with a capped corridor, continuous beats annual by very little (§6.4). **The surviving claim is a second, orthogonal axis — variability within a good mean — which no sampling cadence of a mean can recover.**

Two consequences for this file:

1. **A CRS relativity attaches on top of R or NR, not the Aggregat**, and should be quoted per smoking class.
2. **Wei's risk-factor *count* is the wrong calibration scaffold.** Calibrating a CRS relativity against "1 factor → HR 1.41" would charge again for factors the insurer has already priced — smoking explicitly in the base table, the other five through underwriting. What is left to calibrate on is the glycaemic axis at a resolution the questionnaire cannot reach, which is exactly the within-band question in `crs_calibration.md` §4.

#### What would rescue "standard": A3, and it has to be large

[A3](#a3) — the countervailing selection among *underwritten* people with diabetes — is the only thing that closes this. An applicant who passes medical underwriting, discloses under **§213 VVG** and self-selects into applying is selected relative to Wei's unselected registry cohort.

**For the Green band to be genuinely standard for a non-smoker, [A3](#a3) would have to be ≈ 2.1** — i.e. underwriting a PwD would have to achieve *more* than the selection underwriting achieves in the general population (1.54), because it would also have to absorb the smoking-mix gap. That is a demanding requirement, and it is harder than the ≈1.5 the Aggregat comparison implied.

**The factor overlap above argues [A3](#a3) is *modest*, and this is the strongest thing the dossier can currently say about it.**

[A3](#a3) asks a specific question: is an **underwritten** T1D life better than a **registry** T1D life *at the same risk-factor profile*? Wei's strata are already defined on smoking, BMI, BP, triglycerides, eGFR and albuminuria — **six of the very things a German medical underwriter screens on**. To the extent underwriting screens the same list, an accepted applicant is already *inside* Wei's low-factor stratum by construction, and underwriting earns **no further credit** for it. Formally: if underwriting screened on nothing but Wei's eight, [A3](#a3) would be exactly 1.0 and the Green band would sit at the full ≈210%.

[A3](#a3) exceeds 1.0 only through what underwriting adds **beyond** that list — disease history (cancer, cardiac, psychiatric), alcohol, occupation and hobby, family history, plus the §213 VVG disclosure duty and applicant self-selection. Those are real, but they are a thin residual next to a six-of-eight overlap, and nothing suggests they are worth a factor of two.

⚠ **This is an argument from construct overlap, not a measurement**, and it has a known soft spot: Wei's factors are **dichotomised at clinical thresholds**, whereas underwriting grades continuously and declines as well as loads. An applicant who clears every Wei threshold may still be loaded or declined, so underwriting does extract *some* selection Wei's binary count cannot see. That widens the residual without plausibly closing the gap.

**✅ Measured 2026-08, and the construct-overlap argument was right.** Four matched Allianz quote pairs (n = 4, one tool, one day, HbA1c band not recorded) put underwritten White-band lives at an implied **HR of 0.89–1.33** vs the general population — straddling Wei's zero-of-eight stratum (1.00) and below one factor (1.41). **That is where this reasoning predicted accepted applicants would land.** [A3](#a3) ≈ 1, on four observations. Derivation: **this file's [§6](#6-the-measured-market-loading--and-what-it-does-to-a3)**.

So the unfavourable branch appears to be the right one: **the Green band does not reach standard** — in these four quotes the carrier charges +92% to +184% for exactly these lives.

**The §8 pool-O/E question remains worth asking**, but as corroboration rather than as the only route: quoted prices are a carrier's *stated* view of the risk, while a pool O/E is its *realised* experience on underwritten lives against the insured-lives table. Gen Re's Heider faced the analogous population-vs-portfolio gap for smoking — *"smoker shares in insured portfolios run well below the population rate"* (`genre_rc23_3_raucherstatus_analysis.md`) — and settled it with exactly that kind of data.

#### The commercial reading — which the NR correction genuinely damages

On the NR basis the Wei anchor of **~210%** sits *above* what the German Risikoleben market is reported to charge — **100–200%**, or decline (`../../evidence_brief_mortality.md` §1.1). ⚠ The **150–200%** figure is the **BU** figure (`../../evidence_brief_reinsurance.md` §1.1) and must not be imported onto the RLV side. A better price from CGM data does not follow from 210% against a 100–200% baseline.

Two things stop that from being the end of the RLV case.

**1. The market charges what the epidemiology implies — measured, not inferred.** Four matched Allianz quote pairs (**§6 below**) give diabetes loadings of **1.92× to 2.84×** against the ≈2.10× this section derives, with implied HRs of 0.89–1.33 vs the general population. **The re-basing is consistent with the quoted prices**, and "Standard ± 25%" is not supported by them.

**2. The differentiation argument does not depend on the absolute level.** The CRS is a **pricing instrument** whose value is the *spread* between Green and Red, not the height of Green. Antiselection and cream-skimming against an HbA1c-only tariff work on relative resolution: if the CRS can separate lives that LD0U prices identically, that is worth something to a carrier whatever the base loading turns out to be. The absolute level determines whether the product is *attractive to the applicant*; the spread determines whether it is *valuable to the carrier*. [A3](#a3) governs the first, not the second.

**"Standard rates for well-controlled T1D" is not supported.** On the cleanest anchor, correctly classed, it is further from support than the Aggregat comparison suggested.

### 2.2 Research lead: is there a published k anywhere, for any country?

**Nothing in the dossier, and no published k series found for Germany.** The DAV Richtlinie constrains the curve (the two construction facts above) but publishes no ratio.

**The structural reason it is hard to find — and why that is not suspicious.** Both inputs are public in most developed markets: an insured-lives table (DAV 2008 T, CMI assured lives, SOA VBT) and a national life table (Destatis, ONS, CDC). **The quotient is not published because neither profession needs it.** Epidemiology's reference is the general population, because that is the right denominator for causal and public-health questions; insurance's reference is the insured portfolio, because that is what gets priced. Each field is internally consistent. The bridge is only needed when pricing *off epidemiological evidence* — which is unusual, and is exactly what the CRS does.

There is also a legitimate reason not to publish a headline figure: **k is not a constant.** It varies by **standard class** (2.10 NR vs 1.54 Aggregat vs 0.91 R in the core band), age (1.0 → 2.4 across our own curves), sex, policy duration, product and market. A single published number would be misused, so bodies publish the tables and leave the division to whoever needs it.

**Four names for the same quantity** — the discoverability problem, and the search terms for a next attempt:

| Tradition | Term |
|---|---|
| German (DAV Richtlinie) | **Selektionseffekte** |
| UK / US actuarial | **select vs ultimate** |
| US practice | **A/E (actual-to-expected) ratio** |
| Netherlands | **ervaringssterfte** / *ervaringssterftefactoren* |

Four literatures, four names, little cross-citation. Searching one misses the other three.

**Three leads, none verified — treat as unchecked:**

1. **Netherlands, the most promising.** The Dutch actuarial association publishes *ervaringssterftefactoren* alongside the Prognosetafel — factors converting **population** mortality to **portfolio** mortality, reportedly differentiated by socioeconomic proxy. That is a published k, inverted, treated as a routine input. If any market has done this openly it is this one.
2. **UK — CMI** assured-lives tables against **ONS** national life tables. Both sides public and well documented.
3. **US — SOA** A/E ratios against VBT / CSO.

**Priority: below the [A3](#a3) question.** A second country's k would show whether these magnitudes are typical or a German artefact, upgrading [A2](#a2) from *"one calculation, one country"* to *"consistent with published international practice"*. But it **does not touch [A3](#a3)**, which is what decides whether the Green band reaches standard. It is not a substitute for the pool-O/E question in §8.

`crs_calibration.md` §4.1 flags the reference-frame problem *between* the epidemiological anchors (Wei-vs-genpop vs Kim-within-user). It does not address this step.
---

## 3. Step ③ — margin placement

`dav_mortality_tables.md` gives the explicit figures, so this step is fully evidenced:

| Layer | Content |
|---|---|
| **2. Ordnung** | best-estimate-*leaning*; implicit margins from smoothing/extrapolation/Spätschadenkorrektur, no explicit loadings |
| **1. Ordnung** | 2. Ordnung **+ Schwankungszuschlag 7.4%** (95% level) **+ Irrtumszuschlag 10%** (parameter uncertainty, always) **+ optionally 15%** (pandemic scenario) → **+18% or +34% total**, age- and sex-independent |
| Solvency II **Best Estimate** | 2. Ordnung *minus* the implicit margins — the opposite direction |

Two consequences:

1. **A CRS relativity must state which layer it attaches to.** A factor calibrated against best-estimate experience and then applied to a 1. Ordnung table double-counts prudence by 18–34%.
2. **The CI on the epidemiological HR is not the actuarial margin.** Wei's 1.41 carries sampling uncertainty; the Irrtumszuschlag covers parameter-estimation uncertainty in the *table*. A reinsurer may well want an extra loading for the thin evidence base on top of both — that is a negotiation, not a calculation.

---

## 4. Step ④ — mortality multiplier → premium

Only the risk-premium component scales with mortality. Acquisition and administration costs are per-policy or per-sum-assured. German practice keeps them separate by expressing substandard rating as:

- **Übersterblichkeit / prozentualer Zuschlag** on mortality (e.g. "180% der Normalsterblichkeit"), or
- **Summen-/Stückzuschlag** — a flat extra per mille of sum assured, or
- a **Risikozuschlag** on the risk premium.

Allianz LD0U instead embeds it as a **band-loading on the base table** — the "DAV 2008 T × HbA1c-band factor" form (`allianz_tarif_ld0u.md`). That is the form the CRS extends, and per Heider (Gen Re, 2023) it sits as a **§6.6.2 Underwriting-Bedingungen modifier, not a new DAV table**.

Net effect: an 80% mortality load produces materially **less** than +80% on the gross premium. How much less depends on the expense structure, which the dossier does not have.

---

## 5. Step ⑤ — the age effect, which dominates everything above

Premium follows **absolute** excess mortality. Computed on the actual pricing basis — DAV 2008 T Aggregat, 2. Ordnung, from [`dav_2008_t_qx.csv`](dav_2008_t_qx.csv). Extra annual risk premium per **€100,000** sum assured at a rating of ×1.8:

| Attained age | q male | q female | Extra risk premium, male | Extra, female |
|---|---|---|---|---|
| 30 | 0.000561 | 0.000232 | **€45** | €19 |
| 40 | 0.000971 | 0.000651 | €78 | €52 |
| 45 | 0.001764 | 0.001137 | €141 | €91 |
| 55 | 0.004821 | 0.002909 | **€386** | €233 |
| 60 | 0.007764 | 0.004391 | €621 | €351 |

Same relativity, **~14× the cash impact** from age 30 to 60 for men. Note also the **sex spread** — female q at 30 is 41% of male — which unisex pricing averages away; a unisex CRS relativity inherits that averaging.

**The commercially important consequence: for a young Risikoleben applicant, even a heavy multiplier is a small absolute premium.** €45 a year of extra risk premium at age 30 is small relative to any favourable HR argument, and it is the opposite of the intuition that "1.41 sounds mild".

*(2. Ordnung shown because a relativity calibrated on best-estimate experience attaches there; multiply by 1.34 for 1. Ordnung — see §3.)*

---

## 6. The measured market loading — and what it does to A3

**A comparison was made in 2026-08.** Four matched pairs from the Allianz quote tool: for each profile, the standard product (*RLV Plus*) for a healthy non-diabetic and the Diabetestarif for the same age, sum and term, same day. **The ratio is the diabetes loading with [A2](#a2), [A6](#a6) and [A7](#a7) all cancelled** — same carrier, both Zahlbeiträge, no expense, uplift or trend assumption anywhere in it.

**Result (n = 4 matched quote pairs, one tool, one day, HbA1c band not recorded):** diabetes loadings of **1.92× to 2.84×**, implied HR **0.89–1.33** vs the general population. Individual quotes (ages, terms, prices) are not reproduced here.

Derivation and caveats: [`allianz_tarif_ld0u.md`](allianz_tarif_ld0u.md) §"The measured diabetes loading".

### 6.1 The denominator checks out

Modelled net level premium on DAV 2008 T **NR** 2. Ordnung unisex, divided by the observed standard premium, is **16.79 / 16.94 / 17.25** across three age/term combinations and across a male and a female quote. **Under 3% spread** — *RLV Plus* prices like a conventional DAV-based unisex tariff, so the denominator is doing what this file assumes.

### 6.2 Why price against price

Comparing a charged premium against a *model* (an undiscounted mean of q, or a table-derived pure risk premium) is not valid: it mixes general-population mortality or a pre-surplus table with a post-surplus Zahlbeitrag, and needs assumptions for expenses, Brutto/Zahl uplift and trend. The matched-quote comparison compares a price against a price and needs none of those. The measured loadings (1.92×–2.84×) bracket the ≈2.10× that §2.1 derives.

### 6.3 What it does to A3 — the construct-overlap argument is confirmed

§2.1 argued from **construct overlap** that [A3](#a3) should be ≈1: underwriting screens six of Wei's eight risk factors, so an accepted applicant already sits inside the low-factor stratum and earns no further credit. It was reasoning, with nothing empirical behind it.

**Four market prices now put underwritten White-band lives at an implied HR of 0.89–1.33 vs the general population** — straddling Wei's zero-of-eight stratum (**1.00**) and sitting below one factor (1.41).

**That is where the theory said accepted applicants would land, and the quoted prices are consistent with it.** [A3](#a3) moves from *direction known, magnitude unknown* to **≈1, on four observations**.

Two consequences follow, and they point in opposite commercial directions:

1. **"Standard ± 25%" for the Green band is not supported.** In these four quotes a carrier that writes this risk charges **+92% to +184%**. The re-basing in §2.1 is consistent with them.
2. **But the market is priced roughly where the epidemiology says**, so the proposition cannot be *"they overprice, we undercut."* It is the **spread inside the band** — see §6.4.

### 6.4 Where the CRS actually sits — and three claims that do not survive scrutiny

Allianz prices on **HbA1c band × diabetes duration**. Both gradients are now measured: duration **+14%** (5→10 y) and **≈+25%** (10→20 y); attained age **−6% per decade** at fixed duration.

⚠ **Three versions of the CRS case that are weaker than they first appear:**

**1. "The duration term is inverted for acute risk" — true but small.** Duration moves DKA by **~1.25×** against HbA1c's **6.9×** (`allianz_tarif_ld0u.md`). Duration is also a genuine chronic-pathway driver, and acute causes are only **~20–30% of LE loss under 50** (Livingstone). A monotonic duration loading prices the majority correctly. **Not an opening.**

**2. "The CRS measures the same thing more precisely and more often" — worth little here.** For a **guaranteed-premium** product with an adjustment corridor **capped at the initial Zahlbeitrag**, continuous measurement beats an annual HbA1c by very little: the chronic pathway has 10–20-year latency, and a near-term signal cannot be acted on beyond the corridor anyway. **The "temporal resolution, not coverage" framing is the most quotable version of the CRS claim and the least defensible.**

**3. "HbA1c is blind to hypoglycaemia" — largely repaired by the rollout itself.** HbA1c does invert on the hypo limb — **Lind 2019: severe-hypoglycaemia RR 1.34 (1.09–1.64) at HbA1c <6.5%** — so an HbA1c-only tariff rewards movement toward a range where SH risk rises. **But IQWiG D12-01 grades CGM as improving HbA1c *without* increasing severe hypoglycaemia**, so in a CGM-using population the trade-off is largely broken, and Lind's inversion reads as an artefact of *how* low HbA1c was achieved pre-CGM. In a CGM-using population HbA1c and SH may therefore improve together, so an HbA1c-only tariff may capture much of the second without a CGM data flow (this is an inference, not a tested statement).

### 6.4.1 What is actually left, and it is one testable claim

IQWiG's finding is narrower than the free-ride argument needs. Its adult **Beleg** is *"a Beleg for the HbA1c component × an **Anhaltspunkt** for the severe-hypo component"*, valid *"only for a 6–12-month horizon"*. It establishes that **CGM as an intervention** does not worsen SH. It says nothing about whether, **within** CGM users, HbA1c alone ranks risk as well as HbA1c-plus-variability does.

And within CGM users risk demonstrably still varies — Kim's suboptimal group carries **SH aHR 1.69 (1.29–2.22)** and **mortality 1.82**. But that split is **compound** (GMI ≥7% **AND** CV ≥36%), so it cannot say whether CV adds anything once GMI is known.

> **So the entire CRS proposition reduces to one unanswered question: does glycaemic variability rank risk *within* a good-GMI band?**
>
> If **yes**, there is a product Allianz's design cannot replicate at any cadence, because a mean averages the second axis away.
> If **no**, Allianz's HbA1c-only design is simply correct, and the CRS is a more expensive route to the same answer.

The nearest supporting evidence is **Cai 2025**: within HbA1c <7%, TITR <17% vs ≥55% gives all-cause mortality **HR 2.16 (1.34–3.48)**, while within HbA1c ≥7% the same contrast is **1.15, n.s.** Exactly the within-good-band discrimination required — **but T2D, and TITR rather than TBR**.

**This makes the within-band re-analysis (`../../research_proposal_cgm_bu_gkv.md` §"Adjacent re-analysis") the load-bearing test of the whole proposition. A null result would remove the rationale for a variability-based axis.**

### 6.5 What is still not settled

- **HbA1c band was not recorded for any of the four quotes.** If they differ, some of the duration gradient is band. **Two profiles identical but for band is the cheapest next observation, and it separates the tariff's two axes completely.**
- The implied HRs assume the loading is purely mortality; a fixed policy-fee differential would distort them. The **loading ratios are unaffected**.
- Four quotes from one carrier's tool on one day. Primary, but not a rate grid, and a carrier can reprice.

---

## 7. Assumption register

| # | Assumption | Status | What would close it |
|---|---|---|---|
| <a id="a1"></a>**A1** | HR constant across the policy term | **known false** | Age-graded T1D relativity vector; reinsurer pool O/E by attained age |
| <a id="a2"></a>**A2** | `k` = genpop ÷ **the applicant's standard class** | **estimated** (§2), unisex over ages 30–55: **NR 2.10**, Aggregat 1.54, R 0.91. Individually underwritten term life prices off NR/R, so NR is the case that matters. A **floor**, for the four reasons in §2; NR and R carry the extra derivation assumption | Actual **2001–2004 Destatis** table (free Genesis-Online registration); an **international comparator** (§2.2); ultimately a reinsurer pool O/E, which collapses A1+A2+A3 at once |
| <a id="a3"></a>**A3** | Insurer selection within T1D partially offsets A2 | **≈ 1 — measured 2026-08.** Four matched Allianz quote pairs put underwritten White-band lives at implied **HR 0.89–1.33** vs the general population, straddling Wei's zero-factor stratum. Confirms the construct-overlap prediction: underwriting screens 6 of Wei's 8 factors, so an accepted applicant is already inside the low-factor stratum and earns little further credit (§6.3) | Pool **O/E** would confirm it on realised portfolio experience rather than quoted prices — §8 Question 1, now corroboration rather than the only route |
| <a id="a4"></a>**A4** | Wei's risk-factor strata map onto insurer-observable variables | **largely true, and that is the problem** — **7 of 8 are already priceable** (6 via the Gesundheitsfragebogen + labs, smoking *inside the base table* via R/NR; only physical inactivity is uncaptured). So the CRS adds a second glycaemic axis (variability within a good mean), not coverage, and Wei's factor *count* must not be used as a calibration scaffold — it would charge again for what is already priced (§2.1) | CRS-native strata on the glycaemic axis; `crs_calibration.md` §4 |
| <a id="a5"></a>**A5** | Margin attaches at 1. Ordnung (+18%/+34%) | **evidenced**, placement is a choice | Reinsurer's stated convention |
| <a id="a5b"></a>**A5b** | A **biomarker sub-table** would carry the aggregate's loading | **evidenced false — quantified.** The R/NR precedent shows sub-tables cost **+10 pp of Irrtumszuschlag** (25% → 35%, i.e. 34% → 45% total) because splitting on an estimated share and an estimated relativity adds estimation risk (R/NR Richtlinie §5.4.2). An argument *for* the §6.6.2 modifier route, which does not incur it | `dav_mortality_tables.md` §"sub-tables cost 10 extra points" |
| <a id="a6"></a>**A6** | Expense loadings don't scale with mortality | **structurally true**, magnitude unknown | Carrier expense basis |
| <a id="a7"></a>**A7** | DAV 2008 T (obs. window **2001–2004**) + trend factor represents current insured mortality | **inherited from the table itself** | Nothing — this is the market standard |

**Nothing in this file is a quotable premium.** [A2](#a2) alone is load-bearing enough that any euro figure derived here is illustrative.

---

## 8. What closes this chain — three open questions for reinsurers

**Canonical formulation: [`reinsurer_methodologies.md`](reinsurer_methodologies.md) §"Three open data questions for reinsurers".** Kept there because the questions are counterparty-agnostic, whereas this file is the derivation.

What each resolves, in this file's terms:

| Question | Resolves |
|---|---|
| **1.** Pool observed/expected for T1D lives against DAV 2008 T, by attained age | **[A1](#a1) + [A2](#a2) + [A3](#a3) at once** — a pool O/E is measured on *underwritten* lives against the *insured-lives* table, so it nets both selection effects by construction |
| **2.** Which layer a substandard relativity attaches at — 2. Ordnung, 1. Ordnung, or Best Estimate | [A5](#a5), and bears on [A5b](#a5b) |
| **3.** Defensible spread for a new Merkmal on adjacent-pool evidence | not an assumption in this register — the **Gen Re smoker-BU precedent** (Heider 2023) shows that reinsurers do build relativities this way |

**None requires CGM data.** Question 1 is the highest-value single input in the whole chain: it is the only thing that converts [A3](#a3) from indeterminate to known, and [A3](#a3) is what decides whether a CRS Green life prices at standard or materially above it. ⚠ Whether T1D is broken out in a reinsurer's experience at all is not publicly known (see the granularity caveat in the canonical section).

---

## Cross-links

- `../../evidence/ratio_reference.md` — which denominator each HR uses (step ②'s source of truth)
- `crs_calibration.md` §4.1 — the epidemiological reference-frame problem this file extends onto the pricing basis
- `dav_mortality_tables.md` — DAV 2008 T structure, margin figures, the qx extraction
- `dav_best_estimate_lv.md` — the GLM / observed-expected machinery that formally sanctions a CRS relativity
- `allianz_tarif_ld0u.md` — the existing band-loading precedent and the sample price point
- `genre_rc23_3_raucherstatus_analysis.md` — Heider's (Gen Re) construction of a new Merkmal relativity from adjacent pools
- `../../evidence/wei_2025_ehj_analysis.md` — where 1.41 comes from
- `solvency_ii.md` — margin placement in the valuation context

## Open items

The chain can now be walked end to end — **HR 1.41 → ≈3.0 × DAV 2008 T NR** for a unisex non-smoking life aged 30–55, or ≈2.2× on the portfolio-level Aggregat comparison — on the strength of the qx extraction (`dav_2008_t_qx.csv`) and the [A2](#a2) estimate. What is still open:

- ~~**[A3](#a3) is the binding constraint**~~ — **measured 2026-08 at ≈1** from four matched quote pairs (§6.3). On these four quotes the Green band does not reach standard. §8 Question 1 becomes corroboration on realised experience rather than the only route.
- **[A1](#a1) — no age-graded T1D relativity vector.** §1 has the shape, not the numbers.
- **The 2001–2004 Destatis table**, for a k computed on the primary source rather than on Eurostat (validated to ~1.5% at 2021/23, in the favourable direction). Needs free Genesis-Online registration.
- **International k comparator** — §2.2, priority below [A3](#a3).
- ~~**The comparison quote**~~ — **done 2026-08**, four matched pairs (**§6**). It also delivered [A1](#a1) from market prices (loading −6% per decade at fixed duration) and the first quantification of the tariff's duration axis.
- **Two quotes identical but for HbA1c band** — the cheapest remaining observation, and the one that separates the tariff's two rating axes completely. Band was not recorded for any of the four, so part of the measured duration gradient may be band (§6.5).
- **BU-side bridge not written.** Do not extrapolate this file to BU: incidence, reactivation and Karenzzeit make the chain structurally different, and there is no population-side BU rate to divide by (see the note at the top).

⚠ **Not an open item: recomputing k on "select" rates.** DAV 2008 T is a *Schlusstafel* — there is no select variant to substitute (§2, floor reason 1). The newly-issued case can only be reached through pool data, not through this table.
