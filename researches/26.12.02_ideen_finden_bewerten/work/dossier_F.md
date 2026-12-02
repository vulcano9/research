# Dossier F: Sehr erfolgreiche Menschen – wie sie Ideen finden und bewerten

Stand: 02.12.2026 · Teilthema F · Quellen in `sources/F_*`

---

## 1. Kurzfassung

Erfolgreiche Menschen „erfinden“ selten im leeren Raum. Fast alle haben ein **wiederholbares Verfahren**: Sie beobachten ein Problem, prüfen, ob viele Menschen es haben und ob diese zahlen können, und testen dann klein. Die einen suchen den Fehler bei den etablierten Anbietern (Sam Parr), die anderen kopieren ein bewährtes Geschäft in einen neuen Markt (Sam Walton, Samwer-Brüder), wieder andere kombinieren Zufallswörter zu Erfindungen (Masayoshi Son) oder zerlegen ein Problem in seine physikalischen Grundlagen (Elon Musk). Ein zweiter, ebenso wichtiger Teil ist das **Bewerten**: Regret Minimization (Bezos), Fear-Setting (Ferriss), Inversion und „Circle of Competence“ (Munger, Buffett), „Hell yeah or no“ (Sivers), die Value Equation (Hormozi) und das PR/FAQ-Verfahren (Bezos) sind Filter, keine Ideenmaschinen.

Auffällig oft tauchen drei Sätze auf: **„Löse dein eigenes Problem“** (Sara Blakely, Jason Fried, Yvon Chouinard), **„Kopiere, was funktioniert, und verbessere es“** (Walton, Kroc, Samwer, Wilkinson) und **„Die Idee ist billig, die Ausführung und die Verteilung entscheiden“** (Bezos, Thiel, Naval). Das ist kein Widerspruch: Die Idee muss gut *und* testbar sein; kopieren senkt das Risiko, ein Geheimnis schafft den Gewinn.

Für ein Programm wie „scout“ heißt das: Ideenfindung lässt sich zu großen Teilen automatisieren (Probleme aus Reddit/X/App-Bewertungen sammeln, Wettbewerber-Schwächen aus Rezensionen ziehen, Traffic und Preise vergleichen). Das **Bewerten** lässt sich halb automatisieren (Nachfrage, Zahlungsbereitschaft, Wettbewerb, Kopierbarkeit als Punktzahl). Die letzte Entscheidung – „Will ich das 10 Jahre machen?“ – bleibt menschlich.

---

## 2. Methoden und Prinzipien

Zu jedem `sources/...`-Pfad steht die vollständige URL in der Quellenliste (Abschnitt 7).

### M1. Problem-First: Nachfrage vor Idee („Demand Mining“)
**Urheber:** Sam Parr (My First Million), Sara Blakely, Jason Fried · **Jahr:** 2019–2024 · **Quelle:** `sources/F_mfm_6step_ideas.md`, `sources/F_blakely_stanford.md`, `sources/F_fried_rework_quotes.md`

**So geht es:**
1. Sammle konkrete Probleme, nicht Produktideen („Rückenschmerzen beim Sitzen“, „Steuererklärung für Athleten“).
2. Zähle, wie viele Menschen dasselbe Problem haben (Communities, Suchvolumen, Rezensionen).
3. Suche die Marktführer und lies ihre Jahresberichte: Wo wachsen sie, wo sind sie schwach?
4. Lies 1- und 2-Sterne-Bewertungen der Führer: Jede Beschwerde ist eine Lücke.
5. Prüfe, ob die Zielgruppe zahlen kann und ob du sie direkt erreichen kannst.
6. Baue die kleinste Version, die genau dieses Problem löst.

**Warum es funktioniert:** Wer mit dem Problem beginnt, baut kein Produkt am Markt vorbei. Parrs Beispiel: 1-800-Flowers schreibt im Jahresbericht, Sukkulenten seien bei Millennials der am schnellsten wachsende Trend – daraus entstanden mehrere Pflanzen-Start-ups. Beleg: keine kontrollierte Studie zur Methode; aber CB Insights untersuchte 431 gescheiterte VC-Start-ups (2023–2025): 43 % scheiterten an fehlender Produkt-Markt-Passung, 29 % am Timing (`sources/F_cbinsights_fail.md`).

**Zitat (Parr):** “The first thing is demand. So I'm constantly seeking out what problems people have.” — My First Million, Ep. „My 6-Step Process to Find $1,000,000 Business Ideas“ (`sources/F_mfm_6step_ideas.md`) — *„Das Erste ist Nachfrage. Ich suche ständig nach den Problemen, die Menschen haben.“*

**Automatisierbar?** **Ja.** scout kann Probleme aus Reddit/X/HN/App-Stores clustern, Häufigkeit zählen und mit Wettbewerber-Schwächen verknüpfen. Origami kann daraus 10 Problem-Hypothesen mit Evidenz bauen.

---

### M2. Der Alt/Neu-2×2 („Idea Flux“)
**Urheber:** Shaan Puri (mit Sam Parr), nach Sam Altman · **Jahr:** 2020 · **Quelle:** `sources/F_shaan_idea_guide.md`

**So geht es:**
1. Zeichne ein 2×2: altes Problem / neues Problem × alte Lösung / neue Lösung.
2. Suche „tectonic shifts“: Technologie oder Verhalten ändert sich gerade (KI, Remote, Alterung).
3. Frage: Welches alte Problem kann jetzt zum ersten Mal gelöst werden?
4. Frage: Welches neue Problem entsteht durch den Wandel?
5. Prüfe, ob die neue Lösung 10× besser ist – nicht 10 % besser.
6. Reserviere wöchentlich eine „cool shit hour“ mit Menschen an der Front.

**Warum es funktioniert:** Der Wandel erzeugt Nachfrage, bevor der Markt sie sieht. Beleg: keine Studie bekannt; das Muster erklärt aber, warum Timing („Warum jetzt?“) in fast jedem Pitch die erste Frage ist.

**Zitat (Puri):** Zum 2×2 gibt es kein sicheres wörtliches Zitat; die Episodenbeschreibung nennt es „old and new framework“ (`sources/F_shaan_idea_guide.md`). Ein belegtes Puri-Zitat steht in seiner Personensektion: „Humans are surprisingly bad at copying successful ideas.“

**Automatisierbar?** **Teilweise.** scout kann Trends und neue Begriffe aus Social Media und Patenten erkennen; die Einordnung „echter Wandel oder Hype“ braucht Mensch und Marktdaten.

---

### M3. Nischen-Mining: vom großen Markt in die Lücke
**Urheber:** Greg Isenberg, Alex Hormozi, Dan Koe · **Jahr:** 2023–2025 · **Quelle:** `sources/F_isenberg_ideas.md`, `sources/F_hormozi_offers.md`, `sources/F_koe_one_person.md`

**So geht es:**
1. Finde ein Geschäft mit 10 Mio. $+ Umsatz pro Jahr.
2. Suche darin eine Untergruppe, die der Große nicht bedient (zu klein, zu speziell, zu unbequem).
3. Prüfe die Untergruppe in Reddit, YouTube, TikTok, Etsy, GummySearch.
4. Baue für genau diese Gruppe ein Angebot, das deren Sprache spricht.
5. Bleibe klein genug für monopolartige Stellung, groß genug für 5.000 €/Monat.
6. Erweitere erst, wenn die Nische gewonnen ist.

**Warum es funktioniert:** Kleine Märkte werden von Venture-Firmen und Konzernen ignoriert; gleichzeitig sinken die Kosten, sie zu bedienen. Beleg: keine Studie bekannt.

**Zitat (Isenberg):** “In 2024, execution is worthless. Ideas are everything.” — `sources/F_isenberg_ideas.md` — *„2024 ist Ausführung wertlos. Ideen sind alles.“* (bewusst zugespitzt; siehe Widersprüche)

**Automatisierbar?** **Ja.** scout kann Nischen aus Subreddits, Etsy-Suchen und YouTube-Kommentaren clustern und gegen große Anbieter abgleichen.

---

### M4. Kopieren, lokalisieren, verbessern
**Urheber:** Sam Walton, Ray Kroc, Samwer-Brüder, Andrew Wilkinson · **Jahr:** 1955–2024 · **Quelle:** `sources/F_walton_copy2.md`, `sources/F_kroc_wiki.md`, `sources/F_samwer_rocket.md`, `sources/F_wilkinson_tiny.md`

**So geht es:**
1. Suche ein Geschäft, das nachweislich Geld verdient (Umsatz, Filialen, Investoren).
2. Prüfe, warum es in *deinem* Markt noch nicht funktioniert (Sprache, Logistik, Regulierung, Kultur).
3. Kopiere das Modell, nicht die Marke.
4. Verbessere genau eine Sache: Preis, Service, Lieferzeit, Sortiment.
5. Teste in einer Stadt/einem Segment.
6. Skaliere erst nach dem ersten profitablen Standort.

**Warum es funktioniert:** Das Risiko „kein Markt“ ist bereits widerlegt; das Risiko liegt nur in der Umsetzung. Walton: „Most everything I've done I've copied from someone else.“ Kroc kaufte 1961 die Rechte für 2,7 Mio. $ und machte daraus 1983 8 Mrd. $ Systemumsatz. Gegenbeleg: Rocket scheiterte mit dem Airbnb-Klon, weil Marke und Community fehlten (`sources/F_samwer_rocket.md`).

**Zitat (Walton):** “Most everything I've done I've copied from someone else.” — Sam Walton, *Made in America* (1992), zitiert nach Business Insider (`sources/F_walton_copy2.md`) — *„Fast alles, was ich gemacht habe, habe ich von jemand anderem kopiert.“*

**Automatisierbar?** **Ja.** scout kann erfolgreiche Geschäftsmodelle aus anderen Ländern erkennen (App-Rankings, Filialzahlen, Finanzdaten) und mit dem eigenen Markt vergleichen.

---

### M5. Kombinatorische Erfindung (Zufallswörter-Methode)
**Urheber:** Masayoshi Son · **Jahr:** ca. 1979–1981 · **Quelle:** `sources/F_son_250_inventions.md`, `sources/F_son_aiming_high.md`

**So geht es:**
1. Schreibe 300 konkrete Nomen auf Karten („Mandarine“, „Nagel“, „Speicher“).
2. Ziehe drei Karten zufällig.
3. Erzwinge eine Verbindung: Welches Produkt entsteht aus diesen drei Dingen?
4. Bewerte jede Kombination: neu? groß? passt zu mir? wächst der Markt?
5. Reduziere auf die besten 40 Ideen.
6. Prüfe die besten 40 gegen 25 Kriterien (Leidenschaft, Einzigartigkeit, Nr. 1 in 10 Jahren, wachsende Branche …).

**Warum es funktioniert:** Zufall durchbricht Denkgewohnheiten; die Bewertung danach verhindert Unsinn. Son baute dafür sogar ein Computerprogramm an der UC Berkeley. **Wichtig:** Die oft genannte Zahl „250 Erfindungen“ ist schwach belegt. Belegt sind laut HBR-Interview 40 Geschäftsideen und 25 Erfolgskriterien; die Biografie nennt 300 Karten und ein Bewertungsraster mit 40 Elementen.

**Zitat (Son):** “For me, thinking of new businesses is like inventing new products.” — HBR-Interview mit Alan M. Webber, Jan./Feb. 1992 (`sources/F_son_250_inventions.md`) — *„Für mich ist das Denken über neue Geschäfte wie das Erfinden neuer Produkte.“*

**Automatisierbar?** **Ja, sehr gut.** Ein Programm kann Zufallskombinationen aus Wörtern, Branchen und Technologien erzeugen und automatisch gegen Kriterien scoren. Genau das, was Son per Hand und mit einem PDP-Programm tat.

---

### M6. First Principles: bis zu den Grundwahrheiten
**Urheber:** Elon Musk (populär gemacht; Idee von Aristoteles) · **Jahr:** 2012/2013 · **Quelle:** `sources/F_musk_first_principles.md`

