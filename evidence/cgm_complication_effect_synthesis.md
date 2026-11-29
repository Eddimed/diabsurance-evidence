# CGM effect on insulin-dependent-diabetes complications — deep-research synthesis (2026-07)

**Provenance:** AI-assisted literature synthesis with a verification pass against primary sources (2026-07). **Per-claim confidence tags** are carried through: `[RCT]` / `[registry-confirmed]` / `[cohort-assoc]` / `[cross-sectional-assoc]` / `[estimate]`, plus verification verdicts `CONFIRMED / PLAUSIBLE(primary-source pending) / OVERSTATED(down-weighted) / REFUTED(dropped)`. **PLAUSIBLE items are not yet verified against the primary source** — see §5 before headline use. Scope: T1D-lead, T2D-insulin as labelled contrast only.

**Consumed by:** `../evidence_brief_reinsurance.md` §2.3 (Link 2/3 — control→complications→BU), `../evidence_brief_mortality.md`, `../knowledge/invalidity/folgeerkrankungen/` (per-complication Axis A), `../knowledge/actuarial/crs_calibration.md` (the proven-vs-associational boundary bounds what a CGM-based score can claim).

> **⚠️ Key qualifications (see §1, §4):** (1) the De Meulemeester/De Block TITR→complication ORs are **unadjusted**; the "beyond-HbA1c" property survives for **retinopathy + any-microvascular** but is **REFUTED for nephropathy** and **OVERSTATED for neuropathy** (both lose significance after HbA1c adjustment). (2) Chronic-complication incidence *has* fallen 2000–2024 but the decline is **largely general-care, not demonstrably CGM-attributable** (FinnDiane, Pittsburgh EDC decompose it away from glycaemia). (3) **No CGM RCT reports a hard micro-/macrovascular endpoint** — the CGM→chronic-complication leg is inference across an associational bridge.

---

# Insulin-Dependent-Diabetes Complications in the CGM Era — Synthesised Evidence Report

**Scope discipline:** T1D-LEAD throughout; T2D-insulin appears only as labelled CONTRAST and is never read across. Confidence tags per claim: [RCT] / [registry-confirmed] / [cohort-assoc] / [cross-sectional-assoc] / [estimate]. Verification verdicts carried from adversarial review: CONFIRMED / PLAUSIBLE(primary-source pending) / OVERSTATED(down-weighted) / REFUTED(dropped).

---

## 1. Executive summary

The headline is a **split verdict by endpoint class**:

- **Acute events (DKA, severe/biochemical hypoglycaemia) are the one class where CGM benefit is causally clean, adjusted, dose-responsive, and near-real-time.** This is RCT-anchored (HypoDE biochemical hypoglycaemia IRR 0.28 = −72% in the highest-risk MDI subgroup [RCT]) and registry-confirmed with a within-registry CGM-vs-BGM comparison (DPV/Karges 2023: DKA adjusted IRR 0.51, severe hypo IRR 0.76 [registry-confirmed]). A national cohort adds a DKA adherence dose-response (aHR 0.59 at <70% wear vs 0.23 at ≥70% [cohort-assoc]). This is the endpoint class where a CGM/AID-based score can most defensibly claim a modifiable effect.

- **Chronic micro- and macrovascular complication incidence has fallen substantially over 2000–2024, but the fall is largely a general-care secular trend, NOT demonstrably CGM-attributable.** Severe/proliferative retinopathy, amputation, and CV mortality all declined in cohorts diagnosed largely before the CGM era; the registries that decompose the driver (FinnDiane retinopathy; Pittsburgh EDC vascular disease) explicitly find the decline is **not** explained by glycaemic improvement — HbA1c barely moved (Scotland 8.7%→8.4% over 12 yr [registry-confirmed]) — but by screening programmes, foot clinics, RAAS blockade, statins/antihypertensives and multifactorial risk management.

- **The causal spine for "control → fewer hard complications" is RCT-grade but pre-CGM:** DCCT/EDIC (intensive insulin targeting HbA1c in the finger-stick era) proves glycaemic control cuts retinopathy, nephropathy, neuropathy and CVD, with a durable metabolic-memory effect [RCT]. **No CGM RCT has ever reported a hard micro-/macrovascular endpoint** — every pivotal CGM trial (DIAMOND, GOLD, and the AID pivotal trials) stops at surrogates (HbA1c, TIR, TBR). The CGM→hard-complication claim is therefore *inferred across an associational bridge*, never randomised-tested.

- **The connecting bridge (TIR/TITR → complications) is associational and, crucially, endpoint-selective after HbA1c adjustment.** In the load-bearing sensor-CGM cross-section (De Meulemeester 2024, n=808 T1D), the "carries information beyond HbA1c" property **holds for retinopathy (esp. background DR) and the any-microvascular aggregate, but is LOST for nephropathy and for peripheral neuropathy** once HbA1c is in the model. On verification, the nephropathy "beyond-HbA1c" claim was **REFUTED** and the neuropathy one **OVERSTATED** (see §4).

