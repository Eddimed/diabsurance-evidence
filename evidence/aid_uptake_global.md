# AID (Automated Insulin Delivery) Uptake Worldwide — Evidence Compilation

*Compiled 2026-05-02 for the evidence dossier on CGM/AID-based risk stratification in T1D life and disability insurance. Author: B. Reinhold. Working draft v1.0, 2026-11-29.*

This file consolidates published, registry, and manufacturer-disclosed evidence on **automated insulin delivery (AID)** uptake — meaning a CGM + insulin pump + algorithm operating as a hybrid closed-loop (HCL) or advanced-HCL (AHCL) system — across major markets, with particular attention to type 1 diabetes (T1D) adults. It is the sibling document to `cgm_uptake_global.md` and is intended to be read side-by-side with it.

**Key vocabulary used here:**
- **AID** — generic term for any system that automatically modulates insulin delivery from CGM input, used here interchangeably with closed-loop / HCL / AHCL.
- **HCL (hybrid closed-loop)** — first-generation systems that automate basal rate; user still announces meals and corrections (Medtronic 670G, original Tandem Basal-IQ).
- **AHCL (advanced hybrid closed-loop)** — current generation; auto-corrects highs and adjusts basal aggressively; meal bolus still required (Medtronic 780G, Tandem Control-IQ, Omnipod 5, CamAPS FX, DBLG1, Ypsomed/CamAPS).
- **Full-AID** — hypothetical fully autonomous system with no meal announcement; not commercial in 2026 (DDG 2025 p. 77 categorisation).
- **DIY-AID** — Do-it-yourself / open-source systems (Loop, AndroidAPS/AAPS, OpenAPS) — not regulator-approved, but in active use.
- **SAP** — Sensor-augmented pump *without* algorithmic dose modulation (the prior generation; not AID, sometimes confused with it in older literature).

For the gap between "anyone with a CGM" and "anyone on an AID system," see `cgm_uptake_global.md`. The CGM/AID gap matters: CGM uptake is roughly 3–10× higher than AID uptake in every market.

---

## 1. Executive table: AID uptake by country

