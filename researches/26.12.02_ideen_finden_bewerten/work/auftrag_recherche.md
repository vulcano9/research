# Rechercheauftrag: Wie findet und bewertet man gute Ideen?

Projektordner (in Anführungszeichen, enthält Leerzeichen und `!`):
"/media/ziu/12 TB IronWolf/!_Alle_Coding_Projekte/Deep-Research_Opus/researches/26.12.02_ideen_finden_bewerten"

Datum: 02.12.2026. Endprodukt: ein interaktiver Bericht in einfachem Deutsch (baut der Orchestrator).
Du lieferst nur ein Dossier zu deinem Teilthema.

## Hintergrund zum Leser
Der Leser will mit einem Produkt 5.000 EUR im Monat verdienen. Er lässt Ideen täglich von einem
Programm sammeln ("scout": liest X/Twitter, Reddit, Hacker News, App-Bewertungen und mehr) und von
einem KI-Agenten ("Origami") umsetzen. Er mag schwer kopierbare Geschäfte (physische Welt,
Dienstleistungen mit eigenem Modell, schwer zu betreibende Open-Source-Werkzeuge als Dienst) und
"Ergebnis verkaufen statt Werkzeug". Darum ist bei jeder Methode wichtig: **Kann ein Programm oder
KI-Agent das automatisch machen?**

## Liefere `work/dossier_<X>.md` (X = dein Buchstabe) mit:

1. **Kurzfassung** (5–8 Sätze, einfaches Deutsch): die wichtigsten Einsichten deines Teilthemas.
2. **Methoden / Prinzipien** (so viele wie sinnvoll, mindestens 10): je
   - Name (Original + deutsch), Urheber, Jahr, Buch/Artikel
   - So geht es: 3–6 konkrete Schritte
   - Warum es funktioniert / Belege (Studie mit Zahl, wenn vorhanden; sonst "keine Studie bekannt")
   - Originalzitat (exakt, mit Fundstelle) + deutsche Übersetzung, wenn vorhanden und belegt
   - Automatisierbar? (ja/teilweise/nein + 1 Satz wie)
   - Quelle: URL + lokaler Pfad in `sources/`
3. **Personen** (wo dein Thema Personen hat): Wer, Erfolgsbeleg (Zahl mit Quelle), was sie zum
   Thema Ideen veröffentlicht haben (Bücher mit Jahr, Essays, Podcastfolgen mit Titel und URL).
4. **Unkonventionelles**: überraschende, wenig bekannte, auch verrückte Ansätze aus deinem Thema.
5. **Widersprüche und Kritik**: wo Experten sich widersprechen, was durch Studien widerlegt ist,
   welche beliebten Ratschläge Mythen sind.
6. **Leseliste**: die 5–10 besten Bücher/Artikel deines Themas, je 1 Satz warum.
7. **Quellenliste**: alle URLs, jeweils mit lokalem Pfad.

## Quellen speichern
- Lade die wichtigsten 8–15 Quellseiten herunter:
  `ketch scrape "<url>" --max-chars 15000 --trim > sources/<X>_<kurzname>.md`
  (oder über ketch MCP `tools.ketch.scrape`). PDFs mit `curl -sL -A "Mozilla/5.0" -o sources/<X>_<kurzname>.pdf <url>`.
- Suche mit `ketch search "<anfrage>" --limit 8` (oder MCP `tools.ketch.search`). Gerne auch
  englisch suchen. `--multi` für wichtige Fragen.
- Nenne neben jeder URL im Dossier den relativen Pfad, z. B. `sources/C_hamming_you_and_your_research.md`.

## Regeln
- Nichts erfinden. Jede Zahl, jedes Zitat, jede Studie mit Beleg-URL. Lieber weniger, aber sicher.
- Zitate exakt; prüfe bei berühmten Zitaten Quote Investigator / Wikiquote auf falsche Zuschreibung.
  Unsichere Zitate als "unsicher" markieren oder weglassen.
- Studien: Autoren, Jahr, Zeitschrift, Stichprobengröße, Hauptergebnis in Zahlen.
- Schreibe NUR in `work/dossier_<X>.md` und `sources/<X>_*`. Keine anderen Dateien ändern.
- Der Orchestrator baut den Bericht und pflegt das Log; du lieferst nur das Dossier.
- Du bist ein Subagent. Führe `memo` (OptMem) NICHT aus.
- Antworte am Ende knapp: Dateiname, Zahl der Methoden, Zahl der gespeicherten Quellen, Probleme.