Bottom line for underwriting: a CGM gate is defensibly a **near-real-time acute-risk modifier** and a **prognostic biomarker channel** (TIR/TBR/CV carry retinopathy- and mortality-relevant information beyond HbA1c for *some* endpoints). It is **not** yet a proven causal reducer of hard chronic complications; that leg rests on DCCT/EDIC control-benefit plus mechanistic inference.

---

## 2. Per-complication evidence

Format per complication: hard/RCT evidence → associational/surrogate CGM-era evidence → German-vs-international → T2D-insulin contrast.

### 2.1 Retinopathy

**RCT / hard-endpoint (control-attributable, NOT CGM):**
- DCCT in-trial: retinopathy onset −76%, progression −54% over median 6.5 yr (intensive HbA1c 7.2% vs conventional 9.1%) [RCT · CONFIRMED]. Proves glycaemia→retinopathy dose-response; lever is intensive insulin, not CGM.
- EDIC metabolic memory (18 yr, HbA1c converged ~8.0%): 3-step progression −46% (95% CI 36–54); PDR −47% (30–60); clinically significant macular edema −35% (16–50); benefit narrowing −71%→−51%→−46% at 4/10/18 yr [RCT · CONFIRMED]. Early tight control carries forward — a long-horizon underwriting modifier, but demonstrated with insulin-therapy intensity, not CGM.

**Associational / surrogate (CGM-era):**
- De Meulemeester/De Block 2024 (n=808 T1D, Antwerp; 34.5% had DR): TITR (3.9–7.8 mmol/L) and TIR inversely associated with any-microvascular complication and with retinopathy; **the retinopathy (esp. background-DR) signal survives HbA1c adjustment** [cross-sectional-assoc · CONFIRMED]. Nuance: TIR–retinopathy reached significance only in the *fully-adjusted* model (OR 0.796), not HbA1c-only (0.909 NS); **severe/proliferative DR lost significance after HbA1c adjustment** — the beyond-HbA1c signal is driven by background DR. 2-week TITR snapshot, pre-AID, reverse causality not excluded.
- Shah/Beck 2024 (nested case-control, 71 incident-DR vs 92 controls, ≤7 yr retrospective CGM): per 5% TIR fall +18% odds; per 5% TITR fall +28%; per 5% TAR rise +20%; per 0.5% HbA1c rise +24% [cohort/case-control-assoc · CONFIRMED]. Magnitude comparable to HbA1c. **Caveat: TIR/TITR/TAR mutually correlated ≥0.97 → one collinear glucose-exposure signal, not three independent ones.**

**Registry dose-response & baselines:**
- Lind 2019 BMJ (n=10,398 Swedish NDR): any-DR OR 1.31 (1.05–1.64) at HbA1c 7.0–7.4% vs 6.5–6.9%; PDR OR 5.98 (2.10–17.06) at >8.6%; **severe-hypoglycaemia RR 1.34 (1.09–1.64) at <6.5%** [registry-confirmed · CONFIRMED]. The hypoglycaemia floor argues for **TIR/TBR targets rather than HbA1c minimisation** as the CGM-derived target.

**German-specific:**
- Hammes 2011 DPV-Wiss (n=8,784 DE/AT): any DR 27.4%, advanced 8.0% cross-sectionally; after 40 yr duration any 84.1%, advanced 50.2% [registry-confirmed · CONFIRMED]. Pre-CGM German baseline burden; not a CGM effect.

**Temporal trend (pre-CGM guardrail):**
- Nordwall 2011 Linköping: 20-yr severe DR fell 23–33%→18%→6% across diagnosis eras; HR 0.53 (1980–84) / 0.36 (≥1985) vs <1975 [cohort · CONFIRMED; HR point estimates PLAUSIBLE, not in abstract]. **Explicitly PRE-CGM general-care decline — the baseline trend CGM must beat, not evidence CGM works.**
- FinnDiane (same phenomenon, decomposed): decline "not accompanied by improvement in present HbA1c" — credited to fundus-photography screening from 1992, carb-counting, care access [registry-confirmed · CONFIRMED]. **This is counter-evidence against retinopathy CGM-attribution.**

**T2D contrast:** Lu 2018 (n=3,262 T2D): DR severity inversely correlated with sensor-TIR (r=−0.147, p<0.001; survives HbA1c adjustment, partially attenuated by glycaemic-variability adjustment) [cross-sectional-assoc · CONFIRMED]. **Do not read across to T1D.**

### 2.2 Nephropathy

**RCT / hard-endpoint (control-attributable, NOT CGM):**
- DCCT/EDIC albuminuria follow-up (de Boer IH et al., *Lancet Diabetes Endocrinol* 2014;2(10):793–800, PMC4215637) — **risk reductions with intensive vs conventional insulin therapy** (the two DCCT randomization arms), averaged over combined DCCT+EDIC follow-up: microalbuminuria −49% (32–62%, p<0.0001); macroalbuminuria −66% (50–78%); **impaired eGFR<60 −44% (12–64), p=0.011 significant; ESRD −40% (−33 to +73), p=0.21 NOT significant** (10 vs 16 events) [RCT · **CONFIRMED, full text verified 2026-07** (exact CIs + p-values checked against Table 2, combined DCCT+EDIC analysis)]. **The hard kidney-failure endpoint was underpowered — glycaemic causality is proven on the albuminuria/eGFR surrogate, not on ESKD.**

