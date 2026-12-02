# Bauauftrag: bericht.html „USB-Heizpads für Oberschenkel und Hände“

Ziel-Datei: `researches/26.12.02_usb_heizpads_oberschenkel_handschuhe/bericht.html` (eine Datei, offline, kein CDN, kein externes JS/CSS/Font, keine Bilder per `src="sources/…"`).
Fakten: nur aus diesem Vertrag. Nichts erfinden, keine Zahl ergänzen. Eigene Rechnungen heißen im Text „eigene Rechnung“.
Leser: ein Radpendler, der im Winter an Oberschenkeln und Händen friert. Er trägt **nur kurze oder 3/4-Hosen**, nie lange Hosen. Er hat schon eine Lenz Heat Pants 1.0 (knielange Heizunterhose) angeschaut.

## Stil

- CSS-Grundlage 1:1 aus `researches/26.11.27_heizhose_akku_ersatz_groesse_m/bericht.html` (Variablen `--bg --fg --card --muted --accent --line --ok --warn --okbg`, Dark Mode per `prefers-color-scheme`, `main` max 820px, `.box`, `.note`, `details/summary`, `.tablewrap`, `td.win`, `.grid2`, `.pcard`, `.imgbox`, `.pname`, `.pricebig`, `.old`, `.avail`, `.feat` mit `.m`/`.x`, `.fit`, `.shops` mit `a.prim`, `.calc`). Beim Lesen base64 ausblenden: `sed -E 's/base64,[A-Za-z0-9+\/=]{100,}/base64,…/g'`.
- **Nicht übernehmen:** `.fit { border-left:3px … }` (Randstreifen, unslop U24). Stattdessen `.fit` ohne Rand, nur `color:var(--muted)`.
- Bilder: alle aus `work/img/*.jpg` als `data:image/jpeg;base64,…` einbetten (mit Python-Skript `work/baue_bilder.py` o. ä. einsetzen, nicht von Hand). `alt` mit Produktname.
- Einfaches Deutsch, kurze Sätze, du-Form. Fachwort beim ersten Mal erklären, z. B. „Liner (dünner Unterziehhandschuh)“, „Lenkerstulpen (Pogies: Neopren-Taschen, die fest am Lenker sitzen; die Hand steckt darin am Griff)“.
- unslop-ui mit Surface (`.opencode/skills/unslop-ui/SKILL.md`): keine Eyebrows, keine Deko-Nummern 01/02, keine Emojis, keine Gedankenstriche „—“ und kein „ - “ als Gedankenstrich (Bis-Strich „–“ in Spannen ist erlaubt), keine farbigen Randstreifen, keine Deko-Badges, keine Pfeile in Links außer „← Zur Übersicht“, Überschriften in Satzschreibweise und höchstens 5 Wörter wo möglich, keine Floskeln, keine Doppelpunkte zwischen zwei Hauptsätzen. Diagramme ohne Rahmen, direkte Beschriftung statt Legende, Haarlinien. Keine Gradients, keine Animationen außer einfacher `transition` ≤ 150 ms.
- Handy: ab 360 px lesbar. Tabellen in `.tablewrap` (overflow-x:auto). Grids `minmax(0,1fr)`. SVG `width:100%`, feste Höhe in px oder viewBox.
- Shop-Buttons nur mit den Links aus diesem Vertrag, `target="_blank" rel="noopener"`. Keine Links zu Idealo, Galaxus, Metasport, racer1927.com (403) oder Decathlon.

## Aufbau

### 1. Kopf
- `<a class="back" href="../../index.html">← Zur Übersicht</a>`
- `<h1>USB-Heizpads für Oberschenkel und Hände</h1>`
- `.sub`: „Recherche vom 02.12.2026 · Preise und Verfügbarkeit am 02.12.2026 direkt aus den Shops · für Radpendler mit kurzer oder 3/4-Hose“

### 2. `.box` „Kurz gesagt“ (5 Punkte, `<ul>`)
1. Ja, es gibt USB-Heizpads für Beine und Hände. Sie kosten 9–43 € und heizen mit 1,7–10 W. Ein Pad, das für den Oberschenkel gemacht ist und ein Prüfzeichen hat, gibt es aber nicht.
2. Das eigentliche Problem ist der Fahrtwind. Bei 0 °C und 25 km/h fühlt es sich an wie −6 °C. Ein 5-W-Pad ersetzt dann nur 10–20 % der Wärme, die der Oberschenkel vorne verliert (eigene Rechnung). Zuerst Wind abhalten, z. B. mit Rainlegs für 25,95 €, dann wirkt auch ein Pad darunter.
3. Für die Hände wirken Lenkerstulpen (ab 38,99 €) am besten. Winterpendler empfehlen sie fast einhellig. Wer trotzdem Strom will, nimmt einen beheizten Liner mit Heizdraht in den Fingern (ab 104,99 €), kein loses Pad.
4. Eine 10.000-mAh-Powerbank reicht für etwa 5 Stunden bei 5 W. Für 2 × 30 Minuten Pendeln am Tag sind das rund 5 Tage pro Ladung (eigene Rechnung). Trag sie innen, dann bleibt sie warm.
5. Leg ein Pad nie direkt auf die Haut. Viele Pads werden 55–65 °C heiß und haben keine Abschaltautomatik. Der TÜV-Verband warnt: Schon ab etwa 44 °C auf der Haut kann bei mehrstündiger Einwirkung Gewebe geschädigt werden.

Darunter `.note` (1 Satz): „Deine Lenz Heat Pants laufen nicht an einer Powerbank: Der Akku liefert 3,7 V über Druckknöpfe, und die Heizstufen sitzen im Akku. Der günstigste Ersatzakku bleibt das Heat Pack 2.0 für 126,05 €.“ → Satz mit Doppelpunkt umbauen zu zwei Sätzen (unslop 14). Link „Heat Pack 2.0“ auf `../26.11.27_heizhose_akku_ersatz_groesse_m/bericht.html`.

