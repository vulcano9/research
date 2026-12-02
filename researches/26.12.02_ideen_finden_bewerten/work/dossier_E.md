# Dossier E: Unkonventionelle Ideenquellen und Such-Hacks

**Teilthema:** Je verrückter, desto besser – aber belegt.
**Datum:** 02.12.2026
**Leser:** will mit einem Produkt 5.000 EUR im Monat verdienen; sammelt Ideen automatisch mit „scout“; setzt mit KI-Agent „Origami“ um; mag schwer kopierbare Geschäfte und „Ergebnis verkaufen statt Werkzeug“.

---

## 1. Kurzfassung

Die besten Ideen kommen selten aus dem Kopf. Sie stehen schon irgendwo: in schlechten Bewertungen, in Reddit-Sätzen wie „I wish there was an app for …“, in Wiederholungsaufträgen auf Upwork, in Stellenanzeigen, in Gesetzen mit Deadline, in Marktplätzen für Firmen. Wichtig ist immer derselbe Dreischritt: **Schmerz finden → wiederholten Schmerz zählen → mit Geld prüfen**. Ein einzelner Jammer-Post ist keine Idee; erst wenn dieselbe Klage 20- bis 50-mal auftaucht, wird daraus ein Markt. Besonders gut passen Quellen, die ein Programm täglich lesen kann: Reviews, Reddit, Hacker News, Jobbörsen, Kickstarter, GitHub, Ausschreibungen. Schlecht automatisierbar sind Kopf-Techniken wie Hypnagogie, Zufallswort oder Inversion – sie liefern aber überraschende Richtungen, die ein Agent nicht erfindet. Die stärksten Geschäfte in diesem Dossier sind unspektakulär: Nachfolge im Mittelstand, Ersatzteile, langweilige lokale Dienste, Regulierung. Sie sind schwer zu kopieren, weil sie Vertrauen, Geduld und Betrieb brauchen – genau das, was der Leser sucht. Die größte Falle: eine Quelle mit einer Idee verwechseln. Jede Methode hier ist nur ein Filter; das Geld kommt aus dem Verkauf an echte Leute.

---

## 2. Methoden und Such-Hacks

*Hinweis: Wo ich kein belegtes Firmenbeispiel gefunden habe, steht das ausdrücklich dabei. Ich erfinde keins. Die Methoden sind trotzdem brauchbar – aber sie sind Suchrichtungen, keine Beweise.*

### Gruppe A: Schmerz-Bergbau

#### M1 · 1-Sterne-Review-Bergbau („Mine your competitor’s 1-star reviews“)

- **Wer/Quelle:** Aytekin Tank, Gründer von Jotform, Indie Hackers, 21.08.2025.
- **So geht es:**
  1. Wähle eine Kategorie, in der Firmen schon monatlich Geld ausgeben (CRM, HR, Analytics, Feedback).
  2. Nimm die 3–5 größten Produkte bei G2 oder Capterra; kopiere je 20–50 Rezensionen (100–500 insgesamt).
  3. Lass eine KI die häufigsten Schmerzpunkte zählen: „Welche Beschwerde kommt wie oft? Wo steht ‚I wish it could …‘?“
  4. Suche Muster: kaputte Integrationen, zu komplizierte Reports, Preis-Leistung, fehlende Funktion.
  5. Baue eine Landingpage mit dem Versprechen („schnell, billig, einfach“) und sammle 20–30 E-Mails, bevor du programmierst.
  6. Baue nur die 3 Funktionen, die die drei häufigsten Beschwerden lösen.
- **Beleg:** Keine Studie. Tank beschreibt seinen eigenen Ursprung: Er arbeitete in einem Medienhaus, in dem ständig neue Webformulare programmiert werden mussten – daraus wurde Jotform. Die Methode ist plausibel, aber ein Erfahrungsbericht, keine Messung.
- **Zitat:** „The market is already telling you what’s broken.“ (Tank, 2025) – Deutsch: „Der Markt sagt dir bereits, was kaputt ist.“
- **Automatisierbar?** Ja. Reviews scrapen, mit einem LLM clustern und die Anzahl der Nennungen zählen. Risiko: G2/Capterra blocken Scraper; App-Store-Reviews sind leichter.
- **Quelle:** https://www.indiehackers.com/post/want-a-saas-idea-that-sells-borrow-it-from-1-star-reviews-e1144022b7 · `sources/E_ih_onestar.md`

#### M2 · Reddit-Wunschsätze („I wish there was an app for …“)

- **Wer/Quelle:** Greg Isenberg, „20 ways to spot what others miss“, 10.06.2025 (Punkt 4); zusätzlich eine Reddit-Analyse von 9.300+ „I wish there was an app for this“-Posts in r/AppIdeas.
- **So geht es:**
  1. Suche mit Google: `site:reddit.com "is there a tool that" <Nische>` und `site:reddit.com "I wish there was an app for" <Nische>`.
  2. Filtere auf Posts der letzten 12 Monate; prüfe, ob jemand geantwortet hat („gibt es nicht“ = Lücke).
  3. Zähle, wie oft dieselbe Lücke in verschiedenen Threads auftaucht.
  4. Antworte öffentlich oder per DM: „Ich baue das; was muss es können?“
  5. Baue ein Minimalprodukt und verlange Geld, nicht nur Feedback.
- **Beleg:** Keine Studie. Die Reddit-Analyse ist ein Einzelpost, keine Erhebung. Isenbergs Regel ist eine Heuristik aus der Praxis.
- **Zitat:** Kein belastbares Zitat; die Formel „is there a tool that“ ist nur ein Suchoperator.
- **Automatisierbar?** Ja. Reddit-Suche/API überwachen, Sätze extrahieren, nach Nischen clustern, Wiederholungen zählen. Achtung: Die Reddit-API ist kommerziell teuer und restriktiv.
- **Quelle:** https://www.gregisenberg.com/blog/find-winning-startup-ideas-from-ai-and-data · `sources/E_isenberg_20ways.md`; https://www.reddit.com/r/AppIdeas/comments/1q5mecg/i_analyzed_9300_i_wish_there_was_an_app_for_this/

#### M3 · Reddit-Audience-Mining mit GummySearch – und sein Ende

- **Wer/Quelle:** Fed, Gründer von GummySearch, Abschiedspost 06.11.2025.
- **So geht es:**
  1. Definiere eine Zielgruppe (z. B. „Hundetrainer“).
  2. Beobachte 10–20 passende Subreddits über Wochen.
  3. Clustere Themen: Fragen, Beschwerden, Kaufabsichten, Workarounds.
  4. Exportiere die Threads mit den stärksten Emotionen und wiederkehrenden Fragen.
  5. Baue eine Liste von 30 Menschen, die das Problem schon heute lösen wollen.
- **Beleg:** GummySearch war ein kommerzielles Werkzeug für genau diese Arbeit. Es stellt den Betrieb ein, weil Reddit keine kommerzielle API-Lizenz gab: Ab 30.11.2025 keine Neukunden mehr, ab 01.12.2026 komplett aus. Das ist der beste Beleg für die Methode **und** für ihr Plattformrisiko.
- **Zitat:** „we were not able to reach an agreement that aligns with Reddit’s Data API Usage policies“ (GummySearch, 2025) – Deutsch: „Wir konnten keine Einigung erzielen, die zu Reddits Regeln für die Daten-API passt.“
- **Automatisierbar?** Ja, aber nur mit eigener, regelkonformer Datenerhebung. Wer auf eine fremde Reddit-API baut, verliert sein Produkt von einem Tag auf den anderen.
- **Quelle:** https://gummysearch.com/final-chapter · `sources/E_gummysearch_shutdown.md`

#### M4 · 2-Sterne-Plugin-Reviews („low stars + high usage“)

- **Wer/Quelle:** Greg Isenberg, 2025, Punkt 18.
- **So geht es:**
  1. Suche bei WordPress, Shopify oder Chrome Web Store nach Plugins mit vielen Installationen und 2–3 Sternen.
  2. Lies die letzten 50 Rezensionen; markiere wiederkehrende Fehler und fehlende Funktionen.
  3. Prüfe, ob der Anbieter seit Monaten nicht antwortet.
  4. Baue eine schlanke Alternative nur für den häufigsten Anwendungsfall.
  5. Verkaufe sie an die genervten Nutzer, nicht an „alle“.
- **Beleg:** Keine Studie. Die Logik: viele Installationen = Nachfrage; schlechte Note = Unzufriedenheit; beides zusammen = Wechselbereitschaft.
- **Zitat:** Keins.
- **Automatisierbar?** Ja. Plugin-Verzeichnisse scrapen, Installationen und Bewertungen joinen, „viel genutzt + schlecht bewertet“ filtern.
- **Quelle:** `sources/E_isenberg_20ways.md`

#### M5 · Hacker-News-Selbstauskunft („Ask HN: What are you working on?“)

- **Wer/Quelle:** Hacker News, wiederkehrende „Ask HN“-Threads; Suche über Algolia.
- **So geht es:**
  1. Suche auf `hn.algolia.com` nach `Ask HN: What are you working on?` und `Ask HN: What problem do you have?`.
  2. Lies die Kommentare der letzten Jahre; achte auf „I built a script to …“, „we still do this manually“.
  3. Markiere Aufgaben, die Leute mit eigenen Bastellösungen lösen.
  4. Frage nach, ob sie dafür zahlen würden.
  5. Suche nach demselben Problem in Jobbörsen (siehe M7).
- **Beleg:** Keine Studie und kein belegtes Firmenbeispiel. HN ist eine Selbstauskunft von technisch versierten Menschen – kein repräsentativer Markt.
- **Zitat:** Keins.
- **Automatisierbar?** Ja. HN hat eine offizielle Algolia-API; Threads täglich einlesen und nach manuellen Workarounds filtern.
- **Quelle:** https://hn.algolia.com/

#### M6 · Support-Tickets und Kündigungsgespräche als Ideenbasis

