# G-BA rtCGM reimbursement decision (16 June 2016) — document landscape & analysis

**Decision**: Gemeinsamer Bundesausschuss (G-BA), Beschluss of **16 June 2016** — *Richtlinie Methoden vertragsärztliche Versorgung (MVV-RL): Kontinuierliche interstitielle Glukosemessung mit Real-Time-Messgeräten (rtCGM) zur Therapiesteuerung bei insulinpflichtigem Diabetes mellitus.* Beschluss-ID **2623**. In force the day after Bundesanzeiger publication (BAnz AT 06.09.2016 B3).
**Status**: decision document set **verified against the full text** of the Beschluss (BAnz), Tragende Gründe, Abschlussbericht/Zusammenfassende Dokumentation and BMG Nichtbeanstandung (not redistributed); cross-checked against the German primary text 2026-07.
**URL**: https://www.g-ba.de/beschluesse/2623/

## Why this matters for the dossier

The 2016 G-BA decision is the institutional foundation of Germany's near-universal CGM funding — and an authoritative source for the evidence base behind it. But the *evidence grade* (from IQWiG) and the *decision reasoning* live in different documents. The IQWiG report (see `iqwig_d12-01_2015_analysis.md`) is one input; the G-BA's **Tragende Gründe** is what actually converts "Beleg for benefit" into a *covered indication with conditions*. Three facts from the reasoning matter for scope, economics and privacy — none are visible from the IQWiG report alone.

## The document set (what "explains" the decision)

| Document | Role |
|---|---|
| **Beschluss** (BAnz) | The operative decision — adds rtCGM as **Nr. 20 to Anlage I (recognised methods) of the MVV-RL**; defines the indication + §3 quality-assurance requirements |
| **Tragende Gründe** (TrG) | The **reasoning** — legal basis, medical background, how the IQWiG evidence was weighed, medical necessity, economy, the Stellungnahmeverfahren, procedural timeline |
| **IQWiG D12-01 Abschlussbericht** (25.03.2015) | The Nutzenbewertung (evidence assessment) — the input; full memo at `iqwig_d12-01_2015_analysis.md` |
| **Abschlussbericht des Unterausschusses Methodenbewertung** (Zusammenfassende Dokumentation, 18.9 MB) | The full dossier — **all written Stellungnahmen + the oral-hearing Wortprotokoll**; covers **both** ambulatory (MVV-RL) and hospital (KHMe-RL) tracks |
| **BMG-Nichtbeanstandung** (22.08.2016) | Bundesministerium für Gesundheit legal review — required before entry into force |

Two further *upstream* inputs are named in the reasoning: the **GKV-Spitzenverband application** (14.07.2011) that triggered the whole assessment, and an accompanying **MDS-Gutachten** (Medizinischer Dienst des Spitzenverbandes Bund der Krankenkassen, April 2011).

## What was decided — the covered indication

rtCGM may be provided at GKV expense for patients (Beschluss §2):
1. with **insulin-dependent diabetes mellitus**,
2. who **require, are trained in, and already practise intensified insulin therapy**,
3. **particularly where the jointly agreed individual metabolic treatment goals are not being achieved**, accounting for the patient's life situation,
4. and where the §3 requirements are met.

**Two features matter for scope:**
- **Not restricted to Type 1.** The indication is insulin-dependent DM broadly — the clean *evidence* underneath is T1D (Beleg/Hinweis), and the G-BA extended coverage to insulin-treated T2D and other insulin-dependent forms by an **explicit plausibility argument** (intensified insulin therapy is essentially equivalent across types). The reimbursed population is therefore wider than the T1D evidence base.
- **No numeric HbA1c gate.** The criterion is qualitative — "individuelle Therapieziele nicht erreicht" — *not* an HbA1c threshold. (Insurance tariffs that use HbA1c windows are underwriting constructs, not the reimbursement gate.)

### The §3 requirements (quality assurance)