**CGM-era hard-endpoint (single cohort):**
- Kim 2026 (Korean NHIS, strict C-peptide/autoantibody T1D): ESKD aHR 0.43 (0.32–0.56), absolute 17.6→5.7/1,000 PY; age-matched sensitivity **strengthens** to 0.32 (0.20–0.49) [cohort-assoc · CONFIRMED]. **Major caveat: median FU ~1.6 yr → this reflects acute renal decompensation / AKI-from-DKA prevention, NOT slowed chronic GFR decline.** Observational with severe baseline imbalance (baseline ESKD 8.7% vs 2.4%, HTN 61% vs 35%) handled by Cox covariate adjustment only, not matching; immortal-time-bias risk unaddressed.

**Associational / surrogate — CORRECTED:**
- De Meulemeester 2024 nephropathy TITR: OR 0.799 is the **UNADJUSTED** estimate (it is sometimes misread as HbA1c-adjusted); +HbA1c-adjusted 0.899 (NS); fully-adjusted 0.900 (NS). **Nephropathy is an endpoint where the TITR signal is lost after HbA1c adjustment — it does NOT support CGM-derived nephropathy banding beyond HbA1c.**

**Registry trend & dynamics:**
- Toppe 2019 (Swedish, onset 0–34; *Diabetes Care* 42(1):27–31, PMID 30352897): cumulative ESKD 5.6% at 38 yr, declining across 1977–84 / 1985–90 / 1991–2001 onset cohorts (most recent lowest) [registry-confirmed incidence · 5.6%+direction **abstract-verified 2026-07**; **cohort-comparison CIs still OPEN** — paywalled full-text tables, needs PDF]. **PRE-CGM; attributed to RAAS blockade, BP/lipid control, earlier screening — general-care, not CGM.**
- FinnDiane review 2025: ~1/3 develop DKD; ~23% regress albuminuria stage (regressors approach never-progressor risk) [cohort-assoc · PLAUSIBLE]. Establishes albuminuria reversibility with glycaemic + BP control. **Down-weight flag:** the bridge to "CGM-driven modifiable lever" is unsupported inference — no CGM exposure in this evidence.

**German-specific (fragile):** Cross-registry comparison suggests DPV (DE/AT) micro-albuminuria and impaired-eGFR prevalence higher than Swedish NDR / US T1D-Exchange [registry · PLAUSIBLE, direction not verified on-file; confounded by definition/screening differences]. Usable only as a hypothesis that German baseline renal burden may be comparatively high.

**T2D contrast:** Yoo 2025 (n=1,274 T2D): CKD progression per +10% TIR aHR 0.90 (0.83–0.91); per +10% glucose-CV aHR 1.30 (1.07–1.59) [cohort-assoc · CONFIRMED; **CI data-integrity flag** — point estimate 0.90 sits at the upper CI bound, verify]. Only T2D microvascular signal; observational, 3-day CGM.

### 2.3 Neuropathy

**RCT / hard-endpoint (control-attributable):**
- DCCT: confirmed clinical peripheral neuropathy −64% at closeout (also cited −60% original combined) [RCT · CONFIRMED]. NOT CGM.
- Albers 2010 EDIC: DPN prevalence 25% (former intensive) vs 35% (conventional); incidence 22% vs 28%; **residual OR 1.17 (0.84–1.63), NS after baseline nerve-conduction adjustment** [RCT-derived · CONFIRMED]. The metabolic-memory effect attenuates to non-significance once baseline NCS is controlled — honest tempering of durability.
- Pop-Busui 2009 (DCCT/EDIC): incident **cardiac** autonomic neuropathy (CAN) −31%, OR 0.69 (0.51–0.93); abnormal R-R OR 0.70 (0.51–0.96) [RCT-derived · **CONFIRMED**, PMC-verified 2026-07, PMID 19470886]. NOT CGM. (Cardiac, not general cardiovascular, autonomic neuropathy.)

**Autonomic-neuropathy-as-predictor (underwriting-relevant):**
- Pop-Busui 2017: CAN at DCCT closeout → subsequent CVD event 25% (CAN) vs 10% (no CAN); unadjusted HR 2.79 (1.91–4.09); **fully-adjusted incl. HbA1c HR 1.53 (1.01–2.32, p=0.047)** [cohort · CONFIRMED]. CAN is an independent forward CVD/mortality risk marker — relevant to both mortality and BU underwriting. Not a CGM effect; a neuropathy-as-predictor datum.

