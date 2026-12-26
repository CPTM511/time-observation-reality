"""Plot the four-event partial reversal test directly from note 20's saved run."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/growing-space.svg"


def render():
    data = json.loads((ROOT/"experiments/growing_space.json").read_text())
    example = next(r for r in data["codes"] if r["t"] == 4 and r["bits"] == 2)
    ink, grey, rule = "#112f42", "#425b68", "#d4dede"
    blue, red = "#00695f", "#ae3d19"
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="866" viewBox="0 0 1240 866" role="img" aria-labelledby="title desc">',
           '<title id="title">How much can the system undo while a copy remains?</title>',
           '<desc id="desc">Four paired records spread from the center. Keeping the oldest two lets the system undo the two newest pairs with certainty. Keeping the newest two reduces that probability to a quarter. Both have a one in four chance of a full return.</desc>',
           '<rect width="1240" height="866" rx="14" fill="#f6f8f6"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def label(x, y, s, size=22, color=ink, weight=400, align="start"):
        svg.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(s)}</text>')

    def line(x, y, u, v, color=rule, width=2):
        svg.append(f'<path d="M{x} {y} L{u} {v}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>')

    def dot(x, y, r, color):
        svg.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')

    label(52, 62, "Can the system return while a copy survives?", 37, ink, 700)
    label(52, 105, "Each step inserts a pair at the center. The two arms carry matching labels in the chosen basis.", 22, grey)
    line(143, 212, 1097, 212, grey, 3)
    for sign in (-1, 1):
        for i, name in enumerate(("D", "C", "B", "A")):
            x = 620+sign*(116+104*i)
            color = red if i < 2 else blue
            dot(x, 212, 32, color)
            label(x, 221, name, 26, "#ffffff", 700, "middle")
            if i in (0, 3):
                label(x, 160, "Newest" if i == 0 else "Oldest", 18, color, 600, "middle")
        x = 620+sign*477
        for j in (-1, 1):
            line(x, 212, x-sign*13, 212+j*10, grey, 3)
    dot(620, 212, 10, ink)
    label(620, 262, "Junction", 18, grey, 400, "middle")
    line(52, 292, 1188, 292)
    label(52, 343, "Probability of undoing at least this many steps", 28, ink, 700)
    label(52, 384, "The meter keeps two bits. Only the growing system runs in reverse.", 22, grey)
    top, base = 446, 698
    for j in range(5):
        y = base-j*63
        line(148, y, 774, y)
        label(123, y+7, f"{j*25}%", 20, grey, 400, "end")
    for i in range(5):
        label(158+151*i, 736, str(i), 21, ink, 500, "middle")
    label(460, 775, "Steps in reverse", 20, grey, 500, "middle")
    for j, (row, color, code) in enumerate(zip(example["codes"], (blue, red), ("A and B", "C and D"))):
        xy = [(158+i*151, base-(base-top)*p) for i, p in enumerate([1]+row["survival"])]
        for u, v in zip(xy, xy[1:]):
            line(*u, *v, color, 5)
        for i, pos in enumerate(xy):
            dot(*pos, 12 if j == 0 else 7, color)
        y = 468+j*147
        line(832, y-9, 874, y-9, color, 5)
        label(892, y, f"Keep {code}", 24, color, 700)
        label(832, y+44, f"{row['depth']:.2f} steps on average", 22, ink, 500)
        label(832, y+77, f"{row['survival'][1]:.0%} undo two steps", 20, grey)
    line(52, 800, 1188, 800)
    label(52, 838, "Both reach the original size in 25% of trials. Undo the copying as well and the ideal return is certain.", 20, ink, 500)
    return "\n".join(svg+["</g>", "</svg>", ""])


if __name__ == "__main__":
    OUT.write_text(render(), encoding="utf-8")
