# International Specialist Brokers (C4)

International specialist-broker and specialist-insurer channels that underwrite well-controlled T1D for life and disability insurance — comparators for a CGM-resolved approach. Populated from existing brief content (`../../evidence_brief_mortality.md` §6 + `../../evidence_brief_reinsurance.md` §4). Per-broker rate-grid detail and unsurveyed markets (France, Sweden, USA specifics) are not covered. Working draft v1.0, 2026-11-29.

## Identifier set

| Country | Channel | Lead names | Loading pattern (well-controlled T1D) |
|---|---|---|---|
| **United Kingdom** | Specialist brokers placing case-by-case at major insurers | specialist brokers for life (Risikoleben) and for income protection (BU-equivalent) | Reported +100–200% loading where HbA1c consistently <7% and no complications (brief-derived; not independently sourced) |
| **France** | Mature CGM/AID reimbursement + general life-market underwriting | (no specialist broker chain on file — not surveyed) | Not directly characterised in dossier |
| **Sweden** | Gold-standard NDR data → general-life-market underwriting | (no specialist broker chain on file — not surveyed) | Not directly characterised |
| **Netherlands** | Mandatory AOV (disability) for the self-employed, planned; according to recent reports not before 2030 | (not surveyed) | Not established |
| **USA** | JDRF-affiliated specialty insurers; T1D-Exchange-adjacent channels | (specific names not on file — not surveyed) | Heterogeneous; modern post-CGM stance varies |

## Construction methodology

The pattern across markets where it has been characterised (UK in particular):

1. **Specialist broker / specialist insurer** identifies the well-controlled T1D applicant (low HbA1c, no complications, low diabetes duration where relevant).
2. **HbA1c trajectory** is the dominant decision input — UK practice uses the last three GP-confirmed HbA1c readings (`../../evidence_brief_mortality.md` §6.2).
3. **Per-case underwriting** with a reported +100–200% loading where the applicant qualifies.
4. **No CGM-data-input layer** was identified in the channels surveyed (no systematic check).

## Diabetes-relevant content (per market)

### UK — fastest CGM/AID rollout worldwide

*(Specialist underwriters and brokers operate in the UK market. Where T1D is accepted, loadings are reported at **+100–200%**, often with diabetes-related exclusions attached; standard terms are theoretically reachable for adult-onset T1D with HbA1c <7% sustained 5+ years and zero complications, but are rare. The UK norm of reviewing **HbA1c trajectory across 3+ readings** rather than a single value is the practice closest to what a CRS formalises.)*

- Post-NICE NG17 (Aug 2022): CGM uptake among T1D adults **~4% → ~95%** in early 2024.
- NICE TA943 (Dec 2023): NHS funding mandate for HCL/AID for eligible T1D adults + pediatric.
- UK specialist life brokers are reported to place well-controlled T1D life risk at **+100–200% loading** (no published source located here).
- UK specialist BU / income-protection brokers are reported to use HbA1c trajectory; +100–200% for consistent <7%.
- The UK is a possible forward-projection for German CGM rollout (`../../evidence_brief_mortality.md` §6.2).

### France — mature reimbursement, registry-quality data

- **First EU country to nationally reimburse a hybrid closed-loop system** (Diabeloop DBLG1, 28 Sep 2021).
- Adult T1D AID estimated 15–25% (2024); CGM 60–80%.
- Specialist-broker / specialist-insurer channels not characterised in the dossier.

### Sweden — NDR-quality data, mature reimbursement

- Sweden NDR is the gold-standard T1D registry feeding multiple key dossier citations (Lind 2014, Hallström 2022, Wei 2025).
- Adult T1D AID estimated 30–45% (2024); pediatric ~50–70%.
- Specialist-broker / specialist-insurer channels not on file.

### Netherlands — planned mandatory AOV

**⚠ *Broodfonds* — what people do when underwriting excludes them.** A voluntary mutual-support fund among ZZP'ers paying ~3–6 months of income replacement, with **no medical examination — everyone is accepted**. It is not an AOV substitute (short spells only), and it is reported to be popular because AOV is hard to obtain with pre-existing conditions. It is relevant here as an indication that people unable to obtain private cover self-organise, and because once the mandatory AOV applies it may qualify as partial compliance. *(No source on file — [unverified]; a Dutch-side check is needed before relying on it.)*

