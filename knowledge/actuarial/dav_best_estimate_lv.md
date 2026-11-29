# DAV Best-Estimate Fachgrundsätze — methodology memo

**What this is.** Source memo for the two DAV *Fachgrundsätze* that define how a **Best Estimate (BE)** of life-insurance liabilities and biometric assumptions is derived. These are the actuarial-methodology documents that `dav_bu_tables.md` and `../../evidence_brief_reinsurance.md` §2.3 invoke when framing the CRS as a *Best-Estimate modifier*. Both read in full text and verified:

| # | Document | Status | Date | Pages |
|---|---|---|---|---|
| **Umbrella** | *Best Estimate in der Lebensversicherung* | DAV-Hinweis (Fachgrundsatz) | **24.06.2025** | 24 pp. |
| **Companion** | *Der Best Estimate für biometrische Rechnungsgrundlagen in der Lebensversicherung* | DAV-Hinweis | **23.06.2020** | 25 pp. |

**Register:** actuarial methodology (Solvency II / IFRS 17 / MCEV reserving). **Not pricing** — see caveat 1. A *Hinweis* is the softest Fachgrundsatz class ("bei aktuariellen Erwägungen zu berücksichtigen", free application in the Einzelfall), but berufsständisch legitimised + disciplinary-backed.

---

## Purpose — which table serves which valuation world

Two actuarial "worlds" use different versions of the *same* biometric decrements. The CRS anchors in the second (realistic) world and feeds the first (prudent) — do not conflate them:

| | **Rechnungsgrundlagen 1. Ordnung** — prudent, *with* Sicherheitszuschläge | **Best Estimate** — 2. Ordnung, *no* margins |
|---|---|---|
| **Subject file** | `dav_bu_tables.md` (DAV 2021 I, 1. Ordnung) | **this memo** |
| **Used for** | **HGB-Deckungsrückstellung** (statutory/handelsrechtliche reserve); the same prudent basis anchors **Prämienkalkulation** (Bruttoprämie) | **marktkonsistente Bewertung**: Solvency II technische Rückstellungen (+ separate Risikomarge → Eigenmittel / **SCR**), IFRS 17 fulfilment cash flows / Risk Adjustment, MCEV |
| **View** | *vorsichtig* — deliberate safety in favour of policyholder/solvency | *realistisch* — expected value, margin-free |
| **Pricing?** | yes — the prudent basis underlies the premium | **no** — the Fachgrundsatz explicitly excludes Pricing |

**The CRS bridge — pricing first, placement negotiable.** The CRS is **first and foremost a pricing instrument**: its purpose is to enable better, differentiated, defensible **premiums** for the well-controlled T1D subgroup. How it sits in the prudent-vs-best-estimate scheme is a **design choice to settle with the reinsurer, not a fixed property of the CRS**:

- It *can* be expressed as a margin-free **best-estimate** risk differential — attractive because that (i) is a clean evidential anchor and (ii) also lowers Solvency II technische Rückstellungen / SCR (a capital-efficiency **upside** beyond pricing).
- But **safety margins can equally be built into the CRS relativities themselves** (a prudent loading factor at the pricing layer) — the CRS is *not* a per-se margin-free object. This is the likely posture while the T1D-CGM evidence base is thin and a reinsurer wants explicit prudence.

Which of these — and how margins split between the CRS factor and the surrounding table — is a **reinsurer-treaty question**, not something the dossier fixes a priori. The CRS is treated here as a pricing instrument first; the best-estimate / capital angle is an available upside, not the CRS's home. (This is why caveat 1 matters: these Fachgrundsätze *author* only the realistic-world valuation method — they neither define nor confine where a pricing instrument like the CRS places its margins.)

---

## Core definitions (both documents, verbatim-anchored)

- **Best Estimate = expected value *without margins*, in particular without safety margins** ("geeignete Schätzung des Erwartungswertes … ohne Margen – insbesondere ohne Sicherheitsmargen – auf Basis der aktuell vorhandenen Informationen", umbrella §1.1). A BE table "darf keine expliziten oder impliziten Sicherheits-Zu- oder -Abschläge enthalten" (companion §3).
- **A BE always attaches to a concrete portfolio.** "Ein BE kann immer nur für einen konkreten Versichertenbestand bestimmt werden … es [kann] keine allgemeinen Branchen- oder Bevölkerungstafeln als BE geben" (companion §3). Verpflichtungs- **and** Verpflichteten-struktur must be reflected.
- **Hedgebar vs nicht hedgebar** (umbrella §1.2): classical biometric risks (mortality, longevity, **invalidity/BU**, cost) are *non-hedgeable* → valued "mark to model" via BE ± Risikomarge, not via market prices.
- **Assumptions must be *realistisch, angemessen, aktuell und glaubwürdig*** (umbrella §3.1); observation window 3–5 years (trends: longer).

## Umbrella Hinweis (2025) — the derivation machinery

