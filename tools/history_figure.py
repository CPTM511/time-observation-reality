"""Two consequences of the finite history measure in note 5."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/history-arrows.svg"


def render():
    data = json.loads((ROOT / "experiments/neutral_histories.json").read_text())
    curves = data["figure"]
    white, muted, green, gold = "#f5fbff", "#bed4e0", "#5be4c2", "#ffbe70"
    doc = ['<svg xmlns="http://www.w3.org/2000/svg" width="1160" height="554" viewBox="0 0 1160 554" role="img" aria-labelledby="t d">',
           '<title id="t">A stable direction can coexist with an uncertain past</title>',
           '<desc id="d">On a balanced ring, a 32-step run rises to 93.88 percent with 12 independent cues. Repeating one cue gives 2.69 per million. Within a run, the oldest bit is correct 86.25 percent of the time but the whole past is correct only 8.13 percent of the time.</desc>',
           '<rect width="1160" height="554" rx="16" fill="#0e2435"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def label(x, y, value, color=white, size=18, bold=400, anchor="start"):
        doc.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{bold}" fill="{color}">{escape(value)}</text>')

    def line(path, color, width=1, extra=""):
        doc.append(f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{width}" {extra}/>')

    label(42, 51, "A stable direction can coexist with an uncertain past", size=32, bold=700)
    label(42, 88, "Exact model   /   1,024 sites, equal numbers facing each way, 99.5% accuracy per memory transfer", muted, 20)
    series = ((curves["run_balanced_by_bits_1_to_16"], curves["repeat_balanced_by_bits_1_to_16"]),
              tuple(zip(*curves["coherent_by_depth_1_to_64"])))
    for j, x in enumerate((96, 658)):
        label(x, 142, ("One direction over 32 steps", "Recall within a stable run")[j], size=23, bold=700)
        ticks, marker = (([1, 4, 8, 12, 16], 12), ([1, 16, 32, 48, 64], 32))[j]
        n = ticks[-1]

        def xp(i):
            return x+436*(i-1)/(n-1)

        for val in (0, 25, 50, 75, 100):
            y = 391-2.14*val
            label(x-13, y+5.5, f"{val}%", muted, 16, anchor="end")
            line(f"M{x} {y:.2f}h436", "#415c6d")
        for i in ticks:
            label(xp(i), 420, str(i), white if i == marker else muted, 18, 700 if i == marker else 400, "middle")
        label(x+218, 450, ("Number of cues per link", "Steps into the past")[j], size=18, anchor="middle")
        line(f"M{xp(marker):.2f} 169v222", muted, 1.5, 'stroke-dasharray="4 5"')
        for g, (curve, col) in enumerate(zip(series[j], (green, gold))):
            line("M"+" L".join(f"{xp(i):.2f} {391-214*float(v):.2f}" for i, v in enumerate(curve, 1)), col, 4)
            xx, yy = xp(marker), 391-214*float(curve[marker-1])
            doc.append(f'<circle cx="{xx:.2f}" cy="{yy:.2f}" r="6" stroke="#0e2435" stroke-width="2" fill="{col}"/>')
            caption = (("93.88%", "2.69 per million"), ("86.25%", "8.13%"))[j][g]
            label(xx+13 if j else xx-12, yy+32 if not g else yy-14, caption, col, 18, 700, "start" if j else "end")
            offset = x-20+g*(236 if j == 0 else 209)
            line(f"M{offset} 487h23", col, 4)
            label(offset+32, 493, (("Independent bits", "One bit repeated"), ("Oldest bit", "Entire sequence"))[j][g], col, 18, 600)
    label(580, 532, "Left · random position in a balanced history      /      Right · independent events, known orientation", muted, 17, anchor="middle")
    return "\n".join(doc+["</g></svg>\n"])


if __name__ == "__main__":
    OUT.write_text(render())
