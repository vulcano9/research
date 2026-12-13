#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Baut bericht.html aus work/inhalt.py und work/quellen.json."""
import html
import json
import os
import sys

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
sys.path.insert(0, BASE)
import inhalt as D  # noqa: E402

Q = json.load(open(os.path.join(BASE, "quellen.json"), encoding="utf-8"))
BYURL = {e["url"]: e for e in Q}

SHORT = {
    "https://epoch.ai/publications/the-plunging-price-of-thought": "Epoch AI: Preise für Denkleistung",
    "https://epoch.ai/publications/trends-in-gpu-price-performance": "Epoch AI: GPU-Preis und Leistung",
    "https://metr.org/blog/2026-11-20-q4-2026-capability-update": "METR: Fähigkeitsupdate",
    "https://www.anthropic.com/research/labor-market-impacts": "Anthropic: Arbeitsmarktwirkung",
    "https://www.destatis.de/DE/Presse/Pressemitteilungen/2026/11/PD26_408_52911.html": "Destatis: KI in Unternehmen 2026",
    "https://www.wzb.eu/de/pressemitteilung/europa-liegt-bei-ki-nutzung-am-arbeitsplatz-deutlich-hinter-den-usa-0": "WZB: KI am Arbeitsplatz",
    "https://www.kfw.de/%C3%9Cber-die-KfW/Newsroom/Aktuelles/News-Details_876800.html": "KfW: Nachfolge-Monitoring",
    "https://www.kfw.de/PDF/Download-Center/Konzernthemen/Research/PDF-Dokumente-Fokus-Volkswirtschaft/Fokus-2026/Fokus-Nr.-526-Januar-2026-Nachfolge-Monitoring.pdf": "KfW Research Nr. 526",
    "https://www.dub.de/de/kmu-multiples": "DUB: KMU-Multiples",
    "https://www.kfw.de/%C3%9Cber-die-KfW/Newsroom/Aktuelles/Pressemitteilungen-Details_876672.html": "KfW: VC-Dashboard 2025",
    "https://nvca.org/wp-content/uploads/2026/01/q4-2025-pitchbook-nvca-venture-monitor.pdf": "PitchBook/NVCA: Venture Monitor",
    "https://stockanalysis.com/list/biggest-companies/": "Stockanalysis: größte Firmen",
    "https://www.leoniscap.com/research/the-2026-leonis-ai-100": "Leonis: AI 100",
    "https://www.iconiq.com/growth/reports/state-of-ai-2026": "ICONIQ: State of AI 2026",
    "https://www.businesswire.com/news/home/20261012656385/en/": "BusinessWire: Chapter 11",
    "https://www.cnbc.com/2026/10/13/character-ai-chapter-11-disney-bid.html": "CNBC: Disney-Gebot",
    "https://sacra.com/c/character-ai/": "Sacra: Character.AI",
    "https://techcrunch.com/2026/09/30/reddit-is-killing-rss-feeds-ending-public-api-access-because-of-ai-bots": "TechCrunch: Reddit schließt API",
    "https://gummysearch.com/final-chapter": "GummySearch: Abschied",
    "https://justiz.hamburg.de/gerichte/oberlandesgericht/gerichtspressestelle/ki-und-urheberrecht-hanseatisches-oberlandesgericht-weist-berufung-zurueck-1126528": "OLG Hamburg: Urteil 5 U 104/24",
    "https://www.bundesgerichtshof.de/SharedDocs/Termine/DE/Termine/IZR281-25.html": "BGH: Termin I ZR 281/25",
    "https://www.bundesfinanzministerium.de/Monatsberichte/Ausgabe/2026/01/Inhalte/Kapitel-2-Analysen/2-1-abschluss-bundeshaushalt-ktf-svik-2025.html": "BMF: KTF-Abschluss 2025",
    "https://www.bundestag.de/resource/blob/1201078/WD-4-043-26.pdf": "Bundestag: WD 4-043/26",
    "https://bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2025/251113_NIS-2-Umsetzungsgesetz.html": "BSI: NIS-2 in Kraft",
    "https://bsi.bund.de/DE/Themen/Regulierte-Wirtschaft/NIS-2-regulierte-Unternehmen/NIS-2-in-Zahlen/nis-2-in-zahlen.html": "BSI: NIS-2 in Zahlen",
    "https://dserver.bundestag.de/btd/21/015/2101501.pdf": "BT-Drs. 21/1501",
    "https://www.bka.de/SharedDocs/Pressemitteilungen/DE/Presse_2026/pm260512_BLB_Cybercrime.pdf": "BKA: Cybercrime 2025",
    "https://bitkom.org/sites/main/files/2025-12/bitkom-studienbericht-wirtschaftsschutz-2025.pdf": "Bitkom: Wirtschaftsschutz 2025",
    "https://www.ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf": "FBI IC3: Report 2025",
    "https://www.destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Konsumausgaben-Lebenshaltungskosten/Tabellen/konsumausgaben-gb-evs.html": "Destatis: EVS 2023",
    "https://www.bls.gov/news/release/pdf/cesan.pdf": "BLS: Ausgaben 2025",
    "https://visualcapitalist.com/chart-inflation-hit-the-hardest-by-category-2000-2025": "Visual Capitalist: Preise 2000-2025",
    "https://www.bib.bund.de/DE/Presse/Mitteilungen/2026/2026-12-09-Einsame-Menschen-vertrauen-Institutionen-seltener.html": "BiB: Einsamkeit",
    "https://doi.org/10.1257/jel.20221698": "Meta-Analyse Verlustaversion",
    "https://www.dangoldstein.com/papers/DefaultsScience.pdf": "Goldstein: Defaults",
    "https://www.normenkontrollrat.bund.de/Webs/NKR/SharedDocs/Pressemitteilungen/DE/2025/2025-10-02-nkr-jahresbericht-2025.html": "NKR: Jahresbericht 2025",
    "https://www.ifo.de/pressemitteilung/2024-11-14/buerokratie-deutschland-kostet-jaehrlich-146-milliarden-euro": "ifo: Bürokratie 146 Mrd.",
    "https://finance.yahoo.com/news/nvidia-q4-fy26-net-income-102517354.html": "Nvidia: Geschäftsjahr 2026",
    "https://www.dekra.com/en/results-in-anniversary-year-2025/": "DEKRA: Ergebnis 2025",
    "https://geschaeftsbericht.tuvsud.com/2025/": "TÜV SÜD: Bericht 2025",
    "https://www.generalcatalyst.com/stories/the-future-of-services": "General Catalyst: Services",
    "https://sequoiacap.com/article/services-the-new-software": "Sequoia: Services as Software",
    "https://a16z.com/the-empty-promise-of-data-moats": "a16z: Data Moats",
    "https://questd.ai/yc-rfs/summer-2026": "YC: Requests for Startups",
    "https://bcg.com/publications/2026/saas-pricing-must-change-agentic-ai": "BCG: SaaS-Pricing",
    "https://opensource.googleblog.com/2026/11/scaling-ai-agents-open-standards-mcp-aaif.html": "Google: MCP-Standard",
    "https://arxiv.org/html/2409.04109": "Si et al.: LLM-Ideen",
    "https://proceedings.iclr.cc/paper_files/paper/2026/hash/78d84ad7c99601a422301e4bdc4274ce-Abstract-Conference.html": "ICLR 2026: Ideation-Execution-Gap",
    "https://iab-forum.de/ki-als-jobkiller-fuer-berufseinsteiger-entwarnung-mit-vorbehalt": "IAB: Berufseinsteiger",
    "https://ctl.mit.edu/news/mit-center-transportation-and-logistics-launches-ai-labor-exposure-map-quantifying-14-trillion": "MIT: Arbeitsmarkt-Exposition",
    "https://www.iea.org/reports/energy-and-ai/executive-summary": "IEA: Energy and AI",
    "https://emp.lbl.gov/publications/queued-2026-edition-characteristics": "LBNL: Queued Up 2026",
    "https://loadfactorenergy.com/insights/interconnection-wait-times-doubled": "Load Factor: Wartezeiten",
    "https://en.sedaily.com/finance/2026/10/28/sk-hynix-posts-record-quarter-as-hbm-demand-doubles-supply": "Sedaily: SK hynix",
    "https://www.iea.org/reports/global-critical-minerals-outlook-2026/executive-summary": "IEA: Rohstoffe 2026",
    "https://www.genome.gov/about-genomics/fact-sheets/DNA-Sequencing-Costs-Data": "NHGRI: Sequenzkosten",
    "https://www.pewresearch.org/data-labs/2026/08/20/how-much-of-the-internet-is-written-with-ai/": "Pew: KI-Texte im Netz",
    "https://www.theverge.com/tech/917163/google-says-75-percent-of-all-its-new-code-is-ai-generated": "The Verge: 75 % KI-Code",
    "https://llmstiger.com/benchmarks/swe-verified": "LLMStiger: SWE-bench",
    "https://www.destatis.de/DE/Themen/Staat/Buerokratiekosten/Erfuellungsaufwand/OnDEA.html": "Destatis: OnDEA",
    "https://www.heise.de/news/Berichtspflichten-62-Milliarden-Euro-Buerokratiekosten-fuer-Unternehmen-11151828.html": "heise: Bürokratiekosten",
    "https://eprgermanyrep.com/de/daten/lucid-anzahl-registrierter-hersteller/": "LUCID: Registrierungen",
    "https://www.kba.de/DE/Statistik/Fahrzeuge/Fahrzeuguntersuchungen/_fahrzeuguntersuchungen_inhalt.html": "KBA: Hauptuntersuchungen",
    "https://www.technische-ueberwachung.de/fileadmin/user_upload/Content_local/2026_Anlagensicherheitsreport_Web.pdf": "Anlagensicherheitsreport 2026",
    "https://www.feuerwehrmagazin.de/nachrichten/rauchmelder-nur-jeder-dritte-erfuellt-ausstattung-und-pruefung-145890": "Feuerwehrmagazin: Rauchmelder",
    "https://www.bundesnetzagentur.de/DE/Fachthemen/Digitales/DataAct/DL/Factsheet2.pdf": "BNetzA: Data Act",
    "https://www.cooley.com/services/practice/european-tech-regulation/data-protection-data-privacy/the-data-act": "Cooley: Data Act",
    "https://curia.europa.eu/jcms/upload/docs/application/pdf/2024-12/cp240202de.pdf": "EuGH: C-295/23",
    "https://www.recht.bund.de/bgbl/1/2026/197/VO.html": "BGBl. 2026 I Nr. 197",
    "https://www.gesetze-im-internet.de/stberg/__55a.html": "§ 55a StBerG",
    "https://ihk.de/potsdam/ihk-service-und-beratung/brancheninfos2/versicherung-finanzdienstleistung/wohnimmobilienverwalter-4086808": "IHK: Wohnimmobilienverwalter",
    "https://www.gesetze-im-internet.de/hwo/__7.html": "§ 7 HwO",
    "https://kapellmann.de/en/news/novelle-des-berliner-abkg-mehr-flexibilitaet-bei-der-gesellschaftsrechtlichen-gestaltung": "Kapellmann: ABKG Berlin",
    "https://medizinrecht-blog.de/mvz/imvz-regulierung-wo-stehen-wir-im-herbst-2026": "Medizinrecht: iMVZ 2026",
    "https://lfst.bayern.de/fileadmin/RESSOURCEN/LfSt/Recht_zur_Steuerberatung/Merkblatt_Buchfuehrungshilfe_September_2026.pdf": "LfSt Bayern: Buchführungshilfe",
    "https://www.datacenterdynamics.com/en/news/europe-spending-on-sovereign-cloud-infrastructure-to-triple-from-2025-2027-gartner": "DCD: souveräne Cloud",
    "https://www.gesetze-im-internet.de/enefg/__11.html": "§ 11 EnEfG",
    "https://xcademia.com/news/gartner-forecasts-ai-security-market-to-reach-4-8-billion-in-2027": "Gartner: KI-Sicherheitsmarkt",
    "https://telekom.com/de/newsroom/aktuelles/medieninformationen/2026/11/ki-nachfrage-steigt-telekom-erweitert-ki-fabrik-in-muenchen": "Telekom: KI-Fabrik",
    "https://www.noxtua.com/de/news/press-releases/series-c": "Noxtua: Series C",
    "https://sobalabs.ai/blog/legal-ai-vendors-law-firms-pay-for/": "Soba: Legal AI",
    "https://generationtech.partners/ki-buy-and-build": "Generation Tech: Buy-and-Build",
    "https://www.ifm-bonn.org/statistiken/mittelstand-im-ueberblick/kennzahlen-der-kmu-nach-definition-des-ifm-bonn/kennzahlen-deutschland": "IfM: KMU-Kennzahlen",
    "https://globalwirtschaft.de/branchen/industrie/maschinenbau-umsatz-beschaeftigte-deutschland/": "Maschinenbau in Zahlen",
    "https://zdh.de/daten-und-fakten/kennzahlen-des-handwerks/wirtschaftlicher-stellenwert-des-handwerks-2025": "ZDH: Handwerk 2025",
    "https://iwkoeln.de/presse/pressemitteilungen/babyboomer-in-rente-bis-2036-fehlen-43-millionen-arbeitskraefte.html": "IW: Babyboomer",
    "https://www.heuking.de/de/news-events/newsletter-fachbeitraege/artikel/ki-omnibus-2026-trilog-einigung-zur-aenderung-des-ai-act-bringt-laengere-fristen-und-weniger-buerokratie.html": "Heuking: KI-Omnibus",
    "https://cors.dev/guides/google-trends-api": "cors.dev: Google Trends",
    "https://www.replyargus.com/blog/app-store-reviews-rss-feed": "ReplyArgus: App-Store-RSS",
    "https://hn.algolia.com/api": "Hacker News: Algolia-API",
    "https://api.stackexchange.com/docs/throttle": "Stack Exchange: Limits",
    "https://developers.trustpilot.com/api-module-overview": "Trustpilot: API",
    "https://www.bafin.de/DE/die-bafin/publikationen-daten/statistiken/beschwerdestatistik/2025/2025.html": "BaFin: Beschwerden 2025",
    "https://immittelstand.de/2026/10/06/verbraucherschlichtung-146-446-antrge-im-jahr-2025-schlichtungsstellen-nennen-ki-werkzeuge-der-kundschaft-als-einen-treiber-des-zuwachses": "immittelstand: Schlichtung",
    "https://openjur.org/": "openJur",
    "https://ec.europa.eu/safety-gate-alerts/api/download/weeklyReport/list/xml/de": "Safety Gate: XML",
    "https://mehr-b2b-neukunden.de/ratgeber/handelsregister-api": "Handelsregister-API",
    "https://offeneregister.de/": "OffeneRegister",
    "https://www.unternehmensregister.de/de/so-gehts/kosten": "Unternehmensregister: Kosten",
    "https://www.destatis.de/DE/Service/OpenData/genesis-api-webservice-oberflaeche.html": "Destatis: GENESIS",
    "https://www.marktstammdatenregister.de/MaSTrHilfe/subpages/webdienst.html": "MaStR: Webdienst",
    "https://jobsuche.api.bund.dev/": "BA-Jobsuche",
    "https://ted.europa.eu/de/simap/developers-corner-for-reusers": "TED: Entwickler",
    "https://www.foerderdatenbank.de/FDB/Content/DE/FAQ/05-export-foerderdatenbank.html": "Förderdatenbank: Export",
    "https://techcrunch.com/2026/01/15/parloa-triples-its-valuation-in-8-months-to-3b-with-350m-raise/": "TechCrunch: Parloa",
    "https://www.stlouisfed.org/on-the-economy/2026/jun/measuring-ai-adoption-firms-how-you-ask-matters": "St. Louis Fed: Wie man fragt",
    "https://ifm-bonn.org/fileadmin/data/redaktion/publikationen/daten_und_fakten/dokumente/Daten-und-Fakten-37_2025.pdf": "IfM: Daten und Fakten 37",
}


