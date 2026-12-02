# Dossier D — Ideen bewerten und billig testen: Rahmen, Kriterien, Tests

Stand: 02.12.2026 · Teilthema D · Quellen liegen in `sources/D_*`

---

## Kurzfassung

Die wichtigste Einsicht aus diesem Teilthema: **Ideen werden nicht durch Nachdenken bewertet, sondern durch Verhalten von Menschen.** Alle brauchbaren Rahmen enden deshalb bei einer Handlung, die Geld, Zeit oder Reputation kostet — nicht bei einer Meinung. Alberto Savoia nennt das „Your Own Data" (YODA) und verlangt „Skin in the Game"; Rob Fitzpatrick zeigt in „The Mom Test", wie man ein Gespräch so führt, dass die Wahrheit herauskommt; Noah Kagan macht daraus die härteste Regel: drei zahlende Kunden in 48 Stunden oder weiterziehen.

Der zweite Satz lautet: **erst die riskanteste Annahme, dann die billigste Prüfung.** David Bland und Alexander Osterwalder haben dafür 44 Experimente nach Kosten, Zeit und Beweiskraft sortiert. Eric Ries und Steve Blank liefern die Haltung dazu: „There are no facts inside your building" — rausgehen, bauen, messen, lernen.

Der dritte Satz: **Zahlen vor dem Test festlegen.** „Wenn weniger als 5 von 20 Kunden einem Pilot zustimmen, stoppen wir" ist ein Test. „Wir schauen mal, ob es ankommt" ist keiner. Annie Duke nennt die stärkste Form „Zustand plus Datum": Was muss bis wann erreicht sein, sonst ist Schluss.

Der vierte Satz: **Ein KI-Agent kann erstaunlich viel allein** — Konkurrenz und Bewertungen auswerten, Suchvolumen prüfen, Anzeigen und Fake-Door-Seiten schalten, Wartelisten aufbauen, Umfragen auswerten, Angebote und Preisseiten schreiben. Er kann aber **keine Nachfrage erzeugen und kein Geld einnehmen, ohne dass ein Mensch die Zahlungsfähigkeit und Lieferung stellt**. Und er kann unendlich viele schöne Artefakte produzieren, die nichts beweisen — die Gefahr heißt „Validation Theatre".

Fünfter Satz: **Die Beweiskraft hat eine klare Rangfolge.** Meinung < Absicht < Klick < E-Mail < Termin < Vorauszahlung < Wiederholungskauf. Wer diese Leiter nach oben geht, wird seltener belogen — auch von sich selbst.

Sechster Satz: **Berühmte Fallgeschichten sind keine Beweise.** Dropbox, Buffer und Airbnb haben billig getestet und gewonnen; wie viele dasselbe taten und verloren, steht in keiner dieser Geschichten. Ein guter Prozess senkt das Risiko, er garantiert nichts.

---

## 1. Die Grundlogik: erst beweisen, dann bauen

Drei Sätze, die alles Weitere tragen:

1. **Die meisten neuen Produkte scheitern, weil die Idee falsch ist — nicht weil die Umsetzung schlecht war.** Savoia nennt das „The Law of Failure" und macht daraus eine Regel: „Make sure you are building The Right It before you build it right." (Quelle: `sources/D_savoia_pretotyping_techniques.md`)
2. **Was Menschen sagen, ist kein Datenpunkt. Was Menschen tun, ist einer.** Das ist die gemeinsame Schnittmenge von Mom Test, Pretotyping, Lean Startup und Testing Business Ideas.
3. **Ein Test ohne vorher festgelegte Schwelle ist kein Test, sondern ein Stimmungsbild.** Deshalb gehört zu jeder Methode unten eine Zahl oder ein Datum.

---

## 2. Methoden und Rahmen

### A. Vor dem Bauen testen

#### 1. Pretotyping und das „Law of Failure"
**Original:** Pretotyping / „Law of Failure" · **Urheber:** Alberto Savoia · **Jahr:** Blog 2011, Cheat-Sheet 2015, Buch 2019 („The Right It") · **Quelle:** `sources/D_savoia_pretotyping_techniques.md`, `sources/D_savoia_law_of_failure.md`, `sources/D_savoia_right_it_summary.md`

**So geht es:**
1. Schreib die Idee als eine einzige, prüfbare Aussage (siehe Methode 2).
2. Entscheide, welche eine Annahme über Erfolg oder Misserfolg entscheidet — meistens: „Zahlt jemand dafür?"
3. Baue kein Produkt, sondern ein Artefakt, das so tut, als gäbe es das Produkt (Fake Door, Video, Attrappe).
4. Miss die Handlung, nicht die Meinung.
5. Wiederhole mit einer Variante, bis du mehrere unabhängige Datenpunkte hast.
6. Brich ab, sobald die vorher festgelegte Schwelle nicht erreicht wird.

**Warum es funktioniert / Belege:** Savoias Kernargument ist keine Studie, sondern eine Beobachtung plus Beispielsammlung. Er nennt für das „Law of Failure" Größenordnungen von „80–90% oder mehr" und Beispiele wie „90% aller Mobile-Apps verdienen kein Geld", „4 von 5 Start-ups verlieren Geld für Investoren", „73% der neuen Restaurants schließen im ersten Jahr". Diese Zahlen sind illustrativ und nicht einzeln belegt — Savoia nutzt sie als Denkrahmen, nicht als Messung. Wichtig und oft übersehen: Pretotyping verbessert die Erfolgsquote nicht, es **erhöht die Zahl der Fehlschläge**, aber macht sie billig und schnell.

**Originalzitat:** „Pretotyping does not improve the odds of failure, nor does it help you avoid failure. […] Pretotyping is not a way to avoid failure; it actually accelerates the rate of failure and dramatically increases the number of failures. But they are all fast failures, which leave you plenty of time to keep trying new ideas so you can increase your odds of finding the right 'it.'" (Blogpost „The Law of Failure and the Pretotyping Effect", 21.06.2011)
**Deutsch:** „Pretotyping verbessert die Erfolgschancen nicht und hilft auch nicht, Fehlschläge zu vermeiden. […] Es beschleunigt die Rate der Fehlschläge und erhöht ihre Zahl deutlich. Aber es sind schnelle Fehlschläge, die dir viel Zeit lassen, weiter neue Ideen zu probieren und so die Chance auf das richtige 'It' zu erhöhen."

**Automatisierbar?** **Teilweise.** Ein Agent kann Fake-Door-Seiten, Anzeigen, Wartelisten und Auswertung komplett übernehmen; das Bauen einer physischen Attrappe oder das Einnehmen von Geld braucht einen Menschen.

---

#### 2. XYZ-Hypothese und Hypozooming
**Original:** XYZ Hypothesis / Market Engagement Hypothesis (MEH), Hypozooming · **Urheber:** Alberto Savoia · **Jahr:** 2019 · **Quelle:** `sources/D_savoia_hypozooming.md`, `sources/D_savoia_right_it_review.md`

**So geht es:**
1. Schreibe: **„Mindestens X % von Y werden Z tun."**
2. Mache Y so konkret, dass du die Gruppe heute erreichen kannst (nicht „alle Menschen", sondern „Käufer von Sushi im Laden X heute").
3. Mache Z zu einer Handlung mit Preis (nicht „interessiert sein", sondern „für 18 € kaufen").
4. Verkleinere („hypozoom") die Aussage so weit, dass du sie in **unter 24 Stunden und unter 200 $** testen kannst.
5. Lege X **vor** dem Test fest. X ist deine Kill-Schwelle.
6. Teste, vergleiche Ist mit X, entscheide: weiter, ändern, aufhören.

**Beispiel aus Savoias Folien:** Aus „Mindestens 10% der Sushi-Käufer würden Super-Premium-Sushi für 16–20 $ kaufen" wird „Mindestens 10% der Sushi-Käufer im Nijia Market heute kaufen Super-Premium-Sushi für 18 $". Das ist die gleiche Idee, aber lokal, heute und mit einer Zahl testbar.

**Warum es funktioniert / Belege:** Die Form erzwingt drei Dinge, die Ideen sonst schwammig lassen: Zielgruppe, Handlung, Schwelle. Savoia nennt als Maß „Time to YODA, Distance to YODA, Dollars to YODA" — wie schnell, wie nah und wie billig kommst du an eigene Daten. Keine kontrollierte Studie bekannt.

**Originalzitat:** „At least 10% of packaged sushi buyers at Nijia Market today will buy Super Premium Sushi for $18." (Folie „Hypozooming", 2019)
**Deutsch:** „Mindestens 10% der Sushi-Käufer im Nijia Market kaufen heute Super-Premium-Sushi für 18 $."

**Automatisierbar?** **Ja, weitgehend.** Ein Agent kann aus einer vagen Idee Dutzende XYZ-Varianten erzeugen, Y aus öffentlichen Daten eingrenzen und X aus Vergleichswerten vorschlagen. Die Entscheidung über X bleibt beim Menschen, weil sie Risikobereitschaft ist.

---

#### 3. Der Pretotyp-Baukasten (10 Arten)
**Original:** Pretotyping Techniques · **Urheber:** Alberto Savoia · **Jahr:** Cheat-Sheet 2015, Buch 2019 · **Quelle:** `sources/D_savoia_pretotyping_techniques.md` (offizielles Cheat-Sheet)

**Die zehn Arten (alle mit Beispiel im Cheat-Sheet):**

| Art | Was du tust | Beispiel |
|---|---|---|
| **Fake Door** | Produkt so anbieten, als gäbe es es; Klicks/Bestellungen zählen | „McSpaghetti" auf die Karte setzen, ohne Nudeln zu kochen |
| **Facade** | Produkt existiert schon, aber nur klein; größere Verfügbarkeit vortäuschen | CarsDirect kaufte Autos erst nach Bestellung zum Einzelhandelspreis |
| **Pinocchio** | Nicht funktionierende Attrappe so benutzen, als wäre sie echt | Jeff Hawkins baute das Palm Pilot aus Holz |
| **Mechanical Turk** | Mensch macht heimlich, was später Software macht | IBM testete Spracheingabe mit verstecktem Typisten |
| **YouTube** | Video zeigt das Produkt, das es noch nicht gibt | Google Glass: Video, dann 1.500 $ „Explorer"-Vorbestellung |
| **Provincial** | Erst klein und privat testen, nicht landesweit | Best Buy testete Elektro-Tausch in einem Zelt auf dem Parkplatz |
| **One-Night Stand** | Einmal, kurz, ohne Verpflichtung anbieten | Airbnb: Luftmatratze + Frühstück für 80 $/Nacht, 3 Buchungen, 240 $ |
| **MVP** | Erste Version mit minimalem Funktionsumfang | iPhone 1 ohne Copy-and-Paste |
| **Infiltrator** | Artefakt in bestehenden Laden legen | Upwell Labs schmuggelte Produkte mit IKEA-Hemd in einen IKEA |
| **Impostor** | Bestehendes Produkt als Platzhalter für dein neues nutzen | Tesla baute einen Lotus mit Elektromotor um |

In manchen deutschsprachigen Listen wird zusätzlich „Relabel" genannt; im offiziellen Cheat-Sheet von 2015 kommt dieses Wort nicht vor, die nahe Technik dort heißt „Impostor". Ich halte mich an das Cheat-Sheet.

**So geht es:** Wähle die Art, die (a) die riskanteste Annahme trifft, (b) in deiner Reichweite liegt und (c) ethisch vertretbar ist. Savoia warnt ausdrücklich: keine Fake Doors für Medikamente oder Heilversprechen; täusche niemanden über etwas, das ihm schadet.

**Warum es funktioniert / Belege:** Die Beispiele sind Anekdoten, keine Studien. Der Wert liegt in der Systematik: Für fast jede Idee gibt es eine Variante, die weniger kostet als ein Prototyp. Der „Infiltrator"- und der „One-Night-Stand"-Fall zeigen die Extreme.

**Originalzitat:** „The Fake Door requires very minimal investment and can give you a good indication of Initial Level of Interest very quickly. But if you are troubled by tricking potential customers with a product that does not exist yet, you should use a Facade pretotype." (Cheat-Sheet, Fake-Door-Seite)
**Deutsch:** „Die Fake Door braucht sehr wenig Einsatz und zeigt sehr schnell das anfängliche Interesse. Wenn es dir unangenehm ist, Kunden mit einem nicht existierenden Produkt zu täuschen, nimm eine Facade-Attrappe."

**Automatisierbar?** **Teilweise.** Fake Door, YouTube und Facade: ja. Pinocchio, Mechanical Turk, Infiltrator, One-Night Stand: nein, das braucht Hände und Ort.

---

#### 4. TRI-Meter und „Skin in the Game"
**Original:** The Right It (TRI) Meter · **Urheber:** Alberto Savoia · **Jahr:** 2019 · **Quelle:** `sources/D_savoia_right_it_review.md`, `sources/D_savoia_right_it_full_summary.md`

