<!-- Deutsche Arbeitsübersetzung von research_proposal_cgm_bu_gkv.md (Stand 2026-11-12). Maßgeblich bleibt das englische Original; bei Änderungen dort ist diese Fassung nachzuziehen. -->

# Forschungsvorschlag

## CGM-Nutzung und Berufsunfähigkeitsrisiko bei Typ-1-Diabetes:
## Eine retrospektive Kohortenstudie mit deutschen Abrechnungsdaten

**Vorgeschlagen von**: Dr. Bernd Reinhold (Diabsurance), diabsurance.de – **offen für jede Forschungsgruppe**, die ihn aufgreifen möchte; an den Vorschlag ist keine Zusammenarbeit geknüpft  
**Stand**: Arbeitsstand v1.0, 2026-11-29. Das Projekt zum CGM Risk Score (CRS), aus dem die Frage stammt, ruht (kein Versicherer als Partner); der Vorschlag wird zur Nutzung durch andere veröffentlicht.  
**Geeignete Leitung**: ein/e Epidemiolog:in für Abrechnungsdaten / Versorgungsforschung als akademische Studienleitung – die antragstellende Person am FDZ, die das Ethikvotum hält und die Analyse durchführt  
**Weitere Beteiligte**: DRV Bund (Verknüpfung der Rentendaten); nachgelagerte Nutzer: DAV, BU-Versicherer, G-BA; Förderer wie das Bundesforschungsministerium / Horizon Europe  
**Datenquellen**: FDZ Gesundheit (BfArM), Forschungsdatenzentrum der DRV  

---

### Hintergrund

In der Maklerpraxis des Autors werden Menschen mit Typ-1-Diabetes (T1D) bei der Beantragung einer privaten Berufsunfähigkeitsversicherung (BU) in Deutschland mit Risikozuschlägen von etwa 150–200 % oder mit Ablehnung konfrontiert. Das ist Praxiserfahrung ohne veröffentlichte Quelle und könnte systematischer untersucht werden. Diese pauschale Risikoeinstufung beruht auf bevölkerungsbezogenen versicherungsmathematischen Tafeln, die nicht nach der Qualität der glykämischen Einstellung unterscheiden. Gleichzeitig hat der G-BA-Beschluss von 2016, Echtzeit-CGM für insulinpflichtige Diabetiker zu finanzieren – gestützt auf den IQWiG-Evidenzbericht D12-01 –, festgestellt, dass CGM-Nutzung den HbA1c verbessert, ohne schwere Hypoglykämien zu vermehren. Ob sich dies in einer niedrigeren Inzidenz von Berufsunfähigkeit niederschlägt, ist unseres Wissens bislang nicht untersucht worden. Dasselbe Übertragungsproblem begrenzt die Mortalitätsevidenz: Der einzige direkte Vergleich von CGM-Nutzern und Nicht-Nutzern (Kim 2026, Korea) lässt sich ohne ungeprüfte Annahmen nicht auf Deutschland übertragen, wo die meisten Erwachsenen mit T1D inzwischen CGM nutzen (siehe `evidence_brief_mortality.md` §4.5). Deutsche Daten zu CGM-Nutzern und Nicht-Nutzern fehlen bei beiden Endpunkten.

### Forschungsfrage

Haben T1D-Patienten, die CGM nutzen – als Näherungsgröße für engagiertes, technikgestütztes Selbstmanagement –, niedrigere Raten von Berufsunfähigkeit und langfristiger Arbeitsunfähigkeit als T1D-Patienten mit konventioneller Selbstkontrolle (SMBG), nach Adjustierung für Alter, Geschlecht, Beruf, Diabetesdauer und Ausgangs-HbA1c?

### Studiendesign

**Typ**: Retrospektive Kohortenstudie  
**Population**: Erwerbstätige Erwachsene im Alter von 18–55 Jahren mit T1D (ICD-10 E10), identifiziert in den Daten des FDZ Gesundheit  
**Exposition**: CGM-Verordnung (Hilfsmittelnummer, §33 SGB V) als Marker für CGM-Nutzung; Vergleichsgruppe: nur SMBG  
**Stratifizierung**: Ausgangs-HbA1c (<7 % / 7–9 % / >9 %), Insulinapplikation (Pumpe vs. MDI)  
**Vorab spezifizierter Test auf Effektmodifikation**: CGM × Berufsklasse (manuell / nicht-manuell, aus den DRV-Berufsgruppen) – prüft, ob der CGM-Effekt *berufsunabhängig* ist (die Annahme eines relativen Modifikators nach Raucher/Nichtraucher-Art, auf der der CRS beruht) oder mit dem Beruf *interagiert*. Der Beruf selbst ist die Einstufungsachse der BU-Basistafel, **kein** CRS-Stratifizierer; diese Analyse prüft nur, ob der Modifikator unverändert über die Klassen hinweg angewandt werden kann  
**Primärer Endpunkt**: Erwerbsminderungsrente (DRV-Daten, ICD-verknüpft); sekundärer Endpunkt: Krankengeld-Dauer >6 Monate (GKV-Daten, §44 SGB V)  
**Beobachtungszeitraum**: 2016–2024 (Nutzung des G-BA-Erstattungsbeschlusses von 2016 als Quelle für Unterschiede im Zugang; die Zuteilung von CGM innerhalb der erstattungsberechtigten Population ist nicht zufällig)  
**Analyse**: Propensity-Score-gematchte Überlebenszeitanalyse; latente Verlaufsmodellierung der HbA1c-Kontrolle im Follow-up  

