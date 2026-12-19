#!/usr/bin/env python3
"""The All-New Data-Driven Sedan - hybrid plate generator.

Two textless rasters (hero.png, cutaway.png, prompts in prompts/) carry the painting.
Every character is set here in HTML/SVG so nothing a reader has to trust is drawn by a model.
Every gauge needle angle is computed from the stat it shows and asserted.

Render:  python3 build.py && chrome headless -> full.png (see render() below)
"""
import json
import math
import subprocess
from pathlib import Path

HERE = Path(__file__).parent
STATS = json.loads((HERE / "stats.json").read_text())

# ------------------------------------------------------------------ gauges
SWEEP_START, SWEEP_END = -120.0, 120.0  # degrees, 0 = straight up


def needle_angle(pct: float) -> float:
    assert 0 <= pct <= 100, pct
    return SWEEP_START + (SWEEP_END - SWEEP_START) * pct / 100.0


assert needle_angle(0) == -120 and needle_angle(100) == 120 and needle_angle(50) == 0


def polar(cx, cy, r, deg):
    a = math.radians(deg - 90)
    return cx + r * math.cos(a), cy + r * math.sin(a)


def gauge_svg(pct: float, read: str) -> str:
    cx = cy = 90
    parts = [f'<svg class="dial" viewBox="0 0 180 180" width="180" height="180" aria-hidden="true">',
             '<defs><radialGradient id="chrome" cx="35%" cy="30%" r="80%">'
             '<stop offset="0" stop-color="#ffffff"/><stop offset=".45" stop-color="#c9cfd2"/>'
             '<stop offset=".7" stop-color="#8d969b"/><stop offset="1" stop-color="#e8ecee"/></radialGradient>'
             '<radialGradient id="face" cx="50%" cy="45%" r="60%"><stop offset="0" stop-color="#fffaf0"/>'
             '<stop offset="1" stop-color="#f1e6cc"/></radialGradient></defs>',
             f'<circle cx="{cx}" cy="{cy}" r="86" fill="url(#chrome)"/>',
             f'<circle cx="{cx}" cy="{cy}" r="74" fill="url(#face)" stroke="#7d8589" stroke-width="1.2"/>']
    # live arc up to the value, seafoam
    x0, y0 = polar(cx, cy, 62, SWEEP_START)
    x1, y1 = polar(cx, cy, 62, needle_angle(pct))
    large = 1 if (needle_angle(pct) - SWEEP_START) > 180 else 0
    parts.append(f'<path d="M{x0:.2f},{y0:.2f} A62,62 0 {large} 1 {x1:.2f},{y1:.2f}" fill="none" '
                 f'stroke="#5f9f8f" stroke-width="7" stroke-linecap="round" opacity=".55"/>')
    for t in range(0, 101, 10):
        d = needle_angle(t)
        r_in = 56 if t % 50 else 52
        xa, ya = polar(cx, cy, r_in, d)
        xb, yb = polar(cx, cy, 68, d)
        parts.append(f'<line x1="{xa:.2f}" y1="{ya:.2f}" x2="{xb:.2f}" y2="{yb:.2f}" stroke="#2b2522" '
                     f'stroke-width="{2 if t % 50 == 0 else 1}"/>')
        if t == 50:
            xt, yt = polar(cx, cy, 41, d)
            parts.append(f'<text x="{xt:.2f}" y="{yt + 4:.2f}" class="tick">{t}</text>')
    xn, yn = polar(cx, cy, 64, needle_angle(pct))
    parts.append(f'<line x1="{cx}" y1="{cy}" x2="{xn:.2f}" y2="{yn:.2f}" stroke="#c0392b" '
                 f'stroke-width="3.2" stroke-linecap="round"/>')
    parts.append(f'<circle cx="{cx}" cy="{cy}" r="7" fill="url(#chrome)" stroke="#7d8589"/>')
    parts.append(f'<text x="{cx}" y="{cy + 40}" class="read">{read}</text>')
    parts.append('</svg>')
    return "".join(parts)


GAUGES = "".join(
    f'<figure class="g"><div class="gname">{g["name"]}</div>{gauge_svg(g["pct"], g["read"])}'
    f'<figcaption>{g["caption"]}</figcaption><div class="gsrc">{g["src"]}</div></figure>'
    for g in STATS["gauges"])

# ------------------------------------------------------------------ cutaway callouts
# leader-line dots measured on cutaway.png (1254 x 1254)
DOTS = {"mirror": (1050, 110), "gauges": (1138, 330), "horn": (62, 492),
        "column": (1190, 630), "axle": (70, 1118)}
