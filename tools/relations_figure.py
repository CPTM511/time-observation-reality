"""Figure for note 10. Plot exact limiting probabilities at four finite sizes."""
from html import escape
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/moving-relations.svg"


def render():
    data = json.loads((ROOT / "experiments/moving_relations.json").read_text())["late"]
    mint, amber, blue = "#70ead1", "#ffd083", "#9fcfff"
    white, hint, rule, dark = "#f3f8ff", "#bed0df", "#375568", "#0c2134"
    doc = ['<svg xmlns="http://www.w3.org/2000/svg" width="1220" height="600" viewBox="0 0 1220 600" role="img" aria-labelledby="title desc">',
           '<title id="title">Readers can agree and still miss the event</title>',
           '<desc id="desc">In a model with moving links, agreement between two late signs rises from 57.68 to 99.87 percent. The chance of recovering the new bit from one late sign remains close to 50 percent.</desc>',
           f'<rect width="1220" height="600" rx="16" fill="{dark}"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def label(x, y, s, color=white, size=19, weight=400, anchor="start"):
        doc.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(s)}</text>')

    def line(points, stroke=rule, w=1):
        doc.append(f'<path d="{points}" fill="none" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/>')

    label(42, 55, "Two distant readers can agree and still miss the event", size=34, weight=700)
    label(42, 96, "One fresh bit enters a changing network. Both readers know the entire sequence of attempted moves.", hint, 20)
    line("M42 121 H1178 M820 149 V496 M42 518 H1178")
    for j, (desc, color) in enumerate([("Two signs agree", mint), ("One sign identifies the bit", amber)]):
        x = 135+286*j
        line(f"M{x-22} 156 H{x+3}", color, 4)
        label(x+15, 163, desc, color, 19, 600)

    def y(v):
        return round(440-470*(v-.5), 3)

    for v in (.5, .6, .7, .8, .9, 1.):
        level = y(v)
        line(f"M115 {level} H773")
        label(95, level+6, f"{v:.0%}", hint, 17, anchor="end")
    for i, name in enumerate(("100", "10,000", "1 million", "100 million")):
        label(135+198*i, 474, name, hint, 18, anchor="middle")
    label(435, 502, "Number of sites", hint, 17, anchor="middle")
    for field, color in (("fresh_agreement", mint), ("fresh_accuracy", amber)):
        points = [(135+198*j, y(row[field])) for j, row in enumerate(data)]
        line("M"+" L".join(f"{x} {h}" for x, h in points), color, 3.5)
        for j, (x, h) in enumerate(points):
            if field == "fresh_agreement":
                doc.append(f'<circle cx="{x}" cy="{h}" r="7" fill="{color}"/>')
            else:
                doc.append(f'<rect x="{x-6}" y="{h-6}" width="12" height="12" fill="{color}"/>')
    end = data[-1]
    label(853, 163, "At 100 million sites", blue, 23, 700)
    label(853, 236, f"{end['fresh_agreement']:.2%}", mint, 48, 700)
    label(853, 271, "agreement between readers", white, 19)
    label(853, 349, f"{end['fresh_accuracy']:.3%}", amber, 48, 700)
    label(853, 383, "accuracy about the event", white, 19)
    label(853, 442, "Exact recovery takes 50 million", hint, 18)
    label(853, 469, "signs on average.", hint, 18)
    label(42, 552, "Each point is the long-time limit at fixed size. The background has about ten disagreements on average.", hint, 18)
    label(42, 579, "The connecting lines guide the eye. These predictions use a highly ordered model. No observations enter the plot.", hint, 17)
    return "\n".join(doc+["</g></svg>\n"])


if __name__ == "__main__":
    OUT.write_text(render())
