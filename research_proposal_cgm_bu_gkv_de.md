<!-- Deutsche Arbeitsübersetzung von research_proposal_cgm_bu_gkv.md (Stand 2026-11-29). Maßgeblich bleibt das englische Original; bei Änderungen dort ist diese Fassung nachzuziehen. -->

# Forschungsvorschlag

## CGM-Nutzung und Berufsunfähigkeitsrisiko bei Typ-1-Diabetes:
## Eine retrospektive Kohortenstudie mit deutschen Abrechnungsdaten

**Vorgeschlagen von**: Dr. Bernd Reinhold (Diabsurance), diabsurance.de – **offen für jede Forschungsgruppe**, die ihn aufgreifen möchte; an den Vorschlag ist keine Zusammenarbeit geknüpft  
**Stand**: Arbeitsstand v1.0, 2026-11-29. Das Projekt zum [CGM-Risikoscore (CRS)](crs_overview_de.md), aus dem die Frage stammt, ruht (kein Versicherer als Partner); der Vorschlag wird zur Nutzung durch andere veröffentlicht.  
**Geeignete Leitung**: ein/e Epidemiolog:in für Abrechnungsdaten / Versorgungsforschung als akademische Studienleitung – die antragstellende Person am FDZ, die das Ethikvotum hält und die Analyse durchführt  
**Weitere Beteiligte**: DRV Bund (Verknüpfung der Rentendaten); nachgelagerte Nutzer: DAV, BU-Versicherer, G-BA; Förderer wie das Bundesforschungsministerium / Horizon Europe  
**Datenquellen**: FDZ Gesundheit (BfArM), Forschungsdatenzentrum der DRV  
**Zitieren**: Teil des Evidenzdossiers (Version 1.0), DOI [10.5281/zenodo.24664563](https://doi.org/10.5281/zenodo.24664563) · Repository: <https://github.com/Eddimed/diabsurance-evidence>  

---

### Hintergrund

In der Maklerpraxis des Autors werden Menschen mit Typ-1-Diabetes (T1D) bei der Beantragung einer privaten Berufsunfähigkeitsversicherung (BU) in Deutschland mit Risikozuschlägen von etwa 150–200 % oder mit Ablehnung konfrontiert. Das ist Praxiserfahrung ohne veröffentlichte Quelle und könnte systematischer untersucht werden. Diese pauschale Risikoeinstufung beruht auf bevölkerungsbezogenen versicherungsmathematischen Tafeln, die nicht nach der Qualität der glykämischen Einstellung unterscheiden. Auch die Grundlagen bestehender diabetesspezifischer Angebote sind nicht öffentlich; ein diabetesspezifisches BU-Angebot (myLife Diabetes-BU) wurde nach Angaben der Stiftung Warentest (test.de, 03.06.2021) im April 2020 eingeführt, also vor der breiten Nutzung automatisierter Insulindosierung. Angesichts rasant fortschreitender Diabetes-Technologie ist das eine verpasste Chance.

Gleichzeitig hat der G-BA 2016 beschlossen, Echtzeit-CGM für Menschen mit insulinpflichtigem Diabetes zu finanzieren (Beschluss vom 16.06.2016). Grundlage war der IQWiG-Abschlussbericht D12-01 (IQWiG-Berichte Nr. 289, 2015), der für Erwachsene einen Nutzen bei HbA1c und schweren Hypoglykämien belegte; die Evidenz gilt für einen Zeitraum von 6 bis 12 Monaten. Ob sich dies in einer niedrigeren Inzidenz von Berufsunfähigkeit niederschlägt, ist unseres Wissens bislang nicht untersucht worden. Dasselbe Übertragungsproblem begrenzt die Mortalitätsevidenz: Der einzige direkte Vergleich von CGM-Nutzern und Nicht-Nutzern (Kim 2026, Korea) lässt sich ohne ungeprüfte Annahmen nicht auf Deutschland übertragen, wo die meisten Erwachsenen mit T1D inzwischen CGM nutzen (siehe `evidence_brief_mortality.md` §4.5). Deutsche Daten zu CGM-Nutzern und Nicht-Nutzern fehlen bei beiden Endpunkten.

### Forschungsfrage

Haben T1D-Patienten, die CGM nutzen, niedrigere Raten von Berufsunfähigkeit und langfristiger Arbeitsunfähigkeit als T1D-Patienten mit konventioneller Selbstkontrolle (SMBG), nach Adjustierung für Alter, Geschlecht, Beruf, Diabetesdauer und Ausgangs-HbA1c?

### Studiendesign

**Typ**: Retrospektive Kohortenstudie  
**Population**: Erwerbstätige Erwachsene im Alter von 18–55 Jahren mit T1D (ICD-10 E10), identifiziert in den Daten des FDZ Gesundheit  
**Exposition**: CGM-Verordnung (Hilfsmittelnummer, §33 SGB V) als Marker für CGM-Nutzung; Vergleichsgruppe: nur SMBG  
**Stratifizierung**: Ausgangs-HbA1c (<7 % / 7–9 % / >9 %), Insulinapplikation (Pumpe vs. MDI)  
**Vorab spezifizierter Test auf Effektmodifikation**: CGM × Berufsklasse (manuell / nicht-manuell, aus den DRV-Berufsgruppen) – prüft, ob der CGM-Effekt *berufsunabhängig* ist (die Annahme eines relativen Modifikators nach Raucher/Nichtraucher-Art, auf der der CRS beruht) oder mit dem Beruf *interagiert*. Der Beruf selbst ist die Einstufungsachse der BU-Basistafel, **kein** CRS-Stratifizierer; diese Analyse prüft nur, ob der Modifikator unverändert über die Klassen hinweg angewandt werden kann  
**Primärer Endpunkt**: Erwerbsminderungsrente (DRV-Daten, ICD-verknüpft); sekundärer Endpunkt: Krankengeld-Dauer >6 Monate (GKV-Daten, §44 SGB V)  
**Beobachtungszeitraum**: 2016–2026, soweit die Daten reichen – möglichst viele Jahre (Nutzung des G-BA-Erstattungsbeschlusses von 2016 als Quelle für Unterschiede im Zugang; die Zuteilung von CGM innerhalb der erstattungsberechtigten Population ist nicht zufällig)  
**Analyse**: Propensity-Score-gematchte Überlebenszeitanalyse; latente Verlaufsmodellierung der HbA1c-Kontrolle im Follow-up  

### Datenlimitationen

Das Design ist durch das begrenzt, was deutsche Routine-Abrechnungsdaten strukturell enthalten. Diese Grenzen müssen vorab benannt werden – sie prägen sowohl den Analyseplan als auch die Belastbarkeit jeder kausalen Aussage.

- **Die CGM-Exposition ist eine Verordnungs-Näherung, ohne CGM-Kennzahlen.** Die Exposition ist ein abgerechnetes CGM-Hilfsmittel (§33 SGB V), also *dass* ein CGM verordnet bzw. erstattet wurde, verwendet als Marker für „nutzt CGM“. Die **individuellen CGM-Kennzahlen, die die glykämische Qualität definieren (GMI, TIR, TITR, TBR, CV), sind in Abrechnungsdaten nicht enthalten** – sie liegen auf dem Gerät und in der Diabetologie-Software (LibreView, Clarity, AGP-Berichte), nie in §303-Abrechnungssätzen. Die Studie prüft daher *CGM-Nutzung als Näherungsgröße für engagiertes Selbstmanagement* oder *Biofeedback*, **nicht** den abgestuften Effekt der glykämischen Einstellungsqualität. Fehlklassifikation tritt in beide Richtungen auf: Eine Verordnung belegt keine dauerhafte Nutzung, und die SMBG-Vergleichsgruppe kann nicht erfasste CGM-Nutzung außerhalb der GKV-Erstattung enthalten.

- **HbA1c-Werte sind nicht in den §303-Abrechnungsdaten enthalten.** Routine-Abrechnungsdaten erfassen, *dass* ein Labor abgerechnet wurde (EBM-Ziffer), nicht das numerische Ergebnis. Die Stratifizierung nach Ausgangs-HbA1c (<7 % / 7–9 % / >9 %) und die Modellierung des HbA1c-Verlaufs **erfordern daher eine zusätzliche Datenquelle** – DMP-Dokumentation (strukturierte HbA1c-Felder) oder eine Verknüpfung mit Labordaten –, die bereits bei der Antragstellung gesichert werden muss. Ohne diese Verknüpfung ist eine HbA1c-Adjustierung allein aus Abrechnungsdaten nicht möglich, und dem Propensity-Modell fehlt sein wichtigster klinischer Confounder.

- **Residuelles Confounding durch Indikation und Verhalten.** Die CGM-Verordnung korreliert mit Technikaffinität, Gesundheitsengagement und Versorgungssetting. Selbst bei Propensity-Matching auf die beobachtbaren Kovariaten (Alter, Geschlecht, Beruf, Diabetesdauer, Insulinapplikation, Komorbiditätscodes) vermischt der geschätzte Effekt die Technologie mit der Selbstselektion derjenigen, die sie erhalten und dauerhaft nutzen. Das ist dem Näherungsdesign inhärent und begrenzt die Aussage auf *Assoziation*, nicht auf belegte Kausalität – der G-BA-Erstattungsbeschluss von 2016 als Quelle für Unterschiede im Zugang mildert dies, hebt es aber nicht auf, weil die Zuteilung innerhalb der erstattungsberechtigten Population nicht zufällig ist.

- **Granularität der Endpunktverknüpfung.** Erwerbsminderungsrente (DRV) und Krankengeld >6 Monate (GKV §44) sind ICD-verknüpfte administrative Endpunkte; die Zuordnung einer EM-Rente speziell zum Diabetes gegenüber einer komorbiden Ursache hängt von der Kodierpraxis ab, und die beiden Datenhalter (FDZ Gesundheit, DRV-FDZ) müssen auf Pseudonymebene verknüpft werden, was der Vorschlag ausdrücklich vorsehen muss.

*Konsequenz:* Dieselbe strukturelle Lücke wiederholt sich im gesamten Ökosystem – die Biomarker-Auflösung, auf die der CRS (CGM-Risikoscore) angewiesen ist (TIR/TBR/CV), existiert nur in der CGM-Datenschicht, nicht in Routine-Abrechnungsdaten oder bestehenden Voranfrage-Kanälen (vgl. `evidence/public_data.md` Quelle 4 zur reinen HbA1c-Risikovoranfrage von myLife). Diese Studie kann die *Richtung* des CGM-Signals auf die Inzidenz von Berufsunfähigkeit validieren; der *abgestufte* Biomarker-Effekt, auf dem das Produkt seine Preise aufbaut, erfordert einen zusätzlichen CGM-Datenpfad.

### Designvarianten: Biomarker-Erweiterung

Die Aufnahme individueller CGM-Kennzahlen (GMI, TIR, TITR, CV) ist **keine inkrementelle Ergänzung dieses Designs, sondern ein Wechsel der Datenarchitektur** und wird besser als zweite Phase verfolgt, statt in Phase 1 eingebaut zu werden. Die Begründung bestimmt Machbarkeit, Zeitplan sowie den Ethik- und Datenschutzpfad.

**Warum es architektonisch und nicht inkrementell ist.** Das reine Abrechnungsdaten-Design (dieser Vorschlag) ist gerade deshalb schnell und mit geringem Aufwand verbunden, weil es auf abgeschirmte gesetzliche Sekundärdaten (FDZ Gesundheit §303, DRV-FDZ) ohne Patientenkontakt und ohne individuelle Einwilligung zurückgreift. CGM-Biomarker finden sich in diesen Datensätzen nirgends – sie liegen in Geräte-/Herstellerclouds (LibreView, Clarity, CareLink) und in klinischen Registern, vor allem im **DPV**, das HbA1c und zunehmend CGM-/AGP-Kennzahlen führt. Sie zu erreichen bedeutet, eine **dritte, unabhängig kontrollierte Quelle auf Individualebene** zu verknüpfen, womit jede vereinfachende Eigenschaft des Basisdesigns entfällt.

**Die tragende offene Frage (vor der Planung zu klären).** §303-SGB-V-Daten sind zweckgebunden (§303e) und strukturell gegen die Verknüpfung mit externen Individualdaten abgeschirmt. Ob DPV-/Geräte-Biomarker überhaupt mit der FDZ-Kohorte verknüpft werden dürfen, ist eine **Rechtsfrage mit einem realistischen „Nein“** – verbindlich mit BfArM/FDZ Gesundheit zu klären, bevor irgendein Biomarker-Design festgelegt wird. Ist die Verknüpfung untersagt, muss die Biomarker-Studie **auf das Register umschwenken** (DPV ↔ DRV) und das FDZ aufgeben – eine *andere* Studie, mit der Zentrumsselektion des DPV (tertiäre Zentren) und der uneinheitlichen Vollständigkeit der CGM-Kennzahlen als Preis für den Zugang zu den Kennzahlen.

**Was sich ändert, kompakt:**

| Dimension | Phase 1 (dieser Vorschlag – CGM als Näherungsgröße) | Phase 2 (Biomarker-Erweiterung) |
|---|---|---|
| Datenquellen | 2, gesetzlich | 3+, eine ohne automatische Übermittlungsgrundlage |
| Rechtsgrundlage | §303e SGB V, §75 SGB X – keine Einwilligung | Broad Consent oder Art. 9(2)(j) DSGVO + Landesdatenschutzbeauftragte; **DSFA (Art. 35) erforderlich** |
| Ethikvotum | Leicht (retrospektive Sekundärdaten; Einwilligungsverzicht plausibel) | Substanziell – umfangreiche verknüpfte Gesundheitsdaten, größere Re-Identifikationsfläche, voraussichtlich mit Auflagen/mehreren Runden |
| Verknüpfung | Pseudonymebene FDZ↔DRV | + Vertrauensstelle / Record Linkage über unabhängige Verantwortliche |
| Analyse | Assoziation mit Näherungsgröße | **Dosis-Wirkung über TIR-/CV-Bänder** – die Evidenz, die die CRS-Bandpreisgestaltung braucht |
| Zeitplan | ca. 30–42 Monate | **+12–24 Monate**, zuzüglich Stillstandsrisiko bei der §303-Verknüpfungsfrage |
| Fördervolumen | Schlanke Verknüpfungsstudie | Größenordnung von Bundesforschungsministerium und Horizon (Datenmanagement, DSFA, Recht, Verknüpfungsinfrastruktur) |

**Empfohlene Reihenfolge.** Phase 1 als schnelles, robustes Fundament durchführen, das die *Richtung* des CGM-Signals etabliert und die Glaubwürdigkeit für die Phase-2-Arbeit schafft; die Biomarker-Dosis-Wirkung als **separat finanziertes Phase-2-Modul** verfolgen (DPV-verankert oder über eine Herstellerpartnerschaft, ggf. als eingebettete Teilkohorte), damit die Basisstudie nicht gefährdet wird.

### Angrenzende Studie (eigenständig und deutlich günstiger): aktuelle deutsche SH- und DKA-Raten bei Erwachsenen

**Die Lücke.** Der gesamte Strang der akuten Mortalität (Chain B) im Dossier stützt sich auf **Baselines aus der Zeit vor der Technologie**. Die einzigen vorliegenden deutschen Erwachsenenwerte sind:

| Endpunkt | Quelle | Datenfenster |
|---|---|---|
| Schwere Hypoglykämie, 21–40 J. **29,9** / 41–60 J. **38,1** pro 100 PJ | Schütt 2012 (DPV) | Stand **September 2010** |
| DKA-Aufnahmen, Erwachsene **2,5** (95-%-KI 2,1–3,0), 18–30 J. **4,03** pro 100 PJ | Kalscheuer 2019 (DPV) | **2000–2016** |

Beide liegen vor einer nennenswerten CGM-Verbreitung, und beide liegen gänzlich vor AID. Deutschland ist von ca. 15 % CGM-Nutzung bei Erwachsenen 2017 auf **>80 % im Jahr 2024** gekommen (`evidence/cgm_uptake_global.md`) – die Exposition, auf der der CRS aufbaut, hat sich also vollständig verändert, *nachdem* der Endpunkt, den sie beeinflussen soll, zuletzt gemessen wurde. **Nach Recherche des Autors existiert keine aktuelle deutsche SH- oder DKA-Rate für Erwachsene.**

**Warum das mehr ist als eine fehlende Zahl.** Ein Versicherer, der heute das Risiko akuter Ereignisse bei erwachsenen T1D in Deutschland bepreist, hat keine aktuelle Rate, an der er sich orientieren kann; er muss entweder eine Baseline von 2010 verwenden oder koreanische (Kim 2026) bzw. US-Raten (Pratley 2020) importieren. Die *Richtung* des CGM-Effekts auf akute Ereignisse ist gut belegt – es ist die sauberste Endpunktklasse des Dossiers (Kim innerhalb der Nutzer: DKA −60 % / SH −61,5 %; Karges 2023 DPV innerhalb des Registers: DKA-IRR 0,51, SH-IRR 0,76; Pratley-RCT SH 22,4 → 1,9) –, aber das deutsche *Niveau* nach 2016 ist schlicht unbekannt. Eine auf Relativwerten kalibrierte CRS-Bandstruktur bräuchte eine absolute Basisrate, an die sie anknüpfen könnte.

**Vorgeschlagenes Design – bewusst minimal.**

- **Quelle**: nur DPV. Erwachsene ≥18 J., ca. 2017–2025.
- **Endpunkte**: SH pro 100 Patientenjahre (ADA-/ISPAD-Definition, wie Schütt) und DKA-Aufnahmen pro 100 Patientenjahre (Serum-pH <7,3, wie Kalscheuer) – **unter Verwendung der exakten Definitionen der Vorgänger, sodass das Ergebnis ein direktes Vorher/Nachher ist und keine neue Reihe**.
- **Strata**: Altersband (exakt wie bei Schütt: 21–40 / 41–60 / 61–80), CGM vs. kein CGM, AID vs. Pumpe vs. MDI, HbA1c-/GMI-Band, Diabetesdauer.
- **Analyse**: Poisson mit Überdispersion, wie bei beiden Vorgängern. Deskriptiv; keine kausale Aussage nötig.

**Warum es günstig ist und warum das wichtig ist.** Anders als der Hauptantrag oben braucht es **ein Register, keine Verknüpfung, keine DRV, kein FDZ, keine Frage der §303e-Zweckbindung, keine Vertrauensstelle und keine neue Einwilligung** – die Daten werden bereits im bestehenden DPV-Rahmen erhoben, und die Analyse wiederholt zwei veröffentlichte Designs. Es ist näher an einem Register-Update als an einer neuen Studie und für sich genommen publizierbar: *„Akute Ereignisraten bei erwachsenem Typ-1-Diabetes in Deutschland vor und nach der CGM-Sättigung“* wäre ein eigenständiges Paper.

**Strategischer Wert über die Zahl hinaus.** Eine reine DPV-Studie ist ein aufwandsarmer erster Schritt, der zugleich einen Datenpfad für die schwierigere Phase-2-Biomarker-Arbeit oben etabliert; sie zuerst durchzuführen, würde die teurere Studie etwas vom kritischen Pfad entfernen, statt mit ihr zu konkurrieren.

**Ein Datenlauf, zwei offene Fragen.** Derselbe DPV-Auszug könnte die **Frage der Datenkontinuität** beantworten: ob CGM-Datensätze beim Übergang von der Pädiatrie in die Erwachsenenversorgung Lücken aufweisen, was dafür entscheidend ist, wie viel bewertbare Historie ein junger Antragsteller tatsächlich mitbringt. Das erfordert eine *Kohorten*analyse statt wiederholter Querschnitte, nutzt aber dieselbe Quelle und dieselbe Kohorte.

**Ehrliche Grenzen.** Das DPV-Register enthält Daten teilnehmender Kliniken und diabetologisch spezialisierter Praxen; es deckt >90 % der pädiatrischen T1D-Patienten ab und etwa 20–25 % der erwachsenen T1D-Patienten in Deutschland (Registervergleich des REDDIE-Projekts: ca. 20 %; DDG 2025: ca. 25 %). Es gilt als repräsentativ für die diabetologische Routineversorgung, Erwachsene in der Hausarztversorgung sind aber unterrepräsentiert (REDDIE-Registervergleich, *Diabet Med* 2025, DOI 10.1111/dme.70112); die Raten würden diese Selektion tragen – vermutlich *besser* eingestellt als die erwachsene Gesamtbevölkerung `[requires verification]`. Und ein Vorher/Nachher gegenüber Schütt/Kalscheuer ist ein zeitlicher Vergleich über Kalenderperioden hinweg (Trendvergleich): Im Zeitraum hat sich neben CGM vieles geändert; er etabliert das aktuelle Niveau, nicht den kausalen Beitrag von CGM dazu.

### Angrenzende Re-Analyse (keine Studie): Sagt Variabilität Ergebnisse *innerhalb* guter mittlerer Einstellung voraus?

Diese Frage – ob glykämische Variabilität unter CGM-Nutzern innerhalb eines guten mittleren Einstellungsbereichs (GMI <7 %) Ergebnisse vorhersagt – ist eine Re-Analyse einer bestehenden Kohorte und keine Studie; sie ist in einem eigenen Dokument beschrieben: [`research_question_variability_reanalysis_de.md`](research_question_variability_reanalysis_de.md). Sie hängt nicht von der hier vorgeschlagenen Studie mit Abrechnungsdaten ab und kann für sich aufgegriffen werden.

### Warum jetzt

Das Antragsportal des FDZ Gesundheit wurde im Oktober 2025 eröffnet und bündelt GKV-Daten von AOK, Barmer, DAK, TK und anderen nach §303a–f SGB V. CGM-Verordnungsdaten in diesem Datensatz decken nun acht Jahre nach Einführung der Erstattung ab. Unseres Wissens hat keine veröffentlichte Studie CGM-Nutzung bislang direkt mit Ergebnissen zur Berufsunfähigkeit verknüpft – dies ist die erste Gelegenheit, diese Evidenzlücke mit deutschen Routinedaten zu schließen.

### Rollen der Partner

| Partner | Beitrag |
|---|---|
| **Akademische Leitung** (jede geeignete Gruppe) | FDZ-Antrag (institutionelle Zugehörigkeit erforderlich), Ethikvotum, epidemiologische Analyse |
| **DRV Bund** | Verknüpfung der Daten zur Erwerbsminderungsrente |
| **Autor (Dr. B. Reinhold)** | Forschungsfrage und fachlicher Input auf Anfrage |
| **Aktuarielle / versicherungswissenschaftliche Ko-Prüfer:in** (DGVFM/DAV-nahes Institut) | Ko-Investigator, **nicht** PI – die epidemiologische Leitung behält Datenzugang und Ethik. Begrenzte Rolle: die epidemiologischen Endpunkte in aktuariell nutzbare BU-Inzidenzmaße übersetzen (EM-Renten-Inzidenz abgebildet auf die Struktur der DAV-BU-Tafel, Select/Ultimate), die Kalibrierung der Phase-2-Biomarkerbänder mitgestalten und die Verbreitung in den DAV-/DGVFM-Kanal tragen. Die Beteiligung wächst mit der Phase (beratend in Phase 1, zentral in Phase 2). |

### Bedeutung

Diese Studie würde die erste deutsche Evidenz liefern, die CGM-basiertes Diabetesmanagement mit der Inzidenz von Berufsunfähigkeit verknüpft. Eine derartige Veröffentlichung würde eine aktuariell begründete, individualisierte BU-Risikoprüfung für T1D zu besseren Konditionen befördern. Die Ergebnisse wären relevant für die DAV (Deutsche Aktuarvereinigung), BU-Versicherer, den G-BA (DMP-Gestaltung) und Forschungsförderer (Bundesforschungsministerium, Horizon Europe).

**Zieljournale**: *Diabetologia*, *Diabetes Care*, *European Journal of Health Economics*; für den aktuariellen Übersetzungs-Output zusätzlich *European Actuarial Journal* / *Blätter der DGVFM*

---

### Zeitplan

| Phase | Aktivität | Geschätzte Dauer |
|---|---|---|
| **Partnerschaft** | Ansprache, Abstimmung des Umfangs, Autorenvereinbarung | 1–3 Monate |
| **Genehmigungen** | Ethikantrag (Ethikkommission der Leitungsinstitution) | 2–4 Monate |
| | FDZ-Gesundheit-Antrag (setzt Ethikvotum voraus; Portal seit Okt. 2025 offen – noch keine Erfahrungswerte) | 6–12 Monate |
| | Antrag auf DRV-Datenverknüpfung (parallel) | 3–6 Monate |
| **Daten & Analyse** | Datenaufbereitung, Bereinigung, Propensity-Matching, Überlebenszeitanalyse | 6–12 Monate |
| **Publikation** | Schreiben, Peer Review, Überarbeitung | 6–12 Monate |
| **Gesamt** | Erstkontakt → Publikation | **ca. 30–42 Monate** Planungsspanne (die Phasen oben summieren sich bei sequenziellem Ablauf auf 21–43 Monate) |

Frühestmögliche realistische Publikation: **2029** – 30–42 Monate ab Erstkontakt, und bislang wurde noch keine akademische Leitung angesprochen (Stand 2026-11).

### Verhältnis zur Produktentwicklung

Forschungsspur und eine mögliche Produktentwicklung sind unabhängig voneinander: Die Studie wird frühestens 2029 Ergebnisse liefern und kann keine Voraussetzung für ein Produkt sein. Ein Versicherer, der auf die vorhandene Evidenz reagieren möchte, muss nicht auf sie warten.

### Hinweis zur KI-Unterstützung

Bei der Erstellung dieses Vorschlags und der zugrunde liegenden Evidenzmemos wurde Claude (Anthropic, Modelle der Claude-Familie, eingesetzt über Claude Code, 2026) verwendet: zur Strukturierung, für Entwurfsformulierungen, für die deutsch-englische Übersetzung, zur Unterstützung bei der Literaturrecherche sowie für Berechnungen und Skripte der Abbildungen. Der Autor hat die Inhalte gesichtet und trägt die Verantwortung für sie. Nicht alle Quellenangaben wurden gegen den Volltext geprüft, aber die wesentlichen; der Prüfstatus je Quelle steht in `evidence/verification_log.md`. Claude ist nicht Autor dieses Dokuments.

---

*Kontakt: Dr. Bernd Reinhold — bernd.reinhold@diabsurance.de — diabsurance.de · Repository: https://github.com/Eddimed/diabsurance-evidence*
