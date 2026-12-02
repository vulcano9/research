# Dossier C: Wissenschaft und Klassiker der Kreativität – was wirklich belegt ist

Stand: 02.12.2026 · Teilthema C · Quellen in `sources/C_*`

---

## 1. Kurzfassung

Die Klassiker beschreiben fast alle denselben Ablauf: Material sammeln, hart daran arbeiten, loslassen, den Einfall abwarten, prüfen und ausarbeiten. Neu ist nicht der Ablauf, sondern was die Forschung daran gemessen hat. Gesichert ist: **Menge erzeugt Qualität** (die Zahl guter Ideen wächst mit der Zahl der Versuche), **Unterbrechung und Abstand helfen** (Inkubationseffekt, Spazierengehen, N1-Schlaf), und **Fremdes beflügelt** (ferne Analogien, Ausland, psychologische Distanz). Widerlegt ist der Kern des klassischen Brainstormings: Gruppen produzieren weniger und schlechtere Ideen als gleich viele Einzelpersonen, die man nachher zusammenlegt. Der schwächste Punkt der ganzen Kette ist nicht das Finden, sondern das **Bewerten**: Menschen wählen ihre besten Ideen kaum besser als der Zufall, Manager unterschätzen Neues systematisch, und selbst Experten widersprechen sich stark. Für einen Agenten heißt das: Ideen erzeugen kann er heute gut und billig – GPT-4 liefert 800 Ideen pro Stunde für ca. 0,63 USD pro Idee und schlägt Studierende im Durchschnitt –, aber die Ideen sind wenig vielfältig (nur ca. 5 % der generierten Vorschläge sind wirklich neu) und die Auswahl darf man nicht ihm allein überlassen. Die Arbeit verschiebt sich damit vom Ideenmachen zum **Prüfen, Kombinieren und Vielfalt erzwingen**.

---

## 2. Methoden und Prinzipien

### 2.1 „A Technique for Producing Ideas“ – die fünf Schritte
**Urheber:** James Webb Young, 1940 (Vorträge ab 1939, Buch 1940; Zusätze 1960) · **Deutsch:** „Eine Technik, um Ideen zu produzieren“

**So geht es:**
1. **Rohmaterial sammeln** – spezifisch (Produkt, Kunde) *und* allgemein (lebenslanges Lesen, Notieren auf Karteikarten).
2. **Im Kopf durchkauen** – die Teile hin- und herdrehen, zusammenbringen, Teilideen sofort aufschreiben.
3. **Loslassen** – Problem ganz weglegen, Musik, Kino, Spaziergang; das Unbewusste arbeiten lassen.
4. **Der Einfall kommt** – „aus dem Nichts“, oft beim Rasieren, Baden, halbwach am Morgen.
5. **Ausarbeiten und prüfen** – der „kalte graue Morgen danach“: an die Wirklichkeit anpassen, anderen zeigen.

**Warum es funktioniert / Belege:** Kein Experiment im Buch; Young beruft sich auf Erfahrung und auf Pareto. Die einzelnen Stufen sind aber heute gut belegt: Schritt 3/4 entspricht dem Inkubationseffekt (Meta-Analyse Sio & Ormerod 2009, d = 0,29), Schritt 5 dem bekannten Befund, dass Ideen erst durch Ausarbeitung brauchbar werden.

**Originalzitat:** „An idea is nothing more nor less than a new combination of old elements.“ (Kap. 5 „Combining Old Elements“, S. 19 der zitierten Ausgabe)
**Deutsch:** „Eine Idee ist nichts mehr und nichts weniger als eine neue Kombination alter Elemente.“

**Automatisierbar?** Teilweise. Schritte 1–2 ja (Crawler sammelt, LLM kombiniert, Karteikarten = Vektor-Datenbank). Schritt 3/4 nein – Pausen und Schlaf lassen sich für einen Agenten nicht erzwingen, nur für den Menschen davor. Schritt 5 ja als Prüf-Checkliste.

**Quelle:** https://assets.ctfassets.net/lwoaet07hh7w/125v7jpAX4C1Q1Gq41p5Md/2d8867d5528ac9adab5373aed36fb73f/WMR_Producing_Ideas_EBook_v1.pdf → `sources/C_young_1940.pdf` (gemeinfrei)

---

### 2.2 Die vier Phasen: Preparation – Incubation – Illumination – Verification
**Urheber:** Graham Wallas, 1926, *The Art of Thought* · **Deutsch:** „Die Kunst des Denkens“

**So geht es:**
1. **Preparation:** Problemfeld bewusst durcharbeiten, Wissen anhäufen, „Problemhaltung“ einnehmen.
2. **Incubation:** nicht bewusst an das Problem denken; andere Tätigkeit, Erholung.
3. **Illumination:** der „glückliche Einfall“ erscheint plötzlich, oft mit Begleitgefühl.
4. **Verification:** prüfen, ob der Einfall standhält.

**Warum es funktioniert / Belege:** Wallas übernimmt die Stufen von Helmholtz und Poincaré. Dass Phase 2 messbar hilft, zeigt die Meta-Analyse von Sio & Ormerod (2009): 117 Experimente, gewichtete Effektstärke **d = 0,29** (95 %-KI 0,21–0,39).

**Originalzitat:** „If we examine a single achievement of thought we can distinguish four stages — Preparation, Incubation, Illumination (and its accompaniments), and Verification.“ (The Art of Thought, S. 79)
**Deutsch:** „Wenn wir eine einzelne Denkleistung betrachten, lassen sich vier Stufen unterscheiden – Vorbereitung, Inkubation, Erleuchtung (mit ihren Begleiterscheinungen) und Überprüfung.“

**Automatisierbar?** Teilweise. Phasen 1 und 4 ja; Phase 2 ist per Definition Nicht-Arbeit am Problem – ein Agent kann sie nur *einplanen* (Wartezeit, anderes Thema), nicht erleben.

**Quelle:** https://archive.org/details/theartofthought → `sources/C_wallas_1926_excerpt.md` (Volltext auf archive.org, Auszug gespeichert)

---

### 2.3 Bisoziation: zwei Denkebenen zum Kollidieren bringen
**Urheber:** Arthur Koestler, 1964, *The Act of Creation* · **Deutsch:** „Der schöpferische Akt“

**So geht es:**
1. Zwei **selbstkonsistente, aber normalerweise unvereinbare Bezugsrahmen** wählen (z. B. Biologie und Maschinenbau).
2. Ein Objekt/Ereignis suchen, das in **beiden** Sinn ergibt (der „Schnittpunkt“).
3. Die Spannung aushalten: das Objekt „schwingt“ gleichzeitig auf zwei Wellenlängen.
4. Prüfen, ob daraus eine tragfähige neue Bedeutung entsteht (Witz, Kunstwerk, Theorie).

**Warum es funktioniert / Belege:** Theorie, keine kontrollierte Studie. Verwandte Befunde stützen sie: ferne Analogien erzeugen neuartigere Ideen (Franke, Pötz & Schreier 2014), psychologische Distanz erhöht Kreativität (Jia, Hirt & Karpen 2009).

**Originalzitat:** „I have coined the term ‚bisociation‘ in order to make a distinction between the routine skills of thinking on a single ‚plane‘, as it were, and the creative act, which, as I shall try to show, always operates on more than one plane.“ (The Act of Creation, Kap. „The Logic of Laughter“; OCR-Anführungszeichen normalisiert)
**Deutsch:** „Ich habe den Begriff ‚Bisoziation‘ geprägt, um zwischen den Routinetechniken des Denkens auf einer einzigen ‚Ebene‘ und dem schöpferischen Akt zu unterscheiden, der – wie ich zeigen will – immer auf mehr als einer Ebene arbeitet.“

**Automatisierbar?** Ja, gut. Zwei Wissensdomänen in ein LLM geben und explizit nach Schnittmengen-Objekten fragen. Das ist genau das, was ein Agent billig und massenhaft kann.

**Quelle:** https://archive.org/stream/pdfy-rDIHDXbS3uvtgXcr/The+Act+of+Creation,+Arthur+Koestler_djvu.txt → `sources/C_koestler_1964_excerpt.md`

---

### 2.4 Brainstorming – die vier Regeln
**Urheber:** Alex F. Osborn, 1953, *Applied Imagination* (Vorläufer 1942 *How to Think Up*) · **Deutsch:** „Angewandte Imagination“

**So geht es (Osborns Regeln):**
1. **Menge** ist das Ziel, nicht Qualität.
2. **Keine Kritik** während der Sammlung (Urteilen aufschieben).
3. **Wilde Ideen** sind erwünscht.
4. **Kombinieren und verbessern** fremder Ideen ist erlaubt.
Gruppengröße bei Osborn: ca. 5–12 Personen.

