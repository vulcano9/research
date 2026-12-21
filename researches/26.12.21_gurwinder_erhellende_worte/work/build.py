#!/usr/bin/env python3
"""Baut bericht.html aus sources/teil*_de.html und sources/teil*_en.html."""
import base64, io, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "sources"
URL = "https://www.gurwinder.blog/p/the-most-enlightening-words-youll"


def bild():
    try:
        from PIL import Image
        im = Image.open(SRC / "titelbild.jpg").convert("RGB")
        im.thumbnail((820, 820))
        buf = io.BytesIO()
        im.save(buf, "JPEG", quality=78, optimize=True, progressive=True)
        data = buf.getvalue()
    except ImportError:
        data = (SRC / "titelbild.jpg").read_bytes()
    return "data:image/jpeg;base64," + base64.b64encode(data).decode()


def teil(n, lang):
    s = (SRC / f"teil{n}_{lang}.html").read_text(encoding="utf8").strip()
    s = re.sub(r"<h3>", f'<h2 id="{lang}{n}">', s, count=1)
    s = s.replace("</h3>", "</h2>", 1)
    s = re.sub(r'<a href="', '<a target="_blank" rel="noopener" href="', s)
    return s


def titel(n, lang):
    s = (SRC / f"teil{n}_{lang}.html").read_text(encoding="utf8")
    return re.sub(r"<[^>]+>", "", re.search(r"<h3>(.*?)</h3>", s, re.S).group(1)).strip()


de = "\n".join(teil(n, "de") for n in range(1, 5))
en = "\n".join(teil(n, "en") for n in range(1, 5))
toc_de = "".join(f'<li><a href="#de{n}">{titel(n, "de")}</a></li>' for n in range(1, 5))
toc_en = "".join(f'<li><a href="#en{n}">{titel(n, "en")}</a></li>' for n in range(1, 5))