### Datenlimitationen

Das Design ist durch das begrenzt, was deutsche Routine-Abrechnungsdaten strukturell enthalten. Diese Grenzen müssen vorab benannt werden – sie prägen sowohl den Analyseplan als auch die Belastbarkeit jeder kausalen Aussage.

- **Die CGM-Exposition ist eine Verordnungs-Näherung, keine Gerätedaten.** Die Exposition ist ein abgerechnetes CGM-Hilfsmittel (§33 SGB V), also *dass* ein CGM verordnet bzw. erstattet wurde, verwendet als Marker für „nutzt CGM“. Die **individuellen CGM-Kennzahlen, die die glykämische Qualität definieren (GMI, TIR, TITR, TBR, CV), sind in Abrechnungsdaten nicht enthalten** – sie liegen auf dem Gerät und in der Diabetologie-Software (LibreView, Clarity, AGP-Berichte), nie in §303-Abrechnungssätzen. Die Studie prüft daher *CGM-Nutzung als Näherungsgröße für engagiertes Selbstmanagement*, **nicht** den abgestuften Effekt der glykämischen Einstellungsqualität. Fehlklassifikation tritt in beide Richtungen auf: Eine Verordnung belegt keine dauerhafte Nutzung, und die SMBG-Vergleichsgruppe kann nicht erfasste CGM-Nutzung außerhalb der GKV-Erstattung enthalten.

- **HbA1c-Werte sind nicht in den §303-Abrechnungsdaten enthalten.** Routine-Abrechnungsdaten erfassen, *dass* ein Labor abgerechnet wurde (EBM-Ziffer), nicht das numerische Ergebnis. Die Stratifizierung nach Ausgangs-HbA1c (<7 % / 7–9 % / >9 %) und die Modellierung des HbA1c-Verlaufs **erfordern daher eine zusätzliche Datenquelle** – DMP-Dokumentation (strukturierte HbA1c-Felder) oder eine Verknüpfung mit Labordaten –, die bereits bei der Antragstellung gesichert werden muss. Ohne diese Verknüpfung ist eine HbA1c-Adjustierung allein aus Abrechnungsdaten nicht möglich, und dem Propensity-Modell fehlt sein wichtigster klinischer Confounder.

- **Residuelles Confounding durch Indikation und Verhalten.** Die CGM-Verordnung korreliert mit Technikaffinität, Gesundheitsengagement und Versorgungssetting. Selbst bei Propensity-Matching auf die beobachtbaren Kovariaten (Alter, Geschlecht, Beruf, Diabetesdauer, Insulinapplikation, Komorbiditätscodes) vermischt der geschätzte Effekt die Technologie mit der Selbstselektion derjenigen, die sie erhalten und dauerhaft nutzen. Das ist dem Näherungsdesign inhärent und begrenzt die Aussage auf *Assoziation*, nicht auf belegte Kausalität – der G-BA-Erstattungsbeschluss von 2016 als Quelle für Unterschiede im Zugang mildert dies, hebt es aber nicht auf, weil die Zuteilung innerhalb der erstattungsberechtigten Population nicht zufällig ist.

- **Granularität der Endpunktverknüpfung.** Erwerbsminderungsrente (DRV) und Krankengeld >6 Monate (GKV §44) sind ICD-verknüpfte administrative Endpunkte; die Zuordnung einer EM-Rente speziell zum Diabetes gegenüber einer komorbiden Ursache hängt von der Kodierpraxis ab, und die beiden Datenhalter (FDZ Gesundheit, DRV-FDZ) müssen auf Pseudonymebene verknüpft werden, was der Vorschlag ausdrücklich vorsehen muss.

*Konsequenz:* Dieselbe strukturelle Lücke wiederholt sich im gesamten Ökosystem – die Biomarker-Auflösung, auf die der CRS (CGM Risk Score) angewiesen ist (TIR/TBR/CV), existiert nur in der CGM-Datenschicht, nicht in Routine-Abrechnungsdaten oder bestehenden Voranfrage-Kanälen (vgl. `evidence/public_data.md` Quelle 4 zur reinen HbA1c-Risikovoranfrage von myLife). Diese Studie kann die *Richtung* des CGM-Signals auf die Inzidenz von Berufsunfähigkeit validieren; der *abgestufte* Biomarker-Effekt, auf dem das Produkt seine Preise aufbaut, erfordert einen eigenen CGM-Datenpfad, keine Abrechnungsdaten-Verknüpfung.

