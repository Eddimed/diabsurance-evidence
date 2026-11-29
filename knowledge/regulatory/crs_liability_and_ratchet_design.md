# Liability exposure of a score-based tariff — and the premium-adjustment design that governs it

General design analysis. The dossier's legal-framework sections (`evidence_brief_mortality.md` §7.3, `evidence_brief_reinsurance.md` §5.3) cover **DSGVO Art. 9(2)(a)** consent, **§213 VVG** and **§20(2) AGG**. They do not cover **DSGVO Art. 22** (automated individual decision-making), the **advisory liability of an intermediary** under §§ 60–63 VVG, or the product-design decision that determines whether either bites.

The question behind this file: *in a market with several diabetes tariffs, could a client of a CGM-score-based tariff who drifts into a worse band later claim against someone?*

⚠ **This is structural reasoning by the author, who is a broker and not a lawyer; it is not legal advice and has not been reviewed by counsel.** The claim is that these are the right questions, not that these are the answers. Every section ends in something an insurance lawyer would have to settle — collected in §5.

---

## 1. The claim that does not work: comparison to a competitor's tariff

AGG's *Benachteiligungsverbot* addresses differential treatment **by the same actor on a protected ground**. *"Insurer B's diabetes tariff would have been cheaper for me"* is not discrimination on this reading — if it were, every pricing decision in a competitive market would be actionable.

So the scenario as first posed does not give an AGG claim. **It gives three other things** (§4), which the briefs' legal-framework sections do not cover.

---

## 2. What "worse off" can actually mean — the guaranteed-premium structure bounds it

German Risikoleben and BU are **guaranteed-premium products**: the *Bruttobeitrag* is fixed at inception and the insurer **cannot reprice because the insured's health deteriorated**. Drifting into a worse band therefore **cannot raise the Brutto**.

What it can do is **remove earned discounts**, so the *Zahlbeitrag* rises — €16 to €22, say. Legally the client always owed the Brutto and the discount was a benefit they stopped earning. **Experientially, their premium went up.**

> **That gap between the legal position and the customer's expectation is where misselling claims would live** — and it is a point-of-sale documentation problem, not a pricing problem.

**The Allianz-Diabetikertarif (LD0U) *Beitragssenkungsoption* is bidirectional within a capped corridor, not a ratchet.** Per Allianz's product page (the policy conditions, AVB, were not checked), the premium can rise again on HbA1c worsening, on a maintained HbA1c ≥8%, or on **failure to report**, but *"allein aus den genannten Gründen"* not above the **anfänglicher Zahlbeitrag**. Full mechanism: [`../actuarial/allianz_tarif_ld0u.md`](../actuarial/allianz_tarif_ld0u.md).

Where the cap sits matters legally: a client whose control deteriorates returns to **the premium they contracted at** and never ends up worse off than they agreed to. On this reading LD0U is not a precedent for discount-only pricing; it is an example of a bidirectional mechanism whose downside is bounded by the client's own original bargain.

---

## 3. The design decision — three options, not two

`evidence_brief_mortality.md` §6.1 compares a CGM-based tariff with LD0U on **cadence** — a faster recalibration than LD0U's annual cycle — without stating in which direction, or against what ceiling, the recalibration moves. That matters, and once LD0U is read as above there are three candidate designs:

| | **1. Pure ratchet** | **2. Capped bidirectional** (*LD0U, per product page*) | **3. Uncapped bidirectional** |
|---|---|---|---|
| Mechanism | Discount only; never reverses | Moves both ways beneath a ceiling at the **anfänglicher Zahlbeitrag** | Moves both ways up to the **Bruttobeitrag** |
| Client ever worse than contracted? | No | **No** — the ceiling *is* the contracted premium | **Yes** |
| *Benachteiligung* under §19 AGG? | Arguably none | **Arguably none, on the same reasoning** — the downside is bounded by the client's own bargain | **Yes** → §20(2) S.2 and its actuarial test apply |
| Antiselection on non-reporting | Unprotected | **Handled** — non-reporting is itself an upward trigger | Handled |
| Value to the carrier | Cannot reprice deterioration at all | Can reprice **within the corridor** — recovers the discount, not more | Full repricing |
| Market precedent | none found | **Allianz LD0U** (product page) | none found |

