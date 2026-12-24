"""Exact comparison of synthetic flat and vacuum-wave P6 configurations.
Divisions are rational. Every comparison can equivalently be made by the sign of
dV*du*dB - dx^2*dB - dy^2*du for du>0. B(u)=u^7. No floating point enters decisions.
"""
from itertools import combinations
from fractions import Fraction as Q
from pathlib import Path
from math import comb
import json,sys
def parse(t):
    n=t['units'];r=t['power']
    assert type(n)==int and 0<n and type(r)==int and r>0
    masks=sorted(map(int,t['witnesses']))
    assert len(t['anchors'])==6 and masks==[m for m in range(64) if m.bit_count()!=1]
    raw=t['anchors']+[t['witnesses'][str(m)] for m in masks]
    assert len(set(map(tuple,raw)))==len(raw)==64 and all(len(c)==4 and c[0]>0 and all(type(q)==int for q in c) for c in raw)
    data=[tuple(Q(u,n) for u in row) for row in raw]
    return masks,data
def signed(p,q,r=7):
    a,c,x,y=[t-s for s,t in zip(p,q)]
    if a<0:return signed(q,p,r)
    if not a:
        assert x or y
        return None
    b=q[0]**r-p[0]**r
    assert b>0
    num=c*a*b-x*x*b-y*y*a
    slack=c-x*x/a-y*y/b
    assert num==a*b*slack
    return slack
def verify(t):
    masks,data=parse(t)
    r=t['power']
    hits=0;count=0;tie=0;minp=None;flips=0
    for i,j in combinations(range(64),2):
        P,Q0=data[i],data[j]
        q=signed(P,Q0,r)
        expect=bool(i<6<=j and masks[j-6]&(1<<i))
        if q is None:
            assert not expect
            tie+=1
        else:
            assert (P[0]<Q0[0] and q>0) if expect else q<0,(i,j,expect,float(q))
            if minp is None or abs(q)<minp:
                minp=abs(q);who=(i,j)
            flips+=int((signed(P,Q0,1)>0)!=expect)
        hits+=int(expect);count+=1
    assert count==comb(64,2) and hits==186
    assert flips>0
    # One convenient finite causal diamond, all 64 events strictly in its interior.
    start=(Q(1,8),Q(-500),Q(0),Q(9,10))
    end=(Q(3),Q(500),Q(0),Q(9,10))
    for i,d in enumerate(data):
        assert start[0]<d[0]<end[0] and signed(start,d,r)>0 and signed(d,end,r)>0,(i,d)
    return dict(type='exact rational comparisons of synthetic point pairs',n=64,checked=count,timelike=hits,
        spacelike=count-hits,du_zero=tie,least_nonzero_margin=str(minp),min_approx=float(minp),one_closest=who,
        changes_at_same_coordinates_power1=flips,diamond_tips=[list(map(str,b)) for b in (start,end)])
if __name__=='__main__':
    t=json.loads(Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("vacuum_7.json")).read_text())
    print(json.dumps(verify(t),indent=2))
