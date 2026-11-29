# Detailed Analysis — Wilmot EG et al. (FreeDM2 Study Group), *Lancet Diabetes Endocrinol* 2026

**Citation**: Wilmot EG, Moore P, Sathyapalan T, Choudhary P, Lim JZM, Neupane S, Crabtree TSJ, Iqbal A, Evans ML, Rayman G, Price HC, Ajjan RA, Cheah YS, Lumb A, Mostafa S, Malik I, Cranston I, Min T, Jude EB, Seechurn S, McLaren J, Barnard-Kelly K, Yates T, Elliott RA, Leelarathna L; on behalf of the FreeDM2 Study Group. *Continuous glucose monitoring versus self-monitoring of blood glucose in individuals with type 2 diabetes: a randomised, multicentre, open-label, superiority trial.* Lancet Diabetes Endocrinol 2026;14:463–474. DOI [10.1016/S2213-8587(26)00076-8](https://doi.org/10.1016/S2213-8587(26)00076-8). Published online 2026-04-23. **PubMed 42035781** [confirm]. ClinicalTrials.gov **NCT05944432** (complete).

**License**: ***Open Access under CC BY 4.0***.

**Source for this memo**: open-access full text of the paper.

**Funding & COI**: Funded by **Abbott Diabetes Care**. *"The sponsor was involved in study design in collaboration with the FreeDM2 investigator team and provided study materials. The sponsor was involved in study monitoring, data collation, and analysis. The sponsor also funded medical writing services and gave approval to submit for publication."* Sponsor involvement is more extensive than in many investigator-initiated trials but the trial steering committee was independent and the data verification rests with EGW and LL. The author group declares extensive consulting/honoraria/advisory-board ties to Abbott and to competitors (about two pages of COI statements). The design (RCT, intent-to-treat, multiple imputation, hierarchical testing) is sound; the sponsor's role in analysis and the COI density should be declared when the paper is cited.

**Position in the evidence base**: this is a **statistically significant HbA1c result** of the kind the Polonsky 2025 IGMSS RCT could not deliver because of underpowering. Same population qualifier (T2D, CGM-naive equivalent, no fast-acting insulin) but with n = 303 instead of 110, a modern-therapy backbone (basal insulin + SGLT2i / GLP-1 RA), and 32-week observation. It strengthens the T2D side of Link 1 in the BU brief (§2.1).

**Relationship to the existing T2D-CGM-RCT literature**:
- **MOBILE (Martens 2021, JAMA)** — earlier basal-insulin RCT; only 27 % on SGLT2i / GLP-1 RA. HbA1c diff at 8 mo: −0.4 %. FreeDM2 confirms and extends with 95 % on modern agents.
- **Polonsky 2025 IGMSS RCT (JDST)** — see [`polonsky_2025_jdst_analysis.md`](polonsky_2025_jdst_analysis.md). n = 110; underpowered for HbA1c (between-group p = 0.170). FreeDM2 shows a significant HbA1c effect in the same direction.
- **Polonsky 2026 EDM (DCGMP real-world)** — see [`polonsky_2026_edm_analysis.md`](polonsky_2026_edm_analysis.md). n = 115 observational, no control arm. FreeDM2 provides the RCT-grade evidence the DCGMP observational design couldn't.

Together the four papers form a CGM-in-T2D-not-on-fast-acting-insulin evidence cluster (all T2D; none addresses hard endpoints).

---

## 1. Headline findings

### 1.1 Trial design and population

| Item | Value |
|---|---|
| Design | **RCT, open-label, parallel-group, superiority, 2:1 randomisation (CGM:SMBG)** |
| Setting | **24 primary and secondary care centres in the UK** |
| Recruitment | 26 Jul 2023 – 31 Jan 2025 |
| Final 32-week endpoint | 12 Nov 2025 |
| Inclusion | Adults ≥ 18 y; T2D ≥ 1 year; baseline HbA1c **7.5–11.0 %**; managed with **basal insulin + SGLT2 inhibitor and/or GLP-1 RA and/or dual GIP/GLP-1 RA** for ≥ 3 months |
| Exclusion | Fast-acting insulin (MDI or pump); recent CGM use; pregnancy; inability to intensify glucose-lowering treatment |
| Enrolled / randomised | 469 screened → 329 eligible baseline → **303 randomised** (CGM n = 198, SMBG n = 105) |
| Devices | CGM arm: **FreeStyle Libre 3 with optional alarms** (Abbott); SMBG arm: continuation of own device |
| **Two-phase design** | **Phase 1 (wk 1–16)**: self-management with self-directed basal-insulin titration. **Phase 2 (wk 17–32)**: clinician-supported management with therapy intensification per national guidance |
| Primary outcome | HbA1c at 16 weeks (between-group adjusted difference) |
| Key secondary outcome | HbA1c at 32 weeks |
| Estimand | Treatment policy (primary) — outcomes assessed regardless of trial-product discontinuation |
| Statistical engine | Linear mixed model + multiple imputation chained equations (MICE) under MAR; SAS v9.4 |
| Power calc | Powered for 0.35 % HbA1c diff at α = 0.05, SD 1.0, correlation 0.51; n = 216 needed, 270 randomised with attrition margin |
| Retention | CGM 96 % (190/198) at 16 wk, 96 % (190/198) at 32 wk; SMBG 91 % (96/105) at 16 wk, 90 % (94/105) at 32 wk |
| CGM-arm device adherence | **Median 97.6 %** sensor use Phase 1; **98.2 %** Phase 2 |

### 1.2 Baseline characteristics (Table 1)

| Variable | CGM (n=198) | Control (n=105) |
|---|---|---|
| Age | 61.2 ± 10.2 y | 59.8 ± 9.1 y |
| Female | 33 % | 31 % |
| **White** | **80 %** | **91 %** *(only baseline imbalance — CGM arm more ethnically diverse)* |
| Asian/Asian British | 12 % | 7 % |
| BMI | 31.0 ± 5.6 kg/m² | 31.3 ± 5.7 kg/m² |
| **T2D duration** | 17.1 ± 6.6 y | 15.9 ± 7.4 y |
| Insulin duration | 6.5 ± 6.6 y | 5.1 ± 5.3 y |
| Basal insulin dose | 33.3 ± 20.4 IU/day | 35.5 ± 32.8 IU/day |
| **SGLT2 inhibitor** | **88 %** | **86 %** |
| Metformin | 88 % | 82 % |
| Sulfonylurea | 33 % | 33 % |
| **GLP-1 RA or dual GIP/GLP-1 RA** | **26 %** | **27 %** |
| Baseline HbA1c | **8.8 ± 1.0 %** | **8.8 ± 1.1 %** |
| Baseline TIR (3.9–10.0 mmol/l) | 39.7 % | 41.9 % |
| Baseline TITR (3.9–7.8 mmol/l) | 18.6 % | 20.2 % |
| Baseline TAR > 13.9 mmol/l | 25.2 % | 24.3 % |

No clinically meaningful baseline imbalance beyond the ethnicity skew.

### 1.3 Primary and key secondary outcome — HbA1c (Table 2)

| Timepoint | CGM (n) | Control (n) | Adjusted between-group difference (95 % CI) | p |
|---|---|---|---|---|
| Baseline | 8.8 % (188) | 8.8 % (102) | — | — |
| **16 weeks (primary)** | **8.0 % (170)** | **8.7 % (86)** | **−0.6 % (−0.8 to −0.3)** | **< 0.0001** |
| **32 weeks (key secondary)** | **7.8 % (178)** | **8.3 % (88)** | **−0.5 % (−0.7 to −0.2)** | **< 0.0001** |

The effect **exceeds the 0.35 % minimal clinically important difference** specified in EMA guidelines, and is robust to multiple-imputation and product-adherence sensitivity analyses (appendix pp 34–35).

### 1.4 HbA1c-target attainment (Table 2)

| Target | 16 wk CGM | 16 wk SMBG | OR (95 % CI) | p |
|---|---|---|---|---|
| **HbA1c ≤ 7.0 %** | **15 %** | 2 % | **9.11 (2.00–41.46)** | **0.0045** |
| HbA1c ≤ 7.5 % | 34 % | 17 % | 2.69 (1.36–5.31) | 0.0045 |
| HbA1c ≤ 8.0 % | 59 % | 35 % | 3.44 (1.86–6.34) | < 0.0001 |
| **HbA1c ↓ ≥ 0.5 %** | **65 %** | **27 %** | **7.38 (3.76–14.49)** | **< 0.0001** |
| HbA1c ↓ ≥ 1.0 % | 41 % | 19 % | 3.87 (1.91–7.85) | 0.0002 |

At 32 weeks, attainment proportions converge somewhat as the control arm catches up under clinician-supported intensification, but absolute differences remain meaningful (e.g. HbA1c ≤ 7.5 %: 39 % CGM vs 25 % SMBG, OR 2.14, p = 0.014).

### 1.5 CGM-derived secondary outcomes (Table 2)

| Outcome | Baseline CGM | Wk 16 CGM | Wk 32 CGM | Wk 16 adj diff | Wk 32 adj diff |
|---|---|---|---|---|---|
| **TIR (3.9–10.0 mmol/l)** | 39.7 % | **54.0 %** | **60.2 %** | **+10.4 % (p < 0.0001)** | **+10.6 % (p = 0.0004)** |
| **TITR (3.9–7.8 mmol/l)** | 18.6 % | 28.2 % | **33.9 %** | +5.9 % (p = 0.0064) | +5.9 % (p = 0.023) |
| TAR > 13.9 mmol/l | 25.2 % | 14.8 % | 11.4 % | −9.7 % (p < 0.0001) | −9.2 % (p < 0.0001) |
| TAR > 16.7 mmol/l | 11.3 % | 5.7 % | 3.7 % | −6.6 % (p < 0.0001) | −6.4 % (p < 0.0001) |
| **TBR < 3.9 mmol/l** | **0.5 %** | **0.4 %** | **0.5 %** | n.s. (Wilson 95 % CI in safety, table 3) | n.s. |
| TBR < 3.0 mmol/l | 0.1 % | 0.0 % | 0.1 % | n.s. | n.s. |
| Mean glucose | 11.5 mmol/l | 10.2 | 9.7 | −1.1 (p < 0.0001) | −1.1 (p = 0.0001) |
| Glucose SD | 3.30 | 2.93 | 2.74 | −0.42 (p < 0.0001) | −0.29 (p = 0.0032) |
| Glucose CV | 29.0 % | 28.6 % | 28.3 % | −1.0 (p = 0.061) | n.s. |

**The CGM arm reaches TIR 60 % by 32 weeks**, materially above the international consensus ambitious target. **Hypoglycaemia (TBR) does not increase** — this is the key safety finding for discussing higher TIR targets in a Green-vs-Amber band design (T2D, 32 weeks).

### 1.6 Behaviour-change mediation

**Phase 1 (self-management, weeks 1–16)** — *no clinical staff therapy changes*:

- **Total daily insulin dose**: no between-group difference (CGM Δ +2.8 IU/day, SMBG Δ +0.9 IU/day, adj diff −0.1, p = 0.92)
- **Non-insulin medication changes**: no between-group difference
- **Implication**: The 0.6 % HbA1c benefit at week 16 was **achieved through lifestyle/behaviour change, not pharmacology**.
- **Accelerometer evidence**: Significant increase in total daily activity in CGM group (adjusted diff **+1.1 mg/day**, 95 % CI 0.1–2.1); +12.1 min/day light-intensity activity
- **Diet quality** (UK Diabetes and Diet Questionnaire): significantly improved at week 16 in CGM arm
- At week 32: between-group activity and diet differences attenuate (no longer significant); clinician-led intensification likely masks lifestyle effects.

**Phase 2 (clinician-supported, weeks 17–32)**:

- **4× more prandial insulin initiation in CGM arm** (25/190 [13 %] vs 3/94 [3 %]; OR 4.64, 95 % CI 1.35–15.91)
- **No between-group difference** in GLP-1 RA initiation (17 % vs 22 %), body weight, BMI, or blood pressure
- **The clinician-led benefit in CGM arm is from prandial-insulin escalation**, enabled by CGM-data visibility of postprandial glucose excursions

### 1.7 Patient-reported outcomes

- **Glucose Monitoring Satisfaction Survey** (Polonsky 2015, ref [18]): significant improvements in all subdomains (openness, emotional burden, behavioural burden, worthwhileness) in CGM arm at both 16 and 32 wk
- **Hypoglycaemia Confidence Scale** (Polonsky 2017, ref [20]): significantly improved in CGM arm
- **Sleep satisfaction**: improved at 32 wk in CGM arm (not at 16 wk)
- **Hypoglycaemia Fear Survey-II worry subscale**: no between-group difference (no fear-of-hypo benefit, though objective TBR was already minimal)

### 1.8 Safety (Table 3)

| Event | CGM (n=199) | Control (n=104) |
|---|---|---|
| Any adverse event | 75 % (149/199) | 74 % (77/104) |
| Serious adverse event | 7 % (14/199) | 8 % (8/104) |
| **Deaths** | **1** (ischaemic heart disease; non-device-related) | 0 |
| **Severe hypoglycaemia** | **0** | **2 episodes** (same participant) |
| Significant ketosis / HHS | 0 | 0 |
| **Device-related adverse events** | 18 % (35/199; mostly mild skin reactions: erythema, itching, bleeding, bruising, pain) | 8 % (8/104) |

No safety signals against CGM. The slight excess of device-related skin reactions is the expected pattern for sensor-based CGM and is not safety-disqualifying.

---

## 2. Methods — what matters

### 2.1 Hierarchical testing procedure

Primary outcome at 16 weeks tested first; key secondary (HbA1c at 32 weeks) tested only if primary significant — proper multiplicity control via hierarchical testing (Dmitrienko 2013, ref [23]). No further multiplicity adjustment for additional secondary outcomes — ~ 30+ secondary tests reported; some marginal-significance findings may be false positives.

### 2.2 Estimand structure

- **Treatment policy (primary) estimand**: outcomes assessed for all randomised participants regardless of trial-product discontinuation. ITT in the strictest sense.
- **Treatment product (secondary) estimand**: counterfactual — what would have happened under full adherence. Differed from treatment-policy in 1 control participant (CGM-using by error) + 10 CGM participants (< 70 % device use in Phase 1).

Results robust to both estimands.

### 2.3 Sample size

Powered for 0.35 % HbA1c diff at α = 0.05, SD 1.0, baseline–16-wk correlation 0.51. Required 216 participants; targeted 270 with 20 % attrition buffer; **achieved 303 randomised** — over-recruited and thus over-powered for the primary outcome.

### 2.4 What is NOT in the study

- **No hybrid closed-loop / AID participants** (population was MDI-equivalent on basal insulin only).
- **No T1D participants**.
- **No fast-acting insulin users**.
- **No long-term follow-up beyond 32 weeks** — durability question open.
- **No detailed mediator analysis** (the authors explicitly note the diet/activity measurement tools may be insensitive to subtle changes).
- **No comparison against modern hybrid AID** — would have required a third arm.

---

## 3. Strengths

1. **Largest CGM-vs-SMBG RCT in T2D on basal insulin + modern agents** — closes the evidence gap left by MOBILE 2021 (only 27 % on modern agents) and Polonsky 2025 (underpowered).
2. **Two-phase design** (self-management → clinician-supported) is a methodologically clean way to separate the *direct device effect* (Phase 1) from the *device-enabled clinician intervention effect* (Phase 2).
3. **Properly powered for HbA1c** — n = 303 vs Polonsky 2025's n = 110. Clarifies the between-group HbA1c effect.
4. **High retention** (96 % CGM-arm, 90 % control-arm at 32 weeks) for a 32-week trial.
5. **High device adherence** (97.6 % sensor use in Phase 1, 98.2 % in Phase 2) — the result is not noise.
6. **Diverse UK recruitment** — 24 primary + secondary care centres, primary-care-heavy recruitment, **16 % non-White** (more diverse than US online-recruited cohorts).
7. **Open Access under CC BY 4.0.**
8. **Independent trial steering committee** — sponsor involvement bounded by external oversight.
9. **HbA1c effect (−0.6 %) materially exceeds EMA's MCID threshold of 0.35 %** — clinically and regulatorily meaningful.
10. **No hypoglycaemia increase** — TBR < 3.9 mmol/l unchanged at 0.4–0.5 %. This supports the safety of higher TIR in this population (T2D, 32 weeks).
11. **First quantitative evidence of behaviour-mediated benefit in this population** — Phase 1 with unchanged insulin doses isolates the lifestyle-mediated effect.

## 4. Limitations

The paper's own limitations:

1. **Open-label design** — intrinsic to device trials; cannot blind participants once randomised.
2. **GLP-1 RA shortage during study** — UK prescribing restrictions slowed recruitment and may have constrained Phase 2 therapy intensification options.
3. **32-week observation window** — long-term durability question open (the 20 % HbA1c ≤ 7 % attainment at end suggests further upside potential).
4. **Mediator-analysis sensitivity** — diet/activity measurement tools may lack granularity to fully characterise the behaviour-change mechanism.

Additional assessments:

5. **Abbott funding + dense industry author ties** — methodologically robust but the COI density is notable. The COI should be declared when the paper is cited.
6. **84 % White** — more diverse than US studies but still skewed; transportability to diverse European populations (incl. German) requires the qualifier.
7. **67 % male** — sex-skewed; the sex-stratified effect is not separately analysed.
8. **2:1 randomisation** — favours CGM arm power; the SMBG arm at n = 105 is smaller than ideal for stable variance estimation.
9. **No multiple-testing correction beyond the hierarchical primary-secondary structure** — the ~ 30 secondary outcomes include some marginal-significance findings (e.g. CV at 16 wk p = 0.061) that should not be over-emphasised.
10. **The behaviour-change mediator analysis is exploratory, not pre-specified**. The Phase 1 isolation is compelling but the paper itself notes that no single mediator accounted for the magnitude of glycaemic improvement.
11. **No participant-level cost data in this paper**. A separate health-economic analysis is promised.
12. **Not transportable to T1D** — the strongest qualifier. The CGM effect in T2D-on-basal-insulin is mechanistically distinct from the T1D mortality-mediated effect that anchors Kim 2026 / Wei 2025 in the mortality brief.

---

## 5. Use in the briefs

### 5.1 Numbers to use

| Use | Number | Source |
|---|---|---|
| **Headline HbA1c between-group effect at 16 wk (primary)** | **−0.6 % (95 % CI −0.8 to −0.3), p < 0.0001** | Table 2 |
| **HbA1c between-group effect at 32 wk (key secondary)** | **−0.5 % (95 % CI −0.7 to −0.2), p < 0.0001** | Table 2 |
| **OR for HbA1c ≤ 7.0 % attainment at 16 wk** | **9.11 (2.00–41.46), p = 0.0045** | Table 2 |
| OR for HbA1c ≥ 0.5 % reduction at 16 wk | 7.38 (3.76–14.49), p < 0.0001 | Table 2 |
| TIR 3.9–10.0 mmol/l: CGM arm baseline → 32 wk | 39.7 % → **60.2 %** | Table 2 |
| **TIR adjusted between-group difference at 16 / 32 wk** | **+10.4 / +10.6 %, p < 0.0001 / 0.0004** | Table 2 |
| TITR 3.9–7.8 mmol/l: CGM arm baseline → 32 wk | 18.6 % → 33.9 % | Table 2 |
| TBR < 3.9 mmol/l: CGM arm at 32 wk | 0.5 % (unchanged from baseline; n.s. vs SMBG) | Table 2 |
| TAR > 13.9 mmol/l: between-group diff at 32 wk | −9.2 % (p < 0.0001) | Table 2 |
| Phase 1 (wk 1–16) insulin dose between-group diff | not significant (adj diff −0.1 IU/day) | Table 2 |
| Phase 1 activity: total daily activity adj diff | **+1.1 mg/day (95 % CI 0.1–2.1)** | Body §Results |
| Phase 2 prandial insulin initiation OR | **4.64 (1.35–15.91)** | Body §Results |
| Severe hypoglycaemia events: CGM vs control | **0 vs 2 (same participant in control)** | Table 3 |

### 5.2 Suggested wording

> A 32-week multicentre RCT of real-time CGM (FreeStyle Libre 3) vs SMBG in adults with T2D on basal insulin plus modern therapies (SGLT2 inhibitors or GLP-1 / dual GIP-GLP-1 receptor agonists) at 24 UK primary and secondary care centres (Wilmot et al., *Lancet Diabetes Endocrinol* 2026; n = 303, 2:1 randomisation, Abbott-funded, Open Access CC BY 4.0) demonstrated significantly greater HbA1c reduction in the CGM arm: **adjusted between-group difference −0.6 percentage points at 16 weeks (95 % CI −0.8 to −0.3, p < 0.0001) and −0.5 percentage points at 32 weeks (95 % CI −0.7 to −0.2, p < 0.0001)** — well above the EMA's 0.35 percentage-point MCID threshold. Time in range (3.9–10.0 mmol/l) rose from 40 % to 60 % in the CGM arm (between-group adjusted difference +10 percentage points at both 16 and 32 weeks). Hypoglycaemia did not increase (TBR < 3.9 mmol/l unchanged at 0.5 %); the only severe hypoglycaemia events occurred in the SMBG arm. The trial's unique two-phase design isolates the mechanism: in **Phase 1** (weeks 1–16, self-management with self-directed basal-insulin titration), total daily insulin doses did not differ between groups (adjusted diff −0.1 IU/day, n.s.), with the glycaemic benefit driven by lifestyle/behaviour change — significantly increased physical activity (adjusted diff +1.1 mg/day total acceleration, p < 0.05; +12 min/day light-intensity activity) and improved diet quality. In **Phase 2** (weeks 17–32, clinician-supported), CGM-data visibility enabled 4-fold greater prandial-insulin initiation (OR 4.64, 95 % CI 1.35–15.91) — a clinician-intervention-effect that compounds the self-management effect. **FreeDM2 shows a significant HbA1c effect where the Polonsky 2025 IGMSS RCT was inconclusive** (n = 110, underpowered for HbA1c; see [`polonsky_2025_jdst_analysis.md`](polonsky_2025_jdst_analysis.md)) with the same directionality and the same population qualifier: T2D, CGM-naive, no fast-acting insulin, but with modern (2026 standard-of-care) pharmacotherapy backbone. Population qualifier: T2D on basal insulin + SGLT2i/GLP-1 RA; mean age 61; UK primary + secondary care; not transportable to T1D.

### 5.3 Where it fits

1. **Link 1 of the BU brief** (`../evidence_brief_reinsurance.md` §2.1): a T2D-side CGM-effect anchor with a statistically significant HbA1c difference (−0.6 %, p < 0.0001), complementing Polonsky 2025 + Soriano 2026 + Polonsky 2026 EDM. The Phase 1 finding (insulin doses unchanged → lifestyle-driven benefit) offers an accelerometer-based angle on the self-efficacy mechanism from Soriano 2026.
2. **CRS band rationale** (`../evidence_brief_reinsurance.md` §3): TIR 60 % at 32 weeks in the CGM arm with no hypoglycaemia increase is relevant to discussion of high-TIR thresholds in a band design. A reinsurer TIR >80 % crediting-adjustment precedent is described in [`../knowledge/actuarial/reinsurer_methodologies.md`](../knowledge/actuarial/reinsurer_methodologies.md); FreeDM2 does not test TIR >80 %.

### 5.4 Population qualifier

When citing Wilmot 2026 FreeDM2:

> *"…in adults with type 2 diabetes on basal insulin plus SGLT2 inhibitor and/or GLP-1 / dual GIP-GLP-1 receptor agonist, not using fast-acting insulin, mean age 61, 84 % White, UK primary + secondary care (Wilmot et al., *Lancet Diabetes Endocrinol* 2026; n = 303 Abbott-funded RCT, NCT05944432)"*

The UK primary/secondary-care setting is probably closer to the German DMP-T2D context than US online-recruited cohorts, but transportability to Germany is not demonstrated. The 16 % non-White representation reflects UK demographics; a German population would have a different ethnic mix.

---

## 6. Comparative position across the T2D-CGM evidence base

| Paper | Design | n | Sample population | HbA1c result | Strength |
|---|---|---|---|---|---|
| **Martens 2021 MOBILE (JAMA)** | RCT | 175 | T2D on basal insulin only (27 % modern agents) | Δ −0.4 % at 8 mo | Earlier RCT proof |
| **Polonsky 2025 IGMSS (JDST)** | RCT | 110 | T2D, no fast-acting insulin, 24 % basal insulin | Within-arm Δ −0.95 % (CGM), between-group **n.s. (p = 0.170)** | Engagement RCT; underpowered for HbA1c |
| **Soriano 2026 (DOC)** | Mixed-methods companion | 31 sub-sample | Polonsky 2025 CGM arm | Within-self-efficacy-endorsers Δ −1.5 % vs −0.1 % | Mechanism: self-efficacy |
| **Polonsky 2026 EDM** | Prospective observational | 115 | T2D, free Dexcom G7, semi-rural Ohio | Within-group Δ −2.1 % over 6 mo (39 % with parallel medication intensification confound) | Real-world replication |
| **Wilmot 2026 FreeDM2 (Lancet D&E)** | **RCT** | **303** | **T2D on basal insulin + SGLT2i/GLP-1 RA** (95 % modern agents) | **Between-group Δ −0.6 % at 16 wk (p < 0.0001); −0.5 % at 32 wk (p < 0.0001)** | Significant HbA1c effect |

Among the papers reviewed here, FreeDM2 is the largest CGM-in-T2D-not-on-fast-acting-insulin trial (n = 303, modern-pharmacotherapy backbone, two-phase design) and is the main T2D-side citation for Link 1 of the BU brief.

---

*Based on full-text Wilmot et al., Lancet Diabetes Endocrinol 2026;14:463–474.*