- **Wer/Quelle:** Klassische Customer-Development-Praxis; kein einzelner Urheber. (Nicht zu verwechseln mit dem „Mom Test“: dort fragt man nach Vergangenem, nicht nach Wünschen.)
- **So geht es:**
  1. Sammle 100 Support-Tickets oder Churn-Interviews.
  2. Markiere Sätze mit „ich muss immer noch …“, „ich exportiere nach Excel“, „ich mache das manuell“.
  3. Zähle, welche Aufgabe am häufigsten vorkommt.
  4. Frage die Betroffenen, was sie heute dafür zahlen (Zeit oder Geld).
  5. Baue zuerst den langweiligsten Teilschritt.
- **Beleg:** Keine belastbare Studie in diesem Dossier; die Methode ist Standard in Customer Development, aber stark von der Qualität der Stichprobe abhängig.
- **Zitat:** Keins.
- **Automatisierbar?** Teilweise. Tickets kann man mit Zustimmung des Kunden auswerten; Churn-Gespräche brauchen Menschen.
- **Quelle:** Keine lokale Quelldatei; Methode als Praxishinweis.

---

### Gruppe B: Arbeit und Marktplätze

#### M7 · Upwork/Fiverr-Daueraufträge produktisieren

- **Wer/Quelle:** Greg Isenberg, 2025, Punkte 10 und 20; konkreter Fall: Vikash Kumar Prajapati, „Bulk Mockup“, Indie Hackers.
- **So geht es:**
  1. Suche auf Upwork/Fiverr nach Aufträgen, die wörtlich gleich lauten („I will convert 100 product images …“).
  2. Zähle, wie viele Anbieter denselben Service verkaufen.
  3. Kaufe einen Auftrag selbst und miss die Zeit.
  4. Baue ein Werkzeug, das genau diesen Engpass in Minuten erledigt.
  5. Verkaufe das Ergebnis als Flatrate, nicht die Stunden.
- **Beleg:** Bulk Mockup macht laut Indie Hackers etwa **150.000 USD ARR**. Der Gründer bekam einen Auftrag für 1.800 Mockups; sein Skript erledigte ihn in 30 Minuten statt 2–3 Tagen. Er verlangte 300 USD statt 100 USD.
- **Zitat:** Kein sicheres Originalzitat; die Fallbeschreibung ist die Quelle.
- **Automatisierbar?** Teilweise. Aufträge scrapen ist möglich, aber gegen die ToS; besser manuelle Stichprobe plus API-Partner.
- **Quelle:** https://www.indiehackers.com/post/tech/turning-a-freelance-gig-into-a-150k-yr-product-tDdZGZyiyNTztPfI2wkY · `sources/E_ih_freelance_product.md`

#### M8 · Stellenanzeigen als Kaufsignal

- **Wer/Quelle:** Greg Isenberg, 2025, Punkte 16 und 17.
- **So geht es:**
  1. Suche auf LinkedIn/Indeed nach neuen oder stark wachsenden Jobtiteln („AI Operations Lead“, „RevOps Manager“).
  2. Lies die Aufgaben: Welche wiederholen sich in vielen Anzeigen?
  3. Frage: „Was würde diese Person 10× schneller machen?“
  4. Prüfe, ob die Firma dafür schon Software kauft (G2, Jobtitel „Analyst“).
  5. Baue ein Werkzeug oder einen Service für genau diese wiederkehrende Aufgabe.
- **Beleg:** Keine Studie. Die Logik ist ein Nachfrage-Signal: Wer einstellt, hat Budget und ein Problem.
- **Zitat:** Keins.
- **Automatisierbar?** Ja. Job-APIs und Scraper; nach Aufgabenphrasen und Wiederholungen clustern.
- **Quelle:** `sources/E_isenberg_20ways.md`

#### M9 · Agentur-Leistung als Produkt („productized service“)

- **Wer/Quelle:** Greg Isenberg, 2025, Punkt 13; Fall Bulk Mockup (siehe M7).
- **So geht es:**
  1. Frage kleine Agenturen: „Was bitten Kunden immer wieder, obwohl es sich nicht lohnt?“
  2. Suche die Leistung, die jedes Mal gleich abläuft.
  3. Standardisiere Input, Output und Preis.
  4. Automatisiere den Teil, der immer gleich ist.
  5. Verkaufe ein Ergebnis („1000 Mockups in 24 h“), kein Werkzeug.
- **Beleg:** Bulk Mockup ist der belegte Fall; die Verallgemeinerung ist Erfahrungswissen.
- **Zitat:** Keins.
- **Automatisierbar?** Teilweise. Der Verkauf und die Qualitätskontrolle bleiben menschlich.
- **Quelle:** `sources/E_isenberg_20ways.md`, `sources/E_ih_freelance_product.md`

#### M10 · Freelancer-Wiederholung als Micro-SaaS

- **Wer/Quelle:** Greg Isenberg, 2025, Punkt 20; Praktiker-Muster.
- **So geht es:**
  1. Führe 4 Wochen lang Buch über jede Aufgabe, die du als Freelancer wiederholst.
  2. Markiere Aufgaben, die nach denselben Regeln laufen.
  3. Baue zuerst ein internes Skript, dann ein Formular, dann ein Produkt.
  4. Verkaufe an andere Freelancer mit demselben Auftragstyp.
  5. Erhöhe den Preis, wenn Kunden den Output weiterverkaufen.
- **Beleg:** Keine Studie; Bulk Mockup ist ein Beispiel für genau diesen Weg.
- **Zitat:** Keins.
- **Automatisierbar?** Ja, wenn die Aufgabe regelbasiert ist; nein bei Gestaltung und Verhandlung.
- **Quelle:** `sources/E_ih_freelance_product.md`

---

### Gruppe C: Unbundling

#### M11 · Craigslist-Unbundling

- **Wer/Quelle:** Andrew Parker (Spark Capital), „The Spawn of craigslist“, 21.01.2010.
- **So geht es:**
  1. Nimm die Kategorien von Craigslist (Wohnen, Jobs, Tickets, Services, Haustiere …).
  2. Suche eine Kategorie, in der Craigslist dominiert, aber keine Trust-Funktionen hat (Bewertungen, Zahlung, Versicherung).
  3. Baue eine vertikale Plattform nur für diese eine Kategorie.
  4. Löse das Problem, das Craigslist absichtlich ignoriert: Identität, Streit, Garantie.
  5. Starte in einer Stadt, dann expandiere.
- **Beleg:** Keine Studie. Parker zeigt in einer Grafik Dutzende Firmen, die aus Craigslist-Kategorien entstanden sind (u. a. Airbnb für Unterkünfte, StubHub für Tickets). Das ist eine Beobachtung, keine Kausalität.
- **Zitat:** „craigslist is case-and-point that ‘more features’ is not a competitive advantage“ (Parker, 2010) – Deutsch: „Craigslist ist der Beweis, dass ‚mehr Funktionen‘ kein Wettbewerbsvorteil ist.“
- **Automatisierbar?** Teilweise. Kategorien und Anzeigenvolumen kann man scrapen; den Vertrauensaufbau nicht.
- **Quelle:** https://thegongshow.tumblr.com/post/345941486/the-spawn-of-craigslist-like-most-vcs-that-focus (Archiv: https://web.archive.org/web/20111005214422/http://thegongshow.tumblr.com/post/345941486/the-spawn-of-craigslist-like-most-vcs-that-focus) · `sources/E_parker_craigslist_unbundling.md`

#### M12 · Excel/Spreadsheet als Konkurrent („every shared spreadsheet is another SaaS app“)

- **Wer/Quelle:** David Cummings, „Every Spreadsheet Shared is Another SaaS App“, 18.10.2015.
- **So geht es:**
  1. Frage in einem Betrieb: „Welche Tabelle wird täglich von mehr als einer Person gepflegt?“
  2. Prüfe, ob die Tabelle Regeln, Versionen und Berechtigungen braucht.
  3. Baue eine kleine App für genau diesen Workflow.
  4. Importiere die bestehende Tabelle, damit niemand Daten verliert.
  5. Verkaufe pro Team, nicht pro Funktion.
- **Beleg:** Keine Studie; die Aussage ist ein Erfahrungssatz aus der SaaS-Praxis.
- **Zitat:** Der Titel ist die These: „Every Spreadsheet Shared is Another SaaS App.“ – Deutsch: „Jede geteilte Tabelle ist eine weitere SaaS-App.“
- **Automatisierbar?** Teilweise. Man kann in Stellenanzeigen nach „Excel“, „Spreadsheet“, „manuell“ suchen; das Gespräch braucht Menschen.
- **Quelle:** https://davidcummings.org/2015/10/18/every-spreadsheet-shared-is-another-saas-app/

#### M13 · Subreddit-Unbundling

- **Wer/Quelle:** Greg Isenberg, „The Ultimate Guide to Unbundling Reddit“, 21.12.2020.
- **So geht es:**
  1. Finde ein Subreddit mit **über 50.000 Mitgliedern** und **ca. 40 % Wachstum in 6 Monaten** (redditlist.com, frontpagemetrics.com).
  2. Lies 1–2 Stunden täglich mit; lerne Sprache und wiederkehrende Fragen.
  3. Suche die unerfüllte Aufgabe, die Reddit nicht lösen kann (Marktplatz, Tools, Kurse, Treffen).
  4. Baue ein eigenes Produkt für genau diese Community.
  5. Bleibe mit der Community im Gespräch; verrate sie nicht an Werbung.
- **Beleg:** Keine Studie. Isenbergs Beispiel r/fire hatte ca. 70.000 Mitglieder und verdoppelte sich in 7 Monaten.
- **Zitat:** „One size fits all, but it doesn’t fit anyone particularly well.“ (Isenberg, 2020) – Deutsch: „Ein Einheitsmaß passt für alle, aber für niemanden richtig gut.“
- **Automatisierbar?** Ja für die Suche (Subreddit-Statistiken, Wachstum, wiederkehrende Fragen); nein für Vertrauen.
- **Quelle:** https://latecheckout.substack.com/p/the-ultimate-guide-to-unbundling · `sources/E_isenberg_unbundling.md`

