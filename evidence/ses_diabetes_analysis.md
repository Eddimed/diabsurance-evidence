# Socio-economic status and T1D — evidence synthesis for CRS/BU underwriting

**Provenance:** literature synthesis from registry-confirmed / peer-reviewed primary sources; confidence is high on the sub-questions covered (SES→incidence, SES→outcomes/mediation). Three underwriting-relevant sub-questions (SES↔CGM access, SES↔occupation/BU, §20 AGG legal frame) were not covered by the initial search; SES↔CGM access is addressed by Auzanneau et al. 2021 (§3 below), while occupation/BU and AGG remain open.

**Register:** actuarial / epidemiological. **Scope discipline:** T1D-lead; T2D used only as contrast. German findings flagged **area-level (ecological)** where they are not individual-SES.

**Companion note:** for **Berufsunfähigkeit specifically**, SES is *not* the sharpest frame — the BU-native, actionable axis is **occupational class / physical job demand** (SES is the confounder sitting underneath it). See [`occupational_class_bu_analysis.md`](occupational_class_bu_analysis.md).

---

## TL;DR

A sharp asymmetry, load-bearing for the CRS question:

1. **T1D is *not* socially patterned the way T2D is.** T2D has a strong inverse SES gradient (Germany incidence IRR ~1.20–1.21 most-vs-least-deprived); **T1D incidence gradients are weak, small, and mixed-to-weakly-*positive*** (deprived = slightly more T1D), vanishing under adjustment in children. **Do not import the T2D gradient into T1D.**
2. **Once T1D is established, SES is a powerful outcome predictor** — ~2–3× mortality/CVD in the lowest-SES strata, a deprivation-mortality gradient *steeper* than in the non-diabetic population, 7.5–8.1-year LE gaps, roughly halved complication-free years.
3. **Pivotal for the CRS: glycemic control does *not* substantially mediate the SES→outcome gap.** Adjusting for time-updated HbA1c + BP + BMI + smoking attenuates the gradient only marginally — a large residual **direct** SES effect persists.

---

## 1. SES → T1D incidence/prevalence (registry-confirmed)

**T2D contrast (the reference gradient).** Germany 2014–2019 (GISD-based): most-vs-least-deprived quintile T2D incidence **IRR 1.20 (95% CI 1.14–1.27) men / 1.21 (1.14–1.27) women** — a clear inverse gradient. *[primary; PMC12273173]*

**T1D — categorically weaker and often absent:**
- **German DPV registry**, children/adolescents <18 (2020): crude incidence 31.9 vs 27.3/100,000 PY (very-high vs very-low deprivation) **disappears after adjustment for geographic location — RR 1.097 (0.977–1.231, p=0.116), n.s.** Prevalence gradient weak-positive: RR 1.092 (1.048–1.138). *[primary, registry; PMC10318564]*
- **German NRW ecological study** (du Prel/Rosenbauer/Holl 2007, children 0–14, 1996–2000): small **positive** area-deprivation gradient — linear **RR 1.06 per deprivation-class step (1.03–1.09)**; higher T1D risk in socially deprived, less densely populated areas. *[primary, ecological; 10.1007/s00125-007-0592-5 / PMID 17294165]*
- **Scotland** (Thomson 2023, SCI-Diabetes): under-15s show **no gradient — IRR 1.02 (0.93–1.12)**. But **adult-onset T1D shows an inverse gradient** (higher incidence in deprived): Q5-vs-Q1 (least/most) sex-adjusted **IRR 0.52 (0.47–0.58) at 15–29y, 0.68 (0.61–0.76) at 30–49y, 0.53 (0.46–0.61) at 50+y**. *[primary, registry; DME 10.1111/dme.15069]*
- **Wales** (SAIL 2008–2018): T1D prevalence +31% (0.38% vs 0.29%, p<0.001) and incidence +42% (16.80 vs 11.63/100,000/yr, p=0.040) in most-vs-least deprived. *[primary; ijpds.org/article/view/1387]*

**Read:** T1D's social patterning is weak, small, and — where present — runs the *same* (deprived-more) direction as T2D but at a fraction of the magnitude; age of onset matters (adult-onset shows a modest inverse gradient, childhood essentially none). **Underwriting implication: the T1D applicant pool is not heavily SES-selected at entry.**

## 2. SES → outcomes, and the mediation question (registry-confirmed)

