#!/usr/bin/env python3
"""Evening lab pixel banner for Awesome Craft Neuralink. Original scene, no brand marks."""
from pathlib import Path

P = 8
W = 100
H = 34  # 800x272
out = []


def r(x, y, w, h, c, cls=None, extra=""):
    a = f' class="{cls}"' if cls else ""
    out.append(
        f'<rect x="{x*P}" y="{y*P}" width="{w*P}" height="{h*P}" fill="{c}"{a}{extra}/>'
    )


F = {
    "A": ["010", "101", "111", "101", "101"],
    "C": ["011", "100", "100", "100", "011"],
    "E": ["111", "100", "110", "100", "111"],
    "F": ["111", "100", "110", "100", "100"],
    "I": ["111", "010", "010", "010", "111"],
    "K": ["101", "101", "110", "101", "101"],
    "L": ["100", "100", "100", "100", "111"],
    "N": ["101", "111", "101", "101", "101"],
    "R": ["110", "101", "110", "101", "101"],
    "T": ["111", "010", "010", "010", "010"],
    "U": ["101", "101", "101", "101", "011"],
    " ": ["000", "000", "000", "000", "000"],
}

style = """
<style>
.tw{animation:tw 2.4s steps(2) infinite}
@keyframes tw{0%,100%{opacity:1}50%{opacity:.15}}
.glow{animation:glow 1.6s steps(3) infinite}
.glow2{animation:glow 1.8s steps(3) infinite .5s}
.glow3{animation:glow 2s steps(3) infinite 1s}
@keyframes glow{0%,100%{opacity:.35}50%{opacity:1}}
.led{animation:led 1.2s steps(2) infinite}
.led2{animation:led 1.6s steps(2) infinite .4s}
.led3{animation:led 2s steps(2) infinite .8s}
@keyframes led{0%,100%{opacity:1}50%{opacity:.2}}
</style>
"""


def glyph(ch, x, y, col="#e8f0e8"):
    rows = F[ch]
    for dy, row in enumerate(rows):
        for dx, bit in enumerate(row):
            if bit == "1":
                r(x + dx, y + dy, 1, 1, col)


# Cool evening lab, wooden floor, no brand marks
sky = ["#10141c", "#141820", "#1a2030", "#222838", "#2a3040", "#323848", "#3a404c"]
for i, c in enumerate(sky):
    r(0, i * 3, W, 3, c)
r(0, 20, W, 2, "#5a7a6a")
r(0, 22, W, 2, "#3a5044")
r(0, 24, W, 10, "#2a2018")
r(0, 24, W, 1, "#4a3828")
for x in range(0, W, 8):
    r(x, 25, 1, 9, "#231610")

title = "CRAFT NEURALINK"
tx, ty = 18, 2
for i, ch in enumerate(title):
    glyph(ch, tx + i * 4, ty, "#e8f0e8")

# Workshop window
r(5, 8, 16, 12, "#1c2228")
r(6, 9, 14, 10, "#7ec8c0", "glow")
r(12, 9, 1, 10, "#1c2228")
r(6, 13, 14, 1, "#1c2228")

# Bench on the left with a generic electrode array (grid, no logo)
r(8, 21, 22, 2, "#6a4630")
r(9, 23, 2, 7, "#4a3020")
r(26, 23, 2, 7, "#4a3020")
r(8, 21, 22, 1, "#8a6240")
# thin probe shuttle
r(12, 16, 14, 5, "#3a444c")
r(13, 17, 12, 3, "#2a3238")
for gx in range(14, 24, 2):
    for gy in range(17, 20):
        r(gx, gy, 1, 1, "#8ab8b0")
r(18, 15, 2, 1, "#6a7a84")
r(18, 14, 2, 1, "#7ec8c0", "glow2")

# Centre-right: oscilloscope / spike-trace monitor
r(40, 12, 28, 16, "#1c2228")
r(41, 13, 26, 14, "#0e1418")
r(41, 13, 26, 1, "#3a444c")
# trace
trace_y = [20, 19, 14, 21, 20, 13, 21, 20, 20, 15, 21, 19, 20, 14, 21, 20, 19, 20]
for i, y in enumerate(trace_y):
    r(43 + i, y, 1, 1, "#5ae07a", "glow")
    if y < 21:
        r(43 + i, y + 1, 1, 21 - y, "#1a3a28")
r(42, 22, 24, 1, "#2a3830")
# status LEDs
r(42, 14, 1, 1, "#5ae07a", "led")
r(44, 14, 1, 1, "#e8c84a", "led2")
r(46, 14, 1, 1, "#7ec8c0", "led3")

# Right bench with a small processing box
r(72, 21, 24, 2, "#6a4630")
r(73, 23, 2, 7, "#4a3020")
r(92, 23, 2, 7, "#4a3020")
r(72, 21, 24, 1, "#8a6240")
r(76, 15, 14, 6, "#4a5560")
r(77, 16, 12, 4, "#2a3238")
r(80, 17, 2, 2, "#7ec8c0", "glow3")
r(84, 17, 1, 1, "#5ae07a", "led")
r(86, 17, 1, 1, "#e8c84a", "led2")
# cables
r(68, 20, 8, 1, "#3a3028")
r(36, 22, 4, 1, "#3a3028")

# Plant
r(96, 20, 1, 4, "#4a3020")
r(95, 18, 3, 2, "#3d6a38", "glow2")

svg = (
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W*P} {H*P}" '
    f'width="{W*P}" height="{H*P}" shape-rendering="crispEdges">'
    f"{style}{''.join(out)}</svg>\n"
)
dest = Path(__file__).resolve().parent / "assets" / "craft-neuralink.svg"
dest.parent.mkdir(exist_ok=True)
dest.write_text(svg)
print("wrote", dest, "rects", len(out))
