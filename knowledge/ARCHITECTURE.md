# `knowledge/` — Architecture

*Design document for the knowledge base. Companion to `knowledge/README.md` (the index). Records the design decisions of the structure so that it can be extended without re-litigating the architecture. Working draft v1.0, 2026-11-29.*

---

## 1. Tier architecture: brief / knowledge / evidence

The dossier operates with three tiers of documents. Each tier has a single, well-defined job; cross-tier mixing creates accuracy drift.

| Tier | Job | Examples | Read order |
|---|---|---|---|
| **Brief** | Argumentative synthesis — the case for the reinsurer or DAV reviewer | `evidence_brief_mortality.md`, `evidence_brief_reinsurance.md`, `exec_brief_de.md` | Audience reads briefs first |
| **Knowledge** | Thematic organisation — one folder per topic strand; each file is a self-contained mini-dossier on a single sub-topic | `knowledge/mortality/german_t1d_le.md`, `knowledge/invalidity/folgeerkrankungen/retinopathie.md`, `knowledge/actuarial/dav_bu_tables.md` | Author works here when extending the case for a strand |
| **Evidence** | Source-tier — full-text analyses of individual papers; raw extraction tables; per-source memos | `evidence/kim_2026_diabetologia_analysis.md`, `evidence/mortality_literature.md` | Author works here when integrating a single new source |

**Brief consumes knowledge consumes evidence.** A new claim enters at the evidence tier (a paper, a registry pull, an industry channel), gets organised at the knowledge tier (a self-contained file in the relevant strand), and is finally cited by the brief tier when the argument needs it. The reverse direction — a brief making a claim with no knowledge-tier or evidence-tier backing — is the failure mode the tier separation exists to prevent.

**Existing `evidence/` files stay where they are.** They are the source tier and continue to function as such. The knowledge tier is *additive* — it sits between the existing briefs and the existing evidence files, organising by topic strand rather than by source. No migration of existing material is required; new work routes through the knowledge tier first.

---

## 2. The three strands

The knowledge tier is organised into three top-level strands:

| Strand | Folder | Lead consuming brief | Scope reminder |
|---|---|---|---|
| **Mortality** | `knowledge/mortality/` | `evidence_brief_mortality.md` (the lead document) | T1D-specific — that is the cleanest evidence base (Kim 2026, Wei 2025, DCCT/EDIC). Generalisation beyond T1D requires explicit population qualifiers (the dossier distinguishes four overlapping scopes: the T1D mortality evidence, the Allianz-Diabetikertarif population, the CGM-using product population, and the wider population of people with diabetes). |
| **Invalidity** (BU + EM-Rente background) | `knowledge/invalidity/` | `evidence_brief_reinsurance.md` (the BU brief) | T1D-specific where the evidence is direct; uses inferential routes (upstream complication trajectory + Scandinavian comorbidity gradient + GDV BU baseline) where direct T1D-stratified BU incidence data is unmaterialised. |
| **Actuarial** | `knowledge/actuarial/` | both briefs cite; CRS calibration is the natural deeper-dive consumer | Detail-numerik — concrete loading factors, pricing bands, table identifiers — not methodology overview. |

| **Regulatory** | `knowledge/regulatory/` | both briefs' "Legal framework" sections | Legal constraints on the instrument and the product shape — DSGVO (Art. 9(2)(a) *and* Art. 22), §213 VVG, §§60–63 VVG broker duties, §20 AGG. Added on the trigger this paragraph sets. |

The strands are *not* exhaustive of every future topic; further strands can be added at this level when the volume justifies it. **`knowledge/regulatory/` was added on exactly that trigger**: working out the §20 AGG structure for the unisex pricing basis surfaced two exposures — DSGVO Art. 22 and Makler advisory liability — that the briefs' "Legal framework" sections do not cover, which is more than those sections can carry. The strand keeps three legal substrates apart: GdB (SGB IX), BU (VVG / ALB-BU) and EM-Rente (SGB VI).

---

## 3. Invalidity strand: the two-axis + crosswalk structure

