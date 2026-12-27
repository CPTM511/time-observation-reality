"""Compare shared origins, opportunities to read and thermal repair in note 29."""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/loop-records.svg"


def render():
    data = json.loads((ROOT/"experiments/loop_records.json").read_text())
    ink, grey, pale = "#102f48", "#405c70", "#e4edf0"
    blue, sea, rust = "#25549a", "#006e63", "#ab411a"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1260" height="990" viewBox="0 0 1260 990" role="img" aria-labelledby="title desc">',
           '<title id="title">How a shared record forms and what can destroy it</title>',
           '<desc id="desc">An even loop splits into two loops with the same bit. In one million sites about 173 proposals per billion let both readers finish. Forty-five routes can protect a tour of a thousand links. A one in a thousand chance of a collective reversal per bundle each interval limits the tour to four links at 99 percent accuracy.</desc>',
           '<rect width="1260" height="990" fill="#f6f9fb" rx="18"/>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def text(x,y,s,size=21,color=grey,weight=400,align="start"):
        out.append(f'<text x="{x}" y="{y}" text-anchor="{align}" fill="{color}" font-size="{size}" font-weight="{weight}">{escape(s)}</text>')

    def box(x,y,w,h,c,r=5):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{c}" rx="{r}"/>')

    def loop(x,y,c,s):
        out.append(f'<circle cx="{x}" cy="{y}" r="50" fill="white" stroke="{c}" stroke-width="5"/>')
        points = [(-50,0),(50,0),(0,-50),(0,50)]
        if x == 148:
            points += [(a,b) for a in (-35,35) for b in (-35,35)]
        for u,v in points:
            out.append(f'<circle cx="{x+u}" cy="{y+v}" r="7" fill="{c}"/>')
        text(x,y+11,s,33,c,700,"middle")

    text(46,60,"Can both records be read before the next disruption?",38,ink,700)
    text(47,100,"A model of reversible connections with one million sites and one proposed exchange per interval.",23)
    box(43,130,1174,303,"white",15)
    text(73,175,"When one loop becomes two",26,ink,700)
    text(73,213,"Example for a contact whose closure bit is 1",20)
    loop(148,306,blue,"0")
    out.append(f'<path d="M 223 306 H 292 m -13 -10 l 14 10 -14 10" stroke="{grey}" fill="none" stroke-width="4"/>')
    loop(371,306,sea,"1")
    loop(513,306,sea,"1")
    text(148,396,"Even parent",20,blue,700,"middle")
    text(442,396,"Two correct bits",20,sea,700,"middle")
    box(605,164,2,232,pale)
    text(650,175,"Count all proposed exchanges",26,ink,700)
    text(650,231,"1 in 4",35,blue,700)
    text(650,265,"creates two correct bits on an even split.",21)
    intact = data["intact"][-1]
    text(650,327,f'About {intact["full"]/1000:.0f} in a billion',33,sea,700)
    text(650,363,"also leave both loops untouched for a full",21)
    text(650,392,"tour at one link per interval, before errors.",21)
    text(46,493,"How far can one reader go and still be 99% accurate?",31,ink,700)
    text(47,532,"An eligible split, intact loops and an ideal reader are assumed. Tours stop at 1,000 links.",22)
    text(48,591,"Routes per link",19,grey,700)
    text(352,591,"Links read",19,grey,700)
    text(1186,591,"Limit",19,grey,700,"end")
    for i,row in enumerate([data["tours"][j] for j in (4,5,6,8,-1)]):
        y = 625+i*52
        shock = row["common"]!="0"
        c = rust if shock else sea
        n = row["qualifying"]
        label = str(row["width"])+(" + joint reversals" if shock else " parallel routes")
        text(48,y+9,label,22,rust if shock else ink,700 if shock else 400)
        box(352,y-10,710,22,pale,3)
        box(352,y-10,710*n/1000,22,c,2)
        text(1186,y+9,f"{n:,}",23,c,700,"end")
    box(46,873,1168,2,"#d4e2e8")
    text(48,913,"Every row allows individual route errors in a thermal bath with 10% excited cells.",21)
    text(48,948,"In the last row, each link also has a 0.1% chance per interval of reversing all its routes together.",21,rust,700)
    out.append("</g></svg>")
    return "\n".join(out)+"\n"


if __name__ == "__main__":
    OUT.write_text(render(),encoding="utf-8")