#### M14 · Facebook-Gruppen und Discord-Unbundling

- **Wer/Quelle:** Greg Isenberg, 2025, Punkte 7 und 19.
- **So geht es:**
  1. Tritt 5–10 Nischengruppen bei (Facebook, Discord, Slack).
  2. Suche „does anyone have a tool for …“, „how do you automate …“, „I do this manually“.
  3. Notiere Workarounds, die in Kommentaren gepostet werden.
  4. Baue das eine Werkzeug, das den Workaround ersetzt.
  5. Frage die Moderatoren um Erlaubnis, bevor du verkaufst.
- **Beleg:** Keine Studie; keine belegte Firma in diesem Dossier.
- **Zitat:** Keins.
- **Automatisierbar?** Teilweise. Facebook-Gruppen sind für Programme fast geschlossen; Discord nur mit Bot und Erlaubnis.
- **Quelle:** `sources/E_isenberg_20ways.md`

---

### Gruppe D: Geografie und Recht

#### M15 · Copycat und geografische Arbitrage

- **Wer/Quelle:** Samwer-Brüder / Rocket Internet, gegründet 2007; Wharton-Artikel „Can Cloning Businesses Work?“.
- **So geht es:**
  1. Suche ein Modell, das in den USA oder China nachweislich läuft.
  2. Prüfe, ob der lokale Markt es noch nicht hat (Sprache, Zahlung, Logistik, Recht).
  3. Übernimm nicht das Produkt, sondern den Mechanismus (z. B. tägliche Deals, Abo-Box, Marktplatz).
  4. Lokalisiere radikal: Preise, Lieferung, Kundenservice, Zahlarten.
  5. Starte schnell und mit viel Betrieb, nicht mit perfekter Technik.
- **Beleg:** Alando (eBay-Klon) wurde 1999 nach 100 Tagen für **53 Mio. USD** an eBay verkauft. MyCityDeal (Groupon-Klon) wurde 2010 an Groupon verkauft – für 14 % von Groupons Aktien im Wert von **170 Mio. USD**. 2014 waren laut Wharton **25 % der europäischen Unicorns** Rocket-Firmen; Rocket ging mit **8,2 Mrd. USD** Bewertung an die Börse.
- **Zitat:** „We are builders of companies, we are not innovators. Someone else is the architect and we are the builders.“ (Oliver Samwer, in Wharton) – Deutsch: „Wir bauen Firmen, wir sind keine Erfinder. Jemand anders ist der Architekt, wir sind die Bauarbeiter.“
- **Automatisierbar?** Teilweise. App-Store-Rankings und Suchtrends lassen sich länderweise vergleichen; die lokale Umsetzung nicht.
- **Quelle:** https://knowledge.wharton.upenn.edu/article/can-cloning-businesses-work-ask-rocket-internet/ · `sources/E_rocket_wharton.md`

#### M16 · Gesetze und Fristen als Nachfrage-Auslöser

- **Wer/Quelle:** Kein einzelner Erfinder; Praxis der Regulierungs-Arbitrage. Belegte Fälle: OneTrust (2016, GDPR), BFSG (2025), E-Rechnung (2025).
- **So geht es:**
  1. Verfolge neue Gesetze und Fristen (EUR-Lex, Bundesanzeiger, BMF, IHK).
  2. Suche die Gruppe, die zur Frist etwas tun **muss** (nicht „könnte“).
  3. Übersetze den Paragrafen in eine Checkliste oder ein Garantie-Versprechen.
  4. Verkaufe das Ergebnis: „Wir machen Sie bis zum Stichtag konform“, nicht die Software.
  5. Baue wiederkehrende Prüfungen ein (Monitoring, Updates).
- **Beleg:**
  - **OneTrust** wurde 2016 gegründet, ausdrücklich für die Einhaltung von GDPR und CCPA.
  - **BFSG:** Seit **28.06.2025** müssen viele verbraucherbezogene digitale Dienste barrierefrei sein; Bußgelder bis **100.000 EUR** sind möglich. Kleinstunternehmen (unter 10 Beschäftigte, höchstens 2 Mio. EUR Umsatz/Bilanz) sind bei Dienstleistungen ausgenommen.
  - **E-Rechnung:** Ab **01.01.2025** ist bei inländischen B2B-Umsätzen regelmäßig eine strukturierte E-Rechnung zu verwenden; Papier/PDF ist nur noch „sonstige Rechnung“ mit Übergangsfristen.
- **Zitat:** „Seit dem 28. Juni 2025 gilt das Barrierefreiheitsstärkungsgesetz (BFSG).“ (IHK Dresden) – Deutsch: wörtlich.
- **Automatisierbar?** Ja für das Finden (Gesetzes-Feeds, Newsletter, EUR-Lex); teilweise für das Produkt.
- **Quelle:** https://www.ihk.de/dresden/hauptnavigation/recht-steuern/barrierefreiheitsstaerkungsgesetz/bfsg-pflichten-fuer-unternehmen-6397872 · `sources/E_bfsg_ihk.md`; https://www.bundesfinanzministerium.de/Content/DE/FAQ/e-rechnung.html · `sources/E_erechnung_bmf.md`; https://en.wikipedia.org/wiki/OneTrust · `sources/E_onetrust_wiki.md`

#### M17 · Auslaufende Patente und Normen

- **Wer/Quelle:** Kein einzelner Urheber; Prinzip „Patent Cliff“.
- **So geht es:**
  1. Verfolge Patente, deren Schutz in deinem Land in 1–3 Jahren endet.
  2. Prüfe, ob der Markt heute von einem Anbieter mit hohen Preisen bedient wird.
  3. Baue ein günstigeres Produkt oder einen Service rund um das auslaufende Verfahren.
  4. Prüfe Zulassungen und Normen, bevor du investierst.
  5. Verkaufe an die Kunden, die beim Platzhirsch zu viel zahlen.
- **Beleg:** Keine Studie in diesem Dossier; der Mechanismus ist in der Pharmaindustrie als „Patent Cliff“ bekannt (z. B. Lipitor/Atorvastatin, US-Patent 2011 ausgelaufen). **Unsicher:** Ich habe für dieses Dossier keine Primärquelle geprüft; die Methode steht hier als Suchrichtung, nicht als belegter Fall.
- **Zitat:** Keins.
- **Automatisierbar?** Teilweise. Patentdatenbanken (DPMA, EPA, USPTO) sind durchsuchbar; die Bewertung braucht Fachwissen.
- **Quelle:** Keine lokale Quelldatei; Recherche über DPMA/EPA.

#### M18 · Förderprogramme als Nachfrage-Kalender

- **Wer/Quelle:** Kein einzelner Urheber; Praxis.
- **So geht es:**
  1. Liste Förderprogramme, die eine bestimmte Anschaffung bezahlen (Energie, Digitalisierung, Barrierefreiheit).
  2. Prüfe die Bedingungen: Wer muss was bis wann tun?
  3. Baue ein Angebot, das genau die geförderte Leistung erbringt und den Antrag erklärt.
  4. Verkaufe „Förderung sichern“ als Ergebnis.
  5. Beobachte, wann Töpfe schließen – dann steigt die Dringlichkeit.
- **Beleg:** Keine Studie in diesem Dossier; keine belegte Firma. **Unsicher:** Förderbedingungen ändern sich jährlich; vor jedem Produkt prüfen.
- **Zitat:** Keins.
- **Automatisierbar?** Ja für das Monitoring von Förderdatenbanken; nein für die Antragsberatung.
- **Quelle:** Keine lokale Quelldatei.

---

### Gruppe E: Zeitgeist und Technik

#### M19 · Das Wochenend-Signal („What the smartest people do on the weekend …“)

- **Wer/Quelle:** Chris Dixon, Essay, 02.03.2013.
- **So geht es:**
  1. Beobachte, womit technisch versierte Menschen **freiwillig** ihre Freizeit verbringen (GitHub, Discord, Subreddits, Kickstarter).
  2. Suche Werkzeuge, die oft gebaut, aber schlecht betrieben werden.
  3. Frage: Was fehlt, damit Hobby-Nutzer zu Firmen-Nutzern werden? (Hosting, Support, Sicherheit, Abrechnung.)
  4. Baue genau diese fehlende Schicht.
  5. Verkaufe an die Hobbyisten zuerst, dann an Firmen.
- **Beleg:** Keine Studie. Dixon nennt PC, Web, Blogs und Open Source als Beispiele; 2013 nannte er Bitcoin, NoSQL, IoT, 3D-Druck und Kickstarter-Hardware. Bitcoin und 3D-Druck sind unterschiedlich gut gealtert – das zeigt die Trefferunsicherheit.
- **Zitat:** „What the smartest people do on the weekends is what everyone else will do during the week in ten years.“ (Dixon, 2013) – Deutsch: „Was die klügsten Leute am Wochenende tun, werden alle anderen in zehn Jahren während der Woche tun.“
- **Automatisierbar?** Teilweise. GitHub-Trending, Kickstarter und Foren kann man beobachten; „klug“ muss ein Mensch beurteilen.
- **Quelle:** https://cdixon.org/2013/03/02/what-the-smartest-people-do-on-the-weekend-is-what-everyone-else-will-do-during-the-week-in-ten-years · `sources/E_cdixon_weekend.md`

#### M20 · First Principles und die 10×-Billiger-Frage

- **Wer/Quelle:** Elon Musk, Interview 2012 (Kevin Rose); verbreitet als „First Principles Thinking“.
- **So geht es:**
  1. Zerlege dein Produkt in die materiellen Bestandteile und ihre Marktpreise.
  2. Vergleiche Materialpreis mit dem heutigen Verkaufspreis.
  3. Frage: Warum kostet die Verarbeitung so viel? Welche Annahme ist nur Gewohnheit?
  4. Suche einen Weg, der 10× billiger ist – nicht 10 % besser.
  5. Prüfe, ob der billigere Weg eine neue Zielgruppe öffnet.
