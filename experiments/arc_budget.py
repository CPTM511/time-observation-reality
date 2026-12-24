"""Finite guarantees in H for depolarizing noise. Exploratory optimization of analytic bounds."""
from math import log,exp,sqrt,pi
import numpy as np
from scipy.stats import binom

m,M,h=508,517953,2
alpha=1/m
U=0.38
V=6690000000
w2=.01107
C=1.17e-5 # checked in arc_budget_cert
def performance(n,eta):
    p=alpha+(1-alpha)*eta
    t=1+(m-1)*eta**2
    a=p*p/(alpha*t)
    L=max(0,int(n*p-12*sqrt(n*p)))
    Y=min(n,int(n*p+12*sqrt(n*p)+5))
    r=np.arange(L,Y+1)
    limit=binom.sf(r,n,p)+np.sqrt(C/2)*np.exp(np.minimum(10,(n*log(t)+binom.logcdf(r,n,a))/2))
    bad=binom.cdf(r,n,a)==0
    limit[bad]=1.
    low=int(np.argmin(limit))
    bound=float(min(1,limit[low]))
    d=0
    ops=None
    for Q in [int(M*x) for x in np.geomspace(1,32,36)]:
        p1=p-eta*V*(pi/Q)**2
        if p1<=0:continue
        p0=(1-eta)*alpha+eta*U**2
        cost=Q*binom.sf(r-1,n,p0)
        true=binom.sf(r-1,n,p1)
        vals=np.maximum(0,np.sqrt(true)-np.sqrt(cost))**2
        j=int(np.argmax(vals))
        if vals[j]>=d:
            ops=dict(Q=Q,thresh=int(r[j]),A=float(true[j]),QB=float(cost[j]))
            d=float(vals[j])
    assert d<bound+1e-10,(n,p,d,bound)
    x=eta**2/4
    klass=1 if n*x>30 else sqrt(1.30e-5/2*max((1+x)**n-1-n*x-n*(n-1)*x*x/2,0))
    return dict(n=n,eta=eta,quant_lb=d,quant_ub=bound,ops=ops,trunc=int(r[low]),phase_ub=min(1,klass))
def run():
    return [performance(n,eta) for eta,ns in [(1/508,[1000,2000,4000,6000,8000,10000,13000,16000,20000,28000,35000,40000,50000,75000,100000]),(.01,[500,1000,2000,3000,5000,9000,13000]),(.1,[2,5,10,20,50,100,200,350,600,1300])] for n in ns]
if __name__=='__main__':
    import json
    print(json.dumps(run(),indent=2))