**Mortality — 2–3× and steeper than the general population:**
- **Sweden NDR** (Rawshani 2015, 24,947 T1D adults, mean 6.0y FU): two lowest income quintiles ~2× fatal/non-fatal CVD/CHD/stroke and **~3× all-cause/CV death** vs highest — *"Low SES increases the risk of CVD and death by a factor of 2–3 in type 1 diabetes."* *[primary, registry; Diabetes Care 38(8):1518]*
- **Scotland** (McGurnaghan/Campbell 2020, 33,547 T1D, 3,802 deaths 2006–2015): most-vs-least-deprived mortality **RR 2.81 (men) / 2.86 (women)** in 2011–2015 — **steeper than the non-T1D population (2.06 / 1.66)**; diabetes amplifies the social mortality gap. *[primary, registry; PMID 31967666]*
- **Systematic review** (Scott 2017, T1D adults only): SES an independent mortality predictor in **9/10 studies** (Germany Mühlhauser HR 1.4 (1.1–1.8); Italy Gnavi HR 3.1 men / 4.4 women). *[primary review; PMC5425027]*

**Life expectancy / complication-free years** (Scotland SCI-Diabetes 2013–2018, period LE at age 50): most-vs-least-deprived (SIMD Q1 vs Q5) males **18.7 (17.5–19.9) vs 26.3 (24.5–28.1) = 7.5-yr gap**; females **21.2 (19.7–22.7) vs 29.3 (27.5–31.1) = 8.1-yr gap**. Complication-free years at 50: males 4.9 vs 9.3; females 5.3 vs 10.3 — **least-deprived spend ~2× as many years complication-free.** *[primary, registry; PLOS ONE pone.0271110]*

**Control gradient (partial explanation only):** low SES → poorer HbA1c persists even under universal reimbursement — Scott 2017 (9/12 studies; Nadas low-vs-high education 8.8 vs 7.9%, p=0.0006); Sweden (PLOS ONE 2018, ~11,947 T1D, higher education → lower HbA1c, p<0.001); German DPV children (2020) HbA1c 7.4% vs 7.7% (p<0.001, small/area-level); Scotland most-deprived 20% HbA1c **+8.0 mmol/mol (7.4–8.9)** vs least. *[primary; PMC5425027, pone.0199170, PMC10318564, PMC6647722]*

**⚠️ The pivotal mediation finding.** The SES→outcome gap is **only marginally attenuated** by adjusting for time-updated HbA1c, BP, BMI and smoking — *"SIMD differences in transition rates decreased marginally when controlling for … HbA1c, blood pressure, BMI, or smoking"* (Scotland PLOS ONE 2022). SES-complication gradients are independent of control in 6 studies after adjustment (Scott 2017). **Glycemic control does not substantially mediate the SES effect; a large residual direct SES effect remains.** *Caveat: adjustment is joint (HbA1c bundled with BP/BMI/smoking), so HbA1c's isolated mediation share is not cleanly quantified — the residual-direct-effect conclusion is directionally robust, not a precise decomposition.*

---

## 3. SES ↔ CGM access under G-BA reimbursement — the area-deprivation gradient closed by 2019 (Auzanneau 2021)

**Auzanneau et al. 2021** — DPV registry, **N=37,798 youth with T1D (<26 y)**, Germany 2016–2019; GIMD-2010 area deprivation, quintiles (Q1 least, Q5 most). *[primary, registry; J Diabetes Sci Technol 15(5):1059–1068; DOI 10.1177/19322968211028608; PMID 34253084. Full text read via PMC.]*

**The area-deprivation gradient in CGM access existed strongly right after G-BA 2016 but had *fully closed* by 2019:** least-vs-most-deprived (Q1 vs Q5) CGM odds ratio **1.85 (1.63–2.10) in 2016 → 1.52 (1.37–1.67) in 2018 → 0.97 (0.88–1.08) in 2019** (interaction deprivation×year p<0.001; 2019 trend p=0.460), while overall CGM use rose **17.9% → 70.3%**. Universal reimbursement + easier approval + user-friendly isCGM (reimbursed July 2019) equalised *area-level* access — the authors call this "encouraging" and contrast it with persisting US disparities.

**But two residual disparities persist in 2019, independent of area deprivation:**
- **Migration background** — CGM OR (no-migration vs migration) 1.79 (1.64–1.95) in 2016 → **1.30 (1.22–1.39) in 2019, still significant**; insulin-pump OR 1.36 (1.28–1.45) in 2019.
- **Sex** — girls higher pump use (2019 OR 1.25 (1.18–1.31)); no CGM sex difference.
- **AID** not covered (hybrid closed-loop only from 2018 in Europe).

