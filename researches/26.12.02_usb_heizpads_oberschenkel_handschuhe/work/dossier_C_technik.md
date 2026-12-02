# Dossier C — Technik, Physik und Sicherheit von USB-Heizpads am Körper

Stand: 02.12.2026 · Recherche für Radpendeln im Winter (Oberschenkel-Pads, Handschuh-Einlagen, Heizweste)
Alle Zahlen sind aus den unten verlinkten Quellen. Wo ich rechne, steht die Formel dabei.

---

## 1. Strom: Was kann USB, was braucht ein Pad?

**USB-A, 5 V — die harte Grenze**
- Der offizielle USB-Ladestandard **BC 1.2 deckelt einen USB-A-Port bei 7,5 W (5 V / 1,5 A)**. Alles darüber (Apple 10/12 W, Quick Charge) war schon immer „off-spec" und lief nur über private Handshakes von Ladegerät und Gerät.
  Quelle: https://usbconnectioninformation.com/guides/history-of-usb-charging → [sources/C_usb_charging_geschichte_bc12.md](../sources/C_usb_charging_geschichte_bc12.md)
- In der Praxis liefern Powerbanks am USB-A-Port oft **2 A (10 W)**, manche 2,4 A (12 W). Ein Pad, das „5 V / 2 A" verlangt, ist damit genau am Limit.
- Rechenbeispiel aus einem echten Pad: **5 V, ~2,0 A, 10 W** — so steht es im Datenblatt eines 50×50-mm-Silikon-Heizpads.
  Quelle: https://probots.co.in/flexible-heating-pad-5-x-5cm-5v-10w-silicone-waterproof.html → [sources/C_probots_5v10w_pad.md](../sources/C_probots_5v10w_pad.md)
- Typische Näh-/Einlege-Pads liegen bei **5 W** (3 Stufen, 40–45 °C, „USB 5 V 2 A").
  Quelle (Amazon-Produktseite, 4er-Set 6×20 cm): [sources/amz_4x_usb_heizpad_6x20.md](../sources/amz_4x_usb_heizpad_6x20.md)

**Merksatz:** 5-V-USB kann dauerhaft **etwa 5–10 W** pro Port. Mehr geht nur mit höherer Spannung (USB-C PD) oder einem eigenen Akkusystem (7,4 V / 12 V, siehe Abschnitt 2).

**Laufzeit-Formel**

```
Wh (nominell)  = mAh × 3,7 V / 1000
Wh (nutzbar)   = Wh (nominell) × Wirkungsgrad
Laufzeit [h]   = Wh (nutzbar) / Leistung [W]
```

Warum 3,7 V: Die Zelle im Powerbank hat **3,7 V Nennspannung** (nicht 5 V). Die 5 V am Ausgang entstehen erst durch einen Wandler, und der kostet Energie.
Quelle: https://powerbank.zendure.com/en-ca/blogs/news/the-guide-to-capacity-and-efficiency-of-portable-chargers → [sources/C_zendure_effizienz.md](../sources/C_zendure_effizienz.md)

**Wirkungsgrad — was ist realistisch?**
- Zendure rechnet an einem echten Beispiel vor: 16.000 mAh × 3,6 V = 57,6 Wh nominal, nutzbar 36,72 Wh → **63,75 %**. Die oft beworbenen „90 %" gelten nur für die Platine, nicht für den ganzen Powerbank.
  → [sources/C_zendure_effizienz.md](../sources/C_zendure_effizienz.md)
- Anker nennt als Faustregel: **60–75 % der aufgedruckten mAh** kommen als Nutzenergie heraus; gute Powerbanks wandeln mit 80–90 % (Platinenwirkungsgrad), auf 5 V bezogen bleiben 60–70 % übrig.
  Quelle: https://www.anker.com/uk/blogs/power-banks/how-to-check-capacity-of-power-bank → [sources/C_anker_kapazitaet_effizienz.md](../sources/C_anker_kapazitaet_effizienz.md)

**Also:** 10000 mAh = 37 Wh nominal = **26 Wh (70 %) bis 31 Wh (85 %)** nutzbar.
Bei 6 W: **4,3 h (70 %) bis 5,2 h (85 %)** — die oft genannten „ca. 5 h" stimmen also nur mit gutem Powerbank-Wirkungsgrad.

**Gegenprobe an echten Produkten**
| Produkt | Akku | Hersteller-Laufzeit | rechnerisch |
|---|---|---|---|
| Alpenheat AJ4 (Heizweste, Radtest) | 7,4 V / 2,2 Ah / **16,3 Wh** | 2–8 h | 8 W bis 2 W |
| Lenz rcB 2000, Weste/Handschuhe | eigenes System (Wh nicht angegeben) | Stufe 1: 10–12 h, Stufe 3: 3,5–4 h | ~1,3–4 W (bei ~15 Wh angenommen) |
| Glovii Handschuh (8 W) | 7,4 V / 2100 mAh = **15,5 Wh** | „6 Stunden" (niedrig), max ~2 h | 8 W → 1,9 h |

Quellen: [sources/C_radtouren_alpenheat_aj4.md](../sources/C_radtouren_alpenheat_aj4.md) · https://lenzproducts.com/en/pages/heating-time-battery-life → [sources/C_lenz_laufzeit.md](../sources/C_lenz_laufzeit.md) · https://glovii.com/product.php?model=GLG → [sources/C_glovii_handschuhe_spec.md](../sources/C_glovii_handschuhe_spec.md)

➡️ **Die Herstellerangaben passen zur Formel.** Ein Pad mit 5 W läuft an 10.000 mAh rund **5 h**, mit 10 W rund **2,5 h**.

---

## 2. 5 V USB vs. 7,4 V vs. 12 V — warum mehr Spannung stärker heizt

**Physik in einem Satz:** Ein Heizdraht ist ein Widerstand. Bei gleichem Widerstand steigt die Leistung **quadratisch** mit der Spannung:

```
P = U² / R        →   (7,4 / 5)² = 2,19
```

7,4 V liefern an demselben Heizdraht also **rund 2,2-mal so viel Wärme** wie 5 V — ohne dickeren Draht, ohne mehr Strom pro Watt.

**Was die Hersteller dazu sagen**
- HEATDRY (Hersteller): „**Warum 7,4-V-DC-Akkus?** … Für Handschuhe und Outdoor-Kleidung ist ein 7,4-V-Akku absolut notwendig. 1,5-V-AA-Batterien oder eine 5-V-USB-Powerbank können nicht genug Leistung liefern … Handschuhe an diesen niedrigeren Spannungen fallen draußen schnell in der Temperatur ab." Für Socken und T-Shirts unter anderen Schichten „kann ein 5-V-System ausreichen".
  Quelle: https://heatdryclothing.com/en/information-centre/battery-type-information-centre/ → [sources/C_heatdry_batterietypen.md](../sources/C_heatdry_batterietypen.md)
- Macna (Motorrad-Heizkleidung), konkrete Wattzahlen: **9,6–24 W am 7,4-V-Akku, 20–50 W am 12-V-Bordnetz**, je nach Stufe. Laufzeit: 6-Ah-Akku → 4:30 h kleinste Stufe (7,4 V), 1:30 h höchste Stufe (12 V).
  Quelle: https://trike-magazin.de/ratgeber/heizweste-motorrad/ → [sources/C_trike_heizweste_12v.md](../sources/C_trike_heizweste_12v.md)
- Alpenheat AJ4 (Radweste): **7,4 V / 2,2 Ah / 16,3 Wh**, 4 Stufen, 2–8 h, 199,96 €.
  → [sources/C_radtouren_alpenheat_aj4.md](../sources/C_radtouren_alpenheat_aj4.md)

**USB-C PD mit 9/12 V — gibt es das für Kleidung?**
- **Ja, technisch.** Ein „USB-PD-Trigger" (auch „Decoy") handelt mit der Powerbank 9/12/15/20 V aus und gibt sie als DC aus. Adafruit verkauft fertige **USB-C-auf-Hohlstecker-Kabel mit 9 V, 12 V, 15 V, 20 V, bis 5 A**.
  Quelle: https://learn.adafruit.com/usb-pd-hacks/things-to-know.md → [sources/C_adafruit_usb_pd_hacks.md](../sources/C_adafruit_usb_pd_hacks.md)
