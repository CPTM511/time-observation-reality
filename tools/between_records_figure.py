"""Figure for research note 48. All numerical marks use the saved results."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/between-records.svg"


def render():
    d = json.loads((ROOT/"experiments/between_records.json").read_text())
    ink, muted, teal, rust = "#102f46", "#3f566c", "#00685c", "#a13e15"
    grey, light = "#d6e3eb", "#eef4f7"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="1008" viewBox="0 0 1240 1008" role="img" aria-labelledby="t d">',
           '<title id="t">What remains between three records?</title>',
           '<desc id="d">Three distinct groups of cells read A1 then B0. The gaps lack strong bonds but retain the word. The same photographs allow 93 or 9 percent confidence in the original history. Independent intervals weaken agreement.</desc>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def txt(x,y,s,size=23,col=muted,bold=False,anchor="start"):
        out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{col}">{escape(s)}</text>')

    def rect(x,y,w,h,c,r=5):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')

    def line(x,y,u,v,c=grey,w=2):
        out.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{c}" stroke-width="{w}"/>')

    rect(0,0,1240,1008,"white",0)
    txt(50,61,"Three bodies, one history",44,ink,True)
    txt(50,107,"The strong bonds break. The cells in the gaps still carry the same two events in the same order.",25)
    rect(47,137,1146,186,light,12)
    for x in (215,620,1025):
        txt(x,178,"Bound group",22,teal,True,"middle")
        line(x-81,225,x+81,225,teal,11)
    for i in range(13):
        x = 134+81*i
        gap = i in (3,4,8,9)
        rect(x-32,196,64,58,rust if gap else teal,8)
        txt(x,231,"A1 B0",18,"white",True,"middle")
    for x in (417,823):
        txt(x,294,"Order persists",22,rust,True,"middle")
    txt(50,389,"Can a local report be trusted?",33,ink,True)
    txt(50,429,"Keep the entire snapshot distribution fixed. Change how quickly a second event can be undone.",24)
    txt(50,474,"Undo rate",22,ink,True)
    txt(255,474,"Chance all three hold the originals in distinct bodies when the middle speaks",22,ink,True)
    for i,row in enumerate(d["bodies"][:3]):
        y=497+i*53
        txt(55,y+25,["0.02","2","20"][i],24,ink)
        rect(255,y,790,32,light)
        p=float(row["precision"])
        rect(255,y,790*p,32,teal)
        txt(1137,y+25,f"{100*p:.2f}%",25,teal,True,"end")
    txt(50,683,"10,001 cells   ·   Spacing of 100   ·   Bond probability of 90%   ·   Middle speaks on 49.48% of snapshots",21)
    line(50,711,1190,711)
    txt(50,762,"What if a gap can start an independent history?",33,ink,True)
    txt(50,799,"With extra boundaries, even matching words become scarce. This test only requires agreement.",23)
    for i,row in enumerate(d["cuts"][:-1]):
        x=50+193*i
        rect(x,823,175,101,light,8)
        v=float(row["precision_ceiling"])
        txt(x+87,858,["No cuts","10⁻¹⁰","10⁻⁸","10⁻⁶","10⁻⁴","10⁻²"][i],23,ink,True,"middle")
        txt(x+87,897,f"{100*v:.2f}%",26,rust,True,"middle")
        rect(x,916,175*v,8,rust,2)
    txt(50,969,"Top row gives the weight per cut. Below it is agreement given a middle report for 1,001 cells, spacing 10.",21)
    return "\n".join(out+["</g>","</svg>",""])


if __name__ == "__main__":
    OUT.write_text(render())