**Read for the CRS confounding question:** for *area-deprivation* SES in Germany's reimbursement era (2019+), the CGM-**access** gradient is essentially gone — so recent *German* CGM→outcome associations are **not strongly access-confounded by area deprivation**. This is more reassuring than the persisting HbA1c-control gradient alone suggested: **access equalised even though outcomes/control still differ by SES** — consistent with the §2 mediation finding that SES acts through pathways *beyond* device access and control. Caveats: this is *youth/pediatric* (<26) and *area-level*; residual **migration-background** access disparity persists, and **adult-onset access, individual-SES, and sustained *use/benefit* (not just prescription)** remain unquantified for the adult T1D underwriting pool. Note also that **Kim 2026 is Korean** — Germany's 2019 access-equalisation does not transfer to the Korean context, so the Kim estimate's own access-equity is a separate question.

---

## 4. Comparison — SES ↔ smoking: the strongly-SES-patterned-but-accepted underwriting precedent

To calibrate the **smoker/non-smoker analogy** used for the CRS (occupation-independent modifier; `../evidence_brief_reinsurance.md` §2.3), compare the SES↔smoking gradient with the SES↔glycemic-control gradient.

**SES ↔ smoking is one of the strongest social gradients in behaviour.** Germany, current-smoking prevalence by education (RKI GEDA 2019/2020-EHIS): working-age **low-education ~46–47% (95% CI 34–58) vs high-education ~17–19% (13–26)** — a **~2.5–2.8× gradient** (65+ still ~1.9×). Overall German smoking fell 35.0% (1998) → 22.2% (2024), but the decline lags in low-education groups, so the social gradient has **if anything widened.** *[primary, registry-survey; RKI GEDA 2019/2020 — targeted acquisition, not part of the deep-research set]* And smoking is a **substantial mediator of the SES→mortality gap** (well-established social epidemiology).

**Contrast with SES ↔ glycemic control in T1D** (§2–§3): the control gradient is *weak* (DPV area-level HbA1c 7.4% vs 7.7%, ~0.3 pp) and glycemic control does **not** mediate the SES→outcome gap. On both axes that matter, control is far less SES-entangled than smoking:

| | SES ↔ smoking | SES ↔ glycemic control (T1D) |
|---|---|---|
| Social gradient | **strong** (~2.5× prevalence) | **weak** (~0.3 pp HbA1c, area-level) |
| Mediates the SES→mortality gap? | **yes, substantially** | **no** (gap survives HbA1c adjustment) |
| Underwriting status | **standard, accepted factor** (smoker/non-smoker tables) | (the proposed CRS) |