**So geht es:**
1. Zerlege das Problem in physikalische oder ökonomische Grundgrößen (Material, Energie, Zeit, Arbeit).
2. Frage bei jedem Preis: Woraus besteht das Ding wirklich?
3. Suche den Marktpreis der Einzelteile.
4. Baue von dort neu auf, statt „so wie alle“ zu kalkulieren.
5. Prüfe jede Annahme gegen Messdaten.
6. Erst dann plane das Produkt.

**Warum es funktioniert:** Bestehende Preise enthalten Gewohnheiten und Margen, keine Wahrheit. Musks Batterie-Beispiel: Statt den Marktpreis zu akzeptieren, zerlegte er ihn in Kobalt, Nickel, Aluminium, Kohlenstoff und Polymer und fragte nach dem Börsenwert. Beleg: keine kontrollierte Studie; Einzelfall.

**Zitat (Musk):** “Boil things down to their fundamental truths and reason up from there, as opposed to reasoning by analogy.” — TED 2013, zitiert nach CNBC (`sources/F_musk_first_principles.md`) — *„Koche die Dinge auf ihre Grundwahrheiten herunter und schließe von dort nach oben, statt per Analogie zu denken.“*

**Automatisierbar?** **Teilweise.** Ein Agent kann Kostenstrukturen und Materialpreise vergleichen; die physikalische Urteilsfähigkeit bleibt beim Menschen.

---

### M7. Working Backwards: PR/FAQ und Regret Minimization
**Urheber:** Jeff Bezos / Amazon · **Jahr:** 2004–2018 · **Quelle:** `sources/F_bezos_ideas_cheap.md`, `sources/F_bezos_day1_2016.md`, `sources/F_bloom_frameworks.md`

**So geht es:**
1. Schreibe eine fiktive Pressemitteilung: Was ist das Produkt, für wen, welches Problem, warum jetzt?
2. Schreibe eine FAQ: Preis, Größe, Risiken, Alternativen.
3. Verteile das Dokument vor dem Bau; es muss ohne dich verständlich sein.
4. Streiche jede Idee, die keine klare, große Kundengruppe und einen echten Vorteil zeigt.
5. Baue erst, wenn die Fragen beantwortet sind.
6. Bei Lebensentscheidungen: Frage „Werde ich es mit 80 bereuen, es nicht versucht zu haben?“

**Warum es funktioniert:** Es zwingt zur Konkretion, bevor Geld verbrannt wird. Bezos: „Ideen sind billig; ich hatte heute Morgen zehn unter der Dusche.“ Das PR/FAQ ist ein Filter, kein Ideengenerator. Beleg: keine Studie; Amazon-Praxis.

**Zitat (Bezos):** “Stop pitching me on ideas. Ideas are cheap. I had ten of them in the shower this morning!” — Bill Carr, Working Backwards (`sources/F_bezos_ideas_cheap.md`) — *„Hör auf, mir Ideen zu verkaufen. Ideen sind billig. Ich hatte heute Morgen zehn unter der Dusche.“*

**Automatisierbar?** **Ja.** Origami kann PR/FAQ aus einer Problem-Hypothese erzeugen; scout kann TAM, Wettbewerber und Zahlungsbereitschaft dazuliefern. Die Entscheidung bleibt beim Menschen.

---

### M8. Connecting the Dots: Erfahrungen verbinden
**Urheber:** Steve Jobs · **Jahr:** 1996/2005 · **Quelle:** `sources/F_jobs_wired_1996.md`, `sources/F_jobs_stanford_rev.md`

**So geht es:**
1. Sammle bewusst unterschiedliche Erfahrungen (Handwerk, Kunst, Technik, Vertrieb).
2. Frage bei jedem neuen Produkt: Welche zwei alten Dinge lassen sich verbinden?
3. Suche nach dem „offensichtlichen“ Zusammenhang, den andere übersehen.
4. Vertraue zunächst dem Bauch; prüfe später mit Nutzern.
5. Halte die Verbindung einfach genug, dass ein Satz sie erklärt.

**Warum es funktioniert:** Kreativität ist Rekombination vorhandener Erfahrungen. Jobs' Calligraphy-Kurs wurde später zur Typografie des Mac. Beleg: Einzelfall, keine Studie.

**Zitat (Jobs):** “Creativity is just connecting things.” — Wired, 1. Feb. 1996 (`sources/F_jobs_wired_1996.md`) — *„Kreativität ist einfach das Verbinden von Dingen.“*

**Automatisierbar?** **Teilweise.** Ein Agent kann Konzepte aus verschiedenen Branchen kombinieren und Analogien vorschlagen; echte Erfahrung fehlt ihm.

---

### M9. Inversion, Latticework und Circle of Competence
**Urheber:** Charlie Munger, Warren Buffett · **Jahr:** 1994–2005 · **Quelle:** `sources/F_munger_worldly_wisdom.md`, `sources/F_buffett_circle.md`, `sources/F_munger_inversion.md`

**So geht es:**
1. Frage nicht „Wie wird das ein Erfolg?“, sondern „Wie würde das sicher scheitern?“.
2. Sammle Denkmodelle aus vielen Fächern (Physik, Biologie, Psychologie, Ökonomie).
3. Prüfe eine Idee gegen mehrere Modelle, nicht gegen eines.
4. Bestimme deinen „Circle of Competence“: Was verstehst du wirklich?
5. Lehne alles außerhalb des Kreises ab – auch wenn es verlockend ist.
6. Suche den Fehler, den du am wenigsten sehen willst.

**Warum es funktioniert:** Es vermeidet teure Fehler; Vermeiden ist einfacher als Vorhersagen. Buffett: „Wenn du nicht sicher bist, ob eine Firma in deinem Kreis liegt, liegt sie nicht darin.“ Beleg: keine Studie; langfristige Rendite von Berkshire als Einzelfall.

**Zitat (Munger):** “If the facts don't hang together on a latticework of theory, you don't have them in a usable form.” — „A Lesson on Elementary Worldly Wisdom“, USC 1994 (`sources/F_munger_worldly_wisdom.md`) — *„Wenn die Fakten nicht an einem Gitterwerk von Theorie hängen, hast du sie nicht in brauchbarer Form.“*

**Automatisierbar?** **Teilweise.** Ein Agent kann Checklisten und Gegenargumente liefern; die ehrliche Selbsteinschätzung „verstehe ich das wirklich?“ bleibt menschlich.

---

### M10. Ideen-Meritokratie: Ideen nach Glaubwürdigkeit gewichten
**Urheber:** Ray Dalio · **Jahr:** 2017 · **Quelle:** `sources/F_dalio_believability.md`

**So geht es:**
1. Sammle unabhängige Meinungen, nicht nur Zustimmung.
2. Bewerte jede Person nach ihrer Trefferquote in diesem Feld („believability“).
3. Lass die Glaubwürdigen ihre Argumente austauschen, nicht ihre Titel.
4. Entscheide gewichtet, nicht per Mehrheit und nicht per Chef.
5. Schreibe die Entscheidung und die Gründe auf.
6. Prüfe später, ob die Prognose stimmte.

**Warum es funktioniert:** Es trennt Idee und Status. Dalio nennt es das beste Entscheidungssystem, das er kennt. Beleg: keine unabhängige Studie; Bridgewater als Einzelfall.

**Zitat (Dalio):** “A believability-weighted idea meritocracy is the best system for making effective decisions.” — Principles (`sources/F_dalio_believability.md`) — *„Eine glaubwürdigkeitsgewichtete Ideen-Meritokratie ist das beste System für wirksame Entscheidungen.“*

**Automatisierbar?** **Ja.** Ein Agent kann Quellen, Trefferquoten und Argumente gewichten. Aber Vorsicht: Glaubwürdigkeit kann man auch falsch messen.

---

### M11. Monopol und Geheimnis
**Urheber:** Peter Thiel · **Jahr:** 2014 · **Quelle:** `sources/F_thiel_competition.md`

**So geht es:**
1. Frage: „Welche wichtige Wahrheit glauben nur wenige Menschen?“
2. Suche einen kleinen Markt, den du dominieren kannst.
3. Prüfe, ob dein Produkt 10× besser ist – nicht 10 % besser.
4. Baue einen Burggraben: Netzwerkeffekt, Skaleneffekt, Marke, Technologie.
5. Starte klein und monopolisiere, dann expandiere.
6. Meide Märkte mit vollkommenem Wettbewerb.

**Warum es funktioniert:** In vollkommenem Wettbewerb verschwinden die Gewinne; nur Monopole finanzieren Zukunft. Beleg: ökonomische Theorie; Google als Beispiel mit 68 % Suchmarktanteil 2014.

**Zitat (Thiel):** “Every business is successful exactly to the extent that it does something others cannot.” — „Competition Is for Losers“, WSJ 2014 (`sources/F_thiel_competition.md`) — *„Jedes Geschäft ist genau in dem Maß erfolgreich, in dem es etwas tut, das andere nicht können.“*

**Automatisierbar?** **Teilweise.** scout kann Wettbewerbsdichte und Differenzierung messen; ein echtes Geheimnis findet kein Crawler.

---

### M12. 1.000 wahre Fans
**Urheber:** Kevin Kelly · **Jahr:** 2008 · **Quelle:** `sources/F_kelly_1000_true_fans.md`

**So geht es:**
1. Definiere „wahren Fan“: kauft fast alles, zahlt direkt, kommt wieder.
2. Sorge für direkten Kontakt (E-Mail, Community, eigene Seite) – keine Plattform dazwischen.
3. Verdiene im Schnitt 100 $ pro Fan und Jahr.
4. 1.000 × 100 $ = 100.000 $ pro Jahr.
5. Füge pro Tag einen Fan hinzu; in wenigen Jahren bist du am Ziel.
6. Behandle bestehende Fans besser, als neue zu jagen.

**Warum es funktioniert:** Die Rechnung ist robuster als „eine Million Follower“. Godin sagt dasselbe mit „otaku“: eine kleine, besessene Gruppe reicht. Beleg: Modellrechnung, keine Studie.

**Zitat (Kelly):** “To be a successful creator you don't need millions… you need only thousands of true fans.” — `sources/F_kelly_1000_true_fans.md` — *„Um als Creator erfolgreich zu sein, brauchst du keine Millionen … nur Tausende wahre Fans.“*

**Automatisierbar?** **Teilweise.** scout kann Nischen-Communities finden; Beziehungen aufbauen muss der Mensch.

---

### M13. Value Equation und „Grand Slam Offer“
**Urheber:** Alex Hormozi · **Jahr:** 2021 · **Quelle:** `sources/F_hormozi_offers.md`, `sources/F_hormozi_caa.md`

**So geht es:**
1. Wähle einen Markt mit großem Schmerz, Kaufkraft, guter Erreichbarkeit und Wachstum.
2. Formuliere das Traumergebnis in der Sprache des Kunden.
3. Erhöhe die gefühlte Erfolgswahrscheinlichkeit (Garantie, Beweise, Referenzen).
4. Verkürze die Zeit bis zum Ergebnis.
5. Senke den Aufwand für den Kunden.
6. Paketiere alles zu einem Angebot, das „dumm“ wäre abzulehnen.

**Formel:** Wert = (Traumergebnis × Erfolgswahrscheinlichkeit) / (Zeit bis Ergebnis × Aufwand).

**Warum es funktioniert:** Kunden kaufen kein Produkt, sondern ein besseres Leben mit weniger Risiko. Beleg: keine Studie; Hormozis Portfolio 250 Mio. $+ Jahresumsatz und 46,2 Mio. $ Exit als Einzelfall.

**Zitat (Hormozi):** “Starving Crowd (market) > Offer Strength > Persuasion Skills.” — *$100M Offers* (2021) (`sources/F_hormozi_offers.md`) — *„Hungrige Menge (Markt) > Stärke des Angebots > Überzeugungskraft.“*