def esc(s):
    return html.escape(str(s), quote=True)


def de(v, d=0):
    txt = ("{:,.%df}" % d).format(v)
    return txt.replace(",", "X").replace(".", ",").replace("X", ".")


def eur(v):
    if abs(v) >= 1e12:
        return de(v / 1e12, 2) + " Bio. €"
    if abs(v) >= 1e9:
        return de(v / 1e9, 2) + " Mrd. €"
    if abs(v) >= 1e6:
        return de(v / 1e6, 2) + " Mio. €"
    if abs(v) >= 1e3:
        return de(v / 1e3, 0) + " Tsd. €"
    return de(v, 0) + " €"


def annuity(r, n):
    return (1 - (1 + r) ** -n) / r


def link(url, text=None):
    e = BYURL.get(url)
    if e is None:
        raise SystemExit("URL nicht in quellen.json: " + url)
    t = text or SHORT.get(url) or e["title"]
    t = t.replace(" - ", ", ")
    out = '<a href="' + esc(url) + '">' + esc(t) + "</a>"
    if e["local"]:
        out += ' <a class="loc" href="' + esc(e["local"]) + '">lokale Kopie</a>'
    return out


def src(*urls):
    return '<p class="src">' + " · ".join(link(u) for u in urls) + "</p>"


# Alle URLs aus inhalt.S pruefen.
for _k, _u in D.S.items():
    if _u not in BYURL:
        print("FEHLT in quellen.json: S[%s] = %s" % (_k, _u))

