"""Note 42. Denominators for common origin and the reversed encounter."""
from html import escape
from math import floor, ceil
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/twin-origins.svg"


def render():
    data = json.loads((ROOT/"experiments/twin_origins.json").read_text())
    constrained, _, ordinary = data["samples"]
    ink, grey, teal, blue = "#102e44", "#456074", "#00685e", "#275c9a"
    pale, soft = "#e4ecf2", "#edf3f7"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="1050" viewBox="0 0 1280 1050" role="img" aria-labelledby="t d">',
           '<title id="t">How many objects still have a twin?</title>',
           '<desc id="d">In a 126-unit equilibrium with single births allowed, over 98 percent of matching pairs share a birth but fewer than one percent of individual objects have a surviving twin. Requiring every shape to occur an even number of times changes both figures to over 99 percent.</desc>',
           f'<rect width="1280" height="1050" rx="16" fill="{soft}"/>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def text(x, y, label, size=23, color=grey, bold=False, anchor="start"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{anchor}" fill="{color}">{escape(label)}</text>')

    def box(x, y, w, h, c="white", r=14):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')

    def line(x, y, x2, y2, c, w=3):
        out.append(f'<path d="M{x} {y} L{x2} {y2}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>')

    def dot(x, y, c):
        out.append(f'<circle cx="{x}" cy="{y}" r="13" fill="{c}"/>')

    text(44, 59, "How many objects still have a twin?", 42, ink, True)
    text(46, 102, "A reversible model of 126 interchangeable units. Each pair of bound units carries twelve marks.", 24)
    box(32, 136, 1216, 313)
    text(65, 187, "One shared birth can be followed by a shared undoing", 30, ink, True)
    for i, label in enumerate(("Free units", "Form together", "Separate", "Meet again", "Free units")):
        x = 150+245*i
        if i:
            line(x-152, 293, x-93, 293, "#7890a1")
            for direction in (-1, 1):
                line(x-152, 293, x-142, 293+direction*9, "#7890a1")
                line(x-93, 293, x-103, 293+direction*9, "#7890a1")
        if i in (0, 4):
            for dx, dy in ((-40, -20), (15, -37), (40, 20), (-15, 37)):
                dot(x+dx, 293+dy, grey)
        else:
            if i in (1, 3):
                box(x-67, 231, 134, 124, pale, 25)
                line(x, 265, x, 321, grey, 5)
            for j, color in enumerate((teal, blue)):
                y = 293+(2*j-1)*(44 if i == 2 else 28)
                line(x-44, y, x+44, y, color, 7)
                dot(x-44, y, color)
                dot(x+44, y, color)
                for r in range(4):
                    line(x+14*r-21, y-7, x+14*r-21, y+7, color)
        text(x, 388, label, 22, ink, True, "middle")
    text(640, 427, "The same two records survive changes of parts. Their future reunion can erase the marks in reverse order.", 21, grey, False, "middle")

    box(32, 472, 1216, 461)
    text(64, 523, "How the sampling rule changes the answer", 30, ink, True)
    for i, (x, label, detail, key) in enumerate(((66, "Start with a matching pair", "Were they born together?", "pair"),
                                                 (665, "Start with one object", "Is its twin still present?", "one"))):
        text(x, 573, label, 26, ink, True)
        text(x, 607, detail, 23)
        for j, (row, title, color) in enumerate(((ordinary, "Single births and deaths allowed", blue),
                                                (constrained, "Even counts of every shape required", teal))):
            y = 660+112*j
            low, high = (float(row[key+"_"+side]) for side in ("min", "max"))
            text(x, y, title, 21, grey)
            box(x, y+18, 502, 20, pale, 4)
            box(x, y+18, round(502*low, 2), 20, color, 3)
            text(x, y+70, f"{floor(low*10000)/100:.2f}% to {ceil(high*10000)/100:.2f}%", 25, color, True)
    line(626, 552, 626, 856, pale)
    text(65, 897, "Bars show lower bounds on a 0–100% scale. Each interval gives mathematical bounds, without sampling error.", 21)
    text(47, 986, "A rare match can carry strong evidence of a common birth.", 28, ink, True)
    text(48, 1023, "Most objects can still be alone. Both estimates count objects or pairs present at ordinary times.", 23)
    return "\n".join(out+["</g>", "</svg>", ""])


if __name__ == "__main__":
    OUT.write_text(render())