**So geht es:**
1. Nach dem Test hast du eine Ist-Zahl (z. B. 1% klicken „Kaufen").
2. Vergleiche sie mit deiner XYZ-Schwelle.
3. Ordne das Ergebnis auf dem TRI-Meter ein: von „sehr unwahrscheinlich" bis „sehr wahrscheinlich", dass die Idee das „Law of Failure" schlägt.
4. Wiederhole mit Varianten, bis mehrere Ergebnisse im oberen Bereich liegen.
5. Investiere erst dann in einen echten Prototyp.

**Warum es funktioniert / Belege:** Der TRI-Meter ist **kein Rechenmodell und hat keine universelle Zahlenschwelle**. Er ist ein grobes, bewusst subjektives Einordnungsraster, das dich zwingt, das Ergebnis zu interpretieren statt es schönzureden. Savoias eigentliche Innovation ist die Datenquelle: „Your Own Data" (YODA) statt „Other People's Data" (OPD). Fremde Marktberichte sagen wenig über deine Idee.

**Originalzitat:** „You cannot determine if an idea is The Right It just through thinking. Not through your thoughts — not through the thoughts and opinions of others. [Not even] through the thoughts of 'experts'." (Zusammenfassung von Jochem Gerritsen, Kapitel „Navigating Thoughtland")
**Deutsch:** „Du kannst nicht durch Nachdenken feststellen, ob eine Idee die richtige ist. Nicht durch deine Gedanken, nicht durch die Gedanken und Meinungen anderer, nicht einmal durch die Gedanken von 'Experten'."

**Automatisierbar?** **Teilweise.** Ein Agent kann die Ist-Zahl liefern und in ein Raster eintragen. Die Einordnung bleibt Urteil.

---

### B. Mit Menschen sprechen, ohne belogen zu werden

#### 5. The Mom Test — drei Regeln
**Original:** The Mom Test · **Urheber:** Rob Fitzpatrick · **Jahr:** 2013 (überarbeitet 2014) · **Quelle:** `sources/D_momtest_book.md` (Volltext-PDF), `sources/D_momtest_mtlynch.md`, `sources/D_momtest_official.md`

**Die drei Regeln (wörtlich):**
1. „Talk about their life instead of your idea"
2. „Ask about specifics in the past instead of generics or opinions about the future"
3. „Talk less and listen more"

**So geht es:**
1. Erzähle im Gespräch **nicht** deine Idee. Frage nach dem Leben der Person.
2. Frage nach konkreten Ereignissen in der Vergangenheit: „Zeig mir, wie du das letzte Mal … gemacht hast."
3. Frage nach Geld, Zeit und Alternativen: „Was kostet dich das Problem heute? Was hast du schon probiert?"
4. Ignoriere Komplimente und Zukunftssätze. Beides ist kein Datenpunkt.
5. Beende jedes Gespräch mit einer Bitte um eine **kleine Handlung** (nächster Termin, Testzugang, Empfehlung).
6. Schreibe direkt nach dem Gespräch auf, was du gelernt hast — nicht, was du hören wolltest.

**Warum es funktioniert / Belege:** Fitzpatricks Argument ist verhaltenslogisch, nicht statistisch: Menschen wollen dich nicht verletzen, also sagen sie Ja. Die Regel „Frage nach der Vergangenheit" umgeht das, weil vergangenes Verhalten schon feststeht. Es gibt keine kontrollierte Studie, die den Mom Test als Ganzes prüft; die Mechanik deckt sich aber mit der bekannten Lücke zwischen Absicht und Verhalten (siehe Abschnitt 7).

**Originalzitate:**
- „Opinions are worthless." (S. 19) — „Meinungen sind wertlos."
- „Anything involving the future is an over-optimistic lie." (S. 19) — „Alles, was die Zukunft betrifft, ist eine überoptimistische Lüge."
- „Compliments are the fool's gold of customer learning: shiny, distracting, and worthless." (Zusammenfassung mtlynch.io) — „Komplimente sind das Katzengold des Kundenerlernens: glänzend, ablenkend und wertlos."

**Automatisierbar?** **Nein, das Gespräch selbst nicht.** Ein Agent kann Fragenkatalog, Rekrutierung, Terminplanung und Transkript-Auswertung übernehmen. Das echte Gespräch mit einem fremden Menschen bleibt menschlich — und genau dort entsteht die Information.

---

#### 6. Commitment und Advancement
**Original:** Commitment & Advancement · **Urheber:** Rob Fitzpatrick · **Jahr:** 2013 · **Quelle:** `sources/D_momtest_mtlynch.md`, `sources/D_momtest_book.md`

**So geht es:**
1. Lege **vor** dem Gespräch fest, welche konkrete Handlung du erbitten willst.
2. Unterscheide zwei Dinge: **Commitment** = die Person gibt etwas Wertvolles her (Zeit, Reputation, Geld). **Advancement** = sie kommt im echten Verkaufstrichter einen Schritt weiter.
3. Bitte am Ende um genau diese Handlung — nicht um „Feedback".
4. Werte eine Ablehnung als Information, nicht als Misserfolg.
5. Miss, wie viele Gespräche zu welcher Handlung führen.

**Warum es funktioniert / Belege:** Die Regel verschiebt das Gespräch von Meinung zu Verhalten. Fitzpatrick: „The more they're giving up, the more seriously you can take what they're saying." Die stärkste Währung ist Geld, dann Reputation, dann Zeit. Keine Studie bekannt; die Logik ist dieselbe wie bei Savoias „Skin in the Game".

**Originalzitat:** „If you don't know what happens next after a product or sales meeting, the meeting was pointless." (Zusammenfassung mtlynch.io)
**Deutsch:** „Wenn du nicht weißt, was nach einem Produkt- oder Verkaufsgespräch als Nächstes passiert, war das Gespräch sinnlos."

**Automatisierbar?** **Teilweise.** Ein Agent kann den nächsten Schritt vorschlagen, Termine buchen und nachfassen. Die Zusage selbst muss ein Mensch geben.

---