- **Beleg:** Musk sagte 2012, Batteriepacks kosteten **600 USD/kWh**; die Materialien an der London Metal Exchange nur **80 USD/kWh**. 2023 lag der Preis für EV-Batteriepacks bei **128 USD/kWh** – ein starker Beleg für die Richtung, aber nicht für jede Branche.
- **Zitat:** „First principles is a kind of physics way of looking at the world. And what that really means is you boil things down to the most fundamental truths and then reason up from there.“ (Musk, 2012) – Deutsch: „Erstprinzipien sind eine physikalische Sicht auf die Welt: Man kocht die Dinge auf die grundlegendsten Wahrheiten herunter und denkt von dort nach oben.“
- **Automatisierbar?** Nein für den Einfall; teilweise für Kostenvergleiche (Rohstoffpreise, Lieferanten).
- **Quelle:** https://www.startuparchive.org/p/elon-musk-explains-first-principles-thinking-and-uses-it-to-predict-80-decline-in-battery-prices · `sources/E_musk_firstprinciples.md`

#### M21 · Zweite Ordnung: Was wird plötzlich möglich? („second-order effects“)

- **Wer/Quelle:** Alex Rampell (a16z), „AI’s Second Order Effects“, 13.05.2024; Ergänzung „Input Coffee, Output Code“, 22.08.2024.
- **So geht es:**
  1. Nimm eine neue Technik (KI-Agenten, billige Sprachmodelle).
  2. Frage: Welche Kosten fallen stark? (Support, Vertrieb, Übersetzung, Programmierung.)
  3. Suche Produkte, die vorher an diesen Kosten gescheitert sind („dead zone“: zu teuer für Self-Service, zu billig für Vertrieb).
  4. Baue das Produkt, das jetzt bei einem Preis von 500 USD/Jahr funktioniert.
  5. Verkaufe das Ergebnis, nicht das Modell.
- **Beleg:** Rampells Rechnung: Ein Verkäufer kostet 100.000 USD/Jahr und verkauft 50 Stück; ein 500-USD-Produkt kann keinen Vertrieb tragen. Wenn KI Vertrieb und Support fast kostenlos macht, wird diese Preiszone lebendig. Das ist ein Argument, keine Messung.
- **Zitat:** „Software becomes labor.“ (Rampell, 2024) – Deutsch: „Software wird zur Arbeitskraft.“
- **Automatisierbar?** Teilweise. Kostenmodelle kann man rechnen; die Marktlücke muss man testen.
- **Quelle:** https://a16z.com/ai-second-order-effects/ · `sources/E_a16z_second_order.md`; https://a16z.com/ai-turns-capital-to-labor/ · `sources/E_a16z_capital_labor.md`

#### M22 · Die „unendlich viel Geld“-Frage

- **Wer/Quelle:** Urheber unbekannt; verbreitetes Denkexperiment in Gründerszene und Produkt-Workshops.
- **So geht es:**
  1. Schreibe auf: „Wenn Geld keine Rolle spielte, würde ich … bauen.“
  2. Streiche alles, was nur teuer ist, aber keinen Nutzen stiftet.
  3. Frage: Welcher Teil davon lässt sich heute schon billig testen?
  4. Baue die kleinste Version, die den Kern des Wunsches erfüllt.
  5. Suche jemanden, der für genau diesen Kern zahlt.
- **Beleg:** Keine Studie; reines Denkwerkzeug. **Unsicher:** Die Zuschreibung an einzelne Investoren (z. B. Keith Rabois) ist nicht belegt; siehe Abschnitt 5.
- **Zitat:** Keins.
- **Automatisierbar?** Nein.
- **Quelle:** Keine lokale Quelldatei.

---

### Gruppe F: Langweilige Geschäfte

#### M23 · Langweilige Firmen kaufen („boring businesses“)

- **Wer/Quelle:** Codie Sanchez, „Main Street Millionaire“ (2024), Contrarian Thinking.
- **So geht es:**
  1. Wähle ein langweiliges, wiederkehrendes Geschäft (Waschsalon, Reinigung, HVAC, Lager, Autowäsche).
  2. Suche Eigentümer nahe der Rente; prüfe Umsatz, Miete, Personal, Ausstattung.
  3. Verhandle Verkäuferfinanzierung, damit du nicht alles selbst zahlen musst.
  4. Behalte die Mitarbeiter; ändere zuerst Marketing und Buchhaltung.
  5. Verkaufe nicht die Firma, sondern cashflow.
- **Beleg:** Sanchez kaufte ihren ersten Betrieb – einen Waschsalon – mit **unter 100.000 USD** Eigenkapital; er machte im ersten Jahr **60.000 USD Gewinn**. CNBC zitiert eine Auswertung des Exit Planning Institute von 2023: **58 %** der Boomer-Unternehmer wollten innerhalb von fünf Jahren verkaufen.
- **Zitat:** Kein sicheres Originalzitat aus dem Buch geprüft; die Zahlen stammen aus dem CNBC-Artikel.
- **Automatisierbar?** Teilweise. Marktplätze und Insolvenzbekanntmachungen kann man überwachen; die Prüfung und Verhandlung nicht.
- **Quelle:** https://www.cnbc.com/select/how-to-buy-a-business-codie-sanchez/ · `sources/E_codie_cnbc.md`

#### M24 · Die Nachfolge-Lücke im Mittelstand

- **Wer/Quelle:** KfW Research, Nachfolge-Monitoring Mittelstand 2025 (Stand Januar 2026).
- **So geht es:**
  1. Wähle eine Region und eine Branche mit vielen alten Inhabern.
  2. Suche Firmen ohne Nachfolger (IHK-Nachfolgebörsen, Unternehmermarkt, lokale Zeitungen).
  3. Biete einen schnellen, fairen Übergang – nicht den billigsten Preis.
  4. Prüfe Zahlen und Abhängigkeiten (Kunden, Lieferanten, Personal).
  5. Führe mit dem vorhandenen Team weiter; ändere wenig.
- **Beleg:** Bis Ende 2029 planen jährlich rund **109.000** Inhaber kleiner und mittlerer Firmen den Rückzug mit Nachfolge. Weitere rund **114.000** pro Jahr erwägen eine Stilllegung. **57 %** der mittelständischen Unternehmer sind 55 Jahre oder älter. **69 %** nennen die Suche nach Nachfolgern als größte Hürde. Der durchschnittliche angestrebte Verkaufspreis liegt bei rund **499.000 EUR**.
- **Zitat:** Keins; die Zahlen sind der Beleg.
- **Automatisierbar?** Ja für die Suche (Inserate, Insolvenzen, IHK-Börsen); nein für Vertrauen und Übergabe.
- **Quelle:** https://www.kfw.de/Über-die-KfW/KfW-Research/Nachfolge-im-deutschen-Mittelstand.html · `sources/E_kfw_nachfolge.md`

#### M25 · Search Fund (Unternehmenssuche mit Investorengeld)

- **Wer/Quelle:** Stanford Graduate School of Business, „2024 Search Fund Study“ (Peter Kelly, Sara Heston), 28.06.2024.
- **So geht es:**
  1. Sammle eine kleine Gruppe Investoren für eine Suchphase (1–2 Jahre).
  2. Suche systematisch nach einem einzelnen, profitablen Unternehmen.
  3. Kaufe es mit Fremd- und Eigenkapital; du wirst CEO.
  4. Führe es 5–10 Jahre; steigere Umsatz und Marge.
  5. Verkaufe oder behalte es.
- **Beleg:** Die Studie umfasst **681** Search Funds seit 1984. Der IRR lag bei **35,1 %**, der ROI bei **4,5×**. **57 %** der Suchenden kauften eine Firma. Der mediane Kaufpreis lag bei **14,4 Mio. USD**, das **7,0-fache** des EBITDA.
- **Zitat:** Keins.
- **Automatisierbar?** Teilweise. Die Suche nach Kandidaten lässt sich systematisieren; die Investorenbeziehung und Due Diligence nicht.
- **Quelle:** https://www.gsb.stanford.edu/faculty-research/case-studies/2024-search-fund-study · PDF: `sources/E_stanford_searchfund_2024.pdf`

#### M26 · Firmenmarktplätze als Ideenspiegel

- **Wer/Quelle:** Acquire.com, Flippa, TrustMRR; TrustMRR-Statistikseite.
- **So geht es:**
  1. Öffne die Marktplätze und sortiere nach Kategorie und Umsatz.
  2. Suche Nischen, in denen viele kleine Firmen mit ähnlichem Modell verkauft werden.
  3. Lies die Verkaufsargumente: Was verspricht der Verkäufer? Was ist austauschbar?
  4. Baue entweder eine bessere Version oder kaufe eine kleine Firma als Startpunkt.
  5. Prüfe die Zahlen unabhängig (Umsatz, Churn, Abhängigkeit von einem Kanal).
- **Beleg:** TrustMRR zeigt nach eigener Angabe **2.000.230.174 USD** verifizierten Umsatz aus **70 Mio.** Transaktionen; **68,5 %** der gelisteten Firmen machen unter **1.000 USD** Umsatz. Das ist ein Spiegel der Realität: Die meisten Micro-SaaS bleiben klein.
- **Zitat:** Keins.
- **Automatisierbar?** Ja. Listings scrapen, Kategorien und Preise vergleichen, Ausreißer finden.
- **Quelle:** https://trustmrr.com/stats · `sources/E_trustmrr_stats.md`; https://acquire.com/; https://flippa.com/

---

### Gruppe G: Daten, Werbung, Vertrieb

#### M27 · Trend-Daten: Google Trends und Exploding Topics

- **Wer/Quelle:** Brian Dean und Josh Howarth, Exploding Topics; 2024 von Semrush übernommen.
- **So geht es:**
  1. Suche ein Thema mit steigender Suchkurve, nicht mit hohem, aber flachem Volumen.
  2. Prüfe 12+ Monate, nicht 7 Tage (Saisonalität).
  3. Vergleiche mit Google Trends und einem zweiten Markt (z. B. TikTok, Amazon).
  4. Suche nach Produkten, die zu diesem Thema passen, nicht nach dem Thema selbst.
  5. Validiere mit Anzeigen oder Vorverkauf, bevor du baust.
