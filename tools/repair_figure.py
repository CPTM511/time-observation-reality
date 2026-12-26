"""Plot finite-horizon sums and explain the two long-time alternatives."""
from math import log10
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/expansion-repair.svg"


def render():
    data = json.loads((ROOT/"experiments/expansion_repair.json").read_text())
    ink, grey, grid = "#102e42", "#465e71", "#d5dfe4"
    teal, blue, orange = "#006b5e", "#285aab", "#b24617"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="1050" viewBox="0 0 1240 1050" role="img" aria-labelledby="head desc">',
           '<title id="head">The same expansion controls cooling and contact</title>',
           '<desc id="desc">For regular random damage, a divergent light travel integral forces a divergent heat cost. When the integral converges, late signals lose access to distant receivers. Sparse work and larger apertures change the test.</desc>',
           '<rect width="1240" height="1050" rx="14" fill="#f8fafb"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def text(x, y, s, size=21, color=ink, weight=400, anchor="start"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{color}">{escape(s)}</text>')

    def line(x, y, xx, yy, color=grid, width=2):
        out.append(f'<path d="M{x} {y} L{xx} {yy}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>')

    def circle(x, y, r, c):
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" stroke="#fff" stroke-width="2" fill="{c}"/>')

    text(50, 64, "Can expansion pay for a lasting record?", 37, ink, 700)
    text(50, 109, "With radiation cooling, the factor 1/a(t) governs light travel and a lower bound on repair cost.", 23, grey)
    line(50, 146, 1190, 146)
    text(50, 199, "Light travel and repair cost", 27, ink, 700)
    text(50, 240, "Accumulation since t = 1, in normalized units", 19, grey)
    for y, col, label, style in [(280, teal, "Light travel in comoving coordinates", 0),
                                  (318, orange, "Sum of temperatures at repair times", 1)]:
        if style:
            circle(86, y-6, 7, col)
        else:
            line(61, y-6, 111, y-6, col, 4)
        text(133, y, label, 18, grey)
    xx = lambda u: 101+116*u
    yy = lambda v: 654-29*v**.5
    for val in (0, 4, 16, 36, 64):
        line(100, yy(val), 570, yy(val))
        text(86, yy(val)+6, str(val), 17, grey, anchor="end")
    for i in range(5):
        text(xx(i), 687, f"{10**i:,}", 17, grey, anchor="middle")
    text(340, 728, "Time (log scale)", 18, grey, anchor="middle")
    text(52, 772, "Vertical scale uses the square root to separate the curves.", 17, grey)
    for i, p in enumerate([2/3, 1., 4/3]):
        def reach(t):
            return 2.302585092994046*t if p == 1 else (10**(t*(1-p))-1)/(1-p)
        coords = " ".join(f"{xx(j/50):.2f},{yy(reach(j/50)):.2f}" for j in range(201))
        out.append(f'<polyline points="{coords}" fill="none" stroke="{teal}" stroke-width="3.5"/>')
        for row in data["schedules"][i::3]:
            circle(xx(log10(row["n"])), yy(row["thermal_weight"]), 5.5, orange)
        text(586, yy(reach(4))+5, ["2/3", "1", "4/3"][i], 18, ink, 600)
    line(650, 184, 650, 780)
    text(693, 199, "Three expanding worlds", 27, ink, 700)
    text(693, 240, "The scale factor grows as time to power p.", 19, grey)
    for y, head, desc in [
        (304, "p = 2/3    ·    Both grow", ["Late light can still reach a fixed", "comoving target. The accumulated", "repair cost has no finite ceiling."]),
        (480, "p = 1    ·    Both grow slowly", ["The two quantities grow logarithmically.", "Cooling alone still cannot fund regular", "repair forever on a finite budget."]),
        (655, "p = 4/3    ·    Both approach limits", ["The lower bound stays finite.", "Eventually a new light signal cannot", "reach a fixed remote target."])]:
        text(693, y, head, 21, ink, 700)
        for j, item in enumerate(desc):
            text(693, y+37+j*29, item, 19, grey)
    line(50, 810, 1190, 810)
    text(50, 862, "What can escape the trade-off?", 26, ink, 700)
    text(50, 907, "A system could suffer damage less often, draw on other resources or stay near its partners.", 21, grey)
    text(50, 946, "A separate optical test also charges the cost of getting a new message through finite apertures.", 21, grey)
    text(50, 1006, "Model assumptions include regular unannounced material loss and thermal repair. No observations are plotted.", 17, grey)
    return "\n".join(out+["</g>", "</svg>", ""])


if __name__ == "__main__":
    OUT.write_text(render(), encoding="utf-8")
