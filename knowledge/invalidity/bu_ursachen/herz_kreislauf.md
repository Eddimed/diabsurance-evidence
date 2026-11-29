# Herz-Kreislauf-Erkrankungen — Axis B

Cardiovascular BU-claims bucket. Smaller share of the German BU market than Psychisch or Muskuloskelett but the **highest T1D-attributable fraction** among the Hauptursachen — this is the bucket where the Axis-A → Axis-B mapping is most direct and where the CGM/AID-effect evidence is strongest.

## Bucket definition

| Item | Detail |
|---|---|
| GDV/DAV Hauptursache | Herz-Kreislauf-Erkrankungen |
| ICD coverage | I00–I99 (circulatory system); typically: I20–I25 ischemic heart disease; I50 heart failure; I60–I69 cerebrovascular; I70–I79 PAD |
| Typical claim presentations | Post-MI cardiac dysfunction; stroke with neurological deficit; CHF NYHA III–IV; PAD with claudication |

## Baseline incidence (general population)

| Indicator | Value | Confidence | Source |
|---|---|---|---|
| Share of all BU-claims (German market) | **7.22%** (F&B 2020 — the only source that surfaces Herz-Kreislauf cleanly; GDV folds it into its ~19% residual, M&M's summary omits it) | cohort-study-derived (F&B) | F&B BU-Leistungspraxisstudie 2020 — see [README](README.md) |
| Age distribution | weighted heavily toward 50+ | expert-estimate | DAV |
| Trend | declining share as CV mortality and incidence have declined in modern era | expert-estimate; requires-verification | DAV/GDV |

## T1D-attributable fraction

**The largest T1D-attributable fraction of any Hauptursache bucket.** Multiple converging lines of evidence:

| Indicator | Value | Confidence | Source |
|---|---|---|---|
| Adult-onset T1D vs population controls — MACE HR | **1.30 (1.17–1.45)** | cohort-study-derived | Wei et al., EHJ 2025 |
| Wei 2025 PAR% for MACE — overweight/obesity | 19.8% | cohort-study-derived | Wei 2025 |
| Wei 2025 PAR% for MACE — HbA1c off-target | 8.8% | cohort-study-derived | Wei 2025 |
| Wei 2025 PAR% for MACE — smoking | 8.4% | cohort-study-derived | Wei 2025 |
| Lind 2014 CV mortality HR by HbA1c band | 2.92 (HbA1c ≤6.9%) → 10.46 (HbA1c ≥9.7%) | cohort-study-derived | Lind 2014 |
| Hallström 2022 finding | HbA1c <7.5% + no cardiorenal complications → AMI excess vanishes | registry-derived | Hallström 2022 |
| Kim 2026 CVD aHR CGM-user vs non-user | **0.28 (0.23–0.33)** full population; **0.36** age-matched | cohort-study-derived | Kim 2026 |
| Kim 2026 within-CGM-user CVD-hosp reduction | −50.0% (n=5,602, p<0.001) | cohort-study-derived | Kim 2026 |

The Hallström "AMI excess vanishes at HbA1c <7.5% + no cardiorenal" finding is the strongest direct evidence that the T1D-attributable CV-BU-claim share is *modifiable* — in the Hallström cohort, T1D patients meeting both conditions showed no AMI excess vs controls; whether this transfers to BU-claim risk of a low-risk applicant group is untested. **Both conditions are load-bearing**: cardiorenal-freedom on its own leaves AMI excess intact, and the paper's headline conclusion is that T1D is a **cardiovascular risk equivalent for AMI**. Also relevant here: glucose control was the *only* risk factor producing convergence (LDL/BMI/smoking/BP gave "no or only small effects"), and complications rather than age drive risk. Memo: [`../../../evidence/hallstroem_2022_lanepe_analysis.md`](../../../evidence/hallstroem_2022_lanepe_analysis.md).

**Disability-outcome corroboration (Ervasti 2016, predominantly T2D):** in the cause-specific disability-pension analyses, circulatory disease is where diabetes carries its *strongest independent* effect — DP-due-to-circulatory-disease fully-adjusted HR **3.30 (2.30–4.72)**, the most robust of the three DP causes examined after comorbidity adjustment. This is a disability-outcome (not MACE) measure in a predominantly-T2D Swedish cohort, so it corroborates the diabetes→CV→work-incapacity *pathway* rather than adding a T1D-specific number. See `../../../evidence/ervasti_2016_sjweh_analysis.md`.

## Mechanisms (T1D → Herz-Kreislauf)

1. **Accelerated atherosclerosis** — particularly with poor glycemic control + dyslipidemia + hypertension.
2. **Cardiac autonomic neuropathy (CAN)** — silent ischemia / arrhythmia risk; see `../folgeerkrankungen/neuropathie.md`.
3. **Diabetic cardiomyopathy** — heart failure independent of CAD.
4. **Cardio-renal axis** — DKD strongly predicts CV mortality (Wei eGFR + albuminuria as 2 of the 8 risk factors).
5. **Acute decompensation triggers** — SH-induced cardiac arrhythmia; DKA-induced acute coronary syndrome.

## CGM / AID modifier

| Mechanism | Effect direction | Confidence |
|---|---|---|
| Reduction in CV events (Kim 2026 aHR 0.28 CGM users vs non-users, observational, median follow-up 1.6 y; within-user −50%) | **reducing (observational)** | cohort-study-derived |
| Long-run intensive-control CV reduction (DCCT/EDIC; intensive glycaemic control, not CGM/AID as such) | reducing | cohort-study-derived (RCT, long FU) |
| Acute-event prevention (SH-MI, DKA-ACS) | reducing (plausible mechanism) | cohort-study-derived (Kim within-user) |
| Modulation of risk-factor profile (Wei 8 factors) | reducing via better glycaemic dimension | cohort-study-derived |
| Net effect on Herz-Kreislauf BU-incidence in T1D | **directionally reducing — likely the bucket with the largest CGM/AID effect, but Kim 2026 is observational (CGM users vs non-users, median follow-up 1.6 y) and no long-term CGM→BU data exist** | cohort-study-derived |

## Crosswalk attribution (from Axis A)

| Axis-A complication | Attribution to Herz-Kreislauf | Confidence |
|---|---|---|
| **Kardiovaskulär** (`../folgeerkrankungen/kardiovaskulaer.md`) | **Dominant feeder** — direct ICD-I-chapter overlap | cohort-study-derived; cell-value pending |
| **Nephropathie** (`../folgeerkrankungen/nephropathie.md`) | Substantial — cardio-renal axis | cohort-study-derived |
| **Akute Ereignisse** (`../folgeerkrankungen/akute_ereignisse.md`) | Triggers (SH-MI, DKA-ACS) | cohort-study-derived |
| Neuropathie (CAN) | Indirect via silent-ischemia mechanism | cohort-study-derived |

The Kardiovaskulär × Herz-Kreislauf cell is the **cleanest crosswalk cell in the entire shared attribution table** — direct ICD-chapter overlap and rich underlying evidence base.

## Source extraction

| Source | Year | Provides | Confidence | Status |
|---|---|---|---|---|
| Wei et al., EHJ | 2025 | MACE HR 1.30; PAR% by factor | cohort-study-derived | `../../../evidence/wei_2025_ehj_analysis.md` |
| Lind et al., NEJM | 2014 | CV mortality HR by HbA1c band | cohort-study-derived | cited |
| Hallström et al., Lancet Reg Health Eur | 2022 | AMI excess vanishes at HbA1c <7.5% + no cardiorenal | registry-derived | cited |
| Kim JY et al., Diabetologia | 2026 | CVD aHR 0.28 (full); 0.36 (age-matched); within-user −50% | cohort-study-derived | `../../../evidence/kim_2026_diabetologia_analysis.md` |
| DCCT/EDIC, Diabetes Care | 2016 | Intensive-arm CV mortality reduction | cohort-study-derived | cited |
| DAV-Hinweis BU-RGen 2021 | 2022 | Aggregate BU incidence (not cause-stratified) | see `../../actuarial/dav_bu_tables.md` | full text consulted |
| GDV BU-Markt-Statistik | annual | Herz-Kreislauf share not published separately (folded into residual) | verified | GDV "5 Fakten zur BU" |

## Open questions / pending verifications

- DAV-Hinweis BU-RGen 2021 is aggregate-only; no cause-specific Herz-Kreislauf baseline is published there. GDV does not publish Herz-Kreislauf separately.
- Per-component split (ischemic vs cerebrovascular vs heart failure vs PAD) — granular DRV data not on file.
- The Kardiovaskulär × Herz-Kreislauf shared-attribution-table cell value.

## Consumed by

- `evidence_brief_reinsurance.md` §2.2 (Link 2 — CV evidence including Wei MACE), §3 (CRS components — CV-event-prevention rationale).
- `evidence_brief_mortality.md` §2.1 (Chain A — CV is the dominant sub-component); §3.2 (Hallström anchor).
- `../crosswalk/` walks — the strongest single column.

## Cross-links

- Primary Axis-A feeder: `../folgeerkrankungen/kardiovaskulaer.md`.
- Secondary feeders: `../folgeerkrankungen/nephropathie.md`, `../folgeerkrankungen/akute_ereignisse.md`, `../folgeerkrankungen/neuropathie.md`.
- Mortality view of same CV-effect: `../../mortality/cgm_aid_effect_on_mortality.md`.
- Crosswalk methodology: `../crosswalk/README.md`.
