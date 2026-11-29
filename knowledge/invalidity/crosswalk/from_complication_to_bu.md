# A → B Walk: Complication → BU-Hauptursache

The **forward** crosswalk. Question: *given a T1D patient with complication X (Axis A), what is the BU-Hauptursachen distribution of the resulting disability claims?* Denominator: T1D patients with that complication. Use: forward modelling — "if CGM/AID improves the upstream complication, what BU-claim load do we avoid, in which buckets?"

Derived from the shared attribution table in [`README.md`](README.md); this file is the per-row narrative view. **Stage 1 (qualitative)** per the two-stage convention there — strengths (D/s/m/—), not decimals, until a DPV × DRV linkage or claims data materialise.

Axis-A source files: `../folgeerkrankungen/`. Axis-B target files: `../bu_ursachen/`.

---

## Worked row — Kardiovaskulär → BU buckets

Source complication file: [`../folgeerkrankungen/kardiovaskulaer.md`](../folgeerkrankungen/kardiovaskulaer.md). This is the cleanest row to work first: the underlying CV evidence is the strongest in the dossier (Wei MACE HR 1.30; Kim CVD aHR 0.28; Hallström "AMI excess vanishes at HbA1c <7.5% + no cardiorenal"; Lind CV-mortality HR 2.92→10.46 by HbA1c band) and the ICD mapping is the least ambiguous.

| Axis-B bucket | Strength | Basis | Confidence |
|---|---|---|---|
| **Herz-Kreislauf** | **D** (dominant) | Direct ICD-I overlap: MI / IHD (I20–I25), heart failure (I50), stroke (I60–I69), PAD (I70–I79). The large majority of CV-complication-driven BU claims are coded here | high for the *mapping*; expert-estimate for the *fraction* |
| Nervensystem | s (secondary) | Stroke neurological sequelae (hemiparesis, aphasia) are sometimes coded G81–G83 rather than I69 — a coding-convention split between Herz-Kreislauf and Nervensystem | expert-estimate; coding-convention-dependent |
| Übrige | m (minor) | PAD routed to a residual bucket in some grouping schemes; cardio-renal boundary cases (CV claim with dominant renal coding) | expert-estimate |
| Psychisch | m (minor) | Post-cardiac-event / post-stroke depression is a well-documented sequela; a fraction of CV claimants present with a psychiatric primary code | expert-estimate |
| Muskuloskelett | — | No direct pathway | — |
| Krebs | — | No direct pathway | — |
| Unfälle | — | No direct pathway (cardiac syncope → fall trauma is captured under the Akute-Ereignisse row, not here) | — |

**Qualitative taper check**: one dominant (Herz-Kreislauf), tapering through one secondary (Nervensystem) and two minor (Übrige, Psychisch), rest negligible — coherent for Stage 1.

**CGM/AID modifier on this row** (the forward-modelling payoff): the CV pathway is the bucket with the *largest* observed CGM/AID association in the dossier — Kim 2026 CVD aHR **0.28** (CGM users vs non-users, observational, median follow-up 1.6 y) / **−50%** CVD-hospitalisation (within-user); Hallström shows the AMI excess vs controls disappears at HbA1c <7.5% + no cardio-renal complications. For a well-controlled CGM/AID-using T1D applicant the Kardiovaskulär→Herz-Kreislauf claim load is therefore plausibly the most reduced; this has not been tested against BU claims. See `../../mortality/cgm_aid_effect_on_mortality.md` and `../bu_ursachen/herz_kreislauf.md`.

---

## Worked row — Mental Health → BU buckets

Source complication file: [`../folgeerkrankungen/mental_health.md`](../folgeerkrankungen/mental_health.md). Worked second because it feeds the **largest** Axis-B bucket (Psychisch) and holds the single highest-attribution cell in the table.

