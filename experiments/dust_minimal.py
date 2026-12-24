"""Deterministic construction at the minimum number of positive equal-weight nodes for B^4 integer >=16.
The iteration approximates the fixed point. The analytic argument proves existence and uniqueness in the local box.
"""
from flint import arb as A,ctx
import json, math
from dust_nodes import poly

def rule(N,b):
    assert b>=16 and N>=2
    X=2*b-1
    L=poly(N,X);c=(L+1)//2
    ctx.prec=max(280,L.bit_length()+230)
    assert L%2 and 2*(9*N**6+10*N)<L
    theta=[j*A.pi()/N for j in range(N+1)]
    x=[t.cos() for t in theta]
    h=[(1 if i in [0,N] else 2)/(X-t) for i,t in enumerate(x)]
    v=[u*L/sum(h) for u in h]
    w=[]
    for j in range(N+1):
        w.append(int(v[j].mid().floor().unique_fmpz()))
    for parity in [0,1]:
        ix=sorted(range(parity,N+1,2),key=lambda j:-float(v[j]-w[j]))
        rem=c+1-parity-sum(w[j]for j in ix)
        assert 0<=rem<=len(ix)+1
        for a in range(rem):w[ix[a%len(ix)]]+=1
    assert sum(abs(v[j]-w[j])for j in range(N+1))<N+3
    assert sum(w)==L+2 and sum(w[0::2])==c+1 and sum(w[1::2])==c
    assert 20*N*w[0]>9*L and 20*N*w[-1]>9*L and min(w[1:-1])*10*N>9*L
    w=[t*(-1)**j for j,t in enumerate(w)]
    def states(q):
        return [A(1)]+[(theta[j]+q[j]/w[j]).cos() for j in range(1,N)]+[-1+q[N]/(N*N*w[N])]
    def error(p):
        return [poly(i,X)-sum(w[j]*poly(i,t)for j,t in enumerate(p))for i in range(N+1)]
    sin=[[ (i*t).sin()for t in theta] for i in range(N+1)]
    q=[A(0)]*(N+1)
    for i in range(110):
        r=error(states(q))
        if max(abs(t)for t in r)<A('1e-38'): break
        assert abs(q[N])<3 and all(abs(y)<4*N for y in q[1:-1])
        tail=(-1)**(N-1)*r[N]
        q=[A(0)]+[(q[j]-(2*sum(sin[i][j]*(r[i]-(-1)**(i-1)*i*i*tail/N**2)/i for i in range(1,N)))/N).mid() for j in range(1,N)]+[(q[N]+tail).mid()]
    p=states(q);r=error(p)
    assert all(abs(t)<A('1e-35')for t in r) and p[-1]>-1
    assert all(t>u for t,u in zip(p,p[1:]))
    S=[((t+1)/(2*b)).sqrt().sqrt()for t in p]
    delta=1-sum(y*s**(4*N+4)for y,s in zip(w,S))
    assert delta>0
    return dict(N=N,b=b,count=str(c+1),weights=list(map(str,w)),scales=list(map(float,S)),iterations=i,
                nodes=[t.str(44)for t in p],max_residual=max(float(abs(A(t)).upper())for t in r),delta=float(delta))
if __name__=='__main__':
    print(json.dumps([rule(n,b)for b in [16,81,625]for n in range(2,13)],allow_nan=False))
