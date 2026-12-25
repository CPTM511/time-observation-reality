"""Draw the shell and communication scalings from the formulas in note 14."""
from fractions import Fraction
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/observer-dimension.svg"


def render():
    d = json.loads((ROOT / "experiments/observer_dimension.json").read_text())
    by_order = {(x["dimension"], x["degree"]): x for x in d["shells"]}
    bg, white, dim, rule = "#0b2032", "#f6faff", "#bed3e0", "#37576b"
    mint, amber, blue = "#76e7ca", "#ffd088", "#9cc9ff"
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1220" height="716" viewBox="0 0 1220 716" role="img" aria-labelledby="title desc">',
           '<title id="title">Reading a constant sign and receiving new messages</title>',
           '<desc id="desc">When distance doubles in three dimensions, squared evidence from a steady source doubles with white noise. For a transfer between nearby locations it halves. The bound on the flow of new information from a source also halves.</desc>',
           f'<rect width="1220" height="716" rx="16" fill="{bg}"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def text(x, y, label, color=white, size=20, weight=400, anchor="start"):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(label)}</text>')

    def box(x, y, w, h, color, r=0):
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}"/>')

    text(44, 57, "What changes when the distance doubles?", size=36, weight=700)
    text(46, 101, "Compare a steady signal with a stream of new messages in a model of diffusion.", dim, 22)
    box(46, 128, 1128, 2, rule)
    text(48, 181, "Space", white, 21, 700)
    for i, (title, caption) in enumerate((("Steady source", "Snapshot evidence"),
                                           ("Local transfer", "Snapshot evidence"),
                                           ("New messages", "Upper bound on rate"))):
        x = 275+i*310
        text(x, 173, title, white, 22, 700)
        text(x, 204, caption, dim, 18)
    for i, dimen in enumerate((3, 4, 5)):
        y = 233+i*83
        a, b = by_order[dimen, 0], by_order[dimen, 1]
        if i == 0:
            box(40, y-4, 1140, 75, "#19394b", 10)
        text(50, y+38, f"{dimen} dimensions", white, 21, 700)
        for j, key in enumerate((a["static_ratio"], b["static_ratio"], a["response_gap_ratio"])):
            ratio = Fraction(key)
            x = 275+j*310
            color = mint if ratio > 1 else blue if ratio == 1 else amber
            box(x, y+23, 184, 16, "#35566a", 4)
            box(x, y+23, float(ratio*92), 16, color, 4)
            box(x+91, y+15, 2, 32, white)
            text(x+202, y+39, str(ratio)+"×", color, 22, 700)
    box(46, 480, 1128, 2, rule)
    text(46, 523, "Each white tick marks the value at the original distance.", dim, 19)
    text(46, 568, "A steady source adds a quantity. A local transfer adds it in one place and removes it nearby.", white, 21)
    text(46, 609, "The first two columns compare squared signal relative to independent noise in a growing shell.", white, 21)
    text(46, 650, "The last compares the information bound for a driven source with conserved noise, at fixed input budget.", white, 19)
    text(46, 688, "Continuum scaling laws for the model. The bars compare ratios within each column.", dim, 18)
    return "\n".join(svg+["</g></svg>\n"])


if __name__ == "__main__":
    OUT.write_text(render())
