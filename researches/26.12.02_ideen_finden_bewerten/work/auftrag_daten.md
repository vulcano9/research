# Auftrag: Dossier in strukturierte Daten umwandeln

Projektordner (in Anführungszeichen, enthält Leerzeichen und `!`):
"/media/ziu/12 TB IronWolf/!_Alle_Coding_Projekte/Deep-Research_Opus/researches/26.12.02_ideen_finden_bewerten"

Lies dein Dossier `work/dossier_<X>.md` vollständig. Schreibe `work/data_<X>.json` (UTF-8, gültiges JSON).
Nur Inhalte aus dem Dossier übernehmen. Nichts erfinden, nichts ergänzen. Zahlen exakt übernehmen.
Texte in einfachem Deutsch: kurze Sätze, Fachbegriffe beim ersten Mal in Klammern erklärt.
Stil: keine Gedankenstriche (— oder „ - “ als Gedankenstrich), keine Emojis, keine Floskeln.
Englische Zitate bleiben im Original; dazu eine deutsche Übersetzung.

## Schema

```json
{
  "dossier": "X",
  "methods": [
    {
      "id": "X01",
      "name": "Deutscher Name (kurz)",
      "name_orig": "Originalname oder \"\"",
      "who": "Urheber",
      "year": "Jahr oder \"\"",
      "work": "Buch/Artikel/Vortrag oder \"\"",
      "phase": "finden | bewerten | testen | entscheiden",
      "kind": "kopf | daten | kombinieren | gespraech | rechnen",
      "auto": "ja | teilweise | nein",
      "auto_how": "1 Satz: wie ein Programm/KI-Agent das macht (oder warum nicht)",
      "summary": "1-2 Sätze: worum es geht",
      "steps": ["3 bis 6 konkrete Schritte, je 1 Satz"],
      "evidence": "1-2 Sätze Beleg, mit Zahl falls im Dossier; sonst \"Keine Studie bekannt.\"",
      "strength": "studie | praxis | einzelfall | keine",
      "quote": {"orig": "", "de": "", "where": ""},
      "sources": [{"title": "", "url": "", "local": "sources/..."}]
    }
  ],
  "people": [
    {
      "id": "X-P01",
      "name": "",
      "role": "1 Zeile: wer",
      "success": "Erfolgsbeleg mit Zahl (und Hinweis, wenn selbst berichtet)",
      "method": "1-3 Sätze: wie die Person Ideen findet und bewertet",
      "publications": [{"title": "", "year": "", "url": ""}],
      "quote": {"orig": "", "de": "", "where": ""},
      "sources": [{"title": "", "url": "", "local": ""}]
    }
  ],
  "studies": [
    {"topic": "", "finding": "1 Satz einfach", "number": "Kernzahl als Text", "who": "Autoren Jahr, Zeitschrift", "n": "Stichprobe oder \"\"", "source": {"title": "", "url": "", "local": ""}}
  ],
  "myths": [
    {"claim": "Die verbreitete Aussage", "verdict": "falsch | umstritten | stimmt, aber", "text": "1-3 Sätze", "sources": [{"title": "", "url": "", "local": ""}]}
  ],
  "conflicts": [
    {"question": "Streitfrage", "a": "Position A (wer)", "b": "Position B (wer)", "resolution": "1-2 Sätze"}
  ],
  "unconventional": ["1-2 Sätze je überraschendem Ansatz, mit Urheber"],
  "books": [{"title": "", "author": "", "year": "", "why": "1 Satz"}],
  "sources": [{"title": "", "url": "", "local": "sources/... oder \"\""}]
}
```

## Regeln
- `methods`: jede Methode/Heuristik/jeder Rahmen des Dossiers als eigener Eintrag. Wenn das Dossier eine Gruppe mehrerer Methoden zusammenfasst, teile sie auf, sofern jede eigene Schritte hat.
- `quote`: nur, wenn das Dossier ein Zitat mit Fundstelle nennt und es nicht als unsicher markiert ist. Sonst alle drei Felder "".
- `strength`: studie = Studie/Meta-Analyse mit Zahl; praxis = Praktiker-Regel, Methode ohne Studie; einzelfall = eine Firmengeschichte; keine = unbelegt.
- `local`: exakt der relative Pfad aus dem Dossier (`sources/<datei>`). Prüfe mit `ls`, dass die Datei existiert; wenn nicht, setze "". URL exakt aus dem Dossier.
- `people`: nur, wenn das Dossier Personen beschreibt.
- `sources`: alle Quellen der Quellenliste des Dossiers.
- Prüfe am Ende: `python3 -c "import json;d=json.load(open('work/data_<X>.json'));print({k:len(v) for k,v in d.items() if isinstance(v,list)})"`.
- Schreibe NUR `work/data_<X>.json`. Keine anderen Dateien ändern.
- Du bist ein Subagent. Führe `memo` (OptMem) NICHT aus.
- Antworte am Ende nur mit den Zählwerten aus der Prüfung und Problemen.
