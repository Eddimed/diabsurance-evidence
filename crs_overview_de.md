# Der CGM-Risikoscore (CRS) — eine Übersicht

**Stand**: Arbeitsentwurf v1.0, 2026-11-29. Das Projekt zum CGM-Risikoscore ruht (kein Versicherer als Partner); der CRS ist ein **Konzept** und kein Produkt am Markt. Dieses Dokument fasst zusammen, was der CRS sein soll, wie er funktionieren würde und was dafür belegt ist. Es ist ein Auszug aus [`knowledge/actuarial/crs_calibration.md`](knowledge/actuarial/crs_calibration.md) und den beiden Briefs, keine eigene Argumentation; bei Abweichungen gelten die Quelldokumente.

## Die Idee in drei Sätzen

Menschen mit Typ-1-Diabetes (T1D) werden bei Risikoleben (RLV) und Berufsunfähigkeit (BU) meist nach pauschalen Tafeln und HbA1c-Bändern eingestuft. Ein kontinuierliches Glukosemonitoring (CGM) liefert viel mehr Information über die Einstellung als ein Laborwert. Der CRS macht daraus eine **Ampel (Grün, Gelb, Rot)**, die der Versicherer anstelle oder neben dem HbA1c nutzen könnte, um gut Eingestellte bessere Konditionen anzubieten.

## Wie es ablaufen würde

![Ablauf: Ein Mensch mit gut eingestelltem Diabetes nutzt ein CGM; die CGM-Daten gehen an die Plattform („ed“, Eddimed), die personalisierte Reports zurückgibt und einen CGM-basierten Risikoscore (Ampel) an den Versicherer weitergibt.](figures/crs_ablauf_skizze.png)

*Abbildung. Konzeptskizze: Mensch mit CGM → CGM-Daten → Plattform → Risikoscore an den Versicherer, personalisierte Reports zurück an die Person. Die Plattform ist im Konzept Eddimed. Eigene Zeichnung, erzeugt mit `plots/crs_ablauf_skizze.py`.*

1. **Einwilligung und Daten.** Die Person willigt ein, dass ihre CGM-Daten ausgewertet werden und das **Ergebnis** (aggregiert oder pseudonymisiert) an den Versicherer geht.
2. **Erster Score** bei Antragstellung, danach eine **halbjährliche Bestätigung** über die Vertragslaufzeit. Die CGM-Daten werden fortlaufend ausgewertet. Ein klassischer **HbA1c** wird in Abständen als Gegenprobe gegen Manipulation verlangt (CGM-Kennzahlen gegen den Laborwert).
3. **Rückmeldung an die Person.** Sie erhält personalisierte Reports und, bei Abweichungen, konkrete Hinweise und Angebote zur Prävention.

## Was gemessen wird

Die Kennzahlen folgen dem internationalen Konsens (ATTD 2019, in Deutschland übernommen durch die DDG-S3-Leitlinie *Therapie des Typ-1-Diabetes* 2023):

- **GMI** (Glucose Management Indicator): ein aus dem mittleren Glukosewert berechneter HbA1c-Äquivalent.
- **TIR / TITR** (Time in Range / Time in Tight Range): Anteil der Zeit im Zielbereich bzw. im engen Zielbereich.
- **TBR** (Time Below Range): Zeit im Unterzucker.
- **CV** (Variationskoeffizient): Schwankung der Glukosewerte.
- Dazu kommen **Komplikationsfreiheit**, die **Nutzung eines AID-Systems** (automatisierte Insulindosierung) und die **Tragezeit** des Sensors als Qualitätsmerkmale.

Siehe [`glossary.md`](glossary.md) für alle Abkürzungen.

## Die Ampel

Die Ampel orientiert sich an den **Therapiezielen der Leitlinien** und nicht an eigenen Schwellen. Maßgeblich sind der internationale Konsens zu CGM-Zielwerten (Battelino et al. 2019, ATTD), den die **DDG-S3-Leitlinie *Therapie des Typ-1-Diabetes* (2023)** übernimmt, und deren HbA1c-Empfehlungen.