- **Beleg:** Exploding Topics wirbt damit, Trends „Monate oder Jahre“ vor dem Mainstream zu finden; das Unternehmen wurde 2024 von Semrush gekauft – ein Beleg für den Wert der Daten, aber keine unabhängige Trefferquote.
- **Zitat:** „Discover Trends 12+ Months Before Everyone Else“ (Exploding Topics) – Deutsch: „Entdecke Trends 12+ Monate vor allen anderen.“ Das ist Marketing, keine Messung.
- **Automatisierbar?** Ja. Google-Trends-API, Exploding-Topics-Export, TikTok Creative Center.
- **Quelle:** https://explodingtopics.com/blog/how-to-spot-trends · `sources/E_exploding_topics_how.md`; https://explodingtopics.com/about · `sources/E_exploding_about.md`

#### M28 · Crowdfunding als Vorverkauf und Nachfragebeweis

- **Wer/Quelle:** Kickstarter/Indiegogo; Beispiel Oculus Rift, 2012.
- **So geht es:**
  1. Suche Kampagnen, die weit über ihr Ziel gehen (Proof of Demand).
  2. Prüfe, ob die Belohnungen echte Preise sind oder nur Spenden.
  3. Frage: Welche Kampagne hat viele Unterstützer, aber ein schlechtes Produkt?
  4. Baue eine bessere Version oder einen Service rund um die Kategorie.
  5. Nutze Vorverkauf als Test, nicht als Geschäftsmodell.
- **Beleg:** Oculus Rift sammelte **2.437.429 USD** von **9.522** Unterstützern – **947 %** des Ziels von 250.000 USD. Das ist ein starker Nachfragebeweis, aber kein Beweis für dauerhafte Rentabilität.
- **Zitat:** Keins.
- **Automatisierbar?** Ja. Kickstarter-Seite und API liefern Kategorien, Summen, Unterstützerzahlen.
- **Quelle:** https://roadtovr.com/oculus-rift-news-bits-kickstarter-ends-at-2-4-million-two-new-games-pledge-support-for-rift-and-more/ · `sources/E_oculus_roadtovr.md`

#### M29 · Meta Ad Library: lange laufende Anzeigen

- **Wer/Quelle:** Meta Ad Library; verbreitete Praxis, kritisch geprüft von Adrise Lab (2026).
- **So geht es:**
  1. Suche einen Wettbewerber in der Ad Library.
  2. Filtere aktive Anzeigen; notiere Startdatum, Hook, Angebot, Landingpage.
  3. Behandle eine seit Monaten laufende Anzeige als **Hinweis auf eine Botschaft, die der Werber im Markt halten will** – nicht als Gewinnbeweis.
  4. Teste die Idee mit eigenem kleinen Budget.
  5. Prüfe die Landingpage und den Checkout, nicht nur die Anzeige.
- **Beleg:** Die Quelle widerruft ausdrücklich die beliebte Regel „lange Laufzeit = profitabel“. Lange Laufzeit kann auch bedeuten: niemand schaut hin, kleiner Retargeting-Etat, Evergreen-Marke oder Creator-Vertrag.
- **Zitat:** „Treat long-running ads as leads to test, not proof.“ (Adrise Lab, 2026) – Deutsch: „Behandle lange laufende Anzeigen als Hinweise zum Testen, nicht als Beweis.“
- **Automatisierbar?** Ja. Meta Ad Library API; Anzeigen mit Startdatum, Text und Landingpage sammeln.
- **Quelle:** https://adriselab.com/blog/meta-ad-library-competitor-analysis · `sources/E_meta_days_active.md`

#### M30 · Programmatic SEO: eine Seite pro Suchabsicht

- **Wer/Quelle:** Zapier (eigener Blog), Nomad List, Tripadvisor; Zapier-Beispiel im eigenen SEO-Guide.
- **So geht es:**
  1. Finde einen Datensatz mit vielen Kombinationen (App A + App B; Stadt + Beruf; Ort + Küche).
  2. Prüfe, ob Menschen diese Kombinationen wirklich suchen (Suchvolumen, Autocomplete).
  3. Baue eine Vorlage, die pro Kombination eine echte, nützliche Seite erzeugt.
  4. Verlinke die Seiten intern, damit Suchmaschinen sie finden.
  5. Entferne Seiten ohne Nachfrage; Qualität vor Masse.
- **Beleg:** Zapier hat nach eigener Darstellung „Tausende und Abertausende“ programmatische Seiten – für jede App und jede App-Kombination. Das ist ein Beleg für die Mechanik, keine Garantie für Rankings.
- **Zusatz – Keyword-Lücken:** Statt sofort zu bauen, suche zuerst Keywords mit Volumen, aber schwacher Konkurrenz (Ahrefs „Keyword Difficulty“, SimilarWeb). Eine Seite, die eine echte Frage beantwortet und heute nur von Foren oder schlechten Listen belegt ist, ist ein besserer Start als 1.000 leere Seiten.
- **Zitat:** „This is replicated across every tool that Zapier supports, which equates to thousands upon thousands of programmatic pages.“ (Zapier) – Deutsch: „Das wird für jedes Tool wiederholt, das Zapier unterstützt – Tausende und Abertausende programmatische Seiten.“
- **Automatisierbar?** Ja. Datenbank + Template + Sitemap; Suchvolumen vorher prüfen.
- **Quelle:** https://zapier.com/blog/programmatic-seo/ · `sources/E_zapier_pseo.md`

#### M31 · Amazon Movers & Shakers und Etsy-Bestseller

- **Wer/Quelle:** Amazon „Movers & Shakers“, Etsy-Bestseller; Recherche-Tools wie EverBee.
- **So geht es:**
  1. Beobachte Rang-Sprünge (nicht nur Ranglisten) bei Amazon und Etsy.
  2. Suche Produkte mit vielen Verkäufen, aber wenigen guten Anbietern.
  3. Prüfe, ob das Produkt ein Problem löst oder nur Trend ist.
  4. Suche nach Zubehör, Ersatzteilen oder Nischenvarianten.
  5. Verkaufe über bestehende Marktplätze, bevor du einen eigenen Shop baust.
- **Beleg:** Keine Studie in diesem Dossier. Bulk Mockup (M7) zeigt, dass Etsy-Verkäufer für Zeitersparnis zahlen – ein indirekter Beleg für den Markt.
- **Zitat:** Keins.
- **Automatisierbar?** Ja. Rangdaten und Verkaufszahlen über Tools/Scraper; Amazon blockt aggressiv.
- **Quelle:** https://www.amazon.de/gp/movers-and-shakers; https://www.everbee.io/

#### M32 · GitHub, Hugging Face, arXiv und Product Hunt als Produkt-Lücken

- **Wer/Quelle:** Open-Source-zu-SaaS-Muster; Beispiel Plausible Analytics.
- **So geht es:**
  1. Suche Repositories mit vielen Stars, aber ohne gehostete Version.
  2. Prüfe Issues: „How do I deploy this?“, „Is there a cloud version?“
  3. Baue Hosting, Backup, Updates und Support als Dienst.
  4. Verkaufe an Firmen, die das Tool nutzen, aber nicht betreiben wollen.
  5. Preise nach Bequemlichkeit, nicht nach Rechenleistung.
- **Beleg:** Plausible ist quelloffen und bietet eine gehostete Version; das Unternehmen erreichte **1 Mio. USD ARR**. Es brauchte 324 Tage bis 400 USD MRR, dann 9 Monate bis 10.000 USD MRR, 10 Monate bis 500.000 USD ARR und 8 weitere Monate bis 1 Mio. USD ARR.
- **Zusatz – Product Hunt:** Ein Blick auf Product Hunt zeigt, welche Kategorien überlaufen (To-do-Apps, KI-Wrapper) und welche neu sind. Die Kommentare sind oft ehrlicher als die Rangliste: Dort steht, was fehlt.
- **Zitat:** Keins.
- **Automatisierbar?** Ja. GitHub-API, Hugging-Face-Trending, arXiv-API; nach „hosted“, „cloud“, „deploy“ in Issues suchen.
- **Quelle:** https://plausible.io/blog/open-source-saas · `sources/E_plausible_oss.md`; https://github.com/trending; https://huggingface.co/models; https://arxiv.org/

---

### Gruppe H: Kopf und Zufall

#### M33 · Hypnagogie: Ideen an der Schlafgrenze

- **Wer/Quelle:** Thomas Edison und Salvador Dalí (anekdotisch); wissenschaftlich: MIT/Harvard, Esfahany et al., „Targeted dream incubation at sleep onset increases post-sleep creative performance“, Scientific Reports, 2023.
- **So geht es:**
  1. Nimm dir ein klar formuliertes Problem.
  2. Setze dich entspannt hin, halte einen Gegenstand, der beim Einschlafen herunterfällt.
  3. Wenn du ihn fallen hörst, wach auf und notiere sofort, was du gesehen hast.
  4. Wiederhole es 3–5 Mal.
  5. Prüfe die Notizen am nächsten Tag mit kühlem Kopf.
- **Beleg:** **49 Teilnehmer** in vier Gruppen. Wer beim Einschlafen gezielt vom Thema träumen sollte, war danach **43 % kreativer** als Menschen, die ohne Thema nickerten, und **78 % kreativer** als Menschen, die wach blieben. Das ist eine kleine Laborstudie, kein Beweis für Geschäftsideen.
- **Zitat:** „If you access this brain state, you can be more creative in your waking life.“ (Adam Haar Horowitz, MIT, 2023) – Deutsch: „Wenn du diesen Gehirnzustand erreichst, kannst du in deinem Wachleben kreativer sein.“
- **Automatisierbar?** Nein.
- **Quelle:** https://news.mit.edu/2023/sleep-sweet-spot-dreams-creativity-0515 · `sources/E_mit_hypnagogia.md`

