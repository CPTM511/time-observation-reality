"""Note 40. Content in nearby pairs and time orientation across rows."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/oriented-memory.svg"


def render():
    data = json.loads((ROOT/"experiments/oriented_memory.json").read_text())
    case = data["phases"][2]
    teal, blue, red = "#00695a", "#285897", "#a0411b"
    ink, grey, pale = "#122d48", "#405b71", "#e4ebf1"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="1140" viewBox="0 0 1280 1140" role="img" aria-labelledby="t d">',
           '<title id="t">What can two pieces of matter share?</title>',
           '<desc id="d">Two free carriers preserve one ordered pair of events. The common source test passes for at least 97.09 percent of the 3.58 percent of edges that qualify. A single carrier has a 9.63 percent chance of finding a qualifying neighbour. The directional contrast at long distance rises as the square of the order. No event symbols pass between rows.</desc>',
           '<rect width="1280" height="1140" rx="16" fill="#eef3f7"/>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def text(x, y, content, size=22, color=grey, bold=False, anchor="start"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{anchor}" fill="{color}">{escape(content)}</text>')

    def box(x, y, w, h, color="white", radius=12):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{color}"/>')

    def path(d, color, width=3):
        out.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"/>')

    def circle(x, y, r, color):
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')

    def word(x, y):
        for j, (col, symbol) in enumerate(((teal, "B"), (blue, "A"))):
            box(x+60*j, y-24, 50, 48, col, 6)
            text(x+25+60*j, y+9, symbol, 25, "white", True, "middle")

    text(42, 59, "What can two pieces of matter share?", 40, ink, True)
    text(44, 102, "Two nearby carriers can remember one encounter. Distant pairs can agree on a direction and share no events.", 22)
    box(32, 132, 1216, 448)
    text(64, 181, "Two records of one local encounter", 30, ink, True)
    text(65, 230, "First A, then B", 24, ink, True)
    text(65, 270, "Both read the newest")
    text(65, 301, "symbol first.")
    word(337, 264)
    for s in (-1, 1):
        y = 264+s*42
        path(f"M471 264 H518 L592 {y} H675 m-12 -7 l12 7 -12 7", grey)
        word(697, y)
    text(865, 222, "After the split", 24, ink, True)
    text(865, 261, "Each carrier can replace")
    text(865, 294, "all its storage pieces and")
    text(865, 327, "repair its own damage.")
    path("M65 357 H1214", pale, 2)
    for x, label, value, lines, color in [
            (65, "All horizontal edges", float(data["eligible"]), ("have two free carriers facing", "each other with equal words."), blue),
            (468, "Among those matches", float(case["genuine_min"]), ("or more pass the full test for", "two genuine, repaired records."), teal),
            (867, "One carrier alone", float(data["single"]), ("chance its neighbour qualifies,", "even given all its own pieces."), red)]:
        text(x, 401, label, 23, ink, True)
        text(x, 467, f"{value:.2%}" if color != teal else f"{int(value*10000)/100:.2f}%", 46, color, True)
        for i, line in enumerate(lines):
            text(x, 511+i*30, line, 21)
    box(32, 600, 1216, 481)
    text(64, 652, "A distant sign predicts which side the records favour", 30, ink, True)
    text(65, 696, "Difference in accuracy between the two time directions, weighted by the distant sign, after the same checks", 21)
    for j in range(4):
        y = 980-76*j
        path(f"M143 {y} H687", "#cddae4", 2)
        text(126, y+6, f"{j/4:.2f}", 19, grey, False, "end")
    for j in range(5):
        x = 143+136*j
        text(x, 1014, f"{j/4:g}", 20, grey, False, "middle")
    text(415, 1055, "Strength of ordered motion", 22, ink, True, "middle")
    for ratio, col, y, label in [(1, teal, 757, "One common convention"),
                                 (.5, blue, 805, "Half the coupling"),
                                 (0, red, 853, "Random convention")]:
        path(f"M143 980 Q415 980 687 {980-228*ratio}", col, 5)
        circle(687, 980-228*ratio, 6, col)
        path(f"M760 {y-7} h42", col, 5)
        text(822, y, label, 22, col, True)
    text(757, 920, "The long-distance contrast scales", 22)
    text(757, 952, "with the square of the order.", 22)
    text(757, 1003, "The distant sign reveals zero bits", 22, ink, True)
    text(757, 1035, "about the two fresh symbols.", 22, ink, True)
    text(43, 1120, "Stationary model. Example with 11 pieces per group, 44 across both carriers. Percentages use different samples.", 20)
    return "\n".join(out+["</g></svg>", ""])


if __name__ == "__main__":
    OUT.write_text(render())
