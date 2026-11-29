# Study durations — what each follow-up window can (and cannot) detect

**Purpose.** Follow-up duration is an evidence-quality dimension that is easy to lose when a number is quoted out of context. A study can only observe endpoints that *mature within its window*: a 6-month RCT physically cannot see a 20-year microvascular complication or a mortality signal, no matter how large or well-conducted. This file collects the follow-up duration of the load-bearing studies in the dossier alongside the endpoint class that duration can support. It is the temporal companion to `ratio_reference.md` (which disambiguates *which populations* each ratio compares) and the empirical backing for the mortality-lag argument in `../evidence_brief_mortality.md` §4 (rising CGM uptake cannot yet show in a mortality window it predates by decades).

## The endpoint-latency ladder (why duration is destiny)

Endpoints mature on very different clocks. A study's window must clear the endpoint's latency or a null result reflects the window, not biology:

| Endpoint class | Time to become observable | Shortest study that can see it |
|---|---|---|
| Acute events — severe hypoglycaemia, DKA, hyperosmolar coma | days–months | a 24-week RCT |
| HbA1c / glycaemic surrogates (TIR, GMI) | 8–12 weeks | a 12-week RCT |
| Albuminuria (micro → macro) | 2–8 years | a multi-year cohort / EDIC-length FU |
| Retinopathy, neuropathy (clinical) | 5–20+ years | DCCT/EDIC-length FU |
| Impaired eGFR (<60) | ~10–15 years | ≥15-year FU |
| ESKD / dialysis, all-cause & CV mortality | 15–30+ years | decades of registry / EDIC FU |

**Corollary:** short trials are *designed* to end on HbA1c and acute events; they are silent on complications and mortality **by window, not by verdict**. Reading "no effect on complications" out of a 6–12-month RCT is a category error.

## Duration inventory (load-bearing studies, sorted by follow-up)

| Study | Design | Follow-up window | Endpoint class it can support | Note |
|---|---|---|---|---|
| **De Meulemeester 2024** (Diabetologia, T1D n=808) | Cross-sectional | **2-week CGM snapshot at initiation; no temporal FU** | Association only (prevalence vs TITR) — **no incidence, no causality** | The TITR↔complication ORs are point-in-time correlations, not effects over time |
| **DIAMOND** (Beck 2017 JAMA, T1D MDI) | RCT | **24 weeks** | HbA1c, hypoglycaemia | Acute + surrogate only |
| **GOLD** (Lind 2017 JAMA, T1D MDI) | RCT crossover | **26 weeks / period** | HbA1c, severe hypo (small event counts) | The "SH 1 vs 5 events" is a fragile small-count signal at this window |
| **HypoDE** (Heinemann 2018 Lancet, T1D high-risk MDI) | RCT | **28 weeks** | Biochemical / severe hypoglycaemia | Highest-risk subgroup; acute only |
| **DCLP3 / Control-IQ** (Brown 2019 NEJM, T1D AID) | RCT | **6 months** | TIR, hypoglycaemia | AID efficacy on surrogates; zero-SH is underpowered |
| **IQWiG D12-01 pool** (2015; 15 RCTs, n=1,952, T1D-lead) | RCT meta-review | **≥24-week inclusion min; underlying studies 6–12 months; conclusions explicitly valid only "für einen Zeitraum von 6 bis 12 Monaten"** | HbA1c (**Beleg**, adults) + severe hypo (Anhaltspunkt) jointly | **By design cannot address micro/macro complications or mortality** — the IQWiG evidence stops at the acute/surrogate horizon (see `public_data.md` §Source 5) |
| **Kim 2026** (Diabetologia, Korean NHIS T1D) | Cohort | **median 1.6 y / mean 1.9 ± 0.9 y** | Acute events (DKA, SH) + an *early* mortality signal | Too short for slow GFR decline; the ESKD aHR reflects mostly acute renal decompensation, not slowed long-term nephropathy |
| **Hallström 2022** (Lancet Reg Health Eur, Sweden NDR) | Registry | **windows 2002–04 & 2017–19 (17-year span)** | Mortality trends, AMI/CV rates | Trend, not a fixed-cohort FU; the MRR-rose artefact lives here (§4) |
| **Wei 2025** (Eur Heart J, Sweden NDR adult-onset T1D) | Cohort | **median 10.2 y** | MACE, chronic all-cause & CV mortality | Genuine chronic-pathway window; complement to Kim's short window |
| **Cai 2025** (Diab Obes Metab, Shanghai T2D) | Cohort | **median 10.9 y** | All-cause & CV mortality (T2D) | The T2D-side TITR→mortality counterpart |
| **de Boer 2014** (Lancet D&E, DCCT/EDIC) | RCT + observational FU | **~24 years mean (combined DCCT 1983–93 + EDIC to yr 18)** | Albuminuria, impaired eGFR<60, ESRD | Reaches the eGFR<60 hard endpoint; ESRD still underpowered (10 vs 16 events) |
| **DCCT/EDIC** (2016 mortality report, T1D n=1,441) | RCT + observational FU | **6.5-year trial + 27-year total FU** | Hard micro/macro complications **and** mortality (SMR 0.88 intensive) | The only window long enough to prove the chronic gap can close |

