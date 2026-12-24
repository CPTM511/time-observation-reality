"""Plot the H.31 envelope and observed central ratios. All labels follow stored values."""
from pathlib import Path
import json
from html import escape

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures/desi.svg"

def render():
    entry = json.loads((ROOT/"experiments/arc_bao.json").read_text())[0]
    assert entry["source"]=="raw" and entry["halfwidth"]==0
    fg="#142d40"
    accent="#04695f"
    ochre="#a34423"
    mild="#486174"
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1120" height="410" viewBox="0 0 1120 410" role="img" aria-labelledby="title desc">',
           '<title id="title">DESI DR2 · test of the first late-time extrapolation</title>',
           '<desc id="desc">At redshifts 0.510, 0.706 and 0.934 all measured central ratios are below the lower bounds of the first model. See H.31 for assumptions and covariance.</desc>',
           '<rect x="0" y="0" width="1120" height="410" rx="15" fill="#f3f7f7"/>',
           '<g font-family="DejaVu Sans, Arial, sans-serif" style="font-variant-numeric: tabular-nums">']
    def label(x,y,t,col=fg,size=19,bold=400,anchor="start"):
        parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" fill="{col}" font-weight="{bold}">{escape(t)}</text>')
    def dot(x,y):
        parts.append(f'<circle cx="{x}" cy="{y}" r="8.5" fill="{accent}" />')
    def mark(x,y):
        parts.append(f'<path d="M {x} {y-10} l 10 10 -10 10 -10 -10 Z" fill="{ochre}"/>')
    def X(x):
        return round(201+(x-.4)*851/1.6,2)
    label(38,47,"DESI DR2    /    Distance ratio   Dₘ  ÷  Dₕ",fg,27,700)
    # Use base letters at a lowered baseline for consistent math subscripts.
    parts[-1]=parts[-1].replace("Dₘ  ÷  Dₕ",'D<tspan dy="5" font-size="17">M</tspan><tspan dy="-5">  /  D</tspan><tspan dy="5" font-size="17">H</tspan>')
    dot(642,39);label(662,45,"Observed",accent,18,600)
    mark(829,39);label(850,45,"Model lower limit",ochre,18,600)
    label(40,95,"Redshift",mild,18)
    for i in range(9):
        q=.4+i*.2;x=X(q)
        parts.append(f'<path d="M{x} 112V320" stroke="#cbd8dc" stroke-width="1"/>')
        label(x,95,f"{q:.1f}",mild,17,400,"middle")
    for i,r in enumerate(entry["entries"]):
        y=148+i*74
        label(40,y+6,"z = %.3f"%r["z"],fg,20,600)
        x=X(r["point_ratio"]);z=X(r["min_ratio"])
        parts.append(f'<path d="M{x} {y}H{z}" stroke="#8598a3" stroke-width="3"/>')
        dot(x,y);mark(z,y)
        label(x-16,y+6,f'{r["point_ratio"]:.4f}',accent,18,600,"end")
        label(z+17,y+6,f'{r["min_ratio"]:.4f}',ochre,18,600)
    parts.append('<path d="M38 338H1082" stroke="#c0d0d5"/>')
    label(39,370,"H.31   ·   Fixed comoving ruler, first model only. Points are ratios of reported means.",fg,17,600)
    label(39,395,"Lines connect the data to the model floor. The joint test uses the covariance of both distances.",mild,16)
    return '\n'.join(parts+['</g></svg>\n'])

if __name__=="__main__":
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(render())
