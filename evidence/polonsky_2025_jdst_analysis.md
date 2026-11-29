# Detailed Analysis — Polonsky WH, Soriano EC et al., *J Diabetes Sci Technol* 2025

**Citation**: Polonsky WH, Soriano EC, Levrat-Guillen F, Chichmarenko M, Sandoval H, Bastian A, Fortmann AL, Kwist A, Vallis M. *Does Continuous Glucose Monitoring Use Prompt Greater Engagement in Self-Management? A Randomized Controlled Trial Focusing on Adults With Type 2 Diabetes.* J Diabetes Sci Technol. 2025;19322968251361031. DOI [10.1177/19322968251361031](https://doi.org/10.1177/19322968251361031). **PMID 40781797**.

**Source for this memo**: full text of the paper (author-supplied reprint; also PMC12335428). Numbers are read from the primary paper, not from the Soriano 2026 companion's Table 2 reproduction.

**Funding & COI**: Study funded by **Abbott Diabetes Care**. W.H. Polonsky consults for Abbott, Dexcom, Senseonics. M. Vallis consults for Abbott, Medtronic. F. Levrat-Guillen and A. Kwist are Abbott Diabetes Care employees and co-authors. E.C. Soriano (Scripps Whittier, who became the qualitative-companion lead in Soriano 2026) is co-author here too. The methodological apparatus (latent change score modeling under ITT; randomized assignment; both arms receive new device) is solid; the funding source should be declared whenever the paper is cited.

**Relationship to Soriano 2026**: This is the **parent RCT** of the qualitative companion analysed in [`soriano_2026_doc_analysis.md`](soriano_2026_doc_analysis.md). Soriano 2026's n=31 sub-sample is drawn from the n=54 CGM arm of the present trial. The two papers are complementary: this one delivers the *quantitative engagement effect* and the *HbA1c trajectory*; Soriano 2026 delivers the *mechanism* (self-efficacy mediating between CGM exposure and outcomes).

---

## 1. Headline findings

### 1.1 Trial design and sample

| Item | Value |
|---|---|
| Design | RCT, 3-month, two-arm parallel, ITT analysis |
| Setting | United States, recruited via Taking Control of Your Diabetes (TCOYD), Thrivable, social media |
| Inclusion | T2D duration > 12 months, ≥ 1 antihyperglycaemic, age ≥ 21 y, baseline HbA1c > 7.5 %, CGM-naive, English-speaking, smartphone-equipped |
| Exclusion | Fast-acting insulin use (MDI / pump) |
| Randomisation | Blinded statistician-generated sequence, 1:1 |
| Sample size | **n = 110** (CGM n = 54, SMBG n = 56) — *underpowered for secondary HbA1c-between-group outcome* (planned 75/group, achieved 54/56 due to slow enrolment) |
| Devices | CGM arm: **FreeStyle Libre 3** (Abbott); SMBG arm: FreeStyle Precision Neo + 3-month test-strip supply (Abbott) |
| Real-world conditions | No HCP guidance or coaching beyond standard FreeStyle website instructions; research assistants available on request |
| Recruitment window | Nov 2023 – May 2024 |
| Primary outcome | **IGMSS** (Impact of Glucose Monitoring on Self-Management Scale, Vallis 2024) — 18-item, 1–5 Likert, three subscales (Capability / Opportunity / Motivation), COM-B model basis |
| Secondary outcome | HbA1c via home test kit (University of Minnesota Advanced Research Diagnostic Laboratory) |
| 3-month retention | CGM 87.0 % (47/54), SMBG 82.1 % (46/56) |

### 1.2 Baseline characteristics (Table 1)

| Variable | Total (n=110) | CGM (n=54) | SMBG (n=56) | p |
|---|---|---|---|---|
| Age | 57.7 ± 12.0 | 57.1 ± 12.2 | 58.2 ± 11.9 | 0.62 |
| Female | 67.3 % | 74.1 % | 60.7 % | 0.14 |
| Non-Hispanic White | 72.7 % | 70.4 % | 75.0 % | 0.32 |
| Bachelor's degree+ | 50.9 % | 59.3 % | 42.9 % | 0.37 |
| Income ≥ $50,000 | 58.1 % | 61.1 % | 55.4 % | 0.20 |
| Currently using SMBG | 70.9 % | 66.7 % | 75.0 % | 0.34 |
| On oral diabetes med | 95.5 % | 98.1 % | 92.9 % | 0.18 |
| On basal insulin | 23.6 % | 25.9 % | 21.4 % | 0.58 |
| On weekly GLP-1 (injectable) | 34.5 % | 33.3 % | 35.7 % | 0.79 |
| **Baseline HbA1c (%)** | **9.0 ± 1.6** | **9.2 ± 1.6** | **8.9 ± 1.6** | 0.38 |

No statistically significant baseline differences — randomisation succeeded at this n.

### 1.3 Primary outcome — engagement (IGMSS)

**Latent change score model results (Table 2), adjusted for race/ethnicity, gender, age, baseline insulin use, full ITT n = 110.**

| Outcome | Adjusted between-group `b` | `β` | p |
|---|---|---|---|
| **IGMSS total** | **+0.61** | 0.30 | **< 0.001** |
| Capability subscale | **+0.76** | 0.36 | **< 0.001** |
| Opportunity subscale | **+0.46** | 0.23 | **0.001** |
| Motivation subscale | **+0.66** | 0.28 | **< 0.001** |

All four IGMSS outcomes show statistically significant CGM-superiority over SMBG, with medium effect sizes (β = 0.23–0.36).

**Within-group paired changes (Table 2)**:

| Group | IGMSS total baseline | IGMSS total 3 mo | Δ | Cohen's d | p |
|---|---|---|---|---|---|
| CGM | 3.9 ± 0.8 | 4.4 ± 0.4 | +0.50 | **0.631** | < 0.001 |
| SMBG | 3.6 ± 0.9 | 3.7 ± 0.9 | +0.11 | 0.099 | 0.485 |

Within-arm: only CGM arm showed statistically significant within-group improvement on all four IGMSS measures; SMBG arm did not change. Effect sizes: CGM medium-to-large (d = 0.47–0.70), SMBG small (d = 0.03–0.18).

### 1.4 Secondary outcome — HbA1c

**Within-group changes (Table 2, paired t-tests)**:

| Group | Baseline HbA1c | 3-month HbA1c | Δ | Cohen's d | p |
|---|---|---|---|---|---|
| **CGM** | **9.2 ± 1.6 %** | **8.3 ± 1.7 %** | **−0.95 %** | **−0.651** | **< 0.001** |
| SMBG | 8.9 ± 1.6 % | 8.4 ± 1.5 % | −0.46 % | −0.279 | 0.065 |

**Adjusted between-group latent change** (covariate-adjusted, ITT, n = 110):

| `b` | `β` | p |
|---|---|---|
| **−0.39 %** | −0.13 | **0.170** |

**Critical interpretation**: the unadjusted within-group difference (≈ 0.5 %) exceeds the Lind 2008 clinical-significance threshold of 0.3 % between-group differential change — but the *adjusted between-group statistical test does not reach significance* (p = 0.170). The paper attributes this to limited sample size (the trial was powered for IGMSS, not for HbA1c). The clinical pattern is consistent with prior CGM-T2D evidence but the present RCT alone is not the proof.

### 1.5 How to cite the HbA1c result

The within-arm pattern (~1 % HbA1c drop in the CGM arm vs ~0.5 % in the SMBG arm) is easy to over-read. The between-group test failed significance (p = 0.170) because the trial was underpowered for HbA1c, so the result must not be described as a CGM-attributable benefit "proven" in this RCT. A defensible claim from Polonsky 2025 alone is: **"CGM use significantly increases self-reported engagement with diabetes self-management (IGMSS total adjusted between-group `b` +0.61, p < 0.001), with a clinically meaningful HbA1c pattern that did not reach statistical significance in this 110-participant pilot."**

The CGM-vs-SMBG HbA1c case has to be carried by the broader literature (Ferreira 2024 meta-analysis; Lind 2024 Steno2tech; Layne 2024 Dexcom long-term; Martens 2021 MOBILE basal-insulin) — Polonsky 2025 contributes a suggestive direction but not a stand-alone significant finding for HbA1c.

---

## 2. Methods — verbatim where it matters

### 2.1 Sample size and power

The trial was explicitly **powered for IGMSS** (primary outcome). Sample size estimate: SD of 0.60–0.70 on IGMSS, minimally important difference of 0.5 SD, 80 % power, 95 % CI → 63 / arm, target 75 / arm with attrition margin. Final randomised n = 54/56 (due to slow enrolment) — below target but still detected a strong between-group IGMSS effect.

**The trial was *not* powered for HbA1c**. The HbA1c results are exploratory. The paper is explicit about this throughout.

### 2.2 Latent change score modeling

Mplus v8.11, maximum likelihood, structural equation modeling. Latent change score for each outcome estimated as an error-free latent variable representing baseline → 3-month change, with full ITT (n = 110) preserved via FIML for participants with missing 3-month data (CGM 7/54 missing, SMBG 10/56 missing). Treatment group and covariates (race/ethnicity, gender, age, baseline insulin use) entered as predictors of the latent change score. Both unstandardised (`b`) and standardised (`β`) coefficients reported.

### 2.3 IGMSS scale (Vallis 2024, Can J Diabetes)

18 items, 5-point Likert (1 strongly disagree → 5 strongly agree). Three subscales mapping to the COM-B behaviour-change framework:

- **Capability**: knowledge support for self-management (sample item: *"helped me to understand how specific foods, exercises and stress directly affects my glucose levels"*).
- **Opportunity**: device characteristics + HCP / family interactions (sample item: *"helped me to have more useful conversations with my health care provider about diabetes management"*).
- **Motivation**: engagement / self-management motivation (sample item: *"helped me to become more optimistic about living with diabetes"*).

Total = simple sum across all items. IGMSS internal consistency, factor structure, construct validity in Vallis et al. 2024.

### 2.4 What is NOT in the study

- **No objective behaviour measurement**: no accelerometer for physical activity, no remote-device-monitoring confirmation of CGM wear, no medication-adherence pill-counts. The paper notes this as a future-study aim.
- **No blinding of device assignment** (impossible in a CGM-vs-SMBG device trial).
- **No HCP-support tracking** during the 3-month window — participants may have received independent care that influenced outcomes.
- **No subgroup analyses by insulin status** (the limited n = 26 basal-insulin sub-sample precluded powered subgroup tests).
- **No follow-up beyond 3 months** — durability question explicitly open.

---

## 3. Strengths

1. **Genuine RCT with randomised assignment** — addresses the strongest source of confounding (self-selection into CGM use), which is the main weakness of every observational CGM-vs-non-CGM comparison including Kim 2026 within-group analysis.
2. **Both arms receive a new device** — controls for novelty / Hawthorne effects that haunt CGM-only-intervention designs.
3. **ITT preserved via latent change score / FIML** — 100 % of randomised participants included in primary analysis, not just completers.
4. **Quantitative engagement outcome** — IGMSS is the recently-validated (Vallis 2024) measure for the COM-B-axis behaviour change that prior qualitative work had only described narratively.
5. **Real-world minimal-HCP-support condition** — the engagement and HbA1c effects accrue from device use *alone*, not from structured education. This is a stronger inferential design for CGM-as-self-management-tool than the prior MOBILE-style trials with coaching.
6. **First and corresponding author is a senior diabetes-psychology researcher** (Polonsky, Behavioral Diabetes Institute).

## 4. Limitations

The paper's own limitations section (verbatim summary):

1. **Self-report-only engagement measurement** — IGMSS is the only behaviour proxy; no objective measures.
2. **No device-assignment blinding** (typical for device trials).
3. **Unknown HCP support during study window**.
4. **Only 3 months** — durability open.
5. **Underpowered for subgroup analyses** (insulin vs non-insulin in particular).
6. **Sample skew**: 72.7 % non-Hispanic White, 67.3 % female — not representative of T2D ethnic/sex distribution (T2D prevalence is markedly higher in African American and Hispanic populations; CGM prescription disparities documented separately).

Additional assessments:

7. **HbA1c secondary outcome statistically not significant between groups** (p = 0.170). Underpowering is the stated cause. Citing language must reflect this.
8. **Abbott funding + author employment**: the trial was sponsor-funded and two authors are sponsor employees; the comparator (FSL3 vs Precision Neo) is the sponsor's own product pair. Randomisation and ITT analysis mitigate bias risk; the COI is declared in the paper.
9. **English-speaking US sample** — external validity to a German T2D-on-CGM population is limited (US health-system context, no statutory insurance baseline, different CGM-uptake driver landscape).
10. **CGM-naive at baseline** — the trial measures the *onboarding effect* of CGM, not the steady-state mortality-relevant effect of sustained CGM use. The CGM-effect chain (Link 1: CGM → glycaemic control) is informed by both, but they answer different questions.
11. **3-month window misses the persistence question** — Soriano 2026 (the qualitative companion) surfaces that 52 % of post-study CGM-discontinuers regressed to pre-study behaviour within weeks. Polonsky 2025 cannot speak to durability.

---

## 5. Use in the briefs

### 5.1 Numbers to use

| Use | Number | Source |
|---|---|---|
| **Engagement effect — load-bearing finding** | IGMSS total adjusted between-group **b = +0.61, β = 0.30, p < 0.001** | Table 2 |
| Capability subscale effect | b = +0.76, β = 0.36, p < 0.001 | Table 2 |
| Opportunity subscale effect | b = +0.46, β = 0.23, p = 0.001 | Table 2 |
| Motivation subscale effect | b = +0.66, β = 0.28, p < 0.001 | Table 2 |
| Within-CGM-arm HbA1c trajectory | 9.2 % → 8.3 %, Δ −0.95 %, d = −0.651, p < 0.001 | Table 2 |
| Within-SMBG-arm HbA1c trajectory | 8.9 % → 8.4 %, Δ −0.46 %, d = −0.279, p = 0.065 | Table 2 |
| **Adjusted between-group HbA1c difference — n.s.** | **b = −0.39 %, β = −0.13, p = 0.170** | Table 2 |
| Sample size | n = 110 (CGM 54, SMBG 56) | §Results |
| 3-month retention | CGM 87 %, SMBG 82 % | §Results |
| Recruitment window | Nov 2023 – May 2024 | §Results |

### 5.2 Suggested wording

> An Abbott-funded randomised controlled trial in CGM-naive US adults with T2D not using fast-acting insulin (Polonsky et al., *J Diabetes Sci Technol* 2025; n = 110 randomised 1:1 to FreeStyle Libre 3 vs FreeStyle Precision Neo + test strips, 3 months) demonstrated significantly greater gains in self-management engagement among CGM users than SMBG users on the IGMSS (Impact of Glucose Monitoring on Self-Management Scale, Vallis 2024): adjusted between-group `b = +0.61` on the total score (`β = 0.30, p < 0.001`), with consistent effects across all three subscales (capability `b = +0.76`, opportunity `b = +0.46`, motivation `b = +0.66`; all `p ≤ 0.001`). HbA1c trajectories were directionally consistent (CGM arm 9.2 → 8.3 %, Δ −0.95 %, `p < 0.001` within-group; SMBG arm 8.9 → 8.4 %, Δ −0.46 %, `p = 0.065` within-group) but the adjusted between-group HbA1c difference was not statistically significant (`b = −0.39 %, p = 0.170`) — the trial was powered for IGMSS, not for HbA1c. Population qualifier: T2D, CGM-naive, no fast-acting insulin; US English-speaking; 72.7 % non-Hispanic White. Mechanism of the engagement-effect detailed in the Soriano et al. 2026 qualitative companion (see [`soriano_2026_doc_analysis.md`](soriano_2026_doc_analysis.md)).

### 5.3 Note on the Soriano sub-sample

The Soriano 2026 sub-sample within-group HbA1c change (9.2 → 8.2 %, n = 31 interviewees) differs slightly from this RCT's CGM-arm within-group change (9.2 → 8.3 %, n = 54); the interviewees were a sub-sample. When citing the HbA1c result, use "~0.95 % reduction in the CGM arm (within-arm p < 0.001; between-group difference not statistically significant in this 110-participant pilot, p = 0.170)".

### 5.4 Population qualifier

When citing Polonsky 2025:

> *"…in CGM-naive US adults with type 2 diabetes not on fast-acting insulin (Polonsky et al. 2025; n = 110 Abbott-funded RCT)"*

Same qualifier as Soriano 2026 (the sub-sample analysis). Not generalisable to T1D, not generalisable to CGM-experienced T2D, not generalisable to fast-acting-insulin T2D, not directly transportable to the German statutory-insurance T2D-on-CGM context (the US recruitment included Taking Control of Your Diabetes and Thrivable — self-selected motivated populations).

---

## 6. Relation to Polonsky 2026 EDM (Endocrinol Diabetes Metab)

The Polonsky group has a **further** 2026 paper: *Endocrinology, Diabetes & Metabolism* ("How CGM Use in Adults With Type 2 Diabetes Leads to Glycemic Benefits"), analysed separately in [`polonsky_2026_edm_analysis.md`](polonsky_2026_edm_analysis.md). That paper is a **prospective observational** study (different design from the present RCT), examining real-world CGM-initiation in a 12-month CGM-supply programme and identifying medication and behaviour changes as mediators of glycaemic benefit. The two papers complement each other: this one establishes the engagement effect under RCT-grade randomisation; the 2026 paper extends to medication- and behaviour-change mediator analysis at scale.

---

*Based on full-text Polonsky et al., J Diabetes Sci Technol 2025;19322968251361031.*
