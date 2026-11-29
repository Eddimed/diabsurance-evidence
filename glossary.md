# Glossary of Abbreviations

Cross-reference for `evidence_brief_reinsurance.md`, `evidence_brief_mortality.md`, `research_proposal_cgm_bu_gkv.md`, and `evidence/*.md`. Grouped by domain.

---

## Diabetes — clinical, biomarkers, devices

| Abbr. | Expansion | Note |
|---|---|---|
| AID | Automated Insulin Delivery | Closed-loop CGM + pump systems (e.g., Control-IQ, 780G, CamAPS FX, Omnipod 5) |
| AMI | Acute Myocardial Infarction | Heart attack (dt. akuter Myokardinfarkt / Herzinfarkt); ICD I21. Used in Hallström 2022 CV-rate rows |
| BGSM | Blutglukose-Selbstmessung | German term for SMBG |
| CGM | Continuous Glucose Monitoring | Real-time interstitial glucose sensor |
| CSII | Continuous Subcutaneous Insulin Infusion | Insulin pump therapy |
| CSME | Clinically Significant Macular Edema | Diabetic eye complication (retinal thickening at/near the macula); a Bebu 2023 outcome (Fig 14) |
| CV | Coefficient of Variation | Glycemic variability metric (SD/mean glucose); >36% = unstable |
| CVA | Cerebrovascular Accident | Stroke |
| CVD | Cardiovascular Disease | |
| DIB | Dead in Bed (syndrome) | Unexplained nocturnal death in young T1D, hypothesized nocturnal-hypo arrhythmia mechanism |
| DIY-AID | Do-It-Yourself Automated Insulin Delivery | User-built closed-loop systems |
| DKA | Diabetic Ketoacidosis | Acute hyperglycemic emergency, mortality risk |
| DKD | Diabetic Kidney Disease | |
| DM | Diabetes Mellitus | |
| DPN | Diabetic Peripheral Neuropathy | |
| eGFR | estimated Glomerular Filtration Rate | Kidney-function measure (ml/min/1.73m²); <60 = impaired, <15 = ESKD |
| ESKD | End-Stage Kidney Disease | Terminal DKD requiring dialysis or transplant (eGFR <15, stage G5); synonym for ESRD |
| ESRD | End-Stage Renal Disease | Older term for ESKD; used interchangeably |
| GADA | Glutamic Acid Decarboxylase Antibody | T1D autoantibody |
| GMI | Glucose Management Indicator | CGM-derived estimated HbA1c |
| HbA1c | Glycated Hemoglobin | 3-month average glucose marker |
| HCL | Hybrid Closed-Loop | Predecessor architecture to advanced AID |
| HVS | HbA1c Variability Score | Visit-to-visit HbA1c variability metric |
| IA-2A | Insulinoma-Associated Antigen-2 Antibody | T1D autoantibody |
| ICT | Intensified Conventional Therapy (Intensivierte Insulintherapie) | MDI-style multi-injection regimen |
| MAGE | Mean Amplitude of Glycemic Excursions | Glycemic variability metric |
| MDI | Multiple Daily Injections | Pen-based insulin therapy |
| PDR | Proliferative Diabetic Retinopathy | Advanced retinopathy with neovascularisation; a Bebu 2023 outcome (Fig 14) |
| QT | QT interval (ECG) | Time between the start of the Q wave and the end of the T wave in the heart's electrical cycle. Prolongation linked to nocturnal-hypo arrhythmia |
| rtCGM | Real-Time CGM | Distinguishes from intermittently-scanned (isCGM) |
| SAP | Sensor-Augmented Pump | Pump + CGM, no automation |
| SD | Standard Deviation | Used for glucose SD and HbA1c variability SD |
| SH | Severe Hypoglycemia | Episode requiring third-party assistance |
| SMBG | Self-Monitoring of Blood Glucose | Fingerstick testing |
| T1D | Type 1 Diabetes | |
| T2D | Type 2 Diabetes | |
| TAR | Time Above Range | % time >180 mg/dL |
| TBR | Time Below Range | % time <70 mg/dL (TBR <54 = "very low") |
| TIR | Time in Range | % time 70–180 mg/dL; ATTD target ≥70% |
| TITR | Time in Tight Range | % time 70–140 mg/dL |
| 1,5-AG | 1,5-Anhydroglucitol | Short-term hyperglycemia marker |

---

## Epidemiology, statistics, study designs

