# Rechercheauftrag: Ahnengalerie (Vorbilder des Nutzers)

Projektordner (in Anführungszeichen, enthält Leerzeichen und `!`):
"/media/ziu/12 TB IronWolf/!_Alle_Coding_Projekte/Deep-Research_Opus/researches/26.12.02_ahnengalerie_vorbilder"

Ziel: Eine "virtuelle Ahnengalerie" – Porträts von Menschen, zu denen der Nutzer aufschaut.
Pro Person: ein Porträtbild, ein Hauptzitat, das sie oder ihre Lehre auszeichnet, und beim Klick
weitere Zitate und Informationen. Sprache des Endprodukts: einfaches Deutsch. Zitate im Original
(Englisch oder Deutsch) UND eine deutsche Übersetzung, wenn das Original Englisch ist.

## Pro Person liefern (Datei `work/dossier_<slug>.md`)

1. **Kurzprofil** (3–5 Sätze, einfaches Deutsch): Wer, Lebensdaten (Geburt, ggf. Tod mit Datum), Beruf, wofür bekannt.
2. **Steckbrief**: 5–7 Fakten (Zahl/Datum + Beleg-URL).
3. **Kern der Lehre**: 3–5 Prinzipien, je 1 Satz Titel + 1–2 Sätze Erklärung in einfachem Deutsch.
4. **Hauptzitat**: das Zitat, das die Person/Lehre am besten zusammenfasst – kurz (max. ~25 Wörter).
5. **Weitere Zitate**: 7–10 Zitate. Für JEDES Zitat:
   - Wortlaut im Original (exakt), deutsche Übersetzung,
   - genaue Herkunft (Buch + Kapitel/Jahr, Aktionärsbrief + Jahr, Rede + Datum, Video + Titel, Interview + Medium),
   - Beleg-URL (Primärquelle bevorzugt: berkshirehathaway.com Briefe, Caltech/Feynman Lectures, YouTube-Video mit Titel, Wikiquote MIT Quellenangabe),
   - Status: `belegt` (Primärquelle gefunden) / `wikiquote-belegt` (Wikiquote nennt Quelle) / `unsicher`.
   - KEINE falsch zugeschriebenen Zitate. Prüfe Wikiquote-Abschnitte "Misattributed"/"Disputed" und Quote Investigator. Unbelegte Zitate weglassen.
6. **Porträtbild**: ein frei lizenziertes Foto von Wikimedia Commons (CC-BY, CC-BY-SA, CC0, Public Domain).
   - Suche über die Commons-API, z. B.
     `curl -s "https://commons.wikimedia.org/w/api.php?action=query&list=search&srnamespace=6&srsearch=<Name>&format=json"`
     und Lizenz/Autor über
     `curl -s "https://commons.wikimedia.org/w/api.php?action=query&titles=File:<Datei>&prop=imageinfo&iiprop=url|extmetadata&iiurlwidth=800&format=json"`.
   - Wähle ein gutes Porträt (Gesicht gut sichtbar, möglichst Hochformat, gute Qualität).
   - Lade die Version mit 800 px Breite (thumburl) nach `sources/portrait_<slug>.jpg` (curl mit `-A "Mozilla/5.0 Ahnengalerie-Recherche"`, User-Agent ist bei Wikimedia Pflicht).
   - Notiere: Commons-Dateiseite-URL, Autor, Lizenz (Kurzname + Lizenz-URL), Jahr der Aufnahme.
   - Falls es KEIN freies Bild gibt: sag das klar (dann wird ein gezeichnetes Monogramm verwendet). Keine Bilder von Nachrichtenseiten/Google.
7. **Quellenliste**: alle URLs; lade die wichtigsten 3–5 Quellseiten mit `ketch scrape <url> --max-chars 8000 --trim > sources/<slug>_<n>.md` (oder via ketch MCP) herunter und nenne den relativen Pfad neben der URL.

## Werkzeuge
- ketch (MCP `tools.ketch.search`/`scrape` oder CLI `ketch search "..." --limit 5`, `ketch scrape <url> --max-chars 8000 --trim`).
- curl für Wikimedia.

## Regeln
- Nichts erfinden. Jede Zahl, jedes Zitat mit Beleg. Lieber 6 sichere Zitate als 10 wackelige.
- Schreibe NUR in `work/dossier_<slug>.md` und `sources/`. Keine anderen Dateien im Projekt ändern.
- Der Orchestrator pflegt das Log und baut die Seite; du lieferst nur die Dossiers.
- Du bist ein Subagent. Führe `memo` (OptMem) NICHT aus.
- Antworte am Ende knapp: welche Dateien, wie viele belegte Zitate pro Person, Bildlizenz, Probleme.
