# B → A Walk: BU-Hauptursache → Complication

The **reverse** crosswalk. Question: *given a BU claim in Hauptursache Y (Axis B), what fraction is T1D-attributable, and within that fraction what is the originating-complication distribution?* Denominator: BU claimants in that Hauptursache. Use: reverse modelling — "if T1D portfolio share is X% of BU claimants in bucket Y, how does that flow back to the complication trajectory we observe in DPV?"

Derived from the shared attribution table in [`README.md`](README.md); this file is the per-column narrative view. **Stage 1 (qualitative)** per the two-stage convention there.

Two distinct quantities per column, not to be conflated:
1. **T1D-attributable fraction** of the bucket — what share of *all* claims in this bucket come from T1D claimants.
2. **Originating-complication distribution** — *within* the T1D-attributable share, which Axis-A complication drove the claim.

---

## Worked column — Herz-Kreislauf → originating complications

Target bucket file: [`../bu_ursachen/herz_kreislauf.md`](../bu_ursachen/herz_kreislauf.md). Bucket baseline: **F&B 2020 = 7.22%** of all BU claims (the only source that surfaces Herz-Kreislauf cleanly; GDV folds it into its residual — see `../bu_ursachen/README.md`).

### 1. T1D-attributable fraction of the Herz-Kreislauf bucket

| Element | Assessment | Confidence |
|---|---|---|
| Absolute share | **Small** — T1D is ~0.3–0.4% of the German population; T1D claimants are a small minority of the ~7.22% Herz-Kreislauf bucket | expert-estimate |
| Relative over-representation | T1D is **over-represented** in this bucket relative to its population share — T1D carries elevated CV risk (Wei MACE HR 1.30 vs controls; Lind CV-mortality HR 2.92 at HbA1c ≤6.9% rising to 10.46 at ≥9.7%) | cohort-study-derived (the HRs); expert-estimate (the bucket-share translation) |
| Net | A small but disproportionately T1D-enriched slice of the Herz-Kreislauf bucket | expert-estimate |

### 2. Originating-complication distribution within T1D Herz-Kreislauf claims

Reading the Herz-Kreislauf *column* of the shared table top-to-bottom:

| Axis-A origin | Strength | Basis |
|---|---|---|
| **Kardiovaskulär** | **D** | The diabetic CV pathway itself — accelerated atherosclerosis, diabetic cardiomyopathy, MI/HF/stroke. The dominant origin |
| Nephropathie | s | Cardio-renal axis — DKD strongly predicts CV events (eGFR + albuminuria are 2 of Wei's 8 risk factors) |
| Neuropathie | m | Cardiac autonomic neuropathy → silent ischemia / arrhythmia (`../folgeerkrankungen/neuropathie.md`) |
| Akute Ereignisse | m | Acute triggers — SH-induced MI, DKA-induced ACS (`../folgeerkrankungen/akute_ereignisse.md`) |
| Retinopathie | — | A CV-*risk marker*, but does not itself originate Herz-Kreislauf claims |
| DFS / Mental Health / Knochenpathologie | — | No direct origin into this bucket |

### 3. CGM/AID modifier on this column

Favourable in direction: the T1D-attributable slice of the Herz-Kreislauf bucket is plausibly the one most compressed by CGM/AID use. Kim 2026 CVD aHR **0.28** (CGM users vs non-users, observational, median follow-up 1.6 y; between-group), **−50%** CVD-hospitalisation (within-user); Hallström — the AMI excess vs controls disappears at HbA1c <7.5% + no cardio-renal complications. Reverse-modelling implication (hypothesis, untested): a portfolio shifting toward well-controlled CGM/AID-using T1D would see its T1D contribution to the Herz-Kreislauf bucket fall toward the general-population rate.

---

## Worked column — Psychisch → originating complications

Target bucket file: [`../bu_ursachen/psychisch.md`](../bu_ursachen/psychisch.md). The **largest** Axis-B bucket — F&B 2020 **26.64%** (pure psyche); GDV/M&M 34.5–38% (psyche+Nervensystem); Munich Re corroborates psychiatric as the #1 BU *Leistungsauslöser* (~30% of BU *Anträge*). Worked second precisely because of this dominance.

### 1. T1D-attributable fraction of the Psychisch bucket

| Element | Assessment | Confidence |
|---|---|---|
| Absolute share | **Small** — T1D is a small minority of all Psychisch claimants | expert-estimate |
| Relative over-representation | **Over-represented** — depression OR 2–3× in T1D; Diabetes-Distress ~30–40% point-prevalence; diabulimia (female-predominant) | cohort-study-derived (the ORs); expert-estimate (bucket translation) |
| Net | The single most consequential crosswalk cell: largest bucket × elevated T1D psychiatric burden | expert-estimate |

### 2. Originating-complication distribution within T1D Psychisch claims

| Axis-A origin | Strength | Basis |
|---|---|---|
| **Mental Health** | **D** | Direct — Diabetes-Distress, depression, anxiety, eating disorders |
| Akute Ereignisse | s | SH-induced PTSD / fear-of-hypoglycaemia — a notable T1D-specific psychiatric driver |
| Kardiovaskulär · Nephropathie · Neuropathie · Retinopathie · DFS | m (each) | Reactive depression secondary to a chronic complication (post-MI, dialysis burden, chronic pain, vision loss, amputation) |
| Knochenpathologie | — | — |

### 3. CGM/AID modifier — the WEAKEST worked column, and a key tension

The Psychisch bucket is the **largest** Axis-B share **and** the one where the CGM/AID case is **weakest** — directionally favourable (reduced acute-event burden → less fear-of-hypoglycaemia; lower treatment burden per DDG 2025) but under-quantified, with a competing data-burden concern and no mental-health-primary-endpoint RCT. This is a genuine tension for any CGM-based BU argument: **CGM/AID is associated with lower CV and acute-event rates (Kim CVD aHR 0.28; DKA within-user −60%; observational) but does the least for the single largest claim bucket.** Uniform CGM/AID benefit across all Hauptursachen should not be assumed.

---

## Worked column — Nervensystem (und Sinnesorgane) → originating complications

Target bucket file: [`../bu_ursachen/nervensystem.md`](../bu_ursachen/nervensystem.md). Covers G (nervous system) + H (eye / Sinnesorgane). Bucket baseline: no clean standalone published figure — GDV/M&M bundle it into the 34.5–38% psyche+Nervensystem combined share, while F&B isolates pure psyche at 26.64%, implying ~8–11 pp for Nervensystem (see `../bu_ursachen/README.md`).

### 1. T1D-attributable fraction of the Nervensystem bucket
- Absolute: modest.
- Relative: **over-represented** — two distinct T1D microvascular pathways feed it (peripheral neuropathy G; retinopathy/blindness H), both with high T1D-specific incidence.
- Net: the bucket with the *two* clearest T1D microvascular origins.

### 2. Originating-complication distribution within T1D Nervensystem claims

| Axis-A origin | Strength | Basis |
|---|---|---|
| **Neuropathie** | **D** | Peripheral / autonomic neuropathy → G60–G64 |
| **Retinopathie** | **D** | Retinopathy / visual impairment / blindness → H35, H54 (the Sinnesorgane half) |
| Kardiovaskulär | s | Stroke neurological sequelae coded G81–G83 rather than I69 |
| Akute Ereignisse | m | SH-induced cognitive impairment, where coded G rather than F |
| Nephropathie / DFS / Mental Health / Knochenpathologie | — | No direct origin (Knochenpathologie deferred) |

**Two co-dominant origins** — unusual, and it reflects that the German bucket fuses nervous-system (G) and sense-organs (H); T1D supplies a dominant complication to each half.

### 3. CGM/AID modifier on this column
Favourable on incidence in intensive-therapy trials but long-latency: DCCT/EDIC retinopathy −76% and neuropathy −60% (intensive vs conventional); De Meulemeester TITR +10% → retinopathy OR 0.757, DPN OR 0.837. Unlike the acute buckets, the benefit accrues over 10–20 years, so it bears on whole-career BU exposure rather than near-term claims.

---

## Worked column — Übrige → originating complications

Target bucket file: [`../bu_ursachen/uebrige.md`](../bu_ursachen/uebrige.md). Residual bucket — F&B 2020 "Sonstige" 16.95%; GDV residual ~19% (not directly comparable — GDV's residual also absorbs Herz-Kreislauf). Covers endocrine (incl. diabetes-direct codes), renal, respiratory, GI, GU, dermatology.

### 1. T1D-attributable fraction of the Übrige bucket
- Absolute: the diabetic-direct sub-component (E10.0/.1/.2) is **wholly** T1D-attributable in T1D claimants by definition; the rest is mixed.
- Relative: **highly over-represented** — this is where the diabetes-coded claims concentrate.
- Net: with Psychisch and Herz-Kreislauf, one of the most T1D-enriched buckets.

### 2. Originating-complication distribution within T1D Übrige claims

| Axis-A origin | Strength | Basis |
|---|---|---|
| **Akute Ereignisse** | **D** | Diabetic emergencies E10.0 / E10.1 (coma, DKA, hypoglycaemic emergency) |
| **Nephropathie** | **D** | Diabetic kidney disease / ESKD → N18 / E10.2 |
| DFS | s | Diabetic-foot endocrine code E10.5 (where not routed to Muskuloskelett) |
| Kardiovaskulär | m | PAD / cardio-renal boundary cases |
| Retinopathie | m | Diabetic eye disease in residual-endocrine grouping schemes |
| Neuropathie | m | Autonomic gastroparesis (K-chapter) |
| Mental Health | m | Eating-disorder medical complications (diabulimia → DKA) |
| Knochenpathologie | — (deferred) | — |

**Two co-dominant origins** (acute emergencies + nephropathy) and the **most coding-convention-sensitive** column — many cells are allocation choices (E10.x vs N18 vs S/T vs F) rather than substantively different conditions. A Stage-2 quantification must fix the coding convention first.

### 3. CGM/AID modifier on this column
Favourable on both dominant sub-components (observational): Kim 2026 DKA aHR **0.40** (within-user −60%) for the acute-emergency half; Kim ESKD aHR **0.43** for the nephropathy half (CGM users vs non-users). Both co-dominant origins are therefore plausibly CGM/AID-responsive, second only to Herz-Kreislauf.

---

## Worked column — Unfälle → originating complications

Target bucket file: [`../bu_ursachen/unfaelle.md`](../bu_ursachen/unfaelle.md). Bucket baseline ~6–8% (GDV 8%, F&B ~6.3%), elevated in young claimants (M&M ~10% under-40).

### 1. T1D-attributable fraction
Small and *indirect* (via acute events), partly fenced by Führerschein-medizin / licensing rules. The actuarially interesting part: a poorly-controlled T1D applicant (high TBR, hypoglycaemia-unawareness, low CGM-adherence) carries elevated accident risk invisible to non-CGM-aware pricing — relevant to safety-sensitive occupations.

### 2. Originating-complication distribution
| Axis-A origin | Strength | Basis |
|---|---|---|
| Akute Ereignisse | **s** | SH-induced loss-of-consciousness / impaired judgment → traffic / fall / workplace trauma |
| Neuropathie | m | Gait instability + CAN-orthostatic syncope → falls |
| all others | — | No direct origin |

This is the one worked column with **no D** — no single T1D complication dominates the Unfälle bucket; Akute Ereignisse is the strongest origin, at secondary strength.

### 3. CGM/AID modifier
Favourable via SH-reduction (GOLD SH −80%; Kim within-user SH −61.5%; low-glucose alarms reduce hypoglycaemia-unawareness). Most relevant to safety-sensitive occupations.

---

## Worked column — Muskuloskelett → originating complications

Target bucket file: [`../bu_ursachen/muskuloskelett.md`](../bu_ursachen/muskuloskelett.md). One of the two largest buckets (range 16–24% across GDV/M&M/F&B), but **mostly background-rate** in T1D applicants.

### 1. T1D-attributable fraction
**Small** — most musculoskeletal BU claims in T1D applicants are non-diabetic in origin. Ervasti 2016: diabetes + musculoskeletal disease → 30.6/1,000 PY disability-pension incidence (vs 9.5 diabetes-alone) — a comorbidity gradient, not a T1D-specific mechanism.

### 2. Originating-complication distribution
| Axis-A origin | Strength | Basis |
|---|---|---|
| **DFS** | **D** | Amputation status (Z89) + Charcot arthropathy (M14.6) — the one directly T1D-attributable origin |
| Knochenpathologie | — (deferred) | Would feed here if worked (T1D bone-density / fracture); deferred as low-confidence |
| all others | — | Background-rate / no direct origin |

### 3. CGM/AID modifier
Limited — the dominant contributor is background-rate, so CGM/AID has little leverage beyond the small DFS sub-component (inferential, via upstream neuropathy/PAD reduction).

---

## Worked column — Krebs → originating complications

Target bucket file: [`../bu_ursachen/krebs.md`](../bu_ursachen/krebs.md). Stable ~17–19% across GDV/M&M/F&B.

### 1. T1D-attributable fraction
**Near-zero** — most cancer BU claims in T1D applicants are background-rate. The T1D-specific cancer-incidence signal is weak and contested (unlike T2D's insulin-pathway associations).

### 2. Originating-complication distribution
| Axis-A origin | Strength | Basis |
|---|---|---|
| (none) | — | No Axis-A complication maps to Krebs — the **empty column** |

**This empty column is itself a finding**: the Krebs bucket — one of the three largest — is essentially *not* T1D-attributable, so a CGM-based score would neither help nor hurt there. It is a fixed background cost in any T1D BU portfolio.

### 3. CGM/AID modifier
**None** — no plausible CGM/AID effect on cancer-BU incidence. (Gen Re Mitic 2026's cancer-as-chronic-illness claim-dynamics, in `../bu_ursachen/krebs.md`, are diabetes-independent.)

---

## Reverse walk complete

All seven Axis-B columns are now worked (Stage 1). Summary of T1D-attribution + CGM/AID leverage by bucket:

| Bucket | Dominant T1D origin(s) | T1D-attributable | CGM/AID lever |
|---|---|---|---|
| Herz-Kreislauf | Kardiovaskulär | over-represented | **favourable (observational)** |
| Übrige | Akute Ereignisse + Nephropathie | highly over-represented | **favourable (observational)** |
| Nervensystem | Neuropathie + Retinopathie | over-represented | favourable (long-latency; intensive-therapy RCT) |
| Psychisch | Mental Health | over-represented | **weak** (the key tension) |
| Unfälle | Akute Ereignisse (secondary) | small/indirect | moderate (SH-mediated) |
| Muskuloskelett | DFS | small (background-dominated) | limited |
| Krebs | — (empty) | near-zero | none |

---

## Consistency note

The Herz-Kreislauf *column* here and the Kardiovaskulär *row* in [`from_complication_to_bu.md`](from_complication_to_bu.md) share the **Kardiovaskulär × Herz-Kreislauf = D** cell — both worked, both agree. The two walks are views on the one shared table in `README.md`; at Stage 2 the column here must sum to 1.0 across Axis-A within the T1D-attributable share. Never edit a fraction here independently of the shared table.

## Consumed by

- `evidence_brief_reinsurance.md` §2.3 (Link 3 — reverse direction: from the GDV/F&B bucket anchor back to the T1D complication trajectory).
- `../../actuarial/crs_calibration.md` (the reverse "portfolio-share" argument).
