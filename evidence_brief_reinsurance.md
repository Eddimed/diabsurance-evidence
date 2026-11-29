# Evidence Brief: CGM-Based Risk Stratification for Type 1 Diabetes in BU Underwriting

**Author**: Dr. Bernd Reinhold (diabsurance.de)  
**Audience**: BU insurers, reinsurers, DAV-affiliated actuaries  
**Version**: Working draft v1.0, 2026-11-29  
**Status**: The CRS project is paused (no insurer partner); this material is published for others to take up. Figures marked `[unverified]` or "author's reading" have not been checked against primary sources or legal opinion.

---

## Executive Summary

People with Type 1 diabetes (T1D) in Germany are frequently declined or charged substantial premium surcharges for private BU insurance (the size of typical surcharges is not published in a source this brief could cite; see §1.1). Pricing of this kind is understood to rest on tables derived from undifferentiated diabetes populations that predate widespread continuous glucose monitoring (CGM) and do not distinguish by glycemic control quality `[unverified — insurer tariff bases are not public]`.

The evidence shows that occupational disability risk in diabetes varies by a factor of 3–4× depending on comorbidity load, and that **the diabetes-attributable part of that load — the circulatory and microvascular pathways — is glycemically driven**, with randomised DCCT/EDIC evidence behind it. Well-controlled T1D without complications — the population the CRS is designed to identify — sits **near the bottom of that range, not at standard**.

⚠ **Be precise about how near.** On Ervasti's own figures the comorbidity-free diabetic runs at **9.5 vs 5.8** per 1,000 person-years, i.e. **≈1.64× the diabetes-free population**, and Ervasti's fully-adjusted HR of **1.63** — after adjusting for comorbidity — confirms the residual is not explained away. Both figures come from the same Ervasti cohort (a mainly T2D Swedish register without glycemic data), so they are two views of one dataset, not independent confirmation of ~1.6×. Furthermore "standard" in an insurer's mouth means its **insured-lives** class, which is better again than the general population (see §3's note). **The proposition is the spread the market currently ignores, not parity — and it is the diabetes-attributable slice of that spread, not the whole 4×** (§2.3).

