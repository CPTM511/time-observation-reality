"""Note 33. Event order, separated bodies and decisions made from local clues."""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/contact-history.svg"


def render():
    d = json.loads((ROOT/"experiments/contact_history.json").read_text())
    rows = [r for r in d["objects"]["cases"] if r["k"] == 2]
    flags = d["flags"]
    ink, muted, sea, rust, blue = "#102e48", "#405d71", "#006856", "#a2411d", "#2758a0"
    pale, light = "#e2ebf4", "#f3f7fa"
    o = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="1120" viewBox="0 0 1280 1120" role="img" aria-labelledby="tit desc">',
         '<title id="tit">What can one event reach?</title>',
         '<desc id="desc">The same three links can permit or exclude a common source. For random groups of separate two-site trees the limiting ceiling falls with each recipient. In a second test two local guesses can both be right less often than a constant answer.</desc>',
         '<rect width="1280" height="1120" fill="#f3f7fa" rx="16"/>',
         '<g font-family="Arial, Helvetica, sans-serif">']

    def text(x, y, s, size=22, color=muted, bold=False, align="start"):
        o.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{color}" text-anchor="{align}">{escape(s)}</text>')

    def rect(x, y, w, h, color="white", r=12):
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{color}"/>')

    def line(x, y, x2, y2, color, w):
        o.append(f'<line x1="{x}" y1="{y}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="{w}" stroke-linecap="round"/>')

    def circle(x, y, r, color):
        o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')

    text(48, 62, "What can one event reach?", 44, ink, True)
    text(48, 103, "The same connections can have different histories. Numbers show the order of contact, earliest first.", 24)
    for i, (ranks, title, label, color) in enumerate([
            ([2, 1, 3], "One event reaches both ends", "The middle link opens first.", sea),
            ([1, 3, 2], "No event reaches both ends", "The middle link opens too late.", rust)]):
        x = 36+612*i
        rect(x, 132, 596, 213)
        text(x+298, 179, title, 29, color, True, "middle")
        y = 240
        for j, rank in enumerate(ranks):
            z = x+73+j*150
            line(z, y, z+150, y, ink, 5)
            circle(z+75, y, 24, color if j == 1 else muted)
            text(z+75, y+9, str(rank), 26, "white", True, "middle")
        for j in range(4):
            circle(x+73+j*150, y, 13, ink)
        text(x+298, 309, label, 24, muted, False, "middle")

    rect(36, 363, 1208, 326)
    text(70, 414, "Separate bodies have a limited time to share an event", 32, ink, True)
    text(70, 455, "Choose isolated two-site bodies at random. Allow a signal to use even contacts that have vanished.", 23)
    for i, row in enumerate(rows):
        x = 243+i*397
        r = row["r"]
        for j in range(r):
            z = x+(j-(r-1)/2)*72
            line(z-16, 509, z+16, 509, ink, 5)
            for side in (-1, 1):
                circle(z+side*16, 509, 10, ink)
        text(x, 558, f"{r} recipients", 24, muted, True, "middle")
        text(x, 613, f'{100*float(row["frontier"]):.3f}%', 44, blue, True, "middle")
    text(640, 660, "Highest limiting fraction with a common opportunity while the number of bodies grows without bound.", 22, muted, False, "middle")

    rect(36, 707, 1208, 375)
    text(70, 757, "Can two sites recognize a shared route?", 32, ink, True)
    text(70, 798, "In a separate test, each site sees whether it has a short-lived link. Each answer is equally likely.", 23)
    for i, (label, key, color) in enumerate([("One site guesses", "single", blue),
                                           ("Pool both clues", "pooled_or", sea),
                                           ("Both guess correctly", "both", rust)]):
        y = 849+i*61
        text(70, y+8, label, 24, ink, True)
        value = float(flags[key])
        rect(375, y-15, 700, 30, pale, 4)
        rect(375, y-15, round(value*700, 3), 30, color, 4)
        text(1198, y+8, f"{100*value:.2f}%", 25, color, True, "end")
    line(725, 823, 725, 1000, ink, 3)
    text(725, 1039, "50% if both always give the same constant answer", 22, muted, False, "middle")
    o.append("</g></svg>")
    return "\n".join(o)+"\n"


if __name__ == "__main__":
    OUT.write_text(render())
