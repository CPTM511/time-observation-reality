"""Curvature sensitivity, pre-turning branch; rms ellipsoid kept in transverse coordinates.
Tangents only generate candidates. Distances and Taylor dual bounds are checked separately.
"""
import json,sys,numpy as np
from bao_master import Manager
from bao_bounds import row
from bao_data import read
from bao_support import integral
from math import sqrt
def transform(y,k,radial):
    z=y.copy()
    if not k:return z
    c=abs(k)**.5
    if radial:
        f=np.arcsin if k>0 else np.arcsinh
        if k>0:assert max(y[::2]*c)<1
    else:
        f=np.sin if k>0 else np.sinh
        if k>0:assert max(y[::2]*c)<np.pi/2
    z[::2]=f(y[::2]*c)/c
    return z
def tangent(Y,k):
    d=np.ones_like(Y);d[::2]=(1-k*Y[::2]**2)**(-.5)
    return d
def lens(Z,y,C,k):
    J=tangent(Z,k)
    Y=transform(Z,k,True)+J*(y-Z)
    V=J[None,:]*C*J[:,None]
    return Y,V
def upper(at,y,C,R,k,p):
    d=at-y
    inv=np.linalg.inv(C)
    g=tangent(at,k)*p
    x=transform(at,k,True)
    m=(y+np.sqrt(np.diag(C))*R)[::2]
    # Each transverse coordinate belongs to its own covariance block.
    H=np.max(np.maximum(0,p[::2]*k)*m*np.diag(C)[::2]/(1-max(k,0)*m**2)**1.5)
    t=sqrt((g@C@g))/R
    lam=max(t,H+1.e-7)
    grad=C@g-lam*d
    U=p@x+lam*(R**2-d@inv@d)/2+(grad@inv@grad)/(2*(lam-H))
    return U,lam,H
def run(k,mode,sign):
    z,y,V=read()
    window=y.copy()
    bestin=-1.e50;bestout=1.e50
    base=Manager()
    nearest=mode=='near'
    terms=[] if nearest else [(.51 if mode=='span' else 0.,2.33,-1,sign)]
    for h in range(15):
        s=Manager(data=(z,*lens(window,y,V,k)))
        init=s.solve(tol=3e-7)
        trial=init if nearest else s.solve(terms,tol=5.e-7)
        def recover(mix):
            X,d,T=s.obs(mix,terms)
            M=transform(X,k,False)
            return M,np.linalg.norm(base.T@(M-y)),T
        main=s.mixture(trial['mixture'])
        M0,d0,T0=recover(main)
        if not nearest and d0>base.default-2.e-9:
            anchor=s.best
            assert recover(anchor)[1]<base.default
            def shrink(t):return [(w*t,p) for w,p in main]+[(w*(1-t),p) for w,p in anchor]
            l=0.;r=1.
            for j in range(60):
                t=(l+r)*.5
                if recover(shrink(t))[1]>base.default-2.e-9:r=t
                else:l=t
            new=s.compact(shrink(l),terms)
        else:new=main
        M,d,T=recover(new)
        if not nearest:assert d<base.default
        val=-d if nearest else T
        if val>bestin:
            bestin=val;win=[[w,f.dump()] for w,f in new];dist=d
        p=np.array(trial['price'])
        R=dist if nearest else base.default
        val,lam,H=upper(window,y,V,R,k,p)
        cap=transform(y+np.sqrt(np.diag(V))*R,k,True)[0]/integral(s.a,s.u[0])
        val+=max(0.,trial['violation'])*cap
        if nearest:val=-sqrt(max(0,R**2-2*val/lam))
        if val<bestout:
            bestout=val;winner=trial
            tang=window.copy();lamb=lam
        gap=bestout-bestin
        if gap<8.e-7:break
        window=M0
    assert gap>-1.e-7
    # A new radius in the nearest-distance mode is fine even for the previous price.
    return dict(k=k,mode=mode,sign=sign,terms=terms,price=winner['price'],control=winner['control'],
        R=base.default,lam=lamb,point=tang.tolist(),mixture=win,inner=bestin,outer=bestout,dist=dist,
        iterations=h+1,gap=gap)
def cases():
    out={};short={}
    for k in [-.0002,-.0001,-.00001,.00001,.0001,.0002]:
        a=[run(k,'near',1)]
        if a[0]['dist']<a[0]['R']:
            for m in ['span','full']:
                a.extend(run(k,m,o) for o in [-1,1])
        out[str(k)]=a
        short[str(k)]=dict(nearest=-a[0]['inner'],values=[t['sign']*t['inner'] for t in a[1:]],gap=max(t['gap'] for t in a))
        print(k,short[str(k)],file=sys.stderr,flush=True)
    with open('bao_curvature_cert.json','w') as f:json.dump(out,f,separators=(',',':'))
    print(json.dumps(short,indent=2))
if __name__=='__main__':cases()
