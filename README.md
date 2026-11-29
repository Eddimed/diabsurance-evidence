# CGM-basierte Risikostratifizierung bei Typ-1-Diabetes für Lebens- und Berufsunfähigkeitsversicherung — Evidenzdossier

[English](README.en.md) · **Deutsch**

**Arbeitsentwurf v1.0, 2026-11-29. Nicht peer-reviewed.**

Dieses Repository sammelt die Evidenz hinter einer Idee: Bei Menschen mit Typ-1-Diabetes (T1D), die ein kontinuierliches Glukosemonitoring (CGM) oder ein automatisiertes Insulindosierungssystem (AID) nutzen, sollten bessere glykämische Einstellung und weniger Komplikationen in den Prämien der Risikolebensversicherung (RLV) und der Berufsunfähigkeitsversicherung (BU) berücksichtigt werden. Der CGM-Risikoscore (CRS) ist ein Vorschlag, wie das gelingen könnte. Das Material richtet sich an Rückversicherungs- sowie Lebens- und BU-Aktuarinnen und -Aktuare, an Gutachter im Umfeld der DAV und an Epidemiologen.

**Stand.** Das Projekt, aus dem diese Arbeit stammt, ruht, weil sich kein Versicherer als Partner fand. Das Material wird offen veröffentlicht, damit andere es nutzen, prüfen und darauf aufbauen können — im besten Fall, damit ein Versicherer ein verbessertes BU-Produkt für Menschen mit Diabetes anbietet. Heute gibt es ein BU-Produkt für Menschen mit Diabetes, es ist aber sehr teuer; die Lücke sind bessere Prämienzuschläge, die den Fortschritt bei CGM und AID abbilden. Der Entwurf wurde der DDG-Arbeitsgruppe Soziales zur Stellungnahme übergeben; eine Begutachtung ist nicht abgeschlossen.

## Einstieg

| Datei | Inhalt |
|---|---|
| [`crs_overview_de.md`](crs_overview_de.md) | Übersicht: Was der CGM-Risikoscore ist, wie er ablaufen würde und was dafür belegt ist (deutsch) |
| [`evidence_brief_mortality.md`](evidence_brief_mortality.md) | Leitdokument (englisch): T1D-Mortalitätsevidenz (Kim 2026, Wei 2025, DCCT/EDIC) und was sie für die Preisbildung in der Lebensversicherung bedeutet |
| [`evidence_brief_reinsurance.md`](evidence_brief_reinsurance.md) | Dasselbe für die Berufsunfähigkeit (BU), englisch |
| [`exec_brief_de.md`](exec_brief_de.md) | Deutsche Kurzfassung |
| [`research_proposal_cgm_bu_gkv_de.md`](research_proposal_cgm_bu_gkv_de.md) / [englisch](research_proposal_cgm_bu_gkv.md) | Offener Forschungsvorschlag für eine retrospektive Kohortenstudie (deutsche Abrechnungsdaten und Daten der Rentenversicherung), und eine kleine DPV-Registerstudie |
| [`research_question_variability_reanalysis_de.md`](research_question_variability_reanalysis_de.md) / [englisch](research_question_variability_reanalysis.md) | Offene Re-Analysefrage an die Kim-Kohorte: Sagt glykämische Variabilität Ergebnisse innerhalb guter mittlerer Einstellung voraus? |
| [`knowledge/actuarial/hr_to_premium_bridge.md`](knowledge/actuarial/hr_to_premium_bridge.md) | Vom Hazard Ratio zur Prämie: die Kette der Annahmen (A1–A7) |
| [`knowledge/actuarial/crs_calibration.md`](knowledge/actuarial/crs_calibration.md) | Die Kalibrierung der CRS-Bänder |
| [`evidence/verification_log.md`](evidence/verification_log.md) | Was gegen den Volltext geprüft, was korrigiert wurde und was noch offen ist |
| [`glossary.md`](glossary.md) | Abkürzungen (klinisch, epidemiologisch, aktuariell, regulatorisch) |
| [`knowledge/ARCHITECTURE.md`](knowledge/ARCHITECTURE.md) | Wie `evidence/` und `knowledge/` zusammenhängen |

`evidence/` enthält je Quellenarbeit ein Memo; `knowledge/` ordnet sie nach Themen (Mortalität, Invalidität, Aktuarielles, Regulatorisches); `plots/` und `scripts/` erzeugen die Abbildungen neu (`pip install -r requirements.txt`, dann `python plots/<Skript>.py`). Die Dokumente sind überwiegend auf Englisch verfasst.

## Vor dem Zitieren einer Zahl lesen