| Axis-B bucket | Strength | Basis | Confidence |
|---|---|---|---|
| **Psychisch** | **D** (dominant) | Depression, anxiety, Diabetes-Distress, eating disorders (incl. diabulimia) → F-codes. The overwhelming destination | high for the mapping; expert-estimate for the fraction |
| Übrige | m (minor) | Eating disorders with medical complications (diabulimia → recurrent DKA) sometimes coded under E/K rather than F | expert-estimate |
| Herz-Kreislauf / Muskuloskelett / Krebs / Nervensystem / Unfälle | — | No direct pathway | — |

**Qualitative taper check**: sharply peaked — one dominant (Psychisch), one minor (Übrige), rest negligible. Coherent.

**CGM/AID modifier on this row — the WEAKEST in the dossier (important caveat)**: unlike the CV row, the mental-health pathway has the *least* established CGM/AID effect. DDG 2025 reports lower treatment burden / improved QoL with AID, and CGM reduces fear-of-hypoglycaemia — but there is a competing data-burden / alarm-fatigue concern, and no large RCT with a mental-health primary endpoint. So the forward "avoided Psychisch claim load" from CGM/AID is directionally favourable but the least quantifiable of any row; it should not be over-claimed. This matters disproportionately because Psychisch is the largest bucket — see [`from_bu_to_complication.md`](from_bu_to_complication.md) and `../folgeerkrankungen/mental_health.md`.

---

## Worked row — Akute Ereignisse → BU buckets

Source complication file: [`../folgeerkrankungen/akute_ereignisse.md`](../folgeerkrankungen/akute_ereignisse.md). Worked third because it *fans out* across the most buckets — acute events (severe hypoglycaemia, DKA, dead-in-bed) are more often a trigger than a standalone BU cause, so the row touches five buckets and tightens several columns at once. (The mortality view of the same events is `../../mortality/acute_mortality.md`.)

| Axis-B bucket | Strength | Basis | Confidence |
|---|---|---|---|
| **Übrige** | **D** (dominant) | Diabetic-direct codes E10.0 / E10.1 / E10.2 (diabetic coma, DKA, hypoglycaemic emergency) land in the residual endocrine bucket as the primary cause | expert-estimate; coding-convention-dependent |
| Psychisch | s (secondary) | SH-induced PTSD / fear-of-hypoglycaemia; cognitive-sequelae anxiety (shares the Mental Health pathway) | expert-estimate |
| Unfälle | s (secondary) | SH-induced loss-of-consciousness → traffic / fall / workplace trauma, coded by the injury (S/T) as an external-cause claim | expert-estimate; coding-convention-dependent |
| Herz-Kreislauf | m (minor) | Acute CV triggers — SH-induced MI, DKA-induced ACS | cohort-study-derived (the trigger link); expert-estimate (fraction) |
| Nervensystem | m (minor) | SH-induced cognitive impairment / hypoglycaemia-unawareness, where coded G rather than F | expert-estimate |
| Muskuloskelett / Krebs | — | No direct pathway (SH-fall fractures route to Unfälle by injury-coding, not here) | — |

**Coding-convention caveat**: this is the most coding-sensitive row in the table — the *same* SH event can land in Übrige (E10.0, diabetic-cause), Unfälle (S/T, injury-cause), or Psychisch (F, sequela) depending on the proximal code. The strengths reflect the most common routing; the split is a Stage-2 quantification target.

**Cross-cell consistency**: Akute × Psychisch = s and Akute × Herz-Kreislauf = m were already set when the Psychisch and Herz-Kreislauf columns were worked — this row agrees with both. ✓

**CGM/AID modifier on this row — favourable (second only to the CV row)**: this is the acute pathway, where the CGM/AID evidence is large — Kim 2026 DKA aHR **0.40** (between-group) / **−60%** (within-user); SH **−61.5%** (within-user); GOLD SH **−80%**; DCLP3 **zero** SH. So the Übrige + Unfälle + Psychisch(SH-tail) claim load this row represents is plausibly compressed for CGM/AID users (Kim figures are observational). See `../../mortality/acute_mortality.md` and `../folgeerkrankungen/akute_ereignisse.md`.

---

## Worked row — Neuropathie → BU buckets

