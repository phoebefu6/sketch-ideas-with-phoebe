#!/usr/bin/env python3
"""Three businesses. One number. - design-built plate generator.

SV-048 Handmade Census, FIRST outing, re-routed to design-build: every unit is a
hand-drawn figure, authored as SVG with seeded wobble rather than generated, so the
count is exact and no label can garble.

ISOTYPE discipline is the argument: one figure = one respondent, always the same size.
Three populations of 100, three different shapes, one identical score.

Every number on this plate is re-derived here and asserted. See
private/briefs/2026-09-23-three-businesses-one-number.md
"""
import math
import random
from pathlib import Path

# ------------------------------------------------------------------ the data
# (promoters 9-10, passives 7-8 - deleted before the subtraction, detractors 0-6)
COLUMNS = [
    ("A", 40, 60, 0, "Nobody dislikes it.", "Almost nobody loves it."),
    ("B", 60, 20, 20, "Polarised.", "Fans and enemies, no middle."),
    ("C", 55, 30, 15, "Ordinary.", "A normal spread of opinion."),
]

for tag, p, pa, d, _, _ in COLUMNS:
    assert p + pa + d == 100, (tag, p, pa, d)
SCORES = [p - d for _, p, _, d, _, _ in COLUMNS]
assert SCORES == [40, 40, 40], SCORES
NPS = SCORES[0]

# the noise band, computed from column C's numbers - never quoted as "NPS is +/-14"
N_SAMPLE = 100
P_C, D_C = COLUMNS[2][1] / 100, COLUMNS[2][3] / 100
VAR = (P_C + D_C - (P_C - D_C) ** 2) / N_SAMPLE
SD_PTS = math.sqrt(VAR) * 100
CI = 1.96 * SD_PTS
LO, HI = NPS - CI, NPS + CI
# computed from THIS sheet's column C (p=.55, d=.15), not from the repo's p=.50 worked example
assert abs(SD_PTS - 7.3485) < 1e-3, SD_PTS
assert abs(CI - 14.4030) < 1e-3, CI
assert (round(LO), round(HI)) == (26, 54), (LO, HI)

# the deletion count the sheet claims
DELETED_A = COLUMNS[0][2]
assert DELETED_A == 60

# ------------------------------------------------------------------ frame
W_PAGE, H_PAGE = 1000, 1250
MARGIN = 56
CONTENT = W_PAGE - 2 * MARGIN                  # 888

GRID = 10                                      # 10 x 10 = one hundred people
PITCH_X = 27                                   # cell pitch. Constant. Carries no meaning.
PITCH_Y = 38                                   # taller cell: whitespace, never a bigger figure.
COL_W = GRID * PITCH_X                         # 270
GAP = (CONTENT - 3 * COL_W) / 2                # 39
assert abs(3 * COL_W + 2 * GAP - CONTENT) < 1e-9

GRID_TOP = 288                                 # top of the figure grids
GRID_H = GRID * PITCH_Y                        # 380
GRID_BOT = GRID_TOP + GRID_H

FIG_W, FIG_H = 16.0, 21.0                      # one figure. Identical on every mark.

# ------------------------------------------------------------------ ink
PAPER = "#FBF7F1"
INK = "#2B2723"
INK_SOFT = "#8A8078"
PROMOTER = "#1F6F6B"       # deep teal - a 9 or a 10. Appears nowhere else.
DETRACTOR = "#9C3B2E"      # oxblood - a 0 to a 6. Appears nowhere else.
GHOST = "#C9C0B4"          # hairline only - on the page, not in the sum.

rnd = random.Random(2609_23)   # seeded: the wobble is reproducible


def wob(a=1.0):
    return rnd.uniform(-a, a)


