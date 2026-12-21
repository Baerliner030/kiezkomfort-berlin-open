
## Daten und Drittanbieter
Alle fünf Geodienste laut Berliner Datenregister unter [Datenlizenz Deutschland – Zero 2.0](https://www.govdata.de/dl-de/zero-2-0). Die MIT-Fassung gilt ausschließlich für eigenen Code. Die HTML-Datei enthält einen bearbeiteten Auszug.
- [Kühle Räume](https://daten.berlin.de/datensaetze/kuhle-raume-hitzeschutz-wfs-89e7079b) · Senatsverwaltung für Wissenschaft, Gesundheit und Pflege Berlin
- [Trinkwasserbrunnen](https://daten.berlin.de/datensaetze/trinkwasserbrunnen-wfs-47dba2c3) · Berliner Wasserbetriebe
- [Ruhe- und Erholungsflächen](https://daten.berlin.de/datensaetze/ruhige-gebiete-und-ruhe-und-erholungsflachen-2024-wfs-76fcfd5b) und [Umweltgerechtigkeit](https://daten.berlin.de/datensaetze/umweltgerechtigkeit-2023-2024-umweltatlas-wfs-2d02ba21) · Senatsverwaltung für Mobilität, Verkehr, Klimaschutz und Umwelt Berlin

Externe Werkzeuge sind nicht mitgeliefert. GDAL/OGR (MIT-artig), GEOS (LGPL), Playwright (Apache 2.0), Chromium (BSD und Komponentenlizenzen) werden nur für Verarbeitung und Tests genutzt.

### Lizenzprüfung 20.12.2026
Jeweils im Berliner Datenregister per package_show geprüft. Die Datei licenses enthält die Titel und WFS-Adressen.
| Ebene | Lizenz | Feld und Reichweite |
|---|---|---|
| Kühle Räume | dl-zero-de/2.0 | rollstuhlgerechter_zugang und oeffnungszeiten, keine Zertifizierung |
| Brunnen | dl-zero-de/2.0 | einschränkungen, kein Livebetrieb |
| Erholungsflächen | dl-zero-de/2.0 | b_ruhigegeb2024_ruef, alle 50 mit gebietszo „Ruhe- und Erholungsfläche 2024 (RuEF)“ |
| Umweltgerechtigkeit | dl-zero-de/2.0 | z_gesamt_umwelt2023 mit bioklima, laerm und gruenvers auf Gebietsebene |
| [ALKIS Berlin Bezirke](https://daten.berlin.de/datensaetze/alkis-berlin-bezirke-wfs-ced31d7d) · Senatsverwaltung für Stadtentwicklung, Bauen und Wohnen Berlin | dl-zero-de/2.0 | bezirksgrenzen, namgem, gem. Nur Bezirksnamen werden übernommen. Jeder auf Meter gerundete Prüfpunkt liegt in genau einem der zwölf Polygone bzw. Multipolygone. Die letzten zwei Stellen von gem entsprechen bei allen 542 Zuordnungen den ersten zwei der Planungsraum-ID. |

## Gesamtkarte v5
[Gewässerverzeichnis Berlin](https://daten.berlin.de/datensaetze/gewasserverzeichnis-wfs-353f1716), Senatsverwaltung für Mobilität, Verkehr, Klimaschutz und Umwelt Berlin. Datenregister am 20.12.2026 geprüft, Datenlizenz Deutschland – Zero 2.0. WFS gewaesserkarte:e_gew_gewaesser_fl. Die Auswahl über gewname umfasst Spree, Havel, Dahme, Müggelspree, Landwehrkanal mit Flutgraben und Teltowkanal. Keine vollständige Gewässerkarte. Bezirksgeometrien aus ALKIS Berlin Bezirke werden ab v5 zusätzlich als Umrisse und für Labelpositionen genutzt. Gewässer und Bezirksumrisse sind mit 14 m Toleranz vereinfacht. Manuell verschobene Beschriftungen und Kürzel helfen bei kleinen Ansichten. Die Flächen dienen der Orientierung. Ruhige Flächen sind ausgewiesene RuEF, keine Garantie für aktuelle Ruhe. Punkte zeigen gemeldete kühle Räume ohne Live-Status. Die 542 Innenpunkte und sämtliche Orte entsprechen v4.

## Schriften
Die öffentliche Fassung nutzt ausschließlich Schriftarten des jeweiligen Systems; sie enthält keine Schriften als Dateien oder Binärdaten.

## Ergänzung vom 21.12.2026
Die Kartenebenen einschließlich der kühlen Räume sind der unveränderte Stand vom 20.12.2026. Für zwei zusätzliche Barrierenbeispiele erneuter Abruf des Berliner Gewässerverzeichnisses und des [Detailnetzes Berlin](https://daten.berlin.de/datensaetze/detailnetz-berlin-wfs-4f2045ef) am 21.12.2026. Beide SenMVKU, DL-DE Zero 2.0 laut Datenregister. Aus dem Detailnetz stammen Lage und Länge der Straßenabschnitte auf den Brücken. Die Zubringer sind geradlinig. Die Beispiele sind keine kürzesten Wege, keine Bestätigung begehbarer Zugänge und keine repräsentative Stichprobe.

Reproduktion in einem Arbeitsverzeichnis mit der HTML-Datei und den Skripten über bash streets.sh, bash get gewaesserkarte:e_gew_gewaesser_fl und /usr/bin/python3 barriers.py. Der Test prüft Schnitte mit Wassergeometrien und addiert in EPSG 25833 die beiden Luftlinien zur gewählten Brücke und die amtliche Abschnittslänge. Heine-Viertel West 395,63 + 51,23 + 62,87 ≈ 510 m, Reichenberger Straße West 333,51 + 58,97 + 298,49 ≈ 691 m. Diese beiden Vergleiche stammen aus einer gezielten Auswahl der gewässerquerenden Luftlinien nahe 500 m.
