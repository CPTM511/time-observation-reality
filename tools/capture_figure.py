"""Draw the measured energy ranges for the two capture outcomes and two controls."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/capture-signals.svg"


def render():
    data = json.loads((ROOT/"experiments/expansion_signals.json").read_text())
    navy, pale, dim, rule = "#0e2236", "#f2f9ff", "#bdcfdf", "#33546a"
    green, gold, sky = "#57e2bb", "#ffca79", "#90ccff"
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="832" viewBox="0 0 1240 832" role="img" aria-labelledby="title desc">',
             '<title id="title">Can a signal create the matter that records it?</title>',
             '<desc id="desc">Two initially unbound pairs become bound at different energies after fast encounters. Their energy ranges distinguish the two inputs. Shifting the paths or cutting the interaction leaves the pairs unbound.</desc>',
             f'<rect width="1240" height="832" rx="18" fill="{navy}"/>',
             '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def label(x, y, s, size=20, color=pale, bold=400, align="start"):
        parts.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{bold}" text-anchor="{align}">{escape(s)}</text>')

    def line(x, y, u, v, color=rule, width=2, dash="none"):
        parts.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{color}" stroke-width="{width}" stroke-dasharray="{dash}" stroke-linecap="round"/>')

    def dot(x, y, r, color):
        parts.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{color}"/>')

    label(46, 60, "Can a signal create the matter that records it?", 36, bold=700)
    label(48, 103, "One central change sends two particles past distant pairs. Each new bond stores the same bit.", 21, dim)
    line(48, 134, 1192, 134)
    label(48, 183, "Before the encounter", 24, sky, 700)
    label(48, 225, "Each pair has positive internal energy.", 20)
    label(48, 256, "It would separate in isolation.", 20)
    label(643, 183, "After the encounter", 24, green, 700)
    label(643, 225, "Both energies turn negative. The depth of the", 20)
    label(643, 256, "new bond distinguishes the two inputs.", 20)
    line(48, 291, 1192, 291)

    def axis(value):
        return 285+1400*(value+.5)

    label(48, 342, "Internal energy of a pair", 24, bold=700)
    label(axis(0), 342, "Unbinding threshold", 18, sky, 700, "middle")
    for tick in range(-5, 2):
        x = axis(tick/10)
        line(x, 380, x, 628, sky if tick == 0 else rule, 2, "5 6" if tick == 0 else "none")
        label(x, 662, f"{tick/10:.1f}" if tick else "0", 18, dim, align="middle")
    for y, s, color in ((410, 1, green), (478, -1, gold)):
        subset = [r for r in data["packets"] if r["input"] == s]
        a = min(r["min_energy"] for r in subset)
        b = max(r["max_energy"] for r in subset)
        label(48, y+7, f"Choice {s:+d}", 21, color, 700)
        line(axis(a), y, axis(b), y, color, 13)
        label(axis(b)+18, y-11, f"{a:.3f} to {b:.3f}", 18, color, 700)
    for i, (msg, key) in enumerate([("Path displaced", "miss_min"), ("Coupling off", "removed_min")]):
        y = 546+62*i
        value = min(r[key] for r in data["controls"])
        label(48, y+7, msg, 21, sky, 700)
        label(axis(0)-18, y+7, f"minimum  +{value:.4f}", 18, sky, 700, "end")
        dot(axis(value), y, 8, sky)
    line(48, 695, 1192, 695)
    label(48, 740, "Ranges span both receivers, five speeds, three spatial ranks and 21 reading times.", 20, dim)
    label(48, 774, "Controls use one speed. All energies are in model units. The encounters were aimed in advance.", 20, dim)
    label(48, 807, "A prepared capture demonstrates a possible mechanism. Its frequency in nature is unknown.", 20, dim)
    return "\n".join(parts+["</g></svg>\n"])


if __name__ == "__main__":
    OUT.write_text(render())