- **Aber:** „**12 V ist nicht universell unterstützt** … selbst bei Marken wie Anker ist 12 V nicht garantiert. Wird die Spannung nicht unterstützt, liefert die Quelle die nächstniedrigere." → vorher Datenblatt/Chip prüfen.
  → [sources/C_adafruit_usb_pd_hacks.md](../sources/C_adafruit_usb_pd_hacks.md)
- In der Kleidungs-Praxis ist das noch **Bastellösung**: In Foren bauen Leute Adapter, um eine 12-V-Motorradjacke an einer PD-Powerbank zu betreiben; fertige „12-V-PD-Trigger-Kabel" (USB-C → DC 5,5×2,5) werden dafür empfohlen.
  Quelle: https://reddit.com/r/MilwaukeeTool/comments/152tadg/heated_jacket_with_powerbank (Suchergebnis-Snippet) · Details zum Trigger-Prinzip: https://www.alexwhittemore.com/notes-on-usb-pd-triggers-and-zy12pdn-instructions/ → [sources/C_alexw_pd_trigger.md](../sources/C_alexw_pd_trigger.md)
- **Fertig kaufbare Kleidung mit PD-12 V** ist mir in der Recherche nicht begegnet; die Branche nutzt eigene Akkus (Lenz, Alpenheat, Macna) oder 5-V-USB.

**Praktische Folge für dich:** Eine 5-V-USB-Lösung ist schwach, aber sicher und billig. Eine 7,4-V-Lösung (Lenz, Alpenheat) heizt deutlich kräftiger, kostet aber 150–200 €+ und du bist an Herstellerakkus gebunden. PD-12-V ist nur etwas für Leute, die selbst löten wollen.

---

## 3. Powerbank schaltet bei kleiner Last ab („Kleingerätemodus")

**Das Problem:** Viele Powerbanks messen den Strom und schalten ab, wenn er unter eine **Erkennungsschwelle** fällt — sie „denken", es ist nichts angeschlossen.
- Anker: „Die Schwelle variiert je nach Modell; **es gibt keinen einheitlichen Stromwert**, der für jede Powerbank gilt." Ein höherer Watt-Wert sagt nichts darüber, ob Kleingeräte durchlaufen.
  Quelle: https://www.anker.com/de/blogs/powerbanks/powerbank-abschaltautomatik-umgehen → [sources/anker_powerbank_abschaltung.md](../sources/anker_powerbank_abschaltung.md)
- Nitecore (konkrete Zahl): Im Kleinstrom-Modus läuft die Powerbank weiter, solange **mehr als 60 mA** fließen. „**Wenn der Ladestrom unter 60 mA liegt, stoppt die Powerbank trotzdem.**" Bei NB10000/NB20000 der 3. Generation ist der Modus automatisch aktiv.
  Quelle: https://lumentac.freshdesk.com/support/solutions/articles/5000874580 → [sources/C_nitecore_lowcurrent_60mA.md](../sources/C_nitecore_lowcurrent_60mA.md)
- Adapt4/Active Charge: Kleinstrom-Modus für Geräte „**60 mA oder weniger**"; per 2 s langem Druck auf den Power-Knopf, LED wird grün, **schaltet nach 2 h automatisch zurück**.
  Quelle: https://www.jar-systems.com/knowledge-base/how-does-the-low-current-charging-mode-on-my-active-charge-power-banks-work → [sources/C_jarsystems_lowcurrent.md](../sources/C_jarsystems_lowcurrent.md)

**Warum trifft das Heizpads?** Ein 5-W-Pad zieht ~1 A — weit über der Schwelle. Aber viele Pads regeln über **PWM** (sehr schnelles Ein/Aus). Im Mittel sinkt der Strom, und wenn das Pad in einer Tastlücke wenig zieht oder die Stufe sehr niedrig ist, kann die Powerbank abbrechen. Auch ein Pad mit nur 1–2 W auf niedrigster Stufe liegt nah an der Schwelle.

**Was dagegen hilft**
1. Powerbank mit ausdrücklichem **„Low-Current-/Trickle-Modus"** (Anker: Powertaste 2× drücken; Nitecore: automatisch ab G3; Adapt4: 2 s halten).
2. **Dauerlast dazu** hängen: Handy oder eine kleine LED parallel laden — dann bleibt der Strom über der Schwelle.
3. **Pad mit höherer Grundlast** wählen (≥ 5 W) und nicht auf Stufe 1 betreiben.
4. Powerbank mit **DC-Ausgang / „Always-On"** statt reiner USB-Abschaltung.
5. Testen: Pad 20 min laufen lassen und schauen, ob die Powerbank noch an ist — vor der ersten Pendelfahrt.

---

## 4. Kälte: Was macht der Akku bei 0 °C und −5 °C?

- Battery University, gemessene Kapazität bei Kälte (Li-ion):
  - **0 °C ≈ 83 %** der Nennkapazität
  - **−10 °C ≈ 66 %**
  - **−20 °C ≈ 53 %**
  (für eine Zelle mit hoher Belastbarkeit; eine andere Zelle: 0 °C ≈ 92 %, −10 °C ≈ 85 %)
  Quelle: https://www.batteryuniversity.com/article/bu-501a-discharge-characteristics-of-li-ion → [sources/C_batteryuniversity_discharge.md](../sources/C_batteryuniversity_discharge.md)
- Dazu kommt der **Innenwiderstand**: bei Kälte bricht die Spannung unter Last stärker ein, die Powerbank zeigt früher „leer".
- **Laden bei Kälte ist schlecht:** TÜV-Verband: „**Kommt der Akku aus der Kälte, sollte er erst Raumtemperatur annehmen, bevor er an den Strom geht.**"
  Quelle: https://www.presseportal.de/pm/65031/6360007 → [sources/C_tuev_presseportal_heizkleidung.md](../sources/C_tuev_presseportal_heizkleidung.md)
- Auch die ZDF-Recherche: Powerbanks „können sich nach mehreren Stunden in der Kälte entladen".
  Quelle: https://www.zdfheute.de/ratgeber/beheizbare-kleidung-jacke-handschuhe-winter-frieren-powerbank-100.html → [sources/C_zdf_heizkleidung_check.md](../sources/C_zdf_heizkleidung_check.md)

**Konsequenz fürs Pendeln:** Powerbank **innen** tragen (Jacken- oder Trikottasche, Brusttasche), nie im Rucksack-Außenfach oder am Rahmen. Bei 0 °C und innen getragen bleibt sie nahe 20–30 °C und liefert praktisch volle Kapazität. Nur das Kabel geht nach außen zum Pad.

---

## 5. Physiologie: Wie viel Wärme brauchen Oberschenkel und Hände?

**Wie viel Watt sind eigentlich viel?**
- Messungen an einer Heizweste auf der Thermopuppe (3-Lagen-Kleidung): Bei **0 °C reichen 5 W**, um Komfort zu erreichen; bei **−10 °C braucht es 13 W**.
- Wirkungsgrad der Weste: **55,3 % bei 0 °C**, nur **27,4 % bei −10 °C** — bei Kälte geht mehr Wärme an die Umgebung verloren, man braucht also überproportional mehr Leistung.
- Die Oberfläche der Weste blieb bei **max. ~38 °C** — „safe for the consumer".
  Quelle: https://pubmed.ncbi.nlm.nih.gov/19901001/ → [sources/C_epmc_19901001_heizweste_manikin.md](../sources/C_epmc_19901001_heizweste_manikin.md)

