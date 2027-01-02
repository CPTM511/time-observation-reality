"""Figure for research note 51. All numerical marks use the saved results."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/local-pasts.svg"


def render():
    d = json.loads((ROOT/"experiments/local_pasts.json").read_text())
    ink, muted, teal, rust = "#102f46", "#3f566c", "#00685c", "#a13e15"
    grey, light = "#d6e3eb", "#eef4f7"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="1080" viewBox="0 0 1240 1080" role="img" aria-labelledby="t d">',
           '<title id="t">Keeping an old record and sharing a new event</title>',
           '<desc id="d">Local contacts can produce many copies of one ordered pair. At one million sites a highly tuned world keeps that pair with probability above 99.997 percent. Even here, the chance a new encounter reaches both ends is below 2.32 in ten billion.</desc>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def txt(x,y,s,size=23,col=muted,bold=False,anchor="start"):
        out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{col}">{escape(s)}</text>')

    def rect(x,y,w,h,c,r=5):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')

    def line(x,y,u,v,c=grey,w=2):
        out.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{c}" stroke-width="{w}"/>')

    sample = d["inspection"]
    fresh = d["fresh"][-1]
    assert float(sample["joint_success_lower"]) > 0.99997
    assert float(fresh["probability_upper"]) < 2.32e-10 and float(fresh["rate_upper"]) < 5.8e-5
    rect(0,0,1240,1080,"#ffffff",0)
    txt(48,64,"A shared past can last while new events rarely get through",38,ink,True)
    txt(49,111,"Each contact joins two neighbors. A contact can come undone once both sides expose it.",25)
    rect(48,148,1144,391,light,12)
    txt(77,194,"How two pairs inherit the same order",28,ink,True)
    for i in range(5):
        x=108+113*i
        line(x,249,x,480,"#b5c9d6",3)
        txt(x,239,str(i+1),19,muted,True,"middle")
    for i,y,s,col in [(1,273,"A",ink),(2,331,"B",rust),(1,389,"A → B",teal),
                      (0,452,"A → B",teal),(3,452,"A → B",teal)]:
        x=108+113*i
        rect(x-13,y-20,139,40,col,9)
        txt(x+56,y+7,s,21,"#ffffff",True,"middle")
    txt(334,510,"A possible sequence of surviving contacts",19,muted,False,"middle")
    txt(669,260,"Site 3 takes A into contact B.",24,ink,True)
    txt(669,299,"B receives the smallest priority.",22)
    txt(669,336,"Its record includes its predecessor A.",22)
    txt(669,392,"Both ends can read A before B.",24,teal,True)
    txt(669,431,"The last two contacts can occur in",22)
    txt(669,463,"either order. Neither needs a signal",22)
    txt(669,495,"from a central clock.",22)
    txt(49,597,"Two ways to sample the same million-site world",30,ink,True)
    rect(48,627,556,271,"#e6f5f0",10)
    rect(623,627,569,271,"#fcf0e8",10)
    for x,col,title,val,lines in [
            (75,teal,"Start at a random time","Over 99.997%",
             [f"At least {sample['blocks']:,} disjoint pairs retain","the same two events in order for",f"{sample['duration']} local time units."]),
            (650,rust,"Start at a new contact","Below 2.32 in 10 billion",
             ["Chance its influence ever reaches",f"both outer groups of {fresh['end_width']} sites,", "even at different times."])]:
        txt(x,679,title,26,col,True)
        txt(x,745,val,38,ink,True)
        for j,s in enumerate(lines):
            txt(x,800+34*j,s,23)
    line(49,935,1191,935)
    txt(50,977,"The first bound needs extreme tuning and room for over 10³⁶ contacts on average.",25,ink,True)
    txt(50,1023,"The second holds for every stationary activity in this model. Neither bound selects a time arrow.",23)
    return "\n".join(out+["</g>","</svg>",""])


if __name__ == "__main__":
    OUT.write_text(render())
