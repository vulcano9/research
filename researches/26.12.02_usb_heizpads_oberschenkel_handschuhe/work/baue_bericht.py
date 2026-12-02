#!/usr/bin/env python3
"""Baut bericht.html und setzt die Bilder aus work/img als data-URI ein."""
import base64
import pathlib
import re

BASE = pathlib.Path(__file__).resolve().parent.parent
IMG = BASE / "work" / "img"
OUT = BASE / "bericht.html"

HTML = r'''<!DOCTYPE html>
<html lang="de">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>USB-Heizpads für Oberschenkel und Hände</title>
<style>
  :root { --bg:#f6f7f9; --fg:#1c1f24; --card:#fff; --muted:#5b6470; --accent:#2457d6; --line:#e1e4e8; --ok:#1a7f4b; --warn:#b26a00; --okbg:#eaf6ef; }
  @media (prefers-color-scheme: dark) {
    :root { --bg:#14171c; --fg:#e8eaed; --card:#1d2128; --muted:#9aa3af; --accent:#7aa2ff; --line:#2c323b; --ok:#4cc38a; --warn:#e0a040; --okbg:#1b2b23; }
  }
  * { box-sizing:border-box; }
  body { margin:0; font:16px/1.65 system-ui,-apple-system,Segoe UI,sans-serif; background:var(--bg); color:var(--fg); }
  main { max-width:820px; margin:0 auto; padding:2rem 1.2rem 4rem; }
  a { color:var(--accent); }
  .back { font-size:.9rem; }
  h1 { margin:.6rem 0 .3rem; font-size:1.8rem; }
  h2 { margin:2.2rem 0 .8rem; font-size:1.3rem; }
  h3 { margin:1.4rem 0 .5rem; font-size:1.05rem; }
  .sub { color:var(--muted); margin:0 0 1.2rem; }
  .box { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:1rem 1.2rem; margin:.8rem 0; }
  .box h3 { margin:0 0 .4rem; }
  .note { color:var(--muted); font-size:.92rem; }
  details { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:.7rem 1.2rem; margin:.7rem 0; }
  summary { cursor:pointer; font-weight:600; }
  ul, ol { padding-left:1.2rem; }
  li { margin:.35rem 0; }
  table { width:100%; border-collapse:collapse; font-size:.93rem; }
  th, td { text-align:left; padding:.45rem .5rem; border-bottom:1px solid var(--line); vertical-align:top; }
  th { color:var(--muted); font-weight:600; }
  .tablewrap { overflow-x:auto; }
  td.win { background:var(--okbg); color:var(--ok); font-weight:600; }

  .grid2 { display:grid; grid-template-columns:minmax(0,1fr) minmax(0,1fr); gap:1rem; align-items:stretch; margin:1rem 0 .4rem; }
  .pcard { height:100%; background:var(--card); border:1px solid var(--line); border-radius:14px; padding:1rem 1.1rem 1.1rem; display:flex; flex-direction:column; min-width:0; }
  .badge { display:inline-block; align-self:flex-start; font-size:.8rem; font-weight:600; letter-spacing:.02em; padding:.15rem .65rem; border-radius:999px; }
  .badge.top { background:var(--okbg); color:var(--ok); border:1px solid var(--ok); }
  .badge.alt { background:transparent; color:var(--warn); border:1px solid var(--warn); }
  .imgbox { background:#fff; border:1px solid var(--line); border-radius:10px; height:210px; display:flex; align-items:center; justify-content:center; gap:.4rem; margin:.7rem 0 .2rem; padding:.4rem; }
  .imgbox img { max-width:100%; max-height:100%; object-fit:contain; display:block; min-width:0; }
  .pname { font-weight:600; font-size:1.05rem; margin:.6rem 0 .2rem; line-height:1.35; }
  .pname small { display:block; font-weight:400; color:var(--muted); font-size:.82rem; }
  .pricebig { font-size:1.6rem; font-weight:600; margin:.3rem 0 .1rem; }
  .old { color:var(--muted); font-size:.9rem; text-decoration:line-through; font-weight:400; margin-left:.4rem; }
  .avail { font-size:.88rem; color:var(--muted); margin:.1rem 0 .6rem; }
  .feat { list-style:none; padding:0; margin:.2rem 0 .6rem; font-size:.92rem; }
  .feat li { display:grid; grid-template-columns:1.1rem minmax(0,1fr); gap:.35rem; margin:.3rem 0; }
  .feat li .m { color:var(--ok); font-weight:600; }
  .feat li .x { color:var(--warn); font-weight:600; }
  .fit { font-size:.9rem; color:var(--muted); margin:.4rem 0 .8rem; }
  .fit b { color:var(--fg); }
  .shops { margin-top:auto; display:grid; gap:.4rem; }
  .shops a { display:block; text-align:center; text-decoration:none; border:1px solid var(--line); border-radius:9px; padding:.45rem .6rem; font-size:.9rem; background:var(--bg); }
  .shops a:hover { border-color:var(--accent); }
  .shops a.prim { background:var(--accent); border-color:var(--accent); color:#fff; }

  .pcard.wide { display:grid; grid-template-columns:200px minmax(0,1fr); gap:1.1rem; align-items:start; }
  .pcard.wide .imgbox { height:200px; margin:0; }
  .widebody { display:flex; flex-direction:column; min-width:0; }

  .calc .row { display:grid; grid-template-columns:minmax(0,1fr) 260px; gap:.8rem; align-items:center; padding:.5rem 0; border-bottom:1px solid var(--line); }
  .calc .row:last-of-type { border-bottom:0; }
  .calc .row > label { font-size:.93rem; }
  .calc select { width:100%; font:inherit; font-size:.9rem; padding:.3rem .4rem; border:1px solid var(--line); border-radius:8px; background:var(--card); color:var(--fg); }
  .calc .ctl { display:grid; gap:.2rem; }
  .calc input[type=range] { width:100%; }
  .calc .ctl output { font-size:.82rem; color:var(--muted); font-variant-numeric:tabular-nums; }
  .calc .out { display:grid; gap:.6rem; margin-top:.9rem; }
  .calc .out.two { grid-template-columns:1fr 1fr; }
  .calc .out.three { grid-template-columns:repeat(3,minmax(0,1fr)); }
  .calc .out div { background:var(--bg); border-radius:10px; padding:.5rem .7rem; }
  .calc .out b { display:block; font-size:1.25rem; font-weight:600; font-variant-numeric:tabular-nums; }
  .calc .out span { font-size:.8rem; color:var(--muted); }
  .formula { font-family:ui-monospace,SFMono-Regular,Menlo,monospace; font-size:.82rem; background:var(--bg); border-radius:8px; padding:.45rem .6rem; white-space:normal; overflow-wrap:anywhere; }

  .lossbar { margin:.9rem 0 .2rem; }
  .lossbar .track { height:28px; border-radius:6px; background:var(--line); overflow:hidden; display:flex; }
  .lossbar .track i { display:block; height:100%; background:var(--accent); min-width:2px; }
  .lossbar .labs { display:flex; justify-content:space-between; gap:.6rem; font-size:.8rem; color:var(--muted); margin-top:.3rem; }

  figure { margin:1rem 0; }

  .layers { display:grid; gap:6px; max-width:520px; margin:0 auto; }
  .windrow { display:flex; align-items:center; justify-content:space-between; gap:.6rem; font-size:.85rem; color:var(--muted); }
  .layer { margin:0 auto; width:100%; border:1px solid var(--line); background:var(--bg); border-radius:6px; padding:.45rem .7rem; font-size:.85rem; }
  .layer.pad { border-color:var(--accent); }
  .layer.l2 { width:96%; }
  .layer.l3 { width:92%; }
  .layer.l4 { width:88%; }
  .layer.l5 { width:84%; }

  .hbars { display:grid; gap:.9rem; margin:.3rem 0 .2rem; }
  .hrow .hlab { display:flex; flex-wrap:wrap; justify-content:space-between; gap:.1rem .8rem; font-size:.85rem; margin-bottom:.25rem; }
  .hrow .hlab b { font-weight:600; }
  .hrow .hlab span { color:var(--muted); }
  .htrack { height:14px; background:var(--line); border-radius:3px; overflow:hidden; }
  .htrack i { display:block; height:100%; background:var(--accent); }

  .tempscale { margin:.2rem 0 .6rem; }
  .trow { display:grid; grid-template-columns:minmax(0,1.1fr) minmax(0,1fr); gap:.8rem; padding:.5rem .55rem; border-bottom:1px solid var(--line); border-radius:6px; }
  .trow:first-child { border-top:1px solid var(--line); }
  .trow .tt { font-size:.85rem; }
  .trow .tt b { display:block; font-weight:600; font-variant-numeric:tabular-nums; }
  .trow .tp { font-size:.85rem; }
  .trow .tp span { display:block; }
  .trow.tuev .tt, .trow.tuev .tp { color:var(--warn); }
  .trow.active { background:var(--okbg); }
  .tnone { color:var(--muted); }

  fieldset { border:1px solid var(--line); border-radius:10px; padding:.5rem .9rem .8rem; margin:.9rem 0; min-width:0; }
  legend { font-weight:600; padding:0 .4rem; }
  .grp { margin:.6rem 0 .2rem; font-size:.8rem; color:var(--muted); }
  .opt { display:grid; grid-template-columns:1.2rem minmax(0,1fr) auto; gap:.5rem; align-items:baseline; padding:.22rem 0; font-size:.93rem; cursor:pointer; }
  .opt .pr { color:var(--muted); font-variant-numeric:tabular-nums; }
  .sumwrap { margin-top:1rem; padding-top:.9rem; border-top:1px solid var(--line); }
  .sumwrap span { font-size:.85rem; color:var(--muted); }
  .sum { font-size:1.9rem; font-weight:600; font-variant-numeric:tabular-nums; line-height:1.2; }
  .sumsub { font-size:.9rem; color:var(--muted); font-variant-numeric:tabular-nums; }

  blockquote { margin:.7rem 0; padding:0; font-style:italic; }
  blockquote footer { font-style:normal; color:var(--muted); font-size:.85rem; margin-top:.2rem; }

  @media (max-width:640px) {
    .grid2 { grid-template-columns:1fr; }
    .imgbox { height:190px; }
    .pcard.wide { grid-template-columns:1fr; }
    .pcard.wide .imgbox { height:190px; }
    .tablewrap table { font-size:.84rem; }
    .tablewrap th, .tablewrap td { padding:.4rem .35rem; }
    .calc .row { grid-template-columns:1fr; gap:.3rem; }
    .calc .out.three { grid-template-columns:1fr 1fr; }
  }
  @media (max-width:520px) {
    .trow { grid-template-columns:1fr; gap:.15rem; }
  }
</style>
</head>
<body>
<main>
  <a class="back" href="../../index.html">← Zur Übersicht</a>
  <h1>USB-Heizpads für Oberschenkel und Hände</h1>
  <p class="sub">Recherche vom 02.12.2026 · Preise und Verfügbarkeit am 02.12.2026 direkt aus den Shops · für Radpendler mit kurzer oder 3/4-Hose</p>

  <div class="box">
    <h3>Kurz gesagt</h3>
    <ul>
      <li>Ja, es gibt USB-Heizpads für Beine und Hände. Sie kosten 9–43 € und heizen mit 1,7–10 W. Ein Pad, das für den Oberschenkel gemacht ist und ein Prüfzeichen hat, gibt es aber nicht.</li>
      <li>Das eigentliche Problem ist der Fahrtwind. Bei 0 °C und 25 km/h fühlt es sich an wie −6 °C. Ein 5-W-Pad ersetzt dann nur 10–20 % der Wärme, die der Oberschenkel vorne verliert (eigene Rechnung). Zuerst Wind abhalten, z. B. mit Rainlegs für 25,95 €, dann wirkt auch ein Pad darunter.</li>
      <li>Für die Hände wirken Lenkerstulpen (ab 38,99 €) am besten. Winterpendler empfehlen sie fast einhellig. Wer trotzdem Strom will, nimmt einen beheizten Liner mit Heizdraht in den Fingern (ab 104,99 €), kein loses Pad.</li>
      <li>Eine 10.000-mAh-Powerbank reicht für etwa 5 Stunden bei 5 W. Für 2 × 30 Minuten Pendeln am Tag sind das rund 5 Tage pro Ladung (eigene Rechnung). Trag sie innen, dann bleibt sie warm.</li>
      <li>Leg ein Pad nie direkt auf die Haut. Viele Pads werden 55–65 °C heiß und haben keine Abschaltautomatik. Der TÜV-Verband warnt. Schon ab etwa 44 °C auf der Haut kann bei mehrstündiger Einwirkung Gewebe geschädigt werden.</li>
    </ul>
  </div>
  <p class="note">Deine Lenz Heat Pants laufen nicht an einer Powerbank. Der Akku liefert 3,7 V über Druckknöpfe, und die Heizstufen sitzen im Akku. Der günstigste Ersatzakku bleibt das <a href="../26.11.27_heizhose_akku_ersatz_groesse_m/bericht.html">Heat Pack 2.0</a> für 126,05 €.</p>

  <h2>Die Reihenfolge, die wirkt</h2>
  <figure>
    <div class="layers" role="img" aria-label="Querschnitt durch den Oberschenkel mit fünf Schichten von der Haut nach außen und Fahrtwind von vorne">
      <div class="windrow"><span>Fahrtwind 25 km/h</span><svg width="64" height="22" viewBox="0 0 64 22" aria-hidden="true"><g fill="none" stroke="var(--fg)" stroke-width="1.2"><path d="M62 4 L20 4 M62 11 L20 11 M62 18 L20 18"></path><path d="M20 4 L26 1 M20 11 L26 8 M20 18 L26 15"></path></g></svg></div>
      <div class="layer l1">Winddichte Schicht vorne (z. B. Rainlegs)</div>
      <div class="layer l2">Kurze oder 3/4-Hose</div>
      <div class="layer l3 pad">Heizpad, nie direkt auf der Haut</div>
      <div class="layer l4">Unterhose (z. B. Lenz Heat Pants)</div>
      <div class="layer l5">Haut</div>
    </div>
  </figure>
  <p>Zuerst Wind abhalten. In der r/Fahrrad-Diskussion zu kalten Oberschenkeln empfiehlt niemand ein Heizpad. Die Antworten sind Beinlinge, Rainlegs, winddichte Regenhose, Winter-MTB-Shorts.</p>
  <p>Dann, falls nötig, ein Pad darunter.</p>
  <p>Rumpf warm halten hilft auch den Händen. Mehr dazu im Abschnitt Hände.</p>

  <h3>Windschutz für kurze und 3/4-Hosen</h3>
  <p>Winddichte 3/4-Hosen gibt es gerade kaum zu kaufen. Was übrig bleibt, schnallst du über deine kurze Hose.</p>

  <div class="pcard wide">
    <div class="imgbox"><img src="@@IMG:img_F1_rainlegs.jpg@@" alt="Rainlegs Regenschutz, zwei Beinbahnen an einem Hüftgurt"></div>
    <div class="widebody">
      <span class="badge top">Passt am besten</span>
      <div class="pname">Rainlegs Regenschutz<small>Zwei winddichte Beinbahnen an einem Hüftgurt, nur vorne, hinten offen</small></div>
      <div class="pricebig">25,95 €<span class="old">UVP 34,95 €</span></div>
      <div class="avail">Rose: geringer Bestand · rad-spannerei.de 35,00 €</div>
      <ul class="feat">
        <li><span class="m">✓</span><span>deckt genau die Vorderseite von Oberschenkel und Knie</span></li>
        <li><span class="m">✓</span><span>über jeder kurzen oder 3/4-Hose, auch über einer Heizunterhose</span></li>
        <li><span class="m">✓</span><span>wind- und wasserdichtes Ripstop-Nylon mit PU-Beschichtung (5000 mbar), 140 g</span></li>
        <li><span class="m">✓</span><span>hinten offen, dadurch weniger Schwitzen; Größen XS–XL</span></li>
        <li><span class="x">✗</span><span>gemacht gegen Regen, isoliert selbst nicht. Wärme kommt nur von dem, was darunter liegt.</span></li>
      </ul>
      <p class="fit"><b>Passt, wenn …</b> du kurz fahren willst und nur der Fahrtwind vorne stört. Ein Pad passt darunter.</p>
      <div class="shops">
        <a class="prim" href="https://rosebikes.de/de/p/rainlegs-rainlegs-regenschutz-224540" target="_blank" rel="noopener">Rose · 25,95 €</a>
      </div>
    </div>
  </div>

  <h3>Andere Wege</h3>
  <div class="box tablewrap">
    <table>
      <thead><tr><th>Produkt</th><th>Preis</th><th>Deckt</th><th>Stand am 02.12.</th></tr></thead>
      <tbody>
        <tr>
          <td><a href="https://rosebikes.de/de/p/vaude-mens-drop-34-pants-regenhose-2672988" target="_blank" rel="noopener">Vaude Men's Drop ¾ Pants</a> (Überhose, Ceplex-Active-Membran, 200 g)</td>
          <td>69,95 € (UVP 85,00 €)</td>
          <td>ganzes Bein bis unters Knie</td>
          <td>Rose: ausverkauft, Bergfreunde: nicht mehr lieferbar</td>
        </tr>
        <tr>
          <td><a href="https://biker-boarder.de/gorewear/3164846.html" target="_blank" rel="noopener">GOREWEAR Shield Windstopper Knielinge</a> (82 g)</td>
          <td>28,90 € (UVP 49,95 €)</td>
          <td>Knie und unteres Stück Oberschenkel</td>
          <td>laut Shop-Daten ausverkauft</td>
        </tr>
        <tr>
          <td><a href="https://www.bikepalast.com/bekleidung/accessoires/aermlinge-beinlinge/knieling-cube-blackline.html" target="_blank" rel="noopener">Cube Blackline Knieling</a> (Windschutz-Patch am Knie)</td>
          <td>ab 20,97 €</td>
          <td>Knie</td>
          <td>Verfügbarkeit im Shop prüfen</td>
        </tr>
      </tbody>
    </table>
  </div>
  <p>Knielinge halten das Knie warm, den Oberschenkel nicht. Eine winddichte 3/4-Hose mit Windstopper-Front (früher z. B. GORE C5 3/4) gibt es nicht mehr. Gore Oxygen 3/4 und Castelli Sorpasso RoS Knicker sind ausverkauft. Winddichte Fronten gibt es heute fast nur an langen Hosen, etwa Craft SubZ Wind Bib Tights C3 für 119,95 €. Und lang willst du nicht.</p>

  <h2>Pads für den Oberschenkel</h2>
  <p>Ein USB-Pad speziell für den Oberschenkel gibt es nur einmal, ohne Bewertungen. Die anderen sind Knie- oder Allzweck-Pads, die du umfunktionierst.</p>

  <div class="grid2">
    <div class="pcard">
      <span class="badge top">Am besten passend</span>
      <div class="imgbox"><img src="@@IMG:img_A9_usb_hueft_oberschenkel_wickel.jpg@@" alt="Wilgure USB-Heizwickel für Hüfte und Oberschenkel"></div>
      <div class="pname">Wilgure USB-Heizwickel für Hüfte und Oberschenkel<small>Neopren-Wickel mit Klettgurten um Taille und Oberschenkel, USB 5 V</small></div>
      <div class="pricebig">42,69 €</div>
      <div class="avail">Amazon: auf Lager</div>
      <ul class="feat">
        <li><span class="m">✓</span><span>einziges USB-Pad, das ausdrücklich Hüfte bis Oberschenkel abdeckt</span></li>
        <li><span class="m">✓</span><span>3 Stufen: 46 / 57 / 65 °C, Taste am Band</span></li>
        <li><span class="m">✓</span><span>hält mit Klettgurten statt Gummiband</span></li>
        <li><span class="x">✗</span><span>keine Wattangabe, keine Bewertungen, keine Abschaltautomatik genannt</span></li>
        <li><span class="x">✗</span><span>alle 3 Stufen liegen über 44 °C. Nur über Stoff tragen.</span></li>
      </ul>
      <p class="fit"><b>Passt, wenn …</b> du ein Teil willst, das genau auf dem Oberschenkel sitzt, und es über der Unterhose trägst.</p>
      <div class="shops">
        <a class="prim" href="https://www.amazon.de/dp/B0HR587JXD" target="_blank" rel="noopener">Amazon · 42,69 €</a>
      </div>
    </div>

    <div class="pcard">
      <span class="badge alt">Günstig</span>
      <div class="imgbox"><img src="@@IMG:img_A2_lngjin_kniebandage.jpg@@" alt="LNGJIN USB-Kniebandage 56 × 24,5 cm"></div>
      <div class="pname">LNGJIN USB-Kniebandage 56 × 24,5 cm<small>Heizbandage mit Klettverschluss, 6 W, USB</small></div>
      <div class="pricebig">15,59 €</div>
      <div class="avail">Amazon: auf Lager</div>
      <ul class="feat">
        <li><span class="m">✓</span><span>6 W, 3 Stufen 45 / 55 / 65 °C</span></li>
        <li><span class="m">✓</span><span>56 cm lang. Das reicht, um sie oben um den Oberschenkel zu legen (eigene Einschätzung; Hersteller nennt sie Kniebandage).</span></li>
        <li><span class="m">✓</span><span>Steuerkabel 28 cm</span></li>
        <li><span class="x">✗</span><span>3,6 von 5 Sternen (12 Bewertungen); ein Käufer bekam ein defektes Teil, ein anderer spürt die Wärme erst nach 10 Minuten</span></li>
      </ul>
      <p class="fit"><b>Passt, wenn …</b> du das Prinzip erst mal für 16 € ausprobieren willst.</p>
      <div class="shops">
        <a class="prim" href="https://www.amazon.de/dp/B0FNJT2X3V" target="_blank" rel="noopener">Amazon · 15,59 €</a>
      </div>
    </div>
  </div>

  <h3>Weitere Pads</h3>
  <div class="box tablewrap">
    <table>
      <thead><tr><th>Produkt</th><th>Preis</th><th>Leistung</th><th>Temperatur</th><th>Größe</th><th>Haken</th></tr></thead>
      <tbody>
        <tr>
          <td><a href="https://www.amazon.de/dp/B0D5GFY6XH" target="_blank" rel="noopener">Thermrup Heizpad mit Gummibändern</a></td>
          <td>34,85 €</td>
          <td>1,67 W (1667 mW), 5 V</td>
          <td>bis 60 °C, 3 Stufen</td>
          <td>14 × 23 cm, 200 g</td>
          <td>4,3★ (22); Käufer: Gummiband zu kurz, Stufe 3 auf der Haut zu heiß; nur noch 5 auf Lager</td>
        </tr>
        <tr>
          <td><a href="https://www.amazon.de/dp/B0HKN926G9" target="_blank" rel="noopener">Rvluw 4 Kohlefaser-Pads</a></td>
          <td>14,69 €</td>
          <td>5 W, 5 V/2 A</td>
          <td>40–45 °C</td>
          <td>je 6 × 20 cm</td>
          <td>keine Gurte, nicht waschbar, nur noch 2 auf Lager</td>
        </tr>
        <tr>
          <td><a href="https://www.amazon.de/dp/B0HLPWDJY7" target="_blank" rel="noopener">Ejoyous Pads zum Einnähen</a></td>
          <td>20,01 € (2 Stück)</td>
          <td>keine Angabe</td>
          <td>keine Angabe</td>
          <td>je 11 × 7 cm</td>
          <td>zum Einnähen in eine Hosentasche, keine Temperaturangabe</td>
        </tr>
      </tbody>
    </table>
  </div>

  <details>
    <summary>Was rausgefallen ist</summary>
    <ul>
      <li><a href="https://www.amazon.de/dp/B078NCMJGL" target="_blank" rel="noopener">Walfront USB-Heizpad</a>, 15,50 €: Hersteller nennt 20–40 Minuten Aufheizzeit, 3,5 W. Auf einem 20-Minuten-Weg kommt kaum Wärme an.</li>
      <li><a href="https://www.amazon.de/dp/B0BGWXW82B" target="_blank" rel="noopener">Tiiyee Mini-Heizgürtel</a>, 8,99 €: 2,9 von 5 Sternen (48). Käufer: „Absolut nicht brauchbar, Miniklein, Taschentuchgröße“.</li>
      <li><a href="https://glovii.com/de/product.php?model=GB1U" target="_blank" rel="noopener">Glovii Heizgürtel GB1U</a>, 79,00 €: gute Angaben (5 W, 34/39/44 °C, 20/14/7 h an 10.000 mAh), aber der Klettverschluss beginnt bei 70 cm Umfang. Für den Oberschenkel zu weit, als Nierenwärmer gut.</li>
      <li><a href="https://glovii.com/de/product.php?model=GP1" target="_blank" rel="noopener">Glovii Heizhose GP1</a>, 149,00 €: Heizzonen an Knien und Lendenbereich, aber eine lange Hose.</li>
      <li><a href="https://glovii.com/de/product.php?model=GB4G" target="_blank" rel="noopener">Glovii Heizkissen GB4G</a>, 29,00 €, 10 W: erst ab 16.12.2026 wieder lieferbar.</li>
      <li>Woolala Beinwärmer: nur Netzbetrieb 230 V, nichts fürs Rad.</li>
    </ul>
  </details>

  <h2>Wie lange hält die Powerbank?</h2>
  <div class="box calc" id="laufzeit">
    <h3>Laufzeit-Rechner</h3>
    <div class="row">
      <label for="pb">Powerbank</label>
      <select id="pb">
        <option value="5000">5.000 mAh</option>
        <option value="10000" selected>10.000 mAh</option>
        <option value="20000">20.000 mAh</option>
        <option value="26800">26.800 mAh</option>
      </select>
    </div>
    <div class="row">
      <label for="padw">Pad</label>
      <select id="padw">
        <option value="1.67">Thermrup 1,67 W</option>
        <option value="5">Glovii-Gürtel 5 W</option>
        <option value="5" selected>Rvluw 5 W</option>
        <option value="6">LNGJIN 6 W</option>
        <option value="10">Tiiyee 10 W</option>
        <option value="10">Zwei Pads à 5 W = 10 W</option>
      </select>
    </div>
    <div class="row">
      <label for="cold">Wo trägst du die Powerbank</label>
      <select id="cold">
        <option value="1" selected>innen am Körper (100 %)</option>
        <option value="0.83">außen bei 0 °C (83 %)</option>
        <option value="0.66">außen bei −10 °C (66 %)</option>
      </select>
    </div>
    <div class="row">
      <label for="mins">Fahrzeit pro Tag in Minuten</label>
      <div class="ctl">
        <input type="range" id="mins" min="10" max="120" step="5" value="60">
        <output id="minsout" for="mins">60 min</output>
      </div>
    </div>
    <div class="out two">
      <div><span>Laufzeit am Stück</span><b id="hours">5,2 h</b></div>
      <div><span>Pendeltage pro Ladung</span><b id="days">5,2</b></div>
    </div>
    <p class="formula">Laufzeit h = mAh × 3,7 / 1000 × 0,7 × Kältefaktor / Watt<br>Pendeltage = Laufzeit h × 60 / Minuten pro Tag</p>
    <p class="note">Die Zelle in der Powerbank hat 3,7 V. Beim Umwandeln auf 5 V gehen 25–40 % verloren (Anker: 60–75 % der aufgedruckten Kapazität kommen an), deshalb 70 %. Kältewerte: <a href="sources/C_batteryuniversity_discharge.md">Battery University</a>. Zur Gegenprobe gibt Glovii für seinen 5-W-Gürtel 7 h an 10.000 mAh an.</p>
    <p class="note">Viele Powerbanks schalten bei kleinem Strom ab. Bei Nitecore liegt die Grenze bei 60 mA. Ein 5-W-Pad zieht etwa 1 A, das ist kein Problem.</p>
  </div>

  <h2>Was bringt ein 5-W-Pad?</h2>
  <p>Wie viel Wärme verliert die Vorderseite eines Oberschenkels im Fahrtwind, und wie viel davon ersetzt ein Pad? Die Rechnung ist grob, zeigt aber die Größenordnung.</p>
  <div class="box calc" id="waerme">
    <h3>Wärme-Rechner</h3>
    <div class="row">
      <label for="kmh">Tempo</label>
      <div class="ctl">
        <input type="range" id="kmh" min="10" max="30" step="1" value="20">
        <output id="kmhout" for="kmh">20 km/h</output>
      </div>
    </div>
    <div class="row">
      <label for="luft">Lufttemperatur</label>
      <div class="ctl">
        <input type="range" id="luft" min="-10" max="10" step="1" value="0">
        <output id="luftout" for="luft">0 °C</output>
      </div>
    </div>
    <div class="row">
      <label for="clo">Was du am Bein trägst</label>
      <select id="clo">
        <option value="0">nackt</option>
        <option value="0.15">dünne Hose oder Tight, windstill</option>
        <option value="0.075" selected>dünne Tight im Fahrtwind (Annahme: halbe Isolation)</option>
        <option value="0.24">dicke Hose, winddicht (Annahme: volle Isolation bleibt)</option>
      </select>
    </div>
    <div class="row">
      <label for="heatpad">Pad</label>
      <select id="heatpad">
        <option value="0">kein Pad</option>
        <option value="1.67">Thermrup 1,67 W</option>
        <option value="5" selected>5 W</option>
        <option value="6">LNGJIN 6 W</option>
        <option value="10">zwei 5-W-Pads, 10 W</option>
      </select>
    </div>
    <div class="row">
      <label for="area">Fläche</label>
      <select id="area">
        <option value="0.06" selected>0,06 m², freier Streifen vorne</option>
        <option value="0.09">0,09 m², ganze Vorderseite</option>
      </select>
    </div>
    <div class="out three">
      <div><span>Wärmeverlust pro Bein</span><b id="loss">38,6 W</b></div>
      <div><span>davon ersetzt das Pad</span><b id="share">13 %</b></div>
      <div><span>wärmer unter dem Pad, grob</span><b id="plus">+3,9 Grad</b></div>
    </div>
    <div class="lossbar">
      <div class="track"><i id="padfill" style="width:13%"></i></div>
      <div class="labs"><span>Pad <span id="padlabel">5,0 W</span></span><span>Fahrtwind nimmt den Rest</span></div>
    </div>
    <p class="formula">v = kmh / 3,6<br>h_c = 12,1 × √v (W/m²K, ISO 7730)<br>R = clo × 0,155 + 1 / h_c (m²K/W)<br>Verlust = (30 − Luft) / R × Fläche<br>Anteil = Pad / Verlust × 100<br>plus = Pad / Fläche × R</p>
    <p>Bei 20 km/h und 0 °C ersetzt ein 5-W-Pad 10–20 % von dem, was der Oberschenkel vorne verliert. Eine dicke, winddichte Schicht statt einer dünnen Tight im Wind spart dagegen knapp 14 W pro Bein, so viel wie fast drei 5-W-Pads.</p>
    <p>Trotzdem spürst du das Pad. Unter ihm wird es grob 4–6 Grad wärmer, und genau das fühlt sich angenehm an. Mit Windschutz darüber wirkt es am stärksten.</p>
    <p class="note"><b>So ist gerechnet.</b> Wärmeübergang im Wind nach <a href="sources/C_iso7730_hc_formel.md">ISO 7730</a> (h = 12,1 · √v), Kleidungswerte in clo nach ASHRAE 55 / ISO 9920 (dünne Hose 0,15 gemessen, dicke Hose 0,24 gemessen, <a href="sources/C_whetherwear_clo_legwear.md">clo-Tabelle</a>), 1 clo = 0,155 m²K/W. Hauttemperatur fest 30 °C. Wie viel Isolation eine dünne Tight im Wind verliert, hängt laut einer <a href="sources/C_epmc_havenith_wind_meta.md">Meta-Analyse</a> vor allem an der Luftdurchlässigkeit des Stoffs; die Hälfte ist meine Annahme. Strahlung und Schweiß fehlen, der echte Verlust ist also höher. Eine <a href="sources/C_epmc_defraeye_cyclist_chct.md">Radsport-Simulation</a> zeigt, dass die Beine im Fahrtwind zu den Stellen gehören, die am meisten Wärme abgeben.</p>
  </div>

  <h2>Hände</h2>
  <p>Für die Hände gibt es lose USB-Pads zum Einlegen, aber nur ohne Marke und ohne Angaben. Besser wirken Lenkerstulpen oder ein dünner Heiz-Liner mit Draht in den Fingern.</p>

  <div class="grid2">
    <div class="pcard">
      <span class="badge top">Ohne Strom</span>
      <div class="imgbox"><img src="@@IMG:img_D_barmitts_mountain.jpg@@" alt="Bar Mitts Mountain Lenkerstulpen aus Neopren"></div>
      <div class="pname">Bar Mitts Mountain Lenkerstulpen<small>Neopren-Lenkerstulpen für gerade Lenker, Loch für Lenkerendspiegel</small></div>
      <div class="pricebig">81,60 €</div>
      <div class="avail">Amazon: nur noch 17 auf Lager</div>
      <ul class="feat">
        <li><span class="m">✓</span><span>wasser- und winddicht laut Hersteller, geschlossenzelliges Neopren</span></li>
        <li><span class="m">✓</span><span>passt über größere Winterhandschuhe, bleibt offen und steif</span></li>
        <li><span class="m">✓</span><span>4,3 von 5 Sternen (91)</span></li>
        <li><span class="m">✓</span><span>kein Akku, kein Kabel</span></li>
        <li><span class="x">✗</span><span>teuer; günstiger: ROCKBROS Neopren 38,99 € (3,5★ bei 35 Bewertungen)</span></li>
      </ul>
      <p class="fit"><b>Passt, wenn …</b> du einen geraden Lenker hast und kalte Finger los sein willst.</p>
      <div class="shops">
        <a class="prim" href="https://www.amazon.de/dp/B078NJK33V" target="_blank" rel="noopener">Amazon · 81,60 €</a>
        <a href="https://www.amazon.de/dp/B0BFDWS17K" target="_blank" rel="noopener">ROCKBROS bei Amazon · 38,99 €</a>
      </div>
    </div>

    <div class="pcard">
      <span class="badge alt">Mit Akku</span>
      <div class="imgbox"><img src="@@IMG:img_B_savior_s13.jpg@@" alt="Savior Heat S13 beheizte Unterziehhandschuhe"></div>
      <div class="pname">Savior Heat S13 beheizte Unterziehhandschuhe<small>Dünner Liner mit Akku in der Stulpe, 7,4 V / 2.200 mAh</small></div>
      <div class="pricebig">104,99 €<span class="old">139,99 €</span></div>
      <div class="avail">Einzelne Größen ausverkauft, Verfügbarkeit im Shop prüfen</div>
      <ul class="feat">
        <li><span class="m">✓</span><span>heizt Handrücken und Finger</span></li>
        <li><span class="m">✓</span><span>3 Stufen: niedrig 37,8–45 °C ca. 8 h, mittel 50–55 °C ca. 4 h, hoch 60–65,6 °C ca. 2,5 h (Hersteller)</span></li>
        <li><span class="m">✓</span><span>2 Akkus dabei, kein Kabel zur Jacke</span></li>
        <li><span class="x">✗</span><span>nicht winddicht. Braucht einen winddichten Handschuh darüber, eine Nummer größer.</span></li>
      </ul>
      <p class="fit"><b>Passt, wenn …</b> du Strom an den Fingern willst und das Konzept erst günstig testen möchtest.</p>
      <div class="shops">
        <a class="prim" href="https://saviorheat.de/products/s13-beheizbare-innen-handschuhe" target="_blank" rel="noopener">Savior Heat · 104,99 €</a>
      </div>
    </div>
  </div>

  <h3>Heiz-Liner und Einlagen im Vergleich</h3>
  <div class="box tablewrap">
    <table>
      <thead><tr><th>Modell</th><th>Preis</th><th>Wärme sitzt</th><th>Akku</th><th>Laufzeit</th><th>Haken</th></tr></thead>
      <tbody>
        <tr>
          <td><a href="https://www.amazon.de/dp/B0G8HMST12" target="_blank" rel="noopener">Einlege-Pad 2-in-1</a> (Amazon, ohne Marke)</td>
          <td>8,84 €</td>
          <td>wo du es hinlegst</td>
          <td>Powerbank 5 V/2 A über Kabel</td>
          <td>keine Angabe</td>
          <td>keine Watt-, °C- oder Prüfangabe</td>
        </tr>
        <tr>
          <td><a href="https://saviorheat.de/products/s13-beheizbare-innen-handschuhe" target="_blank" rel="noopener">Savior Heat S13</a></td>
          <td>104,99 €</td>
          <td>Handrücken + Finger</td>
          <td>7,4 V, 2.200 mAh, in der Stulpe</td>
          <td>8 / 4 / 2,5 h</td>
          <td>nicht winddicht</td>
        </tr>
        <tr>
          <td><a href="https://glovii.com/de/product.php?model=GLB" target="_blank" rel="noopener">Glovii GLB</a></td>
          <td>159,00 €</td>
          <td>alle Finger</td>
          <td>7,4 V, 2.100 mAh, Kabel zur Jackentasche</td>
          <td>6 / 4 / 2 h bei 34 / 39 / 44 °C</td>
          <td>320 g mit Akku</td>
        </tr>
        <tr>
          <td><a href="https://www.beheizte-kleidung.de/elektrische-unterziehhandschuhe-pro-dual-heating.html" target="_blank" rel="noopener">BERTschat PRO Dual Heating</a></td>
          <td>189,95 €</td>
          <td>Fingerspitzen, Handrücken und Handfläche</td>
          <td>7,4 V, 2.200 mAh, 2 Akkus</td>
          <td>bis 8 h</td>
          <td>TÜV Rheinland geprüft; nicht wind- und wasserdicht (Kunde)</td>
        </tr>
        <tr>
          <td><a href="https://sportfits.de/produkte/therm-ic-thin-ultra-heat-liner-gloves" target="_blank" rel="noopener">Therm-ic Thin Ultra Heat Liner</a></td>
          <td>200,15 € (UVP 249,95 €)</td>
          <td>Fingerspitzen</td>
          <td>3,7 V, 3.600 mAh</td>
          <td>7,5 / 3,5 / 2 h</td>
          <td>Akku wirkt wuchtig (Bergzeit)</td>
        </tr>
        <tr>
          <td><a href="https://www.thermopad.de/produkte/handwaermer/" target="_blank" rel="noopener">Thermopad Handwärmer</a> (chemisch)</td>
          <td>1,99 € UVP pro Stück</td>
          <td>wo du es hinlegst</td>
          <td>kein Akku</td>
          <td>ca. 12 h</td>
          <td>Einweg</td>
        </tr>
      </tbody>
    </table>
  </div>
  <p class="note">2–7 W pro Hand. Das hält eine gut eingepackte Hand warm, eine eiskalte Hand im Fahrtwind wärmt es kaum auf.</p>

  <div class="box">
    <h3>Rumpf warm = Finger warm</h3>
    <div class="hbars" role="img" aria-label="Fingertemperatur nach drei Stunden bei minus 25 Grad in vier Bedingungen">
      <div class="hrow">
        <div class="hlab"><b>Bedingung 1</b><span>34,9 °C, Fingerfertigkeit 0 % weniger</span></div>
        <div class="htrack"><i style="width:99.7%"></i></div>
      </div>
      <div class="hrow">
        <div class="hlab"><b>Bedingung 2</b><span>31,2 °C, Fingerfertigkeit 0 % weniger</span></div>
        <div class="htrack"><i style="width:89.1%"></i></div>
      </div>
      <div class="hrow">
        <div class="hlab"><b>Bedingung 3</b><span>18,3 °C, Fingerfertigkeit 26 % weniger</span></div>
        <div class="htrack"><i style="width:52.3%"></i></div>
      </div>
      <div class="hrow">
        <div class="hlab"><b>Bedingung 4</b><span>12,1 °C, Fingerfertigkeit 39 % weniger</span></div>
        <div class="htrack"><i style="width:34.6%"></i></div>
      </div>
    </div>
    <p>Im Kältelabor saßen 8 Männer 3 Stunden bei −25 °C. Wenn der Rumpf genug Wärme bekam, blieben die Finger fast 35 °C warm. Die Probanden saßen still, auf dem Rad ist es anders. Als Hinweis taugt es. Eine Heizweste kann kalten Fingern mehr helfen als ein dickerer Handschuh. <a href="sources/C_epmc_11356812_torso_heating_haende.md">J Appl Physiol 2001 (PubMed 11356812)</a>.</p>
    <p>Eine zweite Studie (−2,2 °C, 12 Männer) fand weniger kalte Hände und Füße mit Rumpfheizung (<a href="sources/C_epmc_37245814_torso_heating.md">Sci Total Environ 2023, PubMed 37245814</a>). Eine Heizweste auf der Thermopuppe brauchte bei 0 °C 5 W, bei −10 °C 13 W (<a href="sources/C_epmc_19901001_heizweste_manikin.md">PubMed 19901001</a>).</p>
  </div>

  <details>
    <summary>Was Winterpendler sagen</summary>
    <blockquote>„I was using big thick Kombi mittens, and still getting cold fingers and thumbs. A couple of weeks ago, I switched to Pogies, and they are so much more effective. Nice and toasty in -16C.“<footer>bikeonychus, r/wintercycling</footer></blockquote>
    <blockquote>„If heated gloves get too hot then hands sweat. Wet gloves freeze.“<footer>info2manage</footer></blockquote>
    <blockquote>„Never had luck with heated gloves... they're very expensive and all seem to have some annoying flaw (bad battery, don't get warm enough, not durable, etc.).“<footer>treemoustache</footer></blockquote>
    <blockquote>„the last set I bought were like 9 quid for a rectangular heat pad and wires to run up your legs. Bought the same last year and worked all winter turning them on when I was proper cold.“<footer>Pegs_on_GhostiesNips, r/MotoUK. Billige Bein-Pads können also einen Winter halten.</footer></blockquote>
  </details>

  <h2>Wie heiß ist zu heiß?</h2>
  <div class="box calc" id="skala">
    <div class="tempscale">
      <div class="trow tuev" data-max="44">
        <div class="tt"><b>44 °C</b><span>Haut: 6 h bis Verbrennung 3. Grades. TÜV-Grenze: ab hier ist bei mehrstündiger Einwirkung Gewebeschaden möglich.</span></div>
        <div class="tp"><span>Glovii-Gürtel, höchste Stufe 44 °C</span></div>
      </div>
      <div class="trow" data-max="45">
        <div class="tt"><b>45 °C</b><span>Haut: 3 h bis Verbrennung 3. Grades</span></div>
        <div class="tp"><span>Rvluw, höchste Stufe 45 °C</span></div>
      </div>
      <div class="trow" data-max="50">
        <div class="tt"><b>50 °C</b><span>Haut: 5 min bis Verbrennung 3. Grades</span></div>
        <div class="tp"><span>Walfront, höchste Stufe 50 °C</span></div>
      </div>
      <div class="trow" data-max="55">
        <div class="tt"><b>55 °C</b><span>Haut: 30 s bis Verbrennung 3. Grades</span></div>
        <div class="tp"><span class="tnone">kein Pad in dieser Liste</span></div>
      </div>
      <div class="trow" data-max="60">
        <div class="tt"><b>60 °C</b><span>Haut: 5 s bis Verbrennung 3. Grades</span></div>
        <div class="tp"><span>Thermrup, höchste Stufe 60 °C</span></div>
      </div>
      <div class="trow" data-max="65">
        <div class="tt"><b>65 °C</b><span>Haut: 2 s bis Verbrennung 3. Grades</span></div>
        <div class="tp"><span>LNGJIN, höchste Stufe 65 °C</span><span>Wilgure, höchste Stufe 65 °C</span><span>Savior S13, höchste Stufe 65,6 °C</span></div>
      </div>
      <div class="trow" data-max="70">
        <div class="tt"><b>70 °C</b><span>Haut: 1 s bis Verbrennung 3. Grades</span></div>
        <div class="tp"><span class="tnone">kein Pad in dieser Liste</span></div>
      </div>
    </div>
    <div class="row">
      <label for="temp">Temperatur am Pad</label>
      <div class="ctl">
        <input type="range" id="temp" min="40" max="70" step="1" value="55">
        <output id="tempout" for="temp">55 °C</output>
      </div>
    </div>
    <p id="temptext" style="margin:.7rem 0 0"></p>
  </div>
  <p>Die Tabelle gilt für heißes Wasser. Ein trockenes Pad durch Stoff wirkt schwächer, aber Druck und jeden Tag dieselbe Stelle machen es schlimmer.</p>
  <p>Brechen Heizdrähte, wird die Stelle heißer als vorgesehen (TÜV). Ein Pad mit plötzlich heißer Stelle nicht mehr benutzen.</p>
  <p>CE ist eine Erklärung des Herstellers. GS-Zeichen oder TÜV-Prüfzeichen bedeuten eine unabhängige Prüfung (Norm DIN EN 60335-2-17). Unter den Pads hier hat keins ein solches Zeichen auf der Seite; der BERTschat-Liner ist TÜV-Rheinland-geprüft.</p>

  <div class="box">
    <h3>Rückruf</h3>
    <p>Im November 2026 wurden OCOOPA-Akku-Handwärmer in Deutschland zurückgerufen (Modelle UT3201, UT3053, UT4102, UT3056, UT3042, UT3043, UT3057), weil der Akku überhitzen und brennen kann. In den USA waren es im Juli 1,5 Millionen Geräte: 1.480 Meldungen, 15 Brände, 350 Verbrennungen, ein Todesfall. <a href="https://www.imtest.de/haus-garten/brandgefahr-in-der-jackentasche-ocoopa-handwaermer-zurueckgerufen-elektrische/658756" target="_blank" rel="noopener">Rückruf in Deutschland (imtest)</a>, <a href="https://cpsc.gov/Recalls/2026/OCOOPA-Direct-Recalls-1-5-Million-Rechargeable-Hand-Warmers-Due-to-Risk-of-Serious-Injury-or-Death-from-Fire-and-Burn-Hazards-One-Death-Reported-Imported-by-Shenzhen-Street-Cat-Technology" target="_blank" rel="noopener">Rückruf in den USA (CPSC)</a>.</p>
  </div>

  <h2>Sicher tragen</h2>
  <ol>
    <li>Pad auf die Unterhose oder Hose legen, nie auf die Haut.</li>
    <li>Mit der niedrigsten Stufe anfangen (TÜV).</li>
    <li>Erst nach 5–10 Minuten Fahrt einschalten, bergauf aus.</li>
    <li>Powerbank in die Innentasche, Kabel unter der Jacke, weg von Kette und Speichen.</li>
    <li>Nasse Stecker nicht verbinden.</li>
    <li>Powerbank aus der Kälte erst warm werden lassen, dann laden, nicht unbeaufsichtigt oder nachts auf dem Bett.</li>
    <li>Nach dem Winter Pad und Kabel ansehen. Tote Zone oder heiße Stelle, weg damit.</li>
  </ol>

  <details>
    <summary>Geht die Lenz-Hose an der Powerbank?</summary>
    <div class="tablewrap">
      <table>
        <thead><tr><th>Gerät</th><th>Powerbank?</th><th>Warum</th></tr></thead>
        <tbody>
          <tr><td>Lenz Heat Pants mit rcB 1200/1800/2000 oder Heat Pack 2.0</td><td>Nein</td><td>Akku liefert 3,7 V über Druckknöpfe; Stufen und Schutz sitzen im Akku; Lenz verkauft nur ein USB-Ladegerät, kein Betriebskabel; kein Fremdakku gefunden</td></tr>
          <tr><td>Alpenheat AJ6 / AJ34</td><td>Nein</td><td>7,4-V-Akku, USB-C nur zum Laden</td></tr>
          <tr><td>Glovii-Muff GF41, Poncho GU1G</td><td>Ja</td><td>ausdrücklich für Powerbank gebaut</td></tr>
          <tr><td>Billige 7,4-V-Heizweste (Hohlstecker)</td><td>Mit Einschränkung</td><td>9-V-PD-Kabel (z. B. Penitue 9,99 €, 1,48-fache Leistung, kein Schutz) oder Powerbank mit 7,4-V-Ausgang (Hecusma 20.000 mAh, 39,89 €)</td></tr>
        </tbody>
      </table>
    </div>
    <p>An 5 V statt 3,7 V würde die Lenz-Hose die 1,83-fache Leistung bekommen, ohne Stufen und ohne Schutz. Der günstigste saubere Weg bleibt das <a href="https://sportfits.eu/products/lenz-heat-pack-2.0-usb-c" target="_blank" rel="noopener">Heat Pack 2.0 für 126,05 € bei SportFits</a>. Das <a href="https://www.amazon.de/dp/B0FNMNXJNN" target="_blank" rel="noopener">Penitue 9-V-Kabel</a> und die <a href="https://www.amazon.de/dp/B0FDGD4XFX" target="_blank" rel="noopener">Hecusma-Powerbank</a> sind die genannten Beispiele.</p>
  </details>

  <h2>Dein Paket zusammenstellen</h2>
  <div class="box calc" id="kosten">
    <h3>Kosten-Baukasten</h3>
    <p>Hak an, was du kaufen würdest. Die Summe zählt mit.</p>
    <fieldset>
      <legend>Beine</legend>
      <p class="grp">Windschutz</p>
      <label class="opt"><input type="radio" name="wind" value="0"><span>keiner</span><span class="pr">0 €</span></label>
      <label class="opt"><input type="radio" name="wind" value="25.95" checked><span>Rainlegs</span><span class="pr">25,95 €</span></label>
      <label class="opt"><input type="radio" name="wind" value="20.97"><span>Cube Knieling</span><span class="pr">20,97 €</span></label>
      <p class="grp">Pad</p>
      <label class="opt"><input type="checkbox" name="pad" data-price="42.69"><span>Wilgure</span><span class="pr">42,69 €</span></label>
      <label class="opt"><input type="checkbox" name="pad" data-price="15.59" checked><span>LNGJIN</span><span class="pr">15,59 €</span></label>
      <label class="opt"><input type="checkbox" name="pad" data-price="34.85"><span>Thermrup</span><span class="pr">34,85 €</span></label>
      <label class="opt"><input type="checkbox" name="pad" data-price="14.69" data-set="1"><span>Rvluw, 4 Pads</span><span class="pr">14,69 €</span></label>
      <label class="opt"><input type="checkbox" id="both" checked><span>×2 für beide Beine (Pad-Preis doppelt)</span><span class="pr"></span></label>
    </fieldset>
    <fieldset>
      <legend>Hände</legend>
      <label class="opt"><input type="radio" name="hands" value="0"><span>keins</span><span class="pr">0 €</span></label>
      <label class="opt"><input type="radio" name="hands" value="81.60" data-acc="0"><span>Bar Mitts</span><span class="pr">81,60 €</span></label>
      <label class="opt"><input type="radio" name="hands" value="38.99" data-acc="0" checked><span>ROCKBROS</span><span class="pr">38,99 €</span></label>
      <label class="opt"><input type="radio" name="hands" value="104.99" data-acc="1"><span>Savior Heat S13</span><span class="pr">104,99 €</span></label>
      <label class="opt"><input type="radio" name="hands" value="159.00" data-acc="1"><span>Glovii GLB</span><span class="pr">159,00 €</span></label>
      <label class="opt"><input type="radio" name="hands" value="189.95" data-acc="1"><span>BERTschat</span><span class="pr">189,95 €</span></label>
    </fieldset>
    <div class="sumwrap">
      <span>Summe</span>
      <div class="sum" id="summe">96,12 €</div>
      <div class="sumsub" id="mitakku">davon mit Akku: 31,18 €</div>
      <p class="note" style="margin:.5rem 0 0">Eine Powerbank kaufen wir hier nicht ein, die meisten haben eine.</p>
    </div>
  </div>

  <details>
    <summary>Quellen</summary>

    <h3>Produkte Oberschenkel</h3>
    <ul>
      <li><a href="https://www.amazon.de/dp/B0HR587JXD" target="_blank" rel="noopener">Amazon: Wilgure USB-Heizwickel</a> · <a href="sources/amz_usb_hueft_oberschenkel_wickel.md">(lokale Kopie)</a> · <a href="sources/amazon_produktdaten_0212.md">Amazon-Produktdaten</a></li>
      <li><a href="https://www.amazon.de/dp/B0FNJT2X3V" target="_blank" rel="noopener">Amazon: LNGJIN USB-Kniebandage</a> · <a href="sources/amz_usb_kniebandage.md">(lokale Kopie)</a></li>
      <li><a href="https://www.amazon.de/dp/B0D5GFY6XH" target="_blank" rel="noopener">Amazon: Thermrup Heizpad</a> · <a href="sources/amz_thermrup_heizpad_bandage.md">(lokale Kopie)</a></li>
      <li><a href="https://www.amazon.de/dp/B0HKN926G9" target="_blank" rel="noopener">Amazon: Rvluw 4 Kohlefaser-Pads</a> · <a href="sources/amz_4x_usb_heizpad_6x20.md">(lokale Kopie)</a></li>
      <li><a href="https://www.amazon.de/dp/B0HLPWDJY7" target="_blank" rel="noopener">Amazon: Ejoyous Pads zum Einnähen</a> · <a href="sources/amz_ejoyous_naehpads.md">(lokale Kopie)</a></li>
      <li><a href="https://www.amazon.de/dp/B078NCMJGL" target="_blank" rel="noopener">Amazon: Walfront USB-Heizpad</a> · <a href="sources/amz_walfront_usb_heizpad.md">(lokale Kopie)</a></li>
      <li><a href="https://www.amazon.de/dp/B0BGWXW82B" target="_blank" rel="noopener">Amazon: Tiiyee Mini-Heizgürtel</a> · <a href="sources/amz_mini_heizguertel_5v.md">(lokale Kopie)</a></li>
      <li><a href="https://glovii.com/de/product.php?model=GB1U" target="_blank" rel="noopener">Glovii Heizgürtel GB1U</a> · <a href="sources/glovii_gb1u_guertel.md">(lokale Kopie)</a></li>
      <li><a href="https://glovii.com/de/product.php?model=GB4G" target="_blank" rel="noopener">Glovii Heizkissen GB4G</a> · <a href="sources/glovii_gb4g_kissen.md">(lokale Kopie)</a></li>
      <li><a href="https://glovii.com/de/product.php?model=GP1" target="_blank" rel="noopener">Glovii Heizhose GP1</a> · <a href="sources/glovii_gp1_hose.md">(lokale Kopie)</a></li>
      <li><a href="https://www.amazon.de/dp/B0GSPT8T14" target="_blank" rel="noopener">Amazon: Woolala Beinwärmer</a> · <a href="sources/amz_woolala_beinwaermer.md">(lokale Kopie)</a></li>
    </ul>

    <h3>Hände</h3>
    <ul>
      <li><a href="https://www.amazon.de/dp/B078NJK33V" target="_blank" rel="noopener">Amazon: Bar Mitts Mountain</a> · <a href="sources/D_barmitts_mountain.md">(lokale Kopie)</a></li>
      <li><a href="https://www.amazon.de/dp/B0BFDWS17K" target="_blank" rel="noopener">Amazon: ROCKBROS Neopren</a> · <a href="sources/D_rockbros_neopren.md">(lokale Kopie)</a></li>
      <li><a href="https://www.bike24.de/p11001178.html" target="_blank" rel="noopener">BIKE24: 45NRTH Draugenklaw</a> · <a href="sources/D_45nrth_draugenklaw_flat.md">(lokale Kopie)</a></li>
      <li><a href="https://saviorheat.de/products/s13-beheizbare-innen-handschuhe" target="_blank" rel="noopener">Savior Heat S13</a> · <a href="sources/saviorheat_s13.md">(lokale Kopie)</a></li>
      <li><a href="https://glovii.com/de/product.php?model=GLB" target="_blank" rel="noopener">Glovii GLB</a> · <a href="sources/glovii_glb.md">(lokale Kopie)</a></li>
      <li><a href="https://www.beheizte-kleidung.de/elektrische-unterziehhandschuhe-pro-dual-heating.html" target="_blank" rel="noopener">BERTschat PRO Dual Heating</a> · <a href="sources/bertschat_unterzieh_pro_dual.md">(lokale Kopie)</a></li>
      <li><a href="https://sportfits.de/produkte/therm-ic-thin-ultra-heat-liner-gloves" target="_blank" rel="noopener">SportFits: Therm-ic Thin Ultra Heat Liner</a> · <a href="sources/thermic_thin_ultra_heat_liner_sportfits.md">(lokale Kopie)</a></li>
      <li><a href="https://www.amazon.de/dp/B0G8HMST12" target="_blank" rel="noopener">Amazon: Einlege-Pad 2-in-1</a> · <a href="sources/amz_2in1_handschuh_heizkissen.md">(lokale Kopie)</a></li>
      <li><a href="https://www.thermopad.de/produkte/handwaermer/" target="_blank" rel="noopener">Thermopad Handwärmer</a> · <a href="sources/thermopad_handwaermer.md">(lokale Kopie)</a></li>
      <li><a href="https://www.bergzeit.de/magazin/beheizbare-handschuhe-testsieger-test/" target="_blank" rel="noopener">Bergzeit: Test beheizbarer Handschuhe</a> · <a href="sources/bergzeit_test_liner.md">(lokale Kopie)</a></li>
      <li><a href="https://ebike-mtb.com/beheizbare-handschuhe-test/" target="_blank" rel="noopener">E-Mountainbike: Test beheizbarer Handschuhe</a> · <a href="sources/ebike_mtb_ekoi_racer_test.md">(lokale Kopie)</a></li>
    </ul>

    <h3>Technik</h3>
    <ul>
      <li><a href="https://www.anker.com/uk/blogs/power-banks/how-to-check-capacity-of-power-bank" target="_blank" rel="noopener">Anker: Kapazität und Effizienz einer Powerbank</a> · <a href="sources/C_anker_kapazitaet_effizienz.md">(lokale Kopie)</a></li>
      <li><a href="https://powerbank.zendure.com/en-ca/blogs/news/the-guide-to-capacity-and-efficiency-of-portable-chargers" target="_blank" rel="noopener">Zendure: Kapazität und Effizienz</a> · <a href="sources/C_zendure_effizienz.md">(lokale Kopie)</a></li>
      <li><a href="https://www.batteryuniversity.com/article/bu-501a-discharge-characteristics-of-li-ion" target="_blank" rel="noopener">Battery University: Entladeverhalten von Li-Ion</a> · <a href="sources/C_batteryuniversity_discharge.md">(lokale Kopie)</a></li>
      <li><a href="https://lumentac.freshdesk.com/support/solutions/articles/5000874580" target="_blank" rel="noopener">Nitecore: Abschaltung bei kleinem Strom (60 mA)</a> · <a href="sources/C_nitecore_lowcurrent_60mA.md">(lokale Kopie)</a></li>
      <li><a href="https://usbconnectioninformation.com/guides/history-of-usb-charging" target="_blank" rel="noopener">Geschichte des USB-Ladens</a> · <a href="sources/C_usb_charging_geschichte_bc12.md">(lokale Kopie)</a></li>
      <li><a href="https://cocape.de/2025/03/22/radfahren-im-winter-guide-pendler-kaelte/" target="_blank" rel="noopener">Cocape: Radfahren im Winter</a> · <a href="sources/C_cocape_winterpendeln.md">(lokale Kopie)</a></li>
      <li><a href="https://www.meteoschweiz.admin.ch/wetter/wetter-und-klima-von-a-bis-z/windchill.html" target="_blank" rel="noopener">MeteoSchweiz: Windchill</a> · <a href="sources/C_meteoschweiz_windchill.md">(lokale Kopie)</a></li>
      <li><a href="https://pubmed.ncbi.nlm.nih.gov/11356812/" target="_blank" rel="noopener">J Appl Physiol 2001: Rumpfheizung und Hände</a> · <a href="sources/C_epmc_11356812_torso_heating_haende.md">(lokale Kopie)</a></li>
      <li><a href="https://pubmed.ncbi.nlm.nih.gov/37245814/" target="_blank" rel="noopener">Sci Total Environ 2023: Rumpfheizung</a> · <a href="sources/C_epmc_37245814_torso_heating.md">(lokale Kopie)</a></li>
      <li><a href="https://pubmed.ncbi.nlm.nih.gov/19901001/" target="_blank" rel="noopener">Heizweste auf der Thermopuppe</a> · <a href="sources/C_epmc_19901001_heizweste_manikin.md">(lokale Kopie)</a></li>
      <li><a href="https://cdn.standards.iteh.ai/samples/14566/f8d5f8a0d573403c876a28fd7de956f4/ISO-7730-1984.pdf" target="_blank" rel="noopener">ISO 7730 (1984)</a> · <a href="sources/C_iso7730_hc_formel.md">(lokale Kopie)</a></li>
      <li><a href="https://cdn.standards.iteh.ai/samples/17803/b5e5fb0234774c9f978caf01ef64bed4/ISO-9920-1995.pdf" target="_blank" rel="noopener">ISO 9920 (1995)</a> · <a href="sources/C_iso9920_normauszug.md">(lokale Kopie)</a></li>
      <li><a href="https://whetherwear.com/clothing-insulation-data" target="_blank" rel="noopener">Whetherwear: clo-Werte für Beinkleidung</a> · <a href="sources/C_whetherwear_clo_legwear.md">(lokale Kopie)</a></li>
      <li><a href="https://pubmed.ncbi.nlm.nih.gov/15138827/" target="_blank" rel="noopener">Havenith: Wind und Kleidungsisolation</a> · <a href="sources/C_epmc_havenith_wind_meta.md">(lokale Kopie)</a></li>
      <li><a href="https://pubmed.ncbi.nlm.nih.gov/21497817/" target="_blank" rel="noopener">Defraeye: Radsport und Wärmeverlust</a> · <a href="sources/C_epmc_defraeye_cyclist_chct.md">(lokale Kopie)</a></li>
    </ul>

    <h3>Windschutz</h3>
    <ul>
      <li><a href="https://rosebikes.de/de/p/rainlegs-rainlegs-regenschutz-224540" target="_blank" rel="noopener">Rose: Rainlegs</a> · <a href="sources/F1_rainlegs_rose.md">(lokale Kopie)</a></li>
      <li><a href="https://thesmartproductscompany.nl/merken/rainlegs/" target="_blank" rel="noopener">Rainlegs Hersteller</a> · <a href="sources/F1b_rainlegs_hersteller.md">(lokale Kopie)</a></li>
      <li><a href="https://rad-spannerei.de/produkt/regenhose-rainlegs" target="_blank" rel="noopener">rad-spannerei: Rainlegs</a> · <a href="sources/F1c_rainlegs_details.md">(lokale Kopie)</a></li>
      <li><a href="https://rosebikes.de/de/p/vaude-mens-drop-34-pants-regenhose-2672988" target="_blank" rel="noopener">Rose: Vaude Men's Drop ¾ Pants</a> · <a href="sources/F2_vaude_drop34_rose.md">(lokale Kopie)</a> · <a href="sources/F2b_vaude_drop34_bergfreunde.md">Bergfreunde</a></li>
      <li><a href="https://www.craftsportswear.com/de/bike-subz-wind-bib-tights-c3-m-black-c18255-9990" target="_blank" rel="noopener">Craft: SubZ Wind Bib Tights C3</a> · <a href="sources/F3_craft_subz_wind.md">(lokale Kopie)</a></li>
      <li><a href="https://biker-boarder.de/gorewear/3164846.html" target="_blank" rel="noopener">Biker-Boarder: GOREWEAR Shield Knielinge</a> · <a href="sources/F4_gore_shield_knielinge.md">(lokale Kopie)</a></li>
      <li><a href="https://biker-boarder.de/gorewear/2178616s.html" target="_blank" rel="noopener">Biker-Boarder: GORE C3 Beinlinge</a> · <a href="sources/F4b_gore_c3_beinlinge.md">(lokale Kopie)</a></li>
      <li><a href="https://www.bikepalast.com/bekleidung/accessoires/aermlinge-beinlinge/knieling-cube-blackline.html" target="_blank" rel="noopener">Bikepalast: Cube Blackline Knieling</a> · <a href="sources/C_bikepalast_cube_knieling.md">(lokale Kopie)</a></li>
      <li>GORE C5 3/4 ist nicht mehr erhältlich · <a href="sources/F5_gore_c5_100194_nicht_mehr.md">(lokale Kopie)</a></li>
    </ul>

    <h3>Lenz und 7,4 V</h3>
    <ul>
      <li><a href="https://cdn.shopify.com/s/files/1/0254/0388/3572/files/Lenz-Lithium-Pack-rcB-2000-rcB-1400-Sicherheitshinweise-Gebrauchsanweisung.pdf" target="_blank" rel="noopener">Lenz: Sicherheitshinweise rcB 2000 / rcB 1400</a> · <a href="sources/E_lenz_manual_rcb2000_technik.md">(lokale Kopie)</a></li>
      <li><a href="https://cdn.shopify.com/s/files/1/0254/0388/3572/files/Lenz-Heat-Pack-2-0-Instruction-Manual_30ff2864-cf47-47b8-9e16-53fad0a26c53.pdf" target="_blank" rel="noopener">Lenz: Anleitung Heat Pack 2.0</a> · <a href="sources/E_lenz_manual_heatpack2_technik.md">(lokale Kopie)</a></li>
      <li><a href="https://ski-shop.ch/en/lenz-socken/lenz-usb-charger-heating-socks/ar11023" target="_blank" rel="noopener">Lenz: USB-Ladegerät</a> · <a href="sources/E_lenz_usb_charger.md">(lokale Kopie)</a></li>
      <li><a href="https://alpenheat.com/en/products/heated-clothing/heated-underpants" target="_blank" rel="noopener">Alpenheat: beheizte Unterhose AJ6</a> · <a href="sources/E_alpenheat_aj6_unterhose.md">(lokale Kopie)</a></li>
      <li><a href="https://www.amazon.de/dp/B0FNMNXJNN" target="_blank" rel="noopener">Amazon: Penitue 9-V-Kabel</a> · <a href="sources/E_amz_penitue_9v_kabel.md">(lokale Kopie)</a></li>
      <li><a href="https://www.amazon.de/dp/B0FDGD4XFX" target="_blank" rel="noopener">Amazon: Hecusma Powerbank 7,4 V</a> · <a href="sources/E_amz_hecusma_powerbank_74v.md">(lokale Kopie)</a></li>
      <li>SportFits: Heat Pack 2.0 · <a href="../26.11.27_heizhose_akku_ersatz_groesse_m/sources/links_preise.md">Prüfprotokoll im Bericht vom 27.11.</a></li>
    </ul>

    <h3>Sicherheit</h3>
    <ul>
      <li><a href="https://www.presseportal.de/pm/65031/6360007" target="_blank" rel="noopener">TÜV-Verband: Heizkleidung</a> · <a href="sources/C_tuev_presseportal_heizkleidung.md">(lokale Kopie)</a></li>
      <li><a href="https://pmc.ncbi.nlm.nih.gov/articles/PMC11076053/" target="_blank" rel="noopener">Verbrühungen und Verbrennungen durch Wärmequellen</a> · <a href="sources/C_pmc_scald_burns.md">(lokale Kopie)</a></li>
      <li><a href="https://www.aerztezeitung.de/Medizin/Laptop-auf-dem-Schoss-mit-Nebenwirkungen-210163.html" target="_blank" rel="noopener">Ärztezeitung: Toasted Skin</a> · <a href="sources/C_aerztezeitung_erythema_ab_igne.md">(lokale Kopie)</a></li>
      <li><a href="https://www.imtest.de/haus-garten/brandgefahr-in-der-jackentasche-ocoopa-handwaermer-zurueckgerufen-elektrische/658756" target="_blank" rel="noopener">imtest: OCOOPA-Rückruf Deutschland</a> · <a href="sources/imtest_ocoopa_rueckruf.md">(lokale Kopie)</a></li>
      <li><a href="https://cpsc.gov/Recalls/2026/OCOOPA-Direct-Recalls-1-5-Million-Rechargeable-Hand-Warmers-Due-to-Risk-of-Serious-Injury-or-Death-from-Fire-and-Burn-Hazards-One-Death-Reported-Imported-by-Shenzhen-Street-Cat-Technology" target="_blank" rel="noopener">CPSC: OCOOPA-Rückruf USA</a> · <a href="sources/cpsc_ocoopa_rueckruf_usa.md">(lokale Kopie)</a></li>
    </ul>

    <h3>Erfahrungen</h3>
    <ul>
      <li><a href="https://www.reddit.com/r/Fahrrad/comments/1h9h3bu/" target="_blank" rel="noopener">r/Fahrrad: kalte Oberschenkel</a> · <a href="sources/reddit_fahrrad_kalte_oberschenkel.md">(lokale Kopie)</a></li>
      <li><a href="https://www.reddit.com/r/MotoUK/comments/rldhi4/" target="_blank" rel="noopener">r/MotoUK: USB-Heizpads</a> · <a href="sources/reddit_motouk_usb_heated.md">(lokale Kopie)</a></li>
      <li><a href="https://www.reddit.com/r/wintercycling/comments/zk0tmy/" target="_blank" rel="noopener">r/wintercycling: beheizte Handschuhe</a> · <a href="sources/reddit_wintercycling_heated_gloves.md">(lokale Kopie)</a></li>
    </ul>
  </details>

  <p class="note" style="margin-top:2rem">Alle Shop-Links und Preise am 02.12.2026 geprüft, Protokoll: <a href="sources/links_preise.md">sources/links_preise.md</a>. Amazon-Daten: <a href="sources/amazon_produktdaten_0212.md">sources/amazon_produktdaten_0212.md</a>. Kein medizinischer Rat. Wer oft weiße, taube Finger hat (Raynaud), sollte das ärztlich abklären lassen.</p>
  <p class="note">Ursprungsfrage: <a href="sources/anfrage.md">sources/anfrage.md</a>.</p>
</main>

<script>
(function(){
  "use strict";
  function num(x, d){
    var s = x.toFixed(d === undefined ? 1 : d);
    return s.replace(".", ",");
  }
  function clamp(v, a, b){ return Math.min(b, Math.max(a, v)); }

  /* Laufzeit */
  var pb = document.getElementById("pb");
  if (pb) {
    var pad = document.getElementById("padw");
    var cold = document.getElementById("cold");
    var mins = document.getElementById("mins");
    var minsout = document.getElementById("minsout");
    var hours = document.getElementById("hours");
    var days = document.getElementById("days");
    function laufzeit(){
      var mAh = parseFloat(pb.value);
      var w = parseFloat(pad.value);
      var k = parseFloat(cold.value);
      var t = parseFloat(mins.value);
      var h = mAh * 3.7 / 1000 * 0.7 * k / w;
      var d = h * 60 / t;
      hours.textContent = num(h, 1) + " h";
      days.textContent = num(d, 1);
      minsout.textContent = t + " min";
    }
    [pb, pad, cold, mins].forEach(function(el){ el.addEventListener("input", laufzeit); el.addEventListener("change", laufzeit); });
    laufzeit();
  }

  /* Wärme */
  var kmh = document.getElementById("kmh");
  if (kmh) {
    var luft = document.getElementById("luft");
    var clo = document.getElementById("clo");
    var heatpad = document.getElementById("heatpad");
    var area = document.getElementById("area");
    var kmhout = document.getElementById("kmhout");
    var luftout = document.getElementById("luftout");
    var lossEl = document.getElementById("loss");
    var shareEl = document.getElementById("share");
    var plusEl = document.getElementById("plus");
    var fill = document.getElementById("padfill");
    var padlabel = document.getElementById("padlabel");
    function waerme(){
      var v = parseFloat(kmh.value) / 3.6;
      var t = parseFloat(luft.value);
      var c = parseFloat(clo.value);
      var w = parseFloat(heatpad.value);
      var a = parseFloat(area.value);
      var hc = 12.1 * Math.sqrt(v);
      var R = c * 0.155 + 1 / hc;
      var verlust = (30 - t) / R * a;
      var anteil = w / verlust * 100;
      var plus = w / a * R;
      lossEl.textContent = num(verlust, 1) + " W";
      shareEl.textContent = Math.round(anteil) + " %";
      plusEl.textContent = w === 0 ? "0 Grad" : "+" + num(plus, 1) + " Grad";
      fill.style.width = clamp(anteil, 0, 100) + "%";
      padlabel.textContent = num(w, 1) + " W";
      kmhout.textContent = kmh.value + " km/h";
      luftout.textContent = luft.value + " °C";
    }
    [kmh, luft, clo, heatpad, area].forEach(function(el){ el.addEventListener("input", waerme); el.addEventListener("change", waerme); });
    waerme();
  }

  /* Temperatur-Skala */
  var temp = document.getElementById("temp");
  if (temp) {
    var tempout = document.getElementById("tempout");
    var temptext = document.getElementById("temptext");
    var zeilen = document.querySelectorAll("#skala .trow");
    var werte = [[44,"6 h"],[45,"3 h"],[50,"5 min"],[55,"30 s"],[60,"5 s"],[65,"2 s"],[70,"1 s"]];
    function skala(){
      var t = parseInt(temp.value, 10);
      tempout.textContent = t + " °C";
      var aktiv = null;
      for (var j = 0; j < zeilen.length; j++) {
        zeilen[j].classList.remove("active");
        if (parseInt(zeilen[j].getAttribute("data-max"), 10) <= t) { aktiv = zeilen[j]; }
      }
      if (aktiv) { aktiv.classList.add("active"); }
      if (t < 44) {
        temptext.textContent = "In der Tabelle kein Wert. Bei 43–47 °C über lange Zeit droht Toasted-Skin, eine bleibende rotbraune Netzzeichnung (Ärztezeitung).";
        return;
      }
      var w = werte[0];
      for (var i = 0; i < werte.length; i++) { if (werte[i][0] <= t) { w = werte[i]; } }
      temptext.textContent = "Bei " + w[0] + " °C hält heißes Wasser etwa " + w[1] + ", bis eine Verbrennung 3. Grades entsteht (Moritz und Henriques).";
    }
    temp.addEventListener("input", skala);
    skala();
  }

  /* Kosten */
  var summe = document.getElementById("summe");
  if (summe) {
    var both = document.getElementById("both");
    var mitakku = document.getElementById("mitakku");
    var fmt = new Intl.NumberFormat("de-DE", { style:"currency", currency:"EUR" });
    function kosten(){
      var s = 0, acc = 0;
      var wind = document.querySelector('input[name="wind"]:checked');
      if (wind) { s += parseFloat(wind.value); }
      var pads = document.querySelectorAll('input[name="pad"]');
      for (var i = 0; i < pads.length; i++) {
        if (pads[i].checked) {
          var p = parseFloat(pads[i].getAttribute("data-price"));
          if (both.checked && pads[i].getAttribute("data-set") !== "1") { p = p * 2; }
          s += p; acc += p;
        }
      }
      var hand = document.querySelector('input[name="hands"]:checked');
      if (hand) {
        var hp = parseFloat(hand.value);
        s += hp;
        if (hand.getAttribute("data-acc") === "1") { acc += hp; }
      }
      summe.textContent = fmt.format(s);
      mitakku.textContent = "davon mit Akku: " + fmt.format(acc);
    }
    document.querySelectorAll('#kosten input').forEach(function(el){ el.addEventListener("change", kosten); });
    kosten();
  }
})();
</script>
</body>
</html>
'''

def main():
    html = HTML
    for name in sorted(set(re.findall(r"@@IMG:([^@]+)@@", html))):
        data = base64.b64encode((IMG / name).read_bytes()).decode("ascii")
        html = html.replace(f"@@IMG:{name}@@", "data:image/jpeg;base64," + data)
    OUT.write_text(html, encoding="utf-8")
    print(f"geschrieben: {OUT} ({len(html)} Zeichen)")

if __name__ == "__main__":
    main()