➡️ **Die Größenordnung 5–10 W ist damit plausibel** — für eine Weste am Rumpf braucht es bei 0 °C rund 5 W. Für ein Pad gilt dasselbe nur, wenn es eng anliegt und die Wärme nicht sofort vom Fahrtwind weggeblasen wird. Genau deshalb ist Winddichtigkeit vor dem Pad wichtiger als das letzte Watt.

**Warum werden die Hände kalt, obwohl man strampelt?**
Der Körper hält die Kerntemperatur konstant und **drosselt zuerst die Durchblutung von Händen und Füßen** (Sympathikus → Gefäße ziehen sich zusammen). Das ist ein normaler Schutzmechanismus, kein Mangel an Handschuhen.
Quelle: DGA (Deutsche Gesellschaft für Angiologie), Raynaud-Ratgeber 2025 → [sources/C_dga_raynaud_ratgeber.md](../sources/C_dga_raynaud_ratgeber.md)

**Der wichtigste Befund: Rumpf heizen wärmt die Hände.**
- Studie im Kältelabor (−25 °C), 8 Männer, 3 h, mit Rumpfheizung in vier Varianten: Die Fingertemperatur lag je nach Isolation und Heizstufe bei **34,9 / 31,2 / 18,3 / 12,1 °C**; die Fingerfertigkeit sank um **0 / 0 / 26 / 39 %**. Fazit der Autoren: Extremitäten-Komfort lässt sich halten, wenn der Rumpf warm bleibt.
  Quelle: J Appl Physiol 2001;90:2445 → [sources/C_epmc_11356812_torso_heating_haende.md](../sources/C_epmc_11356812_torso_heating_haende.md)
- Zweite Studie (−2,2 °C, 12 Männer): Rumpfheizung „**verringerte das Auftreten von drei Symptomen: kalte Hände oder Füße**, laufende/verstopfte Nase und Schüttelfrost". Intermittierende Heizung spart dabei Energie gegenüber Dauerheizung.
  Quelle: Sci Total Environ 2023 → [sources/C_epmc_37245814_torso_heating.md](../sources/C_epmc_37245814_torso_heating.md)

➡️ **Für kalte Finger ist eine Heizweste oft wirksamer als dickere Handschuhe** — und sie kostet dich keinen Grip am Lenker. Wenn nur das Budget für eines reicht: Weste/Rumpf zuerst, Handschuh-Pads danach.

**Warum frieren die Oberschenkel?**
- Vorne am Oberschenkel trifft der Fahrtwind ungebremst auf dünnes Gewebe; die Muskulatur dort ist groß und gibt viel Wärme ab. Der Windchill senkt die gefühlte Temperatur deutlich (siehe Abschnitt 7: 0 °C bei 25 km/h ≈ −6 °C).
- Kalte Muskeln leisten weniger: In einer Studie sank die maximale Kurzzeit-Leistung am Ergometer bei gekühlten Beinen (Muskeltemperatur 31,9 °C bzw. 29,0 °C statt 36,6 °C) um **~12 % bzw. ~21 %**; aufgewärmte Beine (39,3 °C) brachten **+11 %**.
  Quelle: Eur J Appl Physiol 1987 → [sources/C_epmc_3678224_muskeltemperatur_beine.md](../sources/C_epmc_3678224_muskeltemperatur_beine.md)

➡️ Ein warmes Pad auf dem Oberschenkel ist also nicht nur Komfort. Es ist aber kein Wundermittel: 5 W auf einer Fläche von 15×30 cm sind nur **~110 W/m²** — wenig gegen die konvektive Kühlung, die bei 25 km/h auf dünnem Stoff lastet. **Winddicht + Pad** schlägt Pad allein.

**Raynaud**
- In Europa haben **5–20 %** der Bevölkerung ein Raynaud-Phänomen, Frauen 4× häufiger; Anfälle dauern meist 15–30 min, ausgelöst durch Kälte (auch Kältekontakt) und Stress.
  → [sources/C_dga_raynaud_ratgeber.md](../sources/C_dga_raynaud_ratgeber.md)
- Wichtig fürs Einordnen: Die Kälte kommt nicht von zu wenig Handschuh, sondern von der **gedrosselten Durchblutung**. Ein Pad oder eine Heizweste wärmt das Gewebe von außen, ersetzt die Durchblutung aber nicht. Wenn Finger regelmäßig weiß werden und taub bleiben, ist das ein medizinisches Thema — hausärztlich abklären (primär vs. sekundär).

---

## 6. Sicherheit: Das eigentliche Risiko ist nicht der Strom, sondern die Dauerwärme

### 6.1 Niedrigtemperaturverbrennung / „Toasted Skin"

Die klassische Zeit-Temperatur-Tabelle (Moritz & Henriques, bis heute Grundlage der Verbrennungsforschung):

| Wassertemperatur | Zeit bis Verbrennung 3. Grades |
|---|---|
| 70 °C | 1 Sekunde |
| 65 °C | 2 Sekunden |
| 60 °C | 5 Sekunden |
| 55 °C | 30 Sekunden |
| 50 °C | 5 Minuten |
| **45 °C** | **3 Stunden** |
| **44 °C** | **6 Stunden** |

- Gewebe wird ab **über 44 °C** geschädigt, danach steigt die Schädigung logarithmisch. Anmerkung der Autoren: Haut ist hydrophil, leitet Wärme schlecht — **die Schädigung läuft nach dem Entfernen der Wärmequelle weiter**.
  Quelle: PMC, Mechanism and Management of Scald Burns → [sources/C_pmc_scald_burns.md](../sources/C_pmc_scald_burns.md)