### Designvarianten: Biomarker-Erweiterung

Die Aufnahme individueller CGM-Kennzahlen (GMI, TIR, TITR, CV) ist **keine inkrementelle Ergänzung dieses Designs, sondern ein Wechsel der Datenarchitektur** und wird besser als zweite Phase verfolgt, statt in Phase 1 eingebaut zu werden. Die Begründung bestimmt Machbarkeit, Zeitplan sowie den Ethik- und Datenschutzpfad.

**Warum es architektonisch und nicht inkrementell ist.** Das reine Abrechnungsdaten-Design (dieser Vorschlag) ist gerade deshalb schnell und mit geringem Aufwand verbunden, weil es auf abgeschirmte gesetzliche Sekundärdaten (FDZ Gesundheit §303, DRV-FDZ) ohne Patientenkontakt und ohne individuelle Einwilligung zurückgreift. CGM-Biomarker finden sich in diesen Datensätzen nirgends – sie liegen in Geräte-/Herstellerclouds (LibreView, Clarity, CareLink) und in klinischen Registern, vor allem im **DPV** (ZIBMT Ulm, Gruppe Holl), das HbA1c und zunehmend CGM-/AGP-Kennzahlen führt. Sie zu erreichen bedeutet, eine **dritte, unabhängig kontrollierte Quelle auf Individualebene** zu verknüpfen, womit jede vereinfachende Eigenschaft des Basisdesigns entfällt.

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

**Empfohlene Reihenfolge.** Phase 1 als schnelles, robustes Fundament durchführen, das die *Richtung* des CGM-Signals etabliert und die Glaubwürdigkeit für die Phase-2-Arbeit schafft; die Biomarker-Dosis-Wirkung als **separat finanziertes Phase-2-Modul** verfolgen (DPV-verankert oder über eine Herstellerpartnerschaft, ggf. als eingebettete Teilkohorte), damit die teure, rechtlich fragile Arbeit nie die Basisstudie in Geiselhaft nimmt. Das entspricht der Unabhängigkeit von Forschung und Produktentwicklung unter „Verhältnis zur Produktentwicklung“ weiter unten.

### Angrenzende Studie (eigenständig und deutlich günstiger): aktuelle deutsche SH- und DKA-Raten bei Erwachsenen

**Die Lücke.** Der gesamte Strang der akuten Mortalität (Chain B) im Dossier stützt sich auf **Baselines aus der Zeit vor der Technologie**. Die einzigen vorliegenden deutschen Erwachsenenwerte sind:

| Endpunkt | Quelle | Datenfenster |
|---|---|---|
| Schwere Hypoglykämie, 21–40 J. **29,9** / 41–60 J. **38,1** pro 100 PJ | Schütt 2012 (DPV) | Stand **September 2010** |
| DKA-Aufnahmen, Erwachsene **2,5** (95-%-KI 2,1–3,0), 18–30 J. **4,03** pro 100 PJ | Kalscheuer 2019 (DPV) | **2000–2016** |

Beide liegen vor einer nennenswerten CGM-Verbreitung, und beide liegen gänzlich vor AID. Deutschland ist von ca. 15 % CGM-Nutzung bei Erwachsenen 2017 auf **>80 % im Jahr 2024** gekommen (`evidence/cgm_uptake_global.md`) – die Exposition, auf der der CRS aufbaut, hat sich also vollständig verändert, *nachdem* der Endpunkt, den sie beeinflussen soll, zuletzt gemessen wurde. **Es existiert keine aktuelle deutsche SH- oder DKA-Rate für Erwachsene.**

**Warum das mehr ist als eine fehlende Zahl.** Ein Versicherer, der heute das Risiko akuter Ereignisse bei erwachsenen T1D in Deutschland bepreist, hat keine aktuelle Rate, an der er sich orientieren kann; er muss entweder eine Baseline von 2010 verwenden oder koreanische (Kim 2026) bzw. US-Raten (Pratley 2020) importieren. Die *Richtung* des CGM-Effekts auf akute Ereignisse ist gut belegt – es ist die sauberste Endpunktklasse des Dossiers (Kim innerhalb der Nutzer: DKA −60 % / SH −61,5 %; Karges 2023 DPV innerhalb des Registers: DKA-IRR 0,51, SH-IRR 0,76; Pratley-RCT SH 22,4 → 1,9) –, aber das deutsche *Niveau* nach 2016 ist schlicht unbekannt. Eine auf Relativwerten kalibrierte CRS-Bandstruktur braucht dennoch eine absolute Basisrate, an die sie anknüpfen kann.

**Vorgeschlagenes Design – bewusst minimal.**

