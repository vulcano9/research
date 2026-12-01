# Dossier A — Energie auf der Erde und die Rechnung bis Typ II

**Frage:** Welche Flaschenhälse hindern die Menschheit daran, eine Kardaschow-Typ-II-Zivilisation zu werden (~4×10^26 W)?
**Teil A:** Wo steht die Menschheit energetisch heute, was sagt die Kardaschow-Skala, und warum ist der Weg über die Erde physikalisch versperrt? Danach: die konkreten Engpässe in Fusion, Solar/Netz und Kernspaltung.

Stand der Recherche: 01.12.2026. Alle Zahlen mit Quelle; wo Quellen sich widersprechen, steht es dabei.

---

## 0. Die Rechnung in fünf Zeilen (Kurzfassung)

| Größe | Wert | Rechnung |
| --- | --- | --- |
| Primärenergie Welt 2025 | **600,3 EJ/Jahr** | EI Statistical Review 2026 (75. Ausgabe) |
| Mittlere Leistung der Menschheit | **1,90×10^13 W ≈ 19 TW** | 600,3×10^18 J / 3,156×10^7 s |
| Kardaschow-Wert heute (Sagan-Formel) | **K ≈ 0,73** | (log10(1,90×10^13) − 6) / 10 |
| Ziel Typ II (Sonnenleistung) | **3,83×10^26 W** | Sonnenleuchtkraft |
| Fehlender Faktor | **≈ 2×10^13 (13,3 Zehnerpotenzen)** | 3,83×10^26 / 1,90×10^13 |
| Zeit bei heutigem Wachstum (1,7 %/a) | **≈ 1.800 Jahre** | ln(2×10^13)/0,017 |
| Zeit bei 2 %/a | ≈ 1.530 Jahre | ln(2×10^13)/0,02 |
| Aber: Wachstum auf der Erde | **physikalisch unmöglich** | Abwärme (Abschnitt 3) |

Die entscheidende Aussage von Teil A: **Die Rechnung bis Typ II ist keine Frage von 1.800 Jahren Geduld, sondern von einem Vorzeichenwechsel.** Solange die Energie auf oder bei der Erde verbraucht wird, ist jedes Watt am Ende Wärme — und die Erde kann nur über ihre Oberfläche abstrahlen. Typ II ist deshalb kein größeres Kraftwerk, sondern eine Zivilisation, die ihre Energie im All umsetzt.

---

## 1. Wo die Menschheit heute steht

### 1.1 Aktuellste Zahl (2025)

Die 75. Ausgabe der *Statistical Review of World Energy* (Energy Institute, veröffentlicht 30.06.2026, in Partnerschaft mit Ember) nennt für 2025:

- **Primärenergieverbrauch: 600,3 EJ** (Exajoule = 10^18 J), **+1,7 %** gegenüber 2024 (+8,1 EJ).
- Der **10-Jahres-Durchschnitt** der Wachstumsrate liegt bei **1,4 %/Jahr**, 2025 war also ein überdurchschnittliches Jahr. 2024 waren es 592,2 EJ (+2,1 %).
- Fossile Energien liefern weiterhin **86 %** der Primärenergie; Erneuerbare (ohne Wasser) 5,9 %, Wasserkraft 2,7 %, Kernenergie 5,2 %.
- Stromnachfrage wuchs **3 %** — schneller als der Gesamtenergieverbrauch. Solar wuchs 2025 um **30 %** und erreichte 8,7 % der Stromerzeugung (erstmals vor Wind mit 8,4 %, fast gleichauf mit Kernkraft 8,8 %).
- CO₂ aus Energie: 35.806 Mt (+1,1 %).

