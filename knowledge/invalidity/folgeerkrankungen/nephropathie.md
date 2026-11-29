# Nephropathie — Axis A

Diabetic kidney disease (DKD) in T1D — incidence, glycemic-control modulation, and disability-relevant endpoint (CKD progression, dialysis, transplant).

## Clinical definition

Canonical staging per DDG-Praxisempfehlung *Nephropathie bei Diabetes* and the DDG/AWMF S3-Leitlinie *Nierenerkrankungen bei Diabetes im Erwachsenenalter* (annual update on the Praxisempfehlung side; multi-year for the S3-Leitlinie; `ddg.info/behandlung-leitlinien`). Standard staging:

1. **Albuminuria stages**: A1 (normo, <30 mg/g), A2 (micro, 30–300), A3 (macro, >300).
2. **eGFR stages**: G1 (≥90) through G5 (<15 ml/min/1.73m² — ESKD).
3. **ESKD endpoint**: dialysis or transplant.

The DDG-Praxisempfehlung text itself was not retrieved.

## Incidence / prevalence in T1D

| Indicator | Value | Confidence | Source |
|---|---|---|---|
| Nephropathy lifetime, T1D | ~30–40% over long duration; declining with modern care | cohort-study-derived | DCCT-era classical estimate + Pittsburgh EDC trend |
| ESKD aHR CGM users vs non-users (Korean NHIS) | **0.43 (0.32–0.56)** | cohort-study-derived | Kim et al., Diabetologia 2026 |
| ESKD age-matched sensitivity (47–90 y) | aHR 0.32 (0.20–0.49) | cohort-study-derived | Kim 2026 |
| ESKD absolute rate, Korean T1D non-users | 17.6 / 1,000 PY | cohort-study-derived | Kim 2026 |
| ESKD absolute rate, Korean T1D CGM users | 5.7 / 1,000 PY | cohort-study-derived | Kim 2026 |
| **Microalbuminuria, German DPV by age band** | **34.5% (>60 y) vs 15.6% (≤60 y)** | cross-sectional, unadjusted, duration-confounded; pre-CGM era; primary-abstract-verified — caveats in `../../../evidence/schuett_2012_diabetmed_analysis.md` §5 | Schütt et al., *Diabet Med* 2012;29(8):e176–e179 (n=64,609; PMID 22506989) |
| **T1D mortality by renal stage vs general population (Swedish NDR)** — all-cause | normoalbuminuria **2.76** (2.33–3.27); microalbuminuria 4.87 (4.00–5.92); macroalbuminuria 9.82 (8.11–11.89); **stage-5 CKD 28.09** (22.95–34.39) | cohort-study-derived; full text consulted | Lind et al., *NEJM* 2014;371:1972–82, Table 3 — memo [`../../../evidence/lind_2014_nejm_analysis.md`](../../../evidence/lind_2014_nejm_analysis.md) |
| Same, CV mortality | 3.64 / 6.35 / 13.10 / **38.98** | cohort-study-derived | Lind 2014, Table 3 |
| Renal status as **mediator** of the HbA1c effect | per +1% HbA1c, all-cause HR 1.30 (1.27–1.34) → **1.20** (1.16–1.24) after adjusting for time-updated renal disease | cohort-study-derived | Lind 2014 — ~⅓ of the HbA1c effect is renally mediated, ⅔ is not |
| German T1D adult nephropathy prevalence **by duration** | requires-verification | — | DPV register; still not on file — Schütt 2012 supplies *age* bands only |

The Kim 2026 ESKD aHR is the largest modern CGM estimate for this complication — a 57% lower hazard of ESKD in CGM users vs non-users, age-matched (observational; 1.6-year median follow-up).

## CGM / AID effect on incidence and progression

| Source | Population | Effect | Confidence |
|---|---|---|---|
| **DCCT/EDIC** | T1D RCT (27y FU) | **Nephropathy risk −50%** intensive vs conventional (composite) | cohort-study-derived (RCT, long FU) |
| **de Boer et al. 2014** (endpoint-resolved DCCT/EDIC) | T1D RCT | **micro-albuminuria −49% (32–62, p<0.0001); macro-albuminuria −66% (50–78); impaired eGFR<60 −44% (12–64, p=0.011 *significant*); ESRD −40% (−33 to +73, p=0.21 *NOT significant*, 10 vs 16 events)** | RCT; verified — full text consulted (PMC4215637) |
| Kim 2026 between-group | 17,018 Korean NHIS T1D | ESKD aHR 0.43 (full); 0.32 (age-matched) | cohort-study-derived |
| Lind et al., NEJM 2014 | 33,915 Swedish NDR | HbA1c-band-graded mortality (incl. renal); see `cgm_aid_effect_on_mortality.md` for CV row | cohort-study-derived |
| De Meulemeester et al., Diabetologia 2024 | 808 T1D Belgian | TITR +10% → nephropathy **OR 0.799 *unadjusted*; LOST after HbA1c adjustment (0.899, n.s.)** | cross-sectional; verified (full text consulted) — **nephropathy is NOT a beyond-HbA1c TITR signal** (`../../../evidence/cgm_complication_effect_synthesis.md` §4) |

The Kim 2026 ESKD signal sits in a 1.6-year median follow-up — it reflects mostly *acute renal decompensation prevention* (CKD acute decompensation, AKI from DKA, acute albuminuria flares), not slowed long-term GFR decline. The DCCT/EDIC −50% is the long-run anchor.