#### M34 · Zufallswort (Random Word)

- **Wer/Quelle:** Edward de Bono, „How to Have Creative Ideas“ (62 Übungen mit Zufallswörtern).
- **So geht es:**
  1. Schreibe das Problem auf.
  2. Ziehe ein zufälliges Wort (z. B. „Mantel“).
  3. Liste die Eigenschaften des Wortes: Schutz, Kapuze, verbergen, warm, lang.
  4. Erzwinge Verbindungen zum Problem: Was wäre „verbergen“ für dein Produkt? Was „Kapuze“?
  5. Wähle die zwei brauchbarsten Verbindungen und baue sie zu Ideen aus.
- **Beleg:** Keine Studie; de Bono beschreibt die Übung, nicht ihre Trefferquote. Das Beispiel im Buch: Restaurant + „cloak“ → Venetianisches Thema, maskierte Kellner.
- **Zitat:** Keins.
- **Automatisierbar?** Ja. Zufallswort-Generator plus LLM, das Verbindungen erklärt; die Auswahl bleibt menschlich.
- **Quelle:** https://www.debono.com/Books/how-to-have-creative-ideas · `sources/E_debono_random.md`

#### M35 · Oblique Strategies

- **Wer/Quelle:** Brian Eno und Peter Schmidt, Kartenset, erste Auflage Januar 1975 (500 Stück).
- **So geht es:**
  1. Formuliere die blockierte Entscheidung.
  2. Ziehe eine Karte (z. B. „Honour thy error as a hidden intention“).
  3. Interpretiere die Karte **gegen** deine erste Intuition.
  4. Schreibe drei Konsequenzen auf, die du noch nicht bedacht hast.
  5. Triff die Entscheidung; die Karte ist ein Denkanstoß, kein Orakel.
- **Beleg:** Keine Studie. Eno beschreibt den Zweck selbst: Die Karten erinnern daran, dass es andere Wege gibt, wenn Panik zum direkten Weg drängt.
- **Zitat:** „Honour thy error as a hidden intention.“ (erste Oblique Strategy) – Deutsch: „Ehre deinen Fehler als versteckte Absicht.“
- **Automatisierbar?** Ja als digitales Kartenset; die Deutung nicht.
- **Quelle:** http://music.hyperreal.org/artists/brian_eno/osfaq2.html · `sources/E_oblique.md`

#### M36 · Inversion („Invert, always invert“)

- **Wer/Quelle:** Carl Gustav Jacob Jacobi (Mathematik), populär durch Charlie Munger; Farnam Street.
- **So geht es:**
  1. Schreibe das Ziel auf („Ich will 5.000 EUR/Monat“).
  2. Frage: „Was würde garantiert dazu führen, dass ich es nicht erreiche?“
  3. Liste alles: unklarer Kunde, kein Verkauf, zu viele Features, kein Preis.
  4. Entferne zuerst die größten dieser Fehler.
  5. Wiederhole die Umkehrung nach jedem Schritt.
- **Beleg:** Keine Studie; ein Denkmodell. Mungers Satz ist die bekannteste Formulierung.
- **Zitat:** „All I want to know is where I’m going to die, so I’ll never go there.“ (Munger, via Farnam Street) – Deutsch: „Ich will nur wissen, wo ich sterben werde, damit ich nie dorthin gehe.“
- **Automatisierbar?** Teilweise. Ein LLM kann eine Liste von Fehlern erzeugen; die Priorisierung bleibt menschlich.
- **Quelle:** https://fs.blog/inversion/ · `sources/E_inversion_munger.md`

---

### Gruppe I: KI und physische Welt

#### M37 · KI als Ideenmaschine – und ihre Grenzen

- **Wer/Quelle:** Greg Isenberg, Ideabrowser.com, 2025; Aytekin Tank, Prompt-Vorlage 2025.
- **So geht es:**
  1. Sammle einen Korpus: Reviews, Reddit-Threads, Jobanzeigen, Support-Tickets.
  2. Prompt: „Nenne die 10 häufigsten Probleme; zähle, wie oft sie vorkommen; zitiere die stärksten Sätze.“
  3. Lass die KI nach Nischen clustern, nicht nach „besten Ideen“.
  4. Prüfe jede Nische von Hand: Gibt es Zahlungsbereitschaft? Wer ist der Käufer?
  5. Baue einen Test, keinen Businessplan.
- **Beleg:** Ideabrowser wirbt damit, Facebook-Gruppen, Subreddits und Google Trends zu scannen. Das ist eine Produktbeschreibung, keine unabhängige Validierung. Tank zeigt denselben Ansatz mit G2-Rezensionen.
- **Zitat:** „Give me 10 tedious workflows a [job title] does that AI could automate.“ (Isenberg, 2025) – Deutsch: „Nenne mir 10 langweilige Arbeitsabläufe, die [Beruf] macht und die KI automatisieren könnte.“
- **Automatisierbar?** Ja, aber die KI produziert Ähnlichkeiten, keine Wahrheit. Wer dieselbe Quelle füttert, bekommt dieselben Ideen.
- **Quelle:** `sources/E_isenberg_20ways.md`; https://www.ideabrowser.com/; `sources/E_ih_onestar.md`

#### M38 · 3D-Druck-Ersatzteile

- **Wer/Quelle:** Spare Parts 3D (Frankreich), Fallstudie Petrochemie.
- **So geht es:**
  1. Suche Ersatzteile mit langer Lieferzeit, hohem Preis oder drohender Obsoleszenz.
  2. Prüfe, ob das Teil scannbar und in Kunststoff/Metall druckbar ist.
  3. Scanne das Altteil, baue ein CAD-Modell, drucke oder gieße es.
  4. Lass das Teil prüfen (Material, Toleranz, Sicherheit).
  5. Verkaufe „Teil in 3 Wochen statt 4 Monaten“.
- **Beleg:** Ein Pumpenlaufrad kostete beim Hersteller **23.000 USD** und brauchte **4 Monate**. Der 3D-Nachbau kostete **5.000 USD** und war in **3 Wochen** fertig – **78 % billiger** und **20 % schneller**. Ein Blade hatte eine Mindestbestellmenge von 10 Stück bei einem Jahresverbrauch von 1 Stück.
- **Zitat:** Keins.
- **Automatisierbar?** Teilweise. Teilelisten kann man durchsuchen; Scannen, Konstruieren und Zertifizieren braucht Fachleute.
- **Quelle:** https://spare-parts-3d.com/wp-content/uploads/2023/01/CASE-STUDY-3D-in-Petrochemical-signature-a-modifier-1-1.pdf · `sources/E_3d_spare_parts.md`

#### M39 · Google-Maps-Lücken und lokale Dienstleistungen

- **Wer/Quelle:** Kein einzelner Urheber; Praxis der lokalen Marktlücken-Analyse.
- **So geht es:**
  1. Wähle eine Stadt und eine Dienstleistung (z. B. Dachreinigung, Seniorenbetreuung).
  2. Zähle Anbieter in Google Maps; lies die Bewertungen.
  3. Suche Orte mit vielen Einwohnern, wenigen Anbietern und schlechten Bewertungen.
  4. Prüfe die Nachfrage (Suchanfragen, Anrufe, Wartelisten).
  5. Starte einen lokalen Service mit festem Termin und Garantie.
- **Beleg:** Keine Studie in diesem Dossier; keine belegte Firma. Die Methode ist eine Suchheuristik.
- **Zitat:** Keins.
- **Automatisierbar?** Ja. Google-Places-API: Anbieterzahl, Bewertung, Öffnungszeiten pro PLZ erfassen.
- **Quelle:** https://www.google.com/maps

#### M40 · Öffentliche Ausschreibungen als Nachfrage-Signal

- **Wer/Quelle:** TED (EU Supplement), service.bund.de; kein einzelner Urheber.
- **So geht es:**
  1. Durchsuche TED und service.bund.de nach wiederkehrenden Leistungen in deiner Nische.
  2. Achte auf Ausschreibungen, die seit Jahren denselben Text haben.
  3. Prüfe, ob kleine Anbieter fehlen (hohe Anforderungen, kurze Fristen).
  4. Biete die Leistung als Standardprodukt an, nicht als Einzelprojekt.
  5. Starte mit einer kleinen Kommune als Referenz.
- **Beleg:** Keine Studie; TED ist die offizielle EU-Plattform für Ausschreibungen. Kein belegtes Firmenbeispiel in diesem Dossier.
- **Zitat:** Keins.
- **Automatisierbar?** Ja. TED hat eine API; nach CPV-Codes und Wiederholungen filtern.
- **Quelle:** https://ted.europa.eu/en/ · `sources/E_ted_tenders.md`; https://www.service.bund.de/

---

### Gruppe J: Eine Regel zum Schluss

#### M41 · Do things that don’t scale („Mach zuerst, was sich nicht skaliert“)

- **Wer/Quelle:** Paul Graham, Essay, Juli 2013.
- **So geht es:**
  1. Suche die ersten 10–100 Nutzer persönlich, nicht über Anzeigen.
  2. Setze sie selbst ein („Collison installation“: Laptop nehmen und sofort einrichten).
  3. Frage jeden Nutzer, was gefehlt hat; baue es noch am selben Tag.
  4. Gehe dorthin, wo die Nutzer sind (Stadt, Messe, Community), nicht dorthin, wo es bequem ist.
  5. Automatisiere erst, wenn der manuelle Weg nachweislich funktioniert.
- **Beleg:** Graham beschreibt Airbnb: Die Gründer gingen in New York von Tür zu Tür, halfen beim Fotografieren der Wohnungen und rekrutierten Vermieter. „Etwa 30 Tage“ persönliche Arbeit hätten über Erfolg oder Misserfolg entschieden. Stripe richtete early users sofort am Laptop ein.
- **Zitat:** „You can’t wait for users to come to you. You have to go out and get them.“ (Graham, 2013) – Deutsch: „Du kannst nicht warten, dass die Nutzer zu dir kommen. Du musst rausgehen und sie holen.“
- **Automatisierbar?** Nein – das ist der Punkt. Automatisierung kommt später.
- **Quelle:** https://www.paulgraham.com/ds.html · `sources/E_pg_dont_scale.md`

