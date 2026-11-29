# The legal stack for CGM data in underwriting

Which law governs each step from a sensor reading to a rated premium, and where a score-based architecture such as the CRS sits in it. Companion to [`crs_liability_and_ratchet_design.md`](crs_liability_and_ratchet_design.md), which covers the *liability* side (Beratungshaftung, Art. 22, the premium-adjustment design).

**Not legal advice.** The author is a broker, not a lawyer. Statutory wording was checked; the inferences from it are the author's reading and are not verified by counsel. Open questions are collected in §8.

---

## 1. Five interlocking layers

```
DSGVO Art. 9      →  health data: processing prohibited by default
DSGVO Art. 22     →  automated individual decisions
BDSG §22          →  German implementation of the Art. 9 exceptions
VVG §213          →  what health data an insurer may collect, and from whom
AGG §20           →  when risk-based differentiation is lawful
GenDG §18         →  genetic data: prohibited in insurance outright
```

**For an instrument that is a score, Art. 22 is arguably the most exposed layer** — see [`crs_liability_and_ratchet_design.md`](crs_liability_and_ratchet_design.md) §4.2.

---

## 2. Layer 1 — DSGVO Art. 9: CGM data is health data

CGM time-series (glucose readings, TIR, TITR) is unambiguously **health data** under Art. 4(15) — it *"relates to the physical health of a natural person"* — so Art. 9(1) prohibits processing by default. The available exceptions are narrow:

| Art. 9(2) basis | Applicability to underwriting |
|---|---|
| **(a) Explicit consent** | **The only viable route** — informed, specific, voluntary |
| (b) Employment / social protection law | Indirect via §22 BDSG; does not cover private cover |
| (f) Legal claims | Post-claim disputes, not pre-contractual underwriting |
| (h) Health care purposes | Treatment context only |

Consent must be **specific** (not a blanket waiver), **informed**, **voluntary** (refusal must not automatically mean rejection without an alternative) and **revocable**. Combined basis: Art. 9(2)(a) + Art. 6(1)(b) or 6(1)(a).

⚠ **The "voluntary" limb is under pressure from the product design.** Per Allianz's product page (AVB not checked), the Allianz-Diabetikertarif (LD0U) makes **failure to report** an upward premium trigger (`../actuarial/allianz_tarif_ld0u.md`). If a CRS-based tariff did the same, **Art. 7(4)** — consent is not freely given where a detriment attaches to withholding it — becomes live, and CGM data is far more intrusive than one annual HbA1c value. Discussion and the mitigating role of a capped corridor: [`crs_liability_and_ratchet_design.md`](crs_liability_and_ratchet_design.md) §4.2a.

---

## 3. Layer 2 — VVG §213: the insurance-specific provision, and where a score-based architecture sits

§213 VVG (*Erhebung personenbezogener Gesundheitsdaten bei Dritten*) governs collection **from third parties**:

- **Listed sources**: physicians, hospitals, other medical facilities, nursing homes, GKV, professional associations, authorities
- **CGM device manufacturers (Dexcom, Abbott) are not listed** → in the author's reading, an insurer cannot request raw CGM data from a device platform under §213 (not verified against the current statutory list or case law)
- Consent must be **purpose-specific**; the BGH is reported to have held blanket *Schweigepflichtentbindungen* unlawful [citation not on file]
- The insured may require **separate consent per individual collection**

**Architecture point.** In a score-based design, raw data stays with the client and a score-computing intermediary; the client submits a computed score. The insurer would then receive a **self-reported metric**, not third-party-collected data, so on the author's reading the §213 problem would not arise (untested).

---

## 4. Layer 3 — AGG §20: when differentiation is lawful

The correct statement of §20(2) is:

**§20(2) Satz 2** permits differential insurance treatment **only for Religion, Behinderung, Alter and sexuelle Identität**, and only where it *"auf anerkannten Prinzipien risikoadäquater Kalkulation beruht, insbesondere auf einer versicherungsmathematisch ermittelten Risikobewertung unter Heranziehung statistischer Erhebungen"*.

- **`Geschlecht` is not on that list** — removed after ECJ Test-Achats (C-236/09). **The limb a diabetes argument runs on is `Behinderung`**, which survived intact.
- That is the **AGG** disability concept, **not the SGB IX / GdB determination** — the two are distinct legal substrates.
- Full derivation: [`../actuarial/unisex_tarifierung.md`](../actuarial/unisex_tarifierung.md) §3.

**Why this layer matters**: §20(2) is *not a blanket permission*. The insurer must be able to show the actuarial data justifies the differentiation. If a study demonstrates that well-controlled T1D carries materially lower BU incidence, the basis for blanket surcharges weakens.

A claim that well-controlled T1D has *"near-standard BU incidence"* is **not supported** — see `../../evidence_brief_reinsurance.md` §2.3 and the ≈1.64× figure. The defensible statement is **the gradient**: stratification separates a materially lower-incidence group from a higher one, which is enough to make a blanket loading hard to defend without needing parity.

---

## 5. Layer 4 — GenDG §18: genetic data, and one untested edge

The Gendiagnostikgesetz prohibits insurers from **requiring genetic testing** before contract conclusion and from **using results of prior genetic tests** in underwriting.

**CGM data is not genetic data**, so §18 does not apply to CGM-derived metrics.

⚠ **One edge worth knowing, and it is legally untested.** **Autoantibody screening** (GADA, IA-2A, ZnT8A) for pre-symptomatic T1D tests *immune markers*, not the genome — so GenDG probably does not apply, but no ruling exists. This matters more over time than it looks: population screening programmes (Fr1da, GPPAD, EDENT1FI) are producing a cohort of people who **know they will develop T1D before they have it**, and who will at some point apply for cover. **If that status is ever treated as within GenDG, it is unusable in underwriting; if not, it is a disclosable pre-existing risk.** Nobody has tested which.

