# Übrige — Axis B

Residual BU-Hauptursache bucket. Heterogeneous: endocrine (incl. diabetes-direct codes E10.0 / E10.1 / E10.2), respiratory, gastrointestinal, genitourinary, dermatological, and other ICD-chapters not separately reported. T1D-attribution is dominated by the **endocrine sub-component** (diabetes-coded BU-claims) and the **renal-coded sub-component** (depending on cardio-renal coding convention).

## Bucket definition

| Item | Detail |
|---|---|
| GDV/DAV Hauptursache | Übrige |
| ICD coverage | Residual — all chapters not separately broken out (typically: E00–E89 endocrine; J00–J99 respiratory; K00–K95 digestive; L00–L99 dermatological; N00–N99 genitourinary; selected Z-codes) |
| Typical claim presentations | Diabetic emergencies coded E10.0/E10.1; CKD coded N18 with diabetes-context; complex multi-system disease |

The bucket composition varies by classification scheme; DRV / DAV / GDV groupings differ on whether kidney disease (N18) is bundled here or with Herz-Kreislauf, and on whether diabetic-emergency codes (E10.0 / E10.1 / E10.2) land here or stand separately.

## Baseline incidence (general population)

| Indicator | Value | Confidence | Source |
|---|---|---|---|
| Share of all BU-claims (German market) | **F&B 2020 'Sonstige' 16.95%**; GDV 2024 residual ~19% (not directly comparable — GDV's residual also absorbs Herz-Kreislauf) | cohort-study-derived (F&B) / survey (GDV) | F&B / GDV — see [README](README.md) |
| Composition | heterogeneous; endocrine + renal + respiratory + GI + other | qualitative | DAV |
| Trend | broadly stable | expert-estimate | DAV/GDV |

## T1D-attributable fraction

T1D-attributable share is **concentrated in two sub-components**:

1. **Diabetes-direct codes** (E10.0 / E10.1 / E10.2) — diabetic coma, DKA, hypoglycemic emergencies coded with diabetic-cause specificity. By definition 100% T1D-attributable in T1D claimants.
2. **Diabetic kidney disease** (N18 with diabetes-context; or E10.2 sub-code) — substantial T1D-attributable fraction; mechanism well-established.

Other sub-components (respiratory, GI, dermatological) have small T1D-attributable fractions through indirect mechanisms — e.g., diabetic gastroparesis under K-chapter; recurrent skin infections under L-chapter.

| Indicator | Value | Confidence | Source |
|---|---|---|---|
| Kim 2026 ESKD aHR CGM-user vs non-user | **0.43** (full); **0.32** (age-matched) | cohort-study-derived | Kim 2026 |
| DCCT/EDIC nephropathy reduction | −50% | cohort-study-derived | DCCT/EDIC |
| De Meulemeester 2024 nephropathy OR per +10% TITR | **0.799 unadjusted; LOST after HbA1c adjustment (0.899, n.s.)** | verified, full text consulted | De Meulemeester et al. — nephropathy is NOT a beyond-HbA1c TITR signal |

## Mechanisms (T1D → Übrige)

1. **Diabetic emergencies as primary claim cause** (E10.0/E10.1/E10.2) — direct.
2. **Diabetic nephropathy / ESKD with dialysis** (N18) — direct; cardio-renal classification methodology dependent.
3. **Diabetic gastroparesis** (K31.84 or autonomic-neuropathy adjunct) — indirect via autonomic neuropathy.
4. **Recurrent skin / soft-tissue infections** (L-chapter) — indirect via immune-function changes in poorly-controlled T1D.
5. **Sexual / urinary dysfunction** (N-chapter) — partly autonomic-neuropathy mediated.

## CGM / AID modifier

| Mechanism | Effect direction | Confidence |
|---|---|---|
| Reduction in diabetic emergencies (Kim DKA aHR 0.40 CGM users vs non-users, observational; within-user −60%; high-adherence 0.23) → reduction in E10.0/E10.1-coded BU-claims | **reducing (observational)** | cohort-study-derived |
| Reduction in ESKD (Kim ESKD aHR 0.43, observational; DCCT/EDIC −50% for intensive therapy) → reduction in N18-coded BU-claims | reducing | cohort-study-derived |
| Reduction in gastroparesis / autonomic complications via upstream neuropathy prevention | weakly reducing | inferential |
| Net effect on Übrige BU-incidence in T1D | **reducing**, particularly in the diabetic-direct and renal sub-components | cohort-study-derived |

## Crosswalk attribution (from Axis A)

| Axis-A complication | Attribution to Übrige | Confidence |
|---|---|---|
| **Akute Ereignisse** (`../folgeerkrankungen/akute_ereignisse.md`) | **Primary feeder** for diabetic-direct codes (E10.0/E10.1/E10.2) | cohort-study-derived; cell-value pending |
| **Nephropathie** (`../folgeerkrankungen/nephropathie.md`) | **Primary feeder** for renal sub-component | cohort-study-derived |
| Neuropathie (autonomic → gastroparesis) | Secondary | inferential |
| DFS (Z89 amputation status if routed here) | Minor; classification-dependent | inferential |

Übrige is the bucket with the **most coding-convention sensitivity** — many cells in the column are methodology-dependent allocations rather than substantively different conditions. The shared attribution table should record the coding convention assumed.

## Source extraction

| Source | Year | Provides | Confidence | Status |
|---|---|---|---|---|
| Kim 2026, Diabetologia | 2026 | DKA aHR 0.40; ESKD aHR 0.43; within-user DKA −60% | cohort-study-derived | cited |
| DCCT/EDIC, Diabetes Care | 2016 | Nephropathy −50% intensive vs conventional | cohort-study-derived | cited |
| De Meulemeester et al., Diabetologia | 2024 | TITR +10% → nephropathy OR 0.799 (**unadjusted; n.s. after HbA1c adjustment, 0.899**) | verified, full text consulted | cited |
| Karges (DPV) | 2021 | DKA share trend German T1D | registry-derived | cited |
| DAV-Hinweis BU-RGen 2021 | 2022 | Aggregate BU incidence (not cause-stratified) | see `../../actuarial/dav_bu_tables.md` | full text consulted |
| GDV BU-Markt-Statistik | 2024 | Rest 19 % (residual incl. Herz-Kreislauf) | verified | GDV "5 Fakten zur BU" |

## Open questions / pending verifications

- DAV 2021 is aggregate-only; GDV gives only the 19 % residual. No sub-component composition is published.
- **DRV coding convention** for diabetes-direct codes (E10.0/E10.1/E10.2) — whether bundled in Übrige or as separate diabetic-cause categorization.
- DRV coding convention for diabetic-nephropathy (N18) — whether bundled in Übrige or Herz-Kreislauf (cardio-renal split).
- Modern German T1D-specific BU-claim rate attributable to diabetic-emergency codes — sparse data.

## Consumed by

- `evidence_brief_reinsurance.md` §2.3 (Link 3 — disability incidence).
- `evidence_brief_mortality.md` §2.2 (Chain B — diabetic emergencies).
- `../crosswalk/` walks — coding-convention-sensitive cells.

## Cross-links

- Primary Axis-A feeders: `../folgeerkrankungen/akute_ereignisse.md`, `../folgeerkrankungen/nephropathie.md`.
- Secondary feeders: `../folgeerkrankungen/neuropathie.md`, `../folgeerkrankungen/dfs.md`.
- Mortality view: `../../mortality/acute_mortality.md`, `../../mortality/cgm_aid_effect_on_mortality.md`.
- Crosswalk methodology: `../crosswalk/README.md`.
