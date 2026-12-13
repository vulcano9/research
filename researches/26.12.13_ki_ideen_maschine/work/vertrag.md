# Bauauftrag: bericht.html „Die Gradienten-Raffinerie: Wie man im KI-Zeitalter Milliarden-Ideen findet“

Projektordner (Anführungszeichen nötig): "/media/ziu/12 TB IronWolf/!_Alle_Coding_Projekte/Deep-Research_Opus/researches/26.12.13_ki_ideen_maschine"
Ziel-Datei: `bericht.html` (eine Datei, offline, kein CDN, kein externes JS/CSS/Font). Hilfsdateien nur in `work/` (z. B. `work/build.py`, `work/quellen.json`).

Grundlage, in dieser Rangfolge:
1. `work/strategie.md` (Gliederung, Kernaussagen; ist maßgeblich)
2. `work/faktencheck_1.md`, `faktencheck_2.md`, `faktencheck_3.md` (korrigieren die Dossiers; bei Widerspruch gilt der Faktencheck)
3. `work/dossier_A.md` … `dossier_F.md` (Zahlen und Quellen-URLs)
Nichts erfinden. Jede Zahl muss in einer dieser Dateien stehen. Eigene Rechnungen als „eigene Rechnung“ kennzeichnen, Einschätzungen als „Einschätzung“.

## Schritt 0: Quellenliste
Erzeuge `work/quellen.json` aus allen URLs in den Dossiers und Faktenchecks: `[{"id","teil":"A".."F"|"FC","title","url","local"}]`. `local` = relativer Pfad `sources/<datei>.md`, wenn eine Datei in `sources/` mit erster Zeile `Quelle: <diese URL>` existiert, sonst leer. Per Skript (`work/quellen.py`), nicht von Hand.

