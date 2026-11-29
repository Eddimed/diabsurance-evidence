# `knowledge/invalidity/crosswalk/` — Axis A ↔ Axis B Bridge

The bridge between the two invalidity axes. Restates the discipline from [`../../ARCHITECTURE.md` §3.2](../../ARCHITECTURE.md) and §8 in operational terms for this folder.

## What lives here

Three files (the two walks are populated at Stage 1; see below):

- **`README.md`** (this file) — methodology note + shared-table discipline.
- **`from_complication_to_bu.md`** — A → B walk. "Given a T1D complication at a defined stage, what is the BU-Hauptursachen distribution of resulting claims?" Denominator: T1D patients with that complication.
- **`from_bu_to_complication.md`** — B → A walk. "Given a BU claim in Hauptursache X, what fraction is T1D-attributable, and within that fraction what is the originating-complication distribution?" Denominator: BU claimants in that Hauptursache.

Implicit but not separately checked in: a **shared internal attribution table** from which both walks are derived. Until the table grows large enough to merit its own file, it lives inside this README as the table below (Stage 1: qualitative strength codes).

## Why two walks, not one

The two directions answer different questions with different denominators:

- *Forward modelling* (A → B): "If CGM/AID improves the upstream complication trajectory by X, what BU-claim load do we avoid in which Hauptursachen buckets?" — the natural direction when arguing from clinical evidence to insurance impact.
- *Reverse modelling* (B → A): "If T1D portfolio share is X% of BU claimants in bucket Y, how does that flow back to the complication trajectory we observe in DPV?" — the natural direction when starting from a GDV/insurer-portfolio anchor.

The reinsurance brief's §2.3 chain needs both because German public data is published in Axis-B form (GDV Hauptursachen shares) while the clinical evidence is published in Axis-A form (per-complication incidence and CGM/AID effect). Bridging in both directions, with internal consistency, is what makes the chain defensible.

## Bridge discipline (operational rules)

1. **One shared attribution table** is the source of truth. Both walks are presentation views on the table.
2. Each table cell: Axis-A complication × Axis-B Hauptursache → attribution fraction + source(s) + confidence tag (see [`../../ARCHITECTURE.md` §7.2](../../ARCHITECTURE.md)).
3. **Consistency check before any brief cite**:
   - Forward-walk values must sum to 1.0 across Axis-B per Axis-A row (within rounding).
   - Reverse-walk values must sum to 1.0 across Axis-A per Axis-B column.
   - If these fail, the *table* is the artefact to fix — never patch the walks individually.
4. **Empty cells are allowed and explicit**. "No evidence linking Knochenpathologie to Psychisch BU-claims" is a legitimate table state; record it as `—` with a `requires-verification` confidence tag, not as a silent zero.
5. **Sourcing**: each cell's source(s) follow the same sourcing conventions as the rest of the knowledge tier ([`../../ARCHITECTURE.md` §7.1](../../ARCHITECTURE.md)).

## Shared attribution table

Rows = Axis-A complications (DDG-Leitlinien register). Columns = Axis-B Hauptursachen (GDV/DAV register).

**Quantification — two stages.** The direct T1D-by-complication BU-incidence data needed for true numeric fractions is *unmaterialised* (see `evidence_brief_reinsurance.md` §2.3 — it requires the DPV × DRV linkage or proprietary insurer data). Following the dossier's honesty convention (*prefer claim/confidence/source tables over arithmetic that hides opinions behind multiplications*), the table is populated in two stages:

- **Stage 1 (now) — qualitative attribution.** Each cell carries a *strength* code, not a decimal: **D** = dominant · **s** = secondary · **m** = minor · **—** = none/negligible · (blank) = not yet assessed. Per-cell basis, source, and confidence live in the walk files. The "sum to 1.0" rule is applied *qualitatively* (each worked Axis-A row should taper: one dominant, the rest secondary/minor).
- **Stage 2 (when data lands) — numeric fractions.** Once the DPV × DRV linkage or a proprietary insurer dataset materialises, strength codes are replaced by sourced fractions and the strict sum-to-1.0 consistency check (forward across rows, reverse across columns) is enforced.

**Stage 1 complete**: all seven non-optional forward rows (Kardiovaskulär, Mental Health, Akute Ereignisse, Neuropathie, Retinopathie, Nephropathie, DFS — `from_complication_to_bu.md`) and **all seven reverse columns** (Herz-Kreislauf, Psychisch, Nervensystem, Übrige, Unfälle, Muskuloskelett, Krebs — `from_bu_to_complication.md`). The Knochenpathologie row is deferred (optional / low-confidence).

|   | **Psychisch** | Muskuloskelett | Krebs | **Herz-Kreislauf** | Nervensystem | Unfälle | Übrige |
|---|---|---|---|---|---|---|---|
| **Retinopathie** | m | — | — | — | **D** | — | m |
| **Nephropathie** | m | — | — | s | — | — | **D** |
| **Neuropathie** | m | — | — | m | **D** | m | m |
| **DFS** | m | **D** | — | — | — | — | s |
| **Kardiovaskulär** | m | — | — | **D** | s | — | m |
| **Akute Ereignisse** | s | — | — | m | m | s | **D** |
| **Mental Health** | **D** | — | — | — | — | — | m |
| Knochenpathologie | — | | | — | | | |

When the table outgrows this README (once about a quarter of cells are populated, or once Stage 2 numeric fractions land), extract it into a separate `shared_attribution_table.md` and have both walk files reference it.

## Status

**Stage 1 complete (qualitative; working draft v1.0, 2026-11-29).** All seven non-optional forward rows and all seven reverse columns are worked; every shared cell agrees across the two walks — the consistency discipline held throughout (later rows/columns repeatedly confirmed cells their counterparts had pre-set). Key qualitative findings: Herz-Kreislauf and the acute/Übrige buckets are strongly CGM/AID-responsive; Psychisch (the largest bucket) is the weakest CGM/AID lever; Krebs is an empty column (not T1D-attributable). **Stage 2** — replacing strength codes with sourced numeric fractions and enforcing strict sum-to-1.0 — awaits a DPV × DRV linkage or insurer claims data. Knochenpathologie row deferred.

**Surfaced tension:** the **Psychisch** bucket is the *largest* Axis-B share yet the one where the CGM/AID case is *weakest* — CGM/AID strongly compresses the CV and acute buckets but does least for the single biggest claim bucket. Stated candidly in `from_bu_to_complication.md`.
