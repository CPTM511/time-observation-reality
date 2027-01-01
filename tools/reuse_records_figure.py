"""Figure for research note 49. All numerical marks use the saved results."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/reuse-records.svg"


def render():
    d = json.loads((ROOT/"experiments/reuse_records.json").read_text())
    ink, muted, teal, rust = "#102f46", "#3f566c", "#00685c", "#a13e15"
    grey, light = "#d6e3eb", "#eef4f7"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="1032" viewBox="0 0 1240 1032" role="img" aria-labelledby="t d">',
           '<title id="t">What travels between successive records?</title>',
           '<desc id="d">Both a six-bit word and its complement fit the same sequence of crossings. Each crossing alone is random. Keeping six visible bits correct with independent one percent faults requires more clean storage as the horizon grows.</desc>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def txt(x,y,s,size=23,col=muted,bold=False,anchor="start"):
        out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{col}">{escape(s)}</text>')

    def rect(x,y,w,h,c,r=5):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')

    def line(x,y,u,v,c=grey,w=2):
        out.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{c}" stroke-width="{w}"/>')


    rect(0,0,1240,1032,"white",0)
    txt(48,66,"What travels between successive records?",44,ink,True)
    txt(50,114,"Each crossing shows a fair bit. Pair the crossings and every change becomes visible.",26)
    w = d["trajectories"]["example"]
    reverse = w[::-1]
    crosses = reverse
    diff = d["trajectories"]["changes"][:-1]
    for i,(title,s,col) in enumerate([
            ("One possible history",w,ink),
            ("Another possible history",reverse,ink),
            ("Values on the wire",crosses,teal),
            ("Change since last visit",diff,rust)]):
        y = 150+72*i
        txt(55,y+36,title,24,col,True)
        for j,v in enumerate(s):
            x = 425+132*j+(66 if i==3 else 0)
            if i==3:
                for a in (-66,66):
                    line(x+a,y-20,x,y+8,grey,3)
            rect(x-47,y,94,52,light if i<2 else col,8)
            txt(x,y+37,v,32,ink if i<2 else "white",True,"middle")
    txt(54,466,"0 means the reading stayed the same. 1 means it changed. Either history fits every crossing.",24)
    txt(54,504,"One reliable reading on any date would settle which history occurred.",24,ink,True)
    line(50,537,1190,537)
    txt(48,598,"How much spare memory does repair need?",36,ink,True)
    txt(50,641,"Protect six bits. Each can flip independently with probability 1% per round. The faults never return.",24)
    txt(50,688,"Rounds",23,ink,True)
    txt(228,688,"Fewest blank bits for a 99% chance of getting every report right",23,ink,True)
    rows = d["repair"]
    for i,r in enumerate(rows):
        y=711+56*i
        b=r["bits_for_99"]
        txt(55,y+26,f'{r["rounds"]:,}',25,ink)
        rect(228,y,846,32,light,3)
        rect(228,y,846*b/rows[-1]["bits_for_99"],32,teal,3)
        txt(1168,y+26,str(b),26,teal,True,"end")
    txt(50,958,"The repairer knows the correct data. It can rearrange its entire memory after each round.",23)
    txt(50,996,"Starting with six random cells and requiring a correct first write costs six more blank bits.",23)
    return "\n".join(out+["</g>","</svg>",""])


if __name__ == "__main__":
    OUT.write_text(render())