This is the most distinctive design choice in the knowledge base and the reason the strand has three sub-folders (most strands have one).

### 3.1 Why two axes

The invalidity evidence has to bridge two non-aligned classification systems:

- **Axis A — diabetic complications view** (medical / DDG-Leitlinien register): organises evidence by T1D-attributable complication categories — Retinopathie, Nephropathie, Neuropathie, Diabetisches Fußsyndrom (DFS), Kardiovaskulär, Akute Ereignisse (DKA / Severe Hypoglycemia), Mental Health (Diabetes-Distress, depression). Optionally Knochenpathologie (CV-Bone and bone-fracture risk in T1D, lower-confidence evidence). The DDG-Praxisempfehlungen index (`ddg.info/behandlung-leitlinien`) is the canonical source skeleton for this axis.

- **Axis B — BU-Hauptursachen view** (insurance-claim register): organises evidence by the German BU-market's standard claim-cause buckets, as reported in GDV BU-Markt statistics and used in DAV-BU-RGen tables — Psychische Erkrankungen, Erkrankungen des Skelett- und Bewegungsapparates (Muskuloskelett), Krebs / bösartige Neubildungen, Herz-Kreislauf-Erkrankungen, Erkrankungen des Nervensystems und der Sinnesorgane, Unfälle, Übrige.

Each axis answers a different question:

- *Given a T1D patient with a particular complication trajectory, what disability outcome is most likely?* → Axis A is the natural organising frame.
- *Given a BU-claim presenting in one of the seven Hauptursachen buckets, what fraction is T1D-attributable, and how does CGM/AID modify that fraction?* → Axis B is the natural organising frame.

The reinsurance brief's §2.3 chain needs *both* — the upstream complication trajectory (Axis A) and the downstream claim-cause distribution (Axis B) — because the German public-data baseline (GDV) is published in Axis B form, while the clinical evidence is published in Axis A form.

### 3.2 The crosswalk: two separate walks, one shared attribution table

The crosswalk lives at `knowledge/invalidity/crosswalk/` and has *two* directional walks plus a methodology note. The directional asymmetry is load-bearing:

- **A → B walk** (`from_complication_to_bu.md`): "Given Retinopathie at a defined stage, what is the BU-Hauptursachen distribution of resulting claims?" Denominator: T1D patients with that complication. Use: forward modelling from the clinical-evidence side; the natural direction for "if we improve the upstream complication via CGM/AID, what BU-claim load do we avoid?".

- **B → A walk** (`from_bu_to_complication.md`): "Given a BU claim in Hauptursache *Psychisch*, what fraction is T1D-attributable, and within that fraction what is the originating-complication distribution?" Denominator: BU claimants in that Hauptursache. Use: reverse modelling from the insurance-claim side; the natural direction for "if T1D portfolio share is X% of BU claimants, how does that flow back to the complication trajectory we observe in DPV?".

Both walks **must derive from the same internal shared attribution table** (one row per Axis-A × Axis-B cell, with: attribution fraction, source(s), confidence tag). The two `.md` walks are presentation views on that single shared substrate. Discipline rule: if the two walks contradict each other when forced through their respective denominators, the shared table is wrong — fix the table, regenerate both walks. This prevents the "two narratives that don't reconcile" failure mode that destroys evidence-chain credibility in front of a numerate audience.

### 3.3 Status convention

Until the shared attribution table is populated with at least one source per cell, the crosswalk files carry qualitative (Stage 1) strength codes only. The crosswalk README records this status explicitly.

---

## 4. Actuarial strand: detail-numerik scope

The actuarial strand is for *concrete numbers* — Aufschlagsfaktoren, Pricing-Bands, table identifiers, parameter values — not methodology overview. Methodology-overview belongs in the briefs (the reinsurance brief already has a §3 Biomarkers section, the mortality brief has a §6 Commercial Proposition section). The knowledge tier records the numerical substrate those sections cite.

Six sub-strands organise the content. They are currently grouped within `knowledge/actuarial/` as separate files, not as further sub-folders (volume does not yet justify a deeper hierarchy):

