"""Note 44. Separate the abundance of a record from the ages of its carriers."""
from html import escape
import json
from math import log10, ceil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/shared-renewal.svg"


def render():
    data = json.loads((ROOT/"experiments/shared_renewal.json").read_text())
    examples = [v for v in data["sizes"] if v["n"] in (12,24,36,48,56)]
    demo = examples[3]
    ink, grey, teal, blue, orange = "#102e44", "#415b6e", "#00695d", "#265799", "#92411a"
    pale, soft = "#e3ecf1", "#eff4f7"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="1160" viewBox="0 0 1280 1160" role="img" aria-labelledby="t d">',
           '<title id="t">How old are the objects carrying the record?</title>',
           '<desc id="d">A reversible model has more copies and less frequent renewal as it grows. At 48 units slowing bond changes greatly improves physical survival, yet three uninterrupted records from original objects remain extremely rare.</desc>',
           f'<rect width="1280" height="1160" rx="16" fill="{soft}"/>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def text(x, y, label, size=23, color=grey, bold=False, anchor="start"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{700 if bold else 400}" text-anchor="{anchor}" fill="{color}">{escape(label)}</text>')

    def box(x, y, w, h, c="white", r=14):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="{r}"/>')

    def pct(p):
        return f"{float(p)*100:.2f}%"

    text(44, 61, "How old are the objects carrying the record?", 42, ink, True)
    text(46, 104, "In this model pairs form, receive a common signal and can keep it under a new surface mark.", 24)
    box(32, 138, 1216, 460)
    text(65, 191, "Records grow more common as new beginnings grow rarer", 31, ink, True)
    text(65, 234, "Units", 23, ink, True)
    text(196, 234, "Times with 3 or more records", 23, teal, True)
    text(696, 234, "Mean gap between beginnings", 23, blue, True)
    for i,row in enumerate(examples):
        y = 277+55*i
        text(92,y+8,str(row["n"]),24,ink,True,"middle")
        f = float(row["three"])
        box(195,y-12,305,24,pale,5)
        box(195,y-12,305*f,24,teal,5)
        text(518,y+8,pct(f),23,teal,True)
        mean = float(row["spacing"])
        box(697,y-12,300,24,pale,5)
        box(697,y-12,30*log10(mean),24,blue,5)
        text(1013,y+8,f"{mean:,.0f}",23,blue,True)
    text(65,564,"Right bars use a log scale. One unit of time gives each bond one marking attempt on average.",22)
    box(32,622,1216,504)
    text(65,678,"48 units with exactly the same distribution of snapshots",31,ink,True)
    text(65,724,"Making and breaking bonds",22,ink,True)
    text(585,724,"Ordinary rate",22,ink,True,"middle")
    text(1005,724,"One trillion times slower",22,ink,True,"middle")
    fast,slow = demo["strict"][0],demo["strict"][-1]
    at_most = ceil(1e9*float(demo["uninterrupted_cap"]))/1000
    rows = [("At least 3 records now",pct(demo["three"]),pct(demo["three"]),teal,"#e8f5f1"),
            ("Full matching survives", "Below 1 in a trillion",pct(slow["both"]),blue,"#ebf1fa"),
            ("3 uninterrupted records",f"Below {at_most} per million",f"Below {at_most} per million",orange,"#fcf1eb")]
    assert float(fast["both"]) < 1e-12
    for i,(name,left,right,c,fill) in enumerate(rows):
        y = 776+72*i
        box(52,y-31,1176,62,fill,8)
        text(67,y+8,name,23,ink,True)
        text(585,y+8,left,24,c,True,"middle")
        text(1005,y+8,right,24,c,True,"middle")
    text(65,991,"The middle test requires 5 covered records now and no change of partners through the episode.",22)
    text(65,1030,"It allows a lost signal to be acquired again. The last row bounds the chance that 3 original bonds",22)
    text(65,1063,"each kept the signal from first receipt to the current covered state, even if other bonds changed.",22)
    text(65,1100,"All fractions count ordinary observation times, including episodes that fail the test.",22,grey,True)
    return "\n".join(out+["</g>", "</svg>", ""])


if __name__ == "__main__":
    OUT.write_text(render())
