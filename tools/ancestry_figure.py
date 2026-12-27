"""Illustrate the loop comparison and the exact geometry counts in note 28."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/shared-ancestry.svg"


def render():
    data = json.loads((ROOT / "experiments/shared_ancestry.json").read_text())
    blue, sea, rust = "#245396", "#006c64", "#a7401c"
    ink, grey, faint = "#112f46", "#425f73", "#dce6eb"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1260" height="1070" viewBox="0 0 1260 1070" role="img" aria-labelledby="title desc">',
           '<title id="title">The same two lists can appear with or without a beginning</title>',
           '<desc id="desc">An open tree and a loop give two readers the same two earlier entries. In a separate one-million-vertex model, 60.44 percent of pairs with a thousand slots share an event. One percent independent error lowers the share with reliable access to 0.12 percent.</desc>',
           '<rect width="1260" height="1070" fill="#f6f9fb" rx="16"/>',
           '<defs>']
    for name,color in (("arrow",grey),("loop",rust)):
        out.append(f'<marker id="{name}" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto" markerUnits="userSpaceOnUse"><path d="M 0 0 L 9 5 L 0 10 Z" fill="{color}"/></marker>')
    out.append('</defs><g font-family="Arial, Helvetica, sans-serif">')

    def text(x,y,t,size=20,c=grey,w=400,anchor="start"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" text-anchor="{anchor}" fill="{c}">{escape(t)}</text>')

    def bar(x,y,w,h,c,r=4):
        out.append(f'<rect x="{x}" y="{y}" width="{w:.3f}" height="{h}" rx="{r}" fill="{c}"/>')

    text(44,57,"Can two witnesses tell whether history began?",39,ink,700)
    text(44,101,"Each reader holds only the previous two entries. The letters show which events left those entries.",23)
    for j,dx in enumerate((44,643)):
        bar(dx,130,571,345,"#ffffff",14)
        text(dx+22,169,("One first event","One added connection")[j],25,ink,700)
        def arrow(x,y,a,b):
            out.append(f'<path d="M {dx+x} {y} L {dx+a} {b}" stroke="{grey}" stroke-width="2.7" marker-end="url(#arrow)"/>')
        arrow(91,298,176,298)
        for d in (-1,1):
            arrow(225,298+12*d,313,298+58*d)
            arrow(364,298+70*d,465,298+70*d)
        if j:
            out.append(f'<path d="M {dx+317} 210 Q {dx+137} 155 {dx+71} 270" stroke="{rust}" fill="none" stroke-width="3.4" stroke-dasharray="7 5" marker-end="url(#loop)"/>')
        for x,y,lab,col in ((63,298,"A",grey),(202,298,"B",sea),(339,228,"C",grey),
                            (339,368,"D",grey),(493,228,"U",blue),(493,368,"V",blue)):
            out.append(f'<circle cx="{dx+x}" cy="{y}" r="24" fill="{col}"/>')
            text(dx+x,y+8,lab,22,"white",700,"middle")
        text(dx+395,289,"U reads C, B",21,blue,700,"middle")
        text(dx+395,318,"V reads D, B",21,blue,700,"middle")
        text(dx+24,445,("Both records reach B. Neither reaches A.","C now leads back to A. Both lists stay the same.")[j],20,rust if j else sea,600)

    text(44,533,"How much of an open tree is shared?",31,ink,700)
    text(44,572,"One million events, one common origin and two randomly chosen readers. Each row uses a different memory depth.",21)
    text(48,627,"Earlier entries",20,grey,600)
    text(267,627,"Pairs sharing at least one earlier event",20,sea,600)
    text(1210,627,"Pairs sharing a preselected event",20,grey,600,"end")
    for i,s in enumerate(r for r in data["geometry"] if r["n"] == 10**6):
        y = 678 + 53*i
        p = s["any"]/1e12
        text(48,y,f'{s["length"]:,}',23,ink,600)
        bar(267,y-20,505,21,faint)
        bar(267,y-20,505*p,21,sea,2)
        text(877,y,f"{p:.2%}",22,sea,700,"end")
        text(1210,y,f'{s["prior"]/1e12:.6%}',22,ink,600,"end")
    bar(44,821,1170,2,faint)
    text(44,873,"What happens with imperfect storage?",29,ink,700)
    row = next(s for s in data["noisy"] if s["denominator"]==100)
    text(44,917,"With 1% independent error in each initial target bit, a reader with 1,000 slots can use only the first",22)
    text(44,954,f'{row["cutoff"]} steps at 75% accuracy or better. Only {row["available"]/1e12:.3%} of pairs have a shared event that clears that test.',22,rust,700)
    text(44,1024,"Exact model probabilities. The reliability test grants both readers the correct event address. Real communication is assumed separately.",18)
    out.append("</g></svg>")
    return "\n".join(out)+"\n"


if __name__ == "__main__":
    OUT.write_text(render(),encoding="utf-8")
