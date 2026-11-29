# Verification log — paper-by-paper results

Ledger of citation and figure verifications for this evidence base (working draft v1.0, 2026-11-29). Each entry records what was checked, what it turned out to be, and where a reader of the evidence could misread a figure. It lists facts, not the history of how they were found.

---

## Still open

- **ATTD 2023** (Battelino et al., *Lancet Diabetes Endocrinol*) quantitative thresholds: abstract only; paywalled [requires verification].
- **"Dead in bed <40"** older review estimate (~6 % of deaths <40 y; 2–6 per 10,000 patient-years): secondary summary only; primary source not identified [requires verification].
- **Toppe 2019** cohort-comparison confidence intervals: citation and the 5.6 %/trend figure are abstract-verified; the CIs appear only in the full-text tables.
- **No contemporary (post-CGM) German adult severe-hypoglycaemia or DKA rate exists** in the sources found: Schütt 2012 covers data to September 2010 and Kalscheuer 2019 covers 2000–2016, while adult CGM use rose from ~15 % (2017) to >80 % (2024). A DPV-only study of adults ≥18, 2017–2025, repeating the endpoint definitions of those two papers is sketched in `../research_proposal_cgm_bu_gkv.md` §"Adjacent study".
- **Cai 2025 is a T2D cohort**; it must carry that qualifier wherever it is cited in a T1D context.
- **Korea CGM/AID values** differ between the 2024 snapshot and the trajectory used in `../plots/uptake_plots.py`.

---

## Resolved — mortality and DPV strand

**Patsoukaki 2025** (*Lancet Diabetes Endocrinol*; PMID 40876474): headline HRs confirmed (0.89 / 0.71); the >60 y HR moves 0.89 → 1.47 once diabetes duration is added. Paywalled; cite the DOI.

**Rawshani 2017** (*NEJM*, PMID 28402770) is a *temporal-trends* paper, not an HbA1c-band paper. The HbA1c-band HRs (2.36 … 8.51) are **Lind 2014's**. The companion *Circulation* 2017 paper gives risk-factor strata (0-factor all-cause HR 1.31, not significant).

**DDG 2025 ref [28] = Carstensen 2021** (*BMJ Open Diabetes Res Care*, PMC7929801), a **Danish** study. The −8.1 / −8.2 y life-expectancy shortening at age 25 is therefore a Danish 2016/17 figure, not a German one. Any comparison with the Scottish gap (Livingstone 2015: 11.1 / 12.9 y at age 20) differs in country, age basis and period, so it cannot be read as a difference in care quality.

**Multicountry mortality trend paper** (six cohorts, 2000–2016, annual change −2.1 % to −5.8 %) is **Ruiz et al., *Diabetologia* 2022;65:964–972** (PMID 35314870, PMC9076725). The "2–5× general population", N = 179,514 and 18,105 deaths come from the full text.

**Pop-Busui 2009** (PMID 19470886): CAN OR 0.69 / 0.70 confirmed; the measured outcome is cardiac autonomic function, not clinical cardiovascular events.

**Lachin 2022** (PMID 35972222): first author Lachin (a rebuttal of Beck 2019); the exposure is estimated TIR from sparse fingerstick profiles, not sensor-CGM TIR.

**Cross-registry renal**: Dena 2021 (PMC8586278); DPV is the highest confirmed rate, but DPV covers Austria and Germany.

**DPV trend numbers and PMC8024935.** PMC8024935 is **Kordonouri & Kerner, *Internist* 2021**, a German narrative CME review with no original data. The numbers it reports belong to:
- **van den Boom, Karges, … Holl, *Diabetes Care* 2019** (n = 96,547; median age 17.9 y, so the paediatric qualifier must travel; the 38 % CGM figure is whole-cohort, adults 15 %; the CGM series counts any use ≥1 day/year and was predominantly short-term diagnostic until 2015). Memo: `van_den_boom_2019_diabetescare_analysis.md`.
- **Kalscheuer 2019** (DKA, adults, 2000–2016, n = 46,966): 2.5 /100 py (95 % CI 2.1–3.0) overall, 4.03 at age 18–30, HbA1c gradient 0.88 (<7 %) vs 6.04 (≥9 %), pump not associated with higher DKA. **These are DKA rates, not severe hypoglycaemia.**
- **Schütt 2012** (severe hypoglycaemia by age band, DPV, September 2010): per-band rates ≤20 y 21.8, 21–40 y 29.9, 41–60 y 38.1, 61–80 y 40.3, >80 y 37.8 per 100 py. The pooled ≤60 y figure (24.3) is 74.8 % children and understates adult SH; the age gradient is about 1.35× among adults, not ~10×. HbA1c falls while SH rises across bands (cross-sectional, duration-confounded: descriptive only). Memo: `schuett_2012_diabetmed_analysis.md`.

The trend endpoints (HbA1c >9 %, ≥1 severe hypoglycaemia, hypoglycaemic coma) are **per-year patient prevalences**; there is no event denominator.

**Pratley 2020** (WISDM, *JAMA* 323:2397): RCT, T1D ≥60 y, SH 1.9 vs 22.4 /100 py (P = .02; 1 vs 10 participants), Poisson model adjusted for prior-12-month SH. Randomised counterweight to Kim 2026's between-group SH aHR 1.03 (a different endpoint construct). Memo: `pratley_2020_jama_analysis.md`.

