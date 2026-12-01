# Dossier B — Zugang zum All und Transport im Sonnensystem

**Frage:** Welche Flaschenhälse verhindern, dass die Menschheit eine Kardaschow-Typ-II-Zivilisation wird (ca. 4 × 10²⁶ W)?
**Teil B:** Startkosten, Massenbilanz, Raketengleichung, Antriebe, Startplätze, Schrott, Strahlung.
**Stand:** 1. Dezember 2026. Alle Zahlen, wo möglich, mit Quelle und lokalem Abzug.

**Wichtig vorab — drei Unsicherheiten, die ich nicht glattbügeln will:**
1. **Masse-zu-Orbit-Zahlen widersprechen sich je nach Datenbank um 10–25 %** (z. B. 2025: 2 877 t bei Flight Atlas vs. 3 193 t bei Jonathan McDowell/GCAT). Grund: unterschiedliche Behandlung von Starlink-Massen, Simulator-Satelliten und Nachträgen. Ich nenne beide.
2. **Starship-Kosten pro kg sind bis heute nirgends gemessen.** Es gibt nur (a) Unternehmensziele, (b) interne Kostenschätzungen Dritter, (c) Modellrechnungen. SpaceX veröffentlicht keinen Starship-Preis.
3. **Ein Teil der 2026er-Quellen sind SEO-/KI-Textseiten** (flightatlas, orbitalintel, orbitalradar, newspaceeconomy). Ich nutze sie nur für Größenordnungen, die sich mit Primärquellen (NASA, FAA, ESA, Wikipedia-Belege, SpaceX-Filing) decken — und markiere das unten.

---

## 1. Startkosten pro Kilogramm — der Preissturz und seine Grenzen

### 1.1 Historisch