Option 2 appears to be the design in use for the one precedent found, and its cap is placed where the legal argument needs it. It looks like it gets much of both the legal safety of a ratchet and the actuarial usefulness of repricing; this is the author's reading and has not been tested.

### 3.1 What remains genuinely open

The corridor's *width*, not its existence:

- **How much discount is on offer**, since that sets how much can be clawed back. LD0U's ~7.5%/year compounds to a substantial corridor over a 30-year term (per product page).
- **The cadence.** Faster recalibration inside a capped corridor is a real product difference from LD0U and does not obviously worsen the legal position — the ceiling does the protective work, not the frequency.
- **Whether the ceiling should be the *anfänglicher Zahlbeitrag* or something else.** Any ceiling above it re-opens the *Benachteiligung* question; below it, the corridor narrows.
- ⚠ **The ceiling is not a total premium cap.** LD0U's applies *"allein aus den genannten Gründen"* — a reduction in *Überschussbeteiligung* can still push the Zahlbeitrag above it toward the Brutto. Any score-based design inheriting the mechanism inherits this, and a client told *"your premium can never exceed today's"* would be mis-advised.

The residual [A3](../actuarial/hr_to_premium_bridge.md#a3) point survives: even under option 2, lives that deteriorate beyond the corridor's floor stay in the pool at a premium the carrier cannot raise further. **The corridor bounds the selection problem; it does not remove it.**

---

## 4. The three exposures

### 4.1 Beratungshaftung, §§ 60–63 VVG

An intermediary acting as *Versicherungsmakler* is subject to **§ 60 VVG** (advice on an adequate market survey), **§ 61** (advice plus documentation of the reasons) and **§ 63** (damages for breach).

The claim a client would plausibly bring years later is not *"you discriminated against me"*. It is:

> *"You placed me in a score-based product when a plain diabetes tariff would have served me better — and you had a structural interest in the scoring instrument."*

**A dual role is the sharp end.** Where the same party both provides the score and brokers the policy, there is a conflict that needs explicit disclosure and documentation. The defence against a later claim is a contemporaneous *Beratungsdokumentation*; this does not depend on the open evidence questions.

### 4.2 DSGVO Art. 22

A score that determines pricing is, on its face, an **automated individual decision producing legal effects**. Art. 22 prohibits that unless it is contract-necessary, legally authorised, or covered by **explicit consent** — and consent-based processing still requires safeguards: **the right to obtain human intervention, to express a point of view, and to contest the decision**.

⚠ **A score-based design makes this more acute, not less.** *"The insurer receives a score, not raw data"* is the data-minimisation argument — but it also means **the score *is* the decision**. A client in the worst band contesting their score is the textbook Art. 22 fact pattern, and the question *"who reviews the score, and how can it be challenged?"* needs an answer in any such design.

Note this cuts across §3: an Art. 22 challenge is available to a **rejected or downgraded** applicant, so a corridor ceiling shrinks this exposure too — a client returned to their contracted premium has less to contest than one pushed above it.

### 4.2a Consent, and why a cap does double duty

LD0U (per product page) makes **non-reporting an upward trigger**, the obvious answer to applicants who stop submitting data once their values deteriorate. It raises a **DSGVO Art. 7(4)** question — consent is not freely given where a detriment attaches to withholding it — and the cap answers that too: because the penalty for not reporting is *return to the contracted premium* rather than something worse, the client is never placed below their starting position for declining to share data.

⚠ **A CGM-based design inherits the question in a sharper form.** An annual HbA1c value is one number; continuous CGM data is a far more intrusive disclosure, and the argument that consent remains "freely given" is correspondingly harder (§5, question 6).

### 4.3 AGG § 20(2) — engaged only by the bidirectional branch

If a worse band produces materially worse terms, that is a *Benachteiligung*; the ground is **Behinderung** (the AGG concept, not the SGB IX GdB determination); and **§ 20(2) Satz 2 is exclusive for insurance** — *"im Falle des § 19 Abs. 1 Nr. 2 **nur zulässig**, wenn diese auf anerkannten Prinzipien risikoadäquater Kalkulation beruht"*. The softer *sachlicher Grund* test in §20(1) is, on this reading, **not an alternative route** for the same ground.

So the bidirectional design routes straight back into the actuarial evidence. Detail on the §20 structure: [`../actuarial/unisex_tarifierung.md`](../actuarial/unisex_tarifierung.md) §3.

---

## 5. Questions for an insurance lawyer

1. **Is a discount-only instrument a *Benachteiligung* at all** under §19 AGG, if the standard diabetes rate remains available and the score can only improve it? Does §20(1) Nr. 3 (*"besondere Vorteile gewährt und ein Interesse an der Durchsetzung der Gleichbehandlung fehlt"*) bear on this, or is it foreclosed for insurance by §20(2) S.2's *"nur zulässig"*?
2. **Does a score band trigger DSGVO Art. 22**, and if so, what satisfies the human-intervention and contestation safeguards for an algorithmic score in an underwriting context?
3. **What does a Makler's §§ 60–61 VVG duty require** when the recommended product embeds an instrument the Makler provides — and what disclosure and documentation discharges it?
4. **Can a *Zahlbeitrag* that rises because a discount lapsed** found a misselling claim, given the Brutto was guaranteed and disclosed throughout?
5. **Is a bidirectional health-linked premium adjustment sellable at all** in a German RLV/BU contract, or does the guaranteed-premium structure confine it to a lapsing-discount mechanic? LD0U (per product page) suggests the latter and shows the shape — does that generalise, and is the *anfänglicher Zahlbeitrag* the only defensible ceiling?
6. **Art. 7(4) DSGVO** — if failure to supply CGM data triggers an upward adjustment, is the consent still "freely given"? Does a ceiling at the contracted premium suffice, given CGM data is materially more intrusive than an annual HbA1c value?

---

## Cross-links

- [`../actuarial/unisex_tarifierung.md`](../actuarial/unisex_tarifierung.md) §3 — the §20 AGG structure, the (1)/(2) scope split, and the *nur zulässig* exclusivity
- [`../actuarial/allianz_tarif_ld0u.md`](../actuarial/allianz_tarif_ld0u.md) — the *Beitragssenkungsoption* corridor, with the product-page wording
- [`../actuarial/hr_to_premium_bridge.md`](../actuarial/hr_to_premium_bridge.md) [A3](../actuarial/hr_to_premium_bridge.md#a3) — the selection question a bounded corridor limits but does not remove
- `../../evidence_brief_mortality.md` §7.3 and `../../evidence_brief_reinsurance.md` §5.3 — the legal-framework sections this file extends

## Status

| Item | Confidence |
|---|---|
| §§ 60–63 VVG duties and §63 damages liability | statutory wording checked |
| §20(2) S.2 exclusivity for insurance (*"nur zulässig"*) | statutory wording checked; lex-specialis reading supported by commentary, not by case law consulted |
| Guaranteed *Bruttobeitrag* in German RLV/BU | market-standard structure; **not verified against a specific Bedingungswerk** |
| DSGVO Art. 22 applying to a score band | **author's reading, unverified** — no case law or supervisory guidance consulted for underwriting scores |
| Discount-only ⇒ no *Benachteiligung* | **author's reading, unverified** — the §20(1) Nr. 3 limb is normally discussed for group discounts and Sozialtarife, not biomarker-based insurance pricing |
| LD0U corridor mechanism and its ceiling | **per Allianz's product page; AVB not checked** — the policy conditions should be obtained before this is relied on |
| Art. 7(4) consent question | **author's reading, unverified** |
