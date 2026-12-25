"""Render the two tests from note 15 without external dependencies."""
from html import escape
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/relational-expansion.svg"


def render():
    data = json.loads((ROOT/"experiments/relational_expansion.json").read_text())
    rows = [x for x in data["limits"] if x["fixed"]]
    navy, ink, dim, light, teal, gold = "#10263b", "#f0f8fe", "#bad3e2", "#28485e", "#7ae2c7", "#ffcf82"
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="884" viewBox="0 0 1240 884" role="img" aria-labelledby="title desc">',
           '<title id="title">Can a bond select the dimension of space?</title>',
           '<desc id="desc">At distance limits of one, two and four times the equilibrium separation, the largest compact pair fractions occur at ranks two, three and four respectively. A prepared signal can be read on either side of the size minimum.</desc>',
           f'<rect width="1240" height="884" fill="{navy}" rx="16"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def text(x, y, label, size=21, color=ink, weight=400, align="start"):
        svg.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{align}">{escape(label)}</text>')

    def box(x, y, w, h, color, radius=0):
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{color}" rx="{radius}"/>')

    text(50, 60, "Which dimension favors a compact pair?", 37, weight=700)
    text(50, 102, "Count pairs at the instant of smallest overall size. Change only the allowed bond length.", 22, dim)
    text(50, 170, "Spatial rank", 22, weight=700)
    for j in range(3):
        x = 398+310*j
        text(x, 163, ["1×", "2×", "4×"][j]+" bond length", 22, weight=700, align="middle")
        values = [a["compactness"][j] for a in rows]
        for i, val in enumerate(values):
            y = 190+67*i
            win = val == max(values)
            box(x-145, y, 290, 59, teal if win else light, 8)
            text(x, y+39, f"{val*100:.2f}%", 25, navy if win else ink, 700 if win else 400, "middle")
    for i, row in enumerate(rows):
        text(52, 229+67*i, str(row["rank"])+" dimensions", 22)
    text(50, 433, "Each column highlights its largest fraction. The reference length is the equilibrium separation.", 20, dim)
    text(50, 467, "Seven particles at zero energy and zero angular momentum, in the large cutoff limit.", 20, dim)
    box(50, 504, 1140, 2, light)
    text(50, 564, "One prepared choice leaves traces on both sides", 32, weight=700)
    text(50, 603, "An initially quiet bond can store a signal. A reader needs to know which rule to use.", 21, dim)
    for branch, x, color in [(-1, 50, gold), (1, 715, teal)]:
        label = "Negative" if branch < 0 else "Positive"
        subset = [r for r in data["readers"] if r["branch"] == branch]
        low = min(r["lower"] for r in subset if r["bit"] == branch)
        high = max(r["upper"] for r in subset if r["bit"] != branch)
        box(x, 641, 474, 142, light, 10)
        text(x+22, 677, label+" branch", 23, color, 700)
        for j, s in enumerate((branch, -branch)):
            line = f"Choice {s:+d}       "+(f"at least {int(1e6*low)}" if not j else f"at most {int(1e6*high)+1}")
            text(x+22, 720+35*j, line, 22)
    text(620, 707, "Minimum", 19, dim, 700, "middle")
    text(620, 733, "size", 19, dim, 700, "middle")
    text(50, 828, "Readings are energy above the bond minimum in millionths of the model energy unit.", 20, dim)
    text(50, 860, "Bounds cover both readers, all three ranks and the 201 sampled times on each branch.", 20, dim)
    return "\n".join(svg+["</g></svg>\n"])


if __name__ == "__main__":
    OUT.write_text(render())
