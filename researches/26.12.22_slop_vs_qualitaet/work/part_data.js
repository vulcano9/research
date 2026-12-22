/* Daten des Text-Prüfers. Quellen: work/A (§5), work/B (FUER_BROWSER_WERKZEUG), work/C (PRUEFFRAGEN) */
var HL_GROUPS = [
  /* lang: en/de; kind: w = Wortliste, p = Phrasen, r = Regex; str = Stärke; cls = Farbklasse A/B/C */
  {lang:'en',kind:'w',cls:'B',str:'B',why:'KI-Vokabular laut Wikipedia "Signs of AI writing"',
   items:["additionally","align with","boasts","bolstered","crucial","deep dive","delve","delves","delving","emphasizing","enduring","enhance","fostering","garner","highlight","interplay","intricate","intricacies","landscape","meticulous","meticulously","pivotal","robust","showcase","showcasing","tapestry","testament","underscore","underscores","valuable","vibrant"]},
  {lang:'en',kind:'w',cls:'C',str:'C, auf der Wikipedia-Seite selbst als unsichere Quelle markiert',why:'Wort der "GPT-6-Epoche" laut Wikipedia',
   items:["challenge","clearer","dependable","echoed","foster","leverage","matters","multifaceted","practical","prioritize","quietly","steady","universally"]},
  {lang:'en',kind:'p',cls:'B',str:'B',why:'Aufgeblasene Bedeutung und Vermächtnis (Wikipedia)',
   items:["stands as","serves as","is a testament","is a reminder","a pivotal moment","a crucial role","a vital role","a significant role","underscores its importance","highlights its importance","reflects broader","setting the stage for","marks a shift","key turning point","evolving landscape","focal point","indelible mark","deeply rooted","enduring legacy","lasting impact","has shaped discussions about","has shaped conversations about"]},
  {lang:'en',kind:'p',cls:'B',str:'B',why:'Werbesprache (Wikipedia; 2023 bis 2025, danach seltener)',
   items:["boasts a","nestled","in the heart of","rich tapestry","groundbreaking","renowned","diverse array","commitment to","natural beauty","exemplifies","profound"]},
  {lang:'en',kind:'p',cls:'B',str:'B',why:'Oberflächliche Analyse (Wikipedia)',
   items:["valuable insights","contributing to the","resonate with","fostering a","cultivating","encompassing","ensuring that"]},
  {lang:'en',kind:'p',cls:'B',str:'B',why:'Vage Zuschreibung (Wikipedia)',
   items:["industry reports","observers have cited","experts argue","some critics argue","several sources"]},
  {lang:'en',kind:'p',cls:'B',str:'B',why:'Schlussteil im Stil "Herausforderungen und Zukunft" (Wikipedia)',
   items:["despite its","faces several challenges","despite these challenges","challenges and legacy","future outlook","future prospects"]},
  {lang:'en',kind:'p',cls:'B',str:'B',why:'Zusammenfassungs-Schluss (Wikipedia, eher ältere Modelle)',
   items:["in summary","in conclusion","overall,"]},
  {lang:'en',kind:'p',cls:'A',str:'A, sicherstes Zeichen laut Wikipedia',why:'Chatbot-Rest',
   items:["i hope this helps","of course!","certainly!","you're absolutely right","would you like","is there anything else","let me know","here is a","as of my last knowledge update","up to my last training update","based on available information","in the provided sources","while specific details are limited","not widely available","as an ai language model","contentReference[oaicite","utm_source=chatgpt.com"]},
  {lang:'en',kind:'w',cls:'A',str:'A, gemessen (Kobak, Science Advances 2025)',why:'Wort, das in Fachtexten seit 2023 stark überrepräsentiert ist',
   items:["delves","underscores","showcasing","delved"]},
  {lang:'en',kind:'p',cls:'A',str:'A, nur für Fiktion sinnvoll (Antislop, Paech et al.)',why:'Typisches Wort oder Muster in KI-Fiktion',
   items:["flickered","flicker","flickering","leaned","muttered","gaze","grinned","containment","gestured","addendum","murmured","nodded","glint","hesitated","whispered","blinked","hummed","faintly","unreadable","unsettlingly","shimmered","stammered","elara","kael","voice barely above a whisper","said voice low","air thick with the scent","took a deep breath","smile playing on her lips","heart hammered against her ribs","a profound sense","voice trembling slightly"]},
  {lang:'en',kind:'r',cls:'B',str:'B',why:'Negativer Parallelismus ("not only ... but", "it\'s not X, it\'s Y"; Wikipedia, Antislop)',
   items:["\\bnot only\\b.{1,80}\\bbut (also)?\\b","\\bit('s| is) not (just|merely|only) .{1,60}(,|;|\u2014) ?(it('s| is)|but)\\b","\\bno [a-z]+, no [a-z]+, (just|only)\\b"]},

  {lang:'de',kind:'r',cls:'A',str:'A (Hastewire: 28 bis 68 % der KI-Artikel gegen 7 bis 21 % der Menschenseiten, 7 Sprachen)',why:'"nicht nur ... sondern auch"',
   items:["\\bnicht nur\\b.{1,100}\\bsondern auch\\b"]},
  {lang:'de',kind:'r',cls:'A',str:'A (korrektur.de: 8,8 auf 16,1 je 1000 Sätze in Fachartikeln)',why:'"ist nicht X, sondern Y"',
   items:["\\b(ist|sind|war|waren|geht) (es )?(nicht|kein|keine)\\b.{1,80}[,;\u2013\u2014-] ?(sondern|vielmehr)\\b"]},
  {lang:'de',kind:'r',cls:'B',str:'A, aber schwach und sehr unspezifisch (korrektur.de); zählt nur als Dichte',why:'Dreierliste "X, Y und Z"',
   items:["\\b[\\wäöüÄÖÜß-]+, [\\wäöüÄÖÜß-]+ und [\\wäöüÄÖÜß-]+\\b"]},
  {lang:'de',kind:'p',cls:'A',str:'A (korrektur.de: 2,3 auf 3,4 je 1000 Sätze)',why:'Schlussformel',
   items:["zusammenfassend lässt sich sagen","zusammenfassend","insgesamt zeigt sich","abschließend","fazit:"]},
  {lang:'de',kind:'w',cls:'B',str:'A, schwach (korrektur.de; der Anstieg begann teils vor ChatGPT)',why:'Stilwort in Pressemitteilungen und Abstracts',
   items:["entscheidend","insbesondere","gezielte","zentrale","zentralen","herausforderungen","betont","betonen","methodische","strukturierte"]},
  {lang:'de',kind:'p',cls:'C',str:'C (Ratgeber-Beobachtung, nicht gemessen)',why:'Typischer Einstieg',
   items:["in der heutigen schnelllebigen welt","in der heutigen zeit","in einer zunehmend digitalisierten welt","es ist wichtig zu beachten, dass","es gilt zu beachten","es liegt auf der hand","werfen wir nun einen genaueren blick","tauchen wir (gemeinsam )?ein","eintauchen in","in diesem artikel beleuchten wir","stell dir vor"],rx:true},
  {lang:'de',kind:'p',cls:'C',str:'C (Ratgeber-Beobachtung, nicht gemessen)',why:'Typischer Übergang',
   items:["darüber hinaus","des weiteren","zudem","nicht zu vergessen","es versteht sich von selbst","abschließend sei angemerkt"]},
  {lang:'de',kind:'p',cls:'C',str:'C (Ratgeber-Beobachtung, nicht gemessen)',why:'Modewort',stem:true,
   items:["nahtlos","ganzheitlich","facettenreich","vielschichtig","tiefgreifend","wegweisend","bahnbrechend","transformativ","skalierbar","zukunftssicher","maßgeschneidert","gamechanger","synergie","akribisch","vielfältige möglichkeiten","integraler bestandteil","digitale landschaft","volles potenzial","schlüssel zum erfolg","auf das nächste level"]},
  {lang:'de',kind:'w',cls:'C',str:'C (Ratgeber-Beobachtung, nicht gemessen)',why:'Typisches Verb',
   items:["unterstreichen","verdeutlichen","hervorheben","erschließen","beleuchten","darstellen","aufzeigen"]},
  {lang:'de',kind:'r',cls:'C',str:'C (Ratgeber-Beobachtung, nicht gemessen)',why:'Typisches Satzmuster',
   items:["\\bdas ergebnis\\?","\\bund genau hier liegt\\b","\\beines ist sicher\\b","\\bes bleibt abzuwarten\\b","\\bletztendlich liegt es an\\b","\\bschnell\\. einfach\\. \\w+\\."]},
  {lang:'de',kind:'p',cls:'A',str:'C laut Quelle, aber ein sicheres Zeichen, wenn es im Text steht',why:'Chatbot-Rest',
   items:["gute frage!","ich hoffe, diese informationen helfen","möchtest du, dass ich","hier ist eine überarbeitete version","als ki-sprachmodell","du hast völlig recht","gerne! hier"]},
  {lang:'de',kind:'p',cls:'C',str:'C, modellabhängig und widersprüchlich (in deutschen Abstracts kein Anstieg gemessen)',why:'Gedankenstrich',
   items:["\u2014"],raw:true}
];