# --------------------------------------------------------------------- CSS
CSS = """
:root{
  --paper:#fcfbf8; --ink:#211f1b; --muted:#66625a; --rule:#e2ddd3;
  --soft:#f4f1ea; --card:#ffffff; --link:#35586f;
}
*{box-sizing:border-box}
[hidden]{display:none!important}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--paper);color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,"Noto Sans",sans-serif;
  font-size:17px;line-height:1.65}
.wrap{max-width:840px;margin:0 auto;padding:24px 20px 64px}
a{color:var(--link);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
a:hover{color:#1f3d50}
.back{display:inline-block;font-size:.88rem;color:var(--muted);text-decoration:none;margin-bottom:16px}
.back:hover{color:var(--ink);text-decoration:underline}
h1{font-size:clamp(1.75rem,4.4vw,2.3rem);line-height:1.18;letter-spacing:-.015em;font-weight:600;margin:0 0 12px}
.sub{font-size:1rem;color:var(--muted);margin:0 0 24px;max-width:46em}
h2{font-size:1.45rem;line-height:1.25;font-weight:600;letter-spacing:-.01em;margin:48px 0 12px;scroll-margin-top:16px}
h3{font-size:1.08rem;line-height:1.35;font-weight:600;margin:28px 0 8px;scroll-margin-top:16px}
h4{font-size:.98rem;line-height:1.35;font-weight:600;margin:18px 0 6px}
p{margin:10px 0}
ul,ol{padding-left:20px;margin:10px 0}
li{margin:6px 0}
.small{font-size:.88rem;color:var(--muted)}
.summary{background:var(--soft);border:1px solid var(--rule);border-radius:8px;padding:16px 20px 12px;margin:0 0 24px}
.sumtitle{font-weight:600;margin:0 0 6px}
.summary ul{margin:0;padding-left:20px}
.note{background:#f7f4ed;border:1px solid var(--rule);border-radius:6px;padding:12px 16px;
  font-size:.92rem;line-height:1.55;color:#48443c;margin:16px 0}
.note p{margin:0}
.note p+p{margin-top:6px}
.btn{font:inherit;font-size:.88rem;line-height:1.2;min-height:38px;padding:6px 12px;
  border:1px solid #cdc6b8;border-radius:6px;background:#fff;color:var(--ink);cursor:pointer}
.btn:hover{background:#f6f2ea}
.btn.sm{font-size:.82rem;min-height:32px;padding:4px 10px}
.btn[aria-pressed="true"]{background:#2a2824;color:#fff;border-color:#2a2824}
:focus-visible{outline:2px solid var(--link);outline-offset:2px}
.src{display:block;font-size:.82rem;line-height:1.5;color:var(--muted);margin-top:3px;word-break:break-word}
.src a{font-size:.82rem}
.src .loc{color:var(--muted)}
.tablewrap{overflow-x:auto;border:1px solid var(--rule);border-radius:8px;background:var(--card);margin:16px 0}
table{border-collapse:collapse;width:100%;font-size:.88rem}
th,td{padding:8px 10px;text-align:left;vertical-align:top;border-bottom:1px solid var(--rule)}
thead th{font-weight:600;color:var(--muted);font-size:.78rem;line-height:1.3}
tbody tr:last-child td{border-bottom:0}
td:first-child{font-weight:500}
td.num,th.num{text-align:right;font-variant-numeric:tabular-nums}
.t4{min-width:640px}
.t5{min-width:760px}
.t6{min-width:680px}
.tool{background:var(--card);border:1px solid var(--rule);border-radius:8px;padding:16px 20px;margin:16px 0}
.controls{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px 20px}
.ctrl{display:flex;flex-direction:column;gap:2px;min-width:0}
.ctrl label{display:flex;justify-content:space-between;align-items:baseline;gap:8px;font-size:.88rem;line-height:1.35}
.ctrl output{color:var(--muted);font-variant-numeric:tabular-nums;font-size:.85rem;white-space:nowrap}
.ctrl input[type="range"]{width:100%;height:28px;margin:6px 0 0;accent-color:#2a2824}
.simstats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:20px 0 0;padding-top:16px;border-top:1px solid var(--rule)}
.simstats.two{grid-template-columns:repeat(2,minmax(0,1fr))}
.simstat b{display:block;font-size:1.3rem;font-weight:600;line-height:1.2;font-variant-numeric:tabular-nums}
.simstat span{display:block;font-size:.8rem;color:var(--muted);line-height:1.4;margin-top:2px}
.hint{margin:12px 0 0;font-size:.95rem;line-height:1.55}
.formula{background:var(--soft);border:1px solid var(--rule);border-radius:8px;padding:14px 18px;
  font-size:1.05rem;line-height:1.7;margin:16px 0;overflow-wrap:anywhere}
.formula b{font-weight:600}
.formula .big{display:block;font-size:1.18rem;line-height:1.6;margin-top:4px}
.principles{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin:16px 0}
.pcard{background:var(--card);border:1px solid var(--rule);border-radius:8px;padding:0;min-width:0}
.pcard>button{font:inherit;color:inherit;text-align:left;cursor:pointer;background:none;border:0;
  width:100%;padding:14px 16px;display:flex;gap:10px;align-items:flex-start;border-radius:8px}
.pcard>button:hover{background:#faf8f3}
.pcard>button:focus-visible{outline:2px solid var(--link);outline-offset:-2px}
.pcard .num{font-size:.78rem;color:var(--muted);font-variant-numeric:tabular-nums;padding-top:3px;flex:none}
.pcard .pt{font-weight:600;line-height:1.35;font-size:.98rem;display:block}
.pcard .ps{display:block;font-size:.88rem;color:#55514a;line-height:1.5;margin-top:4px}
.pcard .sig{color:var(--muted);font-size:1.1rem;margin-left:auto;flex:none;line-height:1.4}
.pbody{padding:0 16px 14px;border-top:1px solid #efece4}
.pbody p{font-size:.9rem;line-height:1.6;margin:10px 0}
.lensgrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:16px 0}
.lens{background:var(--card);border:1px solid var(--rule);border-radius:8px;padding:14px 16px;min-width:0}
.lens h3{margin:0 0 8px;font-size:.95rem}
.lens p{font-size:.86rem;line-height:1.5;margin:6px 0}
.lens p b{font-weight:600}
.chartbox{margin:18px 0 4px}
canvas{width:100%;height:250px;display:block}
canvas.tall{height:270px}
.chartnote{font-size:.8rem;color:var(--muted);margin:4px 0 0}
.stats{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:16px 0}
.stat{background:var(--card);border:1px solid var(--rule);border-radius:8px;padding:14px 16px;min-width:0}
.stat b{display:block;font-size:1.45rem;line-height:1.15;font-weight:600;font-variant-numeric:tabular-nums}
.stat span{display:block;font-size:.82rem;color:var(--muted);line-height:1.45;margin-top:4px}
.bars{margin:16px 0}
.brow{display:grid;grid-template-columns:minmax(120px,190px) minmax(0,1fr) 64px;gap:10px;align-items:center;
  padding:5px 0;border-bottom:1px solid #efece4;font-size:.86rem}
.brow:last-child{border-bottom:0}
.blabel{line-height:1.35}
.btrack{height:14px;background:#f1eee6;border-radius:3px;position:relative;min-width:0;overflow:hidden}
.bfill{position:absolute;left:0;top:0;bottom:0;background:#5c6f63;border-radius:3px}
.bval{text-align:right;font-variant-numeric:tabular-nums;color:var(--muted)}
.drow{display:grid;grid-template-columns:minmax(130px,190px) minmax(0,1fr) 64px;gap:10px;align-items:center;
  padding:5px 0;border-bottom:1px solid #efece4;font-size:.86rem}
.drow:last-child{border-bottom:0}
.dtrack{height:14px;position:relative;min-width:0}
.dtrack::before{content:"";position:absolute;left:50%;top:-2px;bottom:-2px;width:1px;background:#d8d2c6}
.dbar{position:absolute;top:0;bottom:0;background:#8a6f4e;border-radius:2px}
.dbar.neg{background:#5c6f63}
.dcols{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:24px;margin:16px 0}
.dcols .cap{font-size:.82rem;color:var(--muted);margin:0 0 6px}
.flow{display:block;width:100%;height:auto;margin:14px 0}
.flownarrow{display:none}
.steps{margin:8px 0 0}
.steps li{margin:12px 0}
.steps b{font-weight:600}
.gradwrap{margin:12px 0 0}
.gradwrap .tablewrap{margin:0}
.gradtable input{font:inherit;font-size:.86rem;width:3.2em;padding:3px 4px;text-align:center;
  border:1px solid #cdc6b8;border-radius:4px;background:#fff;color:var(--ink)}
.gradtable th{white-space:nowrap}
.gradtable td.score{font-weight:600;font-variant-numeric:tabular-nums;text-align:right}
.rank{display:inline-block;min-width:1.4em;color:var(--muted);font-variant-numeric:tabular-nums}
.tdetail summary{cursor:pointer;font-size:.82rem;color:var(--link)}
.tdetail p{font-size:.84rem;line-height:1.5;margin:8px 0 0;color:#45413a}
.weightrow{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin:12px 0 0}
.wctrl{min-width:0}
.wctrl label{display:flex;justify-content:space-between;gap:6px;font-size:.8rem;color:var(--muted)}
.wctrl output{font-variant-numeric:tabular-nums}
.wctrl input{width:100%;accent-color:#2a2824}
.filterbar{display:flex;flex-wrap:wrap;gap:8px;align-items:center;margin:14px 0 10px}
.filterbar .lbl{font-size:.82rem;color:var(--muted);margin-right:2px}
.search{font:inherit;font-size:.9rem;padding:7px 10px;border:1px solid #cdc6b8;border-radius:6px;
  background:#fff;color:var(--ink);min-width:0;flex:1 1 180px}
.fcount{font-size:.82rem;color:var(--muted);margin:6px 0 0}
.explorer{table-layout:fixed;min-width:0}
.explorer th,.explorer td{padding:7px 7px;font-size:.75rem;line-height:1.4;overflow-wrap:break-word}
.explorer thead th{font-size:.7rem}
.tdetail{background:none;border:0;border-radius:0;margin:6px 0 0}
.tdetail>summary{padding:0;font-weight:400;font-size:.78rem;color:var(--link);display:inline-flex;gap:6px;align-items:baseline}
.tdetail>summary::after{font-size:.85rem}
.tdetail>summary:hover{background:none;text-decoration:underline}
.tdetail .dbody{padding:6px 0 0}
.timeline{list-style:none;padding:0;margin:18px 0;border-left:1px solid var(--rule)}
.timeline li{position:relative;margin:0 0 20px;padding:0 0 0 24px}
.timeline li::before{content:"";position:absolute;left:-5px;top:8px;width:9px;height:9px;border-radius:50%;
  background:var(--card);border:2px solid #8b8474}
.tl-head{display:flex;flex-wrap:wrap;gap:10px;align-items:baseline}
.tl-head b{font-size:1.02rem}
.tl-head span{font-size:.82rem;color:var(--muted)}
.timeline p{margin:4px 0;font-size:.92rem}
.timeline .ziel{font-weight:600}
.corr td{font-size:.84rem}
.foot{font-size:.85rem;color:var(--muted);border-top:1px solid var(--rule);margin-top:32px;padding-top:16px;line-height:1.6}
details{background:var(--card);border:1px solid var(--rule);border-radius:8px;margin:10px 0}
details>summary{cursor:pointer;padding:12px 16px;font-weight:600;font-size:.96rem;line-height:1.4;
  display:flex;justify-content:space-between;align-items:baseline;gap:12px;list-style:none}
details>summary::-webkit-details-marker{display:none}
details>summary::after{content:"+";color:var(--muted);font-weight:400;font-size:1.1rem;flex:none}
details[open]>summary::after{content:"-"}
details>summary:hover{background:#faf8f3;border-radius:8px}
.dbody{padding:0 16px 14px}
.dbody p:first-child{margin-top:0}
.sources{list-style:none;padding:0;margin:10px 0}
.sources li{margin:0 0 8px;font-size:.88rem;line-height:1.5}
.sources .loc{display:block;color:var(--muted);font-size:.78rem;margin-top:1px}
.sources .loc a{color:var(--muted)}
.sr{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
@media (max-width:760px){
  .lensgrid{grid-template-columns:repeat(2,minmax(0,1fr))}
  .stats{grid-template-columns:repeat(2,minmax(0,1fr))}
  .weightrow{grid-template-columns:repeat(2,minmax(0,1fr))}
  .dcols{grid-template-columns:minmax(0,1fr)}
}
@media (max-width:700px){
  .controls,.principles,.simstats,.simstats.two{grid-template-columns:minmax(0,1fr)}
  .gradtable th:last-child,.gradtable td.score{display:none}
  .gradtable .rank::after{content:" · " attr(data-s) " Punkte";font-weight:400;color:var(--muted)}
  .flowwide{display:none}
  .flownarrow{display:block}
}
@media (max-width:640px){
  body{font-size:16px}
  .wrap{padding:20px 16px 48px}
  h2{font-size:1.3rem;margin-top:40px}
  .tool{padding:14px 16px}
  table{font-size:.84rem}
  .lensgrid{grid-template-columns:minmax(0,1fr)}
  .brow,.drow{grid-template-columns:minmax(0,1fr) minmax(0,1fr) 56px;gap:8px}
  .explorer{table-layout:auto;min-width:700px}
  .brow .blabel,.drow .blabel{grid-column:1/-1;font-weight:500}
}
@media (max-width:430px){
  .stats{grid-template-columns:minmax(0,1fr)}
}
"""


def principle_card(i, p):
    body = '<div class="pbody" id="pb%d" hidden><p>%s</p>%s</div>' % (
        i, esc(p["d"]), src(*[D.S[k] for k in p["src"]]) if p["src"] else "")
    return ('<div class="pcard"><button type="button" aria-expanded="false" aria-controls="pb%d" data-p="%d">'
            '<span class="num">%d</span><span><span class="pt">%s</span><span class="ps">%s</span></span>'
            '<span class="sig" aria-hidden="true">+</span></button>%s</div>') % (
        i, i, i + 1, esc(p["t"]), esc(p["s"]), body)


def lens_card(l):
    srcp = src(*[D.S[k] for k in l["src"]]) if l["src"] else ""
    return ('<article class="lens"><h3>%s</h3>'
            '<p><b>Prinzip.</b> %s</p>'
            '<p><b>Werkzeug.</b> %s</p>'
            '<p><b>Beispiel.</b> %s</p>%s</article>') % (
        esc(l["k"]), esc(l["p"]), esc(l["w"]), esc(l["b"]), srcp)


def table(headers, rows, cls="", head_num=None):
    head_num = head_num or []
    h = "".join('<th%s>%s</th>' % (' class="num"' if j in head_num else "", esc(x))
                for j, x in enumerate(headers))
    body = []
    for r in rows:
        tds = "".join('<td%s>%s</td>' % (' class="num"' if j in head_num else "", c)
                      for j, c in enumerate(r))
        body.append("<tr>" + tds + "</tr>")
    return ('<div class="tablewrap"><table class="%s"><thead><tr>%s</tr></thead><tbody>%s</tbody></table></div>'
            % (cls, h, "".join(body)))


# --------------------------------------------------------------------- SVG-Fluss
STUFEN = [("Ernten", "1"), ("Gradienten-<br>karte", "2"), ("Schwellen-<br>Kalender", "3"),
          ("Burggraben-<br>Filter", "4"), ("Wahrheits-<br>schleife", "5"), ("Kapital-<br>Schwungrad", "6")]


