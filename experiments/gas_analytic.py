"""Pure rational enclosure of worst-case Blaschke product with unobserved interleaving roots.
This calculation uses redshift positions only. It does NOT use measured expansion values.
"""
from fractions import Fraction as Q
from pathlib import Path
from math import prod
import json
def ratio(x,v):
    return abs((x-v)/(x+v))
def P(x,roots):
    return prod(ratio(x,v) for v in roots)
def bound(lo,up,roots,steps=48):
    # On one root-free open interval derivative of log P is strictly decreasing.
    l,r=lo,up
    assert all(v<=l or v>=r for v in roots)
    for _ in range(steps):
        x=(l+r)/2
        d=sum(2*v/(x*x-v*v) for v in roots)
        if d>0:l=x
        else:r=x
    low=max(P(l,roots),P(r,roots))
    high=prod(max(ratio(l,v),ratio(r,v)) for v in roots)
    assert high>=low>0 and high<=low*(1+Q(1,10**11))
    return low,high,l,r
def upper(v,digits=6):
    assert v>0
    k=0
    while v<1:v*=10;k-=1
    while v>=10:v/=10;k+=1
    scale=10**(digits-1)
    x=-((-v*scale)//1)
    return f'{x//scale}.{x%scale:0{digits-1}d}e{k}'
def metric_bound(h):
    # sqrt((1+h)/(1-h)) -1 <= h/(1-h)
    assert 0<h<1
    return h/(1-h)
def calc(x,finalH=False):
    report=[]
    anchors=x if finalH else x[:-1]
    for i,(lo,up) in enumerate(zip(x,x[1:])):
        results=[]
        for side in (0,1):
            # Independently take the farther endpoint in each gap. Only the current gap has two possibilities.
            roots=anchors+x[:i]+[x[i+side]]+x[i+2:]
            assert len(roots)==len(anchors)+len(x)-1
            results.append(bound(lo,up,roots))
        b=max(y[1] for y in results)
        assert b/min(b,max(y[0] for y in results))<=1+Q(1,10**11)
        def errors(c):
            h=metric_bound(c*b)
            return {k:upper(h*min(1,((up/lo)**p-1)/2 if p else 1)) for k,p in [('ell',0),('T_L1',1),('L2',2)]}
        report.append(dict(a=[str(lo),str(up)],z=[str(1/up-1),str(1/lo-1)],P_upper=upper(b),
            fixed_gas=errors(1),free_vacuum=errors(16),fluids=errors(64),rational_witnesses=[
                dict(critical_bracket=[str(l),str(r)],lower=str(low),upper=str(high)) for low,high,l,r in results]))
    return report
def get_nodes():
    table=[line.split() for line in (Path(__file__).with_name('bao_mean.txt')).read_text().splitlines() if line and not line.startswith('#')]
    nodes=sorted({Q(1)/(1+Q(z)) for z,val,kind in table if kind=='DH_over_rs'})
    assert nodes==[Q(100,333),Q(250,621),Q(1000,2321),Q(500,967),Q(500,853),Q(100,151)]
    return nodes+[Q(1)]
if __name__=="__main__":
    x=get_nodes()
    print(json.dumps(dict(type="conditional on identical feasible ideal data at these redshifts; no likelihood",
        positions=[str(q) for q in x],all_nodes=calc(x),no_highest=calc(x[1:]),
        add_H0=calc(x,True),only_first_last=calc([x[0],x[-2],x[-1]])),indent=2))
