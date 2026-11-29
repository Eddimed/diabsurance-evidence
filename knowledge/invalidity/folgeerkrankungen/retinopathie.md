# Retinopathie — Axis A

Diabetic retinopathy in T1D — incidence, glycemic-control modulation, and disability-relevant endpoint (visual impairment / blindness).

## Clinical definition

Canonical staging per DDG-Praxisempfehlung *Diagnostik, Therapie und Verlaufskontrolle der diabetischen Retinopathie und Makulopathie* (annual update, `ddg.info/behandlung-leitlinien`). Standard stages:

1. Non-proliferative diabetic retinopathy (NPDR) — mild / moderate / severe
2. Proliferative diabetic retinopathy (PDR)
3. Diabetic macular edema (DME) — orthogonal axis; can coexist with any NPDR/PDR stage
4. Visual impairment / blindness — the disability-relevant endpoint

The DDG-Praxisempfehlung text itself was not retrieved.

## Incidence / prevalence in T1D

| Indicator | Value | Confidence | Source |
|---|---|---|---|
| Any retinopathy lifetime, T1D | ~75% over 20+ year duration | cohort-study-derived | DCCT-era classical estimate; requires-verification against modern cohort |
| Severe retinopathy in 808 T1D Belgian cohort | not separately reported; 46.0% had any microvascular complication | cross-sectional; verified, full text consulted | De Meulemeester et al., Diabetologia 2024 |
| **Diabetic retinopathy, German DPV by age band** | **45.2% (>60 y) vs 8.3% (≤60 y)** | cross-sectional, unadjusted, duration-confounded; pre-CGM era; primary-abstract-verified — caveats in `../../../evidence/schuett_2012_diabetmed_analysis.md` §5 | Schütt et al., *Diabet Med* 2012;29(8):e176–e179 (n=64,609; PMID 22506989) |
| Retinopathy in German DPV **by duration band** | requires-verification | — | DPV register; the duration-band breakdown is still not on file — Schütt 2012 gives *age* bands only (duration 27.7 vs 7.7 y is a confounder there, not a stratifier) |

German DPV retinopathy prevalence is now on file **by age band** (Schütt 2012, above) — the first German-register retinopathy figure in this file. The **duration-band** breakdown remains the open gap, not yet filled. Note the age-band figure is not a substitute: Schütt's age split carries a 20-year duration difference inside it (27.7 vs 7.7 y), so it conflates the two axes rather than separating them.

## CGM / AID effect on incidence and progression

| Source | Population | Effect | Confidence |
|---|---|---|---|
| **DCCT/EDIC** | T1D RCT (intensive vs conventional Tx, 27y FU) | **Retinopathy risk −76%** intensive vs conventional | cohort-study-derived (RCT, long FU) |
| Lind et al., NEJM 2014 | 33,915 Swedish T1D | HbA1c-band-graded retinopathy hazard; tight control reduces risk substantially | cohort-study-derived |
| De Meulemeester et al., Diabetologia 2024 | 808 T1D adults, Belgium | **TITR +10% → any retinopathy OR 0.757 unadjusted → 0.837 HbA1c-adjusted (p=0.010) → 0.719 fully-adjusted (p<0.001)** (background 0.760; severe 0.854) — retinopathy is one of the two signals that survive HbA1c adjustment | cross-sectional; verified, full text consulted |
| GOLD trial (Lind), JAMA 2017 | 161 T1D MDI | HbA1c −0.43pp with CGM (intermediate endpoint; retinopathy not measured) | cohort-study-derived (RCT) |
| DCLP3 / Control-IQ (Brown), NEJM 2019 | 168 T1D | TIR +11pp; HbA1c −0.33pp (intermediate endpoints) | cohort-study-derived (RCT) |

The DCCT −76% headline (intensive therapy, not CGM) is the load-bearing number for the "better control → fewer complications" link; CGM/AID-specific complication endpoints are not available. De Meulemeester 2024 adds the TIR/TITR-specific evidence beyond HbA1c — verified, full text consulted: retinopathy is one of only two complications (with CVA) where the TITR signal survives HbA1c adjustment (0.757 → 0.837 → 0.719 fully-adjusted), suggesting a beyond-HbA1c association (cross-sectional, so not causal).

## Disability-relevant endpoints

