# Occupational class — the BU-native rating axis (vs SES) — evidence synthesis

**Provenance:** evidence synthesis from 8 peer-reviewed register sources; all findings are **peer-reviewed register cohorts**. **T1D-thinness is the dominant caveat** — see the flags on every finding.

**Register:** actuarial / occupational-epidemiology. **Companion to [`ses_diabetes_analysis.md`](ses_diabetes_analysis.md):** that note covers **SES** (the confounder layer, mortality-relevant, proxy-discrimination frame); *this* note covers **occupational class** — the **BU-native rating axis** underneath which SES sits.

---

## Conceptual lead — why occupational class, not SES, is the BU axis

Berufsunfähigkeit (and Erwerbsminderung) is defined as **inability to perform the specific insured occupation**. A physically demanding job therefore crosses the disability threshold at a *lower* level of somatic impairment than a sedentary one — the same knee osteoarthritis is berufsunfähig for a Bauarbeiter, not for a Büroarbeiter. So the causally-correct, actionable axis is **occupation class expressed as physical job demand (and job control)** — precisely what German BU rating already uses (Deutsche Rück / DAV *berufsgruppenabhängige Tafeln*). **SES (education/income) sits underneath as a correlated confounder**, not the mechanism. Layer 1 establishes occupation as the axis; **Layer 2 poses the decisive question — does the CRS's diabetes modifier combine with occupation *multiplicatively* (independent) or *interactively*?**; an upstream layer adds context.

## Layer 1 — occupation class carries disability-pension signal *separable from SES* (general workforce)

- **Physical workload + job control are independent disability-pension drivers after adjusting for education.** Swedish SWIP register (Falkstedt et al., **n=1,804,242** workers 44–63, 2010–2019): high-vs-low **physical workload** all-cause disability-pension **aHR 1.77 (95% CI 1.69–1.85) men / 1.83 (1.76–1.90) women**; low-vs-high **job control** aHR **1.49 (1.44–1.55) / 1.52 (1.47–1.57)** — adjusted for age, education, civil status, birth country, prior psychiatric hospitalisation, unemployment. That these survive education adjustment is the mechanistic warrant for pricing on Berufsgruppe, not SES. *[primary, registry; PMC10361844, PMC10546609. **Flag: general workforce — no diabetes/T1D/CGM/smoking strata.**]*
- **The axis is *modifiable*, not a fixed SES marker.** SWIP cohort (n=359,453): moving from the highest physical-workload quartile to any lower quartile roughly **halved** disability-pension risk — all-cause **HR 0.59 (0.46–0.77) men / 0.63 (0.52–0.76) women**; musculoskeletal-DP 0.52 / 0.61. *[primary, registry; PMC10546609. Flag: general workforce.]*

## Layer 2 — the decisive question: is occupation × diabetes *multiplicative* (independent), or *interacting*?

**This — not the size of either gradient — determines the form a CRS-type BU modifier could take.** If occupation risk and diabetes risk combine **independently (multiplicatively)**, the CRS can be a clean **occupation-independent modifier** on the Berufsgruppe base table (the §2.3 framing — like a smoker/non-smoker factor). If they **interact**, the diabetes/CRS modifier is *not* occupation-independent and would need occupation-class-specific calibration.

**The evidence does not settle it.** None of the retrieved sources cleanly tests occupation×diabetes independence: the Danish excess-fraction compares *elementary-with-diabetes vs professionals-without-diabetes* (conflating the two effects); the SWIP physical-workload hazards carry no diabetes strata; Sørensen's T1D/T2D hazards are diabetes-vs-control, not occupation-stratified. **The multiplicativity assumption is therefore untested** — the pre-specified *CGM × occupation-class* effect-modification test in [`../research_proposal_cgm_bu_gkv.md`](../research_proposal_cgm_bu_gkv.md) is the right instrument.

**There is a mechanistic prior for *super-multiplicative interaction*, not independence.** The diabetic complications that drive BU (neuropathy, diabetic foot syndrome, musculoskeletal, circulatory) impair *physically demanding* jobs more consequentially — the same complication crosses the BU threshold for a Bauarbeiter but not a Büroarbeiter. This is the very asymmetry that makes BU occupation-*defined* in the first place, and it mirrors Fig. 10 (the independent diabetes effect concentrates in the circulatory/musculoskeletal — physical — pathways). **So for diabetes-BU, occupation-independence is a *less safe* assumption than the smoker/non-smoker mortality analogue** (where multiplicativity is established practice): it is the load-bearing, **testable default**, not a fact.

