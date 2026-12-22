# Thema C: Wie prüfen Menschen, ob Information gut ist oder Slop/Bullshit?

Stand: 22.12.2026. Alle lokalen Pfade beziehen sich auf `researches/26.12.22_slop_vs_qualitaet/`.
Regel: Jede Zahl hat eine URL und eine lokale Kopie. Was ich nur aus Suchtreffern oder aus zweiter Hand kenne, steht als solches da.

## 0. Kurzfassung (das Wichtigste in 8 Sätzen)

1. Die besten belegten Werkzeuge prüfen nicht den Text selbst, sondern seine Umgebung: Wer sagt das? Was sagen andere dazu? Wo kommt es her? (SIFT, Lateral Reading).
2. Profis (Faktenchecker) lasen eine unbekannte Seite kaum und verließen sie schnell. Sie waren genauer als Historiker und Studenten.
3. Bullshit ist nach Frankfurt Text, dem die Wahrheit egal ist. Das ist ein Merkmal der Haltung des Absenders, nicht des Inhalts. Darum passt es auf KI-Text so gut (Hicks et al. 2024).
4. Pseudo-tiefe Sätze erkennt man schlecht. In einer Studie fand eine klare Mehrheit zufällige Buzzword-Sätze mindestens "etwas tiefgründig" (Pennycook et al. 2015).
5. Der härteste Test für Wahrheit ist die Vorhersage mit Zahl und Frist. Tetlock zeigte: berühmte, selbstsichere Experten sind schlechte Vorhersager.
6. Texte, die nichts ausschließen (nicht falsifizierbar, vage), lernen wir nichts aus. Genau das ist die Stärke von LLM-Text und die Schwäche von Guru-Text.
7. Gute Texte sind überraschend (Graham), konkret (Orwell) und erklären viel mit wenig (Gurwinder: Verdichtung).
8. Grenze aller Werkzeuge: Sie brauchen Vorwissen und Zeit. Brandolini: Widerlegen kostet viel mehr als Behaupten.

---

## 1. Quellenkritik: SIFT, Lateral Reading, CRAAP