def flow_svg(vertical=False):
    if not vertical:
        w, h = 900, 132
        parts = ['<svg class="flow flowwide" viewBox="0 0 %d %d" role="img" aria-label="Sechs Stufen der Strategie">' % (w, h)]
        parts.append('<defs><marker id="ar" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto">'
                     '<path d="M0 0 L8 4 L0 8 z" fill="#8b8474"/></marker></defs>')
        for i, (t, n) in enumerate(STUFEN):
            x = 8 + i * 150
            parts.append('<rect x="%d" y="18" width="128" height="86" rx="6" fill="#ffffff" stroke="#e2ddd3"/>' % x)
            parts.append('<text x="%d" y="40" font-size="11" fill="#8b8474">%s</text>' % (x + 12, n))
            for k, line in enumerate(t.split("<br>")):
                parts.append('<text x="%d" y="%d" font-size="13" fill="#211f1b">%s</text>' % (x + 12, 60 + k * 17, line))
            if i < 5:
                parts.append('<line x1="%d" y1="61" x2="%d" y2="61" stroke="#8b8474" stroke-width="1" marker-end="url(#ar)"/>'
                             % (x + 132, x + 146))
        parts.append("</svg>")
        return "".join(parts)
    w, h = 360, 478
    parts = ['<svg class="flow flownarrow" viewBox="0 0 %d %d" role="img" aria-label="Sechs Stufen der Strategie">' % (w, h)]
    parts.append('<defs><marker id="ar2" viewBox="0 0 8 8" refX="7" refY="4" markerWidth="7" markerHeight="7" orient="auto">'
                 '<path d="M0 0 L8 4 L0 8 z" fill="#8b8474"/></marker></defs>')
    for i, (t, n) in enumerate(STUFEN):
        y = 6 + i * 78
        parts.append('<rect x="6" y="%d" width="300" height="54" rx="6" fill="#ffffff" stroke="#e2ddd3"/>' % y)
        parts.append('<text x="18" y="%d" font-size="10" fill="#8b8474">%s</text>' % (y + 16, n))
        parts.append('<text x="18" y="%d" font-size="13" fill="#211f1b">%s</text>' % (y + 36, t.replace("<br>", "")))
        if i < 5:
            parts.append('<line x1="156" y1="%d" x2="156" y2="%d" stroke="#8b8474" stroke-width="1" marker-end="url(#ar2)"/>'
                         % (y + 56, y + 74))
    parts.append("</svg>")
    return "".join(parts)


# --------------------------------------------------------------------- Zahlen
DE_EVS = [("Wohnen, Energie", 37.5), ("Nahrung, Getränke", 14.4), ("Verkehr", 11.9),
          ("Freizeit, Kultur", 8.6), ("Gastronomie", 6.8), ("Information, Kommunikation", 4.7),
          ("Innenausstattung", 4.5), ("Bekleidung", 3.7), ("Sonstiges", 3.6), ("Gesundheit", 3.2),
          ("Bildung", 0.9), ("Versicherung", 0.2)]

BAUMOL = [("Krankenhausleistungen", 275), ("Studiengebühren", 196), ("Kinderbetreuung", 185),
          ("Medizinische Versorgung", 129), ("Wohnen", 111), ("Nahrung", 104), ("Alle Güter (CPI)", 92),
          ("Fahrzeuge", 25), ("Möbel", 9), ("Kleidung", 2), ("Mobilfunk", -43), ("Spielzeug", -74),
          ("Software", -75), ("Fernseher", -98)]


def bars_de():
    out = ['<div class="bars">']
    for name, v in DE_EVS:
        w = v / 37.5 * 100
        out.append('<div class="brow"><span class="blabel">%s</span>'
                   '<span class="btrack"><span class="bfill" style="width:%.1f%%"></span></span>'
                   '<span class="bval">%s %%</span></div>' % (esc(name), w, ("%.1f" % v).replace(".", ",")))
    out.append("</div>")
    return "".join(out)


def bars_baumol():
    out = ['<div class="bars">']
    mx = 275.0
    for name, v in BAUMOL:
        width = abs(v) / mx * 50
        if v >= 0:
            style = "left:50%%;width:%.1f%%" % width
            cls = "dbar"
        else:
            style = "left:%.1f%%;width:%.1f%%" % (50 - width, width)
            cls = "dbar neg"
        val = ("+%d %%" % v) if v > 0 else ("%d %%" % v if v < 0 else "0 %")
        out.append('<div class="drow"><span class="blabel">%s</span>'
                   '<span class="dtrack"><span class="%s" style="%s"></span></span>'
                   '<span class="bval">%s</span></div>' % (esc(name), cls, style, val.replace("-", "-")))
    out.append("</div>")
    return "".join(out)


def explorer_rows():
    rows = []
    for (q, sig, zug, kost, recht, wert, faktor) in D.EXPLORER:
        rows.append('<tr data-f="%s"><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td>%s</td>'
                    '<td class="num">%s</td><td>%s</td></tr>' % (
                        esc(faktor), esc(q), esc(sig), esc(zug), esc(kost), esc(recht), esc(wert), esc(faktor)))
    return "\n".join(rows)


def thesis_rows():
    out = []
    for (tid, titel, fl, lu, zw, sc, an, pl, ka, begr) in D.THESES:
        det = D.THESIS_DETAIL[tid]
        cells = ""
        for key, val in (("fluss", fl), ("luecke", lu), ("zwang", zw), ("schmerz", sc),
                         ("angebot", an), ("plattform", pl), ("kapital", ka)):
            cells += ('<td><input type="number" min="1" max="5" step="1" value="%d" data-f="%s" '
                      'aria-label="%s, Faktor %s" inputmode="numeric"></td>') % (val, key, tid, key)
        out.append(
            '<tr data-t="%s"><td><span class="rank"></span> <b>%s</b> %s'
            '<details class="tdetail"><summary>Begründung</summary><p>%s</p></details></td>%s'
            '<td class="score"></td></tr>' % (
                tid, tid, esc(titel), esc(begr), cells))
    return "\n".join(out)


def thesis_cards():
    out = []
    for (tid, titel, *_rest) in D.THESES:
        d = D.THESIS_DETAIL[tid]
        out.append('<article class="pcard" style="padding:14px 16px"><h3 style="margin:0 0 6px">%s %s</h3>'
                   '<p style="font-size:.9rem;margin:6px 0"><b>Kern.</b> %s</p>'
                   '<dl class="small" style="margin:8px 0 0">'
                   '<p style="margin:4px 0"><b>Knappes Gut.</b> %s</p>'
                   '<p style="margin:4px 0"><b>Burggraben.</b> %s</p>'
                   '<p style="margin:4px 0"><b>Größtes Risiko.</b> %s</p>'
                   '<p style="margin:4px 0"><b>Erster Test.</b> %s</p></dl></article>' % (
                       tid, esc(titel), esc(d["kern"]), esc(d["gut"]), esc(d["graben"]),
                       esc(d["risiko"]), esc(d["test"])))
    return "".join(out)


def quellen_section():
    order = [("A", "A Datenquellen"), ("B", "B Burggräben"), ("C", "C Bedürfnisse"),
             ("D", "D Geo-Arbitrage"), ("E", "E Technik"), ("F", "F Pflichten"),
             ("FC", "FC Faktenchecks")]
    out = []
    for key, label in order:
        items = [e for e in Q if e["teil"] == key]
        if not items:
            continue
        lis = []
        for e in items:
            li = '<li><a href="%s">%s</a>' % (esc(e["url"]), esc(e["title"].replace(" - ", ", ")))
            if e["local"]:
                li += ' <a class="loc" href="%s">lokale Kopie</a>' % esc(e["local"])
            li += "</li>"
            lis.append(li)
        out.append('<details><summary>%s (%d)</summary><div class="dbody"><ul class="sources">%s</ul></div></details>'
                   % (esc(label), len(items), "\n".join(lis)))
    return "\n".join(out)