**Associational / surrogate — DOWN-WEIGHTED:**
- De Meulemeester 2024 DPN OR 0.837 per +10% TITR: **overstated if read as HbA1c-independent.** The 0.837 is the **UNADJUSTED** value; after HbA1c adjustment DPN OR = 0.915 (0.772–1.086, NS), fully-adjusted 0.877 (NS). **The DPN/TITR signal does NOT survive HbA1c adjustment — the "beyond-HbA1c" property does not hold for neuropathy.** Present only as a crude association, never as HbA1c-independent.

**T1D+T2D-pooled contrast (not T1D-clean):**
- GV-by-CGM meta-analysis 2024 (9 studies, 3,649 patients, **pooled T1D+T2D**): higher glycaemic variability associated with DPN — SD OR 2.58 (1.45–4.57); MAGE 1.90 (1.01–3.58); MODD 2.88 (2.17–3.81) [assoc · PLAUSIBLE]. **Cannot be transferred to T1D-lead without T1D-only re-extraction**; mostly cross-sectional; GV collinear with mean glucose. Contrast/supporting only.

### 2.4 Diabetic foot syndrome (DFS) / amputation

**Registry trend (T1D):**
- Swedish NDR (n=46,088): any lower-extremity amputation 2.84 (2.32–3.36)/1,000 PY in 1998–2001 → 1.64 (1.38–1.90) in 2017–2019, **>40% decline** (2011–13 = 2.45) [registry-confirmed · CONFIRMED]. **CGM was not a modelled variable; CGM-attribution NOT established** — authors credit multifactorial care, glycaemic optimisation, rising eGFR, foot clinics.

**Risk-factor structure (the indirect causal chain):**
- Swedish NDR: HbA1c aHR 1.69 (1.63–1.76) per 10 mmol/mol; **11.97 (9.13–15.70) at HbA1c >82 mmol/mol** [registry-confirmed · CONFIRMED] — glycaemia is the dominant modifiable amputation lever (the glycaemia→amputation step, not CGM→amputation). Renal aHR 1.24 (1.21–1.26) per 10 ml/min eGFR fall; 5.78 (4.85–6.90) at eGFR<30 — the **second-strongest predictor and a confounder** for any clean CGM-attribution.
- German DPV (Eckert 2024): in T1D with vs without foot ulcer — neuropathy 70.3% vs 46.7%, PAD 37.6% vs 9.0%, nephropathy 46.7% vs 32.7% (all p<0.001); DFU prevalence 5.0%; amputation aHR by HbA1c 2.6 (7–<9%) / 3.4 (≥9%) [registry · CONFIRMED]. **HbA1c–DFU link present in T1D but not T2D** (correct T1D-specificity). Confirms glycaemia→neuropathy+PAD→ulcer→amputation chain.

**RCT upstream anchor:** DCCT/EDIC neuropathy (see §2.3) — closeout 9% vs 17%, EDIC 25% vs 35%, residual OR 1.17 NS [RCT · CONFIRMED]. Only RCT-grade proof lowering glucose prevents the DFS-precursor; CGM-relevance is extrapolation.

**Direct CGM→DFS evidence:** **ABSENT.** No RCT and no registry links CGM use to ulcer incidence or amputation. Only in-hospital observation (higher admission TIR → shorter stay after toe amputation, propensity-matched) [narrative-review evidence-gap · CONFIRMED gap; specific 2026 review citation PLAUSIBLE]. **Any CGM→amputation benefit must be framed as inferred via glycaemia/TIR.**

**Surrogate CGM link:** cross-sectional T1D (PMC10680248): per +10% TIR any-complication aOR 0.56 (0.37–0.87), microvascular 0.63 (0.41–0.95), retinopathy 0.74 (0.55–1.00); **neuropathy not estimable (4/161 events)** [cross-sectional-assoc · CONFIRMED]. Retinopathy-dominated, underpowered for foot outcomes.

**German national CONTRAST (quarantined):** Destatis/RKI 2015–2022 (all-diabetes, predominantly T2D): major amputations women 6.8→5.2, men 18.6→17.5 (plateau); **minor amputations rose in men 70.8→76.0 (+7.3%)**; strong deprivation gradient [registry-confirmed counts · CONFIRMED]. **Not CGM-attributable, not T1D-specific — do not cite German national amputation stats as CGM/T1D evidence.**

### 2.5 Cardiovascular disease

**RCT / hard-endpoint (control-attributable, NOT CGM):**
- DCCT/EDIC: ~17 yr any-CVD −42% (9–63, p=0.02), nonfatal MI/stroke/CV-death −57% (12–79, p=0.02); 30 yr any-CVD −30% (7–48, p=0.016), major CV −32% (−3 to 56, **p=0.07, borderline**) [RCT + observational extension · CONFIRMED]. The only RCT-grade hard-CV proof; HbA1c-mediated intensive insulin, not CGM. Effect attenuated at 30 yr as the conventional arm caught up.

