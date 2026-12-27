"""Illustrate site independence, order transmission and visibility in note 30."""
from html import escape
from fractions import Fraction as Q
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/geometry-and-news.svg"


def render():
    data = json.loads((ROOT/"experiments/geometry_news.json").read_text())
    ink, grey, line = "#112e47","#415e70","#d6e2e9"
    sea, rust, blue = "#006c60","#a33f19","#2857a3"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="1076" viewBox="0 0 1280 1076" role="img" aria-labelledby="tit des">',
           '<title id="tit">When can two records tell us what happened first?</title>',
           '<desc id="des">Disjoint links can share sites. At one percent defect probability, order accuracy after one hundred steps is 52.4 percent with fresh interfering contacts and 99.01 percent under the exact sequence. Six and thirteen contacts deliver the same bit with different phase visibility.</desc>',
           '<rect width="1280" height="1076" fill="#f5f9fa" rx="16"/>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def text(x,y,s,size=21,c=grey,w=400,align="start"):
        out.append(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" fill="{c}" font-weight="{w}">{escape(s)}</text>')

    def box(x,y,w,h,c,r=6):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')

    def path(points,c,size=3):
        desc = " ".join(f"{x:.2f},{y:.2f}" for x,y in points)
        out.append(f'<polyline points="{desc}" stroke="{c}" fill="none" stroke-linejoin="round" stroke-linecap="round" stroke-width="{size}"/>')

    def dot(x,y,c,r=7):
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')

    text(44,61,"What does it take to share a past?",41,ink,700)
    text(45,101,"Two tests of a reversible model with a binary comparison on every link.",24)
    box(42,134,1196,258,"white",14)
    text(70,183,"Separate links can share the same sites",29,ink,700)
    a,b,c,d = (111,296),(235,228),(360,296),(235,354)
    path([a,b,c,d,a],sea,5)
    path([a,c],blue,5)
    for pt in (a,b,c,d):
        dot(*pt,ink,9)
    text(425,232,"On a triangle with even parity, the two sides",22)
    text(425,263,"of a detour give the same comparison as the direct link.",22)
    text(425,312,f'At least {data["tail"]["pairs"]:,} pairs of readings on separate links',23,blue,700)
    text(425,345,"can fit on at most 60 sites in the million-pair example.",22)
    text(45,452,"The same interaction can lose a message or deliver it exactly",31,ink,700)
    text(46,492,"One reader judges which of two different events came first. The delivery slots are labelled.",22)
    rows = [r for r in data["readings"] if r["p"]=="1/100"]
    start = rows[0]["order"]/10**12
    finish = rows[3]["order"]/10**12
    x = lambda n: 142+7.55*n
    y = lambda a: 548+585*(1-a)
    for a in (1,.9,.8,.7,.6,.5):
        path([(x(0),y(a)),(x(100),y(a))],line,1.5)
        text(121,y(a)+7,f"{a:.0%}",19,grey,400,"end")
    for n in range(0,101,20):
        text(x(n),879,str(n),19,grey,400,"middle")
    text(505,912,"Steps along the route",20,grey,700,"middle")
    p = Q(rows[0]["p"])
    d = p*(1-p)
    accuracy = lambda n: float((1+(1-2*d)*(1-3*d)**n)/2)
    path([(x(n),y(accuracy(n))) for n in range(101)],rust,5)
    path([(x(0),y(start)),(x(100),y(start))],sea,5)
    for a,c,t in ((start,sea,"Scheduled"),(finish,rust,"Fresh contacts")):
        dot(x(100),y(a),c)
        text(923,y(a)+6,f"{a:.2%}",25,c,700)
        text(923,y(a)+34,t,20,c,700)
    text(409,591,"Six contacts per two steps",20,sea,700)
    text(477,739,"New neighbours at each step",20,rust,700)
    text(924,668,"1% defect probability",20,ink,700)
    text(924,698,"About 196 eligible orders",19)
    text(924,726,"per million nominated pairs",19)
    box(44,940,1192,110,"#e4eef2",10)
    s = data["schedule"]
    text(67,982,"Does the phase survive?",23,ink,700)
    text(67,1017,"Five faces on a path",20)
    for i,good in enumerate((6,16)):
        pos = 427+388*i
        text(pos,982,f'{s["shortest"][str(good)]} contacts',22,ink,700)
        box(pos,1003,225,15,"white")
        box(pos,1003,225*good/16,15,blue)
        text(pos+241,1018,"37.5%" if good==6 else "100%",22,blue,700)
    out.append("</g></svg>")
    return "\n".join(out)+"\n"


if __name__ == "__main__":
    OUT.write_text(render(),encoding="utf-8")
