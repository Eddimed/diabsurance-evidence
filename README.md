# CGM-based risk stratification of type 1 diabetes for life and disability insurance — evidence dossier

**Working draft v1.0, 2026-11-29. Not peer-reviewed.**

This repository collects the evidence behind one idea: for people with type 1 diabetes (T1D) who use a continuous glucose monitor (CGM) or an automated insulin delivery system (AID), better glycaemic control and fewer complications should be reflected in life-insurance (RLV) and occupational-disability (BU) premiums. The CGM Risk Score (CRS) is a proposed way to do that. The material is written for reinsurance and life/disability actuaries, DAV-affiliated reviewers and epidemiologists.

**Status.** The project that produced this work is paused because no insurer was willing to act as a partner. The material is published openly so that others can use it, check it, and build on it — ideally so that an insurer offers an improved BU product for people with diabetes. Today a diabetes BU product exists but is very expensive; the gap is better premium surcharges that reflect CGM and AID progress. The draft has been sent to the DDG working group Soziales for comment; no review has been completed.

## Where to start

| File | What it is |
|---|---|
| [`evidence_brief_mortality.md`](evidence_brief_mortality.md) | Lead document: T1D mortality evidence (Kim 2026, Wei 2025, DCCT/EDIC) and what it implies for life-insurance pricing |
| [`evidence_brief_reinsurance.md`](evidence_brief_reinsurance.md) | The same for occupational disability (BU) |
| [`exec_brief_de.md`](exec_brief_de.md) | German short summary |
| [`research_proposal_cgm_bu_gkv.md`](research_proposal_cgm_bu_gkv.md) / [`_de`](research_proposal_cgm_bu_gkv_de.md) | Open proposal for a retrospective cohort study (German claims data and pension-insurance data), a small DPV registry study, and a re-analysis question for the Kim cohort |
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

The author is an insurance broker (§34d GewO) and has T1D himself. He developed the CRS concept with a commercial aim and keeps a professional interest in better BU cover for people with diabetes. Publishing the calibration openly gives it to every insurer and reinsurer, including those it might compete with; that was a conscious decision.

## Funding

The work was funded under the German Federal Ministry for Economic Affairs' programme *Innovationsprogramm für Geschäftsmodelle und Pionierlösungen (IGP)* (project "Berufsunfähigkeitsversicherung für gut eingestellte DiabetikerInnen", grant number (FKZ) 16GM404501). The funder is not responsible for the content.

## AI assistance

Large parts of the memos and briefs were drafted with AI assistance (Claude, Anthropic) and checked by the author. The verification status of each source is recorded per source in `evidence/verification_log.md`; items without a "verified" mark should be treated as unchecked.

## Licence

Texts, tables and figures: **CC BY 4.0**. Scripts and build files: **MIT**. Copyright (c) 2026 Dr. Bernd Reinhold. Third-party material is not covered. See [`LICENSE.md`](LICENSE.md) and [`LICENSES/`](LICENSES/).

## Cite

Reinhold B (2026). *CGM-based risk stratification of type 1 diabetes for life and disability insurance: evidence dossier (working draft v1.0).* Diabsurance. <https://github.com/Eddimed/diabsurance-evidence> (a DOI will follow once the repository is deposited). Machine-readable: [`CITATION.cff`](CITATION.cff).

## Contributing

This repository is a citable snapshot, not an actively maintained project. Release v1.0 is tagged so that it can be cited (a DOI will follow); changes after that are made as new, tagged versions. Issues are open for corrections, new sources and counter-evidence. Because the project is paused, replies may take time, and there is no backlog or contribution guide yet; these will be added if someone wants to build on the material.

## Contact

Dr. Bernd Reinhold — bernd.reinhold@diabsurance.de.

---

## Kurzfassung (Deutsch)

Dieses Repository sammelt die Evidenz dafür, dass bei Menschen mit Typ-1-Diabetes, die ein CGM oder ein AID-System nutzen, bessere Einstellung und weniger Komplikationen in den Prämien der Risikolebens- und der Berufsunfähigkeitsversicherung berücksichtigt werden sollten. Das Projekt ist pausiert, weil sich kein Versicherer als Partner fand; die Arbeit wird offen veröffentlicht, damit andere sie aufgreifen. Es gibt bereits ein BU-Angebot für Menschen mit Diabetes (myLife Diabetes-BU), es ist aber sehr teuer; es geht um bessere Prämienzuschläge, die den technischen Fortschritt widerspiegeln. Texte stehen unter CC BY 4.0, Skripte unter MIT. Die Fassung ist ein Arbeitsstand ohne Peer-Review; offene Punkte stehen oben unter "Known open items". Das Repository ist ein zitierbarer Stand und kein aktiv gepflegtes Projekt; Korrekturen und neue Quellen sind als Issues willkommen, Antworten können dauern. Der Einstieg ist [`exec_brief_de.md`](exec_brief_de.md).