| Sub-strand | File | Scope |
|---|---|---|
| **C1** — DAV mortality tables | `dav_mortality_tables.md` | DAV 2008 T and successors; base mortality construction; any existing diabetes-relevant loadings |
| **C2** — DAV BU tables | `dav_bu_tables.md` | DAV-Hinweis BU-RGen 2021 (PDF, aktuar.de); occupational-class baselines; reactivation assumptions |
| **C3** — Allianz-Tarif-LD0U | `allianz_tarif_ld0u.md` | The existing precedent product (Risikolebensversicherung für Menschen mit Diabetes); HbA1c-based loading structure where knowable; what the CRS-proposition adds on top |
| **C4** — International specialist brokers | `international_specialist_brokers.md` | UK Defaqto-tracked specialist insurers; US JDRF-affiliated channels; NL 2027 opportunity — their loading conventions as comparators |
| **C5** — Reinsurer methodologies | `reinsurer_methodologies.md` | Munich Re, Gen Re, Deutsche Rück, Hannover Re, SCOR, RGA published frameworks; Gen Re Compass diabetes entry; Gen Re BUAKT 25/2 Mitic Jan 2026; Deutsche Rück DFM 2/2024 Datenpool |
| **C6** — Solvency II | `solvency_ii.md` | SCR calibration interaction with T1D-stratified portfolios; longevity-risk and morbidity-risk module implications |

These six divide the strand cleanly; subdivision into per-table files only becomes worth it when a single sub-strand grows past ~3 pages.

---

## 5. File layout

```
knowledge/
├── README.md                              # index + one-line per strand
├── ARCHITECTURE.md                        # this file
├── mortality/
│   ├── README.md                          # strand index
│   ├── german_t1d_le.md                   # German T1D life-expectancy sources (DDG 2025; note: its ref [28] LE-at-25 figure is Danish, Carstensen 2021, not German)
│   ├── international_comparators.md       # Lind 2014, Livingstone 2015, Huxley/Petrie 2016, Ruiz 2022 multicountry trend paper (Scandinavian / Scottish anchors)
│   ├── adult_onset_t1d.md                 # Wei 2025 EHJ adult-onset T1D predictors
│   ├── cgm_aid_effect_on_mortality.md     # Kim 2026 Diabetologia + DCCT/EDIC SMR convergence
│   └── acute_mortality.md                 # DKA + severe hypoglycemia + "dead in bed" — Chain B
├── invalidity/
│   ├── README.md                          # strand index + two-axis explanation
│   ├── folgeerkrankungen/                 # Axis A — DDG-Leitlinien register
│   │   ├── README.md
│   │   ├── retinopathie.md
│   │   ├── nephropathie.md
│   │   ├── neuropathie.md
│   │   ├── dfs.md                         # Diabetisches Fußsyndrom
│   │   ├── kardiovaskulaer.md
│   │   ├── akute_ereignisse.md            # DKA + SH (linked to mortality/acute_mortality.md)
│   │   ├── mental_health.md               # Diabetes-Distress, depression, eating disorders
│   │   └── knochenpathologie.md           # (optional, lower-confidence)
│   ├── bu_ursachen/                       # Axis B — GDV/DAV BU-Hauptursachen register
│   │   ├── README.md
│   │   ├── psychisch.md
│   │   ├── muskuloskelett.md
│   │   ├── krebs.md
│   │   ├── herz_kreislauf.md
│   │   ├── nervensystem.md                # incl. Sinnesorgane (Augen, etc.)
│   │   ├── unfaelle.md
│   │   └── uebrige.md
│   └── crosswalk/
│       ├── README.md                      # methodology note + shared-table discipline
│       ├── from_complication_to_bu.md     # A → B walk
│       └── from_bu_to_complication.md     # B → A walk
└── actuarial/
    ├── README.md                          # strand index + sourcing trichotomy
    ├── dav_mortality_tables.md
    ├── dav_bu_tables.md
    ├── allianz_tarif_ld0u.md
    ├── international_specialist_brokers.md
    ├── reinsurer_methodologies.md
    └── solvency_ii.md
```