**Automatisierbar?** **Ja.** Ein Agent kann Angebote nach der Formel scoren und Varianten erzeugen; echte Garantien und Lieferung bleiben menschlich.

---

### M14. Oversubscribed: Nachfrage vor Kapazität
**Urheber:** Daniel Priestley · **Jahr:** 2015 · **Quelle:** `sources/F_priestley_summary.md`, `sources/F_priestley_oversubscribed.md`

**So geht es:**
1. Bestimme deine Kapazität (wie viele Kunden kannst du wirklich bedienen?).
2. Wähle die vier Treiber: Innovation, Beziehung, Bequemlichkeit oder Preis.
3. Baue eine Kampagne mit Startdatum und klarer Frist.
4. Veröffentliche erst, wenn die Nachfrage die Plätze übersteigt.
5. Liefere außergewöhnlich gut.
6. Feiere, lerne, erhöhe den Preis und wiederhole.

**Warum es funktioniert:** Knappheit erzeugt Dringlichkeit und Preis macht; Übernachfrage ist ein Qualitätsbeweis. Beleg: keine Studie.

**Zitat (Priestley):** “Demand and supply set the price.” — *Oversubscribed* (`sources/F_priestley_summary.md`) — *„Nachfrage und Angebot bestimmen den Preis.“*

**Automatisierbar?** **Teilweise.** Ein Agent kann Wartelisten, Kampagnen und Kapazität verwalten; die Knappheit muss echt bleiben.

---

### M15. Kaufen statt gründen
**Urheber:** Codie Sanchez, Andrew Wilkinson, Warren Buffett · **Jahr:** 2006–2024 · **Quelle:** `sources/F_sanchez_summary.md`, `sources/F_wilkinson_tiny.md`, `sources/F_sanchez_book.md`

**So geht es:**
1. Suche langweilige, profitable Firmen (Sanitär, Reinigung, Elektrik, Bau).
2. Finde motivierte Verkäufer (Alter, Krankheit, Nachfolge, Finanznot).
3. Baue zuerst eine Beziehung, dann ein Angebot.
4. Prüfe Zahlen, Kundenkonzentration, Verträge und Personal.
5. Finanziere möglichst aus dem Cashflow (Verkäuferdarlehen, Earn-out).
6. Behalte das Team; tausche nur, was wirklich kaputt ist.

**Warum es funktioniert:** Der Markt, der Kunde und der Cashflow existieren schon; das Risiko ist kleiner als bei einer Neugründung. Sanchez' Firma: 9-stellig, 30+ Beteiligungen. Wilkinson: Tiny kauft Firmen mit mind. 1 Mio. $ Jahresgewinn und hält sie dauerhaft.

**Zitat (Sanchez):** Kein sicheres wörtliches Zitat gefunden; die Buchseite beschreibt den Kern: „acquire cash-flowing businesses that are winning right now“ (`sources/F_sanchez_book.md`).

**Automatisierbar?** **Teilweise.** scout kann Insolvenzen, Nachfolgebörsen und Firmendaten durchsuchen; Verhandlung und Menschenführung nicht.

---

### M16. Ein-Personen-Business und „productize yourself“
**Urheber:** Naval Ravikant, Dan Koe, Justin Welsh, Sahil Bloom · **Jahr:** 2018–2026 · **Quelle:** `sources/F_naval_how_to_get_rich.md`, `sources/F_koe_one_person.md`, `sources/F_welsh_side_business.md`, `sources/F_bloom_about.md`

**So geht es:**
1. Finde spezifisches Wissen, das nur du so hast (Erfahrung + Leidenschaft).
2. Dokumentiere, wie du ein Problem für dich gelöst hast.
3. Baue eine öffentliche Lerngeschichte (Newsletter, Video, Posts).
4. Verpacke die Lösung in ein kleines Produkt (Kurs, Vorlage, Beratung).
5. Nutze Code und Medien als Hebel – sie skalieren ohne Mitarbeiter.
6. Verkaufe an die eigene Community, nicht an kalte Werbung.

**Warum es funktioniert:** Medien und Code haben Grenzkosten nahe null; eine Person kann heute Marketing, Vertrieb und Produkt sein. Belege: Welsh 10 Mio. $ Gesamtumsatz, Koe 5 Mio. $ Umsatz 2024 bei 98 % Marge, Bloom 800.000+ Abonnenten. Das sind Einzelfälle, keine Stichprobe.

**Zitat (Naval):** “Wealth is assets that earn while you sleep.” — „How to Get Rich“ (`sources/F_naval_how_to_get_rich.md`) — *„Vermögen sind Werte, die verdienen, während du schläfst.“*

**Automatisierbar?** **Ja.** Genau hier passen scout und Origami: Probleme finden, Inhalte erzeugen, Produkte bauen. Die Glaubwürdigkeit der Person bleibt der Engpass.

---

### M17. Fear-Setting: die Angst zu Ende denken
**Urheber:** Tim Ferriss · **Jahr:** 2017 (populär), Buch 2007 · **Quelle:** `sources/F_ferriss_fear.md`

**So geht es:**
1. Schreibe „Was wäre, wenn ich …“.
2. Spalte drei Spalten: definieren, verhindern, reparieren.
3. Definiere die schlimmsten Folgen so konkret wie möglich („Firma pleite“ → „so what?“).
4. Schreibe Maßnahmen, die die Wahrscheinlichkeit senken.
5. Schreibe, wie du den Schaden reparierst, wenn es schiefgeht.
6. Vergleiche den erwarteten Schaden mit dem erwarteten Gewinn.

**Warum es funktioniert:** Die Angst ist meist vager als die Realität; konkrete Reparaturpläne machen Entscheidungen leichter. Beleg: keine Studie; Ferriss' Einzelfall.

**Zitat (Ferriss):** “This will generally take at least a half hour and it will be the best time perhaps you've ever spent.” — CNBC, 14. Feb. 2019 (`sources/F_ferriss_fear.md`) — *„Das dauert mindestens eine halbe Stunde und ist vielleicht die beste Zeit, die du je investiert hast.“*

**Automatisierbar?** **Teilweise.** Ein Agent kann Szenarien und Reparaturpläne strukturieren; die emotionale Bewertung bleibt menschlich.

---

## 3. Personen

Hinweis: „Erfolg“ nennt eine belegte Zahl, wo sie öffentlich ist (Vermögen, Umsatz, Exit, Firmenwert). Wo keine belastbare Zahl existiert, steht die belegte Rolle und Firmengröße. Alle Zahlen sind gerundet und mit Quelle versehen.

### A. Podcaster, Creator und Autoren

#### 1. Sam Parr
**Erfolg:** The Hustle wurde 2021 von HubSpot übernommen; Axios nannte eine Bewertung von rund **27 Mio. $**, der Newsletter hatte **1,5 Mio. Abonnenten** (`sources/F_parr_hustle.md`). Co-Host von *My First Million*.
**Methode:** Sechs Hooks: Nachfrage → Anzahl der Betroffenen → Marktführer → deren Schwächen → funktionierende Geschäftsmodelle → ungelöste Probleme. Er liest Jahresberichte und sucht die eine Zeile über einen wachsenden Trend; dann prüft er Traffic (SimilarWeb) und harte Zahlen (Companies House).
**Veröffentlichungen:** *My First Million* (Podcast, seit 2019); „My 6-Step Process to Find $1,000,000 Business Ideas“ (Ep. 479, `sources/F_mfm_6step_ideas.md`); Ideation Bootcamp (Kurs).
**Zitat:** “I'm constantly seeking out what problems people have.” — Ep. 479 (`sources/F_mfm_6step_ideas.md`) — *„Ich suche ständig nach den Problemen, die Menschen haben.“*

#### 2. Shaan Puri
**Erfolg:** Verkaufte Bebo (2013 für 1 Mio. $ gekauft) 2019 an Twitch/Amazon für **bis zu 25 Mio. $** (`sources/F_puri_bebo.md`). Co-Host von *My First Million*.
**Methode:** „Old and new“-2×2: alte/neue Probleme gegen alte/neue Lösungen. Dazu „idea flux“: wöchentliche „cool shit hour“ mit Menschen an der Technikfront; „tectonic shifts“ als Ausgangspunkt. Ideen werden billig getestet, nicht monatelang modelliert. In „Shamelessly Cloning“ beschreibt er den zweiten Weg: ein bewährtes Geschäft kopieren und mit eigener Note in einen neuen Markt bringen.
**Veröffentlichungen:** *My First Million*; „The Guide on Generating Startup Ideas“ (Ep. 80, `sources/F_shaan_idea_guide.md`); Essay „Shamelessly Cloning“ (`sources/F_shaan_cloning.md`).
**Zitat:** “Humans are surprisingly bad at copying successful ideas.” — „Shamelessly Cloning“ (`sources/F_shaan_cloning.md`) — *„Menschen sind überraschend schlecht darin, erfolgreiche Ideen zu kopieren.“*

#### 3. Greg Isenberg
**Erfolg:** Gründer von Late Checkout (Studio/Produktbeteiligungen); Newsletter mit **147.135+ Abonnenten**, nach eigener Zählung **2.122+ kostenlose Ideen seit 2020** (`sources/F_isenberg_ideas.md`).
**Methode:** Vier Ideenarten: Verteilung, Nische, Start-up, Kreativität. Er sucht Nischen in YouTube/TikTok/Reddit (GummySearch), kopiert die Distributionsstrategie eines wachsenden Start-ups in einen unbekannten Markt und führt eine „swipe file“ mit Ideen. „Find a $10M+/year business, pick off a smaller niche.“
**Veröffentlichungen:** Newsletter „Greg’s letter“; Blog „Why Ideas Matter More Than Ever“ (2024, `sources/F_isenberg_ideas.md`); Podcast *Startup Ideas Podcast*; Ideabrowser.
**Zitat:** “In 2024, execution is worthless. Ideas are everything.” — `sources/F_isenberg_ideas.md` — *„2024 ist Ausführung wertlos. Ideen sind alles.“*

#### 4. Codie Sanchez
**Erfolg:** Contrarian Thinking, **9-stellige Holding**, **30+ Portfoliounternehmen**, laut eigener Seite **14.000+ Unternehmer** geschult (`sources/F_sanchez_book.md`).
**Methode:** „Boring businesses“ kaufen: Reinigung, Sanitär, Elektrik, Bau. Motivierte Verkäufer finden (Alter, Krankheit, Nachfolge), Beziehung vor Angebot, Verkäuferdarlehen, Team behalten, Cashflow reinvestieren. Erst nach dem Kauf optimieren, nicht vorher. Ihre erste Firma war ein Waschsalon für unter 100.000 $, der im ersten Jahr 60.000 $ Gewinn machte (`sources/F_sanchez_cnbc.md`).
**Veröffentlichungen:** *Main Street Millionaire* (2024, NYT-Bestseller); *Own or Be Owned* (2026); Newsletter/Podcast *Contrarian Thinking*.
**Zitat:** “It's never that somebody doesn't have enough money to buy a business, it's that they don't know enough about doing deals.” — CNBC Select (`sources/F_sanchez_cnbc.md`) — *„Es liegt nie daran, dass jemand nicht genug Geld hat, um eine Firma zu kaufen; es liegt daran, dass er zu wenig über Deals weiß.“*