| Abbr. | Expansion | Note |
|---|---|---|
| ADL | Activities of Daily Living | Disability outcome measure |
| aHR | adjusted Hazard Ratio | HR from a model controlling for stated covariates; which covariates differs per study and changes what the number means (Kim 2026 aHR 0.38 vs age-matched 0.44). Always cite the adjustment set — see `evidence/ratio_reference.md` |
| ASR | Age-Standardised Rate | Mortality/morbidity comparison across populations |
| BMI | Body Mass Index | |
| CI | Confidence Interval | Usually 95% CI |
| Cox PH | Cox Proportional Hazards (model) | Semiparametric survival regression; source of most HR/aHR estimates (e.g. Bebu 2023 Table 3, Fig 14) |
| DALY | Disability-Adjusted Life Years | Burden of disease metric |
| Folgeerkrankung | diabetes **complication** (sequela) | *Caused by* the diabetes — retinopathy, nephropathy, neuropathy, CVD. **Glycaemically driven, with randomised DCCT/EDIC evidence.** ⚠ Not interchangeable with *Komorbidität* — see the note below this table |
| GLM | Generalized Linear Model | Regression framework (e.g. Poisson/logistic) for incidence/mortality; the DAV Best-Estimate Fachgrundsatz endorses it for regressing extra risk variables onto a base-form table with model-derived CIs — the actuarial machinery for a CRS modifier (see `knowledge/actuarial/dav_best_estimate_lv.md`) |
| HR | Hazard Ratio | Survival analysis effect measure |
| ICD | International Classification of Diseases | E10 = T1D, E11 = T2D, E10–E14 = all diabetes |
| ICER | Incremental Cost-Effectiveness Ratio | Cost per QALY gained |
| IRR | Incidence Rate Ratio | |
| Komorbidität | **co-occurring** condition | Present alongside the diabetes, not necessarily caused by it — in Ervasti 2016: depression, other psychiatric, CVD, hypertension, musculoskeletal. **Largely *not* glycaemically driven.** ⚠ See the note below this table |
| LE | Life Expectancy | |
| MRR | Mortality Rate Ratio | Often age-adjusted |
| n.s. | not (statistically) significant | Effect estimate whose CI includes the null (1.0 for HR/OR/RR, 0 for differences) at the stated α, usually P ≥ 0.05. "Becomes n.s. after adjustment" means the association no longer clears that bar once covariates are added — *not* that the effect is zero (see De Meulemeester 2024: nephropathy OR 0.899 and DPN 0.915 after HbA1c adjustment). Also written **NS** |
| OR | Odds Ratio | |
| PALY | Productivity-Adjusted Life Years | Used in DDG Gesundheitsbericht |
| QALY | Quality-Adjusted Life Year | |
| RCT | Randomized Controlled Trial | |
| RR | Risk Ratio (or Relative Risk) | |
| SMR | Standardised Mortality Ratio | Observed/expected deaths vs reference population |
| YLD | Years Lived with Disability | DALY component |
| YLL | Years of Life Lost | DALY component |

*Which numerator/denominator population each HR / aHR / MRR / SMR / OR actually compares (per study) — see `evidence/ratio_reference.md`.*

### ⚠ *Folgeerkrankung* vs *Komorbidität* — the distinction that carries the CRS argument

**These are not synonyms, and treating them as such overstates what a glycaemic instrument can achieve.**

A **Folgeerkrankung** is *caused by* the diabetes: retinopathy, nephropathy, neuropathy, cardiovascular disease. Glycaemic control demonstrably reduces them, and DCCT/EDIC supplies **randomised-allocation** evidence for it.

A **Komorbidität** merely *co-occurs*. In Ervasti 2016 — the dossier's anchor for the disability-pension gradient — the comorbidities are **depression, other psychiatric, CVD, hypertension and musculoskeletal disease**, and the study has **no glycaemic data at all**. Its Model-3 hazard ratios put the two psychiatric conditions **above diabetes itself** (depression 2.93, other mental 2.04), while CVD — the one with randomised glycaemic evidence behind it — is the **smallest** at 1.35. Diabetes is not even an independent driver of *mental-disorder* disability pension once mental comorbidity is controlled (1.17, n.s.).

#### ⚠ This is *not* simply "causation vs correlation"

That reading treats the two as ends of one axis and mutually exclusive. **They are not.** They answer different questions, and one condition can be both:

| | Question it answers |
|---|---|
| **Folgeerkrankung** | *Where did it come from?* — a claim about **aetiology** |
| **Komorbidität** | *Is it also present?* — a descriptive category, **agnostic about origin** |

*Komorbidität* is not a claim that the association is non-causal. It makes no aetiological claim at all: the condition may be caused by the diabetes, may share a common cause, or may be unrelated.