- Dermatologisch bekannt als **Erythema ab igne** („Toasted-Skin-Syndrom"): Bei **43–47 °C** über längere Zeit entstehen keine Verbrennungen, aber eine dauerhafte rotbraune Netzzeichnung; das Gewebe wird atroph wie bei sonnengeschädigter Haut.
  Quelle: Ärztezeitung (Laptop auf dem Schoß) → [sources/C_aerztezeitung_erythema_ab_igne.md](../sources/C_aerztezeitung_erythema_ab_igne.md)
- Apotheken Umschau: Bei **40–50 °C** gibt es bei kurzem Kontakt keine Verbrennung, aber bei „regelmäßiger, tiefer Wärme" Hautschäden; „eine genaue Empfehlung, wie viele Stunden Wärmezufuhr unbedenklich sind, gibt es nicht". Bei Kleinkindern ab 40 °C „sehr vorsichtig".
  Quelle: https://www.apotheken-umschau.de/krankheiten-symptome/hautkrankheiten/toasted-skin-syndrom-wenn-die-waermflasche-die-haut-schaedigt-909111.html → [sources/C_apothekenumschau_toastedskin.md](../sources/C_apothekenumschau_toastedskin.md) · Barmer: https://www.barmer.de/presse/presseinformationen/newsletter-gesundheit-im-blick/toasted-skin-syndrom-1491874 → [sources/C_barmer_toastedskin.md](../sources/C_barmer_toastedskin.md)

- Klinik-Empfehlung (Universitätsklinikum Augsburg, Kinderklinik): Wasser in der Wärmflasche **nicht heißer als 45 °C** und die Flasche **nicht direkt auf die Haut**. Für Kinderhaut gilt dieselbe Logik wie für ein Pad an der Wade: die Temperatur, die man aushält, ist nicht die Temperatur, die die Haut aushält.
  Quelle: https://uk-augsburg.de/kliniken/kinderklinik-augsburg-mutter-kind-zentrum-schwaben/nachrichten/aktuelles/details/verbruehungen-bei-kindern-sind-im-winter-besonders-haeufig → [sources/C_uk_augsburg_verbruehungen.md](../sources/C_uk_augsburg_verbruehungen.md)

**Das ist genau der Bereich, in dem USB-Pads arbeiten:** 40–45 °C über 1–2 Stunden Pendelweg, jeden Tag, mit leichtem Anpressdruck durch eine Bandage. Das ist kein Akutrisiko, aber ein **Dauerrisiko für die Haut** — und bei 45 °C ist die 3-Stunden-Grenze an einem langen Pendeltag erreicht.

*Einordnung:* Die Tabelle gilt für **Wasserkontakt**, und Wasser leitet Wärme viel besser als ein trockenes Pad durch Stoff. Ein Pad mit 45 °C Oberfläche ist also nicht automatisch so gefährlich wie 45 °C Wasser. Was bleibt: **Dauer + Druck + jeden Tag dieselbe Stelle** sind die Faktoren, die aus Komfort ein Hautproblem machen. Und ein Pad ohne Regelung kann deutlich über seine Nenntemperatur gehen, wenn die Heizdrähte teilweise brechen (siehe 6.2).

**Druck verschärft das:** Enge Bänder/Straps drücken die Haut, die Durchblutung sinkt, dieselbe Wärme schädigt schneller. Deshalb: **Pad nicht direkt auf die Haut, sondern auf die erste Kleidungsschicht**, Bandage nur so fest, dass sie nicht einschneidet, und nach 1–2 h eine Pause.

### 6.2 Was der TÜV-Verband (09/2026) rät

- Heizelemente erreichen je nach Modell **60 °C und mehr**.
- „**Schon ab etwa 44 Grad auf der Haut kann bei mehrstündiger Einwirkung Gewebe geschädigt werden.**" — bei unangenehmer Hitze sofort ausschalten.
- **Erst niedrigste Stufe**, nur hochschalten wenn nötig.
- Besondere Vorsicht bei Menschen, die Hitze schlecht wahrnehmen: **kleine Kinder, ältere Menschen, Menschen mit Diabetes und Nervenschäden an den Füßen**.
- **Nie im Schlaf** eingeschaltet tragen.
- **Heizdrähte brechen:** „Die Heizdrähte sind oft kaum dicker als ein Haar… Brechen einzelne Drähte, muss der Strom durch den verbleibenden Rest fließen, und dort wird es dann heißer als vorgesehen. Die Kleidung heizt also nicht schwächer, sondern an einer Stelle gefährlich stark." → Bei „plötzlich ungewöhnlich heißer Stelle" oder toter Heizzone: **nicht mehr benutzen**.
- **Akku-Warnzeichen:** aufgeblähtes/verformtes Gehäuse, Beschädigung, ungewöhnliche Wärme, auffälliger Geruch → nicht mehr laden/benutzen, zum Wertstoffhof.
- **Laden:** nur mitgeliefertes/empfohlenes Ladegerät, auf nicht brennbarer Unterlage, **nicht unbeaufsichtigt, nicht über Nacht auf Sofa/Bett**.
- **Waschen:** Akku/Powerbank **vorher raus**, Programm laut Pflegeetikett, Wäschenetz, **kein Trockner**, Anschlüsse müssen **vollständig trocken** sein, bevor der Akku wieder dran geht.
- **Nässe:** Feuchtigkeit in Stecker/Anschlüssen → Kurzschluss. Nasse Stecker nie verbinden.
- **Kauf:** **CE** = Herstellererklärung, **keine unabhängige Prüfung**. Mehr Sicherheit: **GS-Zeichen** oder TÜV-Prüfzeichen; Prüfgrundlage u. a. **DIN EN 60335-2-17** (beheizte Kleidung: elektrische, thermische, mechanische Risiken).
  Quelle: https://www.presseportal.de/pm/65031/6360007 → [sources/C_tuev_presseportal_heizkleidung.md](../sources/C_tuev_presseportal_heizkleidung.md)

### 6.3 Billige Pads, Akkus, Feuer

- **TÜV:** Lithium-Ionen-Akkus können „bei Beschädigung, Überhitzung oder falschem Laden einen Brand verursachen".
  → [sources/C_tuev_presseportal_heizkleidung.md](../sources/C_tuev_presseportal_heizkleidung.md)
- **ZDF/Experten:** Bei billigen Produkten bestehe die Gefahr, dass Akkus nicht lange halten „und im schlimmsten Fall sogar explodieren". Empfohlen: mind. 5.000 mAh, Prüfzeichen CE/TÜV/DEKRA.
  → [sources/C_zdf_heizkleidung_check.md](../sources/C_zdf_heizkleidung_check.md)
- TÜV-Meldung aus 10/2026: „Beheizbare Kleidung: TÜV warnt — fehlerhafte Socken und Jacken können Brände auslösen".
  Quelle: https://www.netzwelt.de/news/259688-beheizbare-kleidung-tuev-warntfehler-socken-jacken-braende-ausloesen.html → [sources/C_netzwelt_tuev_akkubrand.md](../sources/C_netzwelt_tuev_akkubrand.md)
- **Praxis-Regel:** Ein 5-V-Pad an einer Marken-Powerbank ist elektrisch harmlos (max. 10 W, 5 V Schutzkleinspannung). Das Risiko steckt in (a) gebrochenen Heizdrähten → Glutnest, (b) billigen Akkus ohne Schutzschaltung, (c) Nässe am Stecker.

### 6.4 Diabetes / Neuropathie

- TÜV nennt **Diabetes und Nervenschäden an den Füßen** ausdrücklich als Gruppe mit besonderer Vorsicht: Hitze wird nicht rechtzeitig wahrgenommen.
  → [sources/C_tuev_presseportal_heizkleidung.md](../sources/C_tuev_presseportal_heizkleidung.md)
- Für dich als Gesunden relevant: **nicht einschlafen damit**, nicht auf die höchste Stufe „weil es noch geht", und die Haut nach langen Fahrten anschauen (Rötung, die bleibt = Warnsignal).

---

## 7. Radspezifisch: Windchill, Kabelführung, Schwitzen, Alternativen

### 7.1 Windchill — die eigentliche Kältequelle

Windchill-Tabelle für Pendelgeschwindigkeit (Quelle: Fachportale/NWS-Formel, zusammengefasst):

| Thermometer | 15 km/h | 20 km/h | 25 km/h |
|---|---|---|---|
| +5 °C | ~+2 °C | ~+1 °C | ~0 °C |
| 0 °C | ~−4 °C | ~−5 °C | ~−6 °C |
| −5 °C | ~−10 °C | ~−11 °C | ~−12 °C |
| −10 °C | ~−16 °C | −18 °C | −20 °C |

Quelle: https://cocape.de/2025/03/22/radfahren-im-winter-guide-pendler-kaelte/ → [sources/C_cocape_winterpendeln.md](../sources/C_cocape_winterpendeln.md)
Hintergrund/Definition: MeteoSchweiz — https://www.meteoschweiz.admin.ch/wetter/wetter-und-klima-von-a-bis-z/windchill.html → [sources/C_meteoschweiz_windchill.md](../sources/C_meteoschweiz_windchill.md)

➡️ Bei 0 °C und 25 km/h fühlt sich alles wie −6 °C an. **Ein 5-W-Pad gegen −6 °C „gefühlte" Luft ist hoffnungslos unterdimensioniert, wenn der Wind durch die Hose pfeift.** Winddichte Schicht zuerst, Pad als Bonus.

### 7.2 Wo die Powerbank hin, wie das Kabel

- **Powerbank innen** (Jacken-/Trikottasche, Brusttasche), weil warm = volle Kapazität (Abschnitt 4).
- **Kabel:** vom Ärmel oder Jackensaum nach unten führen, **Zugentlastung** an der Tasche (Kabelclip oder Schlaufe), damit nicht am Stecker gezogen wird. Beim Aufstehen aus dem Sattel bewegt sich der Rücken — Kabel mit etwas Reserve verlegen.
- **Nie frei hängen lassen** Richtung Kette/Laufrad. Alles unter der Jacke oder in der Hose führen.
- Praxisbeispiel Alpenheat AJ4: „Der Akku wird … in die **Außentasche** der Weste gesteckt und im Inneren über einen gut erreichbaren Stecker verbunden." — Steuerung per App ist praktischer als der Druckknopf unter mehreren Schichten.
  → [sources/C_radtouren_alpenheat_aj4.md](../sources/C_radtouren_alpenheat_aj4.md)
- **Steckverbindung:** USB-A/C ist nicht wasserdicht. Bei Regen Stecker in eine Tüte oder ein Stück Schrumpfschlauch; TÜV warnt ausdrücklich vor nassen Kontakten.
- **Heizdrähte sind der Schwachpunkt** (TÜV: „tausendfach geknickt und gedehnt"). Bei Knien/Handschuhen besonders — nach dem Winter Sichtprüfung.

### 7.3 Schwitzen und Überhitzen

- Zwiebelprinzip am Rad ist schwieriger als beim Gehen, „weil **Windchill und Schwitzen gegeneinander arbeiten**".
  → [sources/C_cocape_winterpendeln.md](../sources/C_cocape_winterpendeln.md)
- Praktisch: **Heizung auf dem Hinweg erst nach 5–10 min einschalten** (der Körper produziert dann selbst Wärme), am Berg/bei Anstieg **aus**, im Gefälle/Standzeit **an**. Genau dafür ist eine Fernbedienung/App oder ein Knopf an der Außenseite gut.
- Dauerhafte Heizung kann „die körpereigene Regulierung durcheinanderbringen".
  → [sources/C_zdf_heizkleidung_check.md](../sources/C_zdf_heizkleidung_check.md)

### 7.4 Billige Alternativen (Preise geprüft 02.12.2026)

| Alternative | Preis | Was es leistet | Quelle |
|---|---|---|---|
| **Knielinge** Cube Blackline (Windschutz am Knie) | **20,97 €** (UVP 34,95 €) | schützt genau die Zone, die beim Radfahren zuerst auskühlt; keine Elektronik, kein Akku | https://www.bikepalast.com/bekleidung/accessoires/aermlinge-beinlinge/knieling-cube-blackline.html → [sources/C_bikepalast_cube_knieling.md](../sources/C_bikepalast_cube_knieling.md) |
| **Windstopper-Trägerhose** Löffler WS Elastic | **94,95 €** (UVP 169,99 €) | Wind vorne dicht = der eigentliche Hebel gegen kalte Oberschenkel | https://www.rosebikes.de/p/loeffler-m-bike-bib-tights-ws-elastic-windstopper-traegerhose-lang-2717731 → [sources/C_rose_loeffler_ws_hose.md](../sources/C_rose_loeffler_ws_hose.md) |
| **Lobster-Handschuhe** Chiba Thermo | **57,95 €** (UVP 70 €) | zwei Finger zusammen = deutlich wärmer als 5-Finger, Schalten bleibt möglich | https://www.rosebikes.de/de/p/chiba-thermo-lobster-winter-fahrradhandschuhe-164442 → [sources/C_rose_chiba_lobster.md](../sources/C_rose_chiba_lobster.md) |
| **USB-Heizpads 4er-Set** 6×20 cm, 5 W, 3 Stufen 40–45 °C | ~15–25 € (Amazon, Preis schwankt) | 5 W pro Pad, 40–45 °C — genau im Dauerwärme-Risikobereich | [sources/amz_4x_usb_heizpad_6x20.md](../sources/amz_4x_usb_heizpad_6x20.md) |
| **Heizweste Alpenheat AJ4** | **199,96 €** | 7,4 V, 16,3 Wh, 2–8 h, wärmt Rumpf → auch Hände (Abschnitt 5) | [sources/C_radtouren_alpenheat_aj4.md](../sources/C_radtouren_alpenheat_aj4.md) |

**Ehrliche Einschätzung:** 21 € Knielinge + 58 € Lobster-Handschuhe = **79 €** und lösen sehr viel. Ein 5-V-USB-Pad-Set für 20 € ist der günstigste Einstieg, aber schwach und mit Dauerwärme-Risiko. Die Weste ist die teuerste, aber die einzige Option, die nachweislich auch die Hände wärmt.

---

## Tabelle: Powerbank mAh → Laufzeit

**Annahmen:** Zellspannung 3,7 V; Wirkungsgrad 70 % (realistisch, Anker/Zendure) bzw. 85 % (sehr gute Powerbank); Last konstant, keine Kälteverluste (Powerbank innen getragen).

| Powerbank | Wh nominal | Wh nutzbar @70 % | 3 W | 5 W | 8 W | 10 W |
|---|---|---|---|---|---|---|
| 5.000 mAh | 18,5 | 12,9 | 4,3 h | 2,6 h | 1,6 h | 1,3 h |
| 10.000 mAh | 37,0 | 25,9 | 8,6 h | 5,2 h | 3,2 h | 2,6 h |
| 20.000 mAh | 74,0 | 51,8 | 17,3 h | 10,4 h | 6,5 h | 5,2 h |
| 26.800 mAh | 99,2 | 69,4 | 23,1 h | 13,9 h | 8,7 h | 6,9 h |

| Powerbank | Wh nominal | Wh nutzbar @85 % | 3 W | 5 W | 8 W | 10 W |
|---|---|---|---|---|---|---|
| 5.000 mAh | 18,5 | 15,7 | 5,2 h | 3,1 h | 2,0 h | 1,6 h |
| 10.000 mAh | 37,0 | 31,4 | 10,5 h | 6,3 h | 3,9 h | 3,1 h |
| 20.000 mAh | 74,0 | 62,9 | 21,0 h | 12,6 h | 7,9 h | 6,3 h |
| 26.800 mAh | 99,2 | 84,3 | 28,1 h | 16,9 h | 10,5 h | 8,4 h |

**Abzüge in der Realität:**
- Powerbank außen/kalt: bei 0 °C × 0,83 → aus 5,2 h werden ~4,3 h; bei −5 °C ca. × 0,75 → ~3,9 h.
- Zwei Pads gleichzeitig: Leistung verdoppeln, Laufzeit halbieren.
- 26.800 mAh liegt mit 99,2 Wh knapp unter der 100-Wh-Grenze, die viele Airlines für Handgepäck ziehen (fürs Rad egal).

**Faustformel für unterwegs:** `Laufzeit [h] = mAh × 3,7 / 1000 × 0,7 / Watt`.
Beispiel: `10.000 × 3,7 / 1000 × 0,7 / 5 = 5,2 h`. Kurz: **10.000 mAh ≈ 26 Wh ≈ 5 h bei 5 W.**

---

## Quellenliste

**Strom / Akku**
1. USB-Charging-Geschichte, BC 1.2 = 7,5 W — https://usbconnectioninformation.com/guides/history-of-usb-charging → [C_usb_charging_geschichte_bc12.md](../sources/C_usb_charging_geschichte_bc12.md)
2. Zendure: Kapazität, Wh, TECR 63,75 % — https://powerbank.zendure.com/en-ca/blogs/news/the-guide-to-capacity-and-efficiency-of-portable-chargers → [C_zendure_effizienz.md](../sources/C_zendure_effizienz.md)
3. Anker: 60–75 % nutzbar, 80–90 % Wandler — https://www.anker.com/uk/blogs/power-banks/how-to-check-capacity-of-power-bank → [C_anker_kapazitaet_effizienz.md](../sources/C_anker_kapazitaet_effizienz.md)
4. Battery University: Kälte 83 % / 66 % / 53 % — https://www.batteryuniversity.com/article/bu-501a-discharge-characteristics-of-li-ion → [C_batteryuniversity_discharge.md](../sources/C_batteryuniversity_discharge.md)
5. Probots 5 V 10 W Pad (2 A) — https://probots.co.in/flexible-heating-pad-5-x-5cm-5v-10w-silicone-waterproof.html → [C_probots_5v10w_pad.md](../sources/C_probots_5v10w_pad.md)
6. Amazon: 4er-Set USB-Heizpads 5 W, 40–45 °C — [amz_4x_usb_heizpad_6x20.md](../sources/amz_4x_usb_heizpad_6x20.md)

**Abschaltung / Kleingerätemodus**
7. Anker: Schwelle modellabhängig — https://www.anker.com/de/blogs/powerbanks/powerbank-abschaltautomatik-umgehen → [anker_powerbank_abschaltung.md](../sources/anker_powerbank_abschaltung.md)
8. Nitecore: 60 mA Mindeststrom — https://lumentac.freshdesk.com/support/solutions/articles/5000874580 → [C_nitecore_lowcurrent_60mA.md](../sources/C_nitecore_lowcurrent_60mA.md)
9. Adapt4: ≤60 mA, 2 h Timeout — https://www.jar-systems.com/knowledge-base/how-does-the-low-current-charging-mode-on-my-active-charge-power-banks-work → [C_jarsystems_lowcurrent.md](../sources/C_jarsystems_lowcurrent.md)

**Spannung / Systeme**
10. HEATDRY: warum 7,4 V — https://heatdryclothing.com/en/information-centre/battery-type-information-centre/ → [C_heatdry_batterietypen.md](../sources/C_heatdry_batterietypen.md)
11. Macna 9,6–24 W @7,4 V / 20–50 W @12 V — https://trike-magazin.de/ratgeber/heizweste-motorrad/ → [C_trike_heizweste_12v.md](../sources/C_trike_heizweste_12v.md)
12. Adafruit: PD-Trigger, 12 V optional — https://learn.adafruit.com/usb-pd-hacks/things-to-know.md → [C_adafruit_usb_pd_hacks.md](../sources/C_adafruit_usb_pd_hacks.md)
13. PD-Trigger-Boards/Anleitung — https://www.alexwhittemore.com/notes-on-usb-pd-triggers-and-zy12pdn-instructions/ → [C_alexw_pd_trigger.md](../sources/C_alexw_pd_trigger.md)
14. Alpenheat AJ4 im Radtest (7,4 V, 16,3 Wh, 2–8 h) — https://radtouren.de/rad-produkte/testberichte/alpenheat-aj4 → [C_radtouren_alpenheat_aj4.md](../sources/C_radtouren_alpenheat_aj4.md)
15. Lenz-Laufzeittabellen — https://lenzproducts.com/en/pages/heating-time-battery-life → [C_lenz_laufzeit.md](../sources/C_lenz_laufzeit.md)
16. Glovii Handschuhe 8 W, 7,4 V / 2100 mAh — https://glovii.com/product.php?model=GLG → [C_glovii_handschuhe_spec.md](../sources/C_glovii_handschuhe_spec.md)

**Physiologie**
17. Heizweste Thermopuppe: 5 W @0 °C, 13 W @−10 °C, Wirkungsgrad 55/27 % — https://pubmed.ncbi.nlm.nih.gov/19901001/ → [C_epmc_19901001_heizweste_manikin.md](../sources/C_epmc_19901001_heizweste_manikin.md)
18. Rumpfheizung → Fingertemperatur 34,9 / 31,2 / 18,3 / 12,1 °C — https://pubmed.ncbi.nlm.nih.gov/11356812/ → [C_epmc_11356812_torso_heating_haende.md](../sources/C_epmc_11356812_torso_heating_haende.md)
19. Rumpfheizung reduziert „kalte Hände/Füße" — https://pubmed.ncbi.nlm.nih.gov/37245814/ → [C_epmc_37245814_torso_heating.md](../sources/C_epmc_37245814_torso_heating.md)
20. Muskelkühlung −12/−21 % Leistung — https://pubmed.ncbi.nlm.nih.gov/3678224/ → [C_epmc_3678224_muskeltemperatur_beine.md](../sources/C_epmc_3678224_muskeltemperatur_beine.md)
21. DGA Raynaud-Ratgeber — https://www.dga-gefaessmedizin.de/fileadmin/user_upload/Patienten/Ratgeber/13825011_Raynaud_Ratgeber_2025_148x148.pdf → [C_dga_raynaud_ratgeber.md](../sources/C_dga_raynaud_ratgeber.md)

**Sicherheit**
22. Moritz/Henriques Zeit-Temperatur-Tabelle — https://pmc.ncbi.nlm.nih.gov/articles/PMC11076053/ → [C_pmc_scald_burns.md](../sources/C_pmc_scald_burns.md)
23. TÜV-Verband 09/2026 (44 °C, GS, DIN EN 60335-2-17, Waschen, Akku) — https://www.presseportal.de/pm/65031/6360007 → [C_tuev_presseportal_heizkleidung.md](../sources/C_tuev_presseportal_heizkleidung.md)
24. TÜV-Warnung Akkubrände — https://www.netzwelt.de/news/259688-beheizbare-kleidung-tuev-warntfehler-socken-jacken-braende-ausloesen.html → [C_netzwelt_tuev_akkubrand.md](../sources/C_netzwelt_tuev_akkubrand.md)
25. Erythema ab igne 43–47 °C — https://www.aerztezeitung.de/Medizin/Laptop-auf-dem-Schoss-mit-Nebenwirkungen-210163.html → [C_aerztezeitung_erythema_ab_igne.md](../sources/C_aerztezeitung_erythema_ab_igne.md)
26. Apotheken Umschau 40–50 °C — https://www.apotheken-umschau.de/krankheiten-symptome/hautkrankheiten/toasted-skin-syndrom-wenn-die-waermflasche-die-haut-schaedigt-909111.html → [C_apothekenumschau_toastedskin.md](../sources/C_apothekenumschau_toastedskin.md)
27. Barmer Toasted Skin — https://www.barmer.de/presse/presseinformationen/newsletter-gesundheit-im-blick/toasted-skin-syndrom-1491874 → [C_barmer_toastedskin.md](../sources/C_barmer_toastedskin.md)
28. ZDF Heizkleidungs-Check — https://www.zdfheute.de/ratgeber/beheizbare-kleidung-jacke-handschuhe-winter-frieren-powerbank-100.html → [C_zdf_heizkleidung_check.md](../sources/C_zdf_heizkleidung_check.md)
29. Kinderklinik Augsburg: Wärmflasche max. 45 °C, nicht auf die Haut — https://uk-augsburg.de/kliniken/kinderklinik-augsburg-mutter-kind-zentrum-schwaben/nachrichten/aktuelles/details/verbruehungen-bei-kindern-sind-im-winter-besonders-haeufig → [C_uk_augsburg_verbruehungen.md](../sources/C_uk_augsburg_verbruehungen.md)

**Rad / Alternativen**
30. Windchill-Tabelle Pendeln — https://cocape.de/2025/03/22/radfahren-im-winter-guide-pendler-kaelte/ → [C_cocape_winterpendeln.md](../sources/C_cocape_winterpendeln.md)
31. MeteoSchweiz Windchill-Definition — https://www.meteoschweiz.admin.ch/wetter/wetter-und-klima-von-a-bis-z/windchill.html → [C_meteoschweiz_windchill.md](../sources/C_meteoschweiz_windchill.md)
32. Cube Knielinge 20,97 € — https://www.bikepalast.com/bekleidung/accessoires/aermlinge-beinlinge/knieling-cube-blackline.html → [C_bikepalast_cube_knieling.md](../sources/C_bikepalast_cube_knieling.md)
33. Löffler WS-Trägerhose 94,95 € — https://www.rosebikes.de/p/loeffler-m-bike-bib-tights-ws-elastic-windstopper-traegerhose-lang-2717731 → [C_rose_loeffler_ws_hose.md](../sources/C_rose_loeffler_ws_hose.md)
34. Chiba Lobster 57,95 € — https://www.rosebikes.de/de/p/chiba-thermo-lobster-winter-fahrradhandschuhe-164442 → [C_rose_chiba_lobster.md](../sources/C_rose_chiba_lobster.md)
35. Günstige USB-Weste im Praxistest („modest warmth", 5 min Anlauf) — https://www.beginnerbiker.com/2019/01/cheap-chinese-heated-vest-review/ → [C_beginnerbiker_cheap_vest.md](../sources/C_beginnerbiker_cheap_vest.md)

---

## 8. Wärmebilanz-Rechner: Oberschenkel vorne vs. 5-W-Pad

*Alle Zahlen in diesem Abschnitt sind **eigene Rechnung** auf Basis der unten genannten Quellen. Die Formel ist bewusst einfach (stationär, nur Konvektion) — sie zeigt die Größenordnung, nicht das letzte Kelvin.*

### 8.1 Bausteine (jeder mit Quelle)

**a) Konvektion am Körper: `h_c = 12,1 · √v`**
ISO 7730 (Fanger/PMV) setzt den konvektiven Wärmeübergangskoeffizienten als das Maximum aus freier und erzwungener Konvektion:

```
h_c = max( 2,38 · |t_cl − t_a|^0,25 ,  12,1 · √v_ar )     [W/(m²·K)], v in m/s
```

Quelle: ISO 7730:1984, Gleichung (1) — https://cdn.standards.iteh.ai/samples/14566/f8d5f8a0d573403c876a28fd7de956f4/ISO-7730-1984.pdf → [sources/C_iso7730_hc_formel.md](../sources/C_iso7730_hc_formel.md)

Damit ergibt sich für Pendelgeschwindigkeiten:

| Geschwindigkeit | h_c |
|---|---|
| 10 km/h (2,8 m/s) | 20,2 W/(m²·K) |
| 15 km/h (4,2 m/s) | 24,7 W/(m²·K) |
| **20 km/h (5,6 m/s)** | **28,5 W/(m²·K)** |
| 25 km/h (6,9 m/s) | 31,9 W/(m²·K) |
| 30 km/h (8,3 m/s) | 34,9 W/(m²·K) |

*Eigene Rechnung mit der Formel oben.*

**Plausibilitätscheck aus der Radsport-Forschung:** Eine CFD-Studie an 19 Körpersegmenten eines Radfahrers findet „**hohe CHTCs für die Beine**, Arme, Hände und Füße" und leitet Korrelationen der Form `h ∝ v^0,84` ab (Exponent für alle Segmente und Positionen gleich, Mittelwert 0,84). Die Beine sind also genau die Zonen mit dem stärksten konvektiven Wärmeübergang — und damit die Zonen, die am schnellsten auskühlen.
Quelle: Defraeye et al. 2011, J Biomech — https://pubmed.ncbi.nlm.nih.gov/21497817/ → [sources/C_epmc_defraeye_cyclist_chct.md](../sources/C_epmc_defraeye_cyclist_chct.md)

**b) Kleidungsisolierung: 1 clo = 0,155 m²·K/W**
Quelle: ISO 7730:1984, Fußnote 2 („1 unit of thermal resistance of clothing = 1 clo = 0,155 m²·°C/W") → [sources/C_iso7730_hc_formel.md](../sources/C_iso7730_hc_formel.md)
ebenso ISO 9920:1995, Abschnitt 2 → [sources/C_iso9920_normauszug.md](../sources/C_iso9920_normauszug.md)

Gemessene clo-Werte für Beinbekleidung (AShRAE 55 / ISO 9920):

| Beinbekleidung | clo | R in m²·K/W |
|---|---|---|
| nackte Beine | 0 | 0 |
| hauchdünne Strumpfhose (15–20 den) | 0,02 | 0,003 |
| blickdichte Strumpfhose (40–80 den) | 0,10 | 0,016 |
| **dünne Hose / Lycra-Tights** | **0,15** | **0,023** |
| dickere Hose / gefütterte Jeans | 0,24 | 0,037 |

Quelle: https://whetherwear.com/clothing-insulation-data → [sources/C_whetherwear_clo_legwear.md](../sources/C_whetherwear_clo_legwear.md)
Wichtig steht dort auch: clo wird **in Windstille** gemessen; „zwei Kleidungsstücke mit gleichem clo sind bei Wind nicht mehr vergleichbar".

**c) Wind zerstört Isolation — und Luftdurchlässigkeit entscheidet wie stark**
- ISO 9920 behandelt das in **Abschnitt 5** („Influence of body movements and wind on the thermal insulation"): „Die Körperhaltung und Bewegungen des Trägers (Pumpeffekt) und das Eindringen von Luft durch die Kleidung aufgrund erhöhter Luftgeschwindigkeit **verändern die Wärmeisolierung**." Für windempfindliche Kleidung wird die „resultant insulation" (I_T,r) statt der statischen verwendet.
  Quelle: ISO 9920:1995, Inhaltsverzeichnis + Abschnitt 3.1 → [sources/C_iso9920_normauszug.md](../sources/C_iso9920_normauszug.md)
- Meta-Analyse über mehrere Studien: Für Wind und die Kombination Bewegung+Wind braucht es **getrennte Gleichungen** für normale Arbeitskleidung und Kältekleidung, und „für Kältekleidung gab es einen Effekt der **Luftdurchlässigkeit** (hohe Luftdurchlässigkeit → größerer Effekt)".
  Quelle: Havenith & Nilsson 2004, Eur J Appl Physiol — https://pubmed.ncbi.nlm.nih.gov/15138827/ → [sources/C_epmc_havenith_wind_meta.md](../sources/C_epmc_havenith_wind_meta.md)

➡️ Für den Rechner heißt das: Eine **dünne, luftdurchlässige** Tight verliert bei 20 km/h einen großen Teil ihrer Isolation — wie viel, hängt laut Meta-Analyse vor allem an der Luftdurchlässigkeit des Stoffs und ist nicht als eine Zahl angegeben. Eine **winddichte** Lage verhindert genau diesen Luftaustausch. Ich rechne die dünne Tight deshalb zweimal: einmal mit voller Isolation (Schönwetter-Fall) und einmal mit **50 % Verlust** (Annahme, die ich offen als solche kennzeichne).

**d) Fläche: Oberschenkel vorne**
- Lund-Browder-Tabelle (Erwachsener): **jeder Oberschenkel = 9,5 % der Körperoberfläche**.
  Quelle: https://galaxyoftools.com/rule-of-nines-calculator → [sources/C_ruleofnines_lundbrowder.md](../sources/C_ruleofnines_lundbrowder.md)
- Körperoberfläche Erwachsener ~**1,9 m²** (Du-Bois-Formel für 1,80 m / 75 kg; eigene Rechnung, Standardwert).
  → ein Oberschenkel ≈ 0,18 m² **gesamt**, die **Vorderseite** (halbe Fläche) ≈ **0,09 m²**.
- Ich rechne konservativ mit **0,06 m² pro Bein** (nur der wirklich freiliegende, windexponierte vordere Streifen zwischen Hüfte und Knie). Wer die ganze Vorderseite ansetzt, multipliziert die Wärmeverluste mit 1,5.

**e) Hauttemperatur**
- **Annahme im Rechner: T_Haut = 30 °C.** Das ist ein plausibler Wert für bedeckte Haut bei 0 °C: unbedeckte Haut an Händen und Füßen liegt deutlich tiefer, der Rumpf höher (33–35 °C). Die Rechnung ist darauf empfindlich — bei 28 °C sinken alle Verluste um ~7 %, bei 32 °C steigen sie um ~7 % (eigene Rechnung).
- Passend dazu: Eine Übersichtsarbeit zu Kältekleidung findet, dass **mehr Isolation am Rumpf als an Händen und Füßen** die physiologische Wärmespeicherung unterstützt und die Kerntemperatur hält — hands/feet überisolieren kann bei langer Exposition sogar kontraproduktiv sein. Das stützt die Empfehlung aus Abschnitt 5 (Weste vor Handschuh-Pads).
  Quelle: https://pubmed.ncbi.nlm.nih.gov/29261076/ → [sources/C_epmc_coldweather_skin_temp.md](../sources/C_epmc_coldweather_skin_temp.md)

