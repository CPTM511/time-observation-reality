"""An admissible spacetime route and unselected counts for note 26."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/disjoint-records.svg"


def render():
    data = json.loads((ROOT/"experiments/disjoint_records.json").read_text())
    s = data["spontaneous"]
    ink, grey, pale = "#132f44", "#465e74", "#cfdae3"
    ocean, orange, violet = "#006f69", "#ad451d", "#4e57a2"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1260" height="1000" viewBox="0 0 1260 1000" role="img" aria-labelledby="title desc">',
           '<title id="title">Can two records survive after their original carriers leave?</title>',
           '<desc id="desc">A pair of waves creates two dimers. They hand off their common bit to other material. The original slots move away. Of 8,265 spontaneous births, 75 qualified on both sides at tick 32.</desc>',
           '<rect width="1260" height="1000" rx="16" fill="#f7fafc"/>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def text(x, y, s, size=21, color=grey, weight=400, anchor="start"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" text-anchor="{anchor}" fill="{color}" font-weight="{weight}">{escape(s)}</text>')

    def line(x,y,u,v,col=pale,w=1.5,dash="none"):
        out.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{col}" stroke-width="{w}" stroke-dasharray="{dash}" stroke-linecap="round"/>')

    def node(x,y,col,r=9):
        out.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}" stroke="white" stroke-width="3"/>')

    text(46,62,"Two records after the original carriers leave",38,ink,700)
    text(46,104,"One allowed history in a reversible field model. Each new pair can answer using only its own two bits.",22)
    line(46,136,1212,136)
    text(48,183,"One collision, two transfers",27,ink,700)
    text(48,220,"Positions spread horizontally. Time runs down the page.",20)
    line(747,166,747,724)
    x = lambda i: 400+9*i
    y = lambda t: 290+11*t
    for t in (0,22,32):
        line(86,y(t),710,y(t),pale,1.4,"5 7")
        text(66,y(t)+7,str(t),18,grey,500,"end")
    text(34,261,"Tick",16)
    for side in (-1,1):
        line(x(-side*3),y(-3),x(0),y(0),ink,4)
        line(x(0),y(0),x(side*22),y(22),ocean,6)
        line(x(side*32),y(12),x(side*22),y(22),violet,4)
        line(x(side*22),y(22),x(side*32),y(32),grey,3.5,"8 7")
        line(x(side*22),y(22),x(side*12),y(32),violet,6)
        node(x(side*22),y(22),violet,11)
        node(x(side*32),y(32),grey,7)
        text(x(side*29),y(12)-15,"New material",18,violet,600,"middle")
        text(x(side*7),y(12),"Bit 1",19,ocean,700,"middle")
        text(x(side*30),y(32)+34,"Old slots",17,grey,500,"middle")
        px = x(side*12)
        out.append(f'<rect x="{px-43}" y="{y(32)-21}" width="86" height="42" rx="8" fill="{violet}"/>')
        text(px,y(32)+8,"0  1" if side<0 else "1  0",24,"#fff",700,"middle")
        text(px,y(32)+53,"Reads 1",20,violet,700,"middle")
    node(400,290,ocean,11)
    text(400,246,"Unequal incoming bits",19,ink,600,"middle")
    text(400,535,"Transfer",20,ink,600,"middle")
    text(788,183,"How often did both survive?",26,ink,700)
    text(788,227,f'{s["births"]:,} spontaneous births',23,ink,600)
    text(788,263,"Both transfers had to occur during",20)
    text(788,292,"ticks 20–31, with no later reaction",20)
    text(788,321,"before the reading at tick 32.",20)
    for j,(key,desc,col) in enumerate([("neither","Neither qualified",grey),("one","One qualified",ocean),("two","Both qualified",orange)]):
        yy = 382+88*j
        count = s[key]
        text(788,yy,desc,21,ink)
        text(1200,yy,f"{count:,}",23,col,700,"end")
        out.append(f'<rect x="788" y="{yy+15}" width="412" height="13" fill="#e2e9f0"/>')
        out.append(f'<rect x="788" y="{yy+15}" width="{412*count/s["births"]:.3f}" height="13" fill="{col}"/>')
    text(788,648,f'All {s["both_correct"]} pairs gave the right answer.',21,orange,700)
    text(788,686,"The test counted every birth, including",19)
    text(788,713,"those outside the transfer window.",19)
    line(46,753,1212,753)
    text(47,805,"Can the readers identify the cause?",28,ink,700)
    text(47,849,"Change the rule to record a different incoming bit relation. The two sides still agree in every qualifying case.",21)
    other = data["experiments"]["cases"]["other"]
    text(47,888,f'In a separate test, only {other["both_correct"]} of {other["two"]} such agreements correctly describe the original event.',21)
    text(47,955,"Synthetic histories. The route is an example. The counts include 16 random rings and a separate controlled comparison.",17)
    return "\n".join(out+["</g>", "</svg>", ""])


if __name__ == "__main__":
    OUT.write_text(render(), encoding="utf-8")