- **Quelle**: nur DPV. Erwachsene ≥18 J., ca. 2017–2025.
- **Endpunkte**: SH pro 100 Patientenjahre (ADA-/ISPAD-Definition, wie Schütt) und DKA-Aufnahmen pro 100 Patientenjahre (Serum-pH <7,3, wie Kalscheuer) – **unter Verwendung der exakten Definitionen der Vorgänger, sodass das Ergebnis ein direktes Vorher/Nachher ist und keine neue Reihe**.
- **Strata**: Altersband (exakt wie bei Schütt: 21–40 / 41–60 / 61–80), CGM vs. kein CGM, AID vs. Pumpe vs. MDI, HbA1c-/GMI-Band, Diabetesdauer.
- **Analyse**: Poisson mit Überdispersion, wie bei beiden Vorgängern. Deskriptiv; keine kausale Aussage nötig.

**Warum es günstig ist und warum das wichtig ist.** Anders als der Hauptantrag oben braucht es **ein Register, keine Verknüpfung, keine DRV, kein FDZ, keine Frage der §303e-Zweckbindung, keine Vertrauensstelle und keine neue Einwilligung** – die Daten werden bereits im bestehenden DPV-Rahmen erhoben, und die Analyse wiederholt zwei veröffentlichte Designs. Es ist näher an einem Register-Update als an einer neuen Studie und für sich genommen publizierbar: *„Akute Ereignisraten bei erwachsenem Typ-1-Diabetes in Deutschland vor und nach der CGM-Sättigung“* wäre ein eigenständiges Paper.

**Strategischer Wert über die Zahl hinaus.** Eine reine DPV-Studie ist ein aufwandsarmer erster Schritt, der zugleich einen Datenpfad für die schwierigere Phase-2-Biomarker-Arbeit oben etabliert; sie zuerst zu tun, würde die teure Studie entrisiken, statt mit ihr zu konkurrieren.

**Ein Datenlauf, zwei offene Fragen.** Derselbe DPV-Auszug könnte die **Frage der Datenkontinuität** beantworten: ob CGM-Datensätze beim Übergang von der Pädiatrie in die Erwachsenenversorgung Lücken aufweisen, was dafür entscheidend ist, wie viel bewertbare Historie ein junger Antragsteller tatsächlich mitbringt. Das erfordert eine *Kohorten*analyse statt wiederholter Querschnitte, nutzt aber dieselbe Quelle und dieselbe Kohorte.

**Ehrliche Grenzen.** Das DPV ist Spezialversorgung und deckt ca. 25 % der erwachsenen T1D in Deutschland ab (gegenüber >90 % der pädiatrischen Patienten); die Raten würden diese Selektion tragen – vermutlich *besser* eingestellt als die erwachsene Gesamtbevölkerung. Und ein Vorher/Nachher gegenüber Schütt/Kalscheuer ist ein säkularer Vergleich über einen Zeitraum, in dem sich neben CGM vieles geändert hat; es etabliert das aktuelle Niveau, nicht den kausalen Beitrag von CGM dazu.

### Angrenzende Re-Analyse (keine Studie): Sagt Variabilität Ergebnisse *innerhalb* guter mittlerer Einstellung voraus?

> **Dies ist der tragende Test der These zum CGM Risk Score, kein angrenzendes Nice-to-have (überarbeitet 2026-08).**
>
> Drei getrennte Argumente für den CRS wurden im August 2026 gegen die Evidenz geprüft und hielten nicht in der Stärke, in der sie zunächst formuliert waren: dass die Dauerachse für das akute Risiko invertiert ist (zutreffend, aber die Dauer bewegt die DKA um ~1,25× gegenüber 6,9× beim HbA1c); dass kontinuierliche Messung die jährliche schlägt (wenig wert für ein Produkt mit garantierter Prämie und gedeckeltem Anpassungskorridor, wie auf der Produktseite des Allianz-Tarifs beschrieben); und dass der HbA1c für Hypoglykämien blind ist (weitgehend durch die CGM-Verbreitung selbst behoben – das IQWiG bewertet CGM als HbA1c-verbessernd *ohne* Zunahme schwerer Hypoglykämien, sodass auch ein reiner HbA1c-Tarif davon profitiert).
>
> **Was bleibt, ist die folgende Frage.** Wenn Variabilität die Risiken innerhalb eines guten GMI-Bandes ordnet, bietet ein CGM-basierter Score etwas, das kein reiner HbA1c-Tarif in irgendeinem Rhythmus nachbilden kann, weil ein Mittelwert die zweite Achse herausmittelt. **Wenn nicht, ist ein HbA1c-only-Design ausreichend, und der CRS ist ein teurerer Weg zur selben Antwort.**
>
> Die nächstliegende stützende Evidenz ist **Cai 2025** – innerhalb von HbA1c <7 % ergibt TITR <17 % vs. ≥55 % eine Gesamtmortalität von **HR 2,16 (1,34–3,48)**, gegenüber **1,15 n.s.** innerhalb von HbA1c ≥7 % – genau der benötigte Kontrast, **aber T2D und TITR statt TBR**. Kims 1,82 innerhalb der Nutzer kann das nicht ersetzen: Seine Trennung ist zusammengesetzt (GMI ≥7 % **UND** CV ≥36 %), der Effekt lässt sich also nicht der Variabilität zuschreiben.
>
> **Ein Nullergebnis würde diese Argumentationslinie beenden, nicht schwächen.** Vollständige Argumentation: [`knowledge/actuarial/hr_to_premium_bridge.md`](knowledge/actuarial/hr_to_premium_bridge.md) §6.4.