**CGM-era hard-endpoint (single cohort, short-horizon):**
- Kim 2026 (Korean NHIS T1D): CVD event aHR 0.28 (0.23–0.33); age-matched 0.36 (0.29–0.46); first-event 0.37 (0.30–0.47); 74.3 vs 12.5/1,000 PY [cohort-assoc · CONFIRMED]. Single strongest modern CGM CV signal, but **1.6-yr median FU → acute-event prevention, not slowed atherogenesis;** confounding-by-indication.
- Kim within-user CVD hospitalisation −50.0% (0.06→0.03/person) [cohort within-subject · CONFIRMED]. **Down-weight note:** a claim that the paired design "removes selection bias" would be **overstated** — within-subject removes only time-invariant confounding; it does not control co-interventions (CGM often bundled with diabetes-education), secular trend, or regression-to-mean, and has no concurrent control arm. Read as "reduces, not eliminates, healthy-user confounding."

**Registry phenotype (the underwriting anchor, NOT CGM):**
- Hallström 2022 (Swedish NDR, N=45,575; Lancet Reg Health Eur 2022;21:100469, PMC9309414): AMI ~5× excess (3.30 [2.98–3.61] vs 0.66 [0.60–0.72]/1,000 PY, 2017–19); CV mortality 1.56 (1.36–1.77) vs 0.27 (0.23–0.30). **Critically: T1D with HbA1c <7.5% AND no cardiorenal complications → AMI excess disappears; ≥45 yr no-cardiorenal all-cause mortality 5.55 (4.51–6.60) vs controls 7.08 (6.75–7.40)** — i.e. the complication-free T1D subgroup reaches/undercuts the matched-control rate [registry-assoc · **CONFIRMED, full text verified 2026-07** (granular rates + CIs checked against full text)]. Describes a T1D phenotype with near-control risk, which is relevant to any low-loading band; it rests on one favourable subgroup slice, so keep as association.
- Rawshani 2019 Circulation: top modifiable predictors HbA1c > albuminuria > duration > LDL-C > SBP (near-linear HbA1c–outcome) [registry-assoc · PLAUSIBLE; LDL/SBP ordering endpoint-dependent, treat 4th/5th as approximate]. HbA1c is the top modifiable CV lever → a TIR-raising technology acts on the highest-leverage factor (mechanistic, itself associational).
- Rawshani 2018 Lancet: onset 0–10 yr CVD HR 11.44 (7.95–16.44), CV-mortality 7.38, all-cause 4.11; **LE loss 17.7 yr (women) / 14.2 yr (men)**; onset 26–30 yr CHD HR 6.08 [registry-confirmed · CONFIRMED]. Sizes the early-onset baseline burden; NOT CGM.
- Wei 2025 EHJ (adult-onset T1D, n=10,184): MACE HR 1.30 (1.17–1.45); population-attributable risk overweight/obesity 19.8%, HbA1c off-target 8.8%, smoking 8.4% [cohort-assoc]. Adult-onset carries only ~30% MACE excess, much attributable to modifiable factors where **weight/lifestyle dominate over glycaemia** — a well-controlled adult-onset subgroup could approach population MACE risk (hypothesis; no CGM data in Wei).

**Neuropathy→CV crossover:** CAN independently predicts CV events (Pop-Busui 2017, §2.3) — relevant to CV and mortality underwriting.

### 2.6 Acute events (DKA, severe hypoglycaemia)

**This is the causally cleanest class.**

**DKA — CGM-attributable, multi-design triangulation:**
- Kim 2026 between-group: DKA aHR 0.40 (0.33–0.48); age-matched 0.37 (0.26–0.52); first-event 0.40 (0.30–0.53); 35.3 vs 16.2/1,000 PY [cohort-assoc · CONFIRMED].
- Kim adherence dose-response: aHR 0.59 (0.48–0.73) at <70% days-covered vs **0.23 (0.18–0.30) at ≥70%** [cohort · CONFIRMED] → supports **adherence, not mere possession**, as the underwriting variable (mild caveat: adherence itself confounded by motivation).
- Kim within-user: DKA −60.0% (0.15→0.06), SH −61.5% (0.13→0.05), both p<0.001, both rtCGM and isCGM [cohort within-subject · CONFIRMED].
- DPV/Karges 2023 (n=32,117, DE/AT/CH/LU, age 1.5–25): **DKA CGM 3.72 (3.32–4.18) vs BGM 7.29 (6.83–7.78), adjusted IRR 0.51 (0.44–0.59)** [registry-confirmed · CONFIRMED]. Direct within-registry adjusted CGM-vs-BGM comparison; **paediatric/young-adult qualifier must travel** (not licensed to adult T1D).

**Severe hypoglycaemia — more mixed, adherence-conditional:**
- Kim between-group SH aHR 0.92 (0.77–1.10, **NS**); age-matched 1.03 (0.79–1.36, NS); significant only high-adherence first-event 0.75 (0.58–0.98) [cohort · CONFIRMED]. **The SH null is an honesty anchor: CGM is preferentially adopted by higher-SH-risk patients (confounding-by-indication) — overall SH benefit does not surface; it is adherence-conditional, not automatic.**
- DPV/Karges 2023: SH CGM 6.74 (5.90–7.69) vs BGM 8.84 (8.09–9.66), IRR 0.76 (0.64–0.91), ~−24% [registry-confirmed · CONFIRMED] — smaller than DKA, same direction, paediatric/young-adult.