### 8.2 Die Formel

```
R_ges   = R_clo + 1/h_c          [m²·K/W]
q       = (T_Haut − T_Luft) / R_ges     [W/m²]
Q_Bein  = q · A                  [W]
```

Eingesetzt: T_Luft = 0 °C, T_Haut = 30 °C → ΔT = 30 K; v = 20 km/h → h_c = 28,5 → 1/h_c = 0,0351 m²·K/W; A = 0,06 m².

### 8.3 Ergebnis (eigene Rechnung)

| Fall | clo | R_clo | R_ges | q [W/m²] | **W pro Bein** | 5-W-Pad deckt | 6-W-Pad deckt |
|---|---|---|---|---|---|---|---|
| nackter Oberschenkel (Referenz) | 0 | 0 | 0,0351 | 856 | **51,3 W** | 10 % | 12 % |
| dünne Tight, Windstille gerechnet | 0,15 | 0,0233 | 0,0583 | 514 | **30,9 W** | 16 % | 19 % |
| **dünne Tight bei 20 km/h, −50 % Isolation** | 0,075 | 0,0116 | 0,0467 | 643 | **38,6 W** | **13 %** | **16 %** |
| **winddichte Thermotights** | 0,30 | 0,0465 | 0,0816 | 368 | **22,1 W** | **23 %** | **27 %** |