---

## 3. Personen

| Person | Erfolgsbeleg | Veröffentlichung zum Thema |
|---|---|---|
| **Aytekin Tank** | Gründer von Jotform; beschreibt den Ursprung als „Medienfirma, die in Formularen ertrank“. | „Want a SaaS idea that sells? Borrow it from 1-star reviews“, Indie Hackers, 21.08.2025. |
| **Greg Isenberg** | Gründer von Late Checkout; betreibt Ideabrowser.com. | „The Ultimate Guide to Unbundling Reddit“, 21.12.2020; „20 ways to spot what others miss“, 10.06.2025. |
| **Andrew Parker** | Partner bei Spark Capital; veröffentlichte 2010 die Craigslist-Unbundling-Grafik. | „The Spawn of craigslist“, 21.01.2010. |
| **Chris Dixon** | a16z-Partner; Essay über Hobbyisten als Frühsignal. | „What the smartest people do on the weekend …“, 02.03.2013. |
| **Alex Rampell** | a16z-General Partner; schreibt über KI und Arbeitskosten. | „AI’s Second Order Effects“, 13.05.2024; „Input Coffee, Output Code“, 22.08.2024. |
| **Codie Sanchez** | Kaufte einen Waschsalon für unter 100.000 USD; 60.000 USD Gewinn im ersten Jahr (CNBC). | „Main Street Millionaire“, 2024; Contrarian Thinking. |
| **Oliver, Marc, Alexander Samwer** | Alando 1999 für 53 Mio. USD an eBay; MyCityDeal 2010 an Groupon (14 % Aktien, 170 Mio. USD); Rocket 2014 mit 8,2 Mrd. USD bewertet. | Interviews, u. a. Wired; Wharton-Artikel 2014. |
| **Brian Dean und Josh Howarth** | Exploding Topics, 2024 von Semrush übernommen. | Trend-Research-Blog und Produkt. |
| **Peter Kelly und Sara Heston** | Stanford-Studie über 681 Search Funds. | „2024 Search Fund Study“, 28.06.2024. |
| **Kathleen Esfahany, Adam Haar Horowitz et al.** | MIT/Harvard-Studie mit 49 Teilnehmern. | „Targeted dream incubation at sleep onset increases post-sleep creative performance“, Scientific Reports, 2023. |
| **Charlie Munger** | Berkshire Hathaway; popularisierte Inversion. | Zitat über Jacobi, vielfach dokumentiert. |
| **Edward de Bono** | Autor von „How to Have Creative Ideas“; 62 Zufallswort-Übungen. | Buch mit 62 Übungen (deutsche Ausgabe: „Wie man kreative Ideen hat“). |
| **Brian Eno und Peter Schmidt** | Oblique Strategies, 1975, 500 Exemplare. | Kartenset und Begleittext. |

**Nicht als Person aufgenommen:** Keith Rabois. Die ihm zugeschriebene Aussage „Was Reiche heute haben, haben morgen alle“ konnte ich nicht auf eine Primärquelle zurückführen. Siehe Abschnitt 5.

---

## 4. Unkonventionelles

1. **Der „Tote-Zone-Preis“ (Rampell):** Ein Produkt für 500 USD/Jahr kann keinen Verkäufer bezahlen. Genau diese Zone war jahrelang verboten. Wenn KI Support und Vertrieb fast kostenlos macht, entstehen dort neue Firmen. Das ist eine der wenigen KI-Thesen, die man mit einer einfachen Rechnung prüfen kann.
2. **GummySearch ist tot – die Methode lebt:** Der Gründer musste aufhören, weil Reddit keine kommerzielle API-Lizenz gab. Wer heute Reddit-Daten als Produkt verkauft, baut auf Sand. Wer die Daten nur intern nutzt, ist weniger betroffen.
3. **Craigslist als Landkarte:** Andrew Parkers Grafik von 2010 ist immer noch eine Liste von Firmen, die aus einer einzigen Kategorie entstanden. Der Trick ist nicht „besser als Craigslist“, sondern „Trust dort, wo Craigslist keinen hat“.
4. **Der Waschsalon als Beweis:** Codie Sanchez kaufte keinen Startup-Traum, sondern eine Maschine, die Münzen zählt. 60.000 USD Gewinn im ersten Jahr bei unter 100.000 USD Einsatz ist eine andere Risikoklasse als ein SaaS.
5. **Die Nachfolge-Lücke ist größer als die Gründerszene:** 109.000 Übergaben pro Jahr, 114.000 Stilllegungen, und 69 % der Betriebe nennen die Nachfolgersuche als größte Hürde. Das ist ein struktureller Markt, kein Trend.
6. **Oculus als Nachfragebeweis:** 9.522 Menschen zahlten 2012 für ein Produkt, das es noch nicht gab. Crowdfunding ist kein Geschäftsmodell, aber ein brutaler Test.
7. **Der Schlaf als Ideenwerkzeug:** Die MIT-Studie ist klein, aber sie zeigt: Gezieltes Träumen vor dem Einschlafen macht messbar kreativer. Edison und Dalí machten das mit einem Metallball – eine physische Technik, die kein Agent ersetzen kann.
8. **Zufallswort als Zwang:** De Bono zwingt das Gehirn, „Mantel“ und „Restaurant“ zu verbinden. Das Ergebnis ist oft Unsinn, aber manchmal eine Richtung, die kein Marktbericht liefert.
9. **3D-Druck gewinnt nicht bei Masse, sondern bei seltenen Teilen:** Ein Laufrad für 23.000 USD und 4 Monate Lieferzeit wird für 5.000 USD in 3 Wochen nachgebaut. Das ist kein Hype, das ist ein Rechenbeispiel.
10. **Ausschreibungen sind Ideen mit Budget:** Wer eine Leistung findet, die eine Behörde seit Jahren gleich einkauft, hat einen Kunden mit Budget und Bedarf – nur ohne Marketing.

---

## 5. Widersprüche und Kritik

### 5.1 Die „Was Reiche haben“-Weisheit ist nicht belegt
Die Aussage „Was reiche Leute heute haben, haben alle morgen“ wird oft Keith Rabois zugeschrieben. Ich habe keine Primärquelle gefunden, die das wörtlich belegt. Sie ist als Denkrichtung brauchbar (Luxus wird billiger, Technik verbreitet sich), aber **nicht als Zitat verwenden**.

### 5.2 Lange laufende Anzeigen sind kein Gewinnbeweis
Die beliebteste Meta-Ad-Library-Regel („sortiere nach Laufzeit, die alten sind die Gewinner“) wird von der von mir gespeicherten Quelle ausdrücklich widerrufen. Lange Laufzeit kann bedeuten: niemand schaut hin, kleiner Etat, Retargeting, Evergreen-Marke. Die Quelle empfiehlt: als Hinweis nehmen, selbst testen.

### 5.3 GummySearch zeigt das Plattformrisiko
Die Methode „Reddit als Ideenquelle“ ist gut, das Geschäftsmodell „Reddit-Daten verkaufen“ ist tot. Wer scout auf die Reddit-API baut, muss mit API-Preisen und Lizenzbedingungen rechnen. Das ist kein Grund, Reddit zu ignorieren, aber ein Grund, Daten nur intern zu nutzen.

### 5.4 Search-Fund-Renditen sind kein Durchschnittsversprechen
Die Stanford-Studie berichtet 35,1 % IRR und 4,5× ROI. Das sind aggregierte Ergebnisse von 681 Fonds seit 1984, keine Garantie. Die Stichprobe umfasst „alle bekannten“ Fonds, aber gescheiterte Suchen und kleine Fonds können unterrepräsentiert sein. Außerdem: 57 % kauften eine Firma – 43 % taten es nicht.

### 5.5 „Boring Business“ ist nicht passiv
Codie Sanchez' Waschsalon klingt einfach, aber sie betrieb ihn. Die 60.000 USD Gewinn sind ein Einzelfall, kein Median. Wer keine Erfahrung als Betreiber hat, unterschätzt Personal, Reparaturen und Standort.

### 5.6 KfW-Zahlen sind Summen über viele Firmen
109.000 Übergaben und 114.000 Stilllegungen pro Jahr sind Schätzungen für den Mittelstand, keine Liste konkreter Firmen. Die regionale Verteilung ist ungleich; Hessen, Brandenburg und Baden-Württemberg haben die höchsten Anteile älterer Inhaber.

### 5.7 Die 1-Sterne-Methode sieht nur die Überlebenden (Survival Bias)
Wer nur Rezensionen liest, sieht die Kunden, die geblieben sind und sich beschweren. Die Kunden, die still gegangen sind, fehlen. Außerdem sind G2/Capterra-Rezensionen nicht repräsentativ für alle Nutzer. Die Methode findet Schmerz, nicht Zahlungsbereitschaft.

### 5.8 Chris Dixon ist eine rückblickende Erzählung
Die Beispiele PC, Web, Blogs und Open Source sind im Rückblick richtig. Die 2013 genannten Wetten Bitcoin, NoSQL, IoT, 3D-Druck und Kickstarter-Hardware sind gemischt ausgegangen. Das Signal ist nützlich, aber kein Prognosewerkzeug.

### 5.9 Hypnagogie: kleine Stichprobe, Laboraufgabe
49 Teilnehmer, drei Kreativitätsaufgaben, einen Tag. Das ist ein interessanter Effekt, aber kein Beweis, dass man damit Geschäftsideen findet. Die Studie misst Geschichten und divergentes Denken, nicht Markterfolg.