- **Physician qualification**: diabetology-qualified specialists (Innere Medizin/Endokrinologie/Diabetologie; or Diabetologe DDG; or paediatric endocrinology/diabetology).
- **Structured training** (Schulung) close to prescription, before first use — beyond ICT/pump training, on safe device use and trend-display interpretation.
- **Treatment-goal documentation**: physician and patient jointly set and document an individual rtCGM treatment goal and track its attainment.
- **Device**: an approved rtCGM device with an **alarm function with individually settable high/low thresholds** (receiver may be pump-integrated).
- **Data protection (§3(6))**: if the device processes personal data, use must be **solely for the patient's treatment and possible without third-party access, in particular by the manufacturer.** → In the author's reading, this is a relevant precedent for privacy-by-design in any CGM-based scoring (`../knowledge/regulatory/crs_data_law_stack.md`; legal assessment not verified): German device-reimbursement rules already require treatment-only data use without third-party access.

## Legal basis and sector scope

- **Ambulatory: §135 Abs. 1 SGB V** — positive recognition of a new outpatient method (benefit, necessity, economy). Application by GKV-SV, 14.07.2011.
- **Hospital: §137c SGB V** — the same application ran in parallel for inpatient care; the hospital assessment was **discontinued (eingestellt)** because the benefit arises chiefly from *long-term* metabolic improvement and is of "low relevance for use solely during inpatient treatment."
- **No §137e Erprobung** was triggered — this is a full positive recognition, not a conditional trial. (The G-BA relied on the D12-01 evidence and did not take the trial route.)

## How the evidence was used (TrG §2.3)

The benefit rests on IQWiG D12-01: **Beleg (proof) of benefit in adults** for the joint severe-hypoglycaemia + HbA1c endpoint (Beleg for HbA1c × Anhaltspunkt for severe hypos), Hinweis in children, Anhaltspunkt for harm (skin reactions), no evidence either way for other endpoints. The G-BA calls the IQWiG results "not only comprehensible but convincing" and the headline it adopts is the **combined effect: long-term metabolic improvement *without accepting increased severe hypoglycaemia*.** Supporting literature cited in the medical background: the **Nationale Versorgungsleitlinie Typ-2-Diabetes**, **ADA 2015 Standards of Care**, the **Kordonouri ONSET study (Diabetologia 2010)** (the single study carrying the hypoglycaemia hint), and diabetological society recommendations (DDG, AGDT, DGKED, AGPD).

## Necessity and economy — the two asymmetric pillars

- **Necessity (§2.4)**: affirmed — T1D is incurable, needs life-sustaining intensified insulin, and **even regular BGSM misses rapid unnoticed glucose swings**; rtCGM improves control and cuts finger-prick burden. rtCGM does *not* replace BGSM (per ADA 2015 / manufacturer labelling, immediate decisions should not rest on rtCGM alone).
- **Economy (§2.5)**: **no formal health-economic model, and no cost figures.** The G-BA states plainly that it **lacks the data** for a method-conform economic evaluation, so a sector-specific economy assessment is **explicitly foregone** ("muss verzichtet werden"). → **Caveat**: the 2016 decision did **not** establish cost-effectiveness with data. It does not show that CGM is cost-effective — it proved *benefit* (IQWiG Beleg) and asserted *necessity*, but sidestepped economy for lack of data. This is precisely the gap the Barmer 2022 Hilfsmittelreport later attacked (see below).

## Who was heard — the Stellungnahmeverfahren

Written procedure 12.02.2016 → 10.03.2016; oral hearing **14 April 2016** (Wortprotokoll in the Zusammenfassende Dokumentation).

**Written statements** from: **Bundesärztekammer (BÄK)**; the **Bundesbeauftragte für Datenschutz (BfDI)**; a **joint statement of the diabetological societies — AGPD + DDG + DGKED + AGDT** (filed under AGPD); and device manufacturers **Medtronic, Abbott, Nintamed** plus the industry associations **BVMed** (Verband der Diagnostica-Industrie / VDGH waived).

