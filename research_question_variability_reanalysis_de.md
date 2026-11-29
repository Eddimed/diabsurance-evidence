<!-- Deutsche Arbeitsübersetzung von research_question_variability_reanalysis.md (Stand 2026-11-29). Maßgeblich bleibt das englische Original; bei Änderungen dort ist diese Fassung nachzuziehen. -->

# Offene Forschungsfrage: Sagt glykämische Variabilität Ergebnisse innerhalb guter mittlerer Einstellung voraus?

**Vorgeschlagen von**: Dr. Bernd Reinhold (Diabsurance), diabsurance.de – offen für jede Forschungsgruppe oder jeden Datenhalter; an den Vorschlag ist keine Zusammenarbeit geknüpft  
**Stand**: Arbeitsstand v1.0, 2026-11-29. Das Projekt zum [CGM-Risikoscore (CRS)](crs_overview_de.md), aus dem die Frage stammt, ruht (kein Versicherer als Partner); die Frage wird veröffentlicht für alle, die sie an einem geeigneten Datensatz stellen können.  
**Art**: Re-Analyse einer bestehenden Kohorte, keine neue Studie  
**Ergänzt**: [`research_proposal_cgm_bu_gkv_de.md`](research_proposal_cgm_bu_gkv_de.md) (Kohortenstudie mit Abrechnungsdaten); diese Frage hängt nicht davon ab und kann für sich aufgegriffen werden. Englische Fassung: [`research_question_variability_reanalysis.md`](research_question_variability_reanalysis.md).

---

## Hintergrund und Design

> **Dies ist der tragende Test der These zum CGM-Risikoscore, kein angrenzendes Nice-to-have (überarbeitet 2026-08).**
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

**Kosten: gering.** Kims Limitation 9 hält fest, dass **GMI und CV pro CGM-Nutzer** (n=8.509) zusammen mit den Endpunkten **vorliegen**. Keine neue Erhebung, keine Verknüpfung, keine Einwilligung, keine neue Ethik für die Gruppe, die die Daten hält – es ist eine Re-Analyse bereits publizierter Daten durch die Gruppe, die sie publiziert hat. Günstiger als die Studie zu den akuten Raten im Forschungsvorschlag und prüft eine tragendere Behauptung.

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

## Anhang – eine offene Forschungsfrage an die Kim-Gruppe oder an alle mit vergleichbaren Daten

*(Frühere Entwürfe enthielten eine versandfertige E-Mail. Das Projekt ruht; die Frage wird daher für alle veröffentlicht, die sie an einen geeigneten Datensatz stellen können. Hinweis für alle, die die Kim-Gruppe kontaktieren: Drei Autor:innen teilen den Nachnamen Kim (JY, S, JH); die korrespondierende Person ist aus dem Paper zu bestätigen.)*

**Die Beobachtung.** Kim 2026 (*Diabetologia*, DOI 10.1007/s00125-026-06709-2) stratifiziert innerhalb der CGM-Nutzer nach **GMI ≥7 % UND CV ≥36 %** gegenüber **GMI <7 % ODER CV <36 %** (ESM Tabelle 8). Da der Referenzarm nur *ein* erreichtes Ziel verlangt, vermischt er drei Phänotypen – guter Mittelwert mit hoher Variabilität, schlechter Mittelwert mit stabiler Glukose und gut in beidem. Die Mortalitäts-aHR von 1,82 vergleicht daher *beides verfehlt* mit einer nachsichtigen Referenz und kann den Effekt nicht getrennt der mittleren Glykämie oder der Variabilität zuschreiben.

**Die Frage.** Sagt bei CGM-Nutzern mit GMI <7 % die CV Ergebnisse unabhängig voraus?

**Warum dieses Stratum.** Linds schwedischer NDR-Mortalitätsgradient ist unterhalb von HbA1c 7,8 % im Wesentlichen flach (2,36 vs. 2,38), und zwei Personen mit GMI 6,2 % können sich in der Zeit unterhalb des Zielbereichs völlig unterscheiden. Wenn Variabilität irgendwo unabhängige Information trägt, dann in dieser Zelle. **Gegenargument:** Die Beschränkung auf gute mittlere Einstellung schränkt die Spannweite der CV ein, da beide korrelieren, und Spannweitenbeschränkung schwächt Assoziationen ab; ein großer Effekt ist nicht zu erwarten.

**Drei deskriptive Zahlen würden vor jedem Modell zeigen, ob sich das Weiterverfolgen lohnt:**