A BU product for people with diabetes exists (myLife Diabetes-BU; SCOR is named as reinsurer on the product page; reported acceptance range HbA1c 4.5–7.5% without complications, per the insurer's product information) but is reported to be very expensive. The gap addressed here is better premium surcharges that reflect CGM and automated insulin delivery (AID) progress, together with a scalable, data-driven way to identify and verify the lower-risk subgroup at point of application.

The CGM Risk Score (CRS) is a proposed answer to this gap: a composite index derived from CGM time-series data — Time in Tight Range (TITR), coefficient of variation (CV), HbA1c variability — that quantifies glycemic control quality and maps it to risk bands. In the design, the insurer receives a score, not raw health data, and the applicant retains control of the raw data (legal aspects: §5.3, author's reading).

This brief sets out the evidence base, the actuarial implications, and the open work.

---

## 1. The Underwriting Problem

### 1.1 Market failure in T1D BU access

For people with T1D, access to private BU cover in Germany is restricted:

- **Premium surcharges and risk loadings** are applied by BU insurers; no published source for typical sizes was located (surcharges of 150–200% are commonly quoted in practice, `[unverified]` here; this is practice experience of the author and could be investigated more systematically)
- **Outright rejection** is common according to the author's practice experience, particularly for T1D diagnosed in childhood or with any complications `[unverified]`; this could also be investigated more systematically
- A diabetes-specific BU product exists (myLife Diabetes-BU, available since April 2020 according to Stiftung Warentest) but is reported to be very expensive; the open question is surcharges that reflect CGM/AID progress
- An estimated **~340,000 adults with T1D** in Germany plus ~37,000 children and adolescents (DDG Gesundheitsbericht 2025), of whom a substantial working-age majority is potentially insurable

### 1.2 The legal basis and its limits

§20(2) AGG permits differential pricing where it rests on *"anerkannten Prinzipien risikoadäquater Kalkulation"* — recognised principles of risk-adequate calculation, in particular an actuarially determined risk assessment drawing on statistical data. Current surcharges are understood to rely on population-level diabetes statistics that (`[unverified]` — tariff bases are not public):

- Do not distinguish T1D from T2D
- Do not stratify by glycemic control quality (HbA1c, CGM metrics)
- Predate widespread CGM use (post-2016)
- Are not derived from German BU claims data specifically

⚠ **Name the ground, because §20(2) does not cover all of them.** Since the Unisex reform the provision permits differential insurance treatment only for **Religion, Behinderung, Alter and sexuelle Identität** — *Geschlecht* was removed following ECJ Test-Achats (C-236/09). **The limb this argument runs on is `Behinderung`, and Test-Achats left it intact.** Note also that this is the **AGG** disability concept, not the **SGB IX / GdB** determination — the two are separate substrates and the *Versorgungsamt* has no role here. Detail: [`knowledge/actuarial/unisex_tarifierung.md`](knowledge/actuarial/unisex_tarifierung.md) §3.

As CGM-stratified evidence accumulates, the actuarial justification for blanket T1D surcharges may become harder to sustain; this is the author's reading, not a legal opinion.

---

## 2. The Evidence Chain

The pathway from CGM use to BU risk can be described as three links. Links 1 and 2 have randomised or strong observational support; Link 3 rests on indirect, mostly T2D-predominant evidence and is the open question.

```
Link 1: CGM use → better glycemic control + fewer hypoglycemic episodes
Link 2: Better control → fewer complications → lower functional impairment
Link 3: Lower functional impairment → fewer BU claims  [no direct CGM-era study]
```

![Figure 11 — Risk scales with accumulated burden, on both the mortality and disability sides. Left: adult-onset T1D all-cause mortality HR by modifiable-risk-factor count (Wei 2025: 1.0 / 1.41 / 1.90 / 2.86 for 0 / 1 / 2 / ≥3). Right: diabetes disability-pension incidence multiplier by comorbidity count (Ervasti 2016: 1.0× / 2.29× / 3.84× for 0 / 1 / ≥2). Two different outcomes and populations shown as parallel panels — the parallel is the shape (a monotone rise from the zero-burden baseline), not a shared axis. Generated by `plots/bu_disability_plots.py`.](plots/output/fig11_burden_gradient_parallel.png)

**Figure 11.** The burden-graded shape is the same on the mortality and disability sides: at zero accumulated burden the risk sits lowest, and it rises monotonically as risk factors / comorbidities accumulate. This is the structure that motivates a graded score rather than a binary diabetes flag.

### 2.1 Link 1: CGM improves glycemic control (evidence: strong, randomised trials and HTA review)

The G-BA's 2016 decision to fund rtCGM for insulin-dependent diabetics drew on the IQWiG evidence review D12-01 (2015): 15 RCTs, n=1,952, minimum 24 weeks.

**Key finding**: CGM + SMBG is superior to SMBG alone for HbA1c control *without a corresponding increase in severe hypoglycemia* — i.e. no trade-off between HbA1c and hypoglycaemia was observed in these trials. Evidence level: "Hinweis" (indication of benefit) for adults with T1D.

More recent evidence (post-2015) shows larger effects with modern CGM sensors (Libre 2/3, Dexcom G6/G7):

- **DIAMOND trial (Wan et al., Diabetes Care, 2018; N=158 T1D)**: CGM reduced HbA1c by an additional 0.60 percentage points vs. SMBG (−0.99% vs. −0.39%, p<0.01), with a lifetime ICER of $98,108/QALY — within standard willingness-to-pay thresholds
- **TITR and microvascular complications (De Meulemeester et al., Diabetologia, 2024; N=808 T1D)**: each 10% increase in CGM-measured TITR was, *after HbA1c adjustment*, independently associated with lower odds of the **any-microvascular aggregate (OR 0.87), diabetic retinopathy (0.84) and CVA (0.62)** — the beyond-HbA1c signal (cf. Figure 12). **The nephropathy and neuropathy associations were significant only *unadjusted* and did NOT survive HbA1c adjustment** (0.90 / 0.92, n.s.) — so TITR carries beyond-HbA1c information for retinopathy and CVA specifically, not for every complication (`evidence/cgm_complication_effect_synthesis.md` §4). Mean TITR was substantially higher in the complication-free subgroup (33.9±12.8% overall; 46% had ≥1 complication)
- TITR (Time in Tight Range, 70–140 mg/dL): each 10% decrease associated with 4% higher all-cause mortality (HR 1.04, 95% CI 1.01–1.06) in a 10.9-year dose-response study (Cai et al., Diabetes Obes Metab, 2025; N=6,061; **T2D population, China — not T1D**)
- **Mechanism — self-efficacy as a possible mediator (T2D-side evidence)** *(Soriano et al., Diabetes, Obesity, and Cardiometabolic CARE, 2026; mixed-methods companion to the IGMSS RCT, Polonsky et al. 2025; n=31 CGM-arm interviewees, latent-change-score modelling)*: in CGM-naive T2D adults not on fast-acting insulin, CGM use was associated with a 3-month HbA1c reduction of 1.0% (9.2 → 8.2%, p=0.001) and an engagement-scale gain of 0.45 IGMSS-points (p=0.004). Within this CGM arm, the 65% of participants who endorsed enhanced self-efficacy showed a **HbA1c drop of 1.5% vs only 0.1% in non-endorsers (p=0.004)** and a 0.51 vs 0.12 IGMSS gain (p=0.005) — a 1.4-percentage-point spread that is consistent with self-efficacy as a mediator (a within-arm, non-randomised comparison, so suggestive rather than proof of mechanism). The qualitative interviews additionally surfaced a **persistence caveat**: 52% of post-study CGM-discontinuers reported regression to pre-study self-management within weeks of sensor cessation, indicating that the behavioural gain is gated by continued CGM access rather than internalised as trained behaviour (see §3 for the CRS-gate implication). Population qualifier: T2D, CGM-naive, no fast-acting insulin — not generalisable to T1D or CGM-experienced users. Funded by Abbott Diabetes Care; FSL3-specific. Full memo: [`evidence/soriano_2026_doc_analysis.md`](evidence/soriano_2026_doc_analysis.md).

### 2.2 Link 2: Better control → fewer complications (evidence: strong for glycaemic control; CGM-specific effect on complications not randomised)

The DCCT/EDIC trial established that intensive glycemic control (HbA1c ~7% vs. ~9%) reduces microvascular complications — and its **long-term randomised follow-up** shows the benefit is *durable* across all three axes, which matters for a lifetime BU product (the original DCCT-closeout figures were retinopathy −76%, nephropathy −50%, neuropathy −60%):
- **Retinopathy**: 18-year progression reduced **46%** (≥3-step; 95% CI 36–54); proliferative DR **−47%**; clinically significant macular edema **−35%** *(DCCT/EDIC / Lachin et al., Diabetes 2015; memo `evidence/dcct_edic_longterm_effects.md`)*
- **Nephropathy**: sustained impaired GFR (<60) reduced **50%** (95% CI 18–69, P=0.006) — but the harder ESKD endpoint (8 vs 16) was **not statistically significant** (P=0.10, few events), so intensive control has a proven *GFR-decline* benefit, not a proven kidney-failure reduction; benefit only emerging >10y post-randomisation *(de Boer et al., NEJM 2011)*
- **Neuropathy**: peripheral neuropathy **−64%**, cardiac autonomic neuropathy **−45%** at DCCT close, both persisting through EDIC *(Martin et al., Diabetes Care 2014)* — the most BU-relevant axis (sensorimotor + autonomic loss directly impair occupational capacity)

These are **randomised-allocation** effects of intensive insulin therapy (metabolic memory) in DCCT/EDIC, not of CGM itself and not observational associations. The microvascular complications they slow are plausible proximate causes of functional impairment and BU claims in T1D; no study cited here measures BU claims directly.

Additional biomarker evidence:
- **HbA1c variability** (visit-to-visit SD): independently predicts functional limitation beyond mean HbA1c — highest variability score vs. lowest: β=0.093 additional functional limitation points (95% CI 0.021–0.165, p=0.011) after full adjustment *(Shao et al., Front Endocrinology, 2022; N=5,544)*
- **CV >36%**: marker of glucose instability; associated with hypoglycemia burden and cognitive impairment `[unverified in this brief — see evidence/cgm_metric_correlations.md]`
- **TITR**: carries complication information beyond HbA1c — but **retinopathy- and CVA-specific**, not universal. After HbA1c adjustment the any-microvascular (0.87), retinopathy (0.84) and CVA (0.62) associations survive; **nephropathy (0.90) and DPN (0.92) do not** (De Meulemeester 2024, §2.1 above).

### 2.3 Link 3: Complications → disability incidence (evidence: indirect, mostly T2D-predominant, non-German)

Published longitudinal cohort data (Swedish register; predominantly T2D; no glycemic data) on disability pension incidence in diabetes:

| Population | Incidence (per 1,000 person-years) | Source |
|---|---|---|
| General population (no diabetes) | **5.8** | Ervasti et al., 2016 (same cohort — full text on file) |
| Diabetes, no comorbidities | 9.5 | Ervasti et al., Scand J Work Environ Health, 2016; N=53,402, Sweden (full text on file) |
| Diabetes + depression | 23.6 | Ervasti et al., 2016 (verified) |
| Diabetes + musculoskeletal disease | 30.6 | Ervasti et al., 2016 (verified) |
| Diabetes + multiple comorbidities | 36.5 | Ervasti et al., 2016 (verified) |
| Diabetes vs. no diabetes (adj. HR) | sociodemog-adj **2.30 (2.09–2.54)** → fully adj **1.63 (1.47–1.80)** after comorbidity adjustment (−41%) | Ervasti et al., 2016 — see `evidence/ervasti_2016_sjweh_analysis.md` |

**The actuarial interpretation**: the spread from 9.5 to 36.5 per 1,000/year is driven by **comorbidity accumulation**, and the well-controlled complication-free applicant would be expected to sit nearer the 9.5 end than the 36.5 end (the 36.5 figure comes from a T2D-predominant cohort and is not a T1D estimate). ⚠ **Near the 9.5 end is not near standard**: 9.5 against the same cohort's diabetes-free 5.8 is **≈1.64×**, matching Ervasti's fully-adjusted HR of 1.63. The argument is the spread, not parity.

⚠ **How much of that spread a CRS can actually move is bounded, and smaller than the spread itself.** Ervasti cannot show that comorbidity accumulation is a function of glycemic control — **the study has no glycemic data** (see the Figure 9 caption) — and its own hazard ratios point the other way. Ervasti's comorbidities are depression, other psychiatric, CVD, hypertension and musculoskeletal disease, with Model 3 DP hazard ratios of:

| Comorbidity | DP hazard ratio |
|---|---|
| **Depression** | **2.93** (2.63–3.27) |
| **Other mental** | **2.04** (1.83–2.28) |
| Musculoskeletal | 1.73 |
| Hypertension | 1.50 |
| **CVD** | **1.35** |

**The two psychiatric conditions are larger disability-pension risk factors than diabetes itself**, and CVD — the one with randomised glycemic evidence behind it — is the smallest. Diabetes is not even an independent driver of *mental-disorder* DP once mental comorbidity is controlled (HR 1.17, n.s.).

**The relevant distinction is between complications and comorbidities.** *Complications* — retinopathy, nephropathy, neuropathy, CVD — are diabetes-specific and glycemically driven, with DCCT/EDIC supplying randomised-allocation evidence for intensive insulin therapy (§2.2). *Comorbidities* in Ervasti's sense are a wider set that includes depression and musculoskeletal disease, which glycemic control is not shown to reach and which carry the largest hazard ratios in the model.

**So the defensible claim is narrower**: glycemic control reaches the **circulatory and microvascular** part of the accumulation — where diabetes' *independent* contribution is largest (cause-specific fully-adjusted circulatory **3.30**; musculoskeletal 1.37 is smaller, and is a pathway for which this brief cites no glycemic-control evidence; mental **1.17 n.s.**) — and demonstrably not the psychiatric part, which is the single largest contributor. **The CRS therefore operates on a bounded slice of the 4× spread, not the whole of it.** That bound is quantified bucket-by-bucket against the German BU-Hauptursachen at the end of this section, and it is the honest form of the proposition.

![Figure 9 — Disability-pension incidence per 1,000 person-years across the diabetes comorbidity gradient (Ervasti 2016). Horizontal bars run from the non-diabetic baseline (5.8, hatched) through diabetes without comorbidity (9.5) to >1 comorbidity (36.5); a lime→accent ramp encodes rising burden (~4× spread from 9.5 to 36.5). Scope: predominantly T2D, no glycemic-control data — illustrates the comorbidity mechanism, not a T1D CRS calibration. Generated by `plots/bu_disability_plots.py`.](plots/output/fig9_bu_comorbidity_gradient.png)

**Figure 9.** Occupational-disability incidence is comorbidity-graded, not flat. The ~4× spread from 9.5 to 36.5 per 1,000 person-years is associated with comorbidity accumulation; whether and how pricing reflects it is not documented here. ⚠ **The CRS reaches part of that accumulation, not all of it** — Ervasti has no glycemic data, and its largest comorbidity hazard ratios are psychiatric, where the CGM/AID lever is weakest. See the note above the figure.

![Figure 10 — Cause-specific diabetes hazard ratio for disability pension, sociodemographic-adjusted vs fully adjusted (+ comorbidities), with 95% CIs on a log-y axis (Ervasti 2016). The independent diabetes effect is largest for the circulatory pathway — 3.30 (2.30–4.72) — with musculoskeletal 1.37 (1.12–1.67) smaller — and vanishes for mental disorders after adjustment (1.17, 0.98–1.40, n.s.). Scope: predominantly T2D. Generated by `plots/bu_disability_plots.py`.](plots/output/fig10_bu_cause_specific_hr.png)

**Figure 10.** The independent diabetes effect on disability pension is largest in the circulatory pathway and smaller in the musculoskeletal one (for which no glycemic-control evidence is cited here); the apparent mental-disorder association dissolves once mental comorbidity is controlled. This indicates which BU-cause buckets a CRS could plausibly address (cf. `knowledge/invalidity/bu_ursachen/`).

**Corroborating cohort cluster** (Ervasti-2016 refs 6–8, all *predominantly T2D* — cite with that qualifier): three further work-disability cohorts converge on the comorbidity-drives-incapacity mechanism. **Kivimäki 2007** (Finland): 55% of the diabetes sickness-absence excess (rate ratio 2.15, 1.92–2.40) is carried by non-cardiovascular comorbidity, only 7% by CV complications. **Von Korff 2005** (US HMO): within diabetics, disability concentrates in the high-complication + depression tail (>50% unemployed among those with major depression *and* ≥3 complications), while obesity/sedentary lifestyle do *not* predict it — flagging depression as an independent disability axis. **Ervasti 2015** (same Swedish IMAS register as the 2016 anchor): work-disability days accrue *before* diagnosis (slope RR 1.10 → 1.13 at diagnosis) then *flatten after* (0.96) — so the diagnosis date is a lagging marker of impairment and post-diagnosis marginal deterioration is small. See `evidence/literature_data.md` (Von Korff/Kivimäki abstract-level).

**T1D-specific objective disability data (DCCT/EDIC — fills the T2D-only gap above).** The Ervasti/Kivimäki/Von Korff cluster is predominantly T2D and uses disability-pension endpoints; DCCT/EDIC provides the **T1D-specific, objectively-measured** functional counterpart. In the DCCT/EDIC cohort at mean age 60 / duration 38y, **48% reported ≥1 functional limitation and 21.2% had a Short Physical Performance Battery (SPPB) score <10** — against a non-diabetic reference of ~1–2% at ages 40–59 and ~4–5% at 60–69, i.e. roughly **4–5× the age-nearest band** (the cohort's mean age is 59.5; the larger "10–20×" holds only vs the younger 40–59 band) (Martin et al., *Diabetes Care* 2022; memo `evidence/martin_2022_diabetescare_analysis.md`). Worse physical function was associated with HbA1c per 1% **OR 1.41 (1.13–1.77)**, cardiac autonomic neuropathy **OR 1.67 (1.15–2.43)**, psychological distress **OR 3.28 (1.88–5.71)**, and **≥1 severe-hypoglycaemia event OR 1.79 (1.25–2.57)** — tying both chronic glycaemia and acute hypoglycaemia to measurable, validated disability (SPPB predicts falls, frailty, mortality). Two adjacent DCCT/EDIC findings sharpen the underwriting logic: (i) the severe-hypoglycaemia excess of intensive therapy is a **transient early-therapy artefact** that dissipated in long-term follow-up (EDIC RR 1.12, NS, vs DCCT RR 3.28) with recent SH the strongest predictor of future SH (RR 2.77–4.81) — so stratify on *recent SH history*, not therapy intensity or device use (Gubitosi-Klug et al., *Diabetes Care* 2017); and (ii) health-related quality of life showed **no intensive-vs-conventional difference** and tracked *complications*, not treatment arm (Jacobson et al., *Diabetes Care* 2013) — i.e. penalising intensive control or CGM/AID use has no HRQoL basis. **Gap to state plainly**: no DCCT/EDIC (or German) study reports an *employment/vocational* disability endpoint — the T1D disability evidence is functional (SPPB) and cognitive (Jacobson *Lancet D&E* 2021: severe hypoglycaemia ≈ 4.6 aging-years of cognitive decline by year 32), not occupational; the FDZ+DRV linkage (§ below) is the route to a German BU-incidence endpoint.

**German-specific data** (RKI Diabetes Surveillance, all diabetes types E10–E14):

| Year | EM-Rente rate (per 100,000 insured) |
|------|-------------------------------------|
| 2013 | 12.7 |
| 2020 | 10.5 (COVID rebound) |
| 2022 | 9.1 |

Trend: −28% decline 2013–2022. The improving trend may reflect better diabetes management; the data cannot attribute it to CGM or to any single cause.

⚠ **EM-Rente is a different construct from BU, and this row is a *trend* proxy only.** Erwerbsminderungsrente is statutory (**SGB VI**, assessed by DRV on *<3 h / 3–6 h Restleistungsvermögen* in any occupation); the private-insurance BU event is contractual (**VVG / ALB-BU**, *≥50% unable to pursue the insured occupation*). They are separate legal constructs (a third, GdB under SGB IX, is different again), and a person can meet one and not the other. Read the −28% as directional evidence that diabetes-attributable work incapacity is falling in Germany — **not** as a BU incidence rate, and not as a level that can be re-based onto DAV 2021 I (see §3's note).

**Evidence availability note — what's public, what's proprietary, what's unmaterialised**

The data above establishes link 3 at *aggregate* and *international* granularity. The granularity an underwriter eventually wants — **T1D-specific BU / Erwerbsminderung incidence stratified by glycemic-control band in modern German cohorts** — is *not* in the public domain. This is a structural constraint, not a research gap that can be closed by a literature search:

- **Public, aggregated**: GDV BU-Markt statistics (Hauptursachen, sums, age distribution; no diabetes-type stratification); RKI Diabetes Surveillance (all diabetes E10–E14, aggregate, no glycemic-control stratification); Scandinavian cohort comorbidity stratifications (Ervasti et al. 2016, cited above — not T1D-specific and not stratified by glycemic-control band).
- **Proprietary, not citable**: insurer- and reinsurer-internal claim portfolios, including any T1D experience under diabetes-specific BU products and under case-by-case underwritten T1D Risikoleben / BU cover. These would hold the answer at the granularity needed, but are not published.
- **Unmaterialised**: DPV-registry clinical data linked with DRV Erwerbsminderungs-Statistik — the public-route path to the granular answer. Outlined in `research_proposal_cgm_bu_gkv.md`; not started. Without this linkage, the disability-incidence side of the §2.3 chain cannot be measured *directly* in public data; it can only be **inferred** from the upstream complication-trajectory data plus the Scandinavian / RKI proxies above.

The CRS calibration (§3 below, and any future calibration document) would therefore take the **inferential route**: upstream complication-trajectory data from German cohorts (DPV, DDZ) + Ervasti-style comorbidity gradient + GDV BU baseline + Scandinavian attenuation factors. A direct T1D-by-glycemic-band BU-incidence measure depends on either (a) the DPV × DRV linkage materialising or (b) access to insurer or reinsurer pool data.

**Two BU-specific gaps.**

1. **No CGM-era invalidity data — the CGM effect on BU is *unobserved*, not merely unstratified.** Every BU/invalidity cohort the dossier can cite — Ervasti 2016/2015, Kivimäki 2007, Von Korff 2005 — predates mass CGM adoption *and* is predominantly T2D. Unlike the mortality side, where Kim 2026 gives a CGM-era T1D signal (CGM-user aHR 0.38–0.44), the dossier cites **no post-2016 invalidity cohort in which a sensor effect could appear**. The CGM→BU link is currently *inferred* through the complication trajectory (Links 1–2), not *measured*. The FDZ Gesundheit + DRV linkage outlined in `research_proposal_cgm_bu_gkv.md` is one possible path to CGM-era BU-incidence data.

2. **Occupation class (Berufsgruppen) — handled by the base table, not re-derived by the CRS.** A natural question is *how a Bauarbeiter compares to a Büroarbeiter*. BU is occupation-rated (occupation-group-dependent tables) — but that is the **base table's** job, which the insurer already prices. The CRS is conceived as a **health-based relative modifier layered on the existing occupation-class table — structurally like a smoker/non-smoker factor, which is applied across occupation classes and *not* re-calibrated per class.** By construction the CRS is occupation-independent; occupation-specific CRS calibration would be needed *only* if the glycemic-control effect **interacts** with occupation. A plausible interaction exists in principle — manual-worker BU is musculoskeletal/physical-driven, office-worker BU more mental, and the CGM lever is strong on the physical complication pathways but weak on mental (Fig. 10) — so it is worth an empirical effect-modification check (pre-specified in the research proposal). But the parsimonious, defensible default is the **occupation-independent modifier**, which keeps the CRS *additive* to how BU is already priced rather than a re-derivation of occupation rating. *(Evidence layer beneath this: `evidence/occupational_class_bu_analysis.md`. Occupation class — physical job demand — is the BU-native axis, separable from SES even in a 1.8 M Swedish register [physical-workload disability-pension aHR ~1.8]; among diabetics the Danish excess fraction is **47.7%** of disability-retirement attributable to the occupational gradient; and T1D ≈ T2D on the disability endpoint [aHR ~1.9–2.1 both], so the only way to separate lower-risk T1D on the BU side is **within-T1D biomarker resolution**; note the T1D estimate is from small subgroups [n=431] with a state-pension outcome, not private BU.)*

**Occupation-access channel (Fahreignung).** For insulin-treated T1D the German driving-fitness rules (FeV Anlage 4 / BASt Begutachtungsleitlinien) gate professional driving (Gruppe 2) and enforcement service on the **hypo-awareness + severe-hypo axis** — precisely what the CRS measures — and the guidelines *recognise CGM/AID as a Kompensation* instrument for that deficit (de facto T1D-lead), though the accident-*outcome* is officially unproven (DDG S2e-Leitlinie 2025). A CRS-Green profile is the applicant most likely to *keep* a Gruppe-2 licence, so occupation-access loss is a concrete BU channel the CRS interacts with. Full analysis: `evidence/cgm_fahreignung_occupation_analysis.md`.

**The medical-society consensus already endorses the occupation-independent-modifier logic (gap #2 above).** The DDG's own occupational-medicine guidance — the **Betriebsärzte-Leitfaden „Diabetes und Beruf" (2019)** and the **DDG-Positionspapier „Diabetes und Arbeit" (30 Jan 2026)** — **rejects *pauschale*, diagnosis-based occupation exclusions** in favour of **Einzelfallprüfung** (*„Eine pauschale Beurteilung aufgrund der Diagnose … ist nicht zulässig"*; §5-ArbSchG Gefährdungsbeurteilung across VDV-714 functional-deficit domains), and it **debunks the classic Dachdecker/Absturz loading as evidence-free** (*„keine Evidenz dafür, dass Menschen mit Diabetes bei Arbeiten mit Absturzgefahr häufiger verunfallen"*). The 2026 paper's central demand — *„individuelle Beurteilung … unter Berücksichtigung der verfügbaren Möglichkeiten zur Risikokompensation"* (Art. 3 GG + ArbSchG) — is **exactly the individual, compensation-aware assessment a CGM-derived CRS operationalises**, which is an alignment worth citing: the medical society itself questions the blanket "gefährliche Berufe" loading rationale for insulin-T1D and frames residual risk as the individual hypo-risk axis. **Two bounds**: (i) this is arbeitsmedizinische *guideline/position TEXT*, not BU/empirical incidence data — a *framing* argument, not an incidence anchor; (ii) it lives in the **occupational-fitness / Tauglichkeit** substrate (access to a profession), *distinct* from BU (VVG/ALB-BU *„≥50 % im zuletzt ausgeübten Beruf"*) — and the DDG's CGM/AID de-restriction credit is qualitative (*„deutlich gesenkt"*), the quantum living in Kim 2026 / Wei 2025. Full analysis: `evidence/cgm_fahreignung_occupation_analysis.md` §5.

**Socio-economic status is the confounder underneath both gaps** (full synthesis: `evidence/ses_diabetes_analysis.md`). Registry evidence establishes a sharp asymmetry: **T1D is *not* SES-patterned at entry the way T2D is** (T2D incidence IRR ~1.20 most-vs-least-deprived; T1D childhood gradient vanishes under adjustment, adult-onset only weakly inverse) — so the CRS applicant pool is not SES-selected at diagnosis. But **once T1D is established, low SES carries ~2–3× mortality/CVD** (Sweden NDR; Scotland, where the deprivation-mortality gradient is *steeper* than in the non-diabetic population) with a 7.5–8.1-year LE gap — and, pivotally, **glycemic control does *not* substantially mediate it** (the gap survives adjustment for time-updated HbA1c/BP/BMI/smoking). Two consequences for the CRS: (i) it is largely **orthogonal to SES** — pricing on measured control is not pricing on SES by proxy, which in the author's reading is consistent with the §20(2) AGG *Versicherungsmathematik-Ausnahme* (not legally verified); but (ii) it captures only the control-mediated risk slice, leaving a **residual direct-SES risk the CRS cannot see** (a Green-band applicant from a deprived background still carries excess risk). On access-confounding specifically, the German evidence is now **reassuring**: Auzanneau 2021 (DPV, youth T1D) shows the area-deprivation CGM-**access** gradient *closed* by 2019 under G-BA universal reimbursement (Q1-vs-Q5 OR 1.85 → 0.97). The residual SES-confounding risk to the CGM benefit is therefore confined to the *outcome-pathway* channel (SES acts beyond access/control), a persisting migration-background access gap, and the fact that Kim 2026 is Korean (not inheriting Germany's equalisation) — so the CGM benefit is best cited as *associated*, not proven causal.

**Where the CRS lever is strong — and where it is weak (Hauptursachen-resolved).** A bidirectional crosswalk between the T1D complications and the GDV/DAV BU-Hauptursachen (`knowledge/invalidity/crosswalk/`) makes the bucket-by-bucket effect explicit, and it is *not* uniform. CGM/AID compresses the buckets it reaches strongly: **Herz-Kreislauf** (Kim CVD aHR 0.28, associations in an observational cohort; Hallström — the AMI excess vanishes at HbA1c <7.5% + no cardiorenal), the **acute / "Übrige" emergencies** (Kim DKA aHR 0.40, ESKD 0.43), and **Nervensystem** (DCCT retinopathy −76%, neuropathy −60%, though long-latency). But the **single largest BU-Hauptursache is psychiatric** (Franke und Bornberg 2020: 26.64% pure-psyche; ~30–38% when bundled with nervous-system per GDV 2024 / MORGEN & MORGEN; Munich Re corroborates psychiatric as the #1 BU *Leistungsauslöser*, ~30% of *Anträge*) — and that is precisely the bucket where the CGM/AID lever is **weakest**: the mental-health effect is directionally favourable (lower treatment burden, less fear-of-hypoglycaemia) but under-quantified, with no mental-health-primary-endpoint RCT and a competing data-burden concern. The honest implication: a CRS-based BU product compresses the CV, renal and acute claim load substantially but does **not** materially move the largest single claim bucket, which bounds the achievable loading reduction. (By contrast **Krebs**, also one of the three largest buckets, is essentially *not* T1D-attributable — a fixed background cost neither helped nor hurt by the CRS.) The benefit is therefore not uniform across BU causes.

---

## 3. Biomarkers: What the CRS Measures

The CGM Risk Score (CRS) is a proposed composite index, not a single metric. The components are selected for their complication-prediction evidence:

| Component | Definition | Evidence |
|---|---|---|
| **TITR** | % time 70–140 mg/dL | +10% → any-microvascular **OR 0.867 HbA1c-adjusted** (0.762 unadjusted), De Meulemeester 2024 n=808 cross-sectional. ⚠ **Quote the adjusted figure** — the unadjusted 23.8% contains the HbA1c effect the CRS claims to exceed. Only any-micro / retinopathy / CVA survive adjustment; nephropathy and DPN go n.s. |
| **TIR** | % time 70–180 mg/dL | Retinopathy progression **HR +64% per −10% TIR** (Beck 2019 DCCT post-hoc, via Battelino 2019). ⚠ **Derived from reconstructed 7-point SMBG, not real CGM** (Lachin 2022 caveat). ADA-endorsed as a target. |
| **CV** | SD / mean glucose | >36% = unstable; hypoglycemia and cognitive risk |
| **HbA1c variability** | Visit-to-visit SD | Independent predictor of functional limitation and renal deterioration |
| **TBR** | % time <70 mg/dL | Hypoglycemia burden; relevant for safety-sensitive occupations |

HbA1c alone is insufficient as the sole underwriting input — it is a 3-month average that misses glucose variability entirely and is unreliable in patients with certain haemoglobin variants.

![Figure 12 — TITR carries risk information HbA1c misses. Left (Cai 2025, **T2D** mortality, China; not T1D): within the well-controlled HbA1c<7% stratum, TITR<17% vs ≥55% → all-cause mortality HR 2.16 (1.34–3.48); within HbA1c≥7% the same contrast is 1.15 (n.s.) — the same HbA1c band hides a ~2× mortality gap that TITR resolves. Right (De Meulemeester 2024, T1D complications): OR per +10% TITR, HbA1c-adjusted — any microvascular 0.87, retinopathy 0.84, background retinopathy 0.83, CVA 0.62, all <1 and significant after adjustment for HbA1c. Populations labelled per panel. Generated by `plots/bu_disability_plots.py`.](plots/output/fig12_titr_beyond_hba1c.png)

**Figure 12.** The evidence for the "resolution beyond HbA1c" claim: a TITR effect that survives HbA1c adjustment, on mortality in **T2D** (Cai 2025; not transferable to T1D without further evidence) and on complications in T1D (De Meulemeester 2024, cross-sectional). Two applicants with identical HbA1c can carry materially different risk that only the CGM-derived time-in-tight-range reveals — which is the rationale for scoring TITR, not HbA1c alone.

**Risk bands (draft)**:

| CRS Band | Profile | Indicative BU loading |
|---|---|---|
| Green | TITR ≥50%, CV <30%, no complications | Standard ± 25% ⚠ |
| Amber | TITR 35–50%, CV 30–36%, no complications | +50–100% |
| Red | TITR <35% or CV >36% or complications present | +150–200% or decline |

*Bands and loadings are illustrative and uncalibrated; calibration against actuarial data is open work (see "Open work and data needs").*

⚠ **On "Standard"**: this means the insurer's standard class (an *insured-lives* basis — DAV 2021 I on the BU side, DAV 2008 T on the mortality side), **not** the general population. The mortality-side evidence is measured against the general population, which in the core term ages carries **≈1.5× the smoker-blended insured-lives table and ≈2.1× the Nichtraucher table** (unisex) — and individually underwritten cover prices off R/NR, not the Aggregat. Re-based, those anchors land at ≈1.03–2.10× rather than at standard. **The BU side cannot simply repeat that calculation**: the mortality version works because a death is the same event in both the population and insured data, whereas the private-insurance BU event (VVG/ALB-BU, ≥50% unable to pursue the insured occupation) is a *different construct* from statutory EM-Rente (SGB VI, <3h / 3–6h Restleistungsvermögen) — so there is no population-side BU rate to divide by, and a DRV-÷-DAV-2021-I ratio would compare two different events. The BU route would run through reinsurer-pool experience or DPV × DRV linkage instead. The mortality-side derivation is in [`knowledge/actuarial/hr_to_premium_bridge.md`](knowledge/actuarial/hr_to_premium_bridge.md) §2.1 (assumptions [A2](knowledge/actuarial/hr_to_premium_bridge.md#a2) / [A3](knowledge/actuarial/hr_to_premium_bridge.md#a3)), and the same question applies here. Treat the Green loading as indicative and unverified on an insured-lives basis.

**Reinsurer precedent for CGM-metric crediting**: a published reinsurer position points in this direction. RGA (Rengachary & Garfield, *Continuous Glucose Monitoring: Insurance Implications*, December 2021) advises that CGM-derived metrics (TIR, time-in-hypoglycaemia, GMI, coefficient of variation) "may provide additional detail allowing for greater precision or adjustment to base ratings", and that "for those who show exceptional stability of blood glucose by TIR (e.g., >80%), a crediting adjustment could be considered" — i.e. a better-than-standard rating, similar in logic to the Green band above. RGA's accompanying caveat — that long-term CGM-to-mortality data was "sorely lacking" as of 2021 — is partly addressed by Kim et al. (*Diabetologia* 2026; CGM users vs non-users, all-cause mortality aHR 0.38–0.44; observational, median follow-up 1.6 years), which postdates that assessment.

![Figure 13 — CGM use is associated with lower risk, and among CGM users the metrics still stratify it (Kim 2026, T1D, observational; median follow-up 1.6 years). Step 1 (green): CGM users vs non-users — all-cause mortality aHR 0.38 (full-matched) / 0.44 (age-matched, the more conservative estimate); CVD 0.28 / 0.36. Step 2 (accent): within CGM users, suboptimal control (GMI ≥7% AND CV ≥36%) vs controlled — all-cause mortality aHR 1.82 (1.16–2.86), CVD 1.53 (1.07–2.19). Generated by `plots/bu_disability_plots.py`.](plots/output/fig13_kim_two_step.png)

**Figure 13.** A binary "uses CGM" flag captures only Step 1; the within-user gradient in Step 2 (aHR 1.82 for mortality) is the kind of gradient a CRS Green/Amber partition would address. This is the rationale for scoring the glucose metrics rather than recording CGM use as a yes/no field.

**Why the CRS is scored on live CGM data, not a historical snapshot**: the behavioural mechanism underlying the CGM→glycemic-control effect is access-gated, not internalised. In the qualitative companion to the IGMSS RCT (Soriano et al. 2026; see §2.1), 52% of post-study CGM-discontinuers reported regression to pre-study self-management behaviours within weeks of sensor cessation — *"I find myself slipping back into old habits without it … my fasting sugar has been running higher"*. The CRS design therefore conditions on continued CGM wear; a historical CGM record alone is insufficient evidence of present-day glycemic control quality. This is an underwriting-design implication, not a calibration variable.

---

## 4. Precedent

### 4.1 Germany — myLife Diabetes-BU

A diabetes-specific BU product (myLife Diabetes-BU) exists in Germany; according to Stiftung Warentest (test.de, 3 June 2021) it has been available since April 2020 as an online tariff for non-smokers aged 18 to 50 with type 1 diabetes. According to the insurer's product information it accepts applicants with HbA1c 4.5–7.5% and no complications; it is reported to be very expensive, and SCOR is named as its reinsurer on the product page. The product's terms, pricing basis and claims experience were not checked and are not public. Its existence shows that cover for well-controlled T1D is offered; it says nothing here about how the surcharge was derived or whether CGM/AID data could refine it.

### 4.2 United Kingdom

Specialist brokers are reported to underwrite T1D income protection case by case using HbA1c trajectory (recent GP-confirmed readings), with loadings reported in the range +100–200% where HbA1c is consistently <7% and no complications are present `[unverified — broker statements not checked against a primary source]`. This is cited only as an illustration of case-by-case underwriting, not as a market benchmark.

### 4.3 Netherlands

A mandatory AOV (disability insurance) for the self-employed is planned in the Netherlands; according to recent reports not before 2030 (KVK, https://www.kvk.nl/wetten-en-regels/de-verplichte-aov-voor-ondernemers-uitgelegd/; status not checked against the official legislative record) `[unverified]`. Roughly one million self-employed (ZZP) are said to be currently uninsured, a subset with diabetes; the size of that subset is not documented here.

---

## 5. Data Protection and Insurance Law (author's reading)

*Unverified.* The statements below are the author's reading of the German and EU rules, not a legal opinion, and have not been reviewed by a lawyer or a data-protection authority.

### 5.1 Legal framework

CGM data is health data under DSGVO Art. 9. A score-only design is intended to limit data transfer to the insurer:

1. **Client ↔ data processor**: processing of CGM data would need explicit Art. 9(2)(a) consent and, in the author's reading, a data-protection impact assessment (DPIA); whether either is in place for any specific setup is not documented here.
2. **Client ↔ insurer**: a score submitted by the applicant could be treated like other applicant-supplied health information at application; whether the standard application consent covers an algorithm-derived metric has not been verified.
3. **§213 VVG**: in the author's reading, §213 VVG governs the insurer's collection of health data from third parties (physicians, hospitals, other insurers); a score supplied by the applicant is not such a third-party query. This reading is not verified.

**Practical gap (author's reading)**: current insurer consent wording may not mention "algorithm-derived CGM health metrics"; whether one additional clause would resolve this is a legal question not answered here.

### 5.2 Research backing

A retrospective cohort study using FDZ Gesundheit + DRV data is outlined in the accompanying research proposal (`research_proposal_cgm_bu_gkv.md`); it is designed to link CGM use to occupational-disability incidence in German T1D patients. It has not started and no results exist; at the earliest, results would be several years away. Such a study could provide evidence for DAV table revision.

---

## 6. Open work and data needs

- Pool-level observed-to-expected (O/E) BU experience for T1D (reinsurer or insurer data), by glycemic-control band if available.
- DPV × DRV linkage (or an equivalent German dataset) with a BU- or EM-Rente-type endpoint and CGM-era follow-up.
- Calibration of CRS bands and loadings (TITR, CV, TBR, HbA1c variability) against actuarial data, with the metric-collinearity caveats in `evidence/cgm_metric_correlations.md`.
- A check of whether glycemic-control effects differ by occupation class (effect modification).
- Legal review of the data-protection and §213 VVG points in §5.1.
- Source-checking of the items marked `[unverified]` above (surcharge levels, UK broker loadings, myLife terms and reinsurer, Dutch AOV status).

---

## Appendix: Key Data Sources

| Source | What it provides |
|---|---|
| IQWiG D12-01 (2015) | CGM vs. SMBG: 15 RCTs, n=1,952; HbA1c improvement without increased hypoglycemia |
| G-BA Beschluss (2016) | Government validation of CGM benefit; coverage mandate for T1D |
| RKI Diabetes Surveillance | German EM-Rente rates by year; 9.1 per 100,000 (2022), −28% since 2013 |
| Virtanen et al. PLoS One 2015 (PMC4646666) | Work-disability-days rate ratio 1.66 (95% CI 1.38–1.99), high- vs low-risk diabetes subgroup; N=2,445 (the Ervasti 9.5–36.5 incidence figures previously mislabelled under this ID are consolidated in the Ervasti row below) |
| PMC9099190 | HbA1c variability → functional limitation (superior to mean HbA1c alone) |
| Diabetologia 2024 (De Meulemeester) | TITR +10% → any-microvascular OR **0.867 HbA1c-adjusted** (0.762 unadjusted); nephropathy and DPN n.s. after adjustment |
| myLife Diabetes-BU (insurer product information; terms and reinsurer not verified) | Diabetes-specific BU product; reported acceptance HbA1c 4.5–7.5%, no complications; reported to be very expensive |
| Wan et al. DIAMOND trial (PMC5961392) | CGM vs. SMBG in T1D: HbA1c −0.99% vs. −0.39% (p<0.01); ICER $98,108/QALY; real-world $33,459/QALY; +0.54 QALYs, +0.72 life-years |
| de Jong LA, Li X, Emamipour S, van der Werf S, Postma MJ, van Dijk PR, Feenstra TL — *PharmacoEconomics* 2024;42(9):929–953 (DOI 10.1007/s40273-024-01388-6; PMC11343921, **Open Access**) | CGM cost-utility systematic review of 34 studies (2000–2023). 32/34 used decision models (24 used CORE Diabetes Model). ICERs ranged from cost-saving (dominant) to $4.86M/QALY; 62% reported ICER <$50k/QALY, 75% <$100k/QALY. Incremental QALYs −0.01 to +3.81. **All 25 manufacturer-sponsored analyses concluded CGM cost-effective; 4 publicly-funded UK/Canada analyses concluded NOT cost-effective per WTP threshold.** Two HTA reports (Riemsma 2016 UK; Health Quality Ontario 2018) cited as methodologically strongest. Mixed signal: directionally favourable for CGM cost-effectiveness in T1D, but funding-source bias is documented. |
| Ervasti et al. Scand J Work Environ Health 2016 (PMID 26928337; **full text on file**, OA CC BY) | DP incidence: diabetes-only 9.5 → >1 comorbidity 36.5/1,000 py (vs 5.8 no-diabetes); all-cause adj. HR 2.30 (2.09–2.54) → **1.63 (1.47–1.80)** fully adjusted; cause-specific fully-adj circulatory 3.30, musculoskeletal 1.37, mental 1.17 (n.s.). Predominantly T2D, no glycemic data. Memo: `evidence/ervasti_2016_sjweh_analysis.md` |
| Von Korff et al. Diabetes Care 2005 (PMID 15920047) | Within-diabetic work disability: 19% disabled, 12% unemployed; depression + comorbidity + complications each predict all 3 disability forms; >50% unemployed with major depression + ≥3 complications; obesity/sedentary do not. Predominantly T2D, US, cross-sectional — *abstract-level* (exact adjusted RRs need browser retrieval) |
| Kivimäki et al. Diabetic Medicine 2007 (PMID 17559426) | Sickness-absence rate ratio 2.15 (1.92–2.40) in diabetic employees; **55% of excess from non-CV comorbidity**, 7% CV. Predominantly T2D, Finland; short-term AU not BU — *abstract-level* |
| Ervasti et al. Am J Public Health 2015 (PMID 25879142; OA PMC4431093) | Work-disability trajectory around diagnosis: 95 vs 35 days/yr; rises pre-diagnosis (RR 1.10 → 1.13), flattens after (0.96). Predominantly T2D, Sweden — diagnosis is a lagging impairment marker |
| Shao et al. Front Endocrinology 2022 | HbA1c variability → functional limitation: β=0.093 (95% CI 0.021–0.165, p=0.011); N=5,544, USA |
| Cai et al. Diabetes Obes Metab 2025 | **T2D** cohort: TITR per 10% decrease → all-cause mortality HR 1.04 (1.01–1.06); N=6,061, China; 10.9-yr follow-up |
| De Meulemeester J, Charleer S, Visser MM, De Block C, Mathieu C, Gillard P — *Diabetologia* 2024;67:1527–1535 (DOI 10.1007/s00125-024-06171-y; PMID 38787436) | TITR per 10% increase (**these are the *unadjusted* ORs**): any microvascular 0.762 (0.679–0.855); retinopathy 0.757; background retinopathy 0.760; severe retinopathy 0.854; nephropathy 0.799; DPN 0.837; CVA 0.651. **After HbA1c adjustment only any-micro (0.87), retinopathy (0.84) and CVA (0.62) survive; nephropathy (0.90) and DPN (0.92) become n.s.** N=808 T1D adults, Belgium. Beyond-HbA1c support for TITR is thus retinopathy/CVA-specific. |
| Rengachary D, Garfield L — RGA, *Continuous Glucose Monitoring: Insurance Implications* (December 2021); `rgare.com/knowledge-center/article/continuous-glucose-monitoring-insurance-implications` | Reinsurer underwriting position: CGM metrics (TIR/TIH/GMI/CV) "may provide additional detail allowing for greater precision or adjustment to base ratings"; TIR >80% could merit a **crediting adjustment**; HbA1c still advised pending long-term CGM-to-mortality data (gap partly addressed by Kim 2026). Scope: T1D + T2D on insulin. The most direct reinsurer precedent for CGM-metric-based rating. |

*Dr. Bernd Reinhold — bernd.reinhold@diabsurance.de — diabsurance.de*
