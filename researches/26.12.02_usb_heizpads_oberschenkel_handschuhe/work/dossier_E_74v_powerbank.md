# USB-Powerbank statt 7,4-V-Akku? Lenz, Alpenheat, Glovii und generische Heizkleidung

Stand: 02.12.2026. Alle Preise in EUR inkl. MwSt., Abruf am 02.12.2026.
Frage: Kann man 7,4-V-Heizkleidung (Lenz, Alpenheat, Glovii, generische „7.4V heated vest“ mit DC-3,5×1,35- oder 5,5×2,1-Stecker) mit einer normalen USB-Powerbank betreiben statt mit dem teuren Herstellerakku?

## Verdikt in einem Satz

- **Lenz: geht nicht** (auch nicht „nur mit Kabel“). Der Lenz-Akku hat **3,7 V Ausgang** und wird mit **Druckknöpfen** angesteckt; die Heizstufen-Steuerung sitzt **im Akku**. Ein USB-Adapter existiert bei Lenz nicht, nur ein Ladegerät für die Akkus. Nachbau = Basteln mit Druckknopf-Kontakten, ohne Stufen und ohne Schutz.
- **Alpenheat: geht nicht** ohne Basteln. Die Weste/Hose läuft an einem **7,4-V-Akku (BP3c/BP9)**; USB-C dient **nur zum Laden** dieses Akkus. Der AC47-Adapter ist ein **Ladeadapter** für PD/QC-Netzteile, kein Betriebsadapter.
- **Glovii: je Produkt**. Einige Sachen sind für 5-V-Powerbank gebaut (Muff GF41, Poncho GU1G), die 7,4-V-Handschuhe (z. B. GI2B) nicht.
- **Generische 7,4-V-Weste: geht, mit Einschränkungen.** Zwei Wege: (a) USB-C-PD-Trigger-Kabel 5 V→9 V, ca. 10 €, oder (b) eine Heizwesten-Powerbank mit echtem **7,4-V-DC-Ausgang**, ca. 40 €. Der 9-V-Weg überlastet das Heizelement rechnerisch um **Faktor 1,48**.

---

## 1. Lenz – warum es nicht geht

### 1.1 Anschluss: Druckknöpfe, kein Stecker

