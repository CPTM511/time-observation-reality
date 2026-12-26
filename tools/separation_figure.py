"""Summarize the two separate tests in research note 18 using their stored results."""
from html import escape
import json
from math import log10
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/separating-groups.svg"


def render():
    data = json.loads((ROOT/"experiments/separating_groups.json").read_text())
    ink, pale, rule = "#f4f8fe", "#c0d2e3", "#37556d"
    green, orange, sky = "#55e0c6", "#ffca7e", "#96ccff"
    shapes = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="848" viewBox="0 0 1280 848" role="img" aria-labelledby="title desc">',
              '<title id="title">Can distant survivors keep sharing news?</title>',
              '<desc id="desc">An illustration of two pairs separating, followed by two distinct tests. Permanent pairs pass a sufficient numerical test in ranks two, three and four. In the controlled quantum test, the best chance of learning a fresh bit falls toward random guessing.</desc>',
              '<rect width="1280" height="848" rx="16" fill="#0d2135"/>',
              '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def text(x, y, label, size=20, color=ink, weight=400, align="start"):
        shapes.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{align}">{escape(label)}</text>')

    def line(x, y, u, v, color=rule, w=1, dash="none"):
        shapes.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{color}" stroke-width="{w}" stroke-linecap="round" stroke-dasharray="{dash}"/>')

    def point(x, y, r, color):
        shapes.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')

    def pair(x, y, color, sign):
        line(x-10, y-8*sign, x+10, y+8*sign, color, 4)
        for i in (-1, 1):
            point(x+10*i, y+8*i*sign, 6.8, color)

    text(46, 59, "Can distant survivors keep sharing news?", 37, ink, 700)
    text(46, 107, "One outward branch", 23, sky, 700)
    text(46, 144, "Each pair can stay bound as the distance", 20, pale)
    text(46, 174, "between the two pairs keeps growing.", 20, pale)
    text(46, 209, "A shared memory can outlast a useful link.", 20, ink)
    for sign, color in ((1, orange), (-1, green)):
        line(605, 150+22*sign, 1182, 150+77*sign, color, 1.5, "5 8")
        for i in range(4):
            pair(605+189*i, 150+sign*(22+18*i), color, (-1)**i*sign)
    text(877, 157, "Time from minimum size   →", 18, pale, 400, "middle")
    line(46, 260, 1234, 260)
    line(625, 288, 625, 644)
    text(46, 306, "Two permanent pairs", 27, green, 700)
    text(46, 343, "Histories passing the mechanical test by time 128", 19, pale)
    text(46, 373, "256 draws at each rank, counting either branch", 18, pale)
    for i, r in enumerate(data["census"]):
        x, y = 165, 429+65*i
        count, both = r["at_least_one_and_both"][-1]
        text(48, y+7, f'Rank {r["rank"]}', 21)
        line(x, y, x+count*10.5, y, green, 19)
        line(x, y, x+both*10.5, y, sky, 19)
        text(x+count*10.5+24, y+8, str(count), 22, ink, 700)
    totals = [r["at_least_one_and_both"][-1][1] for r in data["census"]]
    text(46, 615, f"Both branches passed in {totals[0]}, {totals[1]} and {totals[2]} draws.", 18, sky)
    text(46, 644, "An inconclusive test can miss a surviving pair.", 18, pale)
    text(665, 306, "A new bit sent later", 27, orange, 700)
    text(665, 343, "Best advantage over a random guess", 19, pale)
    text(665, 373, "Fixed quantum receivers with unlimited waiting", 18, pale)
    for j, tag in enumerate(("10⁻⁵", "10⁻⁷", "10⁻⁹")):
        y = 420+66*j
        text(667, y+6, tag, 18, pale)
        line(743, y, 1206, y)
    previous = None
    for i, r in enumerate(data["phases"]["fixed"]):
        x = 751+109*i
        y = round(420+33*(-log10(r["advantage"])-5), 3)
        if previous:
            line(*previous, x, y, orange, 3)
        point(x, y, 6.5, orange)
        previous = (x, y)
        text(x, 608, str(r["start"]), 18, ink, 400, "middle")
    text(963, 644, "Time of the fresh choice", 18, pale, 400, "middle")
    line(46, 677, 1234, 677)
    text(46, 722, "What would restore contact?", 25, sky, 700)
    text(46, 764, "A source and receiver growing almost as fast as their separation can exchange two successive bits.", 21)
    text(46, 802, "That design requires external control, a blank register and growth beyond what the unforced group permits.", 19, pale)
    return "\n".join(shapes+["</g>", "</svg>", ""])


if __name__ == "__main__":
    OUT.write_text(render())
