"""Illustrate a loop with consistent orientation and inconsistent clock offsets."""
from fractions import Fraction
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/overlap-order.svg"


def render():
    data = json.loads((ROOT / "experiments/overlap_order.json").read_text())["single_clock"]
    selected = float(Fraction(data["all_forced"]))
    conflict = float(Fraction(data["conflict_given_forced"]))
    bg, white, dim, rule = "#0b2032", "#f6faff", "#bed3e0", "#37576b"
    sea, amber, steel = "#76e7ca", "#ffd088", "#204559"
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1220" height="662" viewBox="0 0 1220 662" role="img" aria-labelledby="title desc">',
           '<title id="title">The same reading direction can hide a clock conflict</title>',
           '<desc id="desc">A pair of six-bit logs has only one possible alignment. If every edge around a square has a shift of plus one, the shifts sum to four instead of zero. The chart counts conflicts in the specified independent pair model.</desc>',
           f'<rect width="1220" height="662" rx="16" fill="{bg}"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def text(x, y, label, color=white, size=20, bold=400, anchor="start"):
        svg.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{bold}" text-anchor="{anchor}">{escape(label)}</text>')

    def box(x, y, w, h, color, r=0):
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}"/>')

    text(44, 58, "One reading direction, four incompatible clock offsets", size=36, bold=700)
    text(45, 99, "Each neighboring pair shares a separate pulse stream. Their records can start up to one pulse apart.", dim, 21)
    box(45, 128, 1130, 2, rule)
    box(610, 159, 2, 278, rule)
    text(45, 174, "One pair", sea, 23, 700)
    text(655, 174, "Around a square", sea, 23, 700)
    x, y = "001011", "010111"
    assert [(g, rev) for g in (-1, 0, 1) for rev in (False, True)
            if all(x[i] == (y[::-1] if rev else y)[i-g] for i in range(6)
                   if 0 <= i-g < 6)] == [(1, False)]
    for j, seq in enumerate((x, y)):
        top = 211+j*65
        text(45, top+36, "AB"[j], white, 24, 700)
        for i, bit in enumerate(seq):
            left = 96+64*(i+j)
            active = 1 <= i+j <= 5
            box(left, top, 56, 55, sea if active else steel, 6)
            text(left+28, top+38, bit, bg if active else white, 30, 700, "middle")
    text(45, 383, "Only one match fits. B starts one pulse", white, 21)
    text(45, 415, "after A. Both read in the same direction.", white, 21)
    for x, y, label in [(741, 226, "A"), (1035, 226, "B"), (1035, 331, "C"), (741, 331, "D")]:
        svg.append(f'<circle cx="{x}" cy="{y}" r="23" fill="{steel}"/>')
        text(x, y+8, label, white, 21, 700, "middle")
    for x, y, angle in [(888, 226, 0), (1035, 278, 90), (888, 331, 180), (741, 278, 270)]:
        half = 110 if angle % 180 == 0 else 23
        svg.append(f'<path transform="translate({x} {y}) rotate({angle})" d="M{-half} 0 H{half} m-10 -8 l10 8 -10 8" fill="none" stroke="{amber}" stroke-width="3"/>')
    for x, y in [(888, 217), (1075, 286), (888, 323), (701, 286)]:
        text(x, y, "+1", amber, 20, 700, "middle")
    text(888, 287, "Sum = +4", amber, 23, 700, "middle")
    text(655, 383, "With one start time per reader, the shifts", white, 21)
    text(655, 415, "must add to zero on every closed route.", white, 21)
    box(45, 456, 1130, 2, rule)
    text(45, 503, f"All four matches are unique in {selected:.2%} of squares. Among those squares", white, 23, 700)
    split = round(1130*conflict)
    box(45, 528, split, 20, amber)
    box(45+split, 528, 1130-split, 20, sea)
    text(45, 587, f"{conflict:.2%} have conflicting offsets", amber, 22, 700)
    text(1175, 587, f"{1-conflict:.2%} fit one set of offsets", sea, 22, 700, "end")
    text(45, 631, "The model allows a separate start at every port. An unmeasured delay on a link can also produce a conflict.", dim, 18)
    return "\n".join(svg+["</g></svg>\n"])


if __name__ == "__main__":
    OUT.write_text(render())
