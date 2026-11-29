# T1D-associated autoimmune comorbidities

**Provenance:** the citable source is the **DDG S3-Leitlinie Typ-1-Diabetes v5 (2023)**, AWMF 057-013, §2.2.1 (full text consulted). Framing: T1D as a systemic autoimmune condition sharing genetic predisposition with, e.g., coeliac disease and autoimmune thyroid disease.

## What the S3 states (verbatim, §2.2.1)

> *„Patienten mit Typ-1-Diabetes haben ein erhöhtes Risiko andere Autoimmunerkrankungen zu entwickeln wie **Autoimmunthyreoiditiden (z. B. Hashimoto-Thyreoiditis), Vitiligo, Morbus Basedow, Zöliakie, Morbus Addison, Multiple Sklerose, sowie chronisch atrophische Gastritis (Parietalzell-AK positiv)**."*

So the associated conditions are: **autoimmune thyroid disease** (Hashimoto; Graves/M. Basedow), **coeliac disease** (Zöliakie), **Morbus Addison** (adrenal), **vitiligo**, **multiple sclerosis**, **chronic atrophic gastritis / pernicious anaemia** (parietal-cell antibodies). The S3 lists them **qualitatively — it does not quantify prevalence.**

## Prevalence (general literature — *estimate*, not from the S3)

Widely-cited T1D ranges (flag as literature-estimate, requires-verification for a German registry figure):
- **Autoimmune thyroid disease** — the commonest, **~15–30 %** of T1D (antibody-positive; overt disease lower).
- **Coeliac disease** — **~5–10 %** of T1D (vs ~1 % general population).
- **Addison / others** — rare (<1–2 %).

## Why this matters for the CRS / underwriting

These are **non-glycaemic comorbidities the CRS does not measure** — the direct BU/mortality analogue of Wei's non-HbA1c risk factors (`../knowledge/actuarial/crs_calibration.md` §4.1 bound #2: a green CRS certifies the *glycaemic* factor at target, **not** co-existing conditions). Concretely:
- They would be handled by **ordinary underwriting** (pre-contractual health assessment), separate from the CRS; autoimmune comorbidity is one such axis.
- Most are plausibly of **modest independent BU/mortality load** when well managed (thyroid disease; coeliac on a gluten-free diet) [unverified; no source retrieved here] — so they would be a screening/decline axis rather than a large relativity driver — but a green CRS-band applicant with active Addison or unstable comorbidity is *not* a standard life on the glycaemic axis alone.
- Reinforces the bound that **a green CRS band says nothing about non-glycaemic conditions**, and any statement that Green approaches standard risk would hold at most conditional on no material non-glycaemic condition — the same structural point as the SES and occupation confounders (`ses_diabetes_analysis.md`, `occupational_class_bu_analysis.md`).

## Cross-links

- `../knowledge/actuarial/crs_calibration.md` §4.1 (bound #2 — CRS moves the glycaemic axis only).
- `wei_2025_ehj_analysis.md` (the non-glycaemic-risk-factor analogue).
- Source: DDG S3-Leitlinie Typ-1-Diabetes v5 (2023), AWMF 057-013, §2.2.1.