#### 5. Alex Hormozi
**Erfolg:** Gym Launch/Prestige Labs 2021 für **46,2 Mio. $** verkauft; Acquisition.com-Portfolio macht **250 Mio. $+ Jahresumsatz**; *$100M Money Models* verkaufte sich laut CAA **2,9 Mio. Mal an einem Tag** (`sources/F_hormozi_caa.md`).
**Methode:** Markt zuerst: großer Schmerz, Kaufkraft, leichte Erreichbarkeit, Wachstum. Dann die Value Equation: Traumergebnis × Erfolgswahrscheinlichkeit / (Zeit × Aufwand). Nische so eng, dass man „der Typ für genau dieses Problem“ ist. Angebot so gut, dass „Nein“ dumm wirkt.
**Veröffentlichungen:** *$100M Offers* (2021), *$100M Leads* (2022), *$100M Money Models* (2025); Podcast *The Game*.
**Zitat:** “Starving Crowd (market) > Offer Strength > Persuasion Skills.” — *$100M Offers* (`sources/F_hormozi_offers.md`) — *„Hungrige Menge (Markt) > Angebotsstärke > Überzeugungskraft.“*

#### 6. Noah Kagan
**Erfolg:** Hat nach eigener Angabe **8 Firmen mit je 1 Mio. $+ Wert** gebaut (AppSumo, Sumo, KingSumo, SendFox, TidyCal u. a.), die meisten an einem Wochenende (`sources/F_kagan_mdw.md`).
**Methode:** „Million Dollar Weekend“: (1) Starte heute, nicht nach dem Kurs. (2) Löse ein Problem, das du selbst hast. (3) Verkaufe, bevor du baust. (4) Sprich mit 10 Kunden. (5) Setze einen 48-Stunden-Test. (6) Wiederhole wöchentlich.
**Veröffentlichungen:** *Million Dollar Weekend* (2024, `sources/F_kagan_mdw.md`); YouTube/Podcast *Noah Kagan Presents*.
**Zitat:** “I've built 8 businesses each worth +$1 million… most were started in a single weekend.” — `sources/F_kagan_mdw.md` — *„Ich habe 8 Firmen mit je über 1 Mio. $ aufgebaut … die meisten an einem einzigen Wochenende.“*

#### 7. Tim Ferriss
**Erfolg:** *The 4-Hour Workweek* (2007) verkaufte sich **rund 2,1 Mio. Mal**, stand vier Jahre auf der NYT-Liste, 40 Sprachen (`sources/F_ferriss_4hww.md`). Angel-Investor und Berater; bekannt für systematisches Selbstexperimentieren.
**Methode:** „Muse“: ein kleines, automatisiertes Produkt, das Zeit und Ort frei macht. Testen mit kleinen Budgets, „fear-setting“ statt Zielträumerei, 80/20-Regel: 20 % der Kunden bringen 80 % des Umsatzes. Produkt muss erklärbar, lieferbar und skalierbar sein.
**Veröffentlichungen:** *The 4-Hour Workweek* (2007), *Tools of Titans* (2016), *Tribe of Mentors* (2017); Podcast *The Tim Ferriss Show*.
**Zitat:** “This will generally take at least a half hour and it will be the best time perhaps you've ever spent.” — CNBC 2019 (`sources/F_ferriss_fear.md`) — *„Das dauert mindestens eine halbe Stunde und ist vielleicht die beste Zeit, die du je investiert hast.“*

#### 8. Derek Sivers
**Erfolg:** CD Baby 2008 für **22 Mio. $** verkauft und den Erlös (nach Steuern) gespendet (`sources/F_sivers_cdbaby.md`).
**Methode:** „Hell yeah or no“: Wenn ein Projekt kein begeistertes „Hell yeah!“ auslöst, sag nein. Das schützt Zeit und Energie für die wenigen Dinge, die zählen. Dazu: klein anfangen, direkt verkaufen, Kunden wie Menschen behandeln.
**Veröffentlichungen:** *Anything You Want* (2011), *Hell Yeah or No* (2020), *How to Live* (2021); Essay „No ‘yes.’ Either ‘HELL YEAH!’ or ‘no.’“ (`sources/F_sivers_hell_yeah.md`).
**Zitat:** “If you're not saying ‘HELL YEAH!’ about something, say no.” — `sources/F_sivers_hell_yeah.md` — *„Wenn du zu etwas nicht ‚HELL YEAH!‘ sagst, sag nein.“*

#### 9. Seth Godin
**Erfolg:** **21 Bestseller**, in **40 Sprachen**; Yoyodyne 1998 an Yahoo! verkauft; Marketing Hall of Fame 2018 (`sources/F_godin_bio.md`).
**Methode:** „Purple Cow“: In einem Markt voller unsichtbarer Durchschnittsprodukte muss das Produkt „remarkable“ sein – wert, darüber zu reden. Finde eine kleine Gruppe von Besessenen („otaku“), sprich ihre Sprache, baue für sie, nicht für „alle“. Ideen verbreiten sich wie Viren: Patient zero, Ansteckung, Kontext.
**Veröffentlichungen:** *Purple Cow* (2003), *Tribes* (2008), *Linchpin* (2010), *This Is Strategy* (2024); TED-Talk „How to get your ideas to spread“.
**Zitat:** “In a world where we have too many choices and too little time, the obvious thing to do is just ignore stuff.” — NPR TED Radio Hour (`sources/F_godin_npr.md`) — *„In einer Welt mit zu vielen Wahlmöglichkeiten und zu wenig Zeit ist das Naheliegende: einfach ignorieren.“*

#### 10. Kevin Kelly
**Erfolg:** Mitgründer von *Wired* (1993); Autor von *Out of Control* (1994); sein Essay „1,000 True Fans“ (2008) ist einer der meistzitierten Texte der Creator Economy (`sources/F_kelly_1000_true_fans.md`).
**Methode:** Statt Masse: 1.000 wahre Fans × 100 $ Gewinn = **100.000 $ pro Jahr**. Direkter Kontakt, kein Zwischenhändler. Täglich einen Fan gewinnen. Bestehende Fans besser bedienen als neue jagen.
**Veröffentlichungen:** *Out of Control* (1994), *New Rules for the New Economy* (1998), *Excellent Advice for Living* (2023); Essay „1,000 True Fans“ (`sources/F_kelly_1000_true_fans.md`).
**Zitat:** “You need only thousands of true fans.” — `sources/F_kelly_1000_true_fans.md` — *„Du brauchst nur Tausende wahre Fans.“*

#### 11. Naval Ravikant
**Erfolg:** Mitgründer von AngelList; Frühinvestor in Uber, Twitter, Postmates und Yammer (`sources/F_wikipedia_summaries.md`).
**Methode:** „How to Get Rich“: Vermögen = Assets, die schlafen, während du arbeitest. Spezifisches Wissen, das niemand kopieren kann; Verantwortung übernehmen; Hebel durch Code und Medien; „productize yourself“. Langfristig spielen mit geduldigem Kapital.
**Veröffentlichungen:** Tweetstorm „How to Get Rich (without getting lucky)“ (2018), Podcast-Serie (`sources/F_naval_how_to_get_rich.md`), *The Almanack of Naval Ravikant* (2020, von Eric Jorgenson).
**Zitat:** “Wealth is assets that earn while you sleep.” — `sources/F_naval_how_to_get_rich.md` — *„Vermögen sind Werte, die verdienen, während du schläfst.“*

#### 12. Daniel Priestley
**Erfolg:** Baute nach eigener Angabe **Multi-Millionen-Dollar-Unternehmen** in Australien, Großbritannien und Singapur; Gründer von Dent Global (`sources/F_priestley_oversubscribed.md`).
**Methode:** „Oversubscribed“: Kapazität zuerst festlegen, dann eine Kampagne mit Starttermin, dann erst veröffentlichen, wenn die Nachfrage größer als das Angebot ist. Vier Treiber: Innovation, Beziehung, Bequemlichkeit, Preis. Fünf Phasen: Planung, Aufbau, Veröffentlichung, Lieferung, Feiern/Innovieren.
**Veröffentlichungen:** *Oversubscribed* (2015), *24 Assets* (2017), *Entrepreneur Revolution* (2013).
**Zitat:** “Demand and supply set the price.” — *Oversubscribed* (`sources/F_priestley_summary.md`) — *„Nachfrage und Angebot bestimmen den Preis.“*

#### 13. Sahil Bloom
**Erfolg:** Newsletter mit **über 800.000 Abonnenten** (`sources/F_bloom_about.md`); Investor (SRB Ventures); Buch *The 5 Types of Wealth* (2025).
**Methode:** „Framework Handbook“: 20 Denkrahmen, u. a. Regret Minimization, First Principles, Inversion. Wöchentlich ein Framework lernen, anwenden, darüber schreiben. Öffentlich lernen erzeugt Vertrauen und Publikum.
**Veröffentlichungen:** *The Framework Handbook* (`sources/F_bloom_frameworks.md`), *The 5 Types of Wealth* (2025), Newsletter.
**Zitat:** “Frameworks are compasses—they provide clarity by creating structure…” — `sources/F_bloom_frameworks.md` — *„Frameworks sind Kompasse – sie schaffen Klarheit durch Struktur.“*

#### 14. Justin Welsh
**Erfolg:** Solo-Business mit **10 Mio. $ Gesamtumsatz** in 5 Jahren und 9 Monaten (`sources/F_welsh_10m.md`).
**Methode:** Zwei einfache Modelle: Dienstleistung und Online-Kurs. Ideenfindung mit zwei Fragen: „Wofür bitten mich Familie und Freunde oft um Hilfe, das ich gern tue?“ und „Wofür kommen Kollegen zu mir?“ Dann: Inhalt täglich, Newsletter, Landingpage, Verkauf. Aufmerksamkeit → Vertrauen → Kauf.
**Veröffentlichungen:** Newsletter/ Essays (`sources/F_welsh_side_business.md`), Kurs „The LinkedIn Operating System“.
**Zitat:** “What is something my family and friends ask me for help with often, that I enjoy doing?” — `sources/F_welsh_side_business.md` — *„Wofür bitten mich Familie und Freunde oft um Hilfe, das ich gern tue?“*

#### 15. Dan Koe
**Erfolg:** Ein-Personen-Business mit **5 Mio. $ Umsatz 2024** und 98 % Marge; 2 Mio. Instagram- und 1,44 Mio. YouTube-Follower (`sources/F_koe_revenue.md`).
**Methode:** Löse dein eigenes Problem, dokumentiere den Weg, verpacke die Lösung in kleine Produkte. „Your brand is you, your content are little pieces of your mind, and your products are processes that solved a problem in your life.“ Newsletter, YouTube und X als Verteilungsmaschine; kein Team.
**Veröffentlichungen:** *The Art of Focus* (2024); Newsletter *The Koe Letter*; Essay „How I’d Build a One-Person Business“ (`sources/F_koe_one_person.md`).
**Zitat:** “Your products are processes that solved a problem in your life and led to something better.” — `sources/F_koe_one_person.md` — *„Deine Produkte sind Prozesse, die ein Problem in deinem Leben gelöst und zu etwas Besserem geführt haben.“*

---

### B. Gründer und Investoren

#### 16. Jeff Bezos
**Erfolg:** Gründer von Amazon; Vermögen laut Wikipedia/Forbes 2026 rund **284 Mrd. $** (`sources/F_wikipedia_summaries.md`).
**Methode:** „Working backwards“: erst Pressemitteilung und FAQ, dann bauen. „Day 1“: Kundenbesessenheit, Skepsis gegen Prozess-Proxys, schnelle Entscheidungen, „disagree and commit“. Regret Minimization: Welche Entscheidung bereust du mit 80?
**Veröffentlichungen:** Aktionärsbriefe 1997–2020, besonders 2016 (`sources/F_bezos_day1_2016.md`); *Invent and Wander* (2020); PR/FAQ via *Working Backwards* (2021, Bryar/Carr).
**Zitat:** “Day 2 is stasis. Followed by irrelevance… And that is why it is always Day 1.” — Aktionärsbrief 2016 (`sources/F_bezos_day1_2016.md`) — *„Tag 2 ist Stillstand. Gefolgt von Bedeutungslosigkeit … Darum ist es immer Tag 1.“*