Files inside `folgeerkrankungen/` and `bu_ursachen/` use ASCII-safe German slugs (no umlauts) to match existing repo file-naming conventions (`german_t1d_le.md`-style) and to avoid path-handling friction across tools that don't always treat UTF-8 filenames cleanly.

---

## 6. Per-strand file templates

Each strand has a different file template because each strand answers a different kind of question. The templates are not mandatory boilerplate — they record the minimum a file should cover to be useful at the knowledge tier. Section headings can be omitted when irrelevant; new sections can be added when needed.

### 6.1 Mortality strand file

```markdown
# <Topic> — knowledge/mortality/<file>.md

## Scope
One paragraph: what this file covers, what it deliberately does not cover, which scope (T1D specifically) applies.

## Key numbers
Headline numbers with confidence tags — these are the citations the brief tier will pull.

## Source extraction
Table of underlying sources (study | year | population | exposure | outcome | value (95% CI) | confidence | relevance).
Cross-link to `evidence/<file>.md` for full-text analyses where they exist.

## Methodology notes
Anything non-obvious about how the numbers were derived, what they exclude, what comparator population they're against, what era they reflect.

## Open questions / pending verifications
Items flagged for primary-source retrieval, paywalled papers, registry pulls not yet made.

## Consumed by
List of brief-tier sections that cite this file: `evidence_brief_mortality.md §X.Y`, etc.
```

### 6.2 Folgeerkrankungen (Axis A) file

```markdown
# <Complication> — knowledge/invalidity/folgeerkrankungen/<file>.md

## Clinical definition
Brief — refer to DDG-Praxisempfehlung as the canonical staging source; do not re-derive.

## Incidence / prevalence in T1D
German cohort numbers first (DPV, DDZ), then international comparators. With confidence tags.

## CGM / AID effect on incidence and progression
What the intervention literature shows for this specific complication. With confidence tags.

## Disability-relevant endpoints
The thresholds at which this complication produces BU-relevant inability-to-work. Occupational-class sensitivity where known.

## Crosswalk attribution (to Axis B)
Which BU-Hauptursache(n) does this complication map into? Attribution fractions if knowable.
Refer to the shared attribution table; this section is the per-row narrative view.

## Source extraction
Table.

## Open questions / pending verifications
Items.

## Consumed by
Brief-tier sections that cite this file.
```

### 6.3 BU-Hauptursachen (Axis B) file

```markdown
# <Hauptursache> — knowledge/invalidity/bu_ursachen/<file>.md

## Bucket definition
GDV / DAV definition of this Hauptursache; ICD-code coverage where specified.

## Baseline incidence (general population)
GDV BU-Markt published share + age distribution.

## T1D-attributable fraction
Literature-derived where direct; inferred from upstream complication trajectory + Scandinavian comorbidity gradient where indirect. With confidence tags.

## Mechanisms (T1D → this bucket)
Which T1D-pathways drive BU claims falling into this bucket. E.g., for Psychisch: Diabetes-Distress + hypoglycemia-related cognitive sequelae + diabetes-comorbid depression.

## CGM / AID modifier
How CGM/AID adoption modifies the T1D-attributable fraction. Often inferential.

## Crosswalk attribution (from Axis A)
Which Folgeerkrankungen feed into this bucket. Reverse view of the shared attribution table.

## Source extraction
Table.

## Open questions / pending verifications
Items.

## Consumed by
Brief-tier sections that cite this file.
```

### 6.4 Actuarial file

