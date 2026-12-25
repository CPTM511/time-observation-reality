"""Compare the history weights and available time with the separate finite test."""
from fractions import Fraction
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/history-volume.svg"


def render():
    data = json.loads((ROOT/"experiments/history_volume.json").read_text())
    ink, dim, line = "#f2f8ff", "#b9cede", "#375064"
    gold, green, blue = "#ffcb7c", "#60e0c1", "#86c7ff"
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="840" viewBox="0 0 1280 840" role="img" aria-labelledby="title desc">',
             '<title id="title">How many pairs can move together?</title>',
             '<desc id="desc">The negative log probability of a fixed share of compact slow pairs grows faster in three dimensions than two. Time in the dense interval shrinks in ranks three and four. A separate trial has captures but no repeated receipts.</desc>',
             '<rect width="1280" height="840" rx="18" fill="#0e2236"/>',
             '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def label(x, y, s, size=20, color=ink, bold=400, align="start"):
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{bold}" text-anchor="{align}">{escape(s)}</text>')

    def rule(x1, x2, y, color=line, width=1):
        parts.append(f'<line x1="{x1}" x2="{x2}" y1="{y}" y2="{y}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>')

    label(48, 61, "How many pairs can move together?", 38, ink, 700)
    label(48, 101, "Search both branches at any instant up to the size limit. Allow all pairings and close encounters.", 21, dim)
    rule(48, 1232, 128)
    label(48, 169, "Cost of finding f N disjoint pairs", 25, green, 700)
    label(735, 169, "Time until the size limit", 25, gold, 700)
    label(48, 201, "Leading coefficient of −log probability / (f N log N)", 19, dim)
    label(735, 201, "Power of N in bond cycles on each arm", 19, dim)
    label(48, 245, "Rank", 18, dim)
    label(143, 245, "Core", 18, dim)
    label(275, 245, "Less costly", 17, dim)
    label(656, 245, "More costly", 17, dim, 400, "end")
    label(735, 245, "Shorter", 17, dim)
    label(1036, 245, "0", 17, dim, 400, "middle")
    label(1230, 245, "Longer", 17, dim, 400, "end")
    rates = {(r["d"], r["p"]): r for r in data["rates"]}
    for i, (d, p) in enumerate(((2, 2), (2, 3), (3, 2), (4, 2))):
        row = rates[d, p]
        a, b = (float(Fraction(row[key])) for key in ("cost", "clock"))
        y = 284+i*51
        if d == 3:
            parts.append(f'<rect x="30" y="{y-22}" width="1220" height="44" rx="6" fill="#19384d"/>')
        label(49, y+7, str(d), 21, ink, 700)
        label(143, y+7, str(p) if d == 2 else "2 or 3", 20)
        if 357+165*a < 610:
            rule(357+165*a, 610, y, line, 4)
        rule(277, 277+165*a, y, green, 10)
        label(299+165*a, y+7, f"{a:g}", 20, green, 700)
        rule(793, 1160, y+17, line, 1)
        x = 1036+920*b
        if b:
            rule(1036, x, y, gold, 6)
        parts.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{gold}"/>')
        label(x+15 if b >= 0 else x-15, y+7, ("+" if b > 0 else "")+row["clock"].replace("-", "−"),
              20, gold, 700, "start" if b >= 0 else "end")
    parts.append('<line x1="1036" x2="1036" y1="258" y2="460" stroke="#b9cede" stroke-dasharray="3 4"/>')
    label(48, 494, "A line has a smaller cost scale, f N log log N. These leading powers apply at large N under the stated flux law.", 19, dim)
    rule(48, 1232, 523)
    label(48, 568, "A separate eight-particle test", 26, blue, 700)
    label(48, 608, "256 histories in three dimensions", 20)
    label(48, 640, "Both arms, two forecast starts", 20, dim)
    rows = data["diagnostic"]["arms"]
    for x, name, key in zip((700, 935, 1155), ("Capture score", "One bit", "Two bits"),
                            ("capture", "one_bit", "two_bits")):
        label(x, 602, name, 20, dim, 400, "middle")
        for i, r in enumerate(rows):
            label(x, 647+i*45, str(sum(r[key]["law"]["counts"])), 28, blue, 700, "middle")
    for i in range(2):
        label(441, 647+i*45, f'Start {rows[i]["start"]:.1f}', 20)
    rule(48, 1232, 726)
    label(48, 767, "Counts refer to pair occurrences. One bit requires a separate source to leave two distinguishable energies.", 19, dim)
    label(48, 800, "Two bits require four distinguishable outcomes in the same pair. Both arms belong to the same history.", 18, dim)
    return "\n".join(parts+["</g>", "</svg>", ""])


if __name__ == "__main__":
    OUT.write_text(render())
