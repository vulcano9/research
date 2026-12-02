#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Baut bericht.html aus daten.json und den 7 Buchseiten-Scans.

Aufruf:  cd researches/26.12.02_william_james_gewohnheit && python3 work/build.py
Keine Abhaengigkeiten ausser der Standardbibliothek, kein Netz.
"""

import base64
import html
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BILDER = HERE / "bilder"
ZIEL = ROOT / "bericht.html"

daten = json.loads((HERE / "daten.json").read_text(encoding="utf-8"))

REGEL_NAMEN = {
    1: "Stark anfangen",
    2: "Keine Ausnahme",
    3: "Sofort handeln",
    4: "Täglich üben",
}

# ---------------------------------------------------------------- Text helfen


def fmt(text: str) -> str:
    """HTML maskieren, dann *...* zu <em> machen."""
    s = html.escape(text, quote=False)
    s = re.sub(r"\*([^*\n]+)\*", r"<em>\1</em>", s)
    return s


def absaetze(text: str) -> str:
    bloecke = [b.strip() for b in text.split("\n\n") if b.strip()]
    return "".join("<p>%s</p>" % fmt(b) for b in bloecke)


def zahl(n: int) -> str:
    return "{:,}".format(int(n)).replace(",", ".")


def seiten_label(seiten):
    if len(seiten) == 1:
        return "S. %d" % seiten[0]
    return "S. %d–%d" % (seiten[0], seiten[-1])


# ---------------------------------------------------------------- Bilder

seiten_keys = sorted(daten["seiten"].keys(), key=int)
bilder = {}  # Seitenzahl (int) -> data-URI
for i, key in enumerate(seiten_keys, 1):
    kandidat = BILDER / ("s%d.jpg" % i)
    if not kandidat.exists():
        kandidat = BILDER / daten["seiten"][key]
    roh = kandidat.read_bytes()
    bilder[int(key)] = "data:image/jpeg;base64," + base64.b64encode(roh).decode("ascii")

PAGES_JS = json.dumps(
    [{"p": p, "src": bilder[p]} for p in sorted(bilder)], ensure_ascii=False
)

# ---------------------------------------------------------------- Zahlen Intro

z = daten["tweet"]["zahlen"]
zahlen_text = (
    "%s Aufrufe, %s Lesezeichen, %s Likes, %s Mal geteilt und %s Antworten"
    % (
        zahl(z["views"]),
        zahl(z["bookmarks"]),
        zahl(z["likes"]),
        zahl(z["retweets"]),
        zahl(z["replies"]),
    )
)

# ---------------------------------------------------------------- CSS

CSS = """
:root{
  --paper:#fcfbf8;
  --ink:#211f1b;
  --muted:#66625a;
  --rule:#e2ddd3;
  --soft:#f4f1ea;
  --link:#35586f;
  --ok:#4d7a5a;
  --line:#cdc6b8;
}
*{box-sizing:border-box}
[hidden]{display:none!important}
html{-webkit-text-size-adjust:100%}
body{
  margin:0;
  background:var(--paper);
  color:var(--ink);
  font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,"Noto Sans",sans-serif;
  font-size:17px;
  line-height:1.65;
  overflow-wrap:break-word;
}
.wrap{max-width:820px;margin:0 auto;padding:24px 20px 64px}
a{color:var(--link);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}
a:hover{color:#1f3d50}
.back{display:inline-block;font-size:.88rem;color:var(--muted);text-decoration:none;margin-bottom:16px}
.back:hover{color:var(--ink);text-decoration:underline}
h1{font-size:clamp(1.6rem,4.2vw,2.2rem);line-height:1.18;letter-spacing:-.015em;font-weight:600;margin:0 0 10px}
.sub{font-size:.98rem;color:var(--muted);margin:0 0 26px}
h2{font-size:1.3rem;line-height:1.3;font-weight:600;letter-spacing:-.01em;margin:40px 0 10px;scroll-margin-top:84px}
h3{font-size:1.02rem;line-height:1.35;font-weight:600;margin:0 0 6px}
p{margin:10px 0}
b,strong{font-weight:600}
.small{font-size:.88rem;color:var(--muted)}
.note{
  background:#f7f4ed;border:1px solid var(--rule);border-radius:6px;
  padding:12px 16px;font-size:.9rem;line-height:1.55;color:#48443c;margin:16px 0;
}
.note p{margin:0}
.note p+p{margin-top:6px}
button{font:inherit;color:inherit}
:focus-visible{outline:2px solid var(--link);outline-offset:2px}
.btn{
  font:inherit;font-size:.9rem;line-height:1.2;min-height:38px;padding:6px 14px;
  border:1px solid var(--line);border-radius:6px;background:#fff;color:var(--ink);cursor:pointer;
}
.btn:hover{background:#f6f2ea}
.btn:disabled{opacity:.45;cursor:default}

/* Die vier Regeln */
.regeln{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin:14px 0 6px}
.card{
  background:#fff;border:1px solid var(--rule);border-radius:8px;
  padding:16px 18px 12px;display:flex;flex-direction:column;
}
.card p{margin:0 0 10px;font-size:.95rem;line-height:1.6;color:#3a3730;flex:1}
.card .jump{font-size:.86rem;align-self:flex-start}
@media (max-width:640px){.regeln{grid-template-columns:1fr}}

/* Werkzeugleiste */
.toolbar{
  position:sticky;top:0;z-index:20;display:flex;flex-wrap:wrap;gap:10px;
  align-items:center;justify-content:space-between;
  background:var(--paper);border-bottom:1px solid var(--rule);
  padding:8px 0;margin:0 0 4px;
}
.seg{display:inline-flex;border:1px solid var(--line);border-radius:6px;overflow:hidden;background:#fff}
.seg button{
  border:0;background:transparent;padding:7px 12px;min-height:34px;
  font-size:.86rem;color:var(--muted);cursor:pointer;
}
.seg button+button{border-left:1px solid var(--rule)}
.seg button[aria-pressed="true"]{background:var(--ink);color:#fff}
.seg button:hover{color:var(--ink)}
.seg button[aria-pressed="true"]:hover{color:#fff}
.sw{display:inline-flex;align-items:center;gap:7px;font-size:.88rem;color:var(--muted);cursor:pointer}
.sw input{width:16px;height:16px;margin:0;accent-color:#211f1b}

/* Der Text */
.abs{padding:20px 0;border-top:1px solid var(--rule);scroll-margin-top:78px}
.abs:first-of-type{border-top:0;padding-top:14px}
.abs.flash{animation:flashbg 1.5s ease-out}
@keyframes flashbg{0%{background:#efe7d2}70%{background:#f7f3e8}100%{background:transparent}}
@media (prefers-reduced-motion:reduce){.abs.flash{animation:none;background:#f4efdf}}
.meta{display:flex;flex-wrap:wrap;gap:12px;align-items:baseline;margin:0 0 8px}
.pg{
  background:none;border:0;padding:0;font:inherit;font-size:.82rem;color:var(--muted);
  text-decoration:underline;text-underline-offset:2px;cursor:pointer;min-height:24px;
}
.pg:hover{color:var(--ink)}
.rtag{font-size:.82rem;color:var(--muted)}
.paar{display:block}
.de p,.en p{font-family:Georgia,"Times New Roman",serif;font-size:1.04rem;line-height:1.72;margin:0 0 12px}
.de p:last-child,.en p:last-child{margin-bottom:0}
.en p{color:#33302a}
.v-de .en{display:none}
.v-en .de{display:none}
.v-both .paar{display:grid;grid-template-columns:1fr 1fr;gap:0 26px}
@media (max-width:759px){
  .v-both .paar{grid-template-columns:1fr;gap:0}
  .v-both .en{border-top:1px dashed var(--rule);margin-top:12px;padding-top:12px}
}
.v-both .de p,.v-both .en p{font-size:.99rem;line-height:1.68}
.no-kurz .kurz{display:none}

blockquote.zitat{
  margin:6px 0 14px 16px;padding:0;font-size:.97rem;line-height:1.68;color:#3a3730;
}
blockquote.zitat p{font-family:Georgia,"Times New Roman",serif;margin:0 0 8px}
blockquote.zitat .credit{font-family:inherit;font-size:.84rem;color:var(--muted);margin:6px 0 0}
.v-both blockquote.zitat{font-size:.93rem;margin-left:10px}

.kurz{
  background:var(--soft);border-radius:6px;padding:8px 12px;
  font-size:.9rem;line-height:1.55;color:#3f3b34;margin:14px 0 0;
  max-width:56em;
}
.kurz b{font-weight:600;color:var(--ink)}
.v-both .kurz{max-width:100%}

/* Fußnoten */
ul.fuss{list-style:none;padding:0;margin:10px 0 0}
ul.fuss li{font-size:.9rem;line-height:1.55;color:#4a463e;margin:0 0 8px;padding-left:1.1em;text-indent:-1.1em}

/* Forschung */
details.fakt{border-top:1px solid var(--rule);padding:0}
details.fakt summary{
  cursor:pointer;font-weight:600;font-size:1rem;padding:12px 0;
  list-style-position:outside;
}
details.fakt summary:hover{color:#000}
details.fakt p{margin:0 0 10px;font-size:.95rem;line-height:1.62}
details.fakt .src{font-size:.84rem;color:var(--muted);margin:0 0 14px}
details.fakt[open]{padding-bottom:4px}

/* 66-Tage-Plan */
.plan{background:#fff;border:1px solid var(--rule);border-radius:8px;padding:18px 18px 14px;margin:14px 0}
.field{display:block;margin:0 0 16px}
.field span{display:block;font-size:.9rem;color:var(--muted);margin-bottom:5px}
input[type=text],input[type=date]{
  width:100%;font:inherit;font-size:.95rem;padding:8px 10px;
  border:1px solid var(--line);border-radius:6px;background:#fff;color:var(--ink);
}
.checks{display:grid;gap:7px;margin:0 0 18px}
.checks label{display:flex;gap:9px;align-items:flex-start;font-size:.94rem;line-height:1.5;cursor:pointer}
.checks input{flex:none;width:16px;height:16px;margin:3px 0 0;accent-color:#211f1b}
.days{display:grid;grid-template-columns:repeat(11,1fr);gap:5px;margin:10px 0 8px}
.day{
  min-height:34px;padding:2px;border:1px solid #d8d2c6;border-radius:5px;
  background:#fff;font-size:.8rem;color:var(--muted);cursor:pointer;
  font-variant-numeric:tabular-nums;
}
.day:hover{border-color:#b3ab9c}
.day.done{background:var(--ok);border-color:var(--ok);color:#fff}
.day.skip{background:var(--soft);border-style:dashed;border-color:#c9c1b2;color:#8d8578;text-decoration:line-through}
.day.today{outline:2px solid var(--ink);outline-offset:1px}
@media (max-width:520px){.days{grid-template-columns:repeat(6,1fr)}}
.legend{display:flex;flex-wrap:wrap;gap:14px;align-items:center;margin:0 0 10px}
.legend span{display:inline-flex;align-items:center;gap:5px}
.swatch{display:inline-block;width:10px;height:10px;border-radius:2px;border:1px solid #d8d2c6;background:#fff}
.swatch.done{background:var(--ok);border-color:var(--ok)}
.swatch.skip{background:var(--soft);border-style:dashed;border-color:#c9c1b2}
.status{font-size:.92rem;margin:6px 0 0}
.hint{font-size:.88rem;color:#5c574d;margin:6px 0 0}
.planfoot{display:flex;flex-wrap:wrap;gap:12px;align-items:center;justify-content:space-between;margin-top:16px;border-top:1px solid var(--rule);padding-top:14px}
.planfoot p{margin:0;font-size:.82rem;color:var(--muted);max-width:36em}

/* Lightbox */
.lb{position:fixed;inset:0;z-index:60;background:rgba(24,22,19,.94);overflow:auto;padding:14px}
.lb-box{max-width:900px;margin:10px auto 24px;background:var(--paper);border-radius:8px;padding:10px 12px 12px}
.lb-top{
  position:sticky;top:0;z-index:2;display:flex;flex-wrap:wrap;gap:10px;
  align-items:center;justify-content:space-between;
  background:var(--paper);padding:2px 0 8px;margin-bottom:4px;
}
.lb-cap{font-size:.86rem;color:var(--muted);margin:0}
.lb-stage{text-align:center}
.lb-stage img{max-width:100%;height:auto;border:1px solid var(--rule);background:#fff}
.lb-nav{display:flex;flex-wrap:wrap;gap:8px}
"""

# ---------------------------------------------------------------- JS

JS_TEXT = r"""
(function(){
  var root=document.getElementById('text');
  var btns=[].slice.call(document.querySelectorAll('.seg button'));
  var kurz=document.getElementById('kurzToggle');
  var view='de', k=true;
  try{
    var v=localStorage.getItem('wj-view');
    if(v==='de'||v==='en'||v==='both') view=v;
    var kk=localStorage.getItem('wj-kurz');
    if(kk==='0') k=false;
  }catch(e){}
  function apply(){
    root.className='v-'+view+(k?'':' no-kurz');
    for(var i=0;i<btns.length;i++){
      btns[i].setAttribute('aria-pressed', btns[i].getAttribute('data-view')===view?'true':'false');
    }
    kurz.checked=k;
  }
  for(var i=0;i<btns.length;i++){
    btns[i].addEventListener('click',function(){
      view=this.getAttribute('data-view');
      apply();
      try{localStorage.setItem('wj-view',view)}catch(e){}
    });
  }
  kurz.addEventListener('change',function(){
    k=kurz.checked; apply();
    try{localStorage.setItem('wj-kurz',k?'1':'0')}catch(e){}
  });
  apply();
})();

(function(){
  function flash(el){
    if(!el) return;
    el.classList.remove('flash');
    void el.offsetWidth;
    el.classList.add('flash');
    setTimeout(function(){el.classList.remove('flash')},1600);
  }
  var jumps=[].slice.call(document.querySelectorAll('a.jump'));
  for(var i=0;i<jumps.length;i++){
    jumps[i].addEventListener('click',function(){
      var id=this.getAttribute('href').slice(1);
      flash(document.getElementById(id));
    });
  }
  if(location.hash){
    var t=document.getElementById(location.hash.slice(1));
    if(t) setTimeout(function(){flash(t)},60);
  }
})();

(function(){
  var PAGES = __PAGES__;
  var lb=document.getElementById('lb');
  if(!lb) return;
  var img=document.getElementById('lbimg');
  var cap=document.getElementById('lbcap');
  var prev=document.getElementById('lbprev');
  var next=document.getElementById('lbnext');
  var closeBtn=document.getElementById('lbclose');
  var idx=0, opener=null;

  function show(i){
    if(i<0) i=0;
    if(i>PAGES.length-1) i=PAGES.length-1;
    idx=i;
    img.src=PAGES[i].src;
    img.alt='Buchseite '+PAGES[i].p+' aus den Principles of Psychology';
    cap.textContent='Seite '+PAGES[i].p+' ('+(i+1)+' von '+PAGES.length+')';
    prev.disabled=(i===0);
    next.disabled=(i===PAGES.length-1);
  }
  function open(page){
    var start=0;
    for(var i=0;i<PAGES.length;i++){ if(PAGES[i].p===page){ start=i; break; } }
    opener=document.activeElement;
    lb.hidden=false;
    document.body.style.overflow='hidden';
    show(start);
    closeBtn.focus();
  }
  function close(){
    lb.hidden=true;
    document.body.style.overflow='';
    if(opener && opener.focus) opener.focus();
  }
  var pgs=[].slice.call(document.querySelectorAll('.pg'));
  for(var i=0;i<pgs.length;i++){
    pgs[i].addEventListener('click',function(){
      var list=(this.getAttribute('data-pages')||'').split(',');
      open(parseInt(list[0],10));
    });
  }
  closeBtn.addEventListener('click',close);
  prev.addEventListener('click',function(){show(idx-1)});
  next.addEventListener('click',function(){show(idx+1)});
  lb.addEventListener('click',function(e){ if(e.target===lb) close(); });
  document.addEventListener('keydown',function(e){
    if(lb.hidden) return;
    if(e.key==='Escape'){ close(); }
    else if(e.key==='ArrowLeft'){ show(idx-1); }
    else if(e.key==='ArrowRight'){ show(idx+1); }
  });
})();

(function(){
  var KEY='wj-plan-v1';
  function load(){try{var s=localStorage.getItem(KEY);return s?JSON.parse(s):null}catch(e){return null}}
  function todayISO(){
    var d=new Date();
    return d.getFullYear()+'-'+('0'+(d.getMonth()+1)).slice(-2)+'-'+('0'+d.getDate()).slice(-2);
  }
  var st=load()||{};
  if(typeof st.habit!=='string') st.habit='';
  if(typeof st.ex!=='string') st.ex='';
  if(!Array.isArray(st.checks)) st.checks=[];
  while(st.checks.length<4) st.checks.push(false);
  if(!st.days||typeof st.days!=='object') st.days={};
  if(typeof st.start!=='string'||!/^\d{4}-\d{2}-\d{2}$/.test(st.start)) st.start=todayISO();

  var habit=document.getElementById('planHabit');
  var ex=document.getElementById('planEx');
  var start=document.getElementById('planStart');
  var checks=[].slice.call(document.querySelectorAll('.checks input'));
  var cells=[].slice.call(document.querySelectorAll('.day'));
  var statusEl=document.getElementById('planStatus');
  var hint1=document.getElementById('hint1');
  var hint2=document.getElementById('hint2');
  var clearBtn=document.getElementById('planClear');

  function save(){try{localStorage.setItem(KEY,JSON.stringify(st))}catch(e){}}
  function dayDiff(a,b){
    var A=new Date(a+'T00:00:00'), B=new Date(b+'T00:00:00');
    if(isNaN(A.getTime())||isNaN(B.getTime())) return -9999;
    return Math.round((B-A)/86400000);
  }
  function render(){
    var ti=dayDiff(st.start,todayISO())+1;
    var done=0,skip=0,last=null;
    for(var i=0;i<cells.length;i++){
      var n=i+1, s=st.days[n], el=cells[i];
      el.classList.toggle('done',s===1);
      el.classList.toggle('skip',s===2);
      el.classList.toggle('today',n===ti);
      if(s===1){done++;last=n;}
      if(s===2){skip++;last=n;}
      var lab='Tag '+n+': '+(s===1?'geschafft':(s===2?'ausgelassen':'offen'));
      if(n===ti) lab+=', heute';
      el.setAttribute('aria-label',lab);
    }
    var streak=0;
    if(last!==null && st.days[last]===1){
      for(var j=last;j>=1;j--){
        if(st.days[j]===1) streak++; else break;
      }
    }
    statusEl.textContent='Geschafft: '+done+' · Ausgelassen: '+skip+' · Aktuelle Serie: '+streak+' Tage';
    var lastState=(last===null?0:st.days[last]);
    hint1.hidden=!(lastState===2);
    hint2.hidden=!(skip>=5);
  }

  habit.value=st.habit;
  ex.value=st.ex;
  start.value=st.start;
  for(var i=0;i<checks.length;i++) checks[i].checked=!!st.checks[i];

  habit.addEventListener('input',function(){st.habit=habit.value;save()});
  ex.addEventListener('input',function(){st.ex=ex.value;save()});
  start.addEventListener('change',function(){
    st.start=start.value||todayISO();
    start.value=st.start;
    save();render();
  });
  for(var i=0;i<checks.length;i++){
    (function(i){
      checks[i].addEventListener('change',function(){st.checks[i]=checks[i].checked;save()});
    })(i);
  }
  for(var i=0;i<cells.length;i++){
    (function(i){
      cells[i].addEventListener('click',function(){
        var n=i+1, s=st.days[n];
        if(s===1) st.days[n]=2;
        else if(s===2) delete st.days[n];
        else st.days[n]=1;
        save();render();
      });
    })(i);
  }
  clearBtn.addEventListener('click',function(){
    if(!confirm('Alles löschen? Eingabe, Häkchen, Startdatum und alle 66 Tage werden zurückgesetzt.')) return;
    st={habit:'',ex:'',checks:[false,false,false,false],start:todayISO(),days:{}};
    habit.value=''; ex.value=''; start.value=st.start;
    for(var i=0;i<checks.length;i++) checks[i].checked=false;
    save();render();
  });
  render();
})();
""".replace("__PAGES__", PAGES_JS)

# ---------------------------------------------------------------- Bausteine

tweet = daten["tweet"]

karten = []
for a in daten["absaetze"]:
    r = a.get("regel")
    if not r:
        continue
    kurz = a.get("kurz", "")
    kurz = re.sub(r"^Regel\s*%d:\s*" % r, "", kurz)
    karten.append(
        '<div class="card">\n'
        '<h3>Regel %d: %s</h3>\n'
        "<p>%s</p>\n"
        '<a class="jump" href="#a%d">Im Text lesen</a>\n'
        "</div>"
        % (r, REGEL_NAMEN[r], fmt(kurz), a["nr"])
    )
karten_html = '<div class="regeln">\n' + "\n".join(karten) + "\n</div>"

artikel = []
for a in daten["absaetze"]:
    nr = a["nr"]
    seiten = a["seiten"]
    label = seiten_label(seiten)
    aria = (
        "Buchseite %d ansehen" % seiten[0]
        if len(seiten) == 1
        else "Buchseiten %d bis %d ansehen" % (seiten[0], seiten[-1])
    )
    meta = (
        '<div class="meta">'
        '<button type="button" class="pg" data-pages="%s" aria-label="%s">%s</button>'
        % (",".join(str(s) for s in seiten), aria, label)
    )
    if a.get("regel"):
        meta += '<span class="rtag">Regel %d</span>' % a["regel"]
    meta += "</div>"

    de_html = absaetze(a["de"])
    en_html = absaetze(a["en"])
    if a["art"] == "zitat":
        de_html = (
            '<blockquote class="zitat">%s<p class="credit">%s</p></blockquote>'
            % (de_html, fmt(a.get("wer", "")))
        )
        en_html = (
            '<blockquote class="zitat">%s<p class="credit">%s</p></blockquote>'
            % (en_html, fmt(a.get("wer", "")))
        )

    artikel.append(
        '<article class="abs" id="a%d">\n'
        "%s\n"
        '<div class="paar">\n'
        '<div class="de" lang="de">%s</div>\n'
        '<div class="en" lang="en">%s</div>\n'
        "</div>\n"
        '<p class="kurz"><b>Kurz:</b> %s</p>\n'
        "</article>" % (nr, meta, de_html, en_html, fmt(a.get("kurz", "")))
    )
artikel_html = "\n".join(artikel)

fuss_html = "\n".join("<li>%s</li>" % fmt(f) for f in daten["fussnoten"])

fakten = [
    (
        "Gips mit 30? Nicht ganz.",
        "Eine große Übersicht von 92 Langzeitstudien (Roberts, Walton und Viechtbauer 2006) "
        "zeigt: Gewissenhaftigkeit und seelische Stabilität wachsen vor allem zwischen 20 und 40 "
        "Jahren weiter, manche Züge ändern sich sogar noch im Alter. Der Charakter wird also mit "
        "30 nicht fest wie Gips, aber er wird ruhiger und schwerer zu ändern.",
        "Roberts, Walton und Viechtbauer 2006 bei PubMed",
        "https://pubmed.ncbi.nlm.nih.gov/16435954/",
    ),
    (
        "Eine Ausnahme ist nicht so schlimm, wie James dachte",
        "In der Studie von Pippa Lally und Kollegen (UCL, 2010) bauten 96 Menschen eine neue "
        "tägliche Gewohnheit auf. Ein einzelner verpasster Tag schadete kaum. Viele verpasste Tage "
        "zusammen senkten aber, wie stark die Gewohnheit am Ende wurde. Also: Regel 2 als Ziel "
        "nehmen, aber nach einem Ausrutscher einfach weitermachen.",
        "British Psychological Society: How to form a habit",
        "https://www.bps.org.uk/research-digest/how-form-habit",
    ),
    (
        "Wie lange dauert eine neue Gewohnheit?",
        "Im Mittel 66 Tage, bis sie automatisch lief, aber die Spanne war 18 bis 254 Tage "
        "(Lally 2010). Die oft genannten 21 Tage stimmen nicht.",
        "University of Surrey: Does it really take 66 days to form a habit?",
        "https://www.surrey.ac.uk/news/does-it-really-take-66-days-form-habit-we-asked-expert-dr-pippa-lally",
    ),
    (
        "Vorsicht bei Alkohol, Opium und Medikamenten",
        "James empfiehlt, auf einen Schlag aufzuhören. Bei Alkohol, Opioiden oder Schlafmitteln "
        "kann ein Entzug ohne Arzt gefährlich sein, zum Beispiel durch Krampfanfälle oder ein "
        "Delir. Hier immer ärztliche Hilfe holen.",
        "Leading Medicine Guide: Alkoholentzug",
        "https://www.leading-medicine-guide.com/de/behandlung/alkoholentzug",
    ),
    (
        "Was heute schief klingt",
        "Der Text ist von 1890. Die Sätze über „barbarische Völker“, über Arme und Reiche und "
        "dass Gewohnheit die Schichten trennen soll, zeigen das Weltbild seiner Zeit. Sie sind "
        "hier nur übersetzt, nicht geteilt.",
        "",
        "",
    ),
]

fakten_html = []
for titel, text, qtext, qurl in fakten:
    block = '<details class="fakt">\n<summary>%s</summary>\n<p>%s</p>\n' % (
        fmt(titel),
        fmt(text),
    )
    if qurl:
        block += (
            '<p class="src">Quelle: <a href="%s" target="_blank" rel="noopener">%s</a></p>\n'
            % (qurl, fmt(qtext))
        )
    block += "</details>"
    fakten_html.append(block)
fakten_html = "\n".join(fakten_html)

tage = "\n".join(
    '<button type="button" class="day" data-day="%d">%d</button>' % (i, i)
    for i in range(1, 67)
)

# ---------------------------------------------------------------- HTML

HTML = """<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>William James: Die sieben Seiten über Gewohnheit</title>
<meta name="description" content="William James über Gewohnheit: die sieben Seiten aus The Principles of Psychology (1890) auf Deutsch und Englisch, mit den Buchseiten, den vier Regeln und einem 66-Tage-Plan.">
<style>__CSS__</style>
</head>
<body>
<div class="wrap">

<a class="back" href="../../index.html">← Zur Übersicht</a>

<h1>William James: Die sieben Seiten über Gewohnheit</h1>
<p class="sub">Aus „The Principles of Psychology“ (1890), Kapitel 4, S. 121–127 · übersetzt am 02.12.2026</p>

<p>Am 02.12.2026 hat Blond (@BlondB00) diese sieben Buchseiten geteilt, mit einem eindringlichen Appell: Wer sein Leben wirklich ändern will, soll sie lesen. Der <a href="__TWEET__" target="_blank" rel="noopener">Tweet</a> hatte __ZAHLEN__. Der Autor nennt William James den Vater der amerikanischen Psychologie und schreibt, man solle lieber Zeit von den Toten borgen, als diese Seiten zu übergehen.</p>

<p>Hier steht der ganze Text auf Deutsch, Absatz für Absatz, mit dem Original und den Buchseiten zum Vergleich.</p>

<h2>Die vier Regeln</h2>
__KARTEN__

<h2>Der Text</h2>

<div class="toolbar">
  <div class="seg" role="group" aria-label="Sprache der Absätze">
    <button type="button" data-view="de" aria-pressed="true">Deutsch</button>
    <button type="button" data-view="en" aria-pressed="false">Englisch</button>
    <button type="button" data-view="both" aria-pressed="false">Beide</button>
  </div>
  <label class="sw"><input type="checkbox" id="kurzToggle" checked> Kurz erklärt</label>
</div>

<div id="text" class="v-de">
__ARTIKEL__
</div>

<h2>Fußnoten</h2>
<ul class="fuss">
__FUSS__
</ul>

<h2>Was die Forschung heute sagt</h2>
__FAKTEN__

<h2>Mein 66-Tage-Plan</h2>

<div class="plan">
  <label class="field"><span>Welche Gewohnheit willst du aufbauen?</span>
    <input type="text" id="planHabit" autocomplete="off" placeholder="Zum Beispiel: 20 Minuten lesen">
  </label>

  <div class="field">
    <span>Stark anfangen (Regel 1)</span>
    <div class="checks">
      <label><input type="checkbox"> Ich habe einen festen Zeitpunkt und Ort.</label>
      <label><input type="checkbox"> Ich habe es jemandem versprochen.</label>
      <label><input type="checkbox"> Ich habe Hindernisse für den alten Weg eingebaut.</label>
      <label><input type="checkbox"> Ich mache heute den ersten Schritt.</label>
    </div>
  </div>

  <label class="field"><span>Startdatum</span>
    <input type="date" id="planStart" value="__HEUTE__">
  </label>

  <span class="small">Tippe auf einen Tag: einmal geschafft, zweimal ausgelassen, dreimal wieder offen.</span>
  <div class="days" id="planDays">
__TAGE__
  </div>
  <p class="legend small">
    <span><span class="swatch done"></span> geschafft</span>
    <span><span class="swatch skip"></span> ausgelassen</span>
    <span><span class="swatch"></span> offen</span>
  </p>

  <p class="status" id="planStatus">Geschafft: 0 · Ausgelassen: 0 · Aktuelle Serie: 0 Tage</p>
  <p class="hint" id="hint1" hidden>Ein Ausrutscher ist kein Drama. Mach morgen einfach weiter (Lally 2010).</p>
  <p class="hint" id="hint2" hidden>Viele Ausrutscher bremsen die Gewohnheit. Mach die Aufgabe kleiner, bis sie jeden Tag klappt (Regel 1 und 2).</p>

  <label class="field" style="margin-top:18px"><span>Meine kleine Übung für Regel 4 (etwas Unbequemes, nur als Training):</span>
    <input type="text" id="planEx" autocomplete="off" placeholder="Zum Beispiel: heute die Treppe statt den Aufzug">
  </label>

  <div class="planfoot">
    <p>Der Plan bleibt in diesem Browser gespeichert. Er ist eine Übung, kein Test.</p>
    <button type="button" class="btn" id="planClear">Alles löschen</button>
  </div>
</div>

<div class="note">
  <p>Quelle der Bilder: <a href="__TWEET__" target="_blank" rel="noopener">Tweet von Blond (@BlondB00), 02.12.2026</a>. Der englische Text wurde aus den 7 Bildern gelesen und Wort für Wort mit der Abschrift auf psychclassics.yorku.ca (Christopher D. Green, York University) abgeglichen: <a href="https://psychclassics.yorku.ca/James/Principles/prin4.htm" target="_blank" rel="noopener">psychclassics.yorku.ca/James/Principles/prin4.htm</a>. Übersetzung ins Deutsche: eigene Übersetzung, möglichst nah am Original, in einfacheren Sätzen. Der Text von 1890 ist gemeinfrei.</p>
</div>

</div>

<div class="lb" id="lb" hidden>
  <div class="lb-box" role="dialog" aria-modal="true" aria-label="Buchseite ansehen">
    <div class="lb-top">
      <p class="lb-cap" id="lbcap">Seite 121</p>
      <div class="lb-nav">
        <button type="button" class="btn" id="lbprev">Zurück</button>
        <button type="button" class="btn" id="lbnext">Weiter</button>
        <button type="button" class="btn" id="lbclose" aria-label="Schließen">Schließen</button>
      </div>
    </div>
    <div class="lb-stage"><img id="lbimg" alt=""></div>
  </div>
</div>

<script>
__JS__
</script>
</body>
</html>
"""

HTML = (
    HTML.replace("__CSS__", CSS)
    .replace("__TWEET__", tweet["url"])
    .replace("__ZAHLEN__", zahlen_text)
    .replace("__KARTEN__", karten_html)
    .replace("__ARTIKEL__", artikel_html)
    .replace("__FUSS__", fuss_html)
    .replace("__FAKTEN__", fakten_html)
    .replace("__TAGE__", tage)
    .replace("__HEUTE__", "2026-12-02")
    .replace("__JS__", JS_TEXT)
)

ZIEL.write_text(HTML, encoding="utf-8")
print("geschrieben: %s (%.2f MB)" % (ZIEL, ZIEL.stat().st_size / 1048576))
print("Absätze: %d, Bilder: %d" % (len(daten["absaetze"]), len(bilder)))
