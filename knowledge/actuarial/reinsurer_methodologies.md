# Reinsurer Methodologies (C5)

Published frameworks and operational underwriting tools from the major reinsurers active in the German market — Munich Re, Hannover Re, Gen Re, Deutsche Rück, SCOR, RGA. All six were checked in 2026-05: Gen Re BUAKT Mitic (Jan 2026), Deutsche Rück DFM 2/2024, the SCOR/myLife Diabetes-BU precedent, Munich Re's public medical-risk-research statements, Hannover Re (hr | Ascent), and RGA (*CGM: Insurance Implications*) were read. Not reached: client-walled content (Gen Re Compass, Hannover Re hr | Ascent rating tables) and the full text of the Munich Re diabetes article (only the teaser was accessible). *Working draft v1.0, 2026-11-29.*

## Identifier set

The C5 sub-strand spans multiple distinct sources. Each will eventually be a dedicated section in this file (or, if the volume grows, a separate file per reinsurer).

| Reinsurer | Primary published frameworks | Operational tools |
|---|---|---|
| **Munich Re** | **Medizinische Risikoforschung** competency centre (public); diabetes article *"Diabetes: Jeder Schritt zählt"* (teaser only; full text not accessed); "Risikoprüfung Leben" guidance (proprietary) | Internal underwriting manual (proprietary) |
| **Gen Re** | BUAKT publication series (incl. **BUAKT 25/2, Mitic Jan 2026 — *"Krebs und Berufsunfähigkeit"*, read**); CLUE knowledge library; Research Surveys | **Gen Re Compass** (diabetes entry — login-gated); **Gen Re CLUE** (login) |
| **Deutsche Rück** | Downloads-Index; **DFM (Daten.Fakten.Meinungen) series — 2/2024 read**; UVB methodology | **Biometrie-Monitoring** service over their BU Datenpool (derives berufsgruppenabhängige Tafeln) |
| **Hannover Re** | **hr \| Ascent** underwriting manual — evidence-based ratings on 500+ medical conditions reflecting current mortality/morbidity experience (diabetes covered, but rating content client-proprietary); medizinische Risikoprüfung service for BU | hr \| Ascent (client-facing) |
| **SCOR** | **Reinsures myLife Diabetes-BU** — the German T1D BU precedent, built with SCOR after diabetologists/diabetes orgs approached them; proprietary BU framework | (proprietary) |
| **RGA** | **Published: *"Continuous Glucose Monitoring: Insurance Implications"*** (Rengachary & Garfield, Dec 2021) — the most directly CRS-relevant reinsurer publication found; broader knowledge-center research | (proprietary manual) |

Reinsurers' proprietary pool experience is the missing input for several open questions below; only the published frameworks are citable here.

## Construction methodology

Reinsurer frameworks generally build on the DAV-BU-RGen baseline (see `dav_bu_tables.md`) and overlay:

1. **Per-insurer cohort experience** — claim-incidence-vs-DAV-baseline ratios.
2. **Substandard-life loadings** — per-condition multipliers; for diabetes, typically HbA1c-based bands with occupational-class interaction.
3. **Reactivation assumptions** — calibrated against reinsurer-pool experience.
4. **Reserving conventions** — RBNS / IBNR / LAE per-claim.
5. **Reinsurance treaty structures** — quota-share / surplus / catastrophe.

Each reinsurer maintains proprietary tables; published commentary covers methodology rather than specific numerical content.

## Named publications (retrieval status)