**Warum es funktioniert / Belege:** Der Mengenteil stimmt (siehe 2.11). Der Gruppenteil ist **widerlegt**: Diehl & Stroebe (1987, JPSP 53(3), 497–509, vier Experimente) zeigten, dass echte Gruppen weniger und schlechtere Ideen liefern als „nominale Gruppen“ (gleich viele Einzelpersonen, Ideen nachher gepoolt). Ursache u. a. **Produktionsblockade**: Wer zuhört, kann nicht gleichzeitig denken. Die Meta-Analyse von Mullen, Johnson & Salas (1991, 20 Studien) bestätigt das: Mengen-Effekt **r = 0,572** (34 Tests, 2 577 Personen in 844 Gruppen), Qualitäts-Effekt **r = 0,558** (9 Tests, 638 Personen); der Verlust wächst mit der Gruppengröße (r = 0,606).

**Originalzitat:** Kein geprüftes Zitat aus *Applied Imagination* vorliegend – die vier Regeln oben sind Paraphrase. (Ehrlich: kein Zitat erfunden.)

**Automatisierbar?** Ja – und zwar als **Einzelarbeit parallel**: N unabhängige LLM-Läufe ohne gemeinsamen Kontext erzeugen genau die „nominale Gruppe“, die in den Studien gewinnt. Nur das gemeinsame Meeting ist schädlich.

**Quelle:** https://www.regent.edu/journal/journal-of-transformative-innovation/the-history-of-brainstorming-alex-osborn/ → `sources/C_osborn_brainstorming_history.md`; https://dynamic.decorrespondent.nl/downloads/michiel-de-hoog/Mullen-1991-Productivity-Loss-in-Brainstorming-Groups.pdf → `sources/C_mullen_1991_meta.pdf`

---

### 2.5 SCAMPER – sieben Fragen an jedes Produkt
**Urheber:** Bob Eberle, 1971, *SCAMPER: Games for Imagination Development* (Ideen gehen auf Osborn zurück) · **Deutsch:** „S.C.A.M.P.E.R.-Checkliste“

**So geht es:** Jede Idee/jedes Produkt siebenmal umbauen:
- **S**ubstitute – ersetzen (Material, Teil, Person)
- **C**ombine – kombinieren (mit einem anderen Produkt)
- **A**dapt – anpassen (anderer Verwendungszweck)
- **M**odify – verändern (Größe, Farbe, Form)
- **P**ut to other use – anders verwenden
- **E**liminate – weglassen
- **R**everse/Rearrange – umdrehen, umsortieren

**Warum es funktioniert / Belege:** Keine kontrollierte Studie zur Technik als Ganzes bekannt; sie ist eine strukturierte Variante der „neuen Kombination“ (Young) und erzwingt Suchrichtungen, die man sonst überspringt.

**Originalzitat:** keines geprüft – weggelassen.

**Automatisierbar?** Ja, trivial: sieben Prompts pro Idee. Guter Standard-Baustein für einen Ideen-Agenten, weil er aus einer Idee sieben Varianten macht.

**Quelle:** https://creativity.psu.edu/project/scamper/ → `sources/C_scamper_psu.md`

---

### 2.6 Lateral Thinking: Random Entry und Provokation (PO)
**Urheber:** Edward de Bono, 1970 *Lateral Thinking*, 1967 *The Use of Lateral Thinking*; Provokation/„PO“ ab 1970er · **Deutsch:** „Laterales Denken“

**So geht es (Random Entry):**
1. Problem klar formulieren.
2. Ein **zufälliges** Wort/Bild/Objekt ziehen (de Bono: aus einer Liste, heute: Zufallsgenerator).
3. Das Zufallselement **ohne Rechtfertigung** neben das Problem stellen.
4. Verbindungen suchen, auch absurde.
5. Brauchbare Ansätze ernten und normal weiterentwickeln („harvesting“).

**Provokation/PO:** absichtlich falsche oder unmögliche Aussagen als Sprungbrett setzen („PO“ = provokative Operation, keine Wahrheitsbehauptung); danach nicht bewerten, sondern **bewegen** („movement“).

**Warum es funktioniert / Belege:** Keine belastbare kontrollierte Studie bekannt. Verwandt belegt: Zufall/Abwechslung im Input erhöht Ideenvielfalt; erzwungene ferne Verbindungen erzeugen neuartigere Ideen (Franke et al. 2014).

**Originalzitat:** keines geprüft – weggelassen.

**Automatisierbar?** Ja, ideal. Ein Zufalls-Seed pro Lauf ist der billigste Trick gegen die Eintönigkeit von LLM-Ideen (vgl. 2.15: Prompts und Personas erhöhen die Vielfalt messbar).

**Quelle:** https://www.debonogroup.com/services/core-programs/lateral-thinking/ → `sources/C_debono_lateral_thinking.md`

---

### 2.7 Six Thinking Hats – Denkrollen trennen
**Urheber:** Edward de Bono, 1985, *Six Thinking Hats* · **Deutsch:** „Sechs Denkhüte“

**So geht es:** Alle Beteiligten denken **gleichzeitig** in derselben Rolle und wechseln dann:
- **Weiß:** Fakten, Zahlen, was fehlt
- **Rot:** Gefühle, Bauchreaktion
- **Schwarz:** Risiken, Fehler, Kritik
- **Gelb:** Chancen, Nutzen
- **Grün:** neue Ideen, Alternativen
- **Blau:** Prozess, Reihenfolge, Zusammenfassung

**Warum es funktioniert / Belege:** Keine kontrollierte Studie bekannt; der plausible Mechanismus ist Entkopplung von Erzeugen und Bewerten (das ist gut belegt, siehe 2.4 und 2.13). Achtung: Die Methode bekämpft **Gruppen**probleme – für einen Solo-Agenten ist sie nur als Prompt-Rollenfolge sinnvoll.

**Originalzitat:** keines geprüft.

**Automatisierbar?** Ja als Rollen-Pipeline („grün“ generieren, „schwarz“ prüfen, „gelb“ Chancen). Aber Vorsicht: sechs Rollen im selben Modelllauf erzeugen Scheinvielfalt, keine echte Unabhängigkeit.

**Quelle:** https://www.debonogroup.com/services/core-programs/six-thinking-hats/ → `sources/C_debono_six_hats.md`

---

### 2.8 TRIZ: Widersprüche systematisch lösen
**Urheber:** Genrich Altshuller, ab 1946 in der UdSSR; 40 „Prinzipien der Erfindung“, Widerspruchsmatrix 39×39 · **Deutsch:** „Theorie des erfinderischen Problemlösens“

**So geht es:**
1. Problem als **technischen Widerspruch** formulieren („wenn ich X verbessere, verschlechtert sich Y“).
2. Widerspruch in die **Matrix** eintragen: Zeile = was besser werden soll, Spalte = was dadurch schlechter wird (39 × 39 Felder).
3. Die Matrix nennt die **4 häufigsten der 40 Prinzipien** für genau dieses Feld (aus der Analyse Hunderttausender Patente).
4. Prinzipien auf die eigene Aufgabe übertragen (z. B. „Segmentierung“, „umgekehrt machen“, „billige Wegwerf-Version statt Dauerlösung“).
5. Lösung als „Ideales Endresultat“ prüfen: Was wäre die Lösung, wenn es das Problem gar nicht gäbe?

**Warum es funktioniert / Belege:** Beruht auf Patentstatistik, nicht auf kontrollierten Experimenten. Mir ist keine belastbare randomisierte Studie bekannt, die TRIZ gegen eine Placebo-Methode testet – Lücke.

**Originalzitat:** keines geprüft (die 40 Prinzipien sind eine Liste, kein Aphorismus).

**Automatisierbar?** Ja, sehr gut – die Matrix ist eine Tabelle, also **Code, kein Modell** (vgl. Grundsatz „Code vor Prompt“). Ein Agent kann den Widerspruch automatisch klassifizieren und die Prinzipien nachschlagen.

**Quelle:** https://www.osaka-gu.ac.jp/php/nakagawa/TRIZ/eTRIZ/eIntroduction980517.html → `sources/C_triz_introduction_nakagawa.md`

---

### 2.9 Hamming: wichtige Probleme, Freitagnachmittage, offene Tür
**Urheber:** Richard Hamming, Vortrag „You and Your Research“, Bell Communications Research, 7. März 1986 · **Deutsch:** „Sie und Ihre Forschung“