### 3. `<h2>Die Reihenfolge, die wirkt</h2>`
Ein kleines Schichten-Bild als inline-SVG (Höhe ca. 150 px, responsiv): Querschnitt durch den Oberschenkel von innen nach außen, vier waagerechte Bänder, direkt beschriftet:
„Haut“ → „Unterhose (z. B. Lenz Heat Pants)“ → „Heizpad, nie direkt auf der Haut“ → „Kurze oder 3/4-Hose“ → „Winddichte Schicht vorne (z. B. Rainlegs)“; ganz rechts bzw. oben ein Pfeil-Symbol nur als Grafik „Fahrtwind 25 km/h“ (Pfeile in Grafiken sind erlaubt, nicht in Links).
Darunter 3 kurze Absätze (je 1–2 Sätze):
- Zuerst Wind abhalten. In der r/Fahrrad-Diskussion zu kalten Oberschenkeln empfiehlt niemand ein Heizpad; die Antworten sind Beinlinge, Rainlegs, winddichte Regenhose, Winter-MTB-Shorts.
- Dann, falls nötig, ein Pad darunter. 
- Rumpf warm halten hilft auch den Händen (siehe Abschnitt Hände).
Danach `<h3>Windschutz für kurze und 3/4-Hosen</h3>` und 1 Satz: „Winddichte 3/4-Hosen gibt es gerade kaum zu kaufen. Was übrig bleibt, schnallst du über deine kurze Hose.“

Eine `.pcard` in voller Breite (auf Desktop Bild links ~200 px, Text rechts; auf dem Handy untereinander), `.badge.top` „Passt am besten“:
**Rainlegs Regenschutz**
- Bild `img_F1_rainlegs.jpg`; small „Zwei winddichte Beinbahnen an einem Hüftgurt, nur vorne, hinten offen“
- Preis 25,95 € mit `.old` UVP 34,95 € (Rose zeigt „UVP 34,95 €, ab 25,95 €“)
- avail „Rose: geringer Bestand“ · weiterer Shop in der Zeile: „rad-spannerei.de 35,00 €“ (nur Text, kein Button)
- ✓ deckt genau die Vorderseite von Oberschenkel und Knie
- ✓ über jeder kurzen oder 3/4-Hose, auch über einer Heizunterhose
- ✓ wind- und wasserdichtes Ripstop-Nylon mit PU-Beschichtung (5000 mbar), 140 g
- ✓ hinten offen, dadurch weniger Schwitzen; Größen XS–XL
- ✗ gemacht gegen Regen, isoliert selbst nicht. Wärme kommt nur von dem, was darunter liegt.
- fit „**Passt, wenn …** du kurz fahren willst und nur der Fahrtwind vorne stört. Ein Pad passt darunter.“
- Button prim „Rose · 25,95 €“ → https://rosebikes.de/de/p/rainlegs-rainlegs-regenschutz-224540

Tabelle „Andere Wege“ (`.box.tablewrap`), Spalten Produkt | Preis | Deckt | Stand am 02.12. :
| Vaude Men's Drop ¾ Pants (Überhose, Ceplex-Active-Membran, 200 g) | 69,95 € (UVP 85,00 €) | ganzes Bein bis unters Knie | Rose: ausverkauft, Bergfreunde: nicht mehr lieferbar | https://rosebikes.de/de/p/vaude-mens-drop-34-pants-regenhose-2672988 |
| GOREWEAR Shield Windstopper Knielinge (82 g) | 28,90 € (UVP 49,95 €) | Knie und unteres Stück Oberschenkel | laut Shop-Daten ausverkauft | https://biker-boarder.de/gorewear/3164846.html |
| Cube Blackline Knieling (Windschutz-Patch am Knie) | ab 20,97 € | Knie | Verfügbarkeit im Shop prüfen | https://www.bikepalast.com/bekleidung/accessoires/aermlinge-beinlinge/knieling-cube-blackline.html |
Satz darunter: „Knielinge halten das Knie warm, den Oberschenkel nicht. Eine winddichte 3/4-Hose mit Windstopper-Front (früher z. B. GORE C5 3/4) gibt es nicht mehr; Gore Oxygen 3/4 und Castelli Sorpasso RoS Knicker sind ausverkauft. Winddichte Fronten gibt es heute fast nur an langen Hosen, etwa Craft SubZ Wind Bib Tights C3 für 119,95 €, und lang willst du nicht.“ (Craft nur als Text, kein Link-Button; Link im Quellenteil.)

### 4. `<h2>Pads für den Oberschenkel</h2>`
Einleitung 1 Satz: „Ein USB-Pad speziell für den Oberschenkel gibt es nur einmal, ohne Bewertungen. Die anderen sind Knie- oder Allzweck-Pads, die du umfunktionierst.“

`.grid2` mit 2 `.pcard`:

**Karte A, Badge `.badge.top` „Top-Empfehlung“ → Text „Am besten passend“**: Wilgure USB-Heizwickel für Hüfte und Oberschenkel
- Bild `img_A9_usb_hueft_oberschenkel_wickel.jpg`
- small: „Neopren-Wickel mit Klettgurten um Taille und Oberschenkel, USB 5 V“
- Preis 42,69 €
- `.avail`: „Amazon: auf Lager“
- ✓ einziges USB-Pad, das ausdrücklich Hüfte bis Oberschenkel abdeckt
- ✓ 3 Stufen: 46 / 57 / 65 °C, Taste am Band
- ✓ Klettgurte, verrutscht weniger als ein loses Pad (das ist Vermutung → so formulieren: „hält mit Klettgurten statt Gummiband“)
- ✗ keine Wattangabe, keine Bewertungen, keine Abschaltautomatik genannt
- ✗ alle 3 Stufen liegen über 44 °C. Nur über Stoff tragen.
- fit: „**Passt, wenn …** du ein Teil willst, das genau auf dem Oberschenkel sitzt, und es über der Unterhose trägst.“
- Button prim: „Amazon · 42,69 €“ → https://www.amazon.de/dp/B0HR587JXD

