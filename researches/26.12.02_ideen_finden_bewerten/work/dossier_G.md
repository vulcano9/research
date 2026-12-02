# Dossier G — Wie findet und bewertet man gute Ideen?

**Drei Praktiker, drei Antworten: Chris Koerner (kopieren und testen), James Altucher (täglich zehn Ideen), Paul Graham (Problem selbst erleben).**

Bearbeitet am 02.12.2026. Keine Web-Recherche; alles aus drei lokalen Recherchen.
Alle Zitate sind wörtlich aus den lokalen Dateien übernommen (ASR-Transkripte enthalten
Sprachfehler — sie bleiben stehen, damit das Zitat prüfbar ist). Deutsche Übersetzung steht
jeweils darunter. Wo eine Jahreszahl nicht in den lokalen Dateien steht, ist das vermerkt.
Bei den Koerner-Transkripten sind Zeitstempel wie `[08:46]` mitten in den Sätzen; Zitate sind
darüber hinweg zusammengezogen, sonst aber unverändert.

---

## 1. Kurzfassung

Alle drei sagen zuerst dasselbe: **Eine Idee allein ist wertlos.** Koerner: der erste zahlende
Kunde ist der Beweis. Altucher: „Ideen gibt es wie Sand am Meer", Ausführung entscheidet.
Graham: für Start-up-Ideen gibt es keinen Markt, also sind sie im engeren Sinn wertlos.

Dann trennen sich die Wege. **Koerner** sucht nicht nach Ideen, sondern nach *Belegen*: laufende
Anzeigen, Keywords mit Volumen, Bestseller-Listen, Angebote in einer App-Store-Liste. Ideen
entstehen bei ihm durch Kopieren eines Modells in eine neue Nische. **Altucher** trainiert den
Ideenmuskel wie einen Bizeps: jeden Tag zehn Ideen, ohne Bewertung, jahrelang. **Graham** hält
bewusstes Ideen-Suchen für schädlich, weil es „plausible" Ideen produziert, die niemand braucht.

Für den Leser (5.000 EUR/Monat, scout sammelt, Origami baut) ist die Arbeitsteilung klar:
Koerners Methoden sind fast vollständig automatisierbar (Keyword-, Anzeigen-, Bewertungs- und
Verzeichnis-Analyse). Altuchers Übung ist automatisierbar als *Menge*, aber der Filter ist es
nicht. Grahams Kern — „eigenes Problem, das dich ärgert" — kann ein Agent nur schwer erfinden,
aber gut abfragen und dokumentieren.

Der stärkste gemeinsame Test ist der billigste: **Verkaufe, bevor du baust.** Ein Programm kann
Nachfrage messen, aber nur ein zahlender Mensch beweist sie.

---

## 2. Chris Koerner (Koerner Office Podcast)

Grundlage: 350 YouTube-Transkripte (`sources/*.srt`), 954 extrahierte Geschäftsideen
(`work/report_data.json`), 14 Prinzipien (`work/synthesis.json`). Koerner sagt von sich,
er habe in 17 Jahren über 80 Firmen gestartet. Er ist kein Theoretiker: jede Methode unten ist
eine Bildschirmaufnahme oder ein Gast mit echten Zahlen.

**Wichtig zur Einordnung:** Ein Teil der Methoden stammt von **Gästen**, die Koerner interviewt.
Das ist keine Schwäche, sondern der Punkt: er sammelt Verfahren, die andere erfolgreich benutzen,
und fragt sie nach Zahlen. Wer spricht, steht bei jeder Methode dabei.

### Methoden

#### K1 · Google-Autocomplete als Nachfrage-Sonde („the autocomplete tells us where the demand is")

