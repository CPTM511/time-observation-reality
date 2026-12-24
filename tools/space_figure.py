"""Figure for research note 6. Rates are calculated from the declared comparison weight."""
from html import escape
import json
from math import log10
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/space-records.svg"


def render():
    result = json.loads((ROOT / "experiments/space_records.json").read_text())
    w = result["weight"]
    a = w/(1+w)
    b = (a+0.5)/2
    white, light, green, gold = "#f4fbff", "#c6d9e6", "#61e6c5", "#ffc377"
    doc = ['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="546" viewBox="0 0 1200 546" role="img" aria-labelledby="t d">',
           '<title id="t">Can a fresh challenge reveal how a record was made?</title>',
           '<desc id="d">Four models with 90 percent agreement respond differently to a new bit. Two explanations of an arrow become difficult to distinguish as the number of links grows.</desc>',
           '<rect width="1200" height="546" rx="14" fill="#0e2435"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def label(x, y, value, color=white, size=18, bold=400, anchor="start"):
        doc.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{bold}" fill="{color}">{escape(value)}</text>')

    def line(path, color, width=1, extra=""):
        doc.append(f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{width}" {extra}/>')

    def dot(x, y, col, r=5):
        doc.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{col}"/>')

    label(40, 53, "Can a fresh challenge reveal how a record was made?", size=31, bold=700)
    label(40, 90, "All four records match 90% of the time. With a fresh source, accuracy ranges from 50% to 90%.", light, 19)
    label(40, 149, "Success with a fresh bit", size=22, bold=700)
    label(663, 149, "Two explanations of an arrow", size=22, bold=700)
    line("M619 126v344", "#405e72")
    for q in (0.5, 0.7, 0.9):
        x = 278+670*(q-0.5)
        label(x, 193, f"{q:.0%}", light, 17, anchor="middle")
        line(f"M{x:.1f} 204v213", "#405e72")
    for j, (name, forward, reverse) in enumerate((
            ("Reward both ends", b, b), ("Reward one end", b, 0.5),
            ("Copy to a blank¹", a, 0.5), ("Static record", 0.5, 0.5))):
        y = 227 + 56*j
        label(41, y+6, name, white, 18, 500)
        for rate, dy, color in ((forward, -8, green), (reverse, 8, gold)):
            x = 278+670*(rate-0.5)
            line(f"M244 {y+dy}H{x:.1f}", color, 4)
            dot(x, y+dy, color)
    for x, name, col in ((42, "Toward the inspected end", green), (337, "Away from it", gold)):
        line(f"M{x} 451h20", col, 4)
        label(x+30, 457, name, col, 16, 600)
    label(40, 501, "¹ The blank starts in the correct reset state with probability 90%.", light, 15)
    label(663, 181, "Largest difference in event probabilities", light, 17)

    def xp(n):
        return 738+407*n/96

    def yp(p):
        return 207-17*log10(p)

    for i, text in enumerate(("1", "10⁻³", "10⁻⁶", "10⁻⁹", "10⁻¹²")):
        y = 207+51*i
        label(720, y+6, text, light, 16, anchor="end")
        line(f"M738 {y}h407", "#405e72")
    for n in (0, 24, 48, 72, 96):
        label(xp(n), 437, str(n), light, 16, anchor="middle")
    dots = result["comparison"]
    for field, col in (("upper", gold), ("tv", green)):
        pts = [(xp(d["links"]), yp(float(d[field]))) for d in dots]
        line("M"+" L".join(f"{x:.2f} {y:.2f}" for x, y in pts), col, 3,
             'stroke-dasharray="6 4"' if field == "upper" else "")
        if field == "tv":
            for x, y in pts:
                dot(x, y, col, 4)
    label(942, 462, "Number of links", white, 16, anchor="middle")
    label(664, 497, "Exact sums", green, 16, 600)
    label(793, 497, "Upper bound", gold, 16, 600)
    label(664, 522, "Best end versus a random special end, logarithmic scale", light, 15)
    return "\n".join(doc+["</g></svg>\n"])


if __name__ == "__main__":
    OUT.write_text(render())
