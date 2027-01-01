"""The two timing questions and the information tradeoff in note 46."""
from html import escape
import json
from math import sqrt
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/collision-evidence.svg"


def render():
    data = json.loads((ROOT/"experiments/collision_evidence.json").read_text())
    ink, muted, teal, rust = "#112f44", "#415b70", "#00675b", "#a04116"
    grey, light = "#d8e3e9", "#eff4f6"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="1120" viewBox="0 0 1280 1120" role="img" aria-labelledby="t d">',
           '<title id="t">What did the three pairs learn?</title>',
           '<desc id="d">Only a turn during a balanced contact changes all three neutral pairs. In the triangle, a lasting record of the intermediate charge reduces the best timing score toward chance.</desc>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def txt(x,y,s,size=23,col=muted,bold=False,anchor="start"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" font-weight="{700 if bold else 400}" text-anchor="{anchor}">{escape(s)}</text>')

    def rect(x,y,w,h,c="white",r=10):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')

    rect(0,0,1280,1120,light)
    txt(44,62,"What did the three pairs learn?",42,ink,True)
    txt(46,107,"A turn during a balanced contact changes all three readings when the pairs start at zero.",23)
    rect(32,140,1216,378)
    txt(63,191,"Move the same turn across a balanced contact",30,ink,True)
    txt(64,240,"Turn occurs",22,ink,True)
    txt(516,240,"Contact at the turning site",22,ink,True,"middle")
    txt(1006,240,"Three final readings",22,ink,True,"middle")
    for i,(name,pos) in enumerate((("Before",310),("During",515),("After",720))):
        y = 280+69*i
        txt(66,y+8,name,24,teal if i==1 else muted,True)
        rect(255,y-3,525,6,grey,3)
        rect(394,y-13,242,26,"#bdd5df",6)
        out.append(f'<circle cx="{pos}" cy="{y}" r="12" fill="{rust}"/>')
        for j in range(3):
            x=840+115*j
            rect(x,y-21,102,42,teal if i==1 else light,8)
            txt(x+51,y+7,"Changed" if i==1 else "Zero",20,"white" if i==1 else ink,True,"middle")
    txt(64,486,"The dot marks the turn. The entire final state is identical for the first and last rows.",22)
    rect(32,540,1216,550)
    txt(64,593,"A witness can erase the evidence of timing",30,ink,True)
    txt(64,634,"A triangle with equal polarity and aligned offsets. Compare before with during, on equal odds.",22)

    def point(p,d):
        return round(150+790*(p-1/3),3), round(956-518*(d-.5),3)
    for value in (.5,.75,1):
        y=point(1,value)[1]
        rect(150,y-1,527,2,grey,0)
        txt(132,y+7,f"{value:.0%}",20,muted,False,"end")
    for p in (1/3,.5,2/3,5/6,1):
        x=point(p,.5)[0]
        txt(x,988,"33⅓%" if p==1/3 else f"{p:.0%}",19,muted,False,"middle")
    txt(150,682,"Best timing accuracy",21,ink,True)
    txt(414,1031,"Accuracy of the outside witness",21,ink,True,"middle")
    line=[]
    for j in range(401):
        p = 1-(2/3)*(1-j/400)**2
        x,y=point(p,.5+3*(1-p+sqrt((1-p)*(1+15*p)))/16)
        line.append(f"{x},{y}")
    out.append(f'<polyline points="{" ".join(line)}" stroke="{teal}" stroke-width="5" fill="none"/>')
    x,y=point(.99,float(data["tests"]["timing_limits"][-2]["best_with_side_information"]))
    out.append(f'<circle cx="{x}" cy="{y}" r="8" fill="{rust}"/>')
    txt(736,710,"99% accurate witness",26,rust,True)
    txt(736,749,"At most 57.66% timing accuracy",23,ink,True)
    txt(736,788,"even with joint access to everything",22)
    txt(736,818,"except that lasting record.",22)
    p=float(data["stationary"]["local_nonzero_precision"])
    txt(736,883,"Across the wider gas",26,teal,True)
    txt(736,922,f"Only {p:.2%} of changed readings",22,ink,True)
    txt(736,953,"belong to a change in all three pairs",22)
    txt(736,984,"when sampling a pair uniformly in",22)
    txt(736,1015,"neutral, one-turn returns.",22)
    return "\n".join(out+["</g>","</svg>",""])


if __name__ == "__main__":
    OUT.write_text(render())
