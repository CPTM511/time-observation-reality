"""Model bounds and example periods for note 7, using the saved checks."""
from html import escape
import json
from math import log10
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/recurrent-records.svg"


def render():
    data = json.loads((ROOT / "experiments/recurrent_records.json").read_text())
    white, dim, mint, gold, lilac = "#f3faff", "#bed3df", "#65e4bf", "#ffc173", "#cbb1fe"
    doc = ['<svg xmlns="http://www.w3.org/2000/svg" width="1220" height="547" viewBox="0 0 1220 547" role="img" aria-labelledby="t d">',
           '<title id="t">A responsive system can repeat itself every four steps</title>',
           '<desc id="d">Bounds at 1,000 cells. In 1,001 frames the response probability is at most 0.366 percent with agreement alone, and at least 99.701 percent with double reward for response. Examples have periods 2 and 4. At equal weights an optimal example has period 12.</desc>',
           '<rect width="1220" height="547" rx="16" fill="#0e2435"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def text(x, y, value, color=white, size=18, weight=400, anchor="start"):
        doc.append(f'<text x="{x:.2f}" y="{y:.2f}" text-anchor="{anchor}" fill="{color}" font-size="{size}" font-weight="{weight}">{escape(value)}</text>')

    def line(path, color="#426174", width=1, extra=""):
        doc.append(f'<path d="{path}" stroke="{color}" stroke-width="{width}" fill="none" {extra}/>')

    text(42, 51, "A responsive system can repeat itself every four steps", size=32, weight=700)
    text(42, 89, "One reversible rule, six reusable bits per cell. The reward changes which histories are likely.", dim, 20)
    line("M592 124v375")
    text(42, 149, "Chance of responding to a changed input", size=21, weight=700)
    text(42, 179, "Ensemble bounds for 1,000 cells", dim, 17)

    def xy(t, y):
        return 99+424*(log10(t-1)-1)/3, 400-193*y

    for r in (0, 0.25, 0.5, 0.75, 1):
        x, y = xy(11, r)
        text(x-13, y+6, f"{r:.0%}", dim, 16, 400, "end")
        line(f"M{x} {y}h424")
    point = data["bounds"][2]
    for row in data["bounds"]:
        x, y = xy(row["frames"], 0)
        text(x, 426, f'{row["frames"]-1:,}', dim, 17, 400, "middle")
        if row["frames"] == point["frames"]:
            line(f"M{x:.2f} 203v197", dim, 1, 'stroke-dasharray="4 4"')
    for on, (field, color) in enumerate((("quiet_response_upper", gold), ("active_response_lower", mint))):
        pts = []
        for i in range(121):
            t = round(10**(1+3*i/120))+1
            if on:
                b = 1-point["active_cost"]/(3000*t)
            else:
                b = (4*(t//2)+point["quiet_cost"])/(3000*t)
            x, y = xy(t, b)
            pts.append(f"{x:.2f} {y:.2f}")
        line("M"+" L".join(pts), color, 3)
        xx, yy = xy(1001, point[field])
        doc.append(f'<circle cx="{xx:.2f}" cy="{yy:.2f}" r="5" fill="{color}"/>')
        text(xx-14, yy+(28 if on else -12), "At least 99.701%" if on else "At most 0.366%", color, 17, 700, "end")
    text(311, 456, "Number of steps, logarithmic scale", dim, 16, 400, "middle")
    for xx, label, col in ((47, "Agreement only", gold), (283, "Double response reward", mint)):
        line(f"M{xx} 494h24", col, 4)
        text(xx+32, 500, label, col, 16, 600)

    text(631, 149, "Three histories with optimal scores", size=21, weight=700)
    text(631, 179, "Within a row, the same letter means the same full state.", dim, 17)
    ex = data["examples"]
    family = ex["families"][0]
    series = [(family["aligned"], "Agreement only", gold),
              (family["responsive"], "Double response reward", mint),
              (ex["tie"], "Equal weights", lilac)]
    for row, (example, name, col) in enumerate(series):
        y = 220+94*row
        p = example["period"]
        text(632, y, name, col, 18, 700)
        text(1174, y, f"Period {p}", white, 17, 500, "end")
        for t in range(13):
            x = 632+42*t
            idx = t % p
            doc.append(f'<rect x="{x}" y="{y+12}" width="37" height="38" rx="6" fill="{col}" fill-opacity="{1 if not idx else 0.14}"/>')
            text(x+18.5, y+38, chr(65+idx), white if idx else "#0e2435", 18, 650, "middle")
    text(632, 500, "Four-cell examples over 12 steps. No observations or fits.", dim, 16)
    return "\n".join(doc+["</g></svg>\n"])


if __name__ == "__main__":
    OUT.write_text(render())
