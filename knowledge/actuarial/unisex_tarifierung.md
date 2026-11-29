# Unisex-Tarifierung — Test-Achats, and what it constrains

Why every figure in [`hr_to_premium_bridge.md`](hr_to_premium_bridge.md) is stated on a unisex basis, how a unisex tariff is actually built from sex-specific tables, and what the same judgment did to **§20(2) AGG** — the provision both briefs cite as the legal basis for diabetes-risk-based pricing.

Written 2026-08 (working draft v1.0, 2026-11-29).

**Cross-cutting (C1 + C3).** Sits beside `dav_mortality_tables.md` (which supplies the sex-specific bases being blended) and `allianz_tarif_ld0u.md` (whose sample premium is a unisex figure).

---

## 1. The judgment

**Association belge des Consommateurs Test-Achats ASBL v Conseil des ministres**, Case **C-236/09**, ECJ **Grand Chamber**, judgment **1 March 2011** ([EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A62009CJ0236)).

**Directive 2004/113/EC** (the Gender Directive, goods and services) set unisex as the rule in **Art. 5(1)** and then permitted a derogation in **Art. 5(2)**: Member States could allow proportionate sex-based differences in premiums and benefits *"where the use of sex is a determining factor in the assessment of risk based on relevant and accurate actuarial and statistical data."* Every large market used it.

The Court **declared Art. 5(2) invalid**, with effect from **21 December 2012** — a transitional period rather than immediate annulment.

### 1.1 The reasoning is narrower than the outcome, and worth stating correctly

⚠ **The Court did not hold that sex-based rating is actuarially unjustifiable.** It held that a derogation drafted **without any expiry** was incompatible with **Arts. 21 and 23 of the Charter of Fundamental Rights**: a transitional carve-out that never transitions defeats the directive's own stated objective of equal treatment.

**The defect was the indefiniteness, not the statistics.** This matters because the natural inference — "the ECJ rejected risk-factor differentiation" — is wrong, and the *actuarial* case for sex as a risk factor was never the issue. It also means the ruling says nothing about differentiation on **health** grounds, which is the CRS's axis (§3).

---

## 2. Germany

| | |
|---|---|
| Applies to | Contracts **newly concluded from 21 Dec 2012** |
| **Altverträge** | **Unaffected** — pre-2012 policies keep sex-specific terms and run off that way |
| Lines affected | Life (term and whole-life), annuities, private health (PKV), BU |
| Absolute prohibition | Costs relating to **Schwangerschaft und Mutterschaft** may never produce different premiums or benefits |

A German life book therefore still contains both bases: sex-specific run-off business written before Dec 2012, and unisex business after. Portfolio experience studies have to separate them.

---

## 3. What it did to §20(2) AGG — the provision the dossier relies on

Both briefs cite **§20(2) AGG** as the *Versicherungsmathematik-Ausnahme* that lets diabetes-risk-based pricing exist at all under German anti-discrimination law. The Unisex reform changed which grounds it covers.

