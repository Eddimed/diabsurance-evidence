# Research Proposal

## CGM Use and Occupational Disability Risk in Type 1 Diabetes:
## A Retrospective Cohort Study Using German Claims Data

**Proposed by**: Dr. Bernd Reinhold (Diabsurance), diabsurance.de — **open to any research group** that wants to take it up; no commitment to a collaboration is attached  
**Status**: working draft v1.0, 2026-11-29. The CGM Risk Score (CRS) project this question came from is paused (no insurer partner); the proposal is published for others to use.  
**Suitable lead**: a claims-data / health-services epidemiologist (Versorgungsforschung) as academic lead — the institutional FDZ applicant who holds the ethics vote and runs the analysis  
**Other parties**: DRV Bund (pension-insurance data linkage); downstream users: DAV, BU insurers, G-BA; funders such as the federal research ministry / Horizon Europe  
**Data sources**: FDZ Gesundheit (BfArM), DRV Forschungsdatenzentrum  

---

### Background

In the author's broker practice, people with Type 1 diabetes (T1D) face premium surcharges of around 150–200% or outright rejection when applying for private occupational disability insurance (Berufsunfähigkeitsversicherung, BU) in Germany. This is practice experience without a published source and could be investigated more systematically. This blanket risk classification is based on population-level actuarial tables that do not distinguish by glycemic control quality. Meanwhile, the G-BA's 2016 decision to fund real-time CGM for insulin-dependent diabetics — supported by the IQWiG evidence review D12-01 — established that CGM use improves HbA1c without increasing severe hypoglycemia. Whether this translates into lower occupational disability incidence has, to our knowledge, not been studied. The same transfer problem limits the mortality evidence: the only direct comparison of CGM users with non-users (Kim 2026, Korea) cannot be applied to Germany, where most adults with T1D now use CGM, without untested assumptions (see `evidence_brief_mortality.md` §4.5). German data on CGM users and non-users are missing on both outcomes.

### Research Question

Do T1D patients using CGM — as a proxy for engaged, technology-assisted self-management — have lower rates of occupational disability and long-term work incapacity compared to T1D patients on conventional self-monitoring (SMBG), after adjusting for age, sex, occupation, diabetes duration, and baseline HbA1c?

### Study Design

**Type**: Retrospective cohort study  
**Population**: Employed adults aged 18–55 with T1D (ICD-10 E10) identified in FDZ Gesundheit data  
**Exposure**: CGM device prescription (Hilfsmittelnummer, §33 SGB V) as a marker of CGM use; comparator: SMBG-only  
**Stratification**: Baseline HbA1c (<7% / 7–9% / >9%), insulin delivery mode (pump vs. MDI)  
**Pre-specified effect-modification test**: CGM × occupation class (manual / non-manual, from DRV Berufsgruppen) — tests whether the CGM effect is *occupation-independent* (the smoker/non-smoker-style relative-modifier assumption the CRS rests on) or *interacts* with occupation. Occupation itself is the base BU-table's rating axis, **not** a CRS stratifier; this analysis only checks whether the modifier can be applied across classes unchanged  
**Primary outcome**: Erwerbsminderungsrente (DRV data, ICD-linked); secondary outcome: Krankengeld duration >6 months (GKV data, §44 SGB V)  
**Observation period**: 2016–2024 (using the 2016 G-BA CGM coverage decision as a source of variation in access; allocation of CGM within the covered population is not random)  
**Analysis**: Propensity-score matched survival analysis; latent trajectory modelling of HbA1c control over follow-up  

### Data Limitations

The design is constrained by what German routine claims data structurally contain. These limits must be stated up front — they shape both the analysis plan and the strength of any causal claim.

- **CGM exposure is a prescription proxy, not device data.** The exposure is a billed CGM Hilfsmittel (§33 SGB V) — i.e. *that* a CGM was prescribed/reimbursed, used as a marker for "uses CGM". The **individual-level CGM metrics that define glycemic quality (GMI, TIR, TITR, TBR, CV) are not present in claims data** — they live on the device and in diabetology software (LibreView, Clarity, AGP reports), never in §303 billing records. The study therefore tests *CGM use as a proxy for engaged self-management*, **not** the graded effect of glycemic control quality. Misclassification is bidirectional: a prescription does not confirm sustained wear, and the SMBG comparator may include unrecorded CGM use obtained outside GKV reimbursement.