**Karte B, `.badge.alt` „Günstig“**: LNGJIN USB-Kniebandage 56 × 24,5 cm
- Bild `img_A2_lngjin_kniebandage.jpg`
- small: „Heizbandage mit Klettverschluss, 6 W, USB“
- Preis 15,59 €
- avail „Amazon: auf Lager“
- ✓ 6 W, 3 Stufen 45 / 55 / 65 °C
- ✓ 56 cm lang. Das reicht, um sie oben um den Oberschenkel zu legen (eigene Einschätzung; Hersteller nennt sie Kniebandage).
- ✓ Steuerkabel 28 cm
- ✗ 3,6 von 5 Sternen (12 Bewertungen); ein Käufer bekam ein defektes Teil, ein anderer spürt die Wärme erst nach 10 Minuten
- fit: „**Passt, wenn …** du das Prinzip erst mal für 16 € ausprobieren willst.“
- Button prim „Amazon · 15,59 €“ → https://www.amazon.de/dp/B0FNJT2X3V

Danach Tabelle „Weitere Pads“ in `.box.tablewrap`, Spalten: Produkt | Preis | Leistung | Temperatur | Größe | Haken. Produktname ist Link zur Shopseite.
| Thermrup Heizpad mit Gummibändern | 34,85 € | 1,67 W (1667 mW), 5 V | bis 60 °C, 3 Stufen | 14 × 23 cm, 200 g | 4,3★ (22); Käufer: Gummiband zu kurz, Stufe 3 auf der Haut zu heiß; nur noch 5 auf Lager | https://www.amazon.de/dp/B0D5GFY6XH |
| Rvluw 4 Kohlefaser-Pads | 14,69 € | 5 W, 5 V/2 A | 40–45 °C | je 6 × 20 cm | keine Gurte, nicht waschbar, nur noch 2 auf Lager | https://www.amazon.de/dp/B0HKN926G9 |
| Ejoyous Pads zum Einnähen | 20,01 € (2 Stück) | keine Angabe | keine Angabe | je 11 × 7 cm | zum Einnähen in eine Hosentasche, keine Temperaturangabe | https://www.amazon.de/dp/B0HLPWDJY7 |

`<details>` „Was rausgefallen ist“ (je 1 Satz):
- Walfront USB-Heizpad, 15,50 € (B078NCMJGL): Hersteller nennt 20–40 Minuten Aufheizzeit, 3,5 W. Auf einem 20-Minuten-Weg kommt kaum Wärme an.
- Tiiyee Mini-Heizgürtel, 8,99 € (B0BGWXW82B): 2,9 von 5 Sternen (48). Käufer: „Absolut nicht brauchbar, Miniklein, Taschentuchgröße“.
- Glovii Heizgürtel GB1U, 79,00 €: gute Angaben (5 W, 34/39/44 °C, 20/14/7 h an 10.000 mAh), aber der Klettverschluss beginnt bei 70 cm Umfang. Für den Oberschenkel zu weit, als Nierenwärmer gut.
- Glovii Heizhose GP1, 149,00 €: Heizzonen an Knien und Lendenbereich, aber eine lange Hose.
- Glovii Heizkissen GB4G, 29,00 €, 10 W: erst ab 16.12.2026 wieder lieferbar.
- Woolala Beinwärmer: nur Netzbetrieb 230 V, nichts fürs Rad.
Links: Walfront/Tiiyee Amazon-dp-URL, Glovii: https://glovii.com/de/product.php?model=GB1U, …=GP1, …=GB4G.

### 5. `<h2>Wie lange hält die Powerbank?</h2>` Laufzeit-Rechner (`.box.calc`)
Eingaben (jede mit sichtbarem `<label for>`):
- Powerbank: `<select>` 5.000 / 10.000 (Standard) / 20.000 / 26.800 mAh
- Pad: `<select>` mit Werten aus den Produkten: „Thermrup 1,67 W“, „Glovii-Gürtel 5 W“, „Rvluw 5 W“ (Standard), „LNGJIN 6 W“, „Tiiyee 10 W“, „Zwei Pads à 5 W = 10 W“
- Wo trägst du die Powerbank: Segment-Buttons oder `<select>` „innen am Körper (100 %)“ Standard, „außen bei 0 °C (83 %)“, „außen bei −10 °C (66 %)“
- Fahrzeit pro Tag in Minuten: `<input type=range>` 10–120, Schritt 5, Standard 60
Formel (eigene Rechnung, so im Text unter dem Rechner nennen): `Laufzeit h = mAh × 3,7 / 1000 × 0,7 × Kältefaktor / Watt`; Tage = Laufzeit h × 60 / Minuten pro Tag (abrunden auf 1 Nachkommastelle).
Ausgabe: 2 Kästchen „Laufzeit am Stück“ (h, eine Nachkommastelle) und „Pendeltage pro Ladung“ (eine Nachkommastelle).
Kontrolle: 10.000 mAh, 5 W, innen → 5,2 h; bei 60 min/Tag → 5,2 Tage.
Erklärsatz darunter (`.note`): „Die Zelle in der Powerbank hat 3,7 V. Beim Umwandeln auf 5 V gehen 25–40 % verloren (Anker: 60–75 % der aufgedruckten Kapazität kommen an), deshalb 70 %. Kältewerte: Battery University. Gegenprobe: Glovii gibt für seinen 5-W-Gürtel 7 h an 10.000 mAh an.“
Zweiter `.note`: „Viele Powerbanks schalten bei kleinem Strom ab. Bei Nitecore liegt die Grenze bei 60 mA. Ein 5-W-Pad zieht etwa 1 A, das ist kein Problem.“

