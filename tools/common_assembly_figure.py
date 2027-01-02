"""Figure for research note 50. All numerical marks use the saved results."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/common-assembly.svg"


def render():
    d = json.loads((ROOT/"experiments/common_assembly.json").read_text())
    ink, muted, teal, rust = "#102f46", "#3f566c", "#00685c", "#a13e15"
    grey, light = "#d6e3eb", "#eef4f7"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="1080" viewBox="0 0 1240 1080" role="img" aria-labelledby="t d">',
           '<title id="t">Can a short film establish a shared history?</title>',
           '<desc id="d">Both worlds give identical distributions for films up to 101 frames. A view across a pause sees continuation or reversal. The chance that a change belongs to the surviving history ranges from 99.90 percent to 0.10 percent.</desc>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def txt(x,y,s,size=23,col=muted,bold=False,anchor="start"):
        out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{col}">{escape(s)}</text>')

    def rect(x,y,w,h,c,r=5):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')

    def line(x,y,u,v,c=grey,w=2):
        out.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{c}" stroke-width="{w}"/>')



    rect(0,0,1240,1080,"white",0)
    txt(49,63,"Can a short film establish a shared history?",43,ink,True)
    txt(50,111,"Three strands grow together. At a pause, the next change can add a row or undo one.",25)
    rect(48,143,1144,359,light,12)
    txt(83,201,"Before",23,ink,True)
    txt(600,201,"100 frames at the same length",24,ink,True,"middle")
    txt(1062,201,"After",23,ink,True,"middle")
    for y,sgn in ((282,1),(419,-1)):
        col=teal if sgn==1 else rust
        txt(83,y+8,"n − 1",24,ink,True)
        line(167,y,261,y,col,4)
        for i in range(5):
            x=268+i*142
            rect(x-11,y-32,116,64,"white",7)
            txt(x+47,y+8,"n" if i!=2 else "···",27,col,True,"middle")
        line(938,y,1006,y,col,4)
        txt(1062,y+8,"n + 1" if sgn==1 else "n − 1",26,col,True,"middle")
        txt(1062,y+47,"Grow" if sgn==1 else "Retract",21,col,True,"middle")
    txt(80,337,"Frames 1 to 101",21,muted)
    txt(80,473,"The same first 101 frames",21,muted)
    txt(49,564,"How often does a change survive?",35,ink,True)
    txt(50,608,"Read toward the longer strand. Count a new row only if it belongs to a passage from empty",23)
    txt(50,642,"to full and survives to the end of that passage. Earlier failed writes are allowed.",23)
    txt(51,712,"Chance of continuing",22,ink,True)
    txt(368,712,"Share of changes that pass the test",22,ink,True)
    for i,row in enumerate(d["comparison"]):
        y=741+60*i
        col=teal if i==0 else ink if i==1 else rust
        v=float(row["certified_per_change"])
        txt(54,y+26,["99.9999%","99.9%","50%"][i],25,col,True)
        rect(368,y,667,33,light,2)
        rect(368,y,667*v,33,col,1)
        txt(1188,y+26,f"{100*v:.2f}%",25,col,True,"end")
    line(49,941,1190,941)
    txt(51,988,"Every film of up to 101 consecutive frames has the same probability in all three models.",24,ink,True)
    txt(51,1033,"The first test that can tell them apart spans a whole pause and both changes. It takes 102 frames.",23)
    return "\n".join(out+["</g>","</svg>",""])


if __name__ == "__main__":
    OUT.write_text(render())
