# Detailed Analysis — Danne T et al., *Diabetes Care* 2017 (ATTD International Consensus on CGM)

**Citation**: Danne T, Nimri R, Battelino T, Bergenstal RM, Close KL, DeVries JH, Garg S, Heinemann L, Hirsch I, Amiel SA, Beck R, Bosi E, Buckingham B, Cobelli C, Dassau E, Doyle FJ III, Heller S, Hovorka R, Jia W, Jones T, Kordonouri O, Kovatchev B, Kowalski A, Laffel L, Maahs D, Murphy HR, Nørgaard K, Parkin CG, Renard E, Saboo B, Scharf M, Tamborlane WV, Weinzimer SA, Phillip M. *International Consensus on Use of Continuous Glucose Monitoring.* Diabetes Care 2017;40(12):1631–1640. DOI [10.2337/dc17-1600](https://doi.org/10.2337/dc17-1600).

**Type**: Consensus statement convened by the **Advanced Technologies & Treatments for Diabetes (ATTD) Congress, February 2017**. Not an empirical study. The dossier-relevant content is **definitional and metric-recommendational**, not effect-size data.

**License**: © 2017 American Diabetes Association; free to read. This memo reports individual definitions and data points with attribution and does not reproduce the paper's tables or metric list.

**Source for this memo**: full text consulted; not redistributed.

**Funding & COI**: Conference and article development supported by the ATTD Congress, with funding to ATTD from Abbott, Dexcom, Insulet, Eli Lilly, Medtronic, Roche Diabetes Care and Sanofi. Editorial support via the diaTribe Foundation. Individual author declarations (consulting / advisory / speaker relationships with industry) are listed in the paper. As with other diabetes-technology consensus papers, a citation that uses it as authority should state the funding.

---

## 1. Position in the dossier

This is the foundational methodological reference for the CGM-metric papers in the dossier: the CGM definitions, hypoglycaemia/hyperglycaemia levels, TIR/TITR ranges, CV-stability cut-off and data-sufficiency requirements used by Kim 2026, De Meulemeester 2024, Cai 2025 (**T2D**), Wilmot 2026 FreeDM2, Soriano 2026, Polonsky 2025 and Polonsky 2026 EDM were established or codified here.

The statement was extended by Battelino et al. 2019 (*Diabetes Care*; the > 70 % TIR target, see `battelino_2019_dc_tir_consensus_analysis.md`) and Battelino et al. 2023 (*Lancet Diabetes Endocrinol*, "Continuous glucose monitoring and metrics for clinical trials"; cited by De Meulemeester 2024 [ref 13] and Cai 2025 [ref 3]).

Why it matters for a CGM-based score:

1. The CV ≥ 36 % "unstable" threshold comes from §5 of this paper (Monnier 2017, ref [77]); Kim 2026's GMI/CV-suboptimal definition cites it.
2. TIR (70–180 mg/dL) and TITR (70–140 mg/dL) are codified as the "time in ranges" (§6), the basis for later TIR/TITR empirical work.
3. The level-1/2 hypoglycaemia distinction (< 70 vs < 54 mg/dL) is the stratification most relevant to acute-event and mortality pathways; level 2 is the clinically significant level.
4. The AGP report (§7) is the standard CGM report format.

---

## 2. Definitions used from the paper

### 2.1 Glycaemic levels (paper Table 1, §4)

- **Hypoglycaemia**: level 1 = 70–54 mg/dL (3.9–3.0 mmol/L), alert; level 2 = < 54 mg/dL (< 3.0 mmol/L), clinically significant; level 3 = severe, requiring external assistance (a clinical diagnosis, not a CGM threshold).
- **Target**: default 70–180 mg/dL (3.9–10.0 mmol/L) = TIR; secondary 70–140 mg/dL (3.9–7.8 mmol/L) = TITR.
- **Hyperglycaemia**: level 1 = > 180 mg/dL (> 10.0 mmol/L); level 2 = > 250 mg/dL (> 13.9 mmol/L); level 3 = DKA (clinical diagnosis).

Kim 2026 uses these definitions for its DKA outcome; the CGM-band logic in `../evidence_brief_reinsurance.md` §3 maps onto this taxonomy.

### 2.2 Metric set and report

The consensus recommends a standard CGM metric set (14 metrics: mean glucose, time in hypo/hyper levels and in range, glycaemic variability with CV primary and SD secondary, eA1C, time blocks, data-sufficiency criteria, event definitions, AUC, LBGI/HBGI) plus the Ambulatory Glucose Profile (AGP) as the standard visualisation. See the paper (Table 1 and Figure 1) for the list. Data requirements for any CGM-based scoring can be anchored to this specification.

### 2.3 CV < 36 % stable / ≥ 36 % unstable (§5)

> *"Stable glucose levels are defined as a CV < 36 %, and unstable glucose levels are defined as CV ≥ 36 %."* (Monnier 2017, ref [77]).

Kim 2026's *"GMI ≥ 7 % AND CV ≥ 36 %"* suboptimal definition (mortality aHR 1.82 within CGM users) cites this threshold. The threshold is consensus-established here; the mortality effect size comes from Kim 2026. A CV < 30 % "Green" cut-off, as used in `../evidence_brief_mortality.md` §3.2, is **stricter** than the consensus threshold and is a proposal, not a consensus value.

### 2.4 Hypoglycaemia event definitions (§4)

An event begins with readings below threshold for ≥ 15 min and ends with readings ≥ 70 mg/dL (3.9 mmol/L) for 15 min. **Prolonged hypoglycaemia** is < 54 mg/dL for ≥ 120 consecutive minutes, a separate outcome motivated by brain-glycogen-depletion evidence (Öz 2009, ref [57]: ~ 10 % per hour glycogen signal decrease at BG < 54 mg/dL). These definitions can anchor cognitive-incident-pathway arguments for BU; the statement "well-controlled CGM-using T1D has near-zero level-2 and prolonged events" is a hypothesis that would need data.

### 2.5 Data sufficiency (§7)

Minimum 2 weeks of CGM data with 70–80 % of expected readings (about 10 of 14 days). An export with < 70 % wear is insufficient for CGM-based scoring under this standard; this is a complementary anchor to the post-cessation regression in Soriano 2026 cited in `../evidence_brief_reinsurance.md` §3.

### 2.6 What the consensus does NOT establish

- **TIR targets**: the > 70 % target was introduced in Battelino 2019; the 2017 statement defines TIR but sets no percentage target.
- **TITR targets**: > 50 % TITR appears in the Akturk 2024 and Battelino 2023 literature; 2017 only names the range.
- **Mortality / complication outcomes**: it is a consensus statement. Empirical TIR/TITR evidence comes from De Meulemeester 2024, Cai 2025 (T2D), Lachin 2022 (DCCT/EDIC) and Kim 2026.
- **Effect sizes for CGM use**: §2 summarises meta-analytic evidence (Pickup 2011 BMJ et al.) but generates no new estimates.
- **Underwriting**: the document addresses clinicians, researchers and patients.

---

## 3. Strengths

1. Expert-panel consensus of 35 international authors (clinical, research, engineering, psychosocial, regulatory).
2. Evidence-level grading of citations (A to E) per ADA practice.
3. Operational definitions used by the downstream literature.
4. Sponsor base spans several manufacturers (Abbott, Dexcom, Insulet, Eli Lilly, Medtronic, Roche, Sanofi).

## 4. Limitations

1. Industry funding and author COI (above); do not cite as industry-independent.
2. 2017 vintage: device-class definitions (rtCGM vs iCGM; "only one iCGM system") are out of date and do not reflect Dexcom G7 / Libre 3 / AID systems.
3. No mortality / disability / underwriting endpoint discussion.
4. The > 70 % TIR target was set separately (Battelino 2019); this paper alone cannot support statements about TIR targets or risk.
5. Population-target focused; it provides no applicant-level individualisation framework.

---

## 5. How the dossier uses this paper

| Use | Definition | Source |
|---|---|---|
| TIR / TITR | 70–180 / 70–140 mg/dL | Table 1 |
| Level-2 / level-1 hypoglycaemia | < 54 / 70–54 mg/dL | §4, Table 1 |
| CV stability threshold | < 36 % stable; ≥ 36 % unstable | §5 (Monnier 2017) |
| Hypoglycaemic event minimum duration | 15 min below threshold | §4 |
| Prolonged hypoglycaemia | < 54 mg/dL for ≥ 120 min | §4 (Öz 2009) |
| Data sufficiency | ≥ 14 days; ≥ 70–80 % of expected readings | Table 1 / §7 |

Cross-references: `../evidence_brief_reinsurance.md` §3 (CGM bands; the CV < 30 % Green cut-off is stricter than the consensus CV < 36 %), `../evidence_brief_mortality.md` §3.2, `../knowledge/actuarial/reinsurer_methodologies.md` (RGA 2021 "TIR > 80 % → crediting adjustment" precedent).

Citations of Danne 2017 (or its successors) in the dossier's CGM papers:

| Paper | Citation |
|---|---|
| Cai 2025 (T2D) | ref [2]: Danne 2017; ref [3]: Battelino 2023 |
| De Meulemeester 2024 | refs [6]/[7]: Battelino 2019 + 2023 |
| Wilmot 2026 FreeDM2 | ref [17]: Battelino 2019 |
| Polonsky 2025 | implicit; IGMSS operationalises CGM-data interpretation per consensus |
| Kim 2026 | TBR/TAR/CV thresholds align with consensus |
| Soriano 2026 | implicit; uses Polonsky 2025 RCT outcomes |

---

## 6. Successor consensus statements

- **Battelino T, Danne T, Bergenstal RM et al.** *Clinical Targets for Continuous Glucose Monitoring Data Interpretation: Recommendations From the International Consensus on Time in Range.* Diabetes Care 2019;42:1593–1603. The > 70 % TIR target was set here (analysis on file).
- **Battelino T, Alexander CM, Amiel SA et al.** *Continuous glucose monitoring and metrics for clinical trials: an international consensus statement.* Lancet Diabetes Endocrinol 2023;11:42–57. Cited by Cai 2025, De Meulemeester 2024 and Wilmot 2026; full text not consulted.

---

*Based on full-text Danne et al., Diabetes Care 2017;40(12):1631–1640.*