### 6. `<h2>Was bringt ein 5-W-Pad?</h2>` Wärme-Rechner (`.box.calc`, eigene Rechnung)
Einleitung 2 Sätze: „Wie viel Wärme verliert die Vorderseite eines Oberschenkels im Fahrtwind, und wie viel davon ersetzt ein Pad? Die Rechnung ist grob, zeigt aber die Größenordnung.“

Eingaben (jede mit sichtbarem `<label for>`):
- Tempo: `<input type=range>` 10–30 km/h, Schritt 1, Standard 20
- Lufttemperatur: `<input type=range>` −10 bis +10 °C, Schritt 1, Standard 0
- Was du am Bein trägst: `<select>`
  - „nackt“ → clo 0
  - „dünne Hose oder Tight, windstill“ → clo 0,15
  - „dünne Tight im Fahrtwind (Annahme: halbe Isolation)“ → clo 0,075 (**Standard**)
  - „dicke Hose, winddicht (Annahme: volle Isolation bleibt)“ → clo 0,24
- Pad: `<select>` 0 W „kein Pad“ / 1,67 W „Thermrup“ / 5 W (Standard) / 6 W „LNGJIN“ / 10 W „zwei 5-W-Pads“
- Fläche: `<select>` „0,06 m², freier Streifen vorne“ (Standard) / „0,09 m², ganze Vorderseite“

Formel (in JS, und im Text unter dem Rechner als „eigene Rechnung“ zeigen):
```
v_ms   = kmh / 3.6
h_c    = 12.1 * Math.sqrt(v_ms)            // W/(m²·K), ISO 7730
R      = clo * 0.155 + 1 / h_c             // m²·K/W, 1 clo = 0,155
verlust_W = (30 - T_luft) / R * A          // Hauttemperatur fest 30 °C
anteil_%  = pad_W / verlust_W * 100
plus_K    = pad_W / A * R                  // grobe Erwärmung unter dem Pad
```
Ausgaben (3 Kästchen):
- „Wärmeverlust pro Bein“: `verlust_W` in W, 1 Nachkommastelle
- „davon ersetzt das Pad“: `anteil_%`, ganze Zahl, mit `%`
- „wärmer unter dem Pad, grob“: `plus_K`, 1 Nachkommastelle, „+x Grad“ (bei 0 W Pad: „0 Grad“)
Dazu eine waagerechte Balkengrafik (HTML-Divs oder SVG, Höhe ~28 px, kein Rahmen): Gesamtbalken = Verlust, darin ein gefüllter Teil = Pad-Anteil, direkt beschriftet „Pad“ und „Fahrtwind nimmt den Rest“.

Kontrollwerte (Builder prüft sie per Headless-Chrome oder JS-Test, alle 0 °C, 0,06 m², 5 W):
| Tempo | Kleidung | Verlust | Pad deckt | wärmer |
|---|---|---|---|---|
| 20 | nackt | 51,3 W | 10 % | +2,9 |
| 20 | dünn, windstill | 30,9 W | 16 % | +4,9 |
| 20 | dünn im Wind | 38,6 W | 13 % | +3,9 |
| 20 | dick, winddicht | 24,9 W | 20 % | +6,0 |
| 10 | dünn im Wind | 29,4 W | 17 % | +5,1 |
| 30 | dünn im Wind | 44,7 W | 11 % | +3,4 |

Text unter dem Rechner (3 kurze Absätze, kein Fettdruck-Overkill):
- „Ergebnis bei 20 km/h und 0 °C: Ein 5-W-Pad ersetzt 10–20 % von dem, was der Oberschenkel vorne verliert. Eine dicke, winddichte Schicht statt einer dünnen Tight im Wind spart dagegen knapp 14 W pro Bein, so viel wie fast drei 5-W-Pads.“
- „Trotzdem spürst du das Pad. Unter ihm wird es grob 4–6 Grad wärmer, und genau das fühlt sich angenehm an. Mit Windschutz darüber wirkt es am stärksten.“
- `.note` „So ist gerechnet“: „Wärmeübergang im Wind nach ISO 7730 (h = 12,1 · √v), Kleidungswerte in clo nach ASHRAE 55 / ISO 9920 (dünne Hose 0,15 gemessen, dicke Hose 0,24 gemessen), 1 clo = 0,155 m²K/W. Hauttemperatur fest 30 °C. Wie viel Isolation eine dünne Tight im Wind verliert, hängt laut einer Meta-Analyse vor allem an der Luftdurchlässigkeit des Stoffs; die Hälfte ist meine Annahme. Strahlung und Schweiß fehlen, der echte Verlust ist also höher. Eine Radsport-Simulation zeigt, dass die Beine im Fahrtwind zu den Stellen gehören, die am meisten Wärme abgeben.“ Links im Text: ISO 7730 → `sources/C_iso7730_hc_formel.md`, clo-Tabelle → `sources/C_whetherwear_clo_legwear.md`, Meta-Analyse → `sources/C_epmc_havenith_wind_meta.md`, Radsport-Simulation → `sources/C_epmc_defraeye_cyclist_chct.md`.

### 7. `<h2>Hände</h2>`
Einleitung 2 Sätze: „Für die Hände gibt es lose USB-Pads zum Einlegen, aber nur ohne Marke und ohne Angaben. Besser wirken Lenkerstulpen oder ein dünner Heiz-Liner mit Draht in den Fingern.“

`.grid2` mit 2 `.pcard`:

**Karte „Ohne Strom“ (`.badge.top`)**: Bar Mitts Mountain Lenkerstulpen
- Bild `img_D_barmitts_mountain.jpg`; small „Neopren-Lenkerstulpen für gerade Lenker, Loch für Lenkerendspiegel“
- 81,60 €; avail „Amazon: nur noch 17 auf Lager“
- ✓ wasser- und winddicht laut Hersteller, geschlossenzelliges Neopren
- ✓ passt über größere Winterhandschuhe, bleibt offen und steif
- ✓ 4,3 von 5 Sternen (91)
- ✓ kein Akku, kein Kabel
- ✗ teuer; günstiger: ROCKBROS Neopren 38,99 € (3,5★ bei 35 Bewertungen)
- fit: „**Passt, wenn …** du einen geraden Lenker hast und kalte Finger los sein willst.“
- Buttons: prim „Amazon · 81,60 €“ → https://www.amazon.de/dp/B078NJK33V ; „ROCKBROS bei Amazon · 38,99 €“ → https://www.amazon.de/dp/B0BFDWS17K. Kein BIKE24-Button (blockt Prüfung mit 403). 45NRTH Draugenklaw (81,99 € bei BIKE24) nur als Textzeile in den Quellen.

**Karte „Mit Strom“ (`.badge.alt` „Mit Akku“)**: Savior Heat S13 beheizte Unterziehhandschuhe
- Bild `img_B_savior_s13.jpg`; small „Dünner Liner mit Akku in der Stulpe, 7,4 V / 2.200 mAh“
- 104,99 € mit `.old` 139,99 € (Shop zeigt „Normaler Preis 139,99 €“)
- avail „Einzelne Größen ausverkauft, Verfügbarkeit im Shop prüfen“
- ✓ heizt Handrücken und Finger
- ✓ 3 Stufen: niedrig 37,8–45 °C ca. 8 h, mittel 50–55 °C ca. 4 h, hoch 60–65,6 °C ca. 2,5 h (Hersteller)
- ✓ 2 Akkus dabei, kein Kabel zur Jacke
- ✗ nicht winddicht. Braucht einen winddichten Handschuh darüber, eine Nummer größer.
- fit: „**Passt, wenn …** du Strom an den Fingern willst und das Konzept erst günstig testen möchtest.“
- Buttons: prim „Savior Heat · 104,99 €“ → https://saviorheat.de/products/s13-beheizbare-innen-handschuhe

Tabelle „Heiz-Liner und Einlagen im Vergleich“ (`.box.tablewrap`), Spalten Modell | Preis | Wärme sitzt | Akku | Laufzeit | Haken:
| Einlege-Pad 2-in-1 (Amazon, ohne Marke) | 8,84 € | wo du es hinlegst | Powerbank 5 V/2 A über Kabel | keine Angabe | keine Watt-, °C- oder Prüfangabe | https://www.amazon.de/dp/B0G8HMST12 | Bild optional `img_B_amz_handschuh_heizkissen.jpg` klein (max 90 px) in der Zelle oder weglassen |
| Savior Heat S13 | 104,99 € | Handrücken + Finger | 7,4 V, 2.200 mAh, in der Stulpe | 8 / 4 / 2,5 h | nicht winddicht | saviorheat-Link |
| Glovii GLB | 159,00 € | alle Finger | 7,4 V, 2.100 mAh, Kabel zur Jackentasche | 6 / 4 / 2 h bei 34 / 39 / 44 °C | 320 g mit Akku | https://glovii.com/de/product.php?model=GLB |
| BERTschat PRO Dual Heating | 189,95 € | Fingerspitzen, Handrücken und Handfläche | 7,4 V, 2.200 mAh, 2 Akkus | bis 8 h | TÜV Rheinland geprüft; nicht wind- und wasserdicht (Kunde) | https://www.beheizte-kleidung.de/elektrische-unterziehhandschuhe-pro-dual-heating.html |
| Therm-ic Thin Ultra Heat Liner | 200,15 € (UVP 249,95 €) | Fingerspitzen | 3,7 V, 3.600 mAh | 7,5 / 3,5 / 2 h | Akku wirkt wuchtig (Bergzeit) | https://sportfits.de/produkte/therm-ic-thin-ultra-heat-liner-gloves |
| Thermopad Handwärmer (chemisch) | 1,99 € UVP pro Stück | wo du es hinlegst | kein Akku | ca. 12 h | Einweg | https://www.thermopad.de/produkte/handwaermer/ |
Rechnung in `.note` darunter: „2–7 W pro Hand. Das hält eine gut eingepackte Hand warm, eine eiskalte Hand im Fahrtwind wärmt es kaum auf.“ (aus Dossier B: rechnerisch aus Wh ÷ Laufzeit).

Kasten `.box` „Rumpf warm = Finger warm“ mit SVG-Balkendiagramm (4 waagerechte Balken, direkt beschriftet, kein Rahmen, keine Legende, keine Gitterlinien außer einer Haarlinie bei 0):
Fingertemperatur nach 3 h bei −25 °C, je nach Kleidung und Rumpfheizung: 34,9 °C · 31,2 °C · 18,3 °C · 12,1 °C; Fingerfertigkeit sank um 0 / 0 / 26 / 39 %. Beschriftung der Balken: „Bedingung 1“ … „Bedingung 4“ (die Studie nennt die Varianten nur als Kleidung/Heizstufe; nichts dazuerfinden).
Text: „Im Kältelabor saßen 8 Männer 3 Stunden bei −25 °C. Wenn der Rumpf genug Wärme bekam, blieben die Finger fast 35 °C warm. Die Probanden saßen still, auf dem Rad ist es anders. Als Hinweis taugt es: Eine Heizweste kann kalten Fingern mehr helfen als ein dickerer Handschuh.“ Quelle J Appl Physiol 2001 (PubMed 11356812). Zweiter Satz: Eine zweite Studie (−2,2 °C, 12 Männer) fand weniger kalte Hände und Füße mit Rumpfheizung (Sci Total Environ 2023, PubMed 37245814). Wichtig: eine Heizweste auf der Thermopuppe brauchte bei 0 °C 5 W, bei −10 °C 13 W (PubMed 19901001).

