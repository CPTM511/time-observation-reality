"""Sharp shared-randomness bounds and a side information trade-off.
Exact scalar dynamic program and independent quantum constructions."""
from ledger import write
import numpy as np
from math import log,sqrt,pi,sin
from fractions import Fraction as F
def grid(n):
    return np.array([float(x)for x in grid_exact(n)])
def grid_exact(n):
    return [F(2*j+1-n,n) for j in range(n)]
def dp(n,d):
    # Unit spacing first. Exhaust ALL one-dimensional consecutive partitions
    # into nonempty cells by Bellman's recursion, exact integer costs times 12.
    x=[None]*(n+1);x[0]=0
    for k in range(1,d+1):
        y=[None]*(n+1)
        for j in range(k,n+1):
            y[j]=min(x[i]+(j-i)**3-(j-i) for i in range(k-1,j) if x[i]!=None)
        x=y
    return F(x[n],3*n**3)
def survey():
    rows=[]
    for n in range(1,49):
        for d in range(1,n+1):
            a,b=divmod(n,d)
            score=F((d-b)*(a**3-a)+b*((a+1)**3-a-1),3*n**3)
            assert dp(n,d)==score
            if b==0:assert score==F(1,3*d**2)-F(1,3*n**2)
            rows.append([n,d,a,b,str(score),float(score),1/(3*d**2)-float(score)])
    write('quantization','labels d small_size large_count scalar_bound approximate uniform_gap',rows)
def ops(x):
    # Sorted symmetric spectrum, middle eigenvalue 0 may be unpaired.
    assert np.max(abs(x+x[::-1]))<1e-12
    s=np.diag(x)
    d=np.fliplr(np.diag(np.sqrt(np.maximum(0.,1-x*x))))
    b=s+d;c=s-d
    for M in [b,c]:
        assert np.max(abs(M@M-np.eye(len(x))))<1e-10
    return b,c
def moment(x):
    b,c=ops(x)
    m=np.zeros_like(x)
    for sign in [-1,1]:
        r=(np.eye(len(x))+sign*b)/2
        t=(np.eye(len(x))+sign*c)/2
        m+=np.diag(r@t@r)
    mu=(b.diagonal()+c.diagonal())/2
    assert max(abs(m-x*x))<1.e-10 and max(abs(mu-x))<1.e-10
    return mu,m
def binary(q):
    return -q*log(q,2)-(1-q)*log(1-q,2) if 0<q<1 else 0.
def dual(q):
    if q==0:return np.inf
    return log((1-q)/q)/(1-2*q) if q!=.5 else 2.
def leak():
    rows=[]
    for d in [2,4,6,8,10,16,26,40]:
        s=grid(2*d);k=np.arange(2*d)//2
        outer=(abs(s)>abs(grid(d)[k]))
        signs=np.sign(grid(d))
        assert np.sum(outer)==d
        for q in [0.,.0001,.01,.05,.1,.2,.25,.3,.4,.45,.49,.5]:
            ans=0
            for o in [True,False]:
                w=np.where(outer==o,1-q,q)
                L=grid(d)+(1 if o else -1)*signs*(.5-q)/d
                mean,m2=moment(L)
                W=m2[k]-2*s*mean[k]+s*s
                ans+=np.mean(w*W)
            info=1-binary(q)
            assert abs(ans-q*(1-q)/d**2)<1e-12
            rows.append([d,q,info,d*d*ans,ans,dual(q)])
    write('leak','dimension q info_bits scaled_cost cost beta',rows)
def partition():
    rng=np.random.default_rng(770179)
    rows=[]
    for d in [2,3,6,9,13]:
        for q in [.001,.05,.2,.4,.49,.5]:
            beta=dual(q);f=np.exp(-beta*q*q)+np.exp(-beta*(1-q)**2)
            for i in range(60):
                x=grid(2*d)
                if i==0:L=grid(d)+(q-.5)/d  # unconstrained scalar optimizer
                else:L=np.sort(rng.uniform(-1,1,d))
                a=np.min(abs(x[:,None]-L),axis=1)*d
                Z=np.exp(-beta*a*a).sum()
                assert Z<=d*f+1e-10
                if i==0:assert abs(Z-d*f)<1e-10
                rows.append([d,q,i,Z,d*f,d*f-Z])
    write('partition','dimension q case Z upper gap',rows)
def checks():
    rows=[]
    for d in range(1,33):
        x=grid(2*d)
        for m in [1,2,3,4]:
            p=grid(m*d);idx=np.arange(len(p))//m
            mu,sec=moment(grid(d))
            ans=np.mean(sec[idx]-2*p*mu[idx]+p*p)
            assert abs(ans-(1/(3*d*d)-1/(3*len(p)**2)))<1e-12
            rows.append([d,m,len(p),ans,max(abs(p-mu[idx]))**2])
    write('operators','d multiplier labels mean_cost maximum_cost',rows)
if __name__=='__main__':survey();checks();leak();partition()
