# Dossier C — Rohstoffe, Bergbau im All, Fertigung im All, Selbstreplikation, Dyson-Schwarm

**Frage:** Welche Flaschenhälse in Industrien und Technologien hindern die Menschheit, eine Kardaschow-Typ-II-Zivilisation (ca. 4 × 10²⁶ W, gesamte Sonnenleistung) zu werden?
**Stand:** 1. Dezember 2026 · Teil C von 6 · Alle Zahlen mit Quelle und lokaler Kopie.
**Grundgröße:** Die Sonne strahlt 3,83 × 10²⁶ W ab; 4 × 10²⁶ W ist die gerundete Größe „Typ II". Die Erde empfängt davon rund 1,7 × 10¹⁷ W – ein Anteil von 4 × 10⁻¹⁰.

---

## 1. Die Dyson-Schwarm-Rechnung: wie viel Masse, wie viel Zeit?

### 1.1 Die Zahlen von Armstrong & Sandberg

Die meistzitierte Ingenieursrechnung zum Dyson-Schwarm stammt von Stuart Armstrong und Anders Sandberg („Eternity in six hours", *Acta Astronautica* 89, 2013). Die Arbeit ist berühmt für die Feststellung, dass **sechs Stunden Sonnenenergie** (3,8 × 10²⁶ W) genügen, um eine intergalaktische Kolonisierung zu starten – das ist die Pointe des Titels und betrifft die Aussendung von Sonden, nicht den Schwarm selbst ([What are the claims/arguments made in Eternity in Six Hours?](https://www.lesswrong.com/posts/gYRsmb9dPreur626t/what-are-the-claims-arguments-made-in-eternity-in-six-hours) – lokal: sources/C_lesswrong_eternity.md).

Der eigentliche Schwarm-Bauplan steckt in Armstrongs fünf Schritten und diesen Annahmen:

| Annahme | Wert |
|---|---|
| Merkurmasse | 3,3 × 10²³ kg |
| nutzbarer Anteil (Eisen + Sauerstoff, als Hämatit gedacht) | 51,9 % → 1,7 × 10²³ kg |
| Effizienz, Masse vom Planeten ins All zu bringen (Rest geht in Bindungsbruch und Bergbau) | 1/10 |
| Wirkungsgrad der Solarkollektoren | 1/3 |
| Zeit pro „Zehn-Jahres-Schub" bis zur Positionierung | 10 Jahre |
| Startfläche des ersten Segments | 1 km² |
| Ergebnis nach 4 Schüben | Merkur zur Hälfte zerlegt, ~40 Jahre |
| danach Venus | ~1 Jahr |
| Endleistung | 3,8 × 10²⁶ W |

Quelle: [How to build a Dyson sphere in five (relatively) easy steps](https://gizmodo.com/how-to-build-a-dyson-sphere-in-five-relatively-easy-s-5902205) – lokal: sources/C_gizmodo_dyson.md

Das ist die **optimistische** Zahl: 40 Jahre für Phase 1, weil die Produktionskapazität exponentiell wächst (der erste 1-km²-Kollektor finanziert den zweiten, dieser den dritten …).

### 1.2 Nachgerechnet: reicht Merkur überhaupt für eine Hülle in 1 AE?

Hier wird die Rechnung interessant, und sie ist der wichtigste abstrakte Punkt des ganzen Dossiers: **die Machbarkeit hängt fast vollständig an der flächenbezogenen Masse (kg/m²) der Kollektoren, nicht an der Gesamtmasse.**

Eigene Rechnung mit den oben belegten Zahlen:

- Kugeloberfläche bei 1 AE: A = 4π(1,496 × 10¹¹ m)² = **2,81 × 10²³ m²**
- Merkur nutzbare Masse 1,7 × 10²³ kg, verteilt auf diese Fläche: **0,6 kg/m²**
- Sandbergs Zahl für „alle nutzbare Materie des Sonnensystems auf einer 1-AE-Kugel" lautet **42 kg/m²** ([Gizmodo](https://gizmodo.com/how-to-build-a-dyson-sphere-in-five-relatively-easy-s-5902205) – lokal: sources/C_gizmodo_dyson.md). Umgerechnet heißt das: für eine vollflächige 1-AE-Hülle mit 42 kg/m² braucht man 42 × 2,81 × 10²³ = **1,2 × 10²⁵ kg** – rund **zwei Erdmassen** nutzbares Material.
- Merkur allein deckt bei 42 kg/m² nur **1,4 %** der 1-AE-Kugel.
- Verschiebt man den Schwarm nach innen in die Merkurbahn (0,387 AE = 5,79 × 10¹⁰ m), schrumpft die Fläche auf 4π(5,79 × 10¹⁰)² = **4,21 × 10²² m²** – und Merkurs 1,7 × 10²³ kg ergeben dort **4,0 kg/m²**. Eine vollflächige Hülle in Merkurbahn ist mit Merkur-Material also gerade eben denkbar, in 1 AE nicht.

Folgerung: Typ II ist kein Massenproblem, sondern ein **Flächengewichtsproblem**. Ein Schwarm aus dünnen Folien (1 g/m²) bräuchte nur 2,8 × 10²⁰ kg – ein Sechshundertstel Merkurs. Ein Schwarm aus heutigen Glas-/Aluminium-Modulen (10–20 kg/m²) bräuchte 10²⁴ kg und damit Planeten. Zwischen „1 g/m²" und „20 kg/m²" liegt der Unterschied zwischen „ein Asteroid reicht" und „das Sonnensystem reicht nicht".

Der zweite harte Punkt: **Wärme**. Jedes Watt, das ein Kollektor aufnimmt und nicht als Nutzenergie verschwindet, muss als Wärmestrahlung wieder weg. Eine Hülle in 1 AE mit 3,8 × 10²⁶ W Abwärme müsste bei 300 K rund 2,8 × 10²³ m² Abstrahlfläche haben – also die Hülle doppelt. Deshalb ist der physikalisch sinnvolle Typ-II-Zustand kein „Schwarm aus Solarmodulen", sondern eine **Rechen-/Industriehülle, die ihre Abwärme bei einigen 100 bis 1000 K abstrahlt** (Fläche skaliert mit T⁴: bei 1000 K genügen 2,8 × 10²¹ m²).

Eine neuere, aggressive Ingenieursstudie (Roko Mijic, „Mercurial Dyson", 2025/26) rechnet das durch und kommt auf andere, aber strukturell gleiche Zahlen: 1 000 t Saatgut, **58 Verdopplungen** bis 3,3 × 10²³ kg, 6 × 10⁷ J/kg Fertigungsenergie, **10 Tage Verdopplungszeit** in der Frühphase. Entscheidend: eine rein Merkur-lokale Industrie stößt schon bei der **31.–32. Verdopplung** an eine Wand, weil Merkur nur **1,7 × 10¹⁷ W** Sonnenlicht abfängt – bei einer installierten Industriemasse von 2 × 10¹⁵ kg, also 6 × 10⁻⁹ der Planetenmasse. Ab da muss die Industrie ins All ausweichen (sonnenwärts gerichteter Kollektor, Orbitalfabriken, Radiatorfläche) ([Mercurial Dyson](https://github.com/RokoMijic/MercurialDyson/blob/main/written_report.md) – lokal: sources/C_mercurial_dyson.md).

**Widerspruch, offen benannt:** Armstrong sagt ~40 Jahre, Mijic sagt „Jahre bis wenige Jahrzehnte", beide unter Annahmen, die es heute nicht gibt (vollständige Selbstreplikation, 6 × 10⁷ J/kg, 10-Tage-Verdopplung). Beide Zahlen sind **Modellrechnungen, keine Prognosen**. Der einzige belastbare Teil ist die Größenordnung: *Jahrzehnte, nicht Jahrhunderte* – **wenn** die Selbstreplikation funktioniert.

### 1.3 Welcher Anteil des Sonnenlichts ist nützlich?

Drei Verluste hintereinander:

1. **Geometrie:** Ein Kollektor in 1 AE fängt nur das Licht, das auf seine projizierte Fläche fällt; der Rest geht vorbei. Bei 1 % Abdeckung sind das 1 % von 3,8 × 10²⁶ W.
2. **Wirkungsgrad:** Armstrong setzt 1/3 an ([Gizmodo](https://gizmodo.com/how-to-build-a-dyson-sphere-in-five-relatively-easy-s-5902205) – lokal: sources/C_gizmodo_dyson.md). Reale Weltraum-Solarzellen liegen bei 30–32 %; der Rest wird zu Wärme.
3. **Transport/Weiterverarbeitung:** Armstrong setzt nur **1/10** der aufgewendeten Energie für das eigentliche Bewegen der Masse an; 90 % gehen in Bergbau und Bindungsbruch ([ebd.](https://gizmodo.com/how-to-build-a-dyson-sphere-in-five-relatively-easy-s-5902205) – lokal: sources/C_gizmodo_dyson.md).

Praktisch nützlich sind von 4 × 10²⁶ W also zunächst ~1,2 × 10²⁶ W elektrisch – und davon wieder ein Drittel bis ein Zehntel für die eigene Reproduktion. Der Schwarm „bezahlt" sich nur, weil die Reproduktionskosten pro kg mit der Skala fallen.

---

## 2. Selbstreplizierende Fabriken: der eigentliche Flaschenhals

### 2.1 Der NASA-Entwurf von 1980 – die Referenz

Die NASA/ASEE-Sommerstudie 1980 (Conference Publication 2255, hg. Robert A. Freitas Jr. und William P. Gilbreath) ist bis heute die detaillierteste Ausarbeitung:

- **Saatgutmasse: 100 t** – begründet mit „~4 Lunar Excursion Modules", also einer damals glaubhaften Nutzlast; kleinere Systeme skalieren nichtlinear ([Kinematic Self-Replicating Machines, §3.13.2.2](http://www.molecularassembler.com/KSRM/3.13.2.2.htm) – lokal: sources/C_ksrm_seed_100t.md)
- **Verdopplungszeit: 1 Jahr**, daraus **1,7 MW** Anfangsleistung und **120 m** Anfangsdurchmesser ([ebd.](http://www.molecularassembler.com/KSRM/3.13.2.2.htm) – lokal: sources/C_ksrm_seed_100t.md)
- **Chip-Fertigung an Bord: 7 t Masse, 20 kW** – ausdrücklich in der 100-t-Saatgutmasse enthalten ([ebd.](http://www.molecularassembler.com/KSRM/3.13.2.2.htm) – lokal: sources/C_ksrm_seed_100t.md)
- **Ziel: 100 % Material-, Teile- und Energie-Schließgrad** – nicht 90 %, nicht 96 %, sondern vollständig, inklusive Mikroelektronik ([ebd.](http://www.molecularassembler.com/KSRM/3.13.2.2.htm) – lokal: sources/C_ksrm_seed_100t.md)
- Nach 10 Jahren Selbstreplikation (1000-fache Vergrößerung): eine **2-GW-Anlage** ([ebd.](http://www.molecularassembler.com/KSRM/3.13.2.2.htm) – lokal: sources/C_ksrm_seed_100t.md)

### 2.2 Was der Schließgrad wirklich bedeutet – und warum Chips der Bruch sind

Freitas/Merkle definieren drei Schließgrade: Materie, Energie, Information. Für Makro-Replikatoren gilt:

- Frühere Bootstrapping-Studien erreichten **90–96 % Materialschließgrad**; die fehlenden 4–10 % heißen „**Vitamin Parts**" ([KSRM §5.6](http://www.molecularassembler.com/KSRM/5.6.htm) – lokal: sources/C_ksrm_closure.md)
- Typische Vitamin-Teile: **Mikroelektronik, Kugellager, Präzisionsinstrumente** ([ebd.](http://www.molecularassembler.com/KSRM/5.6.htm) – lokal: sources/C_ksrm_closure.md)
- Das Killer-Verhältnis: eine Mikrochip-Fertigungsanlage wiegt einige Tonnen und produziert einige Unzen Chips – **Replikator-zu-Produkt-Masse ≈ 35 000 : 1**. Für die Selbstreplikation ist das der schlechteste Wert im ganzen System ([ebd.](http://www.molecularassembler.com/KSRM/5.6.htm) – lokal: sources/C_ksrm_closure.md)
- Und selbst dann: dieselbe Anlage braucht **~24 Tage**, um ihre eigene Masse an Chips zu produzieren ([ebd.](http://www.molecularassembler.com/KSRM/5.6.htm) – lokal: sources/C_ksrm_closure.md)
- Der NASA-Entwurf räumt ein, dass die Chips „als Vitamine von der Erde geschickt" werden könnten, falls die Fertigung scheitert ([Wikipedia: Self-replicating machine](https://en.wikipedia.org/wiki/Self-replicating_machine) – lokal: sources/C_wiki_self_replicating.md)

Das ist der Kern: **Ein Schließgrad von 96 % klingt nach fast fertig, ist aber der Unterschied zwischen „Fabrik" und „autarker Zivilisation".** 4 % Vitamin-Teile pro Generation, über 58 Verdopplungen, heißt: die Kette reißt nach wenigen Generationen, wenn kein Nachschub kommt.

### 2.3 Auxons: der terrestrische Gegenentwurf

Lackner & Wendt (1995) schlugen „Auxons" vor – 10–30 cm große Roboter, die auf einem elektrifizierten Keramikschienennetz (1 m × 1 m Raster, mit 8 m langen linearen Brennöfen) über eine Wüste kriechen, Dreck schürfen, bei 2300 °C carbothermisch in die zehn häufigsten Elemente zerlegen und daraus Solarzellen und mehr Auxons bauen. **Verdopplung alle 3–6 Monate**, ein Roboter pro 10 m², Lebensdauer einige Wachstumszyklen ([KSRM §3.15](http://www.molecularassembler.com/KSRM/3.15.htm) – lokal: sources/C_ksrm_auxons.md).

Zwei ehrliche Einschränkungen aus derselben Quelle: es gibt **keinen Versuch vollständiger Materialschließung**, und der carbothermische Weg bei 1800–2300 °C hat ein Wasserstoff-Leckproblem („potential for leakage at 1800 °C is very high") plus Explosionsgefahr in sauerstoffhaltiger Atmosphäre ([ebd.](http://www.molecularassembler.com/KSRM/3.15.htm) – lokal: sources/C_ksrm_auxons.md). Andere Studien bevorzugen HF-Säure-Laugung bei niedrigeren Temperaturen ([ebd.](http://www.molecularassembler.com/KSRM/3.15.htm) – lokal: sources/C_ksrm_auxons.md).

**Status 2026:** Es gibt kein System, das sich selbst repliziert. Der beste reale Kandidat, RepRap, erreicht nach Freitas/Merkle „fast 100 %" Teile-Schließgrad – aber nur als *Kollektion* von etwa einem Dutzend verschiedener Maschinen **mit Menschen, die schneiden, planen und montieren** ([Wikipedia: Self-replicating machine](https://en.wikipedia.org/wiki/Self-replicating_machine) – lokal: sources/C_wiki_self_replicating.md). Der Unterschied zwischen „Werkzeugmaschinen können sich nachbauen" und „eine Fabrik baut sich ohne Menschen nach" ist der gesamte Flaschenhals.

### 2.4 Was im All zusätzlich fehlt

- **Vakuum** ist im All ein Vorteil für Elektronenstrahl-Lithografie und ein Albtraum für Kühlung: Wärme muss gestrahlt, nicht geleitet werden. Deshalb sind Radiatorflächen in allen Dyson-Rechnungen ~35 % der Koloniefläche ([Mercurial Dyson](https://github.com/RokoMijic/MercurialDyson/blob/main/written_report.md) – lokal: sources/C_mercurial_dyson.md).
- **Mikrochip-Fertigung** braucht Reinraum, ultrareines Wasser, hunderte Prozessgase und eine Lieferkette aus tausenden Firmen. Im NASA-Entwurf ist sie deshalb der teuerste Brocken der 100-t-Saat (7 t, 20 kW) ([KSRM §3.13.2.2](http://www.molecularassembler.com/KSRM/3.13.2.2.htm) – lokal: sources/C_ksrm_seed_100t.md).
- **Ersatzteile** sind der stille Killer: Der NASA-Entwurf rechnet mit einem Instandhaltungsbedarf von ~7 % und einem Rüst-Overhead von 1,4× ([Mercurial Dyson](https://github.com/RokoMijic/MercurialDyson/blob/main/written_report.md) – lokal: sources/C_mercurial_dyson.md). Jedes Teil, das nicht nachbaubar ist, wird zum Vitamin-Teil.
- **Metrologie/Qualitätssicherung**: 93 % Ausbeute wird in der Mijic-Studie angenommen – d. h. 7 % Ausschuss, der zurückgeführt werden muss ([ebd.](https://github.com/RokoMijic/MercurialDyson/blob/main/written_report.md) – lokal: sources/C_mercurial_dyson.md).

---

## 3. Asteroidenbergbau: der Stand 2025/2026

### 3.1 Wie viel Masse hat die Menschheit aus dem All geholt?

Antwort: **rund 382 kg.** Aufgeschlüsselt:

| Mission | Masse | Quelle |
|---|---|---|
| Apollo 11–17 (6 Landungen, 1969–72) | **382 kg** (842 lb), 2 196 Proben | [Lunar Rocks and Soils from Apollo Missions (NASA JSC)](https://curator.jsc.nasa.gov/lunar/) – lokal: sources/C_apollo_382kg.md |
| Hayabusa (Itokawa, 2010) | < 1 g (Partikel) | [JAXA-Pressemitteilung 2010](https://www.jaxa.jp/press/2010/11/20101116_hayabusa_e.html) |
| Hayabusa2 (Ryugu, 2020) | **5,4 g** | [ISAS: 約5.4グラム](https://www.isas.jaxa.jp/topics/002526.html) – lokal: sources/C_hayabusa2_54g.md |
| OSIRIS-REx (Bennu, 2023) | **121,6 g** | [NASA Announces OSIRIS-REx Bulk Sample Mass](https://science.nasa.gov/blogs/osiris-rex/2024/02/15/nasa-announces-osiris-rex-bulk-sample-mass) – lokal: sources/C_osirisrex_mass.md |

Das heißt: **99,97 % der aus dem All zurückgeholten Materie ist Mondgestein aus den 1970ern, 0,03 % (127 g) ist Asteroidenmaterial.** Zum Vergleich: Ein einziger 100-t-Saatgut-Container für eine Mondfabrik ist das 260-Fache der gesamten Apollo-Ausbeute.

Preislich: OSIRIS-REx hat 121 g für **1,2 Mrd. USD** geholt ([The Space Review: The new wave of asteroid mining ventures](http://thespacereview.com/article/4955/1) – lokal: sources/C_spacereview_asteroid_mining.md) – rund 10 Mio. USD pro Gramm. Das ist der Ist-Zustand von „Bergbau im All".

### 3.2 Die Pleitewelle 2018/19

- **Planetary Resources** (2012 gegründet, Chris Lewicki, Peter Diamandis, Eric Anderson): **50 Mio. USD** eingesammelt, davon 21 Mio. von Eric Schmidt und James Cameron; 2018 an **ConsenSys** (Blockchain-Firma) verkauft ([How the asteroid-mining bubble burst](https://www.technologyreview.com/2019/06/26/134510/asteroid-mining-bubble-burst-history) – lokal: sources/C_techreview_asteroid_bubble.md)
- **Deep Space Industries**: nur **3,5 Mio. USD**, 2019 an **Bradford Space** verkauft ([ebd.](https://www.technologyreview.com/2019/06/26/134510/asteroid-mining-bubble-burst-history) – lokal: sources/C_techreview_asteroid_bubble.md)
- Die Begründung der Beteiligten ist lehrreich: „unsere Planung war jahrzehntelang, ein VC-Fonds lebt zehn Jahre" ([ebd.](https://www.technologyreview.com/2019/06/26/134510/asteroid-mining-bubble-burst-history) – lokal: sources/C_techreview_asteroid_bubble.md) – und das Henne-Ei-Problem: Asteroidenerz müsste im All verarbeitet werden, wofür es keine Infrastruktur gibt ([ebd.](https://www.technologyreview.com/2019/06/26/134510/asteroid-mining-bubble-burst-history) – lokal: sources/C_techreview_asteroid_bubble.md)

### 3.3 AstroForge: der aktuelle Versuch

- **Brokkr-1** (April 2023, 6U-CubeSat): sollte Asteroidensimulat im Orbit verdampfen und trennen. Die Raffinerie-Nutzlast konnte **nie aktiviert** werden (Uplink klappte nicht); letzter Kontakt 16. Mai 2024 ([AstroForge Explained](https://www.orbitalintel.org/technology/astroforge-explained) – lokal: sources/C_astroforge_2026_status.md)
- **Odin** (26. Feb. 2025, 100 kg, ~3,5 Mio. USD, in <10 Monaten gebaut): sollte am ~100 m großen, metallverdächtigen NEA **2022 OB5** vorbeifliegen. Kontakt nach 36 Stunden verloren – Sonnensegel-Entfaltung und/oder Taumeln; Mission am 6. März 2025 für beendet erklärt ([Odin't: A Complete Debrief](https://www.astroforge.com/updates-collection/odint-mission-debrief) – lokal: sources/C_astroforge_odin.md; [OrbitalIntel](https://www.orbitalintel.org/technology/astroforge-explained) – lokal: sources/C_astroforge_2026_status.md)
- **Vestri / DeepSpace-2** (200 kg, ~10 Mio. USD, 60 kg Xenon, 2 kW Solar, Safran-Hall-Triebwerke): **noch nicht gestartet**. Start als Rideshare auf Intuitive Machines' IM-3, Ziel Q4 2026; danach 3–9 Monate elektrischer Spiralflug zu einem von ~28 Kandidaten ([ebd.](https://www.orbitalintel.org/technology/astroforge-explained) – lokal: sources/C_astroforge_2026_status.md)
- Gesamtfinanzierung: **55 Mio. USD** (13 Mio. Seed 2022 + 40 Mio. Series A 2024). **Umsatz aus Bergbau: null.** ([ebd.](https://www.orbitalintel.org/technology/astroforge-explained) – lokal: sources/C_astroforge_2026_status.md)
- Neue Konkurrenz: **Karman+** (20 Mio. Seed, erste Mission 2027, Ziel „Kilogramm-Maßstab" statt Gramm) ([The Space Review](http://thespacereview.com/article/4955/1) – lokal: sources/C_spacereview_asteroid_mining.md)

**Kernaussage:** Nach 14 Jahren und ~110 Mio. USD privater Finanzierung sind **null Gramm Asteroidenmetall** auf der Erde angekommen. Die einzige Materie, die je von einem Asteroiden zurückkam, kam aus staatlichen Wissenschaftsmissionen und wog 127 g.

---

## 4. ISRU: Sauerstoff aus Regolith, Mondbasis, Sonnenzellen aus Staub

### 4.1 MOXIE auf dem Mars – die einzige echte ISRU-Demonstration

- 16 Läufe zwischen 2021 und August 2023, **insgesamt 122 g Sauerstoff** ([How NASA's MOXIE made oxygen on Mars](https://scienceblog.com/d-for-the-first-time-in-history-oxygen-was-produced-on-the-surface-of-another-planet-not-by-astronauts-but-by-a-toaster-sized-nasa-device-aboard-the-perseverance-rover-running-quietly-betwe) – lokal: sources/C_moxie_122g.md)
- **Spitzenrate 12 g/h** bei ≥98 % Reinheit – doppelt so viel wie gefordert; im Nov. 2022 10,56 g/h ([ebd.](https://scienceblog.com/d-for-the-first-time-in-history-oxygen-was-produced-on-the-surface-of-another-planet-not-by-astronauts-but-by-a-toaster-sized-nasa-device-aboard-the-perseverance-rover-running-quietly-betwe) – lokal: sources/C_moxie_122g.md)
- Verfahren: Festoxid-Elektrolyse bei ~800 °C, CO₂ → O₂ + CO ([ebd.](https://scienceblog.com/d-for-the-first-time-in-history-oxygen-was-produced-on-the-surface-of-another-planet-not-by-astronauts-but-by-a-toaster-sized-nasa-device-aboard-the-perseverance-rover-running-quietly-betwe) – lokal: sources/C_moxie_122g.md)
- Maßstab: Für den Aufstieg von 4 Astronauten braucht man **25 t Sauerstoff** (plus 7 t Treibstoff); eine Crew verbraucht pro Jahr ~1 t zum Atmen ([ebd.](https://scienceblog.com/d-for-the-first-time-in-history-oxygen-was-produced-on-the-surface-of-another-planet-not-by-astronauts-but-by-a-toaster-sized-nasa-device-aboard-the-perseverance-rover-running-quietly-betwe) – lokal: sources/C_moxie_122g.md)

Bei 12 g/h bräuchte man **2,1 Millionen Gerätestunden** für 25 t – oder rund 240 Geräte, die ein Jahr durchlaufen. Das ist die Größenordnung des Problems: ISRU funktioniert chemisch, aber die Durchsatzrate ist um Größenordnungen zu klein.

### 4.2 Blue Alchemist: Sonnenzellen aus Mondstaub

- Blue Origin arbeitet seit 2021 daran, aus Regolith-Simulant **Solarzellen, Übertragungskabel, Metall und Sauerstoff** zu machen ([Blue Alchemist Technology Powers Our Lunar Future](https://www.blueorigin.com/news/blue-alchemist-powers-our-lunar-future); [From moon dust to moon colonies (AIAA)](https://aerospaceamerica.aiaa.org/departments/from-moon-dust-to-moon-colonies/) – lokal: sources/C_aiaa_moondust.md)
- Verfahren: **Molten Regolith Electrolysis (MRE)**, Regolith auf **1600 °C**, Strom trennt Metall-/Silizium-Ionen von Sauerstoff-Ionen; Sauerstoff blubbert ab ([AIAA](https://aerospaceamerica.aiaa.org/departments/from-moon-dust-to-moon-colonies/) – lokal: sources/C_aiaa_moondust.md)
- Schlüsselzahl: **45 % der Regolithmasse ist Sauerstoff** – in Mare- wie in Hochlandregionen ([ebd.](https://aerospaceamerica.aiaa.org/departments/from-moon-dust-to-moon-colonies/) – lokal: sources/C_aiaa_moondust.md)
- Team: 70 Personen, 5 500 m² Labor in Los Angeles; im September 2025 meldete Blue Origin einen „major milestone", ohne ihn mit Zahlen zu belegen ([Blue Alchemist Hits Major Milestone](https://www.blueorigin.com/news/blue-alchemist-hits-major-milestone-toward-permanent-sustainable-lunar-infrastructure))
- **Ehrliche Einordnung:** Das ist Labor-/TRL-5-Arbeit. Kein Gramm Sauerstoff, kein Watt Solarleistung wurde auf dem Mond erzeugt.

### 4.3 Artemis-Stand 2026 – der Realitätscheck

- **Artemis II** hat stattgefunden: bemannte Mondumrundung, ~9 Tage in Orion; die BBC berichtet im Oktober 2026 im Rückblick darauf ([What is Nasa's Artemis III mission? – BBC, 27.10.2026](https://www.bbc.com/news/articles/cr5j40ezgz4o) – lokal: sources/C_bbc_artemis3.md)
- **Artemis III wurde im Februar 2026 umgeplant und landet NICHT auf dem Mond.** Vier Astronauten fliegen in den LEO, docken an Blue Origins Blue Moon und an SpaceX' Starship-Prototyp; drei Raketenstarts, drei Raumschiffe, zwei Dockings, 14 Tage. Start: **Sommer 2027** ([What is Nasa's Artemis III mission? – BBC, 27.10.2026](https://www.bbc.com/news/articles/cr5j40ezgz4o) – lokal: sources/C_bbc_artemis3.md)
- Grund: **Der Starship-Lander ist nicht fertig, und die Orbitbetankung wurde nie demonstriert.** Ein GAO-Bericht von März 2026 bescheinigte SpaceX „limited progress"; erste Betankungsdemo frühestens Ende 2026 ([ebd.](https://www.bbc.com/news/articles/cr5j40ezgz4o) – lokal: sources/C_bbc_artemis3.md)
- Erste bemannte Landung: **Artemis IV, derzeit 2028** ([ebd.](https://www.bbc.com/news/articles/cr5j40ezgz4o) – lokal: sources/C_bbc_artemis3.md)

Wer 2026 eine Mondbasis für 2030 plant, plant gegen diesen Zeitplan. Und eine Mondbasis ist noch keine Industrie: Selbst die optimistischsten ISRU-Pläne reden von Kilogramm pro Tag, nicht von 100 t Saatgut pro Jahr.

---

## 5. Engpass-Rohstoffe auf der Erde

### 5.1 Die Konzentrationszahlen (2024, USGS/IEA)

Chinas Anteil an der Weltproduktion 2024 ([China – USGS National Minerals Information Center](https://www.usgs.gov/centers/national-minerals-information-center/china) – lokal: sources/C_usgs_china_99_gallium.md):

| Rohstoff | Chinas Anteil |
|---|---|
| Primär-Gallium | **99 %** |
| Raffiniertes Indium | **70 %** |
| Geförderte Seltene Erden | **71 %** |
| Raffiniertes Tellur | 76 % |
| Raffiniertes Bismut | 86 % |
| Siliziummetall | 87 % |
| Magnesium | 88 % |
| Raffiniertes Kupfer | 45 % |
| Gefördertes Kupfer | 8 % |

Auf der Verarbeitungsstufe ist die Konzentration noch extremer: **China hält 2024 91 % der weltweiten Raffination von Magnet-Seltenerden und 94 % der Sintermagnetherstellung**, bei nur 60 % der Förderung ([Rare Earth Elements – IEA Executive Summary](https://www.iea.org/reports/rare-earth-elements/executive-summary) – lokal: sources/C_iea_rare_earth_summary.md). Für 20 energie-relevante Mineralien ist China der dominante Raffineur bei **19 von 20**, mit einem Durchschnittsanteil von ~70 % ([Global Critical Minerals Outlook 2025 – Executive Summary](https://www.iea.org/reports/global-critical-minerals-outlook-2025/executive-summary) – lokal: sources/C_iea_critical_minerals_2025.md).

Der Trend läuft falsch: Der Durchschnittsanteil der **Top-3-Raffinerien** stieg von ~82 % (2020) auf **86 % (2024)**, und bis 2035 sinkt er prognostiziert nur auf 82 % – also zurück auf das Niveau von 2020 ([ebd.](https://www.iea.org/reports/global-critical-minerals-outlook-2025/executive-summary) – lokal: sources/C_iea_critical_minerals_2025.md). Rund **90 % des Angebotswachstums** kam vom jeweils größten Lieferanten allein ([ebd.](https://www.iea.org/reports/global-critical-minerals-outlook-2025/executive-summary) – lokal: sources/C_iea_critical_minerals_2025.md).

### 5.2 Die Exportkontrollen

- **August 2023:** China setzt Gallium und Germanium auf die Liste dual-use-kontrollierter Güter ([European Ga, Ge prices surge (Argus, 28.07.2025)](https://www.argusmedia.com/en/news-and-insights/latest-market-news/2714854-european-ga-ge-prices-surge-on-supply-squeeze) – lokal: sources/C_argus_gallium_prices.md)
- **Dezember 2024:** **Ausfuhrverbot** für Gallium, Germanium, Antimon und Superhard-Materialien in die **USA** ([China – USGS](https://www.usgs.gov/centers/national-minerals-information-center/china) – lokal: sources/C_usgs_china_99_gallium.md; [IEA](https://www.iea.org/reports/global-critical-minerals-outlook-2025/executive-summary) – lokal: sources/C_iea_critical_minerals_2025.md)
- **Frühjahr 2025:** Nachschlag für Wolfram, Tellur, Bismut, **Indium**, Molybdän und sieben schwere Seltene Erden ([IEA](https://www.iea.org/reports/global-critical-minerals-outlook-2025/executive-summary) – lokal: sources/C_iea_critical_minerals_2025.md)
- **Status heute:** Mehr als die Hälfte der energie-relevanten Mineralien unterliegt irgendeiner Form von Exportkontrolle; die Kontrollen decken inzwischen auch **Verarbeitungstechnologie** ab, nicht nur Material ([ebd.](https://www.iea.org/reports/global-critical-minerals-outlook-2025/executive-summary) – lokal: sources/C_iea_critical_minerals_2025.md)

### 5.3 Was das kostet

- **Gallium** (99,99 %): 850–900 USD/kg cif Europa am 24.07.2025, **+21,5 % seit Anfang Juni, +52 % seit Jahresbeginn** ([Argus](https://www.argusmedia.com/en/news-and-insights/latest-market-news/2714854-european-ga-ge-prices-surge-on-supply-squeeze) – lokal: sources/C_argus_gallium_prices.md)
- **Germanium**: 4 100–4 400 USD/kg, **+~33 % seit Anfang Juni** ([ebd.](https://www.argusmedia.com/en/news-and-insights/latest-market-news/2714854-european-ga-ge-prices-surge-on-supply-squeeze) – lokal: sources/C_argus_gallium_prices.md)
- **Mengen**: China exportierte H1 2025 nur **17 748 kg Gallium** (−9,2 % ggü. H1 2024) und **5 058 kg Germanium**; im Mai 2025 **0 kg** Gallium, erstmals seit Sept. 2023. Genehmigungen dauern >3 Monate ([ebd.](https://www.argusmedia.com/en/news-and-insights/latest-market-news/2714854-european-ga-ge-prices-surge-on-supply-squeeze) – lokal: sources/C_argus_gallium_prices.md)
- Ein Händler konnte eine Anfrage über **<100 kg Germanium** nicht aus dem europäischen Markt bedienen; andere verkaufen 2–5-kg-Portionen ([ebd.](https://www.argusmedia.com/en/news-and-insights/latest-market-news/2714854-european-ga-ge-prices-surge-on-supply-squeeze) – lokal: sources/C_argus_gallium_prices.md)

### 5.4 Kupfer: der stille Großengpass

Die IEA rechnet für 2035 mit einem **Angebotsdefizit von 30 % bei Kupfer** (Bergbauprojekte vs. Bedarf) – begründet mit sinkenden Erzgehalten, steigenden Kapitalkosten, wenigen neuen Entdeckungen und langen Vorlaufzeiten ([Global Critical Minerals Outlook 2025 – Overview](https://www.iea.org/reports/global-critical-minerals-outlook-2025/overview-of-outlook-for-key-minerals) – lokal: sources/C_iea_overview_minerals.md). Zum Vergleich Lithium: 40 % Defizit, aber mit viel besseren Projektaussichten ([ebd.](https://www.iea.org/reports/global-critical-minerals-outlook-2025/overview-of-outlook-for-key-minerals) – lokal: sources/C_iea_overview_minerals.md).

Kupfer ist der relevanteste Engpass für eine Typ-II-Zivilisation, weil **jedes elektrische System** – Generatoren, Kabel, Motoren, Massentreiber – Kupfer braucht und Kupfer nicht durch Seltene Erden substituierbar ist. 2024 waren bereits **7 % der Weltkupferversorgung** durch Fluten oder Dürren störungsgefährdet ([IEA Executive Summary](https://www.iea.org/reports/global-critical-minerals-outlook-2025/executive-summary) – lokal: sources/C_iea_critical_minerals_2025.md).

### 5.5 Helium-3: die Mär

- Lunare Konzentrationen: **einige ppb bis ~20–25 ppb**; für **1 kg He-3** müssen **hunderttausende Tonnen Regolith** bewegt werden ([What is Helium-3 and could we get it from the moon? – BBC](https://www.bbc.com/news/articles/ce8jmg2e4kro) – lokal: sources/C_bbc_helium3.md)
- Preis: **~2 000 USD pro Liter Gas** ([ebd.](https://www.bbc.com/news/articles/ce8jmg2e4kro) – lokal: sources/C_bbc_helium3.md)
- Konkretes Geschäft: ein finnisches Quantencomputing-Unternehmen hat mit **Interlune** einen **300-Mio.-USD-Vertrag** über **10 000 Liter/Jahr 2028–2037** geschlossen; Interlune nennt für eine Region **12 ppb** ([ebd.](https://www.bbc.com/news/articles/ce8jmg2e4kro) – lokal: sources/C_bbc_helium3.md)

He-3 ist also ein **Nischenprodukt mit funktionierendem Geschäftsmodell** – aber als Fusionsbrennstoff für eine Typ-II-Zivilisation ist es irrelevant: die Mengen im Regolith (Größenordnung 10⁶–10⁷ kg in der gesamten Kruste) reichen für Jahrhunderte terrestrischen Bedarf, nicht für 10²⁶ W.

### 5.6 Was das für Typ II bedeutet

Eine Typ-II-Zivilisation braucht **millionenfach** mehr Metall als die heutige Weltwirtschaft. Die irdischen Engpässe sind kein Mengenproblem der Erdkruste (Kupfer ist nicht knapp, es ist nur langsam zu erschließen), sondern ein **Durchsatz- und Konzentrationsproblem**: 30 % Defizit in 9 Jahren, 91 % Raffination in einem Land, 3+ Monate Genehmigungszeit für 100 kg Germanium. Genau diese Größen sind es, die einen Aufbau in Jahrzehnten unmöglich machen, wenn er auf irdischen Lieferketten ruht.

---

## 6. Fertigung im All heute: die Größenordnung

Die ehrliche Antwort lautet: **Kilogramm pro Flug, nicht Tonnen pro Tag.**

- **Varda Space Industries** (Los Angeles): „Mini-Fabriken" in wiedereintretenden Kapseln, produzieren Pharmazeutika in Mikrogravitation. W-1 (2024) brachte Ritonavir-Proben zurück; die Kapsel kann **max. 40–50 kg Fertigprodukt** tragen, die Demo blieb weit darunter ([Material processed in orbit return to Earth in Varda capsule – The Register](https://www.theregister.com/offbeat/2024/02/23/material-processed-in-orbit-return-to-earth-in-varda-capsule/400979) – lokal: sources/C_register_varda_w1.md)
- Stand Oktober 2026: **zwei** Fahrzeuge im Orbit (W-8, W-9, Start 1.10.2026), ein drittes folgt, **sieben weitere 2027**; 251 Mio. USD Series D, 286 Mitarbeiter ([2 spacecraft in orbit and 8 more coming soon – Space.com](https://www.space.com/space-exploration/launches-spacecraft/2-spacecraft-in-orbit-and-8-more-coming-soon-varda-has-big-plans-for-in-space-manufacturing) – lokal: sources/C_varda_spacecom.md)
- **3D-Druck auf der ISS** (Redwire/Made In Space AMF): im ersten Betriebsjahr **39 Drucke** für Kunden – Bauteile, keine Tonnen ([Additive Manufacturing Facility Celebrates One Year](https://rdw.com/newsroom/additive-manufacturing-facility-celebrates-one-year-anniversary-operating-aboard-international-space-station) – lokal: sources/C_redwire_amf.md)
- **Transportkosten** als Maßstab: Falcon 9 **3 140 USD/kg** in den LEO (Listenpreis 2024), Falcon Heavy 1 670 USD/kg, Space Shuttle 79 100 USD/kg ([Launch cost per kg – Flight Atlas](https://www.flightatlas.org/launch-cost-per-kg) – lokal: sources/C_launch_cost.md)

Rechnung: Die gesamte Varda-Kapazität von 10 Flügen/Jahr × 50 kg = **500 kg/Jahr** orbitaler Produktion. Für 100 t Saatgut braucht man 200 Jahre dieser Rate. Für 1,7 × 10²³ kg Merkur braucht man 3 × 10²⁰ Jahre. Der Sprung ist nicht Faktor 10, sondern Faktor 10¹⁸ – und er kann nur über Selbstreplikation im All geschehen, nicht über Transport von der Erde.

---

## Flaschenhälse

Bewertung: **Stärke 1** = kosmetisch, **5** = blockiert Typ II vollständig, bis es gelöst ist.

### F1 — Selbstreplikation fehlt (Stärke 5)

**Warum:** Jede Dyson-Rechnung – Armstrongs 40 Jahre, Mijics 58 Verdopplungen – setzt voraus, dass eine Fabrik sich selbst ohne Menschen nachbaut. Das existiert nicht, in keiner Form, nirgends. Ohne sie ist die Verdopplungszeit nicht 10 Tage, sondern unendlich (man muss jedes Teil von der Erde schicken).
**Harte Zahl:** Replikator-zu-Produkt-Masse für Mikrochip-Fertigung **35 000 : 1**; bisher erreichter Materialschließgrad in Bootstrapping-Studien **90–96 %**, nicht 100 % ([KSRM §5.6](http://www.molecularassembler.com/KSRM/5.6.htm) – lokal: sources/C_ksrm_closure.md).
**Was hilft:** Automatisierte Chipfertigung im Vakuum (Elektronenstrahl-Lithografie ohne Reinraum), additive Fertigung mit Metallen und Keramik, „Vitamin-Teile"-Design, das ohne Mikroelektronik auskommt (mechanische Steuerung, Hydraulik), oder radikaler: molekulare Fertigung.

### F2 — Der Schließgrad reißt über Generationen (Stärke 4)

**Warum:** 96 % klingt nach fast fertig. Über 58 Verdopplungen heißt es: 4 % pro Generation fehlen, und die Fehlmenge wächst exponentiell mit. Nach 20 Generationen fehlt das 10⁶-Fache des Startdefizits.
**Harte Zahl:** 4–10 % „Vitamin Parts", typischerweise Mikroelektronik, Kugellager, Präzisionsinstrumente ([KSRM §5.6](http://www.molecularassembler.com/KSRM/5.6.htm) – lokal: sources/C_ksrm_closure.md); NASA-Entwurf musste die Chipfabrik mit **7 t und 20 kW** in die 100-t-Saat packen, um 100 % zu erreichen ([KSRM §3.13.2.2](http://www.molecularassembler.com/KSRM/3.13.2.2.htm) – lokal: sources/C_ksrm_seed_100t.md).
**Was hilft:** Bewusste Reduktion der Teilevielfalt (Lackner-Wendts „nur 10 Elemente"-Ansatz), Verzicht auf Halbleiter wo möglich, oder eine „Vitamin"-Lieferkette, die nur alle paar Generationen fliegt.

### F3 — Flächengewicht der Kollektoren und Abwärme (Stärke 4)

**Warum:** Die Machbarkeit eines Schwarms hängt fast linear am kg/m² – und die Abwärme verdoppelt bis verdreifacht die benötigte Fläche noch. Bei 42 kg/m² braucht eine 1-AE-Hülle zwei Erdmassen; bei 1 g/m² reicht ein Sechshundertstel Merkurs. Heutige Module liegen bei 10–20 kg/m².
**Harte Zahl:** Merkur deckt bei 42 kg/m² nur **1,4 %** der 1-AE-Kugel (eigene Rechnung aus 1,7 × 10²³ kg und 2,81 × 10²³ m²); in Merkurbahn wären es **4,0 kg/m²** für 100 % (eigene Rechnung). Eine Hülle, die 3,8 × 10²⁶ W aufnimmt und 1/3 nutzt, muss 2,5 × 10²⁶ W loswerden; Strahlungsfläche skaliert mit T⁻⁴ – bei 300 K braucht man dafür ~2,8 × 10²³ m² (die Kugel noch einmal), bei 1000 K nur ~2,8 × 10²¹ m². In der Mijic-Studie sind Radiatoren **~35 %** der Koloniefläche, und die Wärmeabfuhr wird ab der 31. Verdopplung bestimmend ([Mercurial Dyson](https://github.com/RokoMijic/MercurialDyson/blob/main/written_report.md) – lokal: sources/C_mercurial_dyson.md).
**Was hilft:** Dünnfilm-Solarzellen auf Folie (CIGS/Perowskit, wenige g/m²), freitragende Leichtbaustrukturen, **Spiegel + kompakte thermische Empfänger statt flächiger Photovoltaik**, und Industrie bei 1500–2000 K statt bei 300 K, damit die Abwärme auf kleiner Fläche weggeht.

### F4 — Bergbau im All ist nicht über die Demo hinaus (Stärke 4)

**Warum:** 14 Jahre, ~110 Mio. USD, zwei Firmenpleiten, drei AstroForge-Raumschiffe, davon zwei verloren – und null Gramm Metall. Was fehlt, ist nicht die Idee, sondern die Infrastruktur: Erz muss im All verarbeitet werden, weil der Rücktransport zur Erde unsinnig ist.
**Harte Zahl:** Von **382 kg** zurückgebrachter Materie sind **127 g** (0,03 %) Asteroidenmaterial; OSIRIS-REx kostete **1,2 Mrd. USD für 121,6 g** ([NASA](https://science.nasa.gov/blogs/osiris-rex/2024/02/15/nasa-announces-osiris-rex-bulk-sample-mass) – lokal: sources/C_osirisrex_mass.md; [Space Review](http://thespacereview.com/article/4955/1) – lokal: sources/C_spacereview_asteroid_mining.md).
**Was hilft:** In-Space-Raffination statt Rücktransport (AstroForge' Brokkr-Payload-Ansatz), öffentliche Abnahme-Garantien, und vor allem ein Ziel, das *im All* Wert hat (Treibstoff, Baumaterial) statt Platin auf der Erde.

### F5 — ISRU-Durchsatz ist um Größenordnungen zu klein (Stärke 3)

**Warum:** Die Chemie funktioniert (MOXIE: 98 % O₂), aber die Rate nicht. 12 g/h sind ein Laborwert; eine Mondbasis braucht kg/h bis t/Tag.
**Harte Zahl:** MOXIE **12 g/h Spitze, 122 g gesamt** über 16 Läufe; für den Aufstieg von 4 Astronauten wären **25 t** nötig ([MOXIE](https://scienceblog.com/d-for-the-first-time-in-history-oxygen-was-produced-on-the-surface-of-another-planet-not-by-astronauts-but-by-a-toaster-sized-nasa-device-aboard-the-perseverance-rover-running-quietly-betwe) – lokal: sources/C_moxie_122g.md). Blue Alchemist schmilzt Regolith bei 1600 °C und weiß, dass **45 % der Masse Sauerstoff** sind – aber es gibt keinen Mondtest ([AIAA](https://aerospaceamerica.aiaa.org/departments/from-moon-dust-to-moon-colonies/) – lokal: sources/C_aiaa_moondust.md).
**Was hilft:** Skalierung der MRE-Reaktoren, solarthermische Öfen statt Elektrolyse, und ein Mondprogramm, das nicht alle zwei Jahre umgeplant wird (Artemis III verlor 2026 die Landung: [BBC](https://www.bbc.com/news/articles/cr5j40ezgz4o) – lokal: sources/C_bbc_artemis3.md).

### F6 — Lieferketten-Konzentration bei irdischen Engpassmetallen (Stärke 3)

**Warum:** Eine Typ-II-Zivilisation braucht die irdische Industrie als Startrampe. Wenn 91 % der Seltenerd-Raffination, 99 % des Galliums und 70 % des Indiums in einem Land liegen, ist jeder Aufbau in Jahrzehnten geopolitischen Würgegriffen ausgesetzt – und die Exportkontrollen betreffen seit 2025 auch die *Verarbeitungstechnologie*.
**Harte Zahl:** China: **99 % Gallium**, **70 % Indium**, **91 % Raffination Magnet-Seltenerden**, **94 % Sintermagnete** ([USGS](https://www.usgs.gov/centers/national-minerals-information-center/china) – lokal: sources/C_usgs_china_99_gallium.md; [IEA](https://www.iea.org/reports/rare-earth-elements/executive-summary) – lokal: sources/C_iea_rare_earth_summary.md). Gallium +52 % Preis in sieben Monaten ([Argus](https://www.argusmedia.com/en/news-and-insights/latest-market-news/2714854-european-ga-ge-prices-surge-on-supply-squeeze) – lokal: sources/C_argus_gallium_prices.md).
**Was hilft:** Außerirdische Förderung ist hier *keine* Antwort (zu langsam, zu teuer), sondern Recycling (bis −35 % Primärbedarf bei Seltenen Erden bis 2050), Substitution und Raffineriekapazität außerhalb Chinas – die laut IEA aber nur **25 %** des Bedarfs 2035 deckt ([IEA](https://www.iea.org/reports/rare-earth-elements/executive-summary) – lokal: sources/C_iea_rare_earth_summary.md).

### F7 — Kupfer und die Energiewende-Kollision (Stärke 3)

**Warum:** Der Aufbau einer Typ-II-Industrie konkurriert mit der Energiewende um dasselbe Metall. Kupfer ist nicht substituierbar und nicht schnell zu erschließen (10–20 Jahre Vorlauf).
**Harte Zahl:** IEA: **30 % Angebotsdefizit bei Kupfer 2035**; 7 % der Weltversorgung schon 2024 klimastörungsgefährdet ([IEA Overview](https://www.iea.org/reports/global-critical-minerals-outlook-2025/overview-of-outlook-for-key-minerals) – lokal: sources/C_iea_overview_minerals.md; [IEA Exec. Summary](https://www.iea.org/reports/global-critical-minerals-outlook-2025/executive-summary) – lokal: sources/C_iea_critical_minerals_2025.md).
**Was hilft:** Aluminium für Massenleiter (3× Volumen, 0,3× Dichte – für fixe Installationen sinnvoll), Supraleiter für Hochleistungsstrecken, Recycling, und Phasing: erst Energie, dann Industrie.

### F8 — Startkosten und Startkapazität (Stärke 2)

**Warum:** Für den Aufbau *vor* der Selbstreplikation zählt jedes kg. Bei 3 140 USD/kg sind 100 t Saatgut 314 Mio. USD – machbar. Aber die Kapazität ist der Engpass: Varda rechnet mit einer **Raketenknappheit ab ~2029**, wenn Falcon 9 ausläuft ([Space.com](https://www.space.com/space-exploration/launches-spacecraft/2-spacecraft-in-orbit-and-8-more-coming-soon-varda-has-big-plans-for-in-space-manufacturing) – lokal: sources/C_varda_spacecom.md).
**Harte Zahl:** Falcon 9 **3 140 USD/kg**, Shuttle **79 100 USD/kg** ([Flight Atlas](https://www.flightatlas.org/launch-cost-per-kg) – lokal: sources/C_launch_cost.md).
**Was hilft:** Vollständige Wiederverwendung (Starship-Zielgröße ~100 USD/kg), Massentreiber von der Mondoberfläche (kein Atmosphärenwiderstand, 1/6 g) – die Technologie, die auch der Dyson-Schwarm braucht.

---

## Offene Fragen, Widersprüche, Unsicherheiten

1. **Armstrongs 40 Jahre vs. Mijics „low-30s doublings"**: Beide sind Modellrechnungen mit frei gewählten Annahmen (Verdopplungszeit 10 Tage vs. 10 Jahre pro Schub). Keine der beiden Zahlen ist falsifizierbar, solange keine selbstreplizierende Fabrik existiert. Die einzige robuste Aussage: **die Zeit hängt fast ausschließlich an der Verdopplungszeit, nicht an der Masse.**
2. **Sandbergs 42 kg/m²** ist eine Ableitung aus „alle nutzbare Materie des Sonnensystems", deren Bezugsmasse die Quelle nicht nennt. Die Zahl ist plausibel (2 Erdmassen), aber nicht nachprüfbar. Wer damit rechnet, sollte sie als Obergrenze lesen.
3. **„Eternity in six hours"** wird oft als Dyson-Schwarm-Paper zitiert, ist aber primär ein Fermi-Paradox-Papier über intergalaktische Sonden. Die sechs Stunden beziehen sich auf die Energie für den Start der Kolonisierung, nicht auf den Bau einer Hülle. Das wird in Sekundärquellen regelmäßig verwechselt – hier bewusst getrennt.
4. **Artemis-Zeitplan**: Die Umplanung von Artemis III (Februar 2026) ist ein Bruch mit allen Zeitplänen, die vor 2026 veröffentlicht wurden. Jede ISRU- oder Mondbergbau-Prognose, die vor 2026 geschrieben wurde, ist damit überholt.
5. **USGS-Anteile vs. IEA-Anteile**: USGS nennt 71 % für *geförderte* Seltene Erden, IEA 60 % für *Magnet*-Seltene Erden und 91 % für Raffination. Die Zahlen widersprechen sich nicht, sie messen verschiedene Dinge – wer sie mischt, kommt auf falsche Schlüsse.
6. **Varda-Kapazität**: 40–50 kg sind die *Kapazität* der Kapsel, nicht die produzierte Menge. Die W-1-Demo lag „weit darunter" (keine Zahl genannt). Die 500 kg/Jahr sind eine Obergrenze, keine Ist-Zahl.
7. **Deutsche Schreibweise von Zahlen**: In diesem Dossier sind Dezimaltrennzeichen Komma und Tausendertrennzeichen Punkt/Leerzeichen; die Quellen nutzen teilweise die englische Konvention.

---

## Quellenverzeichnis (lokal)

| Datei | Inhalt |
|---|---|
| sources/C_gizmodo_dyson.md | Gizmodo: Armstrongs 5-Schritt-Plan, 51,9 %, 1/10, 1/3, 40 Jahre, 42 kg/m² |
| sources/C_mercurial_dyson.md | Mijic: 58 Verdopplungen, 10-Tage-Doubling, 1,7 × 10¹⁷ W, 31. Verdopplung, Wärme |
| sources/C_wikipedia_dyson_sphere.md | Wikipedia-Überblick Dyson-Sphäre |
| sources/C_lesswrong_eternity.md | LessWrong: Aussagen und Kritik zu „Eternity in six hours" (6 h Sonnenenergie = 3,8e26 W) |
| sources/C_ksrm_seed_100t.md | KSRM §3.13.2.2: 100-t-Saat, 1 Jahr, 1,7 MW, 7-t-Chipfabrik |
| sources/C_ksrm_closure.md | KSRM §5.6: Schließgrad, Vitamin Parts, 35 000:1, 90–96 % |
| sources/C_ksrm_auxons.md | KSRM §3.15: Lackner-Wendt-Auxons, 3–6 Monate Verdopplung |
| sources/C_ksrm_replication_time.md | KSRM §5.2: Replikationszeit vs. Masse |
| sources/C_wiki_self_replicating.md | Wikipedia: RepRap, Teile-Schließgrad, Chips als Vitamine |
| sources/C_astroforge_odin.md | AstroForge: Odin-Debrief, 3,5 Mio. USD, Kontaktverlust |
| sources/C_astroforge_2026_status.md | OrbitalIntel (Sept. 2026): Brokkr-1, Odin, DeepSpace-2, 55 Mio. USD |
| sources/C_spacereview_asteroid_mining.md | Space Review (März 2025): AstroForge, Karman+, 121 g / 1,2 Mrd. USD |
| sources/C_techreview_asteroid_bubble.md | MIT Tech Review (2019): Planetary Resources, DSI, Pleiten |
| sources/C_osirisrex_mass.md | NASA: 121,6 g Bennu-Probe |
| sources/C_hayabusa2_54g.md | JAXA: ~5,4 g Ryugu-Probe |
| sources/C_apollo_382kg.md | NASA JSC: 382 kg Apollo-Mondgestein |
| sources/C_moxie_122g.md | MOXIE: 12 g/h, 122 g, 25 t O₂ für Aufstieg |
| sources/C_bbc_artemis3.md | BBC (27.10.2026): Artemis III ohne Landung, Artemis IV 2028 |
| sources/C_aiaa_moondust.md | AIAA: Blue Alchemist, MRE bei 1600 °C, 45 % Sauerstoff |
| sources/C_iea_critical_minerals_2025.md | IEA GCMO 2025, Executive Summary |
| sources/C_iea_overview_minerals.md | IEA GCMO 2025, Overview: 30 % Kupferdefizit 2035 |
| sources/C_iea_rare_earth_summary.md | IEA Rare Earth Elements: 91 % Raffination, 94 % Magnete |
| sources/C_usgs_china_99_gallium.md | USGS China: 99 % Gallium, 70 % Indium, 71 % SE |
| sources/C_argus_gallium_prices.md | Argus (28.07.2025): Ga/Ge-Preise, Exportmengen |
| sources/C_bbc_helium3.md | BBC: He-3, ppb-Konzentrationen, Interlune-Vertrag |
| sources/C_varda_spacecom.md | Space.com (Okt. 2026): Varda-Flotte, Series D |
| sources/C_register_varda_w1.md | The Register: Varda-Kapsel 40–50 kg Kapazität |
| sources/C_redwire_amf.md | Redwire: 39 Drucke im ersten AMF-Jahr |
| sources/C_launch_cost.md | Flight Atlas: 3 140 USD/kg Falcon 9 |