- **§3.1.1 Segmentation** into "möglichst homogene bzw. disjunkte Gruppen". Named axes: Alter/Geschlecht; **"Normalrisiko und erhöhtes Risiko mit zugehörigem Zuschlag"**; **Raucherstatus for Risikoleben**; **Berufsklasse for BU**. For small portfolios / extra variables: derive a **base-form table** (Alter/Geschlecht) then **regress the additional variables onto it — explicitly Generalized Linear Models**, with a model-derived confidence interval and residual-plot validation.
- **§3.2 Data hierarchy.** (1) company-own original data first; (2) else DAV *Versichertendaten* (2. Ordnung, margin-cleaned); (3) **for *new risks* or insufficient "Passgenauigkeit" → pool, reinsurer, population (Destatis) and *international* data, with adjustment.** Comparability criteria named explicitly incl. **sozioökonomische Zusammensetzung**, Underwriting, Vertriebsweg.
- **§3.2.1 Mortality.** BE q_x by sex+age, optionally finer (erhöhtes Risiko ja/nein, Raucherstatus, …). Either company-own BE table *or* **observed/expected factors** against DAV 2008 T / DAV 2004 R (pauschal, or abgestuft by 10-year age bands). Selektionsphase 5 years. Long-term trend derivable only from very large stable collectives → in practice external population/social-insurance data.
- **§3.2.2 Invalidität (BU).** BE for Invalidisierung / Reaktivierung / Invalidensterblichkeit, min. sex+age; check whether **Bedingungswerk (abstrakte Verweisbarkeit)** needs its own segment; **Invalidisierung differentiated by Berufsklasse**. **Own tables "wesentlich schwieriger" than mortality** (Berufsgruppen + Invalidenbestände often too small) → lean **even more** on observed/expected factors against **DAV 2021 I** or reinsurer tables. **Spätschäden** matter greatly; check **Arbeitsmarkt / VVG-Reform** influence.

## Companion Biometrie-Hinweis (2020) — the margin decomposition

The companion's job is to expose the **safety margins embedded in the published DAV tables** so a BE can strip them out:

- **DAV tables are not BE tables.** 1. Ordnung tables carry *explicit* safety loadings; **2. Ordnung tables still carry *implicit* margins — partly quantifiable, partly not** (companion §4.1). Only *quantifiable* margins should be removed; over-correcting risks a "Verschlimmbesserung" — "BE ist vom Begriff her die Tafel, deren Angemessenheit nicht verbessert werden kann" (§4.2).
- **⚠️ The companion predates DAV 2021 I.** Its BU section (§4.3.5) is keyed to the *older* **DAV 1997 I** reserving table; the umbrella (2025) is the current pointer to **DAV 2021 I**. The companion's specific BU margin table is therefore a **methodological template**, not the current baseline — but its heterogeneity taxonomy carries straight over.
- **§4.3.5 DAV 1997 I margin table — the dossier-relevant part.** The implicit margins flagged:
  - **Selektionseffekte** (Invalidisierung + Aktivensterblichkeit) *not* in the table; **estimated < 5 %**, "Quantifizierung ist nicht möglich"; highly dependent on **Tarif, Risiko- und Leistungsprüfung**.
  - **No differentiation by Hauptversicherung or Berufsgruppen/Tätigkeiten**, and the derivation pool mixes tariffs **with/without abstrakter Verweisbarkeit**, **with medical and/or occupational surcharges**, **without underwriting**, **with Karenzzeit** → the base is a *blended-heterogeneous* aggregate, "keine quantifizierbare implizite Marge" but structurally coarse.
  - **Spätschäden** (Invalidisierung) not in the derivation data; estimated on reinsurer sub-pools; margin not quantifiable.
  - Active mortality tied to Volkszählung 1987; recommends substituting the current mortality table (DAV 2008 T).

---

## What this means for the CRS/BU dossier

