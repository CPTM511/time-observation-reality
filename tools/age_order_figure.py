"""Figure for note 47. Use the saved bounds, including all failed starts."""
from html import escape
import json
from math import log10
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/age-order.svg"


def render():
    data = json.loads((ROOT/"experiments/age_order.json").read_text())
    ink, muted, teal, rust = "#102f46", "#395672", "#00695d", "#9a421f"
    grey = "#d2dfe7"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="950" viewBox="0 0 1280 950" role="img" aria-labelledby="t d">',
           '<title id="t">What can three pairs learn from two collisions?</title>',
           '<desc id="d">With two unknown starting offsets a pair cannot recover the incoming bits. Starting at a particular phase clears the offsets. More positions let three pairs compare order more accurately in these histories, while the histories grow rarer.</desc>',
           '<rect width="1280" height="950" fill="white"/>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def txt(x,y,s,size=23,col=muted,bold=False,anchor="start"):
        out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{col}">{escape(s)}</text>')

    def line(x,y,a,b,c=grey,w=2):
        out.append(f'<line x1="{x}" y1="{y}" x2="{a}" y2="{b}" stroke="{c}" stroke-width="{w}"/>')

    txt(52,62,"Can three pairs recover the same two events?",42,ink,True)
    txt(54,109,"Each collision mixes three incoming bits. Its parity is 1 if an odd number of them are 1.",26)
    for i,(label,offsets,outputs,cap,col) in enumerate([
            ("Unknown starting positions",[0,1,1],[1,0,0],"A position can hide the signal.",rust),
            ("All three start at the reference",[0,0,0],[1,1,1],"Each pair can read the signal.",teal)]):
        x = 52+606*i
        out.append(f'<rect x="{x}" y="143" width="570" height="253" rx="10" fill="{col}" fill-opacity=".06"/>')
        txt(x+24,184,label,28,col,True)
        for j,(name,values) in enumerate([("Incoming parity",[1]*3),("Position offset",offsets),("Outgoing bit",outputs)]):
            y = 216+48*j
            txt(x+26,y+9,name,22,ink,j==2)
            for k,v in enumerate(values):
                a = x+275+107*k
                out.append(f'<circle cx="{a}" cy="{y}" r="19" fill="{col if j==2 else "white"}" stroke="{col}" stroke-width="2"/>')
                txt(a,y+8,str(v),22,"white" if j==2 else col,True,"middle")
        txt(x+25,374,cap,24,col,True)
    txt(52,455,"More positions sharpen the clock. They also make the start rarer.",32,ink,True)
    txt(52,494,"One collision on each channel, with all six offsets initially zero. Each step right quadruples the dial size.",23)
    rows=data["trials"]
    for side,title,unit,col in [(0,"All three report both bits and order","Lower bound given this start",teal),
                                (1,"Chance of finding this history","Fraction of all snapshots, log scale",rust)]:
        x = 52+side*606
        txt(x,553,title,27,col,True)
        txt(x,589,unit,22)
        for i,tick in enumerate(([100,80,60,40,20] if side==0 else [-12,-16,-20,-24,-28])):
            y = 634+i*45
            s = str(tick)+"%" if side==0 else "10"+str(tick).translate(str.maketrans("-0123456789","⁻⁰¹²³⁴⁵⁶⁷⁸⁹"))
            txt(x+67,y+7,s,20,muted,False,"end")
            line(x+80,y,x+565,y)
        points=[]
        for j,row in enumerate(rows):
            a = x+113+105*j
            y = 634+(1-float(row["all_three_lower"]))*225 if side==0 else 634+(-12-log10(float(row["prepared_fraction"])))*45/4
            points.append((a,y))
            txt(a,854,f'{row["n"]:,}',21,muted,False,"middle")
        for p,q in zip(points,points[1:]):
            line(*p,*q,col,4)
        for a,y in points:
            out.append(f'<circle cx="{a}" cy="{y}" r="8" fill="{col}" stroke="white" stroke-width="2"/>')
    txt(638,915,"Dial positions per unit   ·   Six units, three changing pairs, two channels   ·   Model calculation",22,muted,False,"middle")
    return "\n".join(out+["</g>","</svg>",""])


if __name__ == "__main__":
    OUT.write_text(render())