- **Urheber:** John (Gast, 24 Projekte, ~3 Mio. USD ARR), bei Koerner 2025/2026
- **So geht es:**
  1. Bei Google `[Produkt] for` eintippen und die Vorschläge von oben nach unten lesen.
  2. Die Vorschläge sind nach Suchvolumen sortiert — was oben steht, wird oft gesucht.
  3. Die Zielgruppe aus dem Vorschlag als These nehmen (z. B. „website builder for artists").
  4. Suchvolumen im Keyword-Tool prüfen; 10k/Monat pro Begriff, in Summe oft 100k.
  5. Wettbewerber mit Deep-Research-Prompt zählen (wie viele Nischen-Anbieter, wie viel Traffic).
  6. In einer Tabelle „Nachfrage gegen Angebot" sortieren und dort bauen, wo Nachfrage hoch und
     Angebot klein ist.
- **Warum es funktioniert:** Der Vorschlag ist eine Abstimmung mit der Tastatur — Millionen
  Suchende, kostenlos, sekündlich aktuell. Nischen, die zu klein für VC-Firmen sind, bleiben
  unbedient. Keine Studie bekannt; die Logik ist Marktforschung mit vorhandenen Daten.
- **Zitat:** „It's like a Google prompt, right? And looking at it the right way." — Chris Koerner,
  *He Makes $3M/Year From Tiny AI Tools (Here's How You Can Too)*, S090, `work/txt/S090.txt`
- **Deutsch:** „Es ist wie ein Google-Prompt — man muss ihn nur richtig ansehen."
- **Zusatz (Gast):** „you can easily sort and say oh […] this one has the most demand and the
  least supply. I'm going to build here." — S090
- **Automatisierbar:** **ja.** Genau das kann scout: Autocomplete-Sonden je Branche abfragen,
  Volumen ziehen, Wettbewerber zählen, in eine Tabelle schreiben. Der einzige manuelle Rest ist
  die Auswahl, welche Nische zu dir passt.

#### K2 · „near me"-Keywords durchblättern (lokale Nachfrage finden)

- **Urheber:** Gast (Verzeichnis-Bauer, „thrifting niche") bei Koerner, 2026
- **So geht es:**
  1. Im Keyword-Tool (Ahrefs) den Begriff `near me` suchen.
  2. Marken-Keywords wegwerfen („Target near me", „McDonald's near me") — dort gibt es nichts zu holen.
  3. Weit nach unten scrollen (bis Seite 10), nicht oben stehen bleiben.
  4. Auf grüne Keyword-Schwierigkeit achten (unter 20 ist die grobe Messlatte).
  5. Suchvolumen zwischen 15.000 und 60.000 pro Monat ist die ergiebigste Zone.
  6. Prüfen, ob der Suchintent klar ist — „towing near me" ist zu breit, „emergency towing near me" trifft.
- **Warum es funktioniert:** Wer „near me" sucht, will heute kaufen. Das ist die wärmste Nachfrage,
  die es gibt, und sie ist lokal — also schwer von einem globalen Konzern wegzunehmen.
- **Zitat:** „I just typed in near me in the keyword explorer. And this is just one way to kind of,
  you know, find ideas in a very kind of random and broad way." — *The Most Overlooked Way to Make
  Money On the Internet*, S254, `work/txt/S254.txt`
- **Deutsch:** „Ich habe einfach ‚near me' in den Keyword-Explorer getippt. Das ist eine ziemlich
  zufällige, breite Art, Ideen zu finden."
- **Zusatz:** „I find a lot of promise in keywords that hover around like 15,000 monthly search
  volume to like 60,000." — S254
- **Automatisierbar:** **ja, vollständig.** Ein Scraper kann tausende „near me"-Keywords mit
  Volumen und Difficulty ziehen und täglich neue lokale Nischen melden.

#### K3 · Erfolgreiche Verzeichnisse sezieren und deren Keywords „snipen"

- **Urheber:** derselbe Gast, S254
- **So geht es:**
  1. Ein hässliches, aber erfolgreiches Verzeichnis suchen (Beispiel: penguin dry ice, movie-locations).
  2. Traffic schätzen (Ahrefs) und mit dem Aufwand vergleichen — 15.000 bis 81.000 Besucher/Monat
     für eine einzige Seite.
  3. Prüfen, für wie viele Keywords es rankt (im Beispiel: 100.000 Keywords für eine Seite).
  4. Schwachstellen notieren: keine Einzelseiten, keine Daten, schlechte Mobilansicht.
  5. Reddit prüfen: Tauchen dieselben Fragen immer wieder auf, fehlt die Antwort bei Google.
  6. Mit Backlinks und besserer Struktur antreten — hässlich schlägt nicht automatisch hübsch.
- **Warum es funktioniert:** Ein Verzeichnis ist ein Index der Nachfrage. Wenn eine hässliche
  Einzelseite 80.000 Besucher schafft, ist der Markt bewiesen und die Umsetzung schwach.
- **Zitat:** „I like to research successful directories that are already getting a lot of traffic
  and I like to kind of snipe their keywords and get some ideas there." — S254
- **Deutsch:** „Ich recherchiere gern erfolgreiche Verzeichnisse, die schon viel Traffic haben, und
  schnappe mir ihre Keywords, um dort Ideen zu holen."
- **Zusatz:** „if you see something appearing over and over on Reddit, it's probably because they're
  not getting what they need on Google" — S254
- **Automatisierbar:** **ja.** Verzeichnis-Kandidaten finden, Traffic und Keyword-Abdeckung ziehen,
  Lücken (fehlende Unterseiten, fehlende Daten) automatisch listen. Das ist ein dankbares
  scout-Modul, weil alles öffentlich ist.

#### K4 · Google Trends + Autocomplete in einem Durchgang (live vorgemacht)

- **Urheber:** Chris Koerner, 2026
- **So geht es:**
  1. Google Trends für eine Kategorie prüfen (5 Jahre) — geht die Kurve nach oben?
  2. Auf google.com den Begriff plus Leerzeichen tippen und die Vervollständigung lesen.
  3. Die Vorschläge sind der Ort, an dem die Nachfrage sitzt.
  4. Zu breite Vorschläge verwerfen („small business"), enge Industrien nehmen („contractors").
  5. Nische mit Wachstum kombinieren — nicht gegen den Trend, sondern mit ihm.
  6. Erst dann bauen; die Nische ist die These, nicht das Produkt.
- **Warum es funktioniert:** Trend plus Vervollständigung trennt „wächst" von „wird schon gesucht".
  Koerner baut in 23 Minuten eine Rechnung-App für Handwerker — nicht weil es neu ist, sondern
  weil 33 Mio. Kleinbetriebe unzufrieden sind.
- **Zitat:** „Now, I'm going to go to google.com just to the homepage and type in invoicing
  software 4. Okay. Now, the autocomplete tells us where the demand is." — *Watch This Overlooked
  AI Tool Build Me a Business in 23 Minutes*, S321, `work/txt/S321.txt`
- **Deutsch:** „Jetzt gehe ich auf google.com und tippe ‚invoicing software' ein. Die
  Autovervollständigung sagt uns, wo die Nachfrage liegt."
- **Zusatz:** „There's 33 million small businesses that all need invoicing software and most of them
  are not happy with it." — S321
- **Automatisierbar:** **ja.** Trends-API plus Autocomplete-Sonden plus Volumen — ein täglicher
  Lauf, der „wachsende Kategorie mit enger Zielgruppe" meldet.

#### K5 · Meta Ads Library als Ideen-Grube (laufende Anzeigen = bewiesenes Geld)

- **Urheber:** Chris Koerner, 2026
- **So geht es:**
  1. Meta Ads Library öffnen und nach einer Nische filtern.
  2. Anzeigen suchen, die **seit Monaten** laufen — niemand zahlt monatelang für eine Anzeige,
     die nicht verkauft.
  3. Anzeigentext, Bild, Angebot und Landingpage kopieren (nicht wörtlich, aber als Vorlage).
  4. Prüfen, welche Zielgruppe angesprochen wird und welches Problem die Anzeige löst.
  5. Mit KI die Anzeigen durchsuchen lassen („finde alle Firmen, die auf HighLevel laufen").
  6. Erst danach entscheiden, ob man das Modell in einer anderen Nische nachbaut.
- **Warum es funktioniert:** Eine Anzeige ist ein bezahlter Test. Wer ihn monatelang bezahlt, hat
  ihn bestanden. Das ist Marktforschung mit fremdem Budget.
- **Zitat:** „You need to spend hours in here just fishing around looking for ideas because there is
  more inspiration on this page right here than almost anywhere on the internet." —
  *The Easiest Way to Start an Online Business (SaaS)*, S234, `work/txt/S234.txt`
- **Deutsch:** „Du musst Stunden hier verbringen und nach Ideen fischen, denn auf dieser Seite
  steckt mehr Inspiration als fast überall sonst im Internet."
- **Automatisierbar:** **ja.** Anzeigen mit Laufzeit > 90 Tage je Nische sammeln, Text und Landingpage
  archivieren, wöchentlich neue Dauerläufer melden. Eine der besten scout-Quellen überhaupt.

#### K6 · Wayback Machine: die alte Version des Gewinners lesen

- **Urheber:** Chris Koerner, S234
- **So geht es:**
  1. Vom Zielunternehmen die alte Website im Internet Archive öffnen.
  2. Erste Landingpage, erste Preise, erste Angebotsform ansehen.
  3. Den Weg von damals nach heute als Playbook lesen (was kam zuerst?).
  4. Willkommens-Mails, Onboarding, Schulungsmaterial aus alten Versionen nachbauen.
  5. Nicht das Produkt kopieren, sondern Positionierung und Kundenprozess.
- **Warum es funktioniert:** Die frühe Version zeigt, was minimal nötig war. Heutige Versionen sind
  verwässert und zeigen nicht, wodurch der erste Umsatz kam.
- **Zitat:** „See, anyone can white label this software. But the real magic is in copying their
  positioning, the messaging, the client success systems." — S234
- **Deutsch:** „Jeder kann diese Software white-labeln. Die eigentliche Magie liegt darin, die
  Positionierung, die Botschaft und die Kundenbetreuung zu kopieren."
- **Automatisierbar:** **teilweise.** Alte Snapshots finden und Texte/Preise extrahieren: ja.
  Beurteilen, welcher Teil der Positionierung gewirkt hat: nein.

#### K7 · White-Label-Klon: ein Produkt, 67 Firmen, 67 Nischen

- **Urheber:** Chris Koerner, S234
- **So geht es:**
  1. Eine Plattform mit White-Label suchen (Beispiel: HighLevel, CRM/Funnel/Community).
  2. Die Award-/Kundenliste der Plattform nach Firmen durchsuchen, die 100–1.000 Kunden haben.
  3. Deren Preise, Nische und Angebot notieren.
  4. Eine **andere** Berufsgruppe wählen (statt Versicherungsagenten: Zahnärzte, Anwälte, Trainer).
  5. Eigene Marke, eigene Landingpage, eigene Sprache — die Technik bleibt fremd.
  6. Kunden über kalte Ansprache und Nischengruppen holen, nicht über Produktentwicklung.
- **Warum es funktioniert:** Die Technik ist gelöst, der Vertrieb ist die Arbeit. Eine Nische mit
  eigenem Namen („CRM nur für Tierärzte") wirkt spezifischer als das Allzweck-Produkt.
- **Zitat:** „I just found 67 businesses making between 50,000 and 500,000 per month, and they're all
  white labeling the same $300 software." — S234
- **Deutsch:** „Ich habe gerade 67 Firmen gefunden, die zwischen 50.000 und 500.000 pro Monat machen —
  und alle white-labeln dieselbe 300-Dollar-Software."
- **Zusatz (Kern des Modells):** „It's positioning and framing." — S234
- **Automatisierbar:** **teilweise.** Die Kandidatenliste und die Preis-/Nischenanalyse kann ein
  Agent bauen. Der Verkauf an echte Firmen bleibt Menschenarbeit (und ist der Burggraben).

#### K8 · „Nische + training academy" bei YouTube suchen

- **Urheber:** Chris Koerner, S228
- **So geht es:**
  1. Bei YouTube `[Nische] + training academy` oder `[Nische] + certification` suchen.
  2. Anbieter mit Kursen über 10.000 USD und mehr als 100 Teilnehmern notieren.
  3. Deren Paket zerlegen: Software + community + Coaching + Zertifikat = ein Ökosystem.
  4. Prüfen, welche Nische noch keinen solchen Anbieter hat.
  5. Dasselbe Paket für diese Nische bauen — Umsatz kommt aus dem Abo, nicht aus dem Kurs.
- **Warum es funktioniert:** Wer eine teure Ausbildung verkauft, hat zahlungswillige Kunden und
  braucht Software. Wer beides zusammen verkauft, wird nicht mehr gewechselt („sticky").
- **Zitat:** „Just go to YouTube and search any niche plus training academy, certification. Anyone
  charging 10 grand plus and pulling in over 100 students should be running this play." —
  *The Easiest Online Business to Start in 2026*, S228, `work/txt/S228.txt`
- **Deutsch:** „Geh zu YouTube und suche eine Nische plus ‚training academy' oder ‚certification'.
  Wer 10.000 Dollar plus nimmt und über 100 Schüler hat, sollte dieses Spiel spielen."
- **Automatisierbar:** **ja.** YouTube-Suche je Nische, Preise aus Kursseiten ziehen, Lückenliste
  bauen. Ein Agent kann das nachts für 200 Nischen erledigen.

#### K9 · Die Lücken im App-Store einer Plattform finden

- **Urheber:** Chris Koerner, S228
- **So geht es:**
  1. Den Plugin-/App-Marktplatz einer großen Plattform öffnen (Beispiel: HighLevel, 2.029 Apps).
  2. Nach Installationszahlen sortieren — was wird oft gekauft?
  3. Fragen: Was fehlt? Was ist veraltet? Was könnte zehnmal besser sein?
  4. Ein Add-on bauen, das die Lücke füllt (oft reicht ein einzelnes Feature).
  5. An die bestehenden Agenturen der Plattform verkaufen — sie sind schon versammelt.
- **Warum es funktioniert:** Die Plattform hat die Kunden schon. Ein Add-on erbt deren
  Zahlungsbereitschaft und braucht keine eigene Akquise.
- **Zitat:** „Look for the gaps. 2,029 apps. What's missing? What's outdated? What could be 10 times
  better? What's trending right now? Build that." — S228
- **Deutsch:** „Suche die Lücken. 2.029 Apps. Was fehlt? Was ist veraltet? Was könnte zehnmal besser
  sein? Was läuft gerade? Bau das."
- **Automatisierbar:** **ja.** Marktplatz scrapen, Installationszahlen und Bewertungen auswerten,
  Lücken und Beschwerden clustern.

#### K10 · Amazon: Abstand zwischen Bestseller-Rang und Bewertungszahl + „one star test"

- **Urheber:** Chris Koerner, S108
- **So geht es:**
  1. Eine Kategorie bei Amazon als Bestseller-Liste scrapen (Rang, Preis, Bewertungen, Verkäufe).
  2. Die Zeile suchen, die **weit oben steht und wenige Bewertungen** hat — viel Umsatz, wenig
     Wettbewerb.
  3. Dieselbe Kategorie eine Ebene tiefer prüfen (nicht Toilettenpapier, sondern Halter dafür).
  4. Die 1-Sterne-Rezensionen zählen und nach Ursache gruppieren.
  5. Wenn ~40 % derselbe Fehler ist: Produkt beim Hersteller (Alibaba-Bildsuche) bestellen und
     genau diesen Fehler beheben.
  6. Varianten und Verpackungsgröße so ändern, dass die Amazon-Gebührenstufe sinkt.
- **Warum es funktioniert:** Bestseller-Rang misst Nachfrage, Bewertungszahl misst den Wettbewerb.
  Die Differenz ist die Lücke. Der 1-Sterne-Test liefert den Grund, warum ein Kunde wechseln würde.
- **Zitat:** „I like to look at the one star test." und: „In my experience, about 40% is the magic
  number." — *How I Use Web Scraping to Find Products That Sell for 20x the Price*, S108,
  `work/txt/S108.txt`
- **Deutsch:** „Ich schaue mir gern den 1-Sterne-Test an." / „Nach meiner Erfahrung sind etwa 40 %
  die magische Zahl."
- **Zusatz:** „we've been looking at the gap between the best seller rank and the number of ratings,
  which is great" — S108
- **Automatisierbar:** **ja.** Das ist ein klassisches Scraper-Muster: Rang, Bewertungen, Rezensionen
  je Nische, Cluster der Beschwerden, Alibaba-Bildsuche. Origami kann danach den Lieferanten anschreiben.

#### K11 · Facebook Marketplace: Verkäufer als Kundenliste

- **Urheber:** Chris Koerner, S102
- **So geht es:**
  1. Auf Facebook Marketplace im Umkreis suchen (Beispiel: 80 Meilen um Dallas).
  2. Mehrere Begriffe mit Komma kombinieren (`must go, free, cheap`) — so geht es in einer Suche.
  3. Viele Anzeigen in Tabs öffnen und das **Verkäuferprofil** prüfen: 2 Artikel oder 200?
  4. Wer hunderte Anzeigen hat, ist ein gewerblicher Verkäufer — und ein möglicher Kunde.
  5. URLs in einer Tabelle sammeln, Nischen mit hohen Warenwerten wählen (300-USD-Laufbänder,
     nicht T-Shirts).
  6. In Facebook-Gruppen der Wiederverkäufer die eigene Geschichte erzählen („ich habe das für mich
     gebaut") — nicht das Produkt verkaufen.
- **Warum es funktioniert:** Die Zielgruppe ist öffentlich, lokal und nach Umsatz sortierbar.
  Wer wöchentlich 300-USD-Artikel verkauft, zahlt 30–150 USD/Monat für ein Werkzeug.
- **Zitat:** „Well, how do you find these customers? Facebook freaking Marketplace. They're right
  there." — *How AI Makes Facebook Marketplace a Gold Mine*, S102, `work/txt/S102.txt`
- **Deutsch:** „Wie findest du diese Kunden? Facebook Marketplace. Sie sind direkt da."
- **Automatisierbar:** **ja, aber vorsichtig.** Verkäufer mit vielen Anzeigen finden und in eine Liste
  schreiben: technisch leicht. Automatisch anschreiben: verstößt gegen Plattformregeln und wirkt
  spammy — hier sollte ein Mensch den ersten Kontakt machen.

#### K12 · An Firmen andocken, die die Kunden schon haben (Unterauftrag statt Werbung)

- **Urheber:** Chris Koerner / Gast Tyler (Baumstumpf-Fräsen), S097 und `work/synthesis.json`
- **So geht es:**
  1. Eine Dienstleistung wählen, die andere Firmen hassen (Baumstümpfe fräsen, Verputz, Entrümpelung).
  2. Die Firmen, die diese Kunden schon haben, als Liste scrapen (Outscraper, Google Maps).
  3. 20–30 pro Tag kalt anschreiben (SMS/Anruf), nicht 500 auf einmal.
  4. Beim ersten Antworten sofort anrufen — auch bei einem Nein.
  5. Als Unterauftragnehmer anbieten: sie behalten den Kunden, du machst die ungeliebte Arbeit.
  6. Bewertungen über die Partnerfirma einsammeln, dann selbst wachsen.
- **Warum es funktioniert:** Du kaufst keine Aufmerksamkeit, du erbst sie. Der Partner hat einen
  Anreiz, dich weiterzuempfehlen, weil du ihm Zeit spart.
- **Zitat:** „You scrape big lists through Outscraper." und „I usually cold text in bunches. So,
  20 to 30." — *He Watched This Channel and Made $32K in His First 2 Months*, S097,
  `work/txt/S097.txt`
- **Deutsch:** „Du scrappst große Listen mit Outscraper." / „Ich schreibe meist in Bündeln kalt, so
  20 bis 30."
- **Automatisierbar:** **teilweise.** Liste bauen: ja. Anrufen und Vertrauen aufbauen: nein — und
  genau deshalb ist es schwer kopierbar.

#### K13 · Das eigene Ärgernis als Idee („scratch your own itch")

- **Urheber:** Gast John, S090; Chris Koerner, S319
- **So geht es:**
  1. Aufschreiben, was dich diese Woche bei der Arbeit geärgert hat.
  2. Prüfen, ob es dafür schon Lösungen gibt — und warum sie nicht passen (zu allgemein, zu teuer,
     zu umständlich).
  3. Die eigene Firma als erster Kunde: „I will be my own customer."
  4. Erst intern ein Jahr benutzen, dann Freunden geben, dann öffentlich starten.
  5. Erst wenn es für dich selbst funktioniert, über Preise nachdenken.
- **Warum es funktioniert:** Wer das Problem selbst hat, kann es nicht erfinden. Das ist der einzige
  Test, der ohne Marktforschung auskommt.
- **Zitat:** „I think the best ideas are the ideas that scratch your own itch." und „99% of my ideas
  are born that way." — S090
- **Deutsch:** „Die besten Ideen sind die, die den eigenen Juckreiz kratzen." / „99 % meiner Ideen
  entstehen so."
- **Zusatz (Koerner):** „So, I'm going to build a solution to a problem that I actually have today.
  And I will be my own customer." — S319, `work/txt/S319.txt`
- **Zusatz (Nischen-Test):** „but they're all cumbersome and none of them are niched down enough for
  this use case." — S319
- **Automatisierbar:** **teilweise.** Ein Agent kann fragen („was hat dich heute geärgert?"),
  Antworten sammeln und mit bestehenden Lösungen vergleichen. Das Ärgernis selbst muss ein Mensch
  liefern.

#### K14 · Den Markt fragen, statt zu raten (PickFu)

- **Urheber:** Chris Koerner, S210
- **So geht es:**
  1. Bei PickFu eine Zielgruppe kaufen (z. B. 100 Kleinunternehmer in den USA).
  2. Eine Frage stellen, die **Zahlungsbereitschaft** enthält: „Welche Funktion brauchst du am
     dringendsten, für die du zahlen würdest?"
  3. Fünf konkrete Optionen anbieten, nicht offene Wünsche.
  4. Antworten und Begründungen einsammeln (die Begründungen sind wertvoller als die Stimmen).
  5. Die Antworten durch ein Modell clustern lassen.
  6. Mit dem Gewinner einen ersten Prototyp bauen — nicht mit der Lieblingsidee.
- **Warum es funktioniert:** Es ersetzt „if I build it, they will come". Der Preis: ein paar hundert
  Dollar für echte Antworten statt Monate für ein Produkt, das niemand will.
- **Zitat:** „What one website feature does your business need the most right now that you would be
  willing to pay for?" — *Stop Guessing. Here's How to Build What People Will Actually Pay For*,
  S210, `work/txt/S210.txt`
- **Deutsch:** „Welche eine Website-Funktion braucht dein Geschäft gerade am dringendsten, für die du
  zahlen würdest?"
- **Zusatz:** „We're selling vitamins and not painkillers. I want to sell painkillers" — S210
- **Automatisierbar:** **ja.** Umfrage anlegen, Antworten einsammeln, clustern. Der Agent kann sogar
  die Optionen aus bestehenden Produkten ableiten.

#### K15 · Rekursive Tiefenrecherche auf einen Gewinner

- **Urheber:** Chris Koerner, S026
- **So geht es:**
  1. Eine wachsende Kategorie finden (Google Trends, z. B. Med Spas).
  2. Mit einem Recherche-Tool fünf Firmen finden, die dort gut laufen.
  3. Die stärkste auswählen und **alles** über sie abfragen: Wachstum, Marketing, Preise,
     Preisentwicklung, Landingpage früher gegen heute.
  4. In einem neuen Fenster mit neuem Prompt weiter in die Tiefe gehen.
  5. So lange wiederholen, bis ein vollständiges Playbook dasteht.
  6. Kopieren, nicht neu erfinden.
- **Warum es funktioniert:** Jede Antwort erzeugt die nächste Frage. Nach sechs Runden weißt du mehr
  über das Geschäft als der Gründer je aufgeschrieben hat.
- **Zitat:** „I love the concept of deep research, six bullet points, take one, deep research, a new
  brand new prompt, and just keep diving down and down and down." — *A New AI Gold Rush Just Started*,
  S026, `work/txt/S026.txt`
- **Deutsch:** „Ich liebe das Konzept: Tiefenrecherche, sechs Stichpunkte, einen nehmen, wieder
  Tiefenrecherche, ein ganz neuer Prompt — und immer weiter nach unten tauchen."
- **Zusatz:** „And just don't reinvent the wheel. Just copy it" — S026
- **Automatisierbar:** **ja, vollständig.** Das ist die parade-Aufgabe für einen Agenten: ein
  Playbook je Firma, wöchentlich aktualisiert.

#### K16 · Langweilig heißt wenig Konkurrenz

- **Urheber:** Chris Koerner, S051 und S058
- **So geht es:**
  1. Bei der Ideensuche bewusst nach unattraktiven Kategorien filtern (Rohrfitting, Paletten,
     Klärgruben, Briefkästen).
  2. „Boring" als Signal lesen, nicht als Warnung: andere schauen weg.
  3. Prüfen, ob es wiederkehrende Umsätze gibt (Wartungsvertrag, Quartalsreinigung).
  4. Marge rechnen, nicht Umsatz: Schädlingsbekämpfung 134 USD/Quartal, ~88 % Bruttomarge,
     ~40 % Nettomarge.
  5. Einstiegshürde suchen, die Nachahmer abschreckt (Lizenz, Ausrüstung, Mengenrabatt).
  6. Erst dann entscheiden, ob es zu dir passt.
- **Warum es funktioniert:** Aufmerksamkeit ist der knappste Rohstoff. Wo niemand hinschaut, bleiben
  Preise stabil und Kunden treu.
- **Zitat:** „And that's a signal. That's a signal to dive in because it means other people aren't." —
  *Everyone Chases Trends. Resell This Instead to Actually Make Money*, S051, `work/txt/S051.txt`
- **Deutsch:** „Das ist ein Signal. Ein Signal, tiefer einzusteigen, weil es heißt, dass andere es
  nicht tun."
- **Zusatz:** „there's less competition to buy it because I think human nature is we're kind of
  attracted to the shiny, you know, sexy stuff." — S051
- **Zusatz:** „the hard thing, the boring thing, the thing that pays, eat crap for a few years if you
  have to" — S058, `work/txt/S058.txt`
- **Automatisierbar:** **ja.** Ein Agent kann Kategorien nach „viel Nachfrage, wenig Anbieter,
  wiederkehrender Umsatz" sortieren. Das Urteil „damit will ich leben" bleibt beim Menschen.

#### K17 · Enger werden statt breiter: „constraints equal creativity"

- **Urheber:** Chris Koerner, S139
- **So geht es:**
  1. Das Budget auf das Minimum setzen, das noch funktioniert (nicht null, aber knapp).
  2. Die Zielgruppe auf eine Stadt, eine Branche, einen Anlass verkleinern.
  3. Prüfen, was mit diesem engen Rahmen möglich ist — und was unmöglich wird (das ist gut).
  4. Nur das bauen, was ohne Vorabinvestition geht.
  5. Erst verkaufen, dann die Einschränkung schrittweise aufheben.
- **Warum es funktioniert:** Enge erzwingt Kreativität und verhindert die teure Sackgasse. Wer
  alles kann, baut zuerst das Falsche.
- **Zitat:** „one of my favorite sayings, if I were a tattoo guy, I would get this tattooed on my
  forehead, is constraints equal creativity. Constraints are good." — *How to Start a Business?
  Don't Wait for Permission.*, S139, `work/txt/S139.txt`
- **Deutsch:** „Einer meiner Lieblingssätze — wäre ich ein Tattoo-Typ, würde ich ihn mir auf die Stirn
  tätowieren lassen: Einschränkungen sind gleich Kreativität. Einschränkungen sind gut."
- **Automatisierbar:** **nein.** Das ist eine Haltung, keine Prozedur. Ein Agent kann aber erzwungene
  Grenzen vorgeben („nur 200 USD Startkapital, nur eine Stadt").

### Koerners Bewertungsraster

Koerner hat keinen Punktescore. Er hat ein **Fragenbündel**, das er jedem Gast stellt — und genau
das ist sein Bewertungsverfahren:

> „How much money did you spend starting this detailing business? How much money do you make every
> week? How do you find customers? What are your marketing costs?"
> — *How To Start a Mobile Detailing Business with $500*, S113, `work/txt/S113.txt`
> „Wie viel Geld hast du für den Start ausgegeben? Wie viel verdienst du pro Woche? Wie findest du
> Kunden? Was kosten dich Marketing?"

Daraus folgt seine Checkliste:

1. **Startkosten** — wie viel Geld, bevor der erste Kunde zahlt?
2. **Umsatz pro Woche/Monat** — nicht „pro Jahr", sondern die kurze Frist.
3. **Brutto- und Netto-Marge** — z. B. Schädlingsbekämpfung „it's like an 88% gross margin" und
   „these are like 40% net margin businesses" (S239, `work/txt/S239.txt`).
4. **Kundengewinnung** — welcher Kanal, zu welchem Preis, wie viele Versuche?
5. **Wiederkehr** — Abo, Wartungsvertrag, oder einmaliger Verkauf?
6. **Was schiefgeht** — „What can people learn from you? What should people avoid?" (S113).
7. **Würde ich das selbst nutzen?** — im besten Fall ist er sein eigener Kunde (S319).

**Validierung ist bei ihm kein Gefühl, sondern ein zahlender Mensch:**

> „when I say validate I mean like see if you can actually get paying customers not see if you can
> get people to tell you it's a good idea" — S055, `work/txt/S055.txt`
> „Wenn ich validiere, meine ich: finde heraus, ob du wirklich zahlende Kunden bekommst — nicht, ob
> Leute dir sagen, dass es eine gute Idee ist."

Und der Zeitdruck ist Absicht:

> „if you're not at least a little bit embarrassed by version one of your product or service, then
> you probably waited too long to launch" — S321
> „Wenn dir Version eins nicht wenigstens ein bisschen peinlich ist, hast du zu lange mit dem Start
> gewartet."

**Was ein Agent davon übernehmen kann:** Punkte 1–5 sind Daten (Preise, Margen, Abo-Status, Kanäle)
und lassen sich aus Websites, Anzeigen und Bewertungen ziehen. Punkt 6 und 7 brauchen Urteilskraft.

---

## 3. James Altucher

Grundlage: 730 Essays (2010–2021), 3.727 geprüfte Aussagen, `sources/synth/claims_IDEAS.md`
(95 Aussagen nur zum Thema Ideen), `sources/synth/out_CHOOSE_IDEAS_INCOME.md`,
`sources/index.tsv` (1.345 Zeilen mit ID, URL, Titel, Datum, Lokaldatei).

### Die Ideenmaschine: 10 Ideen am Tag

**Regel:** Jeden Tag zehn Ideen aufschreiben, ohne sie zu bewerten, mindestens sechs Monate lang.

**Varianten und Regeln (alle belegt):**

| Variante | Inhalt | Beleg |
|---|---|---|
| Grundübung | 10 Ideen täglich, auch am Wochenende | [0366], „So start now, every day list 10 ideas." |
| Steigerung | Wenn 10 nicht gehen: 20. Perfektionismus ist der Feind | [0603], „if you can't come up with ten ideas, come up with 20 ideas" |
| Themen | Ein Thema pro Tag (Bücher, Business, Geschenke, Verbesserungen) | [0632] Frage B |
| Format | Kellnerblock („waiter's pad"), passt in die Tasche, billig | [0603] Abschnitt C |
| Dauer | 6 Monate bis zur „Ideemaschine", 10–20 Ideen/Tag | [0603], „It takes at least six months" |
| Ausbeute | 3.650 Ideen/Jahr, davon „maybe one or two might be decent" | [0366] |
| Verhältnis | anfangs ca. 1000 schlechte auf 1 gute Idee | [0603] |
| Liste danach | wegwerfen; nur was das Herz entzündet, bleibt | [0603] Abschnitt K, [0632] Frage G |
| Ort | überall, auch im Café, morgens vor dem Frühstück | [0603], [0898] |
| Vorlauf | jeden Tag Kapitel aus vier verschiedenen Themen lesen | [0461] |

**Zitat (Kern):**
> „The idea muscles in your mind are the EXACT same way. They atrophy in about ten days of non-use."
> — [0366] *How to Have GREAT Ideas*, 14.04.2012,
> https://archive.jamesaltucher.com/blog/how-to-have-great-ideas/
> `sources/essays/0366_how-to-have-great-ideas.md`
> „Die Ideenmuskeln in deinem Kopf funktionieren genau gleich. Sie verkümmern nach etwa zehn Tagen
> Nichtbenutzung."

> „So what happens after a year: you have 3650 ideas. Out of those maybe one or two might be
> decent." — [0366]
> „Nach einem Jahr hast du 3.650 Ideen. Vielleicht eine oder zwei davon sind brauchbar."

**Warum es funktioniert:** Altucher argumentiert biologistisch (Muskel, Neuroplastizität), nicht
empirisch. **Keine Studie bekannt.** Seine Belege sind Selbstberichte: „This one process has changed
my life 10,000% over the past 17 years." [1123]. Das ist eine nicht überprüfbare Zahl.

### Weitere Methoden

#### A1 · Idee als Tupel („An idea is a tuplet")

- **Urheber:** James Altucher, 2012, [0366]
- **So geht es:**
  1. Idee in einer Zeile.
  2. Spezifikation: Was genau ist das Ding? (Inhaltsverzeichnis, Funktionen, Umfang)
  3. Nächster Schritt: die eine Handlung, die morgen möglich ist.
  4. Zeitplan: wie viele Stunden pro Tag, fertig bis wann.
  5. Erst wenn alle vier Felder gefüllt sind, ist es eine Idee — sonst ein Wunsch.
- **Zitat:** „An idea is a tuplet. It looks like this: [idea, spec of the whole idea, next step to
  execute, timeline]" — [0366]
- **Deutsch:** „Eine Idee ist ein Vierling: Idee, Spezifikation, nächster Schritt, Zeitplan."
- **Automatisierbar:** **ja.** Genau das kann Origami: aus einer Rohidee die vier Felder erzeugen —
  Spec, erster Schritt, Zeitplan. Das ist der beste Übergabepunkt von scout an Origami.

#### A2 · Zwei Spalten: Idee links, erster Schritt rechts

- **Urheber:** James Altucher, 2014, [0603]
- **So geht es:**
  1. Papier in zwei Spalten teilen.
  2. Links die Ideen.
  3. Rechts **nur** der erste Schritt (nicht der Plan).
  4. Analogie: Autoscheinwerfer — 30 Meter Sicht reichen für 100 Meilen.
  5. Ist der erste Schritt zu groß, kleiner machen, bis er heute machbar ist.
- **Zitat:** „On one column is the list of ideas. On the other column is the list of 'FIRST STEPS'.
  Remember, only the first step. Because you have no idea where that first step will take you." —
  [0603] *The Ultimate Guide for Becoming an Idea Machine*, 14.05.2014,
  https://archive.jamesaltucher.com/blog/the-ultimate-guide-for-becoming-an-idea-machine/
  `sources/essays/0603_the-ultimate-guide-for-becoming-an-idea-machine.md`
- **Deutsch:** „In der einen Spalte stehen die Ideen, in der anderen die ‚ersten Schritte'. Nur der
  erste Schritt — du weißt nicht, wohin er dich führt."
- **Automatisierbar:** **ja.** Der Agent kann zu jeder Idee den kleinsten nächsten Schritt vorschlagen
  und die Größe prüfen („in einem Tag machbar?").

#### A3 · Ideensex: zwei alte Ideen kreuzen

- **Urheber:** James Altucher, 2012–2015, [0366], [0745], [0632]
- **So geht es:**
  1. Zwei Listen mit je zehn Dingen machen, die Menschen lieben (oder die heute funktionieren).
  2. Je ein Element aus A mit einem aus B kombinieren — zehn Kombinationen.
  3. Die Kombination als „X trifft Y" formulieren (Hollywood-Pitch).
  4. Prüfen: Gibt es dafür heute schon einen zahlenden Kunden?
  5. Täglich wiederholen; nach sechs Monaten wird es automatisch.
- **Zitat:** „Make two lists of what people love. Combine them. Have fun." — [0745]
  *How To Make Millions With Idea Sex*, 09.10.2015,
  https://archive.jamesaltucher.com/blog/how-to-make-millions-with-idea-sex/
  `sources/essays/0745_how-to-make-millions-with-idea-sex.md`
- **Deutsch:** „Mach zwei Listen mit Dingen, die Menschen lieben. Kombiniere sie. Hab Spaß."
- **Zusatz:** „The more ideas you have running around in your little rabbit cage, the more rabbits you
  will get." — [0366]
- **Automatisierbar:** **ja, sehr gut.** Kreuzprodukt zweier Listen ist reine Rechenarbeit. Ein Agent
  kann aus scout-Daten (Beschwerden, Trends, geliebte Produkte) hunderte Kombinationen erzeugen und
  vorsortieren.

#### A4 · Alte Idee + neue Drehung („wedding dress formula")

- **Urheber:** James Altucher, 2012–2013, [0431], [0516]
- **So geht es:**
  1. Zwei Spalten: links bewährte Idee, rechts die eigene Drehung.
  2. Die alte Idee muss „den Test der Zeit" bestanden haben (Jahrzehnte, nicht Monate).
  3. Die Drehung ist der einzige Teil, der neu sein muss.
  4. Zehn solcher Paare pro Tag erzeugen.
  5. Prüfen, ob die Drehung weh tut — wenn niemand sich ärgert, ist sie zu zahm.
- **Zitat:** „Every idea is like a wedding dress. Something old, something new." und „A GREAT idea
  has to be old and new." — [0516] *The Only Good Idea is an Unoriginal Idea*, 31.03.2013,
  https://archive.jamesaltucher.com/blog/the-only-good-idea-is-an-unoriginal-idea/
  `sources/essays/0516_the-only-good-idea-is-an-unoriginal-idea.md`
- **Deutsch:** „Jede Idee ist wie ein Hochzeitskleid: etwas Altes, etwas Neues." / „Eine großartige
  Idee muss alt und neu sein."
- **Zusatz:** „The first column is an old idea that worked. The second column is the unique twist."
  — [0431] *The Two Steps to Make Good Ideas Happen*, 30.07.2012,
  `sources/essays/0431_the-two-steps-to-make-good-ideas-happen.md`
- **Automatisierbar:** **teilweise.** Alte, bewährte Modelle findet ein Agent (was läuft seit 20
  Jahren?). Die Drehung braucht Geschmack.

#### A5 · Ideen-Listen als Katalog (was man täglich listen kann)

- **Urheber:** James Altucher, [0603] Abschnitt L, [1338]
- **So geht es:** Ein Thema pro Tag, z. B.:
  1. 10 alte Ideen, die ich neu machen kann
  2. 10 lächerliche Dinge, die ich erfinden würde
  3. 10 Bücher, die ich schreiben kann
  4. 10 Geschäftsideen für Google/Amazon/Twitter/dich
  5. 10 Branchen, in denen ich den Mittelsmann entfernen kann
  6. 10 Dinge, denen ich widerspreche, obwohl alle sie für Religion halten
  7. 10 Menschen, denen ich Ideen schicken kann
  8. 10 Dinge, die ich gestern gelernt habe
- **Zitat:** „10 industries I can remove the middleman." — [0603]
- **Deutsch:** „10 Branchen, in denen ich den Mittelsmann entfernen kann."
- **Automatisierbar:** **ja.** Der Agent kann die Themenliste führen und täglich ein Thema ziehen —
  das ist der Taktgeber für scout.

#### A6 · Ideen verschenken (und an zehn „Evangelisten" schreiben)

- **Urheber:** James Altucher, 2012–2015, [0431], [0603], [0632]
- **So geht es:**
  1. Zehn Personen auswählen, die die Idee umsetzen könnten.
  2. Ihnen die Idee kostenlos geben — mit dem Satz „sie gehört dir".
  3. Ausrechnen, wie viel Geld und Spaß sie damit hätten.
  4. Keine Gefälligkeit einfordern; einen Gefallen tun.
  5. Keine Antwort? Zehn weitere anschreiben. Immer noch keine? Die Idee ist nicht gut genug.
  6. Beim Treffen weitere Ideen nachlegen, kostenlos.
- **Zitat:** „So give ideas for free, and then when you meet, give more ideas." — [0603]
- **Deutsch:** „Also verschenke Ideen — und wenn ihr euch trefft, gib mehr Ideen."
- **Zusatz:** „If they don't respond, write to ten more. Then ten more. If they still don't respond,
  then you have not yet come up with a good idea." — [0431]
- **Automatisierbar:** **teilweise.** Recherche der passenden Empfänger und der Entwurf der Mail: ja.
  Absenden und Beziehung aufbauen: nein (und sollte es auch nicht).

#### A7 · Die fünf Tötungsfragen (Altuchers einzige echte Bewertung)

- **Urheber:** James Altucher, 2012, [0431]
- **So geht es:** Wenn eine Idee gut genug erscheint, fünf Fragen stellen:
  1. Fällt mir jemand ein, dem das wirklich hilft? (mehr als einer?)
  2. Bin ich fähig, das umzusetzen? (keine Rakete zum Saturn)
  3. Finde ich fünf Dinge, die daran falsch sind? → Wenn ja: weiterziehen.
  4. Kann ich es super billig testen, sodass ein Fehlschlag nicht weh tut?
  5. Welche Dinge würden mich zwingen, die Idee zu verwerfen? (Exit-Plan)
- **Zitat:** „Can I find five things wrong with this idea? (if yes, then move on)" — [0431]
- **Deutsch:** „Kann ich fünf Dinge finden, die an dieser Idee falsch sind? Wenn ja, dann weiter."
- **Warum es funktioniert:** Es ist ein billiger, harter Filter — und der einzige, den Altucher
  überhaupt zulässt. Alles andere ist Übung.
- **Automatisierbar:** **ja.** Fünf Gegenargumente, ein Testplan und ein Abbruchkriterium sind genau
  das, was ein Agent in Minuten liefert. Das ist die beste Bewertungsvorlage der drei.

#### A8 · „Plus, Minus, Equal" (Lernen durch Vorbild, Gegner, Gleichstand)

- **Urheber:** Frank Shamrock, via Ryan Holiday, von Altucher übernommen, [0961]
- **So geht es:**
  1. Plus: jemand, der besser ist als du (Mentor, real oder virtuell).
  2. Minus: jemand, gegen den du verlierst (Druck).
  3. Equal: jemand auf deinem Level (Austausch, Wettkampf).
  4. Alle drei dauerhaft im Umfeld haben.
- **Zitat:** „Ryan Holiday told me about MMA instructor Frank Shamrock who said everyone needs a
  Plus, Minus, Equal to learn." — [0961] *The Ten Most Important Aspects of Reinventing Your Life*,
  2016, `sources/essays/0961_the-ten-most-important-aspects-of-reinventing-your-life.md`
- **Die drei Rollen (wörtlich, in der Reihenfolge der Datei):** „PLUS: Someone to mentor you (real or
  virtual)" / „EQUAL: People to challenge you." / „MINUS: People to teach." — [0961]
- **Deutsch:** „Jeder braucht ein Plus, ein Minus und ein Gleich, um zu lernen: einen Mentor, einen,
  den man unterrichtet, und jemanden auf Augenhöhe."
- **Automatisierbar:** **teilweise.** Ein Agent kann die Rollen besetzen (Recherche-Vorbilder,
  simulierte Kritik). Echter Wettkampf bleibt menschlich.

#### A9 · Die 10.000-Experimente-Regel (statt 10.000 Stunden)

- **Urheber:** James Altucher, 2019–2021, [1235], [1338]
- **So geht es:**
  1. Stunden zählen ist falsch — Experimente zählen.
  2. Ein Experiment = etwas versuchen, das alle anderen fürchten.
  3. Jedes Experiment überspringt einen Teil der 10.000 Stunden.
  4. Experimente klein halten („keep the experiments small").
  5. An Schnittstellen: 1.000 Stunden für Weltklasse an zwei Feldern, 100 Stunden an drei oder mehr.
- **Zitat:** „Not the 10,000-hour rule. I now think that's BS. The 10,000-experiment rule!" — [1235]
  *The 10,000-Experiment Rule*, 2019,
  `sources/essays/1235_the-10-000-experiment-rule.md`
- **Deutsch:** „Nicht die 10.000-Stunden-Regel. Ich halte die inzwischen für Unsinn. Die
  10.000-Experimente-Regel!"
- **Zusatz:** „It takes 1,000 hours to be world-class at an intersection. It takes 100 hours to become
  world-class at the intersection of three or more things." — [1338] (Review-Zitat), 31.03.2021,
  `sources/essays/1338_a-review-of-my-new-book-skip-the-line.md`
- **Automatisierbar:** **ja.** Ein Agent kann Experimente zählen, dokumentieren und nach zwei Wochen
  ohne Signal beenden. Das ist ein sauberer Auftrag.

#### A10 · Vier Themen pro Tag lesen (Input-Diät)

- **Urheber:** James Altucher, 2012, [0461]
- **So geht es:**
  1. Jeden Tag Kapitel aus mindestens vier verschiedenen Themen lesen (Biografie, Sachbuch, Roman,
     Spiel/Logik).
  2. Nicht das ganze Buch — nur ein Kapitel, quer.
  3. Beim Lesen nach Verbindungen zu eigenen Problemen suchen.
  4. Notieren, was überrascht.
  5. Am nächsten Tag zehn Ideen zu dem Gelesenen schreiben.
- **Zitat:** „Every day, read/skim, chapters from books on at least four different topics." — [0461]
  *How To Become An Idea Machine*, 11.10.2012,
  https://archive.jamesaltucher.com/blog/how-to-become-an-idea-machine/
  `sources/essays/0461_how-to-become-an-idea-machine.md`
- **Deutsch:** „Lies oder überfliege jeden Tag Kapitel aus mindestens vier verschiedenen Themen."
- **Automatisierbar:** **ja.** Ein Agent kann die vier Inputs kuratieren und Querverbindungen
  vorschlagen. Das Lesen selbst bleibt beim Menschen (oder wird zusammengefasst).

### Wie Altucher Ideen bewertet

Er tut es fast nicht — und sagt das ausdrücklich:

> „G) How do I know if an idea is a good idea? You won't. You don't. You can't. You shouldn't."
> — [0603]
> „Woher weiß ich, ob eine Idee gut ist? Du weißt es nicht. Du kannst es nicht. Du solltest es nicht."

Stattdessen drei Ersatzfilter:

1. **Herzfeuer:** „if an idea truly sets your heart on fire, then you won't forget it" [0632].
   Wenn du nachsehen musst, war es keine gute Idee.
2. **Die fünf Tötungsfragen** [0431] (siehe A7).
3. **Der Markt:** „Nobody can predict the outcome of an idea. And usually people are wrong. That's
   why quantity is important." [0632]. Also: billig testen, schnell scheitern.

### Altuchers Bücher zum Thema (lokal belegt)

| Buch | Jahr | Beleg in den lokalen Dateien |
|---|---|---|
| *Choose Yourself* | 2013 (Jahr nicht in den Dateien; [0603] vom 14.05.2014 sagt: „Six months before that, 'Choose Yourself' had not come out.") | [0603] |
| *Become an Idea Machine* | 2015 (von **Claudia Azula Altucher**, mit James; [0632] vom 06.01.2015 kündigt an: „Claudia is coming out with a book at the end of January with 180 possible themes") | [0632]; `sources/deep/pack17.md`: „'Become an Idea Machine' (which is by Claudia)" |
| *Skip the Line* | 2021 | [1338] vom 31.03.2021; [1235] (10.000-Experimente-Regel) |

In *Skip the Line* stehen laut Review [1338]: „idea addition, idea subtraction, idea multiplication,
idea division, idea sex, and idea subsets" — also Rechenarten auf Ideen. Das ist die systematischste
Fassung seiner Kombinationslehre.

### Automatisierbarkeit bei Altucher — Gesamturteil

- **Menge:** ja. Zehn Ideen am Tag zu erzeugen ist eine reine Generierungsaufgabe; ein Agent kann 100
  machen.
- **Kombination:** ja. Kreuzprodukte, alte+neue Paare, Rechenarten auf Ideen.
- **Tupel und erster Schritt:** ja. Das ist die stärkste Schnittstelle zu Origami.
- **Bewertung:** nur die fünf Tötungsfragen. Der Rest („Herzfeuer") ist nicht automatisierbar.
- **Gefahr:** Ein Agent, der 100 Ideen am Tag produziert, erzeugt dieselbe Plausibilitätsfalle, vor
  der Graham warnt. Ohne harten Filter ist Altuchers Methode maschinell eine Ideenflut.

---

## 4. Paul Graham

Grundlage: 233 Essays in `sources/essays/txt/` (Volltexte), `sources/essays/index.tsv`,
`sources/notes/` und der Bericht `bericht.html`. Kern-Essays: *How to Get Startup Ideas* (2012),
*Ideas for Startups* (2005), *Organic Startup Ideas* (2010), *Schlep Blindness* (2012),
*Before the Startup* (2014), *Startup = Growth* (2012), *How to Do Great Work* (2023).

### Methoden

#### G1 · Nicht Ideen suchen, sondern Probleme — am besten eigene

- **Urheber:** Paul Graham, 2012, *How to Get Startup Ideas*
- **So geht es:**
  1. Aufhören, „Start-up-Ideen" zu brainstormen.
  2. Stattdessen beobachten, welche Probleme dir selbst im Weg stehen.
  3. Prüfen, ob das Problem wirklich existiert (andere haben es auch).
  4. Eine erste Version bauen, die das Problem für dich löst.
  5. Erst dann fragen, ob daraus eine Firma werden kann.
- **Warum es funktioniert:** Ein eigenes Problem existiert garantiert; ein erfundenes nur
  scheinbar. Der häufigste Start-up-Fehler ist laut Graham, ein Problem zu lösen, das niemand hat.
- **Zitat:** „The way to get startup ideas is not to try to think of startup ideas. It's to look for
  problems, preferably problems you have yourself." — *How to Get Startup Ideas*, November 2012,
  https://paulgraham.com/startupideas.html
  `sources/essays/txt/startupideas.txt`
- **Deutsch:** „Der Weg zu Start-up-Ideen ist nicht, sich Start-up-Ideen auszudenken. Es ist, nach
  Problemen zu suchen — am besten nach Problemen, die man selbst hat."
- **Automatisierbar:** **teilweise.** Ein Agent kann Probleme aus Beschwerden, Rezensionen und Foren
  sammeln. Ob es *dein* Problem ist, kann er nicht wissen.

#### G2 · Der Dreier-Test für die beste Idee

- **Urheber:** Paul Graham, 2012, *How to Get Startup Ideas*
- **So geht es:** Drei Bedingungen prüfen:
  1. Die Gründer wollen es selbst.
  2. Die Gründer können es selbst bauen.
  3. Nur wenige andere halten es für lohnend.
- **Warum es funktioniert:** Punkt 3 ist der Wettbewerbsvorteil: Wo alle wegschauen, ist der Markt
  leer. Microsoft, Apple, Yahoo, Google, Facebook seien alle so entstanden.
- **Zitat:** „The very best startup ideas tend to have three things in common: they're something the
  founders themselves want, that they themselves can build, and that few others realize are worth
  doing." — *How to Get Startup Ideas*
- **Deutsch:** „Die besten Start-up-Ideen haben drei Dinge gemeinsam: Die Gründer wollen sie selbst,
  sie können sie selbst bauen, und nur wenige andere halten sie für lohnend."
- **Automatisierbar:** **teilweise.** Punkt 3 lässt sich messen (Anzahl Anbieter, Anzeigen,
  Suchvolumen). Punkt 1 und 2 sind Selbstauskunft.

#### G3 · Der Brunnen-Test: schmal und tief statt breit und flach

- **Urheber:** Paul Graham, 2012, *How to Get Startup Ideas*
- **So geht es:**
  1. Zwei Achsen zeichnen: wie viele Menschen wollen es, wie sehr wollen sie es.
  2. Breit und flach = „soziales Netzwerk für Haustierbesitzer" (klingt plausibel, niemand braucht es).
  3. Schmal und tief = ein paar tausend Menschen, die es dringend brauchen.
  4. Die zweite Form wählen.
  5. Prüfen, ob es einen Weg aus der Nische gibt (Harvard → alle Colleges → alle Menschen).
- **Warum es funktioniert:** Wer wenig Leute stark bedient, bekommt Fürsprecher. Wer viele schwach
  bedient, bekommt „ja, könnte ich mir vorstellen" — und null Nutzer.
- **Zitat:** „you can either build something a large number of people want a small amount, or
  something a small number of people want a large amount. Choose the latter." — *How to Get Startup
  Ideas*
- **Deutsch:** „Entweder baust du etwas, das viele Menschen ein bisschen wollen, oder etwas, das wenige
  Menschen sehr wollen. Nimm das Zweite."
- **Automatisierbar:** **ja, als Messung.** Ein Agent kann „wie viele Anbieter, wie viele Beschwerden,
  wie spezifisch die Zielgruppe" zählen und breite von engen Nischen trennen. Die Tiefe des Bedürfnisses
  bleibt Schätzung.

#### G4 · „Wer will das jetzt sofort?" (der härteste Einzeltest)

- **Urheber:** Paul Graham, 2012
- **So geht es:**
  1. Frage stellen: Wer will das **heute**?
  2. Wer würde es benutzen, obwohl es eine schlechte Version eins von zwei Fremden ist?
  3. Antwortet niemand konkret — Idee verwerfen.
  4. Bei Antwort: genau diese Person fragen, nicht den Markt.
- **Warum es funktioniert:** Es filtert Höflichkeit aus. „Könnte ich mir vorstellen" ist kein Bedarf.
- **Zitat:** „ask yourself: who wants this right now? Who wants this so much that they'll use it even
  when it's a crappy version one made by a two-person startup they've never heard of? If you can't
  answer that, the idea is probably bad." — *How to Get Startup Ideas*
- **Deutsch:** „Frag dich: Wer will das jetzt? Wer will es so sehr, dass er eine schlechte Version eins
  von einem Zwei-Personen-Start-up benutzt, von dem er nie gehört hat? Wenn du das nicht beantworten
  kannst, ist die Idee wahrscheinlich schlecht."
- **Automatisierbar:** **teilweise.** Ein Agent kann die Frage stellen und Antworten sammeln; die
  Antwort bewerten muss der Gründer.

#### G5 · „Lebe in der Zukunft und baue, was fehlt"

- **Urheber:** Paul Graham, 2012 (nach Paul Buchheit und Robert Pirsig)
- **So geht es:**
  1. Sich an den Rand eines sich schnell ändernden Feldes begeben (als Nutzer reicht).
  2. Dort leben und bemerken, was fehlt.
  3. Alle Filter ausschalten — besonders „könnte das eine große Firma werden?".
  4. Dinge bauen, die interessant sind, auch wenn sie wie Spielzeug wirken.
  5. Jahre geben, nicht Wochen: „mindestens ein Jahr" Vorbereitung.
- **Zitat:** „Live in the future, then build what's missing." — *How to Get Startup
  Ideas*
- **Deutsch:** „Lebe in der Zukunft und baue, was fehlt."
- **Zusatz:** „if you're living in the future and you build something cool that users love, it may
  matter more than outsiders think." — *How to Get Startup Ideas*
- **Automatisierbar:** **nein.** Das ist eine Lebensentscheidung. Ein Agent kann höchstens melden,
  welche Themen gerade schnell wachsen.

#### G6 · Die Filter abschalten: Schlep- und Unsexy-Blindheit

- **Urheber:** Paul Graham, 2012, *Schlep Blindness*
- **So geht es:**
  1. Merken, dass man unbewusst Ideen mit unangenehmer Arbeit übersieht.
  2. Die Frage umdrehen: „Welches Problem wünschte ich, dass jemand anders für mich löst?"
  3. Prüfen, ob genau das der Burggraben ist (Zahlungsabwicklung, Regulierung, Logistik).
  4. Nicht vor der unangenehmen Arbeit zurückschrecken — sie ist der Wettbewerbsvorteil.
- **Warum es funktioniert:** Tausende Programmierer kannten das Zahlungsproblem; keiner sah es, weil
  alle die Berührung mit Banken fürchteten. Daraus wurde Stripe.
- **Zitat:** „The trick I recommend is to take yourself out of the picture. Instead of asking 'what
  problem should I solve?' ask 'what problem do I wish someone else would solve for me?'" —
  *Schlep Blindness*, Januar 2012, https://paulgraham.com/schlep.html
  `sources/essays/txt/schlep.txt`
- **Deutsch:** „Der Trick ist, sich selbst aus dem Bild zu nehmen. Statt ‚Welches Problem soll ich
  lösen?' frag: ‚Welches Problem wünschte ich, dass jemand anders für mich löst?'"
- **Automatisierbar:** **teilweise.** Ein Agent kann systematisch nach Märkten mit hoher Reibung
  suchen (Lizenzen, Versicherung, Logistik) — das ist genau die Kategorie, die der Leser mag.

#### G7 · „Warum macht das keiner?" — die Frage aus dem alten Job

- **Urheber:** Paul Graham, 2012
- **So geht es:**
  1. Erinnern: Wo hast du im letzten Job gesagt „warum macht das keiner?"
  2. Notieren, was du sofort gekauft hättest.
  3. Prüfen, ob es baubar ist (Menschen sagen das nicht über Unmögliches).
  4. Mit dem anfangen, was du selbst gebraucht hättest.
- **Zitat:** „One good trick is to ask yourself whether in your previous job you ever found yourself
  saying 'Why doesn't someone make x? If someone made x we'd buy it in a second.'" — *How to Get
  Startup Ideas*
- **Deutsch:** „Ein guter Trick: Hast du in deinem letzten Job je gesagt: ‚Warum macht das keiner?
  Wenn es das gäbe, würden wir es sofort kaufen.'"
- **Automatisierbar:** **ja, als Interview.** Ein Agent kann diese Frage stellen und die Antworten
  in eine Ideenliste umwandeln. Genau das sollte scout für den Leser tun.

#### G8 · Die Idee als Frage behandeln, nicht als Bauplan

- **Urheber:** Paul Graham, 2005, *Ideas for Startups*
- **So geht es:**
  1. Die Idee als Frage formulieren („Könnte man eine webbasierte Tabellenkalkulation machen?").
  2. Eine Teilmenge abbeißen, die in Wochen machbar ist.
  3. Von dort erweitern.
  4. Erwarten, dass das Endergebnis anders aussieht als der Start.
- **Warum es funktioniert:** Eine Behauptung provoziert Einwände (auch die eigenen). Eine Frage lädt
  zum Ausprobieren ein. Und: „most startups end up nothing like the initial idea".
- **Zitat:** „The initial idea is just a starting point-- not a blueprint, but a question." — *Ideas
  for Startups*, Oktober 2005, https://paulgraham.com/ideas.html
  `sources/essays/txt/ideas.txt`
- **Deutsch:** „Die Ausgangsidee ist nur ein Startpunkt — kein Bauplan, sondern eine Frage."
- **Automatisierbar:** **ja.** Ein Agent kann jede Idee in eine prüfbare Frage plus Teilmenge
  umschreiben. Das ist ein guter erster Origami-Schritt.

#### G9 · Der überfüllte Markt ist ein gutes Zeichen — wenn du eine These hast

- **Urheber:** Paul Graham, 2012
- **So geht es:**
  1. Einen Markt mit vielen Anbietern suchen (nicht meiden).
  2. Eine These formulieren: Was übersehen alle anderen?
  3. Die These muss präziser sein als „wir machen es besser".
  4. Am besten: Die Konkurrenz hatte nicht den Mut zu ihren eigenen Einsichten.
  5. Mit dieser These eintreten.
- **Zitat:** „You don't need to worry about entering a 'crowded market' so long as you have a thesis
  about what everyone else in it is overlooking." — *How to Get Startup Ideas*
- **Deutsch:** „Ein überfüllter Markt ist kein Problem, solange du eine These hast, was alle anderen
  darin übersehen."
- **Automatisierbar:** **teilweise.** Ein Agent kann Lücken in Bewertungen und Funktionslisten finden.
  Die These ist eine Behauptung über die Zukunft — die setzt Urteil voraus.

#### G10 · Der Wachstums-Test (die einzige harte Messung)

- **Urheber:** Paul Graham, 2012, *Startup = Growth*
- **So geht es:**
  1. Wöchentliche Wachstumsrate messen, nicht absolute Kundenzahl.
  2. 5–7 % pro Woche während der Inkubation ist gut.
  3. 10 % pro Woche ist außergewöhnlich.
  4. 1 % pro Woche heißt: du hast noch nicht verstanden, was du tust.
  5. Am besten Umsatz messen, sonst aktive Nutzer.
- **Zitat:** „A good growth rate during YC is 5-7% a week. If you can hit 10% a week you're doing
  exceptionally well. If you can only manage 1%, it's a sign you haven't yet figured out what you're
  doing." — *Startup = Growth*, September 2012, https://paulgraham.com/growth.html
  `sources/essays/txt/growth.txt`
- **Deutsch:** „Eine gute Wachstumsrate bei YC sind 5–7 % pro Woche. 10 % pro Woche ist
  außergewöhnlich. 1 % heißt: Du hast noch nicht verstanden, was du tust."
- **Automatisierbar:** **ja, vollständig.** Das ist die sauberste Kennzahl im ganzen Dossier und die
  einzige, die ein Agent ohne Interpretation erheben kann.

### Grahams Bewertungskriterien — Zusammengefasst

Graham hat keinen Score, sondern drei Filter, in dieser Reihenfolge:

1. **Existiert das Problem?** (eigenes Problem, „wer will das jetzt")
2. **Ist der Bedarf tief oder breit?** (Brunnen, nicht Fläche)
3. **Wächst es?** (5–7 % pro Woche — danach zählt nichts anderes)

Und ein Meta-Kriterium, das alle anderen relativiert: **Ob du die richtige Art Mensch bist, entscheidet
mehr als die Idee.** „if you're the right sort of person, you have the right sort of hunches"
(*How to Get Startup Ideas*).

### Was Graham nicht liefert

- **Keine Mengenmethode.** Er sagt ausdrücklich, dass Ideen-Generieren auf Kommando schlechte,
  plausible Ideen produziert.
- **Keine Nischen-Kriterien für kleine Geschäfte.** Sein Maßstab ist die große Firma; ein Geschäft
  mit 5.000 EUR/Monat wäre für ihn kein gutes Start-up (aber vielleicht ein gutes Geschäft).
- **Keine Prüfmethoden für physische Dienstleistungen.** Schlep-Blindheit erklärt, warum sie
  übersehen werden, aber nicht, wie man eine Baumstumpf-Firma testet.

---

## 5. Unkonventionelles

1. **Ideen wegwerfen** (Altucher, [0603]): Die Tagesliste wird nicht archiviert. „I make a list of
   ideas and then I usually just throw them out." Nur was das Herz entzündet, bleibt von selbst.
   Das ist das Gegenteil eines Ideen-Archivs — und ein gutes Argument gegen scouts Sammelwut.
2. **Ideen verschenken, um Geld zu verdienen** (Altucher, [0632]): „Ideas are about giving. And the
   more you give to the world, the more value you get back." Klingt esoterisch, ist aber ein
   Vertriebskanal: Wer zehn gute Ideen gratis schickt, wird gefragt, ob er es bezahlt macht.
3. **Hässliche Websites als Beweis** (Koerner, S254): Eine Einzelseite mit 80.000 Besuchern schlägt
   Design. „People do put way too big of an emphasis on design."
4. **Der Affiliate-Link als Geschäftsmodell** (Koerner, S234): Er zeigt ein Modell, für das er selbst
   Provision bekommt — und sagt es: „it's my affiliate link and I'll get a kickback". Transparent,
   aber ein Interessenkonflikt.
5. **„Ich baue das für mich — und verkaufe es dann"** (Koerner, S319): Erst intern ein Jahr benutzen,
   dann Freunden geben, dann starten. Das ist der Gegensatz zu „Marktforschung zuerst".
6. **20 Ideen, wenn 10 nicht gehen** (Altucher, [0603]): Der Trick gegen Perfektionismus ist, das
   Ziel zu verdoppeln — dann schaltet das Gehirn ab und produziert.
7. **Die 1-Sterne-Rezension als Produktbrief** (Koerner, S108): 40 % derselbe Fehler = kopierbares
   Produkt mit eingebautem Vorteil.
8. **Die eigene Unwissenheit als Vorteil** (Graham, *Schlep Blindness*): „the most valuable antidote
   to schlep blindness is probably ignorance." Wer nicht weiß, wie schwer es wird, fängt an.
9. **Spielzeug als Signal** (Graham): Was Fachleute als Spielzeug abtun, hat oft alles außer
   Wichtigkeit — und wird später wichtig.
10. **Der „Ideensex"-Test mit Fremden** (Altucher, [0632]): Zehn Buchtitel aufschreiben, mit dem
    Nachbarn kreuzen, staunen. Eine Übung, die in fünf Minuten zehn neue Ideen liefert.

---

## 6. Widersprüche und Kritik

### 6.1 Altucher widerspricht sich selbst — und löst es nur halb

| Stelle | Aussage | Jahr |
|---|---|---|
| [0110] | „Ideas are a dime a dozen. And execution is worth a million dollars." | 2011 |
| [0112] | „Execution is useless. It's a commodity." | 2011 |
| [0632] | „Ideas are a dime for 3. A dozen ideas are hard. Try it." | 2015 |
| [1027] | „People lie and say “ideas are a dime a dozen and execution is everything?” This is the biggest lie told in “business self help”." | 2017 |
| [1053] | „IDEAS are the ignition, but DOING is what drives the car to your destination." | 2017 |

Das ist kein Zufall, sondern eine Bewegung: 2011 ist die Idee billig, 2015 ist die *Menge* der Ideen
die Leistung, 2017 ist die Trennung von Idee und Ausführung ein Angriff auf die Konkurrenz. Der
Widerspruch bleibt stehen. **Auflösung (Einordnung, nicht Altucher):** Eine einzelne Idee ist
tatsächlich billig; eine tägliche Ideenpraxis mit Verkauf ist es nicht. Beide Sätze können gleichzeitig
wahr sein, weil sie von verschiedenen Dingen reden.

### 6.2 Altucher gegen Graham: Ideen auf Kommando

- Altucher: täglich zehn Ideen, jahrelang, ohne Bewertung → „idea machine".
- Graham: „if you make a conscious effort to think of startup ideas, the ideas you come up with will
  not merely be bad, but bad and plausible-sounding" (*Before the Startup*, 2014,
  `sources/essays/txt/before.txt`).

Das ist ein echter Gegensatz, kein Missverständnis. Graham fürchtet genau das, was Altucher trainiert:
plausible Ideen ohne echten Bedarf. **Auflösung:** Altuchers Übung ist eine *Fähigkeitsübung*, keine
Ideenquelle. Er sagt selbst: „The purpose is not to come up with a good idea. The purpose is to have
1000s of ideas over time." [0461]. Graham hat recht, wenn man die Tagesliste als Vorrat behandelt;
Altucher hat recht, wenn man sie als Training behandelt. Der Fehler liegt in der Mitte: eine Liste,
aus der man die Idee nimmt, statt sie wegzuwerfen.

### 6.3 Koerner gegen Graham: Kopieren gegen These

Koerner: kopiere ein bewährtes Modell in eine neue Nische (K7, K6, K15). Graham: ein überfüllter Markt
ist nur gut mit einer These darüber, was alle übersehen. Koerners White-Label-Klon hat oft keine These —
nur eine andere Zielgruppe. **Das ist kein Widerspruch in der Sache, sondern im Anspruch:** Koerner
baut 10.000-USD/Monat-Geschäfte, Graham 1-Milliarden-USD-Firmen. Für den Leser ist Koerner näher dran.

### 6.4 Koerners Interessenkonflikte

- Er verlinkt HighLevel mit Affiliate-Link und nennt das Modell „die einfachste Art, online ein
  Geschäft zu starten" (S234). Die Provision ist offengelegt, die Auswahl der Beispiele nicht neutral.
- Seine Gäste sind ausgewählt, weil sie funktioniert haben. Wer gescheitert ist, kommt nicht in den
  Podcast. Reine Survivorship-Auswahl.
- Die Zahlen sind selbst berichtet und ungeprüft („$32K in his first 2 months", „$3M/year"). Keine
  Steuerbescheide, keine Prüfung.
- Die Videos sind auf Verkauf gebaut („this one's a certified banger", S321). Das ist Unterhaltung
  mit Geschäftsinhalt, nicht Research.

### 6.5 Die „Ideenmuskel"-Behauptung ist unbelegt

Altucher behauptet Atrophie „in about ten days" [0366] und „just two weeks" [0603] — zwei
verschiedene Zahlen in zwei Jahren, ohne Quelle. Es gibt keine Studie, die Ideenproduktion als
Muskel misst. Was es gibt, ist der bekannte Effekt, dass Übung die Flüssigkeit erhöht (Divergentes
Denken); die 10-Tage-Zahl ist erfunden.

### 6.6 Grahams Ratschläge sind teils nicht prüfbar

„if you're the right sort of person, you have the right sort of hunches" ist wahr, aber nicht
handlungsleitend. Wer keine guten Eingebungen hat, erfährt nicht, was er tun soll. Das ist der
Grund, warum Altuchers Übung trotz des Widerspruchs praktisch nützlicher ist: Sie sagt, was man
morgen tun soll.

### 6.7 Was durch die Daten NICHT gedeckt ist

- Keine der drei Personen hat eine kontrollierte Studie. Alle Zahlen sind Selbstauskünfte oder
  Einzelfälle.
- Koerners „88 % Bruttomarge" (S239) ist eine Beispielrechnung aus einem Interview, keine
  Branchenstatistik.
- Die „$3 Billionen Cash" und „sechs Millionen Firmen" bei Altucher [0204] sind unbelegt.
- Grahams 5–7 %-Wachstumsregel ist eine YC-Daumenregel, keine Messung.

---

## 7. Vergleichstabelle

| | **Chris Koerner** | **James Altucher** | **Paul Graham** |
|---|---|---|---|
| **Ideenquelle** | Belege: laufende Anzeigen, Keywords, Bestseller-Ränge, Verzeichnisse, App-Store-Lücken, Bewertungen | Eigener Kopf, täglich trainiert; Kombination zweier Dinge | Eigenes Leben: Probleme, die dich stören; „was fehlt in deiner Zukunft" |
| **Menge** | Eine Idee, aber geprüft; dann kopieren | Sehr hoch: 10–20 pro Tag, 3.650 pro Jahr | Sehr niedrig: eine, jahrelang verfolgt |
| **Bewertung** | Zahlen: Startkosten, Marge, Umsatz/Woche, CAC, Abo-Quote, Burggraben | Fast keine: „You won't know. You don't. You can't. You shouldn't." + 5 Tötungsfragen | Drei Filter: Problem existiert? Bedarf tief? Wachstum? |
| **Test** | Verkaufen, bevor gebaut wird: Anzeige, Vorverkauf, erster zahlender Kunde | Erster Schritt + MVE: klein, billig, heute machbar | Erste Version für echte Nutzer; „wer will das jetzt sofort?"; dann 5–7 %/Woche |
| **Rolle von Kopieren** | Zentral. Kopieren ist die Methode, nicht der Notfall | Zentral, aber als Kombination: „I've stolen everything in this blog." [0516] | Erlaubt, aber nur mit These: „a thesis about what everyone else is overlooking" |
| **Rolle von Originalität** | Gering. Neuheit ist ein Risiko, Positionierung ist der Wert | Mittel. „A GREAT idea has to be old and new" — die Drehung ist die Originalität | Hoch, aber anders: originell ist die *Problemwahl*, nicht die Lösung |
| **Menschenbild** | Handwerker: kopieren, testen, wiederholen | Athlet: täglich trainieren, dranbleiben | Entdecker: am Rand eines Feldes leben |
| **Zeithorizont** | Wochen bis Monate | 6 Monate Training, 3–5 Jahre Vermögen | 3–5 Jahre, „give yourself time" |
| **Für 5.000 EUR/Monat geeignet?** | Ja, direkt (kleine Nischen, lokale Dienste, Abos) | Ja, aber indirekt (die Übung, nicht die Liste) | Nur teilweise (seine Beispiele sind VC-Firmen) |
| **Automatisierbar durch scout/Origami** | Hoch: alle Recherche-Schritte sind Datenarbeit | Hoch für Menge und Kombination, niedrig für Bewertung | Niedrig für die Ideenfindung, hoch für den Wachstums-Test |

**Die Kurzfassung der Tabelle:** Koerner liefert das **Verfahren**, Altucher den **Motor**, Graham den
**Kompass**. Für den Leser heißt das: scout sammelt nach Koerner (Keywords, Anzeigen, Rezensionen,
Lücken), Origami baut nach Koerner (erst verkaufen, dann bauen), und die Ideen, die übrig bleiben,
werden mit Grahams drei Fragen und Altuchers fünf Tötungsfragen geprüft.

---

## 8. Leseliste

**Chris Koerner (Video/Podcast, alles lokal):**
1. *The Most Overlooked Way to Make Money On the Internet* (S254) — die dichteste Ideenfinde-Folge
   (near me, Verzeichnisse, Reddit-Signal).
2. *The Easiest Way to Start an Online Business (SaaS)* (S234) — das Kopier-Playbook mit Ads Library
   und Wayback Machine.
3. *How I Use Web Scraping to Find Products That Sell for 20x the Price* (S108) — die einzige
   vollständige Produkt-Recherche mit Zahlen und Prüfschritten.
4. *He Makes $3M/Year From Tiny AI Tools* (S090) — Autocomplete, Wettbewerbszählung, „kill your idea".
5. *Watch This Overlooked AI Tool Build Me a Business in 23 Minutes* (S321) — Google Trends plus
   Autocomplete plus Bau in unter einer Stunde.

**James Altucher:**
6. *How to Have GREAT Ideas* [0366] — der Kerntext: Tupel, Ideensex, 3.650 Ideen.
7. *The Ultimate Guide for Becoming an Idea Machine* [0603] — die vollständige Anleitung inklusive
   Listenkatalog und „20 statt 10".
8. *FAQ On How To Become An Idea Machine* [0632] — die häufigsten Einwände, ehrlich beantwortet.
9. *The Two Steps to Make Good Ideas Happen* [0431] — die fünf Tötungsfragen.
10. *The Only Good Idea is an Unoriginal Idea* [0516] — warum Kopieren die Regel ist.

**Paul Graham:**
11. *How to Get Startup Ideas* (2012) — der längste und beste Text zum Thema.
12. *Schlep Blindness* (2012) — warum die unangenehmen Ideen die guten sind.
13. *Startup = Growth* (2012) — der einzige harte Test.
14. *Ideas for Startups* (2005) — die Idee als Frage.

---

## 9. Quellenliste

### Chris Koerner — Recherche-Ordner
`26.11.17_chris_koerner_business_ideas/`

| ID | Titel | URL | Lokal |
|---|---|---|---|
| S009 | 09 – The Koerner Office Live Stream – Unedited | https://www.youtube.com/watch?v=pXx5NMCTiAY | `work/txt/S009.txt` |
| S026 | A New AI Gold Rush Just Started. Don't Miss This One. (+4 Ideas) | https://www.youtube.com/watch?v=E1mdDql_2yI | `work/txt/S026.txt` |
| S051 | Everyone Chases Trends. Resell This Instead to Actually Make Money | https://www.youtube.com/watch?v=W5oUjuoHWhA | `work/txt/S051.txt` |
| S055 | Everything I Know About Newsletters in 24 Min | https://www.youtube.com/watch?v=C1C9QK9ak18 | `work/txt/S055.txt` |
| S058 | Find Your Passion in 20 Minutes, Not 20 Years | https://www.youtube.com/watch?v=NbAqXzS7Q44 | `work/txt/S058.txt` |
| S090 | He Makes $3M/Year From Tiny AI Tools (Here's How You Can Too) | https://www.youtube.com/watch?v=SiRlIMtZygI | `work/txt/S090.txt` |
| S097 | He Watched This Channel and Made $32K in His First 2 Months | https://www.youtube.com/watch?v=awzWbwtmOd4 | `work/txt/S097.txt` |
| S102 | How AI Makes Facebook Marketplace a Gold Mine | https://www.youtube.com/watch?v=CVlZdvDthOM | `work/txt/S102.txt` |
| S108 | How I Use Web Scraping to Find Products That Sell for 20x the Price | https://www.youtube.com/watch?v=CKRglRCeVDM | `work/txt/S108.txt` |
| S113 | How To Start a Mobile Detailing Business with $500 | https://www.youtube.com/watch?v=xGf27oVmgYE | `work/txt/S113.txt` |
| S139 | How to Start a Business? Don't Wait for Permission. | https://www.youtube.com/watch?v=sYF9lrIGDn4 | `work/txt/S139.txt` |
| S210 | Stop Guessing. Here's How to Build What People Will Actually Pay For | https://www.youtube.com/watch?v=IHy07Ny72kA | `work/txt/S210.txt` |
| S228 | The Easiest Online Business to Start in 2026 | https://www.youtube.com/watch?v=vB08-7RzgOs | `work/txt/S228.txt` |
| S234 | The Easiest Way to Start an Online Business (SaaS) | https://www.youtube.com/watch?v=HWPQPTOG6Ew | `work/txt/S234.txt` |
| S239 | The Margins on this Boring Business are Insane | https://www.youtube.com/watch?v=XwtqohRsYVQ | `work/txt/S239.txt` |
| S254 | The Most Overlooked Way to Make Money On the Internet | https://www.youtube.com/watch?v=1fTGX4sLVqA | `work/txt/S254.txt` |
| S319 | Watch Me Build an App With AI and Make a Sale in 85 Minutes | https://www.youtube.com/watch?v=UItZIyRpWSw | `work/txt/S319.txt` |
| S321 | Watch This Overlooked AI Tool Build Me a Business in 23 Minutes | https://www.youtube.com/watch?v=uQKVxCQJPoA | `work/txt/S321.txt` |

Weitere lokale Dateien derselben Recherche: `work/synthesis.json` (14 Prinzipien),
`work/report_data.json` (954 Ideen, 19 Kategorien), `work/urls.json` (350 Quellen mit Titel und URL),
`sources/*.srt` (die 350 Original-Transkripte), `bericht.html`.

### James Altucher — Recherche-Ordner
`26.11.12_james_altucher_reichtum/`

| ID | Titel | Datum | URL | Lokal |
|---|---|---|---|---|
| 0082 | How to be THE LUCKIEST GUY ON THE PLANET in 4 Easy Steps | 2011 | — | `sources/synth/claims_IDEAS.md` |
| 0110 | 10 Things You NEED to Do if You Were Hired Today | 06.04.2011 | https://archive.jamesaltucher.com/blog/10-things-you-need-to-do-if-you-were-hired-today/ | `sources/essays/0110_10-things-you-need-to-do-if-you-were-hired-today.md` |
| 0112 | The Easiest Way to Succeed as an Entrepreneur | 09.04.2011 | https://archive.jamesaltucher.com/blog/the-easiest-way-to-succeed-as-an-entrepreneur/ | `sources/essays/0112_the-easiest-way-to-succeed-as-an-entrepreneur.md` |
| 0366 | How to Have GREAT Ideas | 14.04.2012 | https://archive.jamesaltucher.com/blog/how-to-have-great-ideas/ | `sources/essays/0366_how-to-have-great-ideas.md` |
| 0431 | The Two Steps to Make Good Ideas Happen | 30.07.2012 | https://archive.jamesaltucher.com/blog/the-two-steps-to-make-good-ideas-happen/ | `sources/essays/0431_the-two-steps-to-make-good-ideas-happen.md` |
| 0461 | How To Become An Idea Machine | 11.10.2012 | https://archive.jamesaltucher.com/blog/how-to-become-an-idea-machine/ | `sources/essays/0461_how-to-become-an-idea-machine.md` |
| 0500 | I Want To Be Like Google When I Grow Up | 18.02.2013 | https://archive.jamesaltucher.com/blog/i-want-to-be-like-google-when-i-grow-up/ | `sources/essays/0500_i-want-to-be-like-google-when-i-grow-up.md` |
| 0516 | The Only Good Idea is an Unoriginal Idea | 31.03.2013 | https://archive.jamesaltucher.com/blog/the-only-good-idea-is-an-unoriginal-idea/ | `sources/essays/0516_the-only-good-idea-is-an-unoriginal-idea.md` |
| 0603 | The Ultimate Guide for Becoming an Idea Machine | 14.05.2014 | https://archive.jamesaltucher.com/blog/the-ultimate-guide-for-becoming-an-idea-machine/ | `sources/essays/0603_the-ultimate-guide-for-becoming-an-idea-machine.md` |
| 0632 | FAQ On How To Become An Idea Machine | 06.01.2015 | https://archive.jamesaltucher.com/blog/faq-on-how-to-become-an-idea-machine/ | `sources/essays/0632_faq-on-how-to-become-an-idea-machine.md` |
| 0745 | How To Make Millions With Idea Sex | 09.10.2015 | https://archive.jamesaltucher.com/blog/how-to-make-millions-with-idea-sex/ | `sources/essays/0745_how-to-make-millions-with-idea-sex.md` |
| 0961 | The Ten Most Important Aspects of Reinventing Your Life | 2016 | — | `sources/essays/0961_the-ten-most-important-aspects-of-reinventing-your-life.md` |
| 1027 | How I've Lived Off My Ideas (sort of) For 20 Years | 10.07.2017 | https://archive.jamesaltucher.com/blog/lived-off-my-ideas/ | `sources/essays/1027_how-i-ve-lived-off-my-ideas-sort-of-for-20-years.md` |
| 1235 | The 10,000-Experiment Rule | 2019 | — | `sources/essays/1235_the-10-000-experiment-rule.md` |
| 1338 | A Review of My New Book, "Skip the Line" | 31.03.2021 | https://archive.jamesaltucher.com/blog/a-review-of-my-new-book-skip-the-line/ | `sources/essays/1338_a-review-of-my-new-book-skip-the-line.md` |

Synthesen derselben Recherche: `sources/synth/claims_IDEAS.md` (95 Aussagen),
`sources/synth/out_CHOOSE_IDEAS_INCOME.md` (8 Prinzipien, Widersprüche, Top-10),
`sources/synth/MASTER.md` (12 Säulen, 3.727 Aussagen, 730 Essays),
`sources/synth/claims_BUSINESS.md`, `sources/index.tsv` (1.345 Zeilen).
Hinweis: Die 95 Aussagen in `claims_IDEAS.md` wurden gegen die Essay-Volltexte geprüft; die dort
zitierten Sätze stehen wörtlich in den jeweiligen Essays (Stichprobe: 0366, 0431, 0461, 0516, 0603,
0632, 0745, 1027, 1338 — alle bestätigt).

### Paul Graham — Recherche-Ordner
`26.11.12_paul_graham_reichtum/`

| Essay | Jahr | URL | Lokal |
|---|---|---|---|
| How to Get Startup Ideas | 2012 | https://paulgraham.com/startupideas.html | `sources/essays/txt/startupideas.txt` |
| Ideas for Startups | 2005 | https://paulgraham.com/ideas.html | `sources/essays/txt/ideas.txt` |
| Organic Startup Ideas | 2010 | https://paulgraham.com/organic.html | `sources/essays/txt/organic.txt` |
| Schlep Blindness | 2012 | https://paulgraham.com/schlep.html | `sources/essays/txt/schlep.txt` |
| Before the Startup | 2014 | https://paulgraham.com/before.html | `sources/essays/txt/before.txt` |
| Startup = Growth | 2012 | https://paulgraham.com/growth.html | `sources/essays/txt/growth.txt` |
| Startups in 13 Sentences | 2009 | https://paulgraham.com/13sentences.html | `sources/essays/txt/13sentences.txt` |
| How to Do Great Work | 2023 | https://paulgraham.com/greatwork.html | `sources/essays/txt/greatwork.txt` |
| Crazy New Ideas | 2021 | https://paulgraham.com/newideas.html | `sources/essays/txt/newideas.txt` |

Weitere lokale Dateien: `bericht.html` (Gesamtbericht), `sources/essays/index.tsv` (233 Essays mit
Titel, URL, Datum, Wortzahl), `sources/notes/` (Extraktionsnotizen).