#### 17. Elon Musk
**Erfolg:** CEO und größter Aktionär von Tesla und SpaceX; laut Forbes November 2026 **849,7 Mrd. $** (`sources/F_wikipedia_summaries.md`).
**Methode:** First Principles: Problem in Grundwahrheiten zerlegen, Materialkosten prüfen, von dort neu aufbauen. „Reason by analogy“ vermeiden. Schnelle Iteration, Fabrik als Produkt, senkrechte Integration.
**Veröffentlichungen:** Interviews 2012 (Kevin Rose), TED 2013, USC-Rede 2014; Biografie *Elon Musk* (Ashlee Vance, 2015; Walter Isaacson, 2023).
**Zitat:** “Boil things down to their fundamental truths and reason up from there…” — TED 2013 via CNBC (`sources/F_musk_first_principles.md`) — *„Koche die Dinge auf ihre Grundwahrheiten herunter und schließe von dort nach oben.“*

#### 18. Steve Jobs
**Erfolg:** Mitgründer von Apple (1976); kaufte Pixar 1986 für **60 Mio. $** (`sources/F_jobs_wired_1996.md`); Apple wurde unter seiner Rückkehr zum wertvollsten Unternehmen der Welt.
**Methode:** „Connecting the dots“: unterschiedliche Erfahrungen sammeln und verbinden. Nicht Marktforschung, sondern zeigen, was Menschen noch nicht wissen, dass sie es wollen. Einfachheit: so wenig wie möglich. „Stay hungry, stay foolish.“
**Veröffentlichungen:** Stanford-Rede 2005 (`sources/F_jobs_stanford_rev.md`), Wired-Interview 1996 (`sources/F_jobs_wired_1996.md`), Biografie von Walter Isaacson (2011).
**Zitat:** “You can't connect the dots looking forward; you can only connect them looking backwards.” — Stanford 2005 (`sources/F_jobs_stanford_rev.md`) — *„Du kannst die Punkte nicht vorwärts verbinden; du kannst sie nur rückwärts verbinden.“*

#### 19. Warren Buffett
**Erfolg:** CEO von Berkshire Hathaway; Vermögen laut Forbes 2026 **157,5 Mrd. $** (`sources/F_wikipedia_summaries2.md`).
**Methode:** „Circle of Competence“: nur in Geschäfte investieren, die man wirklich versteht. „Margin of Safety“: mit Puffer kaufen. Langfristig halten, nicht handeln. Inversion: Fehler vermeiden ist wichtiger als Genie.
**Veröffentlichungen:** Jährliche Aktionärsbriefe seit 1965; *The Essays of Warren Buffett* (Lawrence Cunningham, 1997).
**Zitat:** “Know which ones you do understand and when you're operating within what I call your circle of competence.” — Berkshire-Jahresversammlung 1999, via CNBC (`sources/F_buffett_circle.md`) — *„Wisse, welche du verstehst und wann du in deinem Kreis der Kompetenz arbeitest.“*

#### 20. Charlie Munger
**Erfolg:** Vize-Chairman von Berkshire Hathaway 1978–2023; Buffett nannte ihn den „Architekten“ der modernen Berkshire-Philosophie (`sources/F_wikipedia_summaries.md`).
**Methode:** „Latticework of mental models“: Modelle aus vielen Fächern sammeln und übereinanderlegen. Inversion: „Wie würde ich das sicher scheitern lassen?“ Erst listen, dann urteilen. Wenige große Entscheidungen, keine ständigen.
**Veröffentlichungen:** „A Lesson on Elementary Worldly Wisdom“ (USC, 1994, `sources/F_munger_worldly_wisdom.md`); *Poor Charlie’s Almanack* (2005).
**Zitat:** “If the facts don't hang together on a latticework of theory, you don't have them in a usable form.” — USC 1994 (`sources/F_munger_worldly_wisdom.md`) — *„Wenn die Fakten nicht an einem Gitterwerk von Theorie hängen, hast du sie nicht in brauchbarer Form.“*

#### 21. Ray Dalio
**Erfolg:** Gründer von Bridgewater Associates, einem der größten Hedgefonds der Welt; 2024 verwaltete er laut Reuters rund **92 Mrd. $** (`https://www.reuters.com/business/finance/hedge-fund-bridgewaters-assets-down-921-billion-2024-2025-03-31/`, nicht lokal gespeichert).
**Methode:** Radikale Wahrheit und radikale Transparenz. Ideen-Meritokratie: Meinungen nach Glaubwürdigkeit gewichten, nicht nach Rang. Fehler als Lernschleife: „Pain + Reflection = Progress“. Prinzipien aufschreiben und testen.
**Veröffentlichungen:** *Principles* (2017), *Principles for Dealing with the Changing World Order* (2021); YouTube-Serie „Principles“.
**Zitat:** “A believability-weighted idea meritocracy is the best system for making effective decisions.” — `sources/F_dalio_believability.md` — *„Eine glaubwürdigkeitsgewichtete Ideen-Meritokratie ist das beste System für wirksame Entscheidungen.“*

#### 22. Peter Thiel
**Erfolg:** Mitgründer von PayPal und Palantir, Gründer von Founders Fund, erster externer Investor in Facebook; Vermögen 2026 laut Forbes **37,7 Mrd. $** (`sources/F_wikipedia_summaries.md`).
**Methode:** „Zero to One“: echte Innovation schafft etwas Neues, nicht Kopie. Frage nach dem Geheimnis: „Welche wichtige Wahrheit glauben nur wenige?“ Kleiner Markt, den du dominieren kannst, dann expandieren. 10× besser, nicht 10 %.
**Veröffentlichungen:** *Zero to One* (2014, mit Blake Masters); „Competition Is for Losers“ (WSJ, 2014, `sources/F_thiel_competition.md`).
**Zitat:** “Every business is successful exactly to the extent that it does something others cannot.” — WSJ 2014 (`sources/F_thiel_competition.md`) — *„Jedes Geschäft ist genau in dem Maß erfolgreich, in dem es etwas tut, das andere nicht können.“*

#### 23. Reid Hoffman
**Erfolg:** Mitgründer von LinkedIn; Microsoft kaufte LinkedIn 2016 für **26,2 Mrd. $** (`sources/F_hoffman_linkedin.md`).
**Methode:** „If you're not embarrassed by the first version, you've launched too late.“ Schnell launchen, echte Nutzer lernen, iterieren. „Blitzscaling“: in gewonnenen Märkten schneller skalieren als alle anderen. Netzwerkeffekte zuerst.
**Veröffentlichungen:** *The Start-Up of You* (2012), *Blitzscaling* (2018), *Impromptu* (2023); Podcast *Masters of Scale* (seit 2017).
**Zitat:** “If you're not embarrassed by the first version of your product, you've launched too late.” — via Mint (`sources/F_hoffman_embarrassed.md`) — *„Wenn dir die erste Version deines Produkts nicht peinlich ist, hast du zu spät gestartet.“*

#### 24. Brian Chesky (Airbnb)
**Erfolg:** Mitgründer und CEO von Airbnb; Vermögen laut Forbes **9,2 Mrd. $**, rund 10 % Anteil (`sources/F_wikipedia_summaries2.md`).
**Methode:** „Do things that don't scale“: selbst zu Kunden gehen, Wohnungen fotografieren, Cereal-Boxen als Marketing. Problem zuerst: Menschen brauchten billige Schlafplätze bei Konferenzen. Dann extrem guter Service und Vertrauen. Später „11-star experience“ als Denkrahmen.
**Veröffentlichungen:** *Masters of Scale*-Folge (`sources/F_chesky_cereal_wired.md` beschreibt die Cereal-Story); zahlreiche Interviews.
**Zitat:** “It was like doing giant origami on my kitchen table.” — Chesky über die Cereal-Boxen, Wired 2017 (`sources/F_chesky_cereal_wired.md`) — *„Es war wie riesiges Origami auf meinem Küchentisch.“*

#### 25. Sara Blakely (Spanx)
**Erfolg:** Gründete Spanx 2000 mit **5.000 $** Ersparnissen, ohne externe Investoren; 2021 bewertete Blackstone Spanx mit **1,2 Mrd. $** (`sources/F_blakely_spanx.md`); bis dahin 100 % Eigentum (`sources/F_blakely_stanford.md`).
**Methode:** Eigenes Problem: Strumpfhosen waren unbequem. Sie schnitt die Füße ab, testete bei sich, dann bei Freundinnen. Kein Businessplan, sondern Verkauf: Sie rief Kaufhäuser an, bis einer ja sagte. „I pay attention to things that haven't evolved and why.“
**Veröffentlichungen:** Stanford-GSB-Interview (`sources/F_blakely_stanford.md`); *Masters of Scale*-Folge „How to find your big idea“.
**Zitat:** “I pay attention to things that haven't evolved and why. I ask myself questions all day, every day.” — Stanford GSB (`sources/F_blakely_stanford.md`) — *„Ich achte auf Dinge, die sich nicht weiterentwickelt haben, und frage warum. Ich stelle mir den ganzen Tag Fragen.“*

#### 26. James Dyson
**Erfolg:** Baute den beutellosen Staubsauger nach **5.127 Prototypen**; Familie laut Sunday Times Rich List 2023 **25 Mrd. £** (`sources/F_dyson_wiki.md`).
**Methode:** Problem zerlegen, Prototyp bauen, scheitern, messen, wiederholen. Nicht aufhören, bis die Physik stimmt. Lizenz an Hersteller scheiterte → eigene Fabrik. Design als Differenzierung.
**Veröffentlichungen:** *Against the Odds* (1997); Fast-Company-Interview 2007 (`sources/F_dyson_wiki.md`).
**Zitat:** “I made about 5,127 prototypes of my vacuum before I got it right. There were 5,126 failures. But I learned from each one.” — Fast Company 2007, via Wikipedia (`sources/F_dyson_wiki.md`) — *„Ich habe etwa 5.127 Prototypen gebaut, bevor es klappte. 5.126 Fehlschläge. Aber ich lernte aus jedem.“*

#### 27. Yvon Chouinard (Patagonia)
**Erfolg:** Gründete Patagonia 1973; übertrug 2022 das Unternehmen an eine Stiftung und einen Treuhandfonds – **98 %** an die Holdfast Collective, jährlich rund **100 Mio. $** Dividende für den Umweltschutz (`sources/F_chouinard_earth.md`).
**Methode:** „Build the best product, cause no unnecessary harm, use business to inspire and implement solutions to the environmental crisis.“ Produkt zuerst: reparierbar, langlebig, funktional. Eigenes Problem (Klettern) als Ausgangspunkt. Langsam wachsen, nicht börsengetrieben.
**Veröffentlichungen:** *Let My People Go Surfing* (2005/2016); Patagonia-Pressemitteilung 2022 (`sources/F_chouinard_earth.md`).
**Zitat:** “We're making Earth our only shareholder. I am dead serious about saving this planet.” — Patagonia, 14. Sept. 2022 (`sources/F_chouinard_earth.md`) — *„Wir machen die Erde zu unserem einzigen Aktionär. Es ist mir ernst mit der Rettung dieses Planeten.“*

#### 28. Sam Walton (Walmart)
**Erfolg:** Gründete Walmart 1962; 2014/15 **11.000+ Filialen**, **486 Mrd. $** Umsatz (`sources/F_walton_copy2.md`).
**Methode:** „Copy and improve“: Konkurrenten besuchen, Preise und Displays notieren, Best Practices übernehmen. „Most everything I've done I've copied from someone else.“ Dezentralisierung, kleine Filialen, Lagerhaltung, jeden Cent sparen.
**Veröffentlichungen:** *Made in America* (1992, mit John Huey).
**Zitat:** “Most everything I've done I've copied from someone else.” — *Made in America*, via Business Insider (`sources/F_walton_copy2.md`) — *„Fast alles, was ich gemacht habe, habe ich von jemand anderem kopiert.“*

