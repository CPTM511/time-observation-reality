"""A complete sweep and an unannounced encounter, from research note 13."""
from fractions import Fraction
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/collision-order.svg"


def render():
    data = json.loads((ROOT / "experiments/collision_order.json").read_text())
    bg, white, dim, rule = "#0b2032", "#f6faff", "#bed3e0", "#37576b"
    mint, amber, blue = "#76e7ca", "#ffd088", "#9cc9ff"
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1220" height="734" viewBox="0 0 1220 734" role="img" aria-labelledby="title desc">',
           '<title id="title">When can two passing carriers read a common fact?</title>',
           '<desc id="desc">Eight carriers begin with blank registers, share the global parity after one sweep and erase it after two. Sampling an encounter without a phase label gives only 50.25 percent accuracy at size 100.</desc>',
           f'<rect width="1220" height="734" rx="16" fill="{bg}"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def text(x, y, label, color=white, size=20, weight=400, anchor="start"):
        svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(label)}</text>')

    def box(x, y, w, h, color, r=0):
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}"/>')

    text(44, 57, "A perfect record can be hard to find", size=38, weight=700)
    text(46, 99, "Eight carriers move in opposite directions. In one sweep, every opposite pair meets once.", dim, 22)
    box(46, 128, 1128, 2, rule)
    # Entries follow carrier identity. The physical positions rotate by four.
    bits = [1, 1, 0, 0, 1, 0, 1, 1]
    mem = [0]*8
    assert sum(bits) % 2 == 1
    for row in range(4):
        y = 155+row*57
        text(46, y+30, ("Input bits", "Blank memory", "After one sweep", "After two sweeps")[row], white, 20, 700)
        if row >= 2:
            for p in range(0, 8, 2):
                for m in range(1, 8, 2):
                    mem[p] ^= bits[m]
                    mem[m] ^= bits[p]
        for i, bit in enumerate(bits if row == 0 else mem):
            x = 289+62*i+13*(i//2)
            face = (mint if i % 2 == 0 else blue) if row in (0, 2) else "#234358"
            box(x, y, 52, 41, face, 6)
            text(x+26, y+29, str(bit), bg if row in (0, 2) else white, 24, 700, "middle")
        text(858, y+28, ("Five ones, an odd total", "No evidence yet", "Every pair reads odd", "Back to blank")[row],
             amber if row == 2 else dim, 20, 700 if row == 2 else 400)
        if row == 2:
            assert mem == [0, 1]*4
    assert not any(mem)
    text(46, 410, "Columns follow individual carriers. Green and blue mark the two directions. A pair compares its two memory bits.", dim, 18)
    box(46, 436, 1128, 2, rule)
    text(46, 481, "What if the reader has no timing cue?", white, 25, 700)
    text(46, 518, "Best accuracy at a random encounter across two sweeps, averaged over balanced arrangements and fair inputs.", dim, 18)
    rows = [r for r in data["examples"] if r["sites"] in (4, 10, 20, 50, 100)]
    for i, row in enumerate(rows):
        x = 46+i*231
        box(x, 548, 204, 107, "#18394e", 9)
        text(x+15, 583, f"{row['sites']} carriers", dim, 18)
        text(x+15, 632, f"{float(Fraction(row['local'])):.2%}", amber, 32, 700)
    text(46, 702, "Chance is 50%. A reader sees only the two incoming carriers. The model supplies blank memory at the start.", white, 19)
    return "\n".join(svg+["</g></svg>\n"])


if __name__ == "__main__":
    OUT.write_text(render())