## Implications

- **The CGM causal evidence is temporally lopsided.** Everything with an RCT design (IQWiG pool, DIAMOND, GOLD, HypoDE, DCLP3) sits at ≤6–12 months — so it proves HbA1c + acute-event benefit and *nothing longer*. The complication/mortality benefit rests on **glycaemic-control** long-FU evidence (DCCT/EDIC, de Boer) plus **short-FU CGM** cohorts (Kim), bridged by the assumption that CGM→control→complications. State the bridge; do not imply a long-FU CGM-vs-no-CGM complication RCT exists (it does not — see `cgm_complication_effect_synthesis.md`).
- **Kim's 1.6–1.9 y window is a strength for acute endpoints and a caution for chronic ones.** Its DKA/SH/early-mortality signals are real; its ESKD number is acute-decompensation-weighted, not slowed nephropathy.
- **IQWiG's 6–12-month ceiling is relevant to the 2022 BARMER "kein wesentlicher Zusatznutzen" statement** (see `barmer_2022_cgm_replies.md`) — short windows + surrogate endpoints. The latency argument on this page plus the long-FU DCCT/EDIC anchor addresses it; IQWiG did not show complication reduction, by window.

## Evidence gap: no long-term CGM → hard-endpoint data (mortality / disability), 10 years post-G-BA

**Status (literature sweep, 2026): OPEN, to our knowledge.** Ten years after the G-BA reimbursed rtCGM (2016), we found **no study linking CGM *use* (vs non-use) to a long-term hard endpoint** — all-cause / CV mortality or disability / Berufsunfähigkeit — at ≥3-year follow-up, in T1D or insulin-treated diabetes. The reimbursement created a natural experiment that is only now reaching a window where such a signal could be detected. This is a major evidence gap for any CGM-based underwriting approach and bounds every mortality/BU claim.

**Mortality — three short-window cohorts, none ≥3 y** (2022–2026 literature sweep):

| Study | Population | CGM-vs-non-use all-cause mortality | Follow-up |
|---|---|---|---|
| Kim 2026 (Diabetologia, Korean NHIS) | **T1D** | aHR **0.38** (0.32–0.46) | mean 1.9 ± 0.9 y |
| Reaven 2025 (Diabetes Technol Ther, US VA) | insulin-treated **T2D** *(contrast)* | HR **0.79** (0.73–0.86); CV events 0.84 (0.73–0.96) | 18 months |
| Narasaki 2026 (Diabetes Care 49(7):1285–1293, US VA; PMID 42224118) | diabetes **on dialysis** *(contrast niche)* | HR **0.83** (0.72–0.95) adjusted | ~2.6 y mean |

