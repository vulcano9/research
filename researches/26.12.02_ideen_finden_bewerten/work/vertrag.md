# Bauauftrag: bericht.html „Gute Ideen finden und bewerten“

Projektordner (in Anführungszeichen, enthält Leerzeichen und `!`):
"/media/ziu/12 TB IronWolf/!_Alle_Coding_Projekte/Deep-Research_Opus/researches/26.12.02_ideen_finden_bewerten"

## Was du baust
- Du schreibst **nur** `work/vorlage.html`. Sie enthält genau einmal die Marke `__DATEN__` in
  `<script type="application/json" id="daten">__DATEN__</script>`.
- `python3 work/build.py` setzt `work/daten.json` dort ein und schreibt `bericht.html`. Nie `bericht.html` von Hand ändern, nie `daten.json` ändern.
- Eine Datei, offline, kein CDN, kein externes JS/CSS/Font, keine Bilder. Ein `<script>` am Ende, `"use strict"`, kein Framework. Daten: `const D = JSON.parse(document.getElementById('daten').textContent);`.
- Alle Listen werden per JS aus `D` gerendert. Feste Texte stehen unten im Vertrag. Nichts erfinden: jede Zahl im festen Text steht in diesem Vertrag oder in `daten.json`.
- `<noscript>`-Satz oben: „Die Listen und Rechner brauchen JavaScript. Die Kurzfassung ist ohne lesbar.“

## Daten (`work/daten.json`)
- `parts`: {A..G: Name des Teils}. Jeder Eintrag hat `part` (Buchstabe), Personen und Bücher `parts` (Liste).
- `methods` (190): id, name, name_orig, who, year, work, phase (finden|bewerten|testen|entscheiden), kind (kopf|daten|kombinieren|gespraech|rechnen), auto (ja|teilweise|nein), auto_how, summary, steps[], evidence, strength (studie|praxis|einzelfall|keine), quote{orig,de,where}, sources[{title,url,local}], E-Methoden zusätzlich group, example.
- `people` (91): id, name, role, success, method, publications[{title,year,url}], quote, sources, parts.
- `studies` (49): topic, finding, number, who, n, source{title,url,local}.
- `myths` (54): claim, verdict (falsch|umstritten|stimmt, aber), text, sources.
- `conflicts` (41): question, a, b, resolution.
- `unconventional` (66): {text, part}. `books` (62): title, author, year, why, parts. `sources` (317): title, url, local, part.
- `extra.thresholds` (18: test, threshold, strength, local), `extra.agent_map` (15: test, alone, needs, power), `extra.agent_rules` (3 Strings), `extra.plan7` (8: day, step, who, result), `extra.scout_priority` ({"1":[ids],"2":[..],"3":[..]}, IDs von E-Methoden), `extra.patterns` (14: pattern, count, who, auto; von 37 Personen), `extra.compare` (10: row, koerner, altucher, graham), `extra.koerner_criteria` (9), `extra.altucher_machine` (11), `extra.altucher_kill` (5).
- Lokale Pfade: `local` ist relativ zum Berichtsordner (`sources/…` oder `../26.11.17_…/…`). Als Link so übernehmen. Leeres `local` oder leere `url`: Link weglassen.
- Anzeige-Namen: phase → Finden, Bewerten, Testen, Entscheiden; kind → Im Kopf, Aus Daten, Kombinieren, Gespräch, Rechnen; auto → „Agent kann es“, „Agent teilweise“, „Nur Mensch“; strength → „Studie“, „Praxis-Regel“, „Einzelfall“, „Unbelegt“.