**Supporting context (demoted from the earlier framing):**
- *Occupation is the base axis.* The occupation gradient is dominant among diabetics — Danish **excess fraction 47.7% (95% CI 0.431–0.521)** of disability-retirement attributable to the occupational-status gradient (Cleal et al. 2015, n=29,210 employees with diabetes). *[Eur J Public Health 25(4):617. Flag: all-diabetes; the comparison conflates occupation and diabetes, so it does not test independence.]*
- *T1D does not separate from T2D on this endpoint → any separator would have to come from within-T1D resolution (untested).* T1D disability-pension **aHR women 1.90 (1.46–2.46), men 2.09 (1.38–3.18)** ≈ T2D **1.78 (1.62–1.96) / 2.11 (1.86–2.40)** (Sørensen, Danish registers 1994–2011). *[PMID 31811666. Flags: small T1D subgroup n=431 → wide male CI; outcome is *førtidspension* — an EM-Rente-style state pension, not private VVG/ALB-BU.]* The diabetes-type contrast carries no separating signal in these data; whether glycaemic/complication resolution does is untested.

## Upstream context — occupation is also a diabetes-incidence axis (T2D)

Beyond the disability-threshold role, occupation-as-physical-demand is also a *diabetes-incidence* axis: Swedish drivers/manufacturing/cleaners ~3× the T2D incidence of university teachers (Carlsson, PMC6890587; SIR manufacturing men 1.49 / women 1.80; PAR ~46%/45%); German Gutenberg Health Study (Mainz) food-processing 10-yr T2D incidence 20.7% (SIR 3.0, 1.8–4.7) vs 6.9% (Bauer, BMC Public Health 2025). *[T2D only — not the T1D population of interest; a supporting-context observation, not load-bearing.]*

*(A smoking × diabetes interaction on work-disability trajectory (Virtanen 2015) was considered and dropped — a second-order effect, type-unspecified, and not needed for the occupation-axis thesis. The first-order smoking underwriting precedent lives in `ses_diabetes_analysis.md` §4.)*

## Terminology — the precise axis

The disability studies operationalise occupational class via **occupation-based schemas** (ISCO major groups; **EGP / ESeC** class schemas; professional→elementary skill hierarchies); the physical-demand studies add **job-exposure-matrix (JEM)** dimensions — **physical workload** and **decision authority / job control** — that are *independent of nominal SES*. These map onto the German actuarial **Berufsgruppe / Berufsklasse** concept (Deutsche Rück / DAV BU tables). *No single source provides an ISCO ↔ German-Berufsgruppe ↔ DAV-BU-table crosswalk — that mapping is an open piece of work, not a cited fact.*

---

## What this means for a CRS/BU approach