**Ervasti demonstrates the overlap inside a single paper.** CVD is one of his **comorbidity covariates** (DP hazard 1.35) *and* circulatory disease is the cause-specific outcome where diabetes' **independent** effect is strongest (**3.30**). Same condition, two roles, one study.

#### The property the CRS actually needs is a third one

Neither category is the operative test. What the argument turns on is **modifiability**:

> **Does improving glycaemic control reduce it?**

That does not map cleanly onto either term. Something can be **caused by diabetes yet not now modifiable** (established late-stage retinopathy does not reverse because TIR improves); something can be **not caused by diabetes yet plausibly modifiable** (depression, partly — via treatment burden and fear of hypoglycaemia; directionally favourable, quantitatively unestablished, see `knowledge/invalidity/bu_ursachen/psychisch.md`). And DCCT/EDIC evidences **modifiability specifically** — randomised intensive control reduced *incidence* — which is a claim about the lever, not about origin.

**Rule of thumb — ask about the lever, not the origin.** *"Does better control reduce it, and what shows that?"* is the question the argument needs. A *Komorbidität* label does not carry the causal properties of *Folgeerkrankung*: co-presence does not imply the condition is caused by diabetes, and therefore not that it is glycaemically modifiable. If the answer is DCCT/EDIC, the claim is safe. If the source is a comorbidity-stratified registry with **no HbA1c** (e.g. Ervasti 2016: circulatory 3.30 and musculoskeletal 1.37 in the cause-specific model, against mental 1.17 n.s.), the glycaemic lever reaches only part of what that source measures, however the conditions in it are labelled. The bucket-by-bucket bound is in `knowledge/invalidity/crosswalk/` and `evidence_brief_reinsurance.md` §2.3.

---

## Studies, trials, registries