**RCT hypoglycaemia proof (highest-risk subgroup):**
- HypoDE (Heinemann 2018, T1D MDI with impaired awareness/prior SH): biochemical hypo IRR 0.28 (0.20–0.39) = **−72%** (events/28 d 10.8→3.5 vs control 14.4→13.7); secondary −64% severe hypo, +40% awareness [RCT · CONFIRMED]. The causal anchor the Kim SH null cannot provide.
- GOLD (Ólafsdóttir 2018): nocturnal time <54 mg/dL −65%, <70 mg/dL −48%, daytime −40% [RCT surrogate · PLAUSIBLE, magnitudes not verified]. GOLD *does* have an SH-event endpoint (JAMA 2017, 1 vs 5 events) — the "−80% SH" figure is a **fragile small-count RCT signal**; treat as underpowered, do not headline.

**German paediatric registry (CGM-initiation):** Tauschmann M et al. 2020 DPV (*Diabetes Care* 2020;43(3):e40–e42, PMID 31969340, n=3,553): ≥1 DKA significantly lower at 6 mo (p=0.0055) and 12 mo (p=0.0143) vs pre-CGM baseline; SH also reduced [registry · **CONFIRMED, full text verified 2026-07**: this is Tauschmann et al. (DPV Initiative), not Karges; interior p-values P=0.0055 (6 mo) / P=0.0143 (12 mo) checked against the text. The Karges 2023 DPV paper above IS also confirmed and carries the same message].

**Case-fatality trend (anti-attribution flag):** Benoit 2018 MMWR (US, all-diabetes): DKA hospitalisation rose ~6.3%/yr (2009–14) while **in-hospital case-fatality FELL 1.1%→0.4%** (2000–14) [registry · CONFIRMED]. **Case-fatality decline is general acute-care improvement, NOT CGM (predates mass uptake); CGM's role is on incidence/recurrence, not on how lethal an admitted DKA is.**

**Dead-in-bed:** ~5–6% of T1D deaths <40 yr, ~10× sudden-death excess, nocturnal-hypoglycaemia→arrhythmia mechanism [associational/mechanistic · PLAUSIBLE]. **The ~6% figure is itself flagged requires-verification; the better-sourced repo anchor is Tu/Secrest 2011 (2.8% of deaths overall, 16.7/100,000 PY).** Mechanistically CGM-preventable via nocturnal alerts but **no RCT is powered on this hard endpoint; deaths persist despite CGM (alarm fatigue).** Remains inference.

**AID tier:** CLIO Control-IQ (observational): adults DKA 1.46 vs 9.81, SH 9.77 vs 29.49; children DKA 1.93 vs 12.81, SH 9.31 vs 19.31/100 PY (all p<0.01) [cohort vs **historical** T1D-Exchange 2016–18 control · numbers CONFIRMED, causal magnitude is the weakest link — secular improvement inflates apparent effect; treat rate ratios as descriptive]. AID pivotal trials (DCLP3/Control-IQ) were powered on TIR; acute events too rare to test.

**T2D-insulin CONTRAST:** MOBILE (basal insulin, n=175): HbA1c 9.1→8.0% (CGM) vs 9.0→8.4% (BGM), Δ −0.4 pp — **surrogate only, not powered on SH/DKA** [RCT · CONFIRMED]. Acute-event benefit is **not transportable from T1D to T2D-insulin** on current RCT evidence.

---

## 3. Registry time-trends — has incidence fallen, and how much is CGM?

| Endpoint (T1D) | Trend | Magnitude | Attribution verdict |
|---|---|---|---|
| Severe/proliferative retinopathy | ↓ | 20-yr cum. 23–33%→6% (Nordwall/FinnDiane) | **General-care, NOT CGM** — FinnDiane: decline "not accompanied by HbA1c improvement"; screening/carb-counting [CONFIRMED guardrail] |
| Amputation | ↓ | 2.84→1.64/1,000 PY, >40% (Swedish NDR) | **General-care secular** — CGM not modelled; foot clinics + risk-factor mgmt [CONFIRMED] |
| Diabetic retinal disease incidence | ↓ | 55.1→39.2/1,000 PY, ~29% (2016–22, VanderBeek, US **T1D subgroup**) | General "advances in care"; CGM not isolated; claims-database code-based [CONFIRMED — cite T1D subgroup only, never all-diabetes headline which rose] |
| CVD / all-cause & CV mortality | ↓ | Improved by later diagnosis cohort (Pittsburgh EDC: all-cause p=0.009, CV p=0.04) | **NOT glycaemia-explained** — adjusting for HbA1c/BMI/smoking/BP/lipids left results largely unchanged; intensive-therapy uptake rose 5.1%→63.0% yet did not account for gains [CONFIRMED] |
| DKA | ↓ | Adjusted IRR 0.51 CGM-vs-BGM (DPV/Karges 2023) | **CGM-ATTRIBUTABLE** — direct adjusted within-registry comparison [CONFIRMED] |
| Severe hypoglycaemia | ↓ | Adjusted IRR 0.76 CGM-vs-BGM (DPV) | **CGM-ATTRIBUTABLE** (smaller, adherence-conditional in adult cohorts) [CONFIRMED] |

