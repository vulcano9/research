/* Text-Prüfer: alles läuft lokal im Browser */
function esc(s){return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;').replace(/"/g,'&quot;');}
function reEsc(s){return s.replace(/[.*+?^${}()|[\]\\]/g,'\\$&');}
function fmt(x,d){return (Math.round(x*Math.pow(10,d))/Math.pow(10,d)).toLocaleString('de-DE',{minimumFractionDigits:d,maximumFractionDigits:d});}

function detectLang(text){
  var w=(text.toLowerCase().match(/[a-zäöüß]+/g)||[]);
  if(!w.length) return 'de';
  var de=0,en=0,sd={},se={};
  STOP_DE.forEach(function(s){sd[s]=1;}); STOP_EN.forEach(function(s){se[s]=1;});
  w.forEach(function(x){if(sd[x])de++; if(se[x])en++;});
  return de>=en?'de':'en';
}

function buildHL(lang){
  var out=[];
  HL_GROUPS.forEach(function(g,gi){
    if(g.lang!==lang) return;
    g.items.forEach(function(it){
      var src;
      if(g.kind==='r'||g.rx) src=it;
      else if(g.raw) src=reEsc(it);
      else if(g.kind==='w'||g.stem) src='\\b'+reEsc(it)+(g.stem?'\\w*':'')+'\\b';
      else src=(/^\w/.test(it)?'\\b':'')+reEsc(it)+(/\w$/.test(it)?'\\b':'');
      out.push({src:src,g:gi});
    });
  });
  return out;
}

function findHits(text,lang){
  var hits=[];
  buildHL(lang).forEach(function(h){
    var re;
    try{re=new RegExp(h.src,'gi');}catch(e){return;}
    var m;
    while((m=re.exec(text))){
      if(m[0].length===0){re.lastIndex++;continue;}
      hits.push({s:m.index,e:m.index+m[0].length,g:h.g,t:m[0]});
    }
  });
  hits.sort(function(a,b){return a.s-b.s||(b.e-b.s)-(a.e-a.s);});
  var res=[],last=-1;
  hits.forEach(function(h){if(h.s>=last){res.push(h);last=h.e;}});
  return res;
}

function renderHL(text,hits){
  var html='',pos=0;
  hits.forEach(function(h){
    var g=HL_GROUPS[h.g];
    html+=esc(text.slice(pos,h.s));
    html+='<mark class="'+g.cls+'" data-why="'+esc(g.why+'. Belegstärke: '+g.str+'.')+'" title="'+esc(g.why+'. Belegstärke: '+g.str+'.')+'">'+esc(text.slice(h.s,h.e))+'</mark>';
    pos=h.e;
  });
  html+=esc(text.slice(pos));
  return html;
}

function words(text){return (text.match(/[\p{L}\p{N}][\p{L}\p{N}'’-]*/gu)||[]);}
function sentences(text){
  return text.split(/(?<=[.!?…])\s+(?=[\p{Lu}"„»(\d])/u).map(function(s){return s.trim();}).filter(function(s){return s.length>0;});
}

function mtld(tokens,th){
  th=th||0.72;
  function one(t){
    var f=0,types={},cnt=0,n=0;
    for(var i=0;i<t.length;i++){
      n++; if(!types[t[i]]){types[t[i]]=1;cnt++;}
      if(cnt/n<=th){f++;types={};cnt=0;n=0;}
    }
    if(n>0) f+=(1-cnt/n)/(1-th);
    return f>0?t.length/f:NaN;
  }
  var a=one(tokens),b=one(tokens.slice().reverse());
  return (a+b)/2;
}

function ngramStats(ws){
  var low=ws.map(function(w){return w.toLowerCase();});
  var total=0;low.forEach(function(w){total+=w.length;});
  var res={top:{},dup:{},total:total};
  for(var n=2;n<=10;n++){
    if(low.length<n){continue;}
    var cnt={};
    for(var i=0;i<=low.length-n;i++){var k=low.slice(i,i+n).join(' ');cnt[k]=(cnt[k]||0)+1;}
    if(n<=4){
      var best=0,bk='';
      for(var k2 in cnt){if(cnt[k2]>best){best=cnt[k2];bk=k2;}}
      var chars=bk.replace(/ /g,'').length*best;
      res.top[n]={frac:total?chars/total:0,key:bk,count:best};
    } else {
      var cov=new Uint8Array(low.length);
      for(var i2=0;i2<=low.length-n;i2++){
        if(cnt[low.slice(i2,i2+n).join(' ')]>1){for(var j=i2;j<i2+n;j++)cov[j]=1;}
      }
      var c=0;low.forEach(function(w,ix){if(cov[ix])c+=w.length;});
      res.dup[n]=total?c/total:0;
    }
  }
  return res;
}

function syllDE(w){var m=w.toLowerCase().match(/[aeiouyäöü]+/g);return Math.max(1,m?m.length:0);}
function syllEN(w){
  w=w.toLowerCase().replace(/[^a-z]/g,'');
  if(!w) return 1;
  if(w.length<=3) return 1;
  w=w.replace(/(?:[^laeiouy]es|ed|[^laeiouy]e)$/,'').replace(/^y/,'');
  var m=w.match(/[aeiouy]{1,2}/g);
  return Math.max(1,m?m.length:1);
}

function concreteShare(text,ws,lang){
  var nums=(text.match(/\d+[\d.,]*/g)||[]).length;
  var years=(text.match(/\b(1[5-9]\d\d|20\d\d)\b/g)||[]).length;
  var urls=(text.match(/https?:\/\/\S+|www\.\S+/g)||[]).length;
  var caps=0;
  if(lang==='en'){
    sentences(text).forEach(function(s){
      var t=s.split(/\s+/).slice(1);
      t.forEach(function(w){if(/^[A-Z][a-z]+/.test(w.replace(/^["'(]/,'')))caps++;});
    });
  }
  return {nums:nums,years:years,urls:urls,caps:caps,total:ws.length};
}

function gzipRatio(text){
  if(typeof CompressionStream==='undefined') return Promise.resolve(null);
  try{
    var raw=new TextEncoder().encode(text);
    var cs=new Blob([raw]).stream().pipeThrough(new CompressionStream('gzip'));
    return new Response(cs).arrayBuffer().then(function(b){return raw.length/b.byteLength;}).catch(function(){return null;});
  }catch(e){return Promise.resolve(null);}
}

function analyze(text){
  var lang=detectLang(text);
  var ws=words(text);
  var n=ws.length;
  var res={lang:lang,n:n};
  var hits=findHits(text,lang);
  res.hits=hits;
  var byCls={A:0,B:0,C:0};hits.forEach(function(h){byCls[HL_GROUPS[h.g].cls]++;});
  res.byCls=byCls;
  res.hitsPer1000=n?hits.length/n*1000:0;
  var low=ws.map(function(w){return w.toLowerCase();});
  res.mtld=n>=10?mtld(low,0.72):NaN;
  var sents=sentences(text);
  var lens=sents.map(function(s){return words(s).length;}).filter(function(x){return x>0;});
  res.sentN=lens.length;
  if(lens.length){
    var mean=lens.reduce(function(a,b){return a+b;},0)/lens.length;
    var varr=lens.reduce(function(a,b){return a+(b-mean)*(b-mean);},0)/lens.length;
    res.asl=mean;res.sd=Math.sqrt(varr);res.cv=mean?res.sd/mean:0;
  }
  var chars=0;ws.forEach(function(w){chars+=w.length;});
  res.meanWL=n?chars/n:0;
  if(n&&lens.length){
    var syl=0;ws.forEach(function(w){syl+=(lang==='de'?syllDE(w):syllEN(w));});
    res.asw=syl/n;
    res.flesch=lang==='de'?180-res.asl-58.5*res.asw:206.835-1.015*res.asl-84.6*res.asw;
  }
  res.ng=ngramStats(ws);
  res.conc=concreteShare(text,ws,lang);
  var stop=0;
  if(lang==='en'){var set={the:1,be:1,to:1,of:1,and:1,that:1,have:1,with:1};var seen={};low.forEach(function(w){if(set[w])seen[w]=1;});stop=Object.keys(seen).length;}
  res.stopEn=stop;
  return res;
}

function metricHTML(name,value,note,status){
  var chip='';
  if(status==='ok') chip='<span class="chip">im Rahmen</span>';
  else if(status==='out') chip='<span class="chip out">außerhalb der Quellgrenze</span>';
  else chip='<span class="chip none">keine belegte Schwelle</span>';
  return '<div class="metric"><div class="mh"><span>'+name+'</span><span class="mv">'+value+'</span></div><div>'+chip+'</div><p>'+note+'</p></div>';
}

function renderMetrics(r,gz){
  var h='';
  var shortNote=r.n<50?' Der Text ist kürzer als 50 Wörter. Bei so wenig Text sind alle Zahlen unsicher.':'';
  h+=metricHTML('Wortzahl',String(r.n),'Gopher (DeepMind 2021) sortiert Texte unter 50 und über 100.000 Wörtern aus. Das ist eine Regel für Trainingsdaten, kein Qualitätsmaß.'+shortNote,r.n>=50&&r.n<=100000?'ok':'out');
  h+=metricHTML('Mittlere Wortlänge',fmt(r.meanWL,2)+' Zeichen','Gopher-Grenze: 3 bis 10 Zeichen. Deutsche Wörter sind länger als englische. Die Grenze gilt dort für Englisch.',(r.meanWL>=3&&r.meanWL<=10)?'ok':'out');
  if(gz===undefined){}
  else if(gz===null){}
  else{
    var note='Rohgröße geteilt durch gzip-Größe. Ntoulas (2006) fand bei Webseiten Mittel 2,11; 70 % der Seiten mit Rate ab 4,0 waren Spam. Das gilt für HTML-Seiten. Für reinen Text gibt es keine belegte Schwelle. Erkennt Wiederholung, keinen Wortsalat.';
    if(r.n<50) note+=' Bei sehr kurzen Texten verzerrt der gzip-Kopf die Rate.';
    h+=metricHTML('gzip-Rate',fmt(gz,2),note,'none');
  }
  if(!isNaN(r.mtld)){
    var nn=r.n<100?' Unter 100 Wörtern hängt MTLD noch von der Länge ab.':'';
    h+=metricHTML('Wortvielfalt (MTLD)',fmt(r.mtld,1),'Mittlere Länge einer Wortfolge, bis die laufende Typ-Token-Rate auf 0,72 fällt, vorwärts und rückwärts gemittelt. Höher heißt mehr verschiedene Wörter. Eigene Messung der Recherche: normaler Text 67,2, ein 150-mal wiederholter Satz 12,0. Eine hohe Vielfalt kann auch Wortsalat sein.'+nn,'none');
  }
  if(r.sentN){
    h+=metricHTML('Satzlänge, Streuung',fmt(r.asl,1)+' Wörter im Mittel, Streuung '+fmt(r.cv*100,0)+' %','Variationskoeffizient der Satzlängen (Standardabweichung durch Mittel). Das ist eine eigene Kennzahl dieses Werkzeugs, keine Quelle nennt dafür eine Schwelle. Sehr gleichmäßige Sätze können ein Hinweis auf Schablonen sein, müssen es aber nicht. '+r.sentN+' Sätze erkannt; Abkürzungen können die Zählung verfälschen.','none');
  }
  var g=r.ng;
  var rows=[];
  [2,3,4].forEach(function(k){if(g.top[k]){var lim=GOPHER_TOP[k];rows.push({k:k+'-Gramm (häufigstes)',v:g.top[k].frac,l:lim,extra:' ("'+esc(g.top[k].key)+'", '+g.top[k].count+'x)'});}});
  [5,6,7,8,9,10].forEach(function(k){if(g.dup[k]!==undefined){rows.push({k:k+'-Gramme doppelt',v:g.dup[k],l:GOPHER_DUP[k],extra:''});}});
  if(rows.length){
    var bad=rows.filter(function(x){return x.v>x.l;});
    var detail=rows.map(function(x){return x.k+': '+fmt(x.v*100,1)+' % (Grenze '+fmt(x.l*100,0)+' %)'+x.extra;}).join('<br>');
    h+=metricHTML('Wiederholte Wortfolgen',bad.length?bad.length+' von '+rows.length+' Grenzen überschritten':'alle Grenzen eingehalten','Anteil der Zeichen in wiederholten Wortfolgen, mit den Grenzen aus Gopher (Tabelle A1). Die Wortzerlegung ist unsere Annahme. Sehr kurze Texte erreichen die Grenzen kaum.<br>'+detail,bad.length?'out':'ok');
  }
  if(r.flesch!==undefined){
    var nm=r.lang==='de'?'Lesbarkeit (Flesch-Amstad, Deutsch)':'Lesbarkeit (Flesch Reading Ease, Englisch)';
    var form=r.lang==='de'?'180 - Wörter je Satz - 58,5 x Silben je Wort.':'206,835 - 1,015 x Wörter je Satz - 84,6 x Silben je Wort.';
    h+=metricHTML(nm,fmt(r.flesch,0),'Formel: '+form+' Die Silben sind geschätzt ('+(r.lang==='de'?'Vokalgruppen':'einfache Näherung')+'). Höher heißt leichter. Eine deutsche Deutungsskala ist in unseren Quellen nicht belegt, darum zeigen wir keine. Lesbarkeit misst nur Satz- und Wortlänge, nicht Wahrheit und nicht Slop.','none');
  }
  var c=r.conc;
  var sig=c.nums+c.urls+c.caps;
  h+=metricHTML('Konkrete Signale',sig+' ('+c.nums+' Zahlen, davon '+c.years+' Jahre, '+c.urls+' Links'+(r.lang==='en'?', '+c.caps+' Großschreibungen mitten im Satz':'')+')','Zahlen, Jahre und Links zählen wir. '+(r.lang==='de'?'Namen erkennen wir im Deutschen nicht, weil alle Hauptwörter groß sind. ':'')+'Orwell und Pennycook nennen Konkretheit als Gegenmittel zu Vagheit. Ob sie Slop empirisch trennt, ist nicht gemessen. Erfundene Details sind auch konkret.','none');
  if(r.lang==='en'){
    h+=metricHTML('Englische Stoppwörter',r.stopEn+' von 8','Gopher verlangt mindestens 2 von {the, be, to, of, and, that, have, with}. Das ist ein Filter für englische Texte.',r.stopEn>=2?'ok':'out');
  }
  return h;
}

function renderMachine(r,gz){
  var h='<h3>Maschinen-Signale</h3>';
  h+='<p class="small">Erkannte Sprache: '+(r.lang==='de'?'Deutsch':'Englisch')+' (nach Anteil häufiger Wörter geschätzt). Es sind Hinweise, kein Beweis.</p>';
  h+='<div class="metric"><div class="mh"><span>Treffer aus Wort- und Mustersuche</span><span class="mv">'+r.hits.length+' ('+fmt(r.hitsPer1000,1)+' je 1.000 Wörter)</span></div>';
  h+='<p>Stark belegt (A): '+r.byCls.A+'. Beobachtet (B): '+r.byCls.B+'. Ratgeber (C): '+r.byCls.C+'. Ein einzelner Treffer sagt wenig. Zählen darf nur die Dichte und die Häufung. Eine belegte Schwelle gibt es nicht. Auch Menschen schreiben so, weil die Modelle von Menschen lernten.</p></div>';
  h+=renderMetrics(r,gz);
  return h;
}

/* Checkliste */
var answers={};
function renderChecklist(){
  var h='';
  CHECK_GROUPS.forEach(function(g){
    h+='<div class="grp">'+g.name+'</div>';
    g.ids.forEach(function(id){
      var q=PRUEFFRAGEN[id-1];
      var a=answers[id];
      h+='<div class="q"><div class="qt">'+(q.inv?'Warnfrage: ':'')+esc(q.q)+'<small>Gewicht '+q.w+'. '+esc(q.src)+'</small></div>'+
         '<div class="seg" data-q="'+id+'"><button type="button" data-v="1" aria-pressed="'+(a===1)+'">Ja</button><button type="button" data-v="0" aria-pressed="'+(a===0)+'">Nein</button></div></div>';
    });
  });
  return h;
}
function renderJudgement(){
  var good=0,max=0,warns=[],answered=0,unans=0;
  PRUEFFRAGEN.forEach(function(q){
    var a=answers[q.n];
    if(a===undefined){unans++;return;}
    answered++;
    max+=q.w;
    var positive=q.inv?(a===0):(a===1);
    if(positive) good+=q.w; else warns.push(q);
  });
  var el=document.getElementById('judge');
  if(!answered){el.innerHTML='<p class="small">Beantworte die Fragen, die du beantworten kannst. Wo du es nicht weißt, lass sie offen. Offene Fragen zählen nicht.</p>';return;}
  var pct=max?good/max*100:0;
  var h='<div class="mv" style="font-size:1.05rem">'+good+' von '+max+' Gewichtspunkten sprechen für den Text</div>';
  h+='<div class="bigbar"><i style="width:'+pct.toFixed(0)+'%"></i></div>';
  h+='<p class="small">'+answered+' von 15 Fragen beantwortet, '+unans+' offen. Die Gewichte (3, 2, 1) sind ein Vorschlag aus unserer Quellenarbeit, keine gemessene Größe.</p>';
  if(warns.length){
    h+='<p><b>Das spricht gegen den Text:</b></p><ul>'+warns.map(function(q){return '<li>'+(q.inv?'Warnfrage '+q.n+' mit Ja beantwortet: ':'Frage '+q.n+' mit Nein beantwortet: ')+esc(q.q.replace(/\?$/,''))+'</li>';}).join('')+'</ul>';
  }
  if(!(answers[1]!==undefined&&answers[2]!==undefined&&answers[3]!==undefined)) h+='<p class="small">Die Fragen 1 bis 3 haben die beste Beleglage (Stanford-Studien). Fang mit ihnen an.</p>';
  el.innerHTML=h;
}

var curText='';
function runCheck(){
  var ta=document.getElementById('inp');
  var text=ta.value.replace(/\r/g,'');
  var out=document.getElementById('out');
  if(!text.trim()){out.hidden=true;return;}
  curText=text;
  var r=analyze(text);
  document.getElementById('hl').innerHTML=renderHL(text,r.hits);
  document.getElementById('machine').innerHTML=renderMachine(r,undefined);
  out.hidden=false;
  gzipRatio(text).then(function(gz){
    if(curText!==text) return;
    document.getElementById('machine').innerHTML=renderMachine(r,gz);
  });
}

function initTool(){
  var ta=document.getElementById('inp');
  document.getElementById('go').addEventListener('click',runCheck);
  document.getElementById('clr').addEventListener('click',function(){ta.value='';document.getElementById('out').hidden=true;});
  Array.prototype.forEach.call(document.querySelectorAll('[data-demo]'),function(b){
    b.addEventListener('click',function(){ta.value=DEMOS[b.getAttribute('data-demo')].text;document.getElementById('demonote').textContent='Demo-Text geladen: '+DEMOS[b.getAttribute('data-demo')].label+'.';runCheck();});
  });
  ta.addEventListener('input',function(){document.getElementById('demonote').textContent='';});
  document.getElementById('checks').innerHTML=renderChecklist();
  document.getElementById('checks').addEventListener('click',function(ev){
    var b=ev.target.closest('button[data-v]');if(!b)return;
    var id=+b.parentNode.getAttribute('data-q');
    var v=+b.getAttribute('data-v');
    if(answers[id]===v) delete answers[id]; else answers[id]=v;
    var sc=window.scrollY;
    document.getElementById('checks').innerHTML=renderChecklist();
    window.scrollTo(0,sc);
    renderJudgement();
  });
  document.getElementById('resetq').addEventListener('click',function(){answers={};document.getElementById('checks').innerHTML=renderChecklist();renderJudgement();});
  renderJudgement();
  var why=document.getElementById('why');
  document.getElementById('hl').addEventListener('mouseover',function(e){
    var m=e.target.closest('mark');why.textContent=m?m.getAttribute('data-why'):'';
  });
  document.getElementById('hl').addEventListener('click',function(e){
    var m=e.target.closest('mark');why.textContent=m?m.getAttribute('data-why'):'';
  });
}

/* Theme */
(function(){
  var tb=document.getElementById('theme'),order=['auto','dark','light'];
  var names={auto:'Farben: Auto',dark:'Farben: Dunkel',light:'Farben: Hell'};
  function theme(t){
    if(t==='auto') delete document.documentElement.dataset.theme; else document.documentElement.dataset.theme=t;
    tb.textContent=names[t];
    try{if(t==='auto') localStorage.removeItem('slop-theme'); else localStorage.setItem('slop-theme',t);}catch(e){}
  }
  tb.addEventListener('click',function(){var c=document.documentElement.dataset.theme||'auto';theme(order[(order.indexOf(c)+1)%3]);});
  theme(document.documentElement.dataset.theme||'auto');
})();
initTool();