- **Mandatory AOV** (disability insurance) for self-employed (ZZP) is planned; according to recent reports **not before 2030** (originally announced for 2027; KVK, https://www.kvk.nl/wetten-en-regels/de-verplichte-aov-voor-ondernemers-uitgelegd/; status not checked against the official legislative record) `[unverified]`.
- ~1 million currently uninsured ZZP'ers [unverified]; the size of the diabetic subset is unknown.
- One of the largest per-capita DIY-AID communities in Europe; adult AID estimated 20–30%.
- A possible second market for CGM-based underwriting (`../../evidence_brief_reinsurance.md` §4.3).

### USA — JDRF / T1DX-adjacent channels

- T1D-Exchange registry; CGM uptake ~77% in T1DX adults (2024).
- JDRF-affiliated specialty insurers exist but specific names not on file.
- Modern post-CGM stance is heterogeneous (state-by-state regulation, individual-insurer practice).
- Not surveyed: specialty broker / insurer landscape and modern loading conventions.

## Numerical baseline

| Indicator | Value | Confidence |
|---|---|---|
| UK specialist-broker loading, well-controlled T1D (HbA1c consistently <7%) | **+100–200%** | reported; brief-derived |
| German market-standard surcharge (no specialist channel comparable to the UK specialist brokers) | **100–200% or decline** | reported; brief-derived (`../../evidence_brief_mortality.md` §1.1) |
| French / Swedish / NL per-channel loading bands | pending | requires-verification (not on file) |
| US per-channel loading bands | pending | requires-verification (not on file) |
| NL AOV: diabetic subset within ~1M uninsured ZZP'ers | not estimated | — |

## Relevance to a CGM-resolved approach

The UK specialist-broker model is the closest comparator. A CGM-resolved approach would differ in two ways:

1. **CGM-data resolution** — no international channel surveyed here was found to use CGM-derived metrics (TIR / TBR / CV / AID) as a structured underwriting input (not systematically checked). A CRS-type overlay would add this.
2. **Score-not-raw-data architecture** as in the UK pattern (`../../evidence_brief_reinsurance.md` §5.1).

The comparators suggest a specialist channel for well-controlled T1D operates in the UK; whether it is commercially viable elsewhere is not established here.

## Sourcing classification

| Sub-source | Classification |
|---|---|
| Existing brief content (UK specialist brokers; NL planned AOV; France/Sweden context) | **Industry-channel** via the briefs |
| Defaqto UK insurance ratings | **Industry-channel** — public but subscription-walled |
| US JDRF-affiliated channels | **Industry-channel** — not surveyed |
| Per-broker rate grids | **Proprietär** in most markets |

## Confidence tag

- UK loading band (+100–200%): **reported** (brief-derived; consistent across two brief sections; not independently verified).
- UK / NL channel existence: **registry-derived** from the briefs.
- Per-market per-broker rate detail: **requires verification** (not surveyed).
- US channel detail: **requires-verification**.

## Scandinavia — why it is a weak comparator

Public disability systems (Swedish *sjukersättning*, Danish *førtidspension*) are comprehensive, so private supplementary cover is a small market and T1D underwriting there is little studied. **The absence of a private-market problem is itself the finding** — it bounds how far Nordic registry evidence (Ervasti, Lind, Hallström, Wei) can be read as evidence about *insurance* behaviour, as opposed to about health.

⚠ **Unverified historical lead**: a **1987 *Scandinavian Actuarial Journal*** paper is reported to have modelled mortality and nephropathy risk in insulin-dependent diabetics — apparently one of the earliest actuarial treatments of T1D — and to have identified **nephropathy as the primary excess-mortality driver** even then. No author or title on file. Worth retrieving if it can be found: it would be a four-decade bookend to Lind 2014's normoalbuminuric HR 2.76 and Bebu 2023's eGFR<60 HR 3.40, and an actuarial-audience artefact of a kind the dossier otherwise lacks.

## Open questions / pending verifications

- **Defaqto UK ratings** for specialist T1D life / income-protection products — not surveyed.
- **French and Swedish specialist channels** — not surveyed.
- **NL AOV-Pflicht** (planned; start date uncertain) transition mechanics and market response — open.
- **US JDRF-affiliated channels** + modern post-CGM underwriting practice — not surveyed.

## Consumed by

- `../../evidence_brief_mortality.md` §6.2 (UK), §6.3 (France / Sweden / Netherlands).
- `../../evidence_brief_reinsurance.md` §4.2 (UK), §4.3 (NL 2027).

## Cross-links

- German precedent (analogue): `allianz_tarif_ld0u.md`.
- BU-side German precedent (analogue): myLife Diabetes-BU via `reinsurer_methodologies.md` (SCOR row).
- Country-level CGM/AID uptake data: `../../evidence/cgm_uptake_global.md`, `../../evidence/aid_uptake_global.md`.