`<details>` „Was Winterpendler sagen“: Zitate wörtlich (englisch) mit kurzer Übersetzung:
- „I was using big thick Kombi mittens, and still getting cold fingers and thumbs. A couple of weeks ago, I switched to Pogies, and they are so much more effective. Nice and toasty in -16C.“ (bikeonychus, r/wintercycling)
- „If heated gloves get too hot then hands sweat. Wet gloves freeze.“ (info2manage)
- „Never had luck with heated gloves... they're very expensive and all seem to have some annoying flaw (bad battery, don't get warm enough, not durable, etc.).“ (treemoustache)
- Motorradfahrer r/MotoUK: „the last set I bought were like 9 quid for a rectangular heat pad and wires to run up your legs. Bought the same last year and worked all winter turning them on when I was proper cold.“ (Pegs_on_GhostiesNips) – also: billige Bein-Pads können einen Winter halten.

### 8. `<h2>Wie heiß ist zu heiß?</h2>` interaktive Temperatur-Skala
SVG oder HTML-Leiste 40–70 °C, waagerecht. Darauf:
- Obere Reihe (Haut-Grenzen, Wasserkontakt, Moritz & Henriques): 44 °C → 6 h, 45 °C → 3 h, 50 °C → 5 min, 55 °C → 30 s, 60 °C → 5 s, 65 °C → 2 s, 70 °C → 1 s (bis Verbrennung 3. Grades).
- Untere Reihe (höchste Stufe der Produkte, direkt beschriftet, bei Überlappung versetzt): Glovii-Gürtel 44 °C · Rvluw 45 °C · Walfront 50 °C · Thermrup 60 °C · LNGJIN 65 °C · Wilgure 65 °C · Savior S13 65,6 °C.
- Linie bei 44 °C hervorgehoben: „TÜV: ab etwa 44 °C mehrstündig = Gewebeschaden möglich“.
- Interaktion: Schieberegler „Temperatur am Pad“ 40–70 °C, zeigt darunter die Zeile aus der Tabelle (nächster Wert ≤ eingestellt; unter 44 °C: „In der Tabelle kein Wert. Bei 43–47 °C über lange Zeit droht Toasted-Skin, eine bleibende rotbraune Netzzeichnung (Ärztezeitung).“).
Text darunter (je 1 Satz, keine Liste mit Deko):
- Die Tabelle gilt für heißes Wasser. Ein trockenes Pad durch Stoff wirkt schwächer, aber Druck und jeden Tag dieselbe Stelle machen es schlimmer.
- Brechen Heizdrähte, wird die Stelle heißer als vorgesehen (TÜV). Ein Pad mit plötzlich heißer Stelle nicht mehr benutzen.
- CE ist eine Erklärung des Herstellers. GS-Zeichen oder TÜV-Prüfzeichen bedeuten eine unabhängige Prüfung (Norm DIN EN 60335-2-17). Unter den Pads hier hat keins ein solches Zeichen auf der Seite; der BERTschat-Liner ist TÜV-Rheinland-geprüft.
`.box` „Rückruf“ (normales `.box`, kein Warnrand): „Im November 2026 wurden OCOOPA-Akku-Handwärmer in Deutschland zurückgerufen (Modelle UT3201, UT3053, UT4102, UT3056, UT3042, UT3043, UT3057), weil der Akku überhitzen und brennen kann. In den USA waren es im Juli 1,5 Millionen Geräte: 1.480 Meldungen, 15 Brände, 350 Verbrennungen, ein Todesfall.“ Links: imtest (Rückruf DE), CPSC (US-Rückruf, Text-Link, kein Button).

### 9. `<h2>Sicher tragen</h2>` kurze nummerierte Liste (echte Reihenfolge erlaubt `<ol>`)
1. Pad auf die Unterhose oder Hose legen, nie auf die Haut.
2. Mit der niedrigsten Stufe anfangen (TÜV).
3. Erst nach 5–10 Minuten Fahrt einschalten, bergauf aus.
4. Powerbank in die Innentasche, Kabel unter der Jacke, weg von Kette und Speichen.
5. Nasse Stecker nicht verbinden.
6. Powerbank aus der Kälte erst warm werden lassen, dann laden, nicht unbeaufsichtigt oder nachts auf dem Bett.
7. Nach dem Winter Pad und Kabel ansehen. Tote Zone oder heiße Stelle → weg damit.

### 10. `<details>` „Geht die Lenz-Hose an der Powerbank?“
Tabelle Gerät | Powerbank? | Warum:
| Lenz Heat Pants mit rcB 1200/1800/2000 oder Heat Pack 2.0 | Nein | Akku liefert 3,7 V über Druckknöpfe; Stufen und Schutz sitzen im Akku; Lenz verkauft nur ein USB-Ladegerät, kein Betriebskabel; kein Fremdakku gefunden |
| Alpenheat AJ6 / AJ34 | Nein | 7,4-V-Akku, USB-C nur zum Laden |
| Glovii-Muff GF41, Poncho GU1G | Ja | ausdrücklich für Powerbank gebaut |
| Billige 7,4-V-Heizweste (Hohlstecker) | Mit Einschränkung | 9-V-PD-Kabel (z. B. Penitue 9,99 €, 1,48-fache Leistung, kein Schutz) oder Powerbank mit 7,4-V-Ausgang (Hecusma 20.000 mAh, 39,89 €) |
Satz: „An 5 V statt 3,7 V würde die Lenz-Hose die 1,83-fache Leistung bekommen, ohne Stufen und ohne Schutz. Der günstigste saubere Weg bleibt das Heat Pack 2.0 für 126,05 € bei SportFits.“ Link SportFits https://sportfits.eu/products/lenz-heat-pack-2.0-usb-c. Penitue https://www.amazon.de/dp/B0FNMNXJNN, Hecusma https://www.amazon.de/dp/B0FDGD4XFX.