Source: [`../folgeerkrankungen/neuropathie.md`](../folgeerkrankungen/neuropathie.md). Worked together with Retinopathie because both feed the Nervensystem column dominantly — the pair unlocks that column (reverse).

| Axis-B bucket | Strength | Basis | Confidence |
|---|---|---|---|
| **Nervensystem** | **D** (dominant) | DSPN + autonomic neuropathy → G60–G64 (polyneuropathies). The dominant destination | high mapping; expert-estimate fraction |
| Psychisch | m (minor) | Chronic painful DSPN → depression / sleep-disruption | expert-estimate |
| Herz-Kreislauf | m (minor) | Cardiac autonomic neuropathy → silent ischemia / arrhythmia (claim coded I if it materialises) | expert-estimate |
| Unfälle | m (minor) | Gait instability (sensorimotor) + CAN-orthostatic syncope → falls | expert-estimate |
| Übrige | m (minor) | Autonomic gastroparesis (K-chapter) in some schemes | expert-estimate |
| Muskuloskelett / Krebs | — | No direct pathway | — |

**Cross-cell consistency**: Neuropathie × Psychisch = m and Neuropathie × Herz-Kreislauf = m were already set by the Psychisch and Herz-Kreislauf columns — this row agrees. ✓

**CGM/AID modifier**: moderate, and it rests on **control-benefit (RCT), not a TITR-beyond-HbA1c signal** — DCCT/EDIC neuropathy −60% (intensive vs conventional, RCT). ⚠️ The De Meulemeester 2024 DPN OR 0.837 is the **unadjusted** value and **does NOT survive HbA1c adjustment** (0.915, n.s.) — do *not* cite it as HbA1c-independent evidence for neuropathy (`../../../evidence/cgm_complication_effect_synthesis.md` §4). The effect on neuropathy *incidence* is solid via glycaemic control but long-latency (microvascular), slower-acting than the acute/CV rows. See `../folgeerkrankungen/neuropathie.md`.

---

## Worked row — Retinopathie → BU buckets

Source: [`../folgeerkrankungen/retinopathie.md`](../folgeerkrankungen/retinopathie.md). The second Nervensystem-feeder (H-chapter / Sinnesorgane).

| Axis-B bucket | Strength | Basis | Confidence |
|---|---|---|---|
| **Nervensystem** | **D** (dominant) | Diabetic retinopathy / visual impairment / blindness → H35, H54 (the Sinnesorgane half of the Nervensystem-und-Sinnesorgane bucket) | high mapping; expert-estimate fraction |
| Psychisch | m (minor) | Vision-loss → reactive depression | expert-estimate |
| Übrige | m (minor) | Diabetic eye disease routed to a residual endocrine bucket in some grouping schemes | expert-estimate |
| Herz-Kreislauf | — | Retinopathy is a CV-*risk marker* but does not itself originate Herz-Kreislauf claims | — |
| Muskuloskelett / Krebs / Unfälle | — | No direct pathway | — |

**Cross-cell consistency**: Retinopathie × Psychisch = m and Retinopathie × Herz-Kreislauf = — were already set by the Psychisch and Herz-Kreislauf columns — this row agrees. ✓

With both Neuropathie and Retinopathie at **D**, the Nervensystem bucket has **two co-dominant T1D origins** — peripheral neuropathy (G) and retinopathy/blindness (H).

**CGM/AID modifier**: favourable on incidence in intensive-therapy trials — DCCT/EDIC retinopathy −76% (the largest microvascular reduction in the trial; intensive therapy, not CGM); De Meulemeester TITR +10% → retinopathy OR 0.757. See `../folgeerkrankungen/retinopathie.md`.

---

## Worked row — Nephropathie → BU buckets

Source: [`../folgeerkrankungen/nephropathie.md`](../folgeerkrankungen/nephropathie.md).