- **Vier Geltungsbereiche sind nicht dieselbe Population.** Die Mortalitätsevidenz betrifft ausschließlich T1D; der Allianz-Diabetikertarif gilt für alle Diabetesformen und wird über den HbA1c bepreist; das CRS-Kriterium lautet „Menschen mit Diabetes, die ein CGM nutzen“. Ein T1D-Befund darf nicht auf Diabetes allgemein übertragen werden.
- **„Allgemeinbevölkerung“ ist nicht die „Standardklasse“ eines Versicherers.** Die Standardklasse eines Versicherers sind versicherte Leben (individuell geprüfte Todesfallleistungen werden aus der Nichtrauchertafel bepreist). Auf die DAV 2008 T umgerechnet liegen die Paritätsergebnisse bei etwa 1,03–2,10 und nicht bei Standard. Einzelheiten: `knowledge/actuarial/hr_to_premium_bridge.md` §2.1.
- **CGM-Effekte sind beobachtend und kurz.** Die zentrale Kim-2026-Kohorte vergleicht CGM-Nutzer mit Nicht-Nutzern (nicht mit der Allgemeinbevölkerung), hat eine mediane Nachbeobachtung von 1,6 Jahren und ist koreanisch. Langzeitdaten zu CGM und Mortalität oder zu CGM und Berufsunfähigkeit gibt es nicht; `evidence/study_durations.md` beschreibt, was jedes Nachbeobachtungsfenster erkennen kann.
- **Quellen sind gekennzeichnet.** „Verified“ heißt, dass der Volltext gegen das Memo gelesen wurde; `[requires verification]` oder `[unverified]` heißt, dass das nicht geschehen ist. Das Protokoll steht in `evidence/verification_log.md`.
- **Bekannte offene Punkte in diesem Entwurf:** Der Allianz-Vergleich beruht auf vier gematchten Angebotspaaren aus einem Tool an einem Tag (das HbA1c-Band wurde nicht erfasst); die für BU genannten Zuschlagshöhen sind gängige Angaben aus der Praxis ohne veröffentlichte Quelle; der Tarifmechanismus der Allianz ist anhand der Produktseite beschrieben, die Versicherungsbedingungen wurden nicht geprüft; rechtliche Einschätzungen (DSGVO, §213 VVG, §20 AGG) sind die des Autors und nicht juristisch geprüft; der illustrative CGM-Subgruppenwert für 2026 in `evidence_brief_mortality.md` §4.5 ist Rechnung und keine Beobachtung, und seine Hauptunsicherheiten (Übertragung des koreanischen aHR auf Deutschland; mögliche Doppelzählung von CGM-Effekten in den Eingangswerten) sind offen.

## Interessenkonflikt

Der Autor ist Versicherungsmakler (§34d GewO) und lebt mit T1D. Das CRS-Konzept wurde mit kommerzieller Absicht entwickelt, und der Autor hat weiterhin ein berufliches Interesse an besserem BU-Schutz für Menschen mit Diabetes.

## Förderung

Die Arbeit wurde im Rahmen des Programms *Innovationsprogramm für Geschäftsmodelle und Pionierlösungen (IGP)* des Bundesministeriums für Wirtschaft gefördert (Vorhaben „Berufsunfähigkeitsversicherung für gut eingestellte DiabetikerInnen“, Förderkennzeichen (FKZ) 16GM404501). Der Fördergeber ist für den Inhalt nicht verantwortlich.

## KI-Unterstützung

Bei der Erstellung der Memos, Briefs, des Forschungsvorschlags und der Abbildungsskripte wurde Claude (Anthropic, Modelle der Claude-Familie, eingesetzt über Claude Code, 2026) verwendet: zur Strukturierung, für Entwurfsformulierungen, für die deutsch-englische Übersetzung, zur Unterstützung bei der Literaturrecherche sowie für Berechnungen und Skripte. Der Autor hat die Inhalte gesichtet und trägt die Verantwortung für sie. Claude ist nicht Autor. Nicht alle Quellenangaben wurden gegen den Volltext geprüft, aber die wesentlichen; der Prüfstatus ist je Quelle in `evidence/verification_log.md` festgehalten, und Einträge ohne „verified“-Kennzeichnung sind als ungeprüft zu behandeln.

## Lizenz

Texte, Tabellen und Abbildungen: **CC BY 4.0**. Skripte und Build-Dateien: **MIT**. Copyright (c) 2026 Dr. Bernd Reinhold. Material Dritter ist nicht erfasst. Siehe [`LICENSE.md`](LICENSE.md) und [`LICENSES/`](LICENSES/).

## Zitieren

Reinhold B (2026). *CGM-based risk stratification of type 1 diabetes for life and disability insurance: evidence dossier (working draft v1.0).* Diabsurance. Version 1.0, Zenodo. <https://doi.org/10.5281/zenodo.24664563> (DOI dieser Version; [10.5281/zenodo.24664562](https://doi.org/10.5281/zenodo.24664562) verweist auf die jeweils neueste Version). Repository: <https://github.com/Eddimed/diabsurance-evidence>. Maschinenlesbar: [`CITATION.cff`](CITATION.cff).

## Mitwirken

Dieses Repository ist ein zitierbarer Stand und kein aktiv gepflegtes Projekt. Das Release v1.0 wird getaggt, damit es zitiert werden kann (DOI: [10.5281/zenodo.24664563](https://doi.org/10.5281/zenodo.24664563)); spätere Änderungen erscheinen als neue, getaggte Versionen. Issues sind offen für Korrekturen, neue Quellen und Gegenevidenz. Da das Projekt ruht, können Antworten dauern, und es gibt noch kein Backlog und keinen Beitragsleitfaden; beides wird ergänzt, falls jemand auf dem Material aufbauen möchte.

## Kontakt

Dr. Bernd Reinhold — bernd.reinhold@diabsurance.de.
