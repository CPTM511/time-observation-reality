"""Read the two diagnostic series from the saved calculations in note 19."""
from fractions import Fraction
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/renewing-records.svg"


def render():
    data = json.loads((ROOT/"experiments/renewing_records.json").read_text())
    classical = next(r for r in data["classical"] if r["length"] == r["cells"] == 2)
    quantum = next(r for r in data["quantum"] if r["cells"] == 2)
    white, pale, rule = "#f4faff", "#c1d3e5", "#34516a"
    green, gold, blue = "#58e1c1", "#ffcc81", "#a7d5ff"
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="882" viewBox="0 0 1280 882" role="img" aria-labelledby="title desc">',
           '<title id="title">One memory, two directions</title>',
           '<desc id="desc">Three cells store a previous input sequence and predict a future output sequence. For a separate two-cell example the classical and quantum tests first distinguish the alternatives at step five. Reading halfway changes the quantum return probability from one to a quarter.</desc>',
           '<rect width="1280" height="882" rx="16" fill="#0e2236"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def label(x, y, s, size=20, color=white, weight=400, align="start"):
        svg.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(s)}</text>')

    def line(x, y, u, v, color=rule, width=1):
        svg.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>')

    def rect(x, y, w, h, color, radius=5):
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{color}"/>')

    label(49, 63, "One memory, two directions", 38, white, 700)
    label(49, 103, "In one circulation sector, the very same three cells describe both an earlier input and a later output.", 21, pale)
    for j, (x, name, detail, color) in enumerate(((224, "Earlier input", "Three most recent events", green),
                                                  (639, "Current memory", "Oldest to newest", white),
                                                  (1054, "Later output", "Next three events", gold))):
        label(x, 161, name, 23, color, 700, "middle")
        for i, symbol in enumerate("011"):
            center = x-82+82*i
            rect(center-35, 183, 70, 59, color)
            label(center, 223, symbol, 30, "#0d2135", 700, "middle")
        label(x, 273, detail, 18, pale, 400, "middle")
    for x in (431, 846):
        line(x-36, 213, x+36, 213, blue, 3)
        for offset in (-10, 10):
            line(x+24, 213+offset, x+36, 213, blue, 3)
    line(49, 316, 1231, 316)
    label(49, 364, "When do the tests first detect a difference?", 27, white, 700)
    label(49, 401, "Two cells per row and two places in each finite source queue. The distances answer different questions.", 20, pale)
    label(50, 461, "Updates", 19, pale)
    for i in range(6):
        label(490+134*i, 461, str(i+1), 20, pale, 400, "middle")
    for j, (name, caption, values, color) in enumerate((
            ("Classical transcript", "Distance from a fresh stream",
             [float(Fraction(s)) for s in classical["transcript_tv"][1:7]], green),
            ("Quantum histories", "Distance from diagonal weights",
             [r["trace_distance"] for r in quantum["rows"]], gold))):
        y = 515+92*j
        label(50, y, name, 22, color, 700)
        label(50, y+29, caption, 18, pale)
        for i, v in enumerate(values):
            x = 490+134*i
            rect(x-57, y-26, 114, 65, "#1b374e")
            if v:
                rect(x-53, y+28, round(v*106, 2), 6, color, 3)
            label(x, y+11, f"{v:g}", 23, color if v else pale, 700, "middle")
    line(49, 682, 1231, 682)
    label(49, 730, "Read the row again after four steps", 25, blue, 700)
    label(49, 773, "In the quantum model, the whole row returns with probability", 20, white)
    label(49, 814, "A halfway reading disturbs the coherent return. Removing the basis change makes both probabilities one.", 19, pale)
    label(682, 773, f'{quantum["echo"][0]:.0%} if left alone', 20, green, 700)
    label(882, 773, "or", 20, pale)
    label(922, 773, f'{quantum["echo"][1]:.0%} if read halfway.', 20, gold, 700)
    return "\n".join(svg+["</g>", "</svg>", ""])


if __name__ == "__main__":
    OUT.write_text(render())
