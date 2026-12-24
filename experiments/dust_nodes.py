"""Chebyshev lower bound and rational bracketing of a smallest two-moment pair.
Nodes x are proportional to s^4, apart from a shared normalization.
"""
from fractions import Fraction as F
import math,json
import numpy as np
def poly(n,x):
    if n==0:return 1
    a,b=1,x
    for i in range(1,n):a,b=b,2*x*b-a
    return b
def exact(b):
    assert b>=2
    optimum=(2*b-1)**2
    n=optimum+1
    h=b*(2*b-1)
    def z(e):
        return F(h-b+(n-h)*e,n-1)
    def f(e):
        return b*b+(n-1)*z(e)**2-h-(n-h)*e**2
    assert f(0)<0<f(F(1,2))
    lo=F(0);hi=F(1,2)
    for i in range(144):
        mid=(lo+hi)/2
        if f(mid)>0:hi=mid
        else:lo=mid
    assert f(lo)<=0<=f(hi)
    assert lo>0 and z(hi)<1 and z(hi)>hi
    assert b+(n-1)*z(lo)==h+(n-h)*lo
    assert b**3+(n-1)*z(lo)**3>h+(n-h)*hi**3
    return dict(b=b,n=n,h=h,bracket=[str(lo),str(hi)],z=float(z(lo)),e=float(lo),fres=float(f(lo)),
        scales=[(x/b)**.25 for x in [1,b,float(z(lo)),float(lo)]],
        delta3=float((b**3+(n-1)*z(lo)**3-h-(n-h)*hi**3)/b**3))
def generic(n,b):
    # Independent real arithmetic simulation of the integer rounding and node correction.
    q=np.longdouble
    angle=np.arccos(q(-1))
    target=(poly(n,2*b-1)+1)//2
    assert (poly(n,2*b-1)+1)%2==0
    e=q('0.000001')/target
    x=(2*b-1-e)/(1-e)
    a=np.arange(n+1,dtype=q)
    t=np.cos(angle*a/n);t[0]=1;t[-1]=-1
    v=np.array([np.prod((x-np.delete(t,j))/(t[j]-np.delete(t,j)))for j in range(n+1)])
    w=np.floor(v)
    extra=1-int(w.sum())
    assert 0<=extra<=n+1
    w[np.argsort(v-w)[::-1][:extra]]+=1
    assert w.sum()==1 and max(abs(v-w))<1
    k=np.arange(1,n+1,dtype=q)
    phi=angle*k/(n+1)
    J=-k[:,None]*np.sin(k[:,None]*phi)
    B=(-2/(n+1))*np.sin(k[:,None]*phi)/k[:,None]
    B=B.T
    assert abs(J@B-np.eye(n)).max()<1.e-14
    M=32*(n+1)**3
    residual=np.array([sum((v-w)*np.cos(i*angle*a/n)) for i in k])
    # Moment equation residual + M*(cos(new)-cos(old))=0, same offset for all copies of each node.
    shift=-B@residual/M
    for rep in range(14):
        err=residual+M*(-2*np.sin(k[:,None]*(phi+shift/2))*np.sin(k[:,None]*shift/2)).sum(axis=1)
        shift-=B@err/M
    assert abs(shift).max()<1/(4*(n+1)**2) and abs(err).max()<1.e-11
    return dict(N=n,b=b,lower=target,upper=int(sum(w[w>0]))+M*n,
                max_displacement=float(abs(shift).max()),residual=float(abs(err).max()))
if __name__=='__main__':
    pairs=[exact(b)for b in [2,3,16,81,625]]
    tests=[generic(n,b) for n in range(1,9)for b in [2,4,16] if poly(n,2*b-1)<10**12]
    print(json.dumps(dict(small=pairs,larger=tests),allow_nan=False))
