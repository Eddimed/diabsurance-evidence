# Open research question: does glycaemic variability predict outcomes within good mean control?

**Proposed by**: Dr. Bernd Reinhold (Diabsurance), diabsurance.de — open to any research group or data holder; no commitment to a collaboration is attached  
**Status**: working draft v1.0, 2026-11-29. The [CGM Risk Score (CRS)](crs_overview_de.md) (overview in German) project this question came from is paused (no insurer partner); the question is published for anyone who can ask it of a suitable dataset.  
**Type**: re-analysis of an existing cohort, not a new study  
**Companion to**: [`research_proposal_cgm_bu_gkv.md`](research_proposal_cgm_bu_gkv.md) (claims-data cohort study); this question does not depend on it and can be taken up on its own. German version: [`research_question_variability_reanalysis_de.md`](research_question_variability_reanalysis_de.md).

---

## Background and design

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

**Cost: small.** Kim's limitation 9 records that **GMI and CV are available per CGM user** (n=8,509) alongside outcomes. No new collection, no linkage, no consent, no new ethics for the group holding the data — it is a re-analysis of data already published on, by the group that published it. Cheaper than the acute-rate study in the research proposal, and it tests a more load-bearing claim.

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

## Annex — an open research question for the Kim group, or anyone with comparable data

*(Earlier drafts held a ready-to-send email. The project is paused, so the question is published for anyone who can ask it of a suitable dataset. Note for anyone contacting the Kim group: three authors share the surname Kim (JY, S, JH); confirm the corresponding author from the paper.)*

**The observation.** Kim 2026 (*Diabetologia*, DOI 10.1007/s00125-026-06709-2) stratifies within CGM users by **GMI ≥7% AND CV ≥36%** against **GMI <7% OR CV <36%** (ESM Table 8). Because the reference arm needs only *one* target met, it mixes three phenotypes — good mean with high variability, poor mean with stable glucose, and good on both. The mortality aHR of 1.82 therefore compares *fails-both* against a lenient reference and cannot attribute the effect to mean glycaemia or to variability separately.

**The question.** Among CGM users with GMI <7%, does CV independently predict outcomes?

**Why that stratum.** Lind's Swedish NDR mortality gradient is essentially flat below HbA1c 7.8% (2.36 vs 2.38), and two people at GMI 6.2% can differ entirely in time below range. If variability carries independent information anywhere, it should be in that cell. **Counter-argument:** restricting to good mean control restricts the range of CV, since the two correlate, and range restriction attenuates associations; a large effect is not to be expected.

**Three descriptive numbers would show, before any model, whether it is worth pursuing:**

1. Among the ~5,960 CGM users with valid GMI and CV, how many have **GMI <7%**?
2. What is the **CV distribution** within that stratum?
3. How many **severe hypoglycaemia events, DKA admissions and deaths** fall in it?

**If the stratum is powered:** model **CV continuously** within the GMI-restricted stratum rather than as a 2×2 (the good-mean / high-variability cell is likely sparse, and dichotomising would discard the variation that matters), and look at the **acute endpoints first** (SH 21.8 and DKA 16.2 per 1,000 person-years against 7.9 for mortality in the CGM arm, median follow-up 1.6 years).

**Declared interest.** The author is an insurance broker and has type 1 diabetes. The author developed a CGM-derived risk score, and whether variability adds information within a good mean is the load-bearing question for it. A negative answer is as useful as a positive one: if variability adds nothing, the score has no advantage over HbA1c-based products. No data transfer is requested, and authorship and framing of any re-analysis would be the analysing group's decision.

⚠ **GMI is not HbA1c.** GMI is CGM-derived, HbA1c lab-measured, and they diverge per individual (glycation gap). Applying an HbA1c-derived guideline threshold to a GMI variable is an approximation — the same family of caveat as Lachin 2022's eTIR ≠ CGM-TIR.

**Recommended ask — two rungs, not a ladder.** Separated on **both** axes, so they do not collapse into each other the way 33% and 30% would:

| Rung | Definition | What it is |
|---|---|---|
| **1** | GMI <7.0% **AND** CV <36% | both ATTD; **Kim's own axes** — largest n, directly comparable to the published 1.82 |
| **2** | GMI <6.5% **AND** CV <30% | **DDG 3-7 phenotype + the CRS Green CV threshold** — the product's own specification, under test |

**Request cell n and event counts (SH, DKA, death) for both rungs**, not just effect estimates — they will shrink fast, and which rung is estimable is itself the finding.

**Keep the thresholds for reporting, not for inference.** The continuous within-stratum model above (CV modelled continuously among GMI <7% users) is the statistically efficient version and depends on no cut-point. Use the rungs to make the result *comparable* — to ATTD/DDG language, to the published 1.82, and to the CRS spec — and the continuous model to *estimate*. Dichotomising in order to estimate is what creates the sparse-cell problem in the first place.

**Alternative sources**: **DPV** (increasingly carries CGM/AGP metrics — and the same channel as the acute-rate study in the research proposal, so one approach could carry both); **Okuno 2025**, which already models per-metric associations continuously rather than by 2×2, though in a **mixed 65% T2D / 35% T1D VA population** so direction and structure only.

**Why it is worth doing even if it fails.** A null — CV carrying no independent signal within good mean control — would materially weaken the CRS's within-band value proposition, which is the part that differentiates it from Tarif LD0U. **That is why it is worth running even if it fails.**

**Note on AI assistance.** Claude (Anthropic) was used in preparing this document; purpose, scope and responsibility are described in the [README](README.en.md#ai-assistance).