**So geht es:**
1. Regelmäßig fragen: **„Was sind die wichtigen Probleme meines Feldes?“** – und dann: „Woran arbeite ich tatsächlich?“
2. „Wichtig“ heißt: **es gibt einen Angriffspunkt**, nicht: es wäre folgenreich. (Hamming: Zeitreisen sind nicht wichtig, weil niemand einen Angriff hat.)
3. **10–20 wichtige Probleme** gleichzeitig im Kopf halten; bei neuen Ergebnissen prüfen: „Passt das auf eines davon?“
4. **Freitagnachmittage nur für große Fragen** reservieren (rund 10 % der Zeit).
5. **Tür offen lassen**: kurzfristig störanfällig, langfristig weiß man, was wichtig ist.
6. Probleme als Klasse behandeln, nicht als Einzelfall – damit andere darauf aufbauen können.

**Warum es funktioniert / Belege:** Erfahrungsbericht eines Turing-Preisträgers (1968), keine Studie. Der Kern („wichtige Probleme“) deckt sich mit dem, was die Ideenforschung über Bewertung sagt: Auswahl ist der Engpass, nicht die Menge.

**Originalzitat:** „If you do not work on an important problem, it's unlikely you'll do important work.“ (Transkript, Abschnitt über wichtige Probleme)
**Deutsch:** „Wenn Sie nicht an einem wichtigen Problem arbeiten, ist es unwahrscheinlich, dass Sie wichtige Arbeit leisten.“

Zweites Zitat: „Most great scientists know many important problems. They have something between 10 and 20 important problems for which they are looking for an attack.“
**Deutsch:** „Die meisten großen Wissenschaftler kennen viele wichtige Probleme. Sie haben zwischen 10 und 20 wichtige Probleme, für die sie einen Angriffspunkt suchen.“

**Automatisierbar?** Teilweise. Ein Agent kann eine **Problemliste** pflegen, jede neue Meldung gegen 10–20 gespeicherte Probleme prüfen und Treffer melden (das ist genau die Feynman-Methode, 2.10). Die Entscheidung, was „wichtig“ ist, bleibt beim Menschen.

**Quelle:** https://www.cs.virginia.edu/~robins/YouAndYourResearch.html → `sources/C_hamming_you_and_your_research.md`

---

### 2.10 Feynmans zwölf Lieblingsprobleme
**Urheber:** Richard Feynman, überliefert durch Gian-Carlo Rota, „Ten Lessons I Wish I Had Been Taught“, Notices of the AMS 44(1), 1997 (Vortrag 1996) · **Deutsch:** „Zwölf Lieblingsprobleme“

**So geht es:**
1. **Ein Dutzend** Probleme notieren, die einen wirklich interessieren – sie dürfen ruhen.
2. Bei jedem neuen Trick, Ergebnis, Werkzeug: **gegen alle zwölf prüfen**.
3. Gelegentlich passt eines – dann sofort verfolgen.
4. Die Liste langfristig pflegen, nicht jede Woche neu erfinden.

**Warum es funktioniert / Belege:** Anekdote, keine kontrollierte Studie. Mechanismus: ständige Bereitschaft senkt die Schwelle, eine zufällige Beobachtung als Lösung zu erkennen („Luck favors the prepared mind“, Pasteur, von Hamming zitiert).

**Originalzitat:** „You have to keep a dozen of your favorite problems constantly present in your mind, although by and large they will lay in a dormant state. Every time you hear or read a new trick or a new result, test it against each of your twelve problems to see whether it helps.“ (Rota 1997, Abschnitt „Use the Feynman Method“)
**Deutsch:** „Man muss ein Dutzend seiner Lieblingsprobleme ständig im Kopf behalten, auch wenn sie überwiegend ruhen. Jedes Mal, wenn man einen neuen Trick oder ein neues Ergebnis hört oder liest, prüft man es an seinen zwölf Problemen, ob es hilft.“

**Automatisierbar?** Ja, das ist die **stärkste Automatisierungsidee des ganzen Themas**: 12 gespeicherte „Suchaufträge“, jede neue Meldung aus X/Reddit/HN wird per Embedding dagegen geprüft. Genau das, was „scout“ ohnehin tut – nur explizit auf eigene Probleme statt auf Themen.

**Quelle:** https://www.ams.org/notices/199701/comm-rota.pdf → `sources/C_rota_ten_lessons.pdf`

---

### 2.11 Menge erzeugt Qualität – und die besten Ideen kommen später
**Urheber/Begriff:** „equal-odds rule“, Dean Keith Simonton, 1997; „serial order effect“, Christensen, Guilford & Wilson 1957, neu untersucht von Beaty & Silvia 2012

**So geht es:**
1. **Viel produzieren**, ohne sofort zu sieben. Die Trefferquote bleibt ungefähr konstant – also steigt die Zahl der Treffer mit der Zahl der Versuche.
2. **Nicht nach den ersten zehn Ideen aufhören.** Die späteren Ideen in einer Sitzung sind im Schnitt origineller.
3. Bei Blockade: **weitermachen** statt aufhören – Menschen überschätzen, wie schnell die Quelle versiegt.

**Warum es funktioniert / Belege:**
- Simontons Regel: „the relationship between the number of hits (i.e., creative successes) and the total number of works produced in a given time period is positive, linear, stochastic, and stable“ (zitiert nach Jung et al. 2015, Front. Psychol. 6:864). Dort an 246 Personen: Ideenmenge („fluency“) und Kreativität korrelieren mit **r = 0,73** (p < 0,001).
- **Serial Order Effect:** Beaty & Silvia (2012, Psychology of Aesthetics, Creativity, and the Arts 6(4), 309–319), n = 133, 10-Minuten-Aufgabe, jede Antwort zeitgestempelt: Kreativität **steigt mit der Zeit** deutlich an und flacht erst gegen Ende ab; die Menge pro Minute fällt dagegen steil.
- **Menschen unterschätzen Durchhalten:** Lucas & Nordgren (2015, JPSP 109(2), 232–243), 7 Studien: Probanden sagten systematisch zu wenige gute Ideen für die zweite Hälfte einer Aufgabe voraus („creative cliff“-Fehleinschätzung) und hörten deshalb zu früh auf.

**Originalzitat:** „the relationship between the number of hits … and the total number of works produced in a given time period is positive, linear, stochastic, and stable“ (Simonton 1997, zitiert in Jung et al. 2015)
**Deutsch:** „Die Beziehung zwischen der Zahl der Treffer und der Gesamtzahl der in einem Zeitraum produzierten Werke ist positiv, linear, stochastisch und stabil.“

**Automatisierbar?** Ja, vollständig – und es ist der stärkste Hebel. Ein Agent hat keine Ermüdung: 800 Ideen/Stunde (Girotra et al. 2023). Wichtig: **nicht nach 10 Ideen stoppen**, sondern nach 200.

**Quellen:** `sources/C_jung_equal_odds_2015.pdf`, `sources/C_beaty_silvia_2012.pdf`, `sources/C_lucas_nordgren_2015.pdf`

---

### 2.12 Inkubation: Pause, Spaziergang, N1-Schlaf
**Urheber/Forscher:** Sio & Ormerod 2009 (Meta-Analyse); Oppezzo & Schwartz 2014 (Gehen); Wagner et al. 2004 (Schlaf); Lacaux et al. 2021 (Einschlafphase)

**So geht es:**
1. **Erst wirklich arbeiten**, bis man feststeckt (nicht sofort pausieren).
2. **Pause mit geringer geistiger Last**: spazieren, zeichnen, lesen – *nicht* E-Mails oder ein anderes anstrengendes Problem.
3. **Kurzer Spaziergang** (drinnen auf dem Laufband reicht) vor dem Ideensammeln.
4. **Einschlaf-Moment nutzen**: 15–20 Minuten dösen, mit einem Gegenstand in der Hand, der beim Wegdösen herunterfällt (Edison-/Dalí-Trick); nicht in den Tiefschlaf fallen.
5. Danach sofort **notieren**, was auftaucht.

**Warum es funktioniert / Belege:**
- **Sio & Ormerod 2009** (Psychological Bulletin 135(1), 94–120): 117 Experimente, gewichtete Effektstärke **d = 0,29** (95 %-KI 0,21–0,39). Pausen mit **geringer** geistiger Last wirken stärker (d ≈ 0,35) als mit hoher (d ≈ 0,24).
- **Oppezzo & Schwartz 2014** (JEP: LMC 40(4), 1142–1152), 4 Experimente: Beim Gehen stieg die kreative Leistung bei **81 %** der Teilnehmer; der Zuwachs der Ideenmenge lag bei **rund 60 %**; der Effekt hielt kurz nach dem Gehen an. Konvergentes Denken (eine richtige Antwort) profitierte kaum – nur bei **23 %** der Teilnehmer verbesserten sich die Werte.
- **Wagner et al. 2004** (Nature 427, 352–355), 3 Gruppen zu je 22 Personen: Nach einer Nacht Schlaf fanden **59,1 %** die versteckte Regel, nach Wachbleiben nur **22,7 %**.
- **Lacaux et al. 2021** (Science Advances 7(50), eabj5866), **103 Personen**: Wer beim Einschlafen mindestens **15 Sekunden** in der ersten Schlafphase (N1) war, hatte eine **dreifach** so hohe Chance, die versteckte Regel zu finden. Wer tiefer schlief (N2), verlor den Vorteil. (Sekundärquelle nennt 83 % vs. 30 % wach vs. 14 % N2 – die genauen Prozentwerte konnte ich am Volltext nicht prüfen, deshalb hier nur „verdreifacht“.)