def figure(cx, cy, kind):
    """One respondent. Head + shoulders + body, hand-drawn wobble, always FIG_W x FIG_H."""
    hr = 3.9
    hx, hy = cx + wob(.5), cy - FIG_H / 2 + hr + wob(.4)
    sy = hy + hr + 2.1                      # shoulder line
    by = cy + FIG_H / 2 - wob(.5)           # foot of the body
    half = FIG_W / 2 - .8

    if kind == "ghost":
        stroke, fill, sw = GHOST, "none", 1.0
    elif kind == "promoter":
        stroke, fill, sw = PROMOTER, PROMOTER, 1.0
    else:
        stroke, fill, sw = DETRACTOR, DETRACTOR, 1.0

    body = (f"M{cx - half + wob(.4):.2f},{by:.2f} "
            f"C{cx - half + wob(.5):.2f},{sy + (by - sy) * .35:.2f} "
            f"{cx - half * .92 + wob(.5):.2f},{sy + wob(.3):.2f} "
            f"{cx + wob(.4):.2f},{sy + wob(.3):.2f} "
            f"C{cx + half * .92 + wob(.5):.2f},{sy + wob(.3):.2f} "
            f"{cx + half + wob(.5):.2f},{sy + (by - sy) * .35:.2f} "
            f"{cx + half + wob(.4):.2f},{by:.2f} Z")
    return (f'<circle cx="{hx:.2f}" cy="{hy:.2f}" r="{hr + wob(.18):.2f}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
            f'<path d="{body}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" '
            f'stroke-linejoin="round"/>')


def column_svg(idx, promoters, passives, detractors):
    """One hundred figures, filled bottom-up: promoters, then the deleted middle, then detractors."""
    x0 = MARGIN + idx * (COL_W + GAP)
    order = ["promoter"] * promoters + ["ghost"] * passives + ["detractor"] * detractors
    assert len(order) == 100
    out = []
    for i, kind in enumerate(order):
        row_from_bottom, col = divmod(i, GRID)
        cx = x0 + col * PITCH_X + PITCH_X / 2
        cy = GRID_BOT - row_from_bottom * PITCH_Y - PITCH_Y / 2
        out.append(figure(cx, cy, kind))
    return x0, "".join(out)


PLATES, STAMPS, CAPS = [], [], []
for i, (tag, p, pa, d, head, sub) in enumerate(COLUMNS):
    x0, marks = column_svg(i, p, pa, d)
    PLATES.append(marks)
    cx = x0 + COL_W / 2
    STAMPS.append(
        f'<text class="stamp" x="{cx:.1f}" y="{GRID_BOT + 84:.0f}">+{p - d}</text>'
        f'<text class="sum" x="{cx:.1f}" y="{GRID_BOT + 108:.0f}">{p} promoters &#8722; {d} detractors</text>'
    )
    CAPS.append(
        f'<text class="cap-t" x="{x0:.1f}" y="{GRID_TOP - 46:.0f}">{head}</text>'
        f'<text class="cap-n" x="{x0 + COL_W:.1f}" y="{GRID_TOP - 46:.0f}">{pa} deleted</text>'
        f'<text class="cap-s" x="{x0:.1f}" y="{GRID_TOP - 26:.0f}">{sub}</text>'
    )

# ------------------------------------------------------------------ the noise band
BAND_Y = GRID_BOT + 194
BAND_X0, BAND_X1 = MARGIN + 2, MARGIN + 492
PT_PER_PX = (HI - LO) / (BAND_X1 - BAND_X0)
X_MID = (BAND_X0 + BAND_X1) / 2
assert BAND_X1 < W_PAGE - MARGIN

