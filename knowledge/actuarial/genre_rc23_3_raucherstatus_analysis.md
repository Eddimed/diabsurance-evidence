# Gen Re NetLetter RC 3/2023 — „Risikomerkmal Raucherstatus" — analysis

**The most CRS-relevant reinsurer publication found.** A Gen Re actuary — the person responsible for Gen Re's biometric data pools — lays out, publicly and in detail, exactly how a reinsurer builds a *new binary risk-merkmal relativity* on top of the DAV 2021 I aggregate/occupation base. That is the CRS's technical construction, done for smoker status. This memo is the canonical home for it; the two knowledge-tier files that cite it (`dav_bu_tables.md`, `reinsurer_methodologies.md`) point here.

## Identifier

| Item | Detail |
|---|---|
| Title | *„Risikomerkmal Raucherstatus – gesellschaftlich akzeptiert, aber von der Branche vernachlässigt? Neue Erkenntnisse zur Prämiendifferenzierung in der Berufsunfähigkeitsversicherung"* |
| Series | Gen Re **NetLetter „Risiken & Chancen", Ausgabe 3/2023** (4 pp.) |
| Author | **Dr. Andreas Heider**, Senior Actuary, Leben/Kranken Deutschland, Gen Re Köln — responsible for Gen Re's biometric data pools; 10 yrs international disability experience |
| Text | Full text consulted (not redistributed) |
| URL | https://www.genre.com/content/dam/generalreinsuranceprogram/documents/netletterrc23-3-de.pdf (page: `genre.com/us/knowledge/publications/2023/december/netletterrc23-3-de`) |
| Classification | **Industry-channel — publiziert** (public reinsurer NetLetter); no diabetes content — a *methodological* precedent |

## Core thesis

Risk-adequate pricing of biometric products requires differentiation by risk features. In German BU, **occupation** differentiation is the most advanced worldwide (DAV 2021 I: *Ausbauberufe carry ~7× the BU risk of Ingenieure*) — but it is *„allmählich ausgereizt"* (gradually exhausted) and partly overshadowed by marketing-driven premium wishes for target-group occupations. Heider's move: introduce the *next* rating axis — smoker status — that the market had under-used.

## Section summary + the numbers

**Market picture (Abb. 1, source Morgen & Morgen; architect model point, entry 30/end 67).** Internationally (Australia, South Africa, UK) smoker-differentiated disability/income-protection products have existed >10 yrs, surcharges often ≥20%; Germany lagged. Now: **„Etwa drei Viertel der BU-Anbieter differenzieren inzwischen nach dem Raucherstatus"** — the market has decided *that* one differentiates; the *level* is contested (architect example: low single-digit % to >20%). Smoker definition (Box 1): any tobacco/nicotine/e-cigarette use in the last 12 months.

**Data basis.** Smoker status is only recently recorded in standalone BU → rarely available for old policies / higher ages; **no purely BU-claims-based smoker estimate is yet possible**. Gen Re therefore builds the relativity from **BU-Pool + Sterblichkeitspool + Critical-Illness experience** + external studies. (Aside: smoker shares in insured portfolios run well below the population rate.)

**Three smoking-driven BU causes (Abb. 2/3).** The smoker/non-smoker incidence split is built only from causes strongly smoking-dependent:
- **Herz-Kreislauf** (myocardial infarction / stroke): smoking effect **high at young ages**; R/NR factor up to ~**3.0** at 20–39, declining with age.
- **Krebs**: adverse smoking effect **only from age 40**; R/NR factor rising to ~**2.0** at 60+.
- **Psyche** (affektive Störungen / Depression; neurotische/Belastungs-/somatoforme / Angststörungen): German DEBRA study 2022 → over-morbidity **20% (depression) / 22% (anxiety)** → an **age-/sex-independent factor of 1.2** as a *conservative* estimate.

**Result structure — the four decrements.**
- The split applies **only to incidence (BU-Eintrittswahrscheinlichkeiten)**. Reactivation, disabled-life mortality, active-life mortality: premium effect *„sehr gering"* → the **entire premium spread is allocated to the incidences** (*„auf die Inzidenzen umgelegt"*); those three keep the Aggregattafel.
- The incidence split is representable **age-independently** (the young-age CVD excess and the age-40+ cancer excess offset), but **not occupation-independently** (smoker shares differ by occupation).
- **Recommended Ab-/Zuschläge (Abb. 4, 4 occupation groups, ~−5% to +20%):** in low-risk occupation groups the spread is *larger* but the non-smoker discount is *smaller* (lower smoker shares there).

