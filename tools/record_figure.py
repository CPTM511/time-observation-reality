"""Analytic four-memory example from research note 4. No input data."""
from math import sin, cos, pi, log2
from pathlib import Path
from html import escape

OUT = Path(__file__).resolve().parents[1] / "figures/record-directions.svg"


def entropy(u):
    p = (1+cos(u))/2
    return -sum(x*log2(x) for x in (p, 1-p) if x)


def render():
    white, muted, blue, gold = "#f5fbff", "#c0d3dd", "#58e1c0", "#ffbd68"
    doc = ['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="490" viewBox="0 0 1120 490" role="img" aria-labelledby="t d">',
           '<title id="t">The same accuracy can hide opposite changes</title>',
           '<desc id="d">Four initially blank memories at phase pi over three have 93.3 percent optimal readout. Three improve and one declines while total correlation grows. Analytic model.</desc>',
           '<rect width="1120" height="490" rx="15" fill="#0e2435"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif">']

    def text(x, y, value, color=white, size=18, weight=400, anchor="start"):
        doc.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{weight}" fill="{color}">{escape(value)}</text>')

    def line(path, color, width=1, extra=""):
        doc.append(f'<path d="{path}" fill="none" stroke="{color}" stroke-width="{width}" {extra}/>')

    text(36, 48, "Four equally accurate memories. One is fading.", size=31, weight=700)
    text(36, 82, "At the marked phase, every memory gives the right answer 93.3% of the time.", muted, 21)
    for j, x in enumerate((95, 643)):
        text(x, 132, ("Best readout probability", "Total correlation in bits")[j], size=21, weight=600)

        def xy(u, y):
            return f"{x+420*2*u/pi:.2f} {366-207*y:.2f}"

        for k, label in enumerate((("50%", "75%", "100%"), ("0", "2", "4"))[j]):
            y = 366-103.5*k
            text(x-12, y+6, label, muted, 17, anchor="end")
            line(f"M{x} {y}h420", "#415c6d")
        for k, label in enumerate(("0", "π/4", "π/3", "π/2")):
            xx = x+(0, 210, 280, 420)[k]
            text(xx, 394, label, white if k == 2 else muted, 18, 600 if k == 2 else 400, "middle")
        line(f"M{x+280} 153v213", muted, 1.5, 'stroke-dasharray="4 5"')
        series = [(lambda u: sin(u), blue), (lambda u: sin(2*u), gold)] if j == 0 else [
            (lambda u: (3*entropy(u)+entropy(2*u))/4, white)]
        for func, color in series:
            line("M"+" L".join(xy(i*pi/360, func(i*pi/360)) for i in range(181)), color, 4)
        y_mark = 366-207*series[0][0](pi/3)
        doc.append(f'<circle cx="{x+280}" cy="{y_mark:.2f}" r="6" stroke="#0e2435" stroke-width="2" fill="{white}"/>')
    line("M68 431h26", blue, 4)
    text(104, 437, "Three improving", blue, 18, 600)
    line("M304 431h26", gold, 4)
    text(340, 437, "One declining", gold, 18, 600)
    text(643, 437, "3.245 bits and rising at π/3", white, 18, 600)
    text(560, 473, "Horizontal axis · phase in radians     /     Reversible model, no experimental points", muted, 16, 400, "middle")
    return "\n".join(doc+["</g></svg>\n"])


if __name__ == "__main__":
    OUT.write_text(render())