**Current wording** ([gesetze-im-internet.de](https://www.gesetze-im-internet.de/agg/__20.html)) — differential treatment in insurance is permitted for:

> **Religion · Behinderung · Alter · sexuelle Identität**
>
> …only where it *"auf anerkannten Prinzipien risikoadäquater Kalkulation beruht, insbesondere auf einer versicherungsmathematisch ermittelten Risikobewertung unter Heranziehung statistischer Erhebungen."*

**`Geschlecht` is not on that list.** It was removed. §20(1) still names sex among the grounds where a *sachlicher Grund* can justify differential treatment generally, but the **insurance-specific exception no longer covers it**.

### 3.1 Two consequences for how the dossier should phrase this

1. **Do not describe §20(2) as a general actuarial exception.** The sex limb is gone. It is an exception for four named grounds, and sex is not one of them.
2. **The limb the dossier actually relies on is `Behinderung`, and it survived Test-Achats intact.** That is the good news, and it should be said precisely rather than by implication.

⚠ **Note the substrate adjacency without conflating it.** §20(2)'s *Behinderung* is the **AGG** concept, not the **SGB IX / GdB** determination that the briefs deliberately keep out. A person can be within AGG's disability concept without a GdB, and the *Versorgungsamt* has no role here. Cite §20(2) for the pricing permission; do not reach for GdB to establish it.

### 3.2 Live reform — checked, and it does not appear to touch this

An AGG amendment is in progress: BMJV/BMBFSFJ draft **14 Apr 2026**, cabinet **6 May 2026**, first Bundestag reading. On the sources found it changes *"Alter"* → *"Lebensalter"* and extends the claim-assertion deadline from two months to four. **No §20(2) insurance change was found in the government draft.** Proposals to narrow §20(2) — deleting religion and sexual identity, tightening the disability/age evidentiary standard — are **NGO advocacy**, not the cabinet text.

*(Worth re-checking for currency: a tightened evidentiary standard would, if it ever arrived, plausibly **favour** an evidence-based instrument like the CRS over blanket loadings — the argument `../../evidence_brief_reinsurance.md` §1.2 makes.)*

---

## 4. How a unisex tariff is actually built — and the assumption it hides

A unisex tariff is **a blend of the sex-specific bases, weighted by the actuary's estimate of the future sex mix of the tariff pool**. The DAV states the dependency directly:

> *"Der Preis … hängt davon ab, wie hoch der Aktuar den künftigen **Männeranteil im Tarifverbund** schätzt: je niedriger der Männeranteil angesetzt wird, desto höher der Preis."*

**This is the professional-body version of the caveat in [`hr_to_premium_bridge.md`](hr_to_premium_bridge.md) §2** — that the 50/50 weighting used there is an assumption, and a real tariff weights by portfolio composition. The mix is itself an estimate, and for deferred annuities it has to be estimated twice (at inception and at option exercise).

### 4.1 How much the assumption is worth

Net level premium, DAV 2008 T **NR** 2. Ordnung, age 30 / 30-year term / €100,000, i = 1%:

| Assumed male share | Net level premium | vs 50/50 |
|---|---|---|
| 40% | €124 | −4.1% |
| 45% | €127 | −2.1% |
| **50%** | **€129** | — |
| 55% | €132 | +2.1% |
| 60% | €135 | +4.1% |
| 70% | €140 | +8.3% |

**A 10-percentage-point error in the assumed mix moves the premium by ~4%.** Useful calibration: that is *small* next to the open items in the bridge — [A3](hr_to_premium_bridge.md#a3) is worth a factor, not 4% — so the 50/50 assumption is not a material weakness in that chain, and should not be defended as though it were.

### 4.2 The aggregate direction

Total premiums under unisex are **higher** than under sex-specific rating, necessarily: the blend cannot leave both sexes better off, and the loading for mix uncertainty is additive.

---

## 5. Effect by product line

**Direction taken from `dav_2008_t_qx.csv` rather than from secondary sources** — two of those contradicted each other on the life-side direction, and the table is unambiguous (at age 30, female q is **41%** of male). ⚠ Figures below are **Nichtraucher, net level, i = 1%**, consistent with §4.1. Do not confuse them with the *Aggregat* trio (€218 / €133 / €176 on the same basis) used for the LD0U comparison in [`hr_to_premium_bridge.md`](hr_to_premium_bridge.md) §6.

| Line | Effect | Note |
|---|---|---|
| **Risikoleben** | **Men gain, women lose.** NR net level premium age 30/30y, i=1%: male €156, female €102, **unisex €129** | DAV expected **no behavioural effect** — premiums are small relative to sum assured |
| **Rentenversicherung** | **Men lose materially** — *"für Männer deutlich unattraktiver"* | The real disruption; DAV flagged genuine antiselection, men substituting into pure savings products |
| **BU** | **Moderate** — *"mäßige Preisveränderungen"* | **Occupation class dominates sex** in BU pricing |
| **PKV** | Large repricing both directions | Outside dossier scope |

### 5.1 The BU row corroborates the brief's positioning

That sex effects are moderate on the BU side *because occupation class dominates* is independent support for `../../evidence_brief_reinsurance.md` §2.3's stance: the CRS is a **health modifier layered on the occupation table**, structurally like the smoker factor, not a re-derivation of occupation rating.

### 5.2 ⚠ Two different things called "antiselection"

These two should not be conflated — "antiselection" in a unisex context usually means the annuity problem:

| | Mechanism | Where it bites |
|---|---|---|
| **Unisex mix-shift** | The realised sex composition differs from the assumption, because one sex now gets a worse deal and buys less | Annuities primarily; the insurer's own mix assumption (§4) |
| **CRS cream-skimming** | A biomarker-resolved product attracts the better risks out of an HbA1c-only competitor's pool | The RLV frame for the CRS proposition |

Same word, different mechanism, different party bearing the risk.

---

## 6. What this file settles for the dossier

1. **The unisex basis in `hr_to_premium_bridge.md` is legally compelled**, not a modelling preference — a German tariff written today cannot use the male figure.
2. **The 50/50 weighting is a real assumption but a small one** (~4% per 10 pp), and §4.1 quantifies it so it does not get defended out of proportion.
3. **§20(2) AGG rests on the `Behinderung` limb**, which Test-Achats left untouched — the provision is not a general actuarial exception.

---

## Cross-links

- [`hr_to_premium_bridge.md`](hr_to_premium_bridge.md) §2 — the unisex basis and the 50/50 construction this substantiates
- [`dav_mortality_tables.md`](dav_mortality_tables.md) — the sex-specific bases being blended, and the R/NR split that *is* still a permitted rating axis
- [`allianz_tarif_ld0u.md`](allianz_tarif_ld0u.md) — the sample premium, which is a unisex Zahlbeitrag
- `../../evidence_brief_mortality.md` §7.3 and `../../evidence_brief_reinsurance.md` §5.3 — the §20(2) AGG citations this file makes precise

## Sources

| Source | Status |
|---|---|
| ECJ C-236/09, 1 Mar 2011 — [EUR-Lex](https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX%3A62009CJ0236) | primary, verified |
| § 20 AGG current wording — [gesetze-im-internet.de](https://www.gesetze-im-internet.de/agg/__20.html) | primary, verified |
| [Unisex-Tarif (Wikipedia DE)](https://de.wikipedia.org/wiki/Unisex-Tarif) | secondary — used for scope and Altverträge treatment |
| [Versicherungsbote, DAV on unisex in life and annuity](https://www.versicherungsbote.de/id/83795/Unisex-Tarife-Rentenversicherung-Lebensversicherung-betriebliche-Altersvorsorge-Deutsche-Aktuarvereinigung/) | secondary reporting a DAV position — source of the *Männeranteil* quotation |
| [AssCompact — minimal effect on BU](https://www.asscompact.de/nachrichten/unisex-mit-minimalen-folgen-f%C3%BCr-bu-aber-mit-gro%C3%9Fen-f%C3%BCr-die-private-altersvorsorge) | secondary — source of *"mäßige Preisveränderungen"* |
| [BMJV AGG-Änderungsgesetz 2026](https://www.bmjv.de/SharedDocs/Gesetzgebungsverfahren/DE/2026_AGGAEndG.html) · [Bundestag first reading](https://www.bundestag.de/dokumente/textarchiv/2026/kw24-de-gleichbehandlungsgesetz-1181892) | primary, for reform status |
| DAV *Aktuar aktuell* Nr. 19, "Unisex-Tarifierung" (aktuar.de) | ⚠ **login-gated, not retrieved** — the profession's own methodological treatment; the natural next source if the blending method needs to be cited directly |

⚠ **The *Männeranteil* and *mäßige Preisveränderungen* quotations are from trade-press reporting of DAV statements, not from a DAV document on file.** They are consistent with the arithmetic in §4.1, which is computed from the repo's own table — but the DAV primary should be retrieved before either is quoted.