#### 29. Ray Kroc (McDonald's)
**Erfolg:** Kaufte 1961 die Rechte an McDonald's für **2,7 Mio. $**; 1983 **7.500 Filialen**, **8 Mrd. $** Systemumsatz (`sources/F_kroc_wiki.md`).
**Methode:** Ein bewährtes System kopieren und skalieren, nicht selbst erfinden. Standardisierung: „Quality, Service, Cleanliness and Value“. Ein Standort pro Franchise, damit Kontrolle bleibt. Lieferanten als Partner („three-legged stool“).
**Veröffentlichungen:** *Grinding It Out* (1977); McDonald's-Geschichte (`sources/F_kroc_story.md`).
**Zitat:** “If I had a brick for every time I've repeated the phrase Quality, Service, Cleanliness and Value…” — McDonald's History (`sources/F_kroc_story.md`) — *„Wenn ich für jedes Mal, das ich ‚Qualität, Service, Sauberkeit und Wert‘ gesagt habe, einen Ziegel hätte …“*

#### 30. Richard Branson
**Erfolg:** Virgin Group, **400+ Unternehmen** in Musik, Luftfahrt, Bahn, Telekom, Raumfahrt (`sources/F_branson_ted.md`).
**Methode:** „Screw it, let's do it“: Wenn eine Gelegenheit gut klingt, sag ja und lerne es unterwegs. Kleine Einheiten, starke Marke, Mitarbeiter wie Unternehmer behandeln. Ideen aus Meetings sofort nachverfolgen.
**Veröffentlichungen:** *Losing My Virginity* (1998), *Screw It, Let's Do It* (2006), *Screw Business as Usual* (2011); TED-Interview (`sources/F_branson_ted.md`).
**Zitat:** “My approach is just to screw it. Let's do it and let's give it a try.” — TED (`sources/F_branson_ted.md`) — *„Mein Ansatz ist: Scheiß drauf. Machen wir es und probieren es aus.“*

#### 31. Masayoshi Son (SoftBank)
**Erfolg:** Verkaufte mit 20 Jahren eine Erfindung an Sharp für **1 Mio. $**; gründete 1981 SoftBank (`sources/F_son_250_inventions.md`).
**Methode:** Erfinden durch Kombination: 300 Nomen-Karten, drei ziehen, Produkt daraus erzwingen. Dann bewerten: 40 Geschäftsideen gegen 25 Kriterien (Leidenschaft für 10 Jahre, Einzigartigkeit, Nr. 1 in 10 Jahren, wachsende Branche). Matrix mit Punkten, beste wählen.
**Veröffentlichungen:** HBR-Interview 1992 (`sources/F_son_250_inventions.md`); Biografie *Aiming High* (Atsuo Inoue, 2012) (`sources/F_son_aiming_high.md`).
**Zitat:** “For me, thinking of new businesses is like inventing new products.” — HBR 1992 (`sources/F_son_250_inventions.md`) — *„Für mich ist das Denken über neue Geschäfte wie das Erfinden neuer Produkte.“*

#### 32. Andrew Wilkinson (Tiny)
**Erfolg:** Mitgründer von Tiny (2006), seit 2023 an der TSX; hält u. a. Letterboxd, AeroPress, Serato, Dribbble; kauft Firmen mit mind. **1 Mio. $ Jahresgewinn** (`sources/F_wilkinson_tiny.md`).
**Methode:** „Buy and hold“ nach Berkshire-Vorbild: profitable Internet-Firmen kaufen, Gründer behalten, nicht hebeln, nicht weiterverkaufen. Ideen entstehen aus einem „meticulous database of ideas“ und aus der Beobachtung, welche einfachen Geschäfte seit Jahrzehnten Geld verdienen.
**Veröffentlichungen:** *Never Enough* (2024, `sources/F_wilkinson_excerpt.md`); Tiny-Website (`sources/F_wilkinson_tiny.md`).
**Zitat:** “I kept a meticulous database of ideas.” — *Never Enough* (`sources/F_wilkinson_excerpt.md`) — *„Ich führte eine akribische Datenbank mit Ideen.“*

#### 33. Jason Fried & David Heinemeier Hansson (Basecamp)
**Erfolg:** Gründeten 37signals 1999 und Basecamp 2004; das Unternehmen ist bis heute unabhängig, profitabel und ohne Venture-Kapital; *Rework* wurde ein Bestseller (`sources/F_fried_rework_quotes.md`).
**Methode:** „Scratch your own itch“: Baue, was du selbst brauchst. Klein bleiben, profitabel sein, keine Investoren. „Build half a product, not a half-assed product.“ Konkurrenten können das „Du“ im Produkt nicht kopieren.
**Veröffentlichungen:** *Getting Real* (2006), *Rework* (2010), *Remote* (2013), *It Doesn't Have to Be Crazy at Work* (2018).
**Zitat:** “The easiest, most straightforward way to create a great product or service is to make something you want to use.” — *Rework*, S. 34 (`sources/F_fried_rework_quotes.md`) — *„Der einfachste Weg zu einem großartigen Produkt ist, etwas zu bauen, das du selbst nutzen willst.“*

---

### C. DACH

#### 34. Marc, Oliver und Alexander Samwer (Rocket Internet)
**Erfolg:** Rocket Internet (2007) mit **über 3 Mrd. $** Marktkapitalisierung (zeitweise über 6 Mrd. $), **30.000+** Mitarbeiter in Portfoliounternehmen; CityDeal 2010 nach **5 Monaten** für **170 Mio. $** an Groupon verkauft (`sources/F_samwer_rocket.md`).
**Methode:** Bewährte US-Modelle kopieren, in neue Märkte bringen, aggressiv skalieren, an den Originalkäufer verkaufen. Bewertung: „Kann das Modell mit Kapital und Ausführung gewonnen werden?“ Community- und markengetriebene Modelle (Airbnb) funktionierten nicht.
**Veröffentlichungen:** Kaum eigene Texte; Interviews (TechCrunch 2015, VentureBeat); Analysen in *The Hustle* (`sources/F_samwer_rocket.md`).
**Zitat:** Ein ehemaliger Rocket-CEO: “The picking process… was not sophisticated. The barrier to entry was capital and execution.” — The Hustle (`sources/F_samwer_rocket.md`) — *„Der Auswahlprozess … war nicht raffiniert. Die Hürde waren Kapital und Ausführung.“* (kein Zitat von Oliver Samwer selbst)

#### 35. Frank Thelen
**Erfolg:** Machte laut eigener Darstellung mit **24 Jahren** den ersten Million; gründete Freigeist Capital (2017) und den 10xDNA-Fonds; bekannt aus *Die Höhle der Löwen* (`sources/F_thelen_10xdna.md`).
**Methode:** Investitionsentscheidung: zuerst Gründer + Produkt, dann „unfairer Vorteil“, Finanzplanung ganz zuletzt. Technologien mit exponentiellem Wandel (KI, Robotik, Quanten, Synthetik) suchen. Keine privaten Schulden.
**Veröffentlichungen:** *10xDNA – Das Mindset der Zukunft* (2020); Keynotes.
**Zitat:** “I look at the founders in combination with their product. I have to see why the founders have an unfair advantage with their product. Financial planning comes at the very end.” — `sources/F_thelen_10xdna.md` — *„Ich schaue auf die Gründer zusammen mit ihrem Produkt. Ich muss sehen, warum die Gründer mit ihrem Produkt einen unfairen Vorteil haben. Die Finanzplanung kommt ganz am Ende.“*

#### 36. Hermann Simon
**Erfolg:** Prägte den Begriff „Hidden Champions“; Deutschland hat laut seinem Portal **etwa 1.600** solcher Weltmarktführer, rund die Hälfte aller globalen (`sources/F_simon_hidden_champions.md`).
**Methode:** Nische suchen, in der man Weltmarktführer werden kann – oft B2B, oft ländlich, oft unspektakulär. Kriterien: Nr. 1–3 weltweit oder Nr. 1 in Europa, 10 Mio.–5 Mrd. € Umsatz, mind. 50 Mitarbeiter. Tiefe statt Breite, Kundennahe, Internationalisierung.
**Veröffentlichungen:** *Hidden Champions* (1990/1996, mehrere Auflagen), *Manage Like a Spartan* (2021).
**Zitat:** “Hidden Champions sind die heimlichen Helden unserer Wirtschaft.” — hidden-champions.de (`sources/F_simon_hidden_champions.md`) — *„Hidden Champions sind die heimlichen Helden unserer Wirtschaft.“*

#### 37. Reinhold Würth
**Erfolg:** Übernahm 1954 mit 19 Jahren einen **Zwei-Mann-Betrieb**; die Würth-Gruppe machte 2020 **14,4 Mrd. €** Umsatz, Forbes schätzte das Familienvermögen 2024 auf **27,5 Mrd. $** (`sources/F_wuerth_wiki.md`, `sources/F_wuerth_news.md`).
**Methode:** Tiefe Kundenbeziehung statt anonymer Katalog: Außendienst, persönliche Beratung, Sortiment für Handwerker. Langsam wachsen, generationenlang halten, Gewinne reinvestieren. „Wir wollen Kunden begeistern, nicht nur zufriedenstellen.“
**Veröffentlichungen:** *Erfolgsgeheimnis Führungskultur* (2009); Unternehmensgeschichte; Zitate (`sources/F_wuerth_zitate.md`).
**Zitat:** “Satisfying our customers is not enough. We want to inspire them.” — Würth-CV (`https://wuerth.de/web/media/downloads/pdf/business_school/cv/CV_Reinhold_Wuerth.pdf`, PDF nicht lokal gespeichert) — *„Kunden zufriedenzustellen reicht nicht. Wir wollen sie begeistern.“*

---

## 4. Unkonventionelles

- **Zufallswörter als Ideenmaschine (Son):** 300 Karten, drei ziehen, kombinieren – und das Ganze mit einem selbst geschriebenen Computerprogramm bewerten. Das ist Ideenfindung als Algorithmus, Jahrzehnte vor „Ideengeneratoren“.
- **Cereal-Boxen als Finanzierung (Chesky):** Airbnb verkaufte 1.000 Obama-O’s/Cap’n McCain’s für 40 $, obwohl die Box 4 $ kostete. Das rettete die Firma und überzeugte Y Combinator: „You guys are like cockroaches.“
- **Der Verkauf als Beweis (Kroc, Walton, Samwer):** Nicht die Erfindung, sondern das Kopieren und Skalieren eines bewährten Systems machte sie reich.
- **Unternehmen verschenken (Chouinard):** 98 % an eine Stiftung, 100 Mio. $ Dividende pro Jahr für den Planeten – Eigentum als Hebel für eine Mission.
- **10 Jahre warten (Son):** Eine Idee muss so gut sein, dass man sie mindestens zehn Jahre liebt. Das ist das Gegenteil von „schnell testen“.
- **„Sag ja, lerne es später“ (Branson):** Erst zusagen, dann crash-lernen. Funktioniert nur mit starker Marke und Mut.
- **5.126 Fehlschläge (Dyson):** Nicht „Fail fast“, sondern „fail often, learn each time“ über 15 Jahre.
- **Kaufen statt gründen (Sanchez, Wilkinson):** Der schnellste Weg zum Unternehmer ist oft ein Kaufvertrag, nicht eine Gründung.
- **„Ideen sind billig“ (Bezos) vs. „Ideen sind alles“ (Isenberg):** Beide extrem, beide teilweise richtig – die Wahrheit liegt in der Verbindung von Idee, Verteilung und Ausführung.

---

## 5. Widersprüche, Mythen und Kritik

### 5.0 Gemeinsame Muster (Tabelle)

Gezählt werden die 37 Personen dieses Dossiers; Mehrfachnennungen sind möglich. „Automatisierbar“ bezieht sich auf ein Programm wie scout/Origami.