The stakes scale with how predictive the screening is, and it is highly predictive *(**[requires verification]** — no citation on file; the canonical source is likely Ziegler et al.)*:

| Screening result | Progression risk |
|---|---|
| 1 autoantibody | 10–20% over 10 years |
| **≥2 autoantibodies** | **70–80% over 10 years; ~100% lifetime** |
| Stage 2 (≥2 abs + dysglycaemia) | ~75% within 5 years |

At ~100% lifetime risk for the ≥2-antibody group, a screened-positive applicant is not a probabilistic risk but a near-certain future T1D — which is exactly the case where the GenDG question stops being academic.

---

## 6. Where the CRS architecture sits

| Approach | Legal classification | Basis needed |
|---|---|---|
| Insurer pulls raw CGM from the device platform | **Likely not permitted** under §213 VVG on the author's reading (device firms not a listed source; not verified) | — |
| Client submits raw CGM export to the insurer | Health data transfer; Art. 9 + §213 apply | Explicit consent; complex |
| **An intermediary computes the CRS; the client submits the score** | Arguably a computed index rather than raw health data | Consent-based; DPIA likely required (author's reading) |

**Open question, unresolved:** is the CRS *itself* health data under Art. 9? If the score can be reverse-engineered to infer health status, a regulator will treat it as such. **No German court has ruled on a CGM-derived insurance score.** Conservative position: treat it as health data and design consent accordingly.

### 6.1 Two consent relationships, not one

Frequently conflated, and they have different legal characters:

| | Relationship | What it covers |
|---|---|---|
| **1** | **Client ↔ score-computing intermediary** | Processing raw CGM to compute the CRS. **Its own explicit consent; this is where the DPIA applies.** The insurer never sees raw data |
| **2** | **Client ↔ Insurer** | Submitting the score as a self-reported health metric at application — the same framework as any questionnaire answer |

**Practical gap**: insurer boilerplate refers to *"answers to the health questionnaire"* and does not mention **algorithm-derived metrics from wearable devices**. One additional clause would probably resolve it — a drafting matter.

### 6.2 DPIA

Art. 35 DSGVO requires a Data Protection Impact Assessment where processing involves **special-category data** *and* **large-scale processing or systematic profiling**. On the author's reading a CRS operation would meet both; no DPIA has been carried out. It would have to be completed **before such a system goes into operation**, covering data flows, re-identification / profiling / discrimination risk, technical and organisational measures, and consultation with the BfDI or the competent state DPA if residual high risk remains.

---

## 7. What is permissible today

| Action | Permissible? | Basis |
|---|---|---|
| Asking the applicant for HbA1c in the questionnaire | **Yes** | §§19–22 VVG; applicant self-reports |
| Requesting the last 3 HbA1c results from the GP | **Yes**, with specific consent | §213 VVG + Art. 9(2)(a) |
| Requiring a raw CGM device export | **Contested — no case law** | Explicit consent; §213 gap (device firms unlisted) |
| Using a CGM-derived score submitted by the applicant | **Likely yes** (author's reading) | Art. 9(2)(a) + Art. 6(1)(b); DPIA likely required |
| Using genetic test results | **No** | §18 GenDG |
| Charging more on a diabetes diagnosis | **Yes, if actuarially justified** (author's reading) | §20(2) AGG, *Behinderung* limb |
| Blanket rejection of all T1D without individual assessment | **Legally fragile** | Needs current actuarial data; challengeable on a demonstrated gradient |

---

## 8. Open questions

Collected here and in [`crs_liability_and_ratchet_design.md`](crs_liability_and_ratchet_design.md) §5 so that they could reach counsel as one instruction:

1. **Is the CRS itself health data** under Art. 9? (§6)
2. **Does a CRS band trigger Art. 22**, and what satisfies the human-intervention safeguard? (liability file §4.2)
3. **Art. 7(4)** — if non-reporting triggers an upward adjustment, is consent still freely given? (§2)
4. **Does GenDG reach autoantibody screening status?** Untested, and the screened cohort is growing. (§5)
5. **GDNG** (*Gesundheitsdatennutzungsgesetz*, in force March 2024) expands permitted secondary use of health data for research and innovation. Whether it opens any path for risk assessment under a public-interest or research framing **has not been tested for private underwriting** — monitor.

---

## Cross-links

- [`crs_liability_and_ratchet_design.md`](crs_liability_and_ratchet_design.md) — Art. 22, Beratungshaftung §§60–63 VVG, the premium-adjustment design
- [`../actuarial/unisex_tarifierung.md`](../actuarial/unisex_tarifierung.md) §3 — the §20 AGG structure and what Test-Achats removed
- [`../actuarial/allianz_tarif_ld0u.md`](../actuarial/allianz_tarif_ld0u.md) — the non-reporting trigger that puts Art. 7(4) in play
- `../../evidence_brief_mortality.md` §7.3 and `../../evidence_brief_reinsurance.md` §5.3 — the brief-level summaries this file underlies

## Status

| Claim | Confidence |
|---|---|
| Statutory wording (Art. 9, §213, §20 AGG, §18 GenDG, Art. 35) | **verified** |
| §213 device-manufacturer gap | earlier analysis, **not re-verified against the statute's current list** |
| BGH on blanket *Schweigepflichtentbindungen* | asserted, **no citation on file** |
| CRS-as-computed-index rather than health data | **reasoning; no case law** |
| GenDG not reaching autoantibody status | **reasoning; explicitly untested** |
