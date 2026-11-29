# `knowledge/`

The **knowledge tier** of the dossier — thematic organisation of the evidence base, sitting between argumentative briefs (`evidence_brief_*.md`, `exec_brief*.md` at repo root) and source-tier extractions (`evidence/`). New evidence enters at the evidence tier, gets organised here by topic strand, and is cited from the briefs.

For the design rationale, per-strand file templates, sourcing conventions, confidence-tag vocabulary, crosswalk discipline, and initial sourcing entry points, see **[`ARCHITECTURE.md`](ARCHITECTURE.md)**.

## Three strands

| Strand | Folder | Scope |
|---|---|---|
| **Mortality** | [`mortality/`](mortality/) | T1D-specific mortality evidence; consumed primarily by `evidence_brief_mortality.md`. |
| **Invalidity** (BU + EM-Rente background) | [`invalidity/`](invalidity/) | Two-axis structure (T1D-Folgeerkrankungen × GDV/DAV-BU-Hauptursachen) with directional crosswalk; consumed primarily by `evidence_brief_reinsurance.md`. |
| **Actuarial** | [`actuarial/`](actuarial/) | Detail-numerik — concrete loading factors, pricing bands, table identifiers; consumed by both briefs and by CRS calibration. |

## Status

Working draft v1.0 (2026-11-29): mortality 5/5 populated; invalidity Axis A 7/8 populated (knochenpathologie not created); invalidity Axis B 7/7 populated; crosswalk Stage 1 (qualitative) complete, Stage 2 (numeric) awaits data; actuarial strand populated (see its README). See per-strand READMEs for the file inventory and `../evidence/verification_log.md` for open verifications.