**Honesty crux (de Boer 2014 endpoint resolution).** The intensive-therapy benefit is shown on the *surrogate* endpoints (albuminuria −49%/−66%) and on the intermediate hard endpoint (impaired eGFR<60 −44%, significant), but the *terminal* hard endpoint (ESRD/dialysis) was **underpowered** — only 10 vs 16 events, −40% but p=0.21, CI crossing 1. So the randomised evidence for an effect of glycaemic control on kidney disease extends down to the eGFR<60 stage, **not** at the dialysis-onset endpoint that actually drives full BU. This means the CGM/AID nephropathy lever is well-evidenced for slowing progression through the early/mid stages but rests on surrogate-to-eGFR inference for the dialysis endpoint itself; a proven ESRD reduction should not be implied.

## Disability-relevant endpoints

Nephropathy → BU operates through:

1. **CKD G4–G5 with fatigue / cognitive symptoms** — partial BU before dialysis.
2. **Dialysis initiation** — typically full BU due to treatment-schedule incompatibility with most full-time work.
3. **Renal transplant** — partial BU during work-up + 6–12 months post-op; subsequently typically able to return to work.

Disability-pension incidence attributable to ESKD in T1D Germany is not separately published — Ervasti 2016 Sweden disability-pension comorbidity data (`evidence_brief_reinsurance.md` §2.3) does not break out kidney-disease subgroup specifically.

## Crosswalk attribution (to Axis B)

Nephropathy maps primarily to:

- **Übrige** — diabetic kidney disease (ICD N18/E10–14 with kidney complications) is often coded as endocrine-comorbid in DAV groupings and sits in the residual bucket. Some classification schemes route to *Herz-Kreislauf* given the strong CV-renal axis.
- **Herz-Kreislauf** — partial attribution via the cardio-renal syndrome (DKD strongly predicts CV mortality; Wei 2025 eGFR and albuminuria are 2 of the 8 modifiable risk factors).

Crosswalk attribution cell — empty, `requires-verification` pending a DRV E-vs-N breakdown.

## Source extraction

| Study | Year | Population | Outcome | Value | Confidence |
|---|---|---|---|---|---|
| DCCT/EDIC | 1993 / 2016 FU | T1D RCT n=1,441 | Nephropathy intensive vs conventional (composite) | −50% | cohort-study-derived |
| Schütt M, Fach EM, Seufert J, … Holl RW, *Diabet Med* 29(8):e176–e179 (PMID 22506989) | 2012 | German DPV, n=64,609 T1D, 350 centres; >60 y n=3,987 | Microalbuminuria prevalence by age band | 34.5% (>60 y) vs 15.6% (≤60 y) | registry-derived, primary-abstract-verified; paywalled — cite DOI. Cross-sectional, unadjusted, duration-confounded, pre-CGM. Memo `../../../evidence/schuett_2012_diabetmed_analysis.md` |
| de Boer IH et al., Lancet Diabetes Endocrinol (PMC4215637) | 2014 | DCCT/EDIC T1D RCT | micro/macro-alb, eGFR<60, ESRD intensive vs conventional | −49% / −66% / −44% (p=0.011) / −40% (p=0.21 n.s.) | RCT; verified — full text consulted |
| Kim JY et al., Diabetologia | 2026 | 17,018 Korean NHIS T1D | ESKD aHR 0.43 (full); 0.32 (age-matched 47–90 y); absolute 17.6 → 5.7 / 1,000 PY | cohort-study-derived |
| De Meulemeester et al., Diabetologia | 2024 | 808 T1D Belgian | TITR +10% → nephropathy OR 0.799 (**unadjusted; n.s. after HbA1c adjustment**) | verified, full text consulted |
| DDG-Praxisempfehlung Nephropathie | annual | — | Clinical staging, screening intervals | not retrieved |
| DDG/AWMF S3-Leitlinie Nierenerkrankungen Erw. | multi-year | — | Treatment standards | not retrieved |

## Open questions / pending verifications

- **DDG-Praxisempfehlung Nephropathie + AWMF S3-Leitlinie** — text not retrieved.
- **de Boer 2014 endpoint-resolved albuminuria/eGFR/ESRD verified** (PMC4215637, full text consulted): the rounded "−50%" resolves to micro −49% / macro −66% / eGFR<60 −44% (significant) / ESRD −40% (n.s., underpowered). The randomised effect is shown to the eGFR<60 stage, not at the dialysis endpoint.
- **De Meulemeester 2024 verified** (full text consulted): the nephropathy OR 0.799 is *unadjusted* and is **lost after HbA1c adjustment** (0.899, n.s.) — not a beyond-HbA1c predictor.
- **German DPV adult T1D nephropathy prevalence by duration** — not available.
- **Wei 2025 eGFR + albuminuria coefficients** — Wei groups these as 2 of the 8 modifiable risk factors but does not separately tabulate per-factor mortality HRs; a full-text re-read would be needed for per-factor mortality multipliers.
- **DRV ICD breakdown for nephropathy-attributable EM-Renten** — granular split not available.

## Consumed by

- `evidence_brief_reinsurance.md` §2.2 (Link 2 — complications).
- `evidence_brief_mortality.md` §2.1 (Chain A).
- `../crosswalk/` walks.

## Cross-links

- Axis-B target buckets: `../bu_ursachen/uebrige.md`, `../bu_ursachen/herz_kreislauf.md`.
- Cross-reference for cardiovascular co-complication: `kardiovaskulaer.md` (cardio-renal axis).
- Mortality view of CGM ESKD-effect: `../../mortality/cgm_aid_effect_on_mortality.md`.
