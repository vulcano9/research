# Bauauftrag: Ahnengalerie (bericht.html)

Projektordner (Anführungszeichen nötig):
"/media/ziu/12 TB IronWolf/!_Alle_Coding_Projekte/Deep-Research_Opus/researches/26.12.02_ahnengalerie_vorbilder"

Du darfst ändern/anlegen: `bericht.html`, `work/baue.py`. Sonst nichts.
Eingaben: `work/daten.json` (vom Orchestrator geprüft, Wortlaut NICHT ändern), `sources/portrait_<slug>.jpg`.
Der Orchestrator pflegt Log, index.html und README. Du bist ein Subagent. Führe `memo` (OptMem) NICHT aus.

## Bauweise

- `work/baue.py` (Python 3, Pillow vorhanden, keine neuen Pakete) liest `daten.json`, verkleinert jedes Porträt auf
  max. 480 px Breite, JPEG-Qualität 80, schneidet auf Hochformat 4:5 (Gesicht oben mittig: Ausschnitt eher von oben,
  `crop_y` aus daten.json beachten, 0 = oben, 0.5 = Mitte), bettet es als base64 ein und schreibt `bericht.html`.
  Daten als `<script type="application/json" id="daten">` einbetten, Rendering per Vanilla-JS. Kein CDN, keine Webfonts
  von außen (Systemschriften: Georgia/"Times New Roman" für Zitate und Namensschilder, system-ui für Text).
- Aufruf: `python3 work/baue.py` aus dem Projektordner. Muss offline funktionieren (eine Datei).

## Aussehen: Ahnengalerie im Museum

- Seite wie eine dunkle Galeriewand (tiefes Dunkelgrün oder Bordeaux, z. B. #1d2621, dezente Stoff-/Tapetenstruktur
  nur per CSS-Gradient, sehr subtil). Oben: `← Zur Übersicht` (Link `../../index.html`), `<h1>Ahnengalerie</h1>`,
  eine Zeile `.sub`: "Menschen, zu denen ich aufschaue · Stand 02.12.2026".
