#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Baut work/quellen.json aus den Dossiers und Faktenchecks.

Regeln (siehe work/vertrag.md, Schritt 0):
  - Alle URLs aus dossier_A..F.md und faktencheck_1..3.md.
  - teil: "A".."F" aus dem Dossier-Namen, "FC" aus den Faktenchecks.
  - local: relativer Pfad sources/<datei>.md, wenn dort die erste Zeile
    "Quelle: <diese URL>" (auch mehrere URLs, getrennt durch " · ") nennt.
  - title: Markdown-Linktext, sonst Ueberschrift/erste Zeile der lokalen Kopie,
    sonst ein aus der URL abgeleiteter Name. Ein paar feste Titel fuer die
    wichtigsten Quellen.
"""
import json
import os
import re

BASE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BASE)
SRC = os.path.join(ROOT, "sources")
OUT = os.path.join(BASE, "quellen.json")

FILES = [
    ("dossier_A.md", "A"),
    ("dossier_B.md", "B"),
    ("dossier_C.md", "C"),
    ("dossier_D.md", "D"),
    ("dossier_E.md", "E"),
    ("dossier_F.md", "F"),
    ("faktencheck_1.md", "FC"),
    ("faktencheck_2.md", "FC"),
    ("faktencheck_3.md", "FC"),
]

URL_RE = re.compile(r"https?://[^\s<>|\]\)\"']+")

# Feste Titel fuer Quellen, die im Text haeufig zitiert werden.
TITLES = {
    "epoch.ai/publications/the-plunging-price-of-thought": "Epoch AI: The plunging price of thought",
    "epoch.ai/publications/trends-in-gpu-price-performance": "Epoch AI: Trends in GPU price and performance",
    "metr.org/blog/2026-11-20-q4-2026-capability-update": "METR: Capability update Q4 2026",
    "anthropic.com/research/labor-market-impacts": "Anthropic: Labor market impacts of AI",
    "stlouisfed.org/on-the-economy/2026/jun/measuring-ai-adoption-firms-how-you-ask-matters": "St. Louis Fed: Measuring AI adoption among firms",
    "stlouisfed.org/on-the-economy/2026/mar/mind-gap-ai-adoption-europe-us": "St. Louis Fed: Mind the gap, AI adoption in Europe and the US",
    "wzb.eu/de/pressemitteilung/europa-liegt-bei-ki-nutzung-am-arbeitsplatz-deutlich-hinter-den-usa-0": "WZB: KI-Nutzung am Arbeitsplatz, Europa und USA",
    "destatis.de/DE/Presse/Pressemitteilungen/2026/11/PD26_408_52911.html": "Destatis: KI-Nutzung in Unternehmen 2026",
    "kfw.de/PDF/Download-Center/Konzernthemen/Research/PDF-Dokumente-Fokus-Volkswirtschaft/Fokus-2026/Fokus-Nr.-526-Januar-2026-Nachfolge-Monitoring.pdf": "KfW Research: Nachfolge-Monitoring Mittelstand 2025",
    "ifm-bonn.org/fileadmin/data/redaktion/publikationen/daten_und_fakten/dokumente/Daten-und-Fakten-37_2025.pdf": "IfM Bonn: Daten und Fakten 37, Unternehmensnachfolge",
    "dub.de/de/kmu-multiples": "DUB: KMU-Multiples Q3/2026",
    "nvca.org/wp-content/uploads/2026/01/q4-2025-pitchbook-nvca-venture-monitor.pdf": "PitchBook/NVCA Venture Monitor Q4 2025",
    "kfw.de/%C3%9Cber-die-KfW/Newsroom/Aktuelles/Pressemitteilungen-Details_876672.html": "KfW: Venture-Capital-Dashboard 2025",
    "stockanalysis.com/list/biggest-companies/": "Stockanalysis: groesste Unternehmen (13.12.2026)",
    "stockanalysis.com/stocks/ant/market-cap": "Stockanalysis: Anthropic Marktkapitalisierung",
    "leoniscap.com/research/the-2026-leonis-ai-100": "Leonis Capital: The 2026 Leonis AI 100",
    "iconiq.com/growth/reports/state-of-ai-2026": "ICONIQ: State of AI 2026",
    "cloudzero.com/blog/ai-gross-margin": "CloudZero: AI gross margin benchmarks",
    "ai-industry-reviews.com/research/ai-startup-gross-margin-statistics-2026": "AI Industry Reviews: Bruttomargen von KI-Startups 2026",
    "businesswire.com/news/home/20261012656385/en/": "BusinessWire: Character.AI Chapter 11",
    "cnbc.com/2026/10/13/character-ai-chapter-11-disney-bid.html": "CNBC: Character.AI Chapter 11 und Disney-Gebot",
    "sacra.com/c/character-ai/": "Sacra: Character.AI Umsatz und Nutzung",
    "techcrunch.com/2026/09/30/reddit-is-killing-rss-feeds-ending-public-api-access-because-of-ai-bots": "TechCrunch: Reddit schliesst die oeffentliche API",
    "gummysearch.com/final-chapter": "GummySearch: Final chapter",
    "justiz.hamburg.de/gerichte/oberlandesgericht/gerichtspressestelle/ki-und-urheberrecht-hanseatisches-oberlandesgericht-weist-berufung-zurueck-1126528": "OLG Hamburg: Urteil 5 U 104/24 (LAION)",
    "bundesgerichtshof.de/SharedDocs/Termine/DE/Termine/IZR281-25.html": "BGH: Termin I ZR 281/25",
    "bundesfinanzministerium.de/Monatsberichte/Ausgabe/2026/01/Inhalte/Kapitel-2-Analysen/2-1-abschluss-bundeshaushalt-ktf-svik-2025.html": "BMF: Abschluss KTF/SVIK 2025",
    "bundestag.de/resource/blob/1201078/WD-4-043-26.pdf": "Wissenschaftliche Dienste: KTF-Abruf 2025 (WD 4-043/26)",
    "eur-lex.europa.eu/eli/reg/2026/1744/oj?locale=de": "VO (EU) 2026/1744 (Digital Omnibus KI)",
    "eur-lex.europa.eu/eli/dir/2026/470/oj?locale=de": "RL (EU) 2026/470 (CSRD-Omnibus)",
    "bsi.bund.de/DE/Service-Navi/Presse/Pressemitteilungen/Presse2025/251113_NIS-2-Umsetzungsgesetz.html": "BSI: NIS-2-Umsetzungsgesetz",
    "bsi.bund.de/DE/Themen/Regulierte-Wirtschaft/NIS-2-regulierte-Unternehmen/NIS-2-in-Zahlen/nis-2-in-zahlen.html": "BSI: NIS-2 in Zahlen",
    "dserver.bundestag.de/btd/21/015/2101501.pdf": "BT-Drs. 21/1501 (NIS-2-Kosten)",
    "bka.de/SharedDocs/Pressemitteilungen/DE/Presse_2026/pm260512_BLB_Cybercrime.pdf": "BKA: Bundeslagebild Cybercrime 2025",
    "bitkom.org/sites/main/files/2025-12/bitkom-studienbericht-wirtschaftsschutz-2025.pdf": "Bitkom: Wirtschaftsschutz 2025",
    "ic3.gov/AnnualReport/Reports/2025_IC3Report.pdf": "FBI IC3: Internet Crime Report 2025",
    "destatis.de/DE/Themen/Gesellschaft-Umwelt/Einkommen-Konsum-Lebensbedingungen/Konsumausgaben-Lebenshaltungskosten/Tabellen/konsumausgaben-gb-evs.html": "Destatis: EVS-Konsumausgaben 2023",
    "bls.gov/news/release/pdf/cesan.pdf": "BLS: Consumer Expenditures 2025",
    "visualcapitalist.com/chart-inflation-hit-the-hardest-by-category-2000-2025": "Visual Capitalist: Inflation nach Kategorie 2000-2025",
    "api.worldbank.org/v2/country/WLD/indicator/NE.CON.PRVT.CD?format=json": "Weltbank: privater Konsum weltweit",
    "bib.bund.de/DE/Presse/Mitteilungen/2026/2026-12-09-Einsame-Menschen-vertrauen-Institutionen-seltener.html": "BiB: Einsamkeit und Institutionenvertrauen",
    "who.int/news/item/30-06-2025-social-connection-linked-to-improved-heath-and-reduced-risk-of-early-death": "WHO: Social connection und Gesundheit",
    "doi.org/10.1257/jel.20221698": "Meta-Analyse Verlustaversion (JEL 2023)",
    "dangoldstein.com/papers/DefaultsScience.pdf": "Goldstein et al.: Defaults-Wissenschaft",
    "kfw.de/%C3%9Cber-die-KfW/Newsroom/Aktuelles/News-Details_876800.html": "KfW: Nachfolge-Monitoring 2025, Meldung",
    "generationtech.partners/ki-buy-and-build": "Generation Tech Partners: KI-Buy-and-Build",
    "zuschau": "",
    "heise.de/news/Berichtspflichten-62-Milliarden-Euro-Buerokratiekosten-fuer-Unternehmen-11151828.html": "heise: Buerokratiekosten 2026",
    "normenkontrollrat.bund.de/Webs/NKR/SharedDocs/Pressemitteilungen/DE/2025/2025-10-02-nkr-jahresbericht-2025.html": "NKR: Jahresbericht 2025",
    "ifo.de/pressemitteilung/2024-11-14/buerokratie-deutschland-kostet-jaehrlich-146-milliarden-euro": "ifo: Buerokratie kostet bis 146 Mrd. Euro",
    "gesetze-im-internet.de/urhg/__44b.html": "§ 44b UrhG (Text und Data Mining)",
    "gesetze-im-internet.de/stberg/__55a.html": "§ 55a StBerG (Fremdbesitz)",
    "gesetze-im-internet.de/hwo/__7.html": "§ 7 HwO (Betriebsleiter)",
    "gesetze-im-internet.de/enefg/__11.html": "§ 11 EnEfG (Rechenzentren)",
    "curia.europa.eu/jcms/upload/docs/application/pdf/2024-12/cp240202de.pdf": "EuGH: Urteil C-295/23 (Halmer)",
    "bundesnetzagentur.de/DE/Fachthemen/Digitales/DataAct/DL/Factsheet2.pdf": "BNetzA: Data Act, Factsheet",
    "offeneregister.de/": "OffeneRegister: Firmendaten als Open Data",
    "ted.europa.eu/de/simap/developers-corner-for-reusers": "TED: Entwickler-Schnittstellen",
    "jobsuche.api.bund.dev/": "BA-Jobsuche: API",
    "marktstammdatenregister.de/MaSTrHilfe/subpages/webdienst.html": "Marktstammdatenregister: Webdienst",
    "foerderdatenbank.de/FDB/Content/DE/FAQ/05-export-foerderdatenbank.html": "Foerderdatenbank: XML-Export",
    "destatis.de/DE/Service/OpenData/genesis-api-webservice-oberflaeche.html": "Destatis: GENESIS-API",
    "ec.europa.eu/safety-gate-alerts/api/download/weeklyReport/list/xml/de": "Safety Gate: Wochenbericht XML",
    "explodingtopics.com/pricing": "Exploding Topics: Preise",
    "sierra.ai/blog/outcome-based-pricing-for-ai-agents": "Sierra: Outcome-Based Pricing",
    "sequoiacap.com/article/services-the-new-software": "Sequoia: Services, the new software",
    "generalcatalyst.com/stories/the-future-of-services": "General Catalyst: The future of services",
    "a16z.com/the-empty-promise-of-data-moats": "a16z: The empty promise of data moats",
    "nfx.com/post/network-effects-manual": "NFX: Network Effects Manual",
    "stratechery.com/2015/aggregation-theory/": "Stratechery: Aggregation Theory",
    "joelonsoftware.com/2002/06/12/strategy-letter-v/": "Joel Spolsky: Strategy letter V",
    "sap.com/2026/01/sap-announces-q4-and-fy-2025-results": "SAP: Geschaeftsergebnis 2025",
    "dekra.com/en/results-in-anniversary-year-2025/": "DEKRA: Ergebnis 2025",
    "geschaeftsbericht.tuvsud.com/2025/": "TUeV SUeD: Geschaeftsbericht 2025",
    "bcg.com/publications/2026/saas-pricing-must-change-agentic-ai": "BCG: SaaS-Pricing und agentische KI",
    "opensource.googleblog.com/2026/11/scaling-ai-agents-open-standards-mcp-aaif.html": "Google: offene Standards fuer Agenten (MCP)",
    "arxiv.org/html/2409.04109": "Si et al.: LLM-Ideen im Blind-Review",
    "arxiv.org/html/2510.04374": "OpenAI: GDPval",
    "iab-forum.de/ki-als-jobkiller-fuer-berufseinsteiger-entwarnung-mit-vorbehalt": "IAB-Forum: KI und Berufseinsteiger",
    "ctl.mit.edu/news/mit-center-transportation-and-logistics-launches-ai-labor-exposure-map-quantifying-14-trillion": "MIT: AI Labor Exposure Map",
    "iea.org/reports/energy-and-ai/executive-summary": "IEA: Energy and AI",
    "loadfactorenergy.com/insights/interconnection-wait-times-doubled": "Load Factor: Wartezeiten Netzanschluss",
    "emp.lbl.gov/publications/queued-2026-edition-characteristics": "LBNL: Queued Up 2026",
    "genome.gov/about-genomics/fact-sheets/DNA-Sequencing-Costs-Data": "NHGRI: DNA-Sequencing-Kosten",
    "en.sedaily.com/finance/2026/10/28/sk-hynix-posts-record-quarter-as-hbm-demand-doubles-supply": "Sedaily: SK hynix, HBM-Nachfrage",
    "pewresearch.org/data-labs/2026/08/20/how-much-of-the-internet-is-written-with-ai/": "Pew: Wie viel des Internets ist KI-geschrieben",
    "theverge.com/tech/917163/google-says-75-percent-of-all-its-new-code-is-ai-generated": "The Verge: Google, 75 Prozent KI-Code",
    "llmstiger.com/benchmarks/swe-verified": "LLMStiger: SWE-bench Verified",
    "theguardian": "",
    "mehr-b2b-neukunden.de/ratgeber/handelsregister-api": "Handelsregister: Abruf und API",
    "immittelstand.de": "immittelstand: Verbraucherschlichtung 2025",
    "openjur.org": "openJur: Urteilsdatenbank",
    "crn.com/news/ai": "CRN: Google lizenziert Character.AI",
    "london.edu": "London Business School: Winner-take-all",
    "graphite.io": "Graphite: Anteil KI-geschriebener Artikel",
    "globalwirtschaft.de": "globalwirtschaft: Maschinenbau in Zahlen",
    "ycombinator.com/rfs": "Y Combinator: Requests for Startups",
    "germany-facts.com": "Germany Facts: Subventionen aller Ebenen",
    "feuerwehrmagazin.de": "Feuerwehrmagazin: Rauchmelder-Studie",
    "vossius.eu": "Vossius: OLG Hamburg zu KI-Trainingsdaten",
    "datacenterdynamics.com": "DCD: Souveraene Cloud in Europa",
    "gartner.com/en/newsroom": "Gartner: Souveraene Cloud 2026",
    "noerr.com": "Noerr: Verschaerfung des StBerG",
    "haufe.de": "Haufe: 9. StBAendG",
    "kapellmann.de": "Kapellmann: Novelle des ABKG Berlin",
    "medizinrecht-blog.de": "Medizinrecht-Blog: iMVZ-Regulierung",
    "freie-berufe-niedersachsen.de": "Freie Berufe Niedersachsen: Fremdbesitz",
    "cors.dev": "cors.dev: Google-Trends-Zugang",
    "reddireach.com": "Reddit: API-Preise",
    "replyargus.com": "ReplyArgus: App-Store-RSS",
    "dataforseo.com": "DataForSEO: Google-Trends-Preise",
    "cooley.com": "Cooley: EU Data Act",
    "developers.google.com/google-ads": "Google Ads: Keyword-Planung",
    "developers.google.com/youtube": "YouTube: commentThreads",
    "developers.trustpilot.com": "Trustpilot: API",
    "verbraucherzentrale.de": "Verbraucherzentrale: Warnungen",
    "norden.social": "norden.social: Beitrag zu Open Data",
    "huggingface.co/posts": "Hugging Face: Modell- und Dataset-Zahlen",
    "iwd.de": "IWD: CSRD-Berichtspflicht",
    "bescheinigung-forschungszulage.de": "Bescheinigung Forschungszulage: Zahlen",
    "anwaltsblatt.anwaltverein.de": "Anwaltsblatt: RVG und KostBRAEG 2025",
    "tymula.com": "Cheung, Tymula, Wang: Diskontieren",
    "support.reddithelp.com": "Reddit: Changelog Oktober 2026",
    "exist.de/programm": "EXIST-Gruendungsstipendium",
    "iww.de": "IWW: GOAE-Reform",
    "insm.de": "INSM: Beschaeftigung in KI-Berufen",
    "linkedin.com": "LinkedIn: Papers with Code geht zu Hugging Face",
    "gharchive.org": "GH Archive: stuendliche GitHub-Events",
    "anwaltskanzlei-ki.de": "Anwaltskanzlei KI: OLG Hamburg zum TDM",
    "opendata.dwd.de": "DWD: Open Data",
    "commoncrawl.org": "Common Crawl: freie Webdaten",
    "sec.gov/Archives": "SEC: Eli Lilly Geschaeftsbericht 2025",
    "un.org": "Vereinte Nationen",
}


PARTS = {
    "A": "A Datenquellen",
    "B": "B Burggraeben",
    "C": "C Beduerfnisse",
    "D": "D Geo-Arbitrage",
    "E": "E Technik",
    "F": "F Pflichten",
    "FC": "FC Faktenchecks",
}


def local_map():
    """url -> sources/datei.md (erste Zeile 'Quelle: ...')."""
    m = {}
    if not os.path.isdir(SRC):
        return m
    for name in sorted(os.listdir(SRC)):
        if not name.endswith(".md"):
            continue
        path = os.path.join(SRC, name)
        try:
            with open(path, encoding="utf-8", errors="replace") as fh:
                first = fh.readline().strip()
        except OSError:
            continue
        if not first.lower().startswith("quelle:"):
            continue
        rest = first.split(":", 1)[1]
        for url in URL_RE.findall(rest):
            m.setdefault(url, "sources/" + name)
    return m


def clean_title(text):
    t = text.strip()
    t = re.sub(r"^[#>*\-\s]+", "", t)
    t = re.sub(r"^\[|\]\([^)]*\)$", "", t)
    t = t.replace("**", "").replace("„", "").replace("“", "")
    t = re.sub(r"https?://\S+", "", t)
    t = re.sub(r"\s*[—–]\s*", ", ", t)
    t = re.sub(r"\s+", " ", t).strip(" .:;,")
    return t


ACR = {"api": "API", "ki": "KI", "ai": "AI", "csrd": "CSRD", "eu": "EU", "de": "DE",
       "gmbh": "GmbH", "estg": "EStG", "stberg": "StBerG",
       "ai act": "AI Act", "rfs": "RFS", "mcp": "MCP", "bgh": "BGH", "olg": "OLG",
       "iw": "IW", "insm": "INSM", "bsi": "BSI", "bafin": "BaFin", "kba": "KBA",
       "zdh": "ZDH", "ifm": "IfM", "kfw": "KfW", "dub": "DUB", "iwd": "IWD", "iww": "IWW",
       "goae": "GOÄ", "imvz": "iMVZ", "mvz": "MVZ"}


def polish(t):
    """Titel lesbar machen: lange Klammern, Anfuehrungszeichen, Fuellwoerter weg."""
    t = re.sub(r"\s*\((?:[^()]{25,})\)\s*$", "", t)
    while t.count("(") > t.count(")") and "(" in t:
        t = t[:t.rfind("(")].rstrip(" ,;:")
    while t.count('"') % 2 == 1 and '"' in t:
        t = t[:t.rfind('"')].rstrip(" ,;:")
    t = re.sub(r"\s*\[(?:[^\]]{25,})\]\s*$", "", t)
    t = t.strip()
    t = re.sub(r"^[\"\u201e\u201c']|[\"\u201c\u201e']$", "", t)
    t = re.sub(r"\s+", " ", t).strip(" .,;:")
    # Akronyme in Segmentschreibweise gross schreiben
    for k, v in ACR.items():
        t = re.sub(r"(?<![A-Za-zÄÖÜäöüß.])" + re.escape(k) + r"(?![A-Za-zÄÖÜäöüß])", v, t)
    return t


def shorten(t, n=95):
    if len(t) <= n:
        return t
    cut = t[:n].rsplit(" ", 1)[0]
    return cut.rstrip(" ,;.:") + "..."


def source_title(path):
    """Ueberschrift oder erste brauchbare Zeile aus der lokalen Kopie."""
    try:
        with open(os.path.join(ROOT, path), encoding="utf-8", errors="replace") as fh:
            lines = [l.strip() for l in fh.readlines()[:14]]
    except OSError:
        return ""
    body = []
    for line in lines:
        if not line or line.lower().startswith("quelle:") or line.lower().startswith("abgerufen:"):
            continue
        if line.startswith("|") or line.startswith("```"):
            continue
        if line.startswith("#"):
            t = clean_title(line)
            if len(t) > 8:
                return shorten(t)
            continue
        body.append(line)
    for line in body:
        t = clean_title(line)
        if len(t) < 12 or t.lower().startswith("http"):
            continue
        # Bei Prosa: bis zum ersten echten Satzende kuerzen (nicht "10. Dezember").
        m = re.search(r"(?<![0-9])[.!?]\s", t)
        if m:
            t = t[:m.start() + 1]
        t = t.split(":")[0] if (": " in t and len(t.split(":")[0]) > 18) else t
        return shorten(t.rstrip(" .:;,"), 92)
    return ""


HOSTS = {
    "destatis.de": "Destatis", "bka.de": "BKA", "bsi.bund.de": "BSI", "kfw.de": "KfW",
    "ifm-bonn.org": "IfM Bonn", "dub.de": "DUB", "heise.de": "heise", "zeit.de": "Zeit",
    "iwkoeln.de": "IW Koeln", "iab-forum.de": "IAB-Forum", "eurostat.ec.europa.eu": "Eurostat",
    "ec.europa.eu": "EU-Kommission", "eur-lex.europa.eu": "EUR-Lex", "bundestag.de": "Bundestag",
    "dserver.bundestag.de": "Bundestagsdrucksache", "bundesfinanzministerium.de": "BMF",
    "bundesnetzagentur.de": "BNetzA", "bundesjustizamt.de": "Bundesamt fuer Justiz",
    "gesetze-im-internet.de": "Gesetze im Internet", "recht.bund.de": "BGBl",
    "curia.europa.eu": "EuGH", "bundesgerichtshof.de": "BGH", "justiz.hamburg.de": "OLG Hamburg",
    "techcrunch.com": "TechCrunch", "cnbc.com": "CNBC", "reuters.com": "Reuters",
    "forbes.com": "Forbes", "businesswire.com": "BusinessWire", "theverge.com": "The Verge",
    "stratechery.com": "Stratechery", "sequoiacap.com": "Sequoia", "a16z.com": "a16z",
    "nfx.com": "NFX", "leoniscap.com": "Leonis Capital", "iconiq.com": "ICONIQ",
    "stockanalysis.com": "Stockanalysis", "sacra.com": "Sacra", "gummysearch.com": "GummySearch",
    "epoch.ai": "Epoch AI", "metr.org": "METR", "anthropic.com": "Anthropic",
    "openai.com": "OpenAI", "deepmind.google": "Google DeepMind", "arxiv.org": "arXiv",
    "stlouisfed.org": "St. Louis Fed", "wzb.eu": "WZB", "bib.bund.de": "BiB",
    "who.int": "WHO", "bls.gov": "BLS", "visualcapitalist.com": "Visual Capitalist",
    "api.worldbank.org": "Weltbank", "iea.org": "IEA", "emp.lbl.gov": "LBNL",
    "genome.gov": "NHGRI", "pewresearch.org": "Pew Research", "ic3.gov": "FBI IC3",
    "bitkom.org": "Bitkom", "dekra.com": "DEKRA", "geschaeftsbericht.tuvsud.com": "TUeV SUeD",
    "sap.com": "SAP", "datev.de": "DATEV", "schufa.de": "Schufa", "bcg.com": "BCG",
    "generalcatalyst.com": "General Catalyst", "offeneregister.de": "OffeneRegister",
    "ted.europa.eu": "TED", "jobsuche.api.bund.dev": "BA-Jobsuche",
    "marktstammdatenregister.de": "Marktstammdatenregister",
    "foerderdatenbank.de": "Foerderdatenbank", "explodingtopics.com": "Exploding Topics",
    "sierra.ai": "Sierra", "naehr": "", "ycombinator.com": "Y Combinator",
    "questd.ai": "YC Requests for Startups", "sherwood": "", "handelsregister.de": "Handelsregister",
    "unternehmensregister.de": "Unternehmensregister", "insoconnect.insolvenz-portal.de": "InsOConnect",
}


def url_title(url):
    host = re.sub(r"^https?://(www\.)?", "", url).split("/")[0]
    label = HOSTS.get(host, host)
    seg = [s for s in url.split("/") if s][-1]
    seg = re.sub(r"\?.*$", "", seg)
    seg = re.sub(r"\.(html?|pdf|aspx?)$", "", seg)
    seg = re.sub(r"^www\.", "", seg, flags=re.I)
    seg = re.sub(r"^(?:\d+[-_])+", "", seg)
    seg = re.sub(r"[-_](?:\d{4,}|[0-9a-f]{8,})$", "", seg)
    seg = re.sub(r"[-_]+", " ", seg).strip()
    if seg and not seg.isdigit() and len(seg) > 3:
        seg = seg[0].upper() + seg[1:]
        return shorten(label + ": " + seg, 80)
    return label


def main():
    loc = local_map()
    entries = {}
    order = []
    for fname, teil in FILES:
        path = os.path.join(BASE, fname)
        if not os.path.isfile(path):
            continue
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        # Markdown-Linktexte sammeln: [Text](url)
        links = {}
        for m in re.finditer(r"\[([^\]]{3,120})\]\((https?://[^)\s]+)\)", text):
            links.setdefault(m.group(2), clean_title(m.group(1)))
        for url in URL_RE.findall(text):
            url = url.rstrip(".,;:")
            if url.endswith("...") or "…" in url:
                continue
            if url not in entries:
                entries[url] = {"teil": teil, "link": links.get(url, "")}
                order.append(url)
            else:
                # Faktencheck vor Dossier: FC gewinnt als Gruppe nicht,
                # erste Fundstelle bleibt, aber ein Linktext wird uebernommen.
                if not entries[url]["link"] and links.get(url):
                    entries[url]["link"] = links[url]

    out = []
    used = set()
    n = 0
    for url in order:
        info = entries[url]
        local = loc.get(url, "")
        title = ""
        for key, val in TITLES.items():
            if key and key in url:
                title = val
                break
        if not title and info["link"]:
            title = info["link"]
        if not title and local:
            title = source_title(local)
        if not title:
            title = url_title(url)
        if len(title) < 4:
            title = url_title(url)
        title = polish(title.replace(" - ", ", "))
        if len(title) < 4:
            title = url_title(url)
        n += 1
        base = "q" + str(n)
        used.add(base)
        out.append({
            "id": base,
            "teil": info["teil"],
            "title": shorten(title, 92),
            "url": url,
            "local": local,
        })
    with open(OUT, "w", encoding="utf-8") as fh:
        json.dump(out, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    withlocal = sum(1 for e in out if e["local"])
    by = {}
    for e in out:
        by[e["teil"]] = by.get(e["teil"], 0) + 1
    print("quellen.json:", len(out), "URLs,", withlocal, "mit lokaler Kopie")
    for k in sorted(by):
        print(" ", PARTS.get(k, k), by[k])


if __name__ == "__main__":
    main()