1. **Three separated pricing components** *(distinct from the evidence Layers 1–2 above; see §2.3 of the BU brief)*: **Berufsgruppe / physical job demand = the base rating table** (the reinsurer's Bauarbeiter-vs-Büroarbeiter question); **SES = the confounder underneath** (`ses_diabetes_analysis.md`); **CRS = the health modifier on top.** Occupation is a *live, modifiable* axis (Layer 1) — the base table's job — not something the CRS re-derives. **But whether that CRS modifier is truly occupation-*independent* (multiplicative) or must *interact* with occupation class is the load-bearing, still-untested question (Layer 2), with a mechanistic prior for interaction; the research proposal pre-specifies the effect-modification test.** *(Verified against the primary source: DAV-BU-RGen 2021 §6.6.2 lists **Berufsgruppe** as a Best-Estimate risk factor but **not smoker status** — the mortality⇄BU rating-axis asymmetry, i.e. smoker/non-smoker is a mortality table axis but occupation is the BU one, is documented in `../knowledge/actuarial/dav_bu_tables.md`.)*
2. **T1D≈T2D on the disability endpoint points toward within-T1D resolution.** Because the diabetes-type contrast does not separate disability-pension risk in the Danish data (small T1D subgroup), identifying a lower-risk T1D subgroup on the BU side would have to rest on **within-T1D biomarker resolution** — which a CRS would attempt, but which is untested for BU. The occupation gradient (EF 47.7%) is the base table; the CRS refines *within* it.
3. **The modifier precedent lives next door.** The structure proposed for the CRS — a health modifier layered on the occupation base table — is underwritten by the smoker/non-smoker *a fortiori* argument in `ses_diabetes_analysis.md` §4 (a first-order, SES-patterned-but-accepted factor), not by any second-order smoking×diabetes interaction.

## Open questions → acquisition targets (T1D + German gaps)

- ~~CGM/AID × occupational disability + safety-sensitive occupations / Fahreignung~~ ✅ **addressed → [`cgm_fahreignung_occupation_analysis.md`](cgm_fahreignung_occupation_analysis.md).** CGM is recognised in the German driving-fitness guidelines (BASt/FeV) as a *Kompensation* instrument for the hypo-awareness gate (de facto T1D-lead); Gruppe-2 professional driving + Polizeivollzugsdienst remain gated; but the accident-*outcome* is officially unproven (DDG S2e-Leitlinie 2025). **Residual open:** DDG Betriebsärzte-Leitfaden restriction list, EASA aviation, real-world crash / hypo-while-driving CGM-vs-BGM data, and any German BU-insurer Berufskraftfahrer-insulin loading.
- **German actuarial primary sources** — no figures from **Deutsche Rück *berufsgruppenabhängige* BU-Tafeln** or **DAV BU-Rechnungsgrundlagen (2021)** retrieved here (cf. `../knowledge/actuarial/dav_bu_tables.md`).
- **RKI/GEDA occupation-by-smoking German prevalence** (to quantify the smoking×occupation confounding in a German population).
- **DPV registry** occupational/employment/disability variables (natural home for German T1D-specific occupation data, if captured).
- **Pure-T1D occupation-disability gradient slope** — all gradient evidence (Danish EF, Swedish/German incidence) is all-diabetes/T2D; no study isolates the slope within a T1D-only cohort.
- **Definitional bridge** *førtidspension / SGB-VI Erwerbsminderung* → *VVG/ALB-BU 50%-threshold* — to upgrade Sørensen's state-pension estimate to a private-BU-relevant one (these are distinct legal constructs: SGB VI Erwerbsminderung is a state-pension test; BU under VVG/ALB-BU is a private-contract test).

## Scope caveats

- **T1D-thin:** the *only* genuinely T1D-specific disability estimate is Sørensen (small n=431, wide CIs, EM-Rente-style outcome). All occupation-gradient, smoking-interaction, work-disability-trajectory and incidence evidence is **all-diabetes or T2D-dominant** — T1D magnitude cannot be isolated from it.
- **General-workforce mechanism:** Layer 1 (the SES-separable physical-demand signal) is general-population, not diabetes-specific.
- **EM-Rente ≠ private BU:** the register outcomes are state disability pensions; the private-BU 50%-threshold is a different construct (see the Erwerbsminderung vs VVG/ALB-BU distinction above).

## Consumed by

- `../evidence_brief_reinsurance.md` §2.3 (occupation-class gap → this is the evidence layer beneath it).
- [`ses_diabetes_analysis.md`](ses_diabetes_analysis.md) (SES = the confounder underneath this axis).
- `../knowledge/actuarial/dav_bu_tables.md` (the Berufsgruppen base table; the ISCO↔Berufsgruppe↔DAV crosswalk is still open).
- `../knowledge/invalidity/` (BU-cause structure; the muskuloskelett bucket carries the physical-demand mechanism).

## References

*All are peer-reviewed register cohorts. Where the exact first author was not confirmed, a descriptive label + stable identifier is given (verifiable via the URL).*

**Layer 1 — occupation class / physical demand → disability pension (general workforce)**
1. Falkstedt D, et al. Physical workload, job control and disability pension (Swedish SWIP register, n≈1.8 M). PMC10361844 — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10361844/
2. Badarin K, Hemmingsson T, Almroth M, Falkstedt D (2022). Does a change to an occupation with a lower physical workload reduce the risk of disability pension? A cohort study of employed men and women in Sweden. *Scand J Work Environ Health* 48:662–671. PMC10546609 — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10546609/

**Layer 2 — occupation & diabetes → disability retirement**
3. Cleal B, Poulsen K, Hannerz H, Andersen LL (2015). A prospective study of occupational status and disability retirement among employees with diabetes in Denmark. *Eur J Public Health* 25(4):617–619. — https://academic.oup.com/eurpub/article/25/4/617/2399145
4. Sørensen J, et al. Type 1 / type 2 diabetes and disability pension — Danish national registers 1994–2011. PMID 31811666 — https://pubmed.ncbi.nlm.nih.gov/31811666/

**Upstream context — occupation → T2D incidence**
5. Carlsson S, et al. Occupation and type 2 diabetes incidence in Sweden 2006–2015. PMC6890587 — https://pmc.ncbi.nlm.nih.gov/articles/PMC6890587/
6. Bauer J, et al. (2025). Occupation and 10-year type 2 diabetes incidence (Gutenberg Health Study, Mainz). *BMC Public Health.* DOI 10.1186/s12889-025-21732-5 — https://bmcpublichealth.biomedcentral.com/articles/10.1186/s12889-025-21732-5

**Open sources (not yet retrieved)**
7. Deutsche Rück *berufsgruppenabhängige* BU-Tafeln; DAV BU-Rechnungsgrundlagen (2021) — see `../knowledge/actuarial/dav_bu_tables.md`.
8. FeV Anlage 4 (Fahreignung bei Diabetes / Hypoglykämie) + aviation-medical fitness — the CGM × safety-sensitive-occupation gap (no source retrieved).
