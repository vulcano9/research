# Dossier F: „Erzwungene Nachfrage" in Deutschland – Gesetze, Pflichten, Gebühren, Fördertöpfe als Datenquellen für Geschäftsideen

Stand: 13.12.2026 · Alle Beträge pro Jahr, wenn nicht anders angegeben.

---

## 1. Erfüllungsaufwand: die amtliche Datenbank und die Gesamtzahlen

**OnDEA (Online-Datenbank des Erfüllungsaufwands, Destatis)**
- Rechtsgrundlage § 8 NKRG; erfasst alle Bundes-Regelungsvorhaben mit Ex-ante-Schätzung.
- Umfang: **über 2.900 Regelungsvorhaben**, aufgegliedert in **über 28.000 Vorgaben**, getrennt nach Bürgern/Wirtschaft/Verwaltung; Bürokratiekosten der Wirtschaft separat ausgewiesen; Nachmessung frühestens 2 Jahre nach Inkrafttreten. [Quelle: https://www.destatis.de/DE/Themen/Staat/Buerokratiekosten/Erfuellungsaufwand/OnDEA.html | sources/ondea.md]
- Datenfelder je Vorgabe: jährlicher Erfüllungsaufwand (Tsd. €), jährlicher Zeitaufwand (h), Kosten pro Fall, Ressort, Rechtsnorm, Themenbereich, Historie. Beispiel-Datensatz: https://www.ondea.de/SiteGlobals/Functions/Datenbank/Vorgaben/Einzelansicht/Vorgabe_Einzelansicht.html?idVorgabe=82081
- Berechnung: Erfüllungsaufwand = (Fallzahl × Zeitaufwand × Lohnkosten) + (Fallzahl × Sachkosten); Werkzeuge **ERBEX** bzw. E-Gesetzgebung. [Quelle: https://www.destatis.de/DE/Themen/Staat/Buerokratiekosten/Ex-ante-Schaetzung/Methoden/Methode.html | sources/ondea.md]
- **Zugang/Maschinenlesbarkeit: nur Web-Oberfläche.** Keine dokumentierte offene JSON-API gefunden; ondea.de/DE/ERBEX/ERBEX_node.html am 13.12.2026 nicht abrufbar (HTTP 400). Ein vollständiger Datendump ist nicht öffentlich. → *strukturelle Lücke: wer OnDEA sauber scraped/normalisiert, hat ein Alleinstellungs-Dataset.*

**Gesamtzahlen (mehrere, divergierende Messungen – wichtig!)**
- Bürokratiekosten der Wirtschaft aus Informationspflichten (Bundesrecht): **62,5 Mrd. €** (Stand Januar 2026), Vorjahr 66,6 Mrd.; **12.364 Informationspflichten**. [Quelle: https://www.heise.de/news/Berichtspflichten-62-Milliarden-Euro-Buerokratiekosten-fuer-Unternehmen-11151828.html | sources/heise_buerokratiekosten_2026.md]
- NKR-Jahresbericht 2025: **64 Mrd. € Bürokratiekosten/Jahr**; jährlicher Erfüllungsaufwand im Berichtszeitraum Juli 2024–Juni 2025 **−3,2 Mrd. €** (Wirtschaft −1,0; Verwaltung −1,7; Bürger −0,5); kumuliert seit 2011 **+13,2 Mrd. €**; einmaliger Erfüllungsaufwand kumuliert **+39,8 Mrd. €**. [Quelle: https://www.normenkontrollrat.bund.de/Webs/NKR/SharedDocs/Pressemitteilungen/DE/2025/2025-10-02-nkr-jahresbericht-2025.html | sources/nkr_jahresbericht_2025.md]
- Breitere Definition (IW/INSM 2026): **~100.000 Einzelbestimmungen**, **64 Mrd. €** laufende Kosten – ohne EU-Recht, Landes-/Kommunalrecht und Erfüllungsaufwand. [Quelle: https://www.iwkoeln.de/fileadmin/user_upload/Studien/Gutachten/PDF/2026/IW-INSM-Gutachten-B%C3%BCrokratie-in-Deutschland.pdf | sources/iw_insm_buerokratie_2026.md]
- Wohlstandsverlust (nicht Kosten): **bis 146 Mrd. €/Jahr** durch Bürokratie; +96 Mrd. € bei Verwaltungsdigitalisierung auf dänischem Niveau (ifo/IHK München, 2024). [Quelle: https://www.ifo.de/pressemitteilung/2024-11-14/buerokratie-deutschland-kostet-jaehrlich-146-milliarden-euro | sources/ifo_146_mrd.md]
- Personaleffekt: IAB – Betriebe haben seit 2022 **~325.000 Beschäftigte** zusätzlich nur für Bürokratie eingestellt. [Quelle: s. heise | sources/heise_buerokratiekosten_2026.md]

**Die 10 teuersten Pflichten – gibt es nicht als Liste**
- Weder Destatis/OnDEA noch NKR veröffentlichen ein Ranking „Top 10 Pflichten". OnDEA erlaubt Filterung, aber keine öffentliche Rangliste; das Belastungsbarometer deckt nur Statistikpflichten ab: **230 Mio. €** zum 1.1.2026, <1 % der Bürokratiekosten. [Quelle: https://www.destatis.de/DE/Themen/Staat/Buerokratiekosten/Erfuellungsaufwand/belastungsbarometer.html | sources/destatis_belastungsbarometer.md]
- Belegbare größte Einzelblöcke (Jahreskosten, soweit beziffert): NIS-2 **2,2 Mrd. €** (s. §2), CSRD **1,4 Mrd. €** (s. §2), DSGVO (von Unternehmen als größte Einzelbelastung genannt, kein amtlicher €-Wert belegt) [Quelle: heise | sources/heise_buerokratiekosten_2026.md]. Ein vollständiges Ranking ist eine offene Datenlücke, kein belegbarer Fakt.

---

## 2. Neue Pflichten mit Stichtagen 2025–2028

| Pflicht | Stichtag | Betroffene | Kosten | Quelle |
|---|---|---|---|---|
| **E-Rechnung Empfang** | 1.1.2025 | alle B2B-Unternehmen inkl. Kleinunternehmer | unbelegt (kein belastbarer amtlicher €-Wert gefunden) | [IHK Kassel-Marburg](https://ihk.de/kassel-marburg/beratung-service/e-rechnung-6158474) sources/erechnung.md |
| **E-Rechnung Ausstellen** | 1.1.2027 (>800.000 € Umsatz), 1.1.2028 (alle; §19-UStG ausgenommen) | gestaffelt alle Unternehmen | s. o. | ebd. |
| **BFSG** | 28.6.2025 (Terminals bis 2040) | Hersteller/Händler/Importeure + Dienstleistungsanbieter; Kleinstunternehmen <10 MA **und** ≤2 Mio. € ausgenommen | **62 Mio. €/Jahr**, **212,3 Mio. € einmalig**, davon 3,135 Mio. Bürokratiekosten | [BT-Drs. 19/28653](https://dserver.bundestag.de/btd/19/286/1928653.pdf) sources/bfsg.md |
| **NIS-2 (BSIG-Novelle)** | in Kraft 6.12.2025; Registrierung; Meldepflichten | **~29.500** beaufsichtigte Einrichtungen (vorher 4.500); bis 30.9.2026 **20.141 registriert** (13.252 wE / 6.837 bwE) → ~9.400 säumig | **2,1 Mrd. € einmalig + 2,2 Mrd. €/Jahr** (≈70.000 € + 73.000 € je Unternehmen) | [BSI](https://www.bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2025/251205_NIS-2-Umsetzungsgesetz_in-Kraft.html), [BSI in Zahlen](https://www.bsi.bund.de/DE/Themen/Regulierte-Wirtschaft/NIS-2-regulierte-Unternehmen/NIS-2-in-Zahlen/nis-2-in-zahlen.html), [secjur](https://secjur.com/blog/nis2-kosten) sources/bsi_nis2.md, secjur_nis2_kosten.md |
| **AI Act Art. 4 KI-Kompetenz** | 2.2.2025 | alle Anbieter/Betreiber von KI, unabhängig von Größe/Branche | kein amtlicher €-Wert; Markt: 37 % der Unternehmen (10+ MA) nutzen 2026 KI, 65 % der Nichtnutzer nennen fehlendes Wissen | [EU-Kommission](https://digital-strategy.ec.europa.eu/de/faqs/navigating-ai-act), [BNetzA](https://www.bundesnetzagentur.de/DE/Fachthemen/Digitales/KI/_functions/Hinweispapier.pdf?__blob=publicationFile&v=2), [Destatis](https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/11/PD26_408_52911.html) sources/ai_act_digital_omnibus.md, destatis_ki_nutzung_2026.md |
| **AI Act Hochrisiko** | **verschoben** auf 2.12.2027 (standalone) / 2.8.2028 (eingebettet); VO (EU) 2026/1744 | Anbieter/Betreiber von Hochrisiko-KI | Sanktionen bis 15 Mio. €/3 % bzw. 35 Mio. €/7 % | [Rat 29.6.2026](https://www.consilium.europa.eu/de/press/press-releases/2026/06/29/artificial-intelligence-council-gives-final-green-light-to-simplify-and-streamline-rules/) sources/ai_act_digital_omnibus.md |
| **CSRD** | RL (EU) 2026/470, in Kraft 18.3.2026; Schwellen **>1.000 MA kumulativ >450 Mio. € Umsatz**; 1. Welle 2025/2026 ausgenommen; neue ESRS 21.9.2026 | ursprünglich **~15.000** deutsche Unternehmen, nach Omnibus nur ein Bruchteil | ursprünglich **750 Mio. € einmalig + 1,4 Mrd. €/Jahr** (BMJ) | [IWD](https://www.iwd.de/pdf/csrd-berichtspflicht-fuer-rund-15000-unternehmen-626952), [Rat](https://www.consilium.europa.eu/de/press/press-releases/2026/02/24/council-signs-off-simplification-of-sustainability-reporting-and-due-diligence-requirements-to-boost-eu-competitiveness/) sources/csrd_omnibus.md |
| **Wärmeplanung (WPG)** | 30.6.2026 (>100.000 EW), **30.6.2028** (<100.000 EW) | **~11.000 Kommunen**; mittelbar alle Gebäudeeigentümer | unbelegt (kommunaler Erfüllungsaufwand) | [Umweltpakt Bayern](https://umweltpakt.bayern.de/energie_klima/recht/bund/491/wpg-waermeplanungsgesetz) sources/wpg_waermeplanung.md |
| **Grundsteuer-Reform** | Erklärungen ab 1.7.2022, Frist 31.10.2022 (verlängert); Bescheide ab 2025 | **~36 Mio. wirtschaftliche Einheiten**; Bayern 6,4 Mio.; BW 1,4 Mio. Einsprüche | Nachfragespitze, kein amtlicher €-Wert | [BMF](https://www.bundesfinanzministerium.de/Monatsberichte/2022/06/Inhalte/Kapitel-3-Analysen/3-1-erklaerung-grundsteuerreform.html) sources/grundsteuer.md |
| **Kassensicherung / 2. Kassengesetz** | **1.1.2028** TSE-Pflicht ab **100.000 €** Jahresumsatz; Ausnahme <12.000 € Barumsatz; digitaler Beleg statt Bonpflicht | Millionen kleiner Betriebe (Bäckerei, Imbiss, Laden, Handwerk); Bundestag 18.12.2026 | unbelegt | [Berliner Wirtschaft 9.12.2026](https://berliner-wirtschaft.de/politik/registrierkassenpflicht-2028-kassengesetz) sources/kassengesetz_2028.md |
| **Verpackungsgesetz / LUCID** | laufend; ab 12.8.2026 Bevollmächtigtenpflicht für ausländische Hersteller (§ 5 VerpackDG) | **1.991.939** Registrierungen (21.9.2026), 2024: 1 Mio., 2019: 55.000 | unbelegt (Systembeteiligungsentgelte) | [eprgermanyrep/ZSVR-Register](https://eprgermanyrep.com/de/daten/lucid-anzahl-registrierter-hersteller/) sources/lucid_verpackung.md |
| **Hinweisgeberschutzgesetz** | 2.7.2023; 50–249 MA seit 17.12.2023 | alle Arbeitgeber **ab 50 Beschäftigten** (Anzahl nicht amtlich veröffentlicht – unbelegt) | unbelegt | [§12 HinSchG](https://www.gesetze-im-internet.de/hinschg/%5F%5F12.html) sources/hinweisgeber.md |
| **EU-Batterieverordnung** | Sorgfaltspflichten **verschoben auf 18.8.2027** (VO (EU) 2025/1561); Batteriepass gestaffelt | "große Wirtschaftsakteure" ≥40 Mio. € Umsatz; KMU ausgenommen | unbelegt | [BMZ/rue](https://rue.bmz.de/rue/veroeffentlichungen/309182-309182) sources/batterieverordnung.md |
| **Digitaler Produktpass (ESPR)** | Registry Juli 2026; erste delegierte Rechtsakte 2026 (Eisen/Stahl); Textilien/Reifen/Alu 2027; Möbel 2028; Matratzen/IKT 2029; danach ≥18 Monate Übergang | Hersteller je Produktgruppe | unbelegt | [EU-Kommission](https://single-market-economy.ec.europa.eu/single-market/digital-product-passport_en) sources/dpp_espr.md |
| **EUDR (Entwaldung)** | **30.12.2026** (große), **30.6.2027** (Kleinste/Kleinunternehmen) – zweite Verschiebung durch VO (EU) 2025/2650 | Marktteilnehmer/Händler der 7 Rohstoffe | unbelegt | [EU Access2Markets](https://trade.ec.europa.eu/access-to-markets/de/news/verzoegerung-bis-dezember-2026-und-weitere-entwicklungen-bei-der-umsetzung-der-eudr-verordnung) sources/eudr.md |

**Muster:** Die teuersten neuen Pflichten sind EU-getrieben und werden **systematisch verschoben** (AI Act +16 Monate, EUDR +24 Monate, Batterie +24 Monate, CSRD massiv verkleinert). Wer auf ein Stichtagsgeschäft setzt, braucht Puffer und eine Zweitverwertung der Software.

---

## 3. Feste Gebührenordnungen – Preisböden, die bei KI-sinkenden Kosten die Marge heben

- **StBVV**: 5. Verordnung zur Änderung, BGBl. 2025 I Nr. 105, **Gebührenerhöhung in Kraft 1.7.2025** (Prozentsatz der Anhebung nicht belegt); verweist in Rechtsbehelfsverfahren aufs RVG. [Quelle: https://stbk-duesseldorf.de/verguetungsrecht-aenderungen-der-stbvv-und-des-rvg-2850955/ | sources/gebuehren_2025.md]
- **RVG**: KostBRÄG 2025 (BGBl. 2025 I Nr. 109), **+6 % linear ab 1.6.2025**; unterste Wertstufe 51,50 €. [Quelle: https://anwaltsblatt.anwaltverein.de/de/themen/recht-gesetz/rvg-kostbraeg-2025 | sources/gebuehren_2025.md]
- **GNotKG**: Wertgebühren, zuletzt geändert 10.12.2025; z. B. 200.000 € Geschäftswert → 140 € Gebühr; keine freie Vereinbarung für Amtsgeschäfte. [Quelle: https://www.gesetze-im-internet.de/gnotkg/BJNR258610013.html | sources/notare_wp.md]
- **HOAI**: **kein verbindliches Preisrecht mehr seit Januar 2021** (EuGH C-377/17, 4.7.2019 – Mindest-/Höchstsätze europarechtswidrig); Honorartafeln bleiben Orientierung, freie Vereinbarung. [Quelle: https://www.bundeswirtschaftsministerium.de/Redaktion/DE/Dossier/OeffentlicheAuftraegeUndVergabe/honorarordnung_fuer_architekten_und_ingenieure_hoai.html | sources/architekten_ingenieure.md]
- **GOÄ**: Novelle steht kurz vor dem Referentenentwurf (BÄK/PKV-Appell 25.11.2026); **Inkrafttreten realistisch Anfang 2028**. [Quelle: https://www.bundesaerztekammer.de/themen/aerzte/honorar/goae-novellierung, https://www.iww.de/aaa/recht/goae-reform-der-weg-bis-zum-inkrafttreten-einer-goaeneu-f177683 | sources/mvz_goae.md]
- **JVEG**: **+9 % ab 1.6.2025**; M1 87 €/h, M2 98 €/h, M3 131 €/h. [Quelle: https://www.ingenieurkammer.de/aktuelles/detail/neue-verguetungssaetze-fuer-sachverstaendige | sources/gebuehren_2025.md]
- **BVSK-Honorartabelle Kfz-Gutachter**: existiert (HON 2024), konkrete Sätze nicht belegt (PDF nicht ausgewertet) – **unbelegt**.
- **Prüfsachverständige (Bauordnungen)**: Länderrecht, keine einheitliche Gebührenordnung – **unbelegt**.
- **Schornsteinfeger**: Gebühren nach KÜO/§ 22 SchfHwG, **rein kostendeckend**, alle 5 Jahre zu prüfen; hoheitlicher Teil ~20 % eines Bezirks mit ~150.000 € Umsatz/Jahr. [Quelle: https://www.bundesrat.de/SharedDocs/drucksachen/2020/0001-0100/93-20.pdf?__blob=publicationFile&v=1 | sources/schornsteinfeger.md]

**Marktvolumen der Berufe**
- Steuerberatung/WP: **42,17 Mrd. €** Umsatz 2024 (+2,2 %); **105.953** Kammermitglieder; **53.932 Praxen**, davon 15.232 anerkannte Berufsausübungsgesellschaften. [Quelle: https://www.dsgv.de/api/download/6429/... , https://www.bstbk.de/mediapool/bstbk/ebooks/Berufsstatistik-2025/ | sources/steuerberater_markt.md]
- Rechtsberatung: **28,8 Mrd. €** (Destatis-Aufbereitung, ~63.800 Unternehmen) bzw. **40,4 Mrd. USD** (Euromonitor 2025, 146.695 Unternehmen); **167.547** Anwälte, Ø Kanzleumsatz 910.000 €, Median 166.000 €. [Quelle: https://de.statista.com/themen/1479/rechtsberatung/, https://www.brak.de/fileadmin/04_fuer_journalisten/statistiken/2026/star2025_bericht.pdf | sources/anwaelte_markt.md]
- Notare: **1.707 Unternehmen**, **2,582 Mrd. €** (2024), Ø 1,51 Mio. €. [Quelle: https://nischenradar.de/nische/notare/ | sources/notare_wp.md]
- Architektur-/Ingenieurbüros: **108.294 Unternehmen**, **82,9 Mrd. €** (2024), Ø 765.166 €. [Quelle: https://finanzstatistiken.de/branchen/architektur-und-ingenieurbueros/ | sources/architekten_ingenieure.md]
- MVZ: **5.305** Zentren, **33.850** Ärzte/Psychotherapeuten, 95 % angestellt, Ø 6,4 je MVZ. [Quelle: https://www.kbv.de/documents/infothek/zahlen-und-fakten/mvz/mvz-aktuell.pdf | sources/mvz_goae.md]

---

## 4. Berufsrecht und Eigentum: wer darf wen besitzen

- **Anwälte**: Fremdbesitzverbot gilt fort. **EuGH C-295/23 (Halmer), 19.12.2024**: Verbot reiner Finanzinvestoren an Rechtsanwaltsgesellschaften ist **zulässig** und durch anwaltliche Unabhängigkeit gerechtfertigt. [Quelle: https://rakba.de/f/e/source/Aktuelles/2024/12/PM-EuGH.pdf | sources/eugh_halmer.md]
- **BRAO-Reform 2022**: Berufsausübungsgesellschaften (§§ 59b ff.) – Gesellschafter nur Anwälte und Angehörige bestimmter Berufe; **mittelbarer Fremdbesitz über Treuhand/Gewinnbeteiligung ausdrücklich unzulässig** (§ 59i Abs. 3); Name „Rechtsanwaltsgesellschaft" nur bei Anwaltsmehrheit in Gesellschaft und Geschäftsführung. [Quelle: https://anwaltsblatt.anwaltverein.de/files/anwaltsblatt.de/anwaltsblatt-online/2022-411.pdf | sources/eugh_halmer.md]
- **Steuerberater**: **9. StBÄndG, verkündet 2.7.2026** – Fremdbesitzverbot **verschärft** (neuer § 55a Abs. 1 S. 3: Anerkennungsvoraussetzungen gelten für **alle mittelbaren Beteiligungsebenen**), **in Kraft 3.7.2026**, **ohne Übergangsregelung/Bestandsschutz**. [Quelle: https://stbk-sh.de/aktuelles/9-steuerberatungsaenderungsgesetz-im-bundesgesetzblatt-veroeffentlicht, https://www.heuking.de/... | sources/fremdbesitz_stberg_2026.md]
- **Wirtschaftsprüfer**: mittelbarer Fremdbesitz nur bei Erfüllung der Berufsanforderungen auf jeder Beteiligungsebene (WPO/Abschlussprüferrichtlinie, WPK-Verlautbarung). [Quelle: https://wpk.de/neu/mittelbarer-fremdbesitz-an-wirtschaftspruefungsgesellschaften-abschlussprueferrichtlinie-und-wirtschaftsprueferordnung-weisen-den-weg | sources/notare_wp.md]
- **Ärzte/MVZ**: MVZ muss von Ärzten oder zugelassenen Trägern (Krankenhaus, Dialyse, gemeinnützig) getragen und ärztlich geführt werden; reine Finanzinvestoren sind als Träger nicht zugelassen. [Quelle: https://mvzsnrw.de/ratgeber/mvz-traegerschaft-wer-steht-dahinter | sources/mvz_goae.md]
- **Ingenieurbüro**: kein gesetzlicher Zulassungsvorbehalt, keine Kammerpflicht für die Rechtsform → **frei verkäuflich, frei finanzierbar** (der einzige große beratende Beruf ohne Fremdbesitzschranke).
- **Was darf KI-Software ohne Zulassung?** BGH I ZR 113/20 (smartlaw, 2021): Vertragsgenerator mit Standardklauseln = **keine Rechtsdienstleistung**, weil keine „konkrete Angelegenheit". [Quelle: https://www.bundesgerichtshof.de/SharedDocs/Entscheidungen/DE/Zivilsenate/I_ZS/2020/I_ZR_113-20.pdf | sources/bgh_smartlaw_rdg.md]
  Grenze: individuelle Beratung im realen Einzelfall bleibt erlaubnispflichtig (§ 2 Abs. 1, § 3 RDG, Untersagung/Bußgeld). OpenAI hat deshalb Ende 2025 die Nutzung von ChatGPT für erlaubnispflichtige Rechtsberatung untersagt. [Quelle: https://www.beck-aktuell.de/rechtsbranche/legal-tech-digitalisierung/chatgpt-individuelle-rechtsberatung-ki-jura-rechtsdienstleistung-2025-11-11 | sources/bgh_smartlaw_rdg.md]
  → Markt für „Legal-Tech im Graubereich plus menschlicher Letztentscheidung" ist rechtlich stabil; vollautonome Beratung ist es nicht.

---

## 5. Fördertöpfe

- **Förderdatenbank des Bundes**: im Juli 2026 **fast 2.500 Programme** (Länder 1.809, Bund 591, EU 51); Drittanbieter-Import 13.12.2026: **2.505**. [Quelle: https://www.schwarzbuch.de/wissenswertes/fokus-foerderprogramme, https://unternehmensfoerdermittel.de/aktuell | sources/foerdertoepfe.md]
- **Maschinenlesbarkeit: ja** – xml-/Export-Schnittstelle der Förderdatenbank existiert (Schnittstellenbeschreibung Download XML), Drittanbieter ziehen nächtlich. [Quelle: https://foerderdatenbank.de/FDB/Content/DE/Download/Anlage/Aktuelles/2026/schnittstellenbeschreibung-download-xml.pdf?__blob=publicationFile&v=5 | sources/foerdertoepfe.md]
- **Gesamtvolumen**: Subventionen aller Ebenen (Bund/Länder/Gemeinden/ERP/EU) **104 Mrd. € (2026, Schätzung)**; Finanzhilfen an Unternehmenssektoren **61,8 Mrd. € = 41,2 %** (Freiburger Subventionsbericht 2026). [Quelle: https://www.familienunternehmen.de/.../freiburger_subventionsbericht_2026..., https://www.germany-facts.com/kennzahl/subventionen-aller-ebenen-bund-laender-gemeinden-erp-eu | sources/foerdertoepfe.md]
- **Nicht abgerufene Mittel (der wichtigste Hebel)**: KTF 2025 nur **72 %** abgerufen – **26,6 von 36 Mrd. €**, **10 Mrd. €** blieben liegen, davon BEG **2,5 Mrd. €** (12,9 Mrd. € ausgezahlt), Mikroelektronik 1,8 Mrd. €; SVIK 24 statt 37 Mrd. €. [Quelle: https://www.finanznachrichten.de/nachrichten-2026-06/68672751-mittel-aus-klimafonds-wurden-2025-nicht-vollstaendig-abgerufen-003.htm | sources/ktf_beg.md]
- **BAFA-Energieberatung (EBW)**: **50 %** des Honorars, max. **650 €** (1–2 WE) bzw. **850 €** (ab 3 WE), +250 € je WEG. [Quelle: https://www.bafa.de/DE/Energie/Energieberatung/Energieberatung_Wohngebaeude/energieberatung_wohngebaeude_node.html | sources/ktf_beg.md]
- **BEG-Nachfrage 2025**: **146.739** Bewilligungen im H1 2025 (Vorjahresvergleichszeitraum 48.023), davon **124.595** Wärmepumpen. [Quelle: https://www.zfk.de/politik/deutschland/beg-foerderung-2025-waermepumpen-antraege-rekord | sources/ktf_beg.md]
- **Forschungszulage**: **28.168** Unternehmen / **69.582** Vorhaben (16.9.2020–30.9.2026); BMG ab 2026 **12 Mio. €**, ZEW-Schätzung **~4 Mrd. €/Jahr** Fördervolumen. [Quelle: https://www.bescheinigung-forschungszulage.de/..., https://novaris-consulting.com/forschungszulage-report-2026 | sources/foerdermittelberater.md]
- **Honorare Fördermittelberater**: keine Gebührenordnung; Stundensatz 80–200 €, Tagessatz 600–1.500 €, Pauschale 2.500–15.000 €, **Erfolgshonorar 5–20 %**; marktüblich konkret: 7,5 % mit Grundvergütung / 9 % rein erfolgsbasiert (Zuschüsse), 1,75 % / 2 % (Forschungszulage). [Quelle: https://foerdermittelheft.de/beratungskosten-und-verguetungsmodelle-bewerten, https://www.subventa.de/ | sources/foerdermittelberater.md]

---

## 6. Pflichtprüfungen mit Wiederkehr

- **Hauptuntersuchung (§ 29 StVZO)**: 2024 **31,05 Mio.** Untersuchungen; TÜV 11,65 Mio. (37,5 %), DEKRA 10,10 Mio. (32,5 %), GTÜ 4,95 Mio. (15,9 %), KÜS 3,20 Mio. (10,3 %), FSP 1,14 Mio. (3,7 %). XLSX frei (FU 1/2024, 23.10.2025). [Quelle: https://www.kba.de/DE/Statistik/Fahrzeuge/Fahrzeuguntersuchungen/_fahrzeuguntersuchungen_inhalt.html | sources/kba_hauptuntersuchung.md]
- **Aufzüge**: **723.270** geprüfte Anlagen 2025, **~1,1 Mio.** Prüfungen (Haupt-/Zwischenprüfung im Jahreswechsel + Änderungs-/Wiederinbetriebnahmeprüfungen); 10,8 % erhebliche, 0,8 % gefährliche Mängel, ~3.000 Stilllegungen. [Quelle: https://www.technische-ueberwachung.de/fileadmin/user_upload/Content_local/2026_Anlagensicherheitsreport_Web.pdf | sources/pruefungen_technisch.md]
- **DGUV V3 (Elektro)**: keine amtliche Prüfungsstatistik (unbelegt); Marktpreise 3,90–4,25 €/Gerät, Mittelstand-Beispiel 1.775–3.115 €/Zyklus + ~440 € Dokumentation/Jahr. [Quelle: https://www.ram-fm.de/dguv3-prufung, https://certiscan.de/tools/dguv-v3-kosten-rechner | sources/pruefungen_technisch.md]
- **Legionellen (TrinkwV § 31)**: **~2 Mio.** Mehrfamilienhäuser mit zentraler Warmwasserbereitung; jährlich (öffentlich) bzw. alle 3 Jahre (gewerblich). [Quelle: https://www.stadtwerke-karlsruhe.de/de/pk/dienstleistungen/legionellen-pruefung.php | sources/legionellen_rauchmelder.md]
- **Rauchmelder**: 91 % haben Geräte, nur **49 %** erfüllen die Landesbauordnungen, nur **34 %** haben vollständig ausgestattet **und** im letzten Jahr geprüft → riesige Wartungslücke. [Quelle: https://www.feuerwehrmagazin.de/nachrichten/rauchmelder-nur-jeder-dritte-erfuellt-ausstattung-und-pruefung-145890 | sources/legionellen_rauchmelder.md]
- **Schornsteinfeger**: **7.700 Kehrbezirke**, 7.500 Betriebe, 21.000 Beschäftigte, **~30 Mio.** betreute Haushalte; hoheitlich ~20 % von ~150.000 € Umsatz/Bezirk. [Quelle: https://www.schornsteinfeger.de/.../06-2024-zahlen-und-fakten.pdf | sources/schornsteinfeger.md]
- **Brandschutz / Sonderbauprüfungen**: Länderrecht, keine bundesweite Statistik – **unbelegt** (Markt existiert über Prüfsachverständige, Zahlen fehlen öffentlich).

---

## Tabelle: Pflicht/Gebühr/Fördertopf | Betroffene | € pro Jahr | Stichtag | Datenquelle maschinenlesbar

| Pflicht / Gebühr / Fördertopf | Betroffene | € pro Jahr | Stichtag | Datenquelle maschinenlesbar |
|---|---|---|---|---|
| Bürokratiekosten Wirtschaft gesamt | alle Unternehmen | 62,5–64 Mrd. € | laufend | ja (Destatis-Statistik), OnDEA nur Web |
| OnDEA-Erfüllungsaufwand | 2.900 Vorhaben / 28.000 Vorgaben | je Vorgabe ausgewiesen | laufend | **nein** (nur HTML) |
| E-Rechnung | alle B2B-Unternehmen | unbelegt | 1.1.2025 / 1.1.2027 / 1.1.2028 | nein (Gesetzestext) |
| BFSG | Hersteller/Händler/Dienstleister | 62 Mio. € + 212,3 Mio. einmalig | 28.6.2025 | nein (BT-Drs. PDF) |
| NIS-2 | 29.500 Einrichtungen (20.141 registriert) | 2,2 Mrd. € + 2,1 Mrd. einmalig | 6.12.2025 | teilweise (BSI-Übersichten) |
| AI Act Art. 4 | alle KI-Anbieter/Betreiber (37 % der Firmen nutzen KI) | unbelegt | 2.2.2025 | nein |
| AI Act Hochrisiko | Hochrisiko-Anbieter | unbelegt | 2.12.2027 / 2.8.2028 | nein |
| CSRD (nach Omnibus) | ~15.000 → deutlich weniger | 1,4 Mrd. € + 750 Mio. einmalig | GJ 2027, RL in Kraft 18.3.2026 | nein |
| Wärmeplanung | 11.000 Kommunen | unbelegt | 30.6.2026 / 30.6.2028 | nein |
| Grundsteuer | 36 Mio. Einheiten | unbelegt | 2022–2025 | teilweise (Länder-Statistiken) |
| 2. Kassengesetz / TSE | Betriebe >100.000 € Umsatz | unbelegt | 1.1.2028 | nein |
| Verpackung / LUCID | 1.991.939 Registrierungen | unbelegt | laufend, 12.8.2026 | **ja** (öffentliches Register) |
| Hinweisgeberschutz | Arbeitgeber ab 50 MA | unbelegt | 2.7.2023 / 17.12.2023 | nein |
| EU-BatterieVO Sorgfalt | Akteure ≥40 Mio. € Umsatz | unbelegt | 18.8.2027 | nein |
| ESPR / DPP | Hersteller je Produktgruppe | unbelegt | 2026–2029 + 18 Monate | nein (Registry im Aufbau) |
| EUDR | Marktteilnehmer 7 Rohstoffe | unbelegt | 30.12.2026 / 30.6.2027 | nein |
| StBVV | 105.953 StB, 53.932 Praxen | 42,17 Mrd. € Branchenumsatz | 1.7.2025 | nein |
| RVG | 167.547 Anwälte | 28,8–40,4 Mrd. € | 1.6.2025 | nein |
| GNotKG | 1.707 Notariate | 2,58 Mrd. € | 10.12.2025 (Änd.) | nein |
| HOAI | 108.294 Büros | 82,9 Mrd. € | frei seit 2021 | nein |
| GOÄ | ~150.000 Ärzte (PKB-Abrechnung) | unbelegt | vsl. 2028 | nein |
| JVEG | Gerichtssachverständige | 87/98/131 €/h | 1.6.2025 | nein |
| Schornsteinfeger | 7.700 Bezirke, 30 Mio. Haushalte | ~150.000 €/Bezirk | laufend, 5-Jahres-Review | nein |
| Förderdatenbank Bund | 2.505 Programme | 61,8–104 Mrd. € Subventionen | laufend | **ja** (XML-Export) |
| KTF/BEG | 146.739 Bewilligungen H1 2025 | 12,9 Mrd. € (BEG 2025), 10 Mrd. € nicht abgerufen | laufend | teilweise |
| BAFA-Energieberatung | Eigentümer/WEG | 50 %, max. 650/850 € | laufend | nein |
| Forschungszulage | 28.168 Unternehmen | ~4 Mrd. € (ZEW-Schätzung) | laufend, BMG 12 Mio. € ab 2026 | teilweise (BSFZ-Statistik) |
| Hauptuntersuchung | 31,05 Mio. Prüfungen | unbelegt (Gebühren ~150 €) | jährlich | **ja** (KBA XLSX) |
| Aufzugsprüfung | 723.270 Anlagen, ~1,1 Mio. Prüfungen | unbelegt | jährlich | nein (PDF-Report) |
| DGUV V3 | alle Betriebe mit Elektrogeräten | 3,90–4,25 €/Gerät | zyklisch | nein |
| Legionellenprüfung | ~2 Mio. MFH | unbelegt | 1–3 Jahre | nein |
| Rauchmelderprüfung | ~40 Mio. Wohnungen | unbelegt | jährlich | nein |

---

## Überraschungen

1. **Der EuGH hat das Fremdbesitzverbot für Anwälte 2024 bestätigt, nicht gekippt** (C-295/23 Halmer). Die erwartete Öffnung für Finanzinvestoren kam nicht – Kapital kann Rechtsanwaltsgesellschaften weiter nicht skalieren.
2. **Das Steuerberater-Fremdbesitzverbot wurde 2026 sogar verschärft** (9. StBÄndG, in Kraft 3.7.2026, Durchgriff auf alle Beteiligungsebenen, kein Bestandsschutz) – während alle über „mehr Kapital für Kanzleien" diskutierten.
3. **Die amtliche Bürokostenmessung ist blind für EU-Recht**: 64 Mrd. € (nur Bundesrecht) vs. 100.000 Einzelbestimmungen inkl. EU; die reale Belastung wächst laut Umfragen, während der Bürokratieindex auf ~94 fällt.
4. **Die "Statistikpflichten", über die politisch am lautesten gestritten wird, sind mit 230 Mio. € weniger als 0,4 % der Bürokosten** – der Adressat für Produkte liegt woanders (DSGVO, NIS-2, CSRD, Fachverfahren).
5. **Fördermittel scheitern nicht an fehlendem Geld, sondern am Abruf**: 10 Mrd. € KTF-Mittel blieben 2025 liegen (72 % Abrufquote), davon 2,5 Mrd. € im BEG – und der Bundesrechnungshof stellt fest, dass es gar keine Übersicht über verausgabte/offene Fördermittel gibt.
6. **Die EU verschiebt fast alles**: AI Act Hochrisiko 2026 → 2027/2028, EUDR zweimal verschoben (2024 → 2026), Batterie-Sorgfalt 2025 → 2027, CSRD per Omnibus halbiert. Stichtagsgeschäft ohne Puffer ist ein Geschäftsmodellrisiko.
7. **NIS-2 ist die größte neue Einzelpflicht**: 29.500 Einrichtungen, ~4,3 Mrd. € gesamt (2,1 einmalig + 2,2 jährlich) – mehr als die gesamten bisherigen Bürokosten der Statistikpflichten um den Faktor 19.
8. **Compliance-Lücken sind größer als Compliance-Pflichten**: nur 34 % der Hauseigentümer erfüllen Rauchmelder-Ausstattung **und** Prüfung; ~9.400 NIS-2-pflichtige Einrichtungen hatten sich bis 30.9.2026 nicht registriert. Der Markt für Nachholung ist größer als der für Ersterfüllung.

## Offene Fragen

- Gibt es einen offiziellen OnDEA-Export/API (ERBEX-Schnittstelle) für Forschung/Produkte – und zu welchen Konditionen? Seite war am 13.12.2026 nicht erreichbar.
- Wie viele Unternehmen sind nach dem CSRD-Omnibus in Deutschland tatsächlich noch berichtspflichtig (Amtliche Zahl fehlt; Schätzungen 2.000–5.000)?
- Wie viele Unternehmen sind vom Hinweisgeberschutzgesetz real erfasst (50+ Beschäftigte) – keine amtliche Zahl gefunden.
- €-Volumen und Stundensätze der BVSK-Honorartabelle 2025/2026 sowie der Prüfsachverständigen-Gebührenordnungen der Länder (nicht ausgewertet).
- Wie hoch ist der gesamte jährliche Mittelabruf der Förderdatenbank-Programme (Bund + Länder + EU)? Existiert laut Bundesrechnungshof nicht als Übersicht.
- Ist die E-Rechnung-Ausstellungspflicht 2027/2028 mit einer amtlichen Erfüllungsaufwand-Schätzung hinterlegt (OnDEA-Vorgabe)? Nicht geprüft, weil OnDEA nicht durchsuchbar gescrapt werden konnte.
