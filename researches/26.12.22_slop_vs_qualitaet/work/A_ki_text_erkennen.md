# A. KI-Text und "AI Slop" erkennen: Stand bis Dezember 2026

Stand der Recherche: 22.12.2026. Alle Quellen wurden mit `ketch` geholt und liegen unter `sources/` (Pfade relativ zum Projektordner). "Quelle" heißt: URL plus lokale Kopie.
Regel: Was ich nicht gelesen habe, steht im Abschnitt "Lücken". Zahlen ohne URL gibt es hier nicht.

## 0. Kurzfassung (10 Sätze)

1. Es gibt zwei Wege: **Detektoren** (Software, die rät) und **Merkmale** (Wörter und Muster, die man selbst sieht). Beide sind unsicher. Am besten ist die Häufung mehrerer Signale.
2. Ältere Detektoren, die nur "Vorhersagbarkeit" messen (Perplexität, Burstiness), machten viele Fehler. Liang et al. (2023): im Schnitt **61,22 %** der Aufsätze von Nicht-Muttersprachlern (TOEFL) wurden als KI markiert. [https://arxiv.org/html/2304.02819v3] (sources/A_liang_html.md)
3. OpenAI zog seinen eigenen Detektor am 20.07.2023 zurück ("low rate of accuracy"). Er erkannte nur **26 %** der KI-Texte und markierte **9 %** der Menschentexte falsch. [https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/] (sources/A_openai_classifier.md)
4. Neuere, trainierte Detektoren (z. B. Pangram) melden sehr kleine Fehlerquoten (Pangram selbst: 0,0090 % Falsch-Positive auf englischen Webtexten). Das sind aber **Herstellerzahlen**. Unabhängige Tests melden 0 % bis 2 %. [https://www.pangram.com/research/model-card/pangram-4-1] (sources/A_pangram_model_card.md), [https://www.studytexter.com/academic-writing/pangram-ai-detector-review] (sources/A_studytexter.md)
5. Umschreiben (Paraphrasieren) senkt die Erkennung. Die Stärke hängt vom Detektor ab (siehe 1.5).
6. Wasserzeichen (SynthID-Text, Kirchenbauer) sind sicher, wenn der Anbieter sie einbaut. Sie gehen aber bei starkem Umschreiben oder Übersetzen kaputt. [https://deepmind.google/blog/watermarking-ai-generated-text-and-video-with-synthid] (sources/A_synthid_deepmind_blog.md)
7. Wikipedia führt die genaueste öffentliche Merkmalsliste ("Signs of AI writing"). Sie sagt selbst: Die Liste ist **beschreibend**, kein Beweis, und die Wörter ändern sich je Modell-Generation.
8. "Slop" hat jetzt eine Forschungs-Definition (Shaib et al., COLM 2026) mit 7 Kriterien, gemessen an Dichte, Relevanz, Fakten, Bias, Struktur, Kohärenz, Ton. Ein Wortlisten-Ansatz (Antislop, slop-forensics, EQ-Bench "Slop Score") misst nur den Wort-Teil.
9. Für Deutsch gibt es **wenig harte Messung**. Belegt: "nicht nur … sondern auch", Dreierlisten, Schlussformeln. Ungeklärt: Gedankenstrich (Studien widersprechen sich).
10. Menschen erkennen KI-Text kaum besser als Zufall (Wikipedia-Seite nennt Studien). Für ein Prüfwerkzeug heißt das: **Hinweise zeigen, nicht urteilen.**

---

## 1. Detektoren: Methoden und echte Genauigkeit

### 1.1 Methoden in einfachen Worten

| Methode | Idee | Quelle |
|---|---|---|
| **Perplexität + Burstiness** (GPTZero 1.0) | Perplexität = wie "überrascht" ein Sprachmodell vom Text ist. KI-Text ist vorhersagbar, also niedrig. Burstiness = wie stark das schwankt. Menschen schwanken mehr. | [https://gptzero.me/news/perplexity-and-burstiness-what-is-it] (sources/A_gptzero_perplexity.md) |
| **DetectGPT** (Mitchell et al., ICML 2023) | KI-Text liegt in einer "Krümmungs"-Zone der Wahrscheinlichkeit. Der Text wird leicht verändert und die Wahrscheinlichkeit verglichen. Verbesserung bei Fake-News von GPT-NeoX 20B: AUROC 0,81 auf 0,95. | [https://arxiv.org/abs/2301.11305] (sources/A_detectgpt.md) |
| **Fast-DetectGPT** (Bao et al., ICLR 2024) | Wie DetectGPT, aber schneller. Laut Abstract rund 75 % besser (relativ) und 340-mal schneller. | [https://arxiv.org/abs/2310.05130] (sources/A_fastdetectgpt.md) |
| **Binoculars** (Hans et al. 2024) | Zwei ähnliche Sprachmodelle werden verglichen. Ohne Training. Laut Abstract: über 90 % der ChatGPT-Texte erkannt bei 0,01 % Falsch-Positiven. | [https://arxiv.org/abs/2401.12070] (sources/A_binoculars.md) |
| **Ghostbuster** (Verma et al., NAACL 2024) | Mehrere schwache Modelle liefern Merkmale, darauf trainiert ein Klassifikator. Laut Abstract 99,0 F1 über Themen hinweg. | [https://arxiv.org/abs/2305.15047] (sources/A_ghostbuster.md) |
| **Pangram** (Emi & Spero 2024; Modell 4.1 vom 19.10.2026) | Trainiertes neuronales Netz, mit "hard negative mining with synthetic mirrors". Gibt je Textabschnitt "Human / AI-Assisted / AI-Generated". Unterstützt u. a. Deutsch. | [https://arxiv.org/abs/2402.14873] (sources/A_pangram_paper.md), [https://www.pangram.com/research/model-card/pangram-4-1] (sources/A_pangram_model_card.md) |
| **Wasserzeichen Kirchenbauer** (ICML 2023) | Vor jedem Wort wird eine "grüne" Wortgruppe ausgelost, grüne Wörter werden bevorzugt. Ein Statistik-Test findet das später. | [https://arxiv.org/abs/2301.10226] (sources/A_kirchenbauer.md) |
| **SynthID-Text** (Google DeepMind, 14.05.2024; Nature Okt. 2024) | Ändert beim Erzeugen leicht die Wahrscheinlichkeiten der Wörter. Das Muster wird später verglichen. Ist in Gemini eingebaut. | [https://deepmind.google/blog/watermarking-ai-generated-text-and-video-with-synthid] (sources/A_synthid_deepmind_blog.md) |

**Wichtiger Widerspruch zu GPTZero:** Die Seite von 2023 erklärt Perplexität/Burstiness. GPTZero schreibt dort selbst als Update: Seit Herbst 2023 nutze man diese beiden **nicht mehr**, sondern eine Deep-Learning-Architektur. [https://gptzero.me/news/perplexity-and-burstiness-what-is-it] (sources/A_gptzero_perplexity.md). Viele Ratgeber im Netz erklären GPTZero also noch mit veralteter Methode. Die Methode lebt aber in anderen Tools weiter (laut GPTZero: ZeroGPT, Copyleaks, Originality, Writer.ai).

### 1.2 Falsch-Positive bei Nicht-Muttersprachlern

- Liang et al. (arXiv 2304.02819, Patterns 2023): 7 Detektoren, 91 TOEFL-Aufsätze (Chinesisches Forum) und 88 Aufsätze US-Achtklässler. Achtklässler: fast fehlerfrei. TOEFL: im Schnitt **61,22 %** falsch als KI markiert. Bei **18 von 91** (19,78 %) sagten alle 7 Detektoren "KI". Erklärung der Autoren: Nicht-Muttersprachler haben weniger Wortvielfalt, also niedrigere Perplexität. [https://arxiv.org/html/2304.02819v3] (sources/A_liang_html.md); Abstract: [https://arxiv.org/abs/2304.02819] (sources/A_liang_arxiv.md)
- Derselbe Text zeigt: Mit der Anweisung "Elevate the provided text by employing literary language" fiel die Erkennung von ChatGPT-3.5-Aufsätzen von bis zu 100 % auf bis zu **13 %**. Gleiche Quelle. Also: Der Fehler trifft Ehrliche, Betrüger umgehen ihn leicht.
- **Einwand von Pangram (Hersteller, nicht neutral):** Liang habe nur 91 Aufsätze genutzt. Pangram 4.1 meldet 0 Falsch-Positive auf 15.420 Aufsätzen von Nicht-Muttersprachlern (9 Datensätze, 16 Länder, 51 Muttersprachen). [https://www.pangram.com/blog/how-accurate-is-pangram-ai-detection-on-esl] (sources/A_pangram_esl.md). Das ist Eigenmessung. Unabhängig belegt ist nur: Perplexitäts-Detektoren der Liang-Zeit haben dieses Problem.
- Stanford-HAI-Zusammenfassung der Liang-Studie: [https://hai.stanford.edu/news/ai-detectors-biased-against-non-native-english-writers] (sources/A_stanford_hai.md) (nur kurzer Text geholt).

### 1.3 OpenAI zog den Detektor zurück

- 31.01.2023 Start. Eigene Zahlen: 26 % der KI-Texte erkannt, 9 % der Menschentexte falsch markiert (Testset "challenge set", englisch). Zuverlässiger bei längeren Texten. [https://openai.com/index/new-ai-classifier-for-indicating-ai-written-text/] (sources/A_openai_classifier.md)
- 20.07.2023: "no longer available due to its low rate of accuracy". TechCrunch (25.07.2023) schreibt, in seinem eigenen Test erkannte GPTZero 5 von 7 KI-Schnipseln, OpenAIs Klassifikator nur 1. [https://techcrunch.com/2023/07/25/openai-scuttles-ai-written-text-detector-over-low-rate-of-accuracy] (sources/A_openai_techcrunch.md)

### 1.4 Wie genau sind Detektoren 2026? Zwei Bilder, die sich widersprechen

**Bild A: schlecht und leicht zu umgehen**
- RAID (Dugan et al., ACL 2024): über 6 Mio. Texte, 11 Modelle, 8 Bereiche, 11 Angriffe. Ergebnis laut Abstract: Detektoren werden "easily fooled" durch Angriffe, andere Sampling-Einstellungen, Wiederholungs-Strafen und unbekannte Modelle. Viele Hersteller behaupten 99 % oder mehr, aber kaum jemand prüft auf gemeinsamen Daten. [https://arxiv.org/abs/2405.07940] (sources/A_raid_arxiv.md)
- Sadasivan et al. (TMLR): "Recursive Paraphrasing" senkt die Erkennung deutlich, bei nur leichtem Qualitätsverlust. Auch Wasserzeichen-Detektoren. Dazu "Spoofing": Angreifer können echte Menschentexte so manipulieren, dass sie als KI gelten. [https://arxiv.org/abs/2303.11156] (sources/A_sadasivan.md)
- NeurIPS 2025 "Adversarial Paraphrasing": Mit Detektor-Führung sank die Erkennungsrate (T@1%F) im Mittel um **87,88 %**. Schlichtes Umschreiben erhöhte sie bei RADAR sogar um 8,57 % (!), bei Fast-DetectGPT um 15,03 %. Geführt umschreiben drückte Fast-DetectGPT um 98,96 %. [https://proceedings.neurips.cc/paper_files/paper/2025/file/443f314cd420ce621b6e748fd1194ed8-Paper-Conference.pdf] (sources/A_adv_paraphrasing.md)
- Wikipedia (Stand Dez. 2026) rät: Nicht allein auf Detektoren verlassen, sie haben "non-trivial error rates"; sie leiden unter Umschreiben, Markup-Änderung und unbekannten Modellen. [https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing] (sources/A_wikipedia_signs.md)

**Bild B: sehr gut (neue Bestenliste, aber mit Haken)**
- Die Seite aidetectorbenchmarks.com (Drittseite, Stand 25.11.2026) berichtet von der RAID-Bestenliste: **65** Einreichungen. Bester Wert **99,89 %** (Winston AI) = Anteil erkannter KI-Texte bei 1 % Falsch-Positiven, über alle Angriffe. 23 von 60 bewerteten Einreichungen erreichen mindestens 95 %, 6 über 99 %. GPTZero **92,93 %**. Alte Detektoren: RADAR 43,12 %, GLTR 36,48 %, RoBERTa (ChatGPT) 19,63 %. [https://aidetectorbenchmarks.com/studies/raid-benchmark] (sources/A_aidetectorbench_raid.md)
- **Haken (steht auch dort):** Manche Einreichungen sagen, sie wurden auf dem RAID-Trainingsteil trainiert oder auf RAID abgestimmt. Das macht sie auf RAID stärker als auf unbekannten Texten. Ich habe die Bestenliste selbst nicht geöffnet (raid-bench.xyz lieferte beim Abruf fast nichts, sources/A_raid_site.md).
- Pangram laut Eigenangabe 4.1: Falsch-Positive **0,0090 %** (70 von 781.981 englischen FineWeb-Texten, vor ChatGPT) und **0,0033 %** (33 von 1.000.000 in 104 Sprachen FineWeb2). [https://www.pangram.com/research/model-card/pangram-4-1] (sources/A_pangram_model_card.md)
- Unabhängige Sammlung (StudyTexter, selbst ein Konkurrenz-Anbieter, legt offen): 8 öffentliche Tests 2025 bis 2026 melden **0 % bis 2 %** falsch markierte Menschentexte (z. B. 0 von 40 Studentenarbeiten, 3 von 150 Artikeln). Eine Studie 2026 sah **14,9 %** der neueren Abstracts markiert mit einem älteren Modell (unklar, wie viele Fehler). Manche Tester bedanken sich bei Pangram für API-Zugang. [https://www.studytexter.com/academic-writing/pangram-ai-detector-review] (sources/A_studytexter.md)
- Pangram-Test von Dritten, vom Hersteller selbst veröffentlicht: Erkennung "Fully AI" 97,5 %, Hybrid 95 %, "Humanized" 95 %, Falsch-Positive 0 von 40; Turnitin 0 % / 60 % / 52,5 %; GPTZero 0 % / 0 % / 2,5 %. [https://www.pangram.com/blog/third-party-pangram-evals] (sources/A_pangram_thirdparty.md). Das ist eine Herstellerseite, kleiner Test.
- Wikipedia-Essay "Pangram": "typically has low false positives and comparatively high false negatives". Mindestens ~50 Wörter, besser prosaische Texte. Nicht allein als Beweis. [https://en.wikipedia.org/wiki/Wikipedia:Pangram] (sources/A_wikipedia_ai_detection_pangram.md)

**Meine Einordnung (Schluss, keine Quellenaussage):** Beide Bilder können stimmen. Neue, trainierte Detektoren sind bei langen, unveränderten Texten sehr gut. Bei kurzen, gemischten, umgeschriebenen oder bearbeiteten Texten und bei Nicht-Muttersprachlern bleibt Unsicherheit. Fast alle Bestwerte stammen von Herstellern oder einer einzigen Bestenliste.

### 1.5 Wasserzeichen: Grenzen

- SynthID-Text: "performs well even under some transformations, such as cropping pieces of text, modifying a few words and mild paraphrasing. However, its confidence scores can be greatly reduced when an AI-generated text is thoroughly rewritten or translated to another language." DeepMind sagt selbst: "isn't a silver bullet". [https://deepmind.google/blog/watermarking-ai-generated-text-and-video-with-synthid] (sources/A_synthid_deepmind_blog.md)
- Wasserzeichen helfen nur, wenn der Anbieter sie einbaut. Text von Open-Source-Modellen oder anderen Anbietern hat keines. (Folgt logisch aus der Methode, steht so nicht als Satz in einer Quelle; die Nature-Arbeit konnte ich nicht lesen.)
- Sadasivan et al.: Wasserzeichen lassen sich durch rekursives Umschreiben schwächen und durch "Spoofing" angreifen. [https://arxiv.org/abs/2303.11156] (sources/A_sadasivan.md)

### 1.6 Menschen als Detektoren

Die Wikipedia-Seite nennt: Studie 2025: Menschen unterscheiden KI/Mensch nicht besser als Zufall. Studie 2025 zu deutschen Abschlussarbeiten: Erkennungsrate **57 %** bei KI-Texten und **64 %** bei Menschentexten. Eine Vorveröffentlichung 2025: "Experten" erkannten **90 %** der KI-Texte (3,3 % Menschentexte falsch). Wer wenig mit KI arbeitet, liegt knapp über Zufall. [https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing] (sources/A_wikipedia_signs.md). (Aus zweiter Hand: die Originalstudien habe ich nicht geöffnet.)

---

## 2. Wikipedia: "Signs of AI writing" (WikiProject AI Cleanup)

Quelle: [https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing] (sources/A_wikipedia_signs.md, Rohtext sources/A_wikipedia_signs_raw.wiki); Unterseite Stil: [https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing/Style] (sources/A_wikipedia_style.md, sources/A_wikipedia_style_raw.wiki). Beschreibung durch Presse: [https://www.npr.org/2025/09/04/nx-s1-5519267/wikipedia-editors-publish-new-guide-to-help-readers-detect-entries-written-by-ai], [https://techcrunch.com/2025/11/20/the-best-guide-to-spotting-ai-writing-comes-from-wikipedia] (sources/A_techcrunch_wiki.md), [https://spectrum.ieee.org/wikipedia-wikiproject-ai-writing-cleanup] (sources/A_ieee_wikipedia.md).

**Warnungen der Seite selbst:** nicht alles mit diesen Merkmalen ist KI (die Modelle lernten von Menschen, auch von Wikipedia). Die Liste ist "descriptive, not prescriptive". Erst die **Häufung** mehrerer Zeichen zählt. Menschen übernehmen KI-Stil mit der Zeit (die Seite verweist auf Studien zu Podcasts und Wortwahl).

### 2.1 Inhalt (was gesagt wird)
1. **Aufgeblasene Bedeutung/Vermächtnis/Trends.** Wörter: stands/serves as, is a testament/reminder, a crucial/pivotal/vital/significant/key role/moment, underscores/highlights its importance, reflects broader, symbolizing its ongoing/enduring/lasting, contributing to the, setting the stage for, marking/shaping the, represents/marks a shift, key turning point, evolving landscape, focal point, indelible mark, deeply rooted.
   Grund laut Seite: Modelle "regressieren zum Mittel" und ersetzen seltene, konkrete Fakten durch positive, allgemeine Aussagen. Beispiel der Seite: "inventor of the first train-coupling device" wird zu "a revolutionary titan of industry".
2. **"Hat Diskussionen geprägt"**: has/have shaped conversations/discussions/debate about; oft als Dreierliste.
3. **Übertriebene Betonung von Bekanntheit/Quellen/Medien**: independent coverage, local/regional/national media outlets, trade publications, cited/featured/profiled in. (Laut Seite besonders bei Tools von Mitte 2025 bis Mitte 2026.)
4. **Betonung, wo etwas "identifiziert/gelistet" ist**: "databases/records/listings identify/list/describe X as …".
5. **Betonung der Online-Präsenz**: maintains an active / a strong digital presence, social media presence.
6. **Oberflächliche Analyse** durch angehängte "-ing"-Phrasen: highlighting/underscoring/emphasizing …, ensuring …, reflecting/symbolizing …, contributing to …, cultivating/fostering …, encompassing …, enhancing …, valuable insights, align/resonate with.
7. **Vage Verbindung**: in connection with/to, connected with, in association with, associated with.
8. **Vage Zuschreibung**: Industry reports, Observers have cited, Experts argue, Some critics argue, several sources (bei wenig Quellen), "such as" vor vollständigen Listen.
9. **Gliederte "Herausforderungen und Zukunft"-Schlussteile**: "Despite its … faces several challenges …", "Despite these challenges", "Challenges and Legacy", "Future Outlook".
10. **Abschnitt "Awards and recognition"** (und "X and Y"-Überschriften) auffällig häufig.
11. **Zusammenfassungs-Schlüsse**: "In summary", "In conclusion", "Overall"; Abschnitte, die sich selbst wiederholen. (Laut Seite eher ältere Modelle.)

### 2.2 Sprache und Grammatik
12. **KI-Vokabular** (Wortbox der Seite): Additionally (besonders am Satzanfang), align with, boasts (= "hat"), bolstered, crucial, deep dive, delve, emphasizing, enduring, enhance, fostering, garner, highlight (als Verb), interplay, intricate/intricacies, landscape (abstrakt), meticulous/meticulously, pivotal, robust, showcase, tapestry (abstrakt), testament, underscore (als Verb), valuable, vibrant.
   - Die Seite sagt: "delve" war 2023 bis Anfang 2024 berüchtigt, wurde später seltener und fiel 2025 stark ab.
   - **Wort-Epochen laut Seite:** 2023 bis Mitte 2024 (GPT-4): Additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate, interplay, key, landscape, meticulously, pivotal, underscore, tapestry, testament, valuable, vibrant. Mitte 2024 bis Mitte 2025 (GPT-4o): align with, bolstered, crucial, emphasizing, enhance, enduring, fostering, highlighting, pivotal, showcasing, underscore, vibrant. Mitte 2025 bis Mitte 2026 (GPT-5): emphasizing, enhance, highlighting, showcasing. Ab Mitte 2026 (GPT-6): challenge, clearer, dependable, echoed, foster, leverage, matters, multifaceted, practical, prioritize, quietly, steady, universally. **Die Seite markiert die letzte Zeile selbst mit "[unreliable source?]".**
   - Grok: viele "wissenschaftlich" klingende Wörter (causal, empirical, correlate), "underscore" noch 2026.
13. **Werbe-Sprache** (2023 bis 2025, laut Seite danach seltener): boasts a, vibrant, rich, profound, enhancing, showcasing, exemplifies, commitment to, natural beauty, nestled, in the heart of, groundbreaking, renowned, featuring, diverse array.
14. **Umgehung einfacher "is/are"**: serves as/stands as/marks/functions as/operates as/represents; boasts/features/maintains/offers; refers to. (Studien dazu: Rückgang um über 10 %.)
15. **Negativer Parallelismus**: "Not only … but …", "It is not just …, it's …", "It's not …, it's …", "no …, no …, just …"; umgekehrt "Y rather than X".
16. **Regel der Drei**: Adjektiv-Adjektiv-Adjektiv oder drei kurze Phrasen; stärker, wenn es an unnötigen Stellen steht (z. B. Änderungs-Zusammenfassungen).
17. **Em-Dash (Gedankenstrich "—") übernutzt** (Abschnitt "2022 bis September 2026"): oft mit Leerzeichen, formelhaft, "Verkaufs-Ton". Aber: "most useful in combination", häufiger auf Diskussionsseiten. Und: Neue Modelle (Sept. 2026 ff.) werden teils so gebaut, dass sie ihn gar nicht mehr nutzen. Das führe zu weniger Zeichenvielfalt, mehr Kommas und Punkten; das sei "its own sign" (mit "citation needed" markiert). OpenAIs GPT-5.1 wird als Beispiel für Unterdrückung genannt.
18. **Einleitungen, die Listen/Titel wie Eigennamen behandeln**.

### 2.3 Stil und Formatierung (Unterseite /Style)
19. Überschriften in **Title Case** statt Satzschreibung (Beispiel der Seite von 2023).
20. **Fettdruck** überall, "Key takeaways"-Stil; Sternchen als falsches Markdown.
21. **Listen mit fetter Kurz-Überschrift + Doppelpunkt** ("inline-header vertical lists").
22. Falsche Überschriftsebenen (Ebene 1 für alles).
23. **Emoji** vor Überschriften/Listenpunkten.
24. **Geschweifte Anführungszeichen** “ ” ’ statt gerader. Die Seite warnt: Word, macOS/iOS und Zeitungen machen das auch, also nur schwach.
25. Ungewöhnliche Tabellen.

### 2.4 Kommunikation mit dem Nutzer (die sichersten Zeichen)
26. Chatbot-Reste: "I hope this helps", "Of course!", "Certainly!", "You're absolutely right!", "Would you like …", "is there anything else", "let me know", "here is a …", "a Wikipedia-style article".
27. **Absicherungs-Hinweise zu Quellen**: "based on available information", "While specific details are limited/scarce …", "not widely available/documented", "… in the provided sources / search results".
28. **Wissensstand-Sätze**: "Up to my last training update", "as of my last knowledge update" (2022 bis 2023).
29. Platzhalter und Vorlagen-Reste, Datums- und URL-Platzhalter, Bearbeitungs-Hinweise in HTML-Kommentaren ("Check/Verify … before publishing").
30. Markdown, `---`-Trennlinien, ``` -Blöcke; interne Marker wie `contentReference[oaicite:1]` (ChatGPT); `utm_source=chatgpt.com` in Links.

### 2.5 Quellen/Zitate (Pseudo-Quellen)
31. **Tote Links**, mehrere in einem neuen Artikel, nicht mal im Web-Archiv.
32. **Vollständige Zitate, aber Link nur auf die Startseite** (z. B. `youtube.com`, `amazon.com`).
33. **Ungültige DOIs/ISBNs** (Prüfsumme falsch) und **DOIs, die auf ganz andere Artikel zeigen**. Beispiel der Seite: erfundene IEEE-Artikel zu Ohm's Law; einer der "Autoren" war schon über 30 Jahre tot.
34. **Echte Bücher ohne Seitenzahl** oder Seitenzahl, die den Text nicht belegt (Beispiel: Goldwater-Buch, "Burke" kommt im Buch nicht vor).
35. Seltsame Referenz-Syntax; ungenutzte benannte Referenzen.

### 2.6 Änderungs-Zusammenfassungen
36. Wörter wie ensured … adheres to, refined, enhanced, streamlined, in compliance with, neutrality, neutral/encyclopedic tone, clarity, flow; preserved/retained/avoided; "added verified information", "with reliable sources".

### 2.7 Zeichen für Menschen (Gegenprobe der Seite)
37. Text älter als 30.11.2022 (ChatGPT-Start) kann nicht KI sein. Menschen können ihre Änderungen erklären. Ein plötzlicher Stilbruch eines Nutzers ist ein Hinweis, gleichbleibender Stil spricht gegen KI.
38. Unterschiede nach Modell: ChatGPT/Grok "breiterer Kontext", Gemini/Claude knapper (Stand der Seite: GPT-4o, Grok-Beta, Gemini 1.5 Pro, Claude 3.5 Sonnet, also alt).

---

## 3. Forschung zu "Slop"

### 3.1 Definitionen und Messung
- **Shaib, Chakrabarty, Garcia-Olano, Wallace: "Measuring AI 'Slop' in Text" (COLM 2026).** Interviews mit 19 Fachleuten (NLP, Schreiben, Journalismus, Linguistik, Philosophie). Ergebnis: Taxonomie mit 3 Themen und 7 Kriterien: Dichte, Relevanz (Informations-Nutzen); Faktentreue, Bias (Informations-Qualität); Struktur/Wiederholung, Kohärenz, Ton (Stil-Qualität). Menschen markierten **35 %** der Texte als Slop. Alle 7 Kriterien sagen "Slop" voraus; am stärksten Relevanz, Dichte, Ton. Binäre Slop-Urteile sind "somewhat subjective". Automatisches Messen bleibt offen: GPT-5, DeepSeek-V3 und o3-mini scheiterten beim Selbst-Erkennen (in der Tabelle: Span-Präzision meist 0,05 bis 0,26). [https://proceedings.colm.cc/paper_files/paper/2026/file/c9028f7874df04843e7bf435ee4cd3c3-Paper-Conference.pdf] (sources/A_slop_shaib.md); Zusammenfassung: [https://www.khoury.northeastern.edu/ai-slop-is-a-common-online-nuisance-but-what-makes-a-piece-of-text-slop] (sources/A_slop_khoury.md)
  - Wichtig: Text kann Slop sein, auch wenn Menschen ihn schrieben. Slop ist also **nicht gleich KI**.
- **Wortlisten-Ansatz (Antislop, Paech et al., ICLR 2026; arXiv 2510.15061).** Slop = wiederholte Wörter/Phrasen. Messung: Häufigkeit im Modelltext geteilt durch Häufigkeit in Menschen-Text (wordfreq + Reddit-Kreativschreiben + Project Gutenberg). Gemma-3-12b, 2.000 Kreativtexte: "elara" **85.513-mal** häufiger als bei Menschen, "unsettlingly" 3.833×, "shimmered" 2.882×, "stammered" 2.043×; Trigramm "heart hammered ribs" 1.192×. "It's not X, it's Y" in manchen Modellen 6,3× häufiger. Über 67 Modelle am häufigsten überrepräsentiert: flickered (98,5 % der Modelle), flicker, leaned, muttered, gaze, grinned, containment, gestured, addendum, murmured, nodded, glint, hesitated, whispered. Beliebte Phrasen: "voice barely whisper" (68,7 %), "said voice low", "air thick scent", "took deep breath", "smile playing lips". Abstract: Manche Muster über **1.000×** häufiger als bei Menschen; Sampler unterdrückt 8.000+ Muster; FTPO senkt Slop um 90 %. [https://arxiv.org/abs/2510.15061] (sources/A_antislop.md); Volltext [https://arxiv.org/html/2510.15061v2] (sources/A_antislop_html.md). **Achtung:** Diese Listen sind **Kreativschreib-Slop** (Fiktion), nicht Sachtext.
- **slop-forensics (Sam Paech)**: Werkzeug, das Wörter, Bi- und Trigramme, Wortschatz-Komplexität und "Slop-Scores" berechnet, Slop-Listen über Modelle bildet und Modelle nach Slop-Profil in einem Stammbaum gruppiert. [https://github.com/sam-paech/slop-forensics] (sources/A_slopforensics.md)
- **EQ-Bench "Slop Score"**: misst die Häufigkeit von Wörtern/Phrasen, die LLMs übernutzen ("GPT-isms"), durch Abgleich mit einer Master-Slop-Liste aus vielen Modellen. Daneben "Repetition". [https://eqbench.com/creative_writing.html] (sources/A_eqbench_slop.md) (nur die Beschreibung, Rangliste war beim Abruf leer.)
- Nur als Hinweis gefunden, **nicht gelesen**: "AI 'slop' is a social judgement" (Nature Human Behaviour 2026), "What is AI Slop? An Explication" (Philosophie & Technologie, 2026), "Why Slop Matters" (ACM AI Letters). URLs stehen in Abschnitt 6.

### 3.2 Überrepräsentierte Wörter in Fachtexten
- **Kobak, González-Márquez, Horvát, Lause: "Delving into LLM-assisted writing in biomedical publications through excess vocabulary" (Science Advances 2025; arXiv 2406.07016).** 15 Mio. PubMed-Abstracts 2010 bis 2024. Methode "Überschuss-Wörter" (wie Übersterblichkeit bei Covid). Ergebnis: Mindestens **13,5 %** der Abstracts 2024 wurden mit LLMs bearbeitet (Untergrenze); je nach Fach/Land/Journal von unter 5 % bis über 40 %. Beispiele: Südkorea in "Sensors" 0,34; Informatik-Arbeiten aus China 0,41. [https://arxiv.org/abs/2406.07016] (sources/A_kobak.md), Volltext [https://arxiv.org/html/2406.07016v5] (sources/A_kobak_html.md), Code [https://github.com/berenslab/llm-excess-vocab] (sources/A_kobak_github.md)
  - Seltene Wörter, Faktor r (2024 gegenüber Erwartung): **delves r=28,0, underscores 13,8, showcasing 10,7**. Häufige Wörter, Lücke δ: **potential 0,052, findings 0,041, crucial 0,037**. Die 10 "häufigen" Marker-Wörter: across, additionally, comprehensive, crucial, enhancing, exhibited, insights, notably, particularly, within. Alle 900 Überschuss-Wörter 2013 bis 2024: 51,3 % Inhaltswörter, 45,2 % Stilwörter. 2024 fast nur Stilwörter (Verben, Adjektive); bei Covid waren es Inhaltswörter.
  - Hinweis: Das Paper warnt, dass die 13,5 % eine **Untergrenze** sind und nicht jede Verwendung ein Beweis für KI ist.
- **Juzek & Ward (COLING 2025): "Why Does ChatGPT 'Delve' So Much?"**: 21 Fokus-Wörter, Anstieg 2020 bis 2024 in opm (pro Mio. Wörter). Beispiele: delves 0,21 auf 14,38 (+6.697 %), delved 0,12 auf 2,90, delving 0,12 auf 2,38, showcasing 0,59 auf 8,79. Mögliche Ursache: Nachtraining mit menschlichem Feedback (RLHF). Test mit Menschen: Bei "delve"-Anfang bevorzugten Teilnehmer Texte **ohne** Fokus-Wörter (p=0,023), bei anderen Wörtern kein klarer Unterschied. [https://aclanthology.org/2025.coling-main.426.pdf] (sources/A_coling_delve.md)
- Presse dazu: [https://arstechnica.com/ai/2024/07/the-telltale-words-that-could-identify-generative-ai-text] (sources/A_ars_kobak.md)

### 3.3 Homogenisierung (gleich klingende Texte)
- Gefunden und gelesen: Wikipedia nennt Studien, nach denen **Menschen selbst KI-Wörter übernehmen** (Podcasts, Wortwahl). [https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing] (sources/A_wikipedia_signs.md). Zudem: deutsche Presseportal-Studie, bei der Stilwörter schon **vor** ChatGPT zunahmen (siehe 4.2).
- **Lücke:** Eine eigene Studie speziell zu "Homogenisierung des Schreibstils" habe ich nicht geholt. Nur Antislop-Hinweis: Slop-Fingerabdrücke clustern innerhalb von Modellfamilien.

---

## 4. Deutsch

### 4.1 Gemessene Belege (härteste Quellen)
- **korrektur.de (Eigenstudie, Autor Linguist/Lektor, Stand 04.12.2026)**: 34.626 deutsche Abstracts, 449 Fachartikel, 950 Abschlussarbeiten.
  - **Dreierlisten**: 43,5 von 1.000 Sätzen (Abstracts 2024/25) gegenüber 35,6 (2021/22); 2025 allein 47,3; 2015 30,0. Das sind 6,5 mehr als der Trend 2015 bis 2022 erwarten lässt (Spanne 2,9 bis 9,6).
  - **Schlussformeln** ("Zusammenfassend", "Insgesamt zeigt sich"): 2,3 auf 3,4 je 1.000 Sätze, rund **46 %** über Trend.
  - **"nicht X, sondern Y"** in Fachartikeln ab 2024: 16,1 je 1.000 Sätze gegenüber 8,8 (2018 bis 2021). Dreierlisten dort 23,3 auf 36,2.
  - **Gedankenstrich: nicht gestiegen** (25,9 gegenüber 24,4 je 1.000 Sätze).
  [https://korrektur.de/ki-satzbauten-statistik] (sources/A_korrektur_satzbauten.md)
- **korrektur.de Pressemitteilungen** (4.080 Meldungen, 2018 bis 2026): Anteil Meldungen mit mindestens einem von 17 "Stilwörtern" (betonen, zentrale, Herausforderungen …): 23,0 % (2018), 33,2 % (2022), 50,7 % (2025), 56,7 % (2026). **Aber:** Der Anstieg begann **vor** ChatGPT, Meldungen werden länger (16,9 auf 26,5 Sätze). Die Autoren: "Ob Sprachmodelle dahinterstehen, können wir aus den Zahlen nicht ablesen." Wörter mit größter Abweichung 2025: **entscheidend** (2,2 % auf 10,8 %), insbesondere, gezielte, Fokus, zentrale, Herausforderungen, methodische, strukturierte; offene Suche: **betont** (Faktor 3,9). "nicht X, sondern Y" 5,0 auf 14,4; Dreierliste 37,4 (2022) auf 61,0 (2026). [https://korrektur.de/ki-sprache-pressemitteilungen-statistik] (sources/A_korrektur_pressemitt.md)
- **korrektur.de Abschlussarbeiten** (270 Arbeiten): 73,4 % mit KI-typischem Wort (2019 bis 2022) gegenüber 83,2 % (ab 2023), aber beim Vergleich innerhalb derselben Hochschule nur +2,6 Punkte, **nicht sicher**. [https://korrektur.de/abschlussarbeiten-vor-nach-chatgpt-statistik] (sources/A_korrektur_abschluss.md). Weitere Zahl aus ihrer Anleitung: 2025 enthalten 35,7 % der deutschen Abstracts mindestens eines von 17 Stilwörtern, 2022 waren es 23,7 %. [https://korrektur.de/chatgpt-text-erkennen-anleitung] (sources/A_korrektur_anleitung.md). *Hinweis:* eine kommerzielle Seite eines Korrektur-Dienstes, die Methode ist aber offen beschrieben. Die Wortliste der 17 Stilwörter habe ich nicht vollständig (Unterseite lieferte 404).
- **Hastewire Research (05.11.2026)** (Hersteller von Humanizer/Detektor): 2.100 KI-Artikel (GPT-5.5, GPT-5.4 mini, GPT-4.1 mini) gegen 2.100 Menschen-Webseiten (mC4, 2020) in 7 Sprachen inkl. Deutsch. "nicht nur … sondern auch" in **28 % bis 68 %** der KI-Artikel gegenüber **7 % bis 21 %** der Menschenseiten (je nach Sprache; die Deutschwerte nennt die Pressemeldung nicht einzeln). Geviertstrich: 37 % der englischen KI-Artikel, in den anderen 6 Sprachen **höchstens 10 %**. Fettdruck in 35 % bis 46 %, Zwischenüberschriften in 36 % bis 58 %. Die Autoren: Tendenzen, keine Beweise. [https://hastewire.com/de/press/words-that-give-ai-away] (sources/A_hastewire.md)
- **KI-Schreibranking (04.699 deutsche Texte, Stand 09.12.2026)**: Zählt je 1.000 Wörter Gedankenstriche, Floskeln, "nicht X, sondern Y", Dreierlisten, Anglizismen. Spannweite: Claude Opus 5.5 ca. 1,6 bis 1,7 Merkmale, Kimi K3 ca. 17,9 bis 18,6, Median 9,6. Neue Spitzenmodelle lassen den Gedankenstrich weg (Opus 5.5: 1 je 10.000 Wörter). "zudem" 320× im Korpus. Zeigt: **Der Gedankenstrich ist modellabhängig und ändert sich schnell.** [https://ki-schreibranking.de/analysen/welche-ki-klingt-am-wenigsten-nach-ki] (sources/A_ki_schreibranking.md). Das ist ein privates Projekt, die Methode ist auf der Seite erklärt, ich habe sie nicht geprüft.
- **Uni Zürich, SwissText 2024 (Shaitarova et al.)**: ChatGPT-Fußabdrücke auf Englisch und Deutsch. Ergebnis laut Abstract: Das englische Profil ist **ausgeprägter** als das deutsche; deutsche Texte zeigen "excessive morpho-syntactic standardization coupled with lexical simplification". [https://aclanthology.org/2024.swisstext-1.9.pdf] (sources/A_swisstext.md)

### 4.2 Ratgeber (Beobachtung, keine Messung)
- **ki-praxisbeispiele.de** (28.09.2026): 40 Beispiel-Paare. Einstiege: "In der heutigen schnelllebigen Welt …", "Tauchen wir gemeinsam ein in …", "Es ist wichtig zu beachten, dass …", "Darüber hinaus spielt … eine entscheidende Rolle", "Des Weiteren sollte berücksichtigt werden …", "Werfen wir nun einen genaueren Blick …". Modewörter: nahtlos, ganzheitlich, Gamechanger, facettenreich, maßgeschneiderte Lösungen, "digitale Landschaft", "volles Potenzial ausschöpfen", "unterstreicht die zentrale Bedeutung", "Schlüssel zum Erfolg". Muster: "Es geht nicht nur um X – es geht um Y", "kein Ersatz …, sondern ein wertvoller Partner", "Schnell. Einfach. Effizient.", "Das Ergebnis? Beeindruckend.", "Und genau hier liegt der entscheidende Knackpunkt.", Fazit mit Komma ("…, was den Aufwand deutlich reduziert"). Schlüsse: "Zusammenfassend lässt sich sagen …", "Fazit: … ist gekommen, um zu bleiben", "Letztendlich liegt es an dir …", "Eines ist sicher: …", "Es bleibt abzuwarten …". Chat-Reste: "Gute Frage!", "Ich hoffe, diese Informationen helfen dir weiter!", "Möchtest du, dass ich …", "Als KI-Sprachmodell habe ich keinen Zugriff …". Form: Emoji vor Überschriften, Title Case, englische Anführungszeichen. Erklärung des Autors: Das Englische schlägt durch ("delve into" wird "eintauchen in"). [https://ki-praxisbeispiele.de/typische-ki-formulierungen-2/] (sources/A_ki_praxis.md). *Die Beispiele sind laut Seite selbst "im Stil eines Sprachmodells" geschrieben, nicht aus einer Messung.*
- **CHARISMARCOM** (22.07.2026): beruft sich auf die Wikipedia-Liste. Wörter: transformativ, nahtlos, tiefgreifend, ganzheitlich, skalierbar, wegweisend, Synergie; bahnbrechend, visionär, disruptiv, revolutionär, beispiellos, zukunftssicher, vielschichtig, akribisch; Verben: verdeutlichen, unterstreichen, erschließen, hervorheben, stärken. Einstiege: "In der heutigen schnelllebigen Welt …", "Es gilt zu beachten, dass …", "Es liegt auf der Hand, dass …", "Abschließend sei angemerkt …", "Es versteht sich von selbst …". [https://www.charismarcom.de/post/typische-ki-formulierungen-vermeiden] (sources/A_charisma.md). Das ist eine Übertragung ins Deutsche, keine deutsche Messung.
- **t3n** (14.08.2026): "In der heutigen Zeit", "Integraler Bestandteil", "vielfältige Möglichkeiten", "auf das nächste Level heben", Wenn-dann- und "Nicht nur, sondern auch"-Formeln; Gedankenstrich in Aufzählungen statt Bindestrich. [https://t3n.de/news/ki-texte-erkennen-floskeln-buzzwords-gedankenstriche-chatgpt-1745388] (sources/A_t3n_floskeln.md). t3n (01.04.2026) schreibt selbst: Für Floskeln gibt es **im Englischen Belege, im Deutschen fehlen diese**. [https://t3n.de/news/ki-texte-erkennen-gedankenstrich-floskeln-struktur-1736947] (sources/A_t3n_gedankenstrich.md)
- **sounds-human.de** (24.07.2026): 7 Merkmale: Floskeln, Symmetrie (Dreierlisten, gleiche Absatzlängen), Übervorsicht ("kann", "könnte", "in vielen Fällen", "grundsätzlich"), fehlende Details, gleichförmige Satzlängen, Zusammenfassungs-Reflex, fehlerfrei aber leer. [https://sounds-human.de/ki-text-erkennen.html] (sources/A_sounds_human.md)
- **Uni Graz** (ChatGPT-Textsortenkompetenz, Fazit "Zusammenfassend lässt sich sagen, dass es Vorteile und Nachteile bei …"): nur als Such-Treffer gesehen, der PDF-Abruf war leer, **nicht verwertet**.

### 4.3 Widersprüche bei Deutsch
- **Gedankenstrich:** korrektur.de findet in deutschen Abstracts **keinen** Anstieg; Hastewire: in Nicht-Englisch höchstens 10 % der KI-Artikel; t3n und ki-praxisbeispiele nennen ihn trotzdem als Merkmal; KI-Schreibranking zeigt starke Unterschiede je Modell (Opus 5.5 fast null, Kimi K3 alle ~70 Wörter einer). Schluss: Als Einzelmerkmal für Deutsch **schwach und modellabhängig**, nur als Zusatz.
- **Floskeln:** Ratgeber behaupten sie, harte deutsche Messung gibt es nur für wenige Wörter (entscheidend, betont, zentrale, insbesondere, Herausforderungen). Und dort hat der Anstieg teilweise schon **vor** ChatGPT begonnen (Firmensprache).

---

## 5. Maschinenlesbare Listen für das Prüfwerkzeug

Hinweise: `beleg` = wo die Quelle steht (Kürzel unten). `staerke` = A (gemessen, Zahl in Quelle), B (von Wikipedia-Editoren beobachtet/Liste), C (Ratgeber-Beobachtung). Ein Treffer ist **nur ein Hinweis**. Gewichtung: pro 1.000 Wörter zählen, nicht einzelne Treffer.

Kürzel: `WP` = sources/A_wikipedia_signs.md; `KOBAK` = sources/A_kobak_html.md; `JUZEK` = sources/A_coling_delve.md; `ANTI` = sources/A_antislop_html.md; `KORR1` = sources/A_korrektur_satzbauten.md; `KORR2` = sources/A_korrektur_pressemitt.md; `HASTE` = sources/A_hastewire.md; `PRAX` = sources/A_ki_praxis.md; `CHAR` = sources/A_charisma.md.

```json
SLOP_WOERTER_EN = {
  "hinweis": "Nur Hinweise. Wortlisten altern: delve ist seit 2025 selten (laut WP). Immer als Dichte pro 1000 Woerter nutzen.",
  "wikipedia_ai_vocabulary": {
    "beleg": "WP: Abschnitt 'High density of AI vocabulary words'", "staerke": "B",
    "woerter": ["additionally","align with","boasts","bolstered","crucial","deep dive","delve","delves","delving","emphasizing","enduring","enhance","fostering","garner","highlight","interplay","intricate","intricacies","landscape","meticulous","meticulously","pivotal","robust","showcase","showcasing","tapestry","testament","underscore","underscores","valuable","vibrant"]
  },
  "wikipedia_era_gpt6_unsicher": {
    "beleg": "WP, dort mit [unreliable source?] markiert", "staerke": "C",
    "woerter": ["challenge","clearer","dependable","echoed","foster","leverage","matters","multifaceted","practical","prioritize","quietly","steady","universally"]
  },
  "wikipedia_bedeutung_vermaechtnis": {
    "beleg": "WP: Undue emphasis on significance, legacy", "staerke": "B",
    "phrasen": ["stands as","serves as","is a testament","is a reminder","a pivotal moment","a crucial role","a vital role","a significant role","underscores its importance","highlights its importance","reflects broader","setting the stage for","marks a shift","key turning point","evolving landscape","focal point","indelible mark","deeply rooted","enduring legacy","lasting impact","has shaped discussions about","has shaped conversations about"]
  },
  "wikipedia_werbesprache": {
    "beleg": "WP: Promotional language (2023-2025, danach seltener)", "staerke": "B",
    "phrasen": ["boasts a","nestled","in the heart of","rich tapestry","vibrant","groundbreaking","renowned","diverse array","commitment to","natural beauty","exemplifies","profound"]
  },
  "wikipedia_oberflaechliche_analyse": {
    "beleg": "WP: Superficial analyses", "staerke": "B",
    "phrasen": ["valuable insights","contributing to the","resonate with","fostering a","cultivating","encompassing","ensuring that"]
  },
  "wikipedia_vage_zuschreibung": {
    "beleg": "WP: Vague attributions", "staerke": "B",
    "phrasen": ["industry reports","observers have cited","experts argue","some critics argue","several sources"]
  },
  "wikipedia_challenges_schluss": {
    "beleg": "WP: Outline-like conclusions", "staerke": "B",
    "phrasen": ["despite its","faces several challenges","despite these challenges","challenges and legacy","future outlook","future prospects"]
  },
  "wikipedia_zusammenfassung": {
    "beleg": "WP: Section summaries", "staerke": "B",
    "phrasen": ["in summary","in conclusion","overall,"]
  },
  "wikipedia_chatbot_reste": {
    "beleg": "WP: Communication intended for the user; Hedging disclaimers; Knowledge cutoffs", "staerke": "A_sicherstes_Zeichen",
    "phrasen": ["i hope this helps","of course!","certainly!","you're absolutely right","would you like","is there anything else","let me know","here is a","as of my last knowledge update","up to my last training update","based on available information","in the provided sources","while specific details are limited","not widely available","as an ai language model","contentReference[oaicite","utm_source=chatgpt.com"]
  },
  "kobak_ueberschuss_selten": {
    "beleg": "KOBAK (Science Advances 2025): r = Faktor 2024 vs. Erwartung", "staerke": "A",
    "woerter_mit_faktor": {"delves": 28.0, "underscores": 13.8, "showcasing": 10.7}
  },
  "kobak_ueberschuss_haeufig": {
    "beleg": "KOBAK: delta = Prozentpunkte-Luecke der Abstracts mit dem Wort", "staerke": "A",
    "woerter_mit_delta": {"potential": 0.052, "findings": 0.041, "crucial": 0.037},
    "zehn_marker_set": ["across","additionally","comprehensive","crucial","enhancing","exhibited","insights","notably","particularly","within"]
  },
  "juzek_ward_fokus": {
    "beleg": "JUZEK: Anstieg opm 2020-2024", "staerke": "A",
    "woerter_mit_prozent": {"delves": 6697, "delved": 2240, "delving": 1817, "showcasing": 1396}
  },
  "antislop_kreativschreiben": {
    "beleg": "ANTI: Tab. 4 (67 Modelle) und Tab. 1 (gemma-3-12b). NUR fuer Fiktion sinnvoll", "staerke": "A",
    "woerter": ["flickered","flicker","flickering","leaned","muttered","gaze","grinned","containment","gestured","addendum","murmured","nodded","glint","hesitated","whispered","blinked","hummed","faintly","unreadable","unsettlingly","shimmered","stammered","elara","kael"],
    "phrasen": ["voice barely above a whisper","said voice low","air thick with the scent","took a deep breath","smile playing on her lips","heart hammered against her ribs","a profound sense","voice trembling slightly"]
  },
  "regex_muster_en": {
    "beleg": "WP: Negative parallelisms; Rule of three; ANTI: 'It's not X, it's Y' 6.3x", "staerke": "B",
    "muster": ["\\bnot only\\b.{1,80}\\bbut (also)?\\b","\\bit('s| is) not (just|merely|only) .{1,60}(,|;|—) ?(it('s| is)|but)\\b","\\bno [a-z]+, no [a-z]+, (just|only)\\b","\\brather than\\b"]
  }
}

SLOP_MUSTER_DE = {
  "hinweis": "Deutsch ist weniger gemessen als Englisch. 'staerke' beachten. Nie ein einzelner Treffer, immer Dichte und Haeufung.",
  "gemessen_A": {
    "nicht_nur_sondern_auch": {
      "regex": "\\bnicht nur\\b.{1,100}\\bsondern auch\\b",
      "beleg": "HASTE: 28-68% der KI-Artikel vs 7-21% Menschenseiten (7 Sprachen, nicht nur Deutsch)", "staerke": "A"
    },
    "nicht_x_sondern_y": {
      "regex": "\\b(ist|sind|war|waren|geht) (es )?(nicht|kein|keine)\\b.{1,80}[,;–—-] ?(sondern|vielmehr)\\b",
      "beleg": "KORR1: 8,8 -> 16,1 je 1000 Saetze in Fachartikeln; KORR2: 5,0 -> 14,4 in Pressemitteilungen", "staerke": "A"
    },
    "dreierliste": {
      "regex": "\\b[\\wäöüÄÖÜß-]+, [\\wäöüÄÖÜß-]+ und [\\wäöüÄÖÜß-]+\\b",
      "beleg": "KORR1: 35,6 -> 43,5 je 1000 Saetze (Abstracts); KORR2: 37,4 -> 61,0 (Presse). Sehr unspezifisch, nur Dichte zaehlen", "staerke": "A_schwach"
    },
    "schlussformeln": {
      "phrasen": ["zusammenfassend","insgesamt zeigt sich","zusammenfassend lässt sich sagen","abschließend","fazit:"],
      "beleg": "KORR1: 2,3 -> 3,4 je 1000 Saetze (+46% ueber Trend); PRAX; GRAZ nur Suchtreffer", "staerke": "A"
    },
    "stilwoerter_presse_abstract": {
      "woerter": ["entscheidend","insbesondere","gezielte","zentrale","zentralen","herausforderungen","betont","betonen","methodische","strukturierte"],
      "beleg": "KORR2: Anteil Meldungen 'entscheidend' 2,2% -> 10,8% (2022->2025), 'betont' Faktor 3,9. ACHTUNG: Anstieg begann teils vor ChatGPT", "staerke": "A_schwach"
    }
  },
  "ratgeber_C": {
    "einstiege": ["in der heutigen schnelllebigen welt","in der heutigen zeit","in einer zunehmend digitalisierten welt","es ist wichtig zu beachten, dass","es gilt zu beachten","es liegt auf der hand","werfen wir nun einen genaueren blick","tauchen wir (gemeinsam )?ein","eintauchen in","in diesem artikel beleuchten wir","stell dir vor"],
    "uebergaenge": ["darüber hinaus","des weiteren","zudem","nicht zu vergessen","es versteht sich von selbst","abschließend sei angemerkt"],
    "modewoerter": ["nahtlos","ganzheitlich","facettenreich","vielschichtig","tiefgreifend","wegweisend","bahnbrechend","transformativ","skalierbar","zukunftssicher","maßgeschneidert","gamechanger","synergie","akribisch","vielfältige möglichkeiten","integraler bestandteil","digitale landschaft","volles potenzial","schlüssel zum erfolg","auf das nächste level"],
    "verben": ["unterstreichen","verdeutlichen","hervorheben","erschließen","beleuchten","darstellen","aufzeigen"],
    "satzmuster_regex": ["\\bdas ergebnis\\?","\\bund genau hier liegt\\b","\\beines ist sicher\\b","\\bes bleibt abzuwarten\\b","\\bletztendlich liegt es an\\b","\\bschnell\\. einfach\\. \\w+\\."],
    "chat_reste": ["gute frage!","ich hoffe, diese informationen helfen","möchtest du, dass ich","hier ist eine überarbeitete version","als ki-sprachmodell","du hast völlig recht","gerne! hier"],
    "form": ["Emoji vor Ueberschriften","Title Case in Ueberschriften","viel Fettdruck","genau drei Aufzaehlungspunkte","Absaetze gleich lang","englische Anfuehrungszeichen im deutschen Text"],
    "beleg": "PRAX, CHAR, t3n (sources/A_t3n_floskeln.md), sounds-human (sources/A_sounds_human.md). t3n selbst: im Deutschen fehlen Belege fuer Floskeln. 'zudem' 320x im KI-Schreibranking-Korpus (sources/A_ki_schreibranking.md)",
    "staerke": "C"
  },
  "schwach_oder_widerspruechlich": {
    "gedankenstrich": {
      "zeichen": "—",
      "beleg": "KORR1: kein Anstieg in dt. Abstracts; HASTE: <=10% der KI-Artikel ausser Englisch; Ratgeber nennen ihn; KI-Schreibranking: je nach Modell 0 bis alle ~70 Woerter; WP: neuere Modelle unterdruecken ihn",
      "staerke": "C_modellabhaengig"
    }
  }
}
```

---

## 6. Lücken, Grenzen, offene Fragen (ehrlich)

- **Nature-Paper zu SynthID-Text** (Dathathri et al. 2024, https://www.nature.com/articles/s41586-024-08025-4): Abruf mit HTTP 406 fehlgeschlagen; ich nutzte DeepMind-Blog und -Seite statt der Zahlen aus dem Paper (z. B. Test mit rund 20 Mio. Gemini-Antworten ist aus meinem Wissen, **hier nicht belegt**, deshalb nicht verwendet).
- **Springer-Studie "Who wrote this? Evaluating the reliability of AI detection tools in higher education"** (https://link.springer.com/article/10.1007/s40979-026-00226-w): nur Such-Snippet gesehen (160 Dokumente, Pangram am besten), Seite lieferte beim Abruf nichts. Nicht als Beleg genutzt.
- **raid-bench.xyz Bestenliste** nicht selbst geprüft; Zahlen nur über die Drittseite aidetectorbenchmarks.com. Die RAID-Site lieferte beim Abruf fast keinen Text.
- **Nicht gelesen, nur gefunden (Titel/Snippet):** "AI 'slop' is a social judgement", Nature Human Behaviour 2026 (https://www.nature.com/articles/s41562-026-02639-6); "What is AI Slop? An Explication" (https://www.tandfonline.com/doi/full/10.1080/02691728.2026.2745079); "Why Slop Matters", ACM AI Letters (https://dl.acm.org/doi/full/10.1145/3786777); IGP-Bericht Columbia "AI Slop and the Information Ecosystem" (https://igp.sipa.columbia.edu/sites/igp/files/2026-06/AI%20Slop%20and%20the%20Information%20Ecosystem_IGP%20Report.pdf); weitere Wort-Papers: PNAS 2026 "diffusion of LLMs in published academic articles" (https://www.pnas.org/doi/10.1073/pnas.2605754123), Scientometrics 2026 (https://link.springer.com/article/10.1007/s11192-026-05601-5), Astronomie-Studie (https://arxiv.org/html/2406.17324v2).
- **Wikipedia-Seite:** gelesen wurden alle Abschnittsüberschriften und die Wortboxen; nicht jedes Beispiel. Die Seite ändert sich laufend (Stand Dezember 2026, halb geschützt). Die Epochen-Wortliste für "GPT-6" ist dort selbst als unsichere Quelle markiert.
- **Zahlen aus Wikipedia zu Menschen-Erkennung** (57 %/64 %, 90 %/3,3 %) sind Aussagen der Wikipedia-Seite über Studien; Originale nicht geprüft. Ebenso Chicago-Booth-Zitat (Falsch-Positive unter 1 %), nur als Snippet aus der Wikipedia-Pangram-Seite.
- **Homogenisierung des Schreibstils** (Abschnitt 3.3): keine eigene Studie gelesen.
- **Deutsch:** Keine peer-reviewte Studie zu deutschen KI-Floskeln gefunden. Die besten Zahlen kommen von einem kommerziellen Korrekturdienst (korrektur.de), einem Detektor-Hersteller (Hastewire) und einem privaten Ranking (KI-Schreibranking). Alle drei nennen ihre Methode, ich habe sie nicht unabhängig nachgerechnet. Die "Uni Graz"-Quelle ist unverwertet.
- **Detektoren-Genauigkeit:** Fast alle günstigen Zahlen kommen von Herstellern oder deren Umfeld. Einen großen, unabhängigen Test **nur für Deutsch** habe ich nicht gefunden. (Ein Hinweis in den Suchtreffern: korrektur.de hat "zwei KI-Detektoren an 100 echten Abschlussarbeiten von vor 2022": 9 von 100 echten Arbeiten hielt mindestens ein Detektor für KI. Nur Snippet, https://korrektur.de/korrektur-de-studien, nicht geholt.)
- Hinweis für den Orchestrator: Im Ordner `sources/` liegen auch Dateien B_*, C_*, D_* anderer Agenten. Ich habe sie nicht angefasst.

## 7. Quellenverzeichnis (lokal gespeichert, Präfix A_)

Detektoren: A_detectgpt, A_fastdetectgpt, A_binoculars, A_ghostbuster, A_pangram_paper, A_pangram_model_card, A_pangram_esl, A_pangram_thirdparty, A_studytexter, A_gptzero_perplexity, A_kirchenbauer, A_synthid_deepmind_blog, A_synthid_google, A_liang_arxiv, A_liang_html, A_stanford_hai, A_openai_classifier, A_openai_withdrawn, A_openai_techcrunch, A_sadasivan, A_sadasivan_html, A_adv_paraphrasing, A_raid_arxiv, A_raid_acl, A_raid_site, A_aidetectorbench_raid.
Wikipedia: A_wikipedia_signs (.md und _raw.wiki), A_wikipedia_style (.md und _raw.wiki), A_wikipedia_guide, A_wikipedia_ai_detection_pangram, A_techcrunch_wiki, A_ieee_wikipedia.
Slop/Wörter: A_slop_shaib, A_slop_khoury, A_antislop, A_antislop_html, A_slopforensics, A_eqbench_slop, A_kobak, A_kobak_html, A_kobak_github, A_coling_delve, A_ars_kobak.
Deutsch: A_korrektur_satzbauten, A_korrektur_pressemitt, A_korrektur_abschluss, A_korrektur_anleitung, A_hastewire, A_ki_schreibranking, A_ki_praxis, A_charisma, A_t3n_floskeln, A_t3n_gedankenstrich, A_sounds_human, A_swisstext.
(Leere/fehlgeschlagene Abrufe wurden gelöscht: GPTZero-how, Nature-SynthID, Springer, Nature-Slop, Graz.)