**Die Frage.** Sagt bei CGM-Nutzern mit **guter mittlerer Glykämie (GMI <7 %)** die **glykämische Variabilität (CV)** Ergebnisse unabhängig voraus?

**Warum es die zentrale Behauptung des CRS ist, die hier geprüft wird.** `knowledge/actuarial/allianz_tarif_ld0u.md` §„Within-band differentiation“ formuliert die Produktthese direkt: Ein Antragsteller mit HbA1c 6,8 % wird wie alle anderen Antragsteller im selben HbA1c-Band des Allianz-Tarifs bepreist (laut dessen Produktseite), während CGM-Granularität einen Nutzer mit TIR ≥70 % / CV <30 % / AID von einem Nutzer mit gleichem HbA1c, aber TIR <50 % / CV >36 % unterscheidet. **Das Dossier behauptet das und hat keine direkte Evidenz dafür.** Der gesamte kommerzielle Fall für eine Auflösung *innerhalb* eines Bandes, das der HbA1c bereits bepreist, hängt davon ab, dass dies zutrifft.

Es gibt zudem einen Grund, den Effekt gerade dort gebündelt zu erwarten. Lind 2014 zeigt einen Mortalitätsgradienten, der **unterhalb von HbA1c 7,8 % flach** ist (2,36 vs. 2,38) – in dieser Kohorte hört die mittlere Glykämie genau dort auf zu diskriminieren, wo versicherbare Antragsteller liegen. Und zwei Personen mit HbA1c 6,2 % können sich in der Zeit unterhalb des Zielbereichs völlig unterscheiden: eine stabil, eine mit Hochs und Tiefs im Mittel und echten Hypoglykämien. Dort ist der HbA1c *am irreführendsten*, und dort liegen die akuten Endpunkte. Schütt 2012 zeigt die Bevölkerungsversion – die Gruppe >60 hatte bei einem **niedrigeren** mittleren HbA1c fast die doppelte SH-Rate.

⚠ **Gegengewicht, das ehrlich zu benennen ist**: Die Beschränkung auf gute mittlere Einstellung schränkt auch die Spannweite der CV ein, da beide korreliert sind. Spannweitenbeschränkung verringert die Power und *schwächt* beobachtete Assoziationen klassischerweise ab. Der Pitch lautet also nicht „das Signal wird stärker sein“, sondern **„hier muss das Signal sein, und niemand hat hingeschaut.“**

**Unseres Wissens hat es niemand isoliert, auch Kim 2026 nicht.** Kims Stratifizierung ist zusammengesetzt – **GMI ≥7 % UND CV ≥36 %** gegenüber **GMI <7 % ODER CV <36 %** –, Mittelwert und Variabilität sind also konstruktionsbedingt vermengt. Der Referenzarm mischt „guter Mittelwert, schlechte CV“ mit „schlechter Mittelwert, gute CV“. Die Schlagzeile **Mortalitäts-aHR 1,82** kann nicht sagen, welche Achse sie erzeugt hat.

**Design – und der Grund, keine 2×2-Tabelle zu rechnen.** Der naheliegende Schritt ist eine Vier-Felder-Tabelle GMI × CV, und er ist der falsche: **Die beiden Off-Diagonal-Zellen sind vermutlich dünn besetzt.** GMI und CV korrelieren, daher sind *guter Mittelwert / hohe Variabilität* und *schlechter Mittelwert / stabil* beide selten – und die erste davon ist genau die Zelle, die das Argument braucht. Kims Referenzarm (n=3.690) enthält alle drei nicht-suboptimalen Zellen ohne veröffentlichte Aufteilung; die aussagekräftige Zelle könnte plausibel nur wenige hundert Personen umfassen.

Stattdessen **CV kontinuierlich innerhalb eines auf GMI beschränkten Stratums** modellieren. Dünn besetzte Zellen sind ein Artefakt der Dichotomisierung; eine Regression des Endpunkts auf die CV bei Nutzern mit GMI <7 % nutzt die gesamte vorhandene Variation.

**Power – Erwartungen setzen, bevor nach einer Effektschätzung gefragt wird.** Im CGM-Nutzer-Arm von Kim liegen die Ereignisraten bei **SH 21,8**, DKA 16,2, CVD 12,5 und **Gesamtmortalität 7,9** pro 1.000 PJ, bei einem medianen Follow-up von 1,6 Jahren. Beschränkt auf ein GMI-<7-%-Stratum wird die Mortalität sehr wahrscheinlich unterpowert sein. **Zuerst nach den akuten Endpunkten fragen** – SH und DKA sind die häufigsten, mechanistisch am ehesten auf Variabilität ansprechend und ohnehin die am besten belegte Endpunktklasse des Dossiers.