## Stil
- CSS übernehmen aus `../26.12.01_kardaschow_typ2_flaschenhaelse/bericht.html` (Papier #fcfbf8, .wrap ~820-840px, .summary, .note, .tablewrap, .tool/.controls/.ctrl, details/summary, .sources, .foot). Nur ergänzen, was neu gebraucht wird.
- Einfaches Deutsch, kurze Sätze. Fachbegriffe beim ersten Mal in Klammern erklären (z. B. „Burggraben (Moat: was Konkurrenten fernhält)“).
- unslop-ui-Regeln aus `../../.opencode/skills/unslop-ui/SKILL.md` lesen und anwenden: keine Eyebrows, keine 01/02-Deko-Nummern, keine Emojis, keine Gedankenstriche (—, –) als Satzzeichen und kein „ - “ als Gedankenstrich (Bis-Striche in Zahlenspannen „3,4-5,1“ als normaler Bindestrich sind ok), keine farbigen Randstreifen, keine Deko-Badges, keine Pfeile in Links außer „← Zur Übersicht“, Überschriften in Satzschreibweise, keine Floskeln. Diagramme ohne Rahmen, direkte Beschriftung statt Legende, Haarlinien.
- Handy ab 360 px: Tabellen in `.tablewrap` mit overflow-x, Grids `minmax(0,1fr)`, Canvas/SVG responsiv.

## Aufbau
Oben: `<a href="../../index.html">← Zur Übersicht</a>`, `<h1>Die Gradienten-Raffinerie</h1>`, Untertitel: „Eine Strategie aus ersten Prinzipien, um im KI-Zeitalter sehr große Geschäftsideen zu finden, mit Daten, Burggräben und Geo-Arbitrage für Deutschland. Stand 13.12.2026.“

1. `.summary` „Kurz gesagt“: 5 Sätze aus „Kernsatz“ in strategie.md, plus die 3 knappen Güter (Wahrheit, Einführung, Vertrauen) und der Satz: „Der Vorteil gegenüber üblichen Methoden: 50- bis 100-mal mehr geprüfte Versuche pro Jahr, mit Signalen, die andere nicht haben.“

2. `<h2>Die Grundgleichung</h2>` aus Teil 1. Interaktiv: **Firmenwert-Rechner**. Regler: Geldfluss im Problemfeld (log, 10 Mio. € bis 1 Bio. €, Start 10 Mrd. €), festgehaltener Anteil (0,1 % bis 20 %, Start 2 %), Gewinnmarge auf diesen Umsatz (5-60 %, Start 25 %), Dauer des Schutzes in Jahren (1-30, Start 10), Abzinsung (5-15 %, Start 10 %). Ausgabe: Umsatz/Jahr, Gewinn/Jahr, Firmenwert = Barwert der Gewinne über die Dauer (eigene Rechnung, Formel unter dem Rechner zeigen). Satz darunter: Welcher Regler den Wert am stärksten bewegt (berechnen: Elastizität je Regler bei +10 %, den größten nennen).

3. `<h2>Sieben erste Prinzipien</h2>` aus Teil 2: 7 aufklappbare Karten (`<button aria-expanded>`), Titel + 1 Satz sichtbar, beim Aufklappen Beleg-Zahlen + `.src`-Zeile mit Quellen-Link(s) und „lokale Kopie“.
   Dazu ein kleines Diagramm (Canvas, log-Y): „Preis für gleiche KI-Fähigkeit, Faktor 13 pro Jahr“ gegen „Rechenleistung pro Dollar, Verdopplung alle 2,46 Jahre“, über 5 Jahre, Index 1 = heute (eigene Rechnung aus den Raten in dossier_E/faktencheck_2).

4. `<h2>Linsen aus den Wissenschaften</h2>` aus Teil 3: Raster aus 9 Karten (Physik Gefälle, Physik Phasenübergang, Chemie Aktivierungsenergie, Chemie Le Chatelier, Biologie, Mathematik Potenzgesetz, Informationstheorie, Spieltheorie, Psychologie). Je Karte: Prinzip (1 Satz), Werkzeug daraus (1 Satz), Beispiel mit Zahl.
   Interaktiv: **Trefferrechner**. Regler: Trefferwahrscheinlichkeit pro Versuch p (0,5 % bis 20 %, Start 2 %), Versuche pro Jahr n (1 bis 300, Start 2). Ausgabe: P(mindestens ein Treffer) = 1-(1-p)^n und erwartete Treffer n·p. Kleines Liniendiagramm P über n (1-300) mit Markierung bei n. Zwei Knöpfe: „Klassischer Gründer (2 pro Jahr)“, „Raffinerie (200 pro Jahr)“.

5. `<h2>Warum übliche Methoden schwach sind</h2>` aus Teil 4: Tabelle „Methode | Signal | Preis-Signal | Burggraben-Filter | Versuche/Jahr | Lernkreis“ für Brainstorming, Trendlisten (Exploding Topics usw. mit Preisen aus dossier_A), YC-Wunschliste, US-Modell kopieren, Raffinerie. Werte als kurze Wörter (ja/nein/schwach); als „Einschätzung“ markieren.

6. `<h2>Die Strategie in sechs Stufen</h2>` aus Teil 5: Fluss-Grafik (inline SVG, 6 Kästen mit Pfeil-Linien, auf dem Handy untereinander), darunter je Stufe 2-3 Sätze. Die Formel G aus Stufe 2 groß und lesbar.
   Interaktiv: **Gradienten-Rechner für die 6 Thesen**. Tabelle der Thesen T1-T6 aus Teil 8 mit Einschätzungs-Werten 1-5 je Faktor: Fluss, Lücke, Zwang, Schmerz, Angebotsdichte (hoch = schlecht), Plattformrisiko (hoch = schlecht), Kapitalbedarf (hoch = schlecht). Setze die Werte selbst als begründete Einschätzung aus den Dossiers und schreibe die Begründung je These in eine aufklappbare Zeile. Regler für die Gewichte der 7 Faktoren (0-2, Start 1). Punktzahl = Produkt der guten Faktoren^Gewicht / Produkt der schlechten^Gewicht, Tabelle sortiert sich live. Hinweis: „Werte sind Einschätzungen des Autors. Stelle sie auf deine Sicht ein.“ Jede Zelle per Klick um 1 erhöhbar/verringerbar (oder kleine Zahlenfelder).

7. `<h2>Welche Daten man braucht und wo sie liegen</h2>` aus Teil 6 + der Tabelle am Ende von dossier_A und dossier_F. **Daten-Explorer**: Tabelle „Quelle | Signal | Zugang | Kosten | Recht DE | Wert 1-5 | Faktor (Fluss/Fähigkeit/Einführung/Zwang/Schmerz/Angebot/Fördergeld/Nachfolge)“ mit Filter-Knöpfen je Faktor und Suchfeld. Mindestens 30 Zeilen, nur aus den Dossiers. Danach `.note` zu Recht: § 44b UrhG und BGH-Verkündung 17.12.2026 (faktencheck_1 Punkt 4 genau so formulieren), EU Data Act Fristen, DSGVO/UWG bei Ansprache von Personen. Und die Lehre aus GummySearch (faktencheck_1 Punkt 3 Daten).

8. `<h2>Burggräben im KI-Zeitalter</h2>` aus dossier_B: Tabelle „Moat-Typ | durch KI stärker/schwächer | warum | Beispiel“ (aus Abschluss-Tabelle dossier_B). Darunter 4-6 Zahlen-Kacheln (Stat-Stil): Dienstleistungen vs. Software 16:1; Nvidia 71 % Bruttomarge; Anwendungsmargen ICONIQ/Bessemer-Spanne (faktencheck_1 Punkt 5, nicht die 56/43/31); 35 KI-Firmen ≥ 100 Mio. $ (Leonis); Anthropic 1,66 Bio. $; Character.AI Chapter 11 trotz Massennutzung (Zahlen aus faktencheck_1 Punkt 1: 12 Mio. MAU laut Akten).

9. `<h2>Was Menschen wirklich bezahlen</h2>` aus dossier_C: Balken (HTML/CSS-Balken) Haushaltsausgaben DE nach Kategorie (Anteile aus dossier_C), daneben Baumol-Liste (Preise 2000-2025: Krankenhaus +275 % … Software −75 %) als Balken nach links/rechts. Dann Tabelle „Bedürfnis | Zeitstabilität | Wachstum durch KI | Zahlungsbereitschaft | Belegzahl“ (Abschluss-Tabelle dossier_C). Dann 4 Sätze zu Psychologie (Verlustaversion 1,96, Default 82/42 %, Character.AI-Lehre, Status wandert zum Unfälschbaren).

10. `<h2>Geo-Arbitrage für Deutschland</h2>` aus Teil 7 (korrigierte Fassung!). Erst `.note` „Ein verbreiteter Irrtum“: Verbreitung DE 37 % vs. USA vergleichbar ~34 % (faktencheck_2 Punkt 1); Intensität < 1/3 (Punkt 2). Dann 6 Hebel als Karten mit Zahl. Dann Nachteile (VC ~40x, Strom 14 vs. 8 ct). Dann Tabelle **Wer darf was kaufen**: Branche | Fremdbesitz für Investoren | Rechtsgrundlage (aus faktencheck_3 Punkt 1-3: Anwälte, Steuerberater, Architekten, Hausverwaltung, Handwerk, Pflege, Physio, Kfz-SV, Lohnbuchhaltung, Zahn-MVZ). Dann Tabelle „Arbitrage-Typ | Hebel | Haltbarkeit | Chance“ (aus dossier_D, mit Korrekturen aus faktencheck_2: 40x statt 47x, Nachfolge-Formulierung KfW).
    Interaktiv: **Nachfolge-Rollup-Rechner** (eigene Rechnung): Kaufpreis-Multiple (3-6x EBITDA, Start 4,2), EBITDA des Betriebs (100 T€ bis 5 Mio. €, Start 500 T€), Margen-Hebel durch KI (+0 bis +15 Prozentpunkte auf Umsatz, Start +5; Umsatz = EBITDA / Ausgangsmarge, Ausgangsmarge 10 %), Anzahl Käufe pro Jahr (1-20, Start 3), Bewertungs-Multiple der Holding bei Verkauf (5-20x, Start 10), Jahre (1-10, Start 7). Ausgabe: Gesamt-EBITDA nach N Jahren, Wert der Holding, eingesetztes Kapital, Faktor. Hinweis: „ohne Schulden, Steuern, Fehlkäufe, Integrationskosten; Multiples aus DUB Q3/2026 laut faktencheck_2“.

11. `<h2>Sechs Thesen aus der Maschine</h2>` aus Teil 8: 6 Karten, je: Kern (2 Sätze), knappes Gut, Burggraben, größtes Risiko, erster Test für unter 1.000 € (aus strategie.md Stufe 5 ableiten, als Vorschlag markieren). Hinweis oben: „Hypothesen, nicht geprüft. Ihr Wert entsteht erst in der Wahrheitsschleife.“

12. `<h2>Der Fahrplan</h2>` aus Teil 9: 3 Stufen A/B/C als Zeitleiste (echte Reihenfolge, Buchstaben erlaubt) mit Ziel, Tun, Erfolgsmaß.

13. `<h2>Ehrliche Grenzen</h2>` aus Teil 10, plus „Wo die Quellen sich widersprechen / was korrigiert wurde“ als `<details>` (alle Korrekturen aus faktencheck_1-3 je 1 Zeile: alte Aussage, neue Aussage).

14. `<h2>Quellen</h2>`: alle Einträge aus `work/quellen.json`, gruppiert nach Teil (A Datenquellen, B Burggräben, C Bedürfnisse, D Geo-Arbitrage, E Technik, F Pflichten, FC Faktenchecks) in zugeklappten `<details>`; je `<li><a href=url>title</a> <a class="loc" href="local">lokale Kopie</a></li>` (lokale Kopie nur, wenn vorhanden).

15. `.foot`: „Recherche: 6 Agenten (DeepSeek V4.1 Flash) mit ketch, 3 Faktenchecks, Strategie und Prüfung: Claude. Stand 13.12.2026. Werte in Rechnern und Thesen-Tabelle sind Einschätzungen oder vereinfachte eigene Modelle.“

## Quellen im Text
Unter Zahlen-Blöcken eine `.src`-Zeile mit 1-3 Links (Original-URL) plus „lokale Kopie“. URLs und Pfade nur aus `work/quellen.json`.

## Technik
- Kein Framework. Ein `<script>` am Ende, `"use strict"`, keine Konsolenfehler.
- Zahlenformat deutsch (Tausenderpunkt, Komma). `Intl.NumberFormat('de-DE')`.
- Barrierefrei: Regler mit `<label for>`, echte `<button>`, Fokus sichtbar.
- Dateigröße möglichst < 300 KB.
- Bau per Skript empfohlen: `work/build.py` liest eine Vorlage/Daten und schreibt `bericht.html`.

## Prüfen vor Abgabe
- HTML-Parse-Check (Python HTMLParser, Stapel offener Tags leer).
- `google-chrome --headless=new --disable-gpu --dump-dom "file://<abs. Pfad>/bericht.html" > /tmp/opencode/kim_dom.html`: die Thesen-Tabelle hat 6 Zeilen, der Daten-Explorer ≥ 30 Zeilen.
- Konsolenfehler prüfen: `google-chrome --headless=new --disable-gpu --enable-logging=stderr --v=0 --dump-dom ... 2>&1 | grep -i "console\|error"` (oder kleines CDP-Skript).
- Screenshots: `--window-size=1000,9000 --screenshot=/tmp/opencode/kim_1000.png` und `--window-size=420,16000 --screenshot=/tmp/opencode/kim_420.png`; ansehen (Read-Werkzeug kann PNG lesen), Überbreite/Überlappung beheben.
- `grep -c "—" bericht.html` und `grep -c "–" bericht.html` müssen 0 sein.
- Keine Zahl im Bericht ohne Fundstelle in strategie/faktencheck/dossier (Stichprobe von 15 Zahlen selbst prüfen und im Abschlussbericht nennen).
