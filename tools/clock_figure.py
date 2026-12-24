"""Draw the six H.23 comparisons from the stored integer certificates."""
from html import escape
import json
from math import sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/clock-readout.svg"


def cases():
    records = json.loads((ROOT / "experiments/arc_cert.json").read_text())
    for r in records:
        if r["h"] != 2:
            continue
        levels, mass = r["q"] - 1, int(r["denominator"])
        error = 6 * sqrt(levels / mass)
        lo = int(r["floor"]) / mass**3 - error
        hi = int(r["ceil"]) / mass**3 + error
        phase = sqrt(2 * int(r["sum_of_squares"]) / mass**6) / 2 + error
        assert 0 <= lo <= hi <= 1 and hi - lo < 1e-7 and phase <= lo
        yield levels, 50 * (1 + (lo + hi) / 2), 50 * (1 + phase)


def render():
    rows = list(cases())
    assert [v[0] for v in rows] == [12, 30, 60, 126, 250, 508]
    assert 77.452 < rows[-1][1] < 77.453 and rows[-1][2] < 50.069
    white, muted, green, gold = "#f4fafb", "#bdcfdb", "#5fe1c5", "#ffc074"
    svg = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="482" viewBox="0 0 1120 482" role="img" aria-labelledby="title desc">',
        '<title id="title">Three clocks, two ways to read them</title>',
        '<desc id="desc">Equal-prior model identification in six synthetic cases. With 508 levels per clock, optimal joint success is about 77.452 percent. One phase reading per clock gives at most 50.069 percent.</desc>',
        '<rect width="1120" height="482" fill="#0e2435" rx="16"/>',
        '<g font-family="DejaVu Sans,Arial,sans-serif" style="font-variant-numeric:tabular-nums">',
    ]

    def label(x, y, s, c=white, size=21, weight=400, anchor="start"):
        svg.append(f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(s)}</text>')

    def joint(x, y):
        svg.append(f'<circle cx="{x}" cy="{y}" r="8.5" fill="{green}"/>')

    def bound(x, y):
        svg.append(f'<path d="M{x} {y-7}l7 7-7 7-7-7z" fill="{gold}" stroke="#0e2435" stroke-width="1.5"/>')

    def y(value):
        return round(364 - (value - 50) * 8.1, 3)

    label(40, 52, "Three clocks, two ways to read them", white, 31, 700)
    label(40, 86, "Probability of identifying the correct model", muted, 20)
    joint(682, 42)
    label(705, 49, "Optimal joint measurement", green, 20, 600)
    bound(682, 78)
    label(705, 85, "Phase readout, upper bound", gold, 20, 600)
    for tick in (50, 60, 70, 80):
        yy = y(tick)
        label(91, yy + 7, f"{tick}%", muted, 20, anchor="end")
        svg.append(f'<path d="M109 {yy}H1078" stroke="#456171" stroke-width="1.2"/>')
    for i, (level, a, b) in enumerate(rows):
        x = 162 + 132 * i
        svg.append(f'<path d="M{x} {y(a)}V{y(b)}" stroke="#49838b" stroke-width="3"/>')
        joint(x, y(a))
        bound(x, y(b))
        label(x, 402, str(level), white, 21, 600, "middle")
        if i == len(rows) - 1:
            label(x + 25, y(a) + 8, f"≈ {a:.3f}%", green, 26, 700)
            label(x + 25, y(b) - 12, "≤ 50.069%", gold, 26, 700)
    label(494, 446, "Levels per clock in each construction", muted, 20, anchor="middle")
    label(1078, 446, "Equal priors  ·  H.23", muted, 18, anchor="end")
    return "\n".join(svg + ["</g></svg>\n"])


if __name__ == "__main__":
    OUT.write_text(render())