**Originalzitat:** keines nötig; Zahlen sprechen.

**Automatisierbar?** Nein für den Agenten, **ja als Terminplanung für den Menschen**: Der Agent kann Ideen in einen „Reifekorb“ legen, nach 24 Stunden erneut vorlegen und den Menschen zum Spaziergang schicken. Für den Agenten selbst ist die Pause wertlos – er hat kein Unbewusstes.

**Quellen:** `sources/C_sio_ormerod_2009.pdf`, `sources/C_oppezzo_schwartz_2014.pdf`, `sources/C_wagner_2004.pdf`, `sources/C_lacaux_2021_inserm.md`

---

### 2.13 Ideen bewerten ist der eigentliche Engpass
**Urheber/Forscher:** Rietzschel, Nijstad & Stroebe 2006/2010; Mueller, Melwani & Goncalo 2012; Berg 2016

**So geht es (Gegenmittel):**
1. **Erst alles sammeln, dann bewerten** – aber bewusst: Die Auswahl ist ein eigener, fehleranfälliger Schritt.
2. **Mehrere unabhängige Bewerter** und **explizite Kriterien** (Neuheit *und* Machbarkeit getrennt).
3. **Reihenfolge randomisieren** und Ideen **anonym** zeigen.
4. **Manager-Urteil nie allein** – Ersteller erkennen fremde neuartige Ideen besser als Manager.
5. Nach der Auswahl: **Premortem** (2.14) und echte Markttests statt Bauchgefühl.

**Warum es funktioniert / Belege:**
- **Rietzschel et al. 2006/2010:** Menschen wählen aus ihren eigenen Ideen **nicht besser als der Zufall**; die durchschnittliche Qualität der ausgewählten Ideen war nicht höher als die der erzeugten (British Journal of Psychology 101(1), 47–68). Unter „Wirkung“-Ziel wählen sie bewusst **machbare statt originelle** Ideen.
- **Mueller, Melwani & Goncalo 2012** (Psychological Science 23(1), 13–17), Exp. 1 N = 73, Exp. 2 N = 140: Unter **Unsicherheit** bewerten Menschen Kreativität **negativ** (implizit und explizit) – sie *wollen* Kreativität, *wählen* aber das Praktische.
- **Berg 2016** (Administrative Science Quarterly 61(3), 433–468): Zirkus-Feldstudie mit **339 Profis** und **13 248 Zuschauern**: **Ersteller** sagten den Erfolg **fremder** neuartiger Ideen besser voraus als **Manager** – aber **nicht** bei den eigenen Ideen. Manager unterschätzten neuartige Ideen systematisch.
- **Hirota et al. 2026** (ACL Industry): 300 produktbezogene Ideen, **ca. 3 000 Einzelbewertungen** von Fachleuten auf 6 Dimensionen: Die Experten **widersprechen sich stark** bei feinen Bewertungen; Einigkeit entsteht erst bei grober Auswahl. Ein „durchschnittlicher“ Bewerter ist daher ein fragiles Ziel – personalisierte Bewerter (LLM, das den einen Bewerber nachahmt) treffen diesen besser.

**Originalzitat:** keines nötig.

**Automatisierbar?** Teilweise, mit Vorsicht. Ein LLM kann **vorfiltern** und grobe Ranglisten bauen; als alleiniger Richter ist es nicht belegt. Besser: mehrere Modelle/Personas + explizite Kriterien + gelegentlicher Mensch.

**Quellen:** `sources/C_rietzschel_2010.pdf`, `sources/C_mueller_2012.pdf`, `sources/C_berg_2016.pdf`, `sources/C_expert_disagreement_judges_2026.pdf`

---

### 2.14 Premortem – vorher sterben lassen
**Urheber:** Gary Klein, „Performing a Project Premortem“, Harvard Business Review, September 2007; Grundlage: Mitchell, Russo & Pennington 1989

**So geht es:**
1. Vor dem Start: **„Das Projekt ist gescheitert. Es ist ein Jahr später. Warum?“**
2. Jeder schreibt **5–10 Gründe** still auf (5–10 Minuten).
3. Reihum vorlesen, an einer Tafel sammeln.
4. Die wahrscheinlichsten Risiken in den Plan aufnehmen (Gegenmaßnahme, Frühwarnzeichen).
5. Wiederholen, wenn der Plan gereift ist.

**Warum es funktioniert / Belege:** Mitchell, Russo & Pennington (1989) fanden, dass „prospektive Rückschau“ – sich ein Ereignis als bereits eingetreten vorstellen – die Fähigkeit, Gründe für künftige Ergebnisse richtig zu nennen, um **30 %** erhöht (so von Klein zitiert). Das ist ein robuster, oft replizierter Effekt der Urteilsforschung.

**Originalzitat:** „A premortem is the hypothetical opposite of a postmortem.“ (Klein 2007, HBR)
**Deutsch:** „Ein Premortem ist der hypothetische Gegenpol zum Postmortem.“

**Automatisierbar?** Ja. Der Agent kann pro Idee automatisch ein Premortem erzeugen („Nimm an, das Geschäft ist in 12 Monaten tot – nenne die 10 wahrscheinlichsten Gründe“). Das ist einer der besten KI-Bausteine, weil es Urteil *strukturiert*, statt es zu ersetzen.

**Quelle:** http://userhome.brooklyn.cuny.edu/irudowsky/PM/articles/ProjectPreMortem.pdf → `sources/C_klein_premortem_2007.pdf`

---

### 2.15 Grenzen als Treibstoff: Constraints, Distanz, fremde Welten
**Urheber/Forscher:** Acar, Tarakci & van Knippenberg 2019 (Constraints); Jia, Hirt & Karpen 2009 (räumliche Distanz); Maddux & Galinsky 2009 (Ausland); Franke, Pötz & Schreier 2014 (Analogmärkte)

**So geht es:**
1. **Bewusst einschränken**: Budget, Zeit, Material, Zielgruppe, Format. Nicht alles offenlassen.
2. Die Einschränkung **mittig** dosieren – zu wenig langweilt, zu viel lähmt (umgekehrtes U).
3. **Distanz erzeugen**: Aufgabe so framen, als käme sie aus einem fernen Land / von einer anderen Firma / aus der Zukunft.
4. **Analogmärkte absuchen**: Wer hat **dasselbe Problem** in einem ganz anderen Feld (z. B. Sicherheitsausrüstung: Dachdecker, Schreiner, Inline-Skater)?
5. **Auslandserfahrung** als dauerhafte Übung: Wer länger im Ausland lebt, denkt nachweislich flexibler.

**Warum es funktioniert / Belege:**
- **Acar et al. 2019** (Journal of Management 45(1), 96–121): Review von **145 empirischen Studien**; Einschränkungen wirken über Motivation, Kognition und sozialen Kontext; zusammengenommen **umgekehrt U-förmig** – moderate Einschränkungen fördern, extreme hemmen.
- **Jia, Hirt & Karpen 2009** (JESP 45(5), 1127–1131), 2 Studien: Wurde dieselbe Aufgabe als „von Studierenden in **Griechenland**“ statt „in Indiana“ ausgegeben, nannten Teilnehmer **mehr und originellere** Fortbewegungsmittel; bei Einsichtsaufgaben lösten sie mehr, wenn die Aufgabe „2 000 Meilen entfernt“ statt „2 Meilen“ verortet war.
- **Maddux & Galinsky 2009** (JPSP 96(5), 1047–1061): Leben im Ausland hängt mit kreativer Leistung zusammen (u. a. Verhandlungsaufgaben); Anpassung an die fremde Kultur verstärkt den Effekt.
- **Franke, Pötz & Schreier 2014** (Management Science 60(4), 1063–1081): **213 Teilnehmer**, symmetrisches Experiment mit drei Analogmärkten (Dachdecken, Schreinern, Inline-Skaten): Ideen aus Analogmärkten waren **deutlich neuartiger**, aber **weniger sofort brauchbar**; der Effekt erklärt **fast zwei Drittel** des bekannten Lead-User-Effekts und wird **stärker, je ferner** der Analogmarkt ist.