#### 7. Customer Development — „Get out of the building"
**Original:** Customer Development · **Urheber:** Steve Blank · **Jahr:** 2005 („The Four Steps to the Epiphany"), Manifest mit Bob Dorf 2012 · **Quelle:** `sources/D_steve_blank_custdev.md`

**Die vier Schritte:**
1. **Customer Discovery:** Annahmen über Kunden und Problem aufschreiben und mit echten Menschen prüfen.
2. **Customer Validation:** Prüfen, ob das Geschäftsmodell wiederholbar und skalierbar ist. Wenn nicht: zurück zu Discovery.
3. **Customer Creation:** Nachfrage aufbauen und in den Verkaufskanal leiten.
4. **Company Building:** Vom Start-up zum Unternehmen mit bewährtem Modell.

**So geht es praktisch:** Raus aus dem Gebäude, 20–50 Gespräche, Problem verstehen, dann Lösung, dann Verkauf. Blank geht davon aus, dass **die meisten Anfangshypothesen falsch sind**. Deshalb ist der Prozess als Schleife gebaut, nicht als Plan.

**Warum es funktioniert / Belege:** Blank entwickelte das aus seinen eigenen Start-up-Erfahrungen; es ist die Grundlage von Lean Startup und wird an Universitäten gelehrt. Eine kontrollierte Studie, die Customer Development gegen andere Methoden testet, ist nicht bekannt. Der Wert liegt in der Haltung: Fakten sind draußen, nicht im Meetingraum.

**Originalzitat:** „There Are No Facts Inside Your Building, So Get Outside." (Customer Development Manifesto, Punkt 01)
**Deutsch:** „Es gibt keine Fakten innerhalb deines Gebäudes. Geh raus."

**Automatisierbar?** **Teilweise.** Ein Agent kann Zielkunden finden, Gespräche vorbereiten, Protokolle auswerten und Muster über viele Gespräche ziehen. Die Gespräche und die Beziehung sind menschlich.

---

#### 8. Jobs to be Done — der Milchshake
**Original:** Jobs to be Done (JTBD) · **Urheber:** Clayton Christensen (mit Taddy Hall, Karen Dillon, David Duncan) · **Jahr:** 2016 („Competing Against Luck"), HBS-Fallgeschichte 2011 · **Quelle:** `sources/D_christensen_milkshake.md`

**So geht es:**
1. Frage nicht „Wer ist der Kunde?" (Demografie), sondern „Welchen Fortschritt will die Person in welcher Situation erreichen?"
2. Beobachte, **wann, wo und wie** das Produkt benutzt wird.
3. Suche die „Anstellung": Wofür wird das Produkt engagiert? Was wurde dafür entlassen?
4. Prüfe die Konkurrenz breit: Nicht nur dieselbe Produktkategorie, sondern alles, was denselben Job erledigt (Bagel, Banane, Kaffee).
5. Baue für den Job, nicht für die Produktkategorie.

**Der Fall:** Eine Fast-Food-Kette wollte Milchshake-Verkäufe steigern. Demografie und „idealer Shake" halfen nicht. Ein Forscher saß einen Tag im Laden: **40% der Shakes wurden morgens von Pendlern gekauft**, die keinen Hunger hatten, aber etwas für die lange Fahrt und gegen Hunger um 10 Uhr brauchten — sauber, einhändig, interessant. Der Shake wurde für diesen Job dicker und stückiger.

**Warum es funktioniert / Belege:** Der Fall ist eine Anekdote aus einem einzigen Unternehmen, keine kontrollierte Studie. Christensen nennt aber eine nachvollziehbare Zahl: Jährlich kommen 30.000 neue Konsumgüter auf den Markt, viele scheitern. Seine Erklärung: Segmentierung nach Demografie erklärt Kaufverhalten nicht kausal.

**Originalzitat:** „The fact that you're 18 to 35 years old with a college degree does not cause you to buy a product. It may be correlated with the decision, but it doesn't cause it." (HBS Working Knowledge, 14.02.2011)
**Deutsch:** „Dass du 18 bis 35 bist und einen Hochschulabschluss hast, ist nicht die Ursache dafür, dass du ein Produkt kaufst. Es kann mit der Entscheidung zusammenhängen, aber es verursacht sie nicht."

**Automatisierbar?** **Teilweise.** Ein Agent kann Tausende Bewertungen, Forumbeiträge und Support-Tickets lesen und „Jobs", Auslöser und Workarounds herausarbeiten. Das ist eine der stärksten automatischen Anwendungen. Die tiefe Einzelbeobachtung („einen Tag im Laden sitzen") bleibt menschlich.

---

#### 9. Forces of Progress — vier Kräfte
**Original:** Forces of Progress / Demand-Side Sales · **Urheber:** Bob Moesta und Chris Spiek · **Jahr:** Buch „Demand-Side Sales 101" 2020; Modell aus der JTBD-Interviewpraxis · **Quelle:** `sources/D_moesta_four_forces.md`

**Die vier Kräfte:**
- **Push** — der Druck der jetzigen Situation (etwas ist kaputt, nervt, kostet Geld).
- **Pull** — die Anziehung des Neuen (das bessere Leben, nicht die Feature-Liste).
- **Anxiety** — die Angst vor dem Neuen („Was, wenn es nicht klappt? Was, wenn ich dumm aussehe?").
- **Habit** — die Trägheit des Gewohnten („Ist doch okay so, Umstellung ist stressig").

**Die Formel:** Push + Pull > Anxiety + Habit → der Wechsel passiert.

**So geht es:**
1. Rekonstruiere mit dem Kunden die **Geschichte des Kaufs** (Timeline), nicht die Meinung über dein Produkt.
2. Markiere im Transkript die vier Kräfte.
3. Prüfe: Welche Kraft blockiert? Meist sind es Anxiety und Habit, nicht fehlender Pull.
4. Baue Gegenmittel: Garantie, Social Proof, Onboarding, kleine umkehrbare Schritte.
5. Verkaufe den Fortschritt, nicht das Werkzeug.

**Warum es funktioniert / Belege:** Das Modell ist aus Hunderten von Switch-Interviews entstanden und wird in der JTBD-Schule breit verwendet. Eine kontrollierte Studie ist nicht bekannt. Der praktische Wert: Es erklärt, warum ein objektiv besseres Produkt gegen ein „reicht doch" verliert.

**Originalzitat:** „Push + Pull > Anxiety + Habit → the switch happens." (jobstobedone.org, „The Four Forces of Progress")
**Deutsch:** „Push + Pull > Angst + Gewohnheit → der Wechsel passiert."

**Automatisierbar?** **Teilweise.** Ein Agent kann aus Bewertungen und Kündigungsgründen die vier Kräfte kodieren und die häufigsten Ängste extrahieren. Das Switch-Interview selbst ist menschlich.

---

### C. Annahmen ordnen und Experimente wählen

#### 10. Lean Startup — Build, Measure, Learn
**Original:** The Lean Startup · **Urheber:** Eric Ries · **Jahr:** 2011 · **Quelle:** `sources/D_ries_lean_principles.md`

**So geht es:**
1. Formuliere die riskanteste Annahme als Frage, nicht als Plan.
2. Baue ein **Minimum Viable Product** — die kleinste Version, die echtes Verhalten erzeugt.
3. Miss eine **handlungsrelevante** Zahl (nicht Downloads, sondern Aktivierung, Wiederkehr, Zahlung).
4. Lerne: Bestätigt oder widerlegt das die Annahme?
5. Entscheide: **Persevere** (weiter) oder **Pivot** (Richtung ändern).
6. Wiederhole die Schleife so schnell wie möglich.

**Warum es funktioniert / Belege:** Ries' Beitrag ist weniger ein Experiment als eine Management-Sprache: „Validated Learning" als Fortschrittsmaß. Damit wird ein gescheitertes Experiment zum Ergebnis statt zum Versagen. Eine kontrollierte Studie, die Lean Startup als Ganzes prüft, ist nicht bekannt; die Bausteine (MVP, kurze Zyklen, Verhaltensmetriken) sind vielfach Praxis.

**Originalzitat:** „The unit of progress for Lean Startups is validated learning — a rigorous method for demonstrating progress when one is embedded in the soil of extreme uncertainty." (theleanstartup.com/principles)
**Deutsch:** „Die Einheit des Fortschritts für Lean Startups ist validiertes Lernen — eine strenge Methode, Fortschritt unter extremer Unsicherheit zu zeigen."

**Automatisierbar?** **Teilweise.** Ein Agent kann Metriken auslesen, Experimente auswerten und den nächsten Test vorschlagen. Bauen und Entscheiden brauchen Menschen.

---

#### 11. Testing Business Ideas — Annahmenkarte, 44 Experimente, Test Card
**Original:** Testing Business Ideas · **Urheber:** David J. Bland und Alexander Osterwalder · **Jahr:** 2019 · **Quelle:** `sources/D_testing_business_ideas_44.md`, `sources/D_testing_business_ideas_summary.md`

**So geht es:**
1. **Design:** Geschäftsmodell in neun Blöcken aufschreiben. In einer Sitzung kommen typisch **25–40 Annahmen** heraus.
2. **Priorisieren:** Zwei Achsen — Wichtigkeit (wie fatal, wenn falsch?) und Beweislage (wie viel weiß ich schon?). Teste zuerst „hoch wichtig, wenig Beweis".
3. **Experiment wählen:** aus 44 Arten, sortiert nach Aufwand, Dauer, Beweiskraft und Kosten. Drei Familien: Discovery (verstehen), Validation (Handlung), Confirmation (Skalierung).
4. **Test Card ausfüllen:** Hypothese, Test, Metrik, **Abbruchkriterium**, Beweiskraft.
5. **Ausführen** und messen.
6. **Lernen:** Was wurde bewiesen/widerlegt? Welche Annahme ist als Nächstes dran?

**Warum es funktioniert / Belege:** Der Rahmen ist eine Systematisierung von Blank und Ries. Die Zahl 44 ist eine Bibliothek, kein Versprechen. Die Autoren nennen als Kontext: **42% der Start-ups scheitern, weil sie Produkte bauen, die niemand will** (CB Insights). Wichtiger als die Zahl ist die Regel, Abbruchkriterien **vor** dem Test festzulegen.

**Originalzitat (Abbruchkriterium):** „If fewer than 5 out of 20 potential customers agree to a pilot, we will stop this project." (Linden Innovation, Erklärung der Fail Criteria)
**Deutsch:** „Wenn weniger als 5 von 20 potenziellen Kunden einem Pilot zustimmen, stoppen wir dieses Projekt."

**Automatisierbar?** **Teilweise bis ja.** Annahmenliste, Priorisierung, Testauswahl und Test-Card kann ein Agent erstellen. Die Experimente selbst sind gemischt: Desk Research und Fake Door ja, Interviews und Pilot nein.

---

#### 12. Lean Canvas
**Original:** Lean Canvas · **Urheber:** Ash Maurya · **Jahr:** 2010, Buch „Running Lean" 2012 · **Quelle:** `sources/D_maurya_lean_canvas.md`

**Die neun Felder:** Problem, Kundensegmente, Unique Value Proposition, Lösung, Kanäle, Umsatzströme, Kostenstruktur, Key Metrics, Unfair Advantage.

**So geht es:**
1. Timer auf **20 Minuten**. Ziel ist eine Momentaufnahme, nicht Perfektion.
2. Allein ausfüllen, nicht in der Gruppe (vermeidet Gruppendenken).
3. Leere Felder dürfen leer bleiben — sie zeigen, wo du nichts weißt.
4. Danach: Welche Annahme ist am riskantesten? Genau die kommt in den Test.
5. Nach jedem Test die Canvas aktualisieren.

**Warum es funktioniert / Belege:** Maurya ersetzte im Business Model Canvas vier unternehmenszentrierte Felder durch vier gründerzentrierte (Problem, Lösung, Key Metrics, Unfair Advantage). Es gibt keine Studie, die den Erfolg der Canvas misst. Der Nutzen ist Denkdisziplin: In einer Seite steht, was du glaubst — und was du nicht weißt.

**Originalzitat:** „A Lean Canvas is a 1-page business modeling tool that helps you deconstruct an idea into key assumptions or beliefs." (ashmaurya.com, 22.02.2024)
**Deutsch:** „Ein Lean Canvas ist ein einseitiges Werkzeug, um eine Idee in ihre wichtigsten Annahmen und Überzeugungen zu zerlegen."

**Automatisierbar?** **Ja.** Ein Agent kann aus einer Idee einen vollständigen Entwurf samt offener Annahmen erzeugen. Der Wert entsteht aber erst, wenn ein Mensch die Felder ehrlich korrigiert.

---

#### 13. Opportunity Solution Tree und Assumption Tests
**Original:** Opportunity Solution Tree (OST), Continuous Discovery Habits · **Urheber:** Teresa Torres · **Jahr:** Buch 2021 · **Quelle:** `sources/D_torres_ost.md`, `sources/D_torres_cdh.md`

**Der Baum:**
- **Wurzel:** das gewünschte Ergebnis (Outcome), z. B. „mehr wiederkehrende Nutzer".
- **Opportunity Space:** Kundenbedürfnisse, Schmerzen, Wünsche, die zu diesem Ergebnis führen.
- **Solution Space:** mögliche Lösungen.
- **Assumption Tests:** die Prüfungen, die zeigen, welche Lösung wirklich taugt.

**So geht es:**
1. Ziel (Outcome) klar formulieren, nicht eine Feature-Liste.
2. **Drei bis vier** Story-basierte Kundeninterviews führen, bevor der Baum gebaut wird.
3. Opportunities aus den Interviews sammeln, nicht erfinden.
4. Mindestens drei Lösungen pro Opportunity zeichnen.
5. Jede Lösung in ihre Annahmen zerlegen und die riskanteste zuerst testen.
6. Nach den Tests: Idee verwerfen, verfeinern oder Opportunity wechseln.

**Warum es funktioniert / Belege:** Torres' Argument: Teams springen zu schnell zur ersten Lösung. Der Baum erzwingt Breite und verhindert, dass eine Lieblingsidee alle anderen verdrängt. Eine kontrollierte Studie ist nicht bekannt; die Methode ist in der Produktpraxis weit verbreitet.

**Originalzitat:** „The root of the tree is your desired outcome — the business need that reflects how your team can create business value." (producttalk.org)
**Deutsch:** „Die Wurzel des Baums ist dein gewünschtes Ergebnis — der Geschäftsbedarf, der zeigt, wie dein Team Wert schaffen kann."

**Automatisierbar?** **Teilweise.** Ein Agent kann Interviewtranskripte zu Opportunities clustern und den Baum als Grafik erzeugen. Die Interviews und die Auswahl des Outcomes bleiben menschlich.

---

### D. Rechnen, priorisieren, filtern

#### 14. Opportunity Score (Outcome-Driven Innovation)
**Original:** Opportunity Score / Outcome-Driven Innovation (ODI) · **Urheber:** Anthony W. Ulwick · **Jahr:** HBR-Artikel 2002, Buch 2016 · **Quelle:** `sources/D_ulwick_opportunity_score.md`

**Formel:**
> **Opportunity Score = Importance + max(Importance − Satisfaction, 0)**

Dabei sind Importance und Satisfaction **Prozentwerte** der Befragten, die 4 oder 5 auf einer 5er-Skala gewählt haben.

**So geht es:**
1. Job in Schritte zerlegen und für jeden Schritt „Outcomes" formulieren (messbare gewünschte Ergebnisse).
2. Kunden zwei Fragen stellen: Wie wichtig ist das Ergebnis? Wie zufrieden bist du heute damit?
3. Prozentsätze der 4/5-Antworten berechnen.
4. Score berechnen. Hohe Wichtigkeit + niedrige Zufriedenheit = große Lücke.
5. Die größten Lücken zuerst bearbeiten; überversorgte Outcomes meiden.

**Warum es funktioniert / Belege:** Der Score macht aus „wichtig" und „ungenügend gelöst" eine Zahl und ist damit reproduzierbar. Ein Beispiel aus dem Artikel: „Passing exams" hat Importance 8,57 und Satisfaction 1,43 → Score 15,71; „Getting out of bed" hat 9,60/9,20 → Score 10,00. Die Skala kann über 10 liegen, weil der zweite Term die Lücke addiert. Eine Validierung des Scores als Erfolgsprognose ist nicht bekannt.

**Originalzitat:** „OpScore = Importance + max(Importance - Satisfaction, 0)" (Notes for Growth, 27.11.2018)
**Deutsch:** „Opportunity Score = Wichtigkeit + Maximum aus (Wichtigkeit − Zufriedenheit, 0)."

**Automatisierbar?** **Teilweise.** Ein Agent kann die Umfrage bauen, auswerten und die Scores rechnen. Er braucht aber echte Antworten von echten Kunden.

---

#### 15. Value Equation und Markt-Kriterien
**Original:** Value Equation, Grand Slam Offer · **Urheber:** Alex Hormozi · **Jahr:** „$100M Offers" 2021, „$100M Leads" 2023 · **Quelle:** `sources/D_hormozi_value_equation.md`, `sources/D_hormozi_100m_summary.md`

**Die Gleichung:**
> **Value = (Dream Outcome × Perceived Likelihood of Achievement) / (Time Delay × Effort & Sacrifice)**

**So geht es:**
1. Benenne das **Traumergebnis** in der Sprache des Kunden.
2. Erhöhe die **gefühlte Wahrscheinlichkeit**: Garantien, Beweise, Referenzen, klare Schritte.
3. Verkürze die **Zeit bis zum Ergebnis**: Done-for-you, Vorlagen, schnellere Lieferung.
4. Senke **Aufwand und Verzicht**: weniger Schritte, weniger Entscheidungen, weniger, was man aufgeben muss.
5. Prüfe den Markt an vier Kriterien: **massive pain, purchasing power, easy to target, growing market**.
6. Baue daraus ein Angebot, das nicht mit anderen vergleichbar ist („Grand Slam Offer").

**Warum es funktioniert / Belege:** Die Gleichung ist ein Denkwerkzeug, keine empirische Formel. Sie erklärt, warum dasselbe Produkt mit Garantie und schneller Lieferung mehr kosten kann. Die Markt-Kriterien sind Praktiker-Heuristiken; Hormozi nennt sie „normal market". Es gibt keine Studie, die die Gleichung prüft.

**Originalzitate:**
- „Make people an offer so good they would feel stupid saying no." ($100M Offers) — „Mach Menschen ein Angebot, das so gut ist, dass sie sich dumm vorkämen, nein zu sagen."
- „Massive pain, purchasing power, easy to target, growing." (Zusammenfassung) — „Massiver Schmerz, Kaufkraft, leicht erreichbar, wachsend."

**Automatisierbar?** **Ja, für den Text.** Ein Agent kann Angebot, Garantie und Preisseite in vielen Varianten schreiben und die Value Equation auf jede anwenden. Ob der Markt die Kriterien erfüllt, muss er aus Daten belegen, nicht behaupten.

---

#### 16. ICE und RICE
**Original:** ICE Score / RICE · **Urheber:** Sean Ellis (ICE), Intercom (RICE) · **Jahr:** ICE undatiert (vor 2017), RICE 2016 · **Quelle:** `sources/D_ice_scoring.md`, `sources/D_rice_scoring.md`

**ICE:** `Score = Impact × Confidence × Ease`, je 1–10.
**RICE:** `Score = (Reach × Impact × Confidence) / Effort`.
- Reach: wie viele Menschen in einem Zeitraum.
- Impact: 3 = massiv, 2 = hoch, 1 = mittel, 0,5 = niedrig, 0,25 = minimal.
- Confidence: 100% = hoch, 80% = mittel, 50% = niedrig; unter 50% gilt als „Moonshot".
- Effort: Personenmonate.

**So geht es:**
1. Alle Ideen in dieselbe Liste.
2. Jeden Faktor **relativ** schätzen, nicht absolut.
3. Bei RICE zuerst Reach und Effort aus Daten, dann Impact und Confidence.
4. Sortieren, die obersten testen.
5. Nach jedem Test die Confidence neu setzen — nicht die Impact-Zahl schönrechnen.

**Warum es funktioniert / Belege:** Der Nutzen ist weniger Genauigkeit als **Vergleichbarkeit und Offenlegung von Annahmen**. Intercom baute RICE, weil andere Modelle für ihre Mischung aus Ideen nicht funktionierten. Der Schwachpunkt ist eingebaut: Confidence ist subjektiv, und eine falsche Reach-Zahl kann alles kippen. Es gibt keine Studie, die zeigt, dass RICE bessere Ideen auswählt.

**Originalzitat:** „RICE score = Reach × Impact × Confidence / Effort" (ProductPlan, RICE-Modell)
**Deutsch:** „RICE-Wert = Reichweite × Wirkung × Sicherheit / Aufwand."

**Automatisierbar?** **Ja, vollständig.** Ein Agent kann Ideen erfassen, Faktoren aus Daten schätzen, rechnen und sortieren. Er sollte die Confidence **nicht** selbst hochsetzen, nur weil die Idee ihm gefällt.

**Weighted Scoring** ist die allgemeine Form davon: Kriterien (z. B. Marktgröße, Zahlungsbereitschaft, Aufwand, eigene Fähigkeit) mit Gewichten multiplizieren und summieren. Der Vorteil ist, dass die Gewichte **offen** dastehen und diskutiert werden können. Der Nachteil ist derselbe wie bei RICE: Die Zahlen sehen präziser aus, als sie sind.

---

#### 16b. Das 5-P.M.-Raster (Rob Walling)
**Original:** 5 P.M. Idea Evaluation Framework · **Urheber:** Rob Walling · **Jahr:** PDF und Podcastfolge 628 (nicht datiert; Folge 706 = 2024) · **Quelle:** `sources/D_walling_5pm.md`, `sources/D_walling_2_20_200.md`

**Die fünf P (für SaaS-Ideen mit Ziel 1 Mio. $ ARR):**
1. **Problem:** „Sag mir nicht deine Idee. Sag mir, welches Problem sie löst." Ist es wichtig? Ist es dringend? (Dringend = Aspirin, nicht Vitamin.)
2. **Purchaser:** adoptiert dieser Markt neue Technologie? Kann und will er zahlen? Wie sophistiziert ist er (B2C, B2A, B2B, B2E)?
3. **Pricing Model:** Abo oder nicht? Geschätzter ARPA (Umsatz pro Konto)? Monatlich, jährlich, Umsatzbeteiligung?
4. **Market:** Größe (Total Reachable Market), Erreichbarkeit (sind sie online?), früh/reif/wachsend/schrumpfend, Wettbewerb.
5. **Product/Founder Fit:** Warum du? Zugang, Publikum, Netzwerk, technische oder Marketing-Fähigkeiten, Liebe zum Problem.

Dazu prüft Walling die **„Pain to validate"**: Wie lange bis zum MVP, wie weh tut der Bau, und wie schnell kannst du echte Zahlungsbereitschaft testen?

**So geht es:** Jede Idee gegen die fünf Felder prüfen. Ideen, die bei „Purchaser" oder „Market" durchfallen, gar nicht erst bauen. Ideen, die nur bei „Product/Founder Fit" stark sind, sind ein Hobby, kein Geschäft.

**Warum es funktioniert / Belege:** Walling filtert damit Ideen für ein bestimmtes Ziel (1 Mio. $ ARR), nicht für ein Lifestyle-Geschäft — das sagt er ausdrücklich. Es ist eine Praktiker-Checkliste ohne Studie. Der Wert: Sie zwingt zur Frage „Wer zahlt?", bevor monatelang gebaut wird.

**Originalzitat:** „Don't tell me what your idea is. Tell me what problem it solves." (PDF, Problem)
**Deutsch:** „Sag mir nicht, was deine Idee ist. Sag mir, welches Problem sie löst."

**Automatisierbar?** **Ja, als Checkliste.** Ein Agent kann jede Idee gegen die fünf Felder prüfen, Lücken markieren und öffentliche Marktdaten ergänzen. Das Urteil über „wichtig und dringend" bleibt menschlich.

---

#### 17. Sean-Ellis-40%-Test
**Original:** Product/Market Fit Survey, „Sean Ellis Test" · **Urheber:** Sean Ellis · **Jahr:** Benchmark aus ~100 Start-ups, publiziert u. a. in „Hacking Growth" 2017 · **Quelle:** `sources/D_sean_ellis_40_percent.md`, `sources/D_sean_ellis_pmf.md`

**Die Frage:** „Wie enttäuscht wärst du, wenn du dieses Produkt nicht mehr benutzen könntest?" Antworten: sehr enttäuscht / etwas enttäuscht / nicht enttäuscht / nutze es nicht mehr.

**So geht es:**
1. Umfrage an **aktive** Nutzer schicken (Kernnutzung, mindestens zweimal in den letzten zwei Wochen).
2. Anteil „sehr enttäuscht" berechnen.
3. Benchmark: **über 40%** gilt als Signal für Product-Market-Fit.
4. Segmentieren: Welche Nutzer sind „sehr enttäuscht"? Warum? Welches Benefit?
5. Retention prüfen. Wenn die Kurve nicht abflacht, ist der Score kein Beweis.

**Warum es funktioniert / Belege:** Ellis sagt selbst, der Benchmark komme aus „fast hundert Start-ups" und sei eine Heuristik. MeasuringU fand **keine peer-reviewte Studie** zum Test. Bei n=50 liegt das 95%-Konfidenzintervall bei ±13 Prozentpunkten (also 27–53%), bei n=1.000 bei ±3%. Der Score ist also nur mit genügend Antworten brauchbar. Ellis betont inzwischen: Verhalten (Retention) ist wichtiger als die Umfrage.

**Originalzitat (indirekt, pmfsurvey.com zitierend):** „After benchmarking nearly a hundred startups, Sean Ellis found that the magic number for product/market fit was 40%. Companies that struggled to find growth almost always had less than 40% of users respond 'very disappointed'." (MeasuringU)
**Deutsch:** „Nach dem Benchmarking von fast hundert Start-ups fand Sean Ellis, dass die magische Zahl für Product/Market-Fit 40% war. Unternehmen mit Wachstumsproblemen hatten fast immer weniger als 40% 'sehr enttäuschte' Nutzer."

**Automatisierbar?** **Teilweise.** Ein Agent kann Umfrage, Versand und Auswertung automatisieren. Er braucht eine echte Nutzerbasis — und die entsteht nicht automatisch.

---

#### 18. Kano-Modell
**Original:** Kano Model · **Urheber:** Noriaki Kano, Fumio Takahashi u. a. · **Jahr:** 1984 · **Quelle:** `sources/D_kano_model.md`

**Fünf Kategorien:**
- **Must-be** (Grundanforderung): fehlt sie, ist der Kunde unzufrieden; ist sie da, wird sie nicht bemerkt.
- **One-dimensional** (Leistung): mehr ist besser, proportional.
- **Attractive** (Begeisterer): da → Freude; nicht da → keine Enttäuschung.
- **Indifferent**: egal.
- **Reverse**: mehr davon senkt die Zufriedenheit.

**So geht es:**
1. Für jedes Feature zwei Fragen stellen: „Wie fühlst du dich, wenn es da ist?" und „Wie fühlst du dich, wenn es fehlt?" (je 5 Stufen).
2. Antworten in die Kano-Tabelle eintragen und Kategorie bestimmen.
3. Auszählen, welche Kategorie dominiert.
4. Must-be zuerst erfüllen, dann One-dimensional, dann Attractive.
5. Indifferent und Reverse streichen — das ist oft der wertvollste Output.

**Warum es funktioniert / Belege:** Kano ist eine Klassifikation, keine Prognose. Eine Studie dauert **3–4 Wochen**, braucht genug Antworten pro Segment und veraltet, wenn sich Erwartungen verschieben. Der Nutzen: Es verhindert, dass du in ein Must-be investierst, als wäre es ein Begeisterer.

**Originalzitat:** „Kano Model is a classification of product features by how presence and absence affect satisfaction, in five categories: must-be, one-dimensional, attractive, indifferent and reverse." (whichframework.org)
**Deutsch:** „Das Kano-Modell ordnet Produktmerkmale danach, wie ihre Anwesenheit und Abwesenheit die Zufriedenheit beeinflussen, in fünf Kategorien: Grundanforderung, Leistung, Begeisterer, indifferent und umgekehrt."

**Automatisierbar?** **Teilweise.** Ein Agent kann den Fragebogen bauen und auswerten. Die Befragung braucht echte Nutzer.

---

#### 19. TAM, SAM, SOM — von unten rechnen
**Original:** TAM/SAM/SOM, Bottom-up Market Sizing · **Urheber:** gängige VC-/Start-up-Praxis (u. a. Michael Seibel, Andreessen Horowitz) · **Jahr:** laufend · **Quelle:** `sources/D_market_sizing_tam_sam_som.md`

**Die Formeln:**
- **TAM** = alle potenziellen Kunden × Jahresumsatz pro Kunde
- **SAM** = Kunden, die du bedienen kannst × Jahresumsatz pro Kunde
- **SOM** = Kunden, die du realistisch gewinnst × Jahresumsatz pro Kunde

**So geht es:**
1. Kundenzahl aus öffentlichen Quellen (Statistik, Verbände, eigene Recherche).
2. Preis aus echtem Angebot oder Annual Contract Value, nicht aus Wunschdenken.
3. SOM aus deiner Kapazität ableiten: Wie viele Abschlüsse pro Jahr? Oder Marketingbudget ÷ CAC.
4. Jede Annahme einzeln belegen.
5. Gegenprobe: Passt SOM zu deinem Ziel (z. B. 5.000 €/Monat = 60.000 €/Jahr)?

**Warum es funktioniert / Belege:** Bottom-up ist glaubwürdiger, weil jede Annahme prüfbar ist. Top-down beginnt mit einer breiten Branchenzahl und multipliziert Prozentsätze, die sich kaum rechtfertigen lassen. Stripe nennt als häufige Fehler: Markt zu breit definieren, TAM mit SAM verwechseln, SOM ohne Einführungsplan.

**Originalzitat:** „TAM = Gesamtzahl potenzieller Kundinnen und Kunden × Jahresumsatz pro Kundin/Kunde" (Stripe)
**Deutsch:** dito.

**Automatisierbar?** **Ja, sehr gut.** Ein Agent kann öffentliche Statistiken, Preislisten und Wettbewerberdaten sammeln und die Rechnung nachvollziehbar aufbauen. Er muss die Quellen und Annahmen offenlegen.

---

### E. Verkaufen, bevor du baust

#### 20. Drei zahlende Kunden in 48 Stunden
**Original:** 48-Hour Validation / Golden Rule of Validation · **Urheber:** Noah Kagan · **Jahr:** „Million Dollar Weekend" 2024 · **Quelle:** `sources/D_kagan_validate_48h.md`

**So geht es:**
1. **Freitagabend:** eine Idee wählen, Preis festlegen, Ein-Minuten-Rechnung machen (Markt groß genug? Preis? Wie viele Kunden für dein Ziel?).
2. Liste von **10 Menschen**, die du heute erreichen kannst und die das Problem plausibel haben.
3. Zahlung in 10 Minuten einrichten (Stripe/PayPal/Gumroad).
4. **Samstagmorgen:** die ersten 5 direkt ansprechen (Telefon/DM, nicht E-Mail).
5. Nach jedem Nein nach einer Empfehlung fragen.
6. **Samstagmittag:** zweiter Kanal (Community, Marktplatz).
7. **Sonntag:** Rest + Nachfassen; „Vielleicht" ist ein Nein, das noch nicht fertig ist.
8. **Sonntagabend:** Geld zählen. Drei oder mehr zahlende Kunden → weiter. Null → Preis, Kunde oder Problem ändern.

**Warum es funktioniert / Belege:** Kagan argumentiert mit Verhalten: Nur Geld ist ein harter Beweis. Er berichtet, AppSumo an einem Wochenende für **60 $** (Entwickler + Domain) gegründet zu haben; 2023 machte AppSumo **80 Mio. $ Umsatz** (CNBC). Das ist eine Erfolgsgeschichte, kein Beweis für die Methode — viele werden nach 48 Stunden null Kunden haben und trotzdem eine gute Idee haben, die nur den falschen Kanal braucht.

**Originalzitate:**
- „Find three paying customers in 48 hours, or move on." — „Finde drei zahlende Kunden in 48 Stunden, oder zieh weiter."
- „Waitlists collect maybes. Payment buttons collect customers." — „Wartelisten sammeln Vielleichts. Bezahlknöpfe sammeln Kunden."

**Automatisierbar?** **Nein, nicht der Kern.** Ein Agent kann Seite, Zahlungslink, Texte und Nachfass-Sequenzen bauen. Aber er kann nicht für dich bei einem Fremden anrufen und „willst du das kaufen?" fragen — und genau das ist der Test.

---

#### 21. Buffer: zwei Seiten, dann eine Preisseite
**Original:** Landing Page MVP · **Urheber:** Joel Gascoigne · **Jahr:** 2010 · **Quelle:** `sources/D_buffer_story.md`

**So geht es:**
1. Baue **zwei Seiten**: Eine erklärt das Produkt, eine sammelt die E-Mail.
2. Schicke Traffic aus deinem bestehenden Publikum.
3. Führe echte Gespräche mit den Interessenten — die Zahlen sind weniger wichtig als die Sätze.
4. Baue eine **dritte Seite dazwischen**: eine Preisseite. Teste, ob jemand zahlen würde.
5. Erst wenn einige „ja, dafür würde ich zahlen" sagen, baue das Produkt.

**Beleg mit Zahlen:** Gascoigne hatte **1.700 Follower** auf Twitter. Im ersten Monat nach Launch: **100 Anmeldungen und 3 zahlende Kunden**. Der erste zahlende Kunde kam nach **3 Tagen** und zahlte **5 $** per PayPal.

**Warum es funktioniert / Belege:** Es ist ein sauberer Fall von „Preis vor Produkt". Die Zahl 100/3 ist klein und ehrlich — und zeigt, dass ein Launch mit 100 Anmeldungen kein Erfolg ist, sondern ein Anfang. Keine kontrollierte Studie.

**Originalzitat:** „I created a super minimal two page website, without building the product at all." (Joel Gascoigne, Interview)
**Deutsch:** „Ich habe eine sehr minimale Zwei-Seiten-Website gebaut, ohne das Produkt überhaupt zu bauen."

**Automatisierbar?** **Ja, die Seite; nein, das Gespräch.** Ein Agent kann die Seiten, das Tracking und die Auswertung bauen. Die „echten Gespräche", die Gascoigne als wichtiger bezeichnet als die Metriken, brauchen einen Menschen.

---

#### 22. Dropbox: Video für ein Produkt, das es noch nicht gab
**Original:** Demo Video MVP · **Urheber:** Drew Houston · **Jahr:** 2007/2008 · **Quelle:** `sources/D_dropbox_75000.md`

**So geht es:**
1. Erkenne, dass dein Produkt in Worten schwer zu erklären ist.
2. Baue ein kurzes Video (Dropbox: gut 4 Minuten), das die **Wirkung** zeigt, nicht die Technik.
3. Schalte es in einer Community, die das Problem kennt.
4. Miss die Handlung: Warteliste, Beta-Anmeldung, Zahlung.
5. Nutze die Zahl als Nachfrage-Signal — aber beachte: Eine Warteliste ist noch kein Kauf.

**Beleg mit Zahlen:** Die Beta-Warteliste ging „buchstäblich über Nacht" von **5.000 auf 75.000**. Vorher hatte Dropbox mit Google AdWords **300 $ Kosten pro Nutzer** bei einem 99-$-Produkt — ein Verlustgeschäft. Das Video war der Wendepunkt.

**Warum es funktioniert / Belege:** Das Video zeigt ein zukünftiges Erlebnis, das Menschen beurteilen können. Der Fall ist eine Erfolgsgeschichte; die Warteliste maß Absicht, nicht Zahlung. Später musste Dropbox beweisen, dass die Leute auch bleiben und zahlen.

**Originalzitat:** „Our beta waiting list went from 5,000 people to 75,000 people literally overnight. It totally blew us away." (Drew Houston, zitiert nach kirjonen.me)
**Deutsch:** „Unsere Beta-Warteliste ging buchstäblich über Nacht von 5.000 auf 75.000 Menschen. Es hat uns völlig umgehauen."

**Automatisierbar?** **Teilweise.** Ein Agent kann Skript, Text, Landingpage und Anzeigen machen. Ein überzeugendes Demo-Video braucht Bildschirmaufnahme und Schnitt — machbar, aber Handwerk.

---

#### 23. Concierge MVP und Wizard of Oz
**Original:** Concierge MVP / Wizard of Oz MVP · **Urheber:** Lean-Startup-Praxis (Ries, Blank); Zappos als klassisches Beispiel · **Jahr:** 2000er · **Quelle:** `sources/D_concierge_wizard.md`, `sources/D_testing_business_ideas_summary.md`

**Der Unterschied:**
- **Concierge:** Der Kunde **weiß**, dass ein Mensch die Arbeit macht. Du lernst die Schritte des Jobs.
- **Wizard of Oz:** Der Kunde **denkt**, es sei Software; im Hintergrund arbeitet ein Mensch. Du lernst, wie Menschen das Produkt benutzen.

**So geht es:**
1. Wähle nach dem riskantesten Unbekannten: unklarer Ablauf → Concierge; unklare Nutzung → Wizard of Oz.
2. Klein halten: ca. **5 zahlende Kunden** beim Concierge, **10–30 Nutzer über 1–3 Wochen** beim Wizard of Oz.
3. Pass-Marke **vorher** aufschreiben.
4. Liefern, beobachten, jeden Schritt notieren.
5. Enddatum setzen und die Täuschung auflösen (Rückerstattung, falls nötig).

**Beleg:** Zappos (Nick Swinmurn) fotografierte Schuhe aus lokalen Läden, nahm Bestellungen an und kaufte die Schuhe erst dann selbst. Damit war bewiesen, dass Menschen online Schuhe kaufen — bevor ein Lager oder eine Plattform existierte.

**Warum es funktioniert / Belege:** Beide Tests ersetzen Software durch Menschen und erzeugen echtes Verhalten. Die Gefahr: Die persönliche Betreuung durch den Gründer ist nicht das Produkt; sie verschwindet bei Automatisierung. Deshalb ist die Zahl der Kunden klein und die Dauer kurz.

**Originalzitat:** „A concierge MVP tests the service, a Wizard of Oz MVP tests the product." (LaunchList)
**Deutsch:** „Ein Concierge-MVP testet die Dienstleistung, ein Wizard-of-Oz-MVP testet das Produkt."

**Automatisierbar?** **Nein.** Der Kern ist menschliche Arbeit. Ein Agent kann Buchung, Kommunikation und Auswertung unterstützen.

---

#### 24. Der Anzeigen-Test (Tim Ferriss)
**Original:** AdWords Title Test · **Urheber:** Tim Ferriss · **Jahr:** ca. 2006/2007, beschrieben 2010 · **Quelle:** `sources/D_ferriss_adwords_test.md`

**So geht es:**
1. Schreibe **12 Titel** für dasselbe Produkt.
2. Schalte für jeden Titel eine kleine Anzeige auf passende Suchbegriffe.
3. Der Anzeigentitel ist der Titel; der Anzeigentext ist der Untertitel.
4. Leite auf eine Seite, die nur „im Bau" sagt — es gibt noch kein Produkt.
5. Vergleiche die **Klickraten**.
6. Nimm den Gewinner.

**Beleg mit Zahlen:** Ferriss testete „mit etwa **4.000 Menschen in drei Runden**" und **12 Titel** per Google AdWords. „The 4-Hour Workweek" war einer davon.

**Warum es funktioniert / Belege:** Der Test misst echte Neugier auf ein Versprechen, nicht Kauf. Er ist billig und schnell, aber er sagt nichts über Zahlungsbereitschaft. Ferriss nutzte ihn für einen Buchtitel — ein Fall, in dem Aufmerksamkeit tatsächlich der Engpass ist.

**Originalzitat:** „That was one of about 12 titles I tested using Google AdWords. […] And then I just looked at the clickthrough rates." (Wired-Interview, via brainsnotbrawn.com)
**Deutsch:** „Das war einer von etwa 12 Titeln, die ich mit Google AdWords getestet habe. […] Und dann habe ich einfach die Klickraten angeschaut."

**Automatisierbar?** **Ja.** Ein Agent kann Anzeigen, Keywords, Budget und Auswertung komplett übernehmen. Es braucht ein Werbekonto und Geld. Die Aussagekraft bleibt auf „Aufmerksamkeit" begrenzt.

---

### F. Entscheiden unter Unsicherheit

#### 25. Kill-Kriterien: Zustand plus Datum
**Original:** Kill Criteria · **Urheber:** Annie Duke · **Jahr:** „Thinking in Bets" 2018, „Quit" 2022 · **Quelle:** `sources/D_duke_kill_criteria.md`

**So geht es:**
1. Vor dem Start: Frage „Was könnte ich erfahren, das zeigt, dass es nicht mehr weitergeht?"
2. Formuliere daraus **Zustand + Datum**: „Wenn ich bis [Datum] nicht [messbarer Zustand] erreicht habe, höre ich auf."
3. Lege die Kriterien **schriftlich und vor** dem Projekt fest.
4. Prüfe zu den Terminen ehrlich.
5. Handle. Nicht neu verhandeln, während du verlierst.

**Warum es funktioniert / Belege:** Duke argumentiert aus Poker-Erfahrung und Verhaltensforschung: Menschen halten zu lange fest, weil sie Verluste nicht realisieren wollen (Sunk Cost). Kill-Kriterien verlagern die Entscheidung in einen Moment, in dem du klar denkst. Eine kontrollierte Studie zu Kill-Kriterien speziell ist nicht bekannt; der Sunk-Cost-Effekt ist gut belegt.

**Originalzitat:** „The best quitting criteria combine two things: a state and a date." (Behavioral Scientist, Auszug aus „Quit")
**Deutsch:** „Die besten Abbruchkriterien verbinden zwei Dinge: einen Zustand und ein Datum."

**Automatisierbar?** **Ja.** Ein Agent kann Kriterien als Felder erfassen, Termine überwachen und bei Erreichen melden. Die Entscheidung, ob er wirklich aufhört, bleibt beim Menschen.

---

#### 26. Bezos: 70%-Information, Typ-1/Typ-2, „disagree and commit"
**Original:** Decision Making / Regret Minimization Framework · **Urheber:** Jeff Bezos · **Jahr:** Regret-Framework 2001 (Academy of Achievement), Brief 2015/2016 · **Quelle:** `sources/D_bezos_2016_letter.md`, `sources/D_bezos_regret.md`

**Die drei Regeln:**
1. **Typ-2-Entscheidungen** (umkehrbar, „two-way door") schnell und leicht entscheiden. **Typ-1** (nicht umkehrbar) langsam und sorgfältig.
2. Entscheide mit **ca. 70% der Information**, die du gern hättest. Auf 90% zu warten ist meist zu langsam.
3. **„Disagree and commit"**: Wenn keine Einigkeit besteht, aber jemand Überzeugung hat, gib dein Einverständnis und zieh mit — statt alle zu überzeugen.

**Das Regret-Framework:** Projiziere dich auf 80 Jahre und frage, was du bereust. Bezos: Er würde es nicht bereuen, es versucht zu haben; er würde bereuen, es nie versucht zu haben.

**Warum es funktioniert / Belege:** Das sind Management-Heuristiken aus einem der erfolgreichsten Unternehmen, keine Studien. Der Wert für Ideenbewertung: **Die meisten Ideentests sind Typ-2-Entscheidungen** — billig, umkehrbar, also schnell machen. Nur wenige sind Typ-1 (Kündigung, großes Kapital, Ruf).

**Originalzitate:**
- „Most decisions should probably be made with somewhere around 70% of the information you wish you had." (Brief 2016) — „Die meisten Entscheidungen sollten mit ungefähr 70% der Information getroffen werden, die du gern hättest."
- „I knew that if I failed I wouldn't regret that, but I knew the one thing I might regret is not ever having tried." (Academy of Achievement, 2001) — „Ich wusste, dass ich es nicht bereuen würde, wenn ich scheitere. Aber ich wusste, dass ich eines bereuen würde: es nie versucht zu haben."

**Automatisierbar?** **Ja, als Entscheidungsregel.** Ein Agent kann Entscheidungen als Typ 1/2 klassifizieren und fehlende Information markieren. Die Risikoneigung bleibt menschlich.

---

#### 27. „Hell yeah or no"
**Original:** Hell Yeah or No · **Urheber:** Derek Sivers · **Jahr:** Essay 2009, Buch 2020 · **Quelle:** `sources/D_sivers_hell_yeah_no.md`, `sources/D_sivers_hell_yeah.md`

**So geht es:**
1. Frage bei jeder neuen Möglichkeit: „Ist das ein begeistertes Ja?"
2. Wenn nicht: Nein sagen.
3. Dadurch bleibt Zeit für die wenigen Dinge, die ein begeistertes Ja verdienen.
4. **Aber:** Die Regel gilt für Menschen, die schon zu viel tun. Sivers selbst sagt, in der frühen Karriere war „ja zu allem" die bessere Strategie.

**Warum es funktioniert / Belege:** Es ist ein Priorisierungsfilter, keine Prognose. Der Nutzen ist indirekt: weniger Projekte, mehr Fokus. Die Gefahr ist Selektion nach Gefühl statt nach Evidenz. Sivers' eigene Karrieregeschichte (Circus, CD Baby) ist eine Anekdote.

**Originalzitat:** „If you're not saying 'HELL YEAH!' about something, say no." (sive.rs/hellyeah, 26.08.2009)
**Deutsch:** „Wenn du nicht 'HELL YEAH!' zu etwas sagst, sag nein."

**Automatisierbar?** **Nein.** Das ist ein Werturteil. Ein Agent kann Optionen und Kosten gegenüberstellen, nicht Begeisterung messen.

---

#### 28. Specific Knowledge und „Productize Yourself"
**Original:** Specific Knowledge / Productize Yourself · **Urheber:** Naval Ravikant · **Jahr:** Tweetstorm 2018, Podcast 2019 · **Quelle:** `sources/D_naval_specific_knowledge.md`, `sources/D_naval_productize.md`

**So geht es:**
1. Frage: Was weiß oder kannst du, das sich nicht in einem Kurs beibringen lässt?
2. Das ist oft aus Erfahrung, Kindheit, Neugier oder Nische entstanden.
3. Kombiniere es mit **Leverage**: Code, Medien, Kapital oder Arbeitskraft.
4. „Productize yourself": Verpacke diese einzigartige Kombination in ein Produkt, das ohne dich weiterläuft.
5. Wähle Ideen, bei denen deine spezifische Kenntnis ein Vorteil ist — nicht Ideen, die jeder bauen kann.

**Warum es funktioniert / Belege:** Das Argument ist ökonomisch: Was trainierbar ist, ist ersetzbar und fällt auf Mindestlohnniveau. Was nicht trainierbar ist, kann knapp bleiben. Es ist keine empirische Aussage und nicht falsifizierbar — aber als Filter für „schwer kopierbare Geschäfte" nützlich.

**Originalzitat:** „The first thing to notice about specific knowledge is that you can't be trained for it. If you can be trained for it, if you can go to a class and learn specific knowledge, then somebody else can be trained for it too." (nav.al, 25.03.2019)
**Deutsch:** „Das Erste, was man über spezifisches Wissen wissen muss: Man kann nicht dafür ausgebildet werden. Wenn man dafür ausgebildet werden könnte, wenn man in einen Kurs gehen und spezifisches Wissen lernen könnte, dann könnte jemand anders auch dafür ausgebildet werden."

**Automatisierbar?** **Teilweise.** Ein Agent kann aus Lebenslauf, Projekten und Nischen eine Liste möglicher spezifischer Kenntnisse ableiten. Die Ehrlichkeit, was wirklich besonders ist, bleibt beim Menschen.

---

#### 29. Circle of Competence und Inversion
**Original:** Circle of Competence / Inversion · **Urheber:** Warren Buffett, Charlie Munger · **Jahr:** Reden ab 1990er, Munger „Poor Charlie's Almanack" 2005 · **Quelle:** `sources/D_munger_circle_competence.md`

**So geht es:**
1. Zeichne den Kreis: Wo hast du nachweislich geurteilt und recht gehabt?
2. Alles außerhalb kommt auf den „zu schwer"-Stapel — nicht in die Warteschlange.
3. **Inversion:** Frage nicht „Warum wird das ein Erfolg?", sondern „Warum wird das scheitern?" und entferne die Ursachen.
4. Prüfe, ob du die Grenze des Kreises wirklich kennst. Überschätzung ist der häufigste Fehler.

**Warum es funktioniert / Belege:** Mungers Argument ist Risikovermeidung: Die größten Verluste entstehen durch selbstsichere Fehler außerhalb des eigenen Verständnisses. Berkshire hatte einen „too hard"-Stapel. Keine Studie; es ist Erfahrungswissen eines Investors.

**Originalzitat:** „Operate inside the area you genuinely understand — and know exactly where its boundary is, because the edge matters more than the size." (Munger Archive)
**Deutsch:** „Arbeite in dem Bereich, den du wirklich verstehst — und wisse genau, wo seine Grenze liegt, denn die Grenze ist wichtiger als die Größe."

**Automatisierbar?** **Teilweise.** Ein Agent kann Wissenslücken und Widersprüche in deiner Argumentation finden. Die Grenze deiner Kompetenz kann er nicht für dich ziehen.

---

#### 30. Barbell und Optionalität
**Original:** Barbell Strategy / Optionality · **Urheber:** Nassim Nicholas Taleb · **Jahr:** „The Black Swan" 2007, „Antifragile" 2012 · **Quelle:** `sources/D_taleb_barbell.md`

**So geht es:**
1. Schütze zuerst deinen downside: feste Einnahmen, Notgroschen, keine Schulden für die Idee.
2. Setze einen **kleinen** Teil auf asymmetrische Chancen: viele billige Tests, jeder mit begrenztem Verlust und offenem Upside.
3. Meide die Mitte: mittlere Risiken mit unklarem Ausgang.
4. Halte Optionen offen, statt früh alles zu setzen.
5. Via negativa: Entferne, was dich ruinieren kann, bevor du hinzufügst.

**Warum es funktioniert / Belege:** Talebs Argument ist mathematisch: Bei Ruin ist der Erwartungswert irrelevant, weil du nicht weiterspielen kannst. Der Barbell schützt vor Ruin und hält viele kleine Optionen offen. Für den Leser mit 5.000-€-Ziel heißt das: **Job/andere Einnahmen behalten, Ideen billig testen, nicht alles auf eine Karte.**

**Originalzitat:** „A dual strategy, a combination of two extremes, one safe and one speculative, deemed more robust than a 'monomodal' strategy; often a necessary condition for antifragility." (Antifragile, via wealest.com)
**Deutsch:** „Eine Doppelstrategie, eine Kombination aus zwei Extremen, eines sicher und eines spekulativ, die robuster gilt als eine 'monomodale' Strategie; oft eine notwendige Bedingung für Antifragilität."

**Automatisierbar?** **Ja, als Portfolio-Regel.** Ein Agent kann viele billige Tests parallel vorbereiten und den Verlust pro Test deckeln. Die Sicherheitsseite (Job, Rücklagen) bleibt menschlich.

---

#### 31. Believability Weighting
**Original:** Believability-Weighted Decision Making · **Urheber:** Ray Dalio · **Jahr:** „Principles" 2017 · **Quelle:** `sources/D_dalio_believability.md`

**So geht es:**
1. Bei einer Entscheidung: Wer hat die Sache **wiederholt erfolgreich** gemacht?
2. Wer kann den **Ursache-Wirkungs-Zusammenhang** erklären, nicht nur das Ergebnis?
3. Gewichte die Stimmen dieser Personen stärker als die von Menschen ohne Track Record.
4. Frage gezielt die **fähigsten Menschen, die dir widersprechen**.
5. Dokumentiere die Gewichtung, damit sie nicht zur Gunstwahl wird.

**Warum es funktioniert / Belege:** Dalio baute das bei Bridgewater in Werkzeuge ein („Baseball Cards", „Dot Collector"). Es ist ein Organisationsprinzip, keine Studie. Der Nutzen für Ideenbewertung: Nicht alle Meinungen zählen gleich — aber „believable" muss durch nachweisbare Erfolge belegt sein, nicht durch Selbstmarketing.

**Originalzitat:** „The most believable opinions are those of people who 1) have repeatedly and successfully accomplished the thing in question, and 2) have demonstrated that they can logically explain the cause-effect relationships behind their conclusions." (principles.com)
**Deutsch:** „Die glaubwürdigsten Meinungen sind die von Menschen, die 1) die betreffende Sache wiederholt und erfolgreich gemacht haben und 2) gezeigt haben, dass sie die Ursache-Wirkungs-Zusammenhänge hinter ihren Schlüssen logisch erklären können."