**Realistisch ist das erste Ergebnis eine Machbarkeitsaussage, kein Resultat.** Die Autor:innen der Kohorte kennen ihre Zell- und Ereigniszahlen; Außenstehende nicht. Die Eröffnungsfrage lautet daher: *Wie viele CGM-Nutzer haben GMI <7 %, wie verteilt sich die CV unter ihnen, und wie viele SH-/DKA-/Todesereignisse fallen in dieses Stratum?* Eine Effektschätzung ist ein zweiter Schritt.

**Kosten: gering.** Kims Limitation 9 hält fest, dass **GMI und CV pro CGM-Nutzer** (n=8.509) zusammen mit den Endpunkten **vorliegen**. Keine neue Erhebung, keine Verknüpfung, keine Einwilligung, keine neue Ethik für die Gruppe, die die Daten hält – es ist eine Re-Analyse bereits publizierter Daten durch die Gruppe, die sie publiziert hat. Günstiger als die Studie zu den akuten Raten oben und prüft eine tragendere Behauptung.

**Wahl der Referenzschwellen (s, t).** Wenn die Anfrage einen *engeren* Referenzarm betrifft – suboptimal (GMI ≥7 % UND CV ≥36 %) gegen (GMI < s UND CV < t) –, sollten die Schwellenwerte zitierfähig sein, sonst wirkt das Ergebnis auf einen Gutachter willkürlich und ist mit nichts vergleichbar.

**Es gibt keinen veröffentlichten CV-Schwellenwert unter 33 %.** Das vollständige Inventar:

| CV | Quelle | Status |
|---|---|---|
| **36 %** | **Monnier 2017**, übernommen von Danne 2017 §5 und Battelino 2019 | der Konsens-Stabilitätsgrenzwert; auch Kims eigener |
| **33 %** | Battelino 2019, für Insulin-/Sulfonylharnstoff-Nutzer | **die Untergrenze des veröffentlichten Konsenses** |
| 30 % | das **eigene Grün-Band des CRS** | dossierintern – sowohl das Danne- als auch das Battelino-Memo vermerken es als *„strenger als der Konsens“* |
| <30 % | – | nichts veröffentlicht |

Zu den 33 %: Die ATTD-Klausel lautet *„<33 % für Nutzer von Insulin **oder** Sulfonylharnstoffen“* – eine **Vereinigung, keine Konjunktion**, begründet mit dem Hypoglykämierisiko, das beide Wirkstoffklassen tragen. **T1D qualifiziert sich allein über den Insulin-Zweig.** Sulfonylharnstoffe sind eine T2D-Therapie und für diese Kohorte irrelevant, aber ihre Nennung in der Klausel schwächt den Insulin-Zweig nicht.

**Eine zweite Stufe unter 33 % lässt sich also nicht als „engerer Konsens“ rechtfertigen – und muss es auch nicht.** Verwendet wird die **eigene Grün-Schwelle des CRS, CV <30 %**, gerahmt als *die zu prüfende Spezifikation*: Das Grün-Band ist definiert als `TITR ≥50 %, TBR <4 %, CV <30 %, keine Komplikationen, AID`, und die Frage, ob CV <30 % die Ergebnisse vom suboptimalen Arm trennt, beantwortet **„diskriminiert das Band, das wir bepreisen wollen, tatsächlich?“** Das ist entscheidungsrelevanter als die Konsens-Übereinstimmung und ist die Frage, die ein Rückversicherer ohnehin stellen wird. Unter 30 % zu gehen hat weder Konsens- noch Produktbegründung und kostet n ohne Gegenwert.

**Auf der Mittelwert-Achse liefert die DDG einen Phänotyp, aber keinen Grenzwert.** Die DDG-S3-Leitlinie *Therapie des Typ-1-Diabetes* (2023) empfiehlt allgemein **HbA1c ≤7,5 %** (Empf. **3-6**, Grad **B**, *„sollte“*) und **HbA1c ≤6,5 %** *„falls ein niedriges intrinsisches Hypoglykämierisiko besteht (z. B. neumanifestierter Typ-1-Diabetes, **geringe glykämische Variabilität**)“* (Empf. **3-7**). **Das engere Ziel der deutschen Leitlinie ist selbst bereits an geringe glykämische Variabilität geknüpft** – die DDG behandelt Mittelwert und Variabilität als gemeinsames Konstrukt, genau die Paarung, die diese Re-Analyse prüft.

⚠ **Wie viel davon die Leitlinie tatsächlich liefert** – drei von vier Schritten sind unsere:

