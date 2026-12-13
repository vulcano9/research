# Dossier E — Erste Prinzipien der Technik und Ökonomie im KI-Zeitalter: Was wird billig, was bleibt knapp?

Stand 13.12.2026. Kürzel E. Alle Zahlen mit Quelle; Klassiker (Coase 1937, Baumol 1966, Goldratt 1984, Thiel 2014, Wardley, Zwicky, Shannon) sind als Theorie ohne Primär-URL genannt, wo keine Zahl behauptet wird.

## 0. Kurzfazit

- **Denkleistung ist die am schnellsten deflationierende Ware der Industriegeschichte.** Gleiche Fähigkeit: −47 % pro Quartal = **13× pro Jahr**; bei frisch erreichter SOTA sogar 75× pro Jahr [Quelle: https://epoch.ai/publications/the-plunging-price-of-thought | sources/e_epoch_price.md]. a16z ("LLMflation") kam 2024 auf 10×/Jahr, Epoch 2026 auf 13×, Gundlach et al. 2026 auf 5–10× — die Größenordnung ist robust.
- **Alles Physische verteuert sich relativ dazu.** Netzanschluss, Transformatoren, HBM, Kupfer, Seltene Erden, Genehmigungen und Vertrauen folgen keiner Lernkurve mit zweistelligem Jahresrückgang, sondern Knappheitspreisen.
- **Die Wertschöpfung wandert vom Modell zum Engpass.** Wer ein Modell baut, konkurriert mit 13× Deflation; wer den Engpass besitzt (Strom, Speicher, Daten, Haftung, Zugang), kassiert die Rente.
- **Fähigkeiten wachsen schneller als Deployment.** Theoretische KI-Exposition von Computer-/Mathe-Berufen: 94 %; tatsächlich von Claude bearbeitet: 33 % [Quelle: https://www.worldjobsdata.com/blog/anthropic-labor-market-data-explained | sources/e_anthropic_exposure.md]. Diese 61-Punkte-Lücke ist der eigentliche Markt.
- **Der deutsche Sonderfall:** Energiepreise, Netzanschluss und EnEfG-Pflichten (PUE ≤1,2, 10–20 % Abwärmenutzung, 100 % Ökostrom ab 2027) machen „KI aus Deutschland" zu einem Standort-, nicht einem Modellproblem [Quelle: https://www.gesetze-im-internet.de/enefg/__11.html | sources/e_enefg.md].

## 1. Kostenkurven

### 1.1 Inferenz: Preis pro Million Tokens bei gleicher Fähigkeit
- Gleiche Benchmark-Fähigkeit: **−47 %/Quartal, 13×/Jahr** seit 2023; Mathe 50–52 %/Quartal (16–19×/Jahr), Spiele 39–43 % (7–10×) [Quelle: https://epoch.ai/publications/the-plunging-price-of-thought | sources/e_epoch_price.md].
- Frisch erreichte SOTA-Fähigkeit: 66 %/Quartal = **75×/Jahr**; zwei Jahre später nur noch 32 %/Quartal = 4,7×/Jahr. Preisverfall ist am steilsten, wenn eine Fähigkeit neu ist [ebd.].
- Beispiel: o3 (Jan. 2025) 75 % GPQA Diamond für ~0,30 $/Frage; GPT-5.6 Luna (Mitte 2026) gleiche Leistung für 0,0004 $/Frage = **725× in <18 Monaten** [ebd.].
- Einordnung: Der Preisverfall ist 4× schneller als DNA-Sequenzierung, 6× schneller als Compute, 18× schneller als Lithium-Batterien, 54× schneller als Elektrizität (Jahrhundert bis 1973) [ebd.].
- Absolute Preise 2026: GPT-6 Astra listet 10 $/Mio. Input-Token und 50 $/Mio. Output (Sekundärquelle, nicht in Source-Datei); Spitzenmodelle auf SWE-bench kosten 0,38–5 $/Mio. Input [Quelle: https://llmstiger.com/benchmarks/swe-verified | sources/e_swebench.md].
- **Wichtig:** Der Preis pro Token fällt, die Rechnung pro Aufgabe nicht zwingend — Reasoning-Modelle verbrauchen mehr Tokens, Agenten laufen länger [Quelle: https://epoch.ai/publications/the-plunging-price-of-thought | sources/e_epoch_price.md].

### 1.2 Rechenleistung pro Dollar
- FLOP/s pro Dollar verdoppelt sich alle **2,46 Jahre** (ML-GPUs: 2,07 J.; Top-GPUs: 2,95 J.) = 0,122 Größenordnungen/Jahr [Quelle: https://epoch.ai/publications/trends-in-gpu-price-performance | sources/e_gpu_price.md].
- Das ist **langsamer als der Modellpreisverfall**: Der Fortschritt bei gleicher Fähigkeit kommt überwiegend aus Software, Architektur, Quantisierung und Auslastung, nicht aus Hardware.
- Konsequenz: Hardware ist ein Commodity-Rennen mit 2,5-Jahres-Takt; Software/Algorithmen mit 1-Jahres-Takt sind der schnellere Hebel.

### 1.3 Trainingskosten Frontier-Modelle 2024–2026
- Geschätzte Kosten eines finalen Trainingslaufs [Quelle: https://www.vlsi.kr/en/frontier-model-training-cost-en/ | sources/e_gpt6_cost.md]:
  - GPT-4 (2023): 40–100 Mio. $
  - Gemini Ultra: 30–191 Mio. $
  - Llama 3.1 405B: 60–170 Mio. $
  - Grok 4: ~388 Mio. $
  - GPT-5-Klasse: 200–500 Mio. $
  - Claude Fable 5: 500 Mio.–1 Mrd. $
  - **GPT-6 Astra: ~921 Mio. $** (90 Tage, 100.000 GB200, 9,4e26 FLOPs)
- Epoch: Trainingskosten der größten Modelle verdoppeln sich alle **acht Monate** [Quelle: https://epoch.ai/data-insights/cost-trend-large-scale | sources/e_training_cost.md].
- Alle Zahlen sind Außenschätzungen; je nach Buchhaltung Faktor 2–3 [Quelle: https://www.vlsi.kr/en/frontier-model-training-cost-en/ | sources/e_gpt6_cost.md]. Wer heute ein Frontier-Modell trainieren will, braucht ~1 Mrd. $ pro Lauf — das ist eine Kapital-, keine Ideenfrage.
- Gleichzeitig: **Hyperscaler-Capex 2026 ~700–745 Mrd. $** (Amazon ~220, Alphabet 195–205, Microsoft ~175, Meta 130–145 Mrd.) — Sekundärquellen, nicht als Source-Datei gespeichert; Größenordnung bestätigt den Infrastruktur-Engpass.

### 1.4 Energie
- Rechenzentren: **415 TWh (2024, 1,5 % des Weltstroms) → ~945 TWh (2030) → ~1.200 TWh (2035)**; Wachstum ~12 %/Jahr seit 2017, viermal schneller als Gesamtstrom [Quelle: https://www.iea.org/reports/energy-and-ai/executive-summary | sources/e_iea_energy.md].
- Ein typisches KI-Rechenzentrum verbraucht so viel Strom wie 100.000 Haushalte; die größten im Bau 20× so viel [ebd.].
- **~20 % der geplanten Rechenzentrumsprojekte sind ohne Netzausbau verzögerungsgefährdet**; neue Übertragungsleitungen 4–8 Jahre; Lieferzeiten für Transformatoren und Kabel haben sich in drei Jahren verdoppelt; Gasturbinen mehrere Jahre [ebd.].
- Ein KI-Rechenzentrum ist **10× kapitalintensiver als eine Aluminiumhütte** — Flexibilität (Abregelung) ist teuer [ebd.].
- Preise: keine belastbare deutsche Rechenzentrumsstrompreis-Reihe in dieser Recherche (Lücke).

### 1.5 Solar und Batterien (Wright's Law)
- Solar-PV: **−20 % pro Verdopplung der kumulierten Kapazität**; im letzten Jahrzehnt −90 %; Onshore-Wind −70 %; Batterien >−90 % [Quelle: https://ourworldindata.org/data-insights/solar-panel-prices-have-fallen-by-around-20-every-time-global-capacity-doubled | sources/e_owid_solar.md].
- Batteriepack 2025: **108 $/kWh, −8 % ggü. 2024**, Rekordtief trotz steigender Metallpreise; Stationärspeicher 70 $/kWh (−45 %); BEV 99 $/kWh; LFP 81 $/kWh, NMC 128 $/kWh [Quelle: https://about.bnef.com/insights/clean-energy/lithium-ion-battery-pack-prices-fall-to-108-per-kilowatt-hour-despite-rising-metal-prices-bloombergnef | sources/e_bnef_battery.md].
- Regionale Spreizung: Europa +56 %, Nordamerika +44 % teurer als China (84 $/kWh) [ebd.].
- **Lernrate 20 %/Verdopplung heißt nicht 20 %/Jahr.** Bei ~25–30 % jährlichem Kapazitätswachstum sind das grob 6–8 %/Jahr Kostenrückgang — viel langsamer als KI-Inferenz. (Rechnung des Autors, keine Quelle.)

### 1.6 Roboter (Humanoide)
- Preisband November 2026: **4.900–75.000 $** für die 8 von 117 Modellen mit Listenpreis [Quelle: https://themimic.io/articles/humanoid-robot-price-2026 | sources/e_humanoids.md].
- Unitree R1 AIR 4.900 $, R1 5.900 $; G1 ab 13.500 $; H2 29.900 $; 1X NEO 20.000 $ oder 499 $/Monat; AgiBot X2 25.600 $; UBTECH U1 ab 119.800 RMB [ebd.].
- Tesla Optimus: kein Preis, keine Bestellseite; Ziel 20.000–30.000 $ "at scale" (2024); Produktion in Fremont laut Q3-2026-Update angelaufen [ebd.].
- Figure 03: kein Preis; CEO nennt Miete 300–500 $/Monat für Heimproboten [ebd.].
- **Preisverfall am unteren Ende:** Unitree G1 lag 2024 bei 99.000 RMB (~13.700 $), R1 2025 bei 39.900 RMB (~5.600 $) — Faktor ~2,4 in einem Jahr (Reuters-Zahl nicht als Datei gespeichert; R1-Preis in e_humanoids.md). Vorsicht: andere Ausstattung, kein identisches Gut.
- Der Roboter ist noch **nicht** das billige Gut; der Preisverfall ist real, aber ein bis zwei Größenordnungen von „Consumer-Preis" entfernt.

### 1.7 Genomsequenzierung
- NHGRI-Reihe: 95,3 Mio. $ (2001) → 232.735 $ (2009) → 3.970 $ (2015) → **525 $ (2022, letzter Wert)**; >180.000-fach insgesamt [Quelle: https://seqdesk.org/data/cost-per-genome | sources/e_genome.md].
- **Die Kurve ist seit der 1.000-$-Ära abgeflacht**; Illumina behauptet ~200 $/Genom bei Maximalskalierung (2022, außerhalb der NHGRI-Reihe) [ebd.].
- Lehre: Nicht jede Lernkurve läuft ewig; nach dem technologischen Sprung (2008, NGS) folgt eine Plateauphase. KI-Ideen, die auf „Genomkosten fallen weiter wie bisher" bauen, sind riskant.

### 1.8 Satellitenstarts
- Falcon 9: 69,85 Mio. $ für 22.000 kg = **3.175 $/kg** (Mai 2025); Rideshare 50 kg = 7.000 $/kg; Space Shuttle ~54.500 $/kg [Quelle: https://orbiteconomics.com/cost-to-launch-a-satellite | sources/e_launch.md].
- Starship-Ziel: 100–200 $/kg bei voller Wiederverwendbarkeit (2026 noch nicht erreicht) [ebd.].
- **Der Satellitenbau ist oft teurer als der Start**: CubeSat-Plattform 1U 66.000 $ bis 16U 830.000 $; 200-kg-Plattform 2 Mio. $ [ebd.].
- YC wirbt bereits mit „10.000 Starship-Starts/Jahr" und Startups für eine Welt 100× niedrigerer Startkosten [Quelle: https://ycombinator.com/rfs?batch=Fall%202026 | sources/e_yc_rfs.md].

### 1.9 Lernraten im Vergleich (Ordnung)
| Gut | Tempo | Quelle |
|---|---|---|
| LLM-Inferenz, gleiche Fähigkeit | 13×/Jahr (−92 %) | e_epoch_price |
| GPU FLOP/s je $ | 2× alle 2,5 J (−24 %/J) | e_gpu_price |
| Solarmodul | 20 %/Verdopplung; −90 %/Jahrzehnt | e_owid_solar |
| Batteriepack | −8 %/Jahr (2025); −90 %/Jahrzehnt | e_bnef_battery |
| Genom | Plateau seit der 1.000-$-Ära (993 $ 2019 → 525 $ 2022) | e_genome |
| Satellit (Start) | −94 % seit Shuttle; Starship-Ziel −97 % | e_launch |
| Humanoide | Faktor ~2,4/Jahr am unteren Ende | e_humanoids |

## 2. Fähigkeitskurven

### 2.1 METR-Zeithorizont
- Kombinierte TH1.1+TH2-Suite: **Verdopplung alle 3,61 Monate** (95 %-CI 2,08–6,25), Stand 20.11.2026 [Quelle: https://metr.org/blog/2026-11-20-q4-2026-capability-update | sources/e_metr.md].
- Auf dem verifizierbaren TH2-Subset (ohne TH1.1) sind die Doubling-Zeiten kürzer — konsistent mit einer **jüngsten Beschleunigung**, die im kombinierten Trend versteckt ist [ebd.].
- Modelle erreichen auf Coding-/Optimierungsaufgaben meist Niveau oder mehr als geschulte Menschen; bei 10+ Spezialisten hohe Perzentile, nicht immer Spitze [ebd.].
- **Grenze:** Ohne klares empirisches Feedback (langsame Rückkopplung, Generalisierung) haben Agenten schlechteres Urteil als Experten; Modell-Richter überschätzen Outputs starker Modelle [ebd.]. Genau das ist die Schwachstelle für Geschäftsideen, deren Qualität sich erst in 2 Jahren zeigt.
- METR hält „drastische AI-R&D-Beschleunigung in den nächsten Jahren" für nicht ausschließbar [ebd.].

### 2.2 SWE-bench
- SWE-bench Verified, 13.12.2026: Spitze **83,5 %** (Claude Opus 4.7 max), Median der 73 Modelle 56,4 % [Quelle: https://llmstiger.com/benchmarks/swe-verified | sources/e_swebench.md].
- Der Sprung auf >80 % innerhalb von drei Jahren (2023–2026) ist der klarste Beleg für die Automatisierung einer konkreten Wissensarbeit; der Startwert lag im einstelligen Prozentbereich (Anfangswert nicht in der Datei).

### 2.3 KI in der Wissenschaft
- **AlphaFold:** 200 Mio. Protein-Strukturen, die experimentell „hunderte Millionen Jahre" gedauert hätten; >3 Mio. Nutzer in >190 Ländern; Nobelpreis 2024 [Quelle: https://deepmind.google/blog/alphafold-five-years-of-impact | sources/e_alphafold.md].
- **GNoME:** 2,2 Mio. vorhergesagte Kristalle, 380.000 „stabil" (2023) — 2026 **umstritten**: eine unabhängige Analyse findet nur 0,010 % exakte Formel-Treffer im ICSD; die 381.000-Zahl ist nicht unabhängig bestätigt; kein Rückzug [Quelle: https://grain64.com/seconddev/articles/gnome-2-2-million-crystals/ | sources/e_gnome.md].
- **Co-Scientist (real-world):** koppelte an einen halbautomatischen CVD-Reaktor, entwarf eine neue MXene-Precursor-Route, ließ MoS2/MoSe2/WS2 in Einzelversuchen wachsen und entwarf eine Inferenz-Architektur, die sechs Frontier-Modelle auf HealthBench schlug [Quelle: https://arxiv.org/html/2608.26701 | sources/e_coscientist.md].
- Muster: KI erzeugt **Kandidaten im Überfluss**; der Engpass ist Synthese, Validierung, Reproduktion — also physische Arbeit und Vertrauen.

### 2.4 Anteil KI-geschriebenen Codes
- Google: **75 % des neuen Codes KI-generiert** (von Ingenieuren reviewt), up from 50 % im Herbst 2025 [Quelle: https://www.theverge.com/tech/917163/google-says-75-percent-of-all-its-new-code-is-ai-generated | sources/e_code_share.md].
- Anthropic: 70–90 % des Codes mit Claude Code (Stand Feb. 2026) [ebd.]; laut S-1 später >90 % (Forbes, nicht als Datei).
- Gleichzeitig sinkt der Preis pro gelöster SWE-bench-Aufgabe (Spitzenmodelle 0,38–5 $/Mio. Input) [Quelle: https://llmstiger.com/benchmarks/swe-verified | sources/e_swebench.md].
- **Folge:** Software-Grenzkosten fallen gegen null; der Wert liegt in Distribution, Vertrauen und dem Recht, den Code laufen zu lassen (Haftung, Sicherheit, Compliance).

## 3. Was bleibt knapp (Engpässe)

### 3.1 Energie und Netzanschluss
- Netzanschluss-Queue USA: Median **5,5 Jahre (2025), 6,4 Jahre (2026 bisher)**, jeder vierte ~8,8 Jahre; ~2.000 GW in der Warteschlange [Quelle: https://loadfactorenergy.com/insights/interconnection-wait-times-doubled | sources/e_grid_queue.md].
- IEA: 20 % der geplanten Rechenzentren verzögerungsgefährdet; Transformatoren/Kabel-Lieferzeiten verdoppelt; Leitungen 4–8 Jahre [Quelle: https://www.iea.org/reports/energy-and-ai/executive-summary | sources/e_iea_energy.md].
- Deutschland: EnEfG §11 verlangt für Neubauten ab 1.7.2026 **PUE ≤1,2**, 10 % (2026) / 15 % (2027) / 20 % (2028) wiederverwendete Energie und **100 % Ökostrom ab 2027** [Quelle: https://www.gesetze-im-internet.de/enefg/__11.html | sources/e_enefg.md].
- **Deutschland-These:** Wer in DE ein KI-Rechenzentrum baut, baut faktisch ein Energie- und Wärmenetz-Projekt mit KI-Anhang. Das ist ein Geschäftsmodell (Abwärme, Flexibilität, Standorterschließung), kein Modellwettbewerb.

### 3.2 Chips und HBM
- SK hynix: **HBM-Nachfrage läuft mit doppelter Angebotsgeschwindigkeit**; >50 % der Kapazität langfristig vertraglich gebunden; Rekordquartal [Quelle: https://en.sedaily.com/finance/2026/10/28/sk-hynix-posts-record-quarter-as-hbm-demand-doubles-supply | sources/e_hbm.md].
- Das macht Speicher (nicht nur GPUs) zum Preis- und Zuteilungshebel; wer HBM-Lieferverträge hat, hat einen Burggraben.

### 3.3 Atome, Rohstoffe, Logistik
- Kupfer: Rekordpreise; projiziertes Angebotsdefizit 2035 ~25 % [Quelle: https://www.iea.org/reports/global-critical-minerals-outlook-2026/executive-summary | sources/e_minerals.md].
- Seltene Erden: EU-Preise für Dysprosium/Terbium ~5× China; Gallium ~5×; Germanium ~3×; Chinas Exportkontrollen haben sich seit 2023 verdreifacht (Tarifcodes) [ebd.].
- Magnete: China fertigte 2024 **94 % der weltweiten gesinterten Seltenerd-Magnete**; Exportbeschränkungen April 2025 zwangen Autobauer zu Produktionskürzungen; US-Roboterfertigung muss >65 % der Komponentenkosten lokal haben (ab 2029: 75 %) [Quelle: https://ycombinator.com/rfs?batch=Fall%202026 | sources/e_yc_rfs.md].
- **Folge:** Jede KI-Idee mit physischem Output hat einen Rohstoff- und Zoll-Cap.

### 3.4 Vertrauen und Haftung
- Munich Re aiSure versichert Performance-Warranties, Diskriminierung, IP-Verletzung, Halluzinationen, regulatorische Bussen, Betriebsunterbrechung — für Anbieter und Nutzer [Quelle: https://www.munichre.com/en/solutions/for-industry-clients/insure-ai.html | sources/e_munichre.md].
- Der Markt ist jung und an einzelne Underwriter/Partner gebunden (LiveEO, Sustaind, Mosaic, iTOO) [ebd.].
- **Haftung ist der eigentliche Skalierungsbremser für Agenten:** Wer für eine Kette von 12 Agenten haftet, braucht entweder Versicherung oder eigene Kontrolle. Beides ist knapp.

### 3.5 Aufmerksamkeit
- 10 % aller englischsprachigen Webseiten zeigen KI-Autorenschaft; bei Seiten, die nach ChatGPT erschienen, **über ein Drittel** [Quelle: https://www.pewresearch.org/data-labs/2026/08/20/how-much-of-the-internet-is-written-with-ai/ | sources/e_pew_web.md].
- Angebot an Text explodiert, Aufmerksamkeit nicht. Distribution und Kuratierung werden relativ teurer.

### 3.6 Daten aus der physischen Welt
- Robotik/VLA-Modelle brauchen Trajektorien, keine Webtexte; Teleoperation und Sensorik sind teuer und langsam (qualitativ; in dieser Recherche nicht mit einer belastbaren Zahl belegt) — **(unbelegt)**.
- AlphaFold/GNoME/Co-Scientist zeigen dasselbe Muster: Rechen-Kandidaten im Überfluss, Nasslabor-Validierung als Nadelöhr [Quellen: e_alphafold, e_gnome, e_coscientist].

### 3.7 Genehmigungen
- Netzanschluss ist der harte Genehmigungs-Proxy: 4–8 Jahre Leitungen, 5,5–6,4 Jahre Queue [e_iea_energy, e_grid_queue].
- Deutsche Rechenzentren brauchen bei Notstromaggregaten >1 MW regelmäßig eine BImSchG-Genehmigung; Bauleitplanung dauert typisch 18–36 Monate (Sekundärquelle, nicht als Datei) — **Genehmigungsdauer > Modellgeneration**.

### 3.8 Menschliche Präsenz
- Baumol-Zerlegung: KI verbilligt den kodifizierbaren Teil von Dienstleistungen; **„presence work"** (Fürsorge, Vertrauen, Rechenschaft, menschliche Erbringung) bleibt teuer und wird relativ teurer, weil der Rest der Wirtschaft produktiver wird [Quelle: https://aibusinessreview.ac/abs/2611.00014 | sources/e_baumol.md].
- Proposition: KI schafft billigere Ersatzdienste, „heilt" aber die menschliche Originallesleistung nicht; neue Aufsichts- und Haftungsarbeit absorbiert viel des Gewinns [ebd.].

### 3.9 Theorie: TOC, Jevons, Baumol, Coase
- **Theory of Constraints (Goldratt 1984):** Der Durchsatz eines Systems wird vom einen Engpass bestimmt; Optimierung anderswo ist Verschwendung. 2026 heißt das: nicht GPU-Flops optimieren, sondern Strom, HBM, Genehmigung, Vertrauen. (Theorie, keine URL.)
- **Jevons-Paradoxon:** Effizienz senkt den Preis pro Einheit und erhöht die Gesamtnachfrage. Indiz: Rechenzentrumsstrom wuchs trotz laufender Effizienzgewinne ~12 %/Jahr und soll sich bis 2030 mehr als verdoppeln [Quelle: https://www.iea.org/reports/energy-and-ai/executive-summary | sources/e_iea_energy.md]. Die Inferenz-Preise fielen 13×/Jahr, der Strombedarf trotzdem — der klassische Rebound.
- **Baumol:** siehe 3.8 [e_baumol].
- **Coase:** Firmengrenze = Koordinationskosten. Agentische KI senkt Integrationskosten von O(n²) auf O(n) und verschiebt die Grenze: „Headless Firm" aus personalisierter Intent-Schicht, dünner Protokoll-Taille und Markt mikro-spezialisierter Agenten; Vorhersage: Firmengrößenverteilung verschiebt sich in wissensschnellen Domänen zu kleinen Firmen [Quelle: https://arxiv.org/pdf/2602.21401 | sources/e_coase.md].
- **Empirie dazu:** Base44, 6 Monate alt, 8 Mitarbeiter, 80 Mio. $ Cash-Verkauf, 189.000 $ Monatsgewinn nach Token-Kosten [Quelle: http://techcrunch.com/2025/06/18/6-month-old-solo-owned-vibe-coder-base44-sells-to-wix-for-80m-cash | sources/e_base44.md]. Ein bestätigtes „One-Person-Unicorn" gibt es Stand November 2026 nicht (Sekundärquellen; nicht als Datei) — **(teilweise unbelegt)**.

## 4. Physik, Chemie, Mathematik als Ideenquelle

- **Landauer-Grenze:** 16-Bit-FLOP-Untergrenze ~5·10⁻²⁰ J; heutige Nvidia-GPUs ~5·10⁻¹³ J/FLOP — **Faktor ~10⁷ Luft** [Quelle: https://arxiv.org/html/2503.09980v2 | sources/e_landauer.md].
- Inferenz auf analogen Substraten kann nahezu reversibel sein (kein thermodynamisches Minimum); Training bleibt in beiden Paradigmen begrenzt [ebd.].
- **Ideenraum:** Energie pro Token ist heute ein Hardware-/Kühlungsproblem, kein Physiklimit. Geschäftsideen: Abwärmenutzung, Flüssigkühlung, Wärmepumpen-Integration, Gleichstromnetze, Lastflexibilisierung. Physikalisch defensibel, weil die 10⁷-Lücke real ist.
- **Wärme:** Rechenzentren werden zu Heizkraftwerken; EnEfG erzwingt 10–20 % Wiederverwendung [e_enefg]. Das ist in DE bereits Pflicht und damit ein Markt mit regulatorischem Rückenwind.
- **Skalengesetze:** Chinchilla (Hoffmann et al. 2022) verschob das Optimum von „mehr Parameter" zu „mehr Daten" — qualitativ; Inference-Time-Scaling (o1/o3) verschob es erneut zu „mehr Denk-Tokens". Folge: Der Preis pro Token ist weniger wichtig als Tokens pro Aufgabe (siehe 1.1). (Theorie.)
- **Potenzgesetze/Pareto:** Märkte, Einkommen, Firmengrößen, Städte folgen schweren Tails; KI senkt Fixkosten und kann den Tail verlängern (mehr Ein-Personen-Firmen) — konsistent mit Coase/Headless-Firm [e_coase].
- **Netzwerkgesetze:** Metcalfe (Wert ~n²), Reed (Gruppen ~2ⁿ) — beide gelten für Plattformen, nicht für Modelle. Wer ein Modell baut, hat kein Netzwerk; wer Marktplatz/Protokoll/Taille baut, hat eins. (Theorie.)
- **Shannon:** Wert einer Information = Überraschung. KI macht Standardtext billig und damit wertlos; teuer bleibt die Information, die niemand sonst hat (proprietäre Daten, Messungen, Zugang). Das erklärt, warum Sensor-, Robot- und Transaktionsdaten knapp bleiben.

## 5. Arbeitsmarkt-Exposition: Wo liegt die Lohnsumme?

- **USA, Szenario:** KI könnte Arbeit im Wert von **1,4 Billionen $/Jahr** übernehmen (18 Mio. FTE) nach aktuellen Fähigkeiten; theoretisch **2,9 Billionen $** (36 Mio. FTE) [Quelle: https://ctl.mit.edu/news/mit-center-transportation-and-logistics-launches-ai-labor-exposure-map-quantifying-14-trillion | sources/e_mit_wages.md].
- 13 % der Arbeitskräfte, aber **16 % der Lohnsumme** sind exponiert — die Exposition konzentriert sich auf gut bezahlte White-Collar-Arbeit [ebd.].
- **Beobachtet vs. theoretisch:** Computer/Mathe 94 % vs. 33 %; Programmierer 74,5 %, Customer Service 70,1 %, Data Entry 67,1 %, Medical Records 66,7 %, Market Research 64,8 % [Quelle: https://www.worldjobsdata.com/blog/anthropic-labor-market-data-explained | sources/e_anthropic_exposure.md].
- **GDPval:** 44 Berufe in 9 Sektoren, die je >5 % zum US-BIP beitragen; Frontier-Modelle verbessern sich „roughly linearly" und nähern sich Expertenqualität; mit menschlicher Aufsicht billiger und schneller als Experten allein [Quelle: https://arxiv.org/html/2510.04374 | sources/e_gdpval.md].
- **Deutschland (IAB):** 2022–2025 Beschäftigung in den zwei am stärksten exponierten Berufsgruppen **+1 %**, in den drei schwächsten **−3 %**; bei 30–39-Jährigen wachsen exponierte Berufe ~6 Prozentpunkte schneller. **Aber:** 20–29-Jährige in stark exponierten Berufen **−3,8 %** vs. −2,6 % in schwachen — der Effekt ist ein Junior-Effekt, kein Jobkiller [Quelle: https://iab-forum.de/ki-als-jobkiller-fuer-berufseinsteiger-entwarnung-mit-vorbehalt | sources/e_iab.md].
- **Einordnung:** Die größte übernehmbare Lohnsumme liegt in Berufen mit beobachteter Exposition von 65–75 % (Programmierung, Support, Datenerfassung, medizinische Dokumentation, Marktforschung) — und dort ist der Engpass nicht Fähigkeit, sondern Haftung, Integration und Kundenvertrauen.
- **Lücke:** Für Deutschland gibt es in dieser Recherche keine belastbare Euro-Lohnsummen-Rechnung (nur Beschäftigungszahlen des IAB). Die US-Zahlen (1,4 / 2,9 Bio. $) sind die beste verfügbare Größenordnung.

## 6. Bestehende systematische Ideenfindung und ihre Grenzen

### 6.1 Klassiker
- **Thiel, „Secrets":** Große Firmen bauen auf Geheimnissen — wahre Dinge, die wenige glauben. Wettbewerb ist für Verlierer; Monopol ist das Ziel. Grenze: „Secret" ist nicht operationalisierbar; die Methode sagt nicht, wo man sucht. (Theorie, Thiel 2014.)
- **Paul Graham:** Nicht Ideen suchen, sondern Probleme — am besten eigene; „live in the future, then build what's missing"; kleine Gruppe mit großem Bedürfnis statt großer Gruppe mit kleinem [Quelle: https://www.paulgraham.com/startupideas.html | sources/e_paulgraham.md]. Grenze: setzt Zugang zur Zukunft (Insider) voraus; in DE ohne Silicon-Valley-Netzwerk schwer.
- **YC RFS:** 13 Ideen (Fall 2026), u. a. Space-Access-Startups, „$15-an-Hour Expert", „Robots Made in America", „LLMs That Write Well", „Plaid for Government Benefits" [Quelle: https://ycombinator.com/rfs?batch=Fall%202026 | sources/e_yc_rfs.md]. Grenze: RFS sind Knappheits-Signale, keine Geheimnisse — Hunderte Teams bewerben sich auf dieselbe Liste.
- **Venture Studios (Atomic, eFounders, Rocket):** Idee + Team + Kapital aus einer Hand; senkt Transaktionskosten, aber skaliert nur mit Repeat-Foundern und internem Kapital. (Theorie, keine URL.)
- **Wardley Maps:** Wertschöpfungskette × Evolution (Genesis → Custom → Product → Commodity); zeigt, wo Differenzierung möglich ist und was commoditisiert. Grenze: qualitativ, keine Zahl; für KI-Bausteine (Modelle, Inferenz) ist die Evolution so schnell, dass Karten veralten. (Theorie.)
- **TRIZ (Altschuller):** 40 Prinzipien (Segmentation, Merging, The other way round, Self-service …) [Quelle: https://www.triz40.com/aff_Principles.htm | sources/e_triz.md]. Grenze: für technische Widersprüche gebaut, nicht für Markt-/Vertrauensprobleme; liefert Varianten, keine Nachfrage.
- **Morphologischer Kasten (Zwicky):** Zerlegt Problem in Dimensionen und kombiniert Ausprägungen; Kreuzkonsistenz eliminiert Unlogisches. Grenze: kombinatorische Explosion, keine Bewertung. (Theorie.)
- **Howard Marks, „Konsens vs. Wirklichkeit":** Zweite-Ebene-Denken — nicht „ist es gut?", sondern „ist es besser, als alle glauben?". Grenze: braucht Urteil über den Konsens; KI kann den Konsens reproduzieren, nicht überschreiten. (Theorie.)

### 6.2 KI-Systeme, die Ideen finden und bewerten
- **Si et al. (ICLR 2025):** 100+ NLP-Forscher, Blind-Review: LLM-Ideen sind **signifikant neuer** als Experten-Ideen (p<0,05), aber **schwächer in Machbarkeit**; LLM-Selbstbewertung versagt, Diversität fehlt [Quelle: https://arxiv.org/html/2409.04109 | sources/e_si_ideas.md].
- **Ideation-Execution-Gap (ICLR 2026):** 43 Experten führten Ideen je >100 h aus; nach Ausführung **fallen LLM-Ideen in allen Metriken stärker** als menschliche, das Ranking dreht sich [Quelle: https://proceedings.iclr.cc/paper_files/paper/2026/hash/78d84ad7c99601a422301e4bdc4274ce-Abstract-Conference.html | sources/e_ideation_gap.md].
  → **Zentrale Warnung für eine Ideenmaschine:** Neue Ideen sind billig und werden von Reviewern belohnt; gute Ideen zeigen sich erst bei Ausführung. Ein System, das nur generiert und bewertet, optimiert auf den falschen Score.
- **MBA-Bench (2026):** multimodal, 30.000 Beispiele, sechs Geschäftskriterien, MLLM-as-Judge; multimodale Agenten schlagen Caption-Baselines um 64–77 %, multimodale Baselines um 26–36 %; Screening (100 Deals pro Investment) ist der Engpass, nicht die Ideenproduktion [Quelle: https://arxiv.org/html/2608.11616 | sources/e_mba_bench.md].
- **Wharton (Girotra/Terwiesch/Ulrich 2023):** ChatGPT lieferte in einer MBA-Klausur mehr und bessere Ideen als Studierende; Ideen waren laut Juroren besser bewertet. (Sekundär; Primärstudie nicht abgerufen.) **(unbelegt)**
- **Fazit:** Es gibt 2026 viele Generatoren und Judges, aber **kein System, das Ideen an Ausführungsergebnissen kalibriert**. Genau diese Kalibrierung wäre der Burggraben einer Ideenmaschine.

## 7. Tabelle: Gut | Preisverfall pro Jahr oder Engpass-Status | Quelle | Folge für Geschäftsideen

| Gut | Preisverfall/Jahr oder Engpass-Status | Quelle | Folge für Geschäftsideen |
|---|---|---|---|
| LLM-Inferenz, gleiche Fähigkeit | −92 %/J (13×); SOTA 75×, nach 2 J. 4,7× | e_epoch_price | Nicht auf Token-Preis wettbewerben; auf Aufgabe/Ergebnis preisen. Preisverfall als Waffe gegen Incumbents nutzen. |
| GPU-Compute (FLOP/s je $) | 2× alle 2,5 J (~−24 %/J) | e_gpu_price | Hardware ist Commodity; nicht in Chips investieren, sondern in Auslastung/Software. |
| Frontier-Training | +150 %/J (2× alle 8 Monate); ~0,9 Mrd. $/Lauf | e_training_cost, e_gpt6_cost | Frontier-Training ist Kapitalgeschäft; für DE nur Finetuning/Spezialisierung sinnvoll. |
| Rechenzentrumsstrom | Engpass: 415→945 TWh bis 2030; 20 % Projekte verzögert | e_iea_energy | Energie, Netz, Abwärme, Flexibilität sind die renditestärksten „KI"-Ideen in DE. |
| Netzanschluss | Engpass: 5,5–6,4 Jahre Median; 2.000 GW Queue | e_grid_queue | Standort mit bestehender Kapazität ist ein Asset; „Power-first"-Startups. |
| HBM/Speicher | Engpass: Nachfrage 2× Angebot; >50 % Kapazität langfristig verkauft | e_hbm | Speicher-Logistik, Zweitmarkt, Rechenzentrums-Refit, Europa-Ansiedlung. |
| Kupfer | Engpass: Rekordpreis; −25 % Angebotslücke 2035 | e_minerals | Recycling, Substitution, Kupfer-Logistik, genehmigungsfreie Minen. |
| Seltene Erden/Magnete | Engpass: EU 5× China; China 94 % Magnete | e_minerals, e_yc_rfs | Magnet-/Motor-/Robot-Supply-Chain in EU; Recycling und zollfreie Alternativen. |
| Solarmodul | −20 %/Verdopplung; −90 %/Jahrzehnt | e_owid_solar | Kein Modulgeschäft; Geschäft mit Installation, Netz, Speicher, Flächen. |
| Batteriepack | −8 %/J (2025); 108 $/kWh; −90 %/Jahrzehnt | e_bnef_battery | Speicher-As-a-Service, Second-Life, Ladeinfrastruktur; Zellfertigung ist China-Spiel. |
| Humanoide Roboter | ~−50 %/J am unteren Ende (abgeleitet; Band 4.900–75.000 $) | e_humanoids | Nicht Hardware, sondern Einsatzdomäne (Pflege, Logistik, Inspektion) und Daten. |
| Genomsequenzierung | Plateau ~525 $; −180.000× seit 2001, aber flach seit ~2019 | e_genome | Nicht auf weiter fallende Sequenzkosten wetten; Wert liegt in Interpretation, Datenschutz, Klinik-Integration. |
| Satellitenstart | 3.175 $/kg (F9); Starship-Ziel 100–200 $/kg | e_launch | Start ist billig, Satellit/Bodenstation/Anwendung teuer — dort liegt die Marge. |
| Vertrauen/Haftung | Engpass: Markt jung, einzelne Underwriter (aiSure) | e_munichre | KI-Haftpflicht, Audit, Zertifizierung, Agenten-Haftungsketten sind weiße Flecken. |
| Aufmerksamkeit | Engpass: >1/3 neuer Webseiten KI-geschrieben | e_pew_web | Kuratierung, Provenienz, „human-made"-Siegel, Distribution. |
| Menschliche Präsenz | Engpass: relativ teurer (Baumol) | e_baumol | Presence-Geschäfte (Care, Trust, Rechenschaft) sind verteidigbar; KI als Backoffice. |
| Codearbeit | SWE-bench 83,5 %; 75–90 % Code KI | e_swebench, e_code_share | Software-Grenzkosten ~0; Wert in Distribution, Sicherheit, Haftung, Betrieb. |
| KI-Ideen selbst | „neu" aber nicht „ausführbar"; Ranking dreht nach Ausführung | e_si_ideas, e_ideation_gap | Ideenmaschine muss Ausführung/Feedback kalibrieren, sonst produziert sie plausible Irrtümer. |

## 8. Überraschungen

1. **Der Preisverfall ist schneller als jede andere Technologie — und trotzdem bleibt die Rechnung hoch.** 13×/Jahr bei gleicher Fähigkeit, aber Reasoning/Agenten verbrauchen mehr Tokens pro Aufgabe; der Preis pro Token ist nicht der Preis pro Ergebnis [e_epoch_price].
2. **Ein Netzanschluss dauert länger als eine Modellgeneration.** 6,4 Jahre Queue (2026) vs. ~18 Monate von GPT-4 (2023) bis GPT-6 (2026): Die physische Welt taktet 4× langsamer als die digitale. Genau daraus entsteht der Infrastruktur-Burggraben [e_grid_queue, e_gpt6_cost].
3. **KI-Wissenschaft produziert Kandidaten, keine Produkte.** GNoME: 2,2 Mio. Kristalle angekündigt, 2026 umstritten (0,010 % exakte Formel-Treffer); Co-Scientist braucht einen CVD-Reaktor und Menschen [e_gnome, e_coscientist].
4. **LLM-Ideen gewinnen den Ideenwettbewerb und verlieren den Ausführungswettbewerb.** Der Si-Effekt („neuer") dreht sich nach Ausführung ins Gegenteil — ein Ideenbewertungssystem ohne Execution-Feedback ist ein Eloquenz-Test [e_si_ideas, e_ideation_gap].
5. **Deutschland: kein Jobkiller, aber ein Junior-Killer.** Beschäftigung in KI-exponierten Berufen insgesamt +1 %, bei 20–29-Jährigen −3,8 % — der Einstieg bricht, nicht der Bestand [e_iab].
6. **Das „One-Person-Unicorn" ist 2026 noch nicht eingelöst.** Base44 (80 Mio. $, 8 Mitarbeiter) zeigt die Richtung, aber ein bestätigtes 1-Personen-Unicorn gibt es nicht; die Coase-These ist plausibel, die Empirie dünn [e_base44, e_coase].
7. **Die Diffusionslücke ist größer als die Fähigkeitslücke.** 94 % theoretisch vs. 33 % beobachtet in Computer-/Mathe-Berufen: Der Engpass ist Einführung, Haftung, Integration — nicht Modellqualität. Das ist der eigentliche Gründungsraum [e_anthropic_exposure, e_mit_wages].
8. **Die Genom-Lernkurve ist ein Warnsignal.** 180.000-facher Preisverfall, dann Plateau seit ~2019 (993 $ → 525 $): Nicht jede Technologie folgt Wright's Law weiter; KI-Ideen, die auf „exponentiell für immer" bauen, sind fragil [e_genome].

## 9. Offene Fragen

- **Jevons quantifizieren:** Wie viel des Inferenz-Preisverfalls landet in mehr Verbrauch statt in niedrigeren Rechnungen? Es fehlt eine belastbare Tokens-pro-Aufgabe-Zeitreihe.
- **Deutschland-Energie:** Wie hoch sind die tatsächlichen Stromgestehungskosten für ein neues KI-Rechenzentrum in DE 2026 (Netzentgelte, Abwärme-Pflicht, EEG)? Keine belastbare Reihe gefunden.
- **Haftung:** Wer haftet bei einer Kette autonomer Agenten? Gibt es 2026 Gerichtsentscheidungen oder nur Produktversicherungen (aiSure)?
- **Ein-Personen-Firmen:** Gibt es eine amtliche Statistik zu Ein-Personen-Unternehmen mit >1 Mio. € Umsatz in DE 2025/2026? Fehlt.
- **Roboterdaten:** Wie groß ist der Datensatz, den ein humanoider Roboter für eine neue Aufgabe braucht (Stunden Teleoperation)? Nur qualitative Aussagen gefunden.
- **METR-Robustheit:** Wie stark ist die 3,61-Monats-Verdopplung durch Benchmark-Sättigung und Aufgabenauswahl getrieben? METR selbst ist unsicher.
- **Ideenbewertung:** Gibt es ein System, das LLM-Ideen an späteren Ausführungsergebnissen kalibriert (nicht nur an Reviewer-Scores)? 2026 offenbar nicht.
- **China-Abhängigkeit:** Wie viel der EU-Roboter-/Speicher-/Magnetchain ist 2026 tatsächlich substituierbar, und zu welchem Preis?