**Automatisierbar?** **Teilweise.** Ein Agent kann Track Records sammeln und gewichten, aber die Beurteilung von „hat das wirklich erfolgreich gemacht" ist leicht manipulierbar.

---

### G. Maschinen als Kunden

#### 32. LLM-Marktforschung: was sie kann und was nicht
**Original:** Synthetic Respondents / LLM Market Research · **Urheber:** James Brand, Ayelet Israeli, Donald Ngwe (Harvard/Microsoft); Benjamin Maier et al. (PyMC Labs/Colgate); Joon Sung Park et al. (Stanford/Google) · **Jahr:** 2023–2025 · **Quelle:** `sources/D_israeli_using_gpt_market_research.md`, `sources/D_maier_synthetic_concepts.md`, `sources/D_park_ai_twins.md`, `sources/D_synthetic_users_evidence.md`

**Was gemessen wurde:**
- **Brand/Israeli/Ngwe (2023):** GPT als zufällig ausgewählter Kunde, hunderte Antworten pro Frage. Ergebnis: Nachfragekurven fallen mit dem Preis, Einkommen wirkt, die Zahlungsbereitschaft liegt in realistischer Größenordnung. Die Autoren schreiben selbst, ihre Schätzung sei „strikingly similar" zu einer echten Verbraucherstudie (Fong et al.); eine Sekundär-Zusammenfassung nennt für Fluorid in Zahnpasta **3,40 $** (GPT) vs. **3,27 $** (Menschen). Kosten: **unter 100 $** für alle Daten, Dauer: Minuten bis Stunden.
- **Maier et al. (2025):** 57 Produktumfragen aus dem Körperpflegebereich, **9.300 echte Antworten**. Direkte 1–5-Bewertungen sind unbrauchbar (alles „3"). Mit „Semantic Similarity Rating" (freie Antworten, nachträglich bewertet) erreicht GPT-4o **90% der Test-Retest-Zuverlässigkeit** von Menschen, KS-Ähnlichkeit > 0,85.
- **Park et al. (2024):** KI-Zwillinge von **1.052** Menschen, aus zweistündigen Interviews gebaut. Trefferquote bei GSS-Fragen: **72,8%**, Menschen treffen sich selbst nach zwei Wochen zu **79,5%**. Nur Demografie: **60,4%**.

**Wo es bricht:**
- Neue Kategorien, für die das Modell keine Daten hat.
- Kaufverhalten: Alle Studien vergleichen mit **Umfrageantworten**, nicht mit Käufen.
- Gefälligkeit: Personen sagen gern Ja.
- Dünne Personas: Alle klingen gleich, gute und schlechte Konzepte werden nicht unterschieden (50% statt 92%).
- Reihenfolge-Effekt: Die erste Option gewinnt.
- Nischen: unbrauchbar.

**So nutzt man es richtig:**
1. Nicht offene Fragen, sondern **Optionen** bewerten lassen (zwei Preise, drei Headlines).
2. Persona mit echtem Detail füllen (Rolle, Tools, Budget, Zitate).
3. Freie Antworten lesen, nicht nur Zahlen.
4. Einen Skeptiker und einen Wettbewerber-Fan einbauen.
5. Reihenfolge tauschen und zweimal laufen lassen.
6. Den stärksten Einwand zu echten Kunden tragen.

**Originalzitat:** „The total cost to generate all the data in the paper was under $100." (Brand/Israeli/Ngwe, 2023)
**Deutsch:** „Die Gesamtkosten für alle Daten in diesem Papier lagen unter 100 $."

**Automatisierbar?** **Ja — und genau darin liegt die Gefahr.** Ein Agent kann in Minuten tausende synthetische Kunden befragen. Das ist nützlich zum **Sortieren und Formulieren**, aber kein Ersatz für Nachfrage. Die Studien selbst sagen: nur Ergänzung, kein Ersatz.

---

## 3. Zahlen-Schwellen auf einen Blick

| Test | Schwelle / Benchmark | Belastbarkeit | Quelle |
|---|---|---|---|
| Savoia XYZ | X vorher festlegen; lokal in <24 h / <200 $ testbar | Methode, keine Studie | `D_savoia_hypozooming.md` |
| Kagan | **3 zahlende Kunden in 48 h**, sonst weiterziehen | Praktiker-Regel | `D_kagan_validate_48h.md` |
| Sean Ellis | **40% „sehr enttäuscht"**; bei n=50 ±13 Pp, bei n=1.000 ±3 Pp | Benchmark ohne Peer-Review | `D_sean_ellis_40_percent.md` |
| TBI / Abbruchkriterium | **<5 von 20** Pilot-Zusagen → stoppen | Lehrbuch-Beispiel | `D_testing_business_ideas_44.md` |
| Concierge | ca. **5 zahlende Kunden** | Praktiker-Regel | `D_concierge_wizard.md` |
| Wizard of Oz | **10–30 Nutzer**, 1–3 Wochen | Praktiker-Regel | `D_concierge_wizard.md` |
| Kano | **3–4 Wochen** Studiendauer | Methodenhinweis | `D_kano_model.md` |
| Fake Door, kalt bezahlt | CTR **0,44–0,65%**, Opt-in **3–5%** | Sekundär-Zusammenstellung, kein Peer-Review | `D_fake_door_benchmark.md` |
| Fake Door, warm (E-Mail/LI) | CTR **2–4%**, Opt-in **15–25%** | dito | `D_fake_door_benchmark.md` |
| Fake Door, In-App | CTR **8–13%**, Opt-in **10–25%** | dito | `D_fake_door_benchmark.md` |
| SaaS-Landingpage | Median **3,8%** (alle Branchen 6,6%) | sekundär, mit Vorsicht | `D_fake_door_benchmark.md` |
| Warteliste → kostenlos | **25–85%**, Ø ~50% unter 1 Monat; <20% nach 3 Monaten | Praktiker-Umfrage (Lenny) | `D_waitlist_conversion.md` |
| Warteliste → bezahlt | **5–25%**, Ø ~20% unter 1 Monat; <10% nach 3 Monaten | dito | `D_waitlist_conversion.md` |
| Warteliste → physisches Produkt | **<5%** | dito, wenige Datenpunkte | `D_waitlist_conversion.md` |
| Dropbox | Warteliste **5.000 → 75.000** über Nacht | Einzelfall | `D_dropbox_75000.md` |
| Buffer | **100 Anmeldungen, 3 zahlende** im 1. Monat; erster Zahler nach 3 Tagen, 5 $ | Einzelfall | `D_buffer_story.md` |
| Ferriss | **4.000 Menschen, 12 Titel, 3 Runden** | Einzelfall | `D_ferriss_adwords_test.md` |
| Markt | **42%** der Start-ups scheitern an „kein Marktbedarf" (CB Insights) | Sekundärzitat | `D_testing_business_ideas_44.md` |

**Wichtig:** Die Zahlen sind Startpunkte, keine Naturgesetze. Branche, Preis und Traffic-Qualität verschieben sie stark. Wer eine Schwelle übernimmt, sollte sie **vor** dem Test auf den eigenen Fall anpassen und dann nicht mehr verhandeln.

---

## 4. Was ein KI-Agent allein kann

### 4.1 Die Landkarte

| Test | Allein durchführbar? | Was der Agent braucht | Beweiskraft |
|---|---|---|---|
| Konkurrenz- und Bewertungsanalyse (G2, Amazon, App Store) | **Ja** | Scraping/API, etwas Rechenzeit | Mittel (Muster, keine Nachfrage) |
| Suchvolumen und Trends | **Ja** | Keyword-Tool/API | Mittel |
| Job-/Pain-Extraktion aus Foren und Reviews | **Ja** | Textanalyse | Mittel |
| TAM/SAM/SOM bottom-up | **Ja** | öffentliche Statistiken, Preislisten | Mittel |
| ICE/RICE/Scorecards | **Ja** | Ideenliste | Niedrig (nur Sortierung) |
| XYZ-Hypothesen und Testpläne | **Ja** | Idee | Hoch als Vorbereitung |
| Landingpage + Warteliste (Fake Door) | **Ja, mit Budget** | Domain, Hosting, Analytics, evtl. Ads | Mittel |
| Anzeigen-Test (Titel, Bild, Zielgruppe) | **Ja, mit Budget** | Werbekonto, Zahlungsmittel | Mittel |
| Preisseite ohne Zahlung | **Ja** | Seite, Traffic | Mittel |
| Vorverkauf mit echtem Geld | **Teilweise** | Firma/Steuern, Stripe, Lieferversprechen | **Hoch** |
| Kalt-Akquise (E-Mail/DM) | **Teilweise** | Konten, Recht (Spam), Ansprache | Mittel |
| Umfrage (Sean Ellis, Kano, ODI) | **Teilweise** | echte Nutzer/Respondenten | Mittel |
| Kundeninterview | **Nein** | Mensch, Vertrauen | Hoch |
| Concierge / Wizard of Oz | **Nein** | menschliche Lieferung | Hoch |
| Wiederholungskauf / Retention | **Nein** | echtes Produkt, echte Zeit | **Am höchsten** |

### 4.2 Drei Regeln für den Agenten

1. **Aktion schlägt Meinung, Geld schlägt Klick.** Ein Agent soll nie „Interesse" als Ergebnis melden, wenn er nur Seitenaufrufe gemessen hat. Die Ergebniszeile lautet: „X von Y haben Z getan", nicht „es kommt gut an".
2. **Jeder Test braucht vorher eine Zahl, ein Datum und ein Budget.** Ohne das produziert ein Agent unendlich viele Artefakte. Mit Deckel kostet jeder Fehlschlag wenig.
3. **Ein Agent kann keine Nachfrage erzeugen.** Er kann Nachfrage **messen**, wenn ein Mensch die Zahlungs- und Lieferfähigkeit stellt. Alles andere ist Theater.

### 4.3 Der stärkste agententaugliche Test

Für den Leser mit dem Scout-System ist die beste Kombination:

1. **Desk-Recherche (Agent):** 200–500 Bewertungen und Forumbeiträge auswerten, Jobs und Frustpunkte clustern, Wettbewerber und Preise sammeln.
2. **XYZ-Hypothese (Agent):** „Mindestens 5% von [erreichbare Gruppe] zahlen [Preis] für [Ergebnis]."
3. **Fake Door + Warteliste (Agent + Budget):** Eine Seite, ein klarer Preis, ein Knopf. 100–300 Besucher aus einem Kanal.
4. **Bezahlprobe (Mensch + Agent):** 10–20 Leute direkt ansprechen, echten Zahlungslink schicken. Das ist der einzige Schritt, der wirklich zählt.
5. **Kill-Kriterium (Agent):** Zustand + Datum, z. B. „Wenn bis in 14 Tagen nicht 3 von 20 zahlen, wird die Idee geschlossen."

---

## 5. Personen

| Person | Erfolgsbeleg (mit Quelle) | Was sie zum Thema veröffentlicht hat |
|---|---|---|
| **Alberto Savoia** | „Engineering director" und „innovation agitator" bei Google; lehrte Pretotyping dort über Jahre (laut Buchzusammenfassung) | „The Right It" (2019); „Pretotype It" (2011, 10th Anniversary 2022); Cheat-Sheet der Techniken (2015) |
| **Rob Fitzpatrick** | YC-Alumnus (Sommer 2007), Produkte für Sony und MTV (momtestbook.com) | „The Mom Test" (2013); „The Workshop Survival Guide"; „Write Useful Books" |
| **Eric Ries** | Begründer der Lean-Startup-Bewegung; Buch weltweit verbreitet | „The Lean Startup" (2011); Blog/Website theleanstartup.com |
| **Steve Blank** | Mehrfachgründer in Silicon Valley; lehrte Customer Development an der UC Berkeley | „The Four Steps to the Epiphany" (2005); „The Startup Owner's Manual" (mit Bob Dorf, 2012) |
| **Ash Maurya** | Gründer von LEANSTACK; Lean Canvas wird breit verwendet | „Running Lean" (2012); „What is a Lean Canvas?" (2024) |
| **David J. Bland / Alexander Osterwalder** | Bland: Precoil, beriet GE, Toyota, Adobe, HP; Osterwalder: Business Model Canvas, Thinkers50 #7 (laut Strategyzer) | „Testing Business Ideas" (2019); „Business Model Generation" (2010) |
| **Teresa Torres** | Product Talk; beriet hunderte Produktteams (laut eigener Angabe) | „Continuous Discovery Habits" (2021); Blog producttalk.org |
| **Clayton Christensen** | HBS-Professor; JTBD-Theorie | „Competing Against Luck" (2016); HBS-Artikel „Know Your Customers' Jobs to Be Done" (2016) |
| **Bob Moesta** | Entwickelte die Switch-Interviews mit Chris Spiek; arbeitete mit Christensen zusammen | „Demand-Side Sales 101" (2020); jobstobedone.org |
| **Tony Ulwick** | Gründer von Strategyn; ODI in Unternehmen angewandt | „Turn Customer Input into Innovation" (HBR 2002); „Job to Be Done: Theory to Practice" (2016) |
| **Alex Hormozi** | Unternehmer, Investor; „$100M"-Buchreihe | „$100M Offers" (2021); „$100M Leads" (2023) |
| **Noah Kagan** | AppSumo 2010 für 60 $ gegründet; 2023 ca. 80 Mio. $ Umsatz (CNBC) | „Million Dollar Weekend" (2024); noahkagan.com |
| **Sean Ellis** | Prägte „Growth Hacking"; PMF-Survey aus ~100 Start-ups | „Hacking Growth" (mit Morgan Brown, 2017); Substack |
| **Rob Walling** | Gastgeber von „Startups For the Rest of Us", Mitgründer der MicroConf | „Start Small, Stay Small" (2010); „The SaaS Playbook" (2023); 5-P.M.-Raster (PDF) |
| **Annie Duke** | Pokerspielerin, Entscheidungsforscherin; beriet u. a. mParticle | „Thinking in Bets" (2018); „Quit" (2022) |
| **Jeff Bezos** | Gründer Amazon; 2016-Brief als Management-Referenz | Shareholder Letters (bes. 2015, 2016); Academy-of-Achievement-Interview (2001) |
| **Derek Sivers** | Gründer CD Baby; Buch und Essays | „Hell Yeah or No" (2020); sive.rs/hellyeah (2009) |
| **Naval Ravikant** | Investor (AngelList); Tweetstorm „How to Get Rich" (2018) | nav.al/specific-knowledge, nav.al/productize-yourself (2019) |
| **Charlie Munger / Warren Buffett** | Berkshire Hathaway; „too hard"-Stapel | „Poor Charlie's Almanack" (2005); Aktionärsbriefe |
| **Nassim N. Taleb** | Autor, ehemaliger Optionstrader; „Black Swan"/„Antifragile" | „The Black Swan" (2007); „Antifragile" (2012) |
| **Ray Dalio** | Gründer Bridgewater, laut principles.com größter Hedgefonds der Welt | „Principles" (2017); principles.com |
| **Tim Ferriss** | Bestsellerautor; testete Buchtitel per AdWords | „The 4-Hour Workweek" (2007); Wired-Interview (2010) |

---

## 6. Unkonventionelles

1. **Produkt in einen fremden Laden schmuggeln.** Savoias „Infiltrator": Ein Gründer kaufte sich ein gebrauchtes IKEA-Mitarbeiterhemd, legte seine Prototypen in ein IKEA-Regal und beobachtete, ob Menschen sie kaufen. Er bewies Nachfrage, ohne einen Laden zu besitzen. (`D_savoia_pretotyping_techniques.md`)
2. **Ein einziges Mal anbieten.** „One-Night Stand": Die Airbnb-Gründer vermieteten ihre eigene Luftmatratze für eine Nacht an drei Gäste und nahmen 240 $ ein — bevor es eine Plattform gab.
3. **Ein Produkt bewerben, das es nicht gibt — und den Leuten sagen, dass es noch nicht da ist.** Fake Door mit Ehrlichkeit nach dem Klick. Savoia nennt das die ethische Variante der Täuschung.
4. **Einen Buchtitel testen, bevor das Buch existiert.** Ferriss schaltete Anzeigen für 12 Titel, leitete auf „under construction" und nahm den mit der höchsten Klickrate.
5. **Die Preisseite vor dem Produkt bauen.** Buffer testete nicht nur „würde jemand?", sondern „würde jemand zahlen?" — mit einer dritten Seite zwischen Anmeldung und Produkt.
6. **Menschen als Software verkleiden.** Wizard of Oz: Der Kunde glaubt an Automatisierung, im Hintergrund tippt ein Mensch. Zappos verkaufte Schuhe, die erst nach der Bestellung gekauft wurden.
7. **Absichtlich mehr Fehlschläge produzieren.** Savoia: Pretotyping erhöht die Zahl der Fehlschläge, um schneller zum richtigen „It" zu kommen. Das ist das Gegenteil von „Scheitern vermeiden".
8. **Sich selbst als Kunden simulieren — mit Vorsicht.** Ein Agent kann tausende synthetische Kunden in Minuten für unter 100 $ befragen (Brand/Israeli/Ngwe). Das ist beeindruckend und gefährlich: Es misst, was ein Modell über Menschen gelernt hat, nicht was Menschen kaufen.
9. **Einen „zu schwer"-Stapel führen.** Munger/Buffett lehnten ganze Kategorien ab, statt sie zu prüfen. Für Ideen: Eine Liste „davon lasse ich die Finger" ist produktiver als eine Liste „das könnte ich mal machen".
10. **Entscheidungen vorregistrieren.** Wie in klinischen Studien: Kill-Kriterium vor dem Test aufschreiben, damit man es hinterher nicht schönredet. Das ist der stärkste Schutz gegen Selbstbetrug — und der Schritt, den fast alle überspringen.

---

## 7. Widersprüche und Kritik

### 7.1 Der große Streit: Meinung oder Verhalten?

Alle seriösen Rahmen sagen dasselbe: **Verhalten schlägt Meinung.** Aber sie ziehen die Grenze unterschiedlich:

- **Savoia** akzeptiert E-Mail und Zeit als „Skin in the Game", warnt aber, dass sie schwach sind.
- **Fitzpatrick** akzeptiert Zeit und Reputation, sieht Geld als stärkste Währung.
- **Kagan** akzeptiert **nur Geld**. „Waitlists collect maybes."
- **Buffer** und **Dropbox** nutzten Wartelisten als Signal — und hatten Erfolg. Das widerspricht Kagan nicht direkt (die Warteliste war ein früher Filter, kein Beweis), wird aber oft als Beweis missverstanden.

**Auflösung:** Es ist eine **Leiter**, keine Debatte. E-Mail < Termin < Vorauszahlung < Wiederholungskauf. Je höher die Stufe, desto teurer und aussagekräftiger. Wer auf Stufe 1 stehen bleibt und „validiert" ruft, macht Validation Theatre.

### 7.2 Der 40%-Test ist schwächer, als er aussieht

- Es gibt **keine peer-reviewte Studie** zum Sean-Ellis-Test (MeasuringU).
- Der Benchmark stammt aus „fast hundert Start-ups" — eine Erfahrungszahl, keine Stichprobe.
- Bei n=50 ist die Unsicherheit **±13 Prozentpunkte**. Ein Score von 40% kann echte 27% oder 53% bedeuten.
- Ellis selbst sagt heute: Retention ist wichtiger als die Umfrage. Ein hoher Score ohne abflachende Retention-Kurve ist kein Product-Market-Fit.

### 7.3 „Fail fast" kann zur Ausrede werden

Savoias ehrlichste Stelle: Pretotyping **erhöht** die Zahl der Fehlschläge. Wer das falsch versteht, produziert viele billige Tests, lernt nichts und nennt das „iterieren". Die Methode funktioniert nur mit **vorher festgelegten Schwellen** und **ehrlicher Auswertung**. Ohne das ist sie ein Beschäftigungsprogramm.

### 7.4 Fallgeschichten sind Survivorship Bias

Dropbox, Buffer, Airbnb und Zappos werden immer wieder als Beweis für billige Tests zitiert. Was fehlt: die vielen, die dasselbe taten und scheiterten. Keine dieser Geschichten nennt eine Basisrate. Sie zeigen, **dass** es möglich ist, nicht **wie wahrscheinlich** es ist.

### 7.5 LLM-Kunden: nützlich, aber kein Ersatz

Die Forschung ist klarer als die Werbung:

- **Gut:** bestehende Konzepte **sortieren**, Formulierungen testen, Einwände finden, in bekannten Kategorien mit viel Textdaten.
- **Schlecht:** neue Kategorien, echte Kaufabsicht, Nischen, einzelne Personen verstehen.
- **Gefährlich:** gefällige Antworten, Reihenfolge-Effekte, „alle sagen Ja".
- Die Studien vergleichen mit **Umfragen**, nicht mit Käufen. Ein LLM kann eine Umfrage reproduzieren, die selbst schon unzuverlässig ist.

### 7.6 Weitere Mythen

- **„Die meisten Start-ups scheitern an schlechter Umsetzung."** Die häufigste genannte Ursache ist „kein Marktbedarf" (42%, CB Insights) — also die Idee, nicht die Ausführung.
- **„TAM ist die große Zahl im Pitch."** Top-down-TAM ist oft aufgebläht. Bottom-up ist glaubwürdiger, weil jede Annahme prüfbar ist.
- **„RICE ist objektiv."** Confidence ist eine subjektive Schätzung. RICE sortiert Annahmen, es beweist nichts.
- **„Jobs to be Done ist eine Theorie."** Es ist ein Erklärungsrahmen mit starken Anekdoten (Milchshake), aber ohne kontrollierte Studien.
- **„Hell yeah or no gilt immer."** Sivers selbst sagt: In der frühen Karriere war „ja zu allem" besser. Die Regel ist für Menschen mit zu vielen Optionen, nicht für Anfänger.
- **„Ein guter Plan braucht 90% der Information."** Bezos sagt das Gegenteil — und das ist eine Heuristik, keine Studie.
- **„Idea Scorecard" ist kein einheitliches Verfahren.** Der Begriff bezeichnet meist nichts anderes als Weighted Scoring mit anderen Namen. Daniel Priestleys „Scorecard" ist etwas anderes: ein Quiz als **Lead-Generator** für Marketing und Verkauf, keine Ideenbewertung. Wer beides verwechselt, baut ein Verkaufstrichter-Werkzeug und nennt es Validierung. (`sources/D_priestley_scorecard.md`)
- **„Kill-Kriterien machen Entscheidungen objektiv."** Sie machen sie **rechtzeitig**. Die Zahl bleibt ein Urteil, das du vorher triffst.

---

## 8. Leseliste

1. **Alberto Savoia, „The Right It" (2019)** — Das beste Buch über „erst testen, dann bauen"; die XYZ-Hypothese allein ist den Preis wert.
2. **Rob Fitzpatrick, „The Mom Test" (2013)** — 118 Seiten, die jedes Kundengespräch besser machen; die drei Regeln sind sofort anwendbar.
3. **David J. Bland & Alexander Osterwalder, „Testing Business Ideas" (2019)** — 44 Experimente, sortiert nach Kosten und Beweiskraft; das Nachschlagewerk für Testauswahl.
4. **Eric Ries, „The Lean Startup" (2011)** — Die Sprache für validiertes Lernen und Pivots; etwas lang, aber prägend.
5. **Steve Blank & Bob Dorf, „The Startup Owner's Manual" (2012)** — Die ausführliche Customer-Development-Anleitung; als Nachschlagewerk, nicht als Roman.
6. **Teresa Torres, „Continuous Discovery Habits" (2021)** — Opportunity Solution Tree und Assumption Tests; stark für Produktteams, die regelmäßig lernen wollen.
7. **Clayton Christensen et al., „Competing Against Luck" (2016)** — Jobs to be Done ausführlich; die Milchshake-Geschichte ist der Einstieg.
8. **Bob Moesta, „Demand-Side Sales 101" (2020)** — Die vier Kräfte und Switch-Interviews; erklärt, warum Kunden nicht kaufen, obwohl sie es „wollen".
9. **Annie Duke, „Quit" (2022)** — Kill-Kriterien, Sunk Cost, wann Aufhören die richtige Entscheidung ist.
10. **Noah Kagan, „Million Dollar Weekend" (2024)** — Die radikalste Praxis-Version: drei zahlende Kunden in 48 Stunden.

**Artikel/Podcasts (kurz, mit URL):**
- Alberto Savoia, „The Law of Failure and the Pretotyping Effect" (2011): http://pretotyping.blogspot.com/2011/06/law-of-failure-and-pretotyping-effect.html
- Sean Ellis, „Is Product/Market Fit Hiding in Your User Base?" (2026): https://seanellis.substack.com/p/is-productmarket-fit-hiding-in-your
- Lenny Rachitsky, „What is good waitlist conversion": https://lennysnewsletter.com/p/what-is-good-waitlist-conversion
- Rob Walling, „The 5 P.M. Idea Validation Framework" (PDF): https://startupsfortherestofus.com/wp-content/uploads/The-5-PM-Idea-Evaluation-Framework.pdf

---

## 9. Quellenliste

Alle lokal gespeicherten Seiten ( relativ zum Projektordner):

| # | URL | Lokaler Pfad |
|---|---|---|
| 1 | https://www.albertosavoia.com/uploads/1/4/0/9/14099067/summary_of_pretotyping_techniques.pdf | `sources/D_savoia_pretotyping_techniques.md` |
| 2 | https://www.pretotyping.org/uploads/1/4/0/9/14099067/pretotype_it_10_year_anniversary_edition__with_cover__1.1.pdf | `sources/D_savoia_pretotype_it.md` |
| 3 | http://pretotyping.blogspot.com/2011/06/law-of-failure-and-pretotyping-effect.html | `sources/D_savoia_law_of_failure.md` |
| 4 | https://albertosavoia.com/uploads/1/4/0/9/14099067/hypozooming_video.pdf | `sources/D_savoia_hypozooming.md` |
| 5 | https://www.buildersmanual.dev/articles/the-right-it-book-summary/ | `sources/D_savoia_right_it_summary.md` |
| 6 | https://jochemgerritsen.com/2020/08/book-review-the-right-it-by-alberto-savoia/ | `sources/D_savoia_right_it_review.md` |
| 7 | https://howtoes.blog/2024/04/20/the-right-it-book-summary | `sources/D_savoia_right_it_full_summary.md` |
| 8 | https://theforge.mcmaster.ca/wp-content/uploads/2024/02/The-Mom-Test.pdf | `sources/D_momtest_book.md` |
| 9 | https://mtlynch.io/book-reports/the-mom-test | `sources/D_momtest_mtlynch.md` |
| 10 | https://www.momtestbook.com/ | `sources/D_momtest_official.md` |
| 11 | https://theleanstartup.com/principles | `sources/D_ries_lean_principles.md` |
| 12 | https://en.wikipedia.org/wiki/Customer_development | `sources/D_steve_blank_custdev.md` |
| 13 | https://lindeninnovation.com/testing-business-ideas | `sources/D_testing_business_ideas_44.md` |
| 14 | https://strategyzer.com/library/testing-business-ideas-book-summary | `sources/D_testing_business_ideas_summary.md` |
| 15 | https://ashmaurya.com/blog/what-is-lean-canvas | `sources/D_maurya_lean_canvas.md` |
| 16 | https://www.producttalk.org/opportunity-solution-trees/ | `sources/D_torres_ost.md` |
| 17 | https://www.producttalk.org/continuous-discovery-habits/ | `sources/D_torres_cdh.md` |
| 18 | https://www.library.hbs.edu/working-knowledge/clay-christensens-milkshake-marketing | `sources/D_christensen_milkshake.md` |
| 19 | https://jobstobedone.org/the-four-forces/ | `sources/D_moesta_four_forces.md` |
| 20 | https://notesforgrowth.github.io/Opportunity-Score/ | `sources/D_ulwick_opportunity_score.md` |
| 21 | https://alexhormozi.wiki/frameworks/value-equation-explained | `sources/D_hormozi_value_equation.md` |
| 22 | https://www.jamesgibbins.com/100m-offers/ | `sources/D_hormozi_100m_summary.md` |
| 23 | https://noahkagan.com/validate-a-business-idea | `sources/D_kagan_validate_48h.md` |
| 24 | https://www.cnbc.com/make-it/2024/02/12/ceo-built-appsumo-for-60-dollars-in-a-weekend-brought-in-80-million-dollars-in-2023.html | `sources/D_kagan_appsumo_cnbc.md` |
| 25 | https://au.lifehacker.com/work/78034/news/im-joel-gascoigne-and-this-is-the-story-behind-buffer | `sources/D_buffer_story.md` |
| 26 | https://kirjonen.me/how-dropbox-got-75000-wait-list-signups-from-digg/ | `sources/D_dropbox_75000.md` |
| 27 | https://getlaunchlist.com/blog/concierge-mvp-vs-wizard-of-oz | `sources/D_concierge_wizard.md` |
| 28 | https://www.brainsnotbrawn.com/2010/12/using-adwords-to-determine-best-book.html | `sources/D_ferriss_adwords_test.md` |
| 29 | https://productplan.com/glossary/rice-scoring-model | `sources/D_rice_scoring.md` |
| 30 | https://itamargilad.com/the-tool-that-will-help-you-choose-better-product-ideas/ | `sources/D_ice_scoring.md` |
| 31 | https://measuringu.com/product-market-fit-item/ | `sources/D_sean_ellis_40_percent.md` |
| 32 | https://seanellis.substack.com/p/is-productmarket-fit-hiding-in-your | `sources/D_sean_ellis_pmf.md` |
| 33 | https://whichframework.org/frameworks/kano.html | `sources/D_kano_model.md` |
| 34 | https://stripe.com/resources/more/tam-sam-and-som | `sources/D_market_sizing_tam_sam_som.md` |
| 35 | https://startupsfortherestofus.com/wp-content/uploads/The-5-PM-Idea-Evaluation-Framework.pdf | `sources/D_walling_5pm.md` |
| 36 | https://startupsfortherestofus.com/episodes/episode-706-2-20-200-validation-prior-art-and-designing-by-committee-a-rob-solo-adventure | `sources/D_walling_2_20_200.md` |
| 37 | https://behavioralscientist.org/annie-duke-quit-mental-models-to-help-you-cut-your-losses | `sources/D_duke_kill_criteria.md` |
| 38 | https://aboutamazon.com/news/company-news/2016-letter-to-shareholders | `sources/D_bezos_2016_letter.md` |
| 39 | https://achievement.org/video/jeff-bezos-12 | `sources/D_bezos_regret.md` |
| 40 | https://sive.rs/hellyeah | `sources/D_sivers_hell_yeah_no.md` |
| 41 | https://sive.rs/2015-12-ferriss | `sources/D_sivers_hell_yeah.md` |
| 42 | https://nav.al/specific-knowledge | `sources/D_naval_specific_knowledge.md` |
| 43 | https://nav.al/productize-yourself | `sources/D_naval_productize.md` |
| 44 | https://mungerarchive.com/mental-models/circle-of-competence | `sources/D_munger_circle_competence.md` |
| 45 | https://www.wealest.com/articles/barbell-strategy | `sources/D_taleb_barbell.md` |
| 46 | https://www.principles.com/principles/633d5d13-8610-425f-ad62-cd62347d9165 | `sources/D_dalio_believability.md` |
| 47 | https://aiinstitute.hbs.edu/wp-content/uploads/2024/05/Using-GPT-for-Market-Research-Israeli.pdf | `sources/D_israeli_using_gpt_market_research.md` |
| 48 | https://arxiv.org/abs/2510.08338 | `sources/D_maier_synthetic_concepts.md` |
| 49 | https://arxiv.org/abs/2411.10109 | `sources/D_park_ai_twins.md` |
| 50 | https://www.rightsuite.co/guides/do-synthetic-users-work | `sources/D_synthetic_users_evidence.md` |
| 51 | https://arxiv.org/abs/2503.20749 | `sources/D_llm_agent_simulation_customers.md` |
| 52 | https://dowhatmatter.com/guides/fake-door-test | `sources/D_fake_door_benchmark.md` |
| 53 | https://lennysnewsletter.com/p/what-is-good-waitlist-conversion | `sources/D_waitlist_conversion.md` |
| 54 | https://www.coffeespace.com/blog-post/validation-theater-why-startup-founders-fool-themselves-with-fake-traction | `sources/D_validation_theatre.md` |
| 55 | https://cdn.scoreapp.com/assets/book/Scorecard_Marketing_by_Daniel_Priestley.pdf | `sources/D_priestley_scorecard.md` |

**Nicht als eigener lokaler Snapshot gespeichert, aber im Text zitiert:** pmfsurvey.com (über MeasuringU), CB Insights (über Linden Innovation), Wired-Interview mit Tim Ferriss (über brainsnotbrawn.com). Diese Zitate sind als sekundär markiert.

---

## Anhang: Ein 7-Tage-Testplan für eine gescoutete Idee

| Tag | Schritt | Werkzeug | Ergebnis |
|---|---|---|---|
| 1 | 300 Bewertungen/Forumbeiträge auswerten, Jobs und Frust clustern | Agent | 3–5 Kandidaten-Jobs |
| 1 | Wettbewerber, Preise, Suchvolumen sammeln | Agent | Marktbild + TAM bottom-up |
| 2 | XYZ-Hypothese + Kill-Kriterium schreiben | Mensch + Agent | „5% von Y zahlen Z bis Datum" |
| 2 | Fake-Door-Seite + Preisanzeige bauen | Agent | Seite live |
| 3–4 | 200–300 Besucher aus einem Kanal | Agent + Budget | CTR, Opt-in |
| 5 | 20 Interessenten direkt ansprechen, Zahlungslink | Mensch | 0–3 Zahlungen |
| 6 | 5 kurze Gespräche mit Zahlern/Nicht-Zahlern | Mensch | Einwände, Auslöser |
| 7 | Auswertung gegen die Schwelle | Mensch | weiter / ändern / stoppen |

**Regel:** Wenn Tag 5 keine einzige Zahlung bringt, ist die Idee nicht bewiesen — egal wie gut die Seite aussieht. Dann wird nicht die Seite optimiert, sondern die Idee geändert.
