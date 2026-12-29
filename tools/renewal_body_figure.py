"""Note 34. Contrast downloading an answer again with local retention."""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/renewed-bodies.svg"


def render():
    d = json.loads((ROOT/"experiments/renewed_bodies.json").read_text())
    hold = d["handoff"]
    rates = d["replacement"]
    ink, grey, blue, green, rust = "#102e48", "#415d71", "#285a9e", "#026751", "#a2411d"
    pale = "#e3ebf3"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="1180" viewBox="0 0 1280 1180" role="img" aria-labelledby="tit desc">',
           '<title id="tit">Did the memory stay inside the body?</title>',
           '<desc id="desc">Both members of a pair change. The same word can be imported again or carried through each exchange. Without new imports, the first rule fails. An additional handoff rule preserves records at a cost. The order remains unknown.</desc>',
           '<rect width="1280" height="1180" rx="15" fill="#f3f7fa"/>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def text(x, y, s, size=22, color=grey, strong=False, align="start"):
        out.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" font-weight="{700 if strong else 400}" fill="{color}">{escape(s)}</text>')

    def rect(x, y, w, h, color="white", r=12):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}"/>')

    def line(x, y, xx, yy, color=grey, width=3):
        out.append(f'<line x1="{x}" y1="{y}" x2="{xx}" y2="{yy}" stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>')

    text(48, 65, "Did the memory stay inside the body?", 43, ink, True)
    text(48, 108, "Each exchange replaces one member. After two exchanges every original member can be gone.", 24)
    rect(36, 139, 1208, 277)
    for i, pair in enumerate(["AB", "BC", "CD"]):
        x = 241+i*398
        line(x-63, 228, x+63, 228, ink, 6)
        for j, letter in enumerate(pair):
            z = x+(2*j-1)*67
            color = ink if letter in "AB" else green
            out.append(f'<circle cx="{z}" cy="228" r="32" fill="{color}"/>')
            text(z, 238, letter, 29, "white", True, "middle")
        if i < 2:
            line(x+121, 228, x+275, 228)
            line(x+260, 219, x+275, 228)
            line(x+260, 237, x+275, 228)
            text(x+198, 202, "keep "+pair[1], 20, grey, False, "middle")
        text(x, 311, "01011001", 32, blue, True, "middle")
    text(640, 372, "The same word could be copied from elsewhere each time or passed through the member who stays.", 23, grey, False, "middle")

    rect(36, 437, 1208, 324)
    text(70, 486, "Three bodies, eight answers and two very different lifetimes", 30, ink, True)
    text(70, 529, "In both cases the three readings agree about "+f'{float(d["examples"][0]["agree"])*100:.2f}% of the time.', 23)
    text(70, 568, "How often did the eight common events occur during all three lives, with turnover afterwards?", 23)
    for j, (name, score, color) in enumerate([("Ordinary lifetime", "Less than 1 in 39 billion", rust),
                                            ("Very long lifetime", f'Above {int(float(rates["slow_floor"])*10000)/100:.2f}%', green)]):
        x = 72+591*j
        rect(x, 597, 542, 99, "#fff1e9" if not j else "#e1f3ed")
        text(x+21, 630, name, 22, color, True)
        text(x+21, 673, score, 32, color, True)
    text(70, 735, "Finite bounds with 1,000,000,001 units. The long-lived bodies average over a quadrillion exchanges.", 22)

    rect(36, 781, 1208, 364)
    text(70, 831, "Forbid any new imports during the final turnover", 31, ink, True)
    text(70, 874, "Keep the long lifetime scaling. Optimize the probability of a handoff and the length of the final interval.", 22)
    lower, upper = float(hold["feasible"]), float(hold["global_cap"])
    for j, (label, score, value, color) in enumerate([("Only imports", "0%", 0, rust),
                                                   ("Local handoff allowed", f"{100*lower:.2f}–{100*upper:.2f}%", lower, green)]):
        y = 926+58*j
        text(70, y+8, label, 23, ink, True)
        rect(382, y-15, 565, 30, pale, 5)
        if value:
            rect(382, y-15, round(value*565, 2), 30, color, 5)
        else:
            line(382, y-14, 382, y+14, rust, 4)
        text(1199, y+8, score, 26, color, True, "end")
    text(70, 1046, "The range encloses the best limiting probability in this model. The handoff itself is assumed perfect.", 22)
    line(70, 1072, 1208, 1072, pale, 2)
    text(70, 1116, "Even a perfect copy leaves all 40,320 possible orders of the eight events equally likely.", 24, ink, True)
    out.append("</g></svg>")
    return "\n".join(out)+"\n"


if __name__ == "__main__":
    OUT.write_text(render())
