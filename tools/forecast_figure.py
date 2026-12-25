"""Compare conditional forecasts under three invariant laws, using the checked data."""
from fractions import Fraction
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/record-forecasts.svg"


def render():
    data = json.loads((ROOT / "experiments/record_forecasts.json").read_text())
    example = data["display_example"]
    k = example["k"]
    assert k == 16 and data["laws"] == ["stop", "uniform", "continue"]
    white, dim, line = "#f6f9ff", "#bcd2df", "#3e6174"
    gold, mint, blue = "#ffbe79", "#69e4bf", "#abd2ff"
    doc = ['<svg xmlns="http://www.w3.org/2000/svg" width="1220" height="496" viewBox="0 0 1220 496" role="img" aria-labelledby="t d">',
           '<title id="t">One verified past, three different forecasts</title>',
           '<desc id="d">All three laws give the same distribution for the last sixteen entries. Conditional on perfect agreement with their sources, the chance of sixteen more correct entries is zero, one in 65,536 or one. Audit errors sharply reduce the last probability.</desc>',
           '<rect width="1220" height="496" rx="16" fill="#0e2435"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def text(x, y, s, fill=white, size=18, weight=400, anchor="start"):
        doc.append(f'<text x="{x}" y="{y}" fill="{fill}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(s)}</text>')

    def path(d, color=line, width=1):
        doc.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}"/>')

    text(42, 53, "One verified past, three different forecasts", size=34, weight=700)
    text(42, 91, "The same reversible update governs every track. Only the probabilities of whole histories change.", dim, 20)
    path("M42 117H1178")
    text(42, 161, "Current display", dim, 19)
    text(42, 202, "16 correct records", white, 25, 700)
    for j in range(16):
        x, y = 55+35*(j % 8), 237+33*(j//8)
        doc.append(f'<circle cx="{x}" cy="{y}" r="12.5" fill="{mint}"/>')
        path(f"M{x-6} {y}l4 4 8 -9", "#0e2435", 2.5)
    text(42, 321, "Chance under each law", dim, 17)
    text(42, 354, f"1 in {2**k:,}", white, 24, 700)
    path("M332 254H373V211H410M373 254V339H410M373 275H410", "#6590a6", 2)
    text(433, 161, "History law", dim, 19)
    text(870, 161, "Next entry correct", dim, 19, 400, "end")
    text(1170, 161, "All 16 next entries correct", dim, 19, 400, "end")
    for i, (law, color) in enumerate(zip(data["laws"], (gold, blue, mint))):
        y = 219+64*i
        doc.append(f'<circle cx="410" cy="{y-8}" r="5" fill="{color}"/>')
        text(433, y, law.title(), color, 23, 650)
        single = ((k-1)/(2*k), .5, 1)[i]
        whole = Fraction(example["all_next"][i])
        text(870, y, f"{single*100:g}%", white, 23, 500, "end")
        shown = f"1 in {whole.denominator:,}" if 0 < whole < 1 else f"{int(whole)*100}%"
        text(1170, y, shown, color, 24, 700, "end")
        if i < 2:
            path(f"M433 {y+23}H1178")
    path("M42 390H1178")
    noisy = float(Fraction(example["noisy_all"][-1]))
    text(42, 429, "What if each past check is wrong 10% of the time?", white, 20, 650)
    text(42, 463, f"With independent audit errors, Continue gives only {noisy:.2%} for all 16 new entries after a perfect report.", dim, 19)
    return "\n".join(doc+["</g></svg>\n"])


if __name__ == "__main__":
    OUT.write_text(render())