| Publication | URL | Significance |
|---|---|---|
| ✅ **Gen Re BUAKT 25/2 Mitic** (Jan 2026) — read | `de.genre.com/knowledge/publications/2026/january/buakt25-2-mitic-de` | *"Krebs und Berufsunfähigkeit – Wie verändern Screening und neue Therapien die Entscheidungsfindung?"* (Dr. Sandra Mitic, CMO Europe/LatAm/MENA). Cancer-as-chronic-illness; ~62% of cancer patients return to work within 1–2 yrs (Dt. Krebsgesellschaft); cancer cases DE 504k (2022) → 750k/yr (2050); warns of dynamic/intermittent claim progressions + time-limited recognition. **No diabetes content** — feeds `../invalidity/bu_ursachen/krebs.md`, not the diabetes case |
| ✅ **Gen Re NetLetter RC 2023-3** (Dec 2023) — read (full text consulted, not redistributed; **full analysis `genre_rc23_3_raucherstatus_analysis.md`**) | `genre.com/content/dam/generalreinsuranceprogram/documents/netletterrc23-3-de.pdf` | *"Risikomerkmal Raucherstatus – gesellschaftlich akzeptiert, aber von der Branche vernachlässigt?"* (Dr. A. Heider, Senior Actuary, owner of Gen Re's biometric pools). The **published reinsurer precedent for a binary BU incidence relativity** — the structural template for the CRS. Verified: **~¾ of German BU providers now differentiate smoker status**; the smoker/non-smoker split is **incidence-only** (reactivation, disabled-/active-life mortality keep the Aggregattafel); built from Gen Re's **BU-Pool + Sterblichkeitspool + CI** experience across three BU-Ursachen (Herz-Kreislauf ~3.0 young, Krebs ~2.0 age 60+, psychische Erkrankungen **age/sex-independent factor 1.2**); net factor *altersunabhängig* but occupation-dependent; antiselection argument. **No diabetes content** — it is the *methodological* CRS precedent. Feeds `dav_bu_tables.md` §"smoker BU surcharge" |
| ⛔ **Gen Re Compass** | `de.genre.com/lifehealth/underwriting/compass` | Public overview confirms a **client-login-gated Risikoprüfung decision platform** (Engine / RuleManager / StaR / Architecture). **No diabetes entry is publicly confirmed**. The diabetes-underwriting rules remain unreachable behind the client wall |
| **Gen Re CLUE** | `de.genre.com/lifehealth/underwriting/clue` | Knowledge library |
| **Gen Re Research Surveys** | `de.genre.com/lifehealth/research-surveys` | Periodic industry surveys |
| **Gen Re knowledge filter (research track)** | `de.genre.com/knowledge?filters=genre-tags:lh/research,genre-tags:lh/research/industry-research&page=1&facet=all` | Ongoing research-track scanning |
| ✅ **Deutsche Rück DFM 2/2024** — read (full text consulted, not redistributed) | `deutscherueck.de/fileadmin/user_upload/DFM_2_2024_Datenpool.pdf` | *Not* a data report — a 4-page *Daten.Fakten.Meinungen* **service brochure** for Deutsche Rück's Biometrie-Monitoring (analyses an insurer's Bestands-/Storno-/Schadendaten against their BU Datenpool; derives occupation-dependent tables; flags low Jahresrenten in U30 cohort). No diabetes, no Hauptursachen numbers (figures are charts). Value: confirms DR data-pool capability |
| **Deutsche Rück UVB Türsteher-Flyer** | `deutscherueck.de/fileadmin/user_upload/UVB_Flyer_Tuersteher.pdf` | UVB methodology overview |
| **Deutsche Rück Schwilling — Einführung RV-Formen** (2024) | `deutscherueck.de/fileadmin/user_upload/Einführung-RV-Formen_Schwilling_final_2024.pdf` | RV-form taxonomy methodology |
| **Deutsche Rück Downloads-Index** | `deutscherueck.de/downloads` | Top-level index for all Deutsche Rück publications |
| ✅ **Hannover Re hr \| Ascent** (checked) | `hannover-re.com/.../hr-ascent` | Underwriting manual — evidence-based ratings on 500+ conditions reflecting recent mortality/morbidity. Diabetes covered but rating content **client-facing/proprietary** (analogue to Gen Re Compass). No public T1D-specific publication found |
| ✅ **RGA — *Continuous Glucose Monitoring: Insurance Implications*** (Rengachary & Garfield, Dec 2021) — read | `rgare.com/knowledge-center/article/continuous-glucose-monitoring-insurance-implications` | **The standout reinsurer find** — explicit CGM-underwriting stance (see diabetes-content table). T1D+T2D-on-insulin scope. Verified at source |

