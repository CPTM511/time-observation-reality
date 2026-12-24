"""A second, integer-only certificate for two synthetic causal histories.
Verify directed relations from scratch, including equal u, and boxes of possible
coordinates. Read the flat certificate, not the search code. No measurements.
"""
from pathlib import Path
import json
ROOT=Path(__file__).absolute().parent
def product(a,b):
    p=[x*y for x in a for y in b]
    return min(p),max(p)
def sq(a):
    l,h=a
    return (0 if l<=0<=h else min(l*l,h*h),max(l*l,h*h))
def signbox(p,q,N,D):
    u=p[0];v=q[0]
    assert min(u,v)>D
    def h(z):
        return sum((u+z)**k*(v+z)**(6-k) for k in range(7))
    H=(h(-D),h(D))
    a,b,x,y=[(f-e-2*D,f-e+2*D) for e,f in zip(p,q)]
    l,r=product(a,b)
    i,j=sq(x)
    l,r=product((l-j,r-i),H)
    i,j=sq(y)
    return l-N**6*j,r-N**6*i
def read():
    w=json.loads((ROOT/'vacuum_7.json').read_text())
    assert w['power']==7
    s={'A'+str(j+1):p for j,p in enumerate(w['anchors'])}
    for m,p in w['witnesses'].items():
        s['S'+(''.join(str(i+1) for i in range(6) if int(m)>>i&1) or 'empty')]=p
    flat=json.loads((ROOT/'dimension_order.json').read_text())['P6']['coords']
    assert len(s)==64 and flat.keys()==s.keys()
    return s,w['units'],flat
def compare(s,N,flat,d):
    unclear=pos=neg=0;first=None
    for i,x in s.items():
        for j,y in s.items():
            if j<=i:continue
            tn,*etc=[p-q for p,q in zip(flat[j],flat[i])]
            dt=y[0]-x[0]
            margin=tn*tn-sum(z*z for z in etc)
            assert margin!=0
            l,r=signbox(x,y,N,d)
            if margin>0:
                assert tn>0 and i[0]=='A' and j[0]=='S' and i[1] in j[1:]
                pos+=1;failed=l<=0 or dt<=2*d
            else:
                neg+=1;failed=r>=0
            if failed:
                if not first:first=[i,j]
                unclear+=1
    assert (pos,neg)==(186,1830)
    return [unclear,first]
def main():
    w,n,f=read()
    assert compare(w,n,f,0)[0]==0
    scale=2**20;N=n*scale;w={k:[q*scale for q in p] for k,p in w.items()}
    low=0;high=scale
    assert compare(w,N,f,high)[0]
    while high-low>1:
        mid=(low+high)//2
        if compare(w,N,f,mid)[0]:high=mid
        else:low=mid
    assert low>0 and compare(w,N,f,low)[0]==0
    print(json.dumps(dict(kind='integer interval verification, synthetic',all_pairs=2016,
        certified_independent_absolute_coordinate_half_width=[low,N],
        as_decimal=low/N,at_next_step_unresolved=compare(w,N,f,high),
        caution='An inconclusive box does not imply a realizable sign reversal.'),indent=2))
if __name__=='__main__':main()