| Kennzahl | Zielwert (Erwachsene mit T1D, nicht schwanger, kein erhöhtes Risiko) |
|---|---|
| Tragezeit des Sensors | ≥ 14 Tage mit ≥ 70 % aktiver Zeit |
| TIR (70–180 mg/dl) | **> 70 %** (entspricht etwa einem HbA1c von 7,0 %) |
| TBR (Unterzucker) | < 70 mg/dl: **< 4 %**; < 54 mg/dl: **< 1 %** |
| TAR (Überzucker) | > 180 mg/dl: **< 25 %**; > 250 mg/dl: **< 5 %** |
| CV (Variationskoeffizient) | **≤ 36 %** (bei Insulintherapie wird < 33 % vorgeschlagen) |
| HbA1c (DDG-Leitlinie) | **≤ 7,5 %** allgemein (Empfehlung 3-6); **≤ 6,5 %**, wenn ein niedriges intrinsisches Hypoglykämierisiko besteht (Empfehlung 3-7, schwächste Empfehlungsstufe) |

Quellen: [`evidence/battelino_2019_dc_tir_consensus_analysis.md`](evidence/battelino_2019_dc_tir_consensus_analysis.md) (§2.1); die DDG-Empfehlungen sind in [`research_question_variability_reanalysis_de.md`](research_question_variability_reanalysis_de.md) zitiert.

**Die Ampelfarben folgen daraus:**
- **Grün:** die Ziele werden erreicht (und es liegen keine Komplikationen vor).
- **Gelb:** einzelne Ziele werden verfehlt.
- **Rot:** Ziele werden wiederholt verfehlt.

**Hinweis:** Die Entwurfsbänder in den Briefs (zum Beispiel TITR ≥ 50 %, CV < 30 %) sind **strenger als die Leitlinie** und nicht kalibriert; sie stehen in [`evidence_brief_mortality.md`](evidence_brief_mortality.md) §3.2 und [`evidence_brief_reinsurance.md`](evidence_brief_reinsurance.md). Die genauen Schwellen sind offene Kalibrierungsarbeit ([`knowledge/actuarial/crs_calibration.md`](knowledge/actuarial/crs_calibration.md) §4). Die **Höhe der Zuschläge je Farbe bleibt bewusst offen:** Sie festzulegen ist Sache der Versicherer und Rückversicherer, die dafür vermutlich bessere Ansätze haben als dieses Dossier, das Evidenz und Rechenwege liefert, aber keine Preise vorgibt.

## Wie der Zuschlag wirken würde

Der CRS erfindet keine Prämie, sondern setzt einen **bedingten Verzicht auf den Diabeteszuschlag** um:

- Der Zuschlag für Diabetes wird gemeinsam mit den Aktuaren des Versicherers und des Rückversicherers festgelegt, ausgehend vom erwarteten Verlauf **ohne** CRS. Wie hoch er ist und wie er sich je Farbe abstuft, bleibt dieser Festlegung vorbehalten.
- **Grün:** halbjährliche Grün-Meldung an den Versicherer, der Zuschlag bleibt abbedungen.
- **Gelb:** der Versicherer wird informiert, der Zuschlag bleibt abbedungen. Es wird nach gemeinsamen Lösungen gesucht, um wieder dauerhaft in den grünen Bereich zu kommen.
- **Rot:** der Zuschlag fällt zurück auf das Niveau ohne CRS. Die Person erhält ein besonderes Kündigungsrecht (für Versicherung und Service) und Unterstützung, um zurückzukehren.
- **Zurück auf Grün** z.B. nach drei Monaten durchgehender Einhaltung.

Quelle: [`knowledge/actuarial/crs_calibration.md`](knowledge/actuarial/crs_calibration.md) §2–3, nach der Prozessbeschreibung des Autors.

