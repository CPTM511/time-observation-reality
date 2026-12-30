"""Note 38. What two walls can read and how a previous event can be lost."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/fresh-events.svg"


def render():
    data = json.loads((ROOT/"experiments/event_memory.json").read_text())
    rows = [r for r in data["races"] if r["half"] == 128]
    ink, grey, teal, rust, blue = "#102e47", "#405a70", "#006553", "#a04218", "#2c5d9c"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="1130" viewBox="0 0 1280 1130" role="img" aria-labelledby="t d">',
           '<title id="t">Which two events do the colours remember?</title>',
           '<desc id="d">Two walls read the same colours, with the latest behind each wall. In the ring model with a 45 percent reverse step probability, locating the latest write succeeds 99.99 percent of the time. Retaining both correct origins in order succeeds only 18.18 percent of the time.</desc>',
           '<rect width="1280" height="1130" rx="16" fill="#eff4f7"/>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def text(x, y, s, size=22, c=grey, bold=False, anchor="start"):
        out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-weight="{700 if bold else 400}" font-size="{size}" fill="{c}">{escape(s)}</text>')

    def line(x, y, x2, y2, c, w=3):
        out.append(f'<path d="M{x} {y} L{x2} {y2}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>')

    def box(x, y, w, h, c="white", r=12):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')

    text(43, 60, "Which two events do the colours remember?", 38, ink, True)
    text(44, 103, "An equilibrium ring viewed along its circumference. The left and right ends join.", 24)
    box(32, 132, 1216, 391)
    for y, k, title in [(214, 1, "Collision"), (331, 7, "Later")]:
        text(62, y+7, title, 25, ink, True)
        for j in range(16):
            x = 214+62*j
            inside = abs(7-j) <= k//2
            box(x, y-25, 55, 50, teal if inside else blue, 6)
            text(x+27, y+9, "B" if inside else "A", 25, "white", True, "middle")
        for sign in (-1, 1):
            wall = 675.5+sign*31*k
            line(wall, y-32, wall, y+32, ink, 6)
            end = wall+sign*71
            line(wall, y-42, end, y-42, ink, 4)
            for dy in (-7, 7):
                line(end, y-42, end-sign*11, y-42+dy, ink, 4)
    text(63, 411, "Each wall reads B behind it and A ahead.", 26, ink, True)
    text(63, 453, "B is the new colour. A came from the previous collision at the opposite side of the ring.", 23)
    text(63, 491, "The erased colour at this collision could also have been B. Did it change? The ring cannot tell.", 22)
    box(32, 544, 1216, 542)
    text(62, 595, "Repeated visits can erase the previous event", 30, ink, True)
    text(62, 637, "256 sites with two opposite velocities, observed at separations of at least 64 edges", 23)
    text(64, 691, "Reverse steps", 21, grey, True)
    for x, label, color in [(264, "Latest located", teal), (596, "Both values right", blue), (926, "Both origins in order", rust)]:
        text(x, 691, label, 21, color, True)
    for j, (r, label) in enumerate(zip(rows, ("0%", "10%", "25%", "45%", "49%", "50%"))):
        y = 737+j*52
        if j == 3:
            box(50, y-29, 1174, 47, "#fef1dc", 5)
        text(65, y+3, label, 23, ink, j == 3)
        for x, key, color in [(264, "newest", teal), (596, "two_values", blue), (926, "genuine_order", rust)]:
            value = float(r[key])
            box(x, y-15, 173, 15, "#dce6ed", 2)
            box(x, y-15, 173*value, 15, color, 1)
            text(x+290, y+2, f"{100*value:.2f}%", 21, color, j == 3, "end")
    text(62, 1052, "A correct guess can survive the loss of a genuine record. Percentages are rounded.", 22)
    text(43, 1117, "Mathematical model. The two walls are read locally and share extended domains. No observational data.", 20)
    return "\n".join(out+["</g></svg>", ""])


if __name__ == "__main__":
    OUT.write_text(render())
