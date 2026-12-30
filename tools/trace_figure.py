"""Note 37. Render the hidden membership and the three different tests."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/living-traces.svg"


def render():
    data = json.loads((ROOT/"experiments/living_traces.json").read_text())
    r = next(v for v in data["trees"] if v["b"] == 16 and v["n"] == 128 and v["turnover"] == "1")
    theta = float(r["theta"])
    share = float(r["old_and_detached"])/(theta*(1-theta))
    ink, grey, teal, sky, amber = "#112e47", "#405c73", "#006855", "#356697", "#9e4016"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="1110" viewBox="0 0 1280 1110" role="img" aria-labelledby="title desc">',
           '<title id="title">A genuine copy can hide in an uninformative population</title>',
           '<desc id="desc">Two pairs have the same sign after the links change. Only one was connected earlier. Attached and unrelated agreements add up to exactly one half among detached pairs. A local memory improves reading but leaves individual ancestry hard to identify.</desc>',
           '<rect width="1280" height="1110" rx="14" fill="#eef4f7"/>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def text(x, y, s, size=23, color=grey, weight=400, anchor="start"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{escape(s)}</text>')

    def box(x, y, w, h, fill="white", radius=14):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}"/>')

    def line(x, y, u, v, color, w=4, gap=False):
        style = ' stroke-dasharray="7 11"' if gap else ''
        out.append(f'<path d="M{x} {y} L{u} {v}" stroke="{color}" stroke-width="{w}"{style}/>')

    def node(x, y, color):
        out.append(f'<circle cx="{x}" cy="{y}" r="22" fill="{color}"/>')
        text(x, y+9, "+", 29, "white", 700, "middle")

    text(44, 56, "A genuine copy can hide in a crowd of lookalikes", 37, ink, 700)
    text(44, 98, "A link can break after a shared event. Which of the separated pairs was part of it?", 25)
    for i, x in enumerate((32, 652)):
        box(x, 130, 596, 285)
        text(x+28, 176, ("At the event", "After bonds change")[i], 26, ink, 700)
        for j, y in enumerate((236, 321)):
            c = teal if i == 0 and j == 0 else sky
            line(x+82, 278, x+222, y, c if c == teal else "#a7b6c3", 7 if c == teal else 4, c != teal)
            line(x+222, y, x+325, y, c, 7)
            node(x+222, y, c)
            node(x+325, y, c)
            label = ("Shared event", "Coincidence")[j] if i == 0 else "Same reading"
            text(x+370, y+8, label, 22, c, 700)
        node(x+82, 278, (teal, sky)[i])
        text(x+28, 385, ("Only the top pair would follow a changed input.",
                        "Each pair is now a separate component.")[i], 20)
    box(32, 438, 1216, 289)
    text(62, 487, "What a detached pair says about its immediate neighbour", 28, ink, 700)
    text(62, 531, "Among all detached pairs, the two ways of agreeing add up to exactly half.", 23)
    for start, stop, c, name in [(0, share, teal, "Linked earlier"), (share, .5, sky, "Other"), (.5, 1, amber, "Opposite sign")]:
        x, w = 63+1154*start, 1154*(stop-start)
        box(x, 560, w, 68, c, 0)
        text(x+w/2, 602, f"{name}  {100*(stop-start):.2f}%", 18 if w < 190 else 23, "white", 700, "middle")
    for x, label in [(351, "Same sign    50%"), (929, "Opposite sign    50%")]:
        text(x, 675, label, 25, ink, 700, "middle")
    text(63, 709, "Even the complete collection of detached pairs leaves the event’s sign at even odds.", 20)
    box(32, 750, 1216, 323)
    text(62, 798, "Two separate readers, each with an entire branching region", 28, ink, 700)
    text(62, 840, "16 branches per step    /    128 levels plus tips    /    bond probability 0.75    /    full refresh", 22)
    rows = [(teal, f'{float(r["both_have_copy"])*100:.8f}%', "Both regions contain at least one genuine pair."),
            (sky, f'≥ {100*float(r["memory"]["exact"]["both_lower"]):.2f}%', "Both read correctly with an extra bit for each pair’s last two links."),
            (amber, "< 1 in 300 million", "Chance to pick a genuine pair, even given those bits and all signs.")]
    for j, (color, num, label) in enumerate(rows):
        y = 894+j*60
        line(62, y-32, 1217, y-32, "#dce5ed", 2)
        text(62, y+7, num, 25, color, 700)
        text(362, y+7, label, 22, ink)
    text(44, 1100, "Conditional model at a chosen centre. The collective update has unlimited reach. No measured probabilities.", 19)
    return "\n".join(out+["</g></svg>", ""])


if __name__ == "__main__":
    OUT.write_text(render())