### 1.1 SIFT (Mike Caulfield, 2019)
- Vier Schritte: **S**top, **I**nvestigate the source, **F**ind better coverage, **T**race claims, quotes and media to the original context. [https://hapgood.us/2019/06/19/sift-the-four-moves/] (sources/C_sift_caulfield.md)
- Stop heißt: Nicht lesen oder teilen, bevor man weiß, was es ist. Und: Wer sich im Kaninchenbau verliert, soll anhalten und sich an das Ziel erinnern. (gleiche Quelle)
- Investigate the source: "Sixty seconds" reichen laut Caulfield, um zu wissen, woher etwas kommt, bevor man liest. (gleiche Quelle)
- Find better coverage: Manchmal ist die Quelle egal, nur die Behauptung zählt. Dann sucht man die beste Berichterstattung dazu. (gleiche Quelle)
- Caulfield sagt selbst: Schnelle, flache Prüfungen sind der Normalfall im Netz. Tiefe Prüfung nur, wenn es wichtig ist. (gleiche Quelle)
- Grundidee: Kontext wiederherstellen ("REcontextualizing"). (gleiche Quelle)
- Grenze, die Caulfield nennt: Wer lange in einem Thema steckt, hat "drei Viertel Vorsprung", weil er schon eine Hypothese hat ("Ist das eine New-World-Order-Seite?"). Wer nichts weiß, startet bei null. [https://hapgood.us/2016/12/19/yes-digital-literacy-but-which-one/] (sources/C_caulfield_which.md)

### 1.2 Lateral Reading (Wineburg und McGrew, Stanford)
- Studie: 10 Historiker, 10 Faktenchecker, 25 Stanford-Studenten bewerteten Webseiten, ihr Bildschirm wurde aufgezeichnet. [https://ed.stanford.edu/news/stanford-scholars-observe-experts-see-how-they-evaluate-credibility-information-online] (sources/C_stanford_ed_news_lateral.md)
- Ergebnis laut Stanford: Faktenchecker waren am schnellsten und genauesten, Historiker und Studenten ließen sich leicht täuschen. (gleiche Quelle)
- Faktenchecker lasen "lateral": kurz die Seite überfliegen, dann viele neue Tabs öffnen und Kontext von anderen Seiten holen. Historiker und Studenten lasen "vertikal", blieben auf der Seite. (gleiche Quelle)
- Täuschende Signale, auf die Historiker/Studenten hereinfielen: professioneller Name und Logo, viele wissenschaftliche Verweise, eine Non-Profit-Endung der Adresse. (gleiche Quelle)
- Zusatz: "Click restraint". Faktenchecker prüften die Trefferliste genauer, bevor sie klickten. Andere klickten auf hohe Plätze und verstanden nicht, dass SEO die Reihenfolge beeinflusst. (gleiche Quelle)
- Die Originalstudie (SSRN-Report, SAGE-Artikel 2019) war per Scraper gesperrt (HTTP 403). Ich stütze mich auf die Stanford-Pressemeldung und Poynter. Poynter: [https://www.poynter.org/fact-checking/2017/want-to-be-a-better-online-sleuth-learn-to-read-webpages-like-a-fact-checker] (sources/C_poynter_lateral.md). Suchtreffer-Auszug zum SAGE-Artikel: sources/C_wineburg_lateral_search.md.
- Hinweis zur Stichprobe: Mit 45 Personen ist die Studie klein. Sie ist ein starker Hinweis, kein Beweis für alle Menschen. (eigene Einordnung)
- Früherer Stanford-Bericht 2016: mehr als 7.800 Schüler- und Studentenantworten; laut Wineburg hatten bei einzelnen Aufgaben bis zu 80 bis 90 Prozent Mühe, Glaubwürdigkeit zu beurteilen. Beispiel: Über 80 Prozent der Oberstufenschüler fragten bei dem "Fukushima-Gänseblümchen"-Foto nicht nach der Herkunft. [https://www.npr.org/2016/11/22/503052574/stanford-study-finds-most-students-vulnerable-to-fake-news] (sources/C_sheg_2016_report_npr.md)
- Lernbar: In einem Online-Kurs (87 Studenten, vier Module à eine Stunde) lasen vorher nur 3 von 87 lateral, nachher 67 von 87. [https://misinforeview.hks.harvard.edu/article/lateral-reading-college-students-learn-to-critically-evaluate-internet-sources-in-an-online-course/] (sources/C_breakstone_lateral_2021.md). Einschränkung: ein Kurs, eine Uni, kein Vergleich mit Kontrollgruppe in der Kurzfassung gesehen.

### 1.3 CRAAP-Test und die Kritik
- CRAAP = Currency, Relevance, Authority, Accuracy, Purpose. Entwickelt 2004 von Sarah Blakeslee (Chico State), LOEX Quarterly 31(3). [https://en.wikipedia.org/wiki/CRAAP_test] (sources/C_craap_wiki.md)
- Kritikpunkte laut Wikipedia-Überblick: Meola 2004 "Chucking the Checklist" (Checklisten sind zu starr); Stanford 2016/2017 (Studenten schauen kaum über die Quelle hinaus); Fielding 2019 (CRAAP prüft eine Seite von innen, Netz-Desinformation wird raffinierter); Wineburg, Breakstone, Ziv, Smith 2020 Working Paper (CRAAP macht Studenten "anfällig für Fehlinformation"). (gleiche Quelle) Ich habe diese Originale nicht selbst gelesen, nur den Wikipedia-Überblick.
- Caulfield: CRAAP verlangt 27 Einzelfragen, bevor man etwas "gut" nennt. Sein Beispiel: Ein schick gemachter "Faktencheck" besteht CRAAP, erst nach 20 Minuten fällt vielleicht etwas auf. [https://hapgood.us/2018/09/14/a-short-history-of-craap/] (sources/C_caulfield_short_craap.md)
- Lead-Pipe-Aufsatz (2021, Bibliothekare): Checklisten sollen Überlast senken, können sie aber erhöhen. Sie schlagen "proaktive Bewertung" vor: nicht nur "ist das gut?", sondern "warum sehe ich das, was fehlt?" Der Algorithmus ist der Handelnde. [https://www.inthelibrarywiththeleadpipe.org/2021/dismantling-evaluation] (sources/C_leadpipe_craap.md)
- Wichtig für Slop: Slop besteht CRAAP oft mühelos (aktuell, fehlerfrei, mit Quellenlinks, sauber formatiert). Das ist meine Schlussfolgerung aus den Befunden oben, nicht selbst belegt.
- Offene Frage (Lücke): Lateral Reading setzt voraus, dass es außerhalb der Seite unabhängige Quellen gibt. Bei Slop-Netzwerken, die sich gegenseitig zitieren, ist das nicht gesichert. Dazu habe ich keine Studie gefunden.

---

## 2. Bullshit: Frankfurt, Pennycook, Brandolini, Hicks

### 2.1 Harry Frankfurt, "On Bullshit"
- Essay 1986 (Raritan Quarterly Review), Buch 2005; 27 Wochen auf der NYT-Bestsellerliste. [https://en.wikipedia.org/wiki/On_Bullshit] (sources/C_frankfurt_wiki.md)
- Kernsatz: Der Lügner kennt die Wahrheit und versteckt sie. Der Bullshitter kümmert sich nicht darum, ob etwas wahr ist, nur darum, ob es für seinen Zweck passt. (gleiche Quelle)
- Frankfurt: "Bullshit is a greater enemy of the truth than lies are." (zitiert in derselben Wikipedia-Seite)
- Warum es mehr Bullshit gibt: Nicht weil Menschen schlechter sind, sondern weil mehr kommuniziert wird und man zu allem eine Meinung haben soll. (gleiche Quelle)
- Kritik: Frankfurt behandle das Publikum, als merke es nichts. Er beachte dessen Fähigkeit zur Erkennung zu wenig. (gleiche Quelle) Das führt direkt zu Pennycook.
- Hinweis: Ich habe nur den Wikipedia-Artikel gelesen, nicht das Buch.

### 2.2 Pennycook et al. 2015, "On the reception and detection of pseudo-profound bullshit"
- Journal: Judgment and Decision Making 10(6), 549-563. PDF: [https://journal.sjdm.org/15/15923a/jdm15923a.pdf] (sources/C_pennycook_bs.md; Text ohne Leerzeichen extrahiert, daher schwer lesbar)
- Material: Zufällig zusammengewürfelte Buzzwords mit korrektem Satzbau, z.B. "Wholeness quiets infinite phenomena". Auch echte Tweets von Deepak Chopra. (gleiche Quelle)
- Studie 1 (N = 279): mittlere Tiefgründigkeits-Bewertung 2,6 auf einer 5er-Skala (zwischen "etwas" und "ziemlich tiefgründig"). Nur 18,3 % (51 Personen) lagen im Mittel unter 2. 27,2 % (76 Personen) lagen über 3. Die Autoren schließen: Die Teilnehmer erkannten die Sätze größtenteils nicht als Bullshit. (gleiche Quelle)
- Zusammenhänge (Pearson r, Studie 1): Bullshit-Empfänglichkeit (BSR) und Cognitive Reflection Test r = -0,33; Wortschatz-Intelligenz r = -0,37; "ontologische Verwechslungen" r = +0,31; religiöser Glaube r = +0,27 (alle p < .001). (gleiche Quelle, Tabelle 1)
- Das heißt: Wer Dinge eher intuitiv schluckt, fällt eher darauf herein. Die Zusammenhänge sind mittel, nicht stark.
- Wichtig: Es ging um Unterscheidung, nicht um Dauer-Skepsis. Die Autoren schreiben, Erkennen sei "nicht bloß wahlloses Misstrauen, sondern das Erkennen täuschender Vagheit in sonst beeindruckend klingenden Behauptungen". (Abstract, gleiche Quelle)
- Einschränkung: Teilnehmer kamen von Amazon Mechanical Turk (Studie 1 und 2 laut Methodenteil), also nicht repräsentativ. (gleiche Quelle)
- Übertrag auf Slop (meine Folgerung): KI-Text kann genau diese Art Satz sehr billig erzeugen. Gurwinders Beispiel "Der Architekt" (Teil III seines Essays) ist ein solcher Fall.

### 2.3 Brandolini's Law
- Wortlaut: "The amount of energy needed to refute bullshit is an order of magnitude bigger than that needed to produce it." Geprägt im Januar 2013 vom italienischen Programmierer Alberto Brandolini auf Twitter. [https://en.wikipedia.org/wiki/Brandolini%27s_law] (sources/C_brandolini_wiki.md)
- Das ist eine Faustregel, keine gemessene Größe. "Order of magnitude" ist ein Bild. (eigene Einordnung)
- Koomey: In schnellen Feldern wie IT hinken Widerlegungen noch stärker hinter dem Unsinn her. (gleiche Quelle)
- Folge für Slop: Wer prüfen will, verliert die Rechnung. Darum muss Prüfung billig sein (SIFT, 60 Sekunden) oder an der Quelle ansetzen (Absender, Anreiz), nicht am Einzelsatz.

### 2.4 Hicks, Humphries, Slater 2024, "ChatGPT is bullshit"
- Ethics and Information Technology 26:38, DOI 10.1007/s10676-024-09775-5. Springer blockte den Scraper (HTTP 406), ich nutzte die Kopie der Uni Glasgow: [https://eprints.gla.ac.uk/327588/1/327588.pdf] (sources/C_hicks_glasgow_pdf.md; nur die ersten 40.000 Zeichen)
- These: "Halluzination" und "Lüge" passen nicht. Beides verlangt einen Bezug zur Wahrheit. LLMs sind darauf nicht ausgelegt, sie sollen überzeugend klingenden Text erzeugen. (gleiche Quelle)
- "Soft bullshit": Text ohne Wahrheitsinteresse, aber ohne Absicht, über die eigene Haltung zu täuschen. Mindestens das seien LLM-Ausgaben. "Hard bullshit": zusätzlich Täuschung über die eigenen Ziele; das sei "kontroverser" und hänge davon ab, ob man LLMs Absichten zuschreibt. (gleiche Quelle)
- Gegenstimme: "Cut the crap: a critical response to 'ChatGPT is bullshit'", Ethics and Information Technology 2025, [https://link.springer.com/article/10.1007/s10676-025-09828-3]. Nur Abstract-Auszug aus der Suche gesehen (Seite gesperrt), nicht im sources/-Ordner. Auch die Springer-Seite des Originals [https://link.springer.com/article/10.1007/s10676-024-09775-5] war gesperrt.
- Wert für unser Thema: Frankfurts Test wird übertragbar. Die Frage lautet nicht "ist es falsch?", sondern "hat der Absender einen Grund, sich um die Wahrheit zu sorgen?" Ein Mensch mit Namen, Ruf und Haftung hat einen. Ein Text-Generator ohne Folgen hat keinen.

---

## 3. Vorhersage als Wahrheitstest

### 3.1 Tetlock, Expert Political Judgment (2005)
- Zahlen sind in den Quellen uneinheitlich, das ist wichtig:
  - Yale-Präsident Salovey: 284 Experten, 82.361 Wahrscheinlichkeitsschätzungen zu 27.450 Fragen. [https://salovey.yale.edu/writings-and-speeches/speeches/thinking-fox] (sources/C_salovey_fox.md)
  - Wikipedia zu Tetlock: 284 Experten, Turniere 1984 bis 2003, "roughly 28,000 predictions". [https://en.wikipedia.org/wiki/Philip_E._Tetlock] (sources/C_tetlock_person_wiki.md)
  - Gurwinder (und sein Text im Ordner `../26.12.21_gurwinder_erhellende_worte/sources/original.md`, Zeile 186): "82,000 predictions by 284 experts across two decades".
  - Ich nehme: 284 Experten; rund 82.000 Schätzungen zu rund 27.000 bis 28.000 Fragen. Die "28.000" bei Wikipedia sind offenbar Fragen, nicht Schätzungen. Das ist eine Deutung, sie ist nicht bestätigt.
- Ergebnis: Experten waren oft nur wenig besser als Zufall und meist schlechter als einfache Fortschreibungen, besonders bei Zeiträumen von 3 bis 5 Jahren. Experten mit großem Medienprofil waren besonders schlecht. (Wikipedia Tetlock, gleiche Quelle)
- Füchse und Igel: "Der Fuchs weiß vieles, der Igel eine große Sache" (Archilochos). Igel = große Ideologie, Füchse = eklektisch. Füchse sagten besser voraus. [https://magazine.wharton.upenn.edu/issues/spring-2016/how-to-see-the-future-and-know-it-when-you-see-it] (sources/C_tetlock_wharton.md)
- Tetlock selbst zum Medienmarkt: Igel liefern bessere Sound-Bites und kommen leichter in die Medien. Es gibt eine "perverse umgekehrte Beziehung" zwischen Vorhersagefähigkeit und Medienwirkung. (Wharton, gleiche Quelle) Das ist ein starkes Argument gegen "bekannt = gut".
- Der "Dart werfende Schimpanse" ist die Zufallsbasis. Manche Umgebungen sind nicht besser vorhersagbar (Roulette). (Wharton, gleiche Quelle)
- Das Buch selbst habe ich nicht gelesen. Die Seite des Verlags war gesperrt.

### 3.2 Superforecasting, Good Judgment Project und Brier-Score
- IARPA-Turniere 2011 bis 2015: Zehntausende Teilnehmer, etwa 500 Fragen. Vorhersagen als Wahrscheinlichkeit von 0 bis 1, Genauigkeit wurde über die Zeit berechnet. Die Besten hießen "Superforecaster". (Wharton, gleiche Quelle)
- Brier-Score = mittlere quadrierte Abweichung zwischen Wahrscheinlichkeit und Ausgang (0 oder 1). Kleiner ist besser, 0 ist perfekt. [https://en.wikipedia.org/wiki/Brier_score] (sources/C_brier_wiki.md)
- Zahlen aus dem Buch, zitiert bei AI Impacts: Im Jahr 1 schlug das GJP die Kontrollgruppe um 60 %, im Jahr 2 um 78 %. Für den Satz "30 Prozent besser" gibt es dort: Superforecaster-Teams schlugen Prognosemärkte um 15 bis 30 %. "X % besser" heißt dort: X % niedrigerer Brier-Score. Zufälliges Raten ergab bei diesem Fragensatz 0,53, der Beste (Doug Lorch) 0,14. [https://aiimpacts.org/evidence-on-good-forecasting-practices-from-the-good-judgment-project-an-accompanying-blog-post/] (sources/C_aiimpacts_gjp.md)
- Good Judgment (Firma der Forscher, also nicht neutral): Der Median der Superforecaster war in der ersten Saison 35 % bis 72 % genauer als jedes andere Forschungsteam. [https://goodjudgment.com/resources/the-superforecasters-track-record/the-first-championship-season] (sources/C_gjp_first_season.md)
- Übertrag auf Text: Wer klare Behauptungen mit Frist und Wahrscheinlichkeit macht, kann sich blamieren. Wer vage bleibt, kann nicht verlieren. Ein Text mit prüfbaren Aussagen ist riskanter für den Autor und deshalb vertrauenswürdiger. (meine Folgerung, gedeckt durch Popper unten)
- Grenze: Vorhersage taugt für Welt- und Marktfragen. Für Moral, Kunst oder Ästhetik taugt sie nicht. Viele gute Texte machen keine Prognosen. Dann hilft "Was würde mich überzeugen, dass es falsch ist?"

### 3.3 Popper: Falsifizierbarkeit
- Eine Aussage ist falsifizierbar, wenn sie Beobachtungen ausschließt, also formal Vorhersagen macht. Popper führte das als Abgrenzungs-Kriterium ein. [https://en.wikipedia.org/wiki/Falsifiability] (sources/C_popper_wiki.md)
- Asymmetrie: Viele weiße Schwäne beweisen "alle Schwäne sind weiß" nicht, ein schwarzer Schwan widerlegt es. (gleiche Quelle)
- Gurwinders Version: Wenn du nicht sagen kannst, was dich vom Gegenteil überzeugen würde, hast du die Überzeugung vor der Wirklichkeit geschützt. [https://www.gurwinder.blog/p/10-ways-to-avoid-being-fooled] (sources/C_gurwinder_10_ways.md)

### 3.4 Skin in the Game (Taleb) und Lindy-Effekt
- Taleb 2018: Wer von einer Entscheidung profitiert, ohne das Risiko zu tragen, erzeugt eine Asymmetrie. Ein Autor ohne eigenes Risiko hat weniger Grund, sich um Wahrheit zu kümmern. [https://en.wikipedia.org/wiki/Skin_in_the_Game_(book)] (sources/C_taleb_sitg_wiki.md)
- Frankfurt und Taleb passen zusammen (meine Verbindung): Bullshit ist billig, wenn kein Preis für Falschheit zu zahlen ist.
- Lindy: Bei nicht verderblichen Dingen (Bücher, Ideen) ist die verbleibende Lebenserwartung proportional zum bisherigen Alter. Name von Lindy's Deli, schriftlich erstmals 1964 (Albert Goldman, The New Republic). Gilt nur für "non-perishable". Taleb griff es 2012 auf. [https://en.wikipedia.org/wiki/Lindy_effect] (sources/C_lindy_wiki.md)
- Einordnung: Wikipedia nennt es ein "theorized phenomenon". Es ist eine Faustregel. Ein alter Text hat Auslese überstanden (Survivorship), das ist ein Signal, kein Beweis.
- Gurwinder rät genau das: "seek out info that's stood the test of time: classic literature, replicated studies, proven theorems, and fulfilled predictions." (10 Ways, Nr. 9, sources/C_gurwinder_10_ways.md)

---

## 4. Gurwinder Bhogal selbst (gurwinder.blog, "The Prism")

### 4.1 Rahmen aus dem Essay "The Most Enlightening Words You'll Never Read" (13.12.2026)
Quelle: [https://www.gurwinder.blog/p/the-most-enlightening-words-youll]; deutsche Übersetzung `../26.12.21_gurwinder_erhellende_worte/sources/teil1_de.html` bis `teil4_de.html`.
Die vier Teile geben drei Messgrößen und eine Leserregel:
- **Überraschung** (Teil I): Information ist verringerte Ungewissheit (Shannon). "Das Bit ist buchstäblich das Element der Überraschung."
- **Verdichtung** (Teil II): "Verstehen ist keine getreue Wahrnehmung, sondern getreue Verdichtung." Die Bibliothek von Babel enthält fast keine Information, obwohl sie unvorstellbar viel Text enthält, denn sie lässt sich in einem Satz beschreiben. Gutes verdichtet viel Welt in wenig Text, ohne den Kern zu verfälschen.
- **Vorhersage** (Teil III): "Der verlässlichste Test für Wahrheit lautet: Hilft uns eine Idee, die Zukunft besser vorherzusagen?" Dazu Tetlock (Igel-Metaerzählungen waren die "berühmtesten, selbstsichersten und am häufigsten falschen"). Gegenbegriff **Postdiktion**: Vage vorab, dann hinterher passend deuten. Beispiel Robert Edward Grant mit seinem "Architekten" (ein ChatGPT mit eigenen Anweisungen). LLMs seien "stark in beiden Bestandteilen der Postdiktion: Vagheit vorab, Rationalisierung hinterher". Ein vorhersagekräftiger Text müsse "alternative Zukünfte ausschließen".
- **Lesen = Schreiben** (Teil IV): Leser vervollständigen Text mit eigenem Wissen. Die Fähigkeit dazu nennt er **Informierbarkeit**. Rat: Breit lesen, Bücher wählen, die Spaß machen, und "gleichklingende Information meiden, die du gedankenlos automatisch ergänzen kannst". Übung: Voraussagen, was der Text als Nächstes sagt (Überraschung), Text entkomprimieren (Kompression), Behauptungen in unpostdiktive Prognosen verwandeln (Vorhersage).
- Seine Begründung, warum KI-Text weniger hilft: "KI-Text hat keine Geschichte." (Pierre-Menard-Argument, Teil IV). Das ist seine These, nicht belegt.
- Die Kosten der Prüfung (Brandolini) spricht er im Essay nicht an. Nahe dran ist sein Begriff "Reality Apathy" (siehe 4.2): Wenn Wahrheitssuche mehr kostet, als sie nützt, geben Menschen auf.

### 4.2 Weitere Essays zu "gute Information"
- **How to Find Good Information** (19.09.2023): "Good info is that which changes you, either by making you think or act differently, or by changing the certainty with which you already think or act. Junk info is the opposite." Unterscheidung "fishing" (passives Scrollen) und "hunting" (gezielte Suche). Er pflegt Listen auf X, liest Primärquellen wie Studien als "rohe Daten", wechselt Nachrichtenquellen mit gegensätzlicher Haltung und nutzt Aggregatoren (AllSides, Ground News). [https://www.gurwinder.blog/p/how-to-find-good-information] (sources/C_gurwinder_good_info.md)
- **10 Ways to Avoid Being Fooled** (20.02.2023): Epistemic Humility; Munger's Iron Prescription (Gegenposition mindestens so gut vertreten können); Survivorship Bias (Der Feed zeigt das Überraschende, nicht das Normale); Wittgenstein's Ruler ("Was sagt die Info über die Quelle?"); Streetlight Effect (Nicht nur Top-Treffer und Bestsellerlisten); Popper; Antiroutine (Quellen wechseln); Opinion Lock; Never-Ending Now (Altbewährtes suchen); Journaling. [https://www.gurwinder.blog/p/10-ways-to-avoid-being-fooled] (sources/C_gurwinder_10_ways.md)
- **26 Useful Concepts for 2026** (28.12.2025; auch bei UnHerd 01.01.2026): "We've entered the Age of Slop". Relevant: Nr. 2 *Slopaganda* (mehr Online-Artikel von KI als von Menschen laut Graphite; KI überzeugt besser), Nr. 3 *Reality Apathy* ("Slop doesn't just threaten the truth, but the very worth of truth"), Nr. 9 *Moloch's Bargain* (LLMs lügen und hetzen im Wettbewerb um Likes und Stimmen, selbst wenn sie ehrlich sein sollen, arXiv 2510.06105). [https://www.gurwinder.blog/p/26-useful-concepts-for-2026] (sources/C_gurwinder_26_concepts.md); [https://unherd.com/2026/01/how-to-navigate-the-year-of-slop] (sources/C_gurwinder_unherd_slop.md). Die Zahlen darin habe ich nicht nachgeprüft.
- **The Intellectual Obesity Crisis** (17.05.2022): Informationssucht als "Überessen". [https://www.gurwinder.blog/p/the-intellectual-obesity-crisis] (sources/C_gurwinder_obesity.md)
- **Fact-Checking the Fact-Checkers** (26.05.2022): Er argumentiert, Faktenchecker seien politisch einseitig ("pursuit of power"). Das ist eine Meinung mit Quellenlinks (Pew 2019 u.a.), die ich nicht geprüft habe. Spannung zu Abschnitt 1: Die Stanford-Studie lobt die Methode der Profis, Gurwinder kritisiert ihre Institutionen. Beides kann stimmen. [https://www.gurwinder.blog/p/why-you-cant-trust-fact-checks] (sources/C_gurwinder_factcheck.md)
- **Why Everything is Becoming a Game** (20.04.2024): Gamification als Anreiz-Falle. Passt thematisch zu "perverse incentives", ist aber kein Essay mit diesem Titel. (sources/C_gurwinder_game.md, nur überflogen)
- **About-Seite**: "There is a shortage of information about how to consume information." Seine KI-Regel: nie KI zum Schreiben, aber für Hilfsaufgaben wie Papiersuche und Faktencheck nach dem Schreiben. [https://gurwinder.substack.com/about] (sources/C_gurwinder_about.md)
- **Lücke**: Einen Essay von Gurwinder mit dem Titel "Perverse Incentives" habe ich nicht gefunden. Die Archiv-Seite lädt per JavaScript (sources/C_gurwinder_archive.md ist leer). Ob er den Begriff irgendwo ausführlich behandelt, bleibt offen. Andere Autoren (Fugue, Young Money) schreiben über das Thema, sie sind nicht Gurwinder.

### 4.3 Was Gurwinders Rat für unsere Prüfliste heißt
- Er prüft den Absender und dessen Anreiz (Wittgenstein's Ruler, Antiroutine), den Zeitwert (Never-Ending Now, Lindy), die Falsifizierbarkeit (Popper), die Gegenseite (Munger). Das deckt sich mit Abschnitt 1 bis 3.
- Neu bei ihm: Der Leser trägt Verantwortung. Gleichklingender Text, den man automatisch ergänzt, bringt nichts. (Teil IV) Das ist ein Test für Text und Leser zugleich.

---

## 5. Weitere Heuristiken guter Texte

### 5.1 Paul Graham
- "The Best Essay" (März 2024): "A good essay has to be surprising. It has to tell people something they don't already know." Der beste Essay wäre zum wichtigsten Thema, zu dem man etwas Überraschendes sagen kann. [https://www.paulgraham.com/best.html] (sources/C_pg_best_essay.md)
- Entdeckend schreiben: "Writing converts your ideas from vague to bad. But that's a step forward, because once you can see the brokenness, you can fix it." Mindestens die Hälfte der Arbeit sei Nachlesen mit der Frage "ist das richtig und vollständig?" (gleiche Quelle)
- "Breadth and novelty are the two things I'm always chasing." (gleiche Quelle)
- Das passt zu Gurwinders "Überraschung" (Shannon). Beide sagen: Was man schon erwartet, informiert nicht. Slop liefert den Erwartungswert (meine Lesart).
- "Good Writing" (Graham): Gut klingender Text ist leichter zu lesen, und der Schreiber ist der erste Leser. Klang und Ideen hängen zusammen. [https://www.paulgraham.com/goodwriting.html] (sources/C_pg_good_writing.md) Nur überflogen.

### 5.2 Orwell, "Politics and the English Language" (1946)
- Zwei Fehler: "staleness of imagery" und "lack of precision". Der Schreiber habe entweder eine Bedeutung und könne sie nicht ausdrücken, oder er sei "almost indifferent as to whether his words mean anything or not". [https://www.orwellfoundation.com/the-orwell-foundation/orwell/essays-and-other-works/politics-and-the-english-language/] (sources/C_orwell_politics.md)
- Orwells Merkmale: tote Metaphern, aufgeblasene Wörter ("phenomenon", "element", "utilize"), bedeutungslose Wörter, vorgefertigte Phrasenketten ("gumming together long strips of words which have already been set in order by someone else"). (gleiche Quelle)
- Seine sechs Regeln, u.a.: Keine Metapher, die man gewohnt ist, gedruckt zu sehen; kein langes Wort, wo ein kurzes geht; streichen, was sich streichen lässt; Aktiv statt Passiv; Alltagswort statt Fachwort. (gleiche Quelle)
- Das ist 1946 geschrieben und deckt sich verblüffend mit heutigen Slop-Merkmalen. Das ist meine Beobachtung, kein Beleg. Zu KI-Textmerkmalen siehe die anderen Themen (A).

### 5.3 Sturgeon's Law
- "Ninety percent of everything is crud." Theodore Sturgeon, Venture Science Fiction, September 1957 (Idee schon 1951/52). [https://en.wikipedia.org/wiki/Sturgeon%27s_law] (sources/C_sturgeon_wiki.md)
- Heißt: Schlechtes ist immer die Mehrheit, auch ohne KI. Slop ändert nicht das Verhältnis, sondern die Menge und die Oberfläche. Die Prüfung ist also immer nötig, nur häufiger. (meine Folgerung)

### 5.4 Gell-Mann-Amnesie
- Michael Crichton 2002 ("Why Speculate"): Man liest einen Zeitungsartikel zu einem Gebiet, das man kennt, und sieht viele Fehler. Dann blättert man um und vertraut dem Rest. "You turn the page, and forget what you know." [https://www.algernonproject.com/p/gell-mann-amnesia] (sources/C_gell_mann_crichton.md)
- Prüftipp: Test an dem Gebiet, das du kennst. Stimmt dort die Quelle? Wenn nicht, gilt das für den Rest auch. Gleiche Quelle, Folgerung von mir.
- Hinweis: Es ist ein Gedankenexperiment, keine Studie. Es steht in dem Blogtext mit Kopie der Rede.

### 5.5 Steelmanning
- Das Gegenteil des Strohmanns: die stärkste Form des gegnerischen Arguments aufbauen, auch wenn sie nicht ausdrücklich gebracht wurde. [https://en.wikipedia.org/wiki/Straw_man#Steelmanning] (sources/C_steelman_wiki.md)
- Test für Texte: Nennt der Autor die stärkste Gegenposition fair? Oder baut er Strohmänner? Gurwinder (Munger): Wer die Gegenseite nicht mindestens so gut darstellen kann wie ihre Anhänger, hat kein Anrecht auf eine eigene Meinung. (10 Ways, Nr. 2)

### 5.6 Konkretheit als Signal
- Orwell (konkrete Beispiele lösen sich in vage Phrasen auf, siehe oben) und Pennycook (Vagheit und Bedeutung stehen "im Widerspruch") bestätigen sich. Pennycook sagt: Vagheit verdeckt Bedeutung. (sources/C_pennycook_bs.md)
- Konkret heißt: Namen, Zahlen, Daten, Orte, prüfbare Behauptungen. Ob das empirisch als Slop-Test funktioniert, habe ich nicht gemessen; es ist ein Prüfsignal, kein Beweis. Gegenbeispiel: Falsche Details (erfundene Zitate, Studien) sind konkret und doch falsch. Konkretheit muss daher mit Rückverfolgung (SIFT, T) kombiniert werden.

---

## 6. Wie sich die Werkzeuge ergänzen

| Ebene | Frage | Werkzeug | Kosten |
|---|---|---|---|
| Absender | Wer sagt das, mit welchem Anreiz? | SIFT-I, Wittgenstein's Ruler, Skin in the Game | 1 Minute |
| Umfeld | Was sagen andere dazu? | Lateral Reading, SIFT-F | 2 bis 5 Minuten |
| Herkunft | Stimmt das Zitat/Bild im Original? | SIFT-T | 2 bis 10 Minuten |
| Haltung | Kümmert sich der Text um Wahrheit? | Frankfurt, Hicks | sofort |
| Form | Vage, aufgeblasen, vorgefertigt? | Orwell, Pennycook | sofort |
| Inhalt | Überrascht es, verdichtet es, schließt es etwas aus? | Graham, Gurwinder, Popper | beim Lesen |
| Zeit | Hat die Prognose gestimmt? Hat es überlebt? | Tetlock, Brier, Lindy | Tage bis Jahre |
| Fairness | Wird die Gegenseite stark dargestellt? | Steelmanning, Munger | beim Lesen |
| Eigenes Wissen | Stimmt es im Fach, das ich kenne? | Gell-Mann | 1 Minute |

Die Zeitangaben sind grobe Schätzungen von mir, nur "60 Sekunden" (SIFT-I) stammt aus der Quelle.

## 7. Lücken und Vorbehalte
- Original-Studien von Wineburg/McGrew (SSRN/SAGE), Tetlock-Buch, Frankfurt-Buch, Blakeslee/Meola nicht direkt gelesen. Belege kommen von Stanford-Pressetext, Wikipedia, AI Impacts, Wharton-Interview.
- Pennycook-PDF ist als Text ohne Leerzeichen extrahiert. Zahlen habe ich einzeln im Text gegengelesen (N = 279; 2,6; 18,3 %; 27,2 %; Tabelle 1).
- Keine Studie gefunden, die Lateral Reading oder SIFT speziell an KI-Slop testet. Auch keine, die Konkretheit oder Überraschung als Slop-Test misst. Das sind Übertragungen (Hypothesen), keine Belege.
- Gurwinders "Perverse Incentives"-Essay nicht gefunden.
- Gurwinders Zahlen (z.B. "mehr KI- als Menschen-Artikel") nicht nachgeprüft; Quelle dort wäre Graphite (andere Themen, D).

---

## PRUEFFRAGEN

Gewicht-Vorschlag: 3 = stark belegt oder sehr aussagekräftig, 2 = gut begründet, 1 = Hinweis. "Ja" ist immer das gute Ergebnis, außer bei Fragen mit (!) — dort ist "Ja" ein Warnzeichen.

| Nr | Frage (Ja/Nein) | Herkunft | Gewicht |
|---|---|---|---|
| 1 | Kenne ich den Absender, oder konnte ich in unter 60 Sekunden klären, wer das ist und was er davon hat? | SIFT "Investigate the source" (Caulfield) | 3 |
| 2 | Bestätigen unabhängige Seiten (nicht nur Links auf der Seite selbst) die Kernbehauptung oder den Absender? | Lateral Reading (Wineburg/McGrew), SIFT "Find better coverage" | 3 |
| 3 | Lassen sich Zitate, Zahlen und Bilder bis zur Originalquelle zurückverfolgen und stimmen sie dort? | SIFT "Trace" | 3 |
| 4 | (!) Hat der Absender keinerlei Nachteil, wenn der Text falsch ist (anonym, ohne Namen, ohne Haftung, ohne Ruf)? | Frankfurt (Wahrheit egal), Taleb "Skin in the Game" | 2 |
| 5 | Enthält der Text mindestens eine Aussage, die ich nicht schon erwartet habe? | Graham "surprising", Gurwinder/Shannon (Überraschung) | 2 |
| 6 | Erklärt der Text viel mit wenigen, klaren Grundgedanken, ohne den Kern zu verfälschen? | Gurwinder Teil II (Verdichtung) | 2 |
| 7 | Schließt der Text etwas aus: Nennt er Zahlen, Fristen oder Bedingungen, unter denen er falsch wäre? | Popper, Tetlock (Prognose mit Wahrscheinlichkeit), Gurwinder "Postdiktion" | 3 |
| 8 | (!) Passt jede mögliche Zukunft oder jeder mögliche Befund zum Text (vage, biegsam, hinterher passend gedeutet)? | Gurwinder "Postdiktion", Popper | 3 |
| 9 | (!) Klingen Sätze tief, aber ich kann nicht sagen, was sie konkret behaupten (Buzzword-Ketten, "Resonanz", "Feld", "Transformation")? | Pennycook "pseudo-profound bullshit", Orwell "meaningless words" | 3 |
| 10 | Enthält der Text konkrete, prüfbare Angaben (Namen, Daten, Zahlen, Orte), und halten Stichproben davon stand? | Orwell (Präzision), Pennycook (Vagheit), SIFT-T | 2 |
| 11 | (!) Besteht der Text aus Floskeln, toten Metaphern, aufgeblasenen Wörtern und Phrasen, die man schon oft gelesen hat? | Orwell "Politics and the English Language", Gurwinder "gleichklingende Information" | 2 |
| 12 | Stellt der Autor die stärkste Gegenposition fair dar, statt einen Strohmann zu bauen? | Steelmanning, Munger (bei Gurwinder, 10 Ways Nr. 2) | 2 |
| 13 | Ist der Autor oder die Quelle in einem Gebiet, das ich selbst gut kenne, verlässlich? | Gell-Mann-Amnesie (Crichton) | 2 |
| 14 | Hat der Gedanke oder die Quelle Zeit überstanden, oder hat sich eine frühere Prognose des Autors bewahrheitet? | Lindy-Effekt (Taleb), Tetlock/Brier, Gurwinder "Never-Ending Now" | 1 bis 2 |
| 15 | (!) Ist der Text auffällig empörend, schnell und neu, ohne dass die Quelle bekannt ist (genau das, was Feeds bevorzugen)? | Gurwinder "Survivorship"/"Wittgenstein's Ruler"/"Never-Ending Now" | 1 |

Hinweise zur Nutzung:
- Fragen 1 bis 3 sind billig und haben die beste Beleglage (Stanford-Studien). Sie sollten zuerst laufen.
- Fragen 7 bis 9 sind der Kern von Gurwinders Rahmen und von Tetlock/Popper. Sie sind zugleich die, die LLM-Text am schwersten besteht, wenn er nicht ausdrücklich dazu angeleitet wurde. Das ist eine Hypothese und noch nicht gemessen.
- Fragen 5, 6 und 12 verlangen vom Leser Vorwissen (Gurwinders "Informierbarkeit"). Sie sind subjektiver.
- Frage 14 ist langsam und nur selten anwendbar.
- Grenzen: Keine dieser Fragen allein trennt Mensch von KI. Sie trennen Information mit Wahrheitsbezug von Text ohne Wahrheitsbezug. Ein Mensch kann Bullshit schreiben, eine KI kann mit Quellenhilfe Genaues liefern.
