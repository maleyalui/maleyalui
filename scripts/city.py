"""Animated isometric contribution city (one bar per day)."""
import random

from theme import C, card, txt

A, B = 8.7, 5.02  # half tile width / half tile height (30 degree isometric)
LEVELS = ["#1d1638", "#4a2ea8", "#6d43e0", "#9a6dff", "#cdb0ff"]
H, W = 410, 830

CSS = """
.rise{transform-origin:0 0;animation:rise 1.3s cubic-bezier(.2,.8,.2,1) both}
.breathe{transform-origin:0 0;animation:breathe 6s ease-in-out infinite}
.spark{animation:spark 7s ease-in infinite}
@keyframes rise{from{transform:scaleY(.02);opacity:0}to{transform:scaleY(1);opacity:1}}
@keyframes breathe{0%,100%{transform:scaleY(1)}50%{transform:scaleY(1.08)}}
@keyframes spark{0%{opacity:0;transform:translateY(0)}30%{opacity:.85}100%{opacity:0;transform:translateY(-38px)}}
"""


def shade(hex_, k):
    r, g, b = (int(hex_[i:i + 2], 16) for i in (1, 3, 5))
    return "#%02x%02x%02x" % (int(r * k), int(g * k), int(b * k))


def level(n, mx):
    if n <= 0:
        return 0
    r = n / mx
    return 1 if r <= .25 else 2 if r <= .5 else 3 if r <= .75 else 4


def bar(cx, cy, col, h, u, v):
    a, b = A * .9, B * .9
    faces = (
        f'<polygon points="{-a},0 0,{b} 0,{b - h} {-a},{-h}" fill="{shade(col, .72)}"/>'
        f'<polygon points="{a},0 0,{b} 0,{b - h} {a},{-h}" fill="{shade(col, .5)}"/>'
        f'<polygon points="0,{-b - h} {a},{-h} 0,{b - h} {-a},{-h}" fill="{col}"/>')
    pos = f'translate({cx:.1f} {cy:.1f})'
    if h <= 2.5:  # empty day: flat tile, no animation
        return f'<g transform="{pos}">{faces}</g>'
    rise, wave = round(v * .035 + u * .012, 3), round(v * .11, 2)
    return (f'<g transform="{pos}"><g class="rise" style="animation-delay:{rise}s">'
            f'<g class="breathe" style="animation-delay:{wave}s">{faces}</g></g></g>')


def sparks(n=18):
    rnd, out = random.Random(7), []
    for _ in range(n):
        out.append(
            f'<circle class="spark" cx="{rnd.uniform(240, 800):.0f}" cy="{rnd.uniform(70, 380):.0f}" '
            f'r="{rnd.uniform(.8, 1.8):.1f}" fill="{C["soft"]}" '
            f'style="animation-delay:{rnd.uniform(0, 8):.1f}s;animation-duration:{rnd.uniform(5, 9):.1f}s"/>')
    return "".join(out)


def build(d):
    cal, st = d["calendar"], d["stats"]
    mx = max(max(w) for w in cal) or 1
    ox, oy = 338, 96
    cells = sorted((u + v, u, v, n) for v, wk in enumerate(cal) for u, n in enumerate(wk))
    city = "".join(
        bar(ox + (v - u) * A, oy + (u + v) * B, LEVELS[level(n, mx)],
            2 + (68 * (n / mx) ** .8 if n else 0), u, v)
        for _, u, v, n in cells)
    left = (txt(34, 52, "CONTRIBUTION CITY", 11, C["dim"], 700, spacing=3)
            + txt(34, 100, st["total"], 46, C["ink"], cls="sans")
            + txt(34, 124, "contributions in the last year", 11.5, C["soft"])
            + txt(34, 158, f'{st["active"]} active days', 12, C["violet"], 700)
            + txt(34, 178, f'Busiest day: {st["busiest"]}', 12, C["violet"], 700)
            + txt(34, H - 34, f'@{d["login"]}', 11, C["soft"], 700)
            + txt(34, H - 18, "isometric view · rebuilt daily", 10, C["dim"]))
    return card(W, H, left + city + sparks(), f'Contribution city: {st["total"]} contributions', CSS)