### 11. `<h2>Dein Paket zusammenstellen</h2>` Kosten-Baukasten (`.box.calc`)
1 Satz: „Hak an, was du kaufen würdest. Die Summe zählt mit.“
Drei Gruppen, je eine `<fieldset>` mit `<legend>` (keine Deko-Nummern):
- **Beine**: Radio-Gruppe Windschutz: „keiner“ 0 € / „Rainlegs · 25,95 €“ / „Cube Knieling · 20,97 €“ (ausverkaufte Produkte nicht aufnehmen). Darunter Checkboxen Pad: Wilgure 42,69 € · LNGJIN 15,59 € · Thermrup 34,85 € · Rvluw 4 Pads 14,69 €. Hinweis „×2 für beide Beine“ als eigene Checkbox „für beide Beine (Pad-Preis doppelt)“; Rvluw ist ein 4er-Set und wird nicht verdoppelt.
- **Hände**: Radio „keins“ / Bar Mitts 81,60 € / ROCKBROS 38,99 € / Savior Heat S13 104,99 € / Glovii GLB 159,00 € / BERTschat 189,95 €.
- **Strom**: Checkbox „Powerbank 10.000 mAh, habe ich schon“ (0 €) – sonst keine Preisangabe erfinden; Text: „Eine Powerbank kaufen wir hier nicht ein, die meisten haben eine.“
Ausgabe: große Zahl „Summe“ in €, deutsch formatiert (`toLocaleString('de-DE',{style:'currency',currency:'EUR'})`), darunter eine Zeile „davon mit Akku: x €“ (Summe aller Strom-Produkte: Pads + Savior/Glovii/BERTschat).
Standard-Vorauswahl: Windschutz = Rainlegs, Pad = LNGJIN, beide Beine an, Hände = ROCKBROS.

### 12. `<details>` „Quellen“
Liste, je Eintrag: Titel, Original-URL als Link, dahinter „(lokale Kopie)“ als Link auf `sources/<datei>.md`. Liste siehe unten. Die Quellenliste im Bericht nach Themen gruppieren (Produkte Oberschenkel, Hände, Technik, Sicherheit, Erfahrungen).

### 13. Fuß `.note`
„Alle Shop-Links und Preise am 02.12.2026 geprüft, Protokoll: `sources/links_preise.md` (Link). Amazon-Daten: `sources/amazon_produktdaten_0212.md`. Kein medizinischer Rat: Wer oft weiße, taube Finger hat (Raynaud), sollte das ärztlich abklären lassen.“ Ursprungsfrage: Link `sources/anfrage.md`.