Retinopathy is BU-relevant primarily through:

1. **Visual impairment requiring assistive technology** — partial work-capacity loss in vision-dependent occupations.
2. **Legal blindness** (BSG-Grenzen) — generally full BU in vision-dependent occupations; partial in others.
3. **DME with macular surgery / repeated anti-VEGF therapy** — work absenteeism during treatment cycles.

T1D-specific German disability-pension incidence attributable to retinopathy/blindness is not separately published — see `evidence_brief_reinsurance.md` §2.3 on the data-availability gap. The Ervasti et al. 2016 (Sweden) comorbidity-stratified disability-pension data does not break out retinopathy specifically.

## Crosswalk attribution (to Axis B)

Retinopathy / blindness maps primarily to:

- **Nervensystem (incl. Sinnesorgane)** — the dominant Hauptursache bucket for blindness-driven BU claims (H-codes — H35 diabetic retinopathy, H54 visual impairment / blindness, in some published DAV groupings combined with G-chapter nervous-system claims).
- **Übrige** — some classification schemes route diabetic eye disease through a residual endocrine-comorbid bucket; methodology-dependent.

The shared attribution table in `../crosswalk/README.md` will hold the cell values once populated; preliminary attribution-share evidence comes from:

- German DRV ICD-chapter share of EM-Renten (`../bu_ursachen/nervensystem.md`).
- Scottish/Scandinavian per-complication disability evidence (where retinopathy-attributable share is reported).

Empty cell, `requires-verification` pending a DRV E-vs-H breakdown.

## Source extraction

| Study | Year | Population | Outcome | Value | Confidence |
|---|---|---|---|---|---|
| DCCT/EDIC | 1993 / 2016 FU | T1D RCT n=1,441 | Retinopathy intensive vs conventional | −76% | cohort-study-derived |
| Schütt M, Fach EM, Seufert J, … Holl RW, *Diabet Med* 29(8):e176–e179 (PMID 22506989) | 2012 | German DPV, n=64,609 T1D, 350 centres; >60 y n=3,987 | Diabetic retinopathy prevalence by age band | 45.2% (>60 y) vs 8.3% (≤60 y) | registry-derived, primary-abstract-verified; paywalled — cite DOI. Cross-sectional, unadjusted, duration-confounded, pre-CGM. Memo `../../../evidence/schuett_2012_diabetmed_analysis.md` |
| Lind et al., NEJM | 2014 | 33,915 Swedish NDR T1D | HbA1c-graded retinopathy hazard | not separately tabulated in mortality summary; reference full paper | cohort-study-derived |
| De Meulemeester et al., Diabetologia | 2024 | 808 T1D Belgian | TITR +10% → retinopathy OR 0.757 unadj → 0.837 HbA1c-adj → 0.719 fully-adj; background 0.760; severe 0.854 | verified, full text consulted |
| DDG-Praxisempfehlung Retinopathie | annual | — | Clinical staging, screening intervals, treatment standards | not retrieved |

## Open questions / pending verifications

- **DDG-Praxisempfehlung diabetische Retinopathie und Makulopathie** — current-year text not retrieved (`ddg.info/behandlung-leitlinien`).
- **De Meulemeester et al., Diabetologia 2024 verified** (full text consulted): retinopathy TITR OR 0.757 unadj → 0.837 HbA1c-adj (p=0.010) → 0.719 fully-adj (p<0.001); survives HbA1c adjustment.
- **German DPV adult T1D retinopathy prevalence by duration band** — DPV publications search; the current citation is a DCCT-era classical estimate.
- **DRV ICD-chapter share** specifically attributable to H35/H54 diabetic-eye-disease — granular breakdown not on file; would require DRV FDZ access.

## Consumed by

- `evidence_brief_reinsurance.md` §2.2 (Link 2 — complications evidence).
- `evidence_brief_mortality.md` §2.1 (Chain A complications row).
- `../crosswalk/` walks.

## Cross-links

- Axis-B target buckets: `../bu_ursachen/nervensystem.md`, `../bu_ursachen/uebrige.md`.
- Crosswalk methodology: `../crosswalk/README.md`.
- Cross-reference for cardiovascular co-complication: `kardiovaskulaer.md` (retinopathy is a strong CV-risk marker).
