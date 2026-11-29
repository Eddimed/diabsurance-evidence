# Pratley 2020 (WISDM, *JAMA*) — CGM and severe hypoglycaemia in older adults with T1D

**Pratley RE, Kanapka LG, Rickels MR, … Miller KM; Wireless Innovation for Seniors With Diabetes Mellitus (WISDM) Study Group.** "Effect of Continuous Glucose Monitoring on Hypoglycemia in Older Adults With Type 1 Diabetes: A Randomized Clinical Trial." *JAMA* 2020 Jun 16;323(23):2397–2406.
DOI [10.1001/jama.2020.6928](https://doi.org/10.1001/jama.2020.6928) · PMID 32543682 · **PMCID PMC7298607** · ClinicalTrials.gov NCT03240432

**Verified against the full text** (PMC open-access rendering). The Kordonouri & Kerner 2021 review cites it as ref [21] (see [`kordonouri_2021_internist_analysis.md`](kordonouri_2021_internist_analysis.md) §4a).

**Chain B** (acute mortality pathway). **Why it matters here: this is the only RCT-grade severe-hypoglycaemia evidence in the dossier for the older-adult age band, and it bears directly on how to read the Kim 2026 between-group SH null.**

---

## 1. Design

| | |
|---|---|
| Design | Randomised clinical trial, 1:1, open-label, 22 US endocrinology practices |
| Population | **203 adults aged ≥60 y with T1D** |
| Randomisation | CGM n=103 / standard BGM n=100 |
| Median age | **68 y** (IQR 65–71); range 60–86 |
| Median T1D duration | **36 y** (IQR 25–48); median age at diagnosis 30 y |
| Sex | 52% female |
| Insulin delivery | 53% pump, 47% MDI |
| Baseline HbA1c | mean **7.5%** (SD 0.9); range 5.6–10.8 |
| Follow-up | **6 months** (26 weeks); enrolment Sep 2017 – May 2018 |
| Adherence | 83% used CGM ≥6 days/week at month 6 |

Unlike most prior CGM RCTs, WISDM **deliberately did not exclude** patients with recent severe hypoglycaemia or hypoglycaemia unawareness — the paper makes this a stated rationale, since "most [prior trials] have excluded" them and their results therefore do not generalise to the high-risk older population.

---

## 2. Headline results

### Primary outcome — CGM-measured time <70 mg/dL

| | Baseline | Follow-up | Adjusted difference (95% CI) | P |
|---|---|---|---|---|
| CGM | 5.1% (73 min/d) | **2.7%** (39 min/d) | **−1.9% (−2.8 to −1.1)**, i.e. −27 min/d | **<.001** |
| Standard BGM | 4.7% (68 min/d) | 4.9% (70 min/d) | | |

### Severe hypoglycaemia (Table 3) — the key number

| | CGM | Standard BGM |
|---|---|---|
| Participants with ≥1 event | **1 / 103** | **10 / 100** |
| Person-years | 51.5 | 49.1 |
| **Incidence rate / 100 person-years** | **1.9** | **22.4** |
| Difference, CGM − BGM (95% CI) | **−20.4 (−34.6 to −6.3)** | |
| **P** | **.02** | |

Stratified:

| Stratum | CGM | Standard BGM |
|---|---|---|
| Insulin pump users | 1/56 → 3.5 /100 py | 4/49 → 16.6 /100 py |
| Injection (MDI) users | 0/45 → **0.0** /100 py | 5/48 → 25.5 /100 py |

**Severity:** 5 of the 10 BGM-arm participants with an event had one involving **seizure or loss of consciousness**. None in the single CGM-arm event.

### Other outcomes

- HbA1c 7.6 → 7.2% (CGM) vs 7.5 → 7.4% (BGM); adjusted difference **−0.3% (−0.4 to −0.1)**, P<.001
- TIR 70–180: adjusted **+8.8 pp (6.0 to 11.5)**, P<.001
- Time <54 mg/dL: **−1.0 pp (−1.4 to −0.5)**; time <60: **−1.4 pp (−2.0 to −0.8)**; both P<.001
- Hypoglycaemia events/week: **−0.9 (−1.3 to −0.5)**, P<.001
- Effect present **both daytime and overnight**, and in both pump and MDI users
- **Larger treatment effect in those with more baseline hypoglycaemia and higher glycaemic variability** — a dose-response on the underwriting-relevant axis
- Consistent across age 60–86, baseline HbA1c 5.6–10.8%, with and without cognitive impairment, and at all education levels

---

## 3. Two notes on secondary reporting

**(a) The Kordonouri review states "22,2", the paper says 22.4.** Minor, but cite 22.4 from Table 3.

**(b) The review's framing — *"Die Inzidenz schwerer Hypoglykämien sank von 22,2 auf 1,9 pro 100 Patientenjahre"* — is misleading.** "Sank von … auf …" reads as a within-group before/after decline. It is not. **22.4 and 1.9 are the two randomised arms at 6 months**: BGM arm 22.4, CGM arm 1.9. Never present this as a temporal drop.

---

## 4. Bearing on Kim 2026's SH null

Kim 2026 reports between-group SH aHR 0.92 (full population) and **1.03 (age-matched, 47–90 y, mean 59.4)** — both n.s. — while its own within-user pre/post analysis shows −61.5%. [`acute_mortality.md`](../knowledge/mortality/acute_mortality.md) §"Note on the n.s. between-group SH signal" attributes the null to **confounding by indication with unadjusted baseline SH history** (a hypothesis, not tested in Kim). WISDM addresses that mechanism in the same age band.

| | Kim 2026 (between-group) | **WISDM** |
|---|---|---|
| Design | Observational claims cohort | **Randomised** |
| Age | 47–90 y, mean 59.4 (age-matched stratum) | ≥60 y, median 68 |
| Baseline SH-history imbalance | CGM users **10.2% vs 7.6%** (1.34× more hypo-prone) | CGM arm **19% vs 10%** (1.9× more hypo-prone) |
| Source of the imbalance | **Indication** — CGM is prescribed *for* hypoglycaemia | **Chance** — randomised |
| Adjusted for prior SH history? | **No**, as we read the paper (used in descriptive matching only, not carried into the Cox model) | **Yes** — Poisson model explicitly adjusted for an event in the prior 12 months |
| SH result | aHR 1.03, n.s. | **−20.4 /100 py, P=.02** |

The authors' own limitation #5: *"by chance, the CGM group had a higher frequency of severe hypoglycemia events in the year prior to the study than the standard BGM group; **adjusting for this factor did not alter the result**."*

So: an even **larger** baseline hypo-proneness imbalance than Kim's, in an older cohort, over a shorter window — and once it is adjusted for, a large significant SH reduction appears. This is consistent with Kim's between-group SH null being an artefact of unadjusted baseline imbalance rather than an absence of effect, but it does not prove it: the two studies differ in design, endpoint construct and population.

### Endpoint-construct caveat (do not skip)

WISDM's SH definition is the **protocol/RCT construct**: *"an event that required the assistance of another person to administer carbohydrate, glucagon, or other resuscitative actions because of altered consciousness."* This includes events resolved at home and never seen by a payer. Kim 2026's SH is **KCD-coded hospital/ED claims** — the narrower, claim-generating subset, and the endpoint with better construct validity for insurance.

So WISDM does not measure the same thing Kim measures. What it establishes is **the direction and the mechanism** (adjust for baseline hypo-proneness → effect appears), not a claims-rate magnitude transferable to a German book. The 5/10 BGM events involving seizure or loss of consciousness are the subset that would plausibly generate claims — but n=5 carries no precision.

---

## 5. Honesty flags

1. **SH was a safety/adverse-event outcome, not one of the 31 prespecified secondary efficacy endpoints.** Those 31 were false-discovery-rate controlled (Benjamini-Hochberg); the SH comparison sits outside that correction. P=.02 is uncorrected. It *is* nonetheless a proper prespecified-model analysis — Poisson regression, events as outcome, follow-up years as offset, adjusted for prior-12-month SH, bootstrap CIs — not a raw tally.
2. **Very small event counts**: 1 vs 10 participants. The bootstrap CI (−34.6 to −6.3) is correspondingly wide.
3. **The trial's own headline is modest.** Its stated conclusion — *"a small but statistically significant improvement in hypoglycemia over 6 months"* — refers to the **primary** endpoint (−1.9 pp time <70 mg/dL). The SH result is far more dramatic than that framing suggests. The SH result should be quoted together with the primary-endpoint framing.
4. **6 months.** No hard-endpoint follow-up. Sits squarely inside the verified-open "no long-term CGM → hard-endpoint data" gap in `study_durations.md`.
5. **Fracture signal runs the wrong way**: 5/103 (CGM) vs 1/100 (BGM), 13.6 vs 2.0 /100 py, **P=.08** — not significant, but numerically adverse and should be reported alongside the benefit. Falls 4 vs 3 (P=.36). DKA 1 vs 0. Hospitalisations 3 vs 2. ED visits 6 vs 8.
6. **Selected cohort**: high socioeconomic status, specialist diabetes care, good baseline control (HbA1c 7.5%), modest baseline biochemical hypoglycaemia. The authors flag this first among limitations.
7. **Older CGM generation** without predictive low-glucose suspend; the authors expect newer devices and PLGS/AID to do better. Newer devices may do better, so the older device generation may understate current effects (the same device-mix caveat applies to Kim 2026); this is not demonstrated.
8. **US cohort**, not German. No DPV/German equivalent exists in this age band.

---

## 6. Scope fit

- **Population**: age ≥60, T1D duration median 36 y. This is **not** the typical new-BU-applicant profile (25–45). It is a plausible match for older Risikoleben ages and, importantly, for the age stratum Kim's conservative age-matched estimate covers.
- **Chain B**: severe hypoglycaemia → seizure/LOC → falls, arrhythmia, dead-in-bed. WISDM does not measure mortality, so it supports the mechanism limb of Chain B, not the endpoint limb.
- **CRS relevance**: the finding that treatment effect is **larger where baseline hypoglycaemia and glycaemic variability are higher** is a within-CGM-user gradient claim of the same family as Kim's GMI/CV stratification (mortality aHR 1.82), and is consistent with using CV as a CRS input. Cross-reference `cgm_metric_correlations.md` before co-loading CV with GRI.
- **Not** licensed for: any claim about German claims rates, about under-60s, or about mortality.

---

## 7. Numbers to use

| Use | Number | Source |
|---|---|---|
| RCT SH rate, older T1D adults, CGM vs BGM | **1.9 vs 22.4 / 100 py**; difference −20.4 (−34.6 to −6.3), P=.02 | Table 3 |
| Severity | 5 of 10 BGM events involved seizure or LOC; 0 of 1 CGM | Table 3 note b |
| Primary endpoint (what the trial claims) | Time <70 mg/dL −1.9 pp (−2.8 to −1.1), P<.001 | Table 2 |
| TIR | +8.8 pp (6.0 to 11.5) | Table 2 |
| HbA1c | −0.3 pp (−0.4 to −0.1) | Table 2 |
| Counter-signal | Fractures 13.6 vs 2.0 /100 py, P=.08 | Table 3 |

**Suggested one-paragraph form for the brief:**

> In the randomised WISDM trial (Pratley et al., *JAMA* 2020; n=203 T1D adults aged ≥60, median age 68, median duration 36 y), 6 months of CGM versus standard blood-glucose monitoring reduced severe-hypoglycaemia incidence from **22.4 to 1.9 events per 100 person-years** (difference −20.4, 95% CI −34.6 to −6.3; P=.02), with 5 of the 10 events in the control arm involving seizure or loss of consciousness versus none in the CGM arm. The CGM arm was, by chance, the more hypoglycaemia-prone group at baseline (19% vs 10% with an event in the prior 12 months); the Poisson model adjusted for this and the result was unchanged. Severe hypoglycaemia was a safety outcome rather than one of the 31 false-discovery-rate-controlled secondary endpoints, and the trial's own primary endpoint — time below 70 mg/dL — moved by a more modest −1.9 percentage points.