1. Wie viele der ca. 5.960 CGM-Nutzer mit gültigem GMI und gültiger CV haben **GMI <7 %**?
2. Wie ist die **CV-Verteilung** innerhalb dieses Stratums?
3. Wie viele **schwere Hypoglykämien, DKA-Aufnahmen und Todesfälle** fallen in dieses Stratum?

**Falls das Stratum ausreichend Power hat:** die **CV kontinuierlich** innerhalb des auf GMI beschränkten Stratums modellieren statt als 2×2 (die Zelle „guter Mittelwert / hohe Variabilität“ ist vermutlich dünn besetzt, und Dichotomisieren würde die entscheidende Variation verwerfen) und zuerst die **akuten Endpunkte** ansehen (SH 21,8 und DKA 16,2 pro 1.000 Personenjahre gegenüber 7,9 bei der Mortalität im CGM-Arm, medianes Follow-up 1,6 Jahre).

**Offengelegtes Interesse.** Der Autor ist Versicherungsmakler und hat Typ-1-Diabetes. Der Autor hat einen CGM-basierten Risikoscore entwickelt, und ob Variabilität innerhalb eines guten Mittelwerts zusätzliche Information liefert, ist dafür die tragende Frage. Eine negative Antwort ist so nützlich wie eine positive: Wenn Variabilität nichts hinzufügt, hat der Score keinen Vorteil gegenüber HbA1c-basierten Produkten. Es wird keine Datenübermittlung erbeten; Autorenschaft und Rahmung einer Re-Analyse wären Entscheidung der analysierenden Gruppe.

⚠ **GMI ist nicht HbA1c.** Der GMI ist CGM-abgeleitet, der HbA1c laborgemessen, und beide weichen individuell voneinander ab (Glykations-Gap). Einen aus dem HbA1c abgeleiteten Leitlinien-Schwellenwert auf eine GMI-Variable anzuwenden ist eine Näherung – dieselbe Art von Vorbehalt wie bei Lachin 2022, eTIR ≠ CGM-TIR.

**Empfohlene Anfrage – zwei Stufen, keine Leiter.** Auf **beiden** Achsen getrennt, sodass sie nicht ineinander übergehen, wie es 33 % und 30 % täten:

| Stufe | Definition | Was sie ist |
|---|---|---|
| **1** | GMI <7,0 % **UND** CV <36 % | beide ATTD; **Kims eigene Achsen** – größtes n, direkt vergleichbar mit der publizierten 1,82 |
| **2** | GMI <6,5 % **UND** CV <30 % | **DDG-3-7-Phänotyp + die CRS-Grün-CV-Schwelle** – die eigene Spezifikation des Produkts, unter Test |

**Zellen-n und Ereigniszahlen (SH, DKA, Tod) für beide Stufen anfragen**, nicht nur Effektschätzungen – sie schrumpfen schnell, und welche Stufe schätzbar ist, ist selbst der Befund.

**Die Schwellenwerte für die Berichterstattung nutzen, nicht für die Inferenz.** Das kontinuierliche Modell innerhalb des Stratums oben (CV kontinuierlich modelliert bei Nutzern mit GMI <7 %) ist die statistisch effiziente Variante und hängt von keinem Grenzwert ab. Die Stufen dienen dazu, das Ergebnis *vergleichbar* zu machen – mit der ATTD-/DDG-Sprache, mit der publizierten 1,82 und mit der CRS-Spezifikation – und das kontinuierliche Modell dazu, zu *schätzen*. Zum Schätzen zu dichotomisieren erzeugt erst das Problem der dünn besetzten Zellen.

**Alternative Quellen**: **DPV** (führt zunehmend CGM-/AGP-Kennzahlen – und über denselben Kanal wie die Studie zu den akuten Raten im Forschungsvorschlag, sodass ein Zugang beides tragen könnte); **Okuno 2025**, das Assoziationen pro Kennzahl bereits kontinuierlich statt per 2×2 modelliert, allerdings in einer **gemischten VA-Population mit 65 % T2D / 35 % T1D**, also nur für Richtung und Struktur.

**Warum es sich auch dann lohnt, wenn es scheitert.** Ein Nullergebnis – die CV trägt innerhalb guter mittlerer Einstellung kein unabhängiges Signal – würde den Mehrwert des CRS innerhalb des Bandes wesentlich schwächen, also den Teil, der ihn vom Tarif LD0U unterscheidet. **Deshalb lohnt es sich auch dann, wenn es scheitert.**

**Hinweis zur KI-Unterstützung.** Bei der Erstellung dieses Dokuments wurde Claude (Anthropic) eingesetzt; Zweck, Umfang und Verantwortung sind in der [README](README.md#ki-unterstützung) beschrieben.