SVG = f'''<svg viewBox="0 0 {W_PAGE} {H_PAGE}" width="{W_PAGE}" height="{H_PAGE}">
  <g>{"".join(PLATES)}</g>
  <g>{"".join(CAPS)}</g>
  <g>{"".join(STAMPS)}</g>

  <line class="rule" x1="{MARGIN}" y1="{GRID_BOT + 36:.0f}" x2="{W_PAGE - MARGIN}" y2="{GRID_BOT + 36:.0f}"/>

  <g>
    <line class="band" x1="{BAND_X0}" y1="{BAND_Y}" x2="{BAND_X1}" y2="{BAND_Y}"/>
    <line class="tick" x1="{BAND_X0}" y1="{BAND_Y - 9}" x2="{BAND_X0}" y2="{BAND_Y + 9}"/>
    <line class="tick" x1="{BAND_X1}" y1="{BAND_Y - 9}" x2="{BAND_X1}" y2="{BAND_Y + 9}"/>
    <circle cx="{X_MID:.1f}" cy="{BAND_Y}" r="5.5" fill="{INK}"/>
    <text class="band-l" x="{BAND_X0}" y="{BAND_Y + 28}">+{round(LO)}</text>
    <text class="band-r" x="{BAND_X1}" y="{BAND_Y + 28}">+{round(HI)}</text>
    <text class="band-m" x="{X_MID:.1f}" y="{BAND_Y - 20}">the +{NPS} on the slide</text>
  </g>
</svg>'''

