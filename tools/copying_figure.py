"""Research note 35. Two ways to sample a common event."""
import json
from fractions import Fraction
from html import escape
from math import ceil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/copying-geometry.svg"


def render():
    d = json.loads((ROOT/"experiments/copying_geometry.json").read_text())
    f, cubic, ring = d["far"], d["cubic"][3], d["ring"]
    ink, grey, green, blue, rust = "#102e48", "#415d71", "#006756", "#285a9e", "#a23e1c"
    pale = "#e1eaf2"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="1250" viewBox="0 0 1280 1250" role="img" aria-labelledby="tit desc">',
           '<title id="tit">Which events reach distant readers?</title>',
           '<desc id="desc">A sampled pair commonly traces back to one event. An event selected at birth rarely reaches two distant places. Eight shared causes leave little accessible evidence of their order. Three diagrams show the dependence on the contact geometry.</desc>',
           '<rect width="1280" height="1250" rx="15" fill="#f2f6f9"/>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def text(x, y, s, size=22, color=grey, bold=False, align="start"):
        out.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{color}">{escape(s)}</text>')

    def box(x, y, w, h, color="white", r=14):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}"/>')

    def line(x, y, u, v, color, size=4):
        out.append(f'<path d="M{x} {y} L{u} {v}" stroke="{color}" stroke-width="{size}" stroke-linecap="round"/>')

    def dot(x, y, r, color):
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')

    text(52, 64, "Which events reach distant readers?", 45, ink, True)
    text(54, 107, "One stationary binary line    /    1,000 steps of separation    /    Neighbour correlation 0.99999", 24)
    for start in (44, 652):
        box(start, 141, 584, 430)
    text(76, 191, "Start from two readings", 30, ink, True)
    text(684, 191, "Start from one new event", 30, ink, True)
    text(76, 229, "Choose two sites at an ordinary instant.")
    text(684, 229, "Choose one occurrence before it spreads.")
    line(95, 277, 572, 277, pale)
    for i in range(17):
        dot(95+30*i, 277, 6, "#bdcddd")
    for x in (125, 545):
        line(x, 277, 335, 355, green, 5)
        dot(x, 277, 11, green)
    dot(335, 355, 11, green)
    text(335, 394, "One origin behind both signs", 20, green, True, "middle")
    line(731, 277, 1151, 277, pale)
    for x in (731, 1151):
        dot(x, 277, 11, "#9db2c2")
    for x, y in ((870, 303), (960, 286), (996, 322)):
        line(941, 355, x, y, rust)
        dot(x, y, 7, rust)
    dot(941, 355, 11, rust)
    text(941, 394, "Most families disappear early", 20, rust, True, "middle")
    p = float(f["same"])**(1/f["channels"])
    cap = float(Fraction(f["selected_cap"]))
    text(76, 464, f"{100*p:.3f}%", 52, green, True)
    text(684, 464, f"At most {ceil(100000*cap)/1000:.3f}%", 46, rust, True)
    text(76, 511, "Chance of the same actual origin.")
    text(76, 542, "Long-lived families fill more snapshots.")
    text(684, 511, "Chance of simultaneous copies that far")
    text(684, 542, "apart, anywhere, with unlimited time.")
    box(44, 595, 1192, 287)
    text(76, 644, "Can both readers date the same eight events?", 30, ink, True)
    text(76, 685, "Two outward regions, 100 sites each. Each reader works alone at a stationary instant.")
    for i, (label, v, color, prefix) in enumerate((
            ("All eight sign pairs agree", f["agreement"], blue, ""),
            ("All eight origins shared", f["same"], green, ""),
            ("Both orders correct, given shared origins", f["short_cap"], rust, "≤ "))):
        y = 731+54*i
        text(76, y, label, 22, ink)
        box(531, y-18, 492, 19, pale, 3)
        box(531, y-18, round(492*float(v), 3), 19, color, 1)
        percent = ceil(1e6*float(v))/1e4 if prefix else 100*float(v)
        text(1196, y, prefix+f"{percent:.4f}%", 23, color, True, "end")
    text(52, 940, "Where can this rule run in reverse?", 32, ink, True)
    for i in range(3):
        box(44+i*400, 966, 392, 231)
    for i, (title, desc, end, color) in enumerate((
            ("Binary ring", "A reversible equilibrium", "exists for every ring size.", green),
            ("Three-colour ring", "Ratio at 75% copying", ring["ratio"]+" on a four-step cycle.", rust),
            ("Cubic grid", "Best limiting odds factor", f"{float(cubic['factor']):.3f} at 99% copying.", blue))):
        x = 240+400*i
        if i < 2:
            pts = [(x-46, 1012), (x+46, 1012), (x+46, 1058), (x-46, 1058)]
            for a, b in zip(pts, pts[1:]+pts[:1]):
                line(*a, *b, grey, 3)
            for j, t in enumerate(pts):
                dot(*t, 11, ([green, blue, green, blue] if not i else [green, blue, blue, rust])[j])
        else:
            for shift in (0, 25):
                for j in range(2):
                    u, v = x-44+shift, 1029-shift
                    line(u+j*63, v, u+j*63, v+47, grey, 3)
                    line(u, v+j*47, u+63, v+j*47, grey, 3)
                    for k in range(2):
                        dot(u+j*63, v+k*47, 6, blue)
                        if not shift:
                            line(u+j*63, v+k*47, u+j*63+25, v+k*47-25, blue, 3)
        text(x, 1111, title, 25, color, True, "middle")
        text(x, 1148, desc, 21, ink, False, "middle")
        text(x, 1176, end, 21, ink, False, "middle")
    text(52, 1232, "Conditional model results    /    Diagrams schematic    /    Time, Observation & Reality    /    Research note 35", 19)
    return "\n".join(out+["</g>", "</svg>", ""])


if __name__ == "__main__":
    OUT.write_text(render())