CUT_PX = 1254
CUT_W = 520  # css px the cutaway is drawn at
S = CUT_W / CUT_PX
CUT_X = (1000 - 2 * 56 - CUT_W) / 2  # centred inside the 56px page margins -> x offset inside .cut
assert abs(S * CUT_PX - CUT_W) < 1e-9

CALLOUTS = STATS["callouts"]
side = {"mirror": "R", "gauges": "R", "column": "R", "horn": "L", "axle": "L"}


def cut_overlay() -> str:
    inner_w = 1000 - 2 * 56
    lines = []
    for key, (px, py) in DOTS.items():
        x = CUT_X + px * S
        y = py * S
        tx = inner_w - 4 if side[key] == "R" else 4
        lines.append(f'<line x1="{x:.1f}" y1="{y:.1f}" x2="{tx}" y2="{y:.1f}" stroke="#2b2522" stroke-width=".8"/>')
        lines.append(f'<circle cx="{tx}" cy="{y:.1f}" r="2.6" fill="#2b2522"/>')
    return (f'<svg class="cutlines" viewBox="0 0 {inner_w} {CUT_W}" width="{inner_w}" height="{CUT_W}">'
            + "".join(lines) + "</svg>")


def cut_labels() -> str:
    out = []
    for key, (px, py) in DOTS.items():
        c = CALLOUTS[key]
        y = py * S
        cls = "lab r" if side[key] == "R" else "lab l"
        out.append(f'<div class="{cls}" style="top:{y:.1f}px"><b>{c["part"]}</b>'
                   f'<span>{c["text"]}</span></div>')
    return "".join(out)


SPECS = "".join(f'<tr><th>{k}</th><td>{v}</td></tr>' for k, v in STATS["specs"])
TEST = "".join(f'<li><b>{i + 1}</b><span>{q}</span></li>' for i, q in enumerate(STATS["test_drive"]))
SOURCES = " &middot; ".join(STATS["sources"])

HTML = f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<title>The All-New Data-Driven Sedan</title>
<style>
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#f6eedd}}
body{{width:1000px;color:#2b2522;font-family:Charter,'Iowan Old Style',Georgia,serif;
  -webkit-font-smoothing:antialiased}}
