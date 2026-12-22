# Thema D: Werkzeuge, Plattform-Regeln und Strategien gegen Slop (Stand 22.12.2026)

Frage: Was gibt es gegen KI-Slop, und was taugt es für eine einzelne Person?
Alle Preise: abgerufen am 22.12.2026, wenn nichts anderes steht. Alle Quellen liegen lokal in `sources/` (Pfad hinter der URL).

## Kurzfassung (10 Sätze)

1. Der beste Schutz für Einzelne ist **nicht Erkennen, sondern Auswählen**: Quellen, die du kennst, statt Suchergebnisse und Feeds. (Schlussfolgerung aus den Befunden unten, nicht aus einer einzelnen Studie.)
2. Es gibt ein **echtes Lager von Suche/Feed-Filtern**: Kagi (SlopStop, Small Web), DuckDuckGo (KI-Bilder aus), Pinterest und TikTok (Regler "weniger KI"), uBlock/uBlacklist-Listen.
3. **Herkunftsnachweise (C2PA, SynthID)** helfen nur, wenn der Ersteller mitmacht. Metadaten werden oft entfernt. Für Text gibt es praktisch nichts, was ein Leser prüfen kann.
4. **Text-Detektoren**: Hersteller melden 95–99,98 %. Unabhängige Tests sind deutlich schlechter und fast alle auf Englisch. Pangram schneidet in Drittstudien am besten ab, aber die Studien sind klein und prüfen frühe Modellversionen.
5. Für **Deutsch** gibt es keine große, unabhängige Messung der kommerziellen Detektoren. Es gibt nur Herstellerzahlen, einen Test eines Konkurrenten (60 Texte) und einen kleinen Anbieter-Test.
6. **Anteil KI im Web**: Etwa die Hälfte der *neuen englischen Artikel* ist laut Graphite und Originality "überwiegend KI". Aber: In Google-Top-Treffern sind es nur etwa 14–19 %.
7. **LinkedIn** hat nach Originality den höchsten KI-Anteil (78–81 %), **Reddit** den niedrigsten (15–29 %).
8. Alle Anteilszahlen sind **Detektor-Schätzungen**, keine Messung der Wahrheit. Verschiedene Detektoren geben verschiedene Zahlen (Beispiel LinkedIn: 40 % bis 81 %).
9. Plattformen **dämpfen** Slop (Downranking, Demonetarisierung, Regler), sie **verbieten** ihn nicht.
10. Lücken stehen am Ende.

---

## 1. Suchmaschinen und Feeds

### 1.1 Kagi (bezahlte Suchmaschine)

