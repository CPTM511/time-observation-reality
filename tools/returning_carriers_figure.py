"""Figure for research note 52. Separate local replacement and returns."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/returning-carriers.svg"


def render():
    d = json.loads((ROOT/"experiments/returning_carriers.json").read_text())
    ink, muted, teal, rust = "#102f46", "#3f566c", "#00685c", "#a13e15"
    grey, light = "#d6e3eb", "#eef4f7"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1240" height="1080" viewBox="0 0 1240 1080" role="img" aria-labelledby="t d">',
           '<title id="t">Two records or one message read twice?</title>',
           '<desc id="d">Two tests. At a product cut, replacing the first of two 99 percent accurate readers reduces the later accuracy to at most 51.02 percent. With prior correlations and paired return paths, direct reading can be perfect. One extra step drops the optimal direct score to 50.2821 percent in a particular model.</desc>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def txt(x,y,s,size=23,col=muted,bold=False,anchor="start"):
        out.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" font-weight="{700 if bold else 400}" fill="{col}">{escape(s)}</text>')

    def rect(x,y,w,h,c,r=5):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')

    def line(x,y,u,v,c=grey,w=2):
        out.append(f'<line x1="{x}" y1="{y}" x2="{u}" y2="{v}" stroke="{c}" stroke-width="{w}"/>')

    from fractions import Fraction
    local, bounds = d["local"], d["bounds"]
    rect(0,0,1240,1080,"white",0)
    txt(47,64,"Two records or one message read twice?",43,ink,True)
    txt(49,110,"Both readers answer the same question about a fair binary event.",26)
    rect(47,143,1146,310,light,14)
    txt(74,190,"1    Exchange the first reader for a statistically identical one",29,ink,True)
    for j,(label,value,col) in enumerate([("Before the exchange",local["later"],teal),
                                         ("After the exchange",local["after"],rust)]):
        v=float(Fraction(value))
        y=228+67*j
        txt(76,y+28,label,24,ink)
        rect(368,y,563,38,grey,4)
        rect(368,y,563*v,38,col,4)
        txt(1160,y+28,("At most " if j else "")+f"{100*v:.2f}%",25,col,True,"end")
    txt(75,391,"The first reader was also 99% accurate. Before the exchange its complete state was",23)
    txt(75,425,"independent of everything still available to the second reader, averaged over events.",23)
    txt(49,515,"2    Allow shared correlations and change one return time",29,ink,True)
    txt(49,562,"A reversible collision sends a sign down each arm. Carriers leave, circulate and return.",24)
    for j,extra in enumerate((0,1)):
        y=649+160*j
        col=rust if j else teal
        val=float(bounds["slot_direct_upper"]) if j else 1
        # Both paths connect back to the same junction. Slots are schematic.
        for sign in (-1,1):
            x=309+sign*201
            color=col if sign==1 else teal
            out.append(f'<path d="M309 {y} C309 {y-80} {x} {y-80} {x} {y} C{x} {y+80} 309 {y+80} 309 {y}" stroke="{color}" fill="none" stroke-width="4"/>')
            off=309+sign*102
            txt(off,y+8,f"{bounds['n']+(extra if sign==1 else 0):,}",24,color,True,"middle")
            corner=off-8*sign
            out.append(f'<polygon points="{corner},{y-70} {off+11*sign},{y-60} {corner},{y-50}" fill="{color}"/>')
        rect(297,y-12,24,24,ink,5)
        txt(591,y-9,["Equal return times","One extra step on the right"][j],25,ink,True)
        txt(591,y+36,"Best direct reading",23)
        txt(1171,y+36,"100%" if not j else f"{100*val:.4f}%",34,col,True,"end")
    line(49,902,1190,902)
    txt(51,953,"Even the complete history of the delayed arm cannot identify every event.",27,ink,True)
    txt(51,998,"The ceiling is 87.5% for one event and 81.25% for two events in order.",25,teal,True)
    txt(51,1042,"The second test fixes the collision rule and 20,000 independent inputs before repetition.",21)
    return "\n".join(out+["</g>","</svg>",""])


if __name__ == "__main__":
    OUT.write_text(render())