| System | Preis pro kg LEO | Rechenweg | Quelle |
|---|---|---|---|
| Space Shuttle | **54 500 $/kg** | 1,5 Mrd. $ pro Flug ÷ 27 500 kg | [NASA/NTRS: The Impact of Lower Launch Cost on Space Life Support (2018)](https://ntrs.nasa.gov/api/citations/20180007067/downloads/20180007067.pdf) – lokal: sources/B_nasa_eclss.md |
| Space Shuttle (inkrementell, 2010) | **14 186 $/kg** | 409 Mio. $ Grenzkosten pro Flug | [Wikipedia: Criticism of the Space Shuttle program](https://en.wikipedia.org/wiki/Criticism_of_the_Space_Shuttle_program) – lokal: sources/B_shuttle_cost_wiki.md |
| Space Shuttle (alle Entwicklungskosten, 2008 $) | **60 000 $/kg** | 1,5 Mrd. $ pro Flug über alle Missionen | dieselbe Quelle – lokal: sources/B_shuttle_cost_wiki.md |
| Space Shuttle (in 2025-$) | **79 100 $/kg** | Liste 450 Mio. $ ÷ 22,7 t | [Flight Atlas: Launch cost per kg](https://www.flightatlas.org/launch-cost-per-kg) – lokal: sources/B_flightatlas_cost.md |
| Falcon 9 (2018) | **2 720 $/kg** | 62 Mio. $ ÷ 22 800 kg | [NASA/NTRS 2018](https://ntrs.nasa.gov/api/citations/20180007067/downloads/20180007067.pdf) – lokal: sources/B_nasa_eclss.md |
| Falcon 9 (2026) | **3 246 $/kg** | 74 Mio. $ ÷ 22 800 kg | [New Space Economy: How Accurate Were Musk's $/kg Claims? (21.6.2026)](https://newspaceeconomy.ca/2026/06/21/how-accurate-were-elon-musks-falcon-9-and-starship-kg-claims) – lokal: sources/B_musk_kg_claims.md |
| Falcon Heavy (2022) | **~1 520 $/kg** (voll exponiert) / **1 670 $/kg** (Liste) | 97 Mio. $ ÷ 63 800 kg | [Wikipedia: Falcon Heavy](https://en.wikipedia.org/wiki/Falcon_Heavy) – lokal: sources/B_falcon_heavy_wiki.md; [Flight Atlas](https://www.flightatlas.org/launch-cost-per-kg) – lokal: sources/B_flightatlas_cost.md |

**Kernaussage:** Der Sprung von ~55 000 $/kg auf ~3 000 $/kg ist echt und der größte Einzelhebel der letzten 20 Jahre — Faktor 17–18. Aber: **Falcon 9 ist seit 2018 nicht billiger, sondern teurer geworden** (62 → 67 → 74 Mio. $), weil SpaceX Marktmacht, volle Manifeste und Inflation hat. Reuse senkt die *Kosten* des Anbieters, nicht automatisch den *Preis* für Kunden.

**Widerspruch, den man stehen lassen muss:** Die berühmten „54 500 $/kg" sind eine Vollkostenrechnung (inkl. Entwicklung), die „14 186 $/kg" eine Grenzkostenrechnung. Beide sind richtig, keine ist „die" Zahl. Wer sie vergleicht, ohne das zu sagen, betreibt Zahlenspielerei.

### 1.2 Starship: Ziele vs. Modelle

| Aussage | Zahl | Charakter | Quelle |
|---|---|---|---|
| SpaceX-Designziel (voll wiederverwendbar) | **100–200 $/kg** | Unternehmensziel, nicht gemessen | [OrbitalIntel: Starship Launch Cost (10.9.2026)](https://www.orbitalintel.org/launch/starship-launch-cost/) – lokal: sources/B_starship_cost.md |
| Musk, Nov. 2026 | Treibstoff **< 500 000 $/Flug** bei **> 200 t** Nutzlast → **< 2 500 $/t Nutzlast** (= 2,50 $/kg) | nur Treibstoff, nicht Gesamtkosten | [TIKR: Musk — Starship's Fuel Bill Below $500k (23.11.2026)](https://www.tikr.com/blog/musk-starships-fuel-bill-will-drop-below-500k-a-flight-with-payload-over-200-tons) – lokal: sources/B_tikr_musk_fuel.md |
| Musk (2024) | „10–20 $/kg" bei hoher Reuse | Ziel, keine Rechnung | [NextBigFuture (19.1.2024), zitiert PayloadSpace](https://www.nextbigfuture.com/2024/01/how-will-spacex-bring-the-cost-to-space-down-to-10-per-kilogram-from-over-1000-per-kilogram.html) – lokal: sources/B_nbf_10dollar.md |
| PayloadSpace-Schätzung (intern) | Baukosten **90 Mio. $ heute → 20 Mio. $ künftig**; Einweg-Starship ~**150 $/kg**, hohe Reuse **10–20 $/kg** | Dritt-Schätzung | dieselbe Quelle – lokal: sources/B_nbf_10dollar.md |
| ARK Invest (Modell, Nov. 2026) | **800 $/kg heute → 358 $/kg (2027) → 90 $/kg (2028) → 40 $/kg (2031) → < 20 $/kg (2036)** bei 50 000 kumulierten Flügen | Lernkurven-Modell, nur Sekundärbericht eines X-Posts | [AGI Hunt: ARK projects Starship marginal launch cost (21.11.2026)](https://agihunt.info/en/p/1a1fe7b0d5bb1fb084e9d3ae749) – lokal: sources/B_ark_starship.md |

**Einordnung:** Die Spanne 10 $/kg bis 800 $/kg ist **zwei Größenordnungen breit** — das ist keine Prognose, das ist ein Stimmungsbild. Der belastbarste Satz: Starship ist heute teurer als Falcon 9 pro kg (Entwicklungsphase, Einweg-Oberstufe teils noch), und der Pfad zu <100 $/kg hängt an **zwei unabhängigen Bedingungen**: volle Wiederverwendung beider Stufen *und* Flugraten von mehreren hundert pro Jahr. Fällt eine weg, bleibt es bei ~1 000 $/kg.

### 1.3 Starship-Programmstand (Tests 2025/2026)

- **Flug 14, 28. September 2026:** erste orbitale Starship-Mission, 26 Starlink-V3-Satelliten ausgesetzt, ~44 t Nutzlast; ein Raptor der Oberstufe schaltete früh ab. [Wikipedia: SpaceX Starship flight tests](https://en.wikipedia.org/wiki/SpaceX_Starship_flight_tests) – lokal: sources/B_starship_flights_wiki.md
- **Flug 15, 13./14. November 2026:** **erster Turm-Fang der Oberstufe** (Ship 42) nach 22,5 h Flug — weltweit erstes Mal, dass eine orbitale Oberstufe zum Startturm zurückkehrt. Der Booster B22 verfehlte den Fang und explodierte bei der Wasserung; drei frühere Booster waren gefangen worden, aber noch kein Booster der Version 3. [Spaceflight Now (13.11.2026)](https://spaceflightnow.com/2026/11/13/live-coverage-starship-flight-15-attempts-to-recover-full-vehicle-in-double-launch-pad-catch) – lokal: sources/B_flight15.md
- **Bilanz bis 14.11.2026:** 15 Flüge, 10 Erfolge, 5 Fehlschläge. [Wikipedia: flight tests](https://en.wikipedia.org/wiki/SpaceX_Starship_flight_tests) – lokal: sources/B_starship_flights_wiki.md
- **Orbitale Betankung: noch nie versucht.** Der Ship-to-Ship-Transfer ist auf **NET Q1 2027** datiert (ursprünglich März 2025 — zwei Jahre Verzug, „day-for-day"). [Wikipedia: Starship Propellant Transfer Demonstration](https://en.wikipedia.org/wiki/Starship_Propellant_Transfer_Demonstration) – lokal: sources/B_prop_transfer_wiki.md; [Ars Technica (Nov. 2026)](https://arstechnica.com/space/2026/11/nasas-new-moon-plan-is-taking-shape-but-some-big-questions-remain/) – lokal: sources/B_ars_artemis.md
- **Kapazität V3:** liegt **deutlich unter 100 t** — Flug 14 trug ~44 t. Zielmarke 100–200 t gilt erst für V4 (9 Raptoren, ~70 m, +60 % Treibstoff). [Ars Technica](https://arstechnica.com/space/2026/11/nasas-new-moon-plan-is-taking-shape-but-some-big-questions-remain/) – lokal: sources/B_ars_artemis.md; [TIKR](https://www.tikr.com/blog/musk-starships-fuel-bill-will-drop-below-500k-a-flight-with-payload-over-200-tons) – lokal: sources/B_tikr_musk_fuel.md

---

## 2. Wie viel Masse bringt die Menschheit pro Jahr in den Orbit?

| Jahr | Starts (Versuche) | davon SpaceX | Masse in den Orbit | Quelle |
|---|---|---|---|---|
| 2018 | — | — | **389 t** | [Exponential Tracker / GCAT (McDowell)](https://exponentialtracker.com/curve/payload_mass_to_orbit) – lokal: sources/B_mass_to_orbit.md |
| 2023 | — | — | **1 479 t** | dieselbe – lokal: sources/B_mass_to_orbit.md |
| 2024 | **263** | — | **2 098 t** (Flight Atlas) / **2 541 t** (GCAT-Report), nachträglich ~**2 626 t** | [Flight Atlas 2025](https://www.flightatlas.org/history/2025/statistics) – lokal: sources/B_flightatlas_stats.md; [Exponential Tracker](https://exponentialtracker.com/curve/payload_mass_to_orbit) – lokal: sources/B_mass_to_orbit.md |
| 2025 | **329** (316 erreichten Orbit) | **170** = 52 % der Starts | **2 877 t** (Flight Atlas) / **3 193 t** (GCAT); SpaceX-Anteil **~80 %** bzw. **2 213 t** laut SpaceX-S-1/A | [Flight Atlas](https://www.flightatlas.org/history/2025/statistics) – lokal: sources/B_flightatlas_stats.md; [Exponential Tracker](https://exponentialtracker.com/curve/payload_mass_to_orbit) – lokal: sources/B_mass_to_orbit.md; [New Space Economy (S-1/A-Zitat)](https://newspaceeconomy.ca/2026/06/21/how-accurate-were-elon-musks-falcon-9-and-starship-kg-claims) – lokal: sources/B_musk_kg_claims.md |
| 2026 (bis 1.12.) | **284** (276 im Orbit) | **132** = 46 % | **2 425 t** | [Flight Atlas 2026](https://www.flightatlas.org/history/2026/statistics) – lokal: sources/B_stats_2026.md |

**Kernaussagen:**

1. **Wachstum war explosiv, ist aber 2026 gestoppt.** 2018→2025: Faktor 8 in sieben Jahren (389 → 3 193 t). 2026 liegt bis 1. Dezember bei 284 Starts — **7 Starts *weniger* als zum selben Datum 2025** (291). Die Kurve ist erstmals flach. Das ist der wichtigste Befund dieses Abschnitts: die „Rakete zeigt nach oben"-Erzählung hat 2026 eine Delle.
2. **Ein Anbieter dominiert alles.** SpaceX fliegt 46–52 % aller Starts und ~80 % der Masse. Diese Monokultur ist selbst ein Risiko: ein Falcon-9-Grounding (wie 2024 nach einem Oberstufen-Fehler) betrifft die halbe Weltraumwirtschaft.
3. **Der Anteil „echter" Nutzlast ist kleiner, als er aussieht.** Der Großteil der Masse sind Starlink-Satelliten des Starters selbst — also intern verrechnete Masse, kein Marktumsatz. Wer 3 000 t/Jahr als „industrielle Basis" liest, liest zu optimistisch: für eine Typ-II-Zivilisation zählt die *fremdfinanzierte* Infrastrukturmasse.
4. **Größenordnungs-Check:** 3 000 t/Jahr = 3 × 10⁶ kg/Jahr. Das ist **das Gewicht von etwa 2 000 Autos pro Jahr** — für einen Planeten mit 8 Milliarden Menschen und 10¹⁴ $ BIP. Zum Vergleich: Stahlproduktion ~1,9 Mrd. t/Jahr, also **600 000-mal mehr Masse** bewegt die Menschheit an Land.

---

## 3. Die Raketengleichung als eigentlicher Flaschenhals

### 3.1 Delta-v-Budget

| Strecke | Delta-v | Quelle |
|---|---|---|
| Erde → LEO (bzw. ISS, 300 km) | **9,3–10 km/s**, davon ~7,8 km/s Orbitalgeschwindigkeit + 1,5–2 km/s Verluste durch Luft- und Schwerkraft | [Wikipedia: Delta-v budget](https://en.wikipedia.org/wiki/Delta-v_budget) – lokal: sources/B_wikipedia_deltav.md |
| Mondoberfläche → niedriger Mondorbit (LLO) | **1,87 km/s** (häufig zitierte „1,7 km/s" ist die reine Orbitalgeschwindigkeit ohne Verluste) | dieselbe – lokal: sources/B_wikipedia_deltav.md |
| Mondoberfläche → LEO | **2,74 km/s** | dieselbe – lokal: sources/B_wikipedia_deltav.md |
| Mondoberfläche → Erdescape (C3=0) | **2,80 km/s** | dieselbe – lokal: sources/B_wikipedia_deltav.md |
| Merkur: Fluchtgeschwindigkeit | **4,25 km/s** (Oberflächenorbit ~3,0 km/s) | [Wikipedia: Mercury (planet)](https://en.wikipedia.org/wiki/Mercury_(planet)) – lokal: sources/B_mercury_wiki.md |

### 3.2 Was das für die Massenbilanz bedeutet (eigene Rechnung)

Raketengleichung: m₀/m₁ = e^(Δv / (Isp·g₀)). Mit chemischem Antrieb (Isp 350 s verbrennt Methalox-nahe; 380 s Vakuum-Raptor):

| Δv | Massenverhältnis (Isp 350 s) | Treibstoffanteil der Startmasse |
|---|---|---|
| 9,4 km/s (Erde→LEO) | **15,5** | **93,5 %** |
| 4,25 km/s (Merkur-Escape) | 3,45 | 71 % |
| 2,74 km/s (Mond→LEO) | 2,22 | 55 % |
| 1,87 km/s (Mond→LLO) | 1,72 | 42 % |

**Kernaussage:** Von der Startrampe der Erde kommt **nur 6,5 % der Startmasse** überhaupt in den Orbit — und davon ist noch die Nutzlast nur ein Bruchteil (Struktur, Triebwerke, Resttreibstoff). Deshalb ist „auf der Erde bauen und hochfliegen" der teuerste denkbare Weg. Ein Start von der Mondoberfläche braucht bei gleicher Technik **das 7-fache weniger** an Treibstoff pro kg Nutzlast (Faktor 15,5/1,72 ≈ 9 bei LLO, 7 bei LEO).

Das ist der ganze Grund für O'Neills Satz „baue im All aus Mondmaterial": nicht Romantik, sondern **Exponentialfunktion**.

### 3.3 Die Größenordnung des Problems (eigene Rechnung, Annahmen offengelegt)

Ein Typ-II-Zivilisation braucht ~4 × 10²⁶ W. Sonnenkonstante bei 1 AU: 1 361 W/m². Kollektorfläche für die volle Sonnenleistung in 1 AU Entfernung: 4 × 10²⁶ / 1 361 ≈ **2,9 × 10²³ m²** (das ist die Oberfläche einer Kugel mit 1 AU Radius: 2,81 × 10²³ m² — die Zahlen passen, weil die Sonnenleistung gerade der Einstrahlung auf eine 1-AU-Kugel entspricht).

| Annahme Flächenmasse | Masse des Schwarms | Vergleich |
|---|---|---|
| 1 kg/m² (dick, inkl. Struktur) | 2,9 × 10²³ kg | **4 × Mondmasse** (Mond: 7,35 × 10²² kg) |
| 0,1 kg/m² (dünne Folie + Träger) | 2,9 × 10²² kg | 0,4 Mondmassen |
| 1 % Bedeckung, 0,1 kg/m² | 2,9 × 10²⁰ kg | — |

**Bei 3 193 t/Jahr Startrate dauert allein der 1-%-Fall 9 × 10¹³ Jahre** — das ist **6 500-mal das Alter des Universums**. Die Aussage ist nicht „es ist unmöglich", sondern: **mit Erdstarts ist es arithmetisch ausgeschlossen**. Nur eine Fertigung außerhalb des Schwerefelds (Mond, Asteroiden, Merkur) mit exponentieller Selbstreplikation kann die Massenbilanz schließen — genau das ist der Kern der Typ-II-Frage. (Vergleiche dazu die Dyson-Schwarm-Literatur: [Viability of a Dyson Swarm (arXiv 2109.11443)](https://arxiv.org/abs/2109.11443) – lokal: sources/B_dyson_viability.md; dort wird eine Mars-basierte Fertigung mit elektromagnetischen Beschleunigern über 50 Jahre für die *irdische* Energieversorgung gerechnet, nicht für Typ II.)

---

## 4. Treibstoff, Betankung, Antriebe

### 4.1 Methalox und In-Orbit-Betankung

- Ein voll beladener Starship trägt **1 600 t Treibstoff** (Methan + Sauerstoff). [Ars Technica (Nov. 2026)](https://arstechnica.com/space/2026/11/nasas-new-moon-plan-is-taking-shape-but-some-big-questions-remain/) – lokal: sources/B_ars_artemis.md
- **Tankflüge pro Mondmission: 6–8 (Musk) vs. 20 (NASA-Planungsannahme).** Die Diskrepanz ist Faktor 2,5–3 und ungeklärt; sie hängt an Triebwerks- und Tankoptimierungen, die es noch nicht gibt. [Ars Technica](https://arstechnica.com/space/2026/11/nasas-new-moon-plan-is-taking-shape-but-some-big-questions-remain/) – lokal: sources/B_ars_artemis.md
- **Kryo-Transfer ist der kritischste ungeprüfte Schritt.** NASA-IG-Bericht (März 2026) und GAO (Juli 2026) führen kryogene Treibstofflagerung als Top-Risiko des HLS-Programms. [Space Daily (27.8.2026)](https://spacedaily.com/t-starship-large-scale-orbital-refuelling-mars) – lokal: sources/B_spacedaily_refuel.md
- Historisch: Erste Betankung im Orbit 1978 (Progress 1, Saljut 6, ~870 kg NTO/UDMH) — **aber nie kryogen und nie in dieser Größe**. [Space Daily](https://spacedaily.com/t-starship-large-scale-orbital-refuelling-mars) – lokal: sources/B_spacedaily_refuel.md
- Boil-off (Verdampfungsverlust) ist die eigentliche Unbekannte: Ein Depot, das Wochen wartet, verliert Treibstoff — die Tankerzahl hängt direkt daran. [Wikipedia: Propellant Transfer Demo](https://en.wikipedia.org/wiki/Starship_Propellant_Transfer_Demonstration) – lokal: sources/B_prop_transfer_wiki.md

### 4.2 Elektrische Antriebe: der Xenon-Engpass

- **Weltproduktion Xenon: ~71 t/Jahr (2025)** (USGS-Schätzung über 12 Mio. Liter; Umrechnung 5,897 kg/m³ bei 0 °C ergibt 71 t, bei 15 °C 66 t). Produktionsreihe: 53 t (2007) → 58 t (2013) → 72 t (2017) → 71 t (2025). [Vester: How xenon is produced (13.10.2026), zitiert USGS/DERA](https://vester.si/our-elements/elements/xenon/production) – lokal: sources/B_xenon_production.md
- **Preis: 2 320 $/m³ (Europa, CFR, Aug. 2026) ≈ 390 $/kg**; Tendenz fallend (-9,9 % gegenüber Juli). [Procurement Resource: Xenon Price Trend (Aug. 2026)](https://www.procurementresource.com/resource-center/xenon-price-trends) – lokal: sources/B_xenon_price.md
- **Der Engpass ist nicht der Preis, sondern die Menge.** Eigene Rechnung: Ein Hall-Triebwerk mit Isp ≈ 1 800 s und 60 % Wirkungsgrad braucht ~120 kg Xenon pro kW Dauerleistung und Jahr (ṁ = 2ηP/(Isp·g₀)²). **71 000 kg/Jahr tragen also nur ~0,6 MW elektrische Antriebsleistung dauerhaft** — weltweit. Zum Vergleich: Ein einziger ionengetriebener Frachter zum Mars braucht mehrere hundert kW.
- **Konsequenz:** Xenon skaliert nicht. Krypton (billiger, dichter verfügbar), Argon (Starlink nutzt es) und Iod sind die Auswege — sie kosten dafür Isp und Lebensdauer. Wer eine Massenraumfahrt auf Xenon aufbaut, baut auf 71 t/Jahr.

### 4.3 Alternative Antriebe — was real ist und was nicht

| Konzept | Harte Zahl | Status | Quelle |
|---|---|---|---|
| **Mass Driver (O'Neill, 1974)** | Beschleuniger mit supraleitenden Buckets, ~10 Schuss/s; Mondversion laut Literatur **1,8 kt bis 3,3 Mt pro Jahr** Durchsatz | Konzept + Laborstudien, nie gebaut | [NSS: L5 News Mass Driver Update](https://nss.org/l5-news-mass-driver-update/) – lokal: sources/B_massdriver_nss.md (Konzept); Durchsatzzahlen aus dem Abstract von [Lunar based massdriver applications](https://www.sciencedirect.com/science/article/pii/S0094576516311481) — Abstract nur über den Suchindex gelesen, Volltext war nicht abrufbar (403) |
| **Weltraumlift** | Seil braucht **30–80 MegaYuri** spezifische Festigkeit; einwandige CNT erreichen theoretisch **130 GPa bei 1 300 kg/m³ = 100 MYuri** (Taper-Ratio 1,6); Schwelle für praktikable Taper-Ratio ≈ **48 MYuri** | Material existiert nur im Millimeter-Maßstab; Google X fand 2014 **keinen perfekten CNT-Faden > 1 m** | [Wikipedia: Space elevator](https://en.wikipedia.org/wiki/Space_elevator) – lokal: sources/B_space_elevator_wiki.md |
| **Skyhook / rotierendes Seil** | Kein eigenes Quellmaterial gefunden | Konzept | — |
| **Solarsegel** | Kein Durchsatz-, sondern ein Schubproblem (µN/m²) — für Fracht zu langsam | flugerprobt (LightSail), aber irrelevant für Massentransport | — |

**Kernaussage zu 4.3:** Der Weltraumlift ist **kein Technologie-, sondern ein Materialproblem** — und zwar eines, das seit 30 Jahren an derselben Stelle steht: makroskopische CNT-Fäden. Das ist ehrlicher als „in 20 Jahren". Die IAA-Studie 2013 erwartete das Material „innerhalb von 20 Jahren" — 2026 ist davon nichts zu sehen; die Prognose ist abgelaufen und wurde nicht eingelöst.

---

## 5. Startplätze und Kadenz — der bürokratische Flaschenhals

- **Aktuell genehmigt (Starbase/Boca Chica): 25 Starts und 50 Landungen pro Jahr.** [Federal Register, Notice of Intent PEIS (14.10.2026)](https://www.govinfo.gov/content/pkg/FR-2026-10-14/html/2026-20963.htm) – lokal: sources/B_faa_peis.md
- **Beantragt: bis zu 456 Starts und 912 Landungen pro Jahr** (Phase 2) — Faktor 18 über dem heutigen Limit. [Federal Register](https://www.govinfo.gov/content/pkg/FR-2026-10-14/html/2026-20963.htm) – lokal: sources/B_faa_peis.md; [Jspace News (Nov. 2026)](https://jspacenews.com/launches/faa-starbase-starship-review-meetings-online-november-2026/) — nur über Suchindex gelesen
- Die Genehmigung läuft über ein **Programmatic Environmental Impact Statement (PEIS)** nach NEPA, mit öffentlichen Scoping-Terminen (Nov. 2026, virtuell). Dauer solcher Verfahren: typisch 1–3 Jahre. [Federal Register](https://www.govinfo.gov/content/pkg/FR-2026-10-14/html/2026-20963.htm) – lokal: sources/B_faa_peis.md
- **Realitätscheck:** 2026 hatten die USA 163, China 88 Starts — **zusammen 251**. [Flight Atlas 2026](https://www.flightatlas.org/history/2026/statistics) – lokal: sources/B_stats_2026.md. Eine einzige Anlage mit 456 Starts/Jahr wäre also **mehr als die gesamte heutige Weltflotte**. Das zeigt die Größe des Sprungs — und warum Genehmigung, Range-Kapazität (Radar, Telemetrie, Bergungsschiffe) und Personal mindestens so harte Grenzen sind wie die Rakete.

**Kernaussage:** Die FAA-Genehmigung ist der am leichtesten unterschätzte Flaschenhals. Sie ist nicht „Papierkram", sondern der Taktgeber: SpaceX kann nicht schneller fliegen, als die Umweltprüfung erlaubt — und die 456-Starts-Genehmigung ist noch nicht erteilt.

---

## 6. Weltraumschrott und Kessler-Syndrom

Zahlen aus dem ESA Space Environment Report 2025 (Datenstand Ende 2024): [ESA: Space Environment Report 2025](https://www.esa.int/Space_Safety/Space_Debris/ESA_Space_Environment_Report_2025) – lokal: sources/B_esa_env_2025.md

| Kennzahl | Wert |
|---|---|
| Verfolgte Objekte | **~40 000**, davon **~11 000 aktive Nutzlasten** |
| Objekte > 1 cm (katastrophal bei Treffer) | **> 1,2 Mio.** (Modell) |
| Objekte > 10 cm | **> 50 000** |
| Neue verfolgte Objekte durch Fragmentierungen 2024 | **> 3 000** |
| Dichte in ~550 km | **gleiche Größenordnung wie aktive Satelliten** |
| Wiedereintritte intakter Objekte | **> 3 pro Tag** (Mittel) |

- **Kessler-Kernaussage der ESA:** „Even without any additional launches, the number of space debris would keep growing" — die Kaskade läuft schon aus sich selbst; **Active Debris Removal ist nötig**, nicht optional. [ESA](https://www.esa.int/Space_Safety/Space_Debris/ESA_Space_Environment_Report_2025) – lokal: sources/B_esa_env_2025.md
- **Starlink als Verstärker:** ~9 400 Satelliten = **65 % aller aktiven Satelliten**; **~300 000 Kollisionsvermeidungsmanöver im Jahr 2025** laut FCC-Bericht von SpaceX. [New Scientist (23.1.2026)](https://www.newscientist.com/article/2512470-spacexs-starlink-dodged-300000-satellite-collisions-in-2025/) – lokal: sources/B_starlink_maneuvers.md
- Andere Zählweise: 32 110 Objekte „jetzt im Orbit" (Live-Katalog). [Orbital Radar (1.12.2026)](https://orbitalradar.com/space-economy/launch-cost-trends) – lokal: sources/B_launch_cost_radar.md

**Warum das für Typ II entscheidend ist:** Megastrukturen sind **nicht ausweichfähig**. Ein Dyson-Schwarm-Element von Kilometergröße kann nicht 300 000-mal pro Jahr manövrieren. Die Schrottdichte setzt eine **obere Grenze für die Zahl der Objekte in LEO** — und jede Kollision erzeugt Trümmer, die Jahrzehnte bleiben. Ein Typ-II-Programm muss daher entweder (a) außerhalb der Erde bauen, oder (b) LEO vollständig aufräumen. Beides ist heute nicht in Sicht.

---

## 7. Strahlung und Lebenserhaltung (kurz)

- **72 mSv** pro sechsmonatigem ISS-Aufenthalt; eine **3-Jahres-Marsmission > 1 000 mSv**. [Wikipedia: Health threat from cosmic rays](https://en.wikipedia.org/wiki/Health_threat_from_cosmic_rays) – lokal: sources/B_cosmic_rays_wiki.md
- **NASA-Karrieregrenze: 3 % Risiko der strahlungsbedingten Todesursache** (REID, 95 % Konfidenz); irdische Berufsgrenze 50 mSv/Jahr. [dieselbe](https://en.wikipedia.org/wiki/Health_threat_from_cosmic_rays) – lokal: sources/B_cosmic_rays_wiki.md
- **Lebenserhaltung ist ein Massenproblem:** Recycling von Wasser und Sauerstoff senkt die Logistikmasse und damit die Startkosten — bei kurzen Missionen (Apollo, Shuttle) wurde alles mitgeführt, erst bei der ISS wird rezykliert. [NASA/NTRS 2018](https://ntrs.nasa.gov/api/citations/20180007067/downloads/20180007067.pdf) – lokal: sources/B_nasa_eclss.md
- ISS-ECLSS besteht aus Wasserrecycling (WPA), Sauerstofferzeugung per Elektrolyse (OGS) und CO₂-Abscheidung. [ESA ECLSS Factsheet](https://wsn.spaceflight.esa.int/docs/Factsheets/30%20ECLSS%20LR.pdf) – lokal: sources/B_esa_eclss.md

**Kernaussage:** Für eine Typ-II-Zivilisation ist Strahlung **kein prinzipielles Hindernis** — man baut im All mit Robotern und schickt Menschen später. Für eine *interplanetare* Zivilisation ist sie ein tempo- und massenbestimmender Faktor (Abschirmung = Masse = Startkosten). Ich würde sie als Engpass Stufe 3 von 5 einordnen: real, aber durch Robotik umgehbar.

---

# Flaschenhälse (Teil B)

## F1 — Startkosten und die Raketengleichung
**Warum er bremst:** Von der Erdoberfläche kommen bei chemischem Antrieb nur ~6,5 % der Startmasse in den Orbit; der Rest ist Treibstoff und Struktur. Jede Verdopplung der Orbitmasse verdoppelt die Startkosten — es gibt keinen Skalenvorteil wie in der Fabrik.
**Harte Zahl:** 9,4 km/s Delta-v, Massenverhältnis 15,5 (Isp 350 s) → 93,5 % Treibstoff; aktuell ~1 500–3 200 $/kg (Falcon Heavy/F9), Starship-Ziel 100–200 $/kg, **nicht erreicht**.
**Stärke: 5/5** (bis eine nicht-chemische Infrastruktur existiert)
**Was ihn löst:** Volle Wiederverwendung + Kadenz > 500/Jahr; danach Massentreiber/Mondbasis, die das Delta-v-Problem umgeht (Faktor 7–9 weniger Treibstoff pro kg).

## F2 — Orbitale Betankung und Kryo-Lagerung
**Warum er bremst:** Starship kann ohne Betankung nur LEO erreichen. Mond, Mars, Asteroiden sind ohne Treibstoff-Aggregation nicht erreichbar — die gesamte Deep-Space-Architektur hängt an einem Schritt, der **noch nie versucht wurde**.
**Harte Zahl:** 1 600 t Treibstoff pro Schiff; 6–8 (Musk) vs. 20 (NASA) Tankerflüge pro Mondmission; Test **NET Q1 2027**, zwei Jahre Verzug.
**Stärke: 5/5** (Single Point of Failure für alle Pläne bis 2030)
**Was ihn löst:** Erfolgreicher Ship-to-Ship-Transfer mit akzeptablem Boil-off, danach Depot-Infrastruktur mit aktiver Kühlung.

## F3 — Massenproduktion im Orbit (die eigentliche Typ-II-Bedingung)
**Warum er bremst:** Selbst 1 % Sonnenbedeckung braucht 2,9 × 10²⁰ kg Kollektormasse. Mit Erdstarts wären das 9 × 10¹³ Jahre. Kein Kostensenkungsprogramm der Welt löst das — nur Fertigung außerhalb des Schwerefelds.
**Harte Zahl:** 2,9 × 10²³ m² Kollektorfläche für 4 × 10²⁶ W bei 1 361 W/m²; bei 0,1 kg/m² = 2,9 × 10²² kg (≈ 0,4 Mondmassen); heutige Startrate 3 193 t/Jahr.
**Stärke: 5/5**
**Was ihn löst:** ISRU + autarke Fabriken auf Mond/Merkur/Asteroiden, angetrieben von Massentreibern — d. h. eine von der Erde unabhängige Industriekette. Das ist der Schritt, den noch niemand begonnen hat.

## F4 — Antriebsmittel: Xenon und Platinmetalle
**Warum er bremst:** Elektrische Antriebe sind der einzige Weg zu hohem Isp, aber ihr Treibstoff ist ein Nebenprodukt der Luftzerlegung — die Menge ist physikalisch durch den Sauerstoffmarkt gedeckelt, nicht durch Nachfrage.
**Harte Zahl:** **71 t Xenon/Jahr** weltweit (USGS) ≈ **0,6 MW** Dauerleistung elektrischer Antriebe (eigene Rechnung); ~390 $/kg.
**Stärke: 4/5**
**Was ihn löst:** Krypton/Argon/Iod (Starlink nutzt Argon), magnetoplasmadynamische Antriebe, und langfristig Antriebe, die Asteroidenmetall direkt verbrauchen.

## F5 — Startplätze, Genehmigungen, Range-Kapazität
**Warum er bremst:** Die Rakete ist heute nicht der limitierende Faktor, sondern die Erlaubnis. Jede Kadenzsteigerung um Faktor 10 braucht ein neues Umweltverfahren. Range-Radar, Bergungsschiffe und Personal skalieren ähnlich langsam wie Behörden.
**Harte Zahl:** Genehmigt **25 Starts/Jahr** in Starbase; beantragt **456** (Faktor 18); 2026 flog die **ganze Welt** 284 Starts.
**Stärke: 4/5**
**Was ihn löst:** Mehrere unabhängige Startplätze (See-Plattformen, verschiedene Länder), programmatische statt projektbezogene Umweltprüfungen, standardisierte Lizenzierung.

## F6 — Weltraumschrott / Kessler-Syndrom
**Warum er bremst:** Die Trümmerdichte wächst auch ohne weitere Starts. Ab einer kritischen Dichte kollidiert es sich selbst hoch — und Megastrukturen können nicht ausweichen.
**Harte Zahl:** ~40 000 verfolgte Objekte, **> 1,2 Mio. > 1 cm**, **300 000 Ausweichmanöver** von Starlink 2025, > 3 000 neue Objekte allein 2024.
**Stärke: 4/5** (in 10–30 Jahren eher 5/5)
**Was ihn löst:** Aktive Entfernung (ADR) im Maßstab Tausender Objekte, harte End-of-Life-Pflichten, Laser- oder Magnetsegel-Deorbit, und Bau großer Strukturen außerhalb dichter Orbits.

## F7 — Materialfestigkeit für Weltraumlift / Skyhook
**Warum er bremst:** Ohne Lift oder Skyhook bleibt jede Tonne im Schwerefeld der Erde teuer. Das Konzept ist seit 60 Jahren bekannt und scheitert an einer einzigen Zahl.
**Harte Zahl:** Seil braucht **30–80 MegaYuri**; CNT theoretisch 100 MYuri (130 GPa, 1 300 kg/m³), aber **kein perfekter Faden > 1 m** (Google X, 2014).
**Stärke: 5/5** für den Lift selbst, aber **3/5 als Systemengpass**, weil Massentreiber + ISRU ihn umgehen können.
**Was ihn löst:** Makroskopische CNT-/Graphen-Fäden in km-Länge, oder Verzicht: Mond-Massentreiber statt Erd-Lift.

## F8 — Menschliche Strahlungstoleranz und Lebenserhaltung
**Warum er bremst:** Abschirmung ist Masse, Masse ist Startkosten. Für Menschen ist das All nur mit großem Massenaufwand bewohnbar — was die Besiedlung, nicht die Industrialisierung begrenzt.
**Harte Zahl:** 72 mSv pro 6 Monate ISS; **> 1 000 mSv** für eine Mars-Mission; NASA-Karrierelimit 3 % REID.
**Stärke: 3/5**
**Was ihn löst:** Robotik-first-Strategie, regenerative ECLSS, Wasserstoff-/Polyethylen-Abschirmung, und später Siedlungen mit Regolith-Überdeckung.

---

## Quellenlage — was belastbar ist und was nicht

| Belastbarkeit | Quellen |
|---|---|
| **Primär / amtlich** | NASA/NTRS (Startkosten, ECLSS), FAA/Federal Register (Kadenz), ESA (Schrott), SpaceX S-1/A (über Zitat), USGS (Xenon, über Zitat), Wikipedia mit Belegen (Delta-v, Falcon Heavy, Mercury) |
| **Fachpresse** | Ars Technica, Spaceflight Now, Space Daily, New Scientist, Aviation Week |
| **Sekundär / Modell** | ARK (über X-Post-Zitat), PayloadSpace (über NextBigFuture), New Space Economy, OrbitalIntel |
| **Schwach (SEO/KI-Text, nur Größenordnung)** | Flight Atlas, Orbital Radar, Exponential Tracker, Vester.si, Procurement Resource |

**Offene Widersprüche, die im Bericht stehen bleiben müssen:**
1. Masse 2025: 2 877 t vs. 3 193 t (Flight Atlas vs. GCAT).
2. Shuttle $/kg: 14 186 / 54 500 / 60 000 / 79 100 — vier Rechnungen, vier Ergebnisse.
3. Tankerzahl für Mondmission: 6–8 vs. 20.
4. Starship $/kg: 10 $ bis 800 $ je nach Quelle.
5. Startzahl 2026: rückläufig gegenüber 2025 — das widerspricht der Wachstumsnarrative der Vorjahre und ist noch nicht erklärt (Kandidaten: FAA-Limit, Pad-Umbau, Falcon-9-Nachfrage, Starship-Transition). **Diese Frage bleibt offen und ist der interessanteste Einzelbefund von Teil B.**
