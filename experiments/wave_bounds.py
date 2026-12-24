"""Noncommuting Rosen metrics and adversarial four-clock checks.
Synthetic algebraic tests. All decisions about the six raw readings in bridge_exact
are instead exact. These floating tests check the derived formulas by other routes.
"""
import numpy as np,json
from scipy.linalg import block_diag
from numpy.linalg import eigh,solve,inv,norm,svd
from fractions import Fraction as F
def root(c):
    r,U=eigh(c)
    return (U*r**.5)@U.T
def form(x,M):
    return x@solve(M,x)
def clocks(h,strides,w,eps):
    # Independent concatenation of event coordinates and inverse-metric integrals
    # to calculate both full and short intervals.
    vel=np.stack([q@z for q,z in zip(strides,w)])
    V=np.array([v@z for v,z in zip(vel,w)])+eps
    def tau2(i,j):
        ix=slice(i,j)
        return sum(h[ix])*(sum(V[ix])-form(vel[ix].sum(0),strides[ix].sum(0)))
    b,e,d,f=[tau2(*u) for u in ((1,2),(0,2),(1,3),(0,3))]
    return b*f/(d*e),(d+e)/(f+b)
def rosen():
    g=np.random.default_rng(260092)
    max_gap=0.;count=0;crit=0;sample=[];worst=0.;comm=0
    for j in range(2000):
        n=int(g.integers(1,6));h=g.uniform(.1,3,size=3)
        a=g.normal(size=(3,n,n))
        R,S,T=W=np.array([np.eye(n)+q@q.T for q in a])
        comm+=int(norm(R@S-S@R)>1.e-6)
        r,s,t=h;u=h.sum()
        P=inv(inv(R)+inv(S));Q=inv(inv(T)+inv(S))
        A=root(P);D=root(Q)
        l,sv,v=svd(A@solve(S,D))
        rho=sv[0];assert 0<rho<1
        high=s*u/((r+s)*(t+s))/(1-rho*rho)
        low=max(1,(u+s+np.hypot(r-t,2*rho*((r+s)*(s+t))**.5))/(2*u))
        for m in range(4):
            w=g.normal(size=(3,n));eps=g.uniform(.001,4,3)
            x,y=clocks(h,W,w,eps)
            assert x<=high+1.e-11 and y<=low+1.e-11
            count+=1
        zeros=np.zeros(n)
        p=solve(A,l[:,0]);q=solve(D,v[0])
        ys=[p,zeros,-q]
        x,y=clocks(h,W,ys,[1.e-8,1/rho,1.e-8])
        max_gap=max(max_gap,abs(x/high-1))
        assert abs(x/high-1)<1.e-6
        # Check the second bound directly in the original variables.
        M=np.vstack((R,T))
        K=block_diag(R,T)-M@solve(R+S+T,M.T)
        L=block_diag((r+s)*P,(t+s)*Q)
        Z=inv(root(u*K))
        ev,vec=eigh(Z@L@Z)
        assert abs(max(1,ev[-1])-low)<1.e-10
        if low>1.00001:
            crit+=1
            a,b=np.split(Z@vec[:,-1],2)
            x,y=clocks(h,W,[a,zeros,b],[1.e-9]*3)
            worst=max(worst,abs(y/low-1))
            assert y>1 and abs(y/low-1)<1.e-6
    return dict(arbitrary_chains=count,matrices_not_commuting=comm,
                lower_violations_tested=crit,worst_near_max_relative_gaps=[max_gap,worst])
def example(A,p,q,center,epsilon):
    a,b,c,d=A
    r=b-a;s=c-b;t=d-c
    U=[0,p*r,p*r,p*r+q*t];V=[0,r*p*p+epsilon,r*p*p+epsilon+center,r*p*p+2*epsilon+center+t*q*q]
    def F2(i,j):
        h=A[j]-A[i];return (A[j]**5-A[i]**5)*(V[j]-V[i]-(U[j]-U[i])**2/h)/5
    B,E,D,W=[F2(i,j) for i,j in ((1,2),(0,2),(1,3),(0,3))]
    return dict(U=list(map(str,A)),X=list(map(str,U)),V=list(map(str,V)),
           ratios_squared=[str(B*W/(E*D)),str((E+D)/(W+B))],
           ratios=[float(B*W/(E*D))**.5,float((E+D)/(W+B))**.5])
def main():
    high=example([F(1,5),F(1),F(11,10),F(5,2)],1,-1,F(1,10),F(1,10000))
    assert high['ratios'][0]>1.49
    best=1
    for k in range(1,51):
        z=example([F(1,10),F(1),F(8,5),F(7,4)],F(1),F(k,10),F(1,10000),F(1,10000))
        if z['ratios'][1]>best:best=z['ratios'][1];low=z
    assert best>1
    series=[]
    for k in (10,100,1000,10000,100000):
        h=F(1,k);u=[h,F(1),1+h,F(k)]
        z=example(u,1,-1,h,h**3)
        v=F(z['ratios_squared'][0])
        assert v<5
        series.append([k,float(v)])
    print(json.dumps(dict(synthetic=True,upper=high,lower=low,
        to_supremum=series,matrix_stress=rosen()),indent=2))
if __name__=='__main__':main()