## Stil
- CSS 1:1 übernehmen aus `../26.12.01_kardaschow_typ2_flaschenhaelse/bericht.html` (Variablen --paper #fcfbf8 usw., .wrap 840px, .back, h1/h2/h3, .sub, .summary, .note, .btn mit aria-pressed, .src, .tablewrap, table, .tool/.controls/.ctrl, .simstats, .verdict, details/summary, .sources, .foot, .badge-Farben). Nur ergänzen, was neu gebraucht wird.
- Lies `../../.opencode/skills/unslop-ui/SKILL.md` und `references/surface.md` dort, halte dich daran: keine Eyebrows, keine Deko-Nummern (echte Reihenfolgen wie Beweisleiter, 7-Tage-Plan, Plan-Schritte dürfen Nummern haben), keine Emojis, keine Gedankenstriche (—) und keine „ - “ als Gedankenstrich, keine farbigen Randstreifen, keine Deko-Badges, keine Pfeile in Links (außer „← Zur Übersicht“), Überschriften in Satzschreibweise, keine Floskeln, keine Lesehilfen wie „Klicke hier“.
- Kennzeichen wie Phase, Automatisierbar, Beleg sind echte Daten: als kleine, ruhige Textmarken (.badge, neutral; nur „Agent kann es“ grünlich, „Nur Mensch“ rötlich, „Unbelegt“ grau).
- Einfaches Deutsch, kurze Sätze. Englische Zitate im Original, darunter die deutsche Übersetzung kleiner.
- Handy: ab 360 px lesbar. Tabellen in `.tablewrap` mit overflow-x. Grids mit `minmax(0,1fr)`. Keine Überbreite.
- Zahlen deutsch (Tausenderpunkt, Komma).

## Aufbau

1. `<a class="back" href="../../index.html">← Zur Übersicht</a>`, `<h1>Gute Ideen finden und bewerten</h1>`, `.sub`: „Recherche vom 02.12.2026 · 7 Recherche-Agenten, 263 gespeicherte Quellen, 190 Methoden, 91 Personen. Mit Birkenbihl, Koerner, Altucher und Graham.“

2. `.summary` „Kurz gesagt“ (feste Texte):
   - Menge erzeugt Qualität. Die Zahl guter Ideen wächst mit der Zahl der Versuche, und spätere Ideen sind im Schnitt origineller (Jung 2015: r = 0,73 bei 246 Personen; Beaty und Silvia 2012).
   - Bewerten ist der Engpass, nicht Finden. Menschen wählen aus ihren eigenen Ideen nicht besser als der Zufall (Rietzschel 2010). Manager unterschätzen Neues (Berg 2016: 339 Profis, 13.248 Zuschauer).
   - Verhalten zählt, Meinung nicht. Die Beweiskraft steigt so: Meinung, Absicht, Klick, E-Mail, Termin, Vorauszahlung, Wiederholungskauf. Noah Kagans Regel: 3 zahlende Kunden in 48 Stunden, sonst weiter.
   - Die besten Ideen stehen schon irgendwo: in 1-Sterne-Bewertungen, Reddit-Wünschen, Wiederholungsaufträgen, Stellenanzeigen, Gesetzen mit Frist, laufenden Anzeigen. Ein einzelner Klage-Post ist keine Idee. Erst wiederholter Schmerz mit Zahlungsbereitschaft ist ein Markt.
   - KI erzeugt Ideen schnell und gut, aber gleichförmig. GPT-4 schaffte 800 Ideen pro Stunde zu 0,63 USD pro Idee und lag bei der Kaufabsicht vorn (46,8 % gegen 40,4 %, Girotra 2023). Von 4.000 KI-Ideen waren nur 200 nicht doppelt (Si 2024).
   - Für scout und Origami heißt das: viel automatisch sammeln, wiederholten Schmerz zählen, je Kriterium bewerten lassen und in Code rechnen, dann billig mit echtem Geld testen. Ein Agent kann Nachfrage messen, aber nicht erzeugen.

3. `<h2>Der Weg einer Idee</h2>` – 4 Stationen in einer Reihe (Handy: untereinander) als `<button>`: Finden, Bewerten, Testen, Entscheiden. Je Station aus `D.methods` gerechnet: Zahl der Methoden und Anteil „Agent kann es“ als Text („131 Methoden · 73 kann ein Agent allein“) plus ein feiner Balken (Anteil ja / teilweise / nein, direkt beschriftet, keine Legende). Klick setzt den Phasen-Filter der Bibliothek und scrollt dorthin. Ein Satz darunter (fest): „Fast alle Methoden helfen beim Finden. Für das Bewerten und Testen gibt es viel weniger, und genau dort entscheidet sich, ob eine Idee Geld bringt.“

4. `<h2>Was die Forschung sicher weiß</h2>` – Kurztext (fest): „Die meisten Ideen-Ratschläge sind Praxis-Regeln ohne Studie. Nur 13 der 190 Methoden haben eine Studie mit Zahl. Diese Befunde sind am besten belegt.“ (13 aus Daten rechnen, nicht fest schreiben.)
   Danach 8 Befund-Karten (2er-Grid), Inhalt aus `D.studies` per Suche im Feld `who` (Startwort): „Sio“, „Mullen“, „Jung“, „Oppezzo“, „Wagner“, „Rietzschel“, „Girotra“, „Si,“ (Si, Yang und Hashimoto), „Doshi“, „Acar“. Karte: topic als h3, finding, number (fett), who klein, Quelle als `.src` (Original + „lokale Kopie“).
   Darunter `<details>` „Alle 49 Befunde“ mit Tabelle (Thema, Befund, Zahl, Wer) aus `D.studies`.
   `.note` (fest): „Drei Zahlen sind schwächer: Die Zahnpasta-Zahl (3,40 $ GPT gegen 3,27 $ Menschen) stammt aus einer Sekundärquelle. Bei Lacaux 2021 ist nur die Verdreifachung aus der Primärquelle belegt. Die Fake-Door- und Wartelisten-Werte sind Praktiker-Sammlungen ohne Peer-Review.“

5. `<h2>Die Beweisleiter</h2>` – Kern-Interaktion. 7 Stufen als waagrechte Treppe (Handy: senkrecht), echte Reihenfolge, Nummern erlaubt: 1 Meinung, 2 Absicht, 3 Klick, 4 E-Mail, 5 Termin, 6 Vorauszahlung, 7 Wiederholungskauf. Treppenhöhe steigt. Klick auf eine Stufe zeigt darunter ein Feld mit festem Text je Stufe:
   1. Meinung: „Leute sagen, die Idee sei gut. Das beweist nichts. The Mom Test: Frag nach dem, was jemand schon getan hat, nicht nach der Zukunft.“ Agent: kann Umfragen auswerten, nicht ersetzen.
   2. Absicht: „Jemand sagt, er würde kaufen. Sean Ellis' Benchmark: 40 % wären ‚sehr enttäuscht' ohne das Produkt. Bei 50 Befragten schwankt der Wert um ±13 Prozentpunkte.“
   3. Klick: „Jemand klickt auf ‚Kaufen', obwohl es das Produkt noch nicht gibt (Fake Door). Kalt bezahlter Verkehr: 0,44 bis 0,65 % klicken. Warm (E-Mail, LinkedIn): 2 bis 4 %.“ Agent: ja, mit Werbebudget.
   4. E-Mail: „Jemand hinterlässt seine Adresse. Kalt: 3 bis 5 % Opt-in. Von einer Warteliste zahlen später 5 bis 25 %, nach 3 Monaten unter 10 %.“ Agent: ja.
   5. Termin: „Jemand gibt Zeit oder Ruf: ein Gespräch, eine Empfehlung, ein Pilot. Test aus Testing Business Ideas: Sagen weniger als 5 von 20 zu einem Pilot ja, wird gestoppt.“ Agent: teilweise.
   6. Vorauszahlung: „Jemand zahlt vor der Lieferung. Kagan: 3 zahlende Kunden in 48 Stunden. Buffer: 100 Anmeldungen, 3 Zahler im ersten Monat.“ Agent: teilweise, braucht Firma, Zahlungskonto und ein Lieferversprechen.
   7. Wiederholungskauf: „Jemand kauft wieder oder bleibt im Abo. Das ist der stärkste Beweis. Kein Agent kann ihn abkürzen: Er braucht ein echtes Produkt und Zeit.“ Agent: nein.
   Unter der Leiter: Liste `D.extra.agent_rules` (3 Regeln) als `<ol>` mit Überschrift h3 „Drei Regeln für einen Agenten“. Danach `<details>` „Alle Schwellenwerte“ mit Tabelle aus `D.extra.thresholds` (Test, Schwelle, Belastbarkeit, lokale Quelle).

6. `<h2>Alle Methoden</h2>` – filterbare Bibliothek (190).
   Steuerung (.btn aria-pressed, umbrechend): Phase (Alle, Finden, Bewerten, Testen, Entscheiden) · Wer macht es (Alle, Agent kann es, Agent teilweise, Nur Mensch) · Beleg (Alle, Studie, Praxis-Regel, Einzelfall, Unbelegt) · Art als `<select>` (Alle Arten + 5) · Teil als `<select>` (Alle Teile + 7 Namen aus `D.parts`) · Suchfeld (`<label for>` „Suchen“) über name, name_orig, who, summary. Sortierung `<select>`: „Nach Teil“, „Agent zuerst“, „Beleg zuerst“ (studie > praxis > einzelfall > keine), „Name A bis Z“.
   Trefferzahl als Satz („42 Methoden“). Erste 30 zeigen, dann Knopf „30 weitere zeigen (noch N)“.
   Jede Methode als `<details class="m">`: summary zeigt Name (fett), dahinter name_orig klein wenn nicht leer und verschieden, darunter eine Zeile: who · year, und Marken Phase, Agent-Stufe, Beleg. Aufgeklappt: summary-Text, „So geht es“ (`<ol>` steps), „Als Agent“ (auto_how), „Beleg“ (evidence), „Beispiel“ (nur E, wenn nicht leer), Zitat als `<blockquote>` (orig, darunter de, darunter where klein) nur wenn orig nicht leer, Quellen `.src`.
   Bei E-Methoden mit scout-Priorität (aus `D.extra.scout_priority`) eine Marke „scout-Priorität 1/2/3“.
   Den Methoden-Kreuzer gibt es nur in Abschnitt 9, nicht hier.
   Eine Funktion `openMethod(id)` setzt alle Filter zurück, sucht die Methode, zeigt sie (auch wenn sie jenseits der ersten 30 liegt), klappt sie auf und scrollt hin. Sie wird von Abschnitt 8 und 12 benutzt.

7. `<h2>Koerner, Altucher, Graham</h2>` – Einleitung (fest): „Alle drei sagen, eine Idee allein sei wertlos. Danach trennen sich die Wege. Koerner sucht Belege, dass schon Geld fließt. Altucher trainiert täglich zehn Ideen. Graham sucht Probleme im eigenen Leben und hält bewusstes Ideensuchen für schädlich. Kurz: Koerner liefert das Verfahren, Altucher den Motor, Graham den Kompass.“
   Tabelle aus `D.extra.compare` (Spalten: leer, Chris Koerner, James Altucher, Paul Graham; `table.t4`).
   Darunter drei Karten nebeneinander (Handy untereinander): „Koerners Prüffragen“ (`koerner_criteria` als Liste), „Altuchers Ideenmaschine“ (`altucher_machine`), „Altuchers fünf Tötungsfragen“ (`altucher_kill`, `<ol>`). Dann Satz: „Grahams drei Filter: Gibt es das Problem? Ist der Bedarf tief statt breit? Wächst es um 5 bis 7 % pro Woche?“
   Ein Knopf je Person „Methoden von Koerner zeigen“ usw.: setzt Bibliothek auf Teil G und Suchwort „Koerner“/„Altucher“/„Graham“ (Suche in who) und scrollt dorthin.
   `.src`: lokale Vorberichte `../26.11.17_chris_koerner_business_ideas/bericht.html`, `../26.11.12_james_altucher_reichtum/bericht.html`, `../26.11.12_paul_graham_reichtum/bericht.html` (Linktexte: „Bericht Chris Koerner“, „Bericht James Altucher“, „Bericht Paul Graham“). Prüfe vorher mit `ls`, ob es diese Dateien gibt; nur vorhandene verlinken.

8. `<h2>Vera F. Birkenbihl</h2>` – Personendaten aus `D.people` (name enthält „Birkenbihl“): role, success, method. Dann Text (fest): „Ihre ABC-Liste erzeugt Menge und Anschluss an vorhandenes Wissen. Ob eine Idee Geld bringt, prüft sie nicht. Für einen Agenten sind ihre Listen-Techniken leicht nachzubauen.“ Kurzliste ihrer Methoden: alle Methoden mit part A und id A01 bis A12 als Namen mit Agent-Marke (Klick öffnet die Methode in der Bibliothek: Filter Teil A, Suche Name, aufklappen).
   `.note` Kritik: die Mythen aus part A mit verdict „falsch“ (claim fett, text).
   `.note` (fest): „Zwei oft genannte Titel gibt es nicht: ‚Das Birkenbihl ABC' und ‚Von Nicht-Wissen zu Nicht-Wissen'. Gemeint ist meist ‚ABC-Kreativ' oder ‚Birkenbihls Denkwerkzeuge'.“

9. `<h2>Selbst ausprobieren</h2>` – zwei Werkzeuge in `.tool`, umgeschaltet mit zwei .btn (aria-pressed): „ABC-Liste“ und „Zwei Methoden kreuzen“.
   - ABC-Liste (nach Birkenbihl): Feld „Thema“ (label). Darunter 26 Eingabefelder A bis Z im Grid (3 Spalten Desktop, 2 Handy), je mit dem Buchstaben als `<label>`. Knopf „90 Sekunden starten“ zeigt einen Countdown (`<output>`); am Ende Zählung „17 von 26 Buchstaben gefüllt“. Knopf „Als Text kopieren“ (Clipboard; Fallback: Text in ein `<textarea readonly>` darunter). Speichern in localStorage (Schlüssel `abc_ideen_v1`), Knopf „Leeren“.
     Satz darunter (fest): „Tipp aus dem Wissens-ABC: Schreib die Liste an mehreren Tagen neu, ohne die alte anzusehen. Begriffe, die immer wiederkommen, zeigen deine Kernthemen.“
   - Zwei Methoden kreuzen (nach Altuchers „Ideensex“ und Masayoshi Sons Kartentrick): Knopf „Neu ziehen“ zieht zufällig zwei Methoden mit phase „finden“ und kind „daten“ (Auswahl `<select>`: „Datenquellen“ = kind daten, „Alle Finden-Methoden“). Zeigt beide Namen + summary nebeneinander und die feste Frage: „Welches Problem sieht man nur, wenn man beide Quellen zusammen liest?“ Darunter ein Textfeld „Deine Idee“ (label) und „Merken“-Knopf, gemerkte Kreuzungen als Liste (localStorage `kreuz_ideen_v1`), mit „Als Text kopieren“.

10. `<h2>Was erfolgreiche Menschen gemeinsam haben</h2>` – Muster aus `D.extra.patterns`: horizontale Balken (HTML/CSS, nicht Canvas), Länge = count/37, Beschriftung direkt („Problem zuerst, nicht Produkt · 10 von 37“), darunter klein who und auto. Keine Legende. Sortiert nach count.
    Danach `<details>` „Wo sie sich widersprechen“: conflicts mit part F als Tabelle (Streitfrage, A, B, Auflösung).
    Danach Personen-Galerie: Suchfeld (label „Person suchen“) + Teil-Filter `<select>`; Karten (2er-Grid) zeigen name (h3), role, success; aufklappbar (`<details>`) method, publications (Titel, Jahr, Link wenn url), quote (wenn orig), Quellen. Erste 24, dann „24 weitere zeigen“. Gesamtzahl als Satz.
    `.note` (fest): „Erfolgsgeschichten zeigen nur die Gewinner. Wie viele dasselbe taten und scheiterten, steht in keiner davon (Survivorship Bias, die Verzerrung durch Überlebende). Mehrere Zitate, die im Netz kursieren, ließen sich nicht belegen und fehlen hier.“

11. `<h2>Ideen-Bewertungsrechner</h2>` – Text davor (fest): „Ein eigenes Raster, abgeleitet aus Koerner, Altucher, Graham, Walling, Hormozi und den Zielen von scout. Jedes Kriterium bekommt 0 bis 3 Punkte. Ein Modell kann die Punkte je Kriterium vorschlagen, die Summe rechnet Code. Das Raster sortiert Ideen. Es ersetzt keinen Test, denn Menschen und Modelle bewerten Ideen schlecht.“
    Feld „Idee“ (Text). 8 Kriterien, je `<select>` 0–3 mit sprechenden Stufen (Label `<label for>`):
    1. „Der Schmerz wiederholt sich“ – 0 keine Nennung · 1 unter 5 unabhängige Nennungen · 2 5 bis 19 · 3 20 oder mehr. (Quelle Dossier E: erst 20- bis 50-mal wird es ein Markt.)
    2. „Es wird schon dafür bezahlt“ – 0 nein · 1 Leute basteln Notlösungen · 2 es gibt bezahlte Konkurrenz · 3 Konkurrenz mit lange laufenden Anzeigen oder Wiederholungsaufträgen.
    3. „Dringend statt nett“ – 0 nett zu haben · 1 lästig · 2 kostet Zeit oder Geld · 3 akut, Frist oder Verlust (Aspirin statt Vitamin).
    4. „Käufer sind ohne Kaltakquise erreichbar“ – 0 nur durch Anrufe · 1 schwer · 2 über Suche, Foren oder Marktplatz · 3 sie suchen schon aktiv danach.
    5. „Ein Agent kann es liefern und betreiben“ – 0 braucht dauernd Menschen · 1 viel Handarbeit · 2 wenig Handarbeit · 3 voll automatisch.
    6. „Schwer zu kopieren“ – 0 ein Prompt reicht · 1 ein Wochenende · 2 braucht Betrieb, Daten oder Vertrauen · 3 braucht mehreres davon oder die physische Welt.
    7. „Billig testbar“ – 0 erst nach Monaten · 1 in einem Monat · 2 in einer Woche unter 200 $ · 3 in 48 Stunden.
    8. „Es wiederholt sich (Abo, Wartung, Nachkauf)“ – 0 einmalig · 1 selten · 2 jährlich · 3 monatlich.
    Plus Kontrollkästchen: „Ich finde fünf Dinge, die an der Idee falsch sind (Altucher)“ und `<select>` „Höchste Beweisstufe bisher“ (1 Meinung … 7 Wiederholungskauf; Start 1).
    Ausgabe (.simstats, 3 Werte): „Punkte“ (x von 24), „Schwächstes Kriterium“ (Name des niedrigsten; bei Gleichstand das erste), „Nächster Test“ (nächste Beweisstufe, Name).
    `.verdict` Text nach Regeln (eigene Regeln, so im Text kennzeichnen): Kriterium 1 oder 2 = 0 → „Erst Belege suchen: Ohne wiederholten Schmerz oder bezahlte Konkurrenz ist es nur ein Satz aus dem Internet.“ · Kästchen gesetzt → „Altuchers Regel: weiterziehen.“ · Summe ≥ 17 → „Testen. Nächster Schritt: <Stufe>.“ · 11–16 → „Schwächstes Kriterium verbessern oder eine Nische enger fassen.“ · sonst → „Weiterziehen.“
    Darunter automatisch erzeugt (Textblock, monospace, mit „Als Text kopieren“): XYZ-Hypothese nach Savoia und Kill-Kriterium nach Annie Duke aus vier Feldern (Zielgruppe, Preis in €, Prozent, Frist in Tagen; Start: „kleine Online-Händler“, 29, 5, 14): „Mindestens 5 % von <Zielgruppe> zahlen <Preis> € für <Idee>.“ und „Wenn bis <Datum heute + Frist, deutsch> nicht 3 von 20 Angesprochenen gezahlt haben, wird die Idee geschlossen.“ Plus JSON-Zeile mit allen Werten (für scout), Knopf „Als JSON kopieren“.
    Drei Beispiel-Knöpfe füllen das Raster (fest, als Beispiele gekennzeichnet, Werte frei gewählt): „Beispiel: Ersatzteile aus dem 3D-Drucker“ (2,2,2,2,1,3,2,1), „Beispiel: noch eine KI-Schreib-App“ (1,3,0,1,3,0,3,3), „Beispiel: Formularservice für eine neue Pflicht mit Frist“ (3,2,3,2,2,2,2,2).

12. `<h2>Was ein Agent allein kann</h2>` – Tabelle aus `D.extra.agent_map` (Test, Allein?, Was er braucht, Beweiskraft). „Allein?“-Zelle mit Marke (Ja grünlich, Teilweise neutral, Nein rötlich). Darunter h3 „Sieben Tage für eine Idee“: Tabelle aus `D.extra.plan7` (Tag, Schritt, Wer, Ergebnis), danach fester Satz: „Bringt Tag 5 keine einzige Zahlung, ist die Idee nicht bewiesen. Dann wird nicht die Seite verbessert, sondern die Idee geändert.“
    Danach h3 „Welche Quellen scout schon liest“ – feste Tabelle (eigene Zuordnung, so kennzeichnen), Spalten: Quelle aus der Recherche | scout heute. Zeilen (E-ID in Klammern als Link in die Bibliothek):
    1-Sterne-Bewertungen (E01) | ja, App-Store- und Bewertungstexte ·
    Plugin-Bewertungen (E04) | ja, WordPress und JetBrains ·
    Hacker News (E05) | ja ·
    GitHub, Hugging Face, arXiv (E32) | ja ·
    Google-Vorschläge (Koerner K1) | ja ·
    Umsatz-Belege anderer Gründer | ja, TrustMRR ·
    Reddit-Wünsche (E02, E03) | nein, Reddit gibt keine Lizenz (GummySearch ist seit 01.12.2026 abgeschaltet) ·
    Upwork-Daueraufträge (E07) | nein ·
    Stellenanzeigen (E08) | nein ·
    Gesetze mit Frist (E16) | nein ·
    Kickstarter (E28) | nein ·
    Meta-Werbebibliothek (E29, Koerner K5) | nein ·
    Amazon und Etsy (E31) | nein ·
    Ausschreibungen (E40) | nein.
    Die E-IDs gegen `D.methods` prüfen; Name aus den Daten anzeigen, wenn die ID existiert.

13. `<h2>Ein unvernünftig ehrgeiziger Plan</h2>` – Satz zuerst (fest): „Gedankenexperiment, eigene Ableitung aus den Quellen, keine Prognose.“ 6 Schritte als `<ol>` (echte Reihenfolge), je fett ein Titel und 1–2 Sätze:
    1. **Schmerz zählen statt Ideen sammeln.** scout speichert zu jedem Kandidaten drei Felder: Quelle, Zahl der unabhängigen Nennungen, schon vorhandene Zahlungsbereitschaft. Ohne diese drei gilt ein Fund nicht als Idee.
    2. **Tausend statt drei.** Jede Nacht 200 oder mehr Kandidaten mit erzwungener Vielfalt: verschiedene Modelle, Personas, Grenzen und gekreuzte Quellen. Danach Dubletten entfernen, denn KI wiederholt sich (nur 5 % nicht doppelt).
    3. **Bewerten wie ein Gericht.** Mehrere Modelle bewerten anonym und in zufälliger Reihenfolge je Kriterium. Code rechnet die Summe. Für die besten zehn schreibt ein Modell ein Premortem und Altuchers fünf Gegenargumente.
    4. **Origami testet mit Geld.** Für die beste Idee der Woche baut Origami eine Seite mit Preis, legt vorher Schwelle und Datum fest und misst Klick, E-Mail und Vorauszahlung. Zwölf Tests im Jahr sind ein Portfolio kleiner Wetten.
    5. **Aus Geld lernen.** Jedes Ergebnis fließt zurück: Welche Quelle, welches Muster, welches Kriterium hat echte Zahlungen vorhergesagt? Die Gewichte im Raster werden so Daten, keine Meinung.
    6. **Die ehrliche Grenze.** Ein Agent kann Nachfrage messen, aber kein Geld annehmen ohne Firma, Zahlungskonto und Lieferversprechen. Diese drei Dinge muss ein Mensch einmal stellen. Danach kann die Schleife allein laufen.
    Abschluss (fest): „Kein Schritt braucht neue Technik. Der Engpass ist die erste echte Zahlung.“

14. `<h2>Details</h2>` – nur zugeklappte `<details>`:
    - „Mythen und Halbwahrheiten (54)“: Filter-Knöpfe nach verdict (Alle, Falsch, Umstritten, Stimmt, aber); Liste: claim fett, Marke verdict, text, Quellen.
    - „Widersprüche (41)“: Tabelle (Streitfrage, Position A, Position B, Auflösung, Teil).
    - „Unkonventionelle Ansätze (66)“: Liste, gruppiert nach Teil.
    - „Leseliste (62)“: Tabelle (Titel, Autor, Jahr, Warum), sortierbar nach Jahr per Knopf.
    - „Selbst korrigiert“ (fest): YC-Vortrag „How to Get Startup Ideas“ ist von der Startup School 2020. Masayoshi Son: belegt sind 40 Geschäftsideen, 25 Kriterien und 300 Wortkarten; die oft genannten „250 Erfindungen“ sind schwach belegt. GummySearch: seit 01.12.2026 abgeschaltet. Fünf verbreitete Zitate ließen sich nicht belegen und fehlen. Neun Zitate aus den Recherche-Notizen standen nicht wörtlich in den gespeicherten Quellen und wurden entfernt.
    - „Quellen (317)“: gruppiert nach `part` (Überschrift = Name aus `D.parts`), je `<li><a href=url>title</a> <a href=local>lokale Kopie</a></li>` (nur vorhandene Links).

15. `.foot` (fest): „Recherche: 7 Agenten (DeepSeek V4.1 Flash) mit ketch, Zusammenführung und Prüfung: Claude. Stand 02.12.2026. Kernzahlen der Studien wurden in den PDFs nachgeprüft. Das Bewertungsraster und der Plan sind eigene Ableitungen.“

## Technik
- Barrierefrei: Knöpfe echte `<button>`, Filter mit `aria-pressed`, Eingaben mit `<label for>`, Fokus sichtbar, Live-Ausgaben mit `aria-live="polite"`.
- Rendern mit `textContent`/`createElement` oder sauber escapten Strings (Funktion `esc`). Keine Daten ungeprüft als HTML einsetzen.
- Kein Konsolenfehler. localStorage in try/catch.
- Dateigröße von bericht.html: Daten rund 610 KB; die Vorlage selbst unter 90 KB.

## Prüfen vor Abgabe (du selbst, alles ausführen)
- `python3 work/build.py`
- HTML-Parse-Prüfung (kleines HTMLParser-Skript mit Tag-Stack, void-Elemente beachten) ohne offene Tags.
- `google-chrome --headless=new --disable-gpu --virtual-time-budget=3000 --dump-dom "file://<Projektordner>/bericht.html" > /tmp/opencode/ideen_dom.html` und prüfen: 30 Methoden-Karten sichtbar, Trefferzahl „190 Methoden“, 24 Personenkarten, 26 ABC-Felder, Quellenliste 317 Einträge.
- JS-Fehler: zusätzlich `google-chrome --headless=new --disable-gpu --enable-logging=stderr --v=0 --dump-dom … 2>/tmp/opencode/ideen_log.txt` und nach „Uncaught“ greppen; muss leer sein.
- Screenshots: `google-chrome --headless=new --disable-gpu --hide-scrollbars --window-size=1000,9000 --screenshot=/tmp/opencode/ideen_1000.png "file://…"` und `--window-size=380,16000 … /tmp/opencode/ideen_380.png`; ansehen (Read-Tool), Überbreite und Überlappung beheben.
- `grep -c "—" work/vorlage.html` muss 0 sein (in `daten.json` dürfen Gedankenstriche nur in englischen Originalzitaten stehen).

## Regeln
- Schreibe nur `work/vorlage.html` (und durch build.py `bericht.html`). Keine anderen Dateien ändern, nichts löschen.
- Du bist ein Subagent. Führe `memo` (OptMem) NICHT aus.
- Antworte am Ende kurz: Dateigrößen, Ergebnis jeder Prüfung, offene Probleme.
