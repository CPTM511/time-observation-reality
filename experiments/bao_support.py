"""Linear support function of continuous expansion-rate histories.
Prices normalized to f(0)=1. Slopes are d log(f)/du in [a,b],
u=log(1+z). Rewards integrate exponentials over intervals and
may include impulses at specified observations. No interpolation grid.
"""
import numpy as np
from math import exp,expm1,log,log1p,fsum
from scipy.optimize import brentq
def integral(c,h):
    return expm1(c*h)/c if c else h
def value(F,L,R,w,B):
    # terminal value B at R. Price at L if slope is F on [L,R].
    return exp(F*(R-L))*B+fsum(x*exp(k*L)*integral(F+k,R-L) for k,x in w)
def split(L,R,w):
    if len(w)<=1:return [L,R]
    if len(w)==2:
        (k,a),(j,b)=w
        if a*b>=0:return [L,R]
        m=log(-b/a)/(k-j)
        if L<m<R:return [L,m,R]
        return [L,R]
    n=min(j for j,x in w);m=max(j for j,x in w)
    p=np.zeros(1+m-n)
    for j,x in w:p[j-n]=x
    ys=[log(float(z.real)) for z in np.roots(p[::-1]) if abs(z.imag)<1.e-8 and exp(L)<z.real<exp(R)]
    return [L]+sorted(set(ys))+[R]
def step(L,R,w,B,a,b):
    # Work backwards. The switching function is the future reward per unit f.
    if not w:
        t=b if B>=0 else a
        return B*exp(t*(R-L)),[(L,R,t)]
    nodes=split(L,R,w);pieces=[]
    for u,v in reversed(list(zip(nodes[:-1],nodes[1:]))):
        s=1 if B>0 else -1 if B<0 else (1 if fsum(x*exp(k*.5*(u+v)) for k,x in w)>0 else -1)
        r=b if s>0 else a
        C=value(r,u,v,w,B)
        if s*C<0 and B:
            x=brentq(lambda t:value(r,t,v,w,B),u,v,xtol=1.e-15,rtol=1.e-15)
            if x<v:pieces.append((x,v,r))
            r=a if s>0 else b
            C=value(r,u,x,w,0.)
            if u<x:pieces.append((u,x,r))
        else:
            pieces.append((u,v,r))
        B=C
    return B,pieces
def rewards(terms,y,u):
    # terms given as [(z_lower,z_upper,exponent,multiplier)].
    bounds=[(log1p(l),log1p(h),j,k) for l,h,j,k in terms]
    assert all(0<=l<h<=u[-1] for l,h,j,k in bounds)
    nodes=sorted(set([0.,*u]+[t for v in bounds for t in v[:2]]))
    ret=[]
    for l,r in zip(nodes[:-1],nodes[1:]):
        if l==r:continue
        w={0:-fsum(y[2*j] for j,z in enumerate(u) if z>=r)}
        jump=-fsum(y[2*j+1] for j,z in enumerate(u) if z==r)*exp(-r)
        for lo,hi,n,c in bounds:
            if lo<=l and r<=hi:w[n]=w.get(n,0.)+c
        ww=[(k,v) for k,v in w.items() if v]
        ret.append((l,r,ww,jump))
    return ret
def simplify(steps):
    ret=[]
    for l,r,u in steps:
        if ret and u==ret[-1][1]:ret[-1]=(r,u)
        else:ret.append((r,u))
    return ret
def oracle(terms,y,z,a,b):
    u=[log1p(t) for t in z]
    F=rewards(terms,y,u)
    p=0.;sequence=[]
    for l,r,w,v in reversed(F):
        p,s=step(l,r,w,p+v,a,b);sequence.extend(s)
    return p,simplify(reversed(sequence))
class History:
    """A column, starting f(0)=1. Times u, right endpoints."""
    def __init__(self,u,sched):
        self.seq=list(sched)
        self.u=u
        self.mom={}
        self.v=[]
        L=0.;A=1.;t=0.
        assert self.seq and abs(self.seq[-1][0]-u[-1])<1e-12
        for r,f in self.seq:
            assert r>=L
            h=r-L;B=A*exp(f*h)
            self.v.append((L,r,A,B,f))
            t+=A*integral(f,h)
            L=r;A=B
        self.Y=np.array([[self.weighted(0,r,0),exp(-r)*self.end(r)] for r in u]).flatten()
        assert abs(t-self.Y[-2])<1.e-11
    def end(self,x):
        for l,r,A,B,g in self.v:
            if x<=r+1.e-15:return A*exp((x-l)*g)
        return self.v[-1][3]
    def weighted(self,a,b,j):
        key=(a,b,j)
        if key not in self.mom:
            self.mom[key]=fsum(A*exp(g*(max(l,a)-l)+j*max(l,a))*integral(g+j,min(b,r)-max(l,a))
                 for l,r,A,B,g in self.v if r>a and l<b)
        return self.mom[key]
    def cost(self,terms):
        return fsum(k*self.weighted(log1p(l),log1p(h),j) for l,h,j,k in terms)
    def dump(self):
        return [[float(r),float(f)] for r,f in self.seq[:-1]]+[[None,float(self.seq[-1][1])]]
def main():
    import json
    from bao_data import read
    z,y,V=read()
    u=[log1p(t) for t in z]
    # Polynomial coefficients are built in ascending exponent order.
    # Test a pair of roots on the positive log-axis and a well-resolved cubic.
    for roots in [(1.1,1.9),(1.22,1.24,2.52)]:
        coef=np.polynomial.polynomial.polyfromroots(roots)
        nodes=split(0.,1.1,[(j-1,x) for j,x in enumerate(coef)])[1:-1]
        assert len(nodes)==len(roots) and np.allclose(np.exp(nodes),roots,atol=1.e-12,rtol=0.)
    rng=np.random.default_rng(248)
    maxeq=worst=0.
    for j in range(600):
        a,b=rng.uniform(-5,-.3),rng.uniform(.5,3)
        c=rng.normal(size=len(y))
        terms=[(0.,float(z[-1]),k,rng.normal()) for k in [-1,0,1,2]]
        if j%2:terms.append((.31,.91,-1,rng.normal()))
        price,col=oracle(terms,c,z,a,b)
        def rate(h):return h.cost(terms)-h.Y@c
        A=History(u,col)
        same=rate(A)
        maxeq=max(maxeq,abs(price-same))
        for i in range(5):
            t=sorted(list(rng.uniform(0,u[-1],size=rng.integers(3,20)))+[u[-1]])
            s=rng.choice([a,b],size=len(t))
            other=rate(History(u,zip(t,s)))
            worst=max(worst,other-price)
    assert maxeq<1.e-10 and worst<1.e-10
    return dict(seed=248,payoff_checks=600,max_abs_error=maxeq,random_benchmarks=3000,max_violation=worst)
if __name__=='__main__':
    import json
    print(json.dumps(main(),indent=2))