# --------------------------------------------------------------------- Seitenbau
def build():
    P = []
    A = P.append
    A('<!DOCTYPE html>\n<html lang="de">\n<head>\n<meta charset="utf-8">')
    A('<meta name="viewport" content="width=device-width, initial-scale=1">')
    A('<title>Die Gradienten-Raffinerie</title>')
    A('<meta name="description" content="Eine Strategie aus ersten Prinzipien, um im KI-Zeitalter sehr große Geschäftsideen zu finden, mit Daten, Burggräben und Geo-Arbitrage für Deutschland. Stand 13.12.2026.">')
    A("<style>" + CSS + "</style>\n</head>\n<body>\n<div class=\"wrap\">")
    A('<a class="back" href="../../index.html">← Zur Übersicht</a>')
    A("<h1>Die Gradienten-Raffinerie</h1>")
    A('<p class="sub">Eine Strategie aus ersten Prinzipien, um im KI-Zeitalter sehr große Geschäftsideen zu finden, mit Daten, Burggräben und Geo-Arbitrage für Deutschland. Stand 13.12.2026.</p>')

    # 1 Kurz gesagt
    A('<div class="summary"><p class="sumtitle">Kurz gesagt</p><ul>')
    A("<li>Ideen sind im KI-Zeitalter Massenware.</li>")
    A("<li>Knapp sind drei Dinge: Wahrheit (geprüfte Signale, was Menschen wirklich bezahlen), Einführung (dass KI tatsächlich arbeitet statt nur könnte) und Vertrauen (wer haftet).</li>")
    A("<li>Die beste Ideen-Strategie sucht deshalb keine Ideen.</li>")
    A("<li>Sie sucht Gefälle (Gradienten), prüft sie billig und in großer Zahl.</li>")
    A("<li>Und sie besitzt am Ende das knappe Gut selbst.</li>")
    A("<li>Der Vorteil gegenüber üblichen Methoden: 50- bis 100-mal mehr geprüfte Versuche pro Jahr, mit Signalen, die andere nicht haben.</li>")
    A("</ul></div>")

    # 2 Grundgleichung
    A("<h2>Die Grundgleichung</h2>")
    A("<p>Der Wert einer Firma entsteht aus vier Größen. Die meisten Methoden optimieren nur die zweite. Der größte Hebel sind Geldfluss und Dauer.</p>")
    A('<div class="formula"><b>Firmenwert</b> ≈ Geldfluss im Problemfeld × Verbesserungsfaktor × festgehaltener Anteil (Burggraben) × Dauer des Schutzes<p class="small" style="margin:6px 0 0">Eigene Rechnung: als Barwert der Gewinne über die Dauer, mit Abzinsung.</p></div>')
    A('<div class="tool"><div class="controls">')
    ctrls = [
        ("fwFlow", "Geldfluss im Problemfeld", "10 Mio. € bis 1 Bio. €", 0, 600, 360, 1),
        ("fwShare", "Festgehaltener Anteil", "0,1 bis 20 %", 0.1, 20, 2, 0.1),
        ("fwMargin", "Gewinnmarge auf diesen Umsatz", "5 bis 60 %", 5, 60, 25, 1),
        ("fwYears", "Dauer des Schutzes", "1 bis 30 Jahre", 1, 30, 10, 1),
        ("fwRate", "Abzinsung", "5 bis 15 %", 5, 15, 10, 0.5),
    ]
    for cid, lab, rng, mn, mx, st, step in ctrls:
        A('<div class="ctrl"><label for="%s"><span>%s (%s)</span><output for="%s" id="%sOut"></output></label>'
          '<input type="range" id="%s" min="%s" max="%s" step="%s" value="%s"></div>' % (
              cid, esc(lab), esc(rng), cid, cid, cid, mn, mx, step, st))
    A("</div>")
    A('<div class="simstats"><div class="simstat"><b id="fwRevenue">200,00 Mio. €</b><span>Umsatz pro Jahr</span></div>'
      '<div class="simstat"><b id="fwProfit">50,00 Mio. €</b><span>Gewinn pro Jahr</span></div>'
      '<div class="simstat"><b id="fwValue">307,23 Mio. €</b><span>Firmenwert als Barwert</span></div></div>')
    A('<p class="hint" id="fwSentence"></p>')
    A('<p class="small">Formel: Firmenwert = Gewinn × (1 − (1 + Abzinsung)<sup>−Dauer</sup>) / Abzinsung. Der Regler für den Geldfluss läuft logarithmisch von 10 Mio. bis 1 Bio. Euro.</p>')
    A("</div>")

    # 3 Prinzipien
    A("<h2>Sieben erste Prinzipien</h2>")
    A("<p>Jedes Prinzip hat eine Zahl, die es trägt. Aufklappen zeigt den Beleg.</p>")
    A('<div class="principles">' + "".join(principle_card(i, p) for i, p in enumerate(D.PRINCIPLES)) + "</div>")
    A('<div class="chartbox"><canvas id="cPrice" class="tall" role="img" aria-label="Zwei Linien über fünf Jahre: Preis für gleiche Fähigkeit fällt auf ein Dreiunderttausendstel, Rechenleistung pro Dollar steigt auf das Vierfache"></canvas>')
    A('<p class="chartnote">Eigene Rechnung aus den Raten in Dossier E und Faktencheck 2: Preis 13-mal pro Jahr im Fall, Rechenleistung pro Dollar Verdopplung alle 2,46 Jahre. Index 1 = heute, logarithmische Achse.</p>')
    A("</div>")
    A(src(D.S["epoch"], D.S["gpu"]))

    # 4 Linsen
    A("<h2>Linsen aus den Wissenschaften</h2>")
    A("<p>Neun Denkweisen, jede mit einem Werkzeug und einem belegten Beispiel. Sie liefern die Fragen, nicht die Antworten.</p>")
    A('<div class="lensgrid">' + "".join(lens_card(l) for l in D.LENSES) + "</div>")
    A("<h3>Der Trefferrechner</h3>")
    A("<p>Wie viel bringt mehr Versuchsdurchsatz? Die Formel ist P(mindestens ein Treffer) = 1 − (1 − p)<sup>n</sup>.</p>")
    A('<div class="tool"><div class="controls">')
    A('<div class="ctrl"><label for="hitP"><span>Trefferwahrscheinlichkeit je Versuch</span><output for="hitP" id="hitPOut"></output></label>'
      '<input type="range" id="hitP" min="0.5" max="20" step="0.5" value="2"></div>')
    A('<div class="ctrl"><label for="hitN"><span>Versuche pro Jahr</span><output for="hitN" id="hitNOut"></output></label>'
      '<input type="range" id="hitN" min="1" max="300" step="1" value="2"></div>')
    A("</div>")
    A('<div class="simstats two"><div class="simstat"><b id="hitAtLeast">4,0 %</b><span>mindestens ein Treffer</span></div>'
      '<div class="simstat"><b id="hitExp">0,04 Treffer</b><span>erwartete Treffer</span></div></div>')
    A('<div class="filterbar" style="margin-top:16px"><button type="button" class="btn sm" data-hit="2">Klassischer Gründer (2 pro Jahr)</button>'
      '<button type="button" class="btn sm" data-hit="200">Raffinerie (200 pro Jahr)</button></div>')
    A('<div class="chartbox"><canvas id="cHit" role="img" aria-label="Kurve der Trefferwahrscheinlichkeit über die Zahl der Versuche"></canvas></div>')
    A("</div>")

    # 5 Methoden
    A("<h2>Warum übliche Methoden schwach sind</h2>")
    rows = ['<tr><td>%s</td><td>%s</td><td>%s</td><td>%s</td><td class="num">%s</td><td>%s</td></tr>' % t for t in D.METHODS]
    A('<div class="tablewrap"><table class="t5"><thead><tr><th>Methode</th><th>Signal</th><th>Preis-Signal</th>'
      "<th>Burggraben-Filter</th><th class=\"num\">Versuche pro Jahr</th><th>Lernkreis</th></tr></thead><tbody>"
      + "".join(rows) + "</tbody></table></div>")
    A('<p class="small">Alle Spalten außer den Preisen der Werkzeuge sind Einschätzungen des Autors. Preise aus Dossier A.</p>')
    A(src(D.S["exploding"]))

    # 6 Strategie
    A("<h2>Die Strategie in sechs Stufen</h2>")
    A(flow_svg(False))
    A(flow_svg(True))
    A("<p>Die Raffinerie prüft viele billige Hypothesen und behält die wenigen, die Messdaten überstehen. Jede Stufe verkleinert den Eingang der nächsten.</p>")
    A('<ol class="steps">')
    A("<li><b>Ernten.</b> Sieben Datenschichten von Fluss bis Nachfolge-Zielen, jede mit einem eigenen Signal. Die öffentlichen Quellen sind kostenlos, die Nachfrage-Daten sind teuer oder geschlossen.</li>")
    A("<li><b>Gradientenkarte.</b> Jede Zelle ist eine Tätigkeit kreuz eine Branche und eine Region. Die Punktzahl verbindet Geld, Lücke, Zwang und Schmerz mit den Bremsen. Der Rechner unten zeigt die Formel an sechs Beispielen.</li>")
    A("<li><b>Schwellen-Kalender.</b> Die Kostenkurve der Technik läuft gegen den Lohn je Tätigkeit, daraus fällt ein Datum des Kippens. Vor der Schwelle bauen, an der Schwelle verkaufen.</li>")
    A("<li><b>Burggraben-Filter.</b> Welche der sieben Powers ist erreichbar, und welches knappe Komplement besitzt man: Haftung, Recht, Daten aus der echten Welt, Kundenbeziehung? Baut das Labor das Produkt selbst?</li>")
    A("<li><b>Wahrheitsschleife.</b> Fünf billige Prüfungen in fester Reihenfolge: Suchvolumen mal Klickpreis, Ausschreibungspreise, Scheintür, Vorverkauf, Concierge-Dienst. Das Budget verteilt Thompson Sampling über 50 bis 200 Hypothesen, jede Messung landet im Experiment-Buch.</li>")
    A("<li><b>Kapital-Schwungrad.</b> Gewinner werden GmbHs unter einer Holding, Anteilsverkäufe bleiben nach § 8b KStG zu 95 % steuerfrei. Gewinne fließen in neue Wetten oder in Betriebe ohne Nachfolger.</li>")
    A("</ol>")
    A('<div class="formula">Punktzahl der Gradientenkarte<span class="big"><b>G</b> = Fluss × Lücke × Zwang × Schmerz / (Angebotsdichte × Plattformrisiko × Kapitalbedarf)</span></div>')

    A("<h3>Der Gradienten-Rechner für die sechs Thesen</h3>")
    A("<p>Jeder Faktor wird mit 1 bis 5 bewertet. Vier Faktoren wirken positiv, drei negativ. Die Gewichte lassen sich verschieben, die Tabelle sortiert sich neu.</p>")
    A('<div class="tool"><div class="gradwrap"><div class="tablewrap"><table class="gradtable t6"><thead><tr>'
      '<th>These</th><th>Fluss</th><th>Lücke</th><th>Zwang</th><th>Schmerz</th><th>Angebots-<br>dichte</th>'
      '<th>Plattform-<br>risiko</th><th>Kapital-<br>bedarf</th><th class="num">Punktzahl</th></tr></thead>'
      '<tbody id="gradTbody">' + thesis_rows() + "</tbody></table></div></div>")
    A('<div class="weightrow">')
    for key, lab in (("fluss", "Fluss"), ("luecke", "Lücke"), ("zwang", "Zwang"), ("schmerz", "Schmerz"),
                     ("angebot", "Angebotsdichte"), ("plattform", "Plattformrisiko"), ("kapital", "Kapitalbedarf")):
        A('<div class="wctrl"><label for="w_%s"><span>%s</span><output for="w_%s" id="w_%sOut"></output></label>'
          '<input type="range" id="w_%s" min="0" max="2" step="0.5" value="1"></div>' % (key, lab, key, key, key))
    A("</div>")
    A('<p class="hint">Werte sind Einschätzungen des Autors. Stelle sie auf deine Sicht ein. Die Punktzahl ist ein Produkt, kein Prozentwert; sie vergleicht nur innerhalb dieser Tabelle.</p>')
    A("</div>")
    A(src(D.S["dub"], D.S["kfw_nachf"]))

    # 7 Daten
    A("<h2>Welche Daten man braucht und wo sie liegen</h2>")
    A("<p>Der Explorer sammelt die Quellen aus den Dossiers. Der Faktor sagt, welche der sieben Datenschichten die Quelle füttert.</p>")
    factors = ["alle", "Fluss", "Fähigkeit", "Einführung", "Zwang", "Schmerz", "Angebot", "Fördergeld", "Nachfolge"]
    A('<div class="filterbar"><span class="lbl">Faktor</span>')
    for f in factors:
        A('<button type="button" class="btn sm" data-factor="%s" aria-pressed="%s">%s</button>'
          % (esc(f), "true" if f == "alle" else "false", esc(f)))
    A("</div>")
    A('<div class="filterbar"><label for="explSearch" class="lbl">Suche</label>'
      '<input class="search" id="explSearch" type="search" placeholder="Quelle, Signal oder Recht"></div>')
    A('<div class="tablewrap"><table class="explorer"><colgroup><col style="width:22%"><col style="width:16%">'
      '<col style="width:14%"><col style="width:11%"><col style="width:17%"><col style="width:5%"><col style="width:15%">'
      '</colgroup><thead><tr><th>Quelle</th><th>Signal</th><th>Zugang</th>'
      "<th>Kosten</th><th>Recht DE</th><th class=\"num\">Wert<br>1-5</th><th>Faktor</th></tr></thead><tbody id=\"explBody\">"
      + explorer_rows() + "</tbody></table></div>")
    A('<p class="fcount" id="explCount">49 von 49 Quellen</p>')
    A('<p class="small">Der Wert 1 bis 5 steht so im Dossier, wo es einen nennt; sonst ist er eine Einschätzung des Autors. Der Faktor ordnet die Quelle einer der sieben Datenschichten zu.</p>')
    A('<div class="note"><p><b>Recht, drei Punkte.</b> § 44b UrhG erlaubt Text- und Data-Mining, solange kein maschinenlesbarer Nutzungsvorbehalt besteht. Ob das für kommerzielle Datensätze gilt, entscheidet der BGH am 17.12.2026 (I ZR 281/25); das OLG Hamburg hatte am 10.12.2025 zugunsten des gemeinnützigen Vereins LAION entschieden, gestützt auf § 44b und § 60d.</p>'
      "<p>Der EU Data Act gilt seit 12.09.2025: Nutzer vernetzter Produkte können ihre Daten unentgeltlich verlangen und an Dritte weitergeben. Die Designpflichten für neue Produkte folgen nach 12.09.2026, Kapitel IV für Altverträge ab 12.09.2027.</p>"
      "<p>Bei der Ansprache von Personen gelten DSGVO und UWG. Öffentlich sichtbare personenbezogene Daten bleiben personenbezogen; Kaltansprache braucht eine Rechtsgrundlage und darf nicht belästigen. Die Nachfolge-Ansprache ist deshalb eine Hypothese, kein fertiges Produkt.</p>"
      "<p><b>Die Lehre aus GummySearch.</b> 135.000 Nutzer und ein profitables Produkt halfen nicht, als Reddit die Lizenz verweigerte. Das Produkt schloss am 01.12.2026. Wer auf einer fremden Plattform baut, braucht einen Plan für den Tag, an dem sie schließt.</p></div>")
    A(src(D.S["olg"], D.S["bgh"], D.S["dataact"]))

    # 8 Burggräben
    A("<h2>Burggräben im KI-Zeitalter</h2>")
    A("<p>KI schwächt jeden Graben, der aus Code und Features besteht. Sie stärkt jeden Graben, der aus Recht, Vertrauen, Prozess und physischem Zugang besteht.</p>")
    A(table(["Moat-Typ", "Durch KI", "Warum", "Beispiel 2025/26"], D.MOAT_ROWS, "t4"))
    A('<div class="stats">')
    for b, s in (("16 : 1", "Dienstleistungen über 6 Bio. $ gegen 370 Mrd. $ Softwaremarkt"),
                 ("71,1 %", "Nvidia Bruttomarge im Geschäftsjahr 2026 bei 215,9 Mrd. $ Umsatz"),
                 ("45 auf 59 %", "Bruttomarge von KI-Anwendungen 2025 bis 2027 (ICONIQ); Bessemer nennt 25 bis 60 %, klassische Software 75 bis 85 %"),
                 ("35", "KI-Firmen mit mindestens 100 Mio. $ Run-Rate, im Vorjahr 14 (Leonis)"),
                 ("1,66 Bio. $", "Anthropic Börsenwert, Rang 10 der wertvollsten Firmen"),
                 ("12 Mio.", "Monatsnutzer von Character.AI laut Akten, 23,6 Mio. $ Umsatz, Chapter 11 am 12.10.2026")):
        A('<div class="stat"><b>%s</b><span>%s</span></div>' % (esc(b), esc(s)))
    A("</div>")
    A(src(D.S["gc"], D.S["nvidia"], D.S["iconiq"], D.S["leonis"], D.S["char_bw"]))

    # 9 Bedürfnisse
    A("<h2>Was Menschen wirklich bezahlen</h2>")
    A("<p>Die Nachfrage ist nicht gleichmäßig verteilt. In Deutschland geht mehr als ein Drittel der Haushaltsausgaben in Wohnen und Energie, Gesundheit ist als Selbstzahler klein.</p>")
    A('<div class="dcols"><div><p class="cap">Anteil der Haushaltsausgaben in Deutschland 2023, durchschnittlich 3.032 Euro im Monat</p>'
      + bars_de() + '</div><div><p class="cap">Preisänderung in den USA 2000 bis 2025, kumuliert</p>'
      + bars_baumol() + "</div></div>")
    A(src(D.S["evs"], D.S["baumol"]))
    A("<p>Der Baumol-Effekt erklärt die Richtung: personenintensive Dienste werden teurer, weil die Produktivität dort kaum steigt. Genau dort greift KI zuerst an, in Sprache, Dokumentation und Verwaltung.</p>")
    A(table(["Bedürfnis", "Zeitstabilität", "Wachstum durch KI", "Zahlungsbereitschaft", "Belege"],
            [(a, b, c, d, e) for (a, b, c, d, e) in D.NEEDS_ROWS], "t5", head_num=[4]))
    A('<p class="small">Zeitstabilität: „Jahrtausende“ heißt Lindy-stark. „Wachstum durch KI“ mit ja, 0 oder 0 bis ja. Belege ist die Zahl der belastbaren Belege im Dossier.</p>')
    A("<h3>Vier Sätze zur Psychologie</h3>")
    A("<p>Verluste wiegen rund 1,96-mal so schwer wie gleich große Gewinne; die Meta-Analyse stützt sich auf 607 Schätzungen aus 150 Artikeln. Der Default entscheidet: Organspende erreicht 82 % bei Opt-out und 42 % bei Opt-in. Character.AI zeigt die Grenze der Intimität: 12 Mio. Monatsnutzer laut Akten, aber nur 23,6 Mio. $ Umsatz im Jahr 2025. Status wandert dorthin, was KI nicht fälschen kann: Prüfung, Präsenz, Herkunft.</p>")
    A(src(D.S["loss"], D.S["defaults"], D.S["char_bw"]))

    # 10 Geo
    A("<h2>Geo-Arbitrage für Deutschland</h2>")
    A('<div class="note"><p><b>Ein verbreiteter Irrtum.</b> Deutschland sei bei KI Jahre hinter den USA. Bei der Verbreitung stimmt das nicht: 37 % der Unternehmen ab 10 Beschäftigten nutzten 2026 KI, bei vergleichbarer Frage liegen die USA nach Umrechnung der Fed bei rund 34 % (2025). Der Rückstand liegt bei der Intensität: deutsche Beschäftigte nutzen KI in weniger als einem Drittel der US-Arbeitszeit.</p></div>')
    A(src(D.S["destatis_ki"], D.S["fed_jun"], D.S["wzb"]))
    A("<p>Daraus folgt die Richtung: keine Werkzeuge verkaufen, die ungenutzt herumstehen, sondern die Arbeit selbst übernehmen. Sechs Hebel sind belegt.</p>")
    A('<div class="lensgrid">')
    for t, txt in D.GEO_HEBEL:
        A('<article class="lens"><h3>%s</h3><p>%s</p></article>' % (esc(t), esc(txt)))
    A("</div>")
    A(src(D.S["kfw_nachf"], D.S["nkr"], D.S["bmf_ktf"], D.S["sovereign"], D.S["maschinenbau"], D.S["iab"]))
    A("<h3>Nachteile, ehrlich</h3>")
    A("<p>VC-Volumen 2025: 7,2 Mrd. Euro in Deutschland gegen 339,4 Mrd. $ in den USA, nach Währungsumrechnung rund 40-mal weniger. Industriestrom kostet rund 14 ct/kWh gegen 8 ct/kWh in USA, Kanada und China. Beides spricht gegen kapitalintensive Wetten und für Cashflow.</p>")
    A(src(D.S["kfw_vc"], D.S["nvca"]))
    A("<h3>Wer darf was kaufen</h3>")
    A("<p>Ein Rollup scheitert nicht an der Technik, sondern am Berufsrecht. Diese Tabelle entscheidet, welche Branchen überhaupt offen sind.</p>")
    A(table(["Branche", "Fremdbesitz für Investoren", "Rechtsgrundlage"], D.BERUF_ROWS, "t4"))
    A(src(D.S["halmer"], D.S["stbaendg"], D.S["hausverwaltung"], D.S["hwo"]))
    A("<h3>Arbitrage-Typen</h3>")
    A(table(["Arbitrage-Typ", "Hebel", "Haltbarkeit", "Chance"], D.ARB_ROWS, "t4"))
    A(src(D.S["dub"], D.S["sovereign"], D.S["gtp"]))

    A("<h3>Der Nachfolge-Rollup-Rechner</h3>")
    A("<p>Was bringt es, Betriebe zu kaufen, die Marge zu heben und die Holding teurer zu verkaufen als die Einzelbetriebe gekostet haben?</p>")
    A('<div class="tool"><div class="controls">')
    for cid, lab, rng, mn, mx, st, step in (
            ("nbMult", "Kaufpreis-Multiple", "3 bis 6-mal EBITDA", 3, 6, 4.2, 0.1),
            ("nbEbitda", "EBITDA des Betriebs", "100 T€ bis 5 Mio. €", 100000, 5000000, 500000, 50000),
            ("nbLift", "Margen-Hebel durch KI", "0 bis 15 Prozentpunkte", 0, 15, 5, 1),
            ("nbBuys", "Käufe pro Jahr", "1 bis 20", 1, 20, 3, 1),
            ("nbExit", "Bewertungs-Multiple der Holding", "5 bis 20-mal", 5, 20, 10, 0.5),
            ("nbYears", "Jahre", "1 bis 10", 1, 10, 7, 1)):
        A('<div class="ctrl"><label for="%s"><span>%s (%s)</span><output for="%s" id="%sOut"></output></label>'
          '<input type="range" id="%s" min="%s" max="%s" step="%s" value="%s"></div>' % (
              cid, esc(lab), esc(rng), cid, cid, cid, mn, mx, step, st))
    A("</div>")
    A('<div class="simstats two"><div class="simstat"><b id="nbTotal">15,75 Mio. €</b><span>EBITDA der Gruppe nach N Jahren</span></div>'
      '<div class="simstat"><b id="nbValue">157,50 Mio. €</b><span>Wert der Holding</span></div>'
      '<div class="simstat"><b id="nbCapital">44,10 Mio. €</b><span>eingesetztes Kapital</span></div>'
      '<div class="simstat"><b id="nbFactor">3,6-mal</b><span>Faktor auf das Kapital</span></div></div>'
      '<p class="small" id="nbPerFirm">Je gekauftem Betrieb steigt das EBITDA von 500.000 Euro auf 750.000 Euro, bei 21 Betriebskäufen in 7 Jahren.</p>')
    A('<p class="hint">Eigene Rechnung, ohne Schulden, Steuern, Fehlkäufe und Integrationskosten. Umsatz je Betrieb = EBITDA / 10 % Ausgangsmarge; der Margen-Hebel wirkt direkt auf diesen Umsatz. Multiples aus DUB Q3/2026 laut Faktencheck 2.</p>')
    A("</div>")

    # 11 Thesen
    A("<h2>Sechs Thesen aus der Maschine</h2>")
    A('<div class="note"><p>Hypothesen, nicht geprüft. Ihr Wert entsteht erst in der Wahrheitsschleife.</p></div>')
    A('<div class="principles" style="grid-template-columns:minmax(0,1fr)">' + thesis_cards() + "</div>")

    # 12 Fahrplan
    A("<h2>Der Fahrplan</h2>")
    A("<p>Drei Stufen mit echtem Ziel, konkretem Tun und einem Maß, an dem man merkt, dass es nicht läuft.</p>")
    A('<ol class="timeline">')
    for letter, span, ziel, tun, mass in D.TIMELINE:
        A('<li><div class="tl-head"><b>Stufe %s</b><span>%s</span></div><p class="ziel">%s</p><p>%s</p><p class="small">%s</p></li>'
          % (esc(letter), esc(span), esc(ziel), esc(tun), esc(mass)))
    A("</ol>")

    # 13 Grenzen
    A("<h2>Ehrliche Grenzen</h2>")
    A("<ul>")
    A("<li>„10x bis 100x“ heißt hier: 50- bis 100-mal mehr Versuche pro Jahr und bessere Signale. Ein Erfolg ist nicht garantiert.</li>")
    A("<li>Viele Stichtage werden verschoben: EUDR zweimal, AI Act um 16 Monate, CSRD halbiert. Wer auf ein Datum baut, braucht einen Puffer.</li>")
    A("<li>Plattformen können den Zugang jederzeit schließen. GummySearch ist der Beleg.</li>")
    A("<li>Die Thesen sind ungeprüft. Ihr Wert entsteht erst in der Wahrheitsschleife.</li>")
    A("<li>Die Rechner sind vereinfachte Modelle. Sie zeigen Größenordnungen, keine Bilanzen.</li>")
    A("</ul>")
    A("<details><summary>Wo die Quellen sich widersprechen und was korrigiert wurde</summary><div class=\"dbody\">")
    A('<p class="small">Je Zeile die alte Aussage aus einem Dossier und die korrigierte Fassung nach den drei Faktenchecks.</p>')
    A(table(["Alte Aussage", "Korrigierte Fassung"],
            [(esc(a), esc(b)) for a, b in D.CORR], "corr t4"))
    A("</div></details>")

    # 14 Quellen
    A("<h2>Quellen</h2>")
    A("<p>Alle %d URLs aus den sechs Dossiers und den drei Faktenchecks. %d davon liegen als lokale Kopie in <code>sources/</code>.</p>"
      % (len(Q), sum(1 for e in Q if e["local"])))
    A(quellen_section())

    A('<p class="foot">Recherche: 6 Agenten (DeepSeek V4.1 Flash) mit ketch, 3 Faktenchecks, Strategie und Prüfung: Claude. Stand 13.12.2026. Werte in Rechnern und Thesen-Tabelle sind Einschätzungen oder vereinfachte eigene Modelle.</p>')
    A("</div>")
    A(JS)
    A("</body>\n</html>")
    return "\n".join(P)


