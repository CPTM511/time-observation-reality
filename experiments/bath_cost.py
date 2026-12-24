"""Rigorous lower budget from a simple equilibrium path and multiplicative likelihood-ratio rounding.
Flint intervals for initial probabilities, then only nonnegative integer products. Source generator from bath_rotor_cert."""
from bath_rotor_cert import *
import numpy as np
import math
from collections import defaultdict
def path():
    p=[32533,1839,1754,1686,1634,1586,1549,1517,1496,1478,1466,1461]
    w=[34733,230509,220639,212878,205726,200717,196073,192815,190371,188365,187360]
    p=p+p[::-1];w=w+[187127]+w[::-1]
    v=[R(x)/sum(p)for x in p];G=mat(24,24)
    for i,z in enumerate(w):
        G[i,i+1]=R(z)/100000/v[i];G[i+1,i]=R(z)/100000/v[i+1]
    for i in range(24):G[i,i]=-sum(G[i,j]for j in range(24))
    T=G.exp()
    g=[0]+22*[1]+[2]
    A=T*mat([[int(a==k)for k in S]for a in g])
    q={(i,j,k):sum(v[u]*A[u,i]*A[u,k]for u in range(24)if g[u]==j)for i,j,k in IND}
    assert 1 in sum(q.values()) and min(q.values())>0
    return q
M=10**8;L=9*10**10
assert M*L<2**63
BASE=R('1.012')
def propose(z):
    q=math.floor(float(z))
    while not R(q)<=z:q-=1
    return q
def law(P,Q):
    y=defaultdict(int)
    for g in IND:
        r=P[g]/Q[g]
        k=math.floor(math.log(float(r))/math.log(float(BASE)))
        low,high=BASE**k,BASE**(k+1)
        assert low<r<high
        d=(high-r)/(high-low)
        y[k]+=propose(M*Q[g]*d)
        y[k+1]+=propose(M*Q[g]*(1-d))
    assert sum(y.values())<=M and min(y.values())>=0
    return dict(sorted(y.items()))
def step(a,b):
    m=min(b);h=max(b)
    z=np.zeros(len(a)+h-m,dtype=np.int64)
    for i,t in b.items():z[i-m:i-m+len(a)]+=a*t
    return z//M
def best(a,lo):
    tail=np.cumsum(a[::-1])[::-1]
    x=np.where(tail>L//20)[0]
    k=int(x[-1])
    cut=lo+k
    # A lower approximation to the discrete sum. z_{j+1}=floor(z_j/B) maintains a lower bound on base^j.
    U=10000000
    t=propose(BASE**cut*U)
    y=t;z=-t*(L//20)
    z+=int(tail[k])*t
    for j in range(k-1,-1,-1):
        y=y*1000//1012
        if not y:break
        z+=int(a[j])*y
    return dict(beta=z/(U*L),t=t/U,units=z,den=U*L,slack5=5*z-U*L)
def check(P,Q):
    d=law(P,Q)
    a=np.array([L],dtype=np.int64)
    out={}
    for n in range(1,1201):
        a=step(a,d)
        if n>=250:
            z=best(a,min(d)*n)
            if n%50==0:out[str(n)]=z['beta']
            if z['slack5']<=0:break
            ok=z
    assert ok['slack5']>0 and n<1201
    return dict(necessary=n,last=ok,unresolved=z,kl=str(sum(P[g]*(P[g]/Q[g]).log()for g in IND)),steps=d,check=out)
if __name__=='__main__':
    P=generate()[0];Q=path()
    tv=sum(abs(P[g]-Q[g])for g in IND)/2
    out={}
    for e,params,N in PAR:
        h=R(e)/tv
        a={g:P[g]+h*(Q[g]-P[g])for g in IND}
        b={g:Q[g]+h*(P[g]-Q[g])for g in IND}
        out[e]=check(a,b)
    print(json.dumps(dict(tv=str(tv),models=out,ref=[str(Q[g])for g in IND])))