**Dehn-Hindenberg et al., *Diabetes Care* 2021;44(12):2656–2663** (PMID 34697032, open access) is the source of the 46.4 % figure (families reporting moderate-to-severe financial losses after a child's T1D diagnosis); DDG ref [19]. Paediatric-onset; the outcome is measured on the parents (15.1 % of mothers stopped working, 11.5 % reduced hours). It is household-economics evidence, not mortality or BU evidence for the insured life.

**DDG ref [18] = Bächle 2012** (*Diabet Med* 29:1327, PMID 22417295, n = 14,185 DPV) for the €3,524 paediatric cost figure, with comparator **Icks 2004** (PMID 15216447, €2,611). Both are paediatric, DPV and pre-CGM (test-strip monitoring was 29 % of 2007 cost): usable as a cost-structure baseline, not as current figures.

**CGM cost-utility review**: DOI 10.1007/s40273-024-01388-6 is **de Jong et al. 2024**. ICERs range from cost-saving to $4.86M/QALY, incremental QALYs −0.01 to +3.81; all 25 manufacturer-sponsored analyses favoured CGM and 4 publicly funded UK/Canada analyses did not.

**Lind 2014** (full text): the complete HbA1c gradient (2.36 / 2.38 / 3.11 / 3.65 / 8.51), the renal gradient (normoalbuminuria 2.76 → CKD-5 28.09), and the continuous HR 1.30 per +1 % HbA1c are in `lind_2014_nejm_analysis.md`. Follow-up was 1998–2011.

Full text read for: De Meulemeester 2024, de Boer 2014, Hallström 2022, Tauschmann 2020, IQWiG D12-01, the G-BA 2016 decision documents, BARMER 2022, Okuno 2025, DCCT/EDIC 2016 mortality (`dcct_edic_2016_diabetescare_analysis.md`), Bebu 2023 (`bebu_2023_diabetescare_analysis.md`). Karges 2023 is verified from the abstract only.

---

## DCCT/EDIC long-term strand

20 primary papers read in full text, each with a dedicated `*_analysis.md` memo (plus the Klein 2015 commentary). Index: [`dcct_edic_longterm_effects.md`](dcct_edic_longterm_effects.md). Two flags apply:

- **de Boer 2011** ESRD / kidney-failure reduction is **not significant** (P = 0.10); cite the impaired-GFR −50 % instead.
- **Virtual DCCT #3** (Horton/Kovatchev 2025) is a **secondary analysis, not a DCCT/EDIC-Group paper**, showing CGM metrics ≈ HbA1c on *reconstructed* CGM. It does not close the real-CGM → hard-endpoint gap.

---

## Consistency checks on the briefs

- **Danish LE figure**: relabelled "Denmark" wherever the −8.1 / −8.2 y gap appears (brief cross-source table, Figure 2 caption and plot, appendix, `mortality_literature.md`, `mortality_public_data.md`, `../knowledge/mortality/german_t1d_le.md`).
- **Ruiz 2022** replaces the non-existent "Gagnum et al., Lancet D&E 2022" in the mortality brief, `mortality_literature.md`, `ratio_reference.md` and `../knowledge/mortality/international_comparators.md`.
- **Brief arithmetic**: ">20× spread (0.88 → 8.51)" is ≈ 9.7× (and mixes reference populations). The Figure 6 country ranking was corrected to the plot data (UK ~380k CGM users exceeds Germany ~272k; Germany's 23 % adult AID share is not the highest: USA 35 %, Sweden 38 %).
- **A3 status**: `../knowledge/actuarial/hr_to_premium_bridge.md` records A3 ≈ 1 from four matched quote pairs from one online tool on one day (HbA1c band not recorded), i.e. n = 4 and not a pool-level result.
- **T1D counts**: ~340,000 adults + ~32,000 children (DDG 2025); the older ~300,000 all-ages estimate is kept as such.
- **Kim's variability split** (GMI ≥7 % AND CV ≥36 % against the rest) confounds mean glycaemia and variability, so it does not isolate variability within an HbA1c stratum.
- **BU-cause bucket**: the retinopathy figure listed under "Nervensystem" in the reinsurance brief is consistent with the dossier's own bucket "Nervensystem + Sinnesorgane" (`../knowledge/invalidity/bu_ursachen/nervensystem.md`); not an error.
- **2026 extrapolation**: the single midpoint MRR 2.7 was replaced by the range 2.3–4.0 (T1D decline −2.1…−5.8 %/yr × control decline −1 %/yr [unsourced] or −4 %/yr [Swedish controls 2002–19]; the 2002–19 MRR rose 2.33 → 3.42). Propagated to `evidence_brief_mortality.md` (§4.1c, §4.5, Fig 1 and Fig 3 captions), `exec_brief_de.md` (Fig 1 caption), `mortality_literature.md`, `../knowledge/mortality/cgm_aid_effect_on_mortality.md`, `kim_2026_diabetologia_analysis.md`, `../plots/mortality_trajectory_plots.py` (Fig 1 cone, Fig 3 control scenarios). The chained CGM-subgroup values are now ≈ 0.9–1.7 and remain illustrative arithmetic; their main uncertainties are tabulated in the brief §4.5.