Quellen:
[Energy Institute releases 2026 Statistical Review of World Energy](https://dieselnet.com/news/2026/07energyreview.php) – lokal: sources/A_dieselnet_ei2026.md
[IEEJ: EI統計に見る2025年の国際エネルギー情勢 (PDF)](https://eneken.ieej.or.jp/data/13392.pdf) – lokal: sources/A_ieej_ei2026_consumption.pdf
[EI Statistical Review of World Energy 2025 (Volltext-PDF, KPMG-Spiegel)](https://assets.kpmg.com/content/dam/kpmgsites/sg/pdf/2025/08/2025-statistical-review-of-world-energy.pdf) – lokal: sources/A_ei_statistical_review_2025_kpmg.pdf (Welt-Tabelle S. „Total World": 592,22 EJ für 2024)
[Energy Institute Statistical Review 2026 – Datensatzbeschreibung](https://michaelminn.net/tutorials/data/2026-ei-statistical-review.html) – lokal: sources/A_minn_ei2026.md

**Umrechnung:** 600,3 EJ/Jahr ÷ 3,156×10^7 s = **1,90×10^13 W = 19,0 TW**. Bei 8,2 Mrd. Menschen sind das **~2,3 kW pro Person** (thermisch, nicht elektrisch).

*Hinweis zur Methodik:* Die EI zählt Primärenergie bei fossilen Brennstoffen als Heizwert; bei Wind/Solar wird der erzeugte Strom mit einer Substitutionsmethode hochgerechnet. Je nach Zählweise („direct equivalent" vs. „input-equivalent") unterscheiden sich Solar-/Wind-Beiträge um Faktor 2–3 — der Welt-Totalwert schwankt dadurch um einige Prozent. Die 600 EJ sind die offizielle EI-Zahl, nicht die physikalisch „sauberste".

### 1.2 Historisches Wachstum

- Industrialisierung: **~2 %/Jahr im Mittel seit ~1800** (P₀ ≈ 6.000 TWh um 1800). Quelle: [Waste Heat and Habitability, arXiv:2409.06737](https://arxiv.org/html/2409.06737v1) – lokal: sources/A_waste_heat_habitability_2024.md
- Letzte 10 Jahre: **1,4 %/Jahr** (IEEJ, s.o.).
- Die „Verzehnfachung pro Jahrhundert" (2,3 %/a), mit der Tom Murphy rechnet, ist also **etwas schneller als der heutige Trend**, aber im Bereich der historischen Erfahrung.

---

## 2. Die Kardaschow-Rechnung

### 2.1 Originaldefinition (Kardashev 1964)

Kardashev, „Transmission of Information by Extraterrestrial Civilizations", *Astronomicheskii Zhurnal* 1964 (englisch: *Soviet Astronomy* 1964):

| Typ | Definition | Leistung |
| --- | --- | --- |
| **I** | Energiebedarf der Erde **zum Zeitpunkt 1963/64** | **4×10^12 W** |
| **II** | gesamte Strahlung des eigenen Sterns | **4×10^26 W** |
| **III** | gesamte Strahlung der Galaxie (~10^11 Sterne) | **4×10^37 W** |

Kardashev rechnete mit exponentiellem Wachstum: Typ II in ~3.200 Jahren, Typ III in ~5.800 Jahren nach 1964.

Quelle: [Kardashev scale – Wikipedia (engl.)](https://en.wikipedia.org/wiki/Kardashev_scale) – lokal: sources/A_wikipedia_kardashev.md

**Wichtig:** Kardashev Typ I = 4×10^12 W ist *nicht* die Sonneneinstrahlung auf die Erde, sondern der damalige Menschheitsverbrauch. Die heute übliche Definition „Typ I = gesamte auf dem Planeten verfügbare Leistung" ist eine spätere Umdeutung. Für die Erde ist das die absorbierte Sonnenstrahlung: **1,74×10^17 W**.
Quelle: [Kardaschow-Skala – Wikipedia (dt.)](https://de.wikipedia.org/wiki/Kardaschow-Skala) – lokal: sources/A_wikipedia_kardashev_de.md

### 2.2 Sagan-Formel (1973)

Carl Sagan führte in *The Cosmic Connection* (1973) eine kontinuierliche Skala ein, weil die Sprünge um 10–14 Zehnerpotenzen unbrauchbar grob waren:

```
K = (log10(P / 1 W) − 6) / 10
```

Damit ist K = 0 bei 10^6 W (vorindustriell grob), K = 1 bei 10^16 W, K = 2 bei 10^26 W.
Quelle: [Kardaschow-Skala – Wikipedia (dt.)](https://de.wikipedia.org/wiki/Kardaschow-Skala) – lokal: sources/A_wikipedia_kardashev_de.md
Gleichung in der Literatur: [Waste Heat and Habitability, Gl. (17)](https://arxiv.org/html/2409.06737v1) – lokal: sources/A_waste_heat_habitability_2024.md

### 2.3 Der Wert der Menschheit heute

log10(1,902×10^13) = 13,279 → (13,279 − 6)/10 = **0,728**.

**K ≈ 0,73.** (Die deutsche Wikipedia nennt 0,72 für die jüngere Vergangenheit, Anstieg von 0,58 im 20. Jahrhundert — konsistent.)

**Die Inkonsistenz, die man kennen muss:** Sagan kalibriert K = 1 auf 10^16 W. Die physikalische Sonneneinstrahlung auf die Erde (1,74×10^17 W) ergibt nach der Formel aber **K = 1,12**. Und die Sonnenleistung (3,83×10^26 W) ergibt **K = 2,58**, obwohl das per Definition genau Typ II ist. Die Formel und die Typen-Definition passen also nicht exakt zusammen — ein bekanntes Ärgernis. Wer „Typ II = K = 2,0" schreibt, meint 10^26 W, nicht die Sonne. In diesem Dossier: **Typ II = 3,83×10^26 W** (physikalisch), K-Werte nur als Zwischenskala.

### 2.4 Zeit bis Typ II

Faktor 2,01×10^13 (13,30 Zehnerpotenzen). Mit konstantem Wachstum a: t = ln(Faktor)/a.

| Wachstum | Zeit bis 3,83×10^26 W |
| --- | --- |
| 1,0 %/a | 3.060 Jahre |
| 1,4 %/a (aktueller 10-Jahres-Trend) | 2.190 Jahre |
| 1,7 %/a (2025) | 1.800 Jahre |
| 2,0 %/a | 1.530 Jahre |
| 2,3 %/a (Murphy) | 1.330 Jahre |

*Eigene Rechnung auf Basis der obigen Zahlen.* Murphy kommt für 2,3 % auf „1.350 Jahre bis Sonnenleistung" — die kleine Differenz ist Rundung.
Quelle: [Galactic-Scale Energy, Do the Math](https://dothemath.ucsd.edu/2011/07/galactic-scale-energy) – lokal: sources/A_murphy_galactic_energy.md

**Das ist die gute Nachricht:** Ein paar tausend Jahre sind astronomisch nichts. **Die schlechte steht im nächsten Abschnitt.**

---

## 3. Die thermodynamische Mauer: Abwärme

### 3.1 Das Argument

Jede auf der Erde genutzte Energie wird am Ende zu Wärme — Wirkungsgrad hin oder her, am Ende steht immer Reibung, Widerstand, Abgas. Die Erde wird ihre Wärme nur über Strahlung los, und die geht mit T^4:

```
P_ab = 4πR² · σT⁴
```

Bei 19 TW zusätzlicher Heizung ist das nichts. Bei Typ-II-Leistung müsste die Erdoberfläche — kleiner als die Sonnenoberfläche — heißer strahlen als die Sonne. Das ist Murphys Kernaussage:

> „No matter what the technology, a sustained 2.3% energy growth rate would require us to produce as much energy as the entire sun within 1400 years. […] Thermodynamics require that if we generated sun-comparable power on Earth, the surface of the Earth—being smaller than that of the sun—would have to be hotter than the surface of the sun!"

Quelle: [Galactic-Scale Energy, Do the Math](https://dothemath.ucsd.edu/2011/07/galactic-scale-energy) – lokal: sources/A_murphy_galactic_energy.md

Murphys weitere Meilensteine bei 2,3 %/a (Start 12 TW, 2011):
- **275 Jahre:** alles Land mit 20-%-Modulen zugepflastert → ~7.000 TW (600× damals).
- **345 Jahre:** 100 % Wirkungsgrad auf Land.
- **400 Jahre:** „Solar wall" — die gesamte Erdoberfläche (auch Ozeane) liefert die Energie.
- **1.350 Jahre:** Dyson-Sphäre, Sonnenleistung. Murphy: eine 4 mm dünne Hülle in Erdbahn braucht **eine Erdmasse an Material**.
- **2.450 Jahre:** gesamte Galaxie.

### 3.2 Ab welcher Leistung wird Abwärme klimarelevant?

**Flanner (2009), GRL:** anthropogener Wärmefluss 2005 global **+0,028 W/m²** — etwa **1 % des Treibhausgas-Forcings**. Regional: USA +0,39 W/m², Westeuropa +0,68 W/m², Städte >100 W/m².
Quelle: [Integrating anthropogenic heat flux with global climate models (PDF)](https://flanner.engin.umich.edu/wp-content/uploads/sites/544/2021/09/ppr_ener.pdf) – lokal: sources/A_flanner_2009_ahf.pdf

**Lingam et al. (2024):** 2022 ergibt 1,8×10^5 TWh/Jahr über 5,1×10^14 m² → **Q ≈ 0,04 W/m²**, gegen **2,7 W/m²** Treibhaus-Forcing. Also heute ~1,5 %. Die Erwärmung ist **linear** in Q (nicht T^4, weil die Gegenstrahlung dominiert):

> „the increase in global surface temperature is linearly proportional to the extent of waste heat generation"

Und: **bei 1 %/Jahr Wachstum ist die Bewohnbarkeit in ≲1.000 Jahren verloren** — unabhängig davon, ob die Energie aus Sternen, Spaltung oder Fusion kommt. Chaisson (2008) kommt auf **~10 K in 350 Jahren** bei heutigem Trend.
Quelle: [Waste Heat and Habitability, arXiv:2409.06737](https://arxiv.org/html/2409.06737v1) – lokal: sources/A_waste_heat_habitability_2024.md
Original: [Chaisson, Long-Term Global Heating from Energy Usage, Eos 89(28), 2008](https://agupubs.onlinelibrary.wiley.com/doi/abs/10.1029/2008EO280001) – lokal: sources/A_chaisson_2008_eos.pdf (PDF ist ein Scan, Text nicht extrahierbar; die 10-K-Zahl ist über Lingam et al. zitiert, nicht im Original geprüft)

**Eigene Rechnung (Gegenprobe, T_eff = 255 K, S = 240 W/m², T ∝ (S+Q)^0,25):**

| Zusatzleistung | Q (W/m²) | globale Erwärmung |
| --- | --- | --- |
| 19 TW (heute) | 0,04 | +0,01 K |
| 1.000 TW (50× heute) | 2,0 | +0,6 K |
| **1 % der Sonneneinstrahlung = 1.700 TW (91× heute)** | 3,4 | **+1,0 K** |
| 10 % = 17.000 TW (900× heute) | 34 | **+9,7 K** |
| 1,74×10^17 W (gesamte Sonneneinstrahlung, 9.000× heute) | 341 | **+71 K → ~86 °C Mittelwert** |
| 2,2×10^17 W (Oberfläche erreicht 100 °C) | 432 | **Siedepunkt** |

Lesart: **Bei ~1 % der Sonneneinstrahlung (≈1,7×10^15 W, ~90× heute) ist die Abwärme allein so stark wie die gesamte Treibhausgas-Erwärmung heute (+1,3 K).** Bei Typ-I-Leistung ist der Planet ein Backofen. (Die Zeile „gesamte Sonneneinstrahlung" ist eine Obergrenze: sie unterstellt, dass die natürliche Absorption zusätzlich weiterläuft. Realistisch wäre es etwas weniger, an der Größenordnung ändert das nichts.) Das ist der harte Grund, warum Typ II nicht auf der Erde stattfinden kann: die Energie muss **im All** umgesetzt werden (Dyson-Schwarm, Rechenzentren im Orbit, Industrie auf Asteroiden) — nicht nur erzeugt.

*Unsicherheit:* Meine Tabelle rechnet exakt mit T ∝ (S+Q)^0,25; die lineare Näherung von Lingam et al. liefert bei kleinen Q dieselben Werte und bei großem Q etwas niedrigere (z. B. +9,0 statt +9,7 K bei 34 W/m²). Cloud- und Eis-Albedo-Rückkopplungen sind in keiner dieser Abschätzungen enthalten; sie können das Ergebnis in beide Richtungen um Faktoren verschieben, nicht um Größenordnungen.

---

## 4. Fusion — die Flaschenhälse im Detail

Fusion ist die naheliegende Antwort auf „19 TW ohne CO₂". Sie hat fünf unabhängige Engpässe, die alle gleichzeitig gelöst werden müssen.

### 4.1 Tritium: der Engpass, der ein Datum hat

- **Weltvorrat zivil genutzt: ~25 kg** (2024), überwiegend Kanada aus CANDU-Reaktoren.
- **Produktion:** CANDU weltweit **~2 kg/Jahr** (130 g pro GWe und Vollastjahr). US-Produktion ~2 kg/Jahr, aber **komplett für Waffen** reserviert.
- **Verbrauch:** **55,8 kg Tritium pro 1.000 MW Fusionsleistung und Jahr** (ITER-Handbuch). Ein 1-GWe-Kraftwerk (~2,5 GW Fusion bei 40 % Wirkungsgrad) bräuchte also **~140 kg/Jahr** — das **5,6-fache des gesamten Weltvorrats pro Jahr**.
- **Halbwertszeit 12,3 Jahre** → 5,5 %/Jahr Schwund, jede Lagerhaltung ist ein Verlustgeschäft.
- **Preis:** 25–30 Mio. €/kg (OPG); aus CANDU-Detritiation ~158 Mio. €/kg; aus Bestrahlungszielen (TPBAR) 80–130 Mio. $/kg.
- ITER-Handbuch wörtlich: es gibt Szenarien, in denen **nach ITER nicht genug Tritium für die nächste Generation** da ist („Tritium Window"). Deshalb: **Tritium-Selbstversorgung (TBR > 1) ist Pflicht** — und die ist noch nirgends demonstriert.

Quellen:
[Tritium: A Few Kilograms Can Make or Break Nuclear Fusion (Kleinman Center)](https://kleinmanenergy.upenn.edu/commentary/blog/tritium-a-few-kilograms-can-make-or-break-nuclear-fusion) – lokal: sources/A_tritium_kleinman.md
[ITER Engineering Basis Handbook, Vol.1 Ch.9 „Gaps to fill beyond ITER" (PDF)](https://www.iter.org/sites/default/files/media/2026-02/vol.1_ch.09_gaps_to_fill_beyond_iter_e5ynb7.pdf) – lokal: sources/A_iter_handbook_ch9_tritium.pdf (Zitat S. 23–24)

*Quellenkonflikt:* Eine Modellierungsstudie (ScienceDirect 2026) nennt CANDU-Lagerbestände, die auf **35–48 kg** peakten und >28 kg Defizit bis 2054. Die Größenordnung (Dutzende kg) stimmt, die genaue Zahl nicht. Nicht auflösbar ohne Zugriff auf die Studie.

### 4.2 Lithium-6: „worldwide production is effectively zero"

Tritiumbrutblankets brauchen je nach Design **angereichertes Lithium-6**. Natürliches Lithium ist nur zu **7,4 %** Li-6. ITER-Handbuch wörtlich:

> „lithium-6 is an export-controlled commodity and worldwide production is effectively zero."

Dazu kommt: viele Blanket-Konzepte brauchen **Beryllium** als Neutronenmultiplikator — „the former (beryllium) is not [abundant/cheap/geographically widespread]".
Quelle: [ITER Engineering Basis Handbook, Ch. 9.7.2](https://www.iter.org/sites/default/files/media/2026-02/vol.1_ch.09_gaps_to_fill_beyond_iter_e5ynb7.pdf) – lokal: sources/A_iter_handbook_ch9_tritium.pdf

### 4.3 Materialien unter 14-MeV-Neutronen

- ITER: **1–3 dpa** Lebensdosis. Ein DEMO/Kraftwerk: **20–50 dpa** — Faktor 10–20 mehr. (Die DONES-Quelle schreibt „more than two orders of magnitude"; ihre eigenen Zahlen auf derselben Folie ergeben 7–50×. Ich nehme die Zahlen, nicht die Formulierung.)
- Es gibt **keine** unter Fusionsspektrum bis 20–50 dpa qualifizierte Strukturlegierung. Deshalb baut man die Bestrahlungsanlage **IFMIF-DONES** (Granada, Spanien): 5-MW-Deuteronen-Linac, 125 mA CW, Neutronenquelle für Materialtests.
- Stand 08/2026: **Bauphase**, Baubeginn am Hauptgebäude „in wenigen Wochen", Beschaffung des Linacs läuft, **erste Vorbetriebstests vor Ort 2028**.

Quellen:
[Overview and Current Status of the IFMIF-DONES Accelerator Systems, LINAC2026 (PDF)](https://indico.jacow.org/event/117/contributions/15405/attachments/2544/9176/WE1A002-Ivan_Podadera.pdf) – lokal: sources/A_dones_linac2026.md
[IFMIF-DONES – Fusion for Energy](https://fusionforenergy.europa.eu/ifmif-dones)

**Konsequenz:** Materialdaten für ein Kraftwerk kommen frühestens **Anfang der 2030er** — und dann beginnt die Qualifizierung, nicht die Kommerzialisierung.

### 4.4 HTS-Supraleiterband (REBCO)

- **Weltproduktion: ~3.000 km/Jahr** (12 mm Breite) beim Weltmarktführer Faraday Factory; Größenordnung 3.000–7.500 km/Jahr insgesamt je nach Zählweise (4-mm-Äquivalent).
- **SPARC allein braucht ~10.000 km** — also **drei Jahre Weltproduktion** für eine einzige Demo-Maschine. CFS hat laut SCSP-Bericht „nearly all" davon aufgekauft.
- **Preis:** von **384 $/kA-m** (SuperPower-Baseline 2012) auf **zweistellige $/kA-m** bei Tonnen-Bestellungen gefallen; Marktvolumen 2025 ~172 Mio. $.
- **CFS–Fujikura-Vertrag Sept. 2026: >10.000 km** für die ARC-Kraftwerke. Proxima plant 20.000 km (Alpha) + 40.000 km (Stellaris).
- Faraday Factory: „die Fusionsprototypen bis Netzanschluss brauchen ~300.000 km HTS".

Quellen:
[Fusion Supply Chain Report (SCSP, Dez 2025, PDF)](https://www.scsp.ai/wp-content/uploads/2025/12/Fusion-Supply-Chain-Report.pdf) – lokal: sources/A_fusion_supply_chain_2025.pdf
[REBCO Superconducting Tape for Fusion Magnets Market 2026](https://growthmarketreports.com/report/rebco-superconducting-tape-for-fusion-magnets-market) – lokal: sources/A_rebco_market.md

*Hinweis:* Die Marktzahlen stammen von einem Marktforschungsportal, nicht von Primärstatistik; die 3.000 km/Jahr stehen aber unabhängig im SCSP-Bericht. Als Spanne: 3.000–7.500 km/Jahr.

### 4.5 Zeitpläne (Stand 2026)

**ITER** (neue Baseline, vom Council Nov 2024 bestätigt):
- 2033–2034 integrierte Inbetriebnahme
- **2034 Start Research Operation** (Wasserstoff/Deuterium-Plasmen)
- 2036 volle magnetische Energie
- **2039 Start Deuterium-Tritium-Betrieb**
- Ziel: Q = 10, 500 MW Fusionsleistung aus 50 MW Heizleistung — **kein Strom**, keine Umwandlung.

Quelle: [ITER – Few lines (Baseline-Update)](https://www.iter.org/few-lines) – lokal: sources/A_iter_baseline.md

**CFS SPARC:** Montage ~80 % (Q2 2026); erster Plasma Ende 2026/2027, Q > 1 für Ende 2027 geplant; ARC (kommerziell) „early 2030s".
Quellen: [How CFS will rev up our SPARC tokamak](https://blog.cfs.energy/how-cfs-will-rev-up-our-sparc-tokamak-for-its-q1-fusion-moment/) – lokal: sources/A_sparc_cfs.md (2.11.2026, kein Datum für Q>1 genannt — nur „bald"); CFS-Investor-Update Q2 2026 (nicht lokal gespeichert, nur als Suchsnippet: „assembly 80% complete").

**Helion:** PPA mit Microsoft (Mai 2023) über **50 MW, Ziel 2028**. Im Sept. 2026 hat Helion die Aussage „Strom 2028" von der Website entfernt; Public-Affairs-Direktorin: *„We will not, in no universe, have 50 megawatts hit full operation in 2028"* — Vollast **2029 oder 2030**. Polaris erreichte Feb. 2026 messbare D-T-Fusion und 150 Mio. °C, aber „electricity, not net electricity".
Quelle: [Helion Energy: Full Guide to Polaris, Orion, and Microsoft PPA](https://www.insidedeeptech.com/helion-energy-polaris-orion-fusion-full-guide/) – lokal: sources/A_helion_guide.md (zitiert Axios Seattle vom 28.09.2026; Axios selbst liefert 403)

**Ehrliche Einordnung:** Von 1950 bis 2026 war kommerzielle Fusion „30 Jahre entfernt". 2026 gibt es erstmals private Maschinen mit D-T-Plasma und Q>1-Ambitionen — aber **kein einziges Gerät hat je Strom ins Netz gespeist, und keine Anlage hat je Tritium gebrütet.**

---

## 5. Solar und Netz — die Flaschenhälse der einzigen Technologie, die schon skaliert

### 5.1 Zubau und Lernkurve

- **2025: ~690 GW** neu installiert (IEA-PVPS, Sept. 2026); kumuliert **2,96 TW**. Vorläufige Zahl im Juni 2026: 664 GW — die Differenz ist Revision.
- **China: 415 GW (60 %)** des Weltzubaus; Indien 54 GW, USA 43 GW, Deutschland 18 GW; EU zusammen 68 GW.
- **Swanson's Law: −20 % Modulpreis pro Verdopplung** der kumulierten Produktion (~−75 % pro Dekade). Die Lernkurve ist real und schnell — Solar ist **nicht** durch Kosten begrenzt.

Quellen:
[Global solar additions hit 690 GW in 2025 (pv magazine)](https://www.pv-magazine.com/2026/09/28/global-solar-additions-hit-690-gw-in-2025) – lokal: sources/A_pvmag_690gw.md
[Swanson's law – Wikipedia](https://en.wikipedia.org/wiki/Swanson%27s_law) – lokal: sources/A_swanson.md

**Eigene Rechnung zur Größenordnung:** 19 TW thermisch heute. Voll elektrifiziert mit Wärmepumpen (Faktor ~2,5) braucht man ~7,6 TW elektrisch dauerhaft; bei 22 % Kapazitätsfaktor sind das **~35 TWp installiert** = 35.000 GW. Bei 690 GW/Jahr wären das **~50 Jahre** — nur um den *heutigen* Verbrauch zu decken, ohne Wachstum. (Bei 2 %/Jahr Wachstum verschiebt sich das Ziel während des Baus.)

### 5.2 Materialengpässe (die harten Zahlen)

Die IEA-PVPS-Materialflussstudie 2026 rechnet: bei sehr hohem Ausbau könnte die PV-Nachfrage **40 % der Weltsiliziumproduktion, 44 % des Silbers und 25 % des Kupfers** binden.

| Material | Zahl | Quelle |
| --- | --- | --- |
| Silber pro GW | **~6,8 t/GW** (4.698 t PV-Silber / 690 GW, 2025) — Ziel <5 mg/W bis 2027 | World Silver Survey 2026 |
| PV-Silbernachfrage 2025 | **151,0 Moz = 4.698 t** (2024: 186,6 Moz; −19 %) | World Silver Survey 2026 |
| Welt-Silberminenproduktion 2025 | **846,6 Moz = 26.331 t** (Marktdefizit −40 Moz) | World Silver Survey 2026 |
| Silberpreis 2025 | **40,03 $/oz** (+42 %), Silber war 2025 **>20 % der Zellkosten** | World Silver Survey 2026 |
| Kupfer | PV allein **7–15 Mt/Jahr** Mitte der 2040er = **30–65 % der heutigen Weltminenproduktion**; kumuliert 2025–2050: 145–280 Mt | IEA-PVPS T12 (2026) |
| Silizium | kumuliert 2025–2050: 60–120 Mt Solarsilizium; Peak 3–6 Mt/Jahr gegen ~3 Mt heutige Kapazität | IEA-PVPS T12 (2026) |
| Indium | kumuliert 60.000–160.000 t — **über** den bekannten Reserven (50.000 t) | IEA-PVPS T12 (2026) |

Quellen:
[World Silver Survey 2026 (PDF)](https://silverinstitute.org/wp-content/uploads/2026/04/World-Silver-Survey-2026.pdf) – lokal: sources/A_world_silver_survey_2026.pdf
[IEA-PVPS T12: Material Flows for Silicon-based PV (PDF)](https://iea-pvps.org/wp-content/uploads/2026/09/IEA-PVPS-T12-34-2026-EXEC-SUMM-Material-Flows-PV.pdf) – lokal: sources/A_iea_pvps_material_flows_2026.pdf

**Der Silber-Knoten in einer Zeile:** 1 TW PV braucht bei 5 mg/W **5.000 t Silber** = **19 % der Jahresweltproduktion**. Für 35 TWp (siehe oben) wären das **175.000 t** — bei 26.331 t/Jahr Förderung und bereits bestehendem Defizit. Silber ist der Grund, warum die Industrie mit Hochdruck auf Kupfermetallisierung (<1 mg/W) wechselt.

### 5.3 Konzentration: ein Land

China produzierte 2024 **93,2 % des Polysiliziums, 96,6 % der Wafer, 92,3 % der Zellen, 86,4 % der Module** — und installierte 2025 60 % der Weltkapazität selbst.
Quelle: [China's Solar Industry Is in Upheaval (CSIS)](https://www.csis.org/analysis/chinas-solar-industry-upheaval-effects-will-be-global) – lokal: sources/A_csis_china_solar.md

Das ist kein Preisproblem (China ist billig), sondern ein **Verfügbarkeitsproblem bei Sanktionen/Handelskonflikt**: Wer 96 % der Wafer liefert, kann die Energiewende jedes anderen Landes in einem Jahr anhalten.

### 5.4 Das Netz: der teuerste und langsamste Teil

**Netzanschluss-Warteschlangen (USA, LBNL „Queued Up", Ausgabe Dez. 2025, Daten bis Ende 2024):**
- **~2.290 GW** aktiv in der Warteschlange (1.400 GW Erzeugung + 890 GW Speicher).
- Nur **19 % der Projekte (13 % der Kapazität)** von 2000–2019 erreichten je Commercial Operation.
- Typische Dauer Antrag → Netzbetrieb: **55 Monate (2024)**, 36 Monate (2015), **22 Monate (2008)**.

Quelle: [Queued Up: 2025 Edition (PDF, LBNL)](https://emp.lbl.gov/sites/default/files/2025-12/Queued%20Up%202025%20Edition%20-%2012.15.2025.pdf) – lokal: sources/A_lbnl_queued_up_2025.pdf

**Transformatoren:**
- Mittlere Lieferzeit Leistungstransformatoren: **128 Wochen (Q2 2025, Wood Mackenzie)**.
- Generator-Step-Up-Transformatoren: **>160 Wochen (Q1 2026)**.
- Vor der Pandemie: **30–60 Wochen**.

Quelle: [Transformer lead times 2026 – Tracker](http://transformerleadtimes.com/?class=dist) – lokal: sources/A_transformer_leadtimes.md (aggregiert Wood-Mackenzie-Daten)

**Investitionen (IEA World Energy Investment 2026):**
- Energieinvestitionen gesamt 2026: **3,4 Billionen $** (+5 %).
- **Netze: ~550 Mrd. $ in 2026, +20 % ggü. 2025** — laut IEA ein „rebalancing", weil die Netze jahrelang hinter der Erzeugung zurückhingen.
- Erneuerbare Stromerzeugung: ~665 Mrd. $/Jahr, davon Solar 365 Mrd. $.

Quelle: [World Energy Investment 2026 (IEA, PDF)](https://iea.blob.core.windows.net/assets/64594543-cf6e-4fd9-8238-d3cae35daf48/WorldEnergyInvestment2026.pdf) – lokal: sources/A_iea_wei_2026.pdf

**Eigene Größenordnungsrechnung:** Um 35 TWp Solar anzuschließen, braucht man grob das **10- bis 20-fache** der heutigen Übertragungskapazität. Bei 550 Mrd. $/Jahr Netzinvestition und ~50 Jahren Bauzeit ist das knapp machbar — aber nur, wenn die Lieferkette (Kupfer, Transformatoren, Kabel) mitspielt, und Kupfer ist genau der Punkt aus 5.2.

---

## 6. Kernspaltung — kurz, weil sie den Boden bildet

Spaltung ist die einzige CO₂-arme Grundlast, die heute in GW skaliert. Ihre Engpässe sind politisch, nicht physikalisch:

- **Anreicherung:** Weltkapazität **68.076 tSWU/Jahr (2025)**. **Rosatom allein 29.133 tSWU = 42,8 %**, Urenco 25,4 %, CNNC 20,3 %, Orano 11,0 %. Russland + China zusammen **63 %**. Vier Firmen (Rosatom, Urenco, CNNC, Orano) halten ~99 %. Spotpreis Aug. 2026: **200 $/SWU**.
- **HALEU** (5–20 % U-235, nötig für die meisten SMR-Konzepte): Die USA haben bis Mitte 2026 insgesamt **~1.900 kg** im Demonstrationsbetrieb erzeugt (Centrus, Piketon). Kommerzielle Kapazität: **12 t/Jahr ab 2029** (900 Mio. $ DOE-Vertrag). Die Ausnahmegenehmigungen für russische Importe laufen **spätestens 01.01.2028** aus — **~1 Jahr Lücke**.

Quellen:
[Who enriches uranium (NuclearChain, Daten Aug. 2026)](https://www.nuclearchain.net/fuel/enrichment) – lokal: sources/A_enrichment_nuclearchain.md
[SMR Buyers Face a Fuel Supply Still Under Construction](https://www.environmentenergyleader.com/articles/45474-smr-buyers-face-a-fuel-supply-still-under-construction) – lokal: sources/A_haleu_eel.md

**Einordnung:** Spaltung kann die 19 TW nicht tragen (Uranressourcen, Wärmesenken, Proliferation), aber sie ist der Puffer, der die Fusion-Zeit überbrückt — und genau dieser Puffer hat einen 43-%-Abhängigkeits-Knoten.

---

## 7. Flaschenhälse

Reihenfolge nach Härte (5 = praktisch unüberwindbar ohne neue Physik/Infrastruktur, 1 = lösbar mit Geld und Zeit).

### F1 — Thermodynamik der Erdoberfläche (Härte 5)
**Warum:** Jedes auf der Erde verbrauchte Watt wird Wärme, und die Erde kann nur über 4πR² abstrahlen. Bei ~1 % der Sonneneinstrahlung ist die Abwärme so groß wie die gesamte Treibhausgas-Erwärmung; bei Typ-I-Leistung liegt der Mittelwert bei ~86 °C.
**Harte Zahl:** +0,04 W/m² heute gegen 2,7 W/m² Treibhausforcing; **+9 K bei 10 % der Sonneneinstrahlung (17.000 TW)**; Bewohnbarkeit verloren in **≲1.000 Jahren bei 1 %/a**.
**Löst:** Nur Verlagerung ins All — Dyson-Schwarm, Orbit-Rechenzentren, Mond-/Asteroidenindustrie. Kein Kühlturm der Welt hilft gegen eine Kugel, die ihre Wärme abstrahlen muss.

### F2 — Tritium (Härte 5)
**Warum:** D-T-Fusion verbrennt Tritium, das es nicht gibt; die Bruttechnologie (TBR > 1) ist nirgends demonstriert, und ohne sie ist jedes Kraftwerk nach Jahren leer.
**Harte Zahl:** Weltvorrat **~25 kg**; Verbrauch **55,8 kg pro 1.000 MW_f·Jahr**; Produktion **2 kg/Jahr** aus CANDU; Halbwertszeit 12,3 a.
**Löst:** Brutblankets mit Li-6 (Produktion heute „effectively zero"), Beryllium-Multiplikatoren, oder D-D/D-He3-Konzepte (Helion) — alle unbewiesen.

### F3 — Werkstoffe unter 14-MeV-Neutronen (Härte 4)
**Warum:** Kein Strukturmaterial ist bei 20–50 dpa im Fusionsspektrum qualifiziert; die Testanlage dafür ist im Bau.
**Harte Zahl:** ITER **1–3 dpa**, DEMO **20–50 dpa**; IFMIF-DONES erste Vorbetriebstests **2028**, Volllast später.
**Löst:** DONES-Daten ab ~2030, danach 10–20 Jahre Qualifizierung — oder Verzicht auf hohe Wandlast (größere, teurere Reaktoren).

### F4 — HTS-Band (Härte 3)
**Warum:** Kompakte Fusionsmaschinen leben von REBCO-Magneten; die Weltproduktion ist für eine Handvoll Maschinen ausgelegt.
**Harte Zahl:** **~3.000 km/Jahr** Weltproduktion (Weltmarktführer) gegen **10.000 km für SPARC allein**; ~300.000 km für eine Prototypflotte; Preis 384 → zweistellige $/kA-m seit 2012.
**Löst:** Kapazitätsausbau (MetOx 193,7 Mio. $, Niedersachsen ~140 Mio. €), höhere Stromdichte pro Band, oder Niedertemperatur-Supraleiter (größer, teurer).

### F5 — Silber und Kupfer für Solar (Härte 3)
**Warum:** Die PV-Lernkurve macht Module billig, aber nicht materialarm; Silber ist ein Nebenprodukt der Minenwirtschaft und reagiert kaum auf Preis.
**Harte Zahl:** **~6,8 t Silber/GW** heute (Ziel <5 mg/W); PV bindet bei Hochausbau **44 % des Silbers, 25 % des Kupfers**; Kupfer-PV-Bedarf **7–15 Mt/Jahr** = 30–65 % der Weltminenproduktion.
**Löst:** Kupfermetallisierung (<1 mg/W), Silberrecycling, Perowskit-Tandems (weniger Silber pro Watt), neue Minen (10–20 Jahre Vorlauf).

### F6 — Netz und Transformatoren (Härte 3)
**Warum:** Erzeugung wird in Monaten gebaut, Netze in Jahrzehnten; die Warteschlange ist der eigentliche Flaschenhals.
**Harte Zahl:** **2.290 GW** in US-Warteschlangen, nur **13 % der Kapazität** wird je gebaut, **55 Monate** typische Dauer (2008: 22); Transformatoren **128–160 Wochen** statt 30–60.
**Löst:** Netzausbau (550 Mrd. $/Jahr 2026), bessere Auslastung (Speicher, HVDC), Reform der Anschlussverfahren (FERC Order 2023), örtliche Erzeugung.

### F7 — Chinesische Konzentration der Lieferkette (Härte 2)
**Warum:** Kein physikalisches Limit, aber ein geopolitischer Schalter: ein Land kann die Energiewende anderer stoppen.
**Harte Zahl:** **93,2 % Polysilizium, 96,6 % Wafer** (2024).
**Löst:** Diversifizierung (Indien, USA, EU), Handelsabkommen — dauert 5–10 Jahre und ist primär politisch.

### F8 — Anreicherung und HALEU (Härte 2)
**Warum:** Spaltung ist der Puffer, aber der Brennstoff-Kreislauf hängt an Russland, und SMRs brauchen HALEU, das es kaum gibt.
**Harte Zahl:** **42,8 % der Weltanreicherung bei Rosatom**; US-HALEU **1,9 t kumuliert**, **12 t/Jahr ab 2029**, russische Ausnahmen enden **01.01.2028**.
**Löst:** Centrus/General Matter/Orano-Ausbau, Uran aus Australien/Kanada/Kasachstan, Wiederaufarbeitung.

---

## 8. Was unsicher ist (Transparenz)

1. **EI-Primärenergie-Methodik:** 600 EJ sind die offizielle Zahl; je nach Bewertung von Wind/Solar schwankt der Wert um einige Prozent. Für K auf der zweiten Nachkommastelle unerheblich.
2. **Chaisson-Zahlen:** Das Eos-PDF ist ein Scan ohne Textebene; die „10 K in 350 Jahren" stammen aus der Sekundärzitierung bei Lingam et al. (2024). Die Größenordnung ist durch die eigene T^4-Rechnung gestützt.
3. **Silber pro GW:** 6,8 t/GW ist aus Gesamtnachfrage/Zubau abgeleitet, nicht aus einer Zellmessung; die Streuung zwischen Technologien (PERC/TOPCon/SHJ) ist groß (Hallam et al. 2023: 90–240 mg/Zelle).
4. **China-Zubau:** 415 GW (IEA-PVPS global) vs. 316,57 GW (IEA-PVPS China National Survey) — vermutlich AC/DC-Umrechnung. Nicht aufgelöst.
5. **HTS-Produktionsmenge:** 3.000 km/Jahr (SCSP, Faraday Factory) vs. 7.500 km/Jahr (Marktbericht, 4-mm-Äquivalent). Spanne angegeben.
6. **Typ-II-Definition:** 4×10^26 W (Kardashev, gerundet) vs. 3,83×10^26 W (heutige Sonnenleuchtkraft). 0,4 % Unterschied, irrelevant.
7. **Kardaschow-Skala vs. Sagan-Formel:** inkonsistent (siehe 2.3). Wer K = 2,0 als „Typ II" bezeichnet, meint 10^26 W, nicht die Sonne.