Lenz beschreibt den Anschluss auf allen Produktseiten gleich: „Die lithium packs werden mit **Druckknöpfen** angeschlossen“ (Produktbeschreibung rcB 2000: https://lenzproducts.com/en/products/lithium-pack-rcb-2000-usb; die Seite antwortet curl und ketch am 02.12.2026 mit 429/403 – Zitat aus dem Seiten-Text, den die ketch-Suche am selben Tag zurückgab). Auch die Set-Seite sagt: „Batteries connect easily to heating products via **press studs**“ (https://lenzproducts.com/en/products/set-heat-pants-1-0-rcb-1800). Es gibt also **keinen DC-Hohlstecker**, an den ein USB-Kabel passt. Zwei Metallknöpfe am Akku, zwei Gegenstücke am Kleidungsstück.

Beleg aus der Bedienungsanleitung (PDF, HTTP 200):
- Lenz, „Sicherheitshinweise/Gebrauchsanweisung“ rcB 2000/rcB 1400: „**Ausgang: 3,7 V / 4000 mAh**“ (rcB 2000) bzw. „3,7 V / 2800 mAh“ (rcB 1400); die Charge Box hat „Eingang 5 VDC/2A, Ausgang 5 VDC/2A“.
  → https://cdn.shopify.com/s/files/1/0254/0388/3572/files/Lenz-Lithium-Pack-rcB-2000-rcB-1400-Sicherheitshinweise-Gebrauchsanweisung.pdf
  → Kopie: `sources/E_lenz_manual_rcb2000_technik.md`
- Heat Pack 2.0: „**Ausgang: 3.7 VDC / 2400 mAh**“.
  → https://cdn.shopify.com/s/files/1/0254/0388/3572/files/Lenz-Heat-Pack-2-0-Instruction-Manual_30ff2864-cf47-47b8-9e16-53fad0a26c53.pdf
  → Kopie: `sources/E_lenz_manual_heatpack2_technik.md`

**Wichtig für die Ausgangsfrage:** Die Annahme „Lenz braucht 7,4 V“ stimmt nicht. Lenz gibt **3,7 V** als Ausgang an – das ist die Spannung **einer** Lithium-Zelle; ein 7,4-V-Pack hätte zwei Zellen in Reihe. Ein USB-Anschluss mit 5 V liegt damit **über** der Lenz-Spannung: Leistung würde auf (5 / 3,7)² = **1,83-fach** steigen.

### 1.2 Die Steuerung sitzt im Akku, nicht im Kleidungsstück

Der Lenz-Akku hat die Taste, die drei Stufen, die Bluetooth-Steuerung (Heat App) und die Schutzschaltung. Die Hose selbst ist nur ein Heizelement. Wer den Akku durch eine Powerbank ersetzt, verliert:
- die drei Heizstufen (nur noch „volle Leistung“),
- die App/Bluetooth,
- Tiefentlade-, Kurzschluss- und Temperaturschutz des Originalakkus,
- die Laufzeit-Anzeige.

### 1.3 Lenz verkauft keinen USB-Betriebsadapter

Was Lenz an Elektrik-Zubehör hat:
- **USB-Ladegerät** für die RCB-Akkus (lädt den Akku über USB, betreibt aber nicht die Kleidung): „With the compact Lenz USB Charger you can easily **charge your RCB batteries** … via a USB port.“ Auf die Frage „Can I use the charger with any power bank?“ antwortet der Händler: „Yes, as long as the power bank has a standard USB output, you can **charge** your Lenz batteries with it.“
  → https://ski-shop.ch/en/lenz-socken/lenz-usb-charger-heating-socks/ar11023 (HTTP 200, 39,00 CHF)
  → Kopie: `sources/E_lenz_usb_charger.md`
- **Verlängerungskabel** 120 cm für die Akkus (damit der Akku in die Hosentasche kann): https://lenzproducts.com/en/products/extension-cord-120-cm-heat-socks
- Ladegerät/Ladeschale, Kompatibilität „mit Ladegerät von rcB 1200, rcB 1400, rcB 1800 und rcB 2000“.

Ein Kabel „Powerbank → Druckknopf“ gibt es bei Lenz **nicht**. In den durchsuchten Shops (Lenz, Amazon.de, Fachhändler) fand sich kein solches Produkt.

### 1.4 Was Basteln konkret bedeuten würde

1. Zwei Druckknopf-Gegenstücke (ca. 2 cm Abstand, aus dem Produktfoto geschätzt – kein Lenz-Maß) auf ein Kabel löten.
2. Eine **3,7-V**-Quelle bauen. Eine 5-V-Powerbank direkt ankleben bedeutet 1,83-fache Leistung; mit einem Buck-Wandler auf 3,7 V wäre es korrekt, aber dann fehlt immer noch jede Regelung.
3. Es gibt **keine Temperaturregelung** und keine Abschaltung. Das Element heizt dauerhaft auf voller Stufe, bis man den Stecker zieht.
4. Garantie und CE-Betrieb des Kleidungsstücks sind damit weg; die Hose ist dann ein Selbstbau-Elektrogerät am Körper.

**Fazit Lenz: „geht nicht“ (nur mit Bastelei und dann schlechter als original).** Der einzige sinnvolle Weg zu weniger Kosten ist ein **kleinerer Originalakku**, nicht eine Powerbank.

### 1.5 Gibt es einen günstigeren Lenz-kompatiblen Drittanbieter-Akku?

**Nein, gefunden wurde keiner.** In den Treffern bei Amazon.de, Idealo, Fachhändlern (bergfritz, jagdwelt24, thewarmingstore, cozywinters, snowleader) sind ausschließlich **Original-Lenz-Packs** (rcB 1200/1400/1800/2000, Heat Pack 2.0). Kein Nachbau mit Lenz-Druckknopf. Grund: Der Druckknopf-Anschluss plus Steuerungselektronik ist proprietär; ein Nachbau müsste Lenz-Mechanik und Protokoll nachahmen.

Preisvergleich Original (vom 27.11.2026, siehe `../26.11.27_heizhose_akku_ersatz_groesse_m/sources/links_preise.md`):
- rcB 2000 (USB-C), **1 Paar 219,95 €** (Lenz)
- rcB 1200, Paar **164,95 €** (Amazon.de B00ISU0NVA)
- **Heat Pack 2.0 (USB-C), 1 Paar 126,05 €** (sportfits.eu), ohne Bluetooth, 3 Stufen, 2400 mAh, 8,88 Wh, „bis zu 13–14 h“ auf niedriger Stufe
- Einzelne „Accupacks“ gibt es vereinzelt (z. B. snowleader „rcB 1400 (Single)“), meist teuer pro Stück.

→ Für die Lenz Heat Pants ist der **Heat Pack 2.0 (126,05 €)** die günstigste original-kompatible Lösung, nicht eine Powerbank.

---

## 2. Alpenheat – 7,4 V, aber USB nur zum Laden

Beheizte Unterhose **AJ6 (FIRE-PANTLINER)**:
- „High power rechargeable Li-Ion batteries **7.4 V / 2.2 Ah / 16.3 Wh**“, 3 Stufen, 2–5 h, Akku BP9 im rechten Hosensack, Schalter am Bund.
- „Charging options: The battery can be **charged** by plugging the USB charging cable LG33 into the USB charging adapter LG34 … It is also possible to **charge** the battery using an alternative USB socket … power bank, laptop or in the car.“
  → https://alpenheat.com/en/products/heated-clothing/heated-underpants
  → Kopie: `sources/E_alpenheat_aj6_unterhose.md`

Weste **AJ34 (FIRE-PERFORMANCE)**: gleiches Bild, 7,4 V / 2,2 Ah / 16,3 Wh, USB-C **nur zum Laden** des BP3c.
→ https://alpenheat.com/en/products/heated-clothing/knitted-fleece-heated-vest
→ Kopie: `sources/E_alpenheat_weste_aj34.md`

**AC47 USB-C PD/QC Adapter**: „enables the **safe use of compatible ALPENHEAT products with USB-C power sources** that do not provide a fixed output voltage … USB-PD and USB-QC chargers … power banks“. Das klingt nach Betrieb, ist aber der **Ladeadapter**: Das Alpenheat-Ladegerät (LG34c) hat 5 V/2,4 A; moderne PD-Quellen liefern nicht fest 5 V, deshalb setzt der AC47 die Spannung auf 5 V fest. Er ist „already included with selected ALPENHEAT products“ und als Ersatz erhältlich.
→ https://alpenheat.com/en/accessories/shoe-dryers/ac47-usb-c-pdqc-adapter
→ Kopie: `sources/E_alpenheat_ac47.md`

**Fazit Alpenheat: „geht nicht“ ohne Basteln** – das Kleidungsstück hängt am 7,4-V-Akku mit Schalter; USB ist Ladeanschluss.

---

## 3. Glovii – gemischt

- **7,4-V-Handschuhe** (z. B. GI2B): „Power supply: included **7.4V, 2100mAh** Li-Poly batteries, heating power 8 W“ → nicht USB-betreibbar. https://glovii.com/en/697-gi2b-heated-gloves.html
- **USB-Produkte**: Muff GF41 „for a power bank“, 9 W, „ships without a power bank, so you can use your own“ (https://glovii.com/product.php?model=GF41); Poncho GU1G „works with any 2A powerbank“ (https://glovii.com/en/672-gu1g-heated-glove-mittens.html).

**Fazit Glovii:** Wenn das Produkt ausdrücklich „USB / power bank“ sagt, ja. Bei 7,4-V-Akkugeräten nein.
Kopien: `sources/E_glovii_gi2b.md`, `sources/E_glovii_gf41_muff.md`, `sources/E_glovii_gu1g_poncho.md` (curl bekommt 403, Text über ketch).

---

## 4. Generische 7,4-V-Heizkleidung – die zwei realen Wege

### Weg A: USB-C-PD-Trigger-Kabel (5 V → 9 V)

Produktbeispiel **Penitue 7,4 V/9 V USB-C auf DC, 29 cm, 4,0-mm-Klinke**:
- Amazon.de B0FNMNXJNN, **9,99 €**, Status **„Auf Lager“** (Verkäufer RASHKOV DD STORE), laut JSON „IN_STOCK“.
- „Der erhitzte Westeadapter ist für Strombanken ausgelegt, die **USB-C PD3.0 oder PD4.0** unterstützen … perfekt mit … Ororo und anderen Marken kompatibel“.
- „**Nicht** kompatibel“ mit Kleidung mit „5,5-mm- oder 3,5-mm-Schnittstelle“ – es ist eine **4,0-mm**-Klinke.
→ https://www.amazon.de/dp/B0FNMNXJNN (HTTP 200)
→ Kopie: `sources/E_amz_penitue_9v_kabel.md`

Zweites Beispiel **XZGm 9-V-Step-Up-Adapter** (B0F66HHVYF): „funktioniert nur mit **QC 3.0** Power Bank oder **PD**-Funktion Powerbank. Nicht geeignet für Powerbank-Versionen mit 1,0 A, 2,0 A, 2,1 A, 3 A“; kompatibel mit 3,5 mm und 4,0 mm, **nicht** mit 12-V-Jacken (5,5 mm). Am 02.12.2026 **nicht verfügbar** („Derzeit nicht verfügbar“).
→ https://www.amazon.de/dp/B0F66HHVYF (HTTP 200)
→ Kopie: `sources/E_amz_xzgm_9v_kabel.md`

**Technik:** Das Kabel ist im Kern ein **PD-Trigger** (handelt 9 V aus) plus ggf. Boost. Es liefert nur, was die Powerbank per PD/QC freigibt. Eine „normale“ 5-V/2-A-Powerbank ohne PD/QC gibt 5 V – dann heizt die Weste kaum oder gar nicht.

### Weg B: Powerbank mit echtem 7,4-V-DC-Ausgang

Produktbeispiel **Hecusma Powerbank für Heizweste, 7,4 V/5 V, 20.000 mAh**:
- Amazon.de B0FDGD4XFX, **39,89 €**, **„Auf Lager“**.
- „neben dem **7,4 V DC-Anschluss** über einen **5 V USB-Anschluss** … mit den meisten 7,4-V- und 5-V-beheizten Kleidungsstücken kompatibel“; „zwei zusätzliche DC-Adapter“ im Lieferumfang; „**Non-Sleep-Design**“ (schaltet nicht wegen zu geringer Last ab); „bis zu 12 Stunden“ (6 h hoch / 9 h mittel / 12 h niedrig); Schutzfunktionen Kurzschluss/Überladung/Temperatur.
→ https://www.amazon.de/dp/B0FDGD4XFX (HTTP 200)
→ Kopie: `sources/E_amz_hecusma_powerbank_74v.md`

Das ist für generische Westen der **saubere** Weg: echte 7,4 V, kein Überspannungsfaktor, Adapter für gängige DC-Größen dabei. Aber: Kapazität „20.000 mAh“ ist bei 3,7-V-Zellen gerechnet; bei 7,4 V bleiben ca. **37 Wh**, also ähnlich einem Lenz-Paar.

### 4.1 Die Rechnung, die man kennen muss

Heizelement = Widerstand. Leistung P = U² / R. Steigt die Spannung, steigt die Leistung **quadratisch**.

| Quelle | Spannung | Faktor Leistung gegen 7,4 V | Faktor gegen 3,7 V (Lenz) |
|---|---|---|---|
| Original 7,4-V-Akku | 7,4 V | 1,00 | – |
| USB-C PD 9 V (Trigger-Kabel) | 9,0 V | **1,48×** | – |
| USB 5 V an 7,4-V-Weste | 5,0 V | 0,46× (kaum warm) | – |
| USB 5 V an Lenz (3,7 V) | 5,0 V | – | **1,83×** |

Beispiel Weste mit 12 W bei 7,4 V (R ≈ 4,6 Ω): bei 9 V werden daraus **17,6 W**. Das ist mehr Wärme, aber auch mehr Strom aus der Powerbank und mehr Hitze im Element.

### 4.2 Stromgrenze der Powerbank

Ein 5-V/2,4-A-Ausgang (12 W) kann per Boost theoretisch 7,5 V bei ca. 1,5 A liefern (Wirkungsgrad ~100 % angenommen, real weniger). Reicht die Weste mehr, bricht die Spannung ein. Genau diese Rechnung steht im französischen Forum (unten). Deshalb: **PD/QC-Powerbank mit mindestens 18–27 W** (9 V/2–3 A) nehmen, nicht die kleine 5-V-Bank.

---

## 5. Erfahrungen aus Foren

**Futura-Sciences (Frankreich), 2023:** Nutzer will eine 7,4-V-Weste (2 Akkus, 2600 mAh) an der 5-V/2,4-A-USB-Buchse des Motorrads betreiben. Antwort eines Elektronik-Kenners:
- „est ce dangereux …? Si je m'en tiens strictement à la question, je vous réponds **non, ce n'est pas dangereux**.“
- Aber: „avec 5 V / 2,4 A, vous pouvez générer du 7,5 V mais évidemment en **1,6 A seulement** … Si elle consomme en tout moins de 1,5 A, ça va aller. Si elle consomme plus, le convertisseur va ramer et vous n'aurez pas 7,5 V.“
→ https://forums.futura-sciences.com/bricolage-decoration/934064-connecter-veste-chauffante-7-4-volt-prise-usb-moto-5-volts.html
→ Kopie: `sources/E_forum_futura_74v_auf_usb.md`

**Wild und Hund (Deutschland), Thread „Shooterking und andere Heizwesten“:** Mehrere Nutzer betreiben Westen mit eigener Powerbank. Zwei konkrete Probleme:
- Eine Härkila-Weste mit App schaltet in warmer Umgebung ab, weil die Weste zu wenig Strom zieht und die **Powerbank einschläft**: „die in warmer Umgebung keinen Strom mehr zieht und sich dann die Powerbank abschaltet. Man muss dann das System durch Stecker raus und rein resetten.“ Auf Nachfrage beim Hersteller: „Energiesparfunktion der mitgelieferten Powerbank … Das automatische Abschalten kann auch durch die Verwendung einer **Powerbank ohne Energiesparfunktion** umgangen werden.“
- Ein Nutzer hat eine Pinewood-Weste nach Kabelbruch „einfach **umgebaut auf USB** und somit mit jeder Powerbank zu betreiben“.
- Fazit eines anderen: lieber „eine einfache, gute Weste um die 50 Euro und eine ordentliche Powerbank dazu“, weil Ersatzakkus teuer sind.
→ https://forum.wildundhund.de/threads/shooterking-und-andere-heizwesten.129635/page-2
→ Kopie: `sources/E_forum_wildundhund_powerbank.md`

**Allgemein (heatedguide.de, 29.11.2026):** „Die meisten Heizwesten, Heizhandschuhe und Heizsocken arbeiten mit **7,4 V**. Einige Modelle nutzen **3,7 V**.“ Außerdem: Laufzeit hängt an Wh, nicht an mAh.
→ https://heatedguide.com/de/heizweste-akku
→ Kopie: `sources/E_heatedguide_akku_spannung.md`

**EastCamp (Hersteller-Ratgeber, 11/2026):** „Heated clothing runs on a small lithium battery or a power bank at a low voltage, between **3.7 and 7.4 volts** … **always use the battery that belongs with your product**.“
→ https://eastcamp.tech/en/guides/heated-clothing-batteries
→ Kopie: `sources/E_eastcamp_akkus.md`

**Reddit:** Die Threads r/batteries „5v battery to a device with a 7.4v output?“ (https://www.reddit.com/r/batteries/comments/10knd3h/) und r/AskElectronics „7.4v 2.4a Battery?“ (https://www.reddit.com/r/AskElectronics/comments/3nmf75/) sind thematisch genau die Frage, ließen sich am 02.12.2026 aber **nicht abrufen** (Reddit blockt ohne Login: HTTP 429/leere Seite, auch über Spiegelserver). Inhalt daher **nicht zitiert** – nur als Fundstelle genannt.

---

## 6. Risiken und Grenzen (ehrlich)

1. **Mehr Spannung = mehr Hitze, ungeprüft.** 9 V an 7,4 V sind 1,48× Leistung; kein Thermostat im Kabel. Manche Westen regeln im Kleidungsstück (dann bleibt die Stufe erhalten), viele regeln im Akku (dann heizt sie dauerhaft voll).
2. **Kein Schutz.** Originalakkus haben Schutz-PCB, Temperaturüberwachung, oft Abschaltung. Ein Trigger-Kabel hat nichts davon. Powerbank-Schutz greift nur auf der 5-V-Seite.
3. **Powerbank schläft ein.** Geringe Last → Auto-Off. Abhilfe: Powerbank ohne Energiesparfunktion („non-sleep“), oder ein zweites Gerät am zweiten Port laden.
4. **Stecker-Chaos.** 3,5×1,35 mm, 4,0 mm und 5,5×2,1 mm sind nicht kompatibel; Polarität (Plus innen/außen) ist nicht genormt. Falscher Adapter kann die Elektronik zerstören.
5. **Garantie und Versicherung.** Umbau am Kleidungsstück = Garantieverlust; selbst gebaute Elektrik am Körper ist ein Brandrisiko, das keine Versicherung gerne sieht.
6. **Kälte.** Li-Ion-Powerbank verliert bei Frost stark an Kapazität; im Hosensack warm halten.
7. **Kapazität wird oft geschönt.** 20.000 mAh bei 3,7 V = 74 Wh; bei 7,4 V nur 37 Wh.

---

## 7. Antwort auf die Ausgangsfrage, konkret

| Gerät | USB-Powerbank möglich? | Warum |
|---|---|---|
| Lenz Heat Pants (rcB 1200/1800/2000, Heat Pack 2.0) | **Nein** | 3,7 V, Druckknopf, Steuerung/Schutz im Akku, kein Adapter von Lenz |
| Alpenheat AJ6 / AJ34 | **Nein** (nur Laden) | 7,4-V-Akku BP9/BP3c, USB = Ladeanschluss |
| Glovii GI2B-Handschuhe | Nein | 7,4-V-Akku, 8 W |
| Glovii GF41 Muff, GU1G Poncho | **Ja** | ausdrücklich für USB-Powerbank gebaut |
| Generische 7,4-V-Weste/Hose (3,5/4,0/5,5 mm) | **Ja, mit Einschränkung** | PD-9-V-Kabel (ca. 10 €) oder 7,4-V-Powerbank (ca. 40 €); 1,48× Leistung, kein Schutz |

**Für die Lenz-Hose bleibt die günstigste saubere Lösung der Heat Pack 2.0 (1 Paar 126,05 €)** – keine Powerbank.

---

## 8. Quellen (alle am 02.12.2026 geprüft)

| # | Quelle | URL | HTTP | Kopie |
|---|---|---|---|---|
| 1 | Lenz Bedienungsanleitung rcB 2000/1400, technische Daten | https://cdn.shopify.com/s/files/1/0254/0388/3572/files/Lenz-Lithium-Pack-rcB-2000-rcB-1400-Sicherheitshinweise-Gebrauchsanweisung.pdf | 200 | `sources/E_lenz_manual_rcb2000_technik.md` |
| 2 | Lenz Bedienungsanleitung Heat Pack 2.0 | https://cdn.shopify.com/s/files/1/0254/0388/3572/files/Lenz-Heat-Pack-2-0-Instruction-Manual_30ff2864-cf47-47b8-9e16-53fad0a26c53.pdf | 200 | `sources/E_lenz_manual_heatpack2_technik.md` |
| 3 | Lenz USB-Ladegerät (nur Laden) | https://ski-shop.ch/en/lenz-socken/lenz-usb-charger-heating-socks/ar11023 | 200 | `sources/E_lenz_usb_charger.md` |
| 4 | Lenz Verlängerungskabel | https://lenzproducts.com/en/products/extension-cord-120-cm-heat-socks | 403 für curl; Text über ketch | – |
| 5 | Lenz rcB 2000 Produktseite (Druckknopf) | https://lenzproducts.com/en/products/lithium-pack-rcb-2000-usb | 429/403 (Shop-Mengenbremse); Text über ketch-Suche | – |
| 6 | Alpenheat AC47 USB-C PD/QC Adapter | https://alpenheat.com/en/accessories/shoe-dryers/ac47-usb-c-pdqc-adapter | 200 | `sources/E_alpenheat_ac47.md` |
| 7 | Alpenheat AJ6 beheizte Unterhose | https://alpenheat.com/en/products/heated-clothing/heated-underpants | 200 | `sources/E_alpenheat_aj6_unterhose.md` |
| 8 | Alpenheat AJ34 Weste | https://alpenheat.com/en/products/heated-clothing/knitted-fleece-heated-vest | 200 | `sources/E_alpenheat_weste_aj34.md` |
| 9 | Penitue 7,4 V/9 V USB-C-auf-DC-Kabel, 9,99 € | https://www.amazon.de/dp/B0FNMNXJNN | 200 | `sources/E_amz_penitue_9v_kabel.md` |
| 10 | Hecusma Powerbank 7,4 V/5 V 20.000 mAh, 39,89 € | https://www.amazon.de/dp/B0FDGD4XFX | 200 | `sources/E_amz_hecusma_powerbank_74v.md` |
| 11 | XZGm 9-V-Step-Up-Kabel (derzeit nicht verfügbar) | https://www.amazon.de/dp/B0F66HHVYF | 200 | `sources/E_amz_xzgm_9v_kabel.md` |
| 12 | Futura-Sciences: 7,4-V-Weste an 5-V-USB | https://forums.futura-sciences.com/bricolage-decoration/934064-connecter-veste-chauffante-7-4-volt-prise-usb-moto-5-volts.html | 200 | `sources/E_forum_futura_74v_auf_usb.md` |
| 13 | Wild und Hund: Heizwesten mit Powerbank | https://forum.wildundhund.de/threads/shooterking-und-andere-heizwesten.129635/page-2 | 200 | `sources/E_forum_wildundhund_powerbank.md` |
| 14 | heatedguide.de: Akku/Spannung | https://heatedguide.com/de/heizweste-akku | 200 | `sources/E_heatedguide_akku_spannung.md` |
| 15 | EastCamp: Akkus 3,7–7,4 V | https://eastcamp.tech/en/guides/heated-clothing-batteries | 200 | `sources/E_eastcamp_akkus.md` |
| 16 | Glovii GI2B (7,4 V, 8 W) | https://glovii.com/en/697-gi2b-heated-gloves.html | 403 für curl; Text über ketch | `sources/E_glovii_gi2b.md` |
| 17 | Glovii GF41 Muff (USB) | https://glovii.com/product.php?model=GF41 | 403 für curl; Text über ketch | `sources/E_glovii_gf41_muff.md` |
| 18 | Glovii GU1G Poncho (USB) | https://glovii.com/en/672-gu1g-heated-glove-mittens.html | 403 für curl; Text über ketch | `sources/E_glovii_gu1g_poncho.md` |
| 19 | Preise Lenz-Packs (27.11.2026) | `../26.11.27_heizhose_akku_ersatz_groesse_m/sources/links_preise.md` | – | im Projekt |

Nicht verwendet: Idealo, Galaxus, Metasport (Bot-Sperre), Reddit (Login-Zwang).
