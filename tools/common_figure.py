"""Draw one controlled case and the exact optima in research note 27."""
from fractions import Fraction
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/common-history.svg"


def render():
    data = json.loads((ROOT / "experiments/common_history.json").read_text())
    ink, grey, line = "#102e43", "#405972", "#cedde4"
    blue, green, red = "#254f98", "#00665d", "#ad391d"
    parts = ['<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="960" viewBox="0 0 1200 960" role="img" aria-labelledby="title desc">',
             '<title id="title">One local switch, two incomplete accounts</title>',
             '<desc id="desc">Six actual spin updates and two sets of reports. Each side misses two flips or absences. In the separate 16-slot test the best joint reconstruction after one hidden switch succeeds about 12.45 percent of the time.</desc>',
             '<rect width="1200" height="960" rx="16" fill="#f6f9fb"/>',
             '<g font-family="Arial, Helvetica, sans-serif">']

    def text(x,y,t,size=21,color=grey,weight=400,anchor="start"):
        parts.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}">{escape(t)}</text>')

    def rect(x,y,w,h,c,r=7):
        parts.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')

    def row(y,label,values,reference,offset=0,words=False):
        text(48,y,label,22,ink,600)
        for i,bit in enumerate(values):
            x = 421 + offset + i*108
            hit = bit == reference[i]
            rect(x-48,y-29,96,39,("#deefee" if words else "#e3ebf6") if hit else "#ffdfcf")
            title = ("flip" if bit else "quiet") if words else str(bit)
            text(x,y,title,21,(green if words else blue) if hit else red,700,"middle")

    def difference(bits):
        return tuple(a ^ b for a,b in zip(bits,bits[1:]))

    a = (0,1,1,0,1,1,0)
    j = 2
    u = tuple(b ^ int(i == j) for i,b in enumerate(a))
    v = tuple(b ^ int(i == j+1) for i,b in enumerate(a))
    y = difference(a)
    assert y == tuple(u[i] ^ v[i+1] for i in range(6))
    text(48,57,"One local switch, two incomplete accounts",37,ink,700)
    text(48,98,"Both wings use the same rule. A difference between adjacent bits means a flip.",23)
    text(48,134,"At the third encounter the incoming walls trade places. The interaction still flips the spin.",21)
    row(195,"Original list on both sides",a,a)
    row(247,"Right side after the switch",u,a)
    row(299,"Left side after the switch",v,a)
    text(48,360,"Order of the interactions",20,grey,600)
    for k in range(6):
        text(475+108*k,360,str(k+1),21,grey,600,"middle")
    row(406,"What the interaction did",y,y,54,True)
    row(458,"Right side reports",difference(u),y,54,True)
    row(510,"Left side reports",difference(v),y,54,True)
    rect(48,550,22,18,"#ffdfcf",4)
    text(85,567,"Orange marks a changed bit or a wrong report. Both readers miss the third flip.",20,red,500)
    rect(48,595,1104,2,line,0)
    text(48,644,"Can a better rule recover the whole history?",30,ink,700)
    text(48,681,"Best chance that both sides are exactly right, without communication",22)
    cases = [("Perfect mirror, no switch",Fraction(1))]
    cases.extend((f"One switch in {s['slots']} slots",Fraction(s["joint_switch"])) for s in data["examples"][:3])
    for i,(label,val) in enumerate(cases):
        pos = 727+49*i
        text(48,pos,label,21,ink,600)
        rect(366,pos-20,625,22,"#dfe8ec",4)
        rect(366,pos-20,round(625*float(val),3),22,green if i==0 else blue,4)
        text(1140,pos,"100%" if i==0 else f"{float(val):.2%}",23,ink,700,"end")
    text(48,928,"Exact results for a reversible spin model. The readers know the protocol and the clock, but not the switch location.",19)
    parts.append("</g></svg>")
    return "\n".join(parts)+"\n"


if __name__ == "__main__":
    OUT.write_text(render(), encoding="utf-8")
