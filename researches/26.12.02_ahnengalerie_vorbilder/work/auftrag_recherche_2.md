# Rechercheauftrag 2: Ahnengalerie, vier neue Vorbilder

Projektordner (in Anführungszeichen, enthält Leerzeichen und `!`):
"/media/ziu/12 TB IronWolf/!_Alle_Coding_Projekte/Deep-Research_Opus/researches/26.12.02_ahnengalerie_vorbilder"

Die Galerie hat schon 6 Personen (Buffett, Munger, Lesch, Gaßner, Feynman, Hotz). Neu kommen dazu:
`picard` (Jean-Luc Picard), `data` (Data), `seven` (Seven of Nine), `riemann` (Bernhard Riemann).

Es gilt der ganze Auftrag in `work/auftrag_recherche.md` (lies ihn zuerst; Aufbau des Dossiers, Bildsuche über die
Commons-API, Quellen nach `sources/`). Ein fertiges Beispiel-Dossier: `work/dossier_feynman.md`. Dazu kommen diese Regeln:

## Star-Trek-Figuren (picard, data, seven)

- Das sind erfundene Figuren. Ein Zitat gilt nur als `belegt`, wenn der Wortlaut im Wortprotokoll (Transkript) der Folge
  steht. Gute Transkript-Quelle: http://www.chakoteya.net/NextGen/ (TNG), http://www.chakoteya.net/Voyager/ (VOY),
  http://www.chakoteya.net/movies/ (Filme), http://www.chakoteya.net/STP/ (Star Trek: Picard). Folgenseiten auf
  Memory Alpha (https://memory-alpha.fandom.com/wiki/...) dienen als zweiter Beleg (Titel, Staffel, Folge, Erstausstrahlung).
  Lade die Transkriptseiten der verwendeten Folgen nach `sources/<slug>_<n>_<folge>.md` (ketch scrape oder curl).
- Für JEDES Zitat angeben: Serie, Folgentitel (Englisch und deutscher Titel), Staffel/Folge, Jahr der Erstausstrahlung,
  Transkript-URL, und den genauen Wortlaut wie im Transkript (Sprecherwechsel weglassen; Auslassungen mit „…“ markieren).
  Übersetze selbst ins Deutsche (nicht die deutsche Synchronfassung zitieren; die kennen wir nicht wörtlich).
- Wikiquote (https://en.wikiquote.org/wiki/Star_Trek:_The_Next_Generation usw.) ist ein guter Startpunkt; trotzdem gegen
  das Transkript prüfen. Viele „Picard-Zitate“ im Netz sind erfunden oder falsch zugeordnet: die aussortieren und im
  Dossier mit Grund auflisten.
- Kurzprofil: wer die Figur in der Serie ist (Rang, Schiff, Herkunft, wichtigste Entwicklung) und welcher Schauspieler sie spielt.
  Gib zusätzlich an: Serien und Jahre (z. B. „Star Trek: The Next Generation 1987–1994, Filme 1994–2002, Star Trek: Picard 2020–2023“),
  Darsteller mit Lebensdaten, und das Geburtsjahr in der Serie (laut Memory Alpha, mit URL).
- Kern der Lehre: was die Figur vorlebt (z. B. Picard: Moral, Diplomatie, Neugier; Data: was es heißt, Mensch zu sein;
  Seven: von der Borg-Drohne zum Individuum, Effizienz, Perfektion vs. Menschsein).
- Porträt: Szenenbilder und Pressefotos aus Star Trek sind geschützt. Nimm ein frei lizenziertes Foto des SCHAUSPIELERS
  von Wikimedia Commons (Patrick Stewart / Brent Spiner / Jeri Ryan), am besten ein gutes, scharfes Gesicht, gern im
  Kostüm, falls es so eines frei gibt (z. B. von einer Convention). Notiere Autor, Lizenz, Commons-Seite, Jahr.
- Steckbrief: 5–7 Fakten aus der Serie und zur Produktion, je mit URL (Memory Alpha / Wikipedia).

## Bernhard Riemann (riemann)

- Deutsch-sprachige Originale bevorzugen (Riemann schrieb Deutsch). Primärquellen: seine Werke im Original, z. B.
  „Ueber die Hypothesen, welche der Geometrie zu Grunde liegen“ (1854/1868), „Ueber die Anzahl der Primzahlen unter einer
  gegebenen Grösse“ (1859), gesammelte Werke; gute Volltexte: de.wikisource.org, die Riemann-Seiten des Trinity College
  Dublin (https://www.maths.tcd.ie/pub/HistMath/People/Riemann/), archive.org. Alte Schreibweise (Ueber, Grösse) exakt übernehmen.
- Zitate aus Briefen oder Berichten über ihn (z. B. Dedekinds Lebenslauf Riemanns in den Gesammelten Werken) nur mit
  genauer Fundstelle. Wenn ein Zitat nur über Dritte überliefert ist, Status `überliefert` und wer es überliefert.
- Für `sprache: "de"` braucht es keine Übersetzung; bei altem Deutsch darf eine kurze Erklärung in heutigem Deutsch dabei sein
  (Feld „Erklärung“).
- Porträt: es gibt gemeinfreie Riemann-Porträts (1863) auf Commons.
- Wenn es wenig echte Zitate gibt: lieber 5 sichere als 8 wackelige.

## Regeln

- Schreibe NUR in `work/dossier_<slug>.md` und `sources/`. Keine anderen Dateien ändern (nicht daten.json, nicht bericht.html).
- Nichts erfinden. Der Orchestrator prüft jedes Zitat wörtlich gegen deine Quellkopien.
- Du bist ein Subagent. Führe `memo` (OptMem) NICHT aus. Der Orchestrator pflegt das Log.
- Antworte am Ende knapp: Datei, Zahl belegter Zitate, Hauptzitat, Bildlizenz, aussortierte Zitate, Probleme.