1. **The CRS *is* the sanctioned machinery.** §3.1.1's "erhöhtes Risiko + Zuschlag" and the **GLM-regression of additional variables onto a base-form table** describe exactly a biomarker factor layered on the DAV base table (RLV: DAV 2008 T; BU: DAV 2021 I). The **observed/expected factor (pauschal or abgestuft)** is formally what a CRS relativity is. → aktuarische Legitimation of the occupation-independent-modifier framing (`dav_bu_tables.md`; `evidence_brief_reinsurance.md` §2.3). The CRS innovation — *biomarker-graded resolution within the T1D "erhöhtes Risiko" segment* — is the finer differentiation §3.1.1 explicitly permits.
2. **The data hierarchy legitimises the dossier's evidence base.** §3.2 sanctions **pool / reinsurer / population / *international* data for new risks or poor Passgenauigkeit** — the posture of this dossier (no domestic T1D-CGM experience → Kim 2026, Wei 2025, Scandinavian registries). A "no German data" veto is answered by the Fachgrundsatz's own hierarchy. It also names **sozioökonomische Zusammensetzung** as a comparability axis → supports the SES-confounder note (`../../evidence/ses_diabetes_analysis.md`).
3. **"Implicit, unquantifiable margins" is the actuarial name for the CRS opportunity.** The companion documents that the standard BU base is a **blended aggregate with sub-5 % but unquantifiable selection margins and *no* biomarker resolution** — the market prices the whole T1D pool through this coarse table. A true BE for the resolvable Green subgroup would be materially lower; the CRS is the instrument that makes that selection *quantifiable* (green/amber/red relativities) rather than left as an unquantifiable margin. Note the honest symmetry: DAV 2021 I already **includes substandard lives** (loadings/exclusions not excluded — see `dav_bu_tables.md`), so the base already embeds *some* impaired experience; the CRS argument is about *resolving* the good subgroup, not discovering unmodelled risk.
4. **Cross-confirmation of the mortality ⇄ BU rating-axis asymmetry.** The companion's §4.3.5 heterogeneity list — **Hauptversicherung · Berufsgruppe · abstrakte Verweisbarkeit · Underwriting · Karenzzeit** — is the *same five dimensions* the DAV-BU-RGen 2021 §6.6.2 uses as company-specific BE factors (`dav_bu_tables.md`), and **Raucher is absent on the BU side** in both, while it *is* a named RLV/mortality segment (umbrella §3.1.1/§3.2.1). Two independent DAV documents thus corroborate: smoking is a mortality table axis, occupation is the BU axis; on BU the CRS is a §6.6.2-slot modifier, not a smoker-style split.

## Caveats (hold these honestly)

1. **Pricing is explicitly out of scope.** The umbrella §"Inhalt" excludes "unternehmensinterne Steuerungsfragen – wie z. B. dem Pricing". These Fachgrundsätze govern **reserving/valuation** (Solvency II, IFRS 17, MCEV), not tariff calculation. Cite them for **BE-derivation methodology + data hierarchy**, *not* as authority on how to price a tariff — the reserving→tariff bridge is this dossier's argument, not the Fachgrundsätze's.
2. **"Erhöhtes Risiko" is binary in the text; the biomarker gradient is our contribution** (methodologically covered by "feinere Differenzierung nach weiteren Merkmalen" + GLM, but the granularity itself is not a quotable DAV construct).
3. **No T1D- or CGM-specific content anywhere.** Both documents are population-agnostic methodology. They frame *how* a CRS modifier would be built and *which* external data may feed it; the quantum (relativities) must come from the clinical/registry literature (Kim 2026, Wei 2025) and, for implementation, reinsurer-agreed CRS relativities (`dav_bu_tables.md`).
4. **Companion is 2020, keyed to DAV 1997 I;** for the current BU baseline use umbrella §3.2.2 + DAV 2021 I (`dav_bu_tables.md`). The companion is the margin-decomposition *template*.

## Sourcing classification

- **Registry / authoritative-text**: both are DAV Fachgrundsätze, full text consulted (not redistributed), verbatim-verified.
- No further companion document is outstanding for BU; the DAV 2021 I derivation itself is summarised in `dav_bu_tables.md`.

## Cross-links

- `dav_bu_tables.md` — DAV 2021 I construction, §6.6.2 five-factor list, mortality⇄BU asymmetry, smoker-BU operational precedent (this memo is the Best-Estimate-*methodology* source behind that note's "Best Estimate" rows).
- `dav_mortality_tables.md` — mortality-side base tables (DAV 2008 T / 2004 R) referenced by umbrella §3.2.1.
- `solvency_ii.md` — BE is the Solvency II technical-provisions concept.
- `../../evidence_brief_reinsurance.md` §2.3 — occupation-independent CRS modifier; data-availability constraint.
- `../../evidence/occupational_class_bu_analysis.md`; `../../evidence/ses_diabetes_analysis.md` — occupation axis and SES comparability.

## Sources

1. **DAV-Hinweis „Best Estimate in der Lebensversicherung"** (Fachgrundsatz, 24.06.2025; AG Best Estimate in der Lebensversicherung, Ltg. Dr. Dr. M. Fauser). Full text consulted (not redistributed). — https://aktuar.de/content/PDF/Fachwissen/2025-06-24_DAV_LV_Hinweis_Best-Estimate-in-der-Lebensversicherung.pdf
2. **DAV-Hinweis „Der Best Estimate für biometrische Rechnungsgrundlagen in der Lebensversicherung"** (23.06.2020). Full text consulted (not redistributed). — https://aktuar.de/content/PDF/Fachwissen/2020-06-23_DAV-Hinweis_Best-Estimate_Biometrie.pdf
3. DAV 2021 I — *Neue Rechnungsgrundlagen für die Berufsunfähigkeitsversicherung* (DAV-Hinweis, 26.01.2022) — the current BU reserving table (see `dav_bu_tables.md`, primary source: the DAV-Hinweis itself).