.page{{padding:34px 56px 30px;position:relative}}
.kick{{display:flex;justify-content:space-between;font:600 11px/1 Futura,'Gill Sans',sans-serif;
  letter-spacing:.24em;text-transform:uppercase;color:#6b5f55}}
h1{{font-family:'Futura Condensed ExtraBold','Futura',sans-serif;font-weight:800;font-style:italic;
  font-size:92px;line-height:.9;letter-spacing:-.01em;color:#b8322a;margin-top:18px;transform:skewX(-6deg);
  transform-origin:left bottom}}
h1 .nw{{white-space:nowrap}}
h1 small{{display:block;margin-bottom:10px;font-size:40px;color:#2b2522;letter-spacing:.02em}}
.deck{{font-size:19px;line-height:1.4;margin-top:14px;max-width:820px}}
.deck em{{color:#b8322a;font-style:italic}}
.hero{{position:relative;margin:22px -56px 0;width:1000px;height:667px;
  background:url(hero.png) center/cover no-repeat}}
.sign{{position:absolute;left:{1140/1536*100:.3f}%;top:{268/1024*100:.3f}%;width:{(1405-1140)/1536*100:.3f}%;
  height:{(398-268)/1024*100:.3f}%;display:flex;align-items:center;justify-content:center;text-align:center;
  font:700 17px/1.12 Futura,'Gill Sans',sans-serif;letter-spacing:.06em;color:#2b2522;text-transform:uppercase}}
.band{{display:flex;align-items:baseline;gap:16px;margin:30px 0 14px;border-top:2px solid #2b2522;padding-top:12px}}
.band h2{{font:800 italic 30px/1 'Futura Condensed ExtraBold',Futura,sans-serif;color:#2b2522;letter-spacing:.01em}}
.band p{{font-size:15px;color:#4a4039;font-style:italic}}
.gauges{{display:grid;grid-template-columns:repeat({len(STATS['gauges'])},1fr);gap:18px}}
.g{{text-align:center}}
.gname{{font:700 12px/1.2 Copperplate,'Futura',serif;letter-spacing:.12em;text-transform:uppercase;min-height:30px;
  display:flex;align-items:flex-end;justify-content:center}}
.dial{{display:block;margin:6px auto 4px}}
.dial .tick{{font:600 11px Futura,sans-serif;fill:#4a4039;text-anchor:middle}}
.dial .read{{font:800 22px 'Futura Condensed ExtraBold',Futura,sans-serif;fill:#b8322a;text-anchor:middle}}
.g figcaption{{font-size:14.5px;line-height:1.35}}
.gsrc{{font:500 10.5px/1.3 Futura,sans-serif;color:#6b5f55;margin-top:6px;letter-spacing:.03em}}
.cut{{position:relative;height:{CUT_W}px}}
.cut img{{-webkit-mask-image:linear-gradient(to right,transparent,#000 9%,#000 91%,transparent),linear-gradient(to bottom,transparent,#000 7%,#000 93%,transparent);-webkit-mask-composite:source-in;mask-composite:intersect;position:absolute;left:{CUT_X:.1f}px;top:0;width:{CUT_W}px;height:{CUT_W}px}}
.cutlines{{position:absolute;left:0;top:0}}
.lab{{position:absolute;width:{CUT_X - 14:.0f}px;font-size:13.5px;line-height:1.3}}
.lab b{{display:block;font:700 12px/1.2 Copperplate,serif;letter-spacing:.1em;text-transform:uppercase;
  color:#b8322a;margin-bottom:3px}}
.lab.r{{right:0;text-align:left;padding-top:7px}}
.lab.l{{left:0;transform:translateY(-100%);padding-bottom:6px}}
.two{{display:grid;grid-template-columns:1.15fr 1fr;gap:34px;margin-top:6px}}
table{{border-collapse:collapse;width:100%;font-size:14.5px}}
th{{text-align:left;font:700 11.5px/1.25 Copperplate,serif;letter-spacing:.1em;text-transform:uppercase;
  padding:8px 12px 8px 0;width:36%;vertical-align:top;border-bottom:1px solid #cdbf9f}}
td{{padding:7px 0;border-bottom:1px solid #cdbf9f;line-height:1.35}}
ol{{list-style:none}}
ol li{{display:flex;gap:12px;align-items:flex-start;padding:8px 0;border-bottom:1px solid #cdbf9f;
  font-size:15px;line-height:1.38}}
ol li b{{flex:0 0 30px;height:30px;border-radius:50%;background:#b8322a;color:#fff8ea;display:flex;
  align-items:center;justify-content:center;font:800 17px 'Futura Condensed ExtraBold',Futura,sans-serif}}
.tag{{margin-top:26px;text-align:center;font:italic 30px/1.2 Charter,Georgia,serif}}
.tag span{{color:#b8322a}}
.src{{margin-top:22px;border-top:1px solid #2b2522;padding-top:10px;font:500 10.5px/1.5 Futura,sans-serif;
  color:#5e534b;letter-spacing:.02em}}
</style></head><body><div class="page">
<div class="kick"><span>Worth a thousand words</span><span>Data decode, drawn &middot; &ldquo;Data-driven&rdquo;</span></div>
<h1><small>Introducing</small>The All-New<br><span class="nw">Data&#8209;Driven Sedan</span></h1>
<p class="deck">{STATS['deck']}</p>
<div class="hero" role="img" aria-label="A smiling executive drives a 1950s sedan with his eyes closed toward a sign">
  <div class="sign">Where we were<br>already going</div></div>
<div class="band"><h2>Standard equipment: every gauge glowing</h2><p>{STATS['gauge_band']}</p></div>
<div class="gauges">{GAUGES}</div>
<div class="band"><h2>Phantom view</h2><p>What the brochure leaves out.</p></div>
<div class="cut"><img src="cutaway.png" alt="">{cut_overlay()}{cut_labels()}</div>
<div class="two">
 <div><div class="band" style="margin-top:22px"><h2>Specifications</h2></div><table>{SPECS}</table></div>
 <div><div class="band" style="margin-top:22px"><h2>Before you sign: a test drive</h2></div><ol>{TEST}</ol></div>
</div>
<p class="tag">Arrives exactly where you <span>were already going.</span></p>
<p class="src">{SOURCES}</p>
</div></body></html>"""

out = HERE / "sheet.html"
out.write_text(HTML, encoding="utf-8")
print("wrote", out)
for g in STATS["gauges"]:
    print(f'  gauge {g["name"]!r}: {g["pct"]} -> {needle_angle(g["pct"]):.1f} deg')