HTML = f'''<meta charset="utf-8">
<title>Three businesses. One number.</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,700&family=Inter:wght@400;500;600&family=IBM+Plex+Mono:wght@400;500&display=swap" rel="stylesheet">
<style>
:root{{
  --paper:{PAPER}; --ink:{INK}; --ink-soft:{INK_SOFT};
  --promoter:{PROMOTER}; --detractor:{DETRACTOR}; --ghost:{GHOST};
  --display:"Fraunces","Iowan Old Style",Georgia,"Times New Roman",serif;
  --text:"Inter","Helvetica Neue",Helvetica,Arial,system-ui,sans-serif;
  --mono:"IBM Plex Mono","SF Mono",Menlo,Consolas,monospace;
}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W_PAGE}px;height:{H_PAGE}px;overflow:hidden}}
body{{background:var(--paper);color:var(--ink);font:15px/1.45 var(--text);
  -webkit-font-smoothing:antialiased}}
svg{{position:absolute;left:0;top:0}}

.spec{{position:absolute;top:34px;font:500 10px/1 var(--mono);letter-spacing:2.2px;
  text-transform:uppercase;color:var(--ink-soft)}}
.spec.l{{left:{MARGIN}px}} .spec.r{{right:{MARGIN}px}}

header{{position:absolute;left:{MARGIN}px;top:70px;width:{CONTENT}px}}
h1{{font:700 55px/1.02 var(--display);letter-spacing:-1.2px}}
h1 .one{{color:var(--promoter)}}
.deck{{margin-top:12px;font:400 16.5px/1.46 var(--text);color:#4B443E;max-width:820px}}

.rule{{stroke:var(--ink);stroke-width:1.4}}

.cap-t{{fill:var(--ink);font:600 14.5px var(--text)}}
.cap-s{{fill:#6E655D;font:400 12.5px var(--text)}}
.cap-n{{fill:var(--ink-soft);font:500 10.5px var(--mono);letter-spacing:.6px;text-anchor:end}}

.stamp{{fill:var(--ink);font:700 52px var(--display);text-anchor:middle;letter-spacing:-1px}}
.sum{{fill:var(--ink-soft);font:500 11px var(--mono);text-anchor:middle;letter-spacing:.5px}}

.band{{stroke:var(--ink-soft);stroke-width:7;stroke-linecap:butt;opacity:.34}}
.tick{{stroke:var(--ink);stroke-width:1.4}}
.band-l{{fill:var(--ink-soft);font:500 12px var(--mono);text-anchor:start}}
.band-r{{fill:var(--ink-soft);font:500 12px var(--mono);text-anchor:end}}
.band-m{{fill:var(--ink);font:600 11.5px var(--text);text-anchor:middle;letter-spacing:.3px}}

.key{{position:absolute;left:{MARGIN}px;top:196px;display:flex;gap:26px;
  align-items:center;font:500 11px var(--mono);letter-spacing:.5px;color:#5D554E}}
.key i{{display:inline-block;width:9px;height:12px;border-radius:2px;margin-right:7px;
  vertical-align:-1px}}
.key .p i{{background:var(--promoter)}}
.key .d i{{background:var(--detractor)}}
.key .g i{{background:transparent;border:1px solid var(--ghost)}}

.note{{position:absolute;left:{MARGIN + 600}px;top:{BAND_Y - 34}px;width:{CONTENT - 600}px;
  font:400 12px/1.5 var(--text);color:#5D554E}}
.note b{{font-weight:600;color:var(--ink)}}

.take{{position:absolute;left:{MARGIN}px;top:1046px;width:{CONTENT}px;
  border-top:1.5px solid var(--ink);padding-top:14px;display:flex;gap:30px;align-items:flex-start}}
.take .t{{font:700 27px/1.14 var(--display);width:398px;letter-spacing:-.4px}}
.take .s{{font:400 13.2px/1.55 var(--text);color:#564E49;width:460px;padding-top:4px}}

.src{{position:absolute;left:{MARGIN}px;top:1192px;width:{CONTENT}px;
  font:400 9.2px/1.34 var(--mono);color:var(--ink-soft);letter-spacing:.1px}}
</style>

<div class="spec l">Worth a Thousand Words</div>
<div class="spec r">Data Decode, drawn &middot; Net Promoter Score</div>

<header>
  <h1>Three businesses. <span class="one">One number.</span></h1>
  <div class="deck">NPS is a subtraction: the share who answered 9 or 10, minus the share who
  answered 0 to 6. Everything in between is deleted first. Three populations of a hundred, counted.</div>
</header>

<div class="key">
  <span class="p"><i></i>PROMOTER &middot; 9-10</span>
  <span class="g"><i></i>PASSIVE &middot; 7-8 &middot; DELETED BEFORE THE SUM</span>
  <span class="d"><i></i>DETRACTOR &middot; 0-6</span>
</div>

{SVG}

<div class="note">
  <b>And the number is noisier than the move you are reporting.</b> NPS is a difference of two
  proportions, so its variance is [p + d &#8722; (p &#8722; d)&#178;] &#247; n. For the third
  column at n&nbsp;=&nbsp;100 that is &plusmn;{CI:.1f} points at 95 per cent. A three-point
  quarterly improvement is inside the band.
</div>

<div class="take">
  <div class="t">A score you cannot invert is a score you cannot act on.</div>
  <div class="s">Column A has nobody who dislikes it and {DELETED_A} people whose answers were
  deleted. Column B is a business at war with half its customers. They report the same
  +{NPS}. Before the number goes on a slide, put the three shares beside it - promoters,
  passives, detractors, and n - and stop comparing quarters that sit inside the noise band.</div>
</div>

<div class="src">
  Buckets, the deleted 7s and 8s, the worked distributions and the variance expression: Data Decode series,
  NPS, decoded 2026-09-09 &middot; Origin: Reichheld, "The One Number You Need to Grow", HBR, Dec 2003
  &middot; Keiningham, Cooil, Andreassen &amp; Aksoy, J. Marketing 71(3), 2007, 39-51 - 21 firms,
  15,500+ interviews, NPS indistinguishable from ACSI as a growth predictor &middot; Relationship and
  transactional NPS are both called NPS and are not comparable. Every distribution and the
  &plusmn;{CI:.2f}-point band are re-derived and asserted in build.py. One figure = one respondent.
</div>
'''

out = Path(__file__).with_name("poster.html")
out.write_text(HTML, encoding="utf-8")
print(f"wrote {out}")
print(f"  3 columns x 100 figures = 300 marks | pitch {PITCH_X}x{PITCH_Y}px constant | "
      f"figure {FIG_W}x{FIG_H} identical")
for tag, p, pa, d, _, _ in COLUMNS:
    print(f"    {tag}: {p}/{pa}/{d} -> +{p - d}")
print(f"  sd {SD_PTS:.4f} pts | 95% +/-{CI:.4f} | band +{LO:.2f} .. +{HI:.2f}")