var STOP_DE = ['der','die','das','und','ist','nicht','ein','eine','zu','den','mit','von','auf','für','sich','auch','als','dem','im','es','wird','dass','aber','wie','oder','nur','bei','aus','wir','ich','du'];
var STOP_EN = ['the','be','to','of','and','that','have','with','is','in','it','for','as','on','are','this','not','or','but','by','at'];

var CHECK_GROUPS = [
 {name:'Absender und Quelle',ids:[1,2,3,4,13,14,15]},
 {name:'Überraschung',ids:[5,11,12]},
 {name:'Verdichtung',ids:[6,9,10]},
 {name:'Vorhersage',ids:[7,8]}
];
var PRUEFFRAGEN = [
 {n:1,w:3,inv:false,q:'Kenne ich den Absender, oder konnte ich in unter 60 Sekunden klären, wer das ist und was er davon hat?',src:'SIFT, Schritt "Investigate the source" (Caulfield)'},
 {n:2,w:3,inv:false,q:'Bestätigen unabhängige Seiten (nicht nur Links auf der Seite selbst) die Kernbehauptung oder den Absender?',src:'Lateral Reading (Wineburg, McGrew), SIFT "Find better coverage"'},
 {n:3,w:3,inv:false,q:'Lassen sich Zitate, Zahlen und Bilder bis zur Originalquelle zurückverfolgen, und stimmen sie dort?',src:'SIFT, Schritt "Trace"'},
 {n:4,w:2,inv:true,q:'Hat der Absender keinerlei Nachteil, wenn der Text falsch ist (anonym, ohne Namen, ohne Haftung, ohne Ruf)?',src:'Frankfurt (Wahrheit egal), Taleb "Skin in the Game"'},
 {n:5,w:2,inv:false,q:'Enthält der Text mindestens eine Aussage, die ich nicht schon erwartet habe?',src:'Graham "surprising", Bhogal nach Shannon'},
 {n:6,w:2,inv:false,q:'Erklärt der Text viel mit wenigen klaren Grundgedanken, ohne den Kern zu verfälschen?',src:'Bhogal, Teil II (Verdichtung)'},
 {n:7,w:3,inv:false,q:'Schließt der Text etwas aus? Nennt er Zahlen, Fristen oder Bedingungen, unter denen er falsch wäre?',src:'Popper, Tetlock, Bhogal "Postdiktion"'},
 {n:8,w:3,inv:true,q:'Passt jede mögliche Zukunft oder jeder mögliche Befund zum Text (vage, biegsam, hinterher passend gedeutet)?',src:'Bhogal "Postdiktion", Popper'},
 {n:9,w:3,inv:true,q:'Klingen Sätze tief, aber ich kann nicht sagen, was sie konkret behaupten (Buzzword-Ketten, "Resonanz", "Feld", "Transformation")?',src:'Pennycook "pseudo-profound bullshit", Orwell'},
 {n:10,w:2,inv:false,q:'Enthält der Text konkrete, prüfbare Angaben (Namen, Daten, Zahlen, Orte), und halten Stichproben davon stand?',src:'Orwell (Präzision), Pennycook (Vagheit), SIFT "Trace"'},
 {n:11,w:2,inv:true,q:'Besteht der Text aus Floskeln, toten Metaphern, aufgeblasenen Wörtern und Phrasen, die man schon oft gelesen hat?',src:'Orwell "Politics and the English Language", Bhogal "gleichklingende Information"'},
 {n:12,w:2,inv:false,q:'Stellt der Autor die stärkste Gegenposition fair dar, statt einen Strohmann zu bauen?',src:'Steelmanning, Munger (bei Bhogal, "10 Ways")'},
 {n:13,w:2,inv:false,q:'Ist der Autor oder die Quelle in einem Gebiet, das ich selbst gut kenne, verlässlich?',src:'Gell-Mann-Amnesie (Crichton)'},
 {n:14,w:1,inv:false,q:'Hat der Gedanke oder die Quelle Zeit überstanden, oder hat sich eine frühere Prognose des Autors bewahrheitet?',src:'Lindy-Effekt (Taleb), Tetlock, Bhogal; Gewicht in der Quelle 1 bis 2, hier 1'},
 {n:15,w:1,inv:true,q:'Ist der Text auffällig empörend, schnell und neu, ohne dass die Quelle bekannt ist (genau das, was Feeds bevorzugen)?',src:'Bhogal "Survivorship", "Wittgenstein\'s Ruler", "Never-Ending Now"'}
];

