# Research Proposal

## CGM Use and Occupational Disability Risk in Type 1 Diabetes:
## A Retrospective Cohort Study Using German Claims Data

**Proposed by**: Dr. Bernd Reinhold (Diabsurance), diabsurance.de — **open to any research group** that wants to take it up; no commitment to a collaboration is attached  
**Status**: working draft v1.0, 2026-11-29. The [CGM Risk Score (CRS)](crs_overview_de.md) (overview in German) project this question came from is paused (no insurer partner); the proposal is published for others to use.  
**Suitable lead**: a claims-data / health-services epidemiologist (Versorgungsforschung) as academic lead — the institutional FDZ applicant who holds the ethics vote and runs the analysis  
**Other parties**: DRV Bund (pension-insurance data linkage); downstream users: DAV, BU insurers, G-BA; funders such as the federal research ministry / Horizon Europe  
**Data sources**: FDZ Gesundheit (BfArM), DRV Forschungsdatenzentrum  
**Cite as**: part of the evidence dossier (version 1.0), DOI [10.5281/zenodo.24664563](https://doi.org/10.5281/zenodo.24664563) · Repository: <https://github.com/Eddimed/diabsurance-evidence>  

---

### Background

In the author's broker practice, people with Type 1 diabetes (T1D) face premium surcharges of around 150–200% or outright rejection when applying for private occupational disability insurance (Berufsunfähigkeitsversicherung, BU) in Germany. This is practice experience without a published source and could be investigated more systematically. This blanket risk classification is based on population-level actuarial tables that do not distinguish by glycemic control quality. The bases of existing diabetes-specific offers are not public either; a diabetes-specific BU product (myLife Diabetes-BU) was introduced in April 2020 according to Stiftung Warentest (test.de, 3 June 2021), i.e. before widespread use of automated insulin delivery. Given the rapid progress of diabetes technology, this is a missed opportunity.

In 2016 the G-BA decided to fund real-time CGM for people with insulin-dependent diabetes (decision of 16 June 2016), based on the IQWiG final report D12-01 (IQWiG reports no. 289, 2015), which found proof of benefit in adults for HbA1c and severe hypoglycaemia combined; the evidence covers 6 to 12 months. Whether this translates into lower occupational disability incidence has, to our knowledge, not been studied. The same transfer problem limits the mortality evidence: the only direct comparison of CGM users with non-users (Kim 2026, Korea) cannot be applied to Germany, where most adults with T1D now use CGM, without untested assumptions (see `evidence_brief_mortality.md` §4.5). German data on CGM users and non-users are missing on both outcomes.

### Research Question

Do T1D patients using CGM have lower rates of occupational disability and long-term work incapacity compared to T1D patients on conventional self-monitoring (SMBG), after adjusting for age, sex, occupation, diabetes duration, and baseline HbA1c?

### Study Design

**Type**: Retrospective cohort study  
**Population**: Employed adults aged 18–55 with T1D (ICD-10 E10) identified in FDZ Gesundheit data  
**Exposure**: CGM device prescription (Hilfsmittelnummer, §33 SGB V) as a marker of CGM use; comparator: SMBG-only  
**Stratification**: Baseline HbA1c (<7% / 7–9% / >9%), insulin delivery mode (pump vs. MDI)  
**Pre-specified effect-modification test**: CGM × occupation class (manual / non-manual, from DRV Berufsgruppen) — tests whether the CGM effect is *occupation-independent* (the smoker/non-smoker-style relative-modifier assumption the CRS rests on) or *interacts* with occupation. Occupation itself is the base BU-table's rating axis, **not** a CRS stratifier; this analysis only checks whether the modifier can be applied across classes unchanged  
**Primary outcome**: Erwerbsminderungsrente (DRV data, ICD-linked); secondary outcome: Krankengeld duration >6 months (GKV data, §44 SGB V)  
**Observation period**: 2016–2026, as far as the data reach — as many years as possible (using the 2016 G-BA CGM coverage decision as a source of variation in access; allocation of CGM within the covered population is not random)  
**Analysis**: Propensity-score matched survival analysis; latent trajectory modelling of HbA1c control over follow-up  

### Data Limitations

The design is constrained by what German routine claims data structurally contain. These limits must be stated up front — they shape both the analysis plan and the strength of any causal claim.

- **CGM exposure is a prescription proxy, without CGM metrics.** The exposure is a billed CGM Hilfsmittel (§33 SGB V) — i.e. *that* a CGM was prescribed/reimbursed, used as a marker for "uses CGM". The **individual-level CGM metrics that define glycemic quality (GMI, TIR, TITR, TBR, CV) are not present in claims data** — they live on the device and in diabetology software (LibreView, Clarity, AGP reports), never in §303 billing records. The study therefore tests *CGM use as a proxy for engaged self-management* or *biofeedback*, **not** the graded effect of glycemic control quality. Misclassification is bidirectional: a prescription does not confirm sustained wear, and the SMBG comparator may include unrecorded CGM use obtained outside GKV reimbursement.

- **HbA1c values are not in §303 claims data.** Routine claims record *that* a lab was billed (EBM code), not the numeric result. Baseline-HbA1c stratification (<7% / 7–9% / >9%) and HbA1c-trajectory modelling therefore **require an additional data source** — DMP-Dokumentation (structured HbA1c fields) or a lab-data linkage — which must be secured at application stage. Absent that linkage, HbA1c adjustment is not feasible from claims alone, and the propensity model loses its most important clinical confounder.

- **Residual confounding by indication and behaviour.** CGM prescription correlates with technology-affinity, health engagement, and provider setting. Even with propensity matching on the covariates that *are* observable (age, sex, occupation, diabetes duration, insulin mode, comorbidity codes), the estimated effect blends the technology with the self-selection of who receives and sustains it. This is intrinsic to the proxy design and bounds the claim to *association*, not established causation — the 2016 G-BA coverage decision as a source of variation in access mitigates but does not remove it, because allocation within the covered population is not random.

- **Outcome-linkage granularity.** Erwerbsminderungsrente (DRV) and Krankengeld >6 months (GKV §44) are ICD-linked administrative endpoints; attribution of an EM-Rente specifically to diabetes vs. a comorbid cause depends on coding practice, and the two data holders (FDZ Gesundheit, DRV-FDZ) must be linked at pseudonym level, which the application must explicitly provision for.

*Implication:* the same structural gap recurs across the ecosystem — the biomarker resolution the CRS (CGM Risk Score) depends on (TIR/TBR/CV) exists only in the CGM-data layer, not in routine claims or existing pre-inquiry rails (cf. `evidence/public_data.md` Source 4 on myLife's HbA1c-only Risikovoranfrage). This study can validate the *direction* of the CGM signal on occupational-disability incidence; the *graded* biomarker effect the product prices on requires an additional CGM-data path.

### Design Variants: Biomarker Extension

Adding individual-level CGM metrics (GMI, TIR, TITR, CV) is **not an incremental add to this design — it is a change of data architecture**, and is best pursued as a second phase rather than folded into Phase 1. The reasoning determines feasibility, timeline, and the ethics/data-protection pathway.

**Why it is architectural, not incremental.** The claims-only design (this proposal) is fast and low-burden *precisely because* it draws on ring-fenced statutory secondary data (FDZ Gesundheit §303, DRV-FDZ) with no patient contact and no individual consent. CGM biomarkers live nowhere in those datasets — they sit in device/manufacturer clouds (LibreView, Clarity, CareLink) and clinical registries, chiefly **DPV**, which carries HbA1c and increasingly CGM/AGP metrics. Reaching them means linking a **third, independently-controlled individual-level source**, which removes every simplifying property of the base design.

**The load-bearing open question (resolve before planning).** §303 SGB V data are purpose-bound (§303e) and structurally shielded from linkage to external individual data. Whether DPV/device biomarkers may be linked to the FDZ cohort at all is a **legal question with a realistic "no"** — to be confirmed bindingly with BfArM/FDZ Gesundheit before any biomarker design is committed. If linkage is barred, the biomarker study must **re-anchor on the registry** (DPV ↔ DRV), abandoning FDZ — a *different* study, with DPV's tertiary-centre selection and variable CGM-metric completeness as the trade-off for gaining the metrics.

**What changes, compactly:**

| Dimension | Phase 1 (this proposal — CGM-as-proxy) | Phase 2 (biomarker extension) |
|---|---|---|
| Data sources | 2, statutory | 3+, one without an automatic transfer basis |
| Legal basis | §303e SGB V, §75 SGB X — no consent | Broad consent or Art. 9(2)(j) DSGVO + Landes-DSB; **DPIA (Art. 35) required** |
| Ethics vote | Light (retrospective secondary data; consent waiver plausible) | Substantive — rich linked health data, higher re-identification surface, likely conditional/multi-round |
| Linkage | Pseudonym-level FDZ↔DRV | + Vertrauensstelle/record-linkage across independent controllers |
| Analysis | Proxy association | **Dose-response on TIR/CV bands** — the evidence CRS band-pricing needs |
| Timeline | ~30–42 months | **+12–24 months**, plus stall risk on the §303-linkage question |
| Funding scale | Lean linkage study | federal-research-ministry / Horizon scale (data management, DPIA, legal, linkage infrastructure) |

**Recommended sequencing.** Run Phase 1 as the fast, robust foundation that establishes the *direction* of the CGM signal and the credibility for the Phase 2 work; pursue the biomarker dose-response as a **separately-funded Phase 2 module** (DPV-anchored or via a manufacturer partnership, potentially a nested sub-cohort) so that the base study is not put at risk.

### Adjacent study (distinct, and far cheaper): contemporary German adult SH and DKA rates

**The gap.** The dossier's entire Chain B (acute-mortality) limb rests on **pre-technology baselines**. The only German adult figures on file are:

| Endpoint | Source | Data window |
|---|---|---|
| Severe hypoglycaemia, 21–40 y **29.9** / 41–60 y **38.1** per 100 py | Schütt 2012 (DPV) | as of **September 2010** |
| DKA admissions, adults **2.5** (95% CI 2.1–3.0), 18–30 y **4.03** per 100 py | Kalscheuer 2019 (DPV) | **2000–2016** |

Both predate meaningful CGM penetration, and both predate AID entirely. Germany went from ~15% adult CGM use in 2017 to **>80% in 2024** (`evidence/cgm_uptake_global.md`) — so the exposure that the CRS is built on changed completely *after* the last measurement of the outcome it is supposed to affect. **According to the author's research, no contemporary German adult SH or DKA rate exists.**

**Why this matters more than a missing number.** An insurer pricing acute-event risk in German adult T1D today has no current rate to price against; it must either use a 2010 baseline or import Korean (Kim 2026) or US (Pratley 2020) rates. The *direction* of the CGM effect on acute events is well evidenced — it is the dossier's cleanest endpoint class (Kim within-user DKA −60% / SH −61.5%; Karges 2023 DPV within-registry DKA IRR 0.51, SH IRR 0.76; Pratley RCT SH 22.4 → 1.9) — but the German *level* post-2016 is simply unknown. A CRS band structure calibrated on relativities would need an absolute base rate to attach to.

**Proposed design — deliberately minimal.**

- **Source**: DPV alone. Adults ≥18 y, ~2017–2025.
- **Endpoints**: SH per 100 patient-years (ADA/ISPAD definition, as Schütt) and DKA admissions per 100 patient-years (serum pH <7.3, as Kalscheuer) — **using the predecessors' exact definitions so the result is a direct before/after, not a new series**.
- **Strata**: age band (matching Schütt's 21–40 / 41–60 / 61–80 exactly), CGM vs no-CGM, AID vs pump vs MDI, HbA1c/GMI band, diabetes duration.
- **Analysis**: Poisson with overdispersion, as both predecessors. Descriptive; no causal claim needed.

**Why it is cheap, and why that matters.** Unlike the main proposal above, this needs **one registry, no linkage, no DRV, no FDZ, no §303e purpose-binding question, no Vertrauensstelle, and no new consent** — the data are already collected under DPV's existing framework and the analysis is a repeat of two published designs. It is closer to a registry update than a new study, and it is publishable on its own terms: *"acute event rates in German adult type 1 diabetes before and after CGM saturation"* would be a self-contained paper.

**Strategic value beyond the number.** A DPV-only study is a low-burden first step that also establishes a data path for the harder Phase 2 biomarker work above; doing it first would take the more expensive study somewhat off the critical path rather than competing with it.

**One data run, two open questions.** The same DPV extract could answer the **record-continuity question** — whether CGM records show gaps at the paediatric→adult transition, which bears on how much scoreable history a young applicant actually brings. That needs a *cohort* analysis rather than repeated cross-sections, but it is the same source and the same cohort.

**Honest limits.** DPV contains data from participating hospitals and practices specialising in diabetes care; it covers >90% of paediatric T1D patients and roughly 20–25% of adults with T1D in Germany (REDDIE registry comparison: ~20%; DDG 2025: ~25%). It is regarded as representative of routine diabetes specialist care, but adults treated in primary care are underrepresented (REDDIE registry comparison, *Diabet Med* 2025, DOI 10.1111/dme.70112), so the rates would carry that selection — likely *better*-managed than the national adult population `[requires verification]`. And a before/after against Schütt/Kalscheuer is a comparison across calendar periods (a trend comparison) in a period in which much besides CGM changed; it establishes the contemporary level, not the causal contribution of CGM to reaching it.

### Adjacent re-analysis (not a study): does variability predict outcomes *within* good mean control?

This question — whether glycaemic variability predicts outcomes within a good mean-glycaemia band among CGM users (GMI <7%) — is a re-analysis of an existing cohort rather than a study, and it is described in a separate document: [`research_question_variability_reanalysis.md`](research_question_variability_reanalysis.md). It does not depend on the claims-data study proposed here and can be taken up on its own.

### Why Now

The FDZ Gesundheit application portal opened in October 2025, consolidating GKV data from AOK, Barmer, DAK, TK and others under §303a-f SGB V. CGM prescription records in this dataset now span eight years post-coverage. To our knowledge, no published study has directly linked CGM use to occupational disability outcomes — this is the first opportunity to close that evidence gap using German routine data.

### Partner Roles

| Partner | Contribution |
|---|---|
| **Academic lead** (any suitable group) | FDZ application (institutional affiliation required), ethics approval, epidemiological analysis |
| **DRV Bund** | Erwerbsminderungsrente data linkage |
| **Author (Dr. B. Reinhold)** | Research question and domain input on request; no further commitment |
| **Actuarial / insurance-science co-investigator** (DGVFM/DAV-affiliated institute) | Co-investigator, **not** PI — the epidemiological lead retains data access and ethics. Bounded role: translate the epidemiological outcomes into actuarially-usable BU incidence measures (EM-Rente incidence mapped to DAV BU-table structure, select/ultimate), co-design the Phase-2 biomarker band calibration, and carry dissemination into the DAV / DGVFM channel. Involvement scales with phase (advisory in Phase 1, central in Phase 2). |

### Significance

This study would provide the first German evidence linking CGM-based diabetes management to occupational disability incidence. Such a publication would foster actuarially justified, individualised BU underwriting for T1D on better terms. Results would be relevant to the DAV (Deutsche Aktuarvereinigung), BU insurers, the G-BA (DMP design), and research funders (the federal research ministry, Horizon Europe).

**Target journals**: *Diabetologia*, *Diabetes Care*, *European Journal of Health Economics*; for the actuarial-translation output additionally *European Actuarial Journal* / *Blätter der DGVFM*

---

### Timeline

| Phase | Activity | Estimated duration |
|---|---|---|
| **Partnership** | Outreach, scope alignment, authorship agreement | 1–3 months |
| **Approvals** | Ethics application (ethics committee of the lead institution) | 2–4 months |
| | FDZ Gesundheit application (requires ethics approval; portal opened Oct 2025 — no track record yet) | 6–12 months |
| | DRV data linkage application (parallel) | 3–6 months |
| **Data & analysis** | Data preparation, cleaning, propensity matching, survival analysis | 6–12 months |
| **Publication** | Writing, peer review, revision | 6–12 months |
| **Total** | First contact → publication | **~30–42 months** planning range (the phases above sum to 21–43 months if run in sequence) |

Earliest realistic publication: **2029** — 30–42 months from first contact, and no academic lead has been approached yet (as of 2026-11).

### Relation to product development

The research track and any product development are independent: the study will not produce results before 2029 at the earliest and cannot be a prerequisite for a product. An insurer that wants to act on the existing evidence does not have to wait for it.

### Note on AI assistance

Claude (Anthropic, models of the Claude family, used through Claude Code, 2026) was used in preparing this proposal and the underlying evidence memos: for structuring, draft wording, German–English translation, support with literature searches, and for calculations and the scripts behind the figures. The author has reviewed the content and is responsible for it. Not all source citations were checked against the full text, but the essential ones were; the verification status of each source is recorded in `evidence/verification_log.md`. Claude is not an author of this document.

---

*Contact: Dr. Bernd Reinhold — bernd.reinhold@diabsurance.de — diabsurance.de · Repository: https://github.com/Eddimed/diabsurance-evidence*