| DDG 3-7 sagt | Was der Filter verwendet |
|---|---|
| **HbA1c** ≤6,5 % | angewandt auf den **GMI** – eine andere Messgröße (Glykations-Gap-Vorbehalt unten) |
| *„geringe glykämische Variabilität“* – **kein Schwellenwert angegeben** | ein Schwellenwert, den wir stellen |
| *„z. B.“* – illustrative Beispiele (u. a. neumanifestierter T1D), keine Definition | als definitorisch behandelt |
| Grad **0** (*„kann“*) – die **schwächste** Klasse, unter Grad B bei 3-6 | – |

Die Stufe als **Konstruktion** darstellen, nicht als „den DDG-Schwellenwert“. Der Phänotyp ist von der Leitlinie anerkannt; die Zahl nicht.

---

#### Anhang – eine offene Forschungsfrage an die Kim-Gruppe oder an alle mit vergleichbaren Daten

*(Frühere Entwürfe enthielten eine versandfertige E-Mail. Das Projekt ruht; die Frage wird daher für alle veröffentlicht, die sie an einen geeigneten Datensatz stellen können. Hinweis für alle, die die Kim-Gruppe kontaktieren: Drei Autor:innen teilen den Nachnamen Kim (JY, S, JH); die korrespondierende Person ist aus dem Paper zu bestätigen.)*

**Die Beobachtung.** Kim 2026 (*Diabetologia*, DOI 10.1007/s00125-026-06709-2) stratifiziert innerhalb der CGM-Nutzer nach **GMI ≥7 % UND CV ≥36 %** gegenüber **GMI <7 % ODER CV <36 %** (ESM Tabelle 8). Da der Referenzarm nur *ein* erreichtes Ziel verlangt, vermischt er drei Phänotypen – guter Mittelwert mit hoher Variabilität, schlechter Mittelwert mit stabiler Glukose und gut in beidem. Die Mortalitäts-aHR von 1,82 vergleicht daher *beides verfehlt* mit einer nachsichtigen Referenz und kann den Effekt nicht getrennt der mittleren Glykämie oder der Variabilität zuschreiben.

**Die Frage.** Sagt bei CGM-Nutzern mit GMI <7 % die CV Ergebnisse unabhängig voraus?

**Warum dieses Stratum.** Linds schwedischer NDR-Mortalitätsgradient ist unterhalb von HbA1c 7,8 % im Wesentlichen flach (2,36 vs. 2,38), und zwei Personen mit GMI 6,2 % können sich in der Zeit unterhalb des Zielbereichs völlig unterscheiden. Wenn Variabilität irgendwo unabhängige Information trägt, dann in dieser Zelle. **Gegenargument:** Die Beschränkung auf gute mittlere Einstellung schränkt die Spannweite der CV ein, da beide korrelieren, und Spannweitenbeschränkung schwächt Assoziationen ab; ein großer Effekt ist nicht zu erwarten.

**Drei deskriptive Zahlen würden vor jedem Modell zeigen, ob sich das Weiterverfolgen lohnt:**

1. Wie viele der ca. 5.960 CGM-Nutzer mit gültigem GMI und gültiger CV haben **GMI <7 %**?
2. Wie ist die **CV-Verteilung** innerhalb dieses Stratums?
3. Wie viele **schwere Hypoglykämien, DKA-Aufnahmen und Todesfälle** fallen in dieses Stratum?

**Falls das Stratum ausreichend Power hat:** die **CV kontinuierlich** innerhalb des auf GMI beschränkten Stratums modellieren statt als 2×2 (die Zelle „guter Mittelwert / hohe Variabilität“ ist vermutlich dünn besetzt, und Dichotomisieren würde die entscheidende Variation verwerfen) und zuerst die **akuten Endpunkte** ansehen (SH 21,8 und DKA 16,2 pro 1.000 Personenjahre gegenüber 7,9 bei der Mortalität im CGM-Arm, medianes Follow-up 1,6 Jahre).

**Offengelegtes Interesse.** Der Autor ist Versicherungsmakler und hat selbst Typ-1-Diabetes. Er hat einen CGM-basierten Risikoscore entwickelt, und ob Variabilität innerhalb eines guten Mittelwerts zusätzliche Information liefert, ist dafür die tragende Frage. Eine negative Antwort ist so nützlich wie eine positive: Wenn Variabilität nichts hinzufügt, hat der Score keinen Vorteil gegenüber HbA1c-basierten Produkten. Es wird keine Datenübermittlung erbeten; Autorenschaft und Rahmung einer Re-Analyse wären Entscheidung der analysierenden Gruppe.

⚠ **GMI ist nicht HbA1c.** Der GMI ist CGM-abgeleitet, der HbA1c laborgemessen, und beide weichen individuell voneinander ab (Glykations-Gap). Einen aus dem HbA1c abgeleiteten Leitlinien-Schwellenwert auf eine GMI-Variable anzuwenden ist eine Näherung – dieselbe Art von Vorbehalt wie bei Lachin 2022, eTIR ≠ CGM-TIR.