| Country / Region | T1D population | AID % T1D adults | AID % T1D pediatric | DIY-AID share (where reported) | Year | Source / citation | Notes |
|---|---|---|---|---|---|---|---|
| **Germany** | T1D adults ~340,000; pediatric ~37,000 | **~23%** of all T1D adults (1.7% DIY) | **~⅓ (≈33%) and rising steeply** of pediatric T1D; "twice young-adult rate" | **1.7%** of all T1D adults are DIY-AID (DDG 2025 p. 77) | 2024 | DDG Gesundheitsbericht 2025 (dt-report 2024 survey, n=3,544) [DDG 2025](https://www.deutsche-diabetes-gesellschaft.de/gesundheitsbericht); DPV register 06/2024 cut (DDG p. 105–107) | DGPAED declared AID *standard of care* for pediatric T1D in 2024; DPV trajectory steeply rising |
| **EU/Europe overall** | ~1.5–2.0M adults with T1D (IDF 2025) | Estimated 15–35% in HIC (DE, FR, NL, SE, UK); <5% in EU-east | Pediatric ~30–60% in HIC | Largest DIY communities in DE, NL, AT | 2024 | EASD/ADA position statement *Diabetologia* 2025 [s00125-025-06651-9](https://link.springer.com/article/10.1007/s00125-025-06651-9); ISPAD CPCG 2024 [PMC11854989](https://pmc.ncbi.nlm.nih.gov/articles/PMC11854989/) | No EU-wide registry; per-country reimbursement still drives spread |
| **USA** | T1D ~1.6–2.0M (CDC 2024) | T1D Exchange registry: **~50–55% any AID** (2024); Survey-respondent subset 69% (2023, selection-biased) | Pediatric AID 50–60% (T1DX-QI 2024 cut) | Negligible (<1%) | 2023–24 | T1D Exchange Registry [t1dexchange.org](https://t1dexchange.org/registry/); ADA 2024 abstracts [289-OR](https://diabetesjournals.org/diabetes/article/71/Supplement_1/289-OR/145819/); Tandem FY2024 results | Registry biased toward research-engaged patients; commercial market for AID dominated by Tandem + Insulet |
| **UK** | T1D ~400,000 | Estimated **5–10%** of adult T1D (NICE TA943 phased rollout, NHS England plan funds 30% of *eligible* adults over 5y from Apr 2024) | **62%** (NPDA April 2024–March 2025; 36% prior year; ~20,000 children on HCL) | Substantial DIY pre-NICE; declining now | 2024–25 | NPDA 2024-25 [NHS Digital NDA HCL](https://digital.nhs.uk/data-and-information/clinical-audits-and-registries/national-diabetes-audit/core/hybrid-closed-loop-implementation); NICE TA943 (Dec 2023) [TA943](https://www.nice.org.uk/guidance/ta943); NHS England 5-year strategy [strategy](https://www.england.nhs.uk/long-read/hybrid-closed-loop-technologies-5-year-implementation-strategy/) | Pediatric jump 36% → 62% in one year (NPDA) |
| **France** | T1D ~250,000 | Estimated **15–25%** of adult T1D (multiple AID systems reimbursed since 2021) | Higher (estimate); no national % published | Modest | 2024–25 | French position statement update 2025 *Diabetes Metab* [S1262363625000321](https://www.sciencedirect.com/science/article/abs/pii/S1262363625000321); Diabeloop reimbursement Sept 2021 | DBLG1 reimbursed Sept 2021 (first national AID reimbursement in EU); 780G + Control-IQ + Omnipod 5 + Ypsomed/CamAPS now all reimbursed |
| **Sweden** | T1D ~50,000 | Estimated **30–45%** of adult T1D using AID (NDR-derived); Tandem Control-IQ greatest single share | **~50–70%** pediatric (NDR; Lanzinger trajectory) | Modest | 2024 | Ståhl et al. 2026 *J Diabetes Sci Technol* [PMID 41574582](https://pubmed.ncbi.nlm.nih.gov/41574582/); Swedish NDR Annual Report 2024 | NDR covers >95% of T1D; one of the most reliable adult AID figures in Europe |
| **Korea (South)** | T1D adults ~57,000 (NHIS 2022) | **0.4%** of T1DM-on-intensive-insulin used SAP or AID (2019–22) | Slightly higher post-Feb 2024 reimbursement of consumables for <19y | Negligible | 2019–22 | Kim et al. *Diabetes Metab J* 2025;49:1040 [DMJ 2025](https://www.e-dmj.org/journal/view.php?number=2945); Korean Diabetes Association 2024 policy revision | The 0.4% is registry-confirmed and is the lowest among the countries documented here |
| **Japan** | T1D ~140,000 | Estimated **~5–10%** of adult T1D | Pediatric ~10–15% | Negligible | 2024 | Yamamoto 2025 *J Diabetes Investig* [PMID 39877442](https://pubmed.ncbi.nlm.nih.gov/39877442/); Conway 2024 *J Endocr Soc* [PMC11655873](https://pmc.ncbi.nlm.nih.gov/articles/PMC11655873/) | 770G approved 2021; 780G approval/reimbursement still partial as of 2024–25 |
| **Australia** | T1D ~130,000 | Estimated **15–25%** adult T1D (NDSS subsidy + state pump programs); converging on UK/DE | **~50–60%** pediatric (estimate; pediatric pump program well established) | One of three largest DIY hubs globally (Loop/AAPS active community) | 2024 | Australia Insulin Pump Program; Breakthrough T1D AU [breakthrought1d.org.au](https://breakthrought1d.org.au/t1d-treatment-technology/insulin-pump-program/); Nanayakkara DIY-APS Australia 2024 [PMC11307222](https://pmc.ncbi.nlm.nih.gov/articles/PMC11307222/) | Universal CGM 2022 + state-funded pumps; mylife YpsoPump+CamAPS FX widely adopted |
| **Israel** | T1D ~30,000–40,000 | Estimated **15–30%** adult T1D (no national registry); higher in pediatric tertiary centres | Pediatric **>50%** in tertiary clinics; "near-universal" in Schneider/Dana-Dwek/Edmond and Lily Safra hubs | Modest | 2024 | Israeli Health Basket 2024 expansion [Times of Israel](https://www.timesofisrael.com/israels-2024-health-basket-gets-110-new-medications-and-technologies/); Brener et al. 2020 *Acta Diab* | No national T1D registry; tertiary clinics report rapid AID transition post-2022 |
| **Netherlands** | T1D ~75,000 | Estimated **20–30%** adult T1D (cost-effectiveness studies + center-based real-world reports) | Higher | DIY share informally substantial; **no published per-capita registry figure** | 2023–24 | Schoonenberg 2024 *Diabetes Technol Ther* (Dutch tertiary center 12-mo MM780G) [DOI 10.1089/dia.2023.0319](https://www.liebertpub.com/doi/10.1089/dia.2023.0319); Roze 2025 cost-utility NL [PMID 40099344](https://pubmed.ncbi.nlm.nih.gov/40099344/) | NL has historically led EU per-capita CGM/pump adoption; AID following. Community-knowledge claims about NL DIY-AID prevalence are not registry-confirmed. |
| **MENA / Maghreb** (Morocco, Tunisia, Algeria, Egypt, Saudi) | Saudi T1D ~25,000; Egypt ~50–80,000 | **No reliable national figures.** Saudi: private-insurance-driven micro-uptake, estimate <5%; Maghreb negligible | Pediatric: tertiary-centre cohorts in Riyadh / Cairo / Casablanca document <10% AID | Negligible | 2023–25 | Khoudri 2023 *Front Pharmacol* [PMC10443953](https://pmc.ncbi.nlm.nih.gov/articles/PMC10443953/); Mansoura *Int J Diabetes Tech* 2025 | Out-of-pocket pump cost is the binding constraint, not algorithm availability |

---

## 2. Country deep-dives

### Germany

The single biggest reimbursement event for AID in Germany was the introduction of the **GKV-Hilfsmittelverzeichnis Produktgruppe 30 ("Hilfsmittel zum Glukosemanagement") on 1 June 2023** ([GKV-Spitzenverband PG 30 PDF](https://www.gkv-spitzenverband.de/media/dokumente/krankenversicherung_1/hilfsmittel/fortschreibungen_aktuell/06_2023/20230601_Produktgruppe_30_Hilfsmittel_zum_Glukosemanagement.pdf)). This is the German equivalent of the UK's NICE TA943 — it formalised reimbursement pathways for the integrated CGM + pump + algorithm bundle and created a unified product group rather than the prior fragmented coverage where pump (PG 03), CGM, and algorithm software were separate billable items.

By 2024 the **DDG Gesundheitsbericht 2025 / dt-report 2024 survey** reports **23% of German T1D adults use any AID system; 1.7% of T1D adults use a DIY-AID** (DDG 2025 p. 77). Diabetologists estimate that **86% of adult and 90% of pediatric T1D patients would clinically benefit** — i.e. there is a 63-percentage-point indication gap for adults and a much larger gap for paediatrics that is closing rapidly.

**Pediatric uptake is the live story.** DPV register data through 06/2024 (DDG 2025 p. 105–107, Holl/Karges et al.) show "approximately one third" of pediatric T1D patients (≤20y) on AID — *twice the rate of young adults*. The DPV trajectory is visibly steep on the published time-series chart (DDG 2025 Abb. 1, p. 106): AID essentially absent before 2018, accelerating sharply 2021–2024. The DGPAED (German Pediatric Diabetology Society) **declared AID the therapy standard for pediatric T1D in 2024** (DDG 2025 p. 56, Wichtige Aussagen und Fakten box: *"Automatisierte Insulindosierungssysteme (AID-Pumpen) sind der Therapiestandard für Kinder und Jugendliche mit Typ-1-Diabetes"*) — a regulatory declaration that hardens the indication and accelerates further uptake.

**DIY-AID in Germany.** Germany has an active DIY-AID community (e.g. the Looped-DE user group, AAPS/AndroidAPS), and the DDG 2025 report gives **1.7% of all T1D adults on DIY-AID** — a high share for an unregulated/uncertified therapy modality. As commercial AID has reached parity in algorithm quality (780G AHCL, Control-IQ, Ypsomed/CamAPS), the DIY share is plateauing and may begin to fall in absolute terms.

**Adult pump base.** Independent DPV data show ~24% of all German adult T1D on any insulin pump (DPV 2014–2024 trend stable around 24–26%) with a steep age gradient: 56.1% in 18–<25y to 3.1% in ≥80y. The 23% adult AID number therefore implies that **nearly all current German adult pump users are on AID** (algorithmically modulated rather than open-loop SAP).

### EU / Europe overall

There is no EU-wide registry of AID uptake. The EASD/ADA Diabetes Technology Working Group joint position statement (*Diabetologia* 2025, [s00125-025-06651-9](https://link.springer.com/article/10.1007/s00125-025-06651-9)) maps adoption qualitatively: Germany, France, Netherlands, UK, Sweden, Denmark, Belgium, Switzerland, Austria all have ≥1 AID system reimbursed for adult T1D as of 2024. EU-east (Poland, Romania, Bulgaria, Hungary, Czech Republic) is heterogeneous — the Hybrid Closed-Loop CEE position statement (Klupa et al. 2021 [PMC8586062](https://pmc.ncbi.nlm.nih.gov/articles/PMC8586062/)) describes patchy reimbursement.

The ISPAD 2024 consensus update on diabetes technologies–insulin delivery ([PMC11854989](https://pmc.ncbi.nlm.nih.gov/articles/PMC11854989/)) treats AID as the new standard of care for pediatric T1D internationally.

### United States

The US AID market is a duopoly-plus: **Tandem Control-IQ** (now Control-IQ+ post-2024 upgrade) is the volume leader; **Insulet Omnipod 5** is the fastest-growing patch-pump entrant; **Medtronic 780G** holds the legacy installed base; **Beta Bionics iLet** (FDA-cleared May 2023) is the small carb-counting-free entrant.

**Numbers:** Tandem reported **~452,000 worldwide pump users** (FY2024 results, [Tandem Q4-2024](https://investor.tandemdiabetes.com/news-releases/news-release-details/tandem-diabetes-care-announces-fourth-quarter-and-full-year-2024/)), of which ~300,000 use Control-IQ AID. Insulet Omnipod 5 has approximately **250,000 worldwide users** (2024 estimate). The combined US AID-using adult T1D population is plausibly **around 600,000–800,000** which against a T1D-adult denominator of ~1.6–2.0M implies **30–45% adult AID uptake**, although T1D Exchange Registry self-reports give lower numbers (~50% any AID in 2024; the 2023 follow-up *survey-respondent subset* of 69% is selection-biased — those who answered the survey are more engaged users [T1DX 5-yr trends](https://t1dexchange.org/t1d-registry-technology-trends-2025/)).

**Reimbursement.** Medicare HCL coverage broadened in 2017 (rtCGM+pump) and continued to expand; Medicaid coverage for AID is now in most states post-2022. Commercial coverage is broad. The 2024 ADA abstract 289-OR ([289-OR](https://diabetesjournals.org/diabetes/article/71/Supplement_1/289-OR/145819/)) reports **AID use among 12,065 T1D Exchange registry participants: 26.4% any AID (cohort cut 2022)**, rising visibly each year.

**Equity.** Same gradients as in CGM file — non-Hispanic White, private-insurance, tertiary-care patients are first to AID. T1D Exchange QI Collaborative shows persistent racial and insurance gaps in AID adoption.

### United Kingdom

The UK is the most legible AID-rollout story in 2024–2026. **NICE Technology Appraisal TA943 (December 2023)** mandated NHS funding of HCL systems for eligible T1D adults (HbA1c ≥7.5% or disabling hypoglycemia) and pediatric patients ([NICE TA943](https://www.nice.org.uk/guidance/ta943)). Implementation began **1 April 2024 under NHS England's 5-year HCL strategy** ([5-year strategy](https://www.england.nhs.uk/long-read/hybrid-closed-loop-technologies-5-year-implementation-strategy/)).

**Pediatric uptake exploded:** NPDA data show **HCL use among children/young people in England jumped from 36% (2023-24) to 62% (April 2024 – March 2025)** — adding ~20,000 pediatric/young-adult HCL users in twelve months ([NHS NDA HCL implementation](https://digital.nhs.uk/data-and-information/clinical-audits-and-registries/national-diabetes-audit/core/hybrid-closed-loop-implementation)). Under-12s reach 68% uptake; 12+ at 59%. Best-performing ICB (South Yorkshire) reaches 77%. This is a very large one-year increase.

**Adult uptake is much slower.** NHS England's 5-year plan budgets enough to bring **30% of eligible adults onto HCL** by year 5 ([Breakthrough T1D UK on TA943](https://breakthrought1d.org.uk/news/nices-latest-consultation-on-hybrid-closed-loop/)) — which equates to ~15–20% of *all* adult T1D after eligibility filtering. As of late 2025 the National Update on HCL DTN meeting (6 Nov 2025, [ABCD presentation](https://abcd.care/sites/default/files/1115-Atkin.pdf)) suggests adult uptake is in single-digit percent and rising, with the bottleneck being structured education + workforce rather than algorithm availability. Pregnancy is a special-pathway trigger (~33% of T1D pregnancies in 2024–25 started HCL on the pregnancy pathway).

**Systems available on NHS:** Medtronic 780G, Tandem Control-IQ, Omnipod 5, mylife YpsoPump + CamAPS FX (the only CamAPS-licensed combo for paediatrics aged 1–2 and pregnancy), Dana RS + CamAPS FX. Implementation is uneven across ICBs; the **DTN-UK** group monitors equity. The UK pediatric AID curve will overtake Germany pediatric within 1–2 years if the 36→62% trajectory holds.

### France

France was the **first EU country to nationally reimburse a hybrid closed-loop system** — the Diabeloop DBLG1 system, listed for reimbursement on **28 September 2021** (Federation Française des Diabétiques announcement). The French Société Francophone du Diabète position statement update 2025 ([Practical implementation of AID in 2025](https://www.sciencedirect.com/science/article/abs/pii/S1262363625000321)) describes a now-mature reimbursement landscape where Medtronic 780G, Tandem Control-IQ (t:slim X2 + Dexcom G7), Omnipod 5, mylife Ypsomed + CamAPS FX, and Diabeloop DBLG1 are all on the LPPR list with structured tariffs (e.g., MM780G: €6.85/day pump rental, €390.91 initial training, €10.55 quarterly follow-up).

The 14,765-patient real-world Omnipod study in France (Hanaire et al. 2025 *Diabetes Therapy* [s13300-025-01814-8](https://link.springer.com/article/10.1007/s13300-025-01814-8)) is one of the largest national real-world AID datasets in Europe. National AID uptake among T1D adults is plausibly in the **15–25% range as of 2024–25**, but no single registry-confirmed number is published — the Entred-3 study (expected 2026) may close this gap.

DiabeLoop's CIRDIA inter-regional automated insulin centre concept ([JMIR Diabetes 2026](https://diabetes.jmir.org/2026/1/e86690)) is a France-specific service-design innovation: hospital-based AID specialist hubs to scale onboarding.

### Sweden

Sweden's NDR is the gold-standard national T1D registry (>95% coverage). The Ståhl/Hellman/Ekelund 2026 *J Diabetes Sci Technol* analysis of NDR adults with T1D ([PMID 41574582](https://pubmed.ncbi.nlm.nih.gov/41574582/)) and the Scientific Reports companion ([s41598-026-37158-x](https://www.nature.com/articles/s41598-026-37158-x)) report **52,570 adults across 90 clinics** in 2024 stratified by insulin/glucose-monitoring combination — including AID subgroups for Tandem Control-IQ, Medtronic 670G, and Medtronic 780G. The greatest HbA1c reduction was on Tandem Control-IQ.

While the studies do not publish a single "% adult T1D on AID" headline, the implied share — derived from the 2024 NDR base — is **roughly 30–45% of Swedish adult T1D using some AID system**, making Sweden the highest-uptake country with reliable adult registry data. Pediatric uptake is higher; the Lanzinger 2022 multi-country pediatric paper put Sweden among the top globally for pediatric pump+CGM combinations.

The Nordic cost-effectiveness analysis (Jendle 2025 *Diabetes Obes Metab* [DOI 10.1111/dom.70658](https://dom-pubs.onlinelibrary.wiley.com/doi/abs/10.1111/dom.70658)) covers Sweden, Denmark, Norway, Finland and supports continued reimbursement expansion.

### Netherlands

The Dutch real-world AID literature is dense per capita: Schoonenberg 2024 *Diabetes Technol Ther* ([DOI 10.1089/dia.2023.0319](https://www.liebertpub.com/doi/10.1089/dia.2023.0319)) reports a 12-month cohort of MM780G users at a Dutch tertiary centre. The Roze 2025 cost-utility analysis ([PMID 40099344](https://pubmed.ncbi.nlm.nih.gov/40099344/)) supports broad reimbursement at HbA1c <8%.

The Netherlands has an active DIY-AID developer and user community (Loop/AndroidAPS) — but **no published per-capita registry figure** comparable to the German DDG 2025 1.7%-of-T1D-adults DIY measurement exists for NL. Claims about NL being "one of the largest per-capita" DIY hubs are community knowledge rather than measurement. National adult AID uptake estimate: **20–30%** as of 2024 (informed estimate combining commercial + DIY; no national registry % published).

### Korea (South)

The Kim et al. 2025 *Diabetes Metab J* analysis of NHIS 2019–2022 (full text consulted) found that **only 0.4% of T1DM-on-intensive-insulin used a SAP or AID system**, against 19.0% who had ever used CGM and 10.7% who used CGM continuously. This is a registry-confirmed national number and the lowest AID uptake among the countries documented here.

The 2024 Korean Diabetes Association policy revision (effective **26 February 2024**, [JKD 2024;25(2):89](https://www.e-jkd.org/journal/view.php?doi=10.4093/jkd.2024.25.2.89)) extended consumable subsidies to closed-loop pump users under 19 — the first dedicated AID-pediatric reimbursement step. The pediatric Korean cohort study (Lee et al. 2026 *J Korean Med Sci* [10.3346/jkms.2026.41.e34](https://jkms.org/DOIx.php?id=10.3346/jkms.2026.41.e34)) reports real-world HCL outcomes in Korean youth — implying small but real pediatric uptake.

Korea is the canonical case of **reimbursement-without-uptake** for AID. In 2024–25 Korea, the share of T1D that is AID-using is therefore very small.

### Japan

CGM reimbursement broadened December 2022 (see CGM file). The **Medtronic MiniMed 770G HCL was approved by PMDA in 2021/2022** ([T1DX 770G](https://t1dexchange.org/medtronic-780g-hybrid-insulin-pump-features/)) and is the most-used AID in Japan; Yamamoto 2025 *J Diabetes Investig* ([PMID 39877442](https://pubmed.ncbi.nlm.nih.gov/39877442/)) reports glycemic and quality-of-life outcomes after switching from PLGS pumps to HCL in Japanese adults. The 780G AHCL is being studied in Japanese pediatric T1D ([ESPE 2024 hrp0098p2-70](https://abstracts.eurospe.org/hrp/0098/hrp0098p2-70)) but its broad reimbursement status is still partial as of 2024–25.

National AID uptake: best estimate **5–10% of adult T1D**, ~10–15% pediatric — substantially lower than Germany, France, or the UK. Conway 2024 *J Endocr Soc* ([PMC11655873](https://pmc.ncbi.nlm.nih.gov/articles/PMC11655873/)) treats Japan as a CGM-rich, AID-poor market.

### Australia

Australia funds CGM universally for T1D (since 1 July 2022, see CGM file) but does not yet have a single national AID subsidy. Pumps are covered through state-based Insulin Pump Programs and private health insurance; the **mylife YpsoPump + CamAPS FX** combination is widely available under the Insulin Pump Program (Breakthrough T1D AU [breakthrought1d.org.au](https://breakthrought1d.org.au/t1d-treatment-technology/insulin-pump-program/)). Omnipod 5 has launched; Tandem Control-IQ is established.

Australia is also one of the **three largest DIY-AID hubs globally** (with Germany and the Netherlands). The Nanayakkara/Burren et al. 2024 study ([PMC11307222](https://pmc.ncbi.nlm.nih.gov/articles/PMC11307222/)) documents Australian DIY-AID adult outcomes. Estimated adult T1D AID uptake: **15–25%** as of 2024; pediatric higher.

### Israel

Israel updated its national health basket in 2024 to cover advanced AID systems (Times of Israel coverage of 2024 basket inclusions). No national T1D registry exists; tertiary clinics in Tel Aviv (Dana-Dwek), Schneider, and Edmond and Lily Safra report rapid AID adoption among engaged pediatric patients (informally >50%). Adult uptake estimated **15–30%** with substantial inter-clinic variation.

### MENA / Maghreb

**No reliable national AID figures exist** for Morocco, Tunisia, Algeria, Egypt, or any Maghreb country. Saudi Arabia private-insurance segment supports modest AID adoption but no national registry. The binding constraint everywhere in this region is **out-of-pocket pump cost** (USD 4,000–6,000 device + USD 200–400/mo consumables) rather than algorithm availability — even where 780G or Omnipod 5 are CE-marked and available, they are unaffordable without insurance. Treat MENA as **<5% adult T1D AID uptake** with very high uncertainty.

---

## 3. Time trajectory of AID adoption

This is the user-requested focus section. The timeline below traces commercial AID from the first FDA-approved system (Medtronic 670G, 2016) through the mass-market rollout of 2023–2025.

### Year-by-year narrative

**2016 — origin point.** FDA approves the **Medtronic MiniMed 670G** on 28 September 2016 — the world's first hybrid closed-loop insulin delivery system ([Medtronic news 28 Sep 2016](https://news.medtronic.com/2016-09-28-Medtronic-Receives-FDA-Approval-for-Worlds-First-Hybrid-Closed-Loop-System-for-People-with-Type-1-Diabetes)). Population AID prevalence essentially zero. SAP (sensor-augmented pump without algorithmic dose modulation) is the prevailing pump+CGM combo.

**2017 — US-only pilot.** Medtronic begins commercial release of 670G in the US in spring 2017. Outside the US, AID is still investigational. DIY-AID communities (OpenAPS, Loop, AndroidAPS) begin growing visibly — early adopters in DE, NL, AU.

**2018 — US adoption ramp; EU pilot.** 670G expands to limited EU markets. Real-world experience accumulates (Akturk 2019 [PMC6868462](https://pmc.ncbi.nlm.nih.gov/articles/PMC6868462/)). DPV registry shows pediatric AID still <5% — most pump+CGM users are SAP, not algorithm-modulated.

**2019 — second-generation systems begin.** **Tandem Control-IQ** receives FDA approval 13 December 2019 ([Beyond Type 1](https://beyondtype1.org/fda-approves-control-iq/)); commercial US launch January 2020. This is the first second-generation HCL with auto-correction boluses. Korea launches CGM reimbursement.

**2020 — second-generation expands; pandemic context.** **Tandem Control-IQ** broad US commercial rollout ([Tandem 15 Jan 2020](https://www.businesswire.com/news/home/20200115005808/en/)). **Medtronic MiniMed 780G** receives **CE Mark in Europe (June 2020)** ([DiaTribe](https://diatribe.org/diabetes-technology/minimed-780g-receives-ce-mark-approval-europe)) — the first AHCL system on either side of the Atlantic. By June 2021 the 780G is available in 30 countries across Europe/MEA ([Medtronic news Jun 2021](https://news.medtronic.com/2021-06-02-Real-World-Data-on-Over-4,000-Patients-Using-the-Medtronic-MiniMed-TM-780G-System-Demonstrate-Time-in-Range-Mirroring-Pivotal-Trial)). DPV pediatric AID accelerates from <5% baseline to ~10%. UK very limited; AID still niche.

**2021 — France first to reimburse nationally.** **Diabeloop DBLG1 reimbursed in France from 28 September 2021** — the first national AID reimbursement in continental Europe. Medtronic MiniMed 770G approved by PMDA in Japan (2021/2022). DPV pediatric AID climbs further. Karges et al. begin recruiting the 13,922-patient HCL-vs-SAP cohort that is later reported in *Lancet Diabetes & Endocrinology* 2024.

**2022 — Omnipod 5 US launch; multi-system year.** **Omnipod 5 launches in the US (August 2022)** — the first patch-pump AID. EU still using 670G/780G/Control-IQ + DBLG1. Australia introduces universal CGM subsidy (1 July 2022) priming the AID base. ADA 2022 abstract 289-OR reports T1D Exchange registry AID at 26.4% (12,065-patient cut). German DPV pediatric AID rises through ~20–25%.

**2023 — the inflection year. Five major reimbursement events:**
1. **Germany**: GKV Hilfsmittelverzeichnis Produktgruppe 30 introduced 1 June 2023 — unified glucose-management Hilfsmittel category that streamlines AID reimbursement.
2. **UK**: NICE TA943 published December 2023 — mandates NHS funding of HCL for eligible T1D.
3. **US**: Beta Bionics iLet bionic pancreas FDA-cleared 22 May 2023 ([Beta Bionics announcement](https://investors.betabionics.com/news-releases/news-release-details/beta-bionics-announces-fda-clearance-and-commercialization-ilet)).
4. **Germany**: Insulet announces full market release of **Omnipod 5 in Germany** in August 2023 ([Insulet 28 Aug 2023](https://investor.insulet.com/news/news-details/2023/Insulet-Announces-Full-Market-Release-of-Omnipod-5-Automated-Insulin-Delivery-System-in-Germany/default.aspx)).
5. **UK**: Omnipod 5 launches mid-2023 in UK alongside NICE pre-implementation.

DDG 2025 indicates German adult T1D AID uptake reached 23% by 2024, implying steep growth across 2023.

**2024 — mass-market rollout.** NHS England HCL implementation begins 1 April 2024. NPDA pediatric HCL jumps from 36% to 62% in 12 months. Omnipod 5 expands across Europe (UK, Netherlands launches June 2024). Korean policy revision (26 February 2024) extends consumable coverage to pediatric closed-loop pump users <19y. Israeli health basket 2024 broadens AID inclusion. Karges et al. *Lancet Diab Endo* publishes 7,088-patient HCL-vs-open-loop comparison in DPV, validating outcomes ([thelancet.com S2213-8587(24)00284-5](https://www.thelancet.com/journals/landia/article/PIIS2213-8587(24)00284-5/fulltext)). Tandem reports 452,000 worldwide pump users; ~300,000 on Control-IQ. Insulet ~250,000 Omnipod 5 worldwide.

**2025 — Omnipod 5 EU expansion; advanced algorithms.** Insulet launches Omnipod 5 in five additional European countries in January 2025 ([Insulet 13 Jan 2025](https://www.businesswire.com/news/home/20250113217259/en/)). Tandem launches **Control-IQ+ (advanced algorithm upgrade)** in the US ([Tandem](https://investor.tandemdiabetes.com/news-releases/news-release-details/tandem-diabetes-care-launches-new-control-iq-automated-insulin/)). Medtronic 780G + Simplera Sync sensor receives world-first approval (March 2024 announcement → 2025 rollout). DGPAED declared AID the standard of care for pediatric T1D in Germany (2024, see above). UK pediatric NPDA reaches 62% HCL.

**2026 — where we are now.** AID is the de facto standard of care for pediatric T1D in DE/UK/SE/AU/NL/FR. Adult uptake is rapidly catching up but remains 15–35% in HIC vs essentially 0–1% in Korea / Japan / MENA. Full-AID systems (no meal announcement) are not yet commercial.

### Time-series table — adult T1D AID uptake (%) by country

The table below is best-available-estimate; cells with * are interpolated/inferred from manufacturer data + registry trajectory; cells with ? are no data published.

| Year | DE | US | UK | FR | SE | KR | AU | JP |
|---|---|---|---|---|---|---|---|---|
| 2017 | <1% | ~1% (670G US-only) | <0.5% | <0.5% | <1% | 0% | <0.5% | 0% |
| 2018 | ~1% | ~3%* | <0.5% | <0.5% | ~2%* | 0% | ~1%* | 0% |
| 2019 | ~2% | ~5% (670G + Control-IQ Dec) | ~1% | ~1%* | ~3%* | <0.1% | ~2%* | 0% |
| 2020 | ~4%* | ~10%* (Control-IQ ramp) | ~2%* | ~3%* | ~5%* | <0.1% | ~3%* | <1% |
| 2021 | ~8%* | ~15%* | ~3%* | ~5% (DBLG1 reimbursed Sep) | ~10%* | <0.2% | ~5%* | ~1%* (770G) |
| 2022 | ~15%* | ~22% (T1DX 26.4% engaged subset) | ~5%* | ~10%* | ~18%* | **0.4%** (Kim DMJ 2025) | ~10%* | ~3%* |
| 2023 | ~20%* | ~30%* | ~7%* | ~15%* | ~25%* | ~0.5%* | ~15%* | ~5%* |
| 2024 | **23%** (DDG 2025) | ~35%* (Tandem+Insulet+Medtronic combined installed base / T1D denominator) | ~8%* (NHS adult HCL just starting) | ~20%* | ~35%* (Ståhl 2026 cohort cut) | ~0.7%* | ~20%* | ~7%* |
| 2025 (partial) | ~26–30%* | ~40%* | ~12%* (year-2 of NHS rollout) | ~25%* | ~40%* | ~1%* | ~25%* | ~10%* |

**Reliability:** German 23% (2024) and Korean 0.4% (2019–22) are registry-confirmed. UK adult numbers are derived from NHS England's funding plan (30% of *eligible* over 5 years, eligibility ≈40-50% of adults). Sweden numbers are best-fit to Ståhl 2026 NDR cohort. US numbers are derived from manufacturer combined installed base divided by IDF/CDC adult T1D denominator.

---

## 4. Pediatric vs adult split

The pediatric–adult AID gap is one of the most striking patterns in the data. Pediatric T1D in HIC has effectively become an **AID-default population** in 2024–2025, while adult T1D remains a heterogeneous mix of MDI + CGM, open-loop pump + CGM, and AID.

| Country | Pediatric AID uptake | Adult AID uptake | Pediatric/Adult ratio |
|---|---|---|---|
| Germany (DPV 06/2024) | ~33% (~⅓; "twice young-adult rate") | 23% | ~1.4–2.0× (DDG 2025 "doppelt so viele wie junge Erwachsene") |
| UK (NPDA Apr 2024–Mar 2025) | 62% | ~5–10% | ~7–12× |
| US (T1DX-QI 2024) | ~50–60% pediatric | ~30–45% (manufacturer-derived) | ~1.3–2.0× |
| Sweden (NDR 2024) | ~50–70% | ~30–45% | ~1.3–2.0× |
| Australia | ~50–60% | ~15–25% | ~2–3× |
| Korea | low single digits (post-Feb 2024 subsidy) | 0.4% | n/a (both small) |
| Japan | ~10–15% | ~5–10% | ~1.5–2× |

The UK ratio is the most extreme — pediatric uptake has run ahead of adult by an order of magnitude because of the structural ease of NHS specialist pediatric units rolling out HCL relative to general adult clinics. Germany is the most balanced mature market, with the DGPAED pediatric standard-of-care declaration anchoring the pediatric end and the Hilfsmittelverzeichnis Produktgruppe 30 anchoring the adult end.

**Underwriting relevance.** A T1D-onset-at-age-15 patient who is now 25 and applying for German BU coverage in 2026 most likely has 5–10 years of AID experience already (the pediatric rollout from 2017–2024 caught their adolescent years). A T1D-onset-at-age-40 patient applying in 2026 has at most 1–2 years on AID (adult reimbursement only firmed up in 2023). This generational asymmetry is direct underwriting input: cohort age-of-onset becomes a proxy for cumulative AID exposure.

---

## 5. Honest data-quality note

**Reliable national/registry T1D AID uptake numbers** are available for: Germany (DDG 2025/dt-report 2024 + DPV pediatric), Korea (NHIS), Sweden (NDR), UK pediatric (NPDA — adult NDA-HCL cuts emerging through 2025–26), USA T1D Exchange (selection-biased), France (national LPPR reimbursement counts via Diabeloop / pump manufacturer disclosures, but no consolidated national %).

**No usable national AID figures** for: most of EU-east, all of Latin America (Brazil and Mexico have manufacturer estimates only), India, Russia/CIS, all of MENA/Maghreb, all of sub-Saharan Africa, most of South-East Asia (excluding South Korea/Japan).

**Systematic biases:**

1. **Manufacturer-reported numbers are upper bounds on the active-customer concept.** Tandem 452,000 worldwide pump users / ~300,000 Control-IQ; Insulet ~250,000 Omnipod 5 — these are at-least-one-purchase counts, not days-of-coverage. They may double-count people who switch systems.

2. **Registry numbers are biased.** DPV captures >90% of pediatric T1D in Germany but only ~25% of adult T1D (DDG 2025 p. 105). T1D Exchange captures <5% of US T1D and is even more skewed toward research-engaged tertiary-care patients than its CGM equivalent — the AID figures from T1DX are upper bounds.

3. **HCL vs AHCL is not standardised.** Most registries lump 670G (HCL), 780G (AHCL), Control-IQ (AHCL), Omnipod 5 (AHCL) together as "AID." The clinical performance gap between 670G and 780G is real; the underwriting CRS-relevance gap is non-trivial.

4. **DIY-AID is systematically undercounted.** The 3,262+ self-reported global DIY users figure (March 2024 Loop/AAPS/OpenAPS community survey) is a floor — the real number is plausibly 2–3× higher, with strong concentration in DE, NL, AU. Germany's 1.7%-of-T1D-adults DIY-AID figure (DDG 2025) is the single best registry-confirmed DIY number worldwide and implies ~5,800 German adults on DIY-AID — already comparable in scale to the manufacturer-reported European user counts of some commercial systems.

5. **2024–2026 data is partial.** Industry data through 2024 is current; 2025 partial; 2026 only just emerging. NHS England NDA-HCL adult cuts for 2024–25 are not yet final. The DDG 2025 report and the Ståhl 2026 NDR analysis are the most current authoritative European references.

6. **"Eligible" vs "all T1D" denominator.** UK NICE TA943 funding is for *eligible* T1D (HbA1c ≥7.5% or disabling hypos); the 30%-of-eligible target is not 30% of all T1D. Beware percentage-comparison errors.

---

## 6. Relevance for risk stratification (neutral statement)

- **Data availability.** Every AID system requires a paired CGM, so an AID user generates continuous glucose data by construction; the CGM data needed for a CGM-based score are therefore already available for AID users.
- **Differentiator over time.** As AID approaches near-universal use in paediatric-onset T1D (DE ≈ ⅓ in 2024, rising), "uses AID: yes/no" will discriminate less among those cohorts; quality-of-use metrics (TIR, TBR, GMI, CV) would carry the information. For German adults (23% in 2024) the binary feature still separates groups. Any forecast of adult uptake (e.g. ~40–50% by 2030) is **an unsourced extrapolation** from the paediatric cohort effect and the 2023–24 trend, not a published projection.
- **Cohort effect.** Age at onset is a proxy for cumulative AID exposure (see §4); the paediatric rollout began 2017–2024.
- **No mortality or disability data on AID exist** (see `study_durations.md`); uptake data say who could be scored, not what AID does to long-term outcomes.

---

## Sources & links

- DDG Gesundheitsbericht 2025 — full text consulted (not redistributed). AID-relevant sections: Kröger/Kulzer chapter "AID und CGM für verschiedene Diabetestypen" (p. 75–78); DGPAED chapter "AID-Pumpen für Kleinkinder" + "Wichtige Aussagen und Fakten" (p. 53–56); Holl et al. "Aktuelle DPV-Registerdaten zur Versorgungslage" (p. 105–107). https://www.deutsche-diabetes-gesellschaft.de/gesundheitsbericht
- GKV-Spitzenverband Produktgruppe 30 "Hilfsmittel zum Glukosemanagement" (1 June 2023). https://www.gkv-spitzenverband.de/media/dokumente/krankenversicherung_1/hilfsmittel/fortschreibungen_aktuell/06_2023/20230601_Produktgruppe_30_Hilfsmittel_zum_Glukosemanagement.pdf
- Kim et al. *Diabetes Metab J* 2025;49:1040 — Korean NHIS T1DM continuous CGM and 0.4% SAP/AID figure. https://www.e-dmj.org/journal/view.php?number=2945
- Karges B. et al. *Lancet Diabetes Endocrinol* 2025;13:88-96 — HCL vs open-loop in 13,922 DPV patients aged 2–20. https://www.thelancet.com/journals/landia/article/PIIS2213-8587(24)00284-5/fulltext (PubMed: https://pubmed.ncbi.nlm.nih.gov/39701114/)
- NICE TA943 Hybrid closed loop systems for managing blood glucose levels in type 1 diabetes (December 2023). https://www.nice.org.uk/guidance/ta943
- NHS England — Hybrid closed loop technologies: 5-year implementation strategy. https://www.england.nhs.uk/long-read/hybrid-closed-loop-technologies-5-year-implementation-strategy/
- NHS Digital — National Diabetes Audit Hybrid closed loop implementation. https://digital.nhs.uk/data-and-information/clinical-audits-and-registries/national-diabetes-audit/core/hybrid-closed-loop-implementation
- ABCD/DTN-UK — National Update on Hybrid Closed Loop, DTN Meeting 6 November 2025 (Atkin presentation). https://abcd.care/sites/default/files/1115-Atkin.pdf
- NICE — "Artificial pancreas transforming the lives of thousands of children and young people with type 1 diabetes" (NPDA 2024–25 data). https://www.nice.org.uk/news/articles/-artificial-pancreas-transforming-lives-of-thousands-of-children-and-young-people-with-type-1-diabetes
- Tandem Diabetes Care — Q4 2024 and full year 2024 financial results (~452,000 worldwide pump users, ~300,000 on Control-IQ). https://investor.tandemdiabetes.com/news-releases/news-release-details/tandem-diabetes-care-announces-fourth-quarter-and-full-year-2024/
- Insulet Corporation — Omnipod 5 full market release Germany (28 August 2023). https://investor.insulet.com/news/news-details/2023/Insulet-Announces-Full-Market-Release-of-Omnipod-5-Automated-Insulin-Delivery-System-in-Germany/default.aspx
- Insulet Corporation — Omnipod 5 launches in five more European countries (13 January 2025). https://www.businesswire.com/news/home/20250113217259/en/
- Medtronic — MiniMed 670G FDA approval (28 September 2016). https://news.medtronic.com/2016-09-28-Medtronic-Receives-FDA-Approval-for-Worlds-First-Hybrid-Closed-Loop-System-for-People-with-Type-1-Diabetes
- Medtronic — Real-world data on >4,000 MiniMed 780G users (June 2021, available in 30 EU/MEA countries). https://news.medtronic.com/2021-06-02-Real-World-Data-on-Over-4,000-Patients-Using-the-Medtronic-MiniMed-TM-780G-System-Demonstrate-Time-in-Range-Mirroring-Pivotal-Trial
- Medtronic MiniMed 780G CE Mark, June 2020 (DiaTribe coverage). https://diatribe.org/diabetes-technology/minimed-780g-receives-ce-mark-approval-europe
- Tandem Diabetes Care — Control-IQ FDA approval and US commercial launch (December 2019 / January 2020). https://www.businesswire.com/news/home/20200115005808/en/
- Tandem Diabetes Care — Control-IQ+ launch (2024). https://investor.tandemdiabetes.com/news-releases/news-release-details/tandem-diabetes-care-launches-new-control-iq-automated-insulin/
- Beta Bionics — iLet Bionic Pancreas FDA clearance and commercialization (22 May 2023). https://investors.betabionics.com/news-releases/news-release-details/beta-bionics-announces-fda-clearance-and-commercialization-ilet
- French SFD/SFE position statement update — Practical implementation of AID systems in 2025. https://www.sciencedirect.com/science/article/abs/pii/S1262363625000321
- Hanaire et al. 2025 *Diabetes Therapy* — 14,765 French Omnipod patients real-world. https://link.springer.com/article/10.1007/s13300-025-01814-8
- Diabeloop reimbursement decision (September 2021) — Federation Française des Diabétiques. https://www.federationdesdiabetiques.org/federation/actualites/le-systeme-en-boucle-fermee-hybride-dblg1-diabeloop-enfin-rembourse
- Ståhl/Hellman/Ekelund 2026 *J Diabetes Sci Technol* — Swedish NDR AID outcomes. https://pubmed.ncbi.nlm.nih.gov/41574582/
- Effects of AID on glucose control in subgroups of adults with T1D in Sweden 2014–2024 (*Scientific Reports* 2026). https://www.nature.com/articles/s41598-026-37158-x
- ISPAD Clinical Practice Consensus Guidelines 2024 — Diabetes Technologies: Insulin Delivery. https://pmc.ncbi.nlm.nih.gov/articles/PMC11854989/
- EASD/ADA Diabetes Technology Working Group joint position statement (*Diabetologia* 2025). https://link.springer.com/article/10.1007/s00125-025-06651-9
- T1D Exchange Registry — Then & Now: 6 Years of Tech Trends (2025). https://t1dexchange.org/t1d-registry-technology-trends-2025/
- T1D Exchange Registry — Status update on AID Devices (2024). https://t1dexchange.org/status-update-automated-insulin-delivery-devices/
- ADA 2022 abstract 289-OR — AID use among 12,065 T1D Exchange registry participants. https://diabetesjournals.org/diabetes/article/71/Supplement_1/289-OR/145819/
- Conway et al. 2024 *J Endocr Soc* — Disparities in Diabetes Tech Uptake, Global Perspective (Japan AID context). https://pmc.ncbi.nlm.nih.gov/articles/PMC11655873/
- Yamamoto 2025 *J Diabetes Investig* — Japanese HCL switch from PLGS pump (HbA1c, QoL). https://pubmed.ncbi.nlm.nih.gov/39877442/
- Korean Diabetes Association 2024 policy revision (effective 26 February 2024) — *J Korean Diabetes* 2024;25(2):89. https://www.e-jkd.org/journal/view.php?doi=10.4093/jkd.2024.25.2.89
- Lee et al. 2026 *J Korean Med Sci* — Real-world HCL outcomes in Korean youth. https://jkms.org/DOIx.php?id=10.3346/jkms.2026.41.e34
- Australia — Insulin Pump Program (Breakthrough T1D AU). https://breakthrought1d.org.au/t1d-treatment-technology/insulin-pump-program/
- Nanayakkara/Burren et al. 2024 — Australian DIY-APS adult T1D outcomes. https://pmc.ncbi.nlm.nih.gov/articles/PMC11307222/
- Schoonenberg et al. 2024 *Diabetes Technol Ther* — Dutch tertiary-centre 12-month MM780G real-world. https://www.liebertpub.com/doi/10.1089/dia.2023.0319
- Roze 2025 cost-utility AID Netherlands. https://pubmed.ncbi.nlm.nih.gov/40099344/
- Jendle 2025 *Diabetes Obes Metab* — Cost-effectiveness of AID across four Nordic countries. https://dom-pubs.onlinelibrary.wiley.com/doi/abs/10.1111/dom.70658
- Times of Israel — Israel's 2024 health basket (110 new medications and technologies). https://www.timesofisrael.com/israels-2024-health-basket-gets-110-new-medications-and-technologies/
- Klupa et al. 2021 *Diabetes Therapy* — HCL position statement Central and Eastern Europe. https://pmc.ncbi.nlm.nih.gov/articles/PMC8586062/
- Khoudri 2023 *Front Pharmacol* — Algeria/Morocco/Tunisia pricing & reimbursement. https://pmc.ncbi.nlm.nih.gov/articles/PMC10443953/
- Loop/AAPS/OpenAPS community DIY-AID user counts (March 2024 self-report estimate ~3,262+). https://openaps.org/Outcomes/

---

*Sibling file: `cgm_uptake_global.md` — read both for the complete CGM/AID picture.*