Beide Beine, 20 km/h, 0 °C:

| Vergleich | Verlust beide Beine | Ersparnis durch winddicht |
|---|---|---|
| nackt | 103 W | — |
| dünne Tight im Wind | 77 W | — |
| winddichte Thermotights | 44 W | **−33 W** |

### 8.4 Was das heißt (in einfachen Worten)

1. **Ein 5-W-Pad deckt nur 13–23 % des Wärmeverlusts** an der Vorderseite eines Oberschenkels. Es ist kein Heizungersatz, sondern ein „Warmer Fleck" — angenehm, aber die Physik gewinnt der Fahrtwind.
2. **Die winddichte Hose spart pro Bein ~16 W** gegenüber der dünnen Tight im Wind — das entspricht **gut drei 5-W-Pads**, an beiden Beinen sechs. Deshalb: Windstopper-Hose (94,95 €, Abschnitt 7) vor Pad-Kauf.
3. **Das Pad wirkt trotzdem:** 5 W auf 0,06 m² sind 83 W/m². Mit dem Wärmedurchgang der Tight sind das ca. **+4 K Hauttemperatur** (dünn) bzw. **+7 K** (winddicht). Genau dieser lokale Unterschied ist das, was man als „angenehm warm" spürt — vor allem, weil er die Haut aus dem Bereich bringt, in dem Kälte weh tut.
4. **Pad + Windschutz zusammen** sind der einzige sinnvolle Aufbau: ohne Windschutz heizt das Pad gegen den Fahrtwind, mit Windschutz hält die Wärme dort, wo sie hingehört.

