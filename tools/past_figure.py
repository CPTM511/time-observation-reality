"""Draw the matched change of access in note 9, using stored probabilities."""
from fractions import Fraction
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/shared-past.svg"


def render():
    data = json.loads((ROOT / "experiments/shared_past.json").read_text())
    row, = [x for x in data["routing"] if x["full_fraction"] == "1/4"]
    white, dim, edge = "#f6f9ff", "#bcd2df", "#42677d"
    mint, blue, gold = "#72e9c1", "#afd3ff", "#ffd090"
    dark = "#0d2436"
    doc = ['<svg xmlns="http://www.w3.org/2000/svg" width="1220" height="534" viewBox="0 0 1220 534" role="img" aria-labelledby="t d">',
           '<title id="t">The same event reaches different readers</title>',
           '<desc id="d">One excitation per pair. The first reader always has carrier 1 and succeeds 90 percent of the time. A second reader with carrier 3 is at chance. With carrier 2 and an inverted readout, that reader gives the same answer as the first, even on mistakes.</desc>',
           f'<rect width="1220" height="534" rx="16" fill="{dark}"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def text(x, y, value, color=white, size=18, weight=400, anchor="start"):
        doc.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(value)}</text>')

    def line(d, color=edge, width=1):
        doc.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" stroke-linejoin="round" fill="none"/>')

    def route(x, second, name, caption, color):
        text(x+270, 160, name, white, 23, 650, "middle")
        for i in range(2):
            left = x+38+248*i
            doc.append(f'<rect x="{left}" y="189" width="216" height="92" rx="45" fill="#19394c" stroke="{edge}"/>')
            text(left+108, 216, "Pair A" if i == 0 else "Pair B", dim, 16, 500, "middle")
        positions = (x+100, x+192, x+348, x+440)
        for j, xx in enumerate(positions):
            fill = mint if j == 0 else color if j == second else edge
            doc.append(f'<circle cx="{xx}" cy="249" r="20" fill="{fill}"/>')
            text(xx, 256, str(j+1), dark if j in (0, second) else white, 20, 700, "middle")
        for j, dest, label, field, hue in [(0,x+100,"First reader","first",mint),
                                          (second,x+383,"Second reader","other_pair" if second == 2 else "partner_after_inversion",color)]:
            line(f"M{positions[j]} 269 V296 H{dest} V327 m-6 -7 l6 7 6 -7", hue, 2.5)
            text(dest, 358, label, dim, 18, 500, "middle")
            text(dest, 400, f"{float(Fraction(row[field])):.0%}", hue, 32, 700, "middle")
        text(x+270, 445, caption, white, 17, 400, "middle")

    text(40, 53, "Can two readers recover the same event?", size=34, weight=700)
    text(40, 92, "One excitation in each pair of carriers. Only the second reader’s access changes.", dim, 21)
    line("M40 115H1180 M610 136V457 M40 469H1180")
    route(34, 2, "Read from different pairs", "The second reader gets no evidence about the bit.", gold)
    route(644, 1, "Read opposite members of one pair", "Invert the second result. Both readers now err together.", blue)
    text(40, 507, "Percentages show the chance of a correct answer in a model with 25% joint Clifford settings.", dim, 18)
    return "\n".join(doc+["</g></svg>\n"])


if __name__ == "__main__":
    OUT.write_text(render())
