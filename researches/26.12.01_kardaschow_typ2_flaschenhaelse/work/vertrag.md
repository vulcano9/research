# Bauauftrag: bericht.html „Was hält uns von Typ II ab?“

Ziel-Datei: `researches/26.12.01_kardaschow_typ2_flaschenhaelse/bericht.html` (eine Datei, offline, kein CDN, kein externes JS/CSS/Font).
Grundlage: `work/dossier_A.md` … `work/dossier_D.md` (Fakten), `work/quellen.json` (108 Quellen: title, url, local).
Nichts erfinden. Jede Zahl muss in einem Dossier stehen oder hier im Vertrag. Eigene Rechnungen als „eigene Rechnung“ kennzeichnen.

## Stil
- CSS 1:1 übernehmen aus `researches/26.11.27_firma_aus_dem_lager/bericht.html` (Variablen --paper #fcfbf8 usw., .wrap 840px, .summary, .note, .tablewrap, .tool/.controls/.ctrl, .simstats, details/summary mit +/−, .sources, .foot, .badge). Nur ergänzen, was neu gebraucht wird.
- Einfaches Deutsch, kurze Sätze, Fachbegriffe beim ersten Mal in Klammern erklären (z. B. „Delta-v (die Geschwindigkeitsänderung, die eine Rakete schaffen muss)“).
- unslop-ui-Regeln (`.opencode/skills/unslop-ui/SKILL.md`, mit Surface): keine Eyebrows, keine 01/02/03-Deko-Nummern, keine Emojis, keine Gedankenstriche (—) und keine „ - “ als Gedankenstrich, keine farbigen Randstreifen, keine Deko-Badges, keine Pfeile in Links (außer „← Zur Übersicht“), Überschriften in Satzschreibweise, keine Floskeln. Diagramme: kein Rahmen, keine Legende wenn direkte Beschriftung geht, Haarlinien.
- Handy: alles ab 360 px lesbar, Tabellen in `.tablewrap` mit overflow-x, Grids mit `minmax(0,1fr)`, Canvas/SVG responsiv (width 100 %, Höhe fest in px).

## Aufbau
1. `<a class="back" href="../../index.html">← Zur Übersicht</a>`, `<h1>Was hält uns von Typ II ab?</h1>`, `.sub`: „Recherche vom 01.12.2026 · 4 Recherche-Agenten, 108 gespeicherte Quellen, Kernzahlen selbst nachgeprüft“.
2. `.summary` „Kurz gesagt“ mit 5 Punkten:
   - Die Menschheit nutzt rund 19 TW. Typ II heißt: die ganze Leistung der Sonne, 3,8 × 10²⁶ W. Das ist 20 Billionen Mal mehr (Faktor 2 × 10¹³).
   - Auf der Erde geht das nicht. Jede genutzte Energie wird zu Wärme. Schon bei 1 % der Sonnenstrahlung, die auf die Erde fällt (rund 90-mal heute), wärmt die Abwärme allein die Erde um etwa 1 Grad.
   - Von der Erde aus geht es auch nicht. Die Menschheit bringt rund 3.200 t pro Jahr in den Orbit. Selbst ein Schwarm für 1 % der Sonne bräuchte bei dünner Folie 2,9 × 10²⁰ kg.
   - Der eigentliche Flaschenhals ist eine Maschine, die es noch nicht gibt: eine Fabrik im All, die sich aus Gestein und Sonnenlicht selbst nachbaut. Fehlen ihr auch nur 1 % Teile von der Erde, wächst sie nicht mehr exponentiell, sondern nur so schnell wie die Raketen liefern.
   - Am schwersten wiegen dafür Chips im All (eine Chipfabrik wiegt rund 35.000-mal mehr als die Chips, die sie herstellt), Wärmeabfuhr im Vakuum und autonome Roboter. Geld, Recht und Startgenehmigungen bremsen zusätzlich.
3. `<h2>Wo wir stehen</h2>` – interaktive **Kardaschow-Leiter** (SVG oder Canvas, logarithmische Achse 10¹² bis 10²⁷ W) mit direkt beschrifteten Marken:
   - Kardaschows Typ I von 1964: 4 × 10¹² W (damaliger Verbrauch der Menschheit)
   - Menschheit 2025: 1,9 × 10¹³ W (600 EJ Primärenergie, Energy Institute 2026)
   - Sonnenstrahlung, die die Erde aufnimmt (heutiger Typ I): 1,74 × 10¹⁷ W
   - Sonne (Typ II): 3,83 × 10²⁶ W
   Darunter ein `.tool` mit Schieberegler „Wachstum des Energieverbrauchs pro Jahr“ (0,5 % bis 5 %, Start 1,7 %; Beschriftung: 2025 waren es 1,7 %, im 10-Jahres-Schnitt 1,4 %). Ausgaben (.simstats, 3 Werte): „Jahre bis Typ II“ = ln(3,83e26/1,9e13)/r; „Jahre bis die Abwärme die Erde um 1 Grad wärmt“ = ln(1,7e15/1,9e13)/r; „Jahre bis die Erdoberfläche kocht (2,2 × 10¹⁷ W)“ = ln(2,2e17/1,9e13)/r. Jeweils mit Jahreszahl (2025 + t). Satz darunter: Die Wand kommt Jahrhunderte vor dem Ziel. Wer weiter wachsen will, muss die Energie im All nutzen.
   Zweiter kleiner Rechner „Abwärme auf der Erde“: Schieberegler Leistung (log, 10 TW bis 220.000 TW, Start 19 TW). Formel (eigene Rechnung aus Dossier A): Q = P / 5,1e14 W/m²; ΔT = 288 × (((240 + Q)/240)^0,25 − 1) K. Ausgabe: Q in W/m² und ΔT. Vergleich: Treibhausgase heute 2,7 W/m². Hinweis: grobe Rechnung ohne Wolken und Eis.
   Kurzer Hinweis (`.note`): Sagans Formel K = (log10 P − 6)/10 ergibt heute 0,73. Nach derselben Formel hat die Sonne 2,06, nicht 2. Formel und Typen passen nicht genau zusammen. Hier gilt: Typ II = Leistung der Sonne.
4. `<h2>Fünf Mauern hintereinander</h2>` – die Leitidee als Kette (5 Karten in einer Reihe, auf dem Handy untereinander; Klick/Tap auf eine Karte zeigt darunter 2–3 Sätze und die 2 härtesten Zahlen):
   1. Die Erde (Abwärme): Wachstum auf der Erde endet an der Wärme, nicht am Brennstoff.
   2. Die Startrampe (Raketengleichung): von der Erde kommen nur 6,5 % der Startmasse in den Orbit; 3.193 t/Jahr (2025, GCAT; Flight Atlas: 2.877 t).
   3. Die Fabrik (Selbstvermehrung): kein System baut sich heute selbst nach; Studien schaffen 90–96 % Schließgrad (Anteil der eigenen Teile, die eine Fabrik selbst herstellen kann).
   4. Die Fläche (kg/m² und Wärme): bei 42 kg/m² deckt Merkur nur 1,4 % einer Hülle bei Erdabstand; jedes Watt Strom braucht im All Kühlfläche (Google: Solar ~400 W/m², Radiator ~450 W/m²).
   5. Die Menschen (Geld, Recht, Überleben): Raumfahrt ist 0,58 % der Weltwirtschaft; Weltraumvertrag 1967 verbietet Aneignung von Himmelskörpern.
   Die Reihenfolge ist logisch (wer Mauer 3 schafft, umgeht 1 und 2), das ist kein Deko-Nummerieren; die Zahlen dürfen bleiben.
5. `<h2>Alle Flaschenhälse</h2>` – filterbare Liste (Knöpfe .btn mit aria-pressed: Alle, Energie auf der Erde, Weg ins All, Fabrik im All, Physik im All, Gesellschaft; Sortierung: nach Stärke / nach Bereich). Jeder Eintrag als Karte: Name (h3), Stärke als „Stärke 4 von 5“ + kleiner Balken (5 Kästchen), „Warum er bremst“ (1–2 Sätze), „Harte Zahl“, „Was helfen könnte“, Quellen-Link(s) (Original + „lokale Kopie“). Über der Liste ein Satz: Die Stärke ist eine Einschätzung aus der Recherche, keine Messung.
   Einträge (Inhalte aus den Abschnitten „Flaschenhälse“ der Dossiers, zusammengelegt wie hier angegeben):
   - Energie auf der Erde: Abwärme der Erde (A F1, 5) · Tritium für Fusion (A F2, 5) · Werkstoffe für Fusionsreaktoren (A F3, 4) · Supraleiterband HTS (A F4, 3) · Silber und Kupfer (A F5 + C F7, 3) · Stromnetz und Transformatoren (A F6, 3) · Ein Land liefert fast alles (A F7 + C F6: 93,2 % Polysilizium, 96,6 % Wafer, 99 % Gallium, 91 % Raffination Seltene Erden, 3) · Uran-Anreicherung (A F8, 2)
   - Weg ins All: Raketengleichung und Startkosten (B F1, 5) · Betankung im Orbit (B F2, 5) · Startgenehmigungen (B F5, 4: 25 genehmigt, 456 beantragt) · Xenon für Ionenantriebe (B F4, 4) · Weltraumschrott (B F6, 4) · Material für den Weltraumlift (B F7, 3)
   - Fabrik im All: Selbstvermehrung fehlt (C F1 + D 5 + B F3, 5) · Chips im All, Schließgrad (C F2, 4; 35.000 : 1) · Bergbau auf Asteroiden (C F4, 4) · Rohstoffe vor Ort nutzen, ISRU (C F5, 3; MOXIE 12 g/h) · Chipfertigung auf der Erde, ASML (D 1+2, 5; 48 EUV-Maschinen 2025) · Autonome, strahlungsfeste Rechner (D 4, 4)
   - Physik im All: Wärmeabfuhr im Vakuum (D 3, 5) · Gewicht pro Fläche (C F3, 4) · Strahlung für Menschen (B F8, 3)
   - Gesellschaft: Kapital und langer Atem (D 6, 4) · Recht im All (D 7, 3) · Überleben lange genug, „Great Filter“ (D 8, 5, Hinweis „unsicher, keine Zahl“)
   Daten als JS-Array im Script, Rendern per JS; ohne JS soll eine `<noscript>`-Zeile sagen, dass die Liste JavaScript braucht.
6. `<h2>Der Schließgrad-Rechner</h2>` – Kern-Interaktion. Text davor (2–3 Sätze): Eine Fabrik im All wächst exponentiell nur, wenn sie alle Teile selbst baut. Jedes Teil, das sie nicht bauen kann, muss mit der Rakete kommen. Dann wächst sie höchstens so schnell, wie Nachschub kommt geteilt durch den fehlenden Anteil.
   Regler: Schließgrad (Stufen: 90 %, 96 %, 99 %, 99,9 %, 99,99 %, 100 %; Start 96 %), Verdopplungszeit der Fabrik (0,25–10 Jahre, Start 1 Jahr; NASA-Studie 1980: 1 Jahr), Nachschub von der Erde in t/Jahr (log 1.000 bis 10.000.000, Start 3.200), Wachstum der Startkapazität pro Jahr (0 bis 20 %, Start 0 %), Ziel (Auswahl: „1 % der Sonne, dünne Folie 0,1 kg/m²: 2,9 × 10²⁰ kg“, „Ganze Sonne, 0,1 kg/m²: 2,9 × 10²² kg“, „Merkur, nutzbarer Teil: 1,7 × 10²³ kg“). Startmasse 100 t (NASA 1980).
   Modell (eigene Rechnung): dM/dt = min(M·ln2/τ, S(t)/(1−c)) mit S(t) = S0·e^(g·t); c = 1 ⇒ nur exponentiell. Schrittweise integrieren (dt adaptiv, z. B. 0,02 Jahre bis 2000 Jahre, danach analytisch: bei g=0 lineare Restzeit (Ziel−M)·(1−c)/S0).
   Ausgaben: „Jahre bis zum Ziel“ (bei > 10.000 Jahren als 10^x Jahre schreiben), „Erreicht im Jahr“, „Was bremst“ (Text: „die Fabrik selbst“ oder „der Nachschub von der Erde“). Diagramm (Canvas, log-Y Masse, X Jahre, Haarlinien, direkte Beschriftung von Ziel-Linie und Kurve, keine Legende) für die ersten min(T, 300) Jahre.
   Darunter 3 Knöpfe für Szenarien: „Heute (96 %, 3.200 t)“, „Starship-Traum (99 %, 1 Mio. t/Jahr, +10 %/Jahr)“, „Vollständige Saat (100 %)“.
   Ergebnis-Satz unter dem Rechner (fest): Mit 100 % braucht die Saat von 100 t bei einer Verdopplung pro Jahr rund 52 Jahre bis zum 1-%-Schwarm. Mit 96 % und heutigem Nachschub wären es rund 3,6 × 10^12 Jahre (Ziel × 4 % ÷ 3.200 t/Jahr), länger als das Alter des Universums. Der Unterschied zwischen 96 % und 100 % ist größer als jeder Fortschritt bei Raketen.
7. `<h2>Was am meisten hilft</h2>` – kleine Abhängigkeits-Grafik (inline SVG, responsiv, ~5–8 Knoten): „Selbstvermehrende Fabrik“ in der Mitte; sie braucht: Chips im All, Autonomie, Wärmeabfuhr, Bergbau/ISRU; sie macht überflüssig oder entschärft: Raketengleichung, Startgenehmigungen, Abwärme der Erde, Kapital, Rohstoff-Konzentration auf der Erde. Danach eine Tabelle „Hebel | Was er löst | Stand heute | Quelle“ mit 5 Zeilen: Betankung im Orbit (Test frühestens Q1 2027), Massentreiber auf dem Mond (O'Neill 1974, Mond-Version 1,8 kt bis 3,3 Mt pro Jahr, nie gebaut), Chipfabrik im All (NASA 1980: 7 t, 20 kW in der 100-t-Saat), heiße Radiatoren (Fläche sinkt mit T⁴; ISS: 70 kW gesamt), Robotik (2025 rund 13.000 humanoide Roboter ausgeliefert, Omdia).
8. `<h2>Ein unvernünftig ehrgeiziger Plan</h2>` – klar als Gedankenexperiment gekennzeichnet (Satz: „Gedankenexperiment, eigene Ableitung aus den Quellen, keine Prognose“). 6 Schritte (echte Reihenfolge, Nummern erlaubt), je 1–2 Sätze + Bedingung:
   1. Raketen tanken im Orbit und starten täglich (heute: 25 Starship-Starts pro Jahr genehmigt, 456 beantragt).
   2. Eine 100-t-Saat landet auf dem Mond, Chips kommen noch von der Erde (Mond → Orbit braucht 1,87 km/s statt 9,4 km/s).
   3. Ein Massentreiber schießt Mondgestein in den Orbit.
   4. Die Saat lernt Chips zu bauen: Schließgrad 100 %. Das ist der eigentliche Durchbruch.
   5. Ableger fliegen zu Merkur und Asteroiden (Merkur: 3,3 × 10²³ kg, gut die Hälfte nutzbar).
   6. Der Schwarm wächst: rund 52 Verdopplungen von 100 t bis 1 % der Sonne (eigene Rechnung, wie Rechner).
   Abschluss-Satz: Kein Schritt braucht neue Physik. Jeder braucht eine Maschine, die es noch nicht gibt.
9. `<h2>Details</h2>` – nur zugeklappte `<details>`:
   - „Wo die Quellen sich widersprechen“: Masse im Orbit 2025 (2.877 t vs. 3.193 t); Shuttle-Preis pro kg (14.186 / 54.500 / 60.000 / 79.100 $); Tankflüge pro Mondlandung (6–8 Musk vs. 20 NASA); Taiwan-Anteil (68–80 % belegt, „90 %“ nicht belegt); Artemis-Accords 76 (NASA, 28.09.2026) oder 77; humanoide Roboter 2025 (7.000 bis 19.000 je nach Zählung); Armstrong 40 Jahre vs. Mijic (10 Tage vs. 10 Jahre pro Schub); Sandbergs 42 kg/m² nicht nachprüfbar; Tritium-Vorrat 25 kg vs. 35–48 kg.
   - „Selbst korrigiert“: Dossier C nannte 382 kg als alles, was die Menschheit aus dem All geholt hat. Das ist nur Apollo. Dazu kommen Luna (301 g), Chang'e 5 (1.731 g), Chang'e 6 (1.935 g) und Asteroidenproben (127 g): zusammen rund 386 kg. Asteroiden-Anteil 0,03 %. · Starlink-Zahl: 11.174 aktive Satelliten (KeepTrack, 28.11.2026).
   - „Stand der Dinge Ende 2026“: Starship Flug 15 (13./14.11.2026) erster Turm-Fang der Oberstufe; Betankung nie versucht; Artemis III (Sommer 2027) landet nicht, erste Landung Artemis IV 2028; ITER D-T-Betrieb 2039; Helion: 50 MW nicht 2028; Starts 2026 bis 1.12.: 284, 7 weniger als 2025 zum gleichen Datum.
   - „Quellen“: alle 108 Einträge aus `work/quellen.json`, gruppiert nach Teil (A Energie, B Weg ins All, C Rohstoffe und Fabrik, D Chips, Wärme, Geld, Recht) per Präfix des local-Pfads; je `<li><a href=url>title</a><span class="loc"><a href="local">lokale Kopie</a></span></li>`.
10. `.foot`: „Recherche: 4 Agenten (DeepSeek V4.1 Flash) mit ketch, Zusammenführung und Prüfung: Claude. Stand 01.12.2026. Die Stärke-Werte sind Einschätzungen. Rechner sind vereinfachte eigene Modelle.“

## Quellen im Text
Unter Zahlen-Blöcken eine `.src`-Zeile mit 1–3 Links (Original-URL) plus „lokale Kopie“ (relativer Pfad `sources/...`). URLs und Pfade nur aus `work/quellen.json`.

## Technik
- Kein Framework. Ein `<script>` am Ende. Keine Konsolenfehler. `"use strict"`.
- Zahlenformat deutsch (Tausenderpunkt, Komma), Hochzahlen als `×10<sup>n</sup>`.
- Barrierefrei: Regler mit `<label for>`, Knöpfe echte `<button>`, Fokus sichtbar, Karten der Mauern als `<button aria-expanded>`.
- Keine Bilder nötig. Dateigröße < 250 KB.

## Prüfen vor Abgabe
- `python3 -c "import html.parser"`-Parse ohne offene Tags (z. B. kleines Skript mit HTMLParser, das Stack prüft).
- `google-chrome --headless=new --disable-gpu --dump-dom "file://…/bericht.html" > /tmp/opencode/kd2_dom.html` und prüfen, dass die Flaschenhals-Liste 26 Karten enthält.
- Screenshots: `google-chrome --headless=new --disable-gpu --hide-scrollbars --window-size=1000,6000 --screenshot=/tmp/opencode/kd2_1000.png "file://…"` und `--window-size=500,9000 … kd2_500.png`; anschauen und Überbreite/Überlappung beheben.
- `grep -c "—" bericht.html` muss 0 sein.
