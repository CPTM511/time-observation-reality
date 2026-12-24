"""Achievable phase-clock tests for bounded durations, including independent binary readout errors.
All rows use stated settings, not optimized sample minima. Python-flint verifies both KL tail inequalities.
"""
import math, json
from math import cos, sin, pi, atan2, log, ceil
import numpy as np
from scipy.stats import binom
from flint import arb, ctx
from dust_nodes import poly
ctx.prec=230
def amps(m,h):
    # Polynomial in z=exp(i h (s-1/2)); its roots lie in conjugate pairs.
    a=np.ones(1)
    for j in range(1,m+1):
        co=cos((2*j-1)*pi/(2*m))
        root=np.exp(2j*np.arcsin(sin(h/4)*co))
        a=np.convolve(a,[-root,1])
    assert max(abs(a.imag))<1.e-11
    a=a.real/np.sum(abs(a.real))
    assert np.all(a*(-1.)**np.arange(m,-1,-1)>0)
    return a
def kl(x,y):
    a=x-y
    def psi(v):
        if abs(v)<1.e-4:return v*v*(.5+v*(-1/6+v*(1/12-v/20)))
        return (1+v)*math.log1p(v)-v
    return y*psi(a/y)+(1-y)*psi(-a/(1-y))
def kla(x,y):
    return x*(x/y).log()+(1-x)*((1-x)/(1-y)).log()
def grid(m,p,rate,eta,h):
    a=poly(m,1/sin(h/4))**(-2)
    t=poly(m,sin((2*(1-eta)-.5)*h/2)/sin(h/4))**2
    q=eta*(rate+(1-2*rate)*a)
    r=eta*(rate+(1-2*rate)*a*t*p)
    if r<=q or r-q<1.e-10*q:return None
    lo=q;hi=r
    for _ in range(40):
        mid=(lo+hi)/2
        if kl(mid,q)*log(5)<kl(mid,r)*log(20):lo=mid
        else:hi=mid
    z=(lo+hi)/2
    return (max(log(20)/kl(z,q),log(5)/kl(z,r)),z,q,r)
def test(m,pp,err,u,v):
    p=1/pp;rate=err/1e6;eta=u/100;h=pi*v/200
    n0,z,q,r=grid(m,p,rate,eta,h)
    n=ceil(n0+4/(r-q))
    k=ceil(n*z)
    e=arb(u)/100;w=arb.pi()*v/200
    d=arb(err)/1000000
    a=1/poly(m,1/(w/4).sin())**2
    t=poly(m,((2*(1-e)-arb(1)/2)*w/2).sin()/(w/4).sin())**2
    Q=e*(d+(1-2*d)*a)
    R=e*(d+(1-2*d)*a*t/pp)
    while True:
        z0=arb(k)/n;z1=arb(k-1)/n
        if (Q<z0 and R>z1 and n*kla(z0,Q)>arb(20).log() and n*kla(z1,R)>arb(5).log()):break
        n=ceil(1.01*n);k=ceil(n*z)
    co=amps(m,h)
    vals=np.linspace(0,2.5,2001)
    hit=np.abs(np.exp(1j*h*np.outer(vals-.5,np.arange(len(co))))@co)**2
    pred=poly(m,np.sin((vals-.5)*h/2)/sin(h/4))**2*float(a)
    assert abs(hit-pred).max()<1.e-12 and hit[vals<=1].max()<float(a)+1.e-14
    assert hit[vals>=2*(1-eta)].min()>=float(a*t)-1.e-12
    alpha=float(binom.sf(k-1,n,q));beta=float(binom.cdf(k-1,n,r))
    return dict(m=m,pp=pp,err=err,u=u,v=v,h=h,span=m*h,eta=eta,n=n,k=k,q=q,r=r,
         low_hit=float(a),high_hit=float(a*t),alpha=alpha,beta=beta,coeff=co.tolist(),max_abs=float(abs(hit-pred).max()))
def choose(pp,err,W):
    cand=[]
    for m in range(1,13):
        v=min(100,math.floor(W*200/pi/m+1.e-10))
        if v<=0:continue
        for u in range(1,49):
            result=grid(m,1/pp,err*1e-6,u/100,pi*v/200)
            if result is not None:
                cand.append((result[0],m,u,v))
    n,m,u,v=min(cand)
    rec=test(m,pp,err,u,v)
    rec['W']=W
    return rec
if __name__=='__main__':
    rows=[choose(pp,err,w)for w in [1,3,5,8,12]for pp in [10,100,1000] for err in [0,1,100,10000]]
    # fixed design, no retuning
    fixed=[test(a['m'],a['pp'],e,a['u'],a['v'])for a in rows if a['W']==5 and not a['err']for e in [0,1,100,10000]]
    print(json.dumps(dict(rows=rows,fixed=fixed),allow_nan=False))