**Empfohlene Anfrage – zwei Stufen, keine Leiter.** Auf **beiden** Achsen getrennt, sodass sie nicht ineinander übergehen, wie es 33 % und 30 % täten:

| Stufe | Definition | Was sie ist |
|---|---|---|
| **1** | GMI <7,0 % **UND** CV <36 % | beide ATTD; **Kims eigene Achsen** – größtes n, direkt vergleichbar mit der publizierten 1,82 |
| **2** | GMI <6,5 % **UND** CV <30 % | **DDG-3-7-Phänotyp + die CRS-Grün-CV-Schwelle** – die eigene Spezifikation des Produkts, unter Test |

**Zellen-n und Ereigniszahlen (SH, DKA, Tod) für beide Stufen anfragen**, nicht nur Effektschätzungen – sie schrumpfen schnell, und welche Stufe schätzbar ist, ist selbst der Befund.

**Die Schwellenwerte für die Berichterstattung nutzen, nicht für die Inferenz.** Das kontinuierliche Modell innerhalb des Stratums oben (CV kontinuierlich modelliert bei Nutzern mit GMI <7 %) ist die statistisch effiziente Variante und hängt von keinem Grenzwert ab. Die Stufen dienen dazu, das Ergebnis *vergleichbar* zu machen – mit der ATTD-/DDG-Sprache, mit der publizierten 1,82 und mit der CRS-Spezifikation – und das kontinuierliche Modell dazu, zu *schätzen*. Zum Schätzen zu dichotomisieren erzeugt erst das Problem der dünn besetzten Zellen.

**Alternative Quellen**: **DPV** (führt zunehmend CGM-/AGP-Kennzahlen – und über denselben Kanal wie die Studie zu den akuten Raten oben, sodass ein Zugang beides tragen könnte); **Okuno 2025**, das Assoziationen pro Kennzahl bereits kontinuierlich statt per 2×2 modelliert, allerdings in einer **gemischten VA-Population mit 65 % T2D / 35 % T1D**, also nur für Richtung und Struktur.

**Warum es sich auch dann lohnt, wenn es scheitert.** Ein Nullergebnis – die CV trägt innerhalb guter mittlerer Einstellung kein unabhängiges Signal – würde den Mehrwert des CRS innerhalb des Bandes wesentlich schwächen, also den Teil, der ihn vom Tarif LD0U unterscheidet. **Deshalb lohnt es sich auch dann, wenn es scheitert.**

### Warum jetzt

Das Antragsportal des FDZ Gesundheit wurde im Oktober 2025 eröffnet und bündelt GKV-Daten von AOK, Barmer, DAK, TK und anderen nach §303a–f SGB V. CGM-Verordnungsdaten in diesem Datensatz decken nun acht Jahre nach Einführung der Erstattung ab. Unseres Wissens hat keine veröffentlichte Studie CGM-Nutzung bislang direkt mit Ergebnissen zur Berufsunfähigkeit verknüpft – dies ist die erste Gelegenheit, diese Evidenzlücke mit deutschen Routinedaten zu schließen.

### Rollen der Partner

| Partner | Beitrag |
|---|---|
| **Akademische Leitung** (jede geeignete Gruppe) | FDZ-Antrag (institutionelle Zugehörigkeit erforderlich), Ethikvotum, epidemiologische Analyse |
| **DRV Bund** | Verknüpfung der Daten zur Erwerbsminderungsrente |
| **Autor (Dr. B. Reinhold)** | Forschungsfrage und fachlicher Input auf Anfrage; keine weitere Verpflichtung |
| **Aktuarielle / versicherungswissenschaftliche Ko-Prüfer:in** (DGVFM/DAV-nahes Institut) | Ko-Investigator, **nicht** PI – die epidemiologische Leitung behält Datenzugang und Ethik. Begrenzte Rolle: die epidemiologischen Endpunkte in aktuariell nutzbare BU-Inzidenzmaße übersetzen (EM-Renten-Inzidenz abgebildet auf die Struktur der DAV-BU-Tafel, Select/Ultimate), die Kalibrierung der Phase-2-Biomarkerbänder mitgestalten und die Verbreitung in den DAV-/DGVFM-Kanal tragen. Die Beteiligung wächst mit der Phase (beratend in Phase 1, zentral in Phase 2). |

### Bedeutung

Diese Studie würde die erste deutsche Evidenz liefern, die CGM-basiertes Diabetesmanagement mit der Inzidenz von Berufsunfähigkeit verknüpft – und damit eine Lücke füllen, die derzeit eine aktuariell begründete, individualisierte BU-Risikoprüfung für T1D verhindert. Die Ergebnisse wären relevant für die DAV (Deutsche Aktuarvereinigung), BU-Versicherer, den G-BA (DMP-Gestaltung) und Forschungsförderer (Bundesforschungsministerium, Horizon Europe).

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

---

*Kontakt: Dr. Bernd Reinhold — bernd.reinhold@diabsurance.de — diabsurance.de*