| Axis-B bucket | Strength | Basis | Confidence |
|---|---|---|---|
| **Übrige** | **D** (dominant) | Diabetic kidney disease / ESKD → N18 (with diabetes context) or E10.2; dialysis-incompatibility drives the BU claim | expert-estimate; coding-convention-dependent |
| Herz-Kreislauf | s (secondary) | Cardio-renal axis — DKD strongly predicts CV events (eGFR + albuminuria are 2 of Wei's 8 risk factors) | cohort-study-derived (the link); expert-estimate (fraction) |
| Psychisch | m (minor) | Dialysis-burden / CKD reactive depression | expert-estimate |
| Muskuloskelett / Krebs / Nervensystem / Unfälle | — | No direct pathway | — |

**Cross-cell consistency**: Nephropathie × Herz-Kreislauf = s and Nephropathie × Psychisch = m were already set by the Herz-Kreislauf and Psychisch columns — this row agrees. ✓

**CGM/AID modifier — favourable on the acute axis, weaker on chronic-independent**: Kim 2026 ESKD aHR **0.43** (full) / **0.32** (age-matched) — but 1.6-yr median FU → mostly **acute renal-decompensation prevention, not slowed chronic GFR decline**; DCCT/EDIC nephropathy −50% (RCT, but on the albuminuria/eGFR *surrogate* — the hard ESKD endpoint was underpowered). ⚠️ The De Meulemeester 2024 nephropathy OR 0.799 is the **unadjusted** value and **does NOT survive HbA1c adjustment** (0.899, n.s.) — nephropathy is *not* a beyond-HbA1c TITR signal (`../../../evidence/cgm_complication_effect_synthesis.md` §4). See `../folgeerkrankungen/nephropathie.md`.

---

## Worked row — DFS (Diabetisches Fußsyndrom) → BU buckets

Source: [`../folgeerkrankungen/dfs.md`](../folgeerkrankungen/dfs.md). DFS is itself downstream of neuropathy + PAD, but the *claim* codes to its own buckets.

| Axis-B bucket | Strength | Basis | Confidence |
|---|---|---|---|
| **Muskuloskelett** | **D** (dominant) | Amputation status (Z89) + Charcot arthropathy (M14.6) → M / Z chapter | expert-estimate; coding-convention-dependent |
| Übrige | s (secondary) | Diabetic-foot endocrine code (E10.5) in some grouping schemes | expert-estimate |
| Psychisch | m (minor) | Amputation / recurrent-ulceration reactive depression | expert-estimate |
| Herz-Kreislauf / Krebs / Nervensystem / Unfälle | — | No direct pathway (the upstream neuropathy + PAD are separate rows) | — |

**Cross-cell consistency**: DFS × Psychisch = m and DFS × Herz-Kreislauf = — were already set by the Psychisch and Herz-Kreislauf columns — this row agrees. ✓

**CGM/AID modifier — inferential**: no direct DFS-endpoint RCT; the effect is inferred from upstream neuropathy reduction (DCCT −60%) + PAD/CV reduction (Kim CVD aHR 0.28). DFS is the most inferential CGM/AID-effect row. See `../folgeerkrankungen/dfs.md`.

---

## Remaining rows

One row is not worked:

| Axis-A complication | Provisional dominant target | Source file |
|---|---|---|
| Knochenpathologie | deferred — optional / low-confidence (the T1D bone-density / fracture evidence is the weakest in the Axis-A set) | — |

All other forward rows are worked; the reverse columns are in `from_bu_to_complication.md`.

---

## Consistency note

This forward walk and the reverse walk ([`from_bu_to_complication.md`](from_bu_to_complication.md)) are **both views of the one shared table** in `README.md`. The Kardiovaskulär *row* here and the Herz-Kreislauf *column* there share the **Kardiovaskulär × Herz-Kreislauf = D** cell — they must agree on it, and they do. When Stage 2 numeric fractions land, the row here must sum to 1.0 across Axis-B; do not edit this file's fractions independently of the shared table.

## Consumed by

- `evidence_brief_reinsurance.md` §2.3 (Link 3 — the complication → disability-incidence chain, forward direction).
- `../../actuarial/crs_calibration.md` (the forward "avoided claim load" argument).