All three point the same way (protective) across three distinct populations, but all are observational and every one sits under ~3 years, so none can speak to the 15–30-year-latency endpoints that actually drive mortality and BU. The only ~5-year CGM–mortality study (**Okuno 2025, Diabetes Care, VA**, 5-y FU; full memo `okuno_2025_dc_analysis.md`) tests the *wrong contrast* for the exposure gap — CGM-*metrics* (TIR/CV/MG/TAR/GRI) predicting mortality *within* CGM users, the same within-user axis as Kim's GMI/CV signal — but it is the *right* contrast for CRS band calibration (per-metric mortality HRs, beyond-HbA1c, CV independent). *Population qualifiers travel:* Reaven (insulin-T2D) and Narasaki (dialysis) are **contrast** evidence, not T1D anchors — directional signals only, not used in the mortality brief.

**Disability / BU — to our knowledge unstudied.** We found **no study of any length** linking CGM use to occupational disability, Berufsunfähigkeit, Erwerbsminderung, or disability-pension incidence. Work-disability diabetes cohorts do not stratify by CGM; we are not aware of any German DRV / DPV / GKV linkage on CGM → EM-Rente. The BU case is therefore *entirely* inferential (CGM → control → complications → work-incapacity, each link borrowed from a different population).

**What it means + the opportunity.** For underwriting *today*, CGM is a proven glycaemic / acute-safety modifier and prognostic biomarker (IQWiG **Beleg**; Kim acute events; DCCT/EDIC control→complications) — **not** a demonstrated long-term reducer of mortality or BU. A CRS would price the control→outcome chain, not a device→hard-endpoint effect. Closing the gap is what `../research_proposal_cgm_bu_gkv.md` proposes (FDZ Gesundheit + DRV linkage); ten years after 2016, such a study is feasible for the first time.

**Why a second RCT is an unlikely route — the cost argument.** The only trial that established the control→outcome chain *causally* (DCCT/EDIC) is a multi-decade NIH/NIDDK-funded programme, and a CGM-use-vs-non-use RCT powered on 15–30-year hard endpoints would be a comparable undertaking; in the author's judgement this is why registry linkage, not a second DCCT, is the realistic path.
- **The one sourced cost figure**: the modern EDIC grant era (NIH RePORTER, U01 DK094157 + U01 DK094176) totals **≈ $121M across FY2011–2025** — only the recent grant era; EDIC's 1994–2011 contract funding (N01 series) and the DCCT era (1982–1993) have **no dollar amounts in any source we found**.
- **Commonly cited but unsourced — do not present as fact**: the "$150–165M DCCT total" and the "~$1B combined DCCT+EDIC" figures have no NIH/GAO/peer-reviewed origin. The billion-dollar numbers in the literature are *unrelated* — $4B = projected *lifetime treatment* cost of population-wide intensive therapy (JAMA 1996); $2.5B = the portfolio-wide Special Diabetes Program, not DCCT/EDIC. Flag any such figure `[requires verification]`.
- **The usable byproduct** (supports the CRS thesis rather than the gap): intensive glycaemic control was **cost-effective at ~$20,000/QALY (1994$), ≈ $32,000/QALY (2014$)** (DCCT cost-effectiveness analyses; PMC6481926) — well within accepted willingness-to-pay. "Better control is cost-effective, not merely clinically better" is a defensible, sourced claim; the trial's own price tag is not.

## Consumed by

- `../evidence_brief_mortality.md` §4 (mortality-lag note; the "why hasn't rising CGM uptake lowered the MRR" reasoning).
- `iqwig_d12-01_2015_analysis.md` + `barmer_2022_cgm_replies.md` (the IQWiG evidence base and the BARMER statement — the latency argument here is the other half of the reply); `../evidence_brief_mortality.md` §4 and the Fig 1 / Fig 3 captions (why rising CGM uptake has not lowered the population MRR).
- `public_data.md` §Source 5 (IQWiG D12-01 detail).
- `cgm_complication_effect_synthesis.md` (the acute-vs-chronic causal split).

## Cross-links

- Reference-frame companion (numerator/denominator per ratio): `ratio_reference.md`.
- Full IQWiG extraction: `public_data.md` §Source 5.
- Per-study analysis memos: `kim_2026_diabetologia_analysis.md`, `wei_2025_ehj_analysis.md`, `cai_2025_dom_analysis.md`, `de_meulemeester_2024_diabetologia_analysis.md`.