All listed PDFs are publicly accessible. *Munich Re and SCOR have no further publication rows here: Munich Re is tracked via the medical-risk-research page entry in §Diabetes-relevant content (full-text article 403 remains in §Open questions); SCOR is tracked via the myLife/secondary-sources entry in §Diabetes-relevant content (SCOR's internal T1D claim experience is proprietary and not citable). The 2026-05 scan surfaced no additional public publications beyond what is recorded there.*

## Diabetes-relevant content (per-source)

| Source | Diabetes-relevant content | Status |
|---|---|---|
| Gen Re Compass diabetes entry | Acceptance criteria, loading conventions, requested documentation (HbA1c, complications, duration) | **not accessible — login-gated** |
| Gen Re BUAKT 25/2 Mitic | **None directly** — the article is cancer & BU. Relevant to the Krebs Hauptursache bucket, not the diabetes case | read |
| Deutsche Rück DFM 2/2024 | **None** — service brochure, not data. Confirms DR runs a BU Datenpool + Biometrie-Monitoring deriving occupation-dependent tables (the proprietary diabetes-relevant experience would be inside that pool, not in this brochure) | read |
| Munich Re | Diabetes article (*"Diabetes: Jeder Schritt zählt"*) — full text not retrieved. **VERIFIED on the public medical-risk-research page**: psychiatric disorders = #1 BU *Leistungsauslöser*, ~30% of German BU *Anträge* (independent reinsurer corroboration of `../invalidity/bu_ursachen/psychisch.md`); Munich Re analysis — 45% of follow-up Hausarztberichte justify higher premiums | partly read |
| SCOR / myLife Diabetes-BU | The German T1D BU precedent: built with SCOR; target = well-controlled non-smoking T1D + annual diabetologist check-up; ≤30% prevention bonus; HbA1c 4.5–7.5% eligibility (per `../../evidence/public_data.md`) | read (secondary sources) |
| **RGA** (*CGM: Insurance Implications*, Dec 2021) | **Explicit CGM-underwriting stance.** HbA1c still advised given the lack of long-term CGM/mortality data (GMI% a reasonable substitute when no recent HbA1c); CGM metrics (TIR/TIH/GMI%/CV) "may provide additional detail allowing for greater precision or adjustment to base ratings"; **"for those who show exceptional stability of blood glucose by TIR (e.g., > 80%), a crediting adjustment could be considered."** Scope: T1D+T2D on insulin. *RGA's stated long-term-mortality-data gap is now partly answered by Kim 2026, which postdates this article.* | **read, verified at source** |
| Hannover Re | hr \| Ascent rates 500+ conditions incl. diabetes, but content is client-proprietary; no public T1D-specific statement | checked (no public specifics) |

## Sourcing classification

| Sub-source | Classification |
|---|---|
| Public reinsurer publications (BUAKT, DFM, Compass overview pages) | **Industry-channel** — citable |
| Login-walled operational tools (Compass internal, CLUE login) | **Proprietär** — existence noted; not citable in the briefs |
| Figures shared privately by reinsurer staff | **Proprietär** — would need explicit attribution and permission before disclosure |

## Confidence tag

**Read from source** (industry-channel): Gen Re BUAKT Mitic (Jan 2026); Deutsche Rück DFM 2/2024; RGA *CGM: Insurance Implications* (Dec 2021); Hannover Re hr | Ascent overview page (rating content client-walled but absence of public T1D-specific publication confirmed). **Partly verified** at source: Munich Re medical-risk-research page (psychiatric BU + 45 %-Hausarztberichte statements verified; the *"Diabetes: Jeder Schritt zählt"* full text was not accessed — see §Open questions). **Secondary-sources only**: SCOR / myLife Diabetes-BU precedent (collaboration origin, target group, prevention bonus reconstructed via myLife public materials and `../../evidence/public_data.md`; SCOR's internal T1D claim experience is proprietary). **Still hard-blocked**: Gen Re Compass diabetes entry (client-login wall).

## Open questions / pending verifications

- **Gen Re Compass diabetes entry content** — login-gated; open for anyone with client access.
- ~~Gen Re BUAKT 25/2 Mitic~~ ✅ read — cancer & BU (no diabetes); feeds `krebs.md`.
- ~~Deutsche Rück DFM 2/2024~~ ✅ read — service brochure (no data); the actual DR Datenpool numbers are not in the public PDFs.
- **Munich Re *"Diabetes: Jeder Schritt zählt"* article** — full text not retrieved (only the teaser was accessible). A claim circulating in broker coverage — that CGM-era T1D is "suitable for almost all professions, comparable to non-diabetics" — is attributed to Munich Re in **secondary** sources but **NOT verified** against Munich Re's own words; requires-verification before citing as a reinsurer position. (Verified Munich Re statements are in the diabetes-content table above.)
- ~~SCOR T1D BU experience~~ ✅ confirmed via myLife/SCOR secondary sources (collaboration origin, target group, prevention bonus); SCOR's *internal* T1D claim experience remains proprietary.
- ~~Hannover Re, RGA frameworks~~ ✅ checked — Hannover Re hr \| Ascent (client-proprietary, no public T1D publication); RGA published *CGM: Insurance Implications* (integrated — the standout, directly CRS-supporting reinsurer position).
- **RGA TIR>80% crediting-adjustment quote** is directly citable in the briefs' CRS-bands argument (`evidence_brief_reinsurance.md` §3, `evidence_brief_mortality.md` §3.2) and in `dav_bu_tables.md` §"Application to T1D + CGM-band" — a reinsurer precedent for the exact crediting logic the CRS proposes. Flagged for that cross-reference.
- **The existing intake stack has no CGM data path (structural gap, confirmed 2026-07).** The one specialised German T1D product (myLife Diabetes-BU) asks **HbA1c only** in its Risikovoranfrage; the standard anonymous pre-inquiry tool **vers.diagnose** (Franke & Bornberg + Munich Re) likewise has **no field for CGM/AID data**. CGM/CRS acceptance therefore cannot be routed through the existing standardised rails — it needs a bespoke insurer/reinsurer channel. This *reinforces* this file's thesis: acceptance is decided upstream (insurer/reinsurer), and even the tooling layer has no CGM slot yet. *[per the author, 2026-07]*

## Three open data questions for reinsurers

*Counterparty-agnostic. Derivation of why these three: [`hr_to_premium_bridge.md`](hr_to_premium_bridge.md) §7–8.*

**None of the three requires CGM data**, so none depends on anything the reinsurer does not already hold.

### Caveat on granularity

The blunt version — *"what is a pool's observed/expected for T1D lives against DAV 2008 T, by attained age?"* — presumes T1D is broken out. A reinsurer may hold diabetes as a rating class, or as per-case underwriting decisions, rather than as pooled T1D experience with its own O/E. Deutsche Rück's DFM 2/2024 confirms a BU Datenpool and Biometrie-Monitoring exist, but this file records **"None — service brochure, not data"** for its diabetes content. The granularity at which T1D experience is held is not publicly known. A reinsurer can also run the comparison internally and report only the **conclusion**, without disclosing the pool.

The reason to want the number: **[A2](hr_to_premium_bridge.md#a2) ≈ 2.10 against Nichtraucher and [A3](hr_to_premium_bridge.md#a3) ≈ 1 on only four matched quote pairs (n = 4, 2026-08)**, so the distance between a CRS Green life and the insurer's standard class is indicated but not yet confirmed on realised portfolio experience.

### Question 1 — the re-basing question *(the highest-value single input)*

> **Decision it informs**: whether a CRS Green life prices at standard or materially above it. The re-basing factor against DAV 2008 T, unisex over ages 30–55, is **≈2.10 against Nichtraucher** and ≈1.54 against the Aggregat ([`dav_2008_t_vs_population_k.csv`](dav_2008_t_vs_population_k.csv)). **NR is the applicable basis** — individually underwritten cover prices off R/NR, and the parity evidence re-based (Wei's zero-risk-factor stratum) is non-smoking by construction. But that is the *general-population* selection effect; the countervailing selection among underwritten people with diabetes is unquantified, so the net is indeterminate.
>
> **Needed**: does reinsurer experience distinguish **T1D** from diabetes generally, and at what granularity — pooled O/E, rating-class decisions, or per-case only?
>
> **If it does**: an observed/expected for T1D lives against DAV 2008 T, ideally by attained age and stated against R/NR or the Aggregat — or a reinsurer's read on whether ≈2.10 against NR is the right order of magnitude for the net.

**Would resolve [A1](hr_to_premium_bridge.md#a1) + [A2](hr_to_premium_bridge.md#a2) + [A3](hr_to_premium_bridge.md#a3) at once**, because a pool O/E is measured on *underwritten* lives against the *insured-lives* table and therefore nets the two selection effects by construction.

### Question 2 — margin placement

> At which layer is a substandard relativity attached — **2. Ordnung, 1. Ordnung, or Best Estimate**?

Resolves [A5](hr_to_premium_bridge.md#a5). Low-sensitivity, answerable in a sentence; getting it wrong double-counts prudence by 18–34%. Related, if table structure is in scope: the **R/NR precedent prices a sub-table at +10 pp of Irrtumszuschlag over the aggregate** (25% → 35%), which is an argument for the §6.6.2 modifier route — see [A5b](hr_to_premium_bridge.md#a5b).

### Question 3 — defensible spread on adjacent-pool evidence

> What spread is defensible for a **new Merkmal** built on adjacent-pool rather than direct evidence?

The **Gen Re smoker-BU precedent** (Heider 2023) shows this is answerable rather than speculative: Gen Re built a smoker/non-smoker BU relativity from BU-Pool + Sterblichkeitspool + Critical-Illness experience plus external studies, with **no direct BU-claims experience for the new Merkmal**, landing at roughly **−5% to +20% by occupation group** ([`genre_rc23_3_raucherstatus_analysis.md`](genre_rc23_3_raucherstatus_analysis.md)). That is structurally the CRS's situation.

Only after these three does the CGM-specific work — Kim's within-user gradient, the TIR/TBR/CV bands — have a base to attach to.

### Relevant published authorship

Dr. A. Heider (Gen Re) authored NetLetter RC 2023-3, the smoker-BU incidence-relativity method that is the CRS's structural template (`genre_rc23_3_raucherstatus_analysis.md`); his public Gen Re contributor profile reports involvement in deriving DAV 2021 I, the base table the CRS modifies.

## Consumed by

- `../../evidence_brief_reinsurance.md` §4 (International Precedent — SCOR myLife reference).
- `../../evidence_brief_mortality.md` §6.5 (Reinsurers), §8 (Open work).
- `crs_calibration.md`.

## Cross-links

- DAV-BU baseline this overlays: `dav_bu_tables.md`.
- DAV-mortality baseline equivalent: `dav_mortality_tables.md`.
- Allianz-Tarif-LD0U (precedent product): `allianz_tarif_ld0u.md`.
- Solvency II SCR implications: `solvency_ii.md`.
- Krebs Hauptursache bucket (Gen Re BUAKT Mitic cancer & BU feeds it): `../invalidity/bu_ursachen/krebs.md`.
