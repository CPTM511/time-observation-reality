"""Render the order challenge and the origin of apparent records in note 23."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/ordered-memory.svg"


def render():
    data = json.loads((ROOT/"experiments/ordered_memory.json").read_text())
    ink, grey, grid = "#102e42", "#465e71", "#d5dfe4"
    teal, blue, orange = "#006b5e", "#285aab", "#b24617"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="1050" viewBox="0 0 1240 1050" role="img" aria-labelledby="head desc">',
           '<title id="head">Does a record reveal its own past?</title>',
           '<desc id="desc">The same two inputs in a different order change the response to a probe. Among 4,196 eligible windows, 655 pass only the past test and 652 only the reverse test.</desc>',
           '<rect width="1240" height="1050" rx="14" fill="#f8fafb"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def text(x, y, s, size=21, color=ink, weight=400, anchor="start"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" font-weight="{weight}" fill="{color}">{escape(s)}</text>')

    def line(x, y, xx, yy, color=grid, width=2):
        out.append(f'<path d="M{x} {y} L{xx} {yy}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>')

    def circle(x, y, r, c):
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" stroke="#fff" stroke-width="2" fill="{c}"/>')

    def glyph(x, y, name):
        color = {"A": blue, "B": teal, "C": orange}[name]
        if name == "A":
            circle(x, y, 24, color)
        if name == "B":
            out.append(f'<rect x="{x-22}" y="{y-22}" width="44" height="44" rx="4" fill="{color}"/>')
        if name == "C":
            out.append(f'<path d="M{x} {y-30} l29 30 -29 30 -29 -30Z" fill="{color}"/>')
        text(x, y+7, name, 20, "#fff", 700, "middle")

    text(52, 65, "Does a record reveal its own past?", 39, ink, 700)
    text(52, 112, "Change the order of two arrivals. Let both carriers leave. Then send the same probe.", 23, grey)
    text(54, 176, "Arrivals", 22, ink, 700)
    text(54, 205, "first to last", 18, grey)
    text(366, 176, "Retained marks", 22, ink, 700)
    text(366, 205, "newest to oldest", 18, grey)
    text(807, 176, "Probe", 22, ink, 700)
    text(973, 176, "Front after probe", 22, ink, 700)
    for idx, (case, arrivals) in enumerate([("bc", "BC"), ("cb", "CB")]):
        assert data["reversal_tests"]["cases"]["gas"][case][1] == 3000
        y = 266+95*idx
        for j, letter in enumerate(arrivals):
            glyph(79+j*92, y, letter)
        for j, letter in enumerate(arrivals[::-1]+"AB"):
            glyph(391+j*82, y, letter)
        for x, length in ((230, 78), (702, 58), (885, 52)):
            line(x, y, x+length, y, grey)
            out.append(f'<path d="M{x+length-10} {y-6} l10 6 -10 6" fill="none" stroke="{grey}" stroke-width="2"/>')
        glyph(838, y, "B")
        text(973, y+7, ["Still active", "Dormant"][idx], 22, [teal, orange][idx], 700)

    text(52, 443, "A and B name the two most recent starting marks. C names the remaining color.", 20, grey)
    text(52, 478, "All 3,000 eligible interiors change their response. Removing exchange destroys the update.", 20, grey)
    line(52, 521, 1188, 521)
    text(52, 583, "How many apparent histories were written here?", 31, ink, 700)
    row = data["whole"][0]["counts"]
    n, p, f, both = [row[key][0] for key in ("ready", "past", "future", "both")]
    text(52, 630, f"Of {n:,} eligible windows, only {p:,} received four marks during the preceding 32 layers", 22, grey)
    text(52, 664, f"without breaking up. Reverse the test and {f:,} pass. Some pass in both directions.", 22, grey)
    vals = [p-both, both, f-both, n-p-f+both]
    colors = [teal, "#7b538e", blue, "#c7d4de"]
    x = 54
    for j, count in enumerate(vals):
        length = count*1130/n
        out.append(f'<rect x="{x}" y="710" width="{length-2}" height="58" rx="3" fill="{colors[j]}"/>')
        x += length
    for j, cat in enumerate(["Past only", "Both ways", "Reverse only", "Neither"]):
        x = 55+282*j
        circle(x+10, 825, 11, colors[j])
        text(x+35, 832, cat, 21, ink, 600)
        text(x+35, 885, f"{vals[j]:,}", 37, ink, 700)
    line(52, 928, 1188, 928)
    text(52, 975, "The lower panel uses 4,096 independent simulated rings with three colors and four slots.", 20, grey)
    text(52, 1010, "It counts local writing, including its reverse. It does not measure a thermodynamic arrow.", 20, grey)
    return "\n".join(out+["</g>", "</svg>", ""])


if __name__ == "__main__":
    OUT.write_text(render(), encoding="utf-8")
