"""Note 36. Space, time and accuracy for two records of a single event."""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/shared-distance.svg"


def render():
    d = json.loads((ROOT/"experiments/shared_distance.json").read_text())
    path = d["flights"]["examples"][1]
    last = d["rows"][-1]
    ink, grey, blue, rust, green = "#12304c", "#435c73", "#285a9e", "#a44119", "#006958"
    pale = "#dbe5ee"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="1310" viewBox="0 0 1280 1310" role="img" aria-labelledby="t desc">',
           '<title id="t">Two copies cost more as they separate</title>',
           '<desc id="desc">A collision sends a mark to two moving carriers. Both are replaced. At a nine-step separation the mark needs 25 separating cuts across five layers. Reliable records are much rarer than a conditional accuracy suggests.</desc>',
           '<rect width="1280" height="1310" rx="16" fill="#f1f5f8"/>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def text(x, y, s, size=22, color=grey, bold=False, anchor="start"):
        out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{color}">{escape(s)}</text>')

    def box(x, y, w, h, c="white", r=14):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')

    def line(x, y, u, v, c, width=3):
        out.append(f'<path d="M{x} {y} L{u} {v}" fill="none" stroke="{c}" stroke-width="{width}" stroke-linecap="round"/>')

    def dot(x, y, r, c):
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')

    text(48, 66, "How often can a new event reach two places?", 42, ink, True)
    text(50, 109, "Separate records require shared information across space and over time.", 26)
    for x in (40, 650):
        box(x, 148, 590, 517)
    text(72, 198, "Follow the mark", 31, ink, True)
    text(72, 238, "The record passes to two other particles.")
    text(682, 198, "Count the earlier cuts", 31, ink, True)
    text(682, 238, "Look back from readings nine steps apart.")
    text(72, 280, "Layer", 19, grey, True)
    text(510, 280, "Width", 19, grey, True)
    lastpoints = []
    for t, span in enumerate(path["distances"]):
        y = 309+34*t
        l = 271+39*max(-t, 1+t-2*path["a"])
        r = l+39*span
        text(91, y+6, str(t), 19, grey, False, "middle")
        text(541, y+6, str(span), 19, ink, True, "middle")
        line(l, y, r, y, pale, 4)
        pts = [(l, blue if t < path["a"] else green), (r, blue if t < path["b"] else green)]
        for i, (x, c) in enumerate(pts):
            if t:
                line(lastpoints[i][0], y-34, x, y, c, 4)
            dot(x, y, 8, c)
        lastpoints = pts
    dot(94, 624, 8, blue)
    text(113, 631, "Original", 21, blue, True)
    dot(259, 624, 8, green)
    text(278, 631, "Replacement", 21, green, True)
    text(682, 280, "Layers ago", 18, grey, True)
    text(1145, 280, "Cuts", 19, grey, True)
    for t in range(5):
        count = 1+2*t
        y = 312+51*t
        text(729, y+7, str(4-t), 21, grey, False, "middle")
        text(1164, y+7, str(count), 21, ink, True, "middle")
        for j in range(9):
            box(797+36*j, y-13, 26, 26, green if abs(j-4) <= t else pale, 5)
    text(682, 582, "1 + 3 + 5 + 7 + 9 = 25", 29, green, True)
    text(682, 627, "Twice the distance needs about four times")
    text(682, 651, "as many cuts at fixed signal speed.")

    box(40, 690, 1200, 552)
    text(75, 742, "Reliability depends on what enters the count", 31, ink, True)
    text(75, 784, "8,191 steps of separation    /    One chosen read time    /    Occupancy 1 in 4,096", 23)
    text(75, 834, "Energy of a mismatch relative to one particle", 21, grey, True)
    text(1189, 834, "Both signs correct when eligible", 21, grey, True, "end")
    for j, (s, label, color) in enumerate(zip(last["reads"], ("Half", "Equal", "Double"), (rust, blue, green))):
        y = 882+54*j
        text(75, y, label, 23, ink, True)
        box(284, y-20, 713, 22, pale, 5)
        box(284, y-20, round(713*float(s["both"]), 2), 22, color, 5)
        text(1189, y, f'{100*float(s["both"]):.3f}%', 25, color, True, "end")
    line(75, 1029, 1190, 1029, pale, 2)
    text(75, 1074, "At double the energy", 24, ink, True)
    text(75, 1124, f'{100*float(last["fixed"]):.5f}%', 37, blue, True)
    text(75, 1163, "of all collisions reach the required distance")
    text(75, 1195, "after both transfers at the chosen time.")
    text(671, 1124, f'{100*float(last["reads"][2]["all_births"]):.5f}%', 37, green, True)
    text(671, 1163, "of all collisions also have two correct signs.")
    text(671, 1195, "Most losses occur before the readout.")
    text(48, 1285, "Conditional mathematical results    /    Reversible lattice model    /    Time, Observation & Reality    /    Note 36", 20)
    return "\n".join(out+["</g>", "</svg>", ""])


if __name__ == "__main__":
    OUT.write_text(render())