**Originalzitat:** keines nötig.

**Automatisierbar?** Ja, sehr gut. Ein Agent kann systematisch **fremde Branchen** nach demselben Problem durchsuchen (Analogmarkt-Suche) und die gefundenen Lösungen übertragen. Das ist schwer zu kopieren, weil es Domänenwissen kombiniert.

**Quellen:** `sources/C_acar_2019.pdf`, `sources/C_jia_hirt_karpen_2009_sciam.md`, `sources/C_franke_2014.pdf`

---

### 2.16 Der Ideenraum: angrenzende Möglichkeiten, langsame Ahnungen, Commonplace Book
**Urheber:** Steven Johnson, 2010, *Where Good Ideas Come From* · **Deutsch:** „Wo gute Ideen herkommen“

**So geht es (Johnsons sieben Muster):**
1. **Adjacent Possible** – baue aus dem, was direkt daneben schon existiert („Spare Parts“).
2. **Liquid Networks** – Ideen zirkulieren in dichten, halboffenen Netzen (Kaffeehäuser, heute: Foren/Chats).
3. **Slow Hunch** – gute Ideen reifen oft Jahre; sie brauchen ein Notizbuch, kein Geistesblitz-Erlebnis.
4. **Serendipity** – zufällige Begegnungen ermöglichen, nicht planen.
5. **Error** – Fehler sind Rohmaterial.
6. **Exaptation** – etwas für einen ganz anderen Zweck wiederverwenden.
7. **Platforms** – auf vorhandenen Plattformen aufbauen statt alles neu.

**Praxis-Trick (Commonplace Book):** ein fortlaufendes Notizbuch, in dem halbe Gedanken, Zitate, Beobachtungen liegen – und regelmäßig neu kombiniert werden.

**Warum es funktioniert / Belege:** Historisch-erzählend, keine kontrollierte Studie. Die Einzelteile sind gut gestützt: „Slow Hunch“ = Inkubation (2.12), „adjacent possible“ = Constraints (2.15), „Exaptation“ = Bisoziation (2.3).

**Originalzitat:** Johnson beschreibt „seven shared properties and patterns which recur again and again in unusually fertile environments“ (S. 17; zitiert nach der Buchbesprechung im *Journal of Product Innovation Management*).
**Deutsch:** „sieben gemeinsame Eigenschaften und Muster, die in ungewöhnlich fruchtbaren Umgebungen immer wieder auftreten.“

**Automatisierbar?** Ja, als **Gedächtnis**: Ein Agent mit durchsuchbarem Notizbuch (Vektor-Store) ist die technische Form des Commonplace Book. Genau hier liegt der Vorteil gegenüber einem Menschen: nichts wird vergessen.

**Quelle:** https://aei.org/commentary/whats-the-big-idea → `sources/C_johnson_seven_patterns.md`

---

### 2.17 Oblique Strategies – Zwangskarten gegen Blockaden
**Urheber:** Brian Eno & Peter Schmidt, 1975 · **Deutsch:** „Schräge Strategien“

**So geht es:**
1. Bei einer Blockade eine Karte aus dem Stapel ziehen.
2. Die Anweisung **befolgen, auch wenn sie unpassend erscheint** („the card is trusted even if its appropriateness is quite unclear“).
3. Die entstandene Abweichung als Material behandeln, nicht als Ergebnis.
4. Karten auch als Satz lesen (mehrere gleichzeitig im Kopf).

**Beispielkarten:** „Honour thy error as a hidden intention.“ · „What would your closest friend do?“ · „Remove specifics and convert to ambiguities.“ · „Discard an axiom.“ · „Repetition is a form of change.“

**Warum es funktioniert / Belege:** Keine Studie bekannt. Verwandt: Zufallseingaben und Constraints erhöhen die Vielfalt (2.6, 2.15); die Karte ist im Kern ein Zufalls-Constraint.

**Originalzitat:** „They can be used as a pack … or by drawing a single card from the shuffled pack when a dilemma occurs in a working situation. In this case, the card is trusted even if its appropriateness is quite unclear.“ (Begleitkarte der Erstausgabe)
**Deutsch:** „Man kann sie als Stapel nutzen … oder eine einzelne Karte aus dem gemischten Stapel ziehen, wenn in einer Arbeitssituation ein Dilemma auftritt. In diesem Fall vertraut man der Karte, auch wenn ihre Passung ganz unklar ist.“

**Automatisierbar?** Ja, trivial: 100 Karten als Liste, eine pro Lauf ziehen. Billigster Vielfalts-Hebel überhaupt.

**Quelle:** https://mattrickard.com/list-of-all-oblique-strategies → `sources/C_eno_oblique_strategies.md`

---

### 2.18 KI als Ideenmaschine – und ihre zwei Grenzen
**Urheber/Forscher:** Girotra, Meincke, Terwiesch & Ulrich 2023; Si, Yang & Hashimoto 2024; Doshi & Hauser 2024; Meincke, Mollick & Terwiesch 2024; Boussioux et al. 2024; Deng, Brucks & Toubia 2026; Terwiesch et al. 2026

**So geht es (belegter Ablauf):**
1. **Viel generieren** mit einfachem Prompt (10 Ideen pro Aufruf, Temperatur ~0,7).
2. **Vielfalt erzwingen**: Chain-of-Thought-Prompting, heterogene Personas, Constraints, mehrere Modelle parallel, Poolen der Ergebnisse.
3. **Nicht auf den ersten 200 sitzenbleiben** – der Ideenraum erschöpft sich schnell (nur ~5 % nicht-redundante Ideen bei 4 000 Versuchen).
4. **Menschen mischen** für Neuheit, KI für Machbarkeit/Wert – je nach Ziel.
5. **Bewertung getrennt** und mehrstufig (2.13, 2.14).

**Warum es funktioniert / Belege (Zahlen):**
- **Girotra et al. 2023** (Wharton Working Paper): GPT-4 erzeugte **800 Ideen/Stunde** zu **0,63 USD** pro Idee (7,50 USD pro Dutzend); Kaufabsicht im Schnitt **46,8 %** (Mensch 40,4 %, GPT-4 mit Beispielen 49,3 %); von den **Top 40** Ideen stammten **35 (87,5 %)** von ChatGPT. Aber: LLM-Ideen waren **weniger neuartig** (p < 0,001).
- **Si, Yang & Hashimoto 2024** (arXiv 2409.04109): 49 Experten schrieben Ideen, **79** bewerteten blind. LLM-Ideen galten als **neuartiger** (5,64 vs. 4,84 von 10; p < 0,01), aber **etwas schwächer in Machbarkeit**. Von **4 000** generierten Ideen waren nur **200 (5 %)** nicht-redundant.
- **Doshi & Hauser 2024** (Science Advances 10, eadn5290): **293** Schreibende, **600** Bewertende. Mit 5 KI-Ideen: **+8,1 %** Neuheit, **+9,0 %** Nützlichkeit – aber die Geschichten wurden einander **ähnlicher** (+10,7 % im Similaritätsbereich). Individuell besser, kollektiv gleichförmiger.
- **Meincke, Mollick & Terwiesch 2024** (arXiv 2402.01727): 35 Prompts verglichen. Menschliche Gruppen: Kosinus-Ähnlichkeit **0,243**; GPT-4 je nach Prompt **0,255–0,432** (höher = gleicher). **Chain-of-Thought** erzeugte die größte Vielfalt und hob die Zahl eindeutig unterscheidbarer Ideen von ca. **3 700 auf 4 700**.
- **Boussioux et al. 2024** (Organization Science 35(5), 1589–1607): 125 Löser, 234 Lösungen, 300 externe Bewerter, 3 900 Bewertungspaare. Menschliche Crowd: **neuartiger**. Mensch+KI: **höhere strategische Umsetzbarkeit, höherer finanzieller und ökologischer Wert**.
- **Deng, Brucks & Toubia 2026** (arXiv 2602.20408): Zwei Ursachen der LLM-Gleichförmigkeit – (a) LLMs mitteln das Wissen der Welt statt es auf Personen zu verteilen, (b) Fixierung wie beim Menschen. **Persona-Prompts** helfen gegen (a), verstärken aber (b); **Chain-of-Thought** entkräftet die Fixierung; **beides kombiniert** schlägt Menschen in der Vielfalt.
- **Terwiesch et al. 2026** (arXiv 2607.27553; Production and Operations Management): LLM-Ideen sind im Schnitt besser und **7-mal** wahrscheinlicher in den Top 10 %; aber auf Ideenebene weniger neuartig und auf Set-Ebene weniger vielfältig – über **alle** nachuntersuchten KI-Kreativitätsstudien hinweg. Gegenmittel: Modelle poolen, Personas/Constraints, „kreative Agenten“, schlicht **mehr Ideen**.

