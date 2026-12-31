"""Note 43. Distinguish a reliable individual report from a common opportunity."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/shared-spin.svg"


def render():
    data = json.loads((ROOT/"experiments/shared_spin.json").read_text())
    main = data["monitoring"]["table"]
    rival = data["unrestricted"]["table"]
    ink, grey, teal, blue = "#102e44", "#456074", "#00685e", "#275c9a"
    pale, soft = "#e4ecf2", "#edf3f7"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="1010" viewBox="0 0 1280 1010" role="img" aria-labelledby="t d">',
           '<title id="t">When two pairs of spins keep meeting</title>',
           '<desc id="d">Two pairs read their own total spin after repeated contacts. After 384 earlier readings, over 98 percent of one side’s reports are matched. Only 6.64 percent of all windows give two reports. Starting with independent spins gives nearly the same result.</desc>',
           f'<rect width="1280" height="1010" rx="16" fill="{soft}"/>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def text(x, y, label, size=23, color=grey, bold=False, anchor="start"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{anchor}" fill="{color}">{escape(label)}</text>')

    def box(x, y, w, h, c="white", r=14):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')

    def pct(row, key):
        return f'{100*float(row[key]):.2f}%'

    text(45, 60, "Can I tell when the other pair agrees?", 42, ink, True)
    text(46, 104, "Each side reads just its own pair of spins. Both follow the same schedule. Neither sends its reports.", 24)
    box(32, 136, 1216, 238)
    for x, c, label, fill in ((241, teal, "Pair A", "#e2f3ef"), (1039, blue, "Pair B", "#e7f0fb")):
        box(x-137, 172, 274, 108, fill, 54)
        for i in (0, 1):
            pos = x-68+136*i
            out.append(f'<circle cx="{pos}" cy="226" r="35" fill="{c}"/>')
            text(pos, 236, str((1 if c == teal else 3)+i), 30, "white", True, "middle")
        text(x, 330, label, 28, c, True, "middle")
    text(640, 203, "Spins 2 and 3 interact", 26, ink, True, "middle")
    out.append('<path d="M363 226 H917 M378 214 L363 226 L378 238 M902 214 L917 226 L902 238" fill="none" stroke="#718699" stroke-width="4"/>')
    text(640, 277, "Then each side checks whether", 23, grey, False, "middle")
    text(640, 308, "its total spin is zero. Repeat.", 23, grey, False, "middle")
    box(32, 397, 1216, 462)
    text(64, 452, "100 spins with total spin zero", 31, ink, True)
    text(64, 493, "Report if the current reading is zero and at least 5 in 12 earlier readings were zero.", 23)
    text(66, 552, "Earlier readings", 22, ink, True)
    for x, label, c in ((284, "A’s reports matched by B", teal), (797, "All windows with both reports", blue)):
        text(x, 552, label, 22, c, True)
    for i, row in enumerate([r for r in main if r["L"] not in (12, 96)]):
        y = 594+52*i
        text(160, y+7, str(row["L"]), 23, ink, True, "middle")
        for x, key, color in ((284, "precision", teal), (797, "both", blue)):
            box(x, y-12, 295, 24, pale, 5)
            box(x, y-12, 295*float(row[key]), 24, color, 5)
            text(x+313, y+8, pct(row, key), 23, color, True)
    trial = next(r for r in rival if r["L"] == 384)
    text(48, 914, "Remove the condition on all 100 spins", 27, ink, True)
    text(48, 953, f'With initially independent, fully mixed spins, the 384-reading test gives {pct(trial,"precision")} and {pct(trial,"both")}.', 23)
    text(48, 984, "The percentages pool many preparations. The same four spins keep their total spin throughout a run.", 22)
    return "\n".join(out+["</g>", "</svg>", ""])


if __name__ == "__main__":
    OUT.write_text(render())