- **SlopStop** gestartet am 12.11.2025: Nutzer melden Seiten, Bilder, Videos. Kagi prüft selbst, Meldungen werden meist innerhalb einer Woche abgearbeitet. [https://blog.kagi.com/slopstop] (sources/D_kagi_slopstop.md), [https://help.kagi.com/kagi/features/slopstop.html] (sources/D_kagi_slopstop_doc.md)
- **Regel**: Eine Domain gilt als "Slop", wenn sie überwiegend KI ist ("typischerweise mehr als 80 % der Seiten"). Dann wird sie **heruntergestuft, nicht entfernt**. Ist nur eine einzelne Seite KI auf einer gemischten Domain, wird sie nur markiert. Subdomains werden einzeln bewertet. [help.kagi.com/.../slopstop.html] (sources/D_kagi_slopstop_doc.md)
- **Bilder/Videos**: KI-Bilder und -Videos werden markiert und standardmäßig tiefer gereiht. Es gibt Filter "AI Images" und "AI Videos". Komplettes Ausblenden gibt es als Einstellung, die standardmäßig aus ist. [sources/D_kagi_slopstop_doc.md]
- Kagi will mit den Daten "den größten Datensatz von KI-Slop-Domains" bauen; Zugang zur Datenbank "soll bald geteilt werden" (Stand Nov 2025). Ob das passiert ist: nicht geprüft. [sources/D_kagi_slopstop.md]
- **Kagi Small Web**: kuratierte Liste persönlicher Blogs, Webcomics, YouTube-Kanäle. Seit 12.03.2026: Kategorien, Browser-Erweiterungen, Mobile Apps; "über 30.000 Sites". [https://blog.kagi.com/small-web-updates] (sources/D_kagi_smallweb.md)
- **Kostenloser RSS-Feed** der Small Web: `https://kagi.com/api/v1/smallweb/feed/` (Parameter `limit`). [https://help.kagi.com/kagi/api/smallweb.html] (sources/D_kagi_smallweb_rss.md) Die Liste der Quellen liegt offen auf GitHub: [https://github.com/kagisearch/smallweb] (nur in Suchtreffer gesehen, nicht lokal gespeichert).
- **Preis Kagi** (abgerufen 22.12.2026): Testphase 100 Suchen gratis; Starter 5 $/Monat (300 Suchen); Professional 10 $/Monat (unbegrenzt); Ultimate 25 $/Monat. [https://kagi.com/pricing] (sources/D_kagi_pricing.md)
- **Einordnung für Einzelne**: Wirkt nur, wenn man Kagi nutzt (ab 5 $/Monat). Qualität der Slop-Erkennung: **keine unabhängige Messung gefunden**. Es ist ein Community-Meldesystem, kein Algorithmus mit belegter Trefferquote.

### 1.2 Google

- **März 2024**: neue Spam-Regel "scaled content abuse": viele Seiten, die vor allem Rankings manipulieren, **egal ob Mensch, Automatik oder Mischung**. KI ist also nicht per se verboten; der Zweck zählt. [https://developers.google.com/search/blog/2024/03/core-update-spam-policies] (sources/D_google_spam2024.md)
- Google nennt als Ergebnis: **45 % weniger** minderwertige, unoriginelle Inhalte in den Ergebnissen (Erwartung vorher 40 %; Stand 26.04.2024). Das ist eine **Eigenangabe**, nicht unabhängig geprüft. [https://blog.google/products/search/google-search-update-march-2024] (sources/D_google_blog_mar2024.md)
- Spam-Update August 2025 gab es laut Suchtreffer von Search Engine Land ("Google August 2025 spam update done rolling out"); Seite ließ sich nicht abrufen, Details nicht geprüft. [http://searchengineland.com/google-august-2025-spam-update-done-rolling-out-461560]
- **Unabhängiger Hinweis**: Graphite fand, dass 86 % der in Google gerankten Artikel von Menschen stammen (14 % KI), bei ChatGPT/Perplexity-Zitaten 82 % Mensch. [https://graphite.io/research/ai-content-in-search-and-llms] (sources/D_graphite_search.md) Originality: 19,1 % der 1.687 geprüften Top-20-Treffer (500 Fragen, 17.08.2026) "Likely AI" gegenüber 46 % in Common Crawl. [https://originality.ai/blog/dead-internet-tracker-september] (sources/D_originality_deadinternet.md) Beide Firmen verkaufen SEO- bzw. Detektor-Produkte (Interessenlage).

### 1.3 DuckDuckGo

- Seit 18.07.2025 Einstellung "KI-Bilder ausblenden" (Bilder-Tab-Filter, Einstellungen, Browser). Wer ganz ohne KI sucht: `noai.duckduckgo.com`. [https://duckduckgo.com/duckduckgo-help-pages/results/how-to-filter-out-ai-images-in-duckduckgo-search-results] (sources/D_ddg.md); Datum: [https://techcrunch.com/2025/07/18/duckduckgo-now-lets-you-hide-ai-generated-images-in-search-results] (nur Suchtreffer)
- **Methode**: öffentliche Listen, vor allem die **uBlockOrigin & uBlacklist HUGE AI Blocklist** (manuell gepflegt). DDG sagt selbst: "nicht vollständig". [sources/D_ddg.md] Es ist also eine **Domain-Liste, keine Bild-Erkennung**.
- Kostenlos.

### 1.4 YouTube, Meta, TikTok, Pinterest, LinkedIn

| Plattform | Was | Datum | Quelle |
|---|---|---|---|
| YouTube | Monetarisierungs-Regel "repetitious" heißt jetzt "**inauthentic content**" (massenhaft/wiederholend). YouTube sagt: nur "kleines Update", KI-Hilfe bleibt erlaubt, wenn Regeln erfüllt sind. Wirkt auf Geld, nicht auf Sichtbarkeit. | 15.07.2025 | [support.google.com/youtube/answer/1311392] (sources/D_yt_monetization.md); [theverge.com/news/703772/...] (sources/D_yt_verge.md) |
| Meta (Facebook/Instagram) | "AI info"-Label bei Erkennung von **C2PA/IPTC-Signalen** oder Selbstangabe. Realistische KI-Inhalte ohne Label werden aus **Empfehlungen** ausgeschlossen, bis ein Label gesetzt ist. Pflicht-Offenlegung auch für fotorealistische KI-Bilder. | Grundlage 04/2024, Erweiterung später (Datum der Erweiterung im Text nicht genannt) | [about.fb.com/news/2024/04/...] (sources/D_meta_label.md); [creators.instagram.com/blog/evolving-our-approach-to-labeling-ai-generated-content] (sources/D_meta_ig_label.md) |
| TikTok | **Regler** für KI-Anteil im For-You-Feed (Einstellungen > Inhaltspräferenzen > Themen verwalten). Testet unsichtbares Wasserzeichen. TikTok räumt ein: C2PA-Labels gehen bei Re-Upload/Bearbeitung verloren. | 18.11.2025 | [techcrunch.com/2025/11/18/tiktok-now-lets-you-choose-...] (sources/D_tiktok_tc.md) |
| Pinterest | "Weniger GenAI"-Regler pro Kategorie (Kunst, Beauty, Mode, Deko, Architektur, Sport u. a.); Food & Drink kam 12.12.2025 dazu. GenAI-Labels bei erkannten Bildern. Pinterest nennt "57 % des Online-Materials sind GenAI" mit Fußnote; die Quelle der Fußnote im Text nicht ersichtlich, **ungeprüft**. | 16.10.2025 | [newsroom.pinterest.com/news/pinterest-rolls-out-new-tools-...] (sources/D_pinterest.md) |
| LinkedIn | "Seems like AI slop"-Button, neue Klassifikatoren. LinkedIn nennt 94 % Treffer ("correct identification"/"precision"), ohne Falsch-Positiv-Rate und Testdaten. Über eine Million Nutzer nutzten den Button in zwei Wochen; 40 % weniger Aufrufe für als Slop eingestufte Posts (intern, ohne Methode). | Mai–Okt 2026 | Sekundärquelle: [https://linkedinformatpro.com/en/blog/linkedin-ai-content] (sources/D_linkedin_studies.md); Bestätigung des Buttons: [https://originality.ai/blog/ai-content-published-linkedin] (sources/D_originality_linkedin.md) |

**Fazit**: Plattformen setzen auf **Selbstangabe + Metadaten-Signale + Herunterstufen**. Wer gezielt täuscht, entfernt die Signale. Das ist die zentrale Schwäche (siehe 2).

### 1.5 Browser-Erweiterungen und Listen

- **uBlockOrigin / uBlacklist "HUGE AI Blocklist"**: von Hand gepflegte Listen von Seiten mit KI-Bildern; Varianten "nuclear" (strenger), Hosts-Liste. Wird auch von DuckDuckGo genutzt. [https://github.com/laylavish/uBlockOrigin-HUGE-AI-Blocklist] (sources/D_ublock_huge_ai.md)
- **AiBlock / AiSList** für YouTube: Community-Liste, laut Webseite **12.826 gesperrte Kanäle**, 6 Mitwirkende (Stand der Seite unbekannt). [https://aisloplist.com/] (sources/D_aislop_yt.md)
- **Pangram Feed Scanner** (Chrome, Firefox): scannt automatisch Text auf X, LinkedIn, Substack, Medium, Reddit und Bilder; Teil des Pangram-Abos. [https://www.pangram.com/solutions/chrome-extension] (sources/D_pangram_ext.md)
- Übersichtsartikel "11 Tools to filter AI content" (Kitsuvo) nur als Suchtreffer gesehen: [https://kitsuvo.com/blog/best-tools-to-filter-ai-generated-content-from-search] — nicht geprüft.
- **Grenze**: Listen erfassen bekannte Domains/Kanäle. Neue Slop-Seiten entstehen schneller als Listen wachsen (Schlussfolgerung; kein Beleg für die Wachstumsrate gefunden).

---

## 2. Herkunftsnachweis: C2PA und SynthID

### C2PA / Content Credentials

- Offener Standard: signierte "Manifeste" an Datei gebunden (Kamera, Handy, Editor, KI-Dienst). Spätere Editoren können Einträge hinzufügen. [https://www.edps.europa.eu/our-work/our-role-technology-monitoring/techsonar/digital-content-provenance-and-authenticity_en] (sources/D_c2pa_edps.md; Datenschutzbeauftragter der EU, TechSonar 2026–2027)
- **Stand laut EDPS**: Kamera- und Handyhersteller führen Signierung ein; Plattformen beginnen, Credentials zu lesen. Gesetze (EU-AI-Act, Kalifornien) verlangen maschinenlesbare Markierung von KI-Ausgaben. [sources/D_c2pa_edps.md]
- **Grenzen laut EDPS**: Lücken bei alten Geräten/Tools, uneinheitliche Umsetzung, "weit verbreitetes **Entfernen der Metadaten durch Plattformen**", kleine Akteure ohne Anreiz. Coverage "spärlich oder inkonsistent". [sources/D_c2pa_edps.md]
- TikTok bestätigt das: Labels gehen bei Re-Upload verloren. [sources/D_tiktok_tc.md]
- C2PA sagt nichts über Wahrheit oder Qualität, nur über Herkunft/Bearbeitung (EDPS zitiert die Spezifikation: keine "Werturteile"). [sources/D_c2pa_edps.md]
- **Wichtig für Text**: C2PA ist vor allem für Bild/Video/Audio und Dokumente gedacht; ein Leser bekommt bei normalem Webtext kein Credential. (Schlussfolgerung; die EDPS-Seite nennt "einschließlich Dokumente".)
- Kritische Berichte nur als Suchtreffer gesehen, nicht gelesen: RAND "Overpromising on Digital Provenance and Security" (Juni 2025) [http://www.rand.org/pubs/commentary/2025/06/overpromising-on-digital-provenance-and-security.html]; World Privacy Forum, Bericht zu C2PA [https://worldprivacyforum.org/media/documents/c2pa_report.pdf] (sources/D_c2pa_wpf.md, enthält u. a. Kapitel "Metadata Stripping and Removal").

### SynthID (Google)

- **Unsichtbares Wasserzeichen** für Bild, Audio, Video und Text. Text: wird beim Erzeugen in die Wortwahl eingebaut. [https://deepmind.google/blog/watermarking-ai-generated-text-and-video-with-synthid] (sources/D_synthid_deepmind.md)
- **Stärke (Google-Angabe)**: hält Zuschneiden, Änderung einzelner Wörter und milde Umschreibung aus.
- **Grenze (Google-Angabe)**: Bei **gründlichem Umschreiben oder Übersetzen** sinkt die Sicherheit stark; schützt nicht vor entschlossenen Angreifern. [sources/D_synthid_deepmind.md]
- **SynthID Detector** (Portal) ist für alle geöffnet; erkennt Bild/Video/Audio von Google und Partnern (genannt: OpenAI, NVIDIA, Kakao, "bald Apple"). [https://deepmind.google/models/synthid] (sources/D_synthid_model.md)
- FAQ: "Das ist **kein allgemeiner KI-Detektor**", nur Medien der Partner. [https://synthid.com/faq] (nur Suchtreffer-Text; Seite lokal leer)
- Fazit: Nur nützlich, wenn der Erzeuger das Wasserzeichen einbaut. Text von anderen Modellen (z. B. Open-Source) bleibt unmarkiert.

---

## 3. Erkennungs-Tools für Einzelne

### 3.1 Wichtigste Befunde zur Genauigkeit

**a) Weber-Wulff et al. 2023** (HTW Berlin u. a.): 14 Werkzeuge getestet (12 öffentlich, 2 kommerziell: Turnitin, PlagiarismCheck). Ergebnis: "weder genau noch zuverlässig". [https://arxiv.org/abs/2306.15666] (sources/D_weberwulff.txt, PDF sources/D_weberwulff.pdf); Springer-Fassung: [https://link.springer.com/article/10.1007/s40979-023-00146-z]
- Alle unter 80 % Genauigkeit, nur 5 über 70 %.
- Etwa **20 %** der KI-Texte wurden als menschlich eingestuft; nach Überarbeitung/Umschreiben etwa **50 %**.
- Falsch-Positiv-Rate von 0 % (Turnitin) bis 50 % (GPT Zero); Falsch-Negativ-Rate von 8 % (GPT Zero) bis 100 % (Content at Scale).
- Wichtig: Test mit **ChatGPT 2023**; Texte lagen auf Englisch (nicht-englische Originale wurden maschinell übersetzt, u. a. aus dem Deutschen). Es ist **kein Deutschtest**. Die Tools sind inzwischen neu.

**b) Univ. Chicago (Becker Friedman Institute), Jabarian & Imas, Sept. 2025**: vergleicht Pangram, Originality.ai, GPTZero, RoBERTa auf großen Textsammlungen (menschliche Texte vor 2020). [https://bfi.uchicago.edu/working-papers/artificial-writing-and-automated-detection] (sources/D_pangram_bfi.md). Zahlen laut **Pangram-Zusammenfassung** (Hersteller, nicht die Studie selbst):

| Tool | Falsch-Neg. (angepasste Schwelle) | nach "Humanizer" StealthGPT | Falsch-Pos. |
|---|---|---|---|
| Pangram | 0,14 % | 0,87 % | 0,10 % |
| Originality.ai | 0,49 % | 4,7 % | 0,46 % |
| GPTZero | 1,4 % | 56 % | 0,72 % |
| RoBERTa | 14 % | 50 % | 57 % |

[https://www.pangram.com/blog/third-party-pangram-evals] (sources/D_pangram_thirdparty.md). Getestet wurde eine **frühe Pangram-Version**. Zahlen sind gewichtete Mittel, aus der Studie berechnet.

**c) Weitere Drittstudien (laut Pangram-Sammlung)** [sources/D_pangram_thirdparty.md]:
- VUB Brüssel (Van Vlasselaer u. a., 160 Arbeiten, Nicht-Muttersprachler): vollständig KI erkannt: Pangram 97,5 %, Turnitin 0 %, Copyleaks 0 %, GPTZero 0 %; Falsch-Positive bei allen 0 von 40.
- Univ. Maryland (ACL 2025): Pangram 100 % bei reinem KI-Text, 90 % bei "humanisiertem", 2 % Falsch-Positive; Experten-Mehrheit 98,9 %.
- Die Sammlung stammt vom Hersteller (Auswahl möglich).

**d) Unabhängige Einordnung der Pangram-Zahlen**: Epoch AI (Juli 2026) fand 0 Falsch-Positive in 495 menschlichen Texten (Pangram 3.3.2); Obergrenze 0,54 %. Mit 495 Texten kann man 1 zu 10.000 nicht prüfen. Nature (Aug. 2026) laut Olive: Wenn Menschentexte durch KI stark verändert wurden, nannte Pangram 41 % davon "ganz menschlich". [https://olive.is/news/is-pangram-accurate] (sources/D_olive_pangram.md). Nature-Seite selbst nicht abrufbar (HTTP 406).

**e) Hadra et al. 2026** (Int. J. Educational Integrity, 192 englische Texte): Gesamtgenauigkeit Originality.ai 69 %, Turnitin 61 %. Nur **sekundär** über [https://manuskriptmentor.com/blog/ki-detektor-vergleich] (sources/D_manuskriptmentor.md); Originalseite nicht abrufbar. Dort auch: Paustian 2024, Falsch-Positive auf Studententexten: GPTZero 15,6 %, Originality 17,6 %, Winston AI 45,8 %, ZeroGPT 9,8 % (nur sekundär, nicht gegen Original geprüft).

**f) Gegen-Beleg zur Robustheit**: NAACL 2025 (Tufts, Zhao, Li): Selbst bei Detektoren wie Binoculars oder Fast-DetectGPT reichen "moderate" Gegenmaßnahmen, um die Erkennung deutlich zu senken. [https://aclanthology.org/2025.findings-naacl.271] (sources/D_naacl_detectors.md)

### 3.2 Tabelle der Tools

Preise in USD, abgerufen 22.12.2026, wenn nicht anders vermerkt. "Genauigkeit" = was **unabhängig** belegt ist; Herstellerzahlen sind markiert (H).

| Tool | Methode | Preis (Einzelperson) | Belegte Genauigkeit | Deutsch | Quelle |
|---|---|---|---|---|---|
| **Pangram** (Text 4.1, Okt. 2026; Bild, Video) | trainiertes Modell (Sprachmodell-Backbone), 4 Klassen seit 3.0 (Dez. 2025) | Individual 20 $/Monat nach 7 Tagen gratis; 300.000 Wörter/Monat; Pro 65 $/Monat; API 0,05 $/100 Wörter | Beste Werte in Drittstudien (siehe 3.1 b–d), aber klein/frühe Version; Misses bei stark bearbeitetem Text (41 %, Nature via Olive) | **Ja** (24 Sprachen in Modellkarte). H: Genauigkeit DE 99,44 % (Amazon-Rezensionen), 99,95 % (Wikipedia); Falsch-Pos. DE 0,0052 % (FineWeb2) | [pangram.com/pricing] (sources/D_pangram_pricing.md); [pangram.com/de/research/model-card/pangram-4-1] (sources/D_pangram_modelcard.md); [pangram.com/de/blog/pangram-text-multilingual] (sources/D_pangram_multiling.md); [the-decoder.de/neuer-pangram-3-0-...] (sources/D_decoder_pangram3.md) |
| **GPTZero** | Klassifikator; Satz-/Absatz-Ebene | Preisseite lokal ohne lesbare Preise; Sekundärquelle (Juni 2026): gratis (10.000 Wörter/Monat), ab ~15 $/Monat | Weber-Wulff 2023: Falsch-Pos. bis 50 %; Chicago: 56 % Falsch-Neg. nach Humanizer; Paustian: 15,6 % Falsch-Pos. (sek.) | **Ja** (seit Mai 2025). H: DE Genauigkeit 98,9 %, Falsch-Pos. 0,62 % (Modell 3.2m, Eigenbenchmark) | [gptzero.me/news/multilingual-detection-update-german-portuguese] (sources/D_gptzero_german.md); [gptzero.me/pricing] (sources/D_gptzero_pricing.md); [sources/D_manuskriptmentor.md] |
| **Originality.ai** | Klassifikator, "15 % AI Allowance" | Gratis: einmalig 10.000 Wörter; Pro 12,95 $/Monat (jährlich) bzw. 14,95 $/Monat (monatlich), 200.000 Wörter/Monat | Chicago: sehr gut vor Humanizer (FPR 0,46 %), bei Schwellen-Begrenzung schlechter (Falsch-Neg. 10 %); Hadra 2026: 69 % Gesamt (sek.) | 30+ Sprachen laut Hersteller (nur sek. belegt) | [originality.ai/pricing] (sources/D_originality_pricing.md); [sources/D_pangram_thirdparty.md] |
| **Copyleaks** | Klassifikator | Personal 13,99 $/Monat (jährlich), 16,99 $/Monat (monatlich), 25.000 Wörter/Monat; Stand 29.11.2026 laut Drittseite | VUB-Studie: 0 % bei komplett KI-Arbeiten, 32,5 % bei Hybrid; Hersteller nennt >99 %. Hersteller-Seite zur Testmethode lokal leer | Ja (30+ Sprachen laut Hersteller) | [humanizernerd.com/detectors/copyleaks/pricing] (sources/D_copyleaks_pricing_hn.md); [sources/D_pangram_thirdparty.md] |
| **ZeroGPT** | Klassifikator | Gratis; bezahlte Pläne (Preise lokal nicht lesbar) | Weber-Wulff 2023: im Mittelfeld; Deutscher Mini-Test: 22/40, 7 von 20 Menschtexten fälschlich KI (inkl. Marie-Curie-Lexikonartikel 96,6 %) | Ja (Oberfläche und Sprachen) | [zerogpt.com/pricing] (sources/D_zerogpt_pricing.md); [walterwrites.ai/de/ki-detektor-benchmark/] (sources/D_de_walterwrites.md) |
| **Turnitin** | Klassifikator, nur Hochschul-Lizenz | nicht für Einzelne | Weber-Wulff: 0 % Falsch-Pos.; Hadra 2026: 61 % (sek.); VUB: 0 % bei vollständig KI | seit Okt. 2026 laut Sekundärquelle | [sources/D_weberwulff.txt]; [sources/D_manuskriptmentor.md] |
| **Binoculars** (Open Source, ICML 2024) | Zero-Shot: Vergleich zweier verwandter Sprachmodelle, kein Training | kostenlos; Code auf GitHub; Demo auf Hugging Face; braucht Rechenleistung für zwei Modelle | Paper (H): >90 % erkannt bei 0,01 % Falsch-Pos., Englisch. NAACL 2025: durch einfache Umschreibe-Tricks deutlich schwächer | **Nicht für Deutsch belegt**. Statistische GPT-2-Detektoren erreichen ausserhalb Englisch nur ~0,54 AUC (Sloptotal, Hobbyprojekt) | [github.com/ahans30/Binoculars] (sources/D_binoculars.md); [arxiv.org/abs/2401.12070] (sources/D_binoculars_paper.md); [sources/D_naacl_detectors.md]; [sloptotal.com/research/multilingual-ai-detection-14-languages/] (sources/D_sloptotal_multiling.md) |
| **Open-Source-Modelle (Hugging Face)** | trainierte Klassifikatoren (z. B. Desklib, ReMoDetect) | kostenlos | Sloptotal (14 Sprachen, 1.831 Texte, nicht begutachtet): englisch-lastige Modelle fallen auf AUC 0,731; nur ReMoDetect bleibt über 0,84 in jeder Sprache | gemischt; Deutsch im Test enthalten, Einzelwerte nicht ausgewertet | [sources/D_sloptotal_multiling.md] |
| **Walter Writes Detektor** | Klassifikator (Anbieter ist auch "Humanizer") | nicht erhoben | 40/40 im Kernbenchmark (eigener Test, Interessenkonflikt) | Ja | [sources/D_de_walterwrites.md] |
| **ZeroTell** | Klassifikator | nicht erhoben | eigener Test: DE Falsch-Pos. 2,2 %, Trefferquote 89,2 % (schwächste Sprache neben Chinesisch) | Ja | [zerotell.com/blog/ai/ai-detection-in-other-languages] (sources/D_zerotell.md) |

### 3.3 Deutsch: Was belegt ist

- **Keine große, unabhängige, begutachtete Messung** der kommerziellen Detektoren auf deutschem Text gefunden. Eine deutsche Übersicht sagt dasselbe: "für Deutsch fehlt bis heute eine belastbare unabhängige Messung" (Stand Juni 2026). [sources/D_manuskriptmentor.md]
- **Herstellerzahlen (H)**: Pangram DE 99,44 % / 99,95 %; GPTZero DE 98,9 % bei 0,62 % Falsch-Pos. [sources/D_pangram_multiling.md], [sources/D_gptzero_german.md]. GPTZero nennt in seinem eigenen Vergleich Copyleaks mit 6,12 % und Originality mit 14,1 % Falsch-Pos. (Mehrsprachiger Eigenbenchmark mit 1.000 Texten). Das ist Werbung.
- **Test eines Konkurrenten (Walter Writes, 15.06.2026, 60 deutsche Texte, 12.06.2026 gemessen)**: Kern (20 Mensch + 20 KI): Walter 40/40, **GPTZero 39/40**, **ZeroGPT 22/40**. Falsch-Positive: GPTZero 0/20, ZeroGPT 7/20. Bei zweifach umgeschriebenen KI-Texten sehen alle drei schlecht aus (hohes Signal: Walter 7, GPTZero 3, ZeroGPT 1 von 20). Kleine Stichprobe, Interessenkonflikt. [sources/D_de_walterwrites.md]
- **Kleine Anbieter-Messung (ZeroTell)**: Deutsch ist die Sprache mit gleichzeitig mehr Falsch-Positiven (2,2 %) und mehr Verpassern (Trefferquote 89,2 %). [sources/D_zerotell.md]
- **Mehrsprachiger Open-Source-Test (Sloptotal, Nov. 2026)**: englische Detektoren fallen außerhalb Englisch stark ab. [sources/D_sloptotal_multiling.md]
- **Mein Fazit (Schlussfolgerung)**: Pangram und GPTZero sind die plausibelsten Kandidaten für Deutsch, weil beide Deutsch ausdrücklich trainieren und GPTZero im einzigen unabhängigen deutschen Mini-Test gut abschnitt. **Beleg für echte Zuverlässigkeit fehlt.** Ergebnis immer als Hinweis behandeln, nicht als Beweis.
- Zu deutschen Hochschul-Tools (Studytexter-Vergleich, "Detectora"-Test) nur Suchtreffer, wegen Interessenkonflikt nicht ausgewertet.

### 3.4 Was taugt das für einen Einzelnen?

- **Gut**: Zur Stichprobe ("Ist dieser lange Artikel/Post wohl KI?") bei **längeren, unbearbeiteten Texten**. Pangram-Erweiterung (20 $/Monat) scannt Feeds automatisch.
- **Schlecht**: Kurze Texte, bearbeitete/humanisierte Texte, Übersetzungen, Nicht-Muttersprachler (Falsch-Positive), Deutsch ohne unabhängigen Beleg.
- **Rechnung** (Olive): Bei 1 zu 10.000 Falschalarm trifft es bei 120 Texten selten; bei 1 % (Turnitin-Angabe 2023) bei 75.000 Texten ca. 750 falsche Verdächtigungen (Vanderbilt-Rechnung 2023). [sources/D_olive_pangram.md]
- **Die Frage ist anders**: Ein Detektor sagt "KI-ähnlich", nicht "schlecht". Gute KI-gestützte Texte und schlechte Menschentexte gibt es. Für Qualität brauchst du Quellenprüfung (Thema C/andere Arbeitspakete).
- Wikipedia hat eine Liste "Signs of AI writing" und ein Projekt "AI Cleanup" zum manuellen Erkennen: [https://en.wikipedia.org/wiki/Wikipedia:WikiProject_AI_Cleanup] (sources/D_wiki_cleanup.md); Hinweise ohne Software.

---

## 4. Strategien von Lesern

Belege hier sind **dünner** als bei 1–3; vieles ist Schlussfolgerung und so markiert.

1. **Kuratierte Quellen statt Suche (Small Web)**: Kagi pflegt eine Liste mit über 30.000 Sites und bietet einen **kostenlosen RSS-Feed**, den man ohne Kagi-Konto in jeden Reader legen kann. [sources/D_kagi_smallweb.md], [sources/D_kagi_smallweb_rss.md]
2. **RSS/Newsletter**: Wer abonniert, wählt Absender selbst. Kagi's Small Web nennt das als Gegenmittel ("Whitelisting menschlicher Autoren"). [sources/D_kagi_slopstop.md] Eine Studie, die die Wirkung von RSS/Newslettern auf den Slop-Anteil misst, habe ich **nicht gefunden**.
3. **Pre-2022-Text ("Low-background steel")**: Die Seite lowbackgroundsteel.ai (John Graham-Cumming, ex-Cloudflare) katalogisiert Quellen vor oder ohne KI-Einfluss, z. B. Common Crawl August 2022, Wikipedia-Dump August 2022, Project Gutenberg, Library-of-Congress-Fotos. Ars Technica berichtet darüber (Juni 2025). Sie ist für Forscher und Trainingsdaten gedacht; für Leser abgeleitet: **Bücher und Archive vor Ende 2022 sind garantiert KI-frei**. [https://lowbackgroundsteel.ai/about] (sources/D_lowbgsteel.md), [https://lowbackgroundsteel.ai/] (sources/D_lowbgsteel_home.md), [https://arstechnica.com/ai/2025/06/why-one-man-is-archiving-human-made-content-from-before-the-ai-explosion/] (sources/D_ars_steel.md)
4. **Menschliche Kuratoren / Gemeinschaft**: Wikipedia-Redakteure haben ein eigenes Projekt und einen Leitfaden "Signs of AI writing"; NPR berichtete (Sept. 2025). [sources/D_wiki_cleanup.md]; [https://www.npr.org/2025/09/04/nx-s1-5519267/wikipedia-editors-publish-new-guide-to-help-readers-detect-entries-written-by-ai] (nur Suchtreffer). Kagi SlopStop und die AiBlock-Liste sind ebenfalls Gemeinschaftsarbeit. [sources/D_kagi_slopstop_doc.md], [sources/D_aislop_yt.md]
5. **Plattform-Regler nutzen**: TikTok-Regler, Pinterest-Regler, DDG-Einstellung, Kagi-Filter (Abschnitt 1). Kostenlos, aber unvollständig.
6. **Reichweite folgt Substanz (LinkedIn, Vendor-Studie)**: MagicPost (40.937 Posts): Beiträge **ohne Details und ohne eigene Erfahrung** verlieren ab 27.07.2026 im Schnitt 23 % Aufrufe, Beiträge mit beidem gewinnen 15 %. Das spricht dafür, dass Plattformen "generisch" dämpfen, nicht "KI" an sich. Hersteller-Studien, Korrelation. [sources/D_linkedin_studies.md]
7. **Einfache Prüfregeln** ohne Software (Schlussfolgerung): Autor mit Namen und Verlauf; Quelle verlinkt; Datum vor 2023 oder bekannte Marke; Seite verlangt nichts außer Lesen.
8. **Nicht belegt gefunden**: "Vertrauensnetzwerke" (z. B. Empfehlungen von Freunden) als untersuchte Strategie; Wirkung von Buch-Käufen vor 2022 auf Zufriedenheit; Newsletter-Plattform-Regeln (Substack-Hilfeartikel nicht abrufbar, HTTP 403).

---

## 5. Ausmaß: Wie viel KI-Text gibt es?

**Warnung vorab**: Alle Zahlen kommen von Detektoren (meist von Firmen, die Detektoren oder SEO-Tools verkaufen). Die Definitionen unterscheiden sich ("überwiegend KI", "irgendein KI-Anteil", "Likely AI bei 15 % Toleranz"). Ein Mittelwert über Studien wäre falsch. Groundy erklärt das gut: [https://groundy.com/articles/dead-internet-no-longer-theory-ai-content-has-taken/] (sources/D_groundy_graphite2026.md)

### 5.1 Zahlenreihe "KI-Anteil im Web über die Zeit"

**Graphite** (SEO-Firma), neue **englische Artikel**, Common Crawl, "überwiegend KI". Aktuelle Fassung (15.05.2026): Mittel aus drei Detektoren (Pangram, GPTZero, Copyleaks), Stichprobe 55.400 URLs, Januar 2020 – März 2026; Falsch-Pos./Falsch-Neg. je unter 2 %. [https://graphite.io/research/ai-now-writes-as-many-online-articles-as-humans-do] (sources/D_graphite.md)

| Zeitpunkt | Anteil "überwiegend KI" | Anmerkung |
|---|---|---|
| bis Nov. 2022 (vor ChatGPT) | niedrig (Wert im Text nicht genannt) | Starttermin ChatGPT |
| 12 Monate nach ChatGPT (≈ Nov. 2023) | **35,9 %** | frühere Fassung (Okt. 2025, nur ein Detektor): 39 % |
| 24 Monate nach ChatGPT (≈ Nov. 2024) | **48 %** | frühere Fassung: Überholung der Menschen im Nov. 2024 |
| Q1 2025 | **49,6 %** (Mensch 50,4 %) | seitdem Plateau |
| Q4 2025 | **50,9 %** | |
| Q1 2026 | **49,9 %** | Durchschnitt über 5 Quartale ≈ 50 % |

Die neue Fassung liegt im Schnitt **3,3 Prozentpunkte niedriger** als die erste Fassung (Ein-Detektor vs. Drei-Detektoren). Graphite vermutet Plateau, weil KI-Artikel in der Suche nicht gut abschneiden. [sources/D_graphite.md], [https://graphite.io/research/more-articles-are-now-created-by-ai-than-humans] (sources/D_graphite_2025.md)

**Originality.ai** (Detektor-Firma), Common Crawl, 2.000 zufällige lange englische Artikel pro Monat, "Likely AI": **Juli 2026 46,3 %, August 45,6 %, September 46,05 %** (921 von 2.000, 1.105 Domains); alle Monatswerte 2026 zwischen 40 und 47 %. Nach Artikelart: Meinungsartikel fast 75 % (Sept.), Wirtschaft 53 %, Kultur 37 %. [https://originality.ai/blog/dead-internet-tracker-september] (sources/D_originality_deadinternet.md)

**Ahrefs** (SEO-Firma), 900.000 **neu entdeckte** englische Seiten, April 2025, je eine Seite pro Domain, eigener Detektor: **74,2 %** enthalten KI-Anteil; 2,5 % "reine KI", 25,8 % "rein menschlich", 71,7 % Mischung (davon moderat 25,86 %, wesentlich 20,5 %, dominant 15,5 %). [https://ahrefs.com/blog/what-percentage-of-new-content-is-ai-generated] (sources/D_ahrefs.md) **Nicht vergleichbar** mit Graphite: andere Einheit ("irgendein KI-Anteil" vs. "überwiegend KI").

**Was davon beim Leser ankommt**: Graphite: **86 %** der in Google gerankten Artikel menschlich (14 % KI), **82 %** der von ChatGPT/Perplexity zitierten menschlich. [sources/D_graphite_search.md] Originality (17.08.2026): **19,1 %** der Top-20-Google-Treffer "Likely AI"; Juli (11.07.): 21,6 %. [sources/D_originality_deadinternet.md]

**Nicht Text, aber oft verwechselt**: Imperva: automatisierter Verkehr (Bots) machte 2024 erstmals **51 %** des Webverkehrs aus. Das sagt nichts über KI-Texte. [https://www.imperva.com/blog/2025-imperva-bad-bot-report-how-ai-is-supercharging-the-bot-threat] (sources/D_imperva.md)

### 5.2 Soziale Netze (Originality, "Likely AI", Langtext mind. 100 Wörter, 15 % Toleranz)

| Plattform | Anteil | Zeitpunkt | Quelle |
|---|---|---|---|
| LinkedIn | **81,2 %** (4.061 von 5.000 Posts) | Juli 2026 | [originality.ai/blog/ai-content-published-linkedin] (sources/D_originality_linkedin.md) |
| LinkedIn | 78 % | Sept. 2026 | [originality.ai/blog/social-media-tracker-september] (sources/D_originality_tracker_sep.md) |
| X | 62 % (Rekord 68 % im Dez. 2025) | Sept. 2026 | ebd. |
| Threads | 62 % | Sept. 2026 | ebd. |
| Facebook | 54 % (Juli: 65 %) | Sept. 2026 | ebd. |
| Reddit | 29 % | Sept. 2026 | ebd. |
| Reddit | 14,7 % (≈15 %); 2024: 13 % | 2025 | [originality.ai/blog/ai-reddit-posts-study] (sources/D_originality_reddit.md) |

- **Abweichende Zahl zu LinkedIn**: Pangram, 1.002.627 von Freiwilligen gesehene Posts, 24.04.–09.07.2026: Anteil "über 40 %". Je nach Detektor 40 % bis 81 %. [https://linkedinformatpro.com/en/blog/linkedin-ai-content] (sources/D_linkedin_studies.md; Hinweis dort: Zahl für Pangram nur sekundär, genauer Wert nicht geprüft)
- **Reddit (begutachtet)**: La Cava, Aiello, Tagarelli (arXiv, Okt. 2025): 51 große Subreddits, 2022–2024, "sehr konservative" Schätzung: Maschinentext "nur geringfügig vorhanden", in einzelnen Communities und Monaten bis **9 %**. Verteilung ungleich, meist wenige Nutzer. [https://arxiv.org/pdf/2510.07226] (sources/D_reddit_arxiv.md). Das passt nur teilweise zu Originalitys 15 % (anderer Zeitraum und anderer Detektor).
- Originality sagt selbst: Die LinkedIn-Stichprobe sind öffentliche Posts aus Suchen, **nicht der persönliche Feed**. [sources/D_originality_linkedin.md]

### 5.3 Weitere Bereiche (Originality, Dez. 2026)

Kongress-Reden 12,2 % (2025: 8,4 %); schottische Konsultationen 11,6 % (2025: 7,2 %); Steam-Beschreibungen Oktober-2026-Spiele 68,0 %; arXiv-Mathe-Abstracts 22,7 %; Amazon-Gesundheitsbücher 28,2 %. [https://originality.ai/blog/ai-slopaganda-statistics] (sources/D_originality_slopaganda.md)

### 5.4 Bücher (Amazon)

- **Originality**: 28,2 % von 4.984 geprüften Amazon-Bestsellern der Gesundheits-Unterkategorien "Likely AI" (Momentaufnahme Februar 2026; in manchen Unterkategorien über 60 %). [https://originality.ai/blog/amazon-health-books-study] (sources/D_amazon_health.md) Weitere Originality-Studien (nur Titel/Suchtreffer): 77 % "Erfolg"-Selbsthilfe, 63 % religiöse Bücher, 32 % Tiertrauer-Bücher. [http://originality.ai/blog/likely-ai-success-self-help-book-study], [https://originality.ai/blog/religious-books-on-amazon-study], [http://originality.ai/blog/likely-ai-pet-loss-books-study] — nicht lokal gelesen.
- **Wissenschaftlich (arXiv 2607.20349, Chakrabarty, Ginsburg, Dhillon u. a.)**: 14.419 selbst veröffentlichte Genre-Romane auf Amazon, 2023–2026, Volltext-Erkennung. Bücher mit "wesentlich KI" (>25 %) steigen in allen acht Genre-Clustern; ihr **Anteil an den Verkäufen** stieg von nahe 0 (Anfang 2023) auf **etwa 20 % im Q2 2026**; Anteil der Bücher ganz ohne KI-Text sank von nahe 100 % auf etwa 60 %. Titel mit Verkäufen ×19,2, Umsatz nur ×8,9. Keines der Bücher legt KI-Nutzung offen. [https://arxiv.org/html/2607.20349] (sources/D_arxiv_books.md) (Preprint, nicht begutachtet)

---

## Lücken und Vorsicht

1. **Kein unabhängiger Deutschtest** großer Detektoren; deutsche Zahlen sind Hersteller- oder Konkurrenz-Tests.
2. **Pangram 4/4.1** ist nur vom Hersteller geprüft; Drittstudien betreffen ältere Versionen.
3. **Kagi SlopStop**: keine Trefferquote, keine unabhängige Prüfung.
4. **Nicht abrufbar / nicht gelesen**: Nature-Artikel (HTTP 406), Hadra 2026 und VUB-Studie (nur Zusammenfassung über Dritte), Substack-Hilfe (403), RAND-Bericht, Copyleaks-Testmethode (Seite leer), GPTZero-Preise (Seite ohne lesbare Zahlen), ZeroGPT-Preise.
5. **Google August 2025 Spam-Update**: nur Schlagzeile gesehen.
6. **Zahlenreihe Web-Anteil**: Nur zwei Firmen messen laufend (Graphite, Originality); Daten vor 2023 nicht angegeben; alle Detektor-Schätzungen.
7. **Leserstrategien** (Newsletter, Vertrauensnetzwerke, Pre-2022-Bücher): wenig Belege zur Wirkung; viel Schlussfolgerung.
8. **Pinterest-"57 %"** hat keine erkennbare Primärquelle in der Seite.
9. Plattform-Regeln ändern sich schnell (LinkedIn Okt. 2026, Pangram 4.1 Okt. 2026); Stand 22.12.2026.
