"""Generate assets/*.svg. Run: python scripts/build.py (set GITHUB_TOKEN for live data)."""
import pathlib

import cards
import city
import data
import projects

OUT = pathlib.Path(__file__).resolve().parent.parent / "assets"

if __name__ == "__main__":
    d = data.load()
    OUT.mkdir(exist_ok=True)
    files = {"header": cards.header(d), "city": city.build(d),
             "stats": cards.stats(d), "projects": projects.build(d)}
    for name, svg in files.items():
        (OUT / f"{name}.svg").write_text(svg, encoding="utf-8")
    print(f"built {len(files)} cards from {d['source']} data")
