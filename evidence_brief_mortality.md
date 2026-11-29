# Evidence Brief: CGM and AID-Based Risk Stratification for Type 1 Diabetes in Life Underwriting

**Prepared by**: Diabsurance — Dr. Bernd Reinhold (diabsurance.de)  
**Audience**: Life insurers, reinsurers, DAV-affiliated actuaries  
**Version**: Working draft v1.0 — 2026-11-29  
**Status**: Working draft, published openly so that others can check and build on it; items marked ⚠ or `[requires verification]` are not yet confirmed. The CGM Risk Score (CRS) project is paused (no insurer partner); this material is published for others to take up. Parity results are measured against the **general population** and re-based onto insured-lives tables in §3.2; the −8 y life-expectancy gap printed in the DDG report is a **Danish** figure (§4.1b).

---

## Contents

- [Executive Summary](#executive-summary)
- [1. The Underwriting Problem](#1-the-underwriting-problem)
  - [1.1 The market has begun, but not for the CGM-using subgroup](#11-the-market-has-begun-but-not-for-the-cgm-using-subgroup)
  - [1.2 Actuarial basis is undifferentiated](#12-actuarial-basis-is-undifferentiated)
  - [1.3 The actuarial gradient is steep](#13-the-actuarial-gradient-is-steep)
- [2. Two Mortality Pathways — and How CGM/AID Addresses Both](#2-two-mortality-pathways--and-how-cgmaid-addresses-both)
  - [2.1 Chain A: Chronic mortality (complications-driven)](#21-chain-a-chronic-mortality-complications-driven)
  - [2.2 Chain B: Acute mortality (severe hypoglycemia and DKA)](#22-chain-b-acute-mortality-severe-hypoglycemia-and-dka)
  - [2.3 Combined effect](#23-combined-effect)
- [3. Biomarkers and Risk Stratification](#3-biomarkers-and-risk-stratification)
  - [3.1 What the CRS measures in the mortality context](#31-what-the-crs-measures-in-the-mortality-context)
  - [3.2 Draft risk bands (mortality)](#32-draft-risk-bands-mortality)
- [4. The Life Expectancy Gap: Then and Now](#4-the-life-expectancy-gap-then-and-now)
  - [4.1 Contemporary gap — international (Scotland 2008–10)](#41-contemporary-gap--international-scotland-200810)
  - [4.1b The −8y LE gap is Danish, not German](#41b-the-8y-le-gap-is-danish-not-german)
  - [4.1c Reconciling the −8y LE gap with MRR ≈ 1 for the CGM-using subgroup](#41c-reconciling-the-8y-le-gap-with-mrr--1-for-the-cgm-using-subgroup)
  - [4.2 Trend (Sweden 2002–06 → 2007–11)](#42-trend-sweden-200206--200711)
  - [4.3 Modern gap (CGM/AID era)](#43-modern-gap-cgmaid-era)
  - [4.4 Long-run trajectory: 1950 → 2026](#44-long-run-trajectory-1950--2026) — *contains Figure 1 (mortality multipliers) and Figure 2 (life expectancy)*
  - [4.5 2026 extrapolation (illustrative)](#45-2026-extrapolation-illustrative) — *contains Figure 3 (absolute mortality rates with 2026 cone)*
- [5. German Regulatory Context](#5-german-regulatory-context)
  - [5.1 G-BA / IQWiG evidence base](#51-g-ba--iqwig-evidence-base)
  - [5.2 DAV actuarial framework](#52-dav-actuarial-framework)
  - [5.3 German mortality data](#53-german-mortality-data)
  - [5.4 GDV market context](#54-gdv-market-context)
- [6. International Precedent](#6-international-precedent) — *contains Figure 4 (2024 relative snapshot), Figure 5 (2010–2025 relative trajectory), Figure 6 (2024 absolute snapshot), Figure 7 (2010–2025 absolute trajectory), Figure 8 (DIY-AID defensible data points)*
  - [6.1 Germany — Allianz-Diabetikertarif is the existing precedent](#61-germany--allianz-diabetikertarif-is-the-existing-precedent)
  - [6.2 United Kingdom — rapid CGM/AID rollout](#62-united-kingdom--rapid-cgmaid-rollout)
  - [6.3 France, Sweden, Netherlands — mature reimbursement, registry-quality data](#63-france-sweden-netherlands--mature-reimbursement-registry-quality-data)
  - [6.4 Korea — the reimbursement-without-uptake counter-example](#64-korea--the-reimbursement-without-uptake-counter-example)
  - [6.5 Reinsurers](#65-reinsurers)
- [7. Implications for Pricing](#7-implications-for-pricing)
  - [7.1 What the evidence implies for pricing](#71-what-the-evidence-implies-for-pricing)
  - [7.2 Open design questions](#72-open-design-questions)
  - [7.3 Legal framework](#73-legal-framework)
  - [7.4 Research backing](#74-research-backing)
- [8. Open Work](#8-open-work)
- [Appendix: Key Data Sources](#appendix-key-data-sources)

---

## Executive Summary

People with Type 1 diabetes (T1D) are commonly reported to face premium surcharges of 100–200% or refusal in mainstream German Risikolebensversicherung `[unsourced; the one measured figure is the Allianz diabetes loading of 1.92×–2.84×, §6.1]`. A specialised product exists — the **Allianz-Diabetikertarif** (Allianz *Risikolebensversicherung für Menschen mit Diabetes*; technical: Tarif LD0U; allianz.de/vorsorge/risikolebensversicherung/diabetiker/) — which, per Allianz's product page (the policy conditions were not checked), prices on HbA1c band and diabetes duration with an annual HbA1c-based premium reduction option (*Beitragssenkungsoption*). The product page names no CGM, TIR/TBR/CV or AID-status input; its stratification appears to be HbA1c-only. What remains is therefore a **biomarker-resolution question**, not an absent product: the evidence suggests that a well-controlled T1D subgroup exists whose mortality is at or near general-population levels (DCCT/EDIC intensive arm SMR 0.88, a selected volunteer cohort; Wei 2025 zero-risk-factor stratum), and that HbA1c-only banding cannot see it. Kim 2026 (Korea, observational, median follow-up 1.6 y) separately reports CGM users vs **non-users** aHR 0.38–0.44 for all-cause mortality — a comparison with non-users, not with the general population.

Mortality risk in T1D operates through two distinct pathways. **Chain A — chronic mortality** is complications-driven, with 10–20 year latency; relevant for whole-of-life products. **Chain B — acute mortality** captures severe hypoglycemia (SH) and diabetic ketoacidosis (DKA) events; relevant from policy day 1 and weighted towards younger insureds. CGM and AID are expected to mitigate both pathways; the direct evidence is observational (Kim 2026: DKA aHR 0.40 vs non-users; the between-group SH aHR of 0.92 was not significant) and **no AID mortality data exist**.

Three facts anchor the case:

1. **The mortality gap has closed substantially over four decades**: Pittsburgh EDC reports T1D life expectancy at birth rose from 53.4y (dx 1950–64) to 68.8y (dx 1965–80) — a +15-year improvement *(Miller et al., Diabetes 2012)*. Swedish NDR shows T1D all-cause mortality fell from 9.59 to 7.62 per 1,000 PY between 2002–04 and 2017–19, with controls falling from 4.11 to 2.23 (MRR ≈ 3.4 in the latest window) *(Hallström et al., Lancet Reg Health Eur 2022)*. The trajectory continues at –2.1% to –5.8% per year *(Ruiz et al., Diabetologia 2022)*. Mortality data from earlier eras therefore overstate current T1D mortality. (See Section 4 for the full time series and 2026 extrapolation.)

2. **In the DCCT/EDIC intensive arm — a selected volunteer cohort — long-run mortality was statistically indistinguishable from the US general population**: SMR 0.88 (95% CI 0.67–1.16) intensive vs. 1.31 (1.05–1.65) conventional after 27 years follow-up *(DCCT/EDIC, Diabetes Care 2016)*. CGM/AID is expected to deliver comparable control at scale, but no CGM/AID mortality data over comparable follow-up exist. A nationwide Korean NHIS cohort of 17,018 adults with T1D (Kim et al., *Diabetologia* 2026; observational; median follow-up 1.6 y) reports **CGM users vs non-users adjusted HR 0.38 (95% CI 0.32–0.46) for all-cause mortality** in the full matched population, and **aHR 0.44 (0.34–0.57) in the age-matched (47–90 y) sensitivity analysis** — the more conservative figure. CVD-event aHR 0.28; ESKD 0.43; DKA 0.40. Within-CGM-user paired pre/post analyses (each patient their own control, n=5,602) showed DKA −60%, SH −61.5%, CVD-hospitalisation −50% post-initiation (all p<0.001); this design removes between-person confounding but not time trends or regression to the mean. A dose-response was observed: high-adherence (≥70%) DKA aHR **0.23** vs. low-adherence 0.59 vs. non-users 1.0.

3. **Among T1D deaths under age 50, "diabetic coma or ketoacidosis" accounts for 29.4% of life-expectancy loss in men and 21.7% in women** *(Livingstone et al., JAMA 2015)*; O'Reilly 2020 confirms 22% of <50y T1D deaths in Scotland are DKA/coma — the direct target of CGM nocturnal-hypo alerting and AID auto-correction.

For a 30-year-old T1D applicant, the acute pathway carries a substantial share of the near-term loss (§2.2), while cardiovascular causes remain the main chronic driver. CGM/AID are expected to address the acute pathway directly; the size of the mortality effect has not been measured.

⚠ **One baseline caveat travels with every parity claim in this brief.** The evidence establishes parity with the **general population**. An insurer's *standard* class is **insured lives** — healthier again, and for an individually underwritten applicant it is the **Nichtraucher** table, since smoking is asked and priced separately. Re-based onto DAV 2008 T NR, the parity anchors land at **≈1.03–2.10×**, not at standard. A countervailing selection effect among underwritten people with diabetes (A3) could in principle close part of that gap, but four matched Allianz quote pairs (n=4, one tool, one day; §6.1; HbA1c band not recorded) put it at ≈1 — no further credit — so the Green band is not currently supported at standard. This does not weaken the *gradient* argument — the case for pricing the spread — but it means "standard rates for well-controlled T1D" is not currently supported. Full chain: [`knowledge/actuarial/hr_to_premium_bridge.md`](knowledge/actuarial/hr_to_premium_bridge.md) §2.1.

**The German market has already moved partway**: per Allianz's product page, the Allianz-Diabetikertarif (*Risikolebensversicherung für Menschen mit Diabetes*; Tarif LD0U) accepts all diabetes types including T1D up to entry age 74, with HbA1c-stratified pricing across six index bands (white <7% / green 7–7.99% / yellow 8–8.99% / orange 9–9.99% / red 10–10.99% / violet ≥11%) and an annual *Beitragssenkungsoption* tied to HbA1c trajectory (bidirectional within a capped corridor). The open question is therefore **not** whether a diabetes-specific product exists, but whether CGM/AID-based granularity (TIR, TBR, CV, AID flag) could identify the well-controlled CGM-using subgroup within an HbA1c band (§3.2, §6.1). On the BU side, a diabetes BU product (myLife Diabetes-BU) exists but is reported to be very expensive; the gap there is better premium surcharges that reflect CGM/AID progress.

---

## 1. The Underwriting Problem

### 1.1 The market has begun, but not for the CGM-using subgroup

- **Mainstream-market surcharges** for T1D are commonly reported as 100–200% above standard, or refusal `[unsourced]`
- **Refusal is reported as common** for childhood-onset T1D, longer disease duration or any complication `[unsourced]`
- **A specialised product exists**: the Allianz-Diabetikertarif (*Risikolebensversicherung für Menschen mit Diabetes*; Tarif LD0U) — per Allianz's product page, accepts all diabetes types up to entry age 74, prices on HbA1c band + diabetes duration, includes an annual HbA1c-based *Beitragssenkungsoption* (up to ~7.5% reduction per year — ⚠ **bidirectional within a capped corridor**, not a ratchet: the premium can rise again on HbA1c worsening, on a held HbA1c ≥8%, or on non-reporting, but not above the **anfänglicher Zahlbeitrag** from those causes). Sample: age 30, €100k coverage, 30y term, HbA1c 6.8%, dx 10y → **€16.07/month** — a **non-smoker Zahlbeitrag** (after Überschussbeteiligung). The policy conditions (AVB) were not checked. Detail: [`knowledge/actuarial/allianz_tarif_ld0u.md`](knowledge/actuarial/allianz_tarif_ld0u.md).
- **What the product page does not mention**: CGM data, TIR/TBR/CV, AID status. Underwriting appears to be HbA1c-based — the same single biomarker the rest of the impaired-life market is understood to rely on
- **myLife Diabetes-BU** is a diabetes occupational-disability product on the BU side; it is reported to be very expensive (not verified here)
- **~340,000 adults with T1D in Germany** plus ~32,000 children/adolescents (DDG Gesundheitsbericht 2025); only the well-controlled subgroup (HbA1c ≤7%, AID-using) is empirically near general-population mortality and is not distinguished by HbA1c-only pricing
- **CGM data is already present for the vast majority of T1D adults**: by 2024, **>80% of German T1D adults on insulin** wear a CGM and **~96% of pediatric T1D** have one (DDG 2025 / DPV register / dt-report 2024 — see `evidence/cgm_uptake_global.md`). CGM-based risk classification would therefore not require funding the device for most applicants — unlike Korea (10.7% continuous CGM use) or Japan (~48%)
- **AID adoption is the fastest-moving variable**: 23% of German T1D adults use an AID system in 2024 (1.7% DIY-AID), against an 86% diabetologist-estimated indication rate — a 63-percentage-point gap (`evidence/aid_uptake_global.md`). Pediatric AID uptake is ~⅓ (twice the young-adult rate) and rising; **DGPAED has declared AID the standard of care for pediatric T1D in Germany**
- **The gap is one of biomarker resolution, not of product existence**: the subgroup that CGM-based stratification could separate (Kim 2026: aHR 0.38–0.44 for CGM users vs non-users; aHR 1.82 for suboptimal vs. better-managed within CGM users) is not visible to a pure HbA1c band

### 1.2 Actuarial basis is undifferentiated

Published mortality data for Germany:
- Aggregate T1D and T2D (Destatis Todesursachenstatistik reports E10–E14 combined; ASR 25.4/100,000 in 2023)
- Do not stratify by glycemic control quality (HbA1c, CGM metrics)
- Predate widespread CGM use (post-2016 G-BA Beschluss 2623) and AID adoption (post-2023 HMV PG 30)
- Do not separate chronic and acute mortality pathways

DAV does not publish a public underwriting guideline for diabetes — Risikoprüfung tables are understood to be proprietary to reinsurers. The evidence base behind current rating cannot therefore be assessed from outside.

### 1.3 The actuarial gradient is steep

Excess mortality in T1D is highly age-, control-, and era-dependent:

| Subgroup | All-cause mortality multiple | Source |
|---|---|---|
| German MRR all diabetes age 30–34 (women / men) | 6.76 / 6.87 | Schipf et al., PMC7789443 (data 2013–14) |
| German MRR all diabetes age 50–54 (women / men) | 3.12 / 2.46 | Schipf et al. |
| Swedish adult-onset T1D vs controls (2001–2022, median 10.2y) | HR 1.71 (1.60–1.84) | Wei et al., Eur Heart J 2025 |
| Swedish adult-onset T1D **with zero of 8 modifiable risk factors** | **No excess vs. general population** | Wei et al., Eur Heart J 2025 |
| Swedish adult-onset T1D, ≥3 modifiable risk factors | HR 2.86 (2.53–3.22) | Wei et al., Eur Heart J 2025 |
| T1D vs T2D, diabetic coma / DKA mortality | HR 7.04 (4.54–10.9) | Wei et al., Eur Heart J 2025 |
| Swedish T1D HbA1c ≤6.9% vs general pop | HR 2.36 (95% CI 1.97–2.83) | Lind et al., NEJM 2014 |
| Swedish T1D HbA1c ≥9.7% vs general pop | HR 8.51 (95% CI 7.24–10.01) | Lind et al., NEJM 2014 |
| Swedish NDR T1D 2017–19 vs controls | MRR ≈ 3.4 (7.62 vs 2.23 per 1,000 PY) | Hallström et al., 2022 |
| Korean NHIS T1D CGM-user vs non-user, full matched (2016–22) | aHR 0.38 (0.32–0.46) | Kim et al., Diabetologia 2026 |
| Korean NHIS T1D, age-matched (47–90 y) sensitivity | aHR 0.44 (0.34–0.57) | Kim et al., Diabetologia 2026 (Table 3) |
| Korean NHIS T1D CGM ≥70% adherence vs non-user, DKA | aHR 0.23 (0.18–0.30) | Kim et al., Diabetologia 2026 (ESM Table 5) |
| DCCT/EDIC intensive vs general US pop, 27y | SMR 0.88 (0.67–1.16) | DCCT/EDIC, Diabetes Care 2016 |

A single flat loading of 150–200% would collapse a ≈10× spread (DCCT/EDIC intensive 0.88 → Lind 2014 HbA1c ≥9.7% 8.51; 8.51/0.88 ≈ 9.7, and the two ends come from different studies and reference populations) into one number. The evidence implies a spread that a single-number loading cannot represent.

**Note on Hallström 2022** *(PMC9309414; full text consulted)*: in T1D with HbA1c <58 mmol/mol (<7.5%) AND no cardiorenal complications, the AMI excess vs controls vanishes — directly maps onto the CRS Green band. The endpoint-resolved rates: AMI 3.30 (2.98–3.61) vs 0.66 (0.60–0.72) and CV mortality 1.56 (1.36–1.77) vs 0.27 (0.23–0.30) per 1,000 PY; and the sharpest anchor — **≥45 y no-cardiorenal T1D all-cause mortality 5.55 (4.51–6.60), which undercuts the matched general population's 7.08 (6.75–7.40)** per 1,000 PY. Associational, post-hoc phenotype (not CGM-defined), single Swedish-registry subgroup — but the clearest empirical evidence that a definable T1D subgroup sits at or below standard mortality.

Hallström's lead conclusion runs against T1D: *"Type 1 diabetes is a cardiovascular equivalent with respect to future risk of myocardial infarction"* — T1D patients **without** established CVD carried AMI risk similar to controls **with** established CVD. The Green-band result is the exception inside that finding, not the paper's message, and it needs **both** conditions: cardiorenal-freedom alone leaves AMI excess intact (mortality and HF converge on cardiorenal status; AMI does not). Two further points support the CRS structure: **glucose control was the only risk factor producing convergence** — LDL, BMI, smoking and blood pressure gave "no or only small effects" — and **complications rather than age drive risk** (T1D aged 35–50 with CV complications ≥ T1D aged 65+ without). Full argument and limitations: [`evidence/hallstroem_2022_lanepe_analysis.md`](evidence/hallstroem_2022_lanepe_analysis.md).

**Conservative bound.** Hallström's 5.55-vs-7.08 compares a **filtered** T1D group (cardiorenal-free) against **all** controls ≥45 — unfiltered — so it is favourable by construction. Lind 2014, same registry and same group, adjusts for comorbidity history on both sides and reports **normoalbuminuric T1D at all-cause HR 2.76 (2.33–3.27)**, explicitly noting this contradicts the earlier literature. The two are reconcilable — Hallström's filter is strictly stronger (adds eGFR ≥60 and no established CVD), restricted to ≥45, and drawn from 2017–19 rather than 1998–2011 — but **the defensible range for a complication-free T1D life runs between them**, with 2.76 as the conservative end. The CRS consequence is concrete: *"no nephropathy" is not a sufficient Green-band definition.* Side-by-side comparison: [`knowledge/mortality/international_comparators.md`](knowledge/mortality/international_comparators.md) §"Lind 2014 vs Hallström 2022"; per-paper detail in [`evidence/lind_2014_nejm_analysis.md`](evidence/lind_2014_nejm_analysis.md) §4.

---

## 2. Two Mortality Pathways — and How CGM/AID Addresses Both

### 2.1 Chain A: Chronic mortality (complications-driven)

```
CGM/AID → better glycemic control (HbA1c, TIR, TITR) → fewer microvascular/CV complications
        → reduced chronic mortality
Latency: 10–20 years
```

**Link 1 — CGM/AID improves glycemic control (Government-validated)**:
- IQWiG D12-01 (2015): CGM vs. SMBG, 15 RCTs, n=1,952; HbA1c improvement without increased severe hypoglycemia (Hinweis-level evidence)
- GOLD trial (Lind et al., JAMA 2017): HbA1c −0.43 pp (95% CI −0.57 to −0.29) with CGM vs SMBG in MDI-treated T1D
- DCLP3/Control-IQ (Brown et al., NEJM 2019): AID delivers TIR 71% vs 59% with sensor-augmented pump alone (+11 pp); HbA1c −0.33 pp (95% CI −0.53 to −0.13)
- Real-world AID data (CamAPS FX): TIR 72.6% in unselected users — trial-grade outcomes at scale

**Link 2 — Better control reduces complications (DCCT/EDIC)**:
- Retinopathy −76%, nephropathy −50%, neuropathy −60% (intensive vs conventional)
- CV complications (MI, stroke) are the leading cause of premature death in T1D adults

**Link 3 — Complications and control level → mortality**:
- **The full Lind 2014 gradient (all five bands)** — all-cause HR **2.36 / 2.38 / 3.11 / 3.65 / 8.51** across HbA1c ≤6.9 / 7.0–7.8 / 7.9–8.7 / 8.8–9.6 / ≥9.7%. The *shape* matters more than the endpoints: **flat below 7.8%** (2.36 vs 2.38), only ~1.5× across the whole 6.9–9.6 span, then a further **2.3× jump** above 9.7%. HbA1c therefore discriminates powerfully at the top of its range and barely at all across the range where insurable applicants sit — while Kim's within-CGM-user split (GMI ≥7% AND CV ≥36% vs the rest of CGM users) is associated with 1.82× mortality. That is the biomarker-resolution argument stated from an HbA1c paper rather than a CGM one. Detail: [`evidence/lind_2014_nejm_analysis.md`](evidence/lind_2014_nejm_analysis.md).
- Lind et al., NEJM 2014 (Swedish NDR, N=33,915): all-cause mortality HR 2.36 (HbA1c ≤6.9%) → 8.51 (HbA1c ≥9.7%); CV mortality HR 2.92 → 10.46 across same gradient
- DCCT/EDIC 27-year follow-up (Diabetes Care 2016): intensive-control SMR 0.88 (0.67–1.16) — statistically equivalent to general population
- Multicountry mortality (Ruiz et al., Diabetologia 2022): T1D mortality 2–5× general population, declining at 2.1–5.8% per year (2000–2016, N=179,514)
- Cai et al., Diabetes Obes Metab 2025 (**T2D cohort**): each 10% TITR decrease → all-cause mortality HR 1.04 (95% CI 1.01–1.06) and CV mortality HR 1.04 (1.00–1.08); N=6,061, 10.9-yr follow-up

### 2.2 Chain B: Acute mortality (severe hypoglycemia and DKA)

```
CGM/AID → earlier hypo/hyper detection + alarms + automatic insulin correction
        → fewer SH events + fewer DKA episodes + fewer "dead in bed" events
        → reduced acute fatal events
Latency: immediate — relevant from policy day 1
```

**Why Chain B matters for Risikoleben**:
- Term policies typically run 10–25 years; younger insureds rarely accumulate complications within term
- For T1D under age 50, "diabetic coma or ketoacidosis" accounts for **29.4% (men) / 21.7% (women)** of life-expectancy loss *(Livingstone et al., JAMA 2015)*
- German DPV register, **full texts consulted**: **DKA** requiring inpatient treatment runs at **2.5 per 100 patient-years (95% CI 2.1–3.0)** across adults and peaks at **4.03 in T1D aged 18–30** — the prime Risikoleben underwriting band — with a steep glycaemic gradient of **0.88 (HbA1c <7%) vs 6.04 (≥9%), P<0.001** *(Kalscheuer et al., Diabetes Care 2019, n=46,966)*. **Severe hypoglycaemia** in the same registry runs at **29.9 per 100 patient-years at ages 21–40 and 38.1 at 41–60** *(Schütt et al., Diabet Med 2012, n=64,609, Table 1)*. Both streams are concentrated in, not absent from, the term-policy age range. *(A pooled ≤60 figure of 24.3 exists but that group is **74.8% aged ≤20**, so it understates adult SH; the per-band rates are used here. Both datasets are pre-CGM.)*

**"Dead in bed" syndrome**:
Unexplained nocturnal death in young T1D, mechanism: nocturnal hypoglycemia → cardiac arrhythmia (QT prolongation). Childhood-onset registry data: 2.8% of T1D deaths overall; 16.7 per 100,000 person-years (95% CI 4.3–29.1). Older reviews estimate up to ~6% of T1D deaths under age 40 *[requires verification — primary source not confirmed]*. Continuous monitoring with low-glucose alarms is the proposed prevention mechanism; no outcome data on dead-in-bed deaths with CGM were found.

**Severe hypoglycemia — CGM/AID effect**:
- GOLD trial (Lind et al., JAMA 2017): SH events 1 (CGM) vs 5 (SMBG) over 26 weeks, plus 7 in washout — ~80% reduction
- DCLP3/Control-IQ (Brown et al., NEJM 2019): zero SH events in either arm over 6 months — AID maintains zero SH at improved HbA1c
- German DPV trends 1995–2017: SH share 13.3% → 6.0%; hypoglycemic coma 4.4% → 2.1% (concurrent with CGM/pump rollout)

**DKA — CGM/AID effect**:
- DCLP3: 1 DKA event (AID) vs 0 (SAP), infusion-set related; AID does not eliminate DKA but acute trend detection improves prevention
- CDC MMWR (US, 2018): DKA in-hospital case-fatality fell from 1.1% (2000) to 0.4% (2014)
- Adult T1D DKA admission case-fatality ~0.20% in modern era

### 2.3 Combined effect

Modern CGM/AID-managed T1D is expected to sit at the favourable end of both gradients. The DCCT/EDIC SMR 0.88 (intensive arm) shows that the gap can close under intensive therapy; no CGM/AID mortality data over comparable follow-up exist. **DCCT/EDIC supplies *randomised-allocation* evidence that intensive glycaemic control causally lowers mortality and CVD — though the intervention was intensive insulin therapy, not CGM:** 6.5 years of intensive control reduced all-cause mortality by 33% (HR 0.67, 95% CI 0.46–0.99) over ~27 years (Orchard et al., *JAMA* 2015), driven by a 42% reduction in any CVD event and 57% in major CV events (Nathan et al., *NEJM* 2005; durable to −30%/−32% at 30 years, Gubitosi-Klug et al., *Diabetes Care* 2016). Kim 2026 (aHR 0.38–0.44; CGM, observational, median follow-up 1.6 y) and Wei 2025 (observational; risk factors, not CGM) are consistent with the same mechanism in the modern era but do not themselves establish causality. **Wei et al. (*Eur Heart J* 2025; Sweden NDR adult-onset T1D, n=10,184; median FU 10.2 yrs): T1D adults with zero of eight modifiable risk factors (smoking, BMI off-target, physical inactivity, HbA1c ≥53 mmol/mol, blood pressure, triglycerides, eGFR, albuminuria) had no excess mortality vs. general population**, with a dose-response HR 1.41 / 1.90 / 2.86 across 1 / 2 / ≥3 factors. T1D-vs-T2D DKA-mortality HR is **7.04 (4.54–10.9)** — the Chain B excess that indicates T1D-specific acute risk.

---

## 3. Biomarkers and Risk Stratification

### 3.1 What the CRS measures in the mortality context

The CGM Risk Score (CRS) maps to mortality with different weighting than for BU:

| Component | Definition | Mortality pathway | Mortality evidence |
|---|---|---|---|
| **TITR** (70–140 mg/dL) | % time in tight range | A + B | TITR −10% → all-cause mortality HR 1.04 (Cai 2025, **T2D cohort**); per +10% TITR (**unadjusted** ORs): any microvascular 0.762, retinopathy 0.757, nephropathy 0.799, DPN 0.837, CVA 0.651 — **after HbA1c adjustment only any-micro (0.87), retinopathy (0.84) and CVA (0.62) survive; nephropathy and DPN become n.s.** (De Meulemeester et al., Diabetologia 2024, n=808 T1D) |
| **TIR** (70–180 mg/dL) | % time in range | A | ATTD consensus target ≥70%; complication predictor |
| **TBR** (% time <70 mg/dL) | Hypoglycemia exposure | B | ATTD target <4% (TBR <70) and <1% (TBR <54); SH risk marker |
| **CV** (SD/mean glucose) | Glucose instability | B | >36% = unstable; nocturnal hypo and "dead in bed" risk; **Kim 2026: GMI ≥7% AND CV ≥36% within CGM users → all-cause mortality aHR 1.82 (1.16–2.86)** vs better-managed |
| **HbA1c variability** | Visit-to-visit SD | A | Independent predictor of CV/renal mortality and functional decline |
| **CGM adherence** (% days covered) | Continuous-use proxy | A + B | **Kim 2026: ≥70% adherence DKA aHR 0.23 (0.18–0.30) vs <70% adherence 0.59 vs non-users 1.0** — clean dose-response |
| **AID use** (binary flag) | CGM-only vs CGM+AID | B (primary) | DCLP3: zero SH at improved control; DPV trend data |

**AID as an underwriting variable**: AID systems (Tandem Control-IQ, Medtronic 780G, CamAPS FX, Omnipod 5) automatically suspend or adjust insulin based on CGM readings. In trials they improve time in range with few severe-hypoglycaemia events (DCLP3: none in either arm over 6 months); DKA is not eliminated (DCLP3: 1 vs 0 events), and no AID mortality data exist. In Germany, AID is reimbursed via HMV PG 03 (pumps) + PG 30 (CGM) listing without a standalone G-BA Methodenbewertung — but **DGPAED has formally declared AID the standard of care for pediatric T1D** *(DDG Gesundheitsbericht 2025, p.55)*. DDG endorses that AID delivers "deutlich verbesserte Glukoseeinstellung, weniger Hyper- und Hypoglykämien" — substantially better glucose control with fewer hyper- and hypoglycemic events. **Current AID uptake among adults with T1D in Germany is ~23%, with diabetologists estimating 86% would clinically benefit** *(DDG 2025, p.77)*. The international RCT base (DCLP3, CamAPS FX, NICE TA943 UK 2023) supplies the trial-grade evidence layer.

### 3.2 Draft risk bands (mortality)

| CRS Band | Profile | AID status | Indicative Risikoleben loading |
|---|---|---|---|
| Green | TITR ≥50%, TBR <4%, CV <30%, no complications | AID user | **Not supported at standard** — ≈2.1× on the cleanest anchor (NR basis); see note ⚠ |
| Amber | TITR 35–50%, TBR 4–7%, CV 30–36%, no complications | CGM (no AID) | +50–100% |
| Red | TITR <35% or TBR >7% or CV >36% or complications | Any | +150–200% or decline |

*Bands and loadings indicative — require calibration against actuarial mortality tables and reinsurer modelling.* ⚠ **The Green loading is the weakest cell in this table and must not be quoted without the note below.** On the cleanest anchor, correctly re-based, it would be ≈2.10× — and that is not only a derivation: four matched Allianz quote pairs (n=4, one tool, one day, HbA1c band not recorded) give a diabetes loading of **1.92×–2.84×** relative to Allianz's standard product (implied HR 0.89–1.33 vs the general population; `knowledge/actuarial/allianz_tarif_ld0u.md`), which brackets the ≈2.10× anchor. A loading of "Standard ± 25%" is therefore not supported by this evidence.

⚠ **"Standard" here means the insurer's standard class — DAV 2008 T, an *insured-lives* table — and the loadings above are not yet supported on that baseline.** Every parity result the bands rest on is measured against the **general population**, which in the core term ages carries **≈1.5× the smoker-blended insured-lives table and ≈2.1× the Nichtraucher table** (`knowledge/actuarial/dav_2008_t_vs_population_k.csv`). The distinction matters because individually underwritten term life prices off R/NR, not the Aggregat. Re-based, the three anchors land at **≈2.10× (Wei, whose zero-risk-factor stratum is non-smoking by construction, so NR is its class), ≈1.31× (DCCT intensive), ≈1.03× (Hallström ≥45)** — so "Standard ± 25%" is supported only by the Hallström rung, which is also the one carrying the comparator asymmetry. Closing the gap depends on **[A3](knowledge/actuarial/hr_to_premium_bridge.md#a3)**, the countervailing selection among underwritten PwD, which four matched Allianz quote pairs (n=4, §6.1; HbA1c band not recorded) measure at ≈1 — consistent with the band definition possibly having already captured most of it (not tested). Full chain: [`knowledge/actuarial/hr_to_premium_bridge.md`](knowledge/actuarial/hr_to_premium_bridge.md) §2.1.

**Empirical anchors for the Green/Amber gradient**:

1. **Wei et al. (*Eur Heart J* 2025)** — modifiable-risk-factor stratification in adult-onset T1D (n=10,184, median FU 10.2 yrs). T1D adults with zero of 8 risk factors (smoking, BMI off-target, inactivity, HbA1c ≥7%, BP, triglycerides, eGFR, albuminuria) had **no excess mortality vs. general-population controls**; HR by factor count: 1 → 1.41 (1.17–1.71); 2 → 1.90 (1.55–2.32); ≥3 → 2.86 (2.53–3.22). This is the empirical anchor for the proposition that a structured risk-factor classification can identify a T1D Green-band subgroup at **general-population-equivalent** risk. ⚠ Not *standard-equivalent* — an insurer's standard class is insured lives; re-based onto DAV 2008 T Nichtraucher this rung is ≈2.10× (see the note under §3.2). CRS extends Wei's HbA1c-only glycaemic dimension with TIR/TBR/CV/AID granularity.

2. **Kim et al. (*Diabetologia* 2026)** — within-CGM-user stratification by glycaemic management (GMI ≥53 mmol/mol [7%] AND CV ≥36% = "suboptimal" vs. not). Suboptimal CGM users had **all-cause mortality aHR 1.82 (1.16–2.86)**, DKA 1.69, SH 1.69, CVD 1.53, ESKD 1.21 (n.s.) vs. better-managed CGM users.

3. **Hallström et al. (*Lancet Reg Health Eur* 2022)** — Swedish NDR, n=45,575, contemporary window. T1D aged ≥45 **free of cardiorenal disease** had all-cause mortality **5.55 (4.51–6.60) vs 7.08 (6.75–7.40)** per 1,000 PY in 2017–19, i.e. *below* matched controls; and with HbA1c ≤7.5% **and** cardiorenal-freedom, the AMI excess disappeared entirely. ⚠ **Comparator asymmetry**: this compares a *filtered* T1D group against **all** controls ≥45, unfiltered. It is favourable by construction, and the paper's own headline runs the other way — *"Type 1 diabetes is a cardiovascular equivalent with respect to future risk of myocardial infarction."*

4. **Lind et al. (*NEJM* 2014) — the conservative bound.** Same registry. Filtering on **one axis only** does *not* reach parity: T1D with HbA1c ≤6.9% still carried all-cause **HR 2.36 (1.97–2.83)**, and T1D with **normoalbuminuria** still carried **HR 2.76 (2.33–3.27)** — a result Lind explicitly flags as contradicting the earlier literature. Lind's own limitation qualifies it in our favour: incomplete HbA1c histories meant he *"could not conclude that patients who have consistently good glycemic control from the time of diagnosis onward still have an excess risk of death."* Current good HbA1c is not a life lived at good HbA1c.

**How the four anchors fit together — and why this is the argument for a multi-dimensional CRS.** All four are Swedish or Korean registry cohorts, and the three Swedish ones (Wei, Hallström, Lind) draw on the **same register**, which makes them directly comparable. Read as a ladder of filter comprehensiveness, they are consistent rather than conflicting:

| Filter applied to the T1D group | Residual mortality vs general population | Source |
|---|---|---|
| **HbA1c alone** (≤6.9%) | **2.36×** | Lind 2014 |
| **Albuminuria alone** (normoalbuminuric) | **2.76×** | Lind 2014 |
| **Cardiorenal-free** (albuminuria + eGFR + no established CVD), ≥45 y | **at or below controls** | Hallström 2022 |
| **Zero of 8 risk factors** (incl. HbA1c, eGFR, albuminuria, smoking, BMI, BP, triglycerides, inactivity) | **no excess** | Wei 2025 |

**Single-axis filtering leaves roughly 2.4–2.8× excess mortality; multi-axis filtering reaches parity.** That is the empirical case for a CRS built as a *composite* rather than an HbA1c band — HbA1c-only stratification corresponds to the top (single-axis) rung of this ladder.

**What the bands above therefore require.** A Green band defined on glycaemic metrics alone is not supported by this evidence: it would be a single-axis filter. The complication-status condition in the band table is not a secondary eligibility screen but a **load-bearing component of the Green classification** — Lind prices an albuminuria-only gate at 2.76×. The ladder, not the parity result alone, is the relevant summary.

**Two limits on the ladder.** (a) It is assembled across papers with different designs, windows and comparator constructions — not a single analysis, and Hallström's rung carries the comparator asymmetry noted above. (b) Three of four rungs are Swedish NDR: consistent, but one registry in one country with high care standards. Side-by-side reconciliation of Lind and Hallström: [`knowledge/mortality/international_comparators.md`](knowledge/mortality/international_comparators.md) §"Lind 2014 vs Hallström 2022".

**Reinsurer precedent**: CGM-metric-based banding is not without industry precedent. RGA (Rengachary & Garfield, *Continuous Glucose Monitoring: Insurance Implications*, December 2021) states that CGM metrics (TIR, time-in-hypoglycaemia, GMI, CV) "may provide additional detail allowing for greater precision or adjustment to base ratings", and that for TIR >80% "a crediting adjustment could be considered" — a reinsurer endorsing a better-than-standard rating for exceptional glycaemic stability, i.e. the Green-band logic. Their 2021 caveat that long-term CGM-to-mortality data was "sorely lacking" is the gap that Kim 2026 (all-cause mortality aHR 0.38–0.44; observational, median follow-up 1.6 y) begins to address.

**Discriminator note**: AID-y/n as a binary underwriting flag will discriminate less over time — pediatric AID uptake is already ~⅓ and rising (DPV 06/2024, `evidence/aid_uptake_global.md`), so "AID-using" will stop differentiating among pediatric-onset T1D applicants. The continuous CRS dimensions (TIR, TITR, TBR, CV, HbA1c-variability, AID-time-in-auto-mode) capture *quality of use*, not just possession; no forecast of the timing is made here.

---

## 4. The Life Expectancy Gap: Then and Now

### 4.1 Contemporary gap — international (Scotland 2008–10)

At age 20, T1D life-expectancy loss vs general population:
- **Men: 11.1 years (95% CI 10.1–12.1)**
- **Women: 12.9 years (11.7–14.1)**

*(Livingstone et al., JAMA 2015; N=24,691 Scottish T1D)*

Of this loss in T1D adults under age 50:
- **CV/ischaemic causes**: dominant chronic driver (Chain A)
- **Diabetic coma / DKA**: 29.4% (men), 21.7% (women) of LE loss (Chain B)
- Pre-CGM cohort

### 4.1b The −8y LE gap is Danish, not German

The DDG Gesundheitsbericht 2025 prints a T1D life-expectancy shortening at age 25 of:
- **Men: −8.1 years**
- **Women: −8.2 years**

⚠ **This is not a German number.** DDG 2025 p.11 ref [28] resolves to **Carstensen B, Rønn PF, Jørgensen ME, *Lifetime risk and years lost to type 1 and type 2 diabetes in Denmark, 1996–2016*, BMJ Open Diab Res Care 2021;9(1):e001065** (PMC7929801, open access) — a **Danish** national-register multistate model. The −8.1 / −8.2 values are the Jan-2017 cells of its Table 1, primary-source verified. The DDG epidemiology chapter cited a Danish register figure **because no comparable German T1D life-table exists**: Destatis aggregates E10–E14, and DPV has no life-table. Full series: 1996 9.6/10.9 → 2008 peak 13.6/12.6 → **2017 8.1/8.2**. Detail: [`knowledge/mortality/german_t1d_le.md`](knowledge/mortality/german_t1d_le.md).

The two LE figures (Scotland −11.1/−12.9 y at age 20; Denmark −8.1/−8.2 y at age 25) are **not a care-quality comparison**: they differ by **age basis** (25 vs 20), **period** (2016/17 vs 2008–10) and **country**, and there is no German cohort in the comparison at all.

**A genuinely German T1D life-expectancy figure remains unavailable, and that is a real gap** rather than a citation to be chased — it is the same absence that motivates the FDZ-linkage study in §7.4.

Separately, and this one *is* German: cardiovascular mortality in diabetes has fallen substantially in recent decades, and cancer now contributes a larger share of deaths than vascular disease *(DDG 2025, p.12)*.

### 4.1c Reconciling the −8y LE gap with MRR ≈ 1 for the CGM-using subgroup

*(The −8y figure is Danish — see §4.1b. The reconciliation below holds regardless, because it turns on population-average-vs-subgroup and backward-vs-forward-looking, neither of which depends on the country. Read "the T1D adult population" as Danish 2016/17 rather than German throughout.)*

A reviewer comparing §4.1b (Danish register figure as printed in the DDG report: −8.1y / −8.2y at age 25) with §4.5 (2026 extrapolation: illustrative CGM-subgroup MRR ≈ 0.9–1.7) may see a contradiction. There isn't one — the two numbers describe different populations on different time horizons:

1. **Population vs. subgroup**. The −8y LE gap is averaged over a **whole national T1D adult population** (Danish, 2016/17 — including poorly-controlled, late CGM adopters, and complications-prevalent individuals). MRR ≈ 1.0 applies only to the **well-controlled CGM/AID-using subgroup** — a fraction of adults that no source quantifies (23% AID uptake × the well-controlled share). The aggregate gap is dominated by everyone else.

2. **Backward-looking vs. forward-looking**. LE-at-age-25 is computed from current period mortality tables — i.e., today's age-25, age-30, …, age-60 mortality rates integrated forward. Today's age-60 T1D German adult was diagnosed in the 1990s and accumulated mortality experience under pre-CGM care (G-BA Beschluss 2623 only entered force in 2016). They drag the entire LE estimate down. A 25-year-old starting CGM/AID *today* faces a forward exposure profile structurally different from that 60-year-old's history — period LE will lag actual cohort LE by 10–20 years for this reason.

3. **The MRR ≈ 1 figure is a 2026 illustration, not a measured outcome**. It multiplies a population trend MRR (2.3–4.0 in 2026, depending on the assumption for the control rate; T1D vs matched controls; Family A in `evidence/ratio_reference.md`) by Kim 2026's aHR (0.38 headline, 0.44 conservative; CGM users vs non-users; Family B). These reference frames do not chain trivially, so the product is illustrative arithmetic only. The historical mortality experience behind the Danish −8y figure is overwhelmingly pre-CGM.

4. **MRR-to-LE conversion is not 1:1**. Even with current MRR exactly 1.0, the LE gap is reduced but not eliminated, because some excess mortality already happened earlier in life and acute Chain-B events still occur. Wei 2025 quantifies this: zero-risk-factor T1D has no measured excess mortality vs. general population, but the average T1D adult carries 1+ risk factors, so some LE gap would remain even under "perfect care" (magnitude not estimated).

5. **The parity result requires a *conjunction*, and CGM use is not the filter that delivers it.** Point 3 derives MRR ≈ 0.9–1.7 (parity only at the lower end) by applying a CGM-exposure hazard ratio to a population trend — but the Swedish-NDR ladder in §3.2 shows that **single-axis filtering does not reach parity**: HbA1c ≤6.9% alone still carries HR 2.36, and normoalbuminuria alone 2.76 (Lind 2014). Parity appears only under multi-axis filtering — cardiorenal-freedom (Hallström) or zero-of-eight risk factors (Wei). So "MRR ≈ 1 for the CGM-using subgroup" is **too loose as stated**: the defensible claim is MRR ≈ 1 for a subgroup that is CGM-using **and** well-controlled **and** free of cardiorenal complications. CGM use is the *data-availability* precondition that makes the other two observable at underwriting; it is not by itself the risk classifier. Read strictly, this narrows the Green-eligible population further — the complication-freedom condition binds hardest at older attained ages, exactly where absolute mortality matters most to a term policy.

**The actuarial proposition that the brief defends is the gradient, not a unicorn LE estimate**: Wei 2025 (HR 1.41 / 1.90 / 2.86 across 1 / 2 / ≥3 risk factors; zero-factor → no excess), Kim 2026 (within-CGM-user GMI/CV-suboptimal aHR 1.82) and the filtering ladder in §3.2 provide convergent empirical evidence that risk-stratified pricing can identify a subgroup at **near-general-population** mortality — **provided the stratification is multi-dimensional**, and noting that general-population parity is *not* standard-class parity (§3.2 note). Lind 2014's single-axis residuals (2.36 / 2.76) are the honest floor on what any one-variable gate can achieve, and are quoted alongside the parity results. The −8y figure remains a reasonable anchor for a *current population-average* in a comparable Northern-European health system — but it is Danish (§4.1b), so it should be presented as the best available proxy, not as German evidence.

### 4.2 Trend (Sweden 2002–06 → 2007–11)

Life expectancy at age 20 in Swedish T1D men increased ~2 years across the two periods *(Huxley/Petrie et al., Diabetologia 2016, N=27,841)*. Female trend flatter. Trends predate CGM mass adoption and AID.

### 4.3 Modern gap (CGM/AID era)

DPV register 1995–2017 (n=96,547; Germany + Austria; median age 17.9 y, i.e. predominantly paediatric): the share of patients with HbA1c >9% fell 27.6% → 16.6%, the share with ≥1 severe hypoglycaemia per year 13.3% → 6.0%, and CGM uptake rose 3% → 38% (2017, prior to full G-BA-funded rollout) *(van den Boom, Karges, … Holl, Diabetes Care 2019;42:2050–2056)*. Under DCCT/EDIC intensive-equivalent control delivered by AID, the long-run mortality gap collapses to SMR 0.88 — statistically indistinguishable from general population. Kim et al. (*Diabetologia* 2026) confirm this in real-world Korean NHIS data: CGM users vs non-users aHR 0.38 (0.32–0.46) for all-cause mortality, with even larger effects on chronic complications endpoints (CVD aHR 0.28; ESKD 0.43; DKA 0.40).

### 4.4 Long-run trajectory: 1950 → 2026

The actuarial argument is strongest viewed as a trajectory rather than a snapshot. Historical anchors:

| Period (dx era / FU window) | Cohort / source | Key estimate |
|---|---|---|
| dx 1950–1964 | Pittsburgh EDC childhood-onset (Miller 2012) | 30-yr mortality 35.6%; LE at birth 53.4y |
| dx 1965–1969 | Allegheny County childhood-onset (Secrest 2010) | SMR 9.3 |
| dx 1965–1979, FU to 1994 | Asao 2003 | Japan SMR 12.9; Finland SMR 3.7 |
| dx 1965–1980 | Pittsburgh EDC (Miller 2012) | 30-yr mortality 11.6%; **LE at birth 68.8y (+15y vs 1950–64)** |
| dx 1970–1974 (20y duration) | Finland early-onset 0–14y (Harjutsalo 2011) | SMR 3.5 |
| dx 1973–1982, FU to 2002 | Norway nationwide (Skrivarhaug 2006) | SMR 4.0; rate 2.2/1,000 PY |
| dx 1975–1979 | Allegheny (Secrest 2010) | SMR 5.6 |
| dx 1985–1989 (20y duration) | Finland early-onset (Harjutsalo 2011) | SMR 1.9 |
| dx since 1989 | EURODIAB pediatric (Patterson 2007) | SMR ~2.04 |
| FU 1992–1999 | UK GPRD T1D adults (Soedamah-Muthu 2006) | 8.0 vs 2.4 per 1,000 PY; HR 3.7 |
| FU 1994–1999 | UK South Tees (Roper 2001) | T1D SMR women 6.41; men 2.94 |
| dx 1999–2012 | Norway (Gagnum 2015) | HR 0.51 vs 1973–82 dx (–49%) |
| FU 2002–2014 | Sweden NDR (Lind 2014) | HR by HbA1c 2.36 (≤6.9%) → 8.51 (≥9.7%) |
| FU 2008–2010 | Scotland (Livingstone 2015) | LE loss men 11.1y; women 12.9y at age 20 |
| FU 2002–2019 | Sweden NDR (Hallström 2022) | T1D 9.59→7.62 per 1,000 PY; controls 4.11→2.23; **MRR 3.4** |
| FU 2004–2017 | Scotland T1D <50y (O'Reilly 2020) | SMR 3.42; women 20–29y SMR 8.34 |
| FU 2013–2018 | Scotland T1D ≥50y (Höhn 2022) | LE at 50: men 22.2y, women 25.1y |
| FU 2001–2022 | Sweden NDR adult-onset (Wei 2025 EHJ) | HR 1.71 (1.60–1.84) vs controls |
| FU 2016–2022 | Korea NHIS T1D adults (Kim et al., *Diabetologia* 2026) | **CGM users vs non-users aHR 0.38** (0.32–0.46) |
| Denmark 2016/17 | Carstensen 2021, as printed in DDG Gesundheitsbericht 2025 (ref [28]) — *not a German figure, §4.1b* | T1D LE shortening at age 25: men −8.1y; women −8.2y |

**Annualized rate of decline**:
- 1965–1990 dx cohorts: ~3–5% per year reduction in SMR
- Post-1990 dx cohorts: ~2–4% per year (consistent with Ruiz 2022's −2.1% to −5.8% multicountry decline 2000–2016)

The recent decline is **not anomalous but a continuation of a multi-decade trend**.

![Figure 1 — T1D mortality multiplier (SMR / MRR / HR), log-y, 1960 → 2026. Color encodes era; markers encode metric type. Pre-CGM (gray), CGM era post-G-BA Beschluss 2623 (light blue), AID era post-HMV PG 30 (light green) shaded. All plotted points share one reference frame — T1D vs the general population / matched controls (`evidence/ratio_reference.md` Family A). The Kim et al. 2026 within-cohort aHR (0.38 full / 0.44 age-matched — CGM-user vs T1D-non-user, a *different* denominator, Family B) is not plotted, and neither is its product with the trend MRR (see §4.1c point 3). The 2026 box is a trend-extrapolation range (2.3–4.0) under two assumptions for the general-population rate (§4.5), not an observation. Generated by `plots/mortality_trajectory_plots.py`.](plots/output/fig1_mortality_ratios.png)

**Figure 1.** Long-run trajectory of T1D mortality multipliers (1960 → 2026). The trajectory shows ~70% reduction over six decades; the figure deliberately shows no CGM-subgroup value: multiplying a Family-A trend MRR by a Family-B aHR (≈ 0.9–1.5 headline, ≈ 1.0–1.7 conservative, over the 2026 MRR range of 2.3–4.0) is an arithmetic illustration, not an observation, and is discussed in §4.1c point 3 and the §4.5 table.

**Note — why rising CGM uptake has not (yet) lowered the population MRR.**

> *Question a reader will ask:* the Swedish T1D-vs-control MRR is about the same height in the 2011-era and 2019-era windows although CGM use in Sweden rose rapidly over that period (reported ~10% → ~50%); why does the CGM effect not show?

*(The two Swedish windows are 2.33 in 2002–04 and 3.42 in 2017–19, so the ratio actually **rose**; the 2002–19 period average is not a 2011 slice.)* Sweden's T1D-vs-control MRR did *not* fall across the CGM-adoption window even though Swedish T1D CGM uptake climbed substantially over the same period. This is not evidence against a CGM effect; four mechanisms explain it:

1. **The MRR is a ratio, and the general-population denominator improved faster than T1D.** Absolute T1D mortality *did* fall (9.59 → 7.62 per 1,000 PY, **−20.5%**), consistent with better care including CGM — but controls fell **−45.7%** (4.11 → 2.23; statin rollout, smoking decline, population-wide CV prevention). Dividing a −20% improvement by a −46% improvement *raises* the ratio. The T1D gain is real; it lives in the numerator (visible directly in Figure 3) and a ratio against a faster-improving comparator hides it.
2. **Mortality lags CGM adoption by decades.** Sweden's NDR only tracked CGM from 2016; the 2017–19 mortality window is dominated by complications accumulated over 20–30 years of pre-CGM glycaemic exposure. Only the *acute* slice (DKA / severe-hypoglycaemia death) can respond within a few years — the chronic macro/microvascular mortality that drives most T1D deaths has not had time to register a device effect. 50% penetration in 2019 moves *future* mortality windows, not that one.
3. **Kim's aHR is partly selection, not pure device.** CGM users are more adherent, higher-SES and healthier at baseline, so penetration does not convert 1:1 into population mortality, and a CGM-user-vs-non-user aHR cannot be scaled by penetration to a population-level expected change. The observed −20.5% absolute decline is inseparable from general-care gains hitting *both* arms.
4. **The 2026 CGM-subgroup value (≈ 0.9–1.7) is therefore a *modelled* counterfactual** — the Family-A trajectory (T1D vs general population, projected to MRR 2.3–4.0 in 2026) multiplied by Kim's Family-B within-population aHR (0.38 / 0.44) — **not a value the Swedish registry has demonstrated.** This is exactly why Figure 1 now renders the aHR as a multiplicative *operator* rather than a plotted point (`evidence/ratio_reference.md` §"Reference frames do not chain trivially").

**Implication:** the individual-level evidence (Kim within-cohort) supports a distinct, lower-risk band for a *demonstrably well-controlled CGM subgroup*; it does **not** claim the T1D population *average* has reached general-population mortality.

![Figure 2 — Life expectancy in T1D. Left panel: LE at birth, Pittsburgh EDC (+15.4 y between 1950–64 and 1965–80 dx eras). Right panel: years of life lost vs. general population at adult age (Scotland age-20 cohort 2008–10 vs. Denmark age-25 cohort 2016/17, Carstensen 2021 as printed in DDG 2025 — not a German figure, §4.1b). Generated by `plots/mortality_trajectory_plots.py`.](plots/output/fig2_life_expectancy.png)

**Figure 2.** Life expectancy improvements and modern LE-loss gap. Left: Pittsburgh EDC childhood-onset T1D LE-at-birth rose from 53.4 y (1950–64 dx) to 68.8 y (1965–80 dx). Right: contemporary LE-loss vs. general population at adult age, with the inverted y-axis showing closer to gen-pop = lower; the Danish 2016/17 figure (Carstensen 2021, as printed in the DDG report; not German, §4.1b) sits ~3–5 y closer to general-population LE than Scotland 2008–10, but the two differ by age basis (25 vs 20), period and country, so this is not a care-quality comparison.

### 4.5 2026 extrapolation (illustrative)

Anchor: Hallström 2022 reports T1D mortality 7.62 per 1,000 PY in 2017–2019; controls 2.23.
Apply Ruiz 2022 annual decline mid-2018 → mid-2026 (~7.5 yrs):

| Annual decline of the T1D rate (Ruiz 2022) | Projected 2026 T1D rate per 1,000 PY | 2026 MRR if controls fall −1%/yr (A, 2.07) | 2026 MRR if controls fall −4%/yr (B, 1.64) |
|---|---|---|---|
| Lower bound (−2.1%/yr) | 6.49 | 3.13 | 3.95 |
| Midpoint (−4.0%/yr) | 5.59 | 2.70 | 3.40 |
| Upper bound (−5.8%/yr) | 4.81 | 2.32 | 2.93 |

The control rate for 2026 is an assumption in both columns. A (−1%/yr) has no source in this repository; B (−4%/yr) continues the decline of the Swedish matched controls over 2002–19 (4.11 → 2.23 per 1,000 PY). No midpoint is given because the data do not choose between them.

2026 T1D-vs-control MRR ≈ **2.3–4.0** across the two control assumptions — vs. 3.4 in 2017–19, vs. 3.7 in UK GPRD 1992–99, vs. ≈9 in 1965–69 dx cohorts. The Swedish MRR *rose* from 2.33 (2002–04) to 3.42 (2017–19) because the controls improved faster than T1D; a 2026 value below 3.4 therefore needs a reversal of that trend, for which there is no evidence in the data, and the 3.4 observed in 2017–19 lies inside the range. Over six decades the MRR has fallen by roughly 70%.

**For the well-controlled CGM-using subgroup**, applying the Kim et al. (Diabetologia 2026) effect estimate on top of the secular trend (full text on file; see `evidence/kim_2026_diabetologia_analysis.md`):

| CGM effect estimate from Kim 2026 | Illustrative 2026 CGM-subgroup MRR (≈ 2.3–4.0 × estimate; frames do not chain, §4.1c) | Interpretation |
|---|---|---|
| Headline aHR **0.38** (0.32–0.46) — full population | ≈ **0.9–1.5** | Illustrative; the lower end would be parity with the general population if the frames chained |
| Conservative aHR **0.44** (0.34–0.57) — age-matched 47–90y, mean age 59.4y | ≈ **1.0–1.7** | up to ~70% above the general population; the lower end is comparable to DCCT/EDIC intensive-arm SMR 0.88 |

The age-matched aHR 0.44 is the more rigorously confounder-controlled estimate; the headline 0.38 is the estimate in the broader matched population. ⚠ **This product is illustrative**: it multiplies a T1D-vs-controls MRR by a CGM-user-vs-non-user aHR (different denominators), and Kim's median follow-up is 1.6 years. Read that way, the estimates range from near-*general-population* risk to roughly 1.5–1.7 times it for a well-controlled CGM-using subgroup (the lower end in line with DCCT/EDIC intensive-arm SMR 0.88 (0.67–1.16)), but they do not demonstrate either. ⚠ That is parity with the general population, not with an insurer's standard class; the re-basing is in §3.2's note and in [`knowledge/actuarial/hr_to_premium_bridge.md`](knowledge/actuarial/hr_to_premium_bridge.md) §2.1.

**How uncertain is the 0.9–1.7?** The two-step product above carries more uncertainty than its precision suggests. Sources, roughly in order of importance (the first two are not quantified; the control-rate effect is already in the range above, the last two were calculated at the 2.7 midpoint of scenario A):

| Source of uncertainty | Effect on the illustrative CGM value | Status |
|---|---|---|
| **Transfer from Korea to Germany.** Kim's aHR comes from a Korean claims cohort in which CGM users were a minority (about 16 % of the cohort; 10.7 % continuous and 19.0 % ever use among Korean T1D adults on intensive insulin, NHIS 2019–22). In Germany most adults with T1D now use CGM (> 80 % in 2024, DDG 2025), so the non-user comparison group is a small, probably differently selected remainder; care, reimbursement and baseline control also differ. | Not quantified. Share effect alone: if a population MRR of 2.7 described a population in which 80 % already use CGM, the implied CGM-user ratio would be ≈ 2.0–2.2 instead of ≈ 1.0–1.2 | Open |
| **What the inputs already contain.** The anchor (Sweden 2017–19) and the decline rate (Ruiz 2022, 2000–2016) come from populations that already include CGM and pump users, so applying a CGM aHR on top may count part of the effect twice. What the Swedish control series is matched on, whether the Ruiz decline is age-standardised, and which covariates Kim's aHR adjusts for (age and others, but not BMI, smoking, income or prior DKA/SH) have not been compared line by line here. | Not quantified; direction unclear | Open |
| **Control-rate assumption.** −1 %/yr (A) has no source; the Swedish controls fell about −4 %/yr over 2002–19 (4.11 → 2.23). With −4 %/yr (B) the 2026 MRR is ≈ 3.4 (2.9–4.0) instead of ≈ 2.7 (2.3–3.1), and the chained values at the midpoint become ≈ 1.3 / ≈ 1.5 instead of ≈ 1.0 / ≈ 1.2. | + about 0.3 | Calculated; both scenarios are in the range above |
| **Choice of aHR** (0.38 full cohort vs 0.44 age-matched). | ≈ 1.0 vs ≈ 1.2 | Calculated |
| **Share of CGM users in the reference group** (Korea 0–16 %). Using MRR_CGM = h · MRR_all / (1 − p(1 − h)) with p the CGM share of all T1D person-time: p = 16 % gives ≈ 1.14 / ≈ 1.31 instead of 1.03 / 1.19. | + about 0.1 | Calculated |

None of these is resolved by the published data; they are the reason Figure 1 shows only the 2026 range of the trend extrapolation and no CGM-subgroup value. A German cohort that observes CGM users and non-users (see `research_proposal_cgm_bu_gkv.md`) would address the first two directly. The Swedish-control and share calculations are the author's arithmetic, not published estimates.

Within-CGM-user paired analysis (each patient their own control, n=5,602, 1.9-yr pre/post windows): DKA hospitalisations −60.0%, severe-hypoglycaemia events −61.5%, CVD-related hospitalisations −50.0% (all p<0.001). A pre/post design removes between-person confounding but is not immune to time trends or regression to the mean.

An adherence dose-response suggests CGM **adherence** (not just possession) as an underwriting variable: high-adherence (≥70% days covered) DKA aHR **0.23** (0.18–0.30) vs. low-adherence 0.59 vs. non-users 1.0.

*Caveats: The Kim et al. 2026 aHRs are real-world estimates from a Korean cohort with relatively short median follow-up (1.6 yrs); propensity matching is index-year + age only (Cox-adjusted for the rest), so confounder control depends on the regression model rather than rich matching. The −2.1% to −5.8% multicountry range may not apply uniformly to Germany. Extrapolation does not account for COVID-era distortion (Holman/Barron 2020: T1D OR 3.51 for in-hospital COVID death). Calibration against German DPV or FDZ-linked data would tighten these projections.*

![Figure 3 — Absolute T1D vs. general-population mortality rates per 1,000 person-years. Sweden NDR T1D series declines 9.59 → 7.62 (Hallström 2002–04 → 2017–19, −21%); the general-population (matched-control) series declines 4.11 → 2.23 (−46%) over the same window — the control decline is the faster one, annotated on the plot, which is why the MRR rose (2.33 → 3.42) even as absolute T1D mortality fell. UK GPRD 1992–99 anchor and Norway 1973–82 dx point are shown. The 2026 extrapolation cone (−2.1% to −5.8% per year applied for 7.5 yrs) projects T1D to 4.81–6.49 per 1,000 PY; controls to 2.07. Generated by `plots/mortality_trajectory_plots.py`.](plots/output/fig3_mortality_rates.png)

**Figure 3.** Absolute mortality rates per 1,000 person-years and 2026 extrapolation. This panel is where the general-population mortality *trajectory* lives (fig1 is a ratio, so the general population there is definitionally the 1.0 line). The two declining series make the §4 mechanism visual: **the matched-control (general-population) rate fell faster (−46%) than T1D (−21%) over 2002–19, so the MRR *rose* despite T1D improving.** The 2026 projection depends on the assumption for the control rate: if controls fall −1 %/yr (A) the MRR closes from 3.4 (2017–19) to about 2.7, because T1D is assumed to decline faster than controls; if they fall −4 %/yr as the Swedish controls did over 2002–19 (B) it stays at about 3.4. The range 2.3–4.0 is illustrative. Multiplying by Kim 2026 aHR 0.38 (or 0.44) gives an illustrative CGM-using-subgroup MRR of ~0.9–1.7 (frames do not chain; not an observed value). **Caveat:** the "controls" plotted here are each study's *age/sex-matched* comparison group, **not** crude national-population mortality — the latter is age-structure-dominated and not comparable across cohorts or eras, so only within-registry comparisons (the same-NDR Sweden pair) carry the quantitative claim.

**Implication for tables**: the mortality data underlying current Risikoleben pricing are not public (§1.2, §5.2). If the well-controlled, CGM/AID-using T1D subgroup sits closer to general-population risk than the population-average T1D (as §3.2 suggests, though *general-population* and *standard* are different baselines — quantified in §3.2's note), a single average loading would not reflect it.

---

## 5. German Regulatory Context

### 5.1 G-BA / IQWiG evidence base

| Item | Date | Status |
|---|---|---|
| **IQWiG D12-01** (rtCGM benefit assessment) | 2015 | Hinweis of benefit; basis for G-BA Beschluss |
| **G-BA Beschluss 2623** (rtCGM coverage) | 16 Jun 2016 | In force from 7 Sep 2016; insulin-dependent diabetes; alarm function required |
| **HMV PG 30** "Hilfsmittel zum Glukosemanagement" | 1 Jun 2023 | Restructured; covers CGM and AID-relevant components |
| **AID systems** (Omnipod 5, Control-IQ, CamAPS FX) | from 2023 | Listed via HMV (PG 03 + PG 30); patients ≥7 yrs with insulin-dependent diabetes; **no separate G-BA Methodenbewertung** |
| **IQWiG V22-05** (DMP T1D guideline synopsis) | 6 Mar 2024 | No primary AID benefit assessment |
| **DGPAED standard-of-care declaration** (AID for pediatric T1D) | DDG Gesundheitsbericht 2025 | "AID-Pumpen sind der Therapiestandard für Kinder und Jugendliche mit Typ-1-Diabetes" — society-level (not HTA-level) endorsement |

**Key structural finding**: Germany has no standalone HTA decision endorsing AID. AID reimbursement runs via the Hilfsmittelverzeichnis component listing, with the 2016 rtCGM Beschluss as the regulatory floor. Compare NICE TA943 (UK, 2023) which gives AID a positive HTA appraisal. The **DGPAED standard-of-care declaration in DDG Gesundheitsbericht 2025** partially compensates at the professional-society level. For underwriting purposes, the international RCT evidence base (DCLP3, CamAPS FX) plus the DGPAED endorsement and 23% real-world German AID uptake provide a coherent evidence stack.

**Real-world rollout status** (2024 data; full detail in `evidence/cgm_uptake_global.md` and `evidence/aid_uptake_global.md`):
- CGM uptake among German T1D adults on insulin: **>80%** (DDG 2025 dt-report / DPV); pediatric T1D: **~96%**
- AID uptake among German T1D adults: **23%** (1.7% DIY-AID); pediatric: **~⅓ and rising** (DPV 06/2024)
- Pediatric/adult AID ratio is ~1.4–2.0× — converging fast as the pediatric cohort ages into adulthood
- Diabetologist-estimated AID indication: **86% of adult and 90% of pediatric T1D** would benefit (DDG 2025 p. 77)

### 5.2 DAV actuarial framework

No public DAV "Hinweis" or "Fachgrundsatz" specifically on diabetes underwriting. DAV publishes a general "Hinweis Risikobewertung" (27 Jan 2025) but no diabetes-specific Tabelle. Numerical rating method tables for diabetes are proprietary reinsurer IP.

**Note**: Public actuarial standards do not address CGM/AID-managed T1D, so a CGM-based score would be new relative to them.

### 5.3 German mortality data

| Indicator | Value | Year |
|---|---|---|
| Total diabetes deaths (E10–E14) | 25,558 | 2023 |
| ASR all diabetes | 25.4 / 100,000 | 2023 |
| ASR women trend 1998–2023 | 31.1 → 20.6 (significant decline) | — |
| ASR men trend 1998–2023 | No significant decline | — |
| Diabetes share of all German deaths | ~21% | Jacobs et al., 2017 |
| MRR age 30–34, women / men (all diabetes) | 6.76 / 6.87 | Schipf et al., PMC7789443 |
| T1D YLL share of T1D burden | 54.3% (death-driven, vs T2D where YLD dominates) | RKI BURDEN 2020 |
| **DKA** inpatient incidence T1D 18–30 | 4.03 / 100 py (2.5 all adults, CI 2.1–3.0) | DPV, Kalscheuer 2019 |
| DKA by HbA1c | 0.88 (<7%) vs 6.04 (≥9%) / 100 py | DPV, Kalscheuer 2019 |
| **SH incidence T1D 21–40 / 41–60** (pre-CGM) | **29.9 / 38.1** per 100 py | DPV, Schütt 2012 Table 1 |
| SH incidence T1D 61–80 (pre-CGM) | 40.3 / 100 patient-years | DPV, Schütt 2012 Table 1 |
| **Adults with T1D in Germany** | **~340,000** | DDG 2025 |
| **AID uptake adults with T1D** | **~23%** (1.7% DIY-AID) | DDG 2025 |
| Pediatric DKA at manifestation, deprived regions | 4.5% | DDG 2025 |
| Pediatric DKA at manifestation, better-off regions | 2.4% | DDG 2025 |

T1D-specific mortality is not separately published by Destatis (E10–E14 aggregated). DPV register is the closest German-specific source.

### 5.4 GDV market context

Total German life insurance: 80.3 million contracts; gross premiums EUR 94.6 bn (2024). Risikoleben-specific volumes not publicly disaggregated in indexed GDV statistics — Tables 32–34 of the full PDF "Die deutsche Lebensversicherung in Zahlen 2024" contain the granular split.

---

## 6. International Precedent

![Figure 4 — CGM and AID uptake by country, T1D adults, 2024. Grouped bars: blue = CGM, lime green = AID; gray triangle markers = pediatric T1D AID uptake. Sorted by CGM uptake descending. The 50% reference line marks the threshold above which a CGM-data-based underwriting product can request applicant sensor data without funding the device. Korea is the lowest-uptake outlier despite reimbursement since 2019. Generated by `plots/uptake_plots.py` from `evidence/cgm_uptake_global.md` and `evidence/aid_uptake_global.md`.](plots/output/fig4_country_snapshot_2024.png)

**Figure 4.** Latest country snapshot (2024). UK, Germany, Australia, Sweden, USA, Netherlands all sit at ≥75% adult T1D CGM uptake — the markets where CGM data would be available without funding the sensor. The pediatric-vs-adult AID gap (gray triangles vs. green bars) is widest in the UK (62% vs. 8%) and narrowest in Korea (both <2%, structural-payment-without-uptake counter-example).

![Figure 5 — Adoption trajectory 2010 → 2025. Top panel: CGM uptake among T1D adults; Bottom panel: AID uptake. Each country gets a distinct (color, marker) tuple: Germany blue circle, UK red square, USA green up-triangle, France ochre diamond, Sweden purple down-triangle, Netherlands orange pentagon, Australia teal plus, Japan gray X, Korea light gray star. Linestyles encode evidence strength: solid = registry-confirmed; dashed = best-estimate from manufacturer + registry trajectory; dotted = lowest-confidence single-source. Era shading: gray = pre-CGM-mass-adoption era (2010–2016); light blue = CGM era post-G-BA Beschluss 2623 (June 2016) + Medtronic 670G FDA approval (Sep 2016); light green = AID mass-rollout era post-HMV PG 30 / NICE TA943 (June 2023 / December 2023). Vertical guides at 2014 (Libre EU launch), 2016 (G-BA 2623 + 670G FDA), 2023 (HMV PG 30 + NICE TA943). Pre-2016 CGM anchors include the van den Boom 2019 DPV 3% German pediatric (2006) and US T1D Exchange 6–24% (2010–2016). **The 2016 G-BA guide is empirically supported, not merely contextual**: the DPV series moves 3% (2006) → 17% (2016) → 38% (2017), with the rise beginning in 2015 (nonadjunctive isCGM/rtCGM approvals 2014/2015, Libre EU launch late 2014) and near-doubling in 2017, the first full year after Beschluss 2623 took effect (7 Sep 2016). van den Boom et al. attribute the increase to both drivers explicitly. ⚠ **The DPV series counts any CGM use ≥1 day/year and is predominantly paediatric** (median age 17.9 y); adult 2017 values were CGM 15% (any use) and **8% at ≥100 days/year** — see `evidence/van_den_boom_2019_diabetescare_analysis.md` §3. Generated by `plots/uptake_plots.py`.](plots/output/fig5_uptake_trajectory.png)

**Figure 5.** Adoption trajectories 2010 → 2025. The four annotated milestones structure the timeline: 2014 (Libre EU launch enables flash-glucose access), 2016 (G-BA Beschluss 2623 reimburses rtCGM in Germany; Medtronic 670G FDA approval as the world's first commercial AID system), 2023 (HMV PG 30 in Germany + NICE TA943 in the UK formalise AID reimbursement). The UK CGM curve (red, top) is among the fastest national rollouts reported (4% in 2017 → ~95% eligible/using by early 2024; the 95% is an eligibility ceiling, not days-of-coverage; the 2022 update of NICE NG17 is one candidate driver, causal attribution not established). Germany's CGM trajectory passed the regulatory floor in 2016 at ~12% adult uptake and has plateaued near 80% by 2024. **Netherlands tracks Germany closely on CGM (~75% by 2024) and is among the strongest EU AID growers (~25% adult AID by 2024)** — relevant because NL has historically led EU per-capita pump adoption. NL's DIY-AID share is informally substantial but, unlike the German DDG 2025 figure of 1.7%, is not registry-confirmed. Korea (light gray dotted) shows the divergence between reimbursement coverage (NHIS 2019) and actual adoption — flat at ~11% (NHIS 2019–22: 10.7% continuous use). The AID panel (bottom) shows that AID was essentially nonexistent before the 2016 670G FDA approval; mass-market growth begins ~2020 and accelerates post-2023 — the active-rollout era.

![Figure 6 — CGM and AID absolute usership by country, T1D adults, 2024. Same 10 countries as Fig 4, sorted by absolute CGM-using count. Bars: blue = CGM users (in thousands of T1D adults), lime green = AID users; horizontal black tick marks total T1D adult population per country. Y-axis is log scale to span the 4-decade range from Korea (~6k CGM users) to USA (~1.4M). Numerical labels on each bar give absolute counts. Generated by `plots/uptake_plots.py`.](plots/output/fig6_country_snapshot_absolute_2024.png)

**Figure 6.** Absolute T1D adult CGM and AID usership by country, 2024. The relative ranking (Fig 4) differs from the absolute one: the **USA dominates absolutely with ~1.4M CGM users and ~630k AID users** — a function of the ~1.8M T1D adult population — while Germany's *relative* adult AID uptake (23%) is mid-field, below the USA (35%) and Sweden (38%) and above the UK (8%). Germany is third on absolute CGM users (~272k), behind the USA and the UK (~380k). Netherlands sits in the middle of the absolute pack (~56k CGM users, ~19k AID users) — small population (~75k T1D adults) but high uptake percentages. Korea has only ~6k CGM users and ~0.2k AID users despite the structural reimbursement — the absolute number of CGM users there is small.

![Figure 7 — Absolute CGM and AID usership trajectories 2010 → 2025, T1D adults. Two stacked panels: top = CGM users (in thousands), bottom = AID users (in thousands). Y-axis log scale to span 4 orders of magnitude. Same per-country (color, marker) tuples as Fig 5; era shading and milestone guides identical. T1D adult populations held flat at 2024 values for the trajectory (population growth ~2–3%/yr is dwarfed by % uptake growth). Generated by `plots/uptake_plots.py`.](plots/output/fig7_uptake_trajectory_absolute.png)

**Figure 7.** Absolute usership trajectories 2010 → 2025. The USA dominates both panels by population effect — by 2024 the US has ~1.4M CGM users and ~630k AID users in absolute terms. Germany reached ~272k CGM users (2024) and ~78k AID users — second after the UK among the countries shown on absolute CGM users. Korea trajectories sit ~2 decades below the German line throughout. The AID panel makes the post-2016 take-off visible across multiple orders of magnitude — a hockey-stick that the relative-percentage view (Fig 5) compresses.

![Figure 8 — DIY-AID (open-source automated insulin delivery: OpenAPS, Loop, AndroidAPS) defensible data points as of May 2026. Solid horizontal bars show the only two registry-grade or community-survey data points: the global OpenAPS self-report total of 3,262+ users (March 2024) and the German DDG 2025 / dt-report 2024 figure of 1.7% of T1D adults (≈5,780 users). The Lakshman 2023 multinational survey is shown for scale (n=383 across 29 countries — a research sample, not a population estimate). Australia, Netherlands, UK, USA, France are explicitly labeled "no published per-capita figure" because community-knowledge claims about DIY prevalence in those markets do not have registry-grade backing. Generated by `plots/uptake_plots.py`.](plots/output/fig8_diy_aid_undercount.png)

**Figure 8.** DIY-AID known data points and the systematic-undercount problem. The German registry-confirmed figure (5,780 users) **alone exceeds the global OpenAPS self-report floor (3,262) by ~78%**, implying that the global DIY-AID population is systematically undercounted — many DIY users do not opt into the OpenAPS self-report form. Implication: until more national registries publish DIY-AID figures, a CRS-type model could only treat DIY-AID as a binary flag (CGM-data-paired with non-commercial-AID algorithm) and not attempt fine-grained DIY-prevalence stratification. The German DDG figure remains the most defensible national anchor.

### 6.1 Germany — Allianz-Diabetikertarif is the existing precedent

A specialised Risikoleben product for diabetics already exists in the German market:

**Allianz-Diabetikertarif** — Allianz *Risikolebensversicherung für Menschen mit Diabetes*; technical: Tarif LD0U; `allianz.de/vorsorge/risikolebensversicherung/diabetiker/`

| Feature | Allianz-Diabetikertarif | What CGM/AID adds |
|---|---|---|
| Eligibility | All diabetes types (T1D, T2D, prediabetes); entry age ≤74 | No change |
| Risk stratifier | **HbA1c at inception** — six bands (white <7% / green 7–7.99% / yellow / orange / red / violet ≥11%) | TIR / TBR / CV / AID flag — captures variability and acute-event risk that single-point HbA1c misses |
| Required documentation | Lab result or physician certification, ≤3 months old | Add CGM sensor report (14–90 day window); AID device report |
| Disease duration | Adjustment factor at inception | No change |
| Sample premium | Age 30, €100k, 30y, HbA1c 6.8%, dx 10y → €16.07/mo (**non-smoker Zahlbeitrag**) | Subgroup discount potential for a CGM-confirmed Green band — ⚠ **magnitude not yet established**, see note below |
| Annual recalibration | *Beitragssenkungsoption* — annual HbA1c resubmission (value ≤3 months old, voluntary), up to ~7.5% reduction/year; **bidirectional, capped at the anfänglicher Zahlbeitrag**; non-reporting is itself an upward trigger | CGM-derived metrics enable a faster recalibration cadence — ⚠ **the direction and cap of that adjustment are an open product-design decision**, and they govern both the carrier value and the legal exposure ([`knowledge/regulatory/crs_liability_and_ratchet_design.md`](knowledge/regulatory/crs_liability_and_ratchet_design.md) §3) |
| Reinsurer | Not disclosed | — |

**Implication**: the product shows that a diabetes-specific, HbA1c-banded Risikoleben tariff is offered in the German market. This dossier did not examine whether actuarial-society or industry objections were raised against it. The remaining question is one of **biomarker resolution**: whether CGM-based metrics add information on top of an HbA1c band.

✅ **The diabetes loading is measured, not inferred.** Four matched Allianz quote pairs (n=4; one tool, one day; HbA1c band not recorded) — the standard product and the Diabetestarif for the same age, sum and term, same day — give a loading of **1.92× to 2.84×** depending on diabetes duration, with implied hazard ratios of **0.89–1.33** vs the general population. The ratio cancels the base table, expense loading, surplus mechanics and mortality trend, so none of those has to be assumed. Individual prices are not reproduced.

**Two consequences:**

1. **The market appears priced roughly where the epidemiology says it should be**: the measured 1.92×–2.84× (vs Allianz's standard product) brackets the ≈2.10× re-based anchor (§3.2's note). The evidence does not indicate that the market is overpriced.
2. **The open question is the spread inside the band** — and it rests on **one unanswered question**. Allianz prices on HbA1c band × duration; both gradients are now quantified (duration **+14%** 5→10 y, **≈+25%** 10→20 y; attained age **−6% per decade**). ⚠ **The duration term does invert for acute risk, but the effect is small** — duration moves DKA ~1.25× against HbA1c's 6.9×, and acute causes are only ~20–30% of LE loss under 50. **The CRS's real claim is narrower**: does glycaemic *variability* rank risk **within** a good HbA1c/GMI band? If yes, no HbA1c-only tariff can replicate it at any cadence, because a mean averages the second axis away. If no, an HbA1c-only band would suffice. Nearest evidence is Cai 2025 (within HbA1c<7%, TITR<17% vs ≥55% → mortality HR 2.16) — **but T2D**. The test is specified in [`research_proposal_cgm_bu_gkv.md`](research_proposal_cgm_bu_gkv.md) §"Adjacent re-analysis", and **a null result would remove the rationale for a variability-based second axis**.

Full derivation, the unisex validation of the denominator and three live caveats (HbA1c band was not recorded): [`knowledge/actuarial/allianz_tarif_ld0u.md`](knowledge/actuarial/allianz_tarif_ld0u.md) and [`knowledge/actuarial/hr_to_premium_bridge.md`](knowledge/actuarial/hr_to_premium_bridge.md) §6.

Other German insurers are understood to underwrite T1D Risikoleben case-by-case with surcharges; this dossier did not systematically review other insurers' offers `[unverified]`.

### 6.2 United Kingdom — rapid CGM/AID rollout

**NICE TA943 (December 2023)** recommended NHS funding of HCL systems for eligible T1D adults and pediatric patients; implementation began 1 April 2024 under NHS England's 5-year strategy. Reported CGM and AID adoption has been rapid:
- **CGM uptake T1D adults: ~4% (2017) → ~95% (early 2024)** (Pediatric Research 2024 review; the 95% is an eligibility ceiling; NICE NG17 was updated Aug 2022) — a rapid national rollout
- **Pediatric AID: 36% (2023–24) → 62% (April 2024–March 2025)** per NPDA — adding ~20,000 pediatric/young-adult HCL users in twelve months
- **Adult AID** still in single digits (NHS England funds only 30% of *eligible* adults over 5y from April 2024) — large adult-pediatric gap (~7–12×, wide)

UK life insurers are understood to underwrite T1D term life case-by-case using HbA1c trajectory and complications status, largely via specialist brokers `[unverified; no source on file for UK loadings]`. The UK is a useful case study of how underwriting might change when CGM/AID rollout accelerates.

### 6.3 France, Sweden, Netherlands — mature reimbursement, registry-quality data

- **France** was the first EU country to nationally reimburse a hybrid closed-loop system (Diabeloop DBLG1, **28 September 2021**); 780G, Control-IQ, Omnipod 5, and Ypsomed/CamAPS FX followed. Adult T1D AID estimated 15–25% (2024); CGM 60–80%
- **Sweden** has the gold-standard NDR (>95% T1D coverage). Adult T1D AID approx. 30–45% in 2024 (Ståhl 2026 cohort cut, 52,570 adults); pediatric ~50–70%. Pediatric CGM ~80% (2022)
- **Netherlands** hosts one of the largest per-capita DIY-AID communities in Europe; adult AID estimated 20–30%

### 6.4 Korea — the reimbursement-without-uptake counter-example

Korea has had nationally reimbursed CGM since 2019 yet only **10.7% of T1D adults use CGM continuously** (Kim DMJ 2025; n=56,908). AID use is **0.4%** (NHIS 2019–22, Kim DMJ 2025; the source counts sensor-augmented pump and AID together). The age and income gradients are sharper than anywhere else: <19y CGM 37.0% vs. ≥60y 3.9%; high-income 42.5% vs. low-income 22.5%.

**Implication**: Reimbursement is necessary but not sufficient for high CGM/AID uptake — cultural, age, and equity factors matter. Germany's 80%+ CGM uptake followed the 2016 G-BA Beschluss (the DPV authors name both device approvals and statutory coverage as drivers). A CGM-data-based approach is only practicable where uptake is high (here: DE, UK, FR, SE, NL, AU). See `evidence/cgm_uptake_global.md` and `evidence/aid_uptake_global.md` for full country-by-country data.

### 6.5 Reinsurers

Reinsurer impaired-life rating manuals are proprietary and not publicly available. The only public reinsurer position on CGM-metric rating found for this dossier is RGA's 2021 article (§3.2). Whether other reinsurers hold internal CGM evidence is not known. The reinsurer of the Allianz-Diabetikertarif is not publicly disclosed. Open question for reinsurers: a pool-level observed-to-expected (O/E) analysis on underwritten lives with diabetes would test assumption A3 directly (see [`knowledge/actuarial/reinsurer_methodologies.md`](knowledge/actuarial/reinsurer_methodologies.md) §"The three data asks").

---

## 7. Implications for Pricing

### 7.1 What the evidence implies for pricing

The evidence does not support "build a product where none exists"; it points to **raising the biomarker resolution of an existing product class** — and only to the extent that the open questions in §6.1 and §8 resolve favourably:

1. **Identification**: T1D patients with CGM/AID data meeting CRS Green/Amber thresholds — the subgroup that an HbA1c-only band cannot distinguish from a higher-risk subgroup with the same point HbA1c but worse TIR/TBR/CV (to be tested, §6.1)
2. **Score form**: a composite score rather than raw data; including an AID status flag — anchored by Kim 2026 within-CGM-user GMI/CV stratification (mortality aHR 1.82 suboptimal vs. better-managed; observational)
3. **Monitoring**: CGM-data flow would permit recalibration more often than the annual HbA1c resubmission of the *Beitragssenkungsoption*; whether that is desirable depends on the recalibration design (§7.2)

**Relation to the Allianz-Diabetikertarif**: the same actuarial logic applied to a richer biomarker set could, if the within-band variability question (§6.1) is answered positively, separate a lower-risk subgroup within what an HbA1c band treats as "white" or "green". Whether it does is unmeasured.

### 7.2 Open design questions

- Who computes the score (insurer, reinsurer, or a third party) and whether raw data or only a score leaves the applicant.
- Direction and cap of any recalibration (ratchet vs capped corridor): governs carrier value and legal exposure — [`knowledge/regulatory/crs_liability_and_ratchet_design.md`](knowledge/regulatory/crs_liability_and_ratchet_design.md) §3.
- Band thresholds and loadings: calibration against actuarial tables and reinsurer modelling ([`knowledge/actuarial/crs_calibration.md`](knowledge/actuarial/crs_calibration.md)).

### 7.3 Legal framework

Risikolebensversicherung is understood to have simpler health-questionnaire requirements than BU (not legally verified). Same DSGVO Art. 9(2)(a) / §213 VVG / §20(2) AGG architecture as the BU brief; the following is the author's reading, **not legal advice and not verified by counsel**. ⚠ **§20(2) AGG no longer covers *Geschlecht*** — the Unisex reform removed it, leaving Religion, **Behinderung**, Alter and sexuelle Identität. The limb this dossier relies on is *Behinderung*, which Test-Achats left intact; it is the AGG concept, not the SGB IX / GdB determination. Detail: [`knowledge/actuarial/unisex_tarifierung.md`](knowledge/actuarial/unisex_tarifierung.md) §3. In the author's reading, a CRS score would be treated as health data, comparable to an HbA1c questionnaire entry; this has not been verified.

### 7.4 Research backing

The retrospective cohort study described in the BU brief (FDZ Gesundheit + DRV linkage) could extend to mortality outcomes — Krankenkassen claims include death dates, and FDZ data permit mortality follow-up. A parallel-track or combined disability + mortality outcome analysis may be feasible without significant additional methodology (not verified with the data holders).

---

## 8. Open Work

Open work for anyone who wants to take this up (no owners or dates):

- **Pool-level O/E** from a reinsurer on underwritten lives with diabetes, to test assumption A3 ([`knowledge/actuarial/hr_to_premium_bridge.md`](knowledge/actuarial/hr_to_premium_bridge.md#a3)); the three counterparty-agnostic data asks are in [`knowledge/actuarial/reinsurer_methodologies.md`](knowledge/actuarial/reinsurer_methodologies.md) §"The three data asks".
- **Two quotes identical but for HbA1c band**, to separate the Allianz tariff's two rating axes (§6.1).
- **Within-band variability test**: does glycaemic variability rank mortality risk within a good HbA1c/GMI band in T1D? Specified in [`research_proposal_cgm_bu_gkv.md`](research_proposal_cgm_bu_gkv.md) §"Adjacent re-analysis".
- **CRS calibration** of TIR/TBR/CV/HbA1c band thresholds to the mortality anchors ([`knowledge/actuarial/crs_calibration.md`](knowledge/actuarial/crs_calibration.md); HR→premium chain and assumption register in [`knowledge/actuarial/hr_to_premium_bridge.md`](knowledge/actuarial/hr_to_premium_bridge.md)).
- **Mortality outcomes in linked claims data** (FDZ + DRV; parallel to the BU study, §7.4).
- **Verify remaining evidence**: ATTD 2023 quantitative thresholds; the older "dead in bed <40" review's primary source. Running ledger: [`evidence/verification_log.md`](evidence/verification_log.md).

---

## Appendix: Key Data Sources

*For the exact numerator/denominator population of every HR / aHR / SMR / OR cited in this brief (e.g. Kim's CGM-user-vs-non-user 0.44 vs within-user-suboptimal 1.82 vs Wei's vs-general-population gradient — three different baselines), see the disambiguation table `evidence/ratio_reference.md`.*

| Source | What it provides |
|---|---|
| Lind et al., NEJM 2014 (Swedish NDR, N=33,915) | T1D mortality HR 2.36 (HbA1c ≤6.9%) → 8.51 (HbA1c ≥9.7%); CV HR 2.92 → 10.46 |
| **Hallström et al., Lancet Reg Health Eur 2022** (Swedish NDR, N=45,575; PMC9309414; full text consulted) | T1D 7.62 vs controls 2.23 per 1,000 PY in 2017–19 (MRR 3.4); AMI 3.30 vs 0.66, CV mortality 1.56 vs 0.27 per 1,000 PY; ≥45 y no-cardiorenal T1D all-cause mortality **5.55 (4.51–6.60) < controls 7.08 (6.75–7.40)**; HbA1c <7.5% + no cardiorenal complications → no AMI excess |
| **Wei et al., Eur Heart J 2025** (Swedish NDR adult-onset, N=10,184; median FU 10.2 y; DOI 10.1093/eurheartj/ehaf304; PMID 40364641; Open Access) | All-cause HR 1.71 (1.60–1.84); MACE HR 1.30 (1.17–1.45) vs. controls. **Zero-risk-factor T1D subgroup → no excess mortality vs. general population**; dose-response HR 1.41/1.90/2.86 across 1/2/≥3 factors. PAR% mortality: smoking 10.7%, HbA1c 10.4%; PAR% MACE: overweight/obesity 19.8%, HbA1c 8.8%, smoking 8.4%. T1D-vs-T2D DKA-mortality HR 7.04 (4.54–10.9). Adult-onset cohort = BU/Risikoleben demographic. Full text consulted (not redistributed); analysis at evidence/wei_2025_ehj_analysis.md. |
| **O'Reilly et al., Diabetologia 2020** (Scotland T1D <50y, N=27,935) | SMR 3.42; women 20–29y SMR 8.34; 22% of <50y deaths are DKA/coma |
| Livingstone et al., JAMA 2015 (Scotland, N=24,691) | LE loss men 11.1y / women 12.9y at age 20; DKA share of <50y LE loss 29.4% / 21.7% |
| **Höhn et al., PLOS ONE 2022** (Scotland T1D ≥50y) | LE at 50: men 22.2y, women 25.1y; gain ~0.3y / ~1.9y vs Livingstone 2008–10 |
| Lind et al. (GOLD), JAMA 2017 (N=161) | CGM vs SMBG: HbA1c −0.43pp; SH events 1 vs 5 (~80% reduction) |
| Brown et al. (DCLP3 / Control-IQ), NEJM 2019 (N=168) | AID vs SAP: TIR +11pp (71% vs 59%); HbA1c −0.33pp; zero SH events |
| **DCCT/EDIC, Diabetes Care 2016** (N=1,441; 27y follow-up; DOI 10.2337/dc15-2399; PMID 27411699) | Intensive SMR **0.88 (0.67–1.16)** vs Conventional **1.31 (1.05–1.65)**; RMR conventional-vs-intensive 1.49 (P=0.028) — randomised-allocation demonstration that the gap closes with control. HbA1c gradient: **74% higher mortality per 1% HbA1c** (P<0.0001), flat <9% / exponential >9%; SMR age-independent (P=0.42). Full text consulted (not redistributed); analysis at `evidence/dcct_edic_2016_diabetescare_analysis.md`. |
| Huxley/Petrie et al., Diabetologia 2016 (Sweden) | LE at age 20 men 49.7y (2007–11); ~2y improvement vs 2002–06 |
| Cai et al., Diabetes Obes Metab 2025 (**T2D cohort**; N=6,061, 10.9y) | TITR −10% → all-cause HR 1.04 (1.01–1.06); CV HR 1.04 (1.00–1.08) |
| **Kim JY, Kim S, Kim JH., *Diabetologia* 2026** (DOI 10.1007/s00125-026-06709-2; PMID 41865177; Open Access) — Korea NHIS T1D adults on intensive insulin (N=17,018; 8,509 CGM users + 8,509 index-year+age-matched non-users; 27,427 PY; median FU 1.6 y) | **All-cause mortality aHR 0.38 (0.32–0.46)** full population; **aHR 0.44 (0.34–0.57) in age-matched (47–90 y) sensitivity** (the more conservative figure). DKA aHR 0.40 (0.33–0.48); ESKD 0.43 (0.32–0.56); **CVD 0.28 (0.23–0.33)**; SH 0.92 (n.s. between groups but −61.5% within users post-initiation). Within CGM users (paired pre/post, n=5,602): DKA −60%, SH −61.5%, CVD-hosp −50%. Adherence dose-response: ≥70% DKA aHR 0.23 vs <70% 0.59. Suboptimal glycaemic management within users (GMI ≥7% AND CV ≥36%) → all-cause mortality aHR 1.82 (1.16–2.86) vs better-managed. Full text consulted (not redistributed); analysis at evidence/kim_2026_diabetologia_analysis.md. Observational; comparator is non-users, not the general population. |
| Kim JY, Kim S, Kim JH., *Diabetes Metab J* 2025 (DOI 10.4093/dmj.2024.0804; PMID 40289448) — Korea NHIS CGM utilization companion (N=56,908; 10,822 ever-CGM; 6,073 continuous) | Continuous CGM rate by age: <19y 37.0%; 19–39y 15.8%; 40–59y 10.7%; ≥60y 3.9% (p<0.001). Within CGM users: HbA1c 8.7→7.2% at 24mo; CV 36.6→34.1%. Sibling paper — explains the *mechanism* behind the 2026 mortality cohort. |
| Tu/Secrest et al. 2011 (childhood-onset T1D registries) | Dead-in-bed: 2.8% of deaths; 16.7 per 100,000 py |
| **Pre-2014 historical anchors** (Pittsburgh EDC, Allegheny, Norway, Finland, EURODIAB) | Long-run trajectory: 1965–69 dx SMR 9.3 → 1985–89 dx SMR 1.9; LE at birth +15y between 1950–64 and 1965–80 dx eras |
| **Ruiz et al., Diabetologia 2022;65:964–972** (six population-based cohorts, N=179,514; PMC9076725) | T1D mortality 2–5× general population; declining −2.1% to −5.8% per year, 2000–2016 — basis for 2026 extrapolation |
| **Ogle et al., IDF Atlas T1D Index v3.0, 2025** | 174,000 premature T1D deaths/year globally; LE at age 10 with T1D varies 6–66y by country |
| Holman/Barron et al., Lancet D&E 2020 | T1D OR 3.51 for in-hospital COVID death (England NHS, ~61M) |
| ATTD consensus 2019 (Battelino et al.) | TIR ≥70%, TBR <70 mg/dL <4%, <54 mg/dL <1% — outcome thresholds |
| Rengachary D, Garfield L — RGA, *Continuous Glucose Monitoring: Insurance Implications* (Dec 2021); `rgare.com/knowledge-center/article/continuous-glucose-monitoring-insurance-implications` | Reinsurer underwriting position: CGM metrics (TIR/TIH/GMI/CV) may adjust base ratings; TIR >80% could merit a **crediting adjustment**; HbA1c still advised pending long-term CGM-to-mortality data (gap now partly closed by Kim 2026). T1D + T2D on insulin. The most direct reinsurer precedent for CGM-metric-based rating. |
| CDC MMWR 2018 | DKA in-hospital case-fatality 1.1% (2000) → 0.4% (2014) |
| CamAPS FX real-world (Ware et al. 2023) | TIR 72.6% in unselected real-world AID users |
| **G-BA Beschluss 2623** (16 Jun 2016) | rtCGM coverage mandate; basis for HMV CGM listing |
| **GKV-SV HMV PG 30** (1 Jun 2023) | AID component reimbursement pathway (no standalone G-BA decision) |
| RKI / Destatis 2023 | All-diabetes deaths 25,558; ASR 25.4/100k; men trend flat |
| Schipf et al. (PMC7789443) | German MRR diabetes age 30–34: 6.76 (women) / 6.87 (men) |
| DPV register (van den Boom, Karges, … Holl, *Diabetes Care* 2019;42:2050–2056) | Share of patients with ≥1 SH per year 13.3% → 6.0% (1995–2017); HbA1c >9% share 27.6% → 16.6%; CGM uptake 3% → 38%. n=96,547, median age 17.9 y |
| DPV register (Schütt et al., *Diabet Med* 2012;29:e176–e179) | SH incidence per 100 py by band (Table 1): ≤20 y **21.8** · **21–40 y 29.9** · **41–60 y 38.1** · 61–80 y **40.3** · >80 y 37.8. n=64,609, Sept 2010, pre-CGM. Full text consulted. A pooled ≤60 figure of 24.3 exists but is 74.8% children |
| DPV register (Kalscheuer et al., *Diabetes Care* 2019;42:e34–e36) | **DKA** inpatient incidence 2.5/100 py (adults); 4.03/100 py (age 18–30) |
| Pratley et al. (WISDM), *JAMA* 2020;323:2397–2406 | RCT, T1D ≥60 y: SH 1.9 (CGM) vs 22.4 (BGM) /100 py; difference −20.4 (−34.6 to −6.3), P=.02 |
| RKI BURDEN 2020 | T1D YLL 54.3% of T1D burden — death-driven |
| GDV Lebensversicherung 2024 | 80.3M contracts; EUR 94.6bn premiums |
| **Allianz-Diabetikertarif** — Allianz *Risikolebensversicherung für Menschen mit Diabetes*; technical: Tarif LD0U; `allianz.de/vorsorge/risikolebensversicherung/diabetiker/` | Specialised German diabetes Risikoleben product. All diabetes types incl. T1D; entry age ≤74; HbA1c 6-band stratification at inception (white <7% / green / yellow / orange / red / violet ≥11%) plus diabetes duration; annual *Beitragssenkungsoption* (HbA1c-based, up to ~7.5%/yr, **bidirectional within a corridor capped at the anfänglicher Zahlbeitrag** — see `knowledge/actuarial/allianz_tarif_ld0u.md`). Sample €16.07/mo for age 30, €100k, 30y, HbA1c 6.8%, dx 10y. CGM/TIR/TBR/CV/AID **not** in underwriting → biomarker-resolution gap that a CGM-based score could address. |
| **DDG Gesundheitsbericht 2025** | German T1D adult population 340,000; AID uptake 23%; the T1D LE gap at age 25 it prints (−8.1y men / −8.2y women) is a **Danish** figure (its ref [28], Carstensen 2021 — §4.1b); DGPAED declares AID standard of care for pediatric T1D |
| `evidence/cgm_uptake_global.md` (compiled May 2026) | Country-by-country CGM uptake reference: Germany >80% adult / ~96% pediatric; UK ~95% (post-NICE NG17); USA T1DX ~77%; Korea NHIS 10.7% continuous; Japan ~48%; Australia post-2022 universal subsidy; MENA negligible. Trajectory tables, equity gradients, manufacturer/registry source split. |
| `evidence/aid_uptake_global.md` (compiled May 2026) | Sibling country-by-country AID uptake reference: Germany 23% adult / ~⅓ pediatric (1.7% DIY); UK pediatric NPDA 36→62% in 12 months; France first EU national reimbursement (DBLG1, 28 Sep 2021); Korea 0.4%; year-by-year adoption timeline 2016–2026; pediatric-vs-adult split by country. |

*Items requiring verification*: ATTD 2023 specific quantitative thresholds; older "dead in bed under 40" review primary source. *Resolved facts that are easy to misread*: the NEJM 2017 HbA1c-band HR table sometimes attributed to Rawshani is Lind 2014's (NEJMoa1608664 is a temporal-trends paper; the companion Rawshani et al. *Circulation* 2017, PMC5400410, gives risk-factor-count strata, 0 factors → all-cause HR 1.31 NS … 5 → 7.33, corroborating Wei 2025); the −8.1/−8.2y age-25 LE figure in DDG Gesundheitsbericht 2025 ref [28] is **Danish** (Carstensen et al., BMJ Open Diab Res Care 2021, PMC7929801; see `knowledge/mortality/german_t1d_le.md`); the TITR/microvascular paper is De Meulemeester et al., Diabetologia 2024;67(8):1527–1535 (PMID 38787436; De Block C is the 4th co-author); Patsoukaki V et al., Lancet Diabetes Endocrinol 2025;13(10):848–862 (PMID 40876474) — headline HRs confirmed (>60y all-cause 0.89 [0.84–0.95]; prior-CVD 0.71 [0.66–0.77]; duration-adjustment flip 0.89→1.47), version of record paywalled, cite DOI; Bebu 2023 (DCCT/EDIC complication→death adj. HRs: eGFR<60 3.40, amputation 2.97 [CI 1.70–5.22], CVD 1.95; retinopathy not independently significant; `evidence/bebu_2023_diabetescare_analysis.md`). Kim 2026, Wei 2025 and the other load-bearing papers: full text consulted (not redistributed). Running ledger: [`evidence/verification_log.md`](evidence/verification_log.md).

---

*Diabsurance — Dr. Bernd Reinhold — bernd.reinhold@diabsurance.de — diabsurance.de*