```markdown
# <Table / Framework / Tarif> — knowledge/actuarial/<file>.md

## Identifier
Publication ID, year, issuing body (DAV / GDV / Munich Re / Gen Re / Deutsche Rück / regulator).

## Construction methodology
Two-paragraph summary; reference the source publication for the full derivation rather than restating it here.

## Diabetes-relevant content
What this table/framework already says about diabetes (if anything). Existing loading conventions; sub-tables for diabetic lives if published.

## Numerical baseline
Concrete numbers — incidence per 1000 by age / occupational class / smoking status; loading factors as %; SCR risk weightings; etc.

## Application to T1D + CGM-band thresholds
How the CRS-band structure could plug into this table. Where the existing structure accommodates it, where it does not.

## Sourcing classification
Publiziert / industry-channel / proprietär — see ARCHITECTURE.md §7.

## Confidence tag
See ARCHITECTURE.md §7.

## Open questions / pending verifications
Items.

## Consumed by
Brief-tier sections that cite this file.
```

---

## 7. Sourcing conventions

### 7.1 Sourcing trichotomy (actuarial strand specifically)

Adapted from `evidence_brief_reinsurance.md` §2.3 (Public, aggregated / Proprietary, not citable / Unmaterialised). The actuarial strand inherits a parallel three-way split:

- **Publiziert**: DAV-Hinweise, GDV BU-Markt statistics, regulator releases, peer-reviewed papers. Cite directly with stable URLs.
- **Industry-channel**: reinsurer publications, broker associations, congress presentations (e.g. DDG congress satellite symposia), Gen Re BUAKT / Compass / CLUE materials, Deutsche Rück Downloads-Index PDFs. Citable but URL-stability is weaker — keep a local copy when integrating.
- **Proprietär**: insurer-internal portfolio statistics, reinsurer pricing-tool numerics behind login, figures shared in confidence. Note the existence of the figure in the knowledge-tier file without the number; mark as **not citable in the brief tier** until a publishable version exists.

### 7.2 Confidence tag per number

Every numeric claim carries a confidence tag from this vocabulary:

- **registry-confirmed** — derived from a named registry (DPV, NDR, Scottish Care Information–Diabetes Collaboration, etc.) with published methodology.
- **cohort-study-derived** — from a peer-reviewed cohort or RCT publication with full citation.
- **expert-estimate** — best estimate from a named expert source (DDG-Leitlinien expert panel, named reinsurer publication, named industry channel). Lower confidence than registry/cohort but still defensible.
- **requires-verification** — single-source or community-knowledge number flagged for primary-source retrieval before it can be cited in a brief.

The tag goes inline in the table cell or in a parenthetical: `aHR 0.38 (registry-confirmed; Kim 2026, NHIS-DM)` / `~15% [requires verification]`.

### 7.3 Methodology-memo convention for load-bearing single papers

If a paper is a load-bearing citation (Kim 2026, Wei 2025, DCCT/EDIC), the full-text analysis lives at evidence-tier (`evidence/<lead_author>_<year>_<journal>_analysis.md`). The knowledge-tier file cites and summarises; it does not re-derive.

---

## 8. Bridge discipline (crosswalk derivation rules)

Restating from §3.2 for emphasis because this is the rule most likely to slip in subsequent sessions:

1. **One shared attribution table**, maintained inside `knowledge/invalidity/crosswalk/` (the methodology-note README documents the table structure; the table itself can grow into a separate file when populated).
2. **Two walks, derived from the shared table** — never written independently and then "reconciled".
3. **Cell of the shared table**: Axis-A complication × Axis-B Hauptursache → attribution fraction + source + confidence tag.
4. **Consistency check before any cite**: forward-walk values must sum to 1.0 across Axis-B per Axis-A row (within rounding); reverse-walk values must sum to 1.0 across Axis-A per Axis-B column. If not, the table is the artefact to fix.
5. **Empty cells are allowed and explicit** — "no evidence linking Knochenpathologie to Psychisch BU-claims" is a legitimate table state; it should be noted, not silently zeroed.

---

## 9. Initial sourcing entry points per strand

The starting points for the first integration pass, gathered from an initial source-link collection plus existing repo context. These are entry points — not exhaustive — and each should grow into a fuller source extraction in the relevant strand file.