- **HbA1c values are not in §303 claims data.** Routine claims record *that* a lab was billed (EBM code), not the numeric result. Baseline-HbA1c stratification (<7% / 7–9% / >9%) and HbA1c-trajectory modelling therefore **require an additional data source** — DMP-Dokumentation (structured HbA1c fields) or a lab-data linkage — which must be secured at application stage. Absent that linkage, HbA1c adjustment is not feasible from claims alone, and the propensity model loses its most important clinical confounder.

- **Residual confounding by indication and behaviour.** CGM prescription correlates with technology-affinity, health engagement, and provider setting. Even with propensity matching on the covariates that *are* observable (age, sex, occupation, diabetes duration, insulin mode, comorbidity codes), the estimated effect blends the technology with the self-selection of who receives and sustains it. This is intrinsic to the proxy design and bounds the claim to *association*, not established causation — the 2016 G-BA coverage decision as a source of variation in access mitigates but does not remove it, because allocation within the covered population is not random.

- **Outcome-linkage granularity.** Erwerbsminderungsrente (DRV) and Krankengeld >6 months (GKV §44) are ICD-linked administrative endpoints; attribution of an EM-Rente specifically to diabetes vs. a comorbid cause depends on coding practice, and the two data holders (FDZ Gesundheit, DRV-FDZ) must be linked at pseudonym level, which the application must explicitly provision for.

