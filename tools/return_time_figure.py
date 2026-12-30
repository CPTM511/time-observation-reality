"""Note 41. Relative launch times and tests for common events."""
from fractions import Fraction
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/return-times.svg"


def render():
    data = json.loads((ROOT/"experiments/return_times.json").read_text())
    rates = data["routes"]
    aligned = Fraction(next(r for r in data["paths"] if r["rule"] == "delay")
                       ["direct_and_best"][1][0])
    ink, grey, teal, blue, rust = "#102f46", "#435e72", "#00685d", "#295b99", "#a84423"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="1020" viewBox="0 0 1280 1020" role="img" aria-labelledby="t d">',
           '<title id="t">Two routes can agree on a history in either direction</title>',
           '<desc id="d">The long route starts at tick zero and returns at six. The short route starts at one and returns at five. Both turn at three. In a separate example with simultaneous starts, 62.5 percent match, 37.5 percent use both current inputs and 25 percent work for all four inputs.</desc>',
           '<rect width="1280" height="1020" rx="16" fill="#eef3f7"/>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def text(x, y, label, size=23, color=grey, bold=False, anchor="start"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{anchor}" fill="{color}">{escape(label)}</text>')

    def box(x, y, w, h, c="white", radius=14):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{c}"/>')

    def path(d, c, w=3):
        out.append(f'<path d="{d}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" fill="none"/>')

    text(44, 59, "Can two routes carry the same history?", 41, ink, True)
    text(46, 101, "Two independent fair bits travel to two separate terminals. Both routes bring the signal back.", 24)
    box(32, 133, 1216, 418)
    text(65, 183, "A shorter round trip calls for a later start", 30, ink, True)
    text(65, 222, "The two trips differ by two ticks. Delaying the second launch by one tick aligns the turns.", 23)
    box(684, 253, 72, 192, "#d9f1e9", 10)
    text(68, 284, "Tick", 22)
    for i in range(7):
        x = 270+150*i
        text(x, 284, str(i), 23, ink, True, "middle")
        path(f"M{x} 302 v132", "#9eb8c4", 1.5)
    for y, length, c in ((337, 6, blue), (413, 4, teal)):
        text(68, y+7, f"{length} ticks", 24, c, True)
        a, b = 720-75*length, 720+75*length
        path(f"M{a} {y} H{b}", c, 6)
        for x in (a, b):
            out.append(f'<circle cx="{x}" cy="{y}" r="10" fill="{c}"/>')
        box(706, y-14, 28, 28, c, 3)
    for x, word in ((270, "Launch"), (420, "Launch"), (720, "Both turn"), (1020, "Return"), (1170, "Return")):
        text(x, 474, word, 22, ink, x == 720, "middle")
    text(66, 521, f"With 1% independent errors on the delayed copies, both terminals read the pair correctly {float(100*aligned):.2f}% of the time.", 22, teal, True)

    box(32, 573, 1216, 342)
    text(65, 622, "What if both signals leave at the same tick?", 30, ink, True)
    text(65, 660, "A reversible rule that attains the matching limit sometimes routes an older bit. All trials count.", 23)
    for i, (key, label, color) in enumerate((
            ("correct", "Both values match", blue),
            ("both_direct", "Both come from the new inputs", teal),
            ("all_interventions", "Every alternative input works", rust))):
        y = 711+67*i
        p = float(Fraction(rates[key]))
        text(67, y+8, label, 23, ink, True)
        box(465, y-14, 585, 28, "#e8eef2", 5)
        box(465, y-14, round(585*p, 3), 28, color, 5)
        text(1197, y+9, f"{100*p:g}%", 28, color, True, "end")
    text(65, 894, "The last test varies both new bits while keeping the previous state and random choices fixed.", 21)

    text(49, 961, "Reversing the history exchanges launches and returns. The same two turns still coincide.", 24, ink, True)
    text(50, 995, "The timing relation alone cannot select a past.", 23)
    return "\n".join(out+["</g>", "</svg>", ""])


if __name__ == "__main__":
    OUT.write_text(render())
