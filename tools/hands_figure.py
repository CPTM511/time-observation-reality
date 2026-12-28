"""Generate the stationary clock comparison in research note 31."""
from html import escape
import json
from math import log10
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/internal-clocks.svg"


def render():
    data = json.loads((ROOT / "experiments/internal_clocks.json").read_text())
    ordered = {r["N"]: r for r in data["equilibria"] if r["beta"] == "1.5"}
    main = ordered[400]
    vote = float(main["both_majorities"])
    cap = float(main["fresh_joint_limit"])
    ink, grey, grid = "#112e47", "#425d71", "#dce6eb"
    sea, rust, blue = "#006c60", "#a13d17", "#27569e"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="1030" viewBox="0 0 1280 1030" role="img" aria-labelledby="tit des">',
           '<title id="tit">Why a common direction can look like memory</title>',
           '<desc id="des">Two groups identify the previous and next extreme with equal accuracy. Two whole halves still have less than a 66.89 percent chance of both reading a new fair bit beyond the shared sign. Increasing the number of hands from 40 to 800 makes a switch enormously rarer.</desc>',
           '<rect width="1280" height="1030" fill="#f4f8fa" rx="18"/>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def label(x, y, s, size=22, color=grey, bold=False, anchor="start"):
        out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{color}">{escape(s)}</text>')

    def box(x, y, w, h, color, r=6):
        out.append(f'<rect x="{x}" y="{y}" width="{w:.2f}" height="{h}" rx="{r}" fill="{color}"/>')

    def line(x, y, x2, y2, color, width=2):
        out.append(f'<line x1="{x}" y1="{y:.2f}" x2="{x2}" y2="{y2:.2f}" stroke="{color}" stroke-width="{width}"/>')

    label(43, 62, "Why a common direction can look like memory", 42, ink, True)
    label(45, 104, "400 hands in thermal equilibrium. Both directions have equal weight. Alignment strength 1.5.", 24)
    box(40, 135, 1200, 427, "white", 15)
    label(70, 186, "How often can both readers answer correctly?", 31, ink, True)
    for i, (question, access, value, color, result) in enumerate([
        ("Last extreme visited", "15 hands per reader", vote, sea, f"{100*vote:.4f}%"),
        ("Next extreme reached", "15 hands per reader", vote, sea, f"{100*vote:.4f}%"),
        ("A fair bit beyond the sign", "200 hands each + common sign", cap, rust, f"≤ {100*cap:.2f}%"),
        ("Which half turned last?", "Even with all 400 hands", .5, blue, "50%")]):
        y = 239 + 76*i
        label(70, y, question, 24, ink, True)
        label(70, y+27, access, 20)
        box(466, y-13, 550, 25, "#edf2f5")
        box(466, y-13, 550*value, 25, color)
        if i == 2:
            x = 466+550*value
            line(x, y-19, x, y+18, color, 4)
        label(1204, y+9, result, 26, color, True, "end")
    line(70, 511, 1205, 511, grid, 1)
    label(70, 542, "The first two questions use a majority vote. The third shows an upper bound for any pair of rules.", 21)
    box(40, 587, 1200, 362, "white", 15)
    label(70, 638, "More hands make the shared label change more slowly", 30, ink, True)
    label(70, 676, "Mean interval between switches in sweeps, shown on a logarithmic scale.", 22)
    for i in (0, 10, 20, 30, 40):
        y = 885-4*i
        line(173, y, 1194, y, grid)
        label(154, y+6, "1" if i == 0 else "10"+str(i).translate(str.maketrans("01234", "⁰¹²³⁴")), 18, grey, False, "end")
    prev = None
    for n, row in ordered.items():
        x = 175+1.22*n
        s = float(row["mean_switch_sweeps"])
        y = 885-4*log10(s)
        if prev:
            line(*prev, x, y, sea, 4)
        out.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="7" fill="{sea}"/>')
        label(round(x), 918, str(n), 19, ink, True, "middle")
        prev = x, y
    label(898, 918, "Number of hands", 19)
    label(1195, 707, "≈ 1.21 × 10⁴¹", 22, sea, True, "end")
    label(46, 996, "One sweep is one refresh per hand on average. These are calculations for a model, with no physical time scale.", 21)
    out += ["</g>", "</svg>"]
    return "\n".join(out)+"\n"


if __name__ == "__main__":
    OUT.write_text(render())