### 5.10 KI-Ideenmaschinen liefern Ähnliches
Ideabrowser, GummySearch und LLM-Prompts arbeiten auf denselben öffentlichen Daten. Wer dieselbe Quelle füttert, bekommt dieselben Ideen. Der Vorteil liegt nicht im Finden, sondern im **Prüfen** und im **Bauen**.

### 5.11 „Do things that don’t scale“ wird oft falsch gelesen
Paul Graham sagt nicht „baue absichtlich ineffizient“. Er sagt: Am Anfang musst du Nutzer persönlich holen. Airbnb ging in New York von Tür zu Tür; 30 Tage hätten über Erfolg oder Misserfolg entschieden. Das ist eine Vertriebsregel, keine Ausrede gegen Automatisierung.

### 5.12 Copycat ist kein Freifahrtschein
Wharton warnt: Modelle sind kulturell und rechtlich unterschiedlich empfindlich. Was in den USA funktioniert, kann in Deutschland an Mietrecht, Datenschutz oder Zahlungsgewohnheiten scheitern. Rocket hatte Erfolg, weil es exekutierte – nicht, weil Kopieren allein reicht.

### 5.13 Beliebte Mythen
- **„Die beste Idee gewinnt“** – nein, die Ausführung und der Vertrieb gewinnen (siehe Rocket, Bulk Mockup).
- **„Man braucht eine einzigartige Idee“** – nein, Copycat und Unbundling funktionieren.
- **„KI findet die Idee“** – nein, KI findet Muster; die Auswahl und der Verkauf bleiben menschlich.
- **„Spreadsheets sind tot“** – nein, die Tabelle ist oft der stärkste Konkurrent (Cummings).

---

## 6. Leseliste

1. **Paul Graham, „Do Things That Don’t Scale“ (2013)** – die beste kurze Erklärung, warum frühe Nutzerarbeit wichtiger ist als Skalierung.
2. **Chris Dixon, „What the smartest people do on the weekend …“ (2013)** – ein Satz, der eine ganze Suchstrategie erklärt.
3. **Andrew Parker, „The Spawn of craigslist“ (2010)** – die Landkarte des Unbundling, auch 16 Jahre später nützlich.
4. **Greg Isenberg, „The Ultimate Guide to Unbundling Reddit“ (2020)** – konkreteste Anleitung zum Community-Unbundling mit Zahlen.
5. **Greg Isenberg, „20 ways to spot what others miss“ (2025)** – die dichteste Liste praktischer Such-Hacks.
6. **Aytekin Tank, „Borrow it from 1-star reviews“ (2025)** – die beste Schritt-für-Schritt-Anleitung für Review-Mining.
7. **Codie Sanchez, „Main Street Millionaire“ (2024)** – warum langweilige Firmen die besseren Renditen liefern können.
8. **Stanford GSB, „2024 Search Fund Study“ (2024)** – die Zahlen zum Unternehmenskauf mit Investorengeld.
9. **Alex Rampell, „AI’s Second Order Effects“ (2024)** – die „tote Zone“ als Denkmodell für KI-Produkte.
10. **KfW Research, „Nachfolge im deutschen Mittelstand“ (2025/26)** – der deutsche Markt für Firmenübernahmen in Zahlen.

---

## 7. Quellenliste

| Nr. | URL | Lokaler Pfad |
|---|---|---|
| 1 | https://www.indiehackers.com/post/want-a-saas-idea-that-sells-borrow-it-from-1-star-reviews-e1144022b7 | `sources/E_ih_onestar.md` |
| 2 | https://www.gregisenberg.com/blog/find-winning-startup-ideas-from-ai-and-data | `sources/E_isenberg_20ways.md` |
| 3 | https://www.reddit.com/r/AppIdeas/comments/1q5mecg/i_analyzed_9300_i_wish_there_was_an_app_for_this/ | – |
| 4 | https://gummysearch.com/final-chapter | `sources/E_gummysearch_shutdown.md` |
| 5 | https://hn.algolia.com/ | – |
| 6 | https://www.indiehackers.com/post/tech/turning-a-freelance-gig-into-a-150k-yr-product-tDdZGZyiyNTztPfI2wkY | `sources/E_ih_freelance_product.md` |
| 7 | https://thegongshow.tumblr.com/post/345941486/the-spawn-of-craigslist-like-most-vcs-that-focus | `sources/E_parker_craigslist_unbundling.md` |
| 8 | https://davidcummings.org/2015/10/18/every-spreadsheet-shared-is-another-saas-app/ | – |
| 9 | https://latecheckout.substack.com/p/the-ultimate-guide-to-unbundling | `sources/E_isenberg_unbundling.md` |
| 10 | https://knowledge.wharton.upenn.edu/article/can-cloning-businesses-work-ask-rocket-internet/ | `sources/E_rocket_wharton.md` |
| 11 | https://www.ihk.de/dresden/hauptnavigation/recht-steuern/barrierefreiheitsstaerkungsgesetz/bfsg-pflichten-fuer-unternehmen-6397872 | `sources/E_bfsg_ihk.md` |
| 12 | https://www.bundesfinanzministerium.de/Content/DE/FAQ/e-rechnung.html | `sources/E_erechnung_bmf.md` |
| 13 | https://en.wikipedia.org/wiki/OneTrust | `sources/E_onetrust_wiki.md` |
| 14 | https://cdixon.org/2013/03/02/what-the-smartest-people-do-on-the-weekend-is-what-everyone-else-will-do-during-the-week-in-ten-years | `sources/E_cdixon_weekend.md` |
| 15 | https://www.startuparchive.org/p/elon-musk-explains-first-principles-thinking-and-uses-it-to-predict-80-decline-in-battery-prices | `sources/E_musk_firstprinciples.md` |
| 16 | https://a16z.com/ai-second-order-effects/ | `sources/E_a16z_second_order.md` |
| 17 | https://a16z.com/ai-turns-capital-to-labor/ | `sources/E_a16z_capital_labor.md` |
| 18 | https://www.cnbc.com/select/how-to-buy-a-business-codie-sanchez/ | `sources/E_codie_cnbc.md` |
| 19 | https://www.kfw.de/Über-die-KfW/KfW-Research/Nachfolge-im-deutschen-Mittelstand.html | `sources/E_kfw_nachfolge.md` |
| 20 | https://www.gsb.stanford.edu/faculty-research/case-studies/2024-search-fund-study | `sources/E_stanford_searchfund_2024.pdf` |
| 21 | https://trustmrr.com/stats | `sources/E_trustmrr_stats.md` |
| 22 | https://explodingtopics.com/blog/how-to-spot-trends | `sources/E_exploding_topics_how.md` |
| 23 | https://explodingtopics.com/about | `sources/E_exploding_about.md` |
| 24 | https://roadtovr.com/oculus-rift-news-bits-kickstarter-ends-at-2-4-million-two-new-games-pledge-support-for-rift-and-more/ | `sources/E_oculus_roadtovr.md` |
| 25 | https://adriselab.com/blog/meta-ad-library-competitor-analysis | `sources/E_meta_days_active.md` |
| 26 | https://zapier.com/blog/programmatic-seo/ | `sources/E_zapier_pseo.md` |
| 27 | https://plausible.io/blog/open-source-saas | `sources/E_plausible_oss.md` |
| 28 | https://news.mit.edu/2023/sleep-sweet-spot-dreams-creativity-0515 | `sources/E_mit_hypnagogia.md` |
| 29 | https://www.debono.com/Books/how-to-have-creative-ideas | `sources/E_debono_random.md` |
| 30 | http://music.hyperreal.org/artists/brian_eno/osfaq2.html | `sources/E_oblique.md` |
| 31 | https://fs.blog/inversion/ | `sources/E_inversion_munger.md` |
| 32 | https://spare-parts-3d.com/wp-content/uploads/2023/01/CASE-STUDY-3D-in-Petrochemical-signature-a-modifier-1-1.pdf | `sources/E_3d_spare_parts.md` |
| 33 | https://www.paulgraham.com/ds.html | `sources/E_pg_dont_scale.md` |
| 34 | https://ted.europa.eu/en/ | `sources/E_ted_tenders.md` |
| 35 | https://www.ideabrowser.com/ | – |
| 36 | https://www.google.com/maps | – |
| 37 | https://www.amazon.de/gp/movers-and-shakers | – |
| 38 | https://github.com/trending | – |
| 39 | https://huggingface.co/models | – |
| 40 | https://arxiv.org/ | – |

---

## 8. Anhang: Welche Methoden passen zu scout?

**Priorität 1 – täglich automatisch lesbar, klarer Text-Schmerz:**
M1 (Reviews), M2 (Reddit-Wünsche), M3 (Reddit-Audiences), M4 (Plugin-Reviews), M5 (HN), M7 (Upwork), M8 (Jobs), M16 (Gesetze), M27 (Trends), M28 (Kickstarter), M29 (Ad Library), M30 (SEO-Lücken), M31 (Amazon/Etsy), M32 (GitHub/HF/arXiv), M40 (TED).

**Priorität 2 – braucht Datenzugang oder Bewertung:**
M11 (Craigslist), M13 (Subreddits), M15 (Copycat), M23 (Boring Businesses), M24 (Nachfolge), M26 (Firmenmarktplätze), M38 (3D-Teile), M39 (Maps).

**Priorität 3 – menschlich, nicht automatisierbar:**
M6 (Interviews), M20 (First Principles), M22 (unendlich Geld), M33 (Hypnagogie), M34 (Zufallswort), M35 (Oblique), M36 (Inversion), M41 (persönliche Nutzerakquise).

**Empfehlung für den Agenten:** scout sollte nicht „Ideen“ sammeln, sondern **wiederkehrende Schmerzsätze mit Zähler**. Jede Idee braucht drei Felder: Quelle, Anzahl der unabhängigen Nennungen, vorhandene Zahlungsbereitschaft. Ohne diese drei ist es nur ein Satz aus dem Internet.

---

*Ende Dossier E. Alle Zahlen und Zitate wurden nach bestem Wissen aus den genannten Quellen übernommen; unsichere Stellen sind ausdrücklich markiert.*
