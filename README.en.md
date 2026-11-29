# CGM-based risk stratification of type 1 diabetes for life and disability insurance — evidence dossier

**English** · [Deutsch](README.md)

**Working draft v1.0, 2026-11-29. Not peer-reviewed.**

This repository collects the evidence behind one idea: for people with type 1 diabetes (T1D) who use a continuous glucose monitor (CGM) or an automated insulin delivery system (AID), better glycaemic control and fewer complications should be reflected in life-insurance (RLV) and occupational-disability (BU) premiums. The CGM Risk Score (CRS) is a proposed way to do that. The material is written for reinsurance and life/disability actuaries, DAV-affiliated reviewers and epidemiologists.

**Status.** The project that produced this work is paused because no insurer was willing to act as a partner. The material is published openly so that others can use it, check it, and build on it — ideally so that an insurer offers an improved BU product for people with diabetes. Today a diabetes BU product exists but is very expensive; the gap is better premium surcharges that reflect CGM and AID progress. The draft has been sent to the DDG working group Soziales for comment; no review has been completed.

## Where to start

| File | What it is |
|---|---|
| [`crs_overview_de.md`](crs_overview_de.md) | Overview of the CGM Risk Score: what it is, how it would work and what is evidenced (German only for now) |
| [`evidence_brief_mortality.md`](evidence_brief_mortality.md) | Lead document: T1D mortality evidence (Kim 2026, Wei 2025, DCCT/EDIC) and what it implies for life-insurance pricing |
| [`evidence_brief_reinsurance.md`](evidence_brief_reinsurance.md) | The same for occupational disability (BU) |
| [`exec_brief_de.md`](exec_brief_de.md) | German short summary |
| [`research_proposal_cgm_bu_gkv.md`](research_proposal_cgm_bu_gkv.md) / [`_de`](research_proposal_cgm_bu_gkv_de.md) | Open proposal for a retrospective cohort study (German claims data and pension-insurance data), and a small DPV registry study |
| [`research_question_variability_reanalysis.md`](research_question_variability_reanalysis.md) / [`_de`](research_question_variability_reanalysis_de.md) | Open re-analysis question for the Kim cohort: does glycaemic variability predict outcomes within good mean control? |
| [`knowledge/actuarial/hr_to_premium_bridge.md`](knowledge/actuarial/hr_to_premium_bridge.md) | From a hazard ratio to a premium: the chain of assumptions (A1–A7) |
| [`knowledge/actuarial/crs_calibration.md`](knowledge/actuarial/crs_calibration.md) | The CRS band calibration |
| [`evidence/verification_log.md`](evidence/verification_log.md) | What was verified against full text, what was corrected, what is still open |
| [`glossary.md`](glossary.md) | Abbreviations (clinical, epidemiological, actuarial, regulatory) |
| [`knowledge/ARCHITECTURE.md`](knowledge/ARCHITECTURE.md) | How `evidence/` and `knowledge/` relate |

`evidence/` holds one memo per source paper; `knowledge/` groups them by topic (mortality, invalidity, actuarial, regulatory); `plots/` and `scripts/` regenerate the figures (`pip install -r requirements.txt`, then `python plots/<script>.py`).

## Read this before citing a number

- **Four scopes are not the same population.** The mortality evidence is T1D-specific; the Allianz diabetes tariff covers all diabetes types and is priced on HbA1c; the CRS gate is "anyone with diabetes who uses a CGM". Do not generalise a T1D finding to diabetes broadly.
- **"General population" is not an insurer's "standard class".** An insurer's standard class is insured lives (individually underwritten life cover prices off the non-smoker table). Re-based onto DAV 2008 T, the parity results land at roughly 1.03–2.10×, not at standard. Details: `knowledge/actuarial/hr_to_premium_bridge.md` §2.1.
- **CGM effects are observational and short.** The headline Kim 2026 cohort compares CGM users with non-users (not with the general population), has a median follow-up of 1.6 years, and is Korean. No long-term CGM-to-mortality or CGM-to-disability data exist; `evidence/study_durations.md` says what each follow-up window can detect.
- **Sources are marked.** "Verified" means full text was read against the memo; `[requires verification]` or `[unverified]` means it was not. The log is in `evidence/verification_log.md`.
- **Known open items in this draft:** the Allianz comparison rests on four matched quote pairs from one tool on one day (HbA1c band not recorded); the surcharge levels quoted for BU are commonly cited but have no published source here; the Allianz tariff mechanism is described from the product page, the policy conditions were not checked; legal readings (DSGVO, §213 VVG, §20 AGG) are the author's and unverified by a lawyer; the illustrative 2026 CGM-subgroup value in `evidence_brief_mortality.md` §4.5 is arithmetic, not an observation, and its main uncertainties (transfer of the Korean aHR to Germany; possible double counting of CGM effects in the inputs) are open.

## Conflict of interest

The author is an insurance broker (§34d GewO) and lives with T1D. The CRS concept was developed with a commercial aim, and the author keeps a professional interest in better BU cover for people with diabetes.

## Funding

The work was funded under the German Federal Ministry for Economic Affairs' programme *Innovationsprogramm für Geschäftsmodelle und Pionierlösungen (IGP)* (project "Berufsunfähigkeitsversicherung für gut eingestellte DiabetikerInnen", grant number (FKZ) 16GM404501). The funder is not responsible for the content.

## AI assistance

Claude (Anthropic, models of the Claude family, used through Claude Code, 2026) was used in preparing the memos, briefs, research proposal and figure scripts: for structuring, draft wording, German–English translation, support with literature searches, and for calculations and scripts. The author has reviewed the content and is responsible for it. Claude is not an author. Not all source citations were checked against the full text, but the essential ones were; the verification status of each source is recorded per source in `evidence/verification_log.md`, and items without a "verified" mark should be treated as unchecked.

## Licence

Texts, tables and figures: **CC BY 4.0**. Scripts and build files: **MIT**. Copyright (c) 2026 Dr. Bernd Reinhold. Third-party material is not covered. See [`LICENSE.md`](LICENSE.md) and [`LICENSES/`](LICENSES/).

## Cite

Reinhold B (2026). *CGM-based risk stratification of type 1 diabetes for life and disability insurance: evidence dossier (working draft v1.0).* Diabsurance. Version 1.0, Zenodo. <https://doi.org/10.5281/zenodo.24664563> (DOI of this version; [10.5281/zenodo.24664562](https://doi.org/10.5281/zenodo.24664562) always resolves to the latest version). Repository: <https://github.com/Eddimed/diabsurance-evidence>. Machine-readable: [`CITATION.cff`](CITATION.cff).

## Contributing

This repository is a citable snapshot, not an actively maintained project. Release v1.0 is tagged so that it can be cited (DOI: [10.5281/zenodo.24664563](https://doi.org/10.5281/zenodo.24664563)); changes after that are made as new, tagged versions. Issues are open for corrections, new sources and counter-evidence. Because the project is paused, replies may take time, and there is no backlog or contribution guide yet; these will be added if someone wants to build on the material.

## Contact

Dr. Bernd Reinhold — bernd.reinhold@diabsurance.de.