## Quellen (URL → lokale Kopie in `sources/`)
Produkte Oberschenkel
- https://www.amazon.de/dp/B0HR587JXD → amz_usb_hueft_oberschenkel_wickel.md, amazon_produktdaten_0212.md
- https://www.amazon.de/dp/B0FNJT2X3V → amz_usb_kniebandage.md
- https://www.amazon.de/dp/B0D5GFY6XH → amz_thermrup_heizpad_bandage.md
- https://www.amazon.de/dp/B0HKN926G9 → amz_4x_usb_heizpad_6x20.md
- https://www.amazon.de/dp/B0HLPWDJY7 → amz_ejoyous_naehpads.md
- https://www.amazon.de/dp/B078NCMJGL → amz_walfront_usb_heizpad.md
- https://www.amazon.de/dp/B0BGWXW82B → amz_mini_heizguertel_5v.md
- https://glovii.com/de/product.php?model=GB1U → glovii_gb1u_guertel.md
- https://glovii.com/de/product.php?model=GB4G → glovii_gb4g_kissen.md
- https://glovii.com/de/product.php?model=GP1 → glovii_gp1_hose.md
- https://www.amazon.de/dp/B0GSPT8T14 → amz_woolala_beinwaermer.md
Hände
- https://www.amazon.de/dp/B078NJK33V → D_barmitts_mountain.md
- https://www.amazon.de/dp/B0BFDWS17K → D_rockbros_neopren.md
- https://www.bike24.de/p11001178.html → D_45nrth_draugenklaw_flat.md
- https://saviorheat.de/products/s13-beheizbare-innen-handschuhe → saviorheat_s13.md
- https://glovii.com/de/product.php?model=GLB → glovii_glb.md
- https://www.beheizte-kleidung.de/elektrische-unterziehhandschuhe-pro-dual-heating.html → bertschat_unterzieh_pro_dual.md
- https://sportfits.de/produkte/therm-ic-thin-ultra-heat-liner-gloves → thermic_thin_ultra_heat_liner_sportfits.md
- https://www.amazon.de/dp/B0G8HMST12 → amz_2in1_handschuh_heizkissen.md
- https://www.thermopad.de/produkte/handwaermer/ → thermopad_handwaermer.md
- https://www.bergzeit.de/magazin/beheizbare-handschuhe-testsieger-test/ → bergzeit_test_liner.md
- https://ebike-mtb.com/beheizbare-handschuhe-test/ → ebike_mtb_ekoi_racer_test.md
Technik
- https://www.anker.com/uk/blogs/power-banks/how-to-check-capacity-of-power-bank → C_anker_kapazitaet_effizienz.md
- https://powerbank.zendure.com/en-ca/blogs/news/the-guide-to-capacity-and-efficiency-of-portable-chargers → C_zendure_effizienz.md
- https://www.batteryuniversity.com/article/bu-501a-discharge-characteristics-of-li-ion → C_batteryuniversity_discharge.md
- https://lumentac.freshdesk.com/support/solutions/articles/5000874580 → C_nitecore_lowcurrent_60mA.md
- https://usbconnectioninformation.com/guides/history-of-usb-charging → C_usb_charging_geschichte_bc12.md
- https://cocape.de/2025/03/22/radfahren-im-winter-guide-pendler-kaelte/ → C_cocape_winterpendeln.md
- https://www.meteoschweiz.admin.ch/wetter/wetter-und-klima-von-a-bis-z/windchill.html → C_meteoschweiz_windchill.md
- https://pubmed.ncbi.nlm.nih.gov/11356812/ → C_epmc_11356812_torso_heating_haende.md
- https://pubmed.ncbi.nlm.nih.gov/37245814/ → C_epmc_37245814_torso_heating.md
- https://pubmed.ncbi.nlm.nih.gov/19901001/ → C_epmc_19901001_heizweste_manikin.md
- https://cdn.standards.iteh.ai/samples/14566/f8d5f8a0d573403c876a28fd7de956f4/ISO-7730-1984.pdf → C_iso7730_hc_formel.md
- https://cdn.standards.iteh.ai/samples/17803/b5e5fb0234774c9f978caf01ef64bed4/ISO-9920-1995.pdf → C_iso9920_normauszug.md
- https://whetherwear.com/clothing-insulation-data → C_whetherwear_clo_legwear.md
- https://pubmed.ncbi.nlm.nih.gov/15138827/ → C_epmc_havenith_wind_meta.md
- https://pubmed.ncbi.nlm.nih.gov/21497817/ → C_epmc_defraeye_cyclist_chct.md
Windschutz
- https://rosebikes.de/de/p/rainlegs-rainlegs-regenschutz-224540 → F1_rainlegs_rose.md
- https://thesmartproductscompany.nl/merken/rainlegs/ → F1b_rainlegs_hersteller.md (Hersteller, rainlegs.com leitet dorthin um)
- https://rad-spannerei.de/produkt/regenhose-rainlegs → F1c_rainlegs_details.md
- https://rosebikes.de/de/p/vaude-mens-drop-34-pants-regenhose-2672988 → F2_vaude_drop34_rose.md, F2b_vaude_drop34_bergfreunde.md
- https://www.craftsportswear.com/de/bike-subz-wind-bib-tights-c3-m-black-c18255-9990 → F3_craft_subz_wind.md
- https://biker-boarder.de/gorewear/3164846.html → F4_gore_shield_knielinge.md
- https://biker-boarder.de/gorewear/2178616s.html → F4b_gore_c3_beinlinge.md
- https://www.bikepalast.com/bekleidung/accessoires/aermlinge-beinlinge/knieling-cube-blackline.html → C_bikepalast_cube_knieling.md
- GORE C5 3/4 nicht mehr erhältlich → F5_gore_c5_100194_nicht_mehr.md (nur lokale Kopie verlinken)
Lenz/7,4 V
- https://cdn.shopify.com/s/files/1/0254/0388/3572/files/Lenz-Lithium-Pack-rcB-2000-rcB-1400-Sicherheitshinweise-Gebrauchsanweisung.pdf → E_lenz_manual_rcb2000_technik.md
- https://cdn.shopify.com/s/files/1/0254/0388/3572/files/Lenz-Heat-Pack-2-0-Instruction-Manual_30ff2864-cf47-47b8-9e16-53fad0a26c53.pdf → E_lenz_manual_heatpack2_technik.md
- https://ski-shop.ch/en/lenz-socken/lenz-usb-charger-heating-socks/ar11023 → E_lenz_usb_charger.md
- https://alpenheat.com/en/products/heated-clothing/heated-underpants → E_alpenheat_aj6_unterhose.md
- https://www.amazon.de/dp/B0FNMNXJNN → E_amz_penitue_9v_kabel.md
- https://www.amazon.de/dp/B0FDGD4XFX → E_amz_hecusma_powerbank_74v.md
- https://sportfits.eu/products/lenz-heat-pack-2.0-usb-c → (Bericht 27.11.) ../26.11.27_heizhose_akku_ersatz_groesse_m/sources/links_preise.md
Sicherheit
- https://www.presseportal.de/pm/65031/6360007 → C_tuev_presseportal_heizkleidung.md
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11076053/ → C_pmc_scald_burns.md
- https://www.aerztezeitung.de/Medizin/Laptop-auf-dem-Schoss-mit-Nebenwirkungen-210163.html → C_aerztezeitung_erythema_ab_igne.md
- https://www.imtest.de/haus-garten/brandgefahr-in-der-jackentasche-ocoopa-handwaermer-zurueckgerufen-elektrische/658756 → imtest_ocoopa_rueckruf.md
- https://cpsc.gov/Recalls/2026/OCOOPA-Direct-Recalls-1-5-Million-Rechargeable-Hand-Warmers-Due-to-Risk-of-Serious-Injury-or-Death-from-Fire-and-Burn-Hazards-One-Death-Reported-Imported-by-Shenzhen-Street-Cat-Technology → cpsc_ocoopa_rueckruf_usa.md
Erfahrungen
- https://www.reddit.com/r/Fahrrad/comments/1h9h3bu/ → reddit_fahrrad_kalte_oberschenkel.md
- https://www.reddit.com/r/MotoUK/comments/rldhi4/ → reddit_motouk_usb_heated.md
- https://www.reddit.com/r/wintercycling/comments/zk0tmy/ → reddit_wintercycling_heated_gloves.md

## Prüfung durch den Builder vor Abgabe
- `python3 -c "import html.parser…"` oder ähnlicher Check: keine offenen Tags.
- `grep -c '—' bericht.html` muss 0 sein; kein `src="sources/`.
- `google-chrome --headless=new --disable-gpu --dump-dom "file://…/bericht.html" > /dev/null` ohne Fehler; Rechner-Kontrollwert 5,2 h prüfen.
- Screenshot 1000 px und 380 px nach `/tmp/opencode/heizpads_1000.png`, `/tmp/opencode/heizpads_380.png`.
