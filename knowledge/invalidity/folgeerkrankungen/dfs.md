# Diabetisches Fußsyndrom (DFS) — Axis A

Diabetic foot syndrome in T1D — ulceration, infection, Charcot arthropathy, amputation. BU-relevant via mobility loss, amputation-driven occupational unsuitability, and recurrent hospitalization burden.

## Clinical definition

Canonical staging per DDG-Praxisempfehlung *Diabetisches Fußsyndrom* (annual update, `ddg.info/behandlung-leitlinien`) and the AWMF S3-Leitlinie equivalents. DFS is operationally a *consequence* of two upstream Folgeerkrankungen — peripheral neuropathy (loss of protective sensation) + peripheral arterial disease (impaired perfusion / impaired wound healing) — but is staged and treated as a distinct syndrome.

Standard staging frameworks:

1. **Wagner classification** (0–5; pre-ulcerative → gangrene).
2. **IDSA/IWGDF infection grading** (mild / moderate / severe).
3. **Charcot arthropathy** — separate axis; can be neuropathic alone or super-imposed on ischemic DFS.
4. **Amputation endpoints**: minor (toe / forefoot); major (below-knee / above-knee).

The DDG-Praxisempfehlung text itself was not retrieved.

## Incidence / prevalence in T1D

| Indicator | Value | Confidence | Source |
|---|---|---|---|
| DFS lifetime incidence in T1D | ~15–25% in long-duration T1D (classical estimate) | expert-estimate | classical reviews; requires-verification |
| Major amputation rate in T1D, modern era | declining; modern cohort rate not in current evidence base | expert-estimate; requires-verification | — |
| German amputation rate, all-diabetes | not separately tabulated for T1D in Destatis | expert-estimate | — |

DFS-specific T1D German data is the sparsest of any complication in the current evidence base — partly because DFS in T1D is much rarer than in T2D, so the larger DFS literature is T2D-dominated.

## CGM / AID effect on incidence and progression

The CGM/AID-effect literature on DFS is **inferential**, not direct:

1. **Upstream prevention via neuropathy + PAD reduction**: DCCT/EDIC neuropathy −60% (intensive vs conventional). Peripheral arterial disease reduction inferred from CV outcomes (Kim 2026 CVD aHR 0.28; DCCT/EDIC CV endpoints). DFS rate may decline in proportion to the upstream-complication reduction (hypothesis; not measured).
2. **No direct DFS endpoint in major CGM/AID RCTs** — DCLP3, GOLD, CamAPS FX, Kim 2026 do not separately tabulate ulceration or amputation outcomes (rare events, short follow-up).
3. **Modern era trend** — German amputation rates in diabetes have declined over the past two decades, consistent with the upstream-complication reduction; T1D-specific trends not separately published.

## Disability-relevant endpoints

DFS → BU operates through:

1. **Active ulceration / infection** — repeated hospitalization; weeks-to-months work absence per episode.
2. **Minor amputation** (toe / forefoot) — partial BU in mobility-dependent occupations; full recovery possible in sedentary work.
3. **Major amputation** (BKA / AKA) — typically full BU in physically demanding occupations; partial in sedentary; prosthetic adaptation 6–12 months.
4. **Recurrent ulceration / Charcot** — chronic-pain + sleep + mobility burden; cumulative work-capacity loss.

T1D-specific DFS-attributable EM-Rente rate not separately published in DRV public data.

## Crosswalk attribution (to Axis B)

DFS maps primarily to:

- **Muskuloskelett** — amputation outcomes (S78/S88/Z89-codes for amputation status) and Charcot arthropathy fall in the M-chapter / Z-chapter range; some classification schemes route Z89 to *Übrige* depending on DRV interpretation.
- **Übrige** — endocrine-comorbid residual classification in some DAV groupings.
- **Nervensystem** — for the upstream neuropathy component (the DFS itself doesn't sit here; the cause-attribution back through neuropathy does).

Crosswalk attribution cell — empty, `requires-verification` pending a DRV M/S/Z chapter breakdown.

## Source extraction

| Source | Year | Population | Provides | Confidence |
|---|---|---|---|---|
| DDG-Praxisempfehlung Diabetisches Fußsyndrom | annual | — | Clinical staging, screening, treatment | not retrieved |
| DCCT/EDIC | 1993 / 2016 FU | T1D RCT n=1,441 | Upstream neuropathy −60%; CV reductions | cohort-study-derived (used inferentially for DFS) |
| Kim 2026, Diabetologia | 2026 | 17,018 Korean NHIS T1D | Upstream CVD aHR 0.28; ESKD aHR 0.43 | cohort-study-derived (used inferentially) |

## Open questions / pending verifications

- **DDG-Praxisempfehlung Diabetisches Fußsyndrom** — text not retrieved; the canonical staging source.
- **Modern German T1D-specific amputation rate** — not in this evidence base; possibly obtainable from RKI / DPV publications.
- **DFS-attributable EM-Rente** — DRV chapter breakdown not granular enough; FDZ-RV linkage required.
- **Direct CGM/AID effect on DFS endpoint** — no major RCT measures this; inferential argument from upstream neuropathy + PAD reduction is the current chain.

## Consumed by

- `evidence_brief_reinsurance.md` §2.2 (Link 2 — complications, briefly).
- `evidence_brief_mortality.md` §2.1 (Chain A complications row, briefly).
- `../crosswalk/` walks.

## Cross-links

- Upstream Folgeerkrankungen feeding DFS: `neuropathie.md` (sensory loss), `kardiovaskulaer.md` (peripheral arterial disease as DFS contributor).
- Axis-B target buckets: `../bu_ursachen/muskuloskelett.md`, `../bu_ursachen/uebrige.md`.
- Crosswalk methodology: `../crosswalk/README.md`.