**Oral-hearing participants**: DGKJ; DDG; BVMed; Abbott; Medtronic; Nintamed. The UA MB found the oral hearing raised nothing beyond the written statements.

## Procedural timeline (TrG §5)

| Date | Step |
|---|---|
| 14.07.2011 | GKV-SV application (§§135 + 137c); + MDS-Gutachten (April 2011) |
| 10.11.2011 | Plenum accepts application; UA MB commissioned |
| 08.11.2012 | Assessment announcement + question catalogue published (BAnz) |
| **22.11.2012** | **IQWiG commissioned** (D12-01) |
| **25.03.2015** | **IQWiG Abschlussbericht delivered** |
| 28.05.2015 | UA MB accepts IQWiG report |
| 12.02–10.03.2016 | Written Stellungnahmeverfahren |
| 14.04.2016 | Oral hearing |
| **16.06.2016** | **Plenum decision (Beschluss)** |
| 22.08.2016 | BMG review (Nichtbeanstandung) |
| **06.09.2016** | Bundesanzeiger publication → in force next day |

Roughly **five years** from application to entry into force; ~2.3 years of that was the IQWiG assessment.

## The post-decision challenge — BARMER Heil- und Hilfsmittelreport 2022

Six years after the decision, the statutory fund **BARMER** reopened the benefit question. This is a "no-benefit" critique that is likely to be raised again, so the claim and the replies are recorded precisely. Primary report consulted (verified 2026-07); replies cross-checked against DDG/AGDT publications.

### What BARMER claimed
*BARMER Heil- und Hilfsmittelreport 2022* (produced by **bifg – BARMER Institut für Gesundheitssystemforschung**; released 6 July 2022; the CGM analysis is one chapter). Method: **routine claims data 2018–2020**, a **propensity-score-matched-pair** design — **~12,000** insureds who received CGM in 2019 vs **~12,000** matched non-CGM controls (matched on age/morbidity/cost, **not** on diabetes type or intensified-insulin status). Endpoints were **claims proxies only**: hospital admissions/costs with a primary diabetes diagnosis, and physician-contact frequency. Conclusion (verbatim sense): *"Hinweise auf **geringen oder keinen medizinischen Zusatznutzen** der CGM-Systeme"* in the *Versorgungsrealität* (real-world care), popularly rendered "kein wesentlicher Zusatznutzen." Policy demand: a mandatory **Nutzencheck** (early benefit assessment) for medical devices, analogous to the AMNOG drug process — **not** a call to defund CGM. Reported cost context: CGM spending roughly doubled 2018→2020 (~€1 bn/yr GKV-wide) *[cost magnitudes from secondary coverage; not line-verified against the primary tables — treat as approximate].*