**Grenzen der Rechnung (wichtig für die Ehrlichkeit):**
- **Strahlung fehlt.** Bei 0 °C klarer Nacht strahlt der Oberschenkel zusätzlich zur Umgebung — der echte Verlust ist **höher** als hier.
- **Verdunstung/Schweiß fehlt** — bei Anstrengung kühlt es zusätzlich.
- **Stationär gerechnet:** Der Körper heizt von innen nach; die Hauttemperatur sinkt in Wirklichkeit langsam, das Pad verlangsamt nur das Absinken.
- **Kein Kontaktwiderstand, kein Druck:** Ein eng gespanntes Pad liegt besser an (mehr Wärme kommt an), ein zu festes Band drückt die Durchblutung ab (siehe 6.1).
- **0,06 m² ist die kleine Annahme.** Bei 0,09 m² sind alle Verluste 1,5× so groß und das Pad deckt nur noch 9–15 %.

### 8.5 Quellen zu Abschnitt 8

36. ISO 7730:1984 — h_c = 12,1·√v, 1 clo = 0,155 m²·K/W — https://cdn.standards.iteh.ai/samples/14566/f8d5f8a0d573403c876a28fd7de956f4/ISO-7730-1984.pdf → [C_iso7730_hc_formel.md](../sources/C_iso7730_hc_formel.md)
37. ISO 9920:1995 (Auszug) — clo-Definition, Abschnitt 5 „Wind und Bewegung" — https://cdn.standards.iteh.ai/samples/17803/b5e5fb0234774c9f978caf01ef64bed4/ISO-9920-1995.pdf → [C_iso9920_normauszug.md](../sources/C_iso9920_normauszug.md)
38. clo-Werte Beinbekleidung (AShRAE 55 / ISO 9920) — https://whetherwear.com/clothing-insulation-data → [C_whetherwear_clo_legwear.md](../sources/C_whetherwear_clo_legwear.md)
39. Havenith & Nilsson 2004, Meta-Analyse Wind/Bewegung, Luftdurchlässigkeit — https://pubmed.ncbi.nlm.nih.gov/15138827/ → [C_epmc_havenith_wind_meta.md](../sources/C_epmc_havenith_wind_meta.md)
40. Defraeye et al. 2011, CHTC pro Körpersegment beim Radfahrer, h ∝ v^0,84 — https://pubmed.ncbi.nlm.nih.gov/21497817/ → [C_epmc_defraeye_cyclist_chct.md](../sources/C_epmc_defraeye_cyclist_chct.md)
41. Lund-Browder, Oberschenkel 9,5 % KOF (Erwachsener) — https://galaxyoftools.com/rule-of-nines-calculator → [C_ruleofnines_lundbrowder.md](../sources/C_ruleofnines_lundbrowder.md)
42. Hauttemperatur 28 °C mittel / 24 °C Finger / 20 °C Zehen bei −10 °C — https://pubmed.ncbi.nlm.nih.gov/29261076/ → [C_epmc_coldweather_skin_temp.md](../sources/C_epmc_coldweather_skin_temp.md)
43. pythermalcomfort: I_T, I_cl, I_a, „resultant insulation" nach ISO 9920 — https://pythermalcomfort.readthedocs.io/en/latest/documentation/clothing.html → [C_pythermalcomfort_clothing.md](../sources/C_pythermalcomfort_clothing.md)