| Abbr. | Expansion | Note |
|---|---|---|
| ACCORD | Action to Control Cardiovascular Risk in Diabetes | T2D trial |
| ATTD | Advanced Technologies & Treatments for Diabetes | Annual conference + consensus statements |
| BURDEN 2020 | German national burden of disease study | RKI-led |
| CamAPS FX | Cambridge AID system | RCTs and real-world cohorts |
| CREDENCE | Canagliflozin and Renal Events in Diabetes | T2D trial |
| DCCT | Diabetes Control and Complications Trial | Landmark T1D trial 1983–93 |
| DCCT/EDIC | DCCT + Epidemiology of Diabetes Interventions and Complications | DCCT cohort long-term follow-up |
| DCLP3 | Diabetes Closed-Loop Project 3 (Control-IQ trial) | Brown et al., NEJM 2019 |
| DIAMOND | (CGM trial in T1D and T2D) | Beck/Wan et al., 2017–2018 |
| DPV | Diabetes-Patienten-Verlaufsdokumentation | German/Austrian T1D/T2D register, Ulm (ZIBMT / Universität Ulm — https://buster.zibmt.uni-ulm.de/projekte/DPV/). Predominantly paediatric: the van den Boom 2019 cohort has median age 17.9 y and ~25% adult coverage, so DPV-derived figures need the population qualifier |
| EDIC | Epidemiology of Diabetes Interventions and Complications | DCCT follow-up |
| GOLD | (CGM trial in MDI-treated T1D) | Lind et al., JAMA 2017 |
| GPPAD | Global Platform for the Prevention of Autoimmune Diabetes | T1D screening study |
| NDR | Nationella Diabetesregistret (Swedish National Diabetes Register) | Source of Lind 2014, Rawshani 2017 |
| NHANES | National Health and Nutrition Examination Survey (US) | |
| SDRN | Scottish Diabetes Research Network | Livingstone 2015 source |

---

## Insurance, actuarial, products

| Abbr. | Expansion | Note |
|---|---|---|
| AOV | Arbeidsongeschiktheidsverzekering | Dutch occupational disability insurance |
| BU | Berufsunfähigkeitsversicherung | German occupational disability insurance |
| CRS | CGM Risk Score | Composite score of CGM-derived metrics (TIR, TBR, CV, …) proposed in this dossier |
| DAV | Deutsche Aktuarvereinigung | German actuarial association |
| EM-Rente | Erwerbsminderungsrente | Statutory disability pension (DRV) |
| GDV | Gesamtverband der Deutschen Versicherungswirtschaft | German Insurance Association |
| HMV | Hilfsmittelverzeichnis | GKV-SV catalog of reimbursable aids/devices |
| HTA | Health Technology Assessment | |
| Invalidität | (aktuariell-versicherungsrechtlicher Oberbegriff) | Drei juristisch getrennte Substrate im deutschen Rechtsraum, **nicht austauschbar**: **GdB** (SGB IX, Versorgungsamt, ≥ 50 = schwerbehindert); **BU** (VVG / ALB-BU, Versicherer + medizinischer Gutachter, ≥ 50 % beruflich unfähig); **EM-Rente** (SGB VI, DRV, < 3 h / 3–6 h Restleistungsvermögen). In DAV-2021-I-Aktuarik meint "Invalidisierung" spezifisch den BU-Versicherungsfall. |
| Invalidisierungswahrscheinlichkeit | (DAV-2021-I-Komponente) | Jahres-Wahrscheinlichkeit, im BU-Sinne zu invalidisieren (eine Ausscheideordnung). Die DAV 2021 I modelliert vier Ausscheideordnungen: **Inzidenzen** (Invalidisierungswahrscheinlichkeiten), Aktivensterblichkeit, Reaktivierung, Invalidensterblichkeit. Siehe `knowledge/actuarial/dav_bu_tables.md` |
| IP | Income Protection | UK equivalent of BU (broader scope) |
| Morbidität | (epidemiologisch-aktuarialer Oberbegriff) | Krankheitshäufigkeit in einer Population: **Inzidenz** (Neu-Erkrankungsrate pro Personenjahr) und **Prävalenz** (Bestand der zu einem Zeitpunkt Erkrankten). Direkter Underwriting-Input in PKV-Aktuarik; in BU/Risikoleben **indirekt** über den Pfad *Morbidität → Komplikation → BU-Inzidenz oder Mortalität*. Abgrenzung zu Mortalität (Sterbefall-Rate vs. Erkrankungs-Rate) |
| O/E | Observed / Expected (Ist/Erwartet) | Actual deaths or claims in a portfolio ÷ the number the **pricing basis** predicts (RLV: DAV 2008 T; BU: DAV 2021 I). O/E 1.80 = the group died at 1.8× the table. **Not interchangeable with SMR**: same arithmetic, but SMR's denominator is a reference *population* life table while O/E's is the *insured-lives* basis — the gap between them is the unquantified re-basing factor in `knowledge/actuarial/hr_to_premium_bridge.md` §2 (assumption [A2](knowledge/actuarial/hr_to_premium_bridge.md#a2)). A CRS relativity is formally an O/E factor: the DAV Best-Estimate Hinweis sanctions "observed/expected factors against DAV 2008 T / DAV 2004 R, pauschal oder abgestuft" by 10-year age band (`knowledge/actuarial/dav_best_estimate_lv.md` §3.2.1) |
| Risikoleben | Risikolebensversicherung | German term life insurance |
| RGA | Reinsurance Group of America | |
| SCOR | (French reinsurer) | Reported reinsurer of myLife Diabetes-BU (per public product material; not verified here) |
| Sicherheitszuschlag | (Schwankungs- + Irrtumszuschlag) | Explizite Marge auf der Tafel 2. Ordnung zur Herleitung der Tafel 1. Ordnung. DAV 2008 T: 7,4 % Schwankung + 10 % Irrtum (bzw. +15 % Pandemie) = gesamt **18 %** oder **34 %**, alters-/geschlechtsunabhängig. Siehe `knowledge/actuarial/dav_mortality_tables.md` §"Derivation chain" |
| Tafel 1. Ordnung | Sterbetafel 1. Ordnung | DAV-Tafel = 2. Ordnung + explizite Sicherheitszuschläge; HGB-Reservierung + Prämienkalkulation. Siehe `knowledge/actuarial/dav_mortality_tables.md` §"Derivation chain" |
| Tafel 2. Ordnung | Sterbetafel 2. Ordnung | DAV-publizierte best-estimate-*leaning* Pivot-Tafel mit impliziten Margen aus Glättung/Extrapolation/Spätschadenkorrektur; Ausgangspunkt für 1. Ordnung **und** Solvency-II-Best-Estimate. Siehe `knowledge/actuarial/dav_mortality_tables.md` §"Derivation chain" |
| WIA | Wet werk en inkomen naar arbeidsvermogen | Dutch state disability scheme |
| ZZP | Zelfstandige Zonder Personeel | Dutch self-employed (no staff); reported plan for a mandatory AOV for the self-employed, according to recent reports not before 2030 `[unverified]` |

---

## German law, regulators, statutory bodies

| Abbr. | Expansion | Note |
|---|---|---|
| §213 VVG | §213 Versicherungsvertragsgesetz | Insurer's right to obtain health data from listed sources |
| §20(2) AGG | §20 Absatz 2 Allgemeines Gleichbehandlungsgesetz | Permits differential pricing on actuarial grounds |
| §303a–f SGB V | Paragraphs 303a–f Sozialgesetzbuch V | FDZ Gesundheit legal basis |
| §33 SGB V | §33 SGB V | Hilfsmittel reimbursement |
| §18 GenDG | §18 Gendiagnostikgesetz | Restricts insurer use of genetic data |
| AGG | Allgemeines Gleichbehandlungsgesetz | German Equal Treatment Act |
| BDSG | Bundesdatenschutzgesetz | German Federal Data Protection Act |
| BfArM | Bundesinstitut für Arzneimittel und Medizinprodukte | Hosts FDZ Gesundheit |
| BGH | Bundesgerichtshof | Federal Court of Justice |
| BMBF | Bundesministerium für Bildung und Forschung | Federal Ministry of Education and Research |
| DMP | Disease-Management-Programm | Statutory chronic-disease care program |
| DPA | Data Protection Authority (generic) | |
| DPIA | Data Protection Impact Assessment (DSGVO Art. 35) | |
| DRV | Deutsche Rentenversicherung | German statutory pension insurance |
| DSGVO | Datenschutz-Grundverordnung | German term for GDPR |
| FDZ | Forschungsdatenzentrum (Gesundheit) | Federal health research data center, BfArM-hosted |
| FDZ-RV | Forschungsdatenzentrum der Rentenversicherung | DRV research data center |
| G-BA | Gemeinsamer Bundesausschuss | Federal Joint Committee (HTA decisions) |
| GDNG | Gesundheitsdatennutzungsgesetz | Health Data Use Act (2024) |
| GDPR | General Data Protection Regulation | EU; same as DSGVO |
| GenDG | Gendiagnostikgesetz | Genetic Diagnostics Act |
| GKV | Gesetzliche Krankenversicherung | German statutory health insurance |
| GKV-SV | GKV-Spitzenverband | National association of statutory health insurers |
| GRV | Gesetzliche Rentenversicherung | Statutory pension insurance (= DRV) |
| IQWiG | Institut für Qualität und Wirtschaftlichkeit im Gesundheitswesen | German HTA institute |
| MVV-RL | Methoden-Vertragsärztliche-Versorgung-Richtlinie | G-BA directive on outpatient methods |
| NICE | National Institute for Health and Care Excellence | UK HTA equivalent |
| RKI | Robert Koch-Institut | German federal public health institute |
| SHI | Statutory Health Insurance | English equivalent of GKV |
| VVG | Versicherungsvertragsgesetz | German Insurance Contract Act |

---

## Statutory health insurers (Germany)

| Abbr. | Expansion |
|---|---|
| AOK | Allgemeine Ortskrankenkasse |
| Barmer | (largest Ersatzkasse) |
| DAK | Deutsche Angestellten-Krankenkasse |
| TK | Techniker Krankenkasse |

---

## Professional societies, associations

| Abbr. | Expansion | Note |
|---|---|---|
| ADA | American Diabetes Association | |
| AGDT | Arbeitsgemeinschaft Diabetes & Technologie | |
| AGPD | Arbeitsgemeinschaft für Pädiatrische Diabetologie | Now DGPAED |
| ASTIN | Actuarial Studies in Non-life Insurance | IAA section |
| DDG | Deutsche Diabetes Gesellschaft | |
| DGPAED | Deutsche Gesellschaft für Pädiatrische Endokrinologie und Diabetologie | Successor to AGPD; declared AID standard of care 2025 |
| EASD | European Association for the Study of Diabetes | |
| EDENT1FI | European screening initiative for early-stage T1D | |
| IDF | International Diabetes Federation | |

---

## Journals and reference codes

| Abbr. | Expansion | Note |
|---|---|---|
| Diabetologia | Springer journal | Often paywalled |
| JAMA | Journal of the American Medical Association | |
| MMWR | Morbidity and Mortality Weekly Report (CDC) | |
| NEJM | New England Journal of Medicine | |
| PMC | PubMed Central | Open-access full text |
| Beschluss 2623 | G-BA rtCGM coverage decision (16 Jun 2016) | |
| Beschluss 7071 | G-BA Insulin icodec T1D (20 Feb 2025) | |
| D12-01 | IQWiG rtCGM evidence assessment (2015) | |
| TA943 | NICE technology appraisal of HCL/AID (UK 2023) | |
| V22-05 | IQWiG DMP T1D guideline synopsis (2024) | |

---

*If a term you encounter in the project files is missing here, add it under the matching section.*