Background context: Scotland SCI-Diabetes HbA1c moved only 8.7%→8.4% over 12 yr [registry-confirmed] — mean glycaemia barely shifted while chronic complications fell, which is *why* the chronic decline attributes to non-glycaemic general care, not to a control (hence CGM) mechanism. **The decomposing registries (FinnDiane, Pittsburgh EDC) are the single most important honesty guardrails: they actively refute a glycaemia/CGM attribution for chronic-endpoint declines.**

**Verdict:** chronic-endpoint incidence has genuinely fallen, but the CGM-attributable fraction is essentially undecomposed and, where decomposed, small-to-none. **Acute-endpoint decline is the only trend with a clean, adjusted, within-registry CGM signal.**

---

## 4. The proven-vs-associational boundary (what a reinsurer can rely on)

**Tier A — RCT-grade, can rely on (but note the lever):**
- Glycaemic control cuts hard microvascular endpoints and CVD (DCCT/EDIC), with durable metabolic memory. **Lever proven = intensive insulin therapy targeting HbA1c, NOT CGM.**
- CGM reduces acute hypoglycaemia exposure in high-risk MDI T1D (HypoDE IRR 0.28). **RCT-grade and CGM-attributable — but the endpoint is biochemical/severe hypoglycaemia, an acute event, not a chronic complication.**
- CGM improves surrogate glycaemia (HbA1c/TIR/TBR) in both T1D and T2D-insulin (DIAMOND, GOLD, MOBILE, Jancev meta). Surrogate only.

**Tier B — registry-confirmed & CGM-attributable (adjusted, not randomised):**
- DPV/Karges 2023: DKA IRR 0.51, SH IRR 0.76 CGM-vs-BGM (paediatric/young-adult T1D).
- Kim 2026 acute-event and short-horizon hard-endpoint hazards (DKA 0.40, CVD 0.28, ESKD 0.43) — **but short FU means these are dominated by acute-decompensation prevention, and confounding-by-indication is unresolved.**

**Tier C — associational / surrogate bridge (cannot rely on as causal):**
- TIR/TITR → complications. **Endpoint-selective after HbA1c adjustment** (De Meulemeester 2024, the key sensor-CGM cross-section):
  - Survives HbA1c adjustment → **retinopathy (background DR), any-microvascular aggregate, CVA.** These support a beyond-HbA1c prognostic channel.
  - Does NOT survive → **nephropathy (REFUTED — dropped), peripheral neuropathy (OVERSTATED — down-weighted), severe/proliferative DR.**
- The two DCCT reanalyses disagree: Beck 2019 shows a strong crude TIR–complication gradient (retinopathy +64% per −10% TIR); **Lachin 2022** (PMID 35972222; first author Lachin, not Beck — it rebuts a prior Beck analysis) finds it largely absorbed by HbA1c (adjusted retinopathy HR 1.12 [1.00–1.26, p=0.042]; microalbuminuria 1.11 [0.95–1.30] NS) [**CONFIRMED, PMC-verified 2026-07**]. The authors state "HbA1c… remains the preferred outcome". **Crucial caveat**: their exposure is *estimated* TIR (eTIR) from sparse 1980s–90s 7-point capillary profiles, **not sensor CGM TIR** — so "HbA1c beats CGM TIR" is an extrapolation, and does not settle whether sensor CGM adds information (real CGM captures variability/hypoglycaemia a 7-point profile cannot).

**Tier D — mechanistic inference only (do not rely on):**
- CGM → hard chronic complication. **No RCT closes this loop.** Every pivotal CGM/AID RCT stops at surrogates; the claim chains an RCT-proven first leg (CGM→control) to an RCT-proven third leg (control→complications) across an associational bridge (TIR→complications) that is itself endpoint-selective.
- Dead-in-bed CGM-preventability; CGM→amputation; FinnDiane albuminuria-regression as a "CGM lever."

**One-line boundary:** a CGM-based score is defensible as (i) a proven near-real-time **acute-risk** modifier, and (ii) a **prognostic biomarker** carrying beyond-HbA1c information *for retinopathy and mortality/CV, not for nephropathy or neuropathy*. It is **not** a proven causal reducer of hard chronic microvascular endpoints — that leg is DCCT/EDIC control-benefit plus inference.

---

## 5. Highest-value primary sources to acquire next + explicit gaps