### Mortality strand
- Existing `evidence/mortality_literature.md` + `evidence/kim_2026_diabetologia_analysis.md` + `evidence/wei_2025_ehj_analysis.md` are the primary feed — already integrated, simply re-organise pointers into the new strand files.
- DDG Gesundheitsbericht 2025 ref [28] = Carstensen et al., BMJ Open Diab Res Care 2021 (PMC7929801), a Danish study. The −8.1/−8.2y age-25 figure is Danish, imported by DDG for want of a German T1D life-table.
- EASD eLearning (`easd-elearning.eu`) — secondary source behind DDG, useful for cross-citation but not primary.

### Invalidity strand — Axis A (Folgeerkrankungen)
- **DDG Praxisempfehlungen index** (`ddg.info/behandlung-leitlinien`) — one Leitlinie per complication; canonical staging definitions.
- Existing `evidence_brief_reinsurance.md` §2.2–2.3 chain of references — already integrated, re-organise into per-complication files.

### Invalidity strand — Axis B (BU-Hauptursachen)
- **DAV-Hinweis BU-RGen 2021** (`aktuar.de/content/PDF/Fachwissen/2022-01-26_DAV-Hinweis-BU-RGen-2021.pdf`) — baseline incidence by occupational class.
- **GDV BU-Markt statistics** — already cited in the BU brief; Hauptursachen share + age distribution.
- **DAV "Europas Plan gegen den Krebs — Auswirkungen auf die Lebensversicherung"** (`aktuar.de` event-detail page) — direct input for the Krebs bucket and for the A→B crosswalk row from Folgeerkrankungen with carcinogenic latency.

### Invalidity strand — Crosswalk
- Stage 1 (qualitative) populated; numeric fractions await data.

### Actuarial strand
- **C1 (DAV mortality)**: `aktuar.de/de/veranstaltungen/.../herleitung-der-sterbetafel-dav-2008-t-fuer-lebensversicherungen-mit-todesfallcharakter/` and the `aktuar.de` Risikoleben search index.
- **C2 (DAV BU)**: DAV-Hinweis BU-RGen 2021 PDF (same as Axis-B entry point).
- **C3 (Allianz-Tarif-LD0U)**: the Allianz-Diabetikertarif; see `knowledge/actuarial/allianz_tarif_ld0u.md`. The tariff documentation (AVB) was not checked; the mechanism is taken from the product page.
- **C4 (International specialist brokers)**: UK Defaqto + US JDRF-affiliated channels (research-pending).
- **C5 (Reinsurer methodologies)**:
  - Deutsche Rück Downloads-Index (`deutscherueck.de/downloads`) — top-level entry to all published Deutsche Rück material; 
  - Deutsche Rück DFM 2/2024 Datenpool (`deutscherueck.de/fileadmin/user_upload/DFM_2_2024_Datenpool.pdf`).
  - Deutsche Rück UVB Türsteher-Flyer (`deutscherueck.de/fileadmin/user_upload/UVB_Flyer_Tuersteher.pdf`) and Schwilling RV-Formen-Einführung (`deutscherueck.de/fileadmin/user_upload/Einführung-RV-Formen_Schwilling_final_2024.pdf`) — methodology background.
  - Gen Re BUAKT 25/2 Mitic, January 2026 (`de.genre.com/knowledge/publications/2026/january/buakt25-2-mitic-de`).
  - Gen Re Compass (`de.genre.com/lifehealth/underwriting/compass`) — operational underwriting tool with a diabetes entry; cite operationally as evidence of accepted-risk pricing convention.
  - Gen Re CLUE (`de.genre.com/lifehealth/underwriting/clue`) and Research Surveys (`de.genre.com/lifehealth/research-surveys`).
  - Gen Re knowledge filter (`de.genre.com/knowledge?filters=genre-tags:lh/research...`) for ongoing research-track scanning.
- **C6 (Solvency II)**: regulator releases (BaFin, EIOPA) — research-pending.

### Out of scope for the knowledge base
- **Kulzer "Diabetes und KI"** (`link.springer.com/article/10.1007/s11428-021-00818-9`) — register-fit is patient-facing, not a dossier source.
