# Thema B: Wie messen Maschinen die Qualität von Text?

Stand: 22.12.2026. Gilt für Text von Menschen und von KI gleich.
Lokale Kopien liegen in `sources/` (Pfade relativ zum Projektordner). Zahlen ohne Quelle gibt es hier nicht. Eigene Messungen sind klar als "EIGENER TEST" markiert.

Kurzfassung in einem Satz: Die Labore nutzen vier Werkzeug-Gruppen. Das sind einfache Regeln (Zählen), Kompression/Wiederholung, kleine Klassifikatoren und LLM-Bewerter. Keine davon misst "Wahrheit". Sie messen Oberfläche oder Ähnlichkeit zu einem Vorbild.

---------------------------------------------------------------------

## 1. Wie KI-Labore Trainingsdaten nach Qualität filtern

### 1.1 Gopher / MassiveText (DeepMind, 2021): reine Zähl-Regeln
Quelle: [https://arxiv.org/abs/2112.11446] -> `sources/B_gopher.pdf`, Text `sources/B_gopher.txt` (Anhang "Quality Filtering", "Repetition Removal", Tabelle A1).

Ein Dokument fliegt raus, wenn:
- Wortzahl nicht zwischen **50 und 100.000** liegt.
- mittlere Wortlänge nicht zwischen **3 und 10 Zeichen** liegt.
- Symbol-zu-Wort-Verhältnis **> 0,1** ist, für das Zeichen "#" oder für die Auslassungspunkte "..." (jeweils einzeln gerechnet).
- mehr als **90 %** der Zeilen mit einem Aufzählungspunkt beginnen.
- mehr als **30 %** der Zeilen mit "..." enden.
- weniger als **80 %** der Wörter mindestens einen Buchstaben enthalten.
- weniger als **2** der Stoppwörter {the, be, to, of, and, that, have, with} vorkommen (nur für Englisch).

Wiederholungs-Schwellen (Tabelle A1). Ein Dokument fliegt raus, wenn ein Wert über der Grenze liegt:

| Messung | Grenze |
|---|---|
| Anteil doppelter Zeilen | 0,30 |
| Anteil doppelter Absätze | 0,30 |
| Zeichenanteil in doppelten Zeilen | 0,20 |
| Zeichenanteil in doppelten Absätzen | 0,20 |
| Zeichenanteil im häufigsten 2-Gramm | 0,20 |
| ... im häufigsten 3-Gramm | 0,18 |
| ... im häufigsten 4-Gramm | 0,16 |
| Zeichenanteil in allen doppelten 5-Grammen | 0,15 |
| 6-Gramme | 0,14 |
| 7-Gramme | 0,13 |
| 8-Gramme | 0,12 |
| 9-Gramme | 0,11 |
| 10-Gramme | 0,10 |

Erklärung im Papier: Zeichen, die in überlappenden n-Grammen liegen, werden nur einmal gezählt. Wörtlich begründet das Papier: starke Wiederholung hänge oft mit "uninformativem Inhalt" zusammen. Die Autoren sagen auch: Hohe Wahrscheinlichkeit unter einem Modell heißt nicht automatisch hohe Qualität. Wiederholter Text hat ebenfalls hohe Wahrscheinlichkeit. Perplexitäts-Filter nennen sie "interessant für die Zukunft".

Dedup in Gopher: MinHash über 13-Gramme, Ähnlichkeit (Jaccard) **> 0,8** gilt als zu ähnlich.

### 1.2 C4 (Google T5, 2019): Zeilen- und Seitenregeln
Quelle: [https://arxiv.org/abs/1910.10683] -> `sources/B_t5_c4.pdf`, `sources/B_t5_c4.txt` (Abschnitt 2.2).

Common Crawl liefert laut Papier ca. 20 TB Text pro Monat, "der Großteil ist keine natürliche Sprache", sondern Kauderwelsch, Menüs, Fehlermeldungen, Duplikate. Regeln:
- Nur Zeilen behalten, die mit **Satzzeichen** enden (Punkt, Ausrufe-, Fragezeichen, Anführungszeichen).
- Seiten mit **weniger als 3 Sätzen** raus. Nur Zeilen mit **mindestens 5 Wörtern** behalten.
- Seiten mit einem Wort aus der "Dirty, Naughty, Obscene or Otherwise Bad Words"-Liste raus.
- Zeilen mit "Javascript" raus. Seiten mit "lorem ipsum" raus. Seiten mit der geschweiften Klammer "{" raus (Code).
- Zeilen mit "terms of use", "privacy policy", "cookie policy", "uses cookies" usw. raus.
- Dedup: von jeder 3-Satz-Folge, die mehrfach vorkommt, bleibt nur eine.
- Sprache: langdetect, mindestens **0,99** Wahrscheinlichkeit für Englisch.

### 1.3 CCNet (Facebook, 2019): Perplexität als Filter
Quelle: [https://arxiv.org/abs/1911.00359] -> `sources/B_ccnet.pdf`, `sources/B_ccnet.txt`.

- Man trainiert ein Sprachmodell (KenLM) auf Wikipedia. Je **kleiner** die Perplexität eines Absatzes, desto näher am Wikipedia-Stil.
- Die Daten werden nach Perplexität in drei Teile geteilt: **head, middle, tail**. Die Schwellen sind **pro Sprache verschieden**, weil die Perplexitätsverteilung von der Größe der Wikipedia abhängt (Papier nennt dafür keine Zahl im Haupttext).
- Befund der Autoren: Perplexität sei "a relative good proxy for quality". Journalistischer, gut geschriebener Text landet im head.
- **Wichtige Fehler laut Papier:** Dokumente mit vielen Schlüsselwort-Listen kommen durch Dedup und Spracherkennung, bekommen aber **hohe Perplexität**. Gültiger Text mit anderem Vokabular als Wikipedia (Blog-Kommentare, Fachforen mit Jargon) landet im tail.
- Die Autoren entfernen deshalb **nichts** nach dem LM-Wert. Sie liefern nur die Einteilung.

### 1.4 FineWeb und FineWeb-Edu (Hugging Face, 2024)
Quelle: [https://arxiv.org/abs/2406.17557] -> `sources/B_fineweb.pdf`, `sources/B_fineweb.txt`.

FineWeb-Regeln (Abschnitt 3.6): Das Team sammelte über 50 Kennzahlen für einen "guten" und einen "schlechten" Datensatz und suchte Stellen im Histogramm, wo der schlechte Satz häufiger ist. Aus 16 Kandidaten blieben drei:
- Anteil der Zeilen mit Satzzeichen am Ende **<= 0,12** -> Dokument raus (10,14 % der Tokens).
- Zeichenanteil in doppelten Zeilen **>= 0,1** -> raus (12,47 %). Gopher nutzte 0,2.
- Anteil der Zeilen **kürzer als 30 Zeichen >= 0,67** -> raus (3,73 %).
- Alle drei zusammen: rund **22 %** der Tokens weg, Gesamtleistung stieg um etwa 1 %.
- Den C4-Satzzeichen-Filter ("jede Zeile") ließen sie weg, weil er laut Papier zu viel Text entfernt (rund 30 % der Tokens statt 10,14 % beim FineWeb-Filter).

FineWeb-Edu (Abschnitt 4, Anhang F.1):
- Llama-3-70B-Instruct bewertete **460.000** Seiten auf einer Skala **0 bis 5** (additives Punktesystem).
- Auf diesen Noten wurde ein kleines Regressionsmodell (Snowflake-arctic-embed-m, 410.000 Trainings-, 50.000 Test-Beispiele) trainiert, um alle 15 Billionen Tokens zu bewerten (6.000 H100-GPU-Stunden).
- **Schwelle: Note >= 3** behalten. F1-Wert des Classifiers bei Schwelle 3: **82 %**. Ergebnis: 1,3 Billionen Tokens. MMLU stieg von 33 % auf 37 %, ARC von 46 % auf 57 %.
- Die Autoren ließen das LLM auf Grundschul-/Mittelschulniveau achten, damit es nicht nur Fachtexte (arXiv) bevorzugt.

Der Prompt (Wortlaut, Anhang F.1, gekürzt wiedergegeben; Original in `sources/B_fineweb.txt`, Zeilen 1375-1404):
- +1 Punkt: Text enthält grundlegende Information zu Bildungsthemen, auch mit Werbung dazwischen.
- +1 weiterer Punkt: behandelt Bildungsthemen, aber oberflächlich, unorganisiert oder mit unzusammenhängendem Stil.
- +1 dritter Punkt: für Unterricht geeignet, führt Schlüsselbegriffe ein, zusammenhängend, aber nicht umfassend.
- +1 vierter Punkt: sehr relevant für Bildung (Niveau höchstens Grundschule), klarer und konsistenter Stil, wie ein Lehrbuchkapitel, mit wenig Irrelevantem.
- +1 fünfter Punkt: herausragender Bildungswert, folgt detaillierter Argumentation, leicht verständlich, tiefe Einsichten, ohne nicht-bildenden Inhalt.
- Danach: "Briefly justify your total score, up to 100 words" und Ausgabe im Format "Educational score: <total points>".

### 1.5 DCLM (2024): fastText-Classifier
Quelle: [https://arxiv.org/abs/2406.11794] -> `sources/B_dclm.pdf`, `sources/B_dclm.txt` (Abschnitt 4.4, Tabellen 4 und 5).

- Verglichen wurden u. a. Pagerank, SemDedup, AskLLM, **Perplexitäts-Filter**, Top-k-Logits und fastText. Ergebnis CORE-Wert (1B-1x): Perplexität **29,0**, AskLLM 28,6, Top-k-Logits 29,2, **fastText 30,2**. fastText gewinnt.
- Trainiert wird mit rund **400.000** Dokumenten, halb positiv, halb negativ. Negative = Zufallsstichprobe aus Web-Daten.
- Positive Beispiele = **OpenHermes 2.5** (Anweisungs-Daten, 100.000 Beispiele) plus gut bewertete Posts aus **r/ExplainLikeImFive**. Das brachte +3,5 Punkte CORE gegenüber Wikipedia/OpenWebText2/Büchern als Vorbild.
- **Schwelle: die besten 10 %** der Dokumente. Tabelle 5 (7B-1x): Top-10 % -> CORE 41,0; Top-15 % -> 39,8; Top-20 % -> 38,7.

### 1.6 Nemotron-CC (NVIDIA, 2024)
Quelle: [https://arxiv.org/abs/2412.02595] -> `sources/B_nemotron_cc.pdf`, `sources/B_nemotron_cc.txt` (Abschnitt 2).

- Problem: FineWeb-Edu- und DCLM-Classifier haben laut Papier nur rund **10 % Recall** bei hochwertigen Tokens. Für sehr lange Trainingsläufe zu wenig.
- Lösung: **Ensemble aus drei Classifiern**: FineWeb-Edu mit Mistral-8x22B-Labels, FineWeb-Edu mit Nemotron-340B-Labels, und der DCLM-Classifier.
- Jeder Classifier teilt die Dokumente in **20 Töpfe (0 bis 19)** zu je ca. 5 %. Der Endwert ist das **Maximum** der drei Werte.
- Danach fünf Labels nach Leistung beim Weitertraining (Tabelle 2): High (Topf 19; 553 Mrd. Tokens, 12,63 %), Medium-High (18; 504 Mrd., 11,52 %), Medium (12-17; 2.023 Mrd., 46,24 %), Medium-Low (7-11; 894 Mrd., 20,43 %), Low (0-6; 402 Mrd., 9,18 %).
- Heuristik-Filter (Gopher/C4-Stil) werden **nicht** mehr auf die guten Töpfe angewendet, weil sie 18,1 % der "hochwertigen" Tokens entfernten. Sie laufen nur noch auf den schlechten.
- Extraktor: Justext bringt 28,6 % mehr hochwertige Tokens als Trafilatura.
- Schlechte Texte werden **umgeschrieben** (Wikipedia-Stil), gute zu Frage-Antwort-Paaren u. Ä. verarbeitet. Ergebnis: 6,3 Billionen Tokens, davon "HQ" 1,1 Billionen.

### 1.7 Was das heißt (Abstraktion)
Alle Filter sind **Stellvertreter**. Regeln prüfen Form (Zeilenende, Wortlänge). Classifier prüfen Ähnlichkeit zu einem Vorbild (Wikipedia, Lehrbuch, ELI5). LLM-Noten prüfen "Bildungswert" nach einem Prompt. Zielgröße ist am Ende immer: Verbessert das Training die Testwerte? Das ist keine Aussage über Wahrheit oder Originalität.

---------------------------------------------------------------------

## 2. Informationstheorie: Surprisal, Perplexität, Kompression, lexikalische Vielfalt

### 2.1 Surprisal, Perplexität, Kompression sind dasselbe Maß
- Surprisal eines Wortes = -log2 P(Wort | Kontext), in Bit. Mittelwert über den Text = Kreuzentropie. Perplexität = 2 hoch Kreuzentropie.
- Delétang u. a. 2023 ("Language Modeling is Compression"): Ein Sprachmodell kann mit arithmetischer Kodierung als verlustfreier Kompressor dienen. Maximierung der Log-Wahrscheinlichkeit ist dasselbe wie Minimierung der Kompressionslänge. Quelle: [https://arxiv.org/abs/2309.10668] -> `sources/B_deletang.pdf`, `sources/B_deletang.txt`.
- Zahlen (Tabelle 1, 1 GB je Datensatz, kleiner = besser): enwik9 (Wikipedia-Text): gzip **32,3 %**, LZMA2 **23,0 %**, Chinchilla 70B **8,3 %**, Llama 2 (7B) 8,9 %. Zufallsdaten: alle ca. 100 % (nicht komprimierbar). Chinchilla 70B komprimiert ImageNet-Bildstücke auf **43,4 %** und LibriSpeech-Audio auf **16,4 %** (Text-Modell schlägt PNG 58,5 % und FLAC 30,3 %; Abstract). Hinweis: Die Tabellenwerte für Chinchilla 70B bei Kontext 2048 sind ImageNet 48,0 % und LibriSpeech 21,0 %. Die Abstract-Werte 43,4/16,4 % gelten für die im Abstract genannte Messung. Das Papier berichtet auch, dass die Modellgröße in der "angepassten" Rate mitzählt (dann sieht ein 70B-Modell auf 1 GB schlecht aus).
- Hutter Prize: Seit 2006 Geld für kleinere Kompression von enwik9 (erste 10^9 Byte der englischen Wikipedia, 1 GB); **5.000 EUR je 1 % Verbesserung, 500.000 EUR Gesamtsumme**. Idee der Organisatoren: gutes Vorhersagen von Text = Intelligenz. Quelle: [https://en.wikipedia.org/wiki/Hutter_Prize] -> `sources/B_hutter.md`.

### 2.2 gzip-Kompressionsrate als Maß für Wiederholung und Leere
- Ntoulas u. a. (WWW 2006), "Detecting Spam Web Pages through Content Analysis": Kompressionsrate = unkomprimierte Größe / komprimierte Größe, mit GZIP gemessen. Verteilung der Seiten: glockenförmig, **Modus 2,0, Median 2,1, Mittel 2,11**. **70 % aller Stichproben-Seiten mit Rate >= 4,0 waren Spam.** Jenseits 4,0 wird die Kurve unruhig (wenige Seiten). Quelle: [https://cs.brynmawr.edu/Courses/cs380/fall2006/ntoulas_spam.pdf] -> `sources/B_ntoulas_spam.pdf`, `sources/B_ntoulas_spam.txt` (Abschnitt 4.6, Abbildung 9). Bei 4,8 % der Seiten wird die Datei durch gzip größer (sehr kurze Seiten).
- Einordnung durch SEJ: ob Suchmaschinen das heute nutzen, sei wegen fehlender Transparenz nicht sicher. [https://www.searchenginejournal.com/how-compression-can-be-used-to-detect-low-quality-pages/530916] -> `sources/B_sej_compression.md`.
- **EIGENER TEST** (Node.js, zlib/gzip, Rate = Bytes roh / Bytes gzip, 6.000 Zeichen): normaler englischer Text (Google-Seite) **2,53**; ein Satz 150-mal wiederholt **63,64**; dieselben Wörter zufällig gemischt **2,31**; 6.000 Zufallsbuchstaben a-z **1,65**. Lehre: gzip erkennt **Wiederholung** gut. Es erkennt **Wort-Kauderwelsch nicht** (2,31 liegt nahe an 2,53). Der Test ist nicht aus einer Quelle, sondern selbst gemessen. Er ist nur ein Hinweis, kein Beleg.

### 2.3 Perplexität: was sie zeigt, wo sie versagt
- Zeigt: wie "erwartbar" ein Text für ein Modell ist. Gut für grobe Aussortierung von Wikipedia-fernem Müll (CCNet).
- Versagt, belegt:
  - Wang u. a. 2022, "Perplexity by PLM Is Unreliable for Evaluating Text Quality" ([https://arxiv.org/abs/2210.05892] -> `sources/B_ppl_unreliable.md`): (i) **Kurze Texte** haben eher höhere PPL als lange. (ii) **Wiederholte Textstücke senken die PPL**, obwohl das die Qualität nicht verbessert. (iii) Schon das Entfernen des letzten Satzzeichens kann die PPL stark erhöhen, obwohl Menschen den Unterschied kaum merken.
  - Gopher: Wiederholungen haben hohe Wahrscheinlichkeit, sind aber nicht hochwertig (siehe 1.1).
  - CCNet: Keyword-Listen bekommen hohe PPL, Jargon-Foren auch (siehe 1.3). Das heißt: **Hohe PPL kann Kauderwelsch, aber auch legitimen Fachtext bedeuten.** Niedrige PPL kann guten Text, aber auch Wiederholung oder glatten Standardtext bedeuten.
  - DCLM: Perplexitäts-Filter schneidet schlechter ab als ein fastText-Classifier (29,0 gegen 30,2 CORE).
- Folge (Abstraktion): PPL ist ein Maß für "Ähnlichkeit zum Trainingsmodell", nicht für Qualität. Das gilt auch für KI-Text: Er hat oft niedrige PPL, weil er vom selben Typ Modell stammt. Details dazu sind Thema A.

### 2.4 Lexikalische Vielfalt: TTR, MTLD, MATTR
Quelle: [https://pmc.ncbi.nlm.nih.gov/articles/PMC4490052] -> `sources/B_mtld_pmc.md` (Fergadiotis u. a., Psychometrische Prüfung).
- **TTR** (Type-Token-Ratio) = verschiedene Wörter / alle Wörter. Fehler: hängt von der **Textlänge** ab (lange Texte haben zwangsläufig niedrigere TTR). Vergleiche über verschieden lange Texte sind daher verzerrt.
- **MTLD** (McCarthy 2005): Man geht Wort für Wort durch den Text und rechnet die laufende TTR. Fällt sie auf den Grenzwert (Standard **0,72**), zählt ein "Faktor", und die Zählung beginnt neu. **MTLD = Wortzahl / Faktorenzahl**. Am Ende wird der Rest als Teilfaktor gezählt. Dann wird das Ganze rückwärts wiederholt und beide Werte gemittelt. Beispiel im Papier: 300 Wörter und 4,1 Faktoren geben 73,17.
- **MATTR**: TTR in einem gleitenden Fenster fester Länge (z. B. 10 Wörter), Mittelwert aller Fenster.
- Befund: MTLD und MATTR waren "relativ reine" Maße der Vielfalt. D und HD-D hingen noch mit der TTR und damit der Länge zusammen. MTLD korrelierte nur **r = 0,32** mit TTR, aber 0,84 mit Maas und 0,85 mit Yules K. MTLD ist besonders bei Texten **über 100 Wörter** kaum längenabhängig (Koizumi & In'nami 2012, zitiert im selben Papier).
- Grenzen: Eine hohe Vielfalt kann Kauderwelsch sein (zufällige Wörter haben maximale Vielfalt). Niedrige Vielfalt kann ein Fach-Text mit festen Begriffen sein.
- **EIGENER TEST** (gleiche 6.000 Zeichen wie in 2.2, MTLD mit 0,72, kleingeschriebene Buchstabenwörter): normaler Text **MTLD 67,2** (TTR 0,38), wiederholter Satz **MTLD 12,0**. Nur Hinweis.

---------------------------------------------------------------------

## 3. LLM-as-a-Judge zur Qualitätsbewertung

### 3.1 Stärken
Zheng u. a. 2023, "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena": [https://arxiv.org/abs/2306.05685] -> `sources/B_judge_zheng.pdf`, `sources/B_judge_zheng.txt`.
- GPT-4 stimmt mit menschlichen Experten zu **über 80 %** überein. Ohne Unentschieden: **85 %**, während Menschen untereinander nur **81 %** übereinstimmen (Abschnitt 4.2).
- Menschen hielten GPT-4-Urteile bei Abweichung in **75 %** der Fälle für vernünftig und änderten in **34 %** ihre Wahl.
- Vorteil: billig, schnell, skalierbar. Das nutzt auch FineWeb-Edu (Abschnitt 1.4).

### 3.2 Bekannte Verzerrungen
- **Positions-Verzerrung:** Die meisten Richter bevorzugen die erste Antwort. Test mit zwei fast gleichen Antworten: **nur GPT-4 war in mehr als 60 % der Fälle konsistent** (Zheng, Abschnitt 3.3). Claude-v1 zeigte auch eine Namens-Verzerrung ("Assistant A"). Wang u. a. 2023: Allein durch Tauschen der Reihenfolge schlug Vicuna-13B den ChatGPT in **66 von 80** Fragen, wenn ChatGPT der Richter war. Quelle: [https://arxiv.org/abs/2305.17926] -> `sources/B_judge_position.pdf`, `sources/B_judge_position.txt`. Gegenmittel dort: mehrere Reihenfolgen mitteln, erst Begründung dann Note, Mensch bei knappen Fällen.
- **Längen-Verzerrung ("Verbosity"):** Zheng baute einen "Repetitive List"-Angriff: 23 Antworten mit Liste wurden durch umformulierte, inhaltsgleiche Doppel-Einträge aufgebläht. Die meisten Richter fielen darauf herein, GPT-4 am wenigsten. Dubois u. a. 2024 ("Length-Controlled AlpacaEval", [https://arxiv.org/abs/2404.04475] -> `sources/B_lc_alpacaeval.md`): Die Längenkorrektur hob die Spearman-Korrelation mit dem Chatbot Arena von **0,94 auf 0,98**.
- **Selbst-Bevorzugung:** Zheng: GPT-4 bevorzugt sich selbst mit **10 %** höherer Gewinnrate, Claude-v1 mit **25 %**; GPT-3.5 nicht; die Autoren sagen selbst, die Daten reichen für ein sicheres Urteil nicht. Panickssery u. a. 2024 ([https://arxiv.org/abs/2404.13076] -> `sources/B_selfpref.pdf`, `sources/B_selfpref.txt`): GPT-4 und Llama 2 erkennen eigene Texte besser als Zufall. Nach Feintuning gibt es einen **linearen Zusammenhang** zwischen Fähigkeit, sich selbst zu erkennen, und der Stärke der Selbst-Bevorzugung.
- Schwäche bei Mathe und Logik: Der Richter kann falsche Antworten nicht prüfen, wenn er selbst die Lösung nicht kann (Zheng, Abschnitt 3.3).

### 3.3 Folge für Slop-Messung
Ein LLM-Richter belohnt Länge und glatten Stil. Das ist genau das Muster, das Slop hat. Ein LLM-Richter ist also schlecht darin, Slop zu erkennen, wenn man ihn nicht gegen Länge kontrolliert und nicht gegen Position mittelt. (Das ist eine Schlussfolgerung aus den Quellen, keine eigene Messung.)

---------------------------------------------------------------------

## 4. Lesbarkeit: Flesch, Flesch-Amstad, Wiener Sachtextformel, LIX

Quelle für alle Formeln: [https://de.wikipedia.org/wiki/Lesbarkeitsindex] -> `sources/B_de_wiki_lesbarkeitsindex.md`. LIX: [https://de.wikipedia.org/wiki/Lix_(Lesbarkeitsindex)] -> `sources/B_de_wiki_lix.md`. WSTF-Rechner (Wiener Sachtextformel, vier Merkmale, "reine Oberflächenmerkmale"): [https://www.leichtlesbar.de/wiener-sachtextformel.html] -> `sources/B_wsf_leichtlesbar.md`; Python-Code: [https://github.com/pablotheissen/wstf] -> `sources/B_wstf_github.md`.

| Formel | Rechnung | Bedeutung |
|---|---|---|
| Flesch Reading Ease (englisch) | FRE = 206,835 - 1,015 x ASL - 84,6 x ASW | je höher, desto leichter. 60-70 = "mittel", 13-15-Jährige. Tabelle bei Wikipedia: 0-30 sehr schwer, 90-100 sehr leicht (11-Jährige) |
| Flesch-Amstad (deutsch, Amstad 1978) | FRE_de = 180 - ASL - 58,5 x ASW | gleiche Skala. Wörter im Deutschen sind länger, deshalb neuer Wortfaktor |
| Flesch-Kincaid-Grade | FKGL = 0,39 x ASL + 11,8 x ASW - 15,59 | US-Schuljahr |
| Wiener Sachtextformel (Bamberger/Vanecek 1984) | WSTF1 = 0,1935 MS + 0,1672 SL + 0,1297 IW - 0,0327 ES - 0,875; WSTF2 = 0,2007 MS + 0,1682 SL + 0,1373 IW - 2,779; WSTF3 = 0,2963 MS + 0,1905 SL - 1,1144; WSTF4 = 0,2744 MS + 0,2656 SL - 1,693 | Schulstufe 4 (leicht) bis 15 (schwer) |
| LIX (Björnsson 1968) | LIX = A/B + (C x 100)/A | unter 40 Kinder-/Jugendliteratur; 40-50 Belletristik; 50-60 Sachliteratur; über 60 Fachliteratur |

Begriffe: ASL = Wörter pro Satz. ASW = Silben pro Wort. MS = Prozent Wörter mit 3 oder mehr Silben. SL = mittlere Satzlänge. IW = Prozent Wörter mit mehr als 6 Buchstaben. ES = Prozent einsilbige Wörter. A = Wortzahl, B = Satzzahl, C = Wörter mit mehr als 6 Buchstaben.
Beispielrechnung bei Wikipedia ("Alle meine Entchen"): 14 Wörter, 22 Silben -> ASL 14, ASW 1,57; WSTF1 = 3,8.

**Was sie messen:** nur Satzlänge und Wortlänge/Silben. Wikipedia sagt, sie sind "sprach- und textgenrespezifisch": Flesch (englisch) ist nicht ohne Neueichung auf Deutsch anwendbar. Silbenzählen am Rechner nur "näherungsweise", Tokenisieren oft unklar.
**Was sie nicht messen:** ob der Text stimmt, logisch ist, Neues sagt oder Wiederholung enthält. Ein sinnloser Text mit kurzen Wörtern und kurzen Sätzen gilt als "leicht". Das folgt aus der Formel (nur Längen gehen ein). Es gibt keine geprüfte Quelle dafür, dass diese Formeln Slop erkennen.
Lücke: Die deutsche Interpretationstabelle (Skala) für Flesch-Amstad konnte nicht aus einer gesicherten deutschen Quelle gezogen werden. Die Seiten fleschindex.de (JS) lieferten keinen Text. Die Wikipedia-Tabelle steht beim englischen FRE.

---------------------------------------------------------------------

## 5. Google Search Quality Rater Guidelines (RG) und Helpful Content

Wichtig vorab: Die RG sind **Anleitung für menschliche Bewerter**. Google schreibt selbst: Sie sind "kein Leitfaden, um auf Platz 1 zu kommen", die Noten beeinflussen das Ranking nicht direkt. [https://developers.google.com/search/docs/fundamentals/using-gen-ai-content] -> `sources/B_google_genai.md`.

Version: Die heruntergeladene PDF trägt das Datum **10. Dezember 2026**. Quelle: [https://guidelines.raterhub.com/searchqualityevaluatorguidelines.pdf] -> `sources/B_qrg.pdf`, Text `sources/B_qrg.txt` (Zeile 1).

### 5.1 E-E-A-T (Abschnitt 3.4, Text-Zeilen 1442-1497)
- **Trust** (Vertrauen) steht im Zentrum und ist das wichtigste Mitglied: "untrustworthy pages have low E-E-A-T no matter how Experienced, Expert, or Authoritative they may seem".
- **Experience:** eigene Erfahrung (Beispiel: Produkttest von jemandem, der es benutzt hat, gegen "Review" von jemandem ohne Nutzung).
- **Expertise:** Wissen oder Können für das Thema.
- **Authoritativeness:** gilt als Anlaufstelle für das Thema.

### 5.2 Qualität des Hauptinhalts (Abschnitt 3.2, Zeilen 1131-1171)
"Qualität kann für die meisten Seiten an **Aufwand (effort), Originalität und Talent/Können** gemessen werden." Für Info-Seiten und YMYL zählt zusätzlich **Genauigkeit**.
Effort: "the extent to which a human being actively worked to create satisfying content". Das automatische Erzeugen tausender Seiten ohne Aufsicht, Kuratierung usw. "would not be considered to have effort".

### 5.3 Lowest-Gründe zu Qualität und Inhalt (Abschnitt 4.0, Zeilen 1636-1650)
Eine Seite bekommt "Lowest", wenn z. B.:
- sie Kauderwelsch ist ("gibberish or otherwise makes no sense"),
- der Hauptinhalt mit **wenig bis keinem Aufwand und keiner Originalität** entstand und **keinen Mehrwert** gegenüber ähnlichen Seiten hat,
- der Inhalt mit so wenig Aufwand, Originalität, Können entstand, dass die Seite ihren Zweck verfehlt.

### 5.4 Scaled Content Abuse (Abschnitt 4.6.5, Zeilen 2335-2362) und die KI-Frage
Definition: Viele Seiten werden **vor allem zum Nutzen des Website-Betreibers** erzeugt, nicht der Nutzer; typisch große Mengen unoriginaler Inhalt mit wenig bis keinem Mehrwert, "no matter how it's created". Beispiele (Wortlaut sinngemäß):
- Automatische Werkzeuge ("generative AI or otherwise") als Weg mit wenig Aufwand, viele Seiten ohne Mehrwert zu erzeugen.
- Scraping von Feeds/Suchergebnissen, auch mit Synonymisieren, Übersetzen, Verschleierung.
- Zusammenkleben von Inhalten verschiedener Seiten ohne Mehrwert.
- Mehrere Websites, um den Massencharakter zu verstecken.
- Viele Seiten, deren Inhalt für Leser kaum Sinn ergibt, aber Suchbegriffe enthält.
Rater sollen "Lowest" geben, wenn sie nach dem Blick auf mehrere Seiten der Website Scaled Content Abuse stark vermuten, **auch wenn unklar ist, ob KI im Spiel war**.

### 5.5 Wenig Aufwand / KI-Inhalt (Abschnitt 4.6.6, Zeilen 2365-2431; Abschnitt 5.2, Zeilen 3617-3750)
- **Lowest**, wenn "all or almost all" des Hauptinhalts kopiert, umformuliert, eingebettet, **"auto or AI generated"** oder neu gepostet wurde, mit wenig bis keinem Aufwand, Originalität und Mehrwert.
- **Low**, wenn **viel** davon so entstand, mit "a low amount of effort" durch Redaktion, Kuratierung oder etwas Eigenem (Abschnitt 5.2.1). Beispiele: "Best"-Listen aus bestehenden Reviews; Reposts mit wenig Kommentar.
- Klarstellung: "the use of Generative AI tools alone does not determine the level of effort or Page Quality rating." KI kann für gute und schlechte Inhalte benutzt werden.
- Erkennungshinweise für umformulierte Inhalte (Zeilen 2497-2505): enthält nur allgemein bekannte Fakten; hohe Überlappung mit Wikipedia/Referenzseiten; fasst eine Seite ohne Mehrwert zusammen; **Wörter wie "As an AI language model"**.
- **Filler** (Abschnitt 5.2.2): "low-effort content that adds little value"; **Low**, wenn viel prominenter Füllstoff das Hilfreiche versteckt. Beispiel: Seite "How many centimeters are in a meter?" mit viel unnützem Zusatz.
- Neu in der Version von Januar 2025: Definition von "Generative AI" in 2.1 und die Fassung der Spam-Abschnitte (expired domain abuse, site reputation abuse, scaled content abuse). Quelle: [https://www.searchenginejournal.com/google-updates-search-quality-rater-guidelines-what-to-know/538259] -> `sources/B_sej_qrg_update.md`. (Der Stand 2026 steht in der PDF selbst, s. o.)

### 5.6 Spam-Policy und "Helpful Content"-Fragen
- Spam-Policy "Scaled content abuse": viele Seiten "for the primary purpose of manipulating search rankings and not helping users", "no matter how it's created", u. a. "using generative AI tools ... to generate many pages without adding value". [https://developers.google.com/search/docs/essentials/spam-policies] -> `sources/B_google_spam.md` (Zeilen 155-165).
- KI-Leitfaden von Google: Generative Modelle "predict a likely sequence of words" statt Fakten abzurufen, deshalb Faktencheck nötig; Herkunft der Inhalte offenlegen ist hilfreich (`sources/B_google_genai.md`).
- "Creating helpful, reliable, people-first content" [https://developers.google.com/search/docs/fundamentals/creating-helpful-content] -> `sources/B_google_helpful.md`. Auswahl der Selbstprüf-Fragen (Zeilen 18-66 der Datei):
  - Inhalt / Qualität: "Does the content provide original information, reporting, research, or analysis?"; "...substantial, complete, or comprehensive description"; "insightful analysis ... beyond the obvious"; "substantial value when compared to other pages in search results?"; "Is the content produced well, or does it appear sloppy or hastily produced?"; "mass-produced by or outsourced to a large number of creators ...?"
  - Expertise: "Does your content clearly demonstrate first-hand expertise ...?"
  - Suchmaschinen-zuerst-Warnzeichen: "Are you using extensive automation to produce content on many topics?"; "mainly summarizing what others have to say without adding much value?"; "writing to a particular word count ...? (No, we don't.)"; "leave readers feeling like they need to search again".
  - Offenlegung: "Is the use of automation, including AI-generation, self-evident to visitors through disclosures?"

---------------------------------------------------------------------

## FUER_BROWSER_WERKZEUG

Alles unten läuft **offline im Browser** mit JavaScript. Nichts braucht ein Modell. Alle Schwellen sind **Quelle + Zahl**. Wo keine Quelle eine Schwelle nennt, steht "keine belegte Schwelle".

### A. Gopher-Regeln (Quelle: Gopher-Papier, Abschnitt 1.1)
Eingabe: Text `t`. Zerlegung: Wörter = durch Leerzeichen getrennte Stücke; Zeilen = durch Zeilenumbruch getrennt; Absätze = durch Leerzeile getrennt (Gopher beschreibt die Zerlegung nicht genauer; das ist eine Annahme).
- Wortzahl `n` im Bereich 50 bis 100000.
- mittlere Wortlänge = Summe der Zeichen aller Wörter / `n`, im Bereich 3 bis 10.
- `#`-Quote = Anzahl "#" / `n` <= 0,1. "..."-Quote = Anzahl ("..." oder "…") / `n` <= 0,1.
- Zeilen mit Aufzählungspunkt am Anfang <= 90 %. Zeilen, die mit "..." enden, <= 30 %.
- Wörter mit mindestens einem Buchstaben >= 80 % (`/\p{L}/u`).
- Stoppwörter: englisch mindestens 2 von {the, be, to, of, and, that, have, with}. Für Deutsch gibt es **keine belegte Liste**.
- Doppelte Zeilen: Anteil <= 0,30; Zeichenanteil <= 0,20. Doppelte Absätze: gleiche Grenzen.
- Häufigstes n-Gramm (Wörter), n = 2, 3, 4: Zeichen in allen Vorkommen dieses n-Gramms / Gesamtzeichen <= 0,20 / 0,18 / 0,16.
- Doppelte n-Gramme für n = 5 bis 10: Zeichenanteil aller n-Gramme, die mehr als einmal vorkommen (überlappende Zeichen nur einmal) <= 0,15 / 0,14 / 0,13 / 0,12 / 0,11 / 0,10.

Skizze für das Zählen der doppelten n-Gramme:
```js
function dupNgramFrac(words, n){
  const cnt = new Map();
  for (let i=0;i<=words.length-n;i++){ const k=words.slice(i,i+n).join(' '); cnt.set(k,(cnt.get(k)||0)+1); }
  const covered = new Uint8Array(words.length);
  for (let i=0;i<=words.length-n;i++){
    if (cnt.get(words.slice(i,i+n).join(' '))>1) for (let j=i;j<i+n;j++) covered[j]=1; // Überlappung nur einmal
  }
  let c=0, tot=0;
  words.forEach((w,i)=>{ tot+=w.length; if(covered[i]) c+=w.length; });
  return c/tot; // mit Grenze aus Tabelle A1 vergleichen
}
```
Für n = 2 bis 4 zählt Gopher nur das **häufigste** n-Gramm: Anteil = (häufigste Anzahl x Länge in Zeichen) / Gesamtzeichen. (Die genaue Zeichenzählweise im Papier ist nicht angegeben; das hier ist eine Näherung.)

### B. C4-Regeln (Quelle: C4-Papier, Abschnitt 1.2) und FineWeb-Regeln (Abschnitt 1.4)
- Anteil der Zeilen, die mit `. ! ? "` enden. FineWeb: Anteil <= 0,12 -> auffällig.
- Zeichenanteil in doppelten Zeilen: FineWeb >= 0,1 -> auffällig (Gopher: 0,2).
- Anteil Zeilen unter 30 Zeichen: FineWeb >= 0,67 -> auffällig.
- C4: weniger als 3 Sätze, Zeilen unter 5 Wörtern, "{", "lorem ipsum", "javascript", "privacy policy" usw.
- Wichtig: Diese Zeilenregeln sind für **Webseiten** gedacht (Text aus HTML mit Zeilenumbrüchen). Bei Fließtext ohne Zeilenumbrüche (ein langer Absatz) taugen sie nicht; keine belegte Anpassung.

### C. gzip-Kompressionsrate (Quelle: Ntoulas 2006, Abschnitt 2.2)
```js
async function gzipRatio(text){
  const raw = new TextEncoder().encode(text);
  const cs = new Blob([raw]).stream().pipeThrough(new CompressionStream('gzip'));
  const out = new Uint8Array(await new Response(cs).arrayBuffer());
  return raw.length / out.length;      // roh / komprimiert, wie im Papier
}
```
- Normaler Web-Text: Modus **2,0**, Median **2,1**, Mittel **2,11** (Ntoulas, Webseiten inkl. HTML). Eigener Test mit reinem Text: 2,53.
- Rate **>= 4,0**: 70 % dieser Seiten waren Spam (Ntoulas). Das gilt für **HTML-Seiten**; für reinen Text ohne Markup ist die Verteilung eine andere. **Keine belegte Schwelle für Reintext.**
- Sehr kurze Texte (wenige hundert Zeichen): gzip-Kopf macht die Rate unzuverlässig (Ntoulas: 4,8 % der Seiten werden größer). Mindestlänge sollte Teil der Anzeige sein (eigene Empfehlung, nicht belegt).
- Grenze: Erkennt Wiederholung, nicht Wort-Kauderwelsch (eigener Test 2.2).

### D. TTR und MTLD (Quelle: PMC4490052, Abschnitt 2.4)
- TTR = |Menge der Wörter| / Wortzahl. Nur zum Vergleich gleich langer Texte.
- MTLD mit Grenzwert **0,72**, vorwärts und rückwärts gemittelt:
```js
function mtld(tokens, th=0.72){
  const one = t => { let f=0, types=new Set(), n=0;
    for (const w of t){ n++; types.add(w); if (types.size/n <= th){ f++; types=new Set(); n=0; } }
    if (n>0) f += (1 - types.size/n) / (1 - th);   // Teilfaktor für den Rest
    return t.length / f; };
  return (one(tokens) + one([...tokens].reverse())) / 2;
}
```
- Der Teilfaktor-Rest ist die Standardform nach McCarthy & Jarvis; das PMC-Papier beschreibt ihn nicht im Detail (nur "Wortzahl / Faktorzahl", vorwärts und rückwärts). Die Formel für den Rest ist hier eine Annahme.
- Eigener Test: normaler Text 67,2; Wiederholungstext 12,0. **Keine belegte Schwelle** für "Slop".
- Mindestlänge: Quelle nennt MTLD als kaum längenabhängig ab über 100 Wörtern.

### E. Satzlängen-Streuung (Standardabweichung der Satzlängen)
- Für die Streuung selbst gibt es in den gesammelten Quellen **keine belegte Schwelle**. Die Formeln aus Abschnitt 4 nutzen nur den Mittelwert (ASL, SL). Streuung = Standardabweichung der Wortzahl pro Satz, optional geteilt durch den Mittelwert. Das ist eine eigene Kennzahl und muss als solche gekennzeichnet werden.
- Satzende: Punkt, Ausrufe-, Fragezeichen. Abkürzungen ("z. B.", "Dr.") verfälschen das; Wikipedia sagt, Satzgrenzen seien meist zuverlässig, Wort-Tokenisierung unklar.

### F. Lesbarkeit (Quelle: Wikipedia, Abschnitt 4)
- Wörter: Folgen von Buchstaben. Silben im Deutschen näherungsweise = Zahl der Vokalgruppen (`/[aeiouyäöü]+/gi`); für "ei", "au", "eu", "ie" ergibt das eine Silbe. Das ist eine Näherung, keine belegte Regel.
- Flesch-Amstad: `180 - ASL - 58.5*ASW`.
- WSTF1 bis 4: Formeln aus der Tabelle in Abschnitt 4. Ergebnis auf 4 bis 15 begrenzen ist Konvention der Skala (Wikipedia: "Skala beginnt bei Stufe 4 und endet bei 15").
- LIX: `A/B + 100*C/A` mit C = Wörter länger als 6 Buchstaben.

### G. Was sich im Browser nicht belegt berechnen lässt
- Perplexität / Surprisal: braucht ein Modell. Ein kleines Modell per WebAssembly wäre möglich, aber ohne belegte Schwelle (CCNet sagt: Schwellen pro Sprache verschieden).
- Bildungswert-Note (FineWeb-Edu), DCLM-Score, LLM-Richter: brauchen Modelle.
- Dedup per MinHash (13-Gramme, Jaccard > 0,8): im Browser machbar, aber nur gegen einen Vergleichstext; für ein einzelnes Dokument bedeutungslos.

### H. Empfehlung für die Anzeige
Zeige jede Kennzahl mit drei Teilen: **Wert**, **belegte Vergleichsgrenze mit Quelle**, **Satz "was diese Zahl nicht sagt"**. Keine Gesamtnote "Slop-Score" aus ungeprüften Mischungen (nicht belegt; verletzt das Prinzip, nichts zu erfinden).

---------------------------------------------------------------------

## Quellenliste (alle lokal vorhanden)

| Kurzname | URL | Lokale Datei |
|---|---|---|
| Gopher | https://arxiv.org/abs/2112.11446 | sources/B_gopher.pdf, B_gopher.txt |
| C4/T5 | https://arxiv.org/abs/1910.10683 | sources/B_t5_c4.pdf, B_t5_c4.txt |
| CCNet | https://arxiv.org/abs/1911.00359 | sources/B_ccnet.pdf, B_ccnet.txt |
| FineWeb | https://arxiv.org/abs/2406.17557 | sources/B_fineweb.pdf, B_fineweb.txt |
| DCLM | https://arxiv.org/abs/2406.11794 | sources/B_dclm.pdf, B_dclm.txt |
| Nemotron-CC | https://arxiv.org/abs/2412.02595 | sources/B_nemotron_cc.pdf, B_nemotron_cc.txt |
| Delétang | https://arxiv.org/abs/2309.10668 | sources/B_deletang.pdf, B_deletang.txt |
| Hutter Prize | https://en.wikipedia.org/wiki/Hutter_Prize | sources/B_hutter.md |
| Ntoulas Spam | https://cs.brynmawr.edu/Courses/cs380/fall2006/ntoulas_spam.pdf | sources/B_ntoulas_spam.pdf, .txt |
| SEJ Kompression | https://www.searchenginejournal.com/how-compression-can-be-used-to-detect-low-quality-pages/530916 | sources/B_sej_compression.md |
| PPL unzuverlässig | https://arxiv.org/abs/2210.05892 | sources/B_ppl_unreliable.md |
| MTLD / Lexik | https://pmc.ncbi.nlm.nih.gov/articles/PMC4490052 | sources/B_mtld_pmc.md |
| Zheng LLM-Richter | https://arxiv.org/abs/2306.05685 | sources/B_judge_zheng.pdf, .txt |
| Wang Positions-Bias | https://arxiv.org/abs/2305.17926 | sources/B_judge_position.pdf, .txt |
| Panickssery Selbstpräferenz | https://arxiv.org/abs/2404.13076 | sources/B_selfpref.pdf, .txt |
| LC-AlpacaEval | https://arxiv.org/abs/2404.04475 | sources/B_lc_alpacaeval.md |
| Lesbarkeit (Wikipedia de) | https://de.wikipedia.org/wiki/Lesbarkeitsindex | sources/B_de_wiki_lesbarkeitsindex.md |
| LIX (Wikipedia de) | https://de.wikipedia.org/wiki/Lix_(Lesbarkeitsindex) | sources/B_de_wiki_lix.md |
| WSTF-Rechner | https://www.leichtlesbar.de/wiener-sachtextformel.html | sources/B_wsf_leichtlesbar.md |
| WSTF-Code | https://github.com/pablotheissen/wstf | sources/B_wstf_github.md |
| Rater Guidelines | https://guidelines.raterhub.com/searchqualityevaluatorguidelines.pdf | sources/B_qrg.pdf, B_qrg.txt |
| SEJ Update RG | https://www.searchenginejournal.com/google-updates-search-quality-rater-guidelines-what-to-know/538259 | sources/B_sej_qrg_update.md |
| Google Spam-Policy | https://developers.google.com/search/docs/essentials/spam-policies | sources/B_google_spam.md |
| Google KI-Inhalt | https://developers.google.com/search/docs/fundamentals/using-gen-ai-content | sources/B_google_genai.md |
| Google Helpful Content | https://developers.google.com/search/docs/fundamentals/creating-helpful-content | sources/B_google_helpful.md |

## Lücken und Unsicherheiten
- Keine deutsche Interpretations-Skala für Flesch-Amstad aus gesicherter Quelle. Wikipedia-Tabelle gehört zum englischen FRE.
- Keine belegte Schwelle für gzip-Rate bei Reintext, MTLD, Satzlängen-Streuung.
- CCNet nennt keine konkreten Perplexitäts-Zahlen im Haupttext (Schwellen pro Sprache).
- Gopher-Zerlegung (Wörter, Absätze) und genaue n-Gramm-Zeichenzählung nicht vollständig spezifiziert.
- Delétang: Die Zahlen 43,4/16,4 % stehen im Abstract; die Tabelle nennt für Chinchilla 70B 48,0/21,0 %. Beides stammt aus dem Papier, die Bedingungen (Kontext, Chunking) unterscheiden sich vermutlich. Das habe ich nicht nachgeprüft.
- Eigene Tests (2.2, 2.4) sind kleine Einzelproben mit einem englischen Text, nicht repräsentativ.
- Die Version der Rater Guidelines ist die PDF vom 10.12.2026; ältere Fassungen wurden nicht verglichen.
- Zheng-Zahlen stammen von GPT-4 und älteren Modellen (2023); neuere Richter-Modelle nicht gemessen.
