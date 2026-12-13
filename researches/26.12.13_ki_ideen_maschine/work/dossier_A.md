# Dossier A: Datenquellen zum Erkennen ungelöster Probleme und ungedeckter Nachfrage – Harvesting in DE/EU und global

Stand: 2026-12-13. Alle Zahlen mit Quelle. X = A.

## 1. Kurzfazit (was für eine Ideenmaschine zählt)

- **Die Nachfrage-Seite ist 2023–2026 teuer und instabil geworden, die Angebots- und Schmerz-Seite ist
  fast kostenlos.** Reddit hat den öffentlichen API-Zugang faktisch geschlossen, X hat Abos abgeschafft
  und rechnet pro Ressource ab, Amazon verlangt 10 Verkäufe für API-Zugang. Gleichzeitig sind
  Handelsregister (seit 08/2022), TED, Safety Gate, Insolvenzbekanntmachungen, GENESIS, Jobsuche,
  SMARD, MaStR, DWD, EPO OPS und GH Archive kostenlos und offen. Der Hebel liegt 2026 darin, die
  kostenlose Angebots-/Schmerz-Seite mit wenigen teuren Nachfrage-Signalen zu kreuzen.
- **Google Trends hat 2026 immer noch keine öffentliche API.** Die offizielle Trends-API ist seit
  24.07.2025 Alpha für wenige Tester, pytrends ist seit 17.04.2025 archiviert; nur die Trending-RSS
  und der Autocomplete-Endpunkt antworten noch, undocumented und ohne CORS
  [Quelle: https://cors.dev/guides/google-trends-api | sources/google_trends_dataforseo.md].
- **Reddit ist als Datenquelle für kommerzielle Produkte gestorben.** Neue Anträge für den öffentlichen
  API-Zugang endeten am 31.10.2026, RSS am 13.11.2026, Zugangsentzug ab 12.01.2027, Ende März 2027
  komplett; kommerzielle Preise sind nicht veröffentlicht. GummySearch (135.000 Nutzer) hat deshalb
  am 30.11.2025 aufgehört und schließt am 01.12.2026
  [Quelle: https://www.reddireach.com/blog/reddit-api-pricing | sources/reddit_gummysearch.md].
- **X ist pay-per-use:** $0,005 pro gelesenem Post, $0,010 pro User, $0,015 pro Post, $0,20 pro Post mit
  URL; Deckel 3 Mio. Post-Reads/Monat = rechnerisch $15.000/Monat
  [Quelle: https://docs.x.com/x-api/getting-started/pricing | sources/x_api.md].
- **Der EU Data Act ist die größte neue Geschäftschance der Liste:** Seit 12.09.2025 müssen
  Dateninhaber Nutzern ihre IoT-Daten unentgeltlich und in Echtzeit geben und auf Verlangen an Dritte
  weitergeben (FRAND, angemessene Vergütung, KMU nur Selbstkosten)
  [Quelle: https://www.bundesnetzagentur.de/DE/Fachthemen/Digitales/DataAct/DL/Factsheet2.pdf | sources/data_act.md].
- **Rechtlich ist Scraping 2026 in DE eher Klarheit als Verbot:** OLG Hamburg hat am 10.12.2025
  (5 U 104/24) § 44b UrhG auch für kommerzielle TDM-Datensätze bestätigt und die Anforderungen an
  einen maschinenlesbaren Nutzungsvorbehalt verschärft; der BGH verhandelte am 03.09.2026
  (I ZR 281/25), Entscheidung/EuGH-Vorlage offen
  [Quelle: https://anwaltskanzlei-ki.de/laion-verfahren-olg-hamburg-bestaetigt-text-und-data-mining-fuer-ki-trainingsdatensaetze-bgh-prueft-vorlage-an-den-eugh | sources/olg_hamburg_laion_2025.md].
- **Die etablierten Ideenfinder liefern Trends, keine Probleme.** Exploding Topics ($39/Monat,
  1,1 Mio. Trends), Glimpse ($99–299/Monat) und SparkToro ($150/Monat) liefern Nachfrage- und
  Audience-Daten; kein Anbieter verbindet Beschwerden, Regulierung, Insolvenzen und Ausschreibungen
  zu einem Problem-Radar. Genau diese Lücke ist der Bauplatz.

## 2. Rechtlicher Rahmen (was 2026 in DE/EU geht)

### 2.1 § 44b UrhG (TDM) und die LAION-Kette
- § 44b erlaubt automatisierte Analyse rechtmäßig zugänglicher Werke; bei online zugänglichen Werken
  ist ein Nutzungsvorbehalt nur wirksam, wenn er **maschinenlesbar** ist
  [Quelle: https://www.gesetze-im-internet.de/urhg/__44b.html | sources/urhg_44b.md].
- OLG Hamburg 10.12.2025: Download eines Fotos für einen KI-Trainingsdatensatz von § 44b gedeckt,
  auch bei kommerzieller Zielsetzung; offen blieb, ob das Training selbst TDM ist. Der Senat verlangt
  vom Rechteinhaber Darlegung und Beweis der Maschinenlesbarkeit nach dem Stand der Technik zum
  Nutzungszeitpunkt; ein natürlichsprachiger AGB-Vorbehalt ist nicht automatisch unwirksam, war hier
  aber nicht belegt. Revisionszulassung; BGH-Verhandlung 03.09.2026
  [Quelle: https://anwaltskanzlei-ki.de/laion-verfahren-olg-hamburg-bestaetigt-text-und-data-mining-fuer-ki-trainingsdatensaetze-bgh-prueft-vorlage-an-den-eugh | sources/olg_hamburg_laion_2025.md].
- Praktische Folge: Wer öffentliche Webinhalte für Analyse harvestet, sollte (a) robots.txt und
  maschinenlesbare Vorbehalte respektieren, (b) keine „digitalen Parallelarchive" anlegen, (c) Kopien
  löschen, wenn der Zweck entfällt. Genau diese drei Punkte nennt § 44b Abs. 2 und die
  OLG-Begründung [Quelle: https://itmedialaw.com/knowledge-base/web-scraping | sources/scraping_recht.md].

### 2.2 Scraping außerhalb des Urheberrechts
- Datenbankherstellerrecht (§§ 87a–87e UrhG): keine wesentliche Entnahme, keine wiederholte
  systematische Entnahme unwesentlicher Teile
  [Quelle: https://itmedialaw.com/knowledge-base/web-scraping | sources/scraping_recht.md].
- AGB können Scraping verbieten; der EuGH lässt das bei nicht geschützten Datenbanken zu (C-30/14,
  Ryanair/PR Aviation), der BGH sah im Screen Scraping eines Flugportals keine unlautere Behinderung
  (I ZR 224/12) – die Grenze verläuft also zwischen Vertragsbruch und Wettbewerb, nicht zwischen
  „erlaubt/verboten" [Quelle: https://itmedialaw.com/knowledge-base/web-scraping | sources/scraping_recht.md].
- DSGVO: öffentlich sichtbare personenbezogene Daten bleiben personenbezogen; Rechtsgrundlage
  (typisch Art. 6 Abs. 1 lit. f), Informationspflicht Art. 14, Schadensersatz Art. 82. Der BGH hat im
  Facebook-Scraping-Fall den bloßen Kontrollverlust als ersatzfähigen Schaden anerkannt
  (VI ZR 10/24) [Quelle: https://itmedialaw.com/knowledge-base/web-scraping | sources/scraping_recht.md].
- Bewertung: B2B-Daten (Firmen, Ausschreibungen, Patente, Anlagen) sind das rechtlich saubere
  Harvesting-Feld; Verbraucher-Bewertungen und Foren sind es nur aggregiert/anonymisiert.

### 2.3 EU Data Act (VO 2023/2854) – die eigentliche Chance
- Gilt seit 12.09.2025. Nutzer (Eigentümer, Mieter, Leasingnehmer) vernetzter Produkte haben Anspruch
  auf Produkt- und verbundene Dienstdaten: einfach, sicher, **unentgeltlich**, umfassend, strukturiert,
  maschinenlesbar, nach Möglichkeit kontinuierlich und in Echtzeit; Rohdaten, vorverarbeitete Daten und
  Metadaten; maschinelle **und** personenbezogene Daten
  [Quelle: https://www.bundesnetzagentur.de/DE/Fachthemen/Digitales/DataAct/DL/Factsheet2.pdf | sources/data_act.md].
- Nutzer können die Weitergabe an Dritte verlangen; Dritte (Reparatur, Wartung, Analyse) bekommen
  Zugang zu FRAND-Bedingungen und zahlen eine angemessene Vergütung; für Kleinstunternehmen, KMU und
  gemeinnützige Forschung nur Selbstkosten; Berechnung muss transparent sein
  [Quelle: https://www.bundesnetzagentur.de/SharedDocs/A_Z_Glossar_DataAct/G/Gegenleistung.html | sources/data_act.md].
- „Geschäftsgeheimnis-Handbremse" und Streitbeilegung bei der Bundesnetzagentur (auch über die Höhe
  der Vergütung) sind die zwei operativen Reibungspunkte
  [Quelle: https://www.bundesnetzagentur.de/DE/Fachthemen/Digitales/DataAct/DL/Factsheet2.pdf | sources/data_act.md].
- Stufen: Art. 3 Abs. 1 (Designpflichten für neue Produkte) nach 12.09.2026; Kapitel IV (unfaire
  Klauseln) ab 12.09.2027 auch für Altverträge
  [Quelle: https://www.cooley.com/services/practice/european-tech-regulation/data-protection-data-privacy/the-data-act | sources/data_act.md].
- **Geschäftschance konkret:** ein „Data-Act-Intermediär", der für Maschinenparks (Landmaschinen,
  PV-Speicher, Ladeinfrastruktur, Industriepumpen, Flotten) im Namen der Nutzer Daten bei Herstellern
  anfordert, normalisiert und Mehrwertdienste darauf verkauft. Der Dateninhaber darf nicht
  diskriminieren, der Nutzer darf wechseln, und die Vergütung ist verhandelbar – aber die
  Zugangsarchitektur (Antrag, Fristen, Format, Streitfall BNetzA) existiert 2026 noch nicht als
  Produkt.

### 2.4 Open Data / PSI
- Durchführungsverordnung (EU) 2023/138 (High-Value Datasets) gilt seit Juni 2024: Unternehmensdaten
  sollen kostenlos, maschinenlesbar und per API bereitstehen – für das Handelsregister war das im
  Oktober 2026 noch nicht umgesetzt
  [Quelle: https://mehr-b2b-neukunden.de/ratgeber/handelsregister-api | sources/handelsregister.md].
- Das Handelsregister selbst ist seit August 2022 kostenlos, aber nur als Einzelabruf, mit 60 Abrufen
  pro Stunde und ohne offizielle API
  [Quelle: https://mehr-b2b-neukunden.de/ratgeber/handelsregister-api | sources/handelsregister.md].
  Das ist die klarste offene Flanke im deutschen Datenmarkt: Pflicht zur Offenheit, kein Produkt.

## 3. Quellenfamilien im Detail

### 3.1 Nachfrage

**Google Trends / Keyword-Daten.** Signal: relatives Suchinteresse, Saisonmuster, Regionen.
Zugang: offizielle API nur Alpha (seit 24.07.2025, keine Preise, keine Termine); Trending-RSS
(`trends.google.com/trending/rss?geo=DE`) liefert 10 Trend-Suchen, Autocomplete liefert Themen, alle
weiteren Endpunkte sind undocumented, `/explore` antwortete 429; pytrends archiviert 17.04.2025
[Quelle: https://cors.dev/guides/google-trends-api | sources/google_trends_dataforseo.md].
Kosten: RSS/Autocomplete 0 €; DataForSEO $0,0027/Task (Standard) bzw. $0,011 (Live), 5 Keywords/Task,
$540 pro 1 Mio. Keywords [Quelle: https://dataforseo.com/pricing/keywords-data/google-trends | sources/google_trends_dataforseo.md].
Aktualität: Trends täglich, Keyword-Volumina monatlich. Recht: undocumented endpoints sind ein
Graubereich (keine AGB-Freigabe, kein CORS), DataForSEO als Vertragspartner ist der saubere Weg.
**Absolutes Volumen** gibt es nur über Google Ads Keyword Planner (Developer Token, Access Level,
strikte Rate-Limits, Cache empfohlen)
[Quelle: https://developers.google.com/google-ads/api/docs/keyword-planning/overview | sources/google_trends_dataforseo.md].

**Google Suggest.** Signal: was Menschen zu tippen beginnen, inkl. Problemformulierungen („wie
kündige ich …", „warum funktioniert … nicht"). Zugang: undocumented JSON-Endpunkt, 200 OK, kein Key,
kein CORS [Quelle: https://cors.dev/guides/google-trends-api | sources/google_trends_dataforseo.md].
Kosten 0. Recht: AGB von Google verbieten systematisches Auslesen – für Massenharvesting riskant,
für Stichproben üblich. Wert: 4 (beste billige Problemsprache), Risiko: mittel.

**Amazon.** Signal: Suchvorschläge, Produktrankings, Rezensionen, „often returned".
Zugang: Creators API (Nachfolger PA-API 5) verlangt Associates-Konto und **10 qualifizierende
Verkäufe in 30 Tagen**, startet mit 8.640 Calls/Tag, Speicherung nur 24 h, keine Bilder, kein
KI-Training ohne Zustimmung [Quelle: https://imisofts.com/blog/amazon-creators-api | sources/amazon_creators.md].
Scraping ca. $3–5 pro 1.000 Produkte (Apify), aber Amazon Conditions of Use verbieten Robots
[gleiche Quelle]. Kosten: faktisch Umsatzabhängigkeit statt Geld. Recht DE: AGB-Verstoß + § 87b-Risiko.
Wert: 3 (Rezensionen sind Gold, Zugang ist der Engpass).

**App-Store-Bewertungen.** Signal: Feature-Wünsche, Bugs, Wechselgründe, „1-Stern"-Cluster nach
Updates. Zugang: Apple-RSS-Feed für Kundenrezensionen ist 2026 noch erreichbar (kein Auth), offiziell
seit Jahren nicht dokumentiert; App Store Connect API nur für eigene Apps; Google Play ohne offizielle
API, nur Scraper [Quelle: https://www.replyargus.com/blog/app-store-reviews-rss-feed | sources/nachfrage_apis.md].
Kosten: 0–wenig. Aktualität: minütlich. Recht: undocumented Feed, ToS-Graubereich; öffentliche
Rezensionen sind DSGVO-relevant, wenn Autorennamen gespeichert werden.
Wert: 5 für B2C-SaaS/Copilot-Ideen, weil hier Problem und Wettbewerber zusammenfallen.

**Reddit.** Signal: die ehrlichste Problemsprache, Nischen-Foren, Kaufabsichten. Zugang: nur noch
genehmigte nicht-kommerzielle Apps (100 Queries/Minute ≈ 144.000/Tag), kommerziell nur per Vertrag;
öffentlicher Zugang endet März 2027
[Quelle: https://www.reddireach.com/blog/reddit-api-pricing | sources/reddit_gummysearch.md].
Kosten: kommerziell unbekannt (2023: $0,24/1.000 Calls, gilt nicht mehr). Recht: Vertrag nötig,
Scraping gegen AGB. Wert: 5 inhaltlich, 1 als Bauplan – diese Quelle ist für ein Startup 2026
verschlossen. Wer sie braucht, muss Reddit-Partner werden oder lizenzierten Datenhändler einkaufen.

**YouTube-Kommentare.** Signal: Produktkritik in Demo-/Review-Videos, „das fehlt mir"-Threads.
Zugang: YouTube Data API, Standardquota 10.000 Units/Tag, `commentThreads.list` verfügbar,
OAuth/Key nötig [Quelle: https://developers.google.com/youtube/data/reference/rest/v3/commentThreads/list | sources/nachfrage_apis.md].
Kosten: 0 innerhalb der Quota; Skalierung nur über Quota-Erhöhung (Antrag) oder mehrere Projekte.
Recht: Google-ToS erlauben Speicherung nur eingeschränkt (30-Tage-Regel für API-Daten, unbelegt im
Detail). Wert: 4.

**X/Twitter.** Signal: Echtzeit-Beschwerden, Produktlaunch-Reaktionen, Indie-Hacker-Diskurs.
Zugang: pay-per-use, Credits, keine Abos; Reads $0,001–0,010 pro Ressource, 3 Mio. Post-Reads/Monat
Deckel, Enterprise darüber [Quelle: https://docs.x.com/x-api/getting-started/pricing | sources/x_api.md].
Kosten: 1 Mio. Posts lesen = $5.000. Aktualität: Echtzeit. Recht: Vertrag/ToS, Weiterverbreitung
eingeschränkt. Wert: 3 (teuer, aber der beste Ort für „build in public"-Nachfrage).

**Hacker News.** Signal: technische Schmerzpunkte, „Ask HN: how do you …", Show-HN-Reaktionen.
Zugang: zwei freie, keylose APIs (Firebase + Algolia Search)
[Quelle: https://hn.algolia.com/api | sources/nachfrage_apis.md]. Kosten 0, Rate-Limits mild.
Recht: offene API, ToS-konform. Wert: 4 für Dev-Tools.

**Stack Overflow / GitHub Issues.** Signal: wiederkehrende technische Probleme, fehlende Features,
„workaround"-Threads. Zugang: Stack Exchange API v2.3, 300 Requests/Tag pro IP ohne Key; GH Archive
(stündliche Events seit 2011) als Dateien und BigQuery-Public-Dataset; GitHub REST 5.000/h
authentifiziert, 60/h anonym
[Quelle: https://api.stackexchange.com/docs/throttle | sources/nachfrage_apis.md].
Kosten: 0 (+ BigQuery-Query). Recht: offen. Wert: 5 für B2B-Dev-Tools, weil Issues = präzise
Anforderungsdokumente sind.

**Produktbewertungen (Trustpilot, Google Maps).** Signal: Serviceversagen, Erwartungsbruch.
Zugang: Trustpilot-API nur als Add-on für Business-Kunden, kein Self-Serve, kein öffentlicher Preis;
Google Places API wird pro SKU/Field-Mask abgerechnet, Speicherung der Inhalte stark begrenzt
(nur Place-ID unbegrenzt) [Quelle: https://developers.trustpilot.com/api-module-overview | sources/beschwerden_produkte.md].
Kosten: Trustpilot vierstellig/Jahr (unbelegt), Maps ab ca. $17–32/1.000 Place-Details (Größenordnung,
unbelegt). Recht: ToS + DSGVO. Wert: 3.

### 3.2 Schmerz und Beschwerden

**BaFin-Beschwerdestatistik.** Signal: wo Finanzprodukte systematisch scheitern. 2025: 46.400
Beschwerden (rund ein Drittel mehr als 2024), davon 14.285 über Versicherer, Schwerpunkt Kfz und
Kranken [Quelle: https://www.bafin.de/DE/die-bafin/publikationen-daten/statistiken/beschwerdestatistik/2025/2025.html | sources/bafin_schlichtung.md].
Zugang: PDF/HTML-Tabellen, kein API, jährlich. Kosten 0. Recht: offen. Wert: 4 als Priorisierungs-Signal
für FinTech/InsurTech.

**Schlichtungsstellen.** Signal: eskalierte Kundenkonflikte, also die teuersten Probleme.
2025: 146.446 Anträge (2024: 133.318; 2022: 104.645), 27 anerkannte Stellen, Versicherungsombudsmann
28.904 (+34 %), Universalschlichtungsstelle 6.058 (+77 %), Einigungsquote 86 %
[Quelle: https://immittelstand.de/2026/10/06/verbraucherschlichtung-146-446-antrge-im-jahr-2025-schlichtungsstellen-nennen-ki-werkzeuge-der-kundschaft-als-einen-treiber-des-zuwachses | sources/bafin_schlichtung.md].
Zugang: Jahresberichte (PDF), teils Tabellen; kein API. Kosten 0. Wert: 5, weil hier Branchen mit
struktureller Unzufriedenheit sichtbar werden (Reise, Energie, Versicherung, Rechtsdienstleistung).

**Verbraucherzentrale / Lebensmittelwarnungen.** Signal: Warnungen, Abmahnungen, Marktversagen.
Zugang: Web-Liste, kein offizielles API; Community-API für lebensmittelwarnung.de existiert
(bundesAPI) [Quelle: https://verbraucherzentrale.de/warnungen | sources/beschwerden_produkte.md].
Kosten 0. Wert: 3.

**Rückrufe (Safety Gate / RAPEX).** Signal: Produktsicherheitsversagen, neue Regulierungswellen.
Zugang: wöchentliche XML-Berichte frei, z. B.
`ec.europa.eu/safety-gate-alerts/api/download/weeklyReport/list/xml/de`, Beispiel Report-2026-48 vom
04.12.2026 [Quelle: https://ec.europa.eu/safety-gate-alerts/api/download/weeklyReport/list/xml/de | sources/beschwerden_produkte.md].
Kosten 0, wöchentlich, offen. Wert: 4 (Compliance-Produkte für Importeure/Händler).

**Gerichtsurteile.** Signal: Rechtsstreit als Beweis für ungelöste Marktprobleme (z. B. Scraping,
Kündigung, Abo-Fallen). Zugang: openJur (gemeinnützig, Volltext, seit 2008), rechtsprechung-im-internet,
Landesrecht-Datenbanken; kein offizielles API, Bulk nur per Crawl
[Quelle: https://openjur.org/ | sources/justiz.md]. Kosten 0. Recht: amtliche Texte
gemeinfrei (§ 5 UrhG), Datenbank als solche aber geschützt. Wert: 4.

**Bundestagspetitionen.** Signal: politisch aufgeladene Probleme mit Bürgerreichweite. Zugang: kein
Open Data, keine offizielle Schnittstelle (Stand 21.02.2026), nur Community-Scraper
[Quelle: https://norden.social/@datenschatz/116107552025353763 | sources/register_weitere.md].
Kosten 0. Recht: Scraping gegen Portal-AGB. Wert: 2 (verrauscht, aber Frühindikator für Regulierung).

### 3.3 Angebot und Wirtschaftsstruktur

**Handelsregister.** Signal: Gründungswellen, neue Wettbewerber, Branchencluster, Personen-Netzwerke.
Zugang: handelsregister.de kostenlos seit 08/2022, Einzelabruf, XML/PDF, 60 Abrufe/Stunde, keine
offizielle API [Quelle: https://mehr-b2b-neukunden.de/ratgeber/handelsregister-api | sources/handelsregister.md].
Kosten 0. Aktualität: täglich. Recht: § 9 HGB erlaubt Einsicht „zu Informationszwecken", Massenabruf
nicht; Commercial-Use unklar.
**OffeneRegister** bietet den Gesamtbestand als Open Data (CC BY 4.0), mit API über
db.offeneregister.de bzw. OpenCorporates [Quelle: https://offeneregister.de/ | sources/handelsregister.md].
Wert: 5 – das ist der beste kostenlose Wettbewerbs-Radar in DE, rechtlich aber nur über OffeneRegister
sauber.

**Unternehmensregister / Bundesanzeiger.** Signal: Bilanzen, Umsatz, Gewinn, Kapital, Krise.
Zugang: Online-Einsicht, keine offene Schnittstelle; Abschlüsse seit 2022 kostenlos einsehbar
[Quelle: https://www.unternehmensregister.de/de/so-gehts/kosten | sources/handelsregister.md].
Kosten 0 (Einsicht), Massenauswertung praktisch nur über Drittanbieter. Wert: 4.

**Insolvenzbekanntmachungen.** Signal: Zahlungsausfälle, freigewordene Kunden, distressed Assets.
Zugang: offizielle InsOConnect-API (kostenpflichtig, Preis auf Anfrage), Drittanbieter
(insolvenzmonitor, laut Anbieter ohne Key nutzbar; Apify-Scraper)
[Quelle: https://insoconnect.insolvenz-portal.de/ | sources/register_weitere.md].
Kosten: niedrig bis mittel. Aktualität: täglich. Recht: amtliche Bekanntmachung, DSGVO bei
Privatinsolvenzen. Wert: 4.

**Destatis GENESIS / Eurostat.** Signal: Makro-Nachfrage, Regionen, Branchenwachstum.
Zugang: GENESIS REST/JSON, kostenfrei und ohne Registrierung, DL-DE-BY 2.0; Eurostat REST/JSON-stat
kostenlos [Quelle: https://www.destatis.de/DE/Service/OpenData/genesis-api-webservice-oberflaeche.html | sources/destatis.md].
Wert: 3 (Kontext, kein Ideen-Signal).

**Marktstammdatenregister.** Signal: jede PV-Anlage, jeder Speicher, jede Windanlage in DE mit
Standort, Leistung, Inbetriebnahme. Zugang: Webdienst (Produktions-/Testendpunkt) kostenlos
[Quelle: https://www.marktstammdatenregister.de/MaSTrHilfe/subpages/webdienst.html | sources/register_weitere.md].
Wert: 5 für Energiewende-Geschäftsmodelle – diese Daten gibt es in keinem anderen Land so.

**Stellenanzeigen (BA Jobsuche).** Signal: welcher Skill gerade knapp ist, welche Firma skaliert.
Zugang: offizielle API, Client-ID/Key, kostenlos; 821.306 offene Stellen über die API abrufbar (2026)
[Quelle: https://jobsuche.api.bund.dev/ | sources/oeffentliche_apis.md]. Wert: 5 (Skills-Engpass =
automatisierbarer Schmerz).

**Ausschreibungen (TED, service.bund.de, DTAD).** Signal: öffentliche Nachfrage mit Budget, Anforderungen
als Lastenheft. Zugang: TED-Such-API anonym, Bulk-XML, RSS, Direktlinks – kostenlos; service.bund.de
RSS kostenlos; DTAD kommerziell [Quelle: https://ted.europa.eu/de/simap/developers-corner-for-reusers | sources/oeffentliche_apis.md].
Wert: 5 – ein Lastenheft ist ein validiertes Problem mit Zahlungsbereitschaft.

**Fördermittel.** Signal: wohin der Staat Geld lenkt (und was Antragsteller quält). Zugang:
Förderdatenbank-XML-Export, ca. 2.500 Programme, Open Data; Förderkatalog ca. 110.000 Einzelvorhaben
[Quelle: https://www.foerderdatenbank.de/FDB/Content/DE/FAQ/05-export-foerderdatenbank.html | sources/oeffentliche_apis.md].
Wert: 4.

**Patente (DPMA, EPO OPS, Google Patents).** Signal: technologische Frontier 3–7 Jahre vor dem Markt.
Zugang: EPO OPS kostenlos bis 4 GB/Woche, danach €2.800/Jahr; DPMA DEPATISnet/DPMAconnectPlus;
Google Patents Public Datasets in BigQuery (nur Query-Kosten)
[Quelle: https://www.epo.org/en/searching-for-patents/data/web-services/ops | sources/epo_ops.md].
Wert: 4.

### 3.4 Technologie-Frontier

**arXiv.** Signal: was in 12–24 Monaten als Produkt möglich ist. Zugang: API/Bulk (kostenlos, keine
Registrierung). Recht: arXiv-Lizenz je Paper (CC-BY, arXiv-perpetual, teils All Rights Reserved) –
Metadaten frei, Volltexte prüfen. Wert: 4.

**OpenAlex.** Signal: Forschungsfelder, Zitationsnetze, wer an was arbeitet. Zugang: REST, alle Daten
frei, API-Key kostenlos empfohlen (10× Budget), Volltext-Snapshots als Download
[Quelle: https://help.openalex.org/access/pricing/ | sources/openalex_hf.md]. Wert: 4.

**Semantic Scholar.** Signal: wie OpenAlex, plus TLDRs/Embeddings. Zugang: freie API mit Key, Rate-Limits
(unbelegt im Detail). Wert: 3.

**Hugging Face Hub.** Signal: welche Modelle/Datasets in Wochen explodieren. 2,91 Mio. Model-Repos,
866k öffentliche Datasets (Stand 2026)
[Quelle: https://huggingface.co/posts/PhysiQuanty/623765920517369 | sources/openalex_hf.md].
Zugang: Hub-API kostenlos, Downloads gratis. Wert: 4 (Trend-Frühindikator, kein Problem-Signal).

**Papers with Code → Hugging Face.** Am 24.07.2025 abgeschaltet, paperswithcode.com leitet auf
huggingface.co um, Nachfolger mit Meta angekündigt
[Quelle: https://www.linkedin.com/feed/update/urn:li:activity:7354483119762153472 | sources/openalex_hf.md].
Wert: 2 (Lücke, kein Signal).

**GitHub-Trends / GH Archive.** Signal: welche Repos in Stunden sterben/explodieren, Issue-Volumen.
Zugang: GH Archive kostenlos als Dateien + BigQuery; GitHub REST 5.000/h authentifiziert
[Quelle: https://gharchive.org | sources/grossdaten.md]. Wert: 5.

**Clinical Trials.** Signal: wo Pharma Geld in Lösungen steckt, die noch nicht zugelassen sind.
Zugang: ClinicalTrials.gov API v2 kostenlos, JSON/CSV, Bulk; EU CTIS öffentlich, aber ohne offene
Bulk-API (unbelegt) [Quelle: https://clinicaltrials.gov/data-api | sources/openalex_hf.md]. Wert: 3.

### 3.5 Physische Welt

- **Copernicus/Sentinel:** freie Satellitendaten über Sentinel Hub, openEO, OGC, S3; Fair-Share-Quoten
  pro Konto [Quelle: https://documentation.dataspace.copernicus.eu/APIs.html | sources/physische_welt.md]. Wert: 3.
- **OpenStreetMap:** Overpass API kostenlos, Faustregel ~10.000 Requests/Tag, ODbL (Share-Alike)
  [Quelle: https://wiki.openstreetmap.org/wiki/Overpass_API | sources/physische_welt.md]. Wert: 4 für
  Standort-/Logistik-Ideen.
- **DWD Open Data:** entgeltfrei seit DWD-Gesetz-Änderung 25.07.2017, opendata.dwd.de + CDC
  [Quelle: https://www.dwd.de/DE/leistungen/opendata/opendata.html | sources/physische_welt.md]. Wert: 3.
- **Mobilithek:** Verkehrs-/Fahrplandaten, teils gesetzliche Bereitstellungspflicht, standardisierte
  Schnittstellen [Quelle: https://mobilithek.info/search-and-use-data | sources/physische_welt.md]. Wert: 4.
- **SMARD:** Strommarktdaten, nach § 111d EnWG frei, API [Quelle: https://www.smard.de/home/datennutzung | sources/physische_welt.md]. Wert: 3.
- **AIS-Schiffsdaten:** MarineTraffic/Spire sales-only, kein freies Kontingent; offene Alternativen nur
  regional (Digitraffic Finnland, 52 Schiffe, Median-Positionsalter 65 s)
  [Quelle: https://dataimpulse.com/blog/marine-traffic-api/ | sources/beschwerden_produkte.md]. Wert: 3, teuer.

### 3.6 Großdaten

- **Common Crawl:** frei auf S3 (AWS Open Data), Kosten nur Requests/Egress/Athena
  [Quelle: https://commoncrawl.org/get-started | sources/grossdaten.md]. Wert: 2 (Rohmaterial, kein
  Signal; nur mit eigenem Klassifikator sinnvoll).
- **FineWeb (HF):** kuratierte, deduplizierte Crawl-Subsets, frei. Wert: 3 als Trainings-/Vergleichsbasis.
- **Wikipedia/Wikidata:** Dumps frei, Wikidata CC0, Wikipedia CC BY-SA
  [Quelle: https://www.wikidata.org/wiki/Wikidata:Database_download | sources/grossdaten.md]. Wert: 3
  (Strukturwissen, keine Nachfrage).

### 3.7 Bestehende Ideenfinder und was ihnen fehlt

| Tool | Preis 2026 | Datenbasis | Was fehlt |
|---|---|---|---|
| Exploding Topics | $39/Monat (Entrepreneur), 1,1 Mio. Trends | Suchtrends, Social, kuratiert | Trend ≠ Problem; Liste der Gewinner, nicht der Lücken |
| Glimpse | $0/$99/$299 pro Monat | Google Trends + Kanäle | nur Nachfrage, keine Angebots-/Schmerzdaten |
| SparkToro | $150/Monat, $450/Jahr | Clickstream, Audiences | Audience, nicht Bedarf |
| Similarweb | $125–649/Monat | Traffic/Clickstream | Wettbewerbsgröße, kein ungelöstes Problem |
| Crunchbase | Pro $49–99, Business $199+, API nur Sales (Median $20k/Jahr) | Finanzierungs-/Firmendaten | keine deutschen KMU, kein Schmerz |
| TrustMRR | öffentlich, Discovery-API | payment-verifizierter Umsatz, 15.000 Startups | nur digitale Micro-SaaS |
| IdeaBrowser | ~$1.499/Jahr | kuratierte Ideen + Trends | Expertenmeinung, nicht reproduzierbar |
| GummySearch | eingestellt (30.11.2025) | Reddit | Reddit-Zugang verloren |

Quellen: [https://explodingtopics.com/pricing | sources/ideation_tools.md],
[https://outlierkit.com/resources/glimpse-pricing/ | sources/ideation_tools.md],
[https://sparktoro.com/pricing | sources/ideation_tools.md],
[https://www.similarweb.com/pricing | sources/ideation_tools.md],
[https://enrich.chat/blog/crunchbase-api-pricing/ | sources/ideation_tools.md],
[https://trustmrr.com/llms.txt | sources/trustmrr.md],
[https://www.ideabrowser.com/pricing | sources/ideation_tools.md].

**Die gemeinsame Lücke:** Alle genannten Tools beantworten „was wächst?" oder „wer ist die Audience?".
Keines beantwortet „welches Problem ist unlösbar, wer zahlt dafür, und wer darf die Daten haben?".
Dafür braucht es drei Datentypen, die 2026 kostenlos sind (Beschwerden/Regulierung, Ausschreibungen,
Angebotsstruktur) plus einen teuren (Such-/Social-Nachfrage). Ein Produkt, das diese vier Ebenen
verknüpft und den rechtlichen Status jeder Quelle mitliefert, existiert nicht.

## 4. Tabelle: Quelle | Signal | Zugang | Kosten | Recht DE | Wert 1–5

| Quelle | Signal | Zugang | Kosten | Recht DE/EU | Wert |
|---|---|---|---|---|---|
| Google Trends (RSS/Autocomplete) | relative Suchnachfrage | undocumented Endpunkte, kein Key | 0 | Graubereich, kein CORS/keine AGB-Freigabe | 3 |
| Google Trends API (Alpha) | skalierte Suchnachfrage 5 Jahre | Antrag, wenige Tester | unbekannt | offiziell | 2 (nicht verfügbar) |
| DataForSEO Trends | Suchnachfrage | REST, Vertrag | $0,0027–0,011/Task | sauber (Vertrag) | 4 |
| Google Ads Keyword Planner | absolute Volumina, CPC | Developer Token + Access Level | 0 (Ads-Konto) | ToS-konform, Rate-Limits | 5 |
| Google Suggest | Problemsprache | undocumented JSON | 0 | AGB-Risiko bei Masse | 4 |
| Amazon (Creators API) | Such-/Kaufnachfrage, Rezensionen | Associates + 10 Verkäufe/30 Tage | 0, aber Umsatzhürde | ToS: 24h-Speicherung, kein KI-Training | 3 |
| App-Store-Bewertungen | Feature-Lücken, Bugs | Apple-RSS (undoc.), sonst Scraper | 0–niedrig | Graubereich; DSGVO bei Namen | 5 |
| Reddit | ehrlichste Problemsprache | nur genehmigt/nicht-kommerziell | kommerziell unbekannt | öffentlicher Zugang endet 03/2027 | 2 (5 inhaltlich) |
| YouTube-Kommentare | Produktkritik | Data API, 10.000 Units/Tag | 0 | Google-ToS, Speicherlimits | 4 |
| X API | Echtzeit-Reaktionen | pay-per-use Credits | $0,005/Post-Read; 3 Mio. Cap | Vertrag, Weiterverbreitung begrenzt | 3 |
| Hacker News | technische Schmerzpunkte | Firebase + Algolia, keylos | 0 | offen | 4 |
| Stack Exchange API | technische Probleme | REST, 300/Tag ohne Key | 0 | offen (CC BY-SA) | 4 |
| GH Archive / GitHub | Issues, Repo-Dynamik | Dateien + BigQuery; REST 5.000/h | 0 (+Query) | offen | 5 |
| Trustpilot | Serviceversagen | nur Business-Add-on | 4-stellig/Jahr (unbelegt) | ToS, DSGVO | 3 |
| Google Maps Rezensionen | lokale Qualität | Places API, SKU/Field-Mask | ~$17–32/1.000 (unbelegt) | ToS: Speicherung stark begrenzt | 3 |
| BaFin-Beschwerden | Finanzprodukt-Versagen | PDF/HTML, jährlich | 0 | offen | 4 |
| Schlichtungsstellen | eskalierte Konflikte | Jahresberichte PDF | 0 | offen | 5 |
| Safety Gate (RAPEX) | Produktsicherheit | XML wöchentlich | 0 | offen | 4 |
| openJur / rechtsprechung-im-internet | Rechtsstreit als Problemsignal | Web, kein API | 0 | amtliche Texte gemeinfrei | 4 |
| Bundestagspetitionen | politische Problemhitze | kein Open Data/API | 0 | Scraping gegen AGB | 2 |
| Handelsregister | Gründungen, Wettbewerber | Einzelabruf, 60/h | 0 | § 9 HGB, Massenabruf unzulässig | 3 (via OffeneRegister 5) |
| OffeneRegister | Gesamtbestand Firmen | Bulk + API, CC BY 4.0 | 0 | offen | 5 |
| Unternehmensregister/Bundesanzeiger | Bilanzen, Krisen | Online-Einsicht | 0 | offen, kein API | 4 |
| Insolvenzbekanntmachungen | Ausfälle, distressed Assets | InsOConnect (paid), Drittanbieter | mittel | amtlich, DSGVO bei Privat | 4 |
| GENESIS / Eurostat | Makro-Kontext | REST/JSON | 0 | DL-DE-BY 2.0 / offen | 3 |
| Marktstammdatenregister | Anlagen, Standorte, Leistung | Webdienst | 0 | offen | 5 |
| BA-Jobsuche | Skill-Engpässe, Skalierung | API mit Key | 0 | offen | 5 |
| TED / service.bund.de | Bedarf mit Budget | anonyme API, Bulk-XML, RSS | 0 | offen (EU) | 5 |
| Förderdatenbank | staatliche Geldflüsse | XML-Export | 0 | offen | 4 |
| EPO OPS / DPMA / Google Patents | Technologie-Frontier | REST, OAuth; BigQuery | 0 bis 4 GB/Wo, dann €2.800/J | Fair Use, offen | 4 |
| arXiv / OpenAlex | Forschung 12–24 Monate voraus | API, Snapshots | 0 | je Paper/Lizenz | 4 |
| Hugging Face Hub | Modell-/Dataset-Dynamik | API, Downloads | 0 | je Lizenz | 4 |
| ClinicalTrials.gov / CTIS | Pipeline, Studienbedarf | API v2 / Portal | 0 | offen | 3 |
| Copernicus | Erdbeobachtung | S3, openEO, OGC | 0 (Quoten) | offen | 3 |
| OpenStreetMap | Standort-/POI-Struktur | Overpass, ODbL | 0 | Share-Alike | 4 |
| DWD Open Data | Wetter/Klima | opendata.dwd.de, API | 0 | offen | 3 |
| Mobilithek | Verkehr, Fahrpläne | standardisierte Schnittstellen | 0 | teils Pflichtbereitstellung | 4 |
| SMARD | Strommarkt | API | 0 | § 111d EnWG frei | 3 |
| AIS (MarineTraffic/Spire) | Schiffsbewegungen | Sales | hoch, kein Free-Tier | Vertrag | 3 |
| Common Crawl | Web-Rohmaterial | S3 | 0 + AWS-Kosten | offen, ToS der Zielseiten beachten | 2 |
| Wikipedia / Wikidata | Strukturwissen | Dumps | 0 | CC BY-SA / CC0 | 3 |
| EU Data Act (Gerätedaten) | Verhalten, Auslastung, Fehler realer Geräte | Nutzeranspruch -> Dritter | Nutzer 0, Dritte FRAND | gesetzlicher Anspruch seit 12.09.2025 | 5 |

## 5. Überraschungen

1. **Der Data Act ist 2026 noch kein Markt, sondern eine Frist.** Das Zugangsrecht gilt seit
   12.09.2025, die Designpflichten für neue Produkte erst nach 12.09.2026, die Klauselkontrolle für
   Altverträge ab 12.09.2027 [Quelle: https://www.cooley.com/services/practice/european-tech-regulation/data-protection-data-privacy/the-data-act | sources/data_act.md].
   Wer jetzt die Intermediärs-Rolle baut, hat 12–24 Monate Vorsprung vor der Durchsetzungswelle.
2. **Nicht die Daten sind teuer, sondern der Zugang.** Reddit, X, Amazon und Trustpilot haben 2023–2026
   alle den Self-Serve-Zugang abgeschafft; gleichzeitig sind Handelsregister, TED, Safety Gate, MaStR,
   Jobsuche, GENESIS und Patente kostenlos. Der Wettbewerbsvorteil liegt 2026 im Portfolio der
   kostenlosen Quellen, nicht im Budget für die teuren.
3. **GummySearch starb nicht an Nachfrage, sondern an einer Lizenz.** 135.000 Nutzer, profitabel, und
   trotzdem zu – weil Reddit keinen kommerziellen Vertrag abschloss
   [Quelle: https://gummysearch.com/final-chapter | sources/reddit_gummysearch.md]. Das ist die
   Blaupause für das Risiko jedes Datenprodukts: die Quelle kann den Markt schließen.
4. **Der Verbraucherschlichtungs-Anstieg wird laut Bundesamt für Justiz von KI mitgetrieben.**
   146.446 Anträge 2025 (+10 %), Versicherungsombudsmann +34 %, Universalschlichtungsstelle +77 %;
   mehrere Stellen nennen KI-Formulierungshilfen als Ursache
   [Quelle: https://immittelstand.de/2026/10/06/verbraucherschlichtung-146-446-antrge-im-jahr-2025-schlichtungsstellen-nennen-ki-werkzeuge-der-kundschaft-als-einen-treiber-des-zuwachses | sources/bafin_schlichtung.md].
   KI erhöht also nicht nur die Produktivität, sondern die Zahl der Rechtsstreitigkeiten – ein neuer
   Markt für Unternehmen (KI-Abwehr, Fallprüfung, Vergleichsvorschlag).
5. **Google Trends ist 2026 schlechter zugänglich als 2019.** Offizielle API nur Alpha, pytrends
   archiviert, Kernendpunkt `/explore` liefert 429; nur Trending-RSS und Autocomplete antworten
   [Quelle: https://cors.dev/guides/google-trends-api | sources/google_trends_dataforseo.md].
6. **Der maschinenlesbare Vorbehalt ist ein Beweisproblem des Rechteinhabers, nicht des Scrapers.**
   OLG Hamburg: Maschinenlesbarkeit muss der Rechteinhaber darlegen und beweisen, Maßstab ist der Stand
   der Technik im Nutzungsjahr [Quelle: https://anwaltskanzlei-ki.de/laion-verfahren-olg-hamburg-bestaetigt-text-und-data-mining-fuer-ki-trainingsdatensaetze-bgh-prueft-vorlage-an-den-eugh | sources/olg_hamburg_laion_2025.md].
   Praktisch heißt das: Ein 2021 nicht maschinenlesbar erklärter Vorbehalt schützt 2026 nicht.
7. **Amazon verlangt keinen Geldbeitrag, sondern Umsatz.** 10 qualifizierende Verkäufe in 30 Tagen als
   Eintritt, 24-Stunden-Speicherlimit, kein KI-Training
   [Quelle: https://imisofts.com/blog/amazon-creators-api | sources/amazon_creators.md]. Ein
   Datenprodukt auf Amazon-Basis ist damit strukturell ein Affiliate-Produkt.
8. **TrustMRR ist die erste breite, payment-verifizierte Umsatzdatenbank** (15.000 Startups,
   > 115 Deals in 6 Monaten) und öffentlich per Discovery-API abrufbar
   [Quelle: https://trustmrr.com/llms.txt | sources/trustmrr.md]. Damit lässt sich erstmals
   „funktioniert diese Nische?" mit echten Stripe-Zahlen statt mit Screenshots beantworten.

## 6. Offene Fragen

1. Wie weit ist die BGH-Revision I ZR 281/25 (LAION) im Dezember 2026 – liegt eine EuGH-Vorlage vor,
   und mit welcher Frage? (Websuche ergab nur die Verhandlung vom 03.09.2026.)
2. Gibt es 2026/2027 eine offizielle Handelsregister-API nach VO (EU) 2023/138, und wer baut sie?
3. Preisniveau für Reddit-Kommerzializenz 2026/2027 – kein öffentlicher Preis auffindbar; jeder
   Businessplan mit Reddit-Daten braucht eine Annahme.
4. Wie viele Data-Act-Anträge sind seit 12.09.2025 bei der Bundesnetzagentur eingegangen, und wie
   viele Streitfälle betreffen die Vergütungshöhe? (Keine Statistik gefunden.)
5. Ist der Apple-Reviews-RSS-Feed 2027 noch da, oder folgt er Reddit? (Widersprüchliche Quellen 2026.)
6. Tatsächliche Preise für Trustpilot-API, Google Places Reviews at scale, MarineTraffic – alle
   sales-only, keine Listenpreise.
7. Ob der „Papers with Code"-Nachfolger von HF/Meta eine API bekommt, die Zitations- + Code-Daten
   verknüpft.
8. Deckt der Data Act auch Fahrzeugdaten im Umfang des geplanten „Access to Vehicle Data"-Rechtsakts,
   oder bleibt das eine separate Regelung? (Überschneidung unklar.)