| Muster | Personen (Zahl) | Wer | Automatisierbar? |
|---|---|---|---|
| **Problem zuerst, nicht Produkt** | 10 | Parr, Blakely, Fried, Chouinard, Kagan, Welsh, Koe, Godin, Sanchez, Puri | **Ja** – Probleme aus Reddit/X/App-Stores clustern |
| **Nische / kleiner Markt** | 7 | Isenberg, Hormozi, Koe, Simon, Kelly, Godin, Thiel | **Ja** – Subreddits, Etsy, Nischen-Suchbegriffe |
| **Kopieren und verbessern** | 5 | Walton, Kroc, Samwer, Wilkinson, Puri | **Ja** – erfolgreiche Modelle aus anderen Ländern finden |
| **Verteilung / Publikum zuerst** | 8 | Isenberg, Naval, Koe, Welsh, Bloom, Godin, Kelly, Parr | **Teilweise** – Kanäle und Reichweite messen, Beziehungen nicht |
| **Klein und billig testen** | 7 | Kagan, Ferriss, Hoffman, Bezos, Sivers, Priestley, Sanchez | **Ja** – Testkosten, Wartelisten, Vorverkauf |
| **Erst zahlen lassen, dann bauen** | 4 | Kagan, Priestley, Hoffman, Ferriss | **Teilweise** – Vorverkauf automatisierbar, Vertrauen nicht |
| **First Principles / Denkmodelle** | 5 | Musk, Munger, Buffett, Dalio, Bloom | **Teilweise** – Checklisten und Gegenargumente |
| **Inversion / Fehler vermeiden** | 5 | Munger, Buffett, Dalio, Ferriss, Bezos | **Teilweise** – „Wie scheitert das?“ als Pflichtfrage |
| **Kaufen statt gründen** | 3 | Sanchez, Wilkinson, Buffett | **Teilweise** – Firmendatenbanken durchsuchen |
| **Lange halten / 10 Jahre denken** | 6 | Buffett, Munger, Wilkinson, Chouinard, Son, Bezos | **Nein** – braucht menschliche Überzeugung |
| **Mission / Sinn als Filter** | 3 | Chouinard, Godin, Simon | **Nein** |
| **Kombinieren / Analogien** | 2 | Jobs, Son | **Ja** – Wörter und Branchen kombinieren |
| **Knappheit / Oversubscribed** | 2 | Priestley, Godin | **Teilweise** – Wartelisten und Kapazität |
| **Regret Minimization** | 3 | Bezos, Ferriss, Bloom | **Teilweise** – Fragenkatalog |

**Wo sie sich widersprechen:**

| Streitfrage | Position A | Position B | Auflösung |
|---|---|---|---|
| Ist die Idee wertlos? | Bezos: „Ideen sind billig“; Thiel: Ausführung und Monopol zählen | Isenberg: „Ausführung ist wertlos, Ideen sind alles“ | Idee × Verteilung × Ausführung; der schwächste Faktor entscheidet |
| Kopieren oder Geheimnis? | Walton, Kroc, Samwer: kopieren und skalieren | Thiel: nur ein Monopol schafft dauerhaften Gewinn | Kopieren als Einstieg, Differenzierung als Ziel |
| Nische oder großer Markt? | Isenberg, Simon: klein und tief | Hormozi: großer Markt mit großem Schmerz | Nische gewinnen, dann expandieren |
| Leidenschaft oder Problem? | Jobs: „love what you do“ | Blakely, Fried: eigenes Problem | Leidenschaft für das Problem, nicht für die Lösung |
| Klein bleiben oder schnell skalieren? | Fried, Chouinard: klein, profitabel, unabhängig | Hoffman, Branson, Samwer: blitzscaling, sagen wir ja | Risiko und Kapital bestimmen die Antwort |
| Selbst bauen oder kaufen? | Kagan, Blakely: selbst gründen | Sanchez, Wilkinson, Buffett: kaufen | Kaufen, wenn Cashflow und Team schon da sind |
| Sofort testen oder 10 Jahre lieben? | Kagan, Hoffman: diese Woche starten | Son: mindestens 10 Jahre lieben | Erst billig testen, dann langfristig binden |

### 5.1 „Ideen sind wertlos“ vs. „die Idee ist alles“
Bezos sagt, Ideen seien billig, er habe zehn unter der Dusche. Isenberg sagt 2024, Ausführung sei wertlos, Ideen seien alles. Beide überspitzen. Die Forschung zu Start-up-Fehlschlägen zeigt: fehlende Produkt-Markt-Passung ist der Top-Grund (CB Insights 2026: 43 % von 431 untersuchten Start-ups). Das spricht dafür, dass die **Idee** (bzw. das Problem) sehr wohl zählt. Gleichzeitig scheitern gute Ideen an Distribution und Ausführung. Bessere Formel: **Idee × Verteilung × Ausführung**, wobei der schwächste Faktor das Ergebnis bestimmt.

### 5.2 Kopieren vs. Geheimnis/Monopol
Walton, Kroc und die Samwer-Brüder sagen: Kopiere, was funktioniert. Thiel sagt: Nur ein Monopol schafft dauerhaften Gewinn; Kopieren führt in vollkommenen Wettbewerb. Der Widerspruch löst sich zeitlich: **Kopieren ist der Einstieg, Differenzierung ist das Ziel.** Walton kopierte, baute aber Logistik und Größenvorteile, die niemand kopieren konnte. Rocket kopierte und scheiterte dort, wo Marke und Community zählten.

### 5.3 Nische vs. großer Markt
Hormozi predigt einen großen Markt mit großem Schmerz; Isenberg predigt die kleine Nische. Auch hier: Die Nische ist der Einstieg, der große Markt die Ausdehnung. Wer zu früh zu klein bleibt, hat keinen Wachstumspfad; wer zu früh zu groß anfängt, verliert gegen Spezialisten.

### 5.4 „Follow your passion“
Jobs sagt „love what you do“ – aber erst nach dem Finden. Blakely, Fried und Chouinard fanden die Idee über ein **Problem**, nicht über Leidenschaft. Leidenschaft hilft durchzuhalten, sie ersetzt aber keine Nachfrage. Die praktische Regel: Leidenschaft für das Problem, nicht für die Lösung.

### 5.5 Der „Ford faster horse“-Mythos
Der Satz „Wenn ich die Leute gefragt hätte, was sie wollen, hätten sie schnellere Pferde gesagt“ wird Henry Ford zugeschrieben. Quote Investigator fand **keinen Beleg** dafür (`sources/F_qi_ford_horse.md`). Der Satz ist trotzdem beliebt, weil er Kundenforschung abwertet. Besser: Kunden wissen oft nicht die Lösung, aber sie kennen ihr Problem – danach muss man fragen.

### 5.6 Der Edison-Mythos
„Genie ist 1 % Inspiration und 99 % Transpiration“ ist Edison zuzuschreiben, aber er verwendete auch 2 %/98 % (`sources/F_qi_edison.md`). Die Zahl ist kein Naturgesetz, sondern eine Anekdote. Für Ideenarbeit heißt das: Inspiration ist selten der Engpass, Durchhalten schon.

### 5.7 Survivorship Bias
Dyson, Jobs, Bezos und Musk werden als Beweis für „nie aufgeben“ erzählt. Wir sehen aber nur die Überlebenden. Tausende haben mit derselben Methode aufgegeben oder sind gescheitert. Die Methoden in diesem Dossier sind **keine Garantie**, sondern Wahrscheinlichkeitsverbesserungen.

### 5.8 „Overnight Success“
Die Erzählungen unterschlagen jahrelange Vorarbeit: Airbnb vor den Cereal-Boxen, Dyson vor dem 5.127. Prototyp, Son vor den 40 Ideen. Wer die Geschichte hört, unterschätzt die Zeit und überschätzt den Geistesblitz.

### 5.9 Was die Forschung stützt – und was nicht
- **Gestützt:** Produkt-Markt-Passung ist entscheidend (CB Insights 2026: 43 % der 431 gescheiterten Start-ups).
- **Gestützt:** Kleine Märkte können für kleine Teams profitabler sein als große (Hidden Champions, 1.000 True Fans als Modell).
- **Nicht gestützt:** Die meisten konkreten „10×“- oder „100 Mio.“-Behauptungen sind Einzelfälle, keine Stichproben. Es gibt keine Studie, die zeigt, dass eine bestimmte Ideenmethode systematisch mehr Erfolg bringt.

### 5.10 Zitatprüfung
- **Jobs, „Creativity is just connecting things“:** wörtlich im Wired-Original vom 1.2.1996 (`sources/F_jobs_wired_1996.md`), nicht nur in Zitatensammlungen.
- **Jobs, „connect the dots“:** wörtlich in der Stanford-Rede 2005 (`sources/F_jobs_stanford_rev.md`).
- **Musk, First Principles:** CNBC zitiert TED 2013 und das Kevin-Rose-Interview 2012 (`sources/F_musk_first_principles.md`); die Formulierung ist dort belegt, nicht nur als Kurzzitat.
- **Ford, „schnellere Pferde“:** Quote Investigator fand keinen Beleg (`sources/F_qi_ford_horse.md`) – im Dossier als Mythos markiert.
- **Edison, „1 % Inspiration“:** Quote Investigator hält die 1-zu-99-Version für Edison belegbar, weist aber auf 2-zu-98-Varianten hin (`sources/F_qi_edison.md`).
- **Hoffman, „embarrassed“:** Beleg über Mint/Zitat aus *Masters of Scale* (`sources/F_hoffman_embarrassed.md`); Hoffman selbst grenzt die Aussage ein.
- **Son, „250 Erfindungen“:** Die Zahl ist schwach belegt; belegt sind 40 Geschäftsideen, 25 Kriterien und 300 Karten (`sources/F_son_250_inventions.md`, `sources/F_son_aiming_high.md`). Im Dossier wird deshalb mit den belegten Zahlen gearbeitet.

---

## 6. Leseliste

1. **Sam Walton, *Made in America* (1992)** – wie Kopieren, Sparsamkeit und Kundennähe einen Weltkonzern bauen.
2. **Peter Thiel, *Zero to One* (2014)** – das Gegenprogramm zum Kopieren: Geheimnis, Monopol, 10×.
3. **Alex Hormozi, *$100M Offers* (2021)** – die beste praktische Anleitung, ein Angebot zu bewerten und zu verbessern.
4. **Daniel Priestley, *Oversubscribed* (2015)** – Nachfrage vor Kapazität; ideal für Dienstleister und kleine Produkte.
5. **Jason Fried & DHH, *Rework* (2010)** – klein, profitabel, „scratch your own itch“; schnell zu lesen.
6. **Kevin Kelly, „1,000 True Fans“ (2008)** – die Rechnung, die das Publikum statt die Masse stellt.
7. **Charlie Munger, „A Lesson on Elementary Worldly Wisdom“ (1994)** – Denkmodelle und Inversion; die beste kurze Rede über Urteilsvermögen.
8. **Jeff Bezos, Aktionärsbrief 2016** – „Day 1“ und Entscheidungsgeschwindigkeit; kostenlos online.
9. **Tim Ferriss, *The 4-Hour Workweek* (2007)** – die „Muse“ und Fear-Setting; heute noch der beste Einstieg in Ortsunabhängigkeit.
10. **Derek Sivers, *Anything You Want* (2011)** – 40 Lektionen über ein Geschäft, das dem Kunden dient, nicht dem Ego.

---

## 7. Quellenliste

Alle lokal gespeicherten Seiten liegen unter `sources/`.