- Porträts in einem Raster (3 Spalten Desktop, 2 Tablet, 1 Handy ≤ 520 px), jedes in einem **Goldrahmen**
  (CSS: mehrschichtige border/box-shadow mit Gold-Verlauf #b8913a/#e6c873/#7a5c1e, innerer Passepartout-Rand),
  sanftes Spotlight von oben (radialer Verlauf über dem Rahmen).
- Unter dem Rahmen ein **Messing-Namensschild**: Name, Lebensdaten (z. B. "1930 –" oder "1924 – 2023"),
  eine Zeile Rolle (z. B. "Investor"). Darunter das **Hauptzitat** kursiv in Georgia, deutsche Übersetzung
  (bei englischem Original: Original groß, Deutsch kleiner darunter; Sprachschalter siehe unten).
- Hover/Fokus: Rahmen hebt sich leicht, Spotlight heller. Porträt ist ein `<button>` mit `aria-label="Mehr über <Name>"`.

## Klick auf ein Porträt: Detailansicht

- `<dialog>` (showModal), Vollbild auf Handy, auf Desktop max. 860 px breit, scrollbar, Esc schließt,
  Klick auf Hintergrund schließt, Schließen-Knopf mit `aria-label="Schließen"`.
- Pfeiltasten ←/→ und zwei Knöpfe "Vorherige Person"/"Nächste Person" blättern durch die Galerie; auf Handy Wischen.
- URL-Hash `#buffett` usw. öffnet die Person direkt (teilbar); Schließen entfernt den Hash.
- Inhalt (Reihenfolge):
  1. Kopf: kleines Porträt im Rahmen links, rechts Name, Lebensdaten, Rolle, Kurzprofil.
  2. Hauptzitat groß.
  3. "Was ihn auszeichnet": die Prinzipien (`lehre`) als kompakte Liste (Titel fett + 1–2 Sätze).
  4. "Zitate": alle weiteren Zitate als Karten: Original (Georgia), Deutsch darunter, Quelle klein mit Link (↗, neues Tab),
     Themen als kleine Text-Chips (nur Wörter, keine Emojis). Knopf "Kopieren" je Zitat (navigator.clipboard, kurze Bestätigung "Kopiert").
  5. "Steckbrief": Fakten als Liste (Fakt + Quelle-Link).
  6. `<details>` "Quellen und Bildnachweis": Quellenliste und Bild (Autor, Lizenz mit Link, Commons-Seite).

## Interaktiv (unter der Galerie)

1. **"Frag die Galerie"**: Themenknöpfe (`.oc`-unabhängig, eigene Segment-Knöpfe) aus allen `themen` der Zitate
   (z. B. Geld, Lernen, Fehler, Mut, Denken, Ehrlichkeit, Arbeit, Neugier). Klick zeigt alle passenden Zitate aller
   Personen als Karten mit kleinem rundem Porträt + Name. Dazu Knopf "Zufälliges Zitat" (zeigt eines, erneut klicken
   = anderes, nie zweimal dasselbe hintereinander).
2. **"Zitat des Tages"** oben unter der `.sub`-Zeile: deterministisch aus dem Datum (Tag seit 1970 modulo Anzahl aller
   Zitate), mit Porträt-Miniatur und Name; Klick auf Name öffnet die Person.
3. **Sprachschalter** oben rechts: "Original + Deutsch" (Standard) / "Nur Deutsch". In `localStorage` merken.
   Bei deutschen Originalen (Lesch, Gaßner) gibt es keine Übersetzung, dann nur das Original zeigen.

## Regeln

- Einfaches Deutsch, sentence case, keine Gedankenstriche (—) im Fließtext, keine Emojis, keine Deko-Nummern,
  keine Badges, keine farbigen Randstreifen (unslop-ui). Zitat-Anführungszeichen: „…“ für Deutsch, “…” für Englisch.
- Lesbarkeit: Kontrast mind. 4.5:1, Text auf der dunklen Wand hell (#efe6d2 o. ä.), Zitatkarten im Dialog auf
  hellem Papierton (#f7f1e3, Text #2a2418) ist erlaubt und erwünscht (wie Museumstafeln).
- Bild-`alt`: "Porträt von <Name>".
- Fußzeile `.note`: "Zitate mit Quelle geprüft am 02.12.2026. Bilder von Wikimedia Commons, Lizenzen in der Detailansicht."
  plus Link `work/daten.json` ("Daten") – relativer Link.
- Keine Fremdbibliotheken. Kein `<img src="sources/…">` (sources/ wird nicht veröffentlicht).
- Keine JS-Fehler. Prüfen mit:
  `google-chrome --headless=new --disable-gpu --dump-dom "file://<pfad>/bericht.html" | head -c 2000`
  und Screenshots
  `google-chrome --headless=new --disable-gpu --hide-scrollbars --window-size=1000,1800 --screenshot=/tmp/opencode/ahnen_1000.png "file://<pfad>/bericht.html"`
  sowie `--window-size=380,1800` → `/tmp/opencode/ahnen_380.png`. Screenshots ansehen und Fehler beheben.
- Dialog-Test: `file://…/bericht.html#feynman` muss die Detailansicht direkt geöffnet zeigen (Screenshot `/tmp/opencode/ahnen_dialog.png`).

## daten.json (Form)

```json
{
  "stand": "02.12.2026",
  "personen": [
    {
      "slug": "buffett", "name": "Warren Buffett", "lebensdaten": "geb. 30.08.1930", "rolle": "Investor, Berkshire Hathaway",
      "sprache": "en", "crop_y": 0.2,
      "profil": "…",
      "hauptzitat": {"original": "…", "deutsch": "…", "quelle": "…", "url": "…"},
      "lehre": [{"titel": "…", "text": "…"}],
      "zitate": [{"original": "…", "deutsch": "…", "quelle": "…", "url": "…", "themen": ["Geld", "Denken"]}],
      "steckbrief": [{"fakt": "…", "url": "…"}],
      "bild": {"datei": "sources/portrait_buffett.jpg", "autor": "…", "lizenz": "CC BY-SA 3.0", "lizenz_url": "…", "seite": "…"},
      "quellen": [{"titel": "…", "url": "…"}]
    }
  ]
}
```
Bei `sprache: "de"` ist `deutsch` leer oder fehlt. Wenn `bild` fehlt (`null`): statt Foto ein gezeichnetes Monogramm
(Initialen in Georgia auf dunklem Leinen im selben Goldrahmen).
