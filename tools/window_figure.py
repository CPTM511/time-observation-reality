"""Draw the equal-lag comparison from the exact fractions in research note 11."""
from fractions import Fraction
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/record-window.svg"


def render():
    rows = json.loads((ROOT / "experiments/record_window.json").read_text())["windows"]
    row = rows[-1]
    sea, blue, sand = "#76e7ca", "#9cc9ff", "#f8ca85"
    white, dim, rule, bg = "#f6faff", "#bfd2e0", "#3d6178", "#0b2032"
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="1220" height="644" viewBox="0 0 1220 644" role="img" aria-labelledby="title desc">',
           '<title id="title">Which source value is on the board?</title>',
           '<desc id="desc">At a fixed lag in a closed clock model, all 100 readers recover the earlier source at 49.01 percent of the clock positions and the later one at another 49.01 percent. More waiting increases coverage and reduces how often the displays are written.</desc>',
           f'<rect width="1220" height="644" rx="16" fill="{bg}"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def text(x, y, s, color=white, size=19, weight=400, anchor="start"):
        svg.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(s)}</text>')

    def rule_at(y):
        svg.append(f'<path d="M43 {y} H1177" stroke="{rule}" stroke-width="1.3"/>')

    def bar(x, y, width, height, c):
        svg.append(f'<rect x="{x}" y="{y}" width="{width:.4f}" height="{height}" fill="{c}"/>')

    text(43, 54, "Which source value can all 100 readers recover?", size=34, weight=700)
    text(43, 94, "Test readings against the source 5,000 steps earlier and later, using the same rule at every clock position.", dim, 19)
    rule_at(120)
    side = Fraction(row["one_side"])
    for x, title, value, col in [(43, "Earlier only", side, sea), (461, "Later only", side, blue),
                                 (875, "Outside the test", 1-2*side, sand)]:
        text(x, 161, title, dim, 20)
        text(x, 213, f"{float(value):.2%}", col, 44, 700)
    width = 1134
    u = float(side)*width
    bar(43, 238, u, 20, sea)
    bar(43+u, 238, u, 20, blue)
    bar(43+2*u, 238, width-2*u, 20, sand)
    text(43, 294, "Shares of all clock positions with 9,900 idle steps and 100 writing steps per turn.", dim, 18)
    rule_at(316)
    text(43, 359, "Waiting increases coverage and slows writing", size=24, weight=650)
    text(43, 399, "Idle steps", dim, 18)
    text(258, 399, "All displays record one side", dim, 18)
    text(1175, 399, "Writes per 10,000 steps", dim, 18, anchor="end")
    for j, entry in enumerate([rows[i] for i in (0, 2, 3, 5)]):
        y = 436+38*j
        s = float(Fraction(entry["one_side"]))
        text(43, y, f'{entry["wait"]:,}', size=19)
        bar(258, y-15, 463, 14, rule)
        bar(258, y-15, 463*s, 14, sea)
        bar(258+463*s, y-15, 463*s, 14, blue)
        text(752, y, f"{2*s:.2%}", size=19)
        text(1174, y, str(int(10000*Fraction(entry["nonoverlap_rate"]))), size=19, anchor="end")
    rule_at(575)
    text(43, 616, "The ordered model reuses two bits. Without the clock, the current displays and source give no clue to the side.", sand, 18)
    return "\n".join(svg+["</g></svg>\n"])


if __name__ == "__main__":
    OUT.write_text(render())
