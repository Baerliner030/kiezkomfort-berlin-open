# Kiezkomfort
index.html herunterladen und in einem Browser mit JavaScript öffnen. Die Datei enthält den vollständigen Datenstand als JSON im Element data. Für den identischen Stand ist kein Build erforderlich.

Für neue Daten in einer Kopie unter Linux mit Bash, curl, Python 3 und GDAL mit Python-Bindings und GEOS ausführen:

    bash get kuehle_raeume:kuehle_raeume trinkwasserbrunnen:trinkwasserbrunnen ruhigegebiete_2024:b_ruhigegeb2024_ruef ua_umweltgerechtigkeit2023:z_gesamt_umwelt2023 alkis_bezirke:bezirksgrenzen gewaesserkarte:e_gew_gewaesser_fl
    /usr/bin/python3 build.py

Bei Änderungen an Zahl, Feldern oder Lizenz vor Verwendung die Prüfwerte in build.py, template.html und test.py sowie Zahlen in den Texten prüfen. Das Datum wird beim Build gesetzt. Nur am Abrufdatum bauen. query.py mit dem letzten URL-Segment je Datensatz aus DATEN.md als Argumenten fragt die Lizenzmetadaten ab.

Browserprüfung mit Python Playwright und installiertem Chromium über python test.py. Optional TEST_BROWSER als absoluter ausführbarer Pfad. Getestet mit Headless Chromium aus @sparticuz/chromium 131.0.1. Test erzeugt print.pdf und broken.html. Protokoll in checks.

## Was prüft die App?
Suche mit Enter oder Suchen auslösen, Treffer mit Tab und Enter wählen. Teilnamen, Bezirke und IDs sind kombinierbar. Stuelerstrasse und Stülerstraße führen zum selben Planungsraum. Die Suche verarbeitet keine Standortdaten und sendet keine Anfragen.

Lücke verstehen zählt aus 542 Planungsräumen die 121 mit hoher thermischer Belastung. OGR PointOnSurface liefert je Gebiet einen Innenpunkt. Verglichen wird die kürzeste euklidische Distanz zu allen 140 erfassten kühlen Räumen im metrischen EPSG 25833. Punkte sind auf Meter gerundet, das Ergebnis wird erst nach dem Radiusvergleich gerundet. 107, 89 und 50 Prüfpunkte liegen weiter als 300, 500 und 1000 Meter entfernt. Das sind frei gewählte Prüfgrenzen. Fußwege, individuelle Wohnorte und reale Versorgung sind unbekannt.

Datenstand 20.12.2026. Die eingebetteten Daten sind der reproduzierbare Stand. Live-Quellen können sich ändern. Eigener Quellcode: MIT (LICENSE). Redaktionelle Eigeninhalte und Erklärbär: CC BY 4.0 (CREDITS.md). Amtliche Daten: DL-DE Zero 2.0 (DATEN.md). Daten und externe Werkzeuge siehe DATEN.md. Automatisierte Browserprüfung in test.py. Die Testdateien broken.html und print.pdf entstehen lokal.

## Version 6
Die Gesamtkarte zeigt 542 Planungsräume. Bezirksname zum Zoomen wählen, anschließend eine Fläche für den Prüfauftrag. Alternativ nach Stülerstraße suchen und den Treffer mit Tab und Enter wählen. Nach der Auswahl öffnet „Details & Quellen“ auch die Bezirks- und Kiezliste. Über „Zur Prüfliste“ lässt sich ein weiterer Planungsraum auswählen. Hohe thermische Belastung und eine Entfernung über dem gewählten Radius sind die beiden Bedingungen. Sortierung nach ungerundeter Entfernung absteigend, bei Gleichstand alphabetisch. Die Sortierung ist eine Prüfhilfe. Kein Routing, keine Ableitung von Bevölkerungsanteilen oder tatsächlicher Unterversorgung.

python verify.py prüft den Datenstand unabhängig vom Browser. Mit python verify.py vorher.html zusätzlich die eingebetteten Daten vergleichen. python test.py prüft die Anwendung in Chromium bei 320, 390 und 1280 Pixeln. Die Prüfliste berücksichtigt alle erfassten kühlen Räume unabhängig vom Filter der Ortssuche.

Die vorbereitete index.html läuft lokal ohne Netz. geo.py verarbeitet die amtlichen Bezirks- und Gewässerdaten. Die Demo nutzt Systemschriften.

python test.py verwendet Chromium offline, erzeugt lokale Prüfdateien und testet bei 320, 390 und 1280 Pixeln. Für den Vergleich mit Version 4 python verify.py mit dem Pfad zu deren HTML aufrufen. Für neue Daten Stichtag, Tests, Legende, Lizenzen und Schwellen prüfen.

## Bedienung und Tests
Die Einstiegsfrage ist freiwillig und wird bei jedem neuen Laden angezeigt. Die Anleitung kann über Hilfe erneut geöffnet werden. Keine Anmeldung, Speicherung oder Telemetrie. Escape schließt zuerst die Anleitung, dann die aufgeklappten Details, dann die Auswahl. Bei Auswahl über die Suche geht der Fokus zum Suchfeld zurück, nach einem Kartenklick zu „Ganz Berlin“.

Zusätzlich für die Druckprüfung wird pdftotext aus Poppler benötigt. test.py prüft im Offline-Browser beide Hilfewege, die Auswahl von Stülerstraße und Alexanderplatzviertel über Kartenkoordinaten, den tatsächlichen Klickpunkt der Schaltfläche „Ganz Berlin“, den Radiusvergleich und den Inhalt der erzeugten PDF. Echte Endgeräte und Screenreader bleiben separat zu prüfen.

Der stilisierte Erklärbär ist eine neue, eigens für diese Fassung erstellte SVG-Illustration und kein amtliches Logo.

## Aktualisierung 21.12.2026
Das Deploy-Artefakt ist ausschließlich index.html unter /kiezkomfort/. Diese Version nutzt Systemschriften.  Die Kartendaten bleiben auf dem Stand des ursprünglichen Snapshots. DATEN.md beschreibt den Barrierencheck. Tabelle und CSV umfassen alle Planungsräume des gewählten Bezirks. Beim Import die achtstellige PLR_ID als Text lesen. Für den Browsertest Python Playwright, Chromium und Poppler bereitstellen. python test.py öffnet die Datei direkt. Mit ENTRY als HTTPS-Ziel wird der lokale Build unter ../build/kiezkomfort/index.html offline für diesen Pfad eingesetzt.


## Council-Runde: Prüfblätter weitergeben
Ein Prüfblatt besitzt jetzt einen Link mit der achtstelligen Planungsraum-ID (`plr`) und dem Prüfradius in Metern (`radius`, 300/500/1000). Beim Öffnen wählt die Demo das Blatt direkt, ohne Adressen oder Nutzerdaten zu übertragen. Unbekannte IDs werden ignoriert. Der kurze Prüfauftrag hält bestätigte Öffnungszeiten, Zugänglichkeit und Rückmeldung getrennt. Datensatz und Berechnung unverändert.
