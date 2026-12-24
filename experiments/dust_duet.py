"""Two physical implementations of the same trigonometric polynomial.
For a two-level clock only one harmonic per location is sampled. The larger clock uses one coherent projection.
"""
from dust_design import amps,poly,kl,kla,arb,ctx
import numpy as np
from math import pi,sin,log,ceil,floor
from scipy.stats import binom
import json
def probs(m,j,v,pp,err,mode,prec=False):
    T=arb if prec else float
    e=T(j)/100;h=(T.pi() if prec else pi)*v/200
    w=T(err)/1000000
    f=(lambda t:t.sin()) if prec else sin
    a=1/poly(m,1/f(h/4))**2
    b=a*poly(m,f(h*(2*(1-e)-T(1)/2)/2)/f(h/4))**2
    # h*(2*(1-e)-1/2)/2 + h*(2.5-1/2)/2 <= pi
    assert (350-2*j)*v<=40000 and v<=200
    if mode==2:return e*(1+(1-2*w)*a)/2,e*(1+(1-2*w)*b/pp)/2,a,b
    return e*(w+(1-2*w)*a),e*(w+(1-2*w)*b/pp),a,b
def choose(pp,W,mode,err):
    best=None
    for m in range(1,11):
        for j in range(1,46):
            v=min(floor(40000/(350-2*j)),floor(W*200/(m*pi)))
            if v==0:continue
            q,r,*_=probs(m,j,v,pp,err,mode)
            if r<=q*(1+1.e-6):continue
            lo=q;hi=r
            for _ in range(40):
                z=(lo+hi)/2
                if kl(z,q)*log(5)<kl(z,r)*log(20):lo=z
                else:hi=z
            # k = ceil(n*z). Check an integer pair against both exact one-sided KL inequalities below.
            n=ceil(max(log(20)/kl(z,q),log(5)/kl(z,r)))
            if best is not None and n>=best[0]:continue
            # preserve slack by rounding the mean threshold in the conservative direction
            n=ceil(n+1/(r-z)+1/(z-q))
            if best is None or n<best[0]:best=(n,m,j,v,z)
    assert best is not None
    n,m,j,v,z=best
    q,r,a,b=probs(m,j,v,pp,err,mode,True)
    while True:
        k=ceil(n*z)
        left=arb(k)/n;right=arb(k-1)/n
        if left>q and right<r and n*kla(left,q)>arb(20).log() and n*kla(right,r)>arb(5).log():break
        n=ceil(1.01*n)
    a,b,q,r=map(float,[a,b,q,r])
    co=amps(m,v*pi/200)
    ac=np.correlate(co,co,mode='full')[m:]
    ac[1:]*=2
    assert abs(sum(abs(ac))-1)<1.e-12
    vals=np.linspace(0,2.5,4001)
    X=(vals-.5)*v*pi/200
    F=abs(np.exp(1j*np.outer(X,np.arange(m+1)))@co)**2
    F1=np.cos(np.outer(X,np.arange(m+1)))@ac
    assert max(abs(F-F1))<1.e-12 and max(F[vals<=1])<a+1.e-12 and min(F[vals>=2*(1-j/100)])>b-1.e-12
    assert q<r and m*v*pi/200<=W
    return dict(pp=pp,W=W,mode=mode,err=err,m=m,j=j,v=v,span=m*v*pi/200,a=a,b=b,coeff=co.tolist(),harmonics=ac.tolist(),q=q,r=r,n=n,k=k,
        alpha=float(binom.sf(k-1,n,q)),beta=float(binom.cdf(k-1,n,r)),difference=float(max(abs(F-F1))))
if __name__=='__main__':
    print(json.dumps([choose(pp,W,m,e)for W in [5,8,12]for pp in [10,100,1000]for m in [2,'joint']for e in [0,100,10000]],allow_nan=False))