**Originalzitat:** keines nötig.

**Automatisierbar?** Ja – das ist der Kern des Leser-Projekts. Aber die Studien sagen klar: **Generieren allein reicht nicht**. Der Wert liegt in (a) Vielfalt erzwingen, (b) fremde Domänen einbeziehen, (c) Bewertung strukturieren.

**Quellen:** `sources/C_girotra_2023.pdf`, `sources/C_si_2024.pdf`, `sources/C_doshi_hauser_2024.pdf`, `sources/C_meincke_2024_prompting.pdf`, `sources/C_boussioux_2024.md`, `sources/C_llm_convergence_2026.pdf`, `sources/C_terwiesch_2026_ai_diversity.pdf`

---

### 2.19 Denkfehler vermeiden: Außensicht und Referenzklasse
**Urheber:** Daniel Kahneman & Dan Lovallo, „Timid Choices and Bold Forecasts“, 1993; Referenzklassen-Prognose (Flyvbjerg); Philip Tetlock, *Superforecasting*, 2015

**So geht es:**
1. **Innensicht stoppen**: nicht den eigenen Plan durchrechnen, sondern fragen: „Wie erging es **allen ähnlichen** Fällen?“
2. **Referenzklasse** definieren (z. B. „Indie-SaaS mit < 1 000 USD MRR im ersten Jahr“).
3. **Basisrate** ermitteln (Anteil, der Ziel X erreicht).
4. Erst danach die eigenen Besonderheiten als **Anpassung** der Basisrate zulassen.
5. Schätzungen in **Wahrscheinlichkeiten** und **Bereiche** fassen, nicht in Ja/Nein.
6. Bei vielen ähnlichen Fragen: **viele unabhängige Schätzer** mitteln (Weisheit der Vielen) – funktioniert nur, wenn sie sich wirklich unabhängig sind.

**Warum es funktioniert / Belege:** Die Außensicht ist einer der robustesten Befunde der Urteilsforschung (Kahneman/Lovallo; Flyvbjerg). Tetlock zeigte in Turnieren, dass sorgfältiges, zahlibasiertes Schätzen langfristig deutlich besser ist als Experten-Intuition. Keine Einzelzahl hier, weil ich keine Primärquelle gespeichert habe – als Prinzip gut belegt, Zahlen bewusst weggelassen.

**Originalzitat:** keines geprüft.

**Automatisierbar?** Ja, sehr gut: Der Agent kann für jede Idee eine Referenzklasse suchen („wie viele ähnliche Produkte gibt es, wie viele überleben 3 Jahre?“) und die Basisrate gegen die eigene Schätzung stellen. Das ist reine Datenarbeit – genau der Fall „Code vor Prompt“.

**Quelle:** kein PDF gespeichert; Verweis: Kahneman & Lovallo 1993, *Management Science* 39(1); Tetlock & Gardner 2015.

---

## 3. Personen

- **James Webb Young (1886–1973)** – Werbetexter bei J. Walter Thompson, später Berater. Erfolgsbeleg: Sein Büchlein von 1940 ist bis heute lieferbar und gilt als Ursprungstext der Ideentechnik. Veröffentlichung: *A Technique for Producing Ideas* (1940).
- **Graham Wallas (1858–1932)** – britischer Sozialpsychologe, Mitbegründer der London School of Economics (1895). Veröffentlichung: *The Art of Thought* (1926). Sein Vier-Phasen-Modell ist der meistzitierte Rahmen der Kreativitätsforschung.
- **Alex F. Osborn (1888–1966)** – Mitgründer von BBDO; BBDO überschritt 1951 als zweite US-Werbeagentur **100 Mio. USD** Jahresumsatz. Veröffentlichungen: *How to Think Up* (1942), *Applied Imagination* (1953). BBDO-Zahlen aus dieser Zeit (firmeneigene Zählung, keine Studie): 401 Brainstorming-Sitzungen → **34 000 Ideen**, davon **2 000** als überdurchschnittlich bewertet.
- **Edward de Bono (1933–2021)** – Arzt und Psychologe, Erfinder von „Lateral Thinking“ und „Six Thinking Hats“; Berater von Regierungen und Konzernen. Bücher: *The Use of Lateral Thinking* (1967), *Lateral Thinking* (1970), *Six Thinking Hats* (1985).
- **Genrich Altshuller (1928–1998)** – sowjetischer Ingenieur und Science-Fiction-Autor; begann 1946 als Patentprüfer mit der Auswertung von Patenten, daraus entstand TRIZ.
- **Arthur Koestler (1905–1983)** – Schriftsteller (*Sonnenfinsternis*, 1940); *The Act of Creation* (1964) ist seine Kreativitätstheorie über Humor, Kunst und Wissenschaft.
- **Richard Hamming (1915–1998)** – Mathematiker, Bell Labs; Turing Award **1968**; Vortrag „You and Your Research“ (1986) ist als Transkript frei verfügbar.
- **Richard Feynman (1918–1988)** – Physiker, Nobelpreis **1965**; die „zwölf Probleme“ sind nur durch Rota (1996/97) überliefert, nicht von Feynman selbst publiziert.
- **Gian-Carlo Rota (1932–1999)** – Mathematiker am MIT; „Ten Lessons I Wish I Had Been Taught“ (Vortrag 1996, Notices of the AMS 44(1), 1997).
- **Steven Johnson (*1968)** – US-Sachbuchautor (*Everything Bad Is Good for You*, 2005); *Where Good Ideas Come From* (2010); TED-Vortrag „Where good ideas come from“ (TEDGlobal 2010).
- **Brian Eno (*1948)** – Musiker/Produzent (Roxy Music, U2, Coldplay); *Oblique Strategies* (1975, mit Peter Schmidt) ist bis heute als Kartendeck erhältlich.
- **Karan Girotra / Christian Terwiesch / Lennart Meincke / Karl Ulrich** – Wharton/Cornell; die stärkste Forschungsgruppe zu LLM-Ideen. Kernzahlen: 800 Ideen/Stunde, 0,63 USD/Idee, 87,5 % der Top-Ideen von ChatGPT (Girotra et al. 2023); 7-mal höhere Top-10%-Chance (Terwiesch et al. 2026).
- **Anil Doshi & Oliver Hauser** – UCL/Exeter; Science Advances 2024: +8,1 % Neuheit, aber −Vielfalt.
- **Chenglei Si, Diyi Yang, Tatsunori Hashimoto** – Stanford; 100+ NLP-Forscher-Studie 2024.

---

## 4. Unkonventionelles

1. **Der Edison-Nickerchen-Trick ist messbar.** Nicht Anekdote: 15 Sekunden N1-Schlaf verdreifachen die Chance auf die Lösung (Lacaux et al. 2021). Ein Agent kann das nicht, aber er kann den Menschen daran erinnern – und die Idee danach sofort aufnehmen.
2. **Osborns eigene Firma hat gezählt.** 34 000 Ideen aus 401 Sitzungen, 2 000 für gut befunden – eine Trefferquote von ca. **6 %**. Das ist die realistischste Zahl im ganzen Klassiker-Kanon und passt gut zu Simontons Equal-Odds-Regel.
3. **Der Feind ist die Gruppe, nicht die Ideenlosigkeit.** Alle Klassiker loben das gemeinsame Brainstorming; die Daten sagen: gleich viele Menschen **allein** sind besser. Für einen Agenten heißt das: **parallel und ohne gemeinsamen Kontext** generieren, nicht im Dialog.
4. **Die besten Ideen kommen später** – und Menschen hören zu früh auf, weil sich die zweite Hälfte zäh anfühlt (Lucas & Nordgren 2015). Das ist eine **Illusion**, kein Signal. Ein Agent hat sie nicht.
5. **Fremde Branchen sind ein Ideengenerator.** Ideen aus Analogmärkten sind neuartiger, und zwar umso mehr, je ferner der Markt (Franke et al. 2014). Der naheliegende Wettbewerber ist der schlechteste Ideenlieferant.
6. **Kreativität ist trainierbar.** Meta-Analyse über **70** Trainingsstudien: durchschnittliche Effektstärke **d = 0,68** (Scott, Leritz & Mumford 2004, Creativity Research Journal 16(4), 361–388). Das Argument „das kann man oder nicht“ ist damit widerlegt.
7. **Die Karte ziehen, obwohl sie nicht passt.** Enos Regel „vertraue der Karte, auch wenn die Passung unklar ist“ ist das Gegenteil von „erst prüfen, dann machen“ – und genau deshalb nützlich.
8. **Hamming reservierte 10 % seiner Zeit für „große Gedanken“** – und stellte fest, dass er die übrigen 90 % oft in die falsche Richtung lief.