**Fazit.** Differentiation is medically + actuarially warranted. Many providers use **too small a spread** → classic **antiselection**: more smokers enter the book while non-smokers, denied an adequate discount, migrate to better-priced competitors → margin pressure. Smoker status has **high consumer acceptance** (*„ein Belohnen gesunden Verhaltens wird gemeinhin als fair betrachtet"*); avoid cross-subsidising smokers.

## What this means for the CRS

This is effectively a **structural template for the CRS written by a reinsurer** with access to the DAV 2021 I pools. Five parallels:

1. **The exact "next axis beyond occupation" move.** Heider argues occupation differentiation is exhausted and a *new* risk-Merkmal should be introduced. The CRS *is* that Merkmal — glycaemic control as a rating axis alongside/within occupation, structurally where smoker status sits.
2. **Identical technical construction.** A reinsurer-derived, **incidence-only**, **cause-decomposed**, **age-independent-but-occupation-dependent** relativity on the aggregate/occupation base. The CRS (green/amber/red in place of smoker/non-smoker) is 1:1 this object — confirming the CRS is a §6.6.2 *Underwriting-Bedingungen* incidence modifier, not a new DAV table (see [`dav_bu_tables.md`](dav_bu_tables.md)).
3. **Same evidence situation.** Heider has **no direct BU-claims experience** for the new Merkmal and builds the relativity from **adjacent pools (CI, mortality) + external studies**. That is the CRS's situation too (no direct T1D-CGM BU claims → Kim 2026 / Wei 2025 / registries + reinsurer pools). The reinsurer method for "new Merkmal, no direct BU data yet" is therefore established, which bears on a "no German BU claims data" objection.
4. **Heider's antiselection frame does not transfer directly to diabetes.** Antiselection in Heider's sense (good risks migrate *to competitors*, bad risks accumulate, margins erode) needs several competing writers. That describes **smokers in BU-general**; the diabetes case differs in each product:
   - **RLV:** the Allianz-Diabetikertarif (Tarif LD0U) is, among the products identified in the dossier, the specialised diabetes Risikoleben tariff, priced on HbA1c (no systematic survey of competing offers was made). Where an HbA1c-only tariff over-prices well-controlled lives, a competitor with finer resolution could cream-skim them — cream-skimming as market *entry*, not antiselection *defence*. Whether the tariff's margins are in fact high is not established here.
   - **BU + diabetes:** a diabetes BU product (myLife Diabetes-BU) exists but is very expensive, and mainstream offers load heavily (150–200% or decline) or are not concluded. The gap is **better premium surcharges that reflect CGM/AID progress** — market-opening, not antiselection defence.

   So for diabetes, frame the benefit as **competitive entry** (RLV) and **better surcharges / market-opening** (BU), not as Heider's competitive-book antiselection dynamic (cf. `../../evidence_brief_reinsurance.md` §1.2).
5. **Acceptance analogy.** *„Belohnen gesunden Verhaltens gilt als fair"* could transfer to rewarding good glycaemic control — supporting both the consumer-acceptance case and the §20(2) AGG *Versicherungsmathematik-Ausnahme* line (`../../evidence/ses_diabetes_analysis.md` §4; `../../evidence_brief_reinsurance.md` §5.3).

**Honest bounds.** (a) The document is about *smoking*, not diabetes — it is a **methodological** precedent, not diabetes evidence; the CRS still needs its own reinsurer-agreed relativities. (b) The Abb. 3/4 factors are *illustrative Gen Re values*, not a published table. (c) It indicates the CRS would need **reinsurer-agreed relativities, not its own DAV table**.

## Sourcing & confidence

- **Industry-channel, publiziert** — public Gen Re NetLetter, full text consulted and verified against source. Load-bearing claims (¾-of-providers, incidence-only, factor 1.2, pool sources, age-independent-net) verified verbatim against source.
- The numeric relativities (CVD ~3.0 young; cancer ~2.0 at 60+; psyche 1.2; Ab-/Zuschläge −5…+20%) are **Gen Re *illustrative* figures** (Abb. 3/4 labelled *illustrativ*), not a normative table — cite as *Gen Re illustrative*, not as a fixed relativity.

## Cross-links

- [`dav_bu_tables.md`](dav_bu_tables.md) §"smoker BU surcharge" — the operational-precedent paragraph this memo backs.
- [`reinsurer_methodologies.md`](reinsurer_methodologies.md) (C5) — Gen Re Named-publications entry.
- [`dav_best_estimate_lv.md`](dav_best_estimate_lv.md) — the GLM-modifier / best-estimate machinery a CRS relativity would use.
- `../../evidence_brief_reinsurance.md` §1.2 (antiselection / mispricing), §2.3 (occupation-independent modifier), §5.3 (AGG).
- `../invalidity/bu_ursachen/` — the CVD / Krebs / Psyche BU-Ursachen buckets Heider decomposes.

## Sources

1. **Gen Re, NetLetter „Risiken & Chancen" 3/2023** — Heider A., *Risikomerkmal Raucherstatus …* — https://www.genre.com/content/dam/generalreinsuranceprogram/documents/netletterrc23-3-de.pdf
2. Kastaun S. et al. (2022), *Mental Health Symptoms and Associations with Tobacco Smoking … (DEBRA Study).* Eur Addict Res 28(4):287–296 — the 20%/22% psychiatric over-morbidity source.
3. Wootton R. et al. (2020), Mendelian-randomisation smoking→depression/schizophrenia, Psychol Med 50(14):2435–2443 — cited support for the psyche factor.
4. DAV 2021 I (BU-RGen 2021) — the aggregate/occupation base the relativity sits on (`dav_bu_tables.md`).