# --------------------------------------------------------------------- JavaScript
JS = r"""
<script>
(function () {
  "use strict";

  var FONT = '-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif';
  var INK = "#211f1b", MUTED = "#66625a", RULE = "#e6e2d8", GREY = "#8b8474";

  var NF = {};
  function nf(v, d) {
    if (!isFinite(v)) { return "unendlich"; }
    var digits = (d === undefined) ? 0 : d;
    if (!NF[digits]) {
      NF[digits] = new Intl.NumberFormat("de-DE", {
        minimumFractionDigits: digits, maximumFractionDigits: digits
      });
    }
    return NF[digits].format(v);
  }
  function eur(v) {
    if (!isFinite(v)) { return "unendlich"; }
    if (Math.abs(v) >= 1e12) { return nf(v / 1e12, 2) + " Bio. €"; }
    if (Math.abs(v) >= 1e9) { return nf(v / 1e9, 2) + " Mrd. €"; }
    if (Math.abs(v) >= 1e6) { return nf(v / 1e6, 2) + " Mio. €"; }
    if (Math.abs(v) >= 1e3) { return nf(v / 1e3, 0) + " Tsd. €"; }
    return nf(v, 0) + " €";
  }
  function pct(v, d) { return nf(v * 100, (d === undefined) ? 1 : d) + " %"; }

  function fit(cv) {
    var dpr = window.devicePixelRatio || 1;
    var w = cv.clientWidth, h = cv.clientHeight;
    if (!w || !h) { return null; }
    var W = Math.round(w * dpr), H = Math.round(h * dpr);
    if (cv.width !== W || cv.height !== H) { cv.width = W; cv.height = H; }
    var ctx = cv.getContext("2d");
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.clearRect(0, 0, w, h);
    return { ctx: ctx, w: w, h: h };
  }

  /* ------------------------------------------------- Prinzipien aufklappen */
  var pbtns = Array.prototype.slice.call(document.querySelectorAll(".pcard > button[data-p]"));
  pbtns.forEach(function (btn) {
    btn.addEventListener("click", function () {
      var id = "pb" + btn.getAttribute("data-p");
      var panel = document.getElementById(id);
      var open = btn.getAttribute("aria-expanded") !== "true";
      btn.setAttribute("aria-expanded", open ? "true" : "false");
      if (panel) { panel.hidden = !open; }
      var sig = btn.querySelector(".sig");
      if (sig) { sig.textContent = open ? "-" : "+"; }
    });
  });

  /* ------------------------------------------------- Firmenwert-Rechner */
  var fw = ["fwFlow", "fwShare", "fwMargin", "fwYears", "fwRate"].map(function (id) { return document.getElementById(id); });
  if (fw[0]) {
    var FM = 0.1; /* Startanteil in Prozent */
    var fwOut = {
      flow: document.getElementById("fwFlowOut"), share: document.getElementById("fwShareOut"),
      margin: document.getElementById("fwMarginOut"), years: document.getElementById("fwYearsOut"),
      rate: document.getElementById("fwRateOut")
    };
    var fwRevenue = document.getElementById("fwRevenue");
    var fwProfit = document.getElementById("fwProfit");
    var fwValue = document.getElementById("fwValue");
    var fwSentence = document.getElementById("fwSentence");

    function flowFromSlider(v) { return Math.pow(10, 7 + (v / 600) * 5); }
    function annuity(r, n) { return (1 - Math.pow(1 + r, -n)) / r; }
    function value(flow, share, margin, years, rate) {
      return flow * share * margin * annuity(rate, years);
    }
    function readFW() {
      var flow = flowFromSlider(parseFloat(fw[0].value));
      var share = parseFloat(fw[1].value) / 100;
      var margin = parseFloat(fw[2].value) / 100;
      var years = parseFloat(fw[3].value);
      var rate = parseFloat(fw[4].value) / 100;
      return { flow: flow, share: share, margin: margin, years: years, rate: rate };
    }
    function updateFW() {
      var s = readFW();
      var rev = s.flow * s.share;
      var prof = rev * s.margin;
      var val = value(s.flow, s.share, s.margin, s.years, s.rate);
      fwOut.flow.textContent = eur(s.flow);
      fwOut.share.textContent = nf(s.share * 100, 1) + " %";
      fwOut.margin.textContent = nf(s.margin * 100, 0) + " %";
      fwOut.years.textContent = nf(s.years, 0) + " Jahre";
      fwOut.rate.textContent = nf(s.rate * 100, 1) + " %";
      fwRevenue.textContent = eur(rev);
      fwProfit.textContent = eur(prof);
      fwValue.textContent = eur(val);
      var base = value(s.flow, s.share, s.margin, s.years, s.rate);
      var tests = [
        ["Geldfluss", value(s.flow * 1.1, s.share, s.margin, s.years, s.rate)],
        ["Anteil", value(s.flow, s.share * 1.1, s.margin, s.years, s.rate)],
        ["Marge", value(s.flow, s.share, s.margin * 1.1, s.years, s.rate)],
        ["Dauer", value(s.flow, s.share, s.margin, s.years * 1.1, s.rate)],
        ["Abzinsung", value(s.flow, s.share, s.margin, s.years, s.rate * 1.1)]
      ];
      var best = 0, names = [];
      tests.forEach(function (t, i) {
        var d = (t[1] - base) / base;
        t.push(d);
        if (d > tests[best][2] + 0.0005) {
          best = i;
          names = [t[0]];
        } else if (Math.abs(d - tests[best][2]) <= 0.0005) {
          if (names.indexOf(t[0]) < 0) { names.push(t[0]); }
        }
      });
      var list = names.slice(0, 3).join(", ");
      var msg;
      if (names.length > 1) {
        msg = "Am stärksten wirken " + list + ": zehn Prozent mehr heben den Wert um " +
          pct(tests[best][2]) + ". Diese Regler wirken linear, also gleich stark.";
      } else {
        msg = "Am stärksten wirkt " + list + ": zehn Prozent mehr heben den Wert um " +
          pct(tests[best][2]) + ".";
      }
      msg += " Die Dauer wirkt stärker in der Höhe als am Rand: 1 Jahr Schutz ergibt " +
        nf(annuity(s.rate, 1), 2) + " Jahresgewinne, 30 Jahre " + nf(annuity(s.rate, 30), 2) + ".";
      fwSentence.textContent = msg;
    }
    fw.forEach(function (el) { el.addEventListener("input", updateFW); });
    updateFW();
  }

  /* ------------------------------------------------- Trefferrechner */
  var hitP = document.getElementById("hitP"), hitN = document.getElementById("hitN");
  if (hitP) {
    var hitPOut = document.getElementById("hitPOut"), hitNOut = document.getElementById("hitNOut");
    var hitAtLeast = document.getElementById("hitAtLeast"), hitExp = document.getElementById("hitExp");
    var hitCanvas = document.getElementById("cHit");
    function drawHit() {
      var p = parseFloat(hitP.value) / 100;
      var n = parseFloat(hitN.value);
      hitPOut.textContent = nf(p * 100, 1) + " %";
      hitNOut.textContent = nf(n, 0) + " pro Jahr";
      hitAtLeast.textContent = pct(1 - Math.pow(1 - p, n), 1);
      hitExp.textContent = (n * p < 1 ? nf(n * p, 2) : nf(n * p, 1)) + " Treffer";
      if (!hitCanvas) { return; }
      var c = fit(hitCanvas);
      if (!c) { return; }
      var ctx = c.ctx, w = c.w, h = c.h;
      var L = 42, R = 16, T = 14, B = 30;
      var pw = w - L - R, ph = h - T - B;
      function X(v) { return L + (v - 1) / 299 * pw; }
      function Y(v) { return T + (1 - v) * ph; }
      ctx.font = "11px " + FONT;
      ctx.strokeStyle = RULE;
      ctx.lineWidth = 1;
      [0, 0.25, 0.5, 0.75, 1].forEach(function (v) {
        ctx.beginPath();
        ctx.moveTo(L, Y(v) + 0.5);
        ctx.lineTo(L + pw, Y(v) + 0.5);
        ctx.stroke();
        ctx.fillStyle = MUTED;
        ctx.textAlign = "right";
        ctx.fillText(nf(v * 100, 0) + " %", L - 6, Y(v) + 4);
      });
      ctx.strokeStyle = INK;
      ctx.lineWidth = 1.6;
      ctx.beginPath();
      for (var i = 1; i <= 300; i++) {
        var pr = 1 - Math.pow(1 - p, i);
        if (i === 1) { ctx.moveTo(X(i), Y(pr)); } else { ctx.lineTo(X(i), Y(pr)); }
      }
      ctx.stroke();
      ctx.fillStyle = MUTED;
      ctx.textAlign = "center";
      [1, 50, 100, 150, 200, 250, 300].forEach(function (v) {
        ctx.fillText(nf(v, 0), X(v), h - 10);
      });
      /* Marker bei n */
      var pn = 1 - Math.pow(1 - p, n);
      ctx.fillStyle = INK;
      ctx.beginPath();
      ctx.arc(X(n), Y(pn), 3.6, 0, Math.PI * 2);
      ctx.fill();
      ctx.fillStyle = INK;
      ctx.textAlign = (n > 240) ? "right" : "left";
      var lx = (n > 240) ? X(n) - 8 : X(n) + 8;
      ctx.fillText(pct(pn, 1) + " bei " + nf(n, 0), lx, Math.max(T + 10, Y(pn) - 8));
    }
    hitP.addEventListener("input", drawHit);
    hitN.addEventListener("input", drawHit);
    Array.prototype.slice.call(document.querySelectorAll("[data-hit]")).forEach(function (b) {
      b.addEventListener("click", function () {
        hitN.value = b.getAttribute("data-hit");
        drawHit();
      });
    });
    drawHit();
    window.addEventListener("resize", drawHit);
  }

  /* ------------------------------------------------- Preis- und Rechenleistungs-Kurve */
  var pc = document.getElementById("cPrice");
  if (pc) {
    function drawPrice() {
      var c = fit(pc);
      if (!c) { return; }
      var ctx = c.ctx, w = c.w, h = c.h;
      var compact = w < 560;
      var L = 62, R = compact ? 104 : 150, T = 16, B = 30;
      var pw = w - L - R, ph = h - T - B;
      var ymin = -6, ymax = 1;
      function X(t) { return L + t / 5 * pw; }
      function Y(v) { return T + (ymax - Math.log10(v)) / (ymax - ymin) * ph; }
      ctx.font = "11px " + FONT;
      /* Gitter: nur Dekaden, Haarlinien */
      ctx.strokeStyle = RULE;
      ctx.lineWidth = 1;
      [-6, -4, -2, 0].forEach(function (e) {
        var y = T + (ymax - e) / (ymax - ymin) * ph;
        ctx.beginPath();
        ctx.moveTo(L, y + 0.5);
        ctx.lineTo(L + pw, y + 0.5);
        ctx.stroke();
        ctx.fillStyle = MUTED;
        ctx.textAlign = "right";
        var lab = (e === 0) ? "1" : nf(Math.pow(10, e), -e);
        ctx.fillText(lab, L - 8, y + 4);
      });
      ctx.fillStyle = MUTED;
      ctx.textAlign = "center";
      for (var t = 0; t <= 5; t++) {
        ctx.fillText(nf(t, 0), X(t), h - 14);
      }
      ctx.textAlign = "left";
      ctx.fillText("Jahre ab heute", L, h - 2);
      /* Linien */
      var price = [], comp = [];
      for (var i = 0; i <= 60; i++) {
        var tt = i / 60 * 5;
        price.push([tt, Math.pow(1 / 13, tt)]);
        comp.push([tt, Math.pow(2, tt / 2.46)]);
      }
      function line(arr, color) {
        ctx.strokeStyle = color;
        ctx.lineWidth = 1.7;
        ctx.beginPath();
        arr.forEach(function (pt, i) {
          var x = X(pt[0]), y = Y(pt[1]);
          if (i === 0) { ctx.moveTo(x, y); } else { ctx.lineTo(x, y); }
        });
        ctx.stroke();
      }
      line(comp, "#35586f");
      line(price, INK);
      /* direkte Beschriftung, im Bild gehalten */
      if (compact) {
        /* Beschriftung mit Papierhintergrund, damit sie über der Linie lesbar bleibt */
        function tag(x, y, text, color) {
          ctx.textAlign = "right";
          var tw = ctx.measureText(text).width;
          ctx.fillStyle = "#fcfbf8";
          ctx.fillRect(x - tw - 3, y - 11, tw + 6, 15);
          ctx.fillStyle = color;
          ctx.fillText(text, x, y);
        }
        tag(L + pw - 2, T + 12, "Rechenleistung pro Dollar: " + nf(comp[60][1], 1) + "-mal", "#35586f");
        tag(L + pw - 2, T + ph - 14, "Preis gleicher Fähigkeit: 1/" + nf(1 / price[60][1], 0), INK);
      } else {
        ctx.textAlign = "left";
        ctx.fillStyle = "#35586f";
        ctx.fillText("Rechenleistung pro Dollar", L + pw + 8, Y(comp[60][1]) - 4);
        ctx.fillStyle = MUTED;
        ctx.fillText(nf(comp[60][1], 1) + "-mal nach 5 Jahren", L + pw + 8, Y(comp[60][1]) + 9);
        /* Preislabel über dem Linienende, damit es nicht am Rand klebt */
        var ly = Math.max(T + 24, Y(price[60][1]) - 22);
        ctx.fillStyle = INK;
        ctx.fillText("Preis für gleiche Fähigkeit", L + pw + 8, ly);
        ctx.fillStyle = MUTED;
        ctx.fillText("1/" + nf(1 / price[60][1], 0) + " nach 5 Jahren", L + pw + 8, ly + 13);
      }
    }
    drawPrice();
    window.addEventListener("resize", drawPrice);
  }

  /* ------------------------------------------------- Gradienten-Rechner */
  var gradBody = document.getElementById("gradTbody");
  if (gradBody) {
    var WKEYS = ["fluss", "luecke", "zwang", "schmerz", "angebot", "plattform", "kapital"];
    var wEls = {}, wOuts = {};
    WKEYS.forEach(function (k) {
      wEls[k] = document.getElementById("w_" + k);
      wOuts[k] = document.getElementById("w_" + k + "Out");
    });
    function weights() {
      var o = {};
      WKEYS.forEach(function (k) { o[k] = parseFloat(wEls[k].value); });
      return o;
    }
    function rowScore(tr, w) {
      var v = {};
      WKEYS.forEach(function (k) {
        var el = tr.querySelector('[data-f="' + k + '"]');
        v[k] = Math.min(5, Math.max(1, parseFloat(el.value) || 1));
      });
      var good = Math.pow(v.fluss, w.fluss) * Math.pow(v.luecke, w.luecke) *
        Math.pow(v.zwang, w.zwang) * Math.pow(v.schmerz, w.schmerz);
      var bad = Math.pow(v.angebot, w.angebot) * Math.pow(v.plattform, w.plattform) *
        Math.pow(v.kapital, w.kapital);
      return good / bad;
    }
    function updateGrad() {
      var w = weights();
      WKEYS.forEach(function (k) {
        var lab = { fluss: "Fluss", luecke: "Lücke", zwang: "Zwang", schmerz: "Schmerz",
          angebot: "Angebotsdichte", plattform: "Plattformrisiko", kapital: "Kapitalbedarf" }[k];
        wOuts[k].textContent = nf(w[k], 1);
      });
      var rows = Array.prototype.slice.call(gradBody.querySelectorAll("tr"));
      rows.forEach(function (tr) {
        tr.dataset.score = String(rowScore(tr, w));
      });
      rows.sort(function (a, b) { return parseFloat(b.dataset.score) - parseFloat(a.dataset.score); });
      rows.forEach(function (tr, i) {
        var rank = tr.querySelector(".rank");
        if (rank) {
          rank.textContent = (i + 1) + ".";
          rank.setAttribute("data-s", nf(parseFloat(tr.dataset.score), 1));
        }
        var cell = tr.querySelector("td.score");
        if (cell) { cell.textContent = nf(parseFloat(tr.dataset.score), 1); }
        gradBody.appendChild(tr);
      });
    }
    Array.prototype.slice.call(gradBody.querySelectorAll("tr")).forEach(function (tr) {
      Array.prototype.slice.call(tr.querySelectorAll("input[data-f]")).forEach(function (inp) {
        inp.addEventListener("input", updateGrad);
        inp.addEventListener("change", function () {
          inp.value = Math.min(5, Math.max(1, parseInt(inp.value, 10) || 1));
          updateGrad();
        });
      });
    });
    WKEYS.forEach(function (k) { wEls[k].addEventListener("input", updateGrad); });
    updateGrad();
  }

  /* ------------------------------------------------- Daten-Explorer */
  var explBody = document.getElementById("explBody");
  if (explBody) {
    var rows = Array.prototype.slice.call(explBody.querySelectorAll("tr"));
    var search = document.getElementById("explSearch");
    var count = document.getElementById("explCount");
    var state = { factor: "alle" };

    function apply() {
      var q = (search && search.value || "").toLowerCase().trim();
      var shown = 0;
      rows.forEach(function (tr) {
        var okF = state.factor === "alle" || tr.getAttribute("data-f") === state.factor;
        var okQ = !q || tr.textContent.toLowerCase().indexOf(q) >= 0;
        var vis = okF && okQ;
        tr.hidden = !vis;
        if (vis) { shown++; }
      });
      if (count) {
        count.textContent = nf(shown, 0) + " von " + nf(rows.length, 0) + " Quellen" +
          (state.factor === "alle" ? "" : " im Faktor " + state.factor);
      }
    }
    Array.prototype.slice.call(document.querySelectorAll("[data-factor]")).forEach(function (b) {
      b.addEventListener("click", function () {
        state.factor = b.getAttribute("data-factor");
        Array.prototype.slice.call(document.querySelectorAll("[data-factor]")).forEach(function (x) {
          x.setAttribute("aria-pressed", x === b ? "true" : "false");
        });
        apply();
      });
    });
    if (search) { search.addEventListener("input", apply); }
    apply();
  }

  /* ------------------------------------------------- Nachfolge-Rechner */
  var nbMult = document.getElementById("nbMult");
  if (nbMult) {
    var ids = ["nbMult", "nbEbitda", "nbLift", "nbBuys", "nbExit", "nbYears"];
    var el = {}, out = {};
    ids.forEach(function (id) {
      el[id] = document.getElementById(id);
      out[id] = document.getElementById(id + "Out");
    });
    var nbTotal = document.getElementById("nbTotal"), nbValue = document.getElementById("nbValue");
    var nbCapital = document.getElementById("nbCapital"), nbFactor = document.getElementById("nbFactor");
    var nbPerFirm = document.getElementById("nbPerFirm");
    function updateNB() {
      var mult = parseFloat(el.nbMult.value);
      var ebitda = parseFloat(el.nbEbitda.value);
      var lift = parseFloat(el.nbLift.value) / 100;
      var buys = parseFloat(el.nbBuys.value);
      var exit = parseFloat(el.nbExit.value);
      var years = parseFloat(el.nbYears.value);
      var revenue = ebitda / 0.10;
      var ebitdaNew = ebitda + revenue * lift;
      var total = ebitdaNew * buys * years;
      var capital = ebitda * mult * buys * years;
      var val = total * exit;
      out.nbMult.textContent = nf(mult, 1) + "-mal";
      out.nbEbitda.textContent = eur(ebitda);
      out.nbLift.textContent = "+" + nf(lift * 100, 0) + " Pp";
      out.nbBuys.textContent = nf(buys, 0);
      out.nbExit.textContent = nf(exit, 1) + "-mal";
      out.nbYears.textContent = nf(years, 0) + " Jahre";
      nbTotal.textContent = eur(total);
      nbValue.textContent = eur(val);
      nbCapital.textContent = eur(capital);
      nbFactor.textContent = nf(val / capital, 1) + "-mal";
      nbPerFirm.textContent = "Je gekauftem Betrieb steigt das EBITDA von " + eur(ebitda) +
        " auf " + eur(ebitdaNew) + ", bei " + nf(buys * years, 0) + " Betriebskäufen in " + nf(years, 0) + " Jahren.";
    }
    ids.forEach(function (id) { el[id].addEventListener("input", updateNB); });
    updateNB();
  }
})();
</script>
"""

if __name__ == "__main__":
    page = build()
    out = os.path.join(ROOT, "bericht.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(page)
    print("bericht.html:", len(page.encode("utf-8")), "Bytes")
    print("Quellen:", len(Q), "davon lokal:", sum(1 for e in Q if e["local"]))
    print("Thesen:", len(D.THESES), "Explorer-Zeilen:", len(D.EXPLORER))