---

## 5. Widersprüche und Kritik

**a) Brainstorming in Gruppen: Klassiker gegen Daten.**
Osborn zufolge produziert eine Gruppe deutlich mehr Ideen als eine Einzelperson (in der Literatur meist als „doppelt so viele“ zitiert). Die Forschung sagt das Gegenteil: nominale Gruppen (Einzelne, nachher gepoolt) produzieren mehr und bessere Ideen (Diehl & Stroebe 1987; Mullen et al. 1991, r ≈ 0,57). *Aber:* Die Yale-Studie von 1958, die das zuerst zeigte, hatte methodische Schwächen (Gruppengröße 4 statt 5–12, absurde Aufgaben) – der Effekt ist trotzdem über 20 Studien robust.

**b) Menge gegen Qualität: kein echter Widerspruch, aber ein Missverständnis.**
Equal-Odds (mehr Versuche = mehr Treffer) und Serial Order Effect (spätere Ideen besser) passen zusammen. Der verbreitete Rat „hör auf, wenn nichts mehr kommt“ ist die eigentliche Fehlannahme: Menschen **fühlen** eine Erschöpfung, die statistisch nicht eintritt (Lucas & Nordgren 2015). Wer auf sein Gefühl hört, bricht zu früh ab.

**c) Inkubation: Effekt ja, aber klein.**
d = 0,29 ist ein kleiner bis mittlerer Effekt – kein Wundermittel. Und er wird deutlich schwächer, wenn die Pause mit anstrengender Arbeit gefüllt wird (d ≈ 0,24 statt 0,35). Die populäre Version („schlaf mal drüber“) ist also richtig, aber schwach; die N1-Variante ist der einzige Punkt, an dem der Effekt wirklich groß wird.

**d) Constraints: „mehr Freiheit = mehr Kreativität“ ist falsch – aber „mehr Druck“ auch.**
Acar et al. (2019) finden über 145 Studien ein **umgekehrtes U**. Die populäre Startup-Weisheit „Constraints breed creativity“ stimmt nur in der Mitte. Zu enge Vorgaben („mach genau das“) töten die Suche.

**e) KI-Ideen: gleichzeitig besser und schlechter.**
Girotra/Terwiesch: höhere Durchschnittsqualität, 7-mal häufiger Top 10 %. Si et al. und Terwiesch et al.: **weniger neuartig** auf Ideenebene. Doshi & Hauser: individuell kreativer, kollektiv gleichförmiger. Alle drei Befunde sind vereinbar – sie messen Verschiedenes (Durchschnitt vs. Spitze vs. Vielfalt). Wer nur eine Zahl zitiert, lügt.

**f) „KI ersetzt den Ideengeber“ vs. „KI homogenisiert“.**
Boussioux et al.: Mensch+KI liefert die **umsetzbareren** Lösungen, die Crowd allein die **neuartigeren**. Deng et al. 2026 zeigt, dass die Gleichförmigkeit ein **Prompt-Problem** ist, kein Naturgesetz: Personas + Chain-of-Thought schlagen Menschen in der Vielfalt. Die Debatte ist damit offen, nicht entschieden.

**g) Bewertung: der am besten belegte Misserfolg.**
Rietzschel: Auswahl nicht besser als Zufall. Mueller: unbewusste Abneigung gegen Kreativität unter Unsicherheit. Berg: Manager unterschätzen Neuartiges. Hirota 2026: Experten widersprechen sich stark. *Beliebter Ratschlag, der daraus folgt und trotzdem oft falsch gemacht wird:* „Lass die Ideen von der Crowd bewerten.“ Mitteln begünstigt das Vertraute, und unter Unsicherheit sinkt die Neigung, Neues zu wählen (Mueller et al. 2012).

**h) Mythen, die ich geprüft habe:**
- **„Linke/rechte Gehirnhälfte“** – widerlegt. Nielsen et al. 2013 (PLoS ONE 8(8), e71275) untersuchten **1 011** Ruhe-MRTs (Alter 7–29): Es gibt keine Personengruppe mit durchgehend „links-“ oder „rechtslastigerem“ Netzwerk.
- **„Kreativität ist angeboren“** – falsch im Sinne von „nicht veränderbar“: Kreativitätstraining wirkt (d = 0,68 über 70 Studien, Scott et al. 2004).
- **Kekulé-Schlange** – **umstritten, nicht widerlegt**. Kekulé erzählte den Traum 1890, 25 Jahre nach der Entdeckung; Wotiz & Rudofsky halten ihn für erfunden, andere Historiker sehen keinen Grund daran zu zweifeln. Als Beleg für „Ideen kommen im Traum“ unbrauchbar, als Erzählung nett.
- **Edison: „Genie ist 1 % Inspiration und 99 % Transpiration“** – **echt**, vielfach belegt (u. a. thomasedison.org). Aber: Es ist eine Aussage über **Arbeit**, nicht über Ideenfindung – und wird heute meist falsch als „Ideen sind egal“ gelesen.
- **„Ideen sind wertlos, nur Ausführung zählt“** – die Studien sagen das Gegenteil in einem präzisen Sinn: Ideen sind **billig geworden**, aber die **Auswahl** ist teuer und fehleranfällig. Nicht die Idee ist wertlos, sondern die Idee ohne Prüfung.

---

## 6. Leseliste

1. **James Webb Young, *A Technique for Producing Ideas* (1940)** – 40 Seiten, der klarste Ablauf, den es gibt; heute gemeinfrei.
2. **Graham Wallas, *The Art of Thought* (1926)** – die Quelle der vier Phasen; die Kapitel über Inkubation sind erstaunlich modern.
3. **Arthur Koestler, *The Act of Creation* (1964)** – dick, aber die Bisoziation erklärt, warum ferne Analogien funktionieren.
4. **Sio & Ormerod (2009), „Does incubation enhance problem solving?“** – die eine Meta-Analyse, die man zum Thema Pausen kennen muss.
5. **Rietzschel, Nijstad & Stroebe (2010), „The selection of creative ideas“** – die Demütigung: Auswahl ist Zufall.
6. **Berg (2016), „Balancing on the Creative Highwire“** – die beste Feldstudie zur Frage, wer Ideen beurteilen kann.
7. **Acar, Tarakci & van Knippenberg (2019)** – Constraints-Review, 145 Studien, umgekehrtes U.
8. **Girotra, Meincke, Terwiesch & Ulrich (2023), „Ideas are Dimes a Dozen“** – die Zahlen, mit denen man LLM-Ideen einordnet.
9. **Deng, Brucks & Toubia (2026), „A Cognitive Framework for Idea Diversity in LLMs“** – das beste aktuelle Stück darüber, wie man LLM-Vielfalt erzwingt.
10. **Richard Hamming, „You and Your Research“ (1986)** – 40 Minuten Lesen, die die Frage „welches Problem überhaupt?“ nach vorne ziehen.

---

## 7. Quellenliste

