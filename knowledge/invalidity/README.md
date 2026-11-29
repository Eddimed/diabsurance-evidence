# `knowledge/invalidity/`

T1D invalidity evidence — disability incidence, occupational consequences, and the bridge between clinical-complication evidence and insurance-claim cause statistics. Consumed primarily by `evidence_brief_reinsurance.md`.

**Scope reminder**: BU (Berufsunfähigkeit, VVG / ALB-BU contract terms) is the lead substrate; EM-Rente (SGB VI, DRV) appears as background context only. GdB (SGB IX, Versorgungsamt) is **not in scope**: GdB, BU and EM-Rente are three separate legal substrates and are not to be conflated.

## Two-axis structure + crosswalk

The strand has three sub-folders because the invalidity evidence has to bridge two non-aligned classification systems. Full rationale in [`../ARCHITECTURE.md` §3](../ARCHITECTURE.md).

| Sub-folder | Axis | Classification source | Question it answers |
|---|---|---|---|
| [`folgeerkrankungen/`](folgeerkrankungen/) | **A — Diabetic complications** | DDG-Leitlinien / Praxisempfehlungen | Given a T1D complication trajectory, what disability outcome is most likely? |
| [`bu_ursachen/`](bu_ursachen/) | **B — BU-Hauptursachen** | GDV BU-Markt / DAV-BU-RGen | Given a BU-claim in a Hauptursache bucket, what fraction is T1D-attributable? |
| [`crosswalk/`](crosswalk/) | **A ↔ B bridge** | shared internal attribution table | Both directional walks, derived from one consistent table |

For Axis-A file template see [`../ARCHITECTURE.md` §6.2](../ARCHITECTURE.md); Axis-B file template [`§6.3`](../ARCHITECTURE.md); crosswalk discipline [`§8`](../ARCHITECTURE.md).

## Status

Working draft v1.0 (2026-11-29): Axis A `folgeerkrankungen/` 7/8 populated (knochenpathologie not created); Axis B `bu_ursachen/` 7/7 populated, with baseline shares from GDV / M&M / F&B (DAV-Hinweis BU-RGen 2021 is aggregate-only, not cause-stratified). Crosswalk: Stage 1 (qualitative strength codes) complete; Stage 2 (numeric fractions) awaits linkage or claims data.
