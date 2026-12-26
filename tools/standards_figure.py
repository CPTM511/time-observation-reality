"""Draw the exact dilation example and the matched-message control in note 21."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/internal-standards.svg"


def render():
    data = json.loads((ROOT/"experiments/internal_standards.json").read_text())
    t1, t2 = data["example"]["minima"]
    a, b, _, c = data["matched"]
    ink, grey, grid = "#102e42", "#465e71", "#cbd7de"
    teal, orange, shade = "#007766", "#b44a1a", "#fce8d7"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="1000" viewBox="0 0 1240 1000" role="img" aria-labelledby="head desc">',
           '<title id="head">Two ways an internal observer can be misled</title>',
           '<desc id="desc">In one matrix history the total squared size starts increasing at zero, while the second part shrinks until four thirds. In an independent quantum test, two carriers score 37.5 percent. Removing phase coherence separates them.</desc>',
           '<rect width="1240" height="1000" fill="#f8fafb" rx="16"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def text(x, y, s, size=21, color=ink, weight=400, anchor="start"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{color}">{escape(s)}</text>')

    def line(x, y, xx, yy, color=grid, width=2):
        out.append(f'<path d="M{x} {y} L{xx} {yy}" stroke="{color}" stroke-width="{width}"/>')

    def rect(x, y, w, h, color):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}"/>')

    text(52, 61, "When the whole grows, a part can still shrink", 35, ink, 700)
    text(52, 104, "Squared size along one reversible history", 22, grey)
    xs = lambda s: 443+205*s
    ys = lambda z: 452-3.9*z
    rect(xs(0), 145, xs(t2)-xs(0), 307, shade)
    for i in (0, 20, 40, 60):
        line(115, ys(i), 836, ys(i))
        text(94, ys(i)+6, str(i), 18, grey, anchor="end")
    for t, label in [(t1, "−1"), (0, "0"), (t2, "4/3")]:
        line(xs(t), 145, xs(t), 452)
        text(xs(t), 484, label, 20, grey, anchor="middle")
    for color, fn, t in ((ink, lambda s: 194/9+14*s*s, 0),
                         (teal, lambda s: 8*(s-t1)**2+2, t1),
                         (orange, lambda s: 6*(s-t2)**2+8/9, t2)):
        points = []
        for i in range(351):
            s = -1.6+i/100
            points.append(f"{xs(s):.2f},{ys(fn(s)):.2f}")
        out.append(f'<polyline points="{" ".join(points)}" fill="none" stroke="{color}" stroke-width="5"/>')
        out.append(f'<circle cx="{xs(t)}" cy="{ys(fn(t))}" r="8" fill="{color}"/>')
    for i, (color, name) in enumerate(((ink, "Total"), (teal, "First channel"), (orange, "Second channel"))):
        y = 165+47*i
        line(882, y-7, 927, y-7, color, 5)
        text(948, y, name, 21, color, 600)
    text(883, 323, "Shaded interval", 21, ink, 700)
    for j, s in enumerate(("Total size increases.", "The second channel", "continues to contract.")):
        text(883, 362+j*30, s, 20, grey)
    text(470, 521, "Time from the total minimum, in model units", 20, grey, anchor="middle")
    line(52, 554, 1188, 554)
    text(52, 614, "Does a higher score require a larger signal?", 33, ink, 700)
    text(52, 653, "Quantum test    /    D is the signal dimension. The receiver guesses one of eight equally likely messages.", 20, grey)
    for x, name, scores in [(58, "Ordinary reading", (a, c)), (650, "Relative phase removed", (b, c))]:
        text(x, 714, name, 23, ink, 700)
        for i, (value, color, label) in enumerate(zip(scores, (teal, orange), ("D = 4", "D = 6"))):
            y = 743+60*i
            text(x, y+26, label, 20, color, 600)
            rect(x+114, y, 330, 34, "#e1e9ed")
            rect(x+114, y, 660*value, 34, color)
            text(x+456, y+25, f"{100*value:g}%", 21, ink, 700)
    text(55, 901, "The smaller signal uses a coherent two-level reference. The larger one uses the same energy", 20, grey)
    text(55, 933, "populations without coherence. Removing relative phase leaves those populations unchanged.", 20, grey)
    text(55, 972, "Both panels show model predictions. The quantum test assumes no extra shared system.", 18, ink, 500)
    return "\n".join(out+["</g>", "</svg>", ""])


if __name__ == "__main__":
    OUT.write_text(render(), encoding="utf-8")