## Was dafür belegt ist, und was nicht

**Belegt oder gut gestützt:**
- **Beobachtend, T1D:** Unter CGM-Nutzern hat eine Gruppe mit GMI ≥ 7 % **und** CV ≥ 36 % eine höhere Sterblichkeit als eine besser eingestellte Referenz (aHR 1,82; 1,16–2,86; Kim 2026). Die Referenz ist großzügig gewählt (erfüllt *mindestens ein* Ziel), die Nachbeobachtung kurz (median 1,6 Jahre).
- **Langzeit, T1D:** Je mehr beeinflussbare Risikofaktoren, desto höher die Sterblichkeit (0 / 1 / 2 / ≥ 3 Faktoren: HR 1,0 / 1,41 / 1,90 / 2,86; Wei 2025). Bei null Faktoren zeigt sich kein Exzess gegenüber der Allgemeinbevölkerung.
- **Randomisiert:** Intensive Einstellung senkt die Sterblichkeit (DCCT/EDIC, SMR 0,88 gegenüber 1,31).

**Nicht belegt:**
- **Es gibt keine Langzeitdaten, die CGM-Nutzung direkt mit Sterblichkeit oder Berufsunfähigkeit verknüpfen** ([`evidence/study_durations.md`](evidence/study_durations.md)).
- **Kims Vergleich gilt für CGM-Nutzer gegenüber Nicht-Nutzern**, nicht gegenüber der Allgemeinbevölkerung; ein Übertrag auf Deutschland ist offen (siehe [`evidence_brief_mortality.md`](evidence_brief_mortality.md) §4.5).
- **Die zentrale Behauptung ist nicht belegt:** Dass CGM-Kennzahlen *innerhalb* eines guten HbA1c-Bandes unterscheiden. Sie ist die Voraussetzung dafür, dass der CRS etwas leistet, was ein HbA1c-Tarif nicht kann. Die Frage ist ausgearbeitet in [`research_question_variability_reanalysis_de.md`](research_question_variability_reanalysis_de.md).
- **Die Preisfolgerung ist offen:** Selbst bei besserer Einstellung entspricht der „Allgemeinbevölkerung“ nicht die „Standardklasse“ eines Versicherers; auf die DAV 2008 T umgerechnet liegen die Paritätsergebnisse bei etwa 1,03–2,10 ([`knowledge/actuarial/hr_to_premium_bridge.md`](knowledge/actuarial/hr_to_premium_bridge.md) §2.1).
- **BU ist schwerer zu kalibrieren als RLV.** Es gibt keine Berufsunfähigkeitsdaten der CGM-Ära, die nach Einstellung getrennt sind.

## Datenschutz und Recht

Die Weitergabe setzt die Einwilligung der Person voraus (Art. 9 Abs. 2 lit. a DSGVO). Die rechtlichen Einordnungen in den Briefs (DSGVO, §213 VVG, §20 AGG) sind die Einschätzungen des Autors und **nicht juristisch geprüft**.

**Hinweis zur KI-Unterstützung.** Bei der Erstellung dieses Dokuments wurde Claude (Anthropic) eingesetzt; Zweck, Umfang und Verantwortung sind in der [README](README.md#ki-unterstützung) beschrieben.

## Weiterlesen

- Kalibrierung der Bänder: [`knowledge/actuarial/crs_calibration.md`](knowledge/actuarial/crs_calibration.md)
- Vom Hazard Ratio zur Prämie: [`knowledge/actuarial/hr_to_premium_bridge.md`](knowledge/actuarial/hr_to_premium_bridge.md)
- Mortalitäts-Brief (RLV): [`evidence_brief_mortality.md`](evidence_brief_mortality.md)
- BU-Brief: [`evidence_brief_reinsurance.md`](evidence_brief_reinsurance.md)
- Deutsche Kurzfassung: [`exec_brief_de.md`](exec_brief_de.md)
