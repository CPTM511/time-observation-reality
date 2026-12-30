"""Note 39. Compare contact mechanisms and two ways to choose the inspection."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/after-separation.svg"


def render():
    data = json.loads((ROOT/"experiments/after_separation.json").read_text())
    row, = [r for r in data["trials"] if (r["n"], r["space"]) == (512, 2)]
    ink, grey, teal, rust, blue = "#132f45", "#435b70", "#00665a", "#a4411f", "#255698"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="1090" viewBox="0 0 1280 1090" role="img" aria-labelledby="t d">',
           '<title id="t">Who knows when to read the record?</title>',
           '<desc id="d">In the model the dial turns during contact, diffuses or stays locked. The motion changes whether the answer is new but leaves all statistics of one detached trip unchanged. Both readers succeed in 80.96 percent of eligible inspections, 16.78 percent of all splits. At a random detached time one guess with full information is at most 50.431 percent accurate.</desc>',
           '<rect width="1280" height="1090" rx="16" fill="#eef3f7"/>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def text(x, y, s, size=23, c=grey, bold=False, anchor="start"):
        out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-weight="{700 if bold else 400}" font-size="{size}" fill="{c}">{escape(s)}</text>')

    def box(x, y, w, h, c="white", r=12):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')

    def dial(x, y, r, angle):
        out.extend([f'<circle cx="{x}" cy="{y}" r="{r}" fill="#ead9cf" stroke="{ink}" stroke-width="2"/>',
                    f'<path d="M{x-r} {y} a{r} {r} 0 0 1 {r*2} 0Z" fill="#8fd0bd" stroke="{ink}" stroke-width="2"/>',
                    f'<path d="M{x} {y} v{-r+8}" stroke="{ink}" stroke-width="5" stroke-linecap="round" transform="rotate({angle} {x} {y})"/>',
                    f'<circle cx="{x}" cy="{y}" r="4.5" fill="{ink}"/>'])

    text(42, 58, "Who knows when to read the record?", 39, ink, True)
    text(43, 100, "Two spatial dimensions, 512 dial positions. The question is which half the pointer occupied at the split.", 23)
    box(32, 129, 1216, 218)
    text(63, 177, "Contact", 25, ink, True)
    text(63, 218, "One shared dial")
    text(63, 255, "The split gives each")
    text(63, 288, "carrier its own copy.")
    dial(399, 239, 58, 31)
    for sign in (-1, 1):
        y = 239+sign*48
        out.append(f'<path d="M481 239 H537 L627 {y} H737 l-12 -7 m0 14 l12 -7" fill="none" stroke="{grey}" stroke-width="3.5"/>')
        dial(796, y, 40, 31+sign*27)
    text(905, 177, "After separation", 25, ink, True)
    text(905, 219, "The two pointers wander.")
    text(905, 255, "In this example both stay")
    text(905, 290, "in the upper half.")
    box(32, 367, 1216, 323)
    text(62, 418, "Was the answer already there?", 30, ink, True)
    text(63, 457, "Replay only the motion during contact, keeping its initial state and duration. How often does the answer change?", 21)
    for j, (label, share, color) in enumerate([
            ("Directed motion", float(row["change_live"]), teal),
            ("Diffusion", float(row["change_passive"]), blue),
            ("Locked dial", 0, rust)]):
        y = 503+49*j
        text(65, y+4, label, 23, ink, True)
        box(310, y-16, 705, 20, "#e2eaf1", 3)
        if share:
            box(310, y-16, 705*2*share, 20, color, 3)
        text(1194, y+4, f"{share:.2%}", 24, color, True, "end")
    text(63, 657, "The scale ends at 50%, the limit for two independent draws. All three rules give the same detached trip statistics.", 20)
    box(32, 710, 1216, 323)
    text(62, 761, "How much can a reader recover?", 30, ink, True)
    for x, key, label, lines, color in [
        (62, "conditional_both", "Eligible inspections", ("Both read the split correctly", "given no reunion and a gap", "of at least 32 along one axis."), teal),
        (470, "fraction_all", "All splits", ("The trip meets both tests", "and both carriers read", "the split correctly."), blue),
        (864, "ordinary_upper", "Random detached time", ("Upper bound for one guess", "using the entire current state.", "A fair guess scores 50%."), rust)]:
        text(x, 813, label, 23, ink, True)
        val = float(row[key])
        text(x, 876, f"{val:.3%}" if key == "ordinary_upper" else f"{val:.2%}", 47, color, True)
        for j, s in enumerate(lines):
            text(x, 920+j*34, s, 22)
    text(43, 1072, "Model probabilities, rounded. The first two samples use a delay measured from the split. The third has no such cue.", 20)
    return "\n".join(out+["</g></svg>", ""])


if __name__ == "__main__":
    OUT.write_text(render())
