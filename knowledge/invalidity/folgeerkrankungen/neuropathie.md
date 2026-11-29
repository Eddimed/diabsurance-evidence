# Neuropathie — Axis A

Diabetic peripheral and autonomic neuropathy in T1D — sensorimotor, autonomic, and cardiac-autonomic neuropathy; BU-relevant via pain, gait disturbance, autonomic-symptom-driven work-limitation, and (for cardiac autonomic neuropathy, CAN) silent ischemia / hypoglycemia-unawareness mortality risk.

## Clinical definition

Canonical staging per DDG-Praxisempfehlung *Diabetische Neuropathie* (annual update, `ddg.info/behandlung-leitlinien`) and the AWMF S3-Leitlinie equivalents where extant. Standard subtypes:

1. **Distal symmetric polyneuropathy (DSPN)** — sensorimotor; stocking-glove distribution; pain or numbness.
2. **Cardiac autonomic neuropathy (CAN)** — abnormal HRV; silent ischemia / orthostatic / hypoglycemia-unawareness risk.
3. **Autonomic neuropathy (other)** — gastroparesis, sexual dysfunction, bladder.
4. **Diabetic amyotrophy** — proximal motor; less common.

The DDG-Praxisempfehlung text itself was not retrieved.

## Incidence / prevalence in T1D

| Indicator | Value | Confidence | Source |
|---|---|---|---|
| DSPN lifetime, T1D long duration | ~50% over 25+ year duration | cohort-study-derived | DCCT-era classical estimate; requires-verification against modern cohort |
| CAN prevalence in T1D | 17–35% by various definitions | expert-estimate | classical reviews; requires-verification for German cohort |
| Kriska 2018 — neuropathy adds absent days/year | +14 days/yr | cohort-study-derived | Kriska et al., Diabetes in America Ch.34 |

Kriska's "+14 absent days/year" is one of the few directly BU-relevant numerical anchors for neuropathy's productivity impact in the existing literature — and it is from a mixed-T1D-T2D US cohort.

## CGM / AID effect on incidence and progression

| Source | Population | Effect | Confidence |
|---|---|---|---|
| **DCCT/EDIC** | T1D RCT (27y FU) | **Neuropathy risk −60%** intensive vs conventional | cohort-study-derived (RCT, long FU) |
| De Meulemeester et al., Diabetologia 2024 | 808 T1D Belgian | TITR +10% → DPN **OR 0.837 *unadjusted*; LOST after HbA1c adjustment (0.915, n.s.)** | cross-sectional; verified (full text consulted) — **DPN is NOT a beyond-HbA1c TITR signal** (`../../../evidence/cgm_complication_effect_synthesis.md` §4) |

DCCT −60% (intensive vs conventional, RCT, control-attributable) is the headline. De Meulemeester 2024 reports a crude DPN OR 0.837 per +10% TITR, but this is **unadjusted and does not survive HbA1c adjustment** (0.915, n.s.) — the neuropathy lever rests on glycaemic control (DCCT), *not* on a TITR-beyond-HbA1c signal.

The CGM-effect *on hypoglycemia-unawareness* is methodologically relevant for CAN-specific concerns — by reducing nocturnal hypos (GOLD trial 80% SH reduction; DCLP3 zero SH; Kim 2026 within-user SH −61.5%) CGM/AID plausibly reduces one of the principal driving mechanisms for hypoglycemia-unawareness progression (inferential; direct CAN-endpoint trials are sparse).

## Disability-relevant endpoints

Neuropathy → BU through:

1. **Painful DSPN** — chronic pain with sleep disruption + cognitive load + work-capacity reduction.
2. **DSPN with gait disturbance** — fall risk; partial BU in physically demanding occupations.
3. **CAN with hypoglycemia unawareness** — safety-critical for transport, machine-operation, healthcare occupations (discussed in TBR occupational-relevance context in `evidence_brief_reinsurance.md` §3).
4. **Autonomic gastroparesis** — work absenteeism during flares.

The Kriska +14 absent-days figure is the closest existing direct-impact number; per-stage-by-occupation BU incidence is not available.

## Crosswalk attribution (to Axis B)

Neuropathy maps primarily to:

- **Nervensystem** — the dominant Hauptursache bucket (G-codes; G60–G64 polyneuropathies).
- **Psychisch** — secondary attribution via chronic-pain → depression / sleep-disruption pathways.
- **Übrige** — autonomic-gastroparesis classified under K-chapter (digestive) in some schemes.

Crosswalk attribution cell — empty, `requires-verification` pending a DRV G-chapter breakdown.

## Source extraction

| Study | Year | Population | Outcome | Value | Confidence |
|---|---|---|---|---|---|
| DCCT/EDIC | 1993 / 2016 FU | T1D RCT n=1,441 | Neuropathy intensive vs conventional | −60% | cohort-study-derived |
| De Meulemeester et al., Diabetologia | 2024 | 808 T1D Belgian | TITR +10% → DPN OR 0.837 (**unadjusted; n.s. after HbA1c adjustment**) | verified, full text consulted |
| Kriska et al., Diabetes in America Ch.34 | 2018 | US mixed T1D+T2D adults | Neuropathy → absent days/yr | +14 days | cohort-study-derived |
| DDG-Praxisempfehlung Neuropathie | annual | — | Clinical staging | not retrieved |

## Open questions / pending verifications

- **DDG-Praxisempfehlung Diabetische Neuropathie** — text not retrieved.
- **CAN prevalence in modern German T1D cohort** — classical reviews predate CGM era; no updated number available.
- **De Meulemeester 2024 verified** (full text consulted): the DPN OR 0.837 is *unadjusted* and is **lost after HbA1c adjustment** (0.915, n.s.) — not a beyond-HbA1c predictor.
- **Per-stage German DSPN-attributable EM-Rente rate** — DRV G-chapter-specific breakdown not available.
- **Hypoglycemia-unawareness incidence under CGM/AID** vs without — limited published trials; CGM/AID-effect inferred from SH-reduction evidence rather than directly measured.

## Consumed by

- `evidence_brief_reinsurance.md` §2.2 (Link 2 — complications); §3 (TBR component — hypoglycemia-unawareness relevance for safety-sensitive occupations).
- `evidence_brief_mortality.md` §2.1 (Chain A); §3.1 (CV component — CAN as marker).
- `../crosswalk/` walks.

## Cross-links

- Axis-B target buckets: `../bu_ursachen/nervensystem.md`, `../bu_ursachen/psychisch.md`.
- Acute mortality cross-reference (SH-induced hypoglycemia-unawareness): `../../mortality/acute_mortality.md`.
- Crosswalk methodology: `../crosswalk/README.md`.
