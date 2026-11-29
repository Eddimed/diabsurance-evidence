# Lind 2014 (*NEJM*) — glycaemic control and excess mortality in T1D (Swedish NDR)

**Lind M, Svensson AM, Kosiborod M, Gudbjörnsdottir S, Pivodic A, Wedel H, Dahlqvist S, Clements M, Rosengren A.** "Glycemic control and excess mortality in type 1 diabetes." *N Engl J Med* 2014 Nov 20;371(21):1972–82.
DOI [10.1056/NEJMoa1408214](https://doi.org/10.1056/NEJMoa1408214) · PMID 25409370

**Verified against the full text** (consulted, not redistributed). All figures below are read from the paper.

**Chain A.** An empirical anchor for the "price the spread" argument. Two points come from the full text rather than the abstract, and **both qualify the Green-band thesis** (that a well-controlled T1D subgroup sits near population mortality). Read §4 before citing the Hallström anchor.

---

## 1. Design and — critically — the adjustment set

| | |
|---|---|
| Design | Registry cohort, Swedish NDR; entry after 1 Jan 1998, followed to 31 Dec 2011 |
| N | **33,915 T1D / 169,249 controls** — 5 controls per patient, matched on **age, sex, county** |
| Mean age at baseline | 35.8 y (controls 35.7); 45.1% women |
| Mean diabetes duration | **20.4 y** |
| Mean baseline HbA1c | 8.2% (65.8 mmol/mol) |
| Mean follow-up | 8.0 y (controls 8.3) |
| Deaths | T1D 2,701 (8.0%); controls 4,835 (2.9%) |

**Model 3 is the main model** behind every band HR quoted here. It is stratified on the matched age/sex groups and adjusted for:

- time-updated **age**, **sex**, **diabetes duration**
- **education**, **birth in Sweden or elsewhere**
- **history before baseline of**: coronary heart disease, atrial fibrillation, heart failure, acute myocardial infarction, stroke, cancer

**Not** adjusted for renal status — that enters only in the sensitivity models (A–F; model F adds time-updated albuminuria/CKD stage). Proportional-hazards assumption verified by the authors.

So model 3 **does** control for prior cardiovascular history, at baseline, in both arms. That matters in §4.

---

## 2. The complete HbA1c gradient

| HbA1c | mmol/mol | All-cause HR | CV HR |
|---|---|---|---|
| ≤ 6.9% | ≤52 | **2.36** (1.97–2.83) | **2.92** (2.07–4.13) |
| 7.0–7.8% | 53–62 | **2.38** (2.02–2.80) | **3.39** (2.49–4.61) |
| 7.9–8.7% | 63–72 | **3.11** (2.66–3.62) | **4.44** (3.32–5.96) |
| 8.8–9.6% | 73–82 | **3.65** (3.11–4.30) | **5.35** (3.94–7.26) |
| ≥ 9.7% | ≥83 | **8.51** (7.24–10.01) | **10.46** (7.62–14.37) |

Overall: all-cause **3.52** (3.06–4.04); CV **4.60** (3.47–6.10).

**As a continuous variable**: each **+1.0% HbA1c** (10 mmol/mol) →
- all-cause HR **1.30** (1.27–1.34); CV HR **1.26** (1.19–1.32) *(model C)*
- after adjustment for time-updated renal disease: **1.20** (1.16–1.24) and **1.14** (1.07–1.21)

That continuous form is a candidate input for a CRS relativity and is cleaner than the bands.

### The shape

```
2.36 → 2.38 → 3.11 → 3.65 → 8.51
      ▲flat▲    ▲─ shallow ─▲   ▲ jump ▲
```

Flat below 7.8%; only ~1.5× across the whole 6.9→9.6 span; a further **2.3×** above 9.7%. HbA1c discriminates hard at the top of its range and barely at all where insurable applicants sit — while Kim's within-CGM-user variability split moves mortality **1.82×** *inside* a single HbA1c stratum. The biomarker-resolution argument, made from an HbA1c paper.

**Allianz-Diabetikertarif (LD0U) read** (HbA1c bands as described on Allianz's product page; the policy conditions were not checked): White (<7.00) vs Green (7.00–7.99) ≈ Lind's bands 1 and 2, which show the same risk (2.36 vs 2.38). Lind gives no support for separating those two bands and is **silent** on the higher bands, which all sit inside its open-ended ≥9.7% band.

---

## 3. The renal gradient — larger than the HbA1c gradient

Table 3, time-updated renal status, T1D vs controls:

| Renal status | All-cause HR | CV HR |
|---|---|---|
| **Normoalbuminuria** | **2.76** (2.33–3.27) | **3.64** (2.61–5.06) |
| Microalbuminuria | 4.87 (4.00–5.92) | 6.35 (4.41–9.16) |
| Macroalbuminuria | 9.82 (8.11–11.89) | 13.10 (9.19–18.67) |
| **Stage 5 CKD** | **28.09** (22.95–34.39) | **38.98** (26.90–56.47) |

A **10× spread on renal status alone** — wider than the 3.6× spread across the whole HbA1c range. For a CRS this argues that **renal status is a primary rating axis, not a side condition**, and it aligns with Bebu 2023 (eGFR<60 → death HR 3.40) and Kim's ESKD aHR 0.43.

The authors' framing: *"renal disease should be viewed as a mediator"* — HbA1c acts partly *through* kidney damage. But not entirely: *"an increased glycated hemoglobin level remained a powerful risk factor for death after adjustment for renal complications, indicating the presence of a substantial residual risk associated with poor glycemic control."* The 1.30 → 1.20 attenuation quantifies it: roughly a third of the HbA1c effect is renally mediated, two thirds is not.

---

## 4. The Lind ↔ Hallström reconciliation

One might expect that Lind's ≤6.9% band merely contains people with complications, so that removing them would close the gap to Hallström's converged Green band. The full text does not support this simple reading: Lind *does* report the complication-free stratum, and it does **not** converge:

> **Normoalbuminuric T1D: all-cause HR 2.76 (2.33–3.27) vs the general population.**

Renal-complication-free T1D still carries ~2.8× mortality. And Lind flags this explicitly as a contradiction of the prior literature:

> "The results of this study contrast with those of earlier published studies in that the risk of death was greater among patients with type 1 diabetes and normoalbuminuria than among controls, a finding that may be due to our population-based design, which included **more extensive adjustments for risk factors**."

So Lind is a **same-registry counterweight to the Green-band thesis**. That is the most important point in this memo.

### What actually differs between the two papers

*(Canonical copy of this comparison, reachable from the mortality knowledge tier rather than from inside one of the two papers: [`../knowledge/mortality/international_comparators.md`](../knowledge/mortality/international_comparators.md) §"Lind 2014 vs Hallström 2022".)*

| | Lind 2014 (2.76×) | Hallström 2022 (below controls) |
|---|---|---|
| Filter on the T1D group | **normoalbuminuria only** | **no albuminuria AND eGFR ≥60 AND no established CVD** (AMI/HF/stroke/AF in prior 10 y) |
| Comparator | controls, with **baseline comorbidity history adjusted in the model** | **all** controls ≥45 — *unfiltered* |
| Age | all ages (mean 35.8) | **≥45 only** |
| Period | 1998–2011 | converged figure is **2017–19** |
| Statistic | Cox HR, multivariable-adjusted | standardised rates |

Two of these are decisive:

1. **Hallström's filter is strictly stronger.** Normoalbuminuria ≠ cardiorenal-free. Lind's normoalbuminuric patients may still have reduced eGFR and prior CVD. **Consequence for the CRS: "no nephropathy" is not a sufficient Green-band definition — Lind prices that at 2.76×.** The Green gate needs the full cardiorenal-free construction.
2. **Hallström compares a filtered T1D group against an unfiltered control group.** Its 5.55 vs 7.08 sets complication-free T1D against all controls ≥45 *including* those with cardiorenal disease. That is favourable by construction. Lind instead adjusts for comorbidity history on both sides. **The Green-band anchor is therefore more favourable than a like-for-like comparison would be.**

**Reading**: the Hallström anchor should be quoted with its comparator asymmetry stated and paired with Lind's 2.76 as the conservative bound. The honest range for a complication-free T1D life is *somewhere between* "2.76× on an albuminuria-only filter with comorbidity-adjusted controls (1998–2011)" and "at or below population on a full cardiorenal filter vs unfiltered controls (2017–19)". Both are real; neither alone is the answer.

---

## 5. Lind resolves the DCCT/EDIC tension himself

`dcct_edic_2016_diabetescare_analysis.md` records the tension — DCCT/EDIC's intensive arm reached SMR 0.88 while Lind finds residual excess at HbA1c <7% — and notes the DCCT authors' qualification about Lind's short HbA1c-observation window. **Lind concedes precisely that point in his own limitations:**

> "First, the history of glycated hemoglobin levels was not complete for many patients; thus, **we could not conclude that patients who have consistently good glycemic control from the time of diagnosis onward still have an excess risk of death.**"

That is Lind explicitly declining to rule out the DCCT/EDIC result. The tension is not a conflict between the papers — it is a limitation the earlier paper states about itself. This can be cited directly: the 2.36 figure describes people who *currently* have good HbA1c, not people who have *lived* at good HbA1c, and the author says so.

It is also the most direct reply to anyone who quotes 2.36 against the Green-band case.

---

## 6. Two further findings

**The gap did not narrow within the study period.** T1D-vs-control HR 1998–2004 vs 2005–2011: all-cause **3.62 (3.11–4.21) vs 3.45 (2.98–4.00)**, P=0.41 for interaction; CV **4.90 vs 4.38**, P=0.25. No significant improvement across 14 years — so Hallström's later-period decline (9.59 → 7.62 per 1,000 PY), not Lind, carries the trend argument.

**Sex interaction**: women carry higher CV-mortality HRs (P<0.001); no interaction for all-cause (P=0.31). Relevant because German pricing is unisex post-Test-Achats — a unisex CRS relativity averages over a real sex difference on the CV limb.

**Statin/RAAS uptake is not the explanation**: from 2005, T1D patients were 4–5× more likely than controls to receive statins or RAAS inhibitors, so *"the omission of currently recommended cardioprotective treatment cannot explain the remaining excess risk of death."*

---

## 7. Limitations

Authors': (1) incomplete HbA1c history — see §5; (2) T2D not excluded from controls (~4% Swedish prevalence, so the authors judge the effect marginal and in the direction of *under*-stating HRs); (3) further items in the truncated limitations paragraph.

Reviewer's notes: (4) mean age 35.8 with 8 years' follow-up → these HRs describe roughly ages 36–44 and are **not a term-length relativity** for a 20–30-year policy ([`../knowledge/actuarial/hr_to_premium_bridge.md` A1](../knowledge/actuarial/hr_to_premium_bridge.md#a1)); (5) **denominator is the general population, not insured lives** — Family A, so the [A2](../knowledge/actuarial/hr_to_premium_bridge.md#a2) re-basing step applies before any premium statement; (6) pre-CGM era entirely (follow-up ends 2011); (7) observational — the HbA1c strata are not randomised.

---

## 8. Numbers to use

| Use | Number |
|---|---|
| HbA1c gradient, all-cause | 2.36 / 2.38 / 3.11 / 3.65 / **8.51** |
| HbA1c gradient, CV | 2.92 / 3.39 / 4.44 / 5.35 / **10.46** |
| **Continuous, per +1% HbA1c** | all-cause **1.30** (1.27–1.34); CV 1.26 (1.19–1.32); renally adjusted 1.20 / 1.14 |
| **Renal gradient, all-cause** | normo **2.76** / micro 4.87 / macro 9.82 / **CKD-5 28.09** |
| Renal gradient, CV | 3.64 / 6.35 / 13.10 / **38.98** |
| Overall | all-cause 3.52 (3.06–4.04); CV 4.60 (3.47–6.10) |
| **The conservative bound on the Green band** | normoalbuminuric T1D **2.76×**, to be cited alongside Hallström |
| The shape argument | flat <7.8%; ~1.5× over 6.9–9.6; 2.3× further above 9.7% |

**Do not use for**: a term-length relativity; direct application to DAV 2008 T; any claim that good current HbA1c implies no excess risk (Lind's limitation 1 cuts both ways); the Hallström Green-band anchor without stating its comparator asymmetry.
