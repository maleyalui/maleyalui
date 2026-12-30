"""Shared palette and card frame for the profile SVGs."""
from xml.sax.saxutils import escape as esc

MONO = 'ui-monospace,SFMono-Regular,Menlo,Consolas,"DejaVu Sans Mono",monospace'
SANS = '"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif'
C = dict(ink="#f3efff", soft="#c4b5fd", dim="#8d82c9", violet="#a78bfa",
         pink="#f0abfc", indigo="#818cf8", cyan="#67e8f9", line="#8b5cf6")

BASE_CSS = f"text{{font-family:{MONO}}} .sans{{font-family:{SANS};font-weight:800}}"


def card(w, h, body, title, css=""):
    """Wrap body in the glowing violet card used by every section."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{esc(title)}">
<title>{esc(title)}</title>
<style>{BASE_CSS}{css}</style>
<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#1c1340"/><stop offset=".55" stop-color="#0d0a1f"/><stop offset="1" stop-color="#0a0818"/></linearGradient>
<radialGradient id="g1" cx=".15" cy=".1" r=".6"><stop offset="0" stop-color="#7c3aed" stop-opacity=".42"/><stop offset="1" stop-color="#7c3aed" stop-opacity="0"/></radialGradient>
<radialGradient id="g2" cx=".95" cy=".95" r=".6"><stop offset="0" stop-color="#4f46e5" stop-opacity=".38"/><stop offset="1" stop-color="#4f46e5" stop-opacity="0"/></radialGradient>
<clipPath id="clip"><rect width="{w}" height="{h}" rx="20"/></clipPath>
</defs>
<g clip-path="url(#clip)"><rect width="{w}" height="{h}" fill="url(#bg)"/><rect width="{w}" height="{h}" fill="url(#g1)"/><rect width="{w}" height="{h}" fill="url(#g2)"/>
{body}</g>
<rect x=".75" y=".75" width="{w - 1.5}" height="{h - 1.5}" rx="19.5" fill="none" stroke="{C['line']}" stroke-opacity=".45" stroke-width="1.5"/>
</svg>
'''


def panel(x, y, w, h, r=14, op=.32, fop=.45):
    """Dark rounded panel with a thin violet outline."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#0a0818" '
            f'fill-opacity="{fop}" stroke="{C["line"]}" stroke-opacity="{op}"/>')


def txt(x, y, s, size=12, fill=None, weight=400, anchor="start", spacing=0, cls=""):
    fill = fill or C["soft"]
    c = f' class="{cls}"' if cls else ""
    return (f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" '
            f'text-anchor="{anchor}" letter-spacing="{spacing}"{c}>{esc(str(s))}</text>')
