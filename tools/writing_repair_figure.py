"""Draw the intervention and time-direction comparison for note 45."""
from html import escape
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT/"figures/writing-repair.svg"


def render():
    d = json.loads((ROOT/"experiments/writing_repair.json").read_text())
    r = d["ensembles"][-1]
    ink, muted, teal, rust = "#122f45", "#405c70", "#00695d", "#a84415"
    grey, light = "#dbe5ea", "#f0f5f7"
    out = ['<svg xmlns="http://www.w3.org/2000/svg" width="1280" height="1080" viewBox="0 0 1280 1080" role="img" aria-labelledby="t d">',
           '<title id="t">Can a chain restore a signal it never received?</title>',
           '<desc id="d">Selection alone can give three agreeing paths. Forced contact, overwrite and restoration test transfer. Combined readings can reveal direction when a single endpoint pair cannot.</desc>',
           '<g font-family="Arial, Helvetica, sans-serif">']

    def txt(x,y,s,size=23,col=muted,bold=False,anchor="start"):
        out.append(f'<text x="{x}" y="{y}" font-size="{size}" fill="{col}" font-weight="{700 if bold else 400}" text-anchor="{anchor}">{escape(s)}</text>')

    def rect(x,y,w,h,c="white",radius=12):
        out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{c}"/>')

    def chain(x,y,signs):
        rect(x,y-3,112,6,muted,1)
        for i,s in enumerate(signs):
            col = teal if s == "+" else rust
            out.append(f'<circle cx="{x+56*i}" cy="{y}" r="19" fill="{col}"/>')
            txt(x+56*i,y+8,s,25,"white",True,"middle")

    rect(0,0,1280,1080,light)
    txt(44,62,"Did the event write the records?",43,ink,True)
    txt(46,105,"In the passive gas, contact favors chains whose ends already match the signal.",25)
    rect(32,138,1216,432)
    txt(62,186,"Force a contact regardless of the existing answers",29,ink,True)
    txt(63,225,"One possible trial. Each row follows a separate chain. Read the leftmost unit.",23)
    for i,(title,strings) in enumerate((
            ("Before contact",("−−−","+++","−−−")),
            ("Signal  +",("+++",)*3),
            ("Overwrite  −",("−++",)*3),
            ("Local recovery",("+++",)*3))):
        x = 188+298*i
        txt(x,277,title,24,ink,True,"middle")
        for j,s in enumerate(strings):
            chain(x-56,320+55*j,s)
        if i < 3:
            txt(x+149,385,"→",40,muted,True,"middle")
    txt(63,498,f'At least {float(r["forced_all_four_lower"]):.2%} of eligible trials pass for both signals and both overwrites with shared updates.',23,teal,True)
    txt(63,539,f'Only about 1 in {1e-9/float(r["eligible"]):.2f} billion random proposals has an isolated donor and three available heads.',22)
    rect(32,596,1216,450)
    txt(62,647,"Which way is the contact playing?",30,ink,True)
    txt(63,689,"Compare the forced encounter with its reversal, before the overwrite. Each is equally likely.",23)
    for j,(caption,key) in enumerate((
            ("One head at both endpoints","one_head_without_donor"),
            ("Three heads, donor hidden","three_heads_without_donor_lower"),
            ("Three heads and the donor","contact_direction_lower"))):
        y = 749+j*71
        p = float(r[key])
        txt(64,y+8,caption,23,ink,True)
        rect(470,y-14,540,28,grey,5)
        rect(470,y-14,round(540*p,3),28,teal if j else muted,5)
        txt(1044,y+8,("≥ " if j else "")+f"{p:.2%}",25,teal if j else muted,True)
    txt(64,961,"Passive contact gives 50% at every level of access, even for a reader of the entire movie.",23)
    txt(64,1005,"257 units, bond activity 20. The controlled trial uses externally imposed admission and isolation.",21)
    return "\n".join(out+["</g>","</svg>",""])


if __name__ == "__main__":
    OUT.write_text(render())
