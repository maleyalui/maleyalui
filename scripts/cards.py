"""Header and stats cards."""
import textwrap

from theme import C, card, panel, txt

W = 830
GROW = ".grow{transform-box:fill-box;transform-origin:left;animation:grow 1.3s ease-out both}@keyframes grow{from{transform:scaleX(0)}}"


def header(d):
    login, name = d["login"], d.get("name") or d["login"]
    if d.get("avatar"):
        pic = (f'<clipPath id="av"><circle cx="84" cy="95" r="44"/></clipPath>'
               f'<image href="{d["avatar"]}" x="40" y="51" width="88" height="88" clip-path="url(#av)" '
               f'preserveAspectRatio="xMidYMid slice"/>')
    else:
        pic = (f'<circle cx="84" cy="95" r="44" fill="#0a0818"/>'
               + txt(84, 106, "".join(w[0] for w in name.split()[:2]).upper(), 30, C["soft"], anchor="middle", cls="sans"))
    bio = textwrap.shorten(d.get("bio") or "", 76, placeholder="…")
    chips, x = "", 152
    for lang in d["langs"][:4]:
        w = len(lang) * 7.4 + 26
        chips += (panel(x, 146, w, 22, 11, .5, .6) + txt(x + w / 2, 161, lang, 11, C["ink"], 600, "middle"))
        x += w + 10
    body = (panel(16, 16, 798, 158, 16, .3, .35) + pic
            + f'<circle cx="84" cy="95" r="48" fill="none" stroke="{C["violet"]}" stroke-width="2" stroke-opacity=".8"/>'
            + f'<path d="M152 66 C 210 46, 290 46, 350 64" fill="none" stroke="{C["violet"]}" stroke-opacity=".55"/>'
            + txt(152, 60, f"@{login}", 12, C["soft"], 700, spacing=2)
            + txt(150, 108, name, 44, C["ink"], cls="sans")
            + txt(152, 132, bio, 11.5, C["soft"])
            + chips
            + txt(776, 96, d["stats"]["stars"], 44, C["violet"], anchor="end", cls="sans")
            + txt(776, 116, "TOTAL STARS", 10, C["dim"], 700, "end", 3))
    return card(W, 190, body, f"{name} (@{login})")


def _target(v):
    for s in (10, 25, 50, 100, 250, 500, 1000, 2500, 5000, 10000):
        if v * 1.15 <= s:
            return s
    return v * 1.5


def stats(d):
    s = d["stats"]
    tiles = [("Stars", s["stars"], C["violet"]), ("Contributions", s["total"], C["pink"]),
             ("Repos", s["repos"], C["indigo"]), ("Followers", s["followers"], C["cyan"])]
    tw, gap, body = 180, 14, panel(16, 16, 798, 198, 16, .3, .35)
    body += txt(40, 64, "Profile Signal", 32, C["ink"], cls="sans")
    body += txt(40, 86, "Live GitHub stats · refreshed daily", 12, C["violet"], 700)
    for i, (label, v, col) in enumerate(tiles):
        x, y = 40 + i * (tw + gap), 104
        frac = max(.05, min(1, v / _target(v))) if v else .03
        body += (panel(x, y, tw, 96, 12, .4, .5)
                 + txt(x + 16, y + 26, label, 12, C["soft"], 700)
                 + txt(x + 16, y + 66, v, 38, col, cls="sans")
                 + f'<rect x="{x + 16}" y="{y + 78}" width="{tw - 32}" height="6" rx="3" fill="#fff" fill-opacity=".08"/>'
                 + f'<rect class="grow" x="{x + 16}" y="{y + 78}" width="{(tw - 32) * frac:.1f}" height="6" rx="3" fill="{col}"/>')
    return card(W, 230, body, "Profile Signal: GitHub stats", GROW)