| Quelle | URL | lokaler Pfad |
|---|---|---|
| Young 1940, *A Technique for Producing Ideas* (PDF, gemeinfrei) | https://assets.ctfassets.net/lwoaet07hh7w/125v7jpAX4C1Q1Gq41p5Md/2d8867d5528ac9adab5373aed36fb73f/WMR_Producing_Ideas_EBook_v1.pdf | `sources/C_young_1940.pdf` |
| Wallas 1926, *The Art of Thought* (Auszug) | https://archive.org/details/theartofthought | `sources/C_wallas_1926_excerpt.md` |
| Koestler 1964, *The Act of Creation* (Auszug Bisoziation) | https://archive.org/stream/pdfy-rDIHDXbS3uvtgXcr/The+Act+of+Creation,+Arthur+Koestler_djvu.txt | `sources/C_koestler_1964_excerpt.md` |
| Osborn/Brainstorming-Geschichte (Regent Univ.) | https://www.regent.edu/journal/journal-of-transformative-innovation/the-history-of-brainstorming-alex-osborn/ | `sources/C_osborn_brainstorming_history.md` |
| Mullen, Johnson & Salas 1991, Meta-Analyse (PDF) | https://dynamic.decorrespondent.nl/downloads/michiel-de-hoog/Mullen-1991-Productivity-Loss-in-Brainstorming-Groups.pdf | `sources/C_mullen_1991_meta.pdf` |
| SCAMPER (Penn State) | https://creativity.psu.edu/project/scamper/ | `sources/C_scamper_psu.md` |
| de Bono, Lateral Thinking (debonogroup) | https://www.debonogroup.com/services/core-programs/lateral-thinking/ | `sources/C_debono_lateral_thinking.md` |
| de Bono, Six Thinking Hats (debonogroup) | https://www.debonogroup.com/services/core-programs/six-thinking-hats/ | `sources/C_debono_six_hats.md` |
| TRIZ-Einführung (Nakagawa) | https://www.osaka-gu.ac.jp/php/nakagawa/TRIZ/eTRIZ/eIntroduction980517.html | `sources/C_triz_introduction_nakagawa.md` |
| Hamming 1986, „You and Your Research“ (Transkript) | https://www.cs.virginia.edu/~robins/YouAndYourResearch.html | `sources/C_hamming_you_and_your_research.md` |
| Rota 1997, „Ten Lessons“ (PDF, AMS Notices) | https://www.ams.org/notices/199701/comm-rota.pdf | `sources/C_rota_ten_lessons.pdf` |
| Johnson, sieben Muster (AEI-Rezension) | https://aei.org/commentary/whats-the-big-idea | `sources/C_johnson_seven_patterns.md` |
| Eno & Schmidt, Oblique Strategies (Liste + Begleittext) | https://mattrickard.com/list-of-all-oblique-strategies | `sources/C_eno_oblique_strategies.md` |
| Sio & Ormerod 2009, Meta-Analyse (PDF) | https://gwern.net/doc/psychology/writing/2009-sio.pdf | `sources/C_sio_ormerod_2009.pdf` |
| Oppezzo & Schwartz 2014 (PDF) | https://aaalab.stanford.edu/assets/papers/2014/Give_your_ideas_some_legs.pdf | `sources/C_oppezzo_schwartz_2014.pdf` |
| Wagner et al. 2004, Nature (PDF) | https://cogsci.ucsd.edu/~chiba/SleepInsightWagnerNature04.pdf | `sources/C_wagner_2004.pdf` |
| Lacaux et al. 2021, Science Advances (Pressemitteilung Inserm) | https://presse.inserm.fr/en/does-falling-asleep-boost-creativity/60452 | `sources/C_lacaux_2021_inserm.md` |
| Beaty & Silvia 2012 (PDF) | https://beatylab.la.psu.edu/files/2020/08/2012_Beaty_PACA.pdf | `sources/C_beaty_silvia_2012.pdf` |
| Lucas & Nordgren 2015 (PDF) | https://brianjlucas.com/uploads/1/8/5/6/18565392/lucas___nordgren_2015.pdf | `sources/C_lucas_nordgren_2015.pdf` |
| Simonton, Vorlesungsfolien zu wissenschaftlicher Kreativität (Hintergrund) | https://simonton.faculty.ucdavis.edu/wp-content/uploads/sites/243/2015/08/ScientificCreativity.pdf | `sources/C_simonton_scientific_creativity.pdf` |
| Jung et al. 2015, Equal-Odds (PDF) | https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2015.00864/pdf | `sources/C_jung_equal_odds_2015.pdf` |
| Rietzschel, Nijstad & Stroebe 2010 (PDF) | https://pure.rug.nl/ws/portalfiles/portal/156017323/The_selection_of_creative_ideas_after_individual_idea_generation_Choosing_between.pdf | `sources/C_rietzschel_2010.pdf` |
| Mueller, Melwani & Goncalo 2012 (PDF) | https://harrt.ucla.edu/wp-content/uploads/2015/12/Bias-against-Creativity.pdf | `sources/C_mueller_2012.pdf` |
| Berg 2016 (PDF) | https://justinmberg.com/wp-content/uploads/Berg_2016_ASQ.pdf | `sources/C_berg_2016.pdf` |
| Klein 2007, Premortem (PDF) | http://userhome.brooklyn.cuny.edu/irudowsky/PM/articles/ProjectPreMortem.pdf | `sources/C_klein_premortem_2007.pdf` |
| Acar, Tarakci & van Knippenberg 2019 (PDF) | https://openaccess.city.ac.uk/id/eprint/20459/1/Acar%2C%20Tarakci%20and%20van%20Knippenberg%20%28in%20press%29_Creativity%20and%20Innovation%20under%20Constraints.pdf | `sources/C_acar_2019.pdf` |
| Jia, Hirt & Karpen 2009 (Scientific American) | https://www.scientificamerican.com/article/an-easy-way-to-increase-c/ | `sources/C_jia_hirt_karpen_2009_sciam.md` |
| Franke, Pötz & Schreier 2014 (PDF) | https://research.wu.ac.at/ws/portalfiles/portal/19821929/Franke_Poetz_Schreier_2013_Integrating-problem-solvers-from-analogous-markets.pdf | `sources/C_franke_2014.pdf` |
| Scott, Leritz & Mumford 2004 (Zahlen via Birdi 2016, PDF) | https://eprints.whiterose.ac.uk/id/eprint/97334/1/Birdi%20%282016%29%20Creativity%20Training%20Book%20Chapter.pdf | `sources/C_creativity_training_birdi_2016.pdf` |
| Nielsen et al. 2013, Links/Rechts-Mythos (PDF) | https://journals.plos.org/plosone/article/file?id=10.1371/journal.pone.0071275&type=printable | `sources/C_nielsen_2013.pdf` |
| Girotra, Meincke, Terwiesch & Ulrich 2023 (PDF) | https://mackinstitute.wharton.upenn.edu/wp-content/uploads/2023/08/LLM-Ideas-Working-Paper.pdf | `sources/C_girotra_2023.pdf` |
| Si, Yang & Hashimoto 2024 (PDF) | https://arxiv.org/pdf/2409.04109 | `sources/C_si_2024.pdf` |
| Doshi & Hauser 2024 (PDF) | https://discovery.ucl.ac.uk/id/eprint/10195027/1/Generative%20AI%20enhances%20individual%20creativity%20but%20reduces%20the%20collective%20diversity%20of%20novel%20content.pdf | `sources/C_doshi_hauser_2024.pdf` |
| Meincke, Mollick & Terwiesch 2024 (PDF) | https://arxiv.org/pdf/2402.01727 | `sources/C_meincke_2024_prompting.pdf` |
| Boussioux et al. 2024, Organization Science (Abstract) | https://econpapers.repec.org/RePEc:inm:ororsc:v:35:y:2024:i:5:p:1589-1607 | `sources/C_boussioux_2024.md` |
| Deng, Brucks & Toubia 2026 (PDF) | https://arxiv.org/pdf/2602.20408 | `sources/C_llm_convergence_2026.pdf` |
| Terwiesch et al. 2026 (PDF) | https://arxiv.org/pdf/2607.27553 | `sources/C_terwiesch_2026_ai_diversity.pdf` |
| Hirota et al. 2026, ACL Industry (PDF) | https://aclanthology.org/2026.acl-industry.61.pdf | `sources/C_expert_disagreement_judges_2026.pdf` |
| Kekulé-Traum, Einordnung (Linda Hall Library) | https://lindahall.org/about/news/scientist-of-the-day/august-kekule | nicht lokal gespeichert |
| Edison-Zitat (thomasedison.org) | https://thomasedison.org/edison-quotes | nicht lokal gespeichert |
| Kahneman & Lovallo 1993 / Tetlock 2015 (Außensicht) | https://doi.org/10.1287/mnsc.39.1.17 | nicht lokal gespeichert |

---

## 8. Hinweise zur Belastbarkeit

- **Sicher:** Brainstorming-Gruppen-Effekt (Mullen 1991, Diehl & Stroebe 1987), Inkubation (Sio & Ormerod 2009), Gehen (+60 %), Schlaf/N1, Equal-Odds/Serial Order, Auswahl-Schwäche (Rietzschel), Kreativitätstraining (d = 0,68), Links/Rechts-Mythos, alle LLM-Zahlen (Originalpapiere gelesen).
- **Weniger sicher:** Maddux & Galinsky 2009 (Effektgröße nicht geprüft, nur Richtung), Jia et al. 2009 (nur Sekundärquelle gelesen), Lacaux-Prozentwerte (nur „verdreifacht“ aus Primär-Pressemitteilung, 83/30/14 % aus Sekundärzitat).
- **Reine Theorie ohne Studien:** Koestler, de Bono, TRIZ, SCAMPER, Six Hats, Eno, Johnson. Ich habe das jeweils so markiert.
- **Nicht geprüft, deshalb nicht behauptet:** „Wisdom of crowds“-Zahlen zur Ideenbewertung; Tetlock-Zahlen; Kekulé als Tatsache oder als Fälschung.
