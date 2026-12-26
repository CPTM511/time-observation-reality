"""Kinematic guides and empirical alignment sensitivity from note 22."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/shared-scattering.svg"


def render():
    data = json.loads((ROOT/"experiments/shared_scattering.json").read_text())
    ink, grey, grid = "#102e42", "#465e71", "#d5dfe4"
    teal, blue, orange = "#006b5e", "#285aab", "#b24617"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="1050" viewBox="0 0 1240 1050" role="img" aria-labelledby="head desc">',
           '<title id="head">One signal, two physical records</title>',
           '<desc id="desc">The carrier passes four pulses in two groups. Each group later collides internally. The proportion of preparations correctly responding to both choices falls as the incoming polarization directions are randomized.</desc>',
           '<rect width="1240" height="1050" rx="14" fill="#f8fafb"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def text(x, y, s, size=21, color=ink, weight=400, anchor="start"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{color}">{escape(s)}</text>')

    def line(x, y, xx, yy, color=grid, width=2):
        out.append(f'<path d="M{x} {y} L{xx} {yy}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>')

    def circle(x, y, r, c):
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" stroke="#fff" stroke-width="2" fill="{c}"/>')

    text(52, 60, "One signal, two physical records", 37, ink, 700)
    text(52, 102, "A moving pulse changes four others. Each pair later collides and responds to its own stored state.", 21, grey)
    xx = lambda x: 405+1.15*x
    yy = lambda t: 160+3.55*t
    text(54, 143, "Time", 17, grey)
    for t in (0, 28, 52, 72, 92, 108):
        line(105, yy(t), 920, yy(t))
        text(86, yy(t)+6, str(t), 17, grey, anchor="end")
    for x, v, color in ((0, 4, orange), (24,-1,teal), (80,-3,teal), (104,2,blue), (288,0,blue)):
        line(xx(x), yy(0), xx(x+108*v), yy(108), color, 4)
    for t in (24/5, 80/7, 52, 72):
        circle(xx(4*t), yy(t), 7, orange)
    for t, x, name, color in ((28,-4,"A",teal),(92,288,"B",blue)):
        circle(xx(x), yy(t), 10, color)
        text(xx(x)-20, yy(t)-7, name, 23, color, 700, "end")
    for x in (-200,0,200,400):
        text(xx(x), 578, str(x).replace("-", "−"), 17, grey, anchor="middle")
    text(514, 609, "Position in model units", 19, grey, anchor="middle")
    for i, (name, color) in enumerate((("Signal", orange), ("Pair A", teal), ("Pair B", blue))):
        y = 184+44*i
        line(961, y-7, 1001, y-7, color, 4)
        text(1018, y, name, 20, color, 600)
    text(960, 345, "Final contrast", 20, ink, 700)
    for i, color in enumerate([teal, blue]):
        value = data["field"][5]["contrast"][i][-1]
        text(960, 386+i*36, f"{'AB'[i]}    {value:.5f}", 22, color, 600)
    text(960, 477, "Both exceed", 19, grey)
    text(960, 504, "the 0.02 cutoff.", 19, grey)
    text(52, 653, "Lines show free trajectories. Collision shifts and the receding compensation pulse are omitted.", 18, grey)
    line(52, 679, 1188, 679)
    text(52, 733, "How much preparation do the records need?", 30, ink, 700)
    text(52, 773, "Both pairs must switch correctly when the same incoming signal changes. Each column tests 4,096 starts.", 20, grey)
    for i, row in enumerate(data["preparation"]):
        x = 62+i*233
        n = row["both_respond"]
        text(x, 842, f"{n:,}", 30, teal if i<3 else orange, 700)
        line(x, 871, x+180, 871, grid, 11)
        out.append(f'<rect x="{x}" y="865" width="{180*n/4096}" height="12" fill="{teal if i<3 else orange}"/>')
        text(x, 917, ["Aligned","0.1%","1%","10%","Full sphere"][i], 21, ink, 600)
    text(52, 976, "The percentage is the fraction of polarization directions allowed to each incoming receiver pulse.", 19, grey)
    text(52, 1010, "These are classical field calculations and synthetic draws. No experimental data enter the chart.", 18, grey)
    return "\n".join(out+["</g>", "</svg>", ""])


if __name__ == "__main__":
    OUT.write_text(render(), encoding="utf-8")
