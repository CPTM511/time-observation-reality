"""Explicit scale bound for an exact 191-edge periodic-clock alias in 4+1.
Build an approximate right inverse in floating point, but certify it using
integer arithmetic. The reported sufficient scale is not asserted minimal.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import combinations
import json,sys
from math import isqrt
from bridge_exact import corner,wave
root=Path(__file__).parent
def design():
    import numpy as np
    Y,t,rels=wave()
    A,D,E=corner(Y)
    scale=10**6
    for key,u,v in [('B',F(49,50),F(1,500)),('C',F(499,500),F(1,50))]:
        Y[key]=[z+u*(w-z)+v*(j-w) for z,w,j in zip(A,E,D)]
    # deterministic perturbations away from accidental rank defects
    names=list(Y)
    rng=np.random.default_rng(83)
    y=np.array([[round(x*scale) for x in vec] for vec in Y.values()],dtype=np.int64)+rng.integers(-20000,20001,(66,5))
    R=np.zeros((191,330))
    for k,(i,j) in enumerate(rels):
        a,b=names.index(i),names.index(j)
        v=2*(y[b]-y[a])*np.array([1,-1,-1,-1,-1])
        R[k,5*b:5*b+5]=v/scale
        R[k,5*a:5*a+5]=-v/scale
    L=np.linalg.pinv(R)
    unit=10**11
    return dict(coords={k:row for k,row in zip(names,y.tolist())},
        scale=scale,unit=unit,inv=np.rint(unit*L).astype(np.int64).tolist())
def verify(t):
    old,times,rels=wave()
    h=t['scale'];g=t['unit'];L=t['inv'];X=t['coords']
    assert type(h)==type(g)==int and h>0 and g>0
    assert len(L)==330 and all(len(w)==191 and all(type(z)==int for z in w) for w in L)
    assert len(X)==66 and all(len(w)==5 and all(type(z)==int for z in w) for w in X.values())
    names=list(X);ordered={tuple(r) for r in rels}
    minwidth=None;maxtime=0
    dif={}
    for a,b in combinations(names,2):
        if X[b][0]<X[a][0]:a,b=b,a
        dx=[p-q for p,q in zip(X[b],X[a])]
        t,r=dx[0],sum(z*z for z in dx[1:])
        s=isqrt(r)
        width=t-(s+1) if t*t>r else s-t
        assert width>0 and (t*t>r)==((a,b) in ordered)
        minwidth=min(width,minwidth) if minwidth else width
        if t*t>r:
            dif[a,b]=dx
            maxtime=max(maxtime,t)
    assert set(dif)==ordered
    # certify ||J L - I||_infinity
    worst=0
    for k,(i,j) in enumerate(rels):
        e=dif[i,j];a=5*names.index(i);b=5*names.index(j)
        err=0
        for n in range(191):
            c=sum(v*(L[b+p][n]-L[a+p][n])*(2 if p==0 else -2) for p,v in enumerate(e))
            err+=abs(c-(h*g if k==n else 0))
        worst=max(worst,err)
    eta=F(worst,h*g);assert eta<1
    M=F(max(sum(map(abs,row)) for row in L),g)/(1-eta)
    B=int(M)+1
    # half of crude cone margin, and quadratic Lipschitz constant <=1/2
    rad=min(F(minwidth,12*h),F(1,80*B))
    # squared separation error per edge <= (2*maxtime/h + 1)/lambda
    H=2*F(maxtime,h)+1
    scale=1
    while B*H/scale>rad/2:scale*=10
    assert B*(H/scale+20*rad**2)<rad and 40*B*rad<=F(1,2)
    return dict(kind='synthetic inverse-map certificate',edges=191,rank=191,
        unscaled_cone_margin_lower=str(F(minwidth,h)),residual_infinity_norm=str(eta),
        inverse_norm_bound=B,radius=str(rad),time_bound=str(F(maxtime,h)),
        common_scale_sufficient_in_units_of_largest_period=scale,
        note='The bound is sufficient, not minimal. Edge phases may be arbitrary.')
if __name__=='__main__':
    if '--locate' in sys.argv:
        print(json.dumps(design(),separators=(',',':')))
    else:
        print(json.dumps(verify(json.loads((root/'clock_inverse.json').read_text())),indent=2))
