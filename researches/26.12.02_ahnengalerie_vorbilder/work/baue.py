#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Baut bericht.html fuer die Ahnengalerie.

Aufruf aus dem Projektordner:  python3 work/baue.py
Liest work/daten.json, schneidet die Portraits auf 4:5, verkleinert sie,
bettet sie als base64 ein und schreibt bericht.html daneben.
"""

import base64
import io
import json
import os

from PIL import Image

HIER = os.path.dirname(os.path.abspath(__file__))
BASIS = os.path.dirname(HIER)
DATEN = os.path.join(HIER, "daten.json")
ZIEL = os.path.join(BASIS, "bericht.html")

MAX_BREITE = 480
QUALITAET = 80


def ausschnitt_box(im, crop):
    """crop = [links, oben, breite], alle als Anteil der Bildbreite."""
    W, H = im.size
    links, oben, breite = [float(v) for v in crop]
    x0 = links * W
    y0 = oben * W
    w = breite * W
    h = 1.25 * w

    if h > H:
        h = H
    if y0 + h > H:
        y0 = max(0.0, H - h)
        if y0 + h > H:
            h = H - y0
    if x0 + w > W:
        x0 = max(0.0, W - w)
    if x0 < 0:
        x0 = 0.0

    box = (round(x0), round(y0), round(x0 + w), round(y0 + h))
    return box


def bild_base64(pfad, crop):
    im = Image.open(pfad).convert("RGB")
    box = ausschnitt_box(im, crop)
    im = im.crop(box)
    if im.width > MAX_BREITE:
        neue_hoehe = round(im.height * MAX_BREITE / im.width)
        im = im.resize((MAX_BREITE, neue_hoehe), Image.LANCZOS)
    puffer = io.BytesIO()
    im.save(puffer, "JPEG", quality=QUALITAET, optimize=True, progressive=True)
    roh = puffer.getvalue()
    return "data:image/jpeg;base64," + base64.b64encode(roh).decode("ascii"), box, len(roh)


CSS = """
:root{
  --wand:#1d2621;
  --wand-tief:#131a16;
  --gold:#b8913a;
  --gold-hell:#e6c873;
  --gold-dunkel:#7a5c1e;
  --text:#efe6d2;
  --text-leise:#c9bfa6;
  --papier:#f7f1e3;
  --tinte:#2a2418;
}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{
  margin:0;
  color:var(--text);
  font-family:system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",sans-serif;
  font-size:17px;
  line-height:1.55;
  background:
    radial-gradient(120% 55% at 50% -12%, rgba(240,214,150,.10), rgba(240,214,150,0) 62%),
    radial-gradient(70% 45% at 8% 104%, rgba(0,0,0,.38), rgba(0,0,0,0) 70%),
    repeating-linear-gradient(90deg, rgba(255,255,255,.014) 0 1px, rgba(0,0,0,0) 1px 3px),
    repeating-linear-gradient(0deg, rgba(0,0,0,.055) 0 1px, rgba(0,0,0,0) 1px 4px),
    linear-gradient(180deg,#222d26 0%,#1b241e 55%,#161d19 100%);
  background-attachment:fixed;
}
html.gesperrt{overflow:hidden}
a{color:var(--gold-hell)}
a:hover{color:#fff3d0}
button{font:inherit;color:inherit}
img{max-width:100%}
.wand{max-width:1180px;margin:0 auto;padding:26px 22px 64px}

/* Kopf */
.kopf{padding:6px 0 24px}
.zeile{display:flex;justify-content:space-between;align-items:center;gap:14px;flex-wrap:wrap}
.zurueck{color:#ddd0ad;text-decoration:none;font-size:.95rem;border-bottom:1px solid transparent;padding-bottom:1px}
.zurueck:hover{border-color:var(--gold);color:#fff5dc}
.sprachwahl{display:inline-flex;border:1px solid rgba(230,200,115,.34);border-radius:999px;overflow:hidden;background:rgba(0,0,0,.26)}
.sprachwahl button{appearance:none;border:0;background:transparent;color:#d3c7ac;padding:8px 14px;font-size:.85rem;line-height:1.2;cursor:pointer}
.sprachwahl button+button{border-left:1px solid rgba(230,200,115,.24)}
.sprachwahl button:hover{color:#fff0cd}
.sprachwahl button[aria-pressed="true"]{background:linear-gradient(180deg,#eed58d,#bf9a3f);color:#241c0b;font-weight:600}
h1{
  font-family:Georgia,"Times New Roman",serif;
  font-weight:400;
  font-size:clamp(2.1rem,5vw,3.2rem);
  line-height:1.1;
  letter-spacing:.015em;
  margin:.42em 0 .12em;
  color:#f5ecd8;
}
.sub{margin:0 0 24px;color:var(--text-leise);font-size:1rem}

/* Zitat des Tages */
.tageszitat{max-width:840px}
.tageszitat .tz{
  display:flex;gap:16px;align-items:flex-start;
  padding:16px 18px;
  border:1px solid rgba(230,200,115,.24);
  border-radius:6px;
  background:linear-gradient(180deg,rgba(255,255,255,.045),rgba(0,0,0,.14));
}
.tageszitat .mini{
  flex:0 0 auto;width:56px;height:56px;border-radius:50%;object-fit:cover;
  border:2px solid var(--gold);
  box-shadow:0 0 0 1px #6d5320,0 4px 10px rgba(0,0,0,.5);
}
.tageszitat .tztext{min-width:0}
.tageszitat .mono{width:56px;height:56px;aspect-ratio:auto;border-radius:50%;font-size:1.2rem;flex:0 0 auto}
.tzlabel{
  font-family:Georgia,"Times New Roman",serif;
  font-weight:400;font-size:.82rem;letter-spacing:.04em;
  color:#c8b78c;margin:0 0 6px;
}
.tzq p{margin:0}
.tzq .zorig{font-family:Georgia,"Times New Roman",serif;font-style:italic;font-size:1.02rem;color:#f0e6cf}
.tzq .zde{font-family:Georgia,"Times New Roman",serif;font-size:.92rem;color:#bdb197;margin-top:5px}
.tzq .zerkl{font-family:Georgia,"Times New Roman",serif;font-size:.88rem;line-height:1.5;color:#bdb197;margin-top:6px}
.tzmeta{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 12px;margin-top:9px}
.tzname{
  appearance:none;border:0;background:none;padding:0;cursor:pointer;
  color:#e6c873;font-size:.9rem;border-bottom:1px solid rgba(230,200,115,.45);
}
.tzname:hover{color:#fff3d0}
.tzquelle{color:#a99d81;font-size:.82rem;margin:0}

/* Galerie */
.galerie{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:38px 30px;margin:10px 0 0}
.karte{margin:0;position:relative;display:flex;flex-direction:column}
.karte::before{
  content:"";position:absolute;left:-24px;right:-24px;top:-34px;height:74%;
  background:radial-gradient(55% 65% at 50% 0%,rgba(255,236,190,.13),rgba(255,236,190,0) 72%);
  pointer-events:none;opacity:.85;transition:opacity .3s ease;
}
.karte:hover::before{opacity:1}

.portraitbtn{
  display:block;width:100%;padding:0;border:0;background:none;cursor:pointer;
  border-radius:3px;text-align:left;
}
.portraitbtn:focus-visible{outline:2px solid var(--gold-hell);outline-offset:7px}
.frame{
  position:relative;
  padding:13px;
  border-radius:2px;
  background:linear-gradient(135deg,#f0d98f 0%,#c9a44b 16%,#8d6c22 36%,#e6c873 54%,#a8842f 72%,#7a5c1e 87%,#d9bb6a 100%);
  box-shadow:
    inset 0 1px 0 rgba(255,247,214,.55),
    inset 0 -1px 0 rgba(55,38,4,.6),
    0 20px 44px rgba(0,0,0,.55),
    0 4px 12px rgba(0,0,0,.4);
  transition:transform .25s ease,box-shadow .25s ease;
}
.frame::after{
  content:"";position:absolute;inset:4px;border:1px solid rgba(255,243,205,.32);
  border-radius:1px;pointer-events:none;
}
.mat{
  padding:7px;
  background:linear-gradient(180deg,#151b17,#0d1210);
  box-shadow:inset 0 2px 12px rgba(0,0,0,.9),inset 0 0 0 1px rgba(230,200,115,.26);
}
.frame img{display:block;width:100%;height:auto;aspect-ratio:4/5;object-fit:cover}
.frame.klein{padding:9px}
.frame.klein .mat{padding:5px}
.karte:hover .frame{transform:translateY(-5px);box-shadow:
  inset 0 1px 0 rgba(255,247,214,.6),
  inset 0 -1px 0 rgba(55,38,4,.6),
  0 28px 58px rgba(0,0,0,.62),
  0 6px 16px rgba(0,0,0,.45)}
.portraitbtn:focus-visible .frame{transform:translateY(-5px)}

.mono{
  aspect-ratio:4/5;display:grid;place-items:center;
  background:
    repeating-linear-gradient(45deg,rgba(255,255,255,.03) 0 2px,rgba(0,0,0,0) 2px 5px),
    linear-gradient(180deg,#2b332c,#1b211c);
  color:var(--gold-hell);
  font-family:Georgia,"Times New Roman",serif;
  font-size:3.2rem;letter-spacing:.08em;
}

.schild{
  width:93%;margin:18px auto 0;
  padding:11px 14px 10px;
  text-align:center;
  font-family:Georgia,"Times New Roman",serif;
  color:#2a2008;
  border-radius:2px;
  background:linear-gradient(180deg,#ddc78e 0%,#c5a354 38%,#a9853a 64%,#c9ab63 100%);
  box-shadow:
    inset 0 2px 0 rgba(255,247,214,.5),
    inset 0 -3px 7px rgba(66,45,6,.45),
    0 5px 13px rgba(0,0,0,.5);
}
.sname{font-size:1.14rem;font-weight:700;line-height:1.2}
.sleben{font-size:.85rem;letter-spacing:.05em;color:#4a3a12;margin-top:3px}
.srolle{font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;font-size:.82rem;color:#3c2f10;margin-top:4px;line-height:1.35}

.kartenzitat{margin:16px 2px 0;text-align:center}
.kartenzitat p{margin:0}
.kartenzitat .zorig{font-family:Georgia,"Times New Roman",serif;font-style:italic;font-size:.97rem;line-height:1.55;color:#e4d9bf}
.kartenzitat .zde{font-family:Georgia,"Times New Roman",serif;font-size:.9rem;line-height:1.5;color:#b4a88d;margin-top:8px}
.kartenzitat .zerkl{font-family:Georgia,"Times New Roman",serif;font-size:.86rem;line-height:1.5;color:#a99d83;margin-top:7px}

.figuren{margin-top:58px;padding-top:34px;border-top:1px solid rgba(230,200,115,.18)}
.figurentitel{margin-bottom:6px}
.figurerklaerung{margin:0 0 26px;color:#b4a88d;font-size:.92rem;max-width:760px;line-height:1.6}

/* Frag die Galerie */
.frag{margin-top:64px;padding-top:36px;border-top:1px solid rgba(230,200,115,.18)}
h2.abschnitt{
  font-family:Georgia,"Times New Roman",serif;font-weight:400;
  font-size:1.55rem;margin:0 0 6px;color:#f1e7ce;
}
.themen{display:flex;flex-wrap:wrap;gap:9px;margin:18px 0 24px}
.themen button{
  appearance:none;
  border:1px solid rgba(230,200,115,.32);
  background:rgba(0,0,0,.22);
  color:#ddd1b5;
  padding:7px 14px;border-radius:999px;
  font-size:.9rem;line-height:1.3;cursor:pointer;
  transition:background .15s ease,color .15s ease,border-color .15s ease;
}
.themen button:hover{background:rgba(230,200,115,.14);color:#fff2d2}
.themen button[aria-pressed="true"]{background:linear-gradient(180deg,#eed58d,#bf9a3f);color:#241c0b;border-color:#e6c873;font-weight:600}
.themen button.zufall{margin-left:auto;border-color:rgba(230,200,115,.55);color:#e9d8a8}
.themen button.zufall:hover{background:rgba(230,200,115,.18)}
.trefferzeile{margin:0 0 16px;color:#c2b79c;font-size:.95rem}
.fraginfo{margin:8px 0 0;color:#b4a88d;font-size:.9rem}
.trefferliste{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px}
.zcard{
  border:1px solid rgba(230,200,115,.2);
  border-radius:6px;
  padding:16px 18px;
  background:linear-gradient(180deg,rgba(255,255,255,.045),rgba(0,0,0,.12));
}
.wer{display:flex;align-items:center;gap:10px;margin-bottom:11px}
.wer img{width:34px;height:34px;border-radius:50%;object-fit:cover;border:1px solid var(--gold);flex:0 0 auto}
.wname{
  appearance:none;border:0;background:none;padding:0;cursor:pointer;
  color:#e9dcbb;font-size:.92rem;border-bottom:1px solid rgba(230,200,115,.35);
}
.wname:hover{color:#fff2d0}
.zcard .zorig{font-family:Georgia,"Times New Roman",serif;font-style:italic;font-size:.98rem;color:#eee4cc;margin:0}
.zcard .zde{font-family:Georgia,"Times New Roman",serif;font-size:.9rem;color:#b8ac92;margin:7px 0 0}
.zcard .zerkl{font-family:Georgia,"Times New Roman",serif;font-size:.88rem;line-height:1.5;color:#b8ac92;margin:7px 0 0}
.zcard .hinweis{font-size:.82rem;line-height:1.45;color:#a89c80;margin:8px 0 0}
.zcard .quelle{font-size:.8rem;color:#a89c80;margin:10px 0 0}
.zcard .quelle a{color:#d9bd77;text-decoration:none;border-bottom:1px solid rgba(217,189,119,.4)}
.zcard .quelle a:hover{color:#fff2d0}

/* Dialog */
dialog#person{
  padding:0;
  border:1px solid #b8913a;
  border-radius:6px;
  background:var(--papier);
  color:var(--tinte);
  width:min(860px,calc(100vw - 40px));
  max-width:860px;
  max-height:88vh;
  overflow:hidden;
  box-shadow:0 42px 90px rgba(0,0,0,.62);
}
dialog#person::backdrop{background:rgba(6,9,7,.78)}
.schliessen{
  position:absolute;top:12px;right:12px;z-index:3;
  width:36px;height:36px;border-radius:50%;
  border:1px solid #c6b184;background:#f5eedc;color:#3b2f12;
  font-size:1.35rem;line-height:1;cursor:pointer;
  box-shadow:0 2px 10px rgba(0,0,0,.28),0 0 0 4px rgba(247,241,227,.55);
}
.schliessen:hover{background:#ebe0c4}
.dlginnen{
  max-height:88vh;overflow:auto;overflow-x:hidden;
  padding:26px 30px 22px;
  background:
    radial-gradient(90% 40% at 50% 0%,#fffaf0,rgba(255,250,240,0) 70%),
    var(--papier);
  color:var(--tinte);
  overscroll-behavior:contain;
  -webkit-overflow-scrolling:touch;
}
.personkopf{display:grid;grid-template-columns:148px minmax(0,1fr);gap:22px;align-items:start;padding-right:34px}
.personkopf h2{
  font-family:Georgia,"Times New Roman",serif;font-weight:400;
  font-size:1.9rem;line-height:1.15;margin:0 0 4px;color:#241d0f;
}
.pleben{font-family:Georgia,"Times New Roman",serif;font-size:1rem;color:#5c4a24;margin:0}
.prolle{color:#6b5a33;font-size:.92rem;margin:2px 0 10px}
.pprofil{font-size:.94rem;line-height:1.62;color:#3a3320;margin:0}
.hauptzitat{
  margin:24px 0 0;
  padding:20px 22px;
  background:#fffaf0;
  border:1px solid #e0d2b2;
  border-radius:4px;
}
.hauptzitat p{margin:0}
.hauptzitat .zorig{font-family:Georgia,"Times New Roman",serif;font-size:1.16rem;line-height:1.6;color:#241d0f;font-style:italic}
.hauptzitat .zde{font-family:Georgia,"Times New Roman",serif;font-size:1rem;line-height:1.6;color:#4a3f26;margin-top:10px}
.hauptzitat .zerkl{font-size:.95rem;line-height:1.6;color:#5e5233;margin-top:10px}
.hauptquelle{
  font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;
  font-size:.82rem;color:#6b5a33;margin:14px 0 0;
}
.hauptquelle a{color:#6b4f14;margin-left:3px}

h3{
  font-family:Georgia,"Times New Roman",serif;font-weight:400;
  font-size:1.18rem;color:#3a2f16;
  margin:30px 0 12px;padding-bottom:7px;
  border-bottom:1px solid #e2d5b6;
}
.lehre{list-style:none;margin:0;padding:0;display:grid;gap:13px}
.lehre b{display:block;font-size:.97rem;color:#241d0f;font-weight:600;margin-bottom:2px}
.lehre span{font-size:.93rem;line-height:1.58;color:#4a4028}
.zitgrid{display:grid;gap:14px}
.zit{
  background:#fffaf0;border:1px solid #e0d2b2;border-radius:4px;
  padding:16px 18px;
}
.zit .zorig{font-family:Georgia,"Times New Roman",serif;font-size:1rem;line-height:1.58;color:#241d0f;margin:0}
.zit .zde{font-family:Georgia,"Times New Roman",serif;font-size:.94rem;line-height:1.56;color:#4e4429;margin:9px 0 0}
.zit .zerkl{font-size:.9rem;line-height:1.55;color:#5e5233;margin:9px 0 0}
.vorspann{font-size:.82em;font-weight:600;letter-spacing:.01em}
.zit .quelle{font-size:.81rem;color:#6b5a33;margin:10px 0 0}
.zit .quelle a{color:#6b4f14;text-decoration:none;border-bottom:1px solid rgba(107,79,20,.35);white-space:nowrap}
.zit .hinweis{font-size:.81rem;color:#6d5f3d;margin:4px 0 0;line-height:1.45}
.zitfuss{display:flex;justify-content:space-between;align-items:flex-end;gap:10px;margin-top:11px;flex-wrap:wrap}
.chips{display:flex;flex-wrap:wrap;gap:6px}
.chip{font-size:.74rem;border:1px solid #cdbb92;color:#5e4d28;padding:2px 8px;border-radius:999px;line-height:1.4}
.kopieren{
  appearance:none;font-size:.78rem;background:none;border:1px solid #c3ad7f;
  color:#5a4a26;border-radius:3px;padding:4px 10px;cursor:pointer;
}
.kopieren:hover{background:#efe3c6}

.fakten{list-style:none;margin:0;padding:0;display:grid;gap:9px}
.fakten li{display:flex;justify-content:space-between;align-items:baseline;gap:6px 14px;flex-wrap:wrap;border-bottom:1px dotted #d8c9a6;padding-bottom:9px;font-size:.92rem;line-height:1.5}
.fakten li span{flex:1 1 60%;min-width:0}
.fakten a{color:#6b4f14;font-size:.8rem;white-space:nowrap;text-decoration:none;border-bottom:1px solid rgba(107,79,20,.3)}

.quellenblock{margin-top:32px;border-top:1px solid #dccfae;padding-top:14px}
.quellenblock summary{cursor:pointer;font-family:Georgia,"Times New Roman",serif;color:#3a2f16;font-size:1rem}
.quellenblock summary:hover{color:#6b4f14}
.quelleninnen{padding:6px 2px 0}
.quellenliste{list-style:none;margin:8px 0 0;padding:0;display:grid;gap:6px}
.quellenliste a{color:#6b4f14;font-size:.86rem;text-decoration:none;border-bottom:1px solid rgba(107,79,20,.3)}
.bildnachweis{font-size:.82rem;color:#5e5233;margin:12px 0 0;line-height:1.5}
.bildnachweis a{color:#6b4f14}

.dlgnav{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-top:28px;padding-top:16px;border-top:1px solid #dccfae}
.dlgnav button{
  appearance:none;font-size:.88rem;padding:9px 14px;
  border:1px solid #b79c62;background:#f0e6cf;color:#3b2f12;
  border-radius:4px;cursor:pointer;
}
.dlgnav button:hover{background:#e6d8b8}
.zaehler{font-size:.8rem;color:#6b5a33;text-align:center}

.note{margin:56px 0 0;padding-top:18px;border-top:1px solid rgba(230,200,115,.16);color:#a89c81;font-size:.84rem;line-height:1.6}
.note a{color:#d9bd77;text-decoration:none;border-bottom:1px solid rgba(217,189,119,.4)}
.note a:hover{color:#fff2d0}

@media (max-width:900px){
  .galerie{grid-template-columns:repeat(2,minmax(0,1fr));gap:34px 24px}
}
@media (max-width:640px){
  .trefferliste{grid-template-columns:1fr}
  .personkopf{grid-template-columns:104px minmax(0,1fr);gap:14px;padding-right:26px}
  .personkopf h2{font-size:1.45rem}
  .pprofil{font-size:.91rem}
  .themen button.zufall{margin-left:0}
}
@media (max-width:520px){
  body{font-size:16px}
  .wand{padding:20px 16px 52px}
  .galerie{grid-template-columns:1fr;gap:30px}
  h1{font-size:2.2rem}
  .tageszitat .tz{padding:14px 14px;gap:12px}
  .tageszitat .mini{width:46px;height:46px}
  dialog#person{
    width:100%;max-width:100%;height:100%;max-height:100%;
    margin:0;border:0;border-radius:0;
  }
  .dlginnen{max-height:100%;height:100%;padding:18px 15px 26px}
  .personkopf{grid-template-columns:88px minmax(0,1fr)}
  .personkopf h2{font-size:1.32rem}
  .schliessen{top:8px;right:8px;width:34px;height:34px}
  .hauptzitat{padding:16px}
  .hauptzitat .zorig{font-size:1.06rem}
  .zit{padding:14px}
  .dlgnav button{font-size:.82rem;padding:9px 10px}
}
"""

JS = r"""
(function(){
  'use strict';

  var daten = JSON.parse(document.getElementById('daten').textContent);
  var personen = daten.personen;
  var SPEICHER = 'ahnen-sprache';
  var modus = 'both';
  try { if (localStorage.getItem(SPEICHER) === 'de') modus = 'de'; } catch (e) {}

  var alleZitate = [];
  personen.forEach(function (p, pi) {
    if (p.hauptzitat) alleZitate.push({ p: p, pi: pi, q: p.hauptzitat, haupt: true });
    (p.zitate || []).forEach(function (q) {
      alleZitate.push({ p: p, pi: pi, q: q, haupt: false });
    });
  });

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined && text !== null) n.textContent = text;
    return n;
  }

  function add(parent) {
    for (var i = 1; i < arguments.length; i++) {
      var k = arguments[i];
      if (k === null || k === undefined || k === false) continue;
      if (Array.isArray(k)) {
        k.forEach(function (x) {
          if (x === null || x === undefined || x === false) return;
          parent.append(x.nodeType ? x : document.createTextNode(String(x)));
        });
      } else {
        parent.append(k.nodeType ? k : document.createTextNode(String(k)));
      }
    }
    return parent;
  }

  function zitatZeilen(p, q) {
    var out = [];
    if (p.sprache === 'de') {
      out.push({ text: '\u201e' + q.original + '\u201c', art: 'orig' });
      if (q.erklaerung) out.push({ text: q.erklaerung, art: 'erkl' });
      return out;
    }
    if (modus === 'de' && q.deutsch) {
      out.push({ text: '\u201e' + q.deutsch + '\u201c', art: 'orig' });
      return out;
    }
    out.push({ text: '\u201c' + q.original + '\u201d', art: 'orig' });
    if (q.deutsch) out.push({ text: '\u201e' + q.deutsch + '\u201c', art: 'de' });
    else if (q.erklaerung) out.push({ text: q.erklaerung, art: 'erkl' });
    return out;
  }

  function textMitUmbruch(text) {
    var teile = String(text).split(' / ');
    if (teile.length === 1) return document.createTextNode(text);
    var frag = document.createDocumentFragment();
    teile.forEach(function (t, i) {
      if (i) frag.append(document.createElement('br'));
      frag.append(document.createTextNode(t));
    });
    return frag;
  }

  function fuelleZitat(box, p, q) {
    zitatZeilen(p, q).forEach(function (row) {
      if (row.art === 'erkl') {
        var pe = el('p', 'zerkl');
        pe.append(el('span', 'vorspann', 'Heute gesagt:'));
        pe.append(document.createTextNode(' '));
        pe.append(textMitUmbruch(row.text));
        box.append(pe);
      } else {
        var pp = el('p', row.art === 'de' ? 'zde' : 'zorig');
        pp.append(textMitUmbruch(row.text));
        box.append(pp);
      }
    });
    return box;
  }

  function monogramm(p) {
    var teile = p.name.split(/\s+/).filter(function (w) { return /^[A-Za-z\u00c4\u00d6\u00dc]/.test(w); });
    var ini = (teile[0] ? teile[0][0] : '') + (teile.length > 1 ? teile[teile.length - 1][0] : '');
    var d = el('div', 'mono');
    d.append(el('span', null, ini));
    return d;
  }

  function portraitImg(p, cls) {
    var img = el('img', cls || null);
    img.src = p.bild.data;
    img.alt = 'Portr\u00e4t von ' + p.name;
    return img;
  }

  function hatBild(p) {
    return !!(p.bild && p.bild.data);
  }

  function rahmen(p, klein) {
    var frame = el('div', 'frame' + (klein ? ' klein' : ''));
    var mat = el('div', 'mat');
    if (hatBild(p)) {
      var img = portraitImg(p);
      img.width = 480; img.height = 600; img.decoding = 'sync';
      mat.append(img);
    } else {
      mat.append(monogramm(p));
    }
    frame.append(mat);
    return frame;
  }

  /* Galerie */
  function baueGalerie() {
    var echt = document.getElementById('galerie');
    var figuren = document.getElementById('galerie-figuren');
    echt.textContent = '';
    figuren.textContent = '';
    personen.forEach(function (p, i) {
      var karte = el('div', 'karte');
      var btn = el('button', 'portraitbtn');
      btn.type = 'button';
      btn.setAttribute('aria-label', 'Mehr \u00fcber ' + p.name);
      btn.addEventListener('click', function () { oeffne(i); });
      btn.append(rahmen(p, false));

      var schild = el('div', 'schild');
      add(schild,
        el('div', 'sname', p.name),
        el('div', 'sleben', p.lebensdaten),
        el('div', 'srolle', p.rolle));

      var zblock = el('div', 'kartenzitat');
      fuelleZitat(zblock, p, p.hauptzitat);

      add(karte, btn, schild, zblock);
      (p.gruppe === 'figur' ? figuren : echt).append(karte);
    });
    document.getElementById('figuren-abschnitt').hidden = figuren.children.length === 0;
  }

  /* Zitat des Tages */
  function tagesIndex() {
    var d = new Date();
    var tage = Math.floor((Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) - Date.UTC(1970, 0, 1)) / 86400000);
    var n = alleZitate.length;
    return ((tage % n) + n) % n;
  }

  function baueTageszitat() {
    var box = document.getElementById('tageszitat');
    box.textContent = '';
    if (!alleZitate.length) return;
    var eintrag = alleZitate[tagesIndex()];
    var p = eintrag.p, q = eintrag.q;

    var wrap = el('div', 'tz');
    var txt = el('div', 'tztext');
    var label = el('h2', 'tzlabel', 'Zitat des Tages');
    var zblock = el('div', 'tzq');
    fuelleZitat(zblock, p, q);

    var meta = el('div', 'tzmeta');
    var name = el('button', 'tzname', p.name);
    name.type = 'button';
    name.addEventListener('click', function () { oeffne(eintrag.pi); });
    add(meta, name, el('span', 'tzquelle', q.quelle));

    add(txt, label, zblock, meta);
    add(wrap, hatBild(p) ? portraitImg(p, 'mini') : monogramm(p), txt);
    box.append(wrap);
  }

  /* Frag die Galerie */
  var themenListe = [];
  alleZitate.forEach(function (e) {
    (e.q.themen || []).forEach(function (t) {
      if (themenListe.indexOf(t) < 0) themenListe.push(t);
    });
  });

  var panelZustand = { art: null, thema: null, index: -1 };
  var letzterZufall = -1;

  function baueThemen() {
    var box = document.getElementById('themen');
    box.textContent = '';
    themenListe.forEach(function (t) {
      var b = el('button', null, t);
      b.type = 'button';
      b.setAttribute('aria-pressed', String(panelZustand.art === 'thema' && panelZustand.thema === t));
      b.addEventListener('click', function () {
        if (panelZustand.art === 'thema' && panelZustand.thema === t) {
          panelZustand = { art: null, thema: null, index: -1 };
        } else {
          panelZustand = { art: 'thema', thema: t, index: -1 };
        }
        baueThemen();
        zeichnePanel();
      });
      box.append(b);
    });
    var z = el('button', 'zufall', 'Zuf\u00e4lliges Zitat');
    z.type = 'button';
    z.addEventListener('click', zeigeZufall);
    box.append(z);
  }

  function zeigeZufall() {
    var n = alleZitate.length;
    if (!n) return;
    var i;
    do { i = Math.floor(Math.random() * n); } while (n > 1 && i === letzterZufall);
    letzterZufall = i;
    panelZustand = { art: 'zufall', thema: null, index: i };
    baueThemen();
    zeichnePanel();
  }

  function zitatKarte(eintrag, kompakt) {
    var p = eintrag.p, q = eintrag.q;
    var card = el('div', kompakt ? 'zcard' : 'zit');

    if (kompakt) {
      var wer = el('div', 'wer');
      if (hatBild(p)) {
        var mini = portraitImg(p);
        mini.width = 34; mini.height = 34;
        wer.append(mini);
      }
      var name = el('button', 'wname', p.name);
      name.type = 'button';
      name.addEventListener('click', function () { oeffne(eintrag.pi); });
      wer.append(name);
      card.append(wer);
    }

    fuelleZitat(card, p, q);

    var quelle = el('p', 'quelle');
    quelle.append(document.createTextNode(q.quelle + ' '));
    if (q.url) {
      var a = el('a', null, 'Quelle \u2197');
      a.href = q.url;
      a.target = '_blank';
      a.rel = 'noopener noreferrer';
      quelle.append(a);
    }
    card.append(quelle);

    if (q.hinweis) card.append(el('p', 'hinweis', q.hinweis));

    if (!kompakt) {
      var fuss = el('div', 'zitfuss');
      var chips = el('div', 'chips');
      (q.themen || []).forEach(function (t) { chips.append(el('span', 'chip', t)); });
      var kop = el('button', 'kopieren', 'Kopieren');
      kop.type = 'button';
      kop.setAttribute('aria-live', 'polite');
      kop.addEventListener('click', function () { kopiereZitat(p, q, kop); });
      add(fuss, chips, kop);
      card.append(fuss);
    }

    return card;
  }

  function zeichnePanel() {
    var panel = document.getElementById('treffer');
    panel.textContent = '';
    if (!panelZustand.art) {
      panel.hidden = true;
      return;
    }
    panel.hidden = false;

    if (panelZustand.art === 'thema') {
      var treffer = alleZitate.filter(function (e) {
        return (e.q.themen || []).indexOf(panelZustand.thema) >= 0;
      });
      panel.append(el('p', 'trefferzeile',
        treffer.length + (treffer.length === 1 ? ' Zitat' : ' Zitate') + ' zu ' + panelZustand.thema));
      var grid = el('div', 'trefferliste');
      treffer.forEach(function (e) { grid.append(zitatKarte(e, true)); });
      panel.append(grid);
    } else {
      var eintrag = alleZitate[panelZustand.index];
      if (!eintrag) { panel.hidden = true; return; }
      var grid2 = el('div', 'trefferliste');
      grid2.append(zitatKarte(eintrag, true));
      panel.append(grid2);
    }
  }

  /* Kopieren */
  function kopiereZitat(p, q, btn) {
    var zeilen = zitatZeilen(p, q).map(function (r) {
      return (r.art === 'erkl' ? 'Heute gesagt: ' : '') + r.text.replace(/ \/ /g, '\n');
    });
    var text = p.name + '\n' + zeilen.join('\n') + '\n\n' + q.quelle + (q.url ? '\n' + q.url : '');
    var erledigt = false;
    var abschluss = function () {
      if (erledigt) return;
      erledigt = true;
      btn.textContent = 'Kopiert';
      if (btn._t) clearTimeout(btn._t);
      btn._t = setTimeout(function () { btn.textContent = 'Kopieren'; }, 1600);
    };
    var ersatz = function () {
      if (erledigt) return;
      try {
        var ta = document.createElement('textarea');
        ta.value = text;
        ta.setAttribute('readonly', '');
        ta.style.position = 'fixed';
        ta.style.top = '-1000px';
        document.body.append(ta);
        ta.select();
        document.execCommand('copy');
        ta.remove();
      } catch (e) {}
      abschluss();
    };
    if (navigator.clipboard && window.isSecureContext) {
      navigator.clipboard.writeText(text).then(abschluss, ersatz);
      setTimeout(ersatz, 700);
    } else {
      ersatz();
    }
  }

  /* Dialog */
  var dlg = document.getElementById('person');
  var inhalt = document.getElementById('dlginhalt');
  var aktuell = -1;

  function host(u) {
    try { return new URL(u).hostname.replace(/^www\./, ''); } catch (e) { return 'Quelle'; }
  }

  function quellLink(url, text) {
    var a = el('a', 'quellink', text);
    a.href = url;
    a.target = '_blank';
    a.rel = 'noopener noreferrer';
    return a;
  }

  function bauePerson(p) {
    inhalt.textContent = '';

    var kopf = el('div', 'personkopf');
    var info = el('div', 'pinfo');
    var titel = el('h2', 'dlgtitel', p.name);
    titel.id = 'dlgtitel';
    add(info,
      titel,
      el('p', 'pleben', p.lebensdaten),
      el('p', 'prolle', p.rolle),
      el('p', 'pprofil', p.profil));
    add(kopf, rahmen(p, true), info);

    var zitat = el('blockquote', 'hauptzitat');
    fuelleZitat(zitat, p, p.hauptzitat);
    var qz = el('p', 'hauptquelle');
    qz.append(document.createTextNode(p.hauptzitat.quelle + ' '));
    if (p.hauptzitat.url) qz.append(quellLink(p.hauptzitat.url, 'Quelle \u2197'));
    zitat.append(qz);

    inhalt.append(kopf, zitat);

    if (p.lehre && p.lehre.length) {
      inhalt.append(el('h3', null, p.pronomen === 'sie' ? 'Was sie auszeichnet' : 'Was ihn auszeichnet'));
      var ul = el('ul', 'lehre');
      p.lehre.forEach(function (l) {
        var li = el('li');
        add(li, el('b', null, l.titel), el('span', null, l.text));
        ul.append(li);
      });
      inhalt.append(ul);
    }

    if (p.zitate && p.zitate.length) {
      inhalt.append(el('h3', null, 'Zitate'));
      var grid = el('div', 'zitgrid');
      p.zitate.forEach(function (q) {
        grid.append(zitatKarte({ p: p, pi: aktuell, q: q }, false));
      });
      inhalt.append(grid);
    }

    if (p.steckbrief && p.steckbrief.length) {
      inhalt.append(el('h3', null, 'Steckbrief'));
      var ul2 = el('ul', 'fakten');
      p.steckbrief.forEach(function (f) {
        var li = el('li');
        var sp = el('span', null, f.fakt);
        li.append(sp);
        if (f.url) li.append(quellLink(f.url, host(f.url) + ' \u2197'));
        ul2.append(li);
      });
      inhalt.append(ul2);
    }

    var det = el('details', 'quellenblock');
    det.append(el('summary', null, 'Quellen und Bildnachweis'));
    var innen = el('div', 'quelleninnen');

    if (p.quellen && p.quellen.length) {
      var ql = el('ul', 'quellenliste');
      p.quellen.forEach(function (s) {
        var li = el('li');
        li.append(quellLink(s.url, s.titel + ' \u2197'));
        ql.append(li);
      });
      innen.append(ql);
    }

    if (p.bild) {
      var bn = el('p', 'bildnachweis');
      var satz = 'Bild: ' + p.bild.autor;
      if (p.bild.lizenz) satz += ', ' + p.bild.lizenz;
      bn.append(document.createTextNode(satz + '. '));
      if (p.bild.motiv) bn.append(document.createTextNode(p.bild.motiv + '. '));
      if (p.bild.lizenz_url) {
        bn.append(quellLink(p.bild.lizenz_url, 'Lizenz'));
        bn.append(document.createTextNode(' '));
      }
      if (p.bild.seite) bn.append(quellLink(p.bild.seite, 'Commons-Seite \u2197'));
      innen.append(bn);
    }
    det.append(innen);

    var nav = el('div', 'dlgnav');
    var prev = el('button', null, 'Vorherige Person');
    prev.type = 'button';
    prev.addEventListener('click', function () { oeffne(aktuell - 1); });
    var next = el('button', null, 'N\u00e4chste Person');
    next.type = 'button';
    next.addEventListener('click', function () { oeffne(aktuell + 1); });
    add(nav, prev, el('span', 'zaehler', (aktuell + 1) + ' von ' + personen.length), next);

    inhalt.append(det, nav);
  }

  function personAusHash() {
    var roh = location.hash.replace(/^#/, '');
    var s = roh;
    try { s = decodeURIComponent(roh); } catch (e) {}
    for (var i = 0; i < personen.length; i++) if (personen[i].slug === s) return i;
    return -1;
  }

  function oeffne(i, opts) {
    opts = opts || {};
    aktuell = ((i % personen.length) + personen.length) % personen.length;
    bauePerson(personen[aktuell]);
    inhalt.scrollTop = 0;
    if (!dlg.open) {
      dlg.showModal();
      document.documentElement.classList.add('gesperrt');
    }
    if (!opts.behalteHash) {
      try { history.replaceState(null, '', '#' + personen[aktuell].slug); } catch (e) {}
    }
  }

  dlg.addEventListener('close', function () {
    document.documentElement.classList.remove('gesperrt');
    if (location.hash) {
      try { history.replaceState(null, '', location.pathname + location.search); } catch (e) {}
    }
  });

  dlg.addEventListener('click', function (e) {
    if (e.target !== dlg) return;
    var r = dlg.getBoundingClientRect();
    if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) {
      dlg.close();
    }
  });

  dlg.addEventListener('keydown', function (e) {
    if (e.key === 'ArrowLeft') { e.preventDefault(); oeffne(aktuell - 1); }
    else if (e.key === 'ArrowRight') { e.preventDefault(); oeffne(aktuell + 1); }
  });

  var startX = 0, startY = 0;
  inhalt.addEventListener('touchstart', function (e) {
    if (e.touches.length === 1) { startX = e.touches[0].clientX; startY = e.touches[0].clientY; }
  }, { passive: true });
  inhalt.addEventListener('touchend', function (e) {
    if (!e.changedTouches.length) return;
    var dx = e.changedTouches[0].clientX - startX;
    var dy = e.changedTouches[0].clientY - startY;
    if (Math.abs(dx) > 60 && Math.abs(dx) > Math.abs(dy) * 1.4) {
      oeffne(aktuell + (dx < 0 ? 1 : -1));
    }
  }, { passive: true });

  window.addEventListener('hashchange', function () {
    var i = personAusHash();
    if (i >= 0) {
      if (!dlg.open) oeffne(i, { behalteHash: true });
      else if (i !== aktuell) { aktuell = i; bauePerson(personen[i]); inhalt.scrollTop = 0; }
    } else if (dlg.open) {
      dlg.close();
    }
  });

  /* Sprachschalter */
  function setzeModus(m) {
    modus = m;
    try { localStorage.setItem(SPEICHER, m); } catch (e) {}
    document.querySelectorAll('.sprachwahl button').forEach(function (b) {
      b.setAttribute('aria-pressed', String(b.getAttribute('data-modus') === m));
    });
    baueGalerie();
    baueTageszitat();
    zeichnePanel();
    if (dlg.open && aktuell >= 0) {
      var st = inhalt.scrollTop;
      bauePerson(personen[aktuell]);
      inhalt.scrollTop = st;
    }
  }

  document.querySelectorAll('.sprachwahl button').forEach(function (b) {
    b.addEventListener('click', function () { setzeModus(b.getAttribute('data-modus')); });
  });

  /* Start */
  document.querySelectorAll('.sprachwahl button').forEach(function (b) {
    b.setAttribute('aria-pressed', String(b.getAttribute('data-modus') === modus));
  });

  baueGalerie();
  baueTageszitat();
  document.getElementById('fraginfo').textContent =
    alleZitate.length + ' Zitate aus ' + personen.length + ' Personen, ' + themenListe.length + ' Themen.';
  baueThemen();
  zeichnePanel();

  var start = personAusHash();
  if (start >= 0) oeffne(start, { behalteHash: true });
})();
"""


def baue():
    with open(DATEN, "r", encoding="utf-8") as f:
        daten = json.load(f)

    for p in daten["personen"]:
        bild = p.get("bild")
        if not bild:
            continue
        pfad = os.path.join(BASIS, bild["datei"])
        daten_url, box, groesse = bild_base64(pfad, bild["crop"])
        bild["data"] = daten_url
        print("  %-8s %s -> %s (%d Bytes)" % (p["slug"], box, (box[2] - box[0], box[3] - box[1]), groesse))

    roh = json.dumps(daten, ensure_ascii=False, indent=1)
    roh = roh.replace("</", "<\\/")

    html = (VORLAGE
            .replace("__CSS__", CSS)
            .replace("__JS__", JS)
            .replace("__DATEN__", roh)
            .replace("__STAND__", daten.get("stand", "")))
    with open(ZIEL, "w", encoding="utf-8") as f:
        f.write(html)
    print("geschrieben: %s (%d Bytes)" % (ZIEL, os.path.getsize(ZIEL)))


VORLAGE = r"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Ahnengalerie · Vorbilder</title>
<style>__CSS__</style>
</head>
<body>
<div class="wand">
  <header class="kopf">
    <div class="zeile">
      <a class="zurueck" href="../../index.html">&larr; Zur Übersicht</a>
      <div class="sprachwahl" role="group" aria-label="Zitate anzeigen">
        <button type="button" data-modus="both" aria-pressed="true">Original + Deutsch</button>
        <button type="button" data-modus="de" aria-pressed="false">Nur Deutsch</button>
      </div>
    </div>
    <h1>Ahnengalerie</h1>
    <p class="sub">Menschen, zu denen ich aufschaue · Stand __STAND__</p>
    <div id="tageszitat" class="tageszitat"></div>
  </header>

  <main>
    <section class="galerie" id="galerie" aria-label="Porträts"></section>

    <section class="figuren" id="figuren-abschnitt" aria-labelledby="figurentitel">
      <h2 class="abschnitt figurentitel" id="figurentitel">Aus Star Trek</h2>
      <p class="figurerklaerung">Erfundene Figuren. Die Fotos zeigen ihre Darsteller, die Zitate stehen wörtlich im Drehbuch.</p>
      <div class="galerie" id="galerie-figuren"></div>
    </section>

    <section class="frag" aria-labelledby="fragtitel">
      <h2 class="abschnitt" id="fragtitel">Frag die Galerie</h2>
      <p class="fraginfo" id="fraginfo"></p>
      <div class="themen" id="themen" role="group" aria-label="Themen"></div>
      <div id="treffer" class="treffer" hidden></div>
    </section>
  </main>

  <footer class="note">
    <p>Zitate mit Quelle geprüft am __STAND__. Bilder von Wikimedia Commons, Lizenzen in der Detailansicht. <a href="work/daten.json">Daten</a></p>
  </footer>
</div>

<dialog id="person" aria-labelledby="dlgtitel">
  <button type="button" class="schliessen" aria-label="Schließen">×</button>
  <div class="dlginnen" id="dlginhalt"></div>
</dialog>

<noscript><p style="padding:0 22px">Diese Seite braucht JavaScript, um die Porträts und Zitate zu zeigen.</p></noscript>

<script type="application/json" id="daten">__DATEN__</script>
<script>__JS__</script>
</body>
</html>
"""


if __name__ == "__main__":
    print("Ahnengalerie bauen")
    baue()