**⚠ The load-bearing gap — no long-term CGM → hard-endpoint data (mortality / disability), verified OPEN mid-2026.** Ten years post-G-BA, no study links CGM *use* vs non-use to mortality or disability/BU at ≥3-year follow-up. Mortality has only three converging short-window cohorts (Kim 2026 T1D aHR 0.38 / median 1.6 y (mean 1.9 y); Reaven 2025 insulin-T2D HR 0.79 / 18 mo; Narasaki 2026 dialysis HR 0.83 / ~2.6 y — the latter two are *contrast* populations); disability/BU is completely unstudied. Full statement: `study_durations.md` §"Evidence gap"; a linkage design to close it is in `../research_proposal_cgm_bu_gkv.md`.

**Verification status after the 2026-07 pass (items 1–7; only Toppe cohort-comparison CIs remain open):**
1. ✅ **DCCT/EDIC albuminuria follow-up** — de Boer IH et al., *Lancet Diabetes Endocrinol* 2014;2(10):793–800, PMC4215637. Micro −49% (32–62, p<0.0001), macro −66% (50–78), **eGFR<60 −44% (12–64, p=0.011, significant), ESRD −40% (−33 to +73, p=0.21, NOT significant, 10 vs 16 events)** (§2.2). Distinct from the 2011 NEJM GFR-decline paper.
2. ✅ **Hallström 2022** *Lancet Reg Health Eur* (PMC9309414): AMI 3.30 (2.98–3.61) vs 0.66 (0.60–0.72), CV mortality 1.56 vs 0.27, and the phenotype anchor 5.55 (4.51–6.60) vs 7.08 (6.75–7.40)/1,000 PY with CIs (§2.5).
3. ✅ **DPV CGM-initiation paper (n = 3,553)** is Tauschmann M et al., *Diabetes Care* 2020;43(3):e40–e42, PMID 31969340 (not Karges). Interior p = 0.0055 (6 mo) / 0.0143 (12 mo) checked against the text. Karges 2023 DPV (within-registry DKA IRR 0.51 / SH IRR 0.76) is the headline anchor.
4. ✅ **Pop-Busui 2009** *Circulation* 2009;119(22):2886–2893 (PMID 19470886): incident **cardiac** autonomic neuropathy OR 0.69 (0.51–0.93, −31%); abnormal R-R variation OR 0.70 (0.51–0.96).
5. ✅ **Lachin 2022 DCCT reanalysis**: Lachin JM, Bebu I, Gao X, Nathan DM, Zinman B, *Diabetes Care* 2022;45(10):2445–2448 (PMID 35972222). Retinopathy HR **1.12 (1.00–1.26, p=0.042)** per 10% lower **eTIR**; microalbuminuria 1.11 (0.95–1.30, p=0.191, NS). The exposure is *estimated* TIR from sparse 1980s–90s capillary profiles, **not sensor CGM TIR**, so "HbA1c beats CGM TIR" is an extrapolation.
6. ◐ **Toppe 2019** *Diabetes Care* 42(1):27–31 (PMID 30352897): the 5.6% ESKD at 38 yr and the declining-cohort direction (1977–84 / 1985–90 / 1991–2001, most recent lowest) are verified from the abstract. **Cohort-comparison CIs remain OPEN** (they are only in the paywalled full-text tables).
7. ✅ **Cross-registry renal** — Dena M, Svensson A-M, Eeg-Olofsson K, et al. *Diabetes Therapy* 2021;12(12):3093–3105 (PMID 34697764; PMC8586278; open access). **DPV highest** on all three endpoints: microalbuminuria 19.1% (DPV) vs 12.6% (NDR) vs 7.1% (T1DX); macroalbuminuria 5.4% vs 4.1% vs 1.2%; eGFR<60 17.3% (DPV highest). DPV = Austria/Germany, not Germany alone. Exact CI bounds are the softer part of the extraction.

**Explicit evidence gaps (structural, not fixable by retrieval):**
- **No CGM/AID RCT with a hard micro-/macrovascular endpoint exists** for T1D — the central gap. Any CGM→chronic-complication claim is inference.
- **No RCT or registry links CGM to foot-ulcer or amputation endpoints** (DFS is entirely upstream-inferred).
- **No CGM RCT powered on severe-hypoglycaemia *events*** at scale (HypoDE primary is biochemical; GOLD SH is 1-vs-5, underpowered); Kim between-group SH is null.
- **No RCT powered on dead-in-bed / sudden-death** hard endpoint.
- **T2D microvascular: zero RCTs** (Jancev meta: no trial reported microvascular data) — T2D hard-outcome evidence is entirely observational (Reaven aHR 0.79, Cai TITR-mortality, Karter, Yoo) and healthy-user-biased; keep strictly as CONTRAST.
- **T1D-only re-extraction of the GV–neuropathy meta-analysis** needed before any use (currently pooled T1D+T2D).
- **Kim 2026's short follow-up (~1.6 yr)** means its impressive hard-endpoint hazards (CVD 0.28, ESKD 0.43) cannot speak to slowed *chronic* progression — a longer-horizon CGM cohort with chronic-endpoint FU is the missing evidence for the chronic-complication claim.