*Implication:* the same structural gap recurs across the ecosystem — the biomarker resolution the CRS (CGM Risk Score) depends on (TIR/TBR/CV) exists only in the CGM-data layer, not in routine claims or existing pre-inquiry rails (cf. `evidence/public_data.md` Source 4 on myLife's HbA1c-only Risikovoranfrage). This study can validate the *direction* of the CGM signal on occupational-disability incidence; the *graded* biomarker effect the product prices on requires a bespoke CGM-data path, not claims linkage.

### Design Variants: Biomarker Extension

Adding individual-level CGM metrics (GMI, TIR, TITR, CV) is **not an incremental add to this design — it is a change of data architecture**, and is best pursued as a second phase rather than folded into Phase 1. The reasoning determines feasibility, timeline, and the ethics/data-protection pathway.

**Why it is architectural, not incremental.** The claims-only design (this proposal) is fast and low-burden *precisely because* it draws on ring-fenced statutory secondary data (FDZ Gesundheit §303, DRV-FDZ) with no patient contact and no individual consent. CGM biomarkers live nowhere in those datasets — they sit in device/manufacturer clouds (LibreView, Clarity, CareLink) and clinical registries, chiefly **DPV** (ZIBMT Ulm, Holl group), which carries HbA1c and increasingly CGM/AGP metrics. Reaching them means linking a **third, independently-controlled individual-level source**, which removes every simplifying property of the base design.

**The load-bearing open question (resolve before planning).** §303 SGB V data are purpose-bound (§303e) and structurally shielded from linkage to external individual data. Whether DPV/device biomarkers may be linked to the FDZ cohort at all is a **legal question with a realistic "no"** — to be confirmed bindingly with BfArM/FDZ Gesundheit before any biomarker design is committed. If linkage is barred, the biomarker study must **re-anchor on the registry** (DPV ↔ DRV), abandoning FDZ — a *different* study, with DPV's tertiary-centre selection and variable CGM-metric completeness as the trade-off for gaining the metrics.

**What changes, compactly:**

| Dimension | Phase 1 (this proposal — CGM-as-proxy) | Phase 2 (biomarker extension) |
|---|---|---|
| Data sources | 2, statutory | 3+, one without an automatic transfer basis |
| Legal basis | §303e SGB V, §75 SGB X — no consent | Broad consent or Art. 9(2)(j) DSGVO + Landes-DSB; **DPIA (Art. 35) required** |
| Ethics vote | Light (retrospective secondary data; consent waiver plausible) | Substantive — rich linked health data, higher re-identification surface, likely conditional/multi-round |
| Linkage | Pseudonym-level FDZ↔DRV | + Vertrauensstelle/record-linkage across independent controllers |
| Analysis | Proxy association | **Dose-response on TIR/CV bands** — the evidence CRS band-pricing needs |
| Timeline | ~30–42 months | **+12–24 months**, plus stall risk on the §303-linkage question |
| Funding scale | Lean linkage study | federal-research-ministry / Horizon scale (data management, DPIA, legal, linkage infrastructure) |

**Recommended sequencing.** Run Phase 1 as the fast, robust foundation that establishes the *direction* of the CGM signal and the credibility for the Phase 2 work; pursue the biomarker dose-response as a **separately-funded Phase 2 module** (DPV-anchored or via a manufacturer partnership, potentially a nested sub-cohort) so the expensive, legally-fragile work never holds the base study hostage. This mirrors the independence of research and product development described in "Relation to product development" below.

### Adjacent study (distinct, and far cheaper): contemporary German adult SH and DKA rates

**The gap.** The dossier's entire Chain B (acute-mortality) limb rests on **pre-technology baselines**. The only German adult figures on file are:

| Endpoint | Source | Data window |
|---|---|---|
| Severe hypoglycaemia, 21–40 y **29.9** / 41–60 y **38.1** per 100 py | Schütt 2012 (DPV) | as of **September 2010** |
| DKA admissions, adults **2.5** (95% CI 2.1–3.0), 18–30 y **4.03** per 100 py | Kalscheuer 2019 (DPV) | **2000–2016** |

Both predate meaningful CGM penetration, and both predate AID entirely. Germany went from ~15% adult CGM use in 2017 to **>80% in 2024** (`evidence/cgm_uptake_global.md`) — so the exposure that the CRS is built on changed completely *after* the last measurement of the outcome it is supposed to affect. **No contemporary German adult SH or DKA rate exists.**

**Why this matters more than a missing number.** An insurer pricing acute-event risk in German adult T1D today has no current rate to price against; it must either use a 2010 baseline or import Korean (Kim 2026) or US (Pratley 2020) rates. The *direction* of the CGM effect on acute events is well evidenced — it is the dossier's cleanest endpoint class (Kim within-user DKA −60% / SH −61.5%; Karges 2023 DPV within-registry DKA IRR 0.51, SH IRR 0.76; Pratley RCT SH 22.4 → 1.9) — but the German *level* post-2016 is simply unknown. A CRS band structure calibrated on relativities still needs an absolute base rate to attach to.

**Proposed design — deliberately minimal.**

- **Source**: DPV alone. Adults ≥18 y, ~2017–2025.
- **Endpoints**: SH per 100 patient-years (ADA/ISPAD definition, as Schütt) and DKA admissions per 100 patient-years (serum pH <7.3, as Kalscheuer) — **using the predecessors' exact definitions so the result is a direct before/after, not a new series**.
- **Strata**: age band (matching Schütt's 21–40 / 41–60 / 61–80 exactly), CGM vs no-CGM, AID vs pump vs MDI, HbA1c/GMI band, diabetes duration.
- **Analysis**: Poisson with overdispersion, as both predecessors. Descriptive; no causal claim needed.

**Why it is cheap, and why that matters.** Unlike the main proposal above, this needs **one registry, no linkage, no DRV, no FDZ, no §303e purpose-binding question, no Vertrauensstelle, and no new consent** — the data are already collected under DPV's existing framework and the analysis is a repeat of two published designs. It is closer to a registry update than a new study, and it is publishable on its own terms: *"acute event rates in German adult type 1 diabetes before and after CGM saturation"* would be a self-contained paper.

**Strategic value beyond the number.** A DPV-only study is a low-burden first step that also establishes a data path for the harder Phase 2 biomarker work above; sequencing it first would de-risk the expensive study rather than competing with it.

**One data run, two open questions.** The same DPV extract could answer the **record-continuity question** — whether CGM records show gaps at the paediatric→adult transition, which bears on how much scoreable history a young applicant actually brings. That needs a *cohort* analysis rather than repeated cross-sections, but it is the same source and the same cohort.

**Honest limits.** DPV is specialist-care and covers ~25% of German adults with T1D (against >90% of paediatric patients), so the rates would carry that selection — likely *better*-managed than the national adult population. And a before/after against Schütt/Kalscheuer is a secular comparison across a period in which much besides CGM changed; it establishes the contemporary level, not the causal contribution of CGM to reaching it.

### Adjacent re-analysis (not a study): does variability predict outcomes *within* good mean control?

> **This is the load-bearing test of the CGM Risk Score proposition, not an adjacent nicety (revised 2026-08).**
>
> Three separate arguments for the CRS were tested against the evidence in August 2026 and did not hold at the strength first stated: that the duration axis is inverted for acute risk (true, but duration moves DKA ~1.25× against HbA1c's 6.9×); that continuous measurement beats annual (worth little for a guaranteed-premium product with a capped adjustment corridor, as described on the Allianz tariff's product page); and that HbA1c is blind to hypoglycaemia (largely repaired by CGM rollout itself — IQWiG grades CGM as improving HbA1c *without* increasing severe hypoglycaemia, so an HbA1c-only tariff benefits from it as well).
>
> **What is left is the question below.** If variability ranks risk within a good GMI band, a CGM-based score offers something no HbA1c-only tariff can replicate at any cadence, because a mean averages the second axis away. **If it does not, an HbA1c-only design is adequate and the CRS is a more expensive route to the same answer.**
>
> Nearest supporting evidence is **Cai 2025** — within HbA1c <7%, TITR <17% vs ≥55% → all-cause mortality **HR 2.16 (1.34–3.48)**, against **1.15 n.s.** within HbA1c ≥7% — exactly the required contrast, **but T2D and TITR rather than TBR**. Kim's within-user 1.82 cannot substitute: its split is compound (GMI ≥7% **AND** CV ≥36%), so it cannot attribute the effect to variability.
>
> **A null result would end this line of argument, not weaken it.** Full argument: [`knowledge/actuarial/hr_to_premium_bridge.md`](knowledge/actuarial/hr_to_premium_bridge.md) §6.4.

**The question.** Among CGM users with **good mean glycaemia (GMI <7%)**, does **glycaemic variability (CV)** independently predict outcomes?

**Why it is the CRS's central claim, under test.** `knowledge/actuarial/allianz_tarif_ld0u.md` §"Within-band differentiation" states the product thesis directly: an HbA1c-6.8% applicant is priced like all other applicants in the same HbA1c band of the Allianz tariff (per its product page), whereas CGM granularity distinguishes a TIR ≥70% / CV <30% / AID user from a same-HbA1c TIR <50% / CV >36% user. **The dossier asserts that and holds no direct evidence for it.** The whole commercial case for resolution *inside* a band HbA1c already prices rests on this being true.

There is also a reason to expect the effect to concentrate there. Lind 2014's mortality gradient is **flat below 7.8% HbA1c** (2.36 vs 2.38) — in that cohort, mean glycaemia stops discriminating exactly where insurable applicants sit. And two people at HbA1c 6.2% can differ entirely in time-below-range: one stable, one averaging highs and lows with real hypoglycaemia. That is where HbA1c is *most* misleading, and where the acute endpoints live. Schütt 2012 shows the population-scale version — the >60 group carried nearly double the SH rate at a **lower** mean HbA1c.

⚠ **Counterweight to state honestly**: restricting to good mean control also restricts CV's range, since the two are correlated. Range restriction reduces power and classically *attenuates* observed associations. So the pitch is not "the signal will be stronger" — it is **"this is where the signal must be, and nobody has looked."**

**To our knowledge, nobody has isolated it, including Kim 2026.** Kim's stratification is compound — **GMI ≥7% AND CV ≥36%** versus **GMI <7% OR CV <36%** — so mean and variability are confounded by construction. The reference arm mixes "good mean, bad CV" with "bad mean, good CV". The headline **mortality aHR 1.82** cannot say which axis produced it.

**Design — and the reason not to run a 2×2.** The obvious move is a four-cell GMI × CV table, and it is the wrong one: **the two off-diagonal cells are likely sparse.** GMI and CV correlate, so *good mean / high variability* and *poor mean / stable* are both uncommon — and the first of those is precisely the cell the argument needs. Kim's reference arm (n=3,690) contains all three non-suboptimal cells with no published split; the informative cell could plausibly be a few hundred people.

Model **CV continuously within a GMI-restricted stratum** instead. Sparse cells are an artefact of dichotomising; a regression of outcome on CV among GMI <7% users uses all the variation there is.

**Power — set expectations before asking for an effect estimate.** In Kim's CGM-user arm the event rates are **SH 21.8**, DKA 16.2, CVD 12.5 and **all-cause mortality 7.9** per 1,000 PY, with median follow-up 1.6 years. Restricted to a GMI <7% stratum, mortality will very likely be underpowered. **Ask the acute endpoints first** — SH and DKA are the most frequent, the most responsive to variability on mechanism, and the dossier's best-evidenced endpoint class anyway.

**Realistically the first output is a feasibility answer, not a result.** The cohort's authors know their cell and event counts; outsiders do not. The opening question is therefore: *how many CGM users have GMI <7%, what is the CV distribution among them, and how many SH / DKA / death events fall in that stratum?* An effect estimate is a second step.

**Cost: small.** Kim's limitation 9 records that **GMI and CV are available per CGM user** (n=8,509) alongside outcomes. No new collection, no linkage, no consent, no new ethics for the group holding the data — it is a re-analysis of data already published on, by the group that published it. Cheaper than the acute-rate study above, and it tests a more load-bearing claim.

**Choosing the reference thresholds (s, t).** If the ask is a *tighter* reference arm — suboptimal (GMI ≥7% AND CV ≥36%) against (GMI < s AND CV < t) — the cut-points should be citable, or the result looks arbitrary to a reviewer and cannot be compared to anything.

**There is no published CV threshold below 33%.** The full inventory:

| CV | Source | Status |
|---|---|---|
| **36%** | **Monnier 2017**, adopted by Danne 2017 §5 and Battelino 2019 | the consensus stability cut; Kim's own |
| **33%** | Battelino 2019, for insulin/sulfonylurea users | **the floor of published consensus** |
| 30% | the **CRS's own Green band** | dossier-internal — both the Danne and Battelino memos flag it as *"stricter than the consensus"* |
| <30% | — | nothing published |

On the 33%: ATTD's clause reads *"<33% for those on insulin **or** sulfonylureas"* — a **union, not a conjunction**, motivated by hypoglycaemia risk, which both drug classes carry. **T1D qualifies through the insulin limb alone.** Sulfonylureas are a T2D therapy and irrelevant to this cohort, but their presence in the clause does not weaken the insulin limb.

**So a second rung below 33% cannot be justified as "tighter consensus" — and does not need to be.** Use the **CRS's own Green threshold, CV <30%**, framed as *the specification under test*: the Green band is defined as `TITR ≥50%, TBR <4%, CV <30%, no complications, AID`, and asking whether CV <30% separates outcomes from the suboptimal arm answers **"does the band we propose to price actually discriminate?"** That is more decision-relevant than consensus alignment, and it is the question a reinsurer will ask regardless. Going below 30% has neither consensus nor product justification and costs n for nothing.

**On the mean axis, the DDG gives a phenotype but not a cut-point.** The DDG S3 *Therapie des Typ-1-Diabetes* (2023) recommends **HbA1c ≤7.5%** generally (rec. **3-6**, grade **B**, *"sollte"*), and **HbA1c ≤6.5%** *"falls ein niedriges intrinsisches Hypoglykämierisiko besteht (z. B. neumanifestierter Typ-1-Diabetes, **geringe glykämische Variabilität**)"* (rec. **3-7**). **The German guideline's own tighter target is already conditioned on low glycaemic variability** — the DDG treats mean and variability as a joint construct, which is exactly the pairing this re-analysis tests.

⚠ **How much of that the guideline actually supplies** — three of four steps are ours:

| DDG 3-7 states | What the filter uses |
|---|---|
| **HbA1c** ≤6.5% | applied to **GMI** — a different measurement (glycation-gap caveat below) |
| *"geringe glykämische Variabilität"* — **no threshold given** | a threshold we supply |
| *"z. B."* — illustrative examples (incl. newly-manifest T1D), not a definition | treated as definitional |
| Grade **0** (*"kann"*) — the **weakest** class, below 3-6's grade B | — |

Present the rung as a **construction**, not as "the DDG threshold". The phenotype is guideline-recognised; the number is not.

---

#### Annex — an open research question for the Kim group, or anyone with comparable data

*(Earlier drafts held a ready-to-send email. The project is paused, so the question is published for anyone who can ask it of a suitable dataset. Note for anyone contacting the Kim group: three authors share the surname Kim (JY, S, JH); confirm the corresponding author from the paper.)*

**The observation.** Kim 2026 (*Diabetologia*, DOI 10.1007/s00125-026-06709-2) stratifies within CGM users by **GMI ≥7% AND CV ≥36%** against **GMI <7% OR CV <36%** (ESM Table 8). Because the reference arm needs only *one* target met, it mixes three phenotypes — good mean with high variability, poor mean with stable glucose, and good on both. The mortality aHR of 1.82 therefore compares *fails-both* against a lenient reference and cannot attribute the effect to mean glycaemia or to variability separately.

**The question.** Among CGM users with GMI <7%, does CV independently predict outcomes?

**Why that stratum.** Lind's Swedish NDR mortality gradient is essentially flat below HbA1c 7.8% (2.36 vs 2.38), and two people at GMI 6.2% can differ entirely in time below range. If variability carries independent information anywhere, it should be in that cell. **Counter-argument:** restricting to good mean control restricts the range of CV, since the two correlate, and range restriction attenuates associations; a large effect is not to be expected.

**Three descriptive numbers would show, before any model, whether it is worth pursuing:**

1. Among the ~5,960 CGM users with valid GMI and CV, how many have **GMI <7%**?
2. What is the **CV distribution** within that stratum?
3. How many **severe hypoglycaemia events, DKA admissions and deaths** fall in it?

**If the stratum is powered:** model **CV continuously** within the GMI-restricted stratum rather than as a 2×2 (the good-mean / high-variability cell is likely sparse, and dichotomising would discard the variation that matters), and look at the **acute endpoints first** (SH 21.8 and DKA 16.2 per 1,000 person-years against 7.9 for mortality in the CGM arm, median follow-up 1.6 years).

**Declared interest.** The author is an insurance broker and has type 1 diabetes himself. He developed a CGM-derived risk score, and whether variability adds information within a good mean is the load-bearing question for it. A negative answer is as useful as a positive one: if variability adds nothing, the score has no advantage over HbA1c-based products. No data transfer is requested, and authorship and framing of any re-analysis would be the analysing group's decision.

⚠ **GMI is not HbA1c.** GMI is CGM-derived, HbA1c lab-measured, and they diverge per individual (glycation gap). Applying an HbA1c-derived guideline threshold to a GMI variable is an approximation — the same family of caveat as Lachin 2022's eTIR ≠ CGM-TIR.

**Recommended ask — two rungs, not a ladder.** Separated on **both** axes, so they do not collapse into each other the way 33% and 30% would:

| Rung | Definition | What it is |
|---|---|---|
| **1** | GMI <7.0% **AND** CV <36% | both ATTD; **Kim's own axes** — largest n, directly comparable to the published 1.82 |
| **2** | GMI <6.5% **AND** CV <30% | **DDG 3-7 phenotype + the CRS Green CV threshold** — the product's own specification, under test |

**Request cell n and event counts (SH, DKA, death) for both rungs**, not just effect estimates — they will shrink fast, and which rung is estimable is itself the finding.

**Keep the thresholds for reporting, not for inference.** The continuous within-stratum model above (CV modelled continuously among GMI <7% users) is the statistically efficient version and depends on no cut-point. Use the rungs to make the result *comparable* — to ATTD/DDG language, to the published 1.82, and to the CRS spec — and the continuous model to *estimate*. Dichotomising in order to estimate is what creates the sparse-cell problem in the first place.

**Alternative sources**: **DPV** (increasingly carries CGM/AGP metrics — and the same channel as the acute-rate study above, so one approach could carry both); **Okuno 2025**, which already models per-metric associations continuously rather than by 2×2, though in a **mixed 65% T2D / 35% T1D VA population** so direction and structure only.

**Why it is worth doing even if it fails.** A null — CV carrying no independent signal within good mean control — would materially weaken the CRS's within-band value proposition, which is the part that differentiates it from Tarif LD0U. **That is why it is worth running even if it fails.**

### Why Now

The FDZ Gesundheit application portal opened in October 2025, consolidating GKV data from AOK, Barmer, DAK, TK and others under §303a-f SGB V. CGM prescription records in this dataset now span eight years post-coverage. To our knowledge, no published study has directly linked CGM use to occupational disability outcomes — this is the first opportunity to close that evidence gap using German routine data.

### Partner Roles

| Partner | Contribution |
|---|---|
| **Academic lead** (any suitable group) | FDZ application (institutional affiliation required), ethics approval, epidemiological analysis |
| **DRV Bund** | Erwerbsminderungsrente data linkage |
| **Author (Dr. B. Reinhold)** | Research question and domain input on request; no further commitment |
| **Actuarial / insurance-science co-investigator** (DGVFM/DAV-affiliated institute) | Co-investigator, **not** PI — the epidemiological lead retains data access and ethics. Bounded role: translate the epidemiological outcomes into actuarially-usable BU incidence measures (EM-Rente incidence mapped to DAV BU-table structure, select/ultimate), co-design the Phase-2 biomarker band calibration, and carry dissemination into the DAV / DGVFM channel. Involvement scales with phase (advisory in Phase 1, central in Phase 2). |

### Significance

This study would provide the first German evidence linking CGM-based diabetes management to occupational disability incidence — filling a gap that currently prevents actuarially justified, individualised BU underwriting for T1D. Results would be relevant to the DAV (Deutsche Aktuarvereinigung), BU insurers, the G-BA (DMP design), and research funders (the federal research ministry, Horizon Europe).

**Target journals**: *Diabetologia*, *Diabetes Care*, *European Journal of Health Economics*; for the actuarial-translation output additionally *European Actuarial Journal* / *Blätter der DGVFM*

---

### Timeline

| Phase | Activity | Estimated duration |
|---|---|---|
| **Partnership** | Outreach, scope alignment, authorship agreement | 1–3 months |
| **Approvals** | Ethics application (ethics committee of the lead institution) | 2–4 months |
| | FDZ Gesundheit application (requires ethics approval; portal opened Oct 2025 — no track record yet) | 6–12 months |
| | DRV data linkage application (parallel) | 3–6 months |
| **Data & analysis** | Data preparation, cleaning, propensity matching, survival analysis | 6–12 months |
| **Publication** | Writing, peer review, revision | 6–12 months |
| **Total** | First contact → publication | **~30–42 months** planning range (the phases above sum to 21–43 months if run in sequence) |

Earliest realistic publication: **2029** — 30–42 months from first contact, and no academic lead has been approached yet (as of 2026-11).

### Relation to product development

The research track and any product development are independent: the study will not produce results before 2029 at the earliest and cannot be a prerequisite for a product. An insurer that wants to act on the existing evidence does not have to wait for it.

---

*Contact: Dr. Bernd Reinhold — bernd.reinhold@diabsurance.de — diabsurance.de*