| # | Titel | URL | Lokaler Pfad |
|---|---|---|---|
| 1 | Kevin Kelly, 1,000 True Fans | https://kk.org/thetechnium/1000-true-fans/ | `sources/F_kelly_1000_true_fans.md` |
| 2 | Naval, How to Get Rich | https://nav.al/rich | `sources/F_naval_how_to_get_rich.md` |
| 3 | Derek Sivers, Hell Yeah or No | https://sive.rs/hellyeah | `sources/F_sivers_hell_yeah.md` |
| 4 | Bezos, 2016 Letter to Shareholders | https://www.aboutamazon.com/news/company-news/2016-letter-to-shareholders | `sources/F_bezos_day1_2016.md` |
| 5 | Jobs, Stanford Commencement 2005 | https://news.stanford.edu/2005/06/14/jobs-061505/ | `sources/F_jobs_stanford_rev.md` |
| 6 | Jobs, Wired 1996 | https://www.wired.com/1996/02/jobs-2/ | `sources/F_jobs_wired_1996.md` |
| 7 | Munger, A Lesson on Elementary Worldly Wisdom | https://fs.blog/great-talks/a-lesson-on-worldly-wisdom/ | `sources/F_munger_worldly_wisdom.md` |
| 8 | My First Million, 6-Step Process | https://podscripts.co/podcasts/my-first-million/my-6-step-process-to-find-1000000-business-ideas | `sources/F_mfm_6step_ideas.md` |
| 9 | Greg Isenberg, Why Ideas Matter | https://www.gregisenberg.com/blog/why-ideas-matter-more-than-ever | `sources/F_isenberg_ideas.md` |
| 10 | Noah Kagan, Million Dollar Weekend | https://noahkagan.com/mdwbook | `sources/F_kagan_mdw.md` |
| 11 | Codie Sanchez, Books | https://codiesanchez.com/book | `sources/F_sanchez_book.md` |
| 12 | Codie Sanchez, Main Street Millionaire Summary | https://www.shortform.com/summary/main-street-millionaire-summary-codie-sanchez | `sources/F_sanchez_summary.md` |
| 13 | Hormozi, $100M Offers Summary | https://thepowermoves.com/100-million-offers-summary-review | `sources/F_hormozi_offers.md` |
| 14 | Hormozi, CAA Speaker Bio | https://www.caa.com/caaspeakers/alex-hormozi/ | `sources/F_hormozi_caa.md` |
| 15 | Tim Ferriss, Fear-Setting (CNBC) | https://www.cnbc.com/2019/02/14/tim-ferriss-says-this-3-step-exercise-can-help-you-overcome-your-fears.html | `sources/F_ferriss_fear.md` |
| 16 | The 4-Hour Workweek (Wikipedia) | https://en.wikipedia.org/wiki/The_4-Hour_Workweek | `sources/F_ferriss_4hww.md` |
| 17 | CD Baby (Wikipedia) | https://en.wikipedia.org/wiki/CD_Baby | `sources/F_sivers_cdbaby.md` |
| 18 | Seth Godin, TED Radio Hour (NPR) | https://www.npr.org/transcripts/468878832 | `sources/F_godin_npr.md` |
| 19 | Seth Godin, Bio | https://seths.blog/bio/ | `sources/F_godin_bio.md` |
| 20 | Daniel Priestley, Oversubscribed Summary | https://www.charellegriffith.com/oversubscribed-daniel-priestley-book-summary-review | `sources/F_priestley_summary.md` |
| 21 | Daniel Priestley, Oversubscribed Book | https://danielpriestley.com/oversubscribed-book | `sources/F_priestley_oversubscribed.md` |
| 22 | Sahil Bloom, About | https://sahilbloom.com/about | `sources/F_bloom_about.md` |
| 23 | Sahil Bloom, Framework Handbook | https://sahilbloom.substack.com/p/the-framework-handbook | `sources/F_bloom_frameworks.md` |
| 24 | Justin Welsh, 2 Favorite Ways | https://www.justinwelsh.me/essays/my-2-favorite-ways-to-start-a-side-business | `sources/F_welsh_side_business.md` |
| 25 | Justin Welsh, $10M Journey | https://justinwelsh.me/essays/my-10m-journey | `sources/F_welsh_10m.md` |
| 26 | Dan Koe, One-Person Business | https://letters.thedankoe.com/p/how-id-build-a-one-person-business | `sources/F_koe_one_person.md` |
| 27 | Dan Koe, Revenue (Economic Times) | https://economictimes.indiatimes.com/world/business/dan-koe-how-he-built-a-multimillion-dollar-solo-business/articleshow/134989571.cms | `sources/F_koe_revenue.md` |
| 28 | Musk, First Principles (CNBC) | https://www.cnbc.com/make-it/2020/02/28/billionaire-elon-musk-this-is-a-powerful-way-of-thinking-but-hard-to-do-how-it-works.html | `sources/F_musk_first_principles.md` |
| 29 | Dalio, Believability-Weighted Idea Meritocracy | https://www.principles.com/principles/63fd198e-0b49-4fa9-9571-86b096a7c846 | `sources/F_dalio_believability.md` |
| 30 | Thiel, Competition Is for Losers | https://www.wsj.com/articles/peter-thiel-competition-is-for-losers-1410535536 | `sources/F_thiel_competition.md` |
| 31 | Hoffman, Embarrassed Quote (Mint) | https://www.livemint.com/news/trends/quote-of-the-day-reid-hoffman-on-innovation-if-you-re-not-embarrassed-you-ve-launched-too-late-11774957184034.html | `sources/F_hoffman_embarrassed.md` |
| 32 | Microsoft closes LinkedIn acquisition | https://techcrunch.com/2016/12/08/microsoft-officially-closes-its-26-2b-acquisition-of-linkedin | `sources/F_hoffman_linkedin.md` |
| 33 | Chesky/Airbnb Cereal Story (Wired) | https://www.wired.com/2017/02/airbnbs-surprising-path-to-y-combinator | `sources/F_chesky_cereal_wired.md` |
| 34 | Sara Blakely, Stanford GSB | https://www.gsb.stanford.edu/insights/sara-blakely-start-small-think-big-scale-fast | `sources/F_blakely_stanford.md` |
| 35 | Spanx $1.2B Valuation (CNBC) | https://www.cnbc.com/2021/10/20/blackstone-buys-majority-stake-in-shapewear-maker-spanx-valuing-it-at-1point2-billion.html | `sources/F_blakely_spanx.md` |
| 36 | James Dyson (Wikipedia) | https://en.wikipedia.org/wiki/James_Dyson | `sources/F_dyson_wiki.md` |
| 37 | Yvon Chouinard, Earth as Shareholder | https://patagoniaworks.com/press/2022/9/14/patagonias-next-chapter-earth-is-now-our-only-shareholder | `sources/F_chouinard_earth.md` |
| 38 | Sam Walton Copying (Business Insider) | https://www.businessinsider.com/wal-mart-strategy-of-copying-rivals-2015-6 | `sources/F_walton_copy2.md` |
| 39 | Ray Kroc (Wikipedia) | https://en.wikipedia.org/wiki/Ray_Kroc | `sources/F_kroc_wiki.md` |
| 40 | Ray Kroc Story (McDonald's) | https://web.archive.org/web/20151217220254/http:/www.mcdonalds.com/us/en/our_story/our_history/the_ray_kroc_story.html | `sources/F_kroc_story.md` |
| 41 | Richard Branson, TED | https://www.ted.com/podcasts/richard-branson-on-saying-yes-now-and-figuring-it-out-later-transcript | `sources/F_branson_ted.md` |
| 42 | Masayoshi Son, HBR 1992 | https://attachments.are.na/3622766/09e8951a25cd29515bd6d6029817aa9b.pdf | `sources/F_son_250_inventions.md` |
| 43 | Masayoshi Son, Aiming High Notes | http://manassaloi.com/booksummaries/2025/07/25/aiming-high-atsuo.html | `sources/F_son_aiming_high.md` |
| 44 | Andrew Wilkinson, What is Tiny | https://www.neverenough.com/what-is-tiny | `sources/F_wilkinson_tiny.md` |
| 45 | Andrew Wilkinson, Never Enough Excerpt | https://www.neverenough.com/book/excerpt | `sources/F_wilkinson_excerpt.md` |
| 46 | Jason Fried/DHH, Rework Quotes | https://blog.cliffano.com/2010/07/22/quotes-from-37signals-rework | `sources/F_fried_rework_quotes.md` |
| 47 | Rocket Internet (The Hustle) | https://thehustle.co/rocket-internet-like-work-startup-clone-factory | `sources/F_samwer_rocket.md` |
| 48 | Frank Thelen, 10xDNA | https://premium-speakers.com/en/magazin/frank-thelen-dna-for-a-sustainable-technological-future | `sources/F_thelen_10xdna.md` |
| 49 | Hermann Simon, Hidden Champions | https://www.hidden-champions.de/ueber-hidden-champions | `sources/F_simon_hidden_champions.md` |
| 50 | Reinhold Würth (Wikipedia) | https://de.wikipedia.org/wiki/Reinhold_W%C3%BCrth | `sources/F_wuerth_wiki.md` |
| 51 | Reinhold Würth, 85. Geburtstag | https://news.wuerth.com/prof-dr-h-c-mult-reinhold-wuerth-turns-85 | `sources/F_wuerth_news.md` |
| 52 | Reinhold Würth, Zitate | https://www.stimme.de/hohenlohe/reinhold-wuerth-zitate-aussagen-arbeitsmoral-unternehmer-aeussert-sich-arroganz-schraubenkoenig-spitzname-motto-art-5194420 | `sources/F_wuerth_zitate.md` |
| 53 | Wikipedia-Kurzfassungen (Personen) | https://en.wikipedia.org/ | `sources/F_wikipedia_summaries.md` |
| 54 | Wikipedia-Kurzfassungen, Teil 2 | https://en.wikipedia.org/ | `sources/F_wikipedia_summaries2.md` |
| 55 | Wikipedia-Kurzfassungen, Teil 3 | https://en.wikipedia.org/ | `sources/F_wikipedia_summaries3.md` |
| 56 | Quote Investigator: Ford faster horse | https://quoteinvestigator.com/2011/07/28/ford-faster-horse | `sources/F_qi_ford_horse.md` |
| 57 | Quote Investigator: Edison genius ratio | https://quoteinvestigator.com/2012/12/14/genius-ratio/ | `sources/F_qi_edison.md` |
| 58 | Quote Investigator: Creativity hides sources | https://quoteinvestigator.com/2014/06/01/creative/ | `sources/F_qi_creative.md` |
| 59 | Quote Investigator: Jump off the cliff | https://quoteinvestigator.com/2012/06/17/cliff-wings | `sources/F_qi_cliff.md` |
| 60 | Bezos: Ideas are cheap (Working Backwards) | https://workingbackwards.com/blog/how-the-pr-faq-process-filters-the-best-product-ideas | `sources/F_bezos_ideas_cheap.md` |
| 61 | Shaan Puri, Guide to Generating Startup Ideas | https://www.myfirstmillion.org/episodes/80-the-guide-on-generating-startup-ideas | `sources/F_shaan_idea_guide.md` |
| 62 | The Hustle/HubSpot Deal (TechCrunch) | https://techcrunch.com/2021/02/04/hubspot-acquires-media-startup-the-hustle | `sources/F_parr_hustle.md` |
| 63 | Twitch/Bebo Deal (TechCrunch) | https://techcrunch.com/2019/06/18/amazon-twitch-bebo-esports | `sources/F_puri_bebo.md` |
| 64 | Bridgewater AUM 2024 (Reuters) | https://www.reuters.com/business/finance/hedge-fund-bridgewaters-assets-down-921-billion-2024-2025-03-31/ | nicht lokal |
| 65 | Würth CV (PDF) | https://wuerth.de/web/media/downloads/pdf/business_school/cv/CV_Reinhold_Wuerth.pdf | nicht lokal |
| 66 | CB Insights: Why Startups Fail | https://www.cbinsights.com/research/startup-failure-reasons-top/ | `sources/F_cbinsights_fail.md` |
| 67 | Shaan Puri, Shamelessly Cloning | https://shaanpuri.com/essays/shamelessly-cloning | `sources/F_shaan_cloning.md` |
| 68 | Codie Sanchez, How to Buy a Business (CNBC) | https://www.cnbc.com/select/how-to-buy-a-business-codie-sanchez | `sources/F_sanchez_cnbc.md` |
