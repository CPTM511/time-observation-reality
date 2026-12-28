"""Illustrate one erased first encounter and the three sampling laws of note 32."""
import json
from html import escape
from math import ceil, floor, log10
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/assembly-order.svg"


def render():
    data = json.loads((ROOT/"experiments/assembly_order.json").read_text())
    row = next(row for row in data["sizes"] if row["n"] == 32)
    pop = data["populations"][-1]
    ink, grey, sea, rust, blue = "#102e48", "#405d71", "#006856", "#a2411d", "#2758a0"
    pale, green = "#e2ebf4", "#d7f0e8"
    o = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="1120" viewBox="0 0 1280 1120" role="img" aria-labelledby="tit desc">',
         '<title id="tit">Two objects can carry the same mistake</title>',
         '<desc id="desc">Both paths lose the same original second pair. Persistent motion improves exact recovery of all 32 first events, but a full passage remains rare. Searching a population and checking one pair give very different probabilities.</desc>',
         '<rect width="1280" height="1120" fill="#f3f7fa" rx="16"/>',
         '<g font-family="Arial, Helvetica, sans-serif">']

    def text(x, y, s, size=22, c=grey, bold=False, align="start"):
        o.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{c}" text-anchor="{align}">{escape(s)}</text>')

    def rect(x, y, width, height, color="white", radius=12):
        o.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" rx="{radius}" fill="{color}"/>')

    def line(x, y, xx, yy, c=grey, w=3):
        o.append(f'<line x1="{x}" y1="{y}" x2="{xx}" y2="{yy}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>')

    def arms(left, words, attached, highlighted):
        for y in (264, 324):
            x = left
            line(x, y, x+len(words)*84, y, ink, 5)
            rect(x-5, y-14, 11, 28, ink, 4)
            for i, word in enumerate(words):
                x += 13
                active = highlighted == i
                c, bg = (rust, "#ffe5d5") if active else (sea, green)
                rect(x, y-21, 65, 42, bg, 7)
                text(x+32, y+8, word, 23, c, True, "middle")
                x += 71
        if attached:
            line(x, 264, x, 324, ink, 5)

    def sci(s):
        v = float(s)
        k = floor(log10(v))
        power = str(k).translate(str.maketrans("-0123456789", "⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))
        return f"{v/(10**k):.2f} × 10{power}"

    text(46, 64, "Two objects can carry the same mistake", 43, ink, True)
    text(47, 106, "Every completed layer uses two bond types. Its order can be AB or BA.", 25)
    rect(40, 136, 1200, 318)
    text(74, 189, "Grow together", 28, ink, True)
    text(470, 189, "Peel one layer", 28, ink, True)
    text(825, 189, "Rebuild and separate", 28, ink, True)
    arms(81, ["AB", "BA"], True, 1)
    arms(483, ["AB"], True, None)
    arms(839, ["AB", "AB", "BA"], False, 1)
    for x in (336, 695):
        line(x, 294, x+65, 294, blue, 4)
        for dy in (-10, 10):
            line(x+53, 294+dy, x+65, 294, blue, 4)
    text(74, 394, "The second layer began as BA. It is now AB in both paths.", 26, rust, True)
    text(74, 429, "Agreement is exact. The initial event order is lost.", 22)
    rect(40, 478, 1200, 323)
    text(72, 529, "How often do both paths remember all 32 first completions?", 29, ink, True)
    for x, h in [(75, "Growth rule"), (795, "Correct if built from zero"), (1199, "Full passages per time unit")]:
        text(x, 580, h, 21, grey, True, "start" if x == 75 else "end")
    line(74, 597, 1202, 597, pale, 2)
    entries = [("Ordinary reversible walk", 0, rust), ("Slower central steps", 1, ink),
               ("Persistent direction", 2, sea), ("1% chance of reversal", 3, blue)]
    for i, (model, pos, color) in enumerate(entries):
        law = row["laws"][pos]
        size = 5 if not i else 2
        y = 634+45*i
        text(75, y, model, 24, color, True)
        text(795, y, f'{100*float(law["first"]):.{size}f}%', 25, color, True, "end")
        text(1199, y, sci(law["full_rate"]), 25, color, True, "end")
    rect(40, 825, 1200, 252)
    text(72, 875, "Does a match reveal a common origin?", 29, ink, True)
    text(72, 914, "16 layers, 1,024 interchangeable ends, any two free paths can meet.", 22)
    text(72, 979, f'{float(pop["any_agreement"])*100:.2f}%', 36, blue, True)
    text(72, 1017, "Chance of some equal pair among all free", 21)
    text(72, 1046, "paths at a random time.", 21)
    line(616, 945, 616, 1048, pale, 3)
    text(658, 979, f'≤ {ceil(100000*float(pop["equal_pair_origin_upper"]))/1000:.3f}%', 36, rust, True)
    text(658, 1017, "Chance of joint origin given a match for two", 21)
    text(658, 1046, f'paths drawn first from {pop["modal_free"]} free paths.', 21)
    text(43, 1105, "Model calculations. Each time unit is defined by one elementary transition rate.", 19)
    o.extend(["</g>", "</svg>"])
    return "\n".join(o)+"\n"


if __name__ == "__main__":
    OUT.write_text(render())
