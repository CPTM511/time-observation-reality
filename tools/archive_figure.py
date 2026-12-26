"""Draw an example of decoding and the distinct time scales of the same collision."""
from html import escape
import json
from math import log10
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/reversible-archive.svg"


def render():
    rows = json.loads((ROOT/"experiments/reversible_archive.json").read_text())["thermal"]
    ink, grey, teal, rust = "#102f43", "#425e71", "#007169", "#b44b1a"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="976" viewBox="0 0 1240 976" role="img" aria-labelledby="title desc">',
           '<title id="title">What can one block remember?</title>',
           '<desc id="desc">A vacancy-bounded block fixes both arrivals and departures. As binding strengthens, a bond can persist for 990,001 steps while local order contrast lasts an effective 16.5 steps.</desc>',
           '<rect width="1240" height="976" fill="#f6f9fb" rx="15"/>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def text(x, y, s, size=20, color=grey, weight=400, align="start"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{align}" font-weight="{weight}" fill="{color}">{escape(s)}</text>')

    def line(x, y, xx, yy, col="#cddde5", width=1.5):
        out.append(f'<line x1="{x}" y1="{y}" x2="{xx}" y2="{yy}" stroke="{col}" stroke-width="{width}"/>')

    text(48, 65, "A physical record can point both ways", 38, ink, 700)
    text(48, 107, "One group of three occupied sites between two vacancies, read just after a passing wave.", 23)
    for x, title, color, word in [(196, "Earlier arrivals", teal, ["00","20","11"]),
                                  (620, "Stored pairs", ink, ["01","20","11"]),
                                  (1044, "Later departures", rust, ["01","20","12"])]:
        text(x, 169, title, 24, color, 700, "middle")
        for j, value in enumerate(word):
            cx = x+92*(j-1)
            out.append(f'<rect x="{cx-39}" y="188" width="78" height="64" rx="9" fill="{color}"/>')
            text(cx, 231, value, 29, "white", 700, "middle")
    for x in (448, 792):
        out.append(f'<circle cx="{x}" cy="220" r="17" fill="none" stroke="{grey}" stroke-width="2.5"/>')
    for x in (342, 828):
        line(x,220,x+70,220,grey,2)
        line(x,220,x+10,212,grey,2)
        line(x,220,x+10,228,grey,2)
        line(x+70,220,x+60,212,grey,2)
        line(x+70,220,x+60,228,grey,2)
    text(48, 300, "Each pair carries two colors. The same stored pairs fix the order of arrivals and the next three outputs.", 21)
    text(48, 333, "They reveal neither the waiting times nor the choices of a new sender. Open circles denote vacancies.", 21)
    line(48,366,1192,366)
    text(48, 424, "How long does an order remain readable?", 32, ink, 700)
    text(48, 462, "Mean bond lifetime and integrated order contrast in ticks, at a fixed arrival energy and temperature.", 21)
    x = lambda v: round(129+137*log10(v), 2)
    y = lambda v: round(850-62*(log10(v)-1), 2)
    for power in range(1, 7):
        yy = y(10**power)
        line(128,yy,680,yy)
        text(112, yy+6, f"{10**power:,}", 17, grey, 400, "end")
    for i in range(5):
        text(x(10**i),883, f"{10**i:,}", 18, grey, 400, "middle")
    for col, key in [(teal, "mean_bond"), (rust, "order_sum")]:
        pts = []
        for i in range(201):
            m = 10**(i/50)
            val = (99*m+1)/(1 if col == teal else 1+6*m)
            pts.append(f"{x(m)},{y(val)}")
        out.append(f'<polyline fill="none" stroke="{col}" stroke-width="4" points="{" ".join(pts)}"/>')
        for r in rows:
            out.append(f'<circle cx="{x(r["m"])}" cy="{y(r[key])}" r="6.5" fill="{col}" stroke="white" stroke-width="1.5"/>')
    text(401, 918, "Binding weight m (both axes logarithmic)", 18, grey, 400, "middle")
    line(735,522,735,870)
    for pos, col, head, lines in [(552,teal,"Lifetime of the bond",["An empty carrier can release it.", "At the strongest binding shown,", "the mean reaches 990,001 ticks."]),
                                   (745,rust,"Local memory of the order",["Loaded carriers can overwrite it", "without breaking the bond.", "Its effective duration stays below", "16.5 ticks in this comparison."])]:
        text(773, pos, head, 24, col, 700)
        for j, s in enumerate(lines):
            text(773, pos+38+29*j, s, 21)
    text(48, 955, "Reversible lattice model. Curves use the exact laws. Dots are checks from the transition matrix. No observational data.", 17)
    return "\n".join(out+["</g>", "</svg>", ""])


if __name__ == "__main__":
    OUT.write_text(render(), encoding="utf-8")