html = f"""<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<script>try{{var t=localStorage.getItem('gb-theme');if(t==='dark'||t==='light')document.documentElement.dataset.theme=t;}}catch(e){{}}</script>
<title>Die erhellendsten Worte, die du nie lesen wirst – Gurwinder Bhogal (deutsch)</title>
<meta name="description" content="Deutsche Übersetzung von Gurwinder Bhogals Essay „The Most Enlightening Words You'll Never Read“: was die Bibliothek von Babel über gute Information im Zeitalter von KI-Slop lehrt.">
<style>
:root{{--paper:#fcfbf8;--ink:#211f1b;--muted:#66625a;--rule:#e2ddd3;--soft:#f4f1ea;--link:#35586f;--hover:#1f3d50;--quote:#3c3932;color-scheme:light}}
:root[data-theme=dark]{{--paper:#17181a;--ink:#e6e2da;--muted:#a19c92;--rule:#34363a;--soft:#25272b;--link:#8fb8d4;--hover:#b9d6ea;--quote:#cfcac0;color-scheme:dark}}
@media (prefers-color-scheme:dark){{:root:not([data-theme=light]){{--paper:#17181a;--ink:#e6e2da;--muted:#a19c92;--rule:#34363a;--soft:#25272b;--link:#8fb8d4;--hover:#b9d6ea;--quote:#cfcac0;color-scheme:dark}}}}
:root[data-theme=dark] img.titel{{filter:brightness(.85)}}
@media (prefers-color-scheme:dark){{:root:not([data-theme=light]) img.titel{{filter:brightness(.85)}}}}
.theme{{font:inherit;border:1px solid var(--rule);border-radius:6px;background:transparent;color:var(--muted);padding:4px 10px;cursor:pointer}}
.theme:hover{{color:var(--ink)}}
*{{box-sizing:border-box}}
[hidden]{{display:none!important}}
html{{-webkit-text-size-adjust:100%;scroll-behavior:smooth}}
@media (prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}}}
body{{margin:0;background:var(--paper);color:var(--ink);font-family:Georgia,"Iowan Old Style","Noto Serif",serif;font-size:18.5px;line-height:1.7;overflow-wrap:break-word}}
.wrap{{max-width:720px;margin:0 auto;padding:24px 20px 64px}}
.ui{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif}}
a{{color:var(--link);text-decoration:underline;text-underline-offset:2px;text-decoration-thickness:1px}}
a:hover{{color:var(--hover)}}
.back{{font-size:.9rem}}
h1{{font-size:clamp(1.6rem,4.4vw,2.3rem);line-height:1.18;letter-spacing:-.015em;font-weight:600;margin:18px 0 8px}}
.lead{{font-size:1.12rem;font-style:italic;color:var(--muted);margin:0 0 14px}}
.sub{{font-size:.9rem;color:var(--muted);margin:0 0 18px}}
img.titel{{width:100%;height:auto;border-radius:6px;display:block;margin:0 0 18px}}
.bar{{position:sticky;top:0;z-index:5;background:var(--paper);display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center;padding:10px 0;border-bottom:1px solid var(--rule);font-size:.9rem}}
.seg{{display:inline-flex;border:1px solid var(--rule);border-radius:6px;overflow:hidden}}
.seg button{{font:inherit;border:0;background:transparent;padding:4px 12px;cursor:pointer;color:var(--muted)}}
.seg button[aria-pressed=true]{{background:var(--soft);color:var(--ink);font-weight:600}}
.toc{{margin:18px 0 6px;padding:0;list-style:none;font-size:.95rem}}
.toc li{{margin:3px 0}}
.prog{{flex:1;min-width:80px;height:3px;background:var(--rule);border-radius:2px;overflow:hidden}}
.prog i{{display:block;height:100%;width:0;background:var(--link)}}
article h2{{font-size:1.35rem;line-height:1.3;font-weight:600;margin:46px 0 12px;scroll-margin-top:60px}}
article p{{margin:0 0 1.05em}}
article blockquote{{margin:1.2em 0;padding:0 0 0 16px;border-left:3px solid var(--rule);color:var(--quote)}}
.note{{font-size:.85rem;color:var(--muted);margin-top:46px;padding-top:14px;border-top:1px solid var(--rule)}}
@media (max-width:480px){{body{{font-size:17px}}.wrap{{padding:16px 16px 48px}}}}
</style>
</head>
<body>
<div class="wrap">
<a class="back ui" href="../../index.html">← Zur Übersicht</a>
<h1 data-de="Die erhellendsten Worte, die du nie lesen wirst" data-en="The Most Enlightening Words You’ll Never Read">Die erhellendsten Worte, die du nie lesen wirst</h1>
<p class="lead" data-de="Was die Bibliothek von Babel uns über den Weg durch das Zeitalter des Slop lehrt" data-en="A lesson from the Library of Babel on navigating the Age of Slop">Was die Bibliothek von Babel uns über den Weg durch das Zeitalter des Slop lehrt</p>
<p class="sub ui">Essay von Gurwinder Bhogal · erschienen am 13.12.2026 auf <a href="{URL}" target="_blank" rel="noopener">gurwinder.blog</a> · deutsche Übersetzung vom 21.12.2026, alle Links aus dem Original übernommen</p>
<img class="titel" src="{bild()}" alt="Titelbild des Essays">
<div class="bar ui">
  <span class="seg" role="group" aria-label="Sprache"><button type="button" data-l="de" aria-pressed="true">Deutsch</button><button type="button" data-l="en" aria-pressed="false">Original</button></span>
  <span class="prog" aria-hidden="true"><i></i></span>
  <span id="rest" class="muted"></span>
  <button type="button" class="theme" id="theme" title="Farbschema wechseln">Auto</button>
</div>
<ol class="toc ui" id="toc-de">{toc_de}</ol>
<ol class="toc ui" id="toc-en" hidden>{toc_en}</ol>
<article id="art-de" lang="de">
{de}
</article>
<article id="art-en" lang="en" hidden>
{en}
</article>
<p class="note ui">Quelle: Gurwinder Bhogal, „<a href="{URL}" target="_blank" rel="noopener">The Most Enlightening Words You’ll Never Read</a>“, The Prism, 13.12.2026. Übersetzung mit KI-Hilfe, Kapitel für Kapitel gegen das Original geprüft. Das Urheberrecht am Text liegt beim Autor; diese Übersetzung dient dem privaten Lesen.</p>
</div>
<script>
(function(){{
  var btns=document.querySelectorAll('.seg button');
  var rest=document.getElementById('rest'), bar=document.querySelector('.prog i');
  function cur(){{return document.getElementById('art-de').hidden?'en':'de';}}
  function set(l){{
    btns.forEach(function(b){{b.setAttribute('aria-pressed', b.dataset.l===l?'true':'false');}});
    ['de','en'].forEach(function(x){{
      document.getElementById('art-'+x).hidden = x!==l;
      document.getElementById('toc-'+x).hidden = x!==l;
    }});
    document.documentElement.lang=l;
    document.querySelectorAll('[data-de]').forEach(function(e){{e.textContent=e.dataset[l];}});
    try{{localStorage.setItem('gb-lang',l);}}catch(e){{}}
    upd();
  }}
  btns.forEach(function(b){{b.addEventListener('click',function(){{set(b.dataset.l);}});}});
  function upd(){{
    var a=document.getElementById('art-'+cur());
    var r=a.getBoundingClientRect(), h=a.offsetHeight, vh=window.innerHeight;
    var p=Math.min(1,Math.max(0,(vh-r.top)/h));
    bar.style.width=(p*100).toFixed(1)+'%';
    var w=a.textContent.split(/\\s+/).length, min=Math.round(w*(1-p)/220);
    rest.textContent = cur()==='de' ? (min>0?'noch ca. '+min+' Min. Lesezeit':'gelesen') : (min>0?'about '+min+' min left':'done');
  }}
  var tb=document.getElementById('theme'), order=['auto','dark','light'];
  var names={{auto:'◐ Auto',dark:'☾ Dunkel',light:'☀ Hell'}};
  function theme(t){{
    if(t==='auto') delete document.documentElement.dataset.theme; else document.documentElement.dataset.theme=t;
    tb.textContent=names[t];
    try{{if(t==='auto') localStorage.removeItem('gb-theme'); else localStorage.setItem('gb-theme',t);}}catch(e){{}}
  }}
  tb.addEventListener('click',function(){{
    var c=document.documentElement.dataset.theme||'auto';
    theme(order[(order.indexOf(c)+1)%3]);
  }});
  theme(document.documentElement.dataset.theme||'auto');
  window.addEventListener('scroll',upd,{{passive:true}});
  window.addEventListener('resize',upd);
  var s=null; try{{s=localStorage.getItem('gb-lang');}}catch(e){{}}
  set(s==='en'?'en':'de');
}})();
</script>
</body>
</html>
"""
(ROOT / "bericht.html").write_text(html, encoding="utf8")
print("ok", len(html))
