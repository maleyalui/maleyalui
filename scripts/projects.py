"""Projects list card with language donuts."""
import math
import textwrap

from theme import C, card, panel, txt

W, CW, CH, GAP = 830, 372, 132, 14
CSS = ".blink{animation:blink 1.1s steps(1) infinite}@keyframes blink{50%{opacity:0}}"


def donut(cx, cy, langs, r=24, sw=8):
    circ = 2 * math.pi * r
    out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#fff" stroke-opacity=".08" stroke-width="{sw}"/>'
    start = 0.0
    for _, col, pct in langs:
        seg = circ * pct / 100
        out += (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col or C["violet"]}" stroke-width="{sw}" '
                f'stroke-dasharray="{max(seg - 1.5, .5):.1f} {circ:.1f}" stroke-dashoffset="{-start:.1f}" '
                f'transform="rotate(-90 {cx} {cy})"/>')
        start += seg
    top = f"{round(langs[0][2])}%" if langs else "–"
    return out + txt(cx, cy + 3.5, top, 9.5, C["ink"], 700, "middle")


def project(p, x, y):
    lines = textwrap.wrap(p["desc"] or "No description provided.", 44)
    desc = lines[:2]
    if len(lines) > 2:
        desc[1] = desc[1][:41] + "…"
    lang = p["langs"][0][0] if p["langs"] else "—"
    cw = len(lang) * 6.4 + 20
    o = f'<g transform="translate({x} {y})">' + panel(0, 0, CW, CH, 12, .4, .5)
    o += txt(14, 19, f'▸ {p["name"]}', 10, C["dim"], 600)
    o += f'<line x1="0" y1="28" x2="{CW}" y2="28" stroke="{C["line"]}" stroke-opacity=".3"/>'
    o += f'<circle cx="{CW - 16}" cy="14" r="3" fill="{C["violet"]}" fill-opacity=".7"/>'
    o += txt(14, 52, p["name"], 15, C["ink"], 700)
    o += txt(14 + len(p["name"]) * 9.1 + 5, 52, "_", 15, C["violet"], 700, cls="blink")
    for i, line in enumerate(desc):
        o += txt(14, 69 + i * 13, line, 10, C["soft"])
    o += panel(14, 92, cw, 17, 8.5, .5, .6) + txt(14 + cw / 2, 104, lang, 9.5, C["ink"], 600, "middle")
    o += txt(14, 124, f'★ {p["stars"]}', 10, C["pink"], 700) + txt(46, 124, f'updated {p["updated"]}', 10, C["dim"])
    o += donut(CW - 46, 78, p["langs"]) + "</g>"
    return o


def build(d):
    projs = d["projects"][:6]
    rows = math.ceil(len(projs) / 2)
    h = 76 + rows * CH + (rows - 1) * GAP + 28
    body = panel(16, 16, 798, h - 32, 16, .3, .35)
    body += txt(40, 50, "PROJECTS.LIST", 11, C["soft"], 700, spacing=3)
    body += txt(190, 50, "./projects.sh --all", 11, C["dim"])
    body += txt(790, 50, f"{len(projs)} projects", 11, C["soft"], 700, "end")
    body += f'<line x1="32" y1="62" x2="798" y2="62" stroke="{C["line"]}" stroke-opacity=".3"/>'
    for i, p in enumerate(projs):
        body += project(p, 36 + (i % 2) * (CW + GAP), 76 + (i // 2) * (CH + GAP))
    return card(W, h, body, "Projects", CSS)