/* Gopher, Tabelle A1 */
var GOPHER_TOP = {2:0.20,3:0.18,4:0.16};
var GOPHER_DUP = {5:0.15,6:0.14,7:0.13,8:0.12,9:0.11,10:0.10};

var DEMOS = {
 slop:{label:'Typischer KI-Slop (Deutsch, von uns geschrieben)',text:
'In der heutigen schnelllebigen Welt ist es wichtig zu beachten, dass erfolgreiche Teams nicht nur effizient arbeiten, sondern auch nahtlos zusammenarbeiten. Ein ganzheitlicher Ansatz unterstreicht die zentrale Rolle von Kommunikation, Vertrauen und Transparenz. Darüber hinaus verdeutlichen vielschichtige Herausforderungen, dass es keine einfachen Antworten gibt. Eines ist sicher: Wer das volle Potenzial seines Teams erschließen will, muss tiefgreifende Veränderungen wagen. Zudem spielt die digitale Landschaft eine entscheidende Rolle, denn sie eröffnet vielfältige Möglichkeiten für Wachstum, Innovation und Zusammenarbeit. Zusammenfassend lässt sich sagen, dass der Schlüssel zum Erfolg in einer klaren Vision liegt. Es bleibt abzuwarten, wie sich diese Entwicklung in Zukunft entfalten wird.'},
 gut:{label:'Konkreter Text (Deutsch, Zahlen aus dieser Recherche)',text:
'Liang und Kollegen von der Stanford University ließen 2023 sieben Detektoren auf 91 TOEFL-Aufsätze los. Die Texte stammten von Menschen. Im Schnitt markierten die Detektoren trotzdem 61,22 Prozent davon als KI. Bei 18 der 91 Aufsätze sagten sogar alle sieben Detektoren "KI". Bei Aufsätzen von US-Achtklässlern passierte das kaum. OpenAI nahm seinen eigenen Detektor am 20. Juli 2023 vom Netz. Er hatte nur 26 Prozent der KI-Texte erkannt und 9 Prozent der Menschentexte falsch markiert. Die Autoren erklären den Fehler so: Nicht-Muttersprachler nutzen weniger verschiedene Wörter, und ihre Texte wirken für die Software dadurch vorhersagbar.'},
 bhogal:{label:'Zitat von Gurwinder Bhogal (deutsche Übersetzung, Teil I)',text:
'Wenn Information Überraschung ist und Chatbots den Text der Welt insgesamt weniger überraschend machen, dann verdünnen Chatbots die Information. Für uns einzeln mögen sie informativ sein, aber insgesamt vermitteln sie die Kultur zur Mittelmäßigkeit und machen unser kollektives Gedächtnis zum statistischen Durchschnitt seiner selbst. Sie schaffen eine Zukunft, in der sogar die Geschichten, die wir über uns selbst erzählen, von ihrer geheimen Arithmetik diktiert werden, eine Zukunft, in der die Geschichte von den Vektoren geschrieben wird. Wie in der Bibliothek von Babel verliert unsere Welt ihren Sinn in einem Schneesturm aus Text, aber auf entgegengesetzte Weise.'}
};