### BARMER's own caveat on endpoints (the crux)
BARMER states in the report itself that the two actual CGM benefits — **severe-hypoglycaemia avoidance and HbA1c improvement** — *"werden in den Abrechnungsdaten der Krankenkassen nicht direkt ausgewiesen"* (are not represented in the funds' claims data; labs are not transmitted). **So the design could not observe the endpoints on which CGM's benefit is actually proven** (the IQWiG **Beleg** is on HbA1c + severe hypo). A claims-data analysis finding no benefit on hospital costs and doctor visits therefore cannot refute benefit on the unobserved endpoints; the proxies are not the endpoints on which benefit was shown. BARMER also concedes the trial evidence base was *"fast ausschließlich Typ-1."*

### BARMER's one legitimate point
The report flags a genuine **over-indication** signal: **~42% of its T2D CGM recipients had no intensified insulin therapy** — i.e. arguably outside the G-BA's own indication (which requires intensified insulin therapy). This is not a "CGM doesn't work" finding; it is a "CGM is being prescribed beyond the reimbursed gate" finding — and it cuts *for* phenotype-gated allocation, not against CGM.

### The replies
*(Focused reply summary: `barmer_2022_cgm_replies.md`.)*
- **AGDT (Arbeitsgemeinschaft Diabetes & Technologie der DDG)** — the first, most technical rebuttal (Schlüter, Freckmann, Ziegler; Aug–Sep 2022; DDG *Diabetes-Zeitung* 07-08/2022, *"CGM ohne echten Zusatznutzen?"*): physician-contact frequency is *"kein verlässlicher Parameter für die Stoffwechselkontrolle"*; benefit statements are impossible without separating ICT patients; **HbA1c, hypoglycaemia, quality of life and satisfaction were not examined**; lumping all diabetes hospitalisations (incl. COVID-19, 2020) creates *"ein erheblicher Selektionsbias."*
- **DDG + DGE joint statement** (8 Sep 2022; published in *Diabetologie und Stoffwechsel*, Thieme, **DOI 10.1055/a-1965-2949**): Prof. Andreas Neu (DDG president) — abandoning CGM would mean *"ins vergangene Jahrhundert zurückzufallen"*; Prof. Baptist Gallwitz — the cost comparison is *"fragwürdig"* (CGM costs little more than 6–8 test strips/day); Prof. Günter Stalla (DGE) — CGM lowers complication and acute-event risk; Dr. Guido Freckmann — hypoglycaemia alarms can be *"lebensrettend"*; Prof. Martin Merkel — assessment must include psychosocial factors. Joint warning against *"vorschneller und wissenschaftlich nicht haltbarer Beurteilungen"* motivated by cost. *(No separately published patient-body statement or single-author rebuttal could be verified; none is cited.)*

### Aftermath
**The G-BA reimbursement stood unchanged** — no entitlement was reduced. BARMER did not retract, but its operative demand was procedural (a device Nutzencheck), and the societies' concern was reputational: that the framing could be used to erode access. The controversy is policy/reputation, not a coverage change.

### Reading the episode
- CGM's benefit is proven on **glycaemic/safety** endpoints (IQWiG Beleg, RCTs), *not* on short-window claims cost. A claims-data "no benefit" result is what the design can produce given the unobserved endpoints; the endpoint-mismatch and latency argument is in `study_durations.md`. No cost benefit should be claimed that the German state itself did not establish (G-BA foregoing economy for lack of data, §2.5).
- The over-indication finding ("42% of T2D recipients without intensified insulin") shows phenotype imprecision of device possession as a marker; a CGM-based score would need to distinguish intensified-therapy, well-controlled users from mere device possession.
- The two findings do not conflict: IQWiG **Beleg** (benefit, proven on HbA1c + severe hypo) and the BARMER claims-data result (economy, unmeasured).

## Takeaways

1. **The reimbursement population is broader than the T1D evidence** (insulin-dependent DM incl. T2D by plausibility; no HbA1c gate) — dossier claims should stay T1D-anchored while the CGM-using population is wider.
2. **Cite the Beleg, not cost-effectiveness.** The state proved *benefit* and asserted *necessity*; it did **not** prove economy (no data). Overstating this invites the BARMER-type critique.
3. **The data-protection requirement (§3(6): treatment-only, manufacturer-inaccessible)** is a regulatory precedent relevant to privacy-by-design (legal reading not verified).
4. **The full decision is a five-document set, not "the IQWiG report."** For the question "what did the German state decide and on what basis," the Tragende Gründe is the citable source.

## Consumed by

- `../knowledge/regulatory/crs_data_law_stack.md` (legal / data protection); `iqwig_d12-01_2015_analysis.md` + `barmer_2022_cgm_replies.md` (IQWiG evidence and the Barmer episode).
- `../evidence_brief_mortality.md` / `../evidence_brief_reinsurance.md` (G-BA 2016 as the reimbursement milestone / era marker).
- `iqwig_d12-01_2015_analysis.md` (the evidence input), `study_durations.md` (the horizon caveat), `public_data.md` §Source 5.

## Cross-links

- Evidence input: `iqwig_d12-01_2015_analysis.md`.
- Endpoint-latency / horizon reasoning: `study_durations.md`.
- CGM uptake trajectory this decision drove: `cgm_uptake_global.md`.