**The *a fortiori* argument (in the author's reading; the legal point has not been verified):** smoker/non-smoker is a widely used German underwriting factor despite smoking being strongly SES-patterned *and* a partial cause of the SES-mortality gap. A control-based CRS appears **less** SES-patterned than smoking and does **not** mediate the SES effect — so if pricing on smoking is regarded as permissible actuarial differentiation under §20(2) AGG, pricing on a CRS would be, on this reasoning, at least as defensible. This is an argument by analogy, not a legal finding; it should be checked by a lawyer.

---

## What this means for a CRS/BU approach

**1. T1D is not SES-selected at entry — a clean positive.** Unlike T2D, the CRS applicant pool is not systematically skewed by SES at diagnosis. The T2D inverse gradient must *not* be imported into T1D framing.

**2. The mediation finding is double-edged — and both edges matter for the CRS:**
- **✅ Relevant to the proxy-discrimination question (§20(2) AGG).** Because control does *not* mediate most of the SES effect, a control-based CRS would be largely **orthogonal to SES** — pricing on measured glycemic control is then not pricing on SES by proxy. In the author's reading this supports the *Versicherungsmathematik-Ausnahme* argument, and §4 extends it by analogy to smoking; the legal conclusion is not verified.
- **⚠️ Bounds what the CRS can achieve.** The CRS captures only the **control-mediated** slice of risk; a large **residual direct-SES risk is invisible to the CRS**. A Green-band applicant from a deprived background still carries excess mortality/BU risk the score does not see. A CRS would be a biomarker refinement, **not** a complete risk-stratifier.

**3. The confounding question is now partly answered — reassuring on area-deprivation access, open on the residuals.** Auzanneau 2021 (§3) shows Germany's universal reimbursement **closed** the area-deprivation CGM-*access* gradient by 2019 (Q1-vs-Q5 OR 1.85 → 0.97), so recent *German* CGM→outcome associations are **not strongly access-confounded by area deprivation**. But three qualifiers keep a residual SES-confounding risk alive: (i) the SES→outcome gap runs largely *beyond* access and control (§2 mediation), so equal access does not equalise outcomes; (ii) residual **migration-background** access disparity persists into 2019, and **adult / individual-SES / sustained-use** gaps are unquantified; (iii) **Kim 2026 is Korean**, so Germany's 2019 access-equalisation does not inherit to the Kim headline (aHR 0.38–0.44) — its own access-equity context is separate. Net: the *area-access* channel of SES-confounding is largely closed for Germany; the *outcome-pathway* and *cross-country* channels are not, so the Kim estimate should be cited as CGM-*associated*, not as a causal effect.

**4. Occupation-class link.** Occupation is simultaneously an SES proxy *and* the primary BU rating axis (berufsgruppenabhängige Tafeln) — so the occupation ~ SES ~ outcome confounding structure sits underneath the BU story (cf. `../evidence_brief_reinsurance.md` §2.3, occupation-class gap; the CRS is conceived as an occupation-independent modifier on the base table, to be validated for interaction).

---

## Open questions → highest-value primary sources to acquire next

1. ~~SES ↔ CGM/AID access under reimbursement~~ ✅ **acquired — Auzanneau et al. 2021 (§3): Germany's area-deprivation CGM-access gradient closed by 2019.** Residual open: *adult-onset* access, *individual*-SES (vs area-level), the persisting *migration-background* disparity, and sustained *use/benefit* vs prescription. Adjacent still-unread CGM/AID-disparity sources: `PMC8162452`, `PMC8914416`.
2. **SES ↔ occupation-class / Berufsunfähigkeit structure.** No verified T1D-specific SES→occupational-disability evidence retrieved. → Danish occupational-status × disability-retirement in diabetes *(academic.oup.com/eurpub 25/4/617)*; `PMC6448960`.
3. **§20(2) AGG / proxy discrimination frame.** How does pricing a control-biomarker score interact with the residual-direct-SES effect under the *Versicherungsmathematik-Ausnahme*? → **Lindholm, Richman, Tsanakas & Wüthrich 2022, *"Discrimination-Free Insurance Pricing"* (ASTIN Bulletin)** — the direct-vs-indirect (proxy) discrimination framework; SSRN 4436409; `PMC9264432`.
4. **German individual-level (not area-level) T1D SES→outcome data** — SOEP-linked / GEDA / DDZ (Tönnies–Rathmann) — to replace the ecological German incidence data and the Scotland/Sweden outcome anchors with domestic individual-level effect sizes. RKI *J Health Monit* 2023 Typ-1-Diabetes is a starting point (`edoc.rki.de …11127.2`).

## Scope caveats

- **Ecological vs individual:** German DPV/NRW incidence and the German-children HbA1c gradient are **area-level** (regional deprivation indices), not individual-SES — ecological associations, not individual causation.
- **Joint adjustment:** the mediation finding bundles HbA1c with BP/BMI/smoking; HbA1c's isolated share is not quantified.
- **Time-sensitivity:** several anchors predate the CGM/AID era (NRW 1996–2000; Sweden HbA1c 2010–2011; Scott review to 2016) — recent technology-era dynamics may differ.
- **T1D-specific:** the mortality/mediation anchors (Sweden NDR, Scotland SCI-Diabetes, Scott review) are T1D-specific and registry-confirmed — *not* generalised from T2D.

## Consumed by

- `../evidence_brief_reinsurance.md` §2.3 (occupation-class / confounding; SES-as-confounder of the CGM effect).
- CRS calibration work (residual-SES risk the CRS cannot capture; the Kim-effect SES-confounding caveat).
- The §20 AGG legal-framework discussion (`../evidence_brief_reinsurance.md` §5.3 / `../evidence_brief_mortality.md` §7.3) — proxy-discrimination question.

## References

*All are peer-reviewed / registry primary sources. Where the exact first author was not confirmed, a descriptive label + stable identifier is given (verifiable via the URL).*

**§1 — SES → incidence (T1D vs T2D contrast)**
1. Incidence, prevalence and care of type 1 diabetes in children and adolescents in Germany — time trends and regional socioeconomic situation (DPV registry, 2023). PMC10318564 — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC10318564/
2. du Prel J-B, Rosenbauer J, Holl RW, et al. (2007). Socioeconomic conditions and childhood type 1 diabetes incidence, North Rhine-Westphalia. *Diabetologia.* DOI 10.1007/s00125-007-0592-5 · PMID 17294165 — https://link.springer.com/article/10.1007/s00125-007-0592-5
3. [German T2D incidence socioeconomic gradient 2014–2019, GISD-based]. PMC12273173 — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12273173/
4. Thomson H, et al. (2023). Socioeconomic deprivation and type 1 diabetes incidence in Scotland (SCI-Diabetes). *Diabet Med.* DOI 10.1111/dme.15069 — https://onlinelibrary.wiley.com/doi/10.1111/dme.15069
5. [Wales T1D prevalence/incidence by deprivation, SAIL Databank 2008–2018]. *Int J Popul Data Sci.* — https://ijpds.org/article/view/1387

**§2 — SES → outcomes, mediation, control gradient**
6. Rawshani A, et al. (2015). Impact of Socioeconomic Status on Cardiovascular Disease and Mortality in Type 1 Diabetes (Swedish NDR). *Diabetes Care* 38(8):1518. — https://diabetesjournals.org/care/article/38/8/1518/31085/Impact-of-Socioeconomic-Status-on-Cardiovascular
7. McGurnaghan S / Campbell F, et al. (2020). Socioeconomic status and mortality in people with type 1 diabetes in Scotland 2006–2015. *Diabetologia.* PMID 31967666 — https://pubmed.ncbi.nlm.nih.gov/31967666/
8. Scott A, et al. (2017). Socioeconomic status and mortality/morbidity in type 1 diabetes — systematic review. PMC5425027 — https://pmc.ncbi.nlm.nih.gov/articles/PMC5425027/
9. [Scotland SCI-Diabetes — deprivation, life expectancy, complication-free years, and mediation by risk factors, 2022]. *PLOS ONE* e0271110 — https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0271110
10. [Sweden — education and HbA1c in type 1 diabetes, 2018]. *PLOS ONE* e0199170 — https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0199170
11. [Scotland — area deprivation and HbA1c in type 1 diabetes]. PMC6647722 — https://www.ncbi.nlm.nih.gov/pmc/articles/PMC6647722/

**§3 — SES ↔ CGM access under reimbursement**
12. Auzanneau M, Rosenbauer J, Maier W, et al. (2021). Heterogeneity of Access to Diabetes Technology Depending on Area Deprivation and Demographics Between 2016 and 2019 in Germany (DPV). *J Diabetes Sci Technol* 15(5):1059–1068. DOI 10.1177/19322968211028608 · PMID 34253084 · PMC8442190 — https://pmc.ncbi.nlm.nih.gov/articles/PMC8442190/

**§4 — SES ↔ smoking (comparison)**
13. RKI (2022). Smoking and passive smoke exposure — GEDA 2019/2020-EHIS. *Journal of Health Monitoring.* — https://www.rki.de/EN/News/Publications/Journal-of-Health-Monitoring/GBEDownloadsJ/Focus_en/JHealthMonit_2022_03_Smoking_Passive_Smoke_GEDA_2019_2020.pdf
14. [Health inequalities in Germany and in international comparison — trends over time]. PMC8864567 — https://pmc.ncbi.nlm.nih.gov/articles/PMC8864567/
15. [Socioeconomic inequalities in smoking prevalence and intensity in Germany 1998–2024]. *medRxiv* 2026 (preprint; abstract only) — https://www.medrxiv.org/content/10.64898/2026.06.12.26355514v1

**Open sources (not yet retrieved)**
16. Further CGM/AID access-disparity sources: PMC8162452 — https://pmc.ncbi.nlm.nih.gov/articles/PMC8162452/ ; PMC8914416 — https://pmc.ncbi.nlm.nih.gov/articles/PMC8914416/
17. Lindholm M, Richman R, Tsanakas A, Wüthrich MV (2022). Discrimination-Free Insurance Pricing. *ASTIN Bulletin* — https://www.cambridge.org/core/journals/astin-bulletin-journal-of-the-iaa/article/discriminationfree-insurance-pricing/ED25C4053690E56050F437B8DF2AD117 *(for the §20 AGG / proxy-discrimination frame)*
