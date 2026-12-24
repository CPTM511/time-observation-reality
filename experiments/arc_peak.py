"""Interval DFTs on interlaced grids. Bounds throughout continuous angle for the q=509 example."""
from flint import acb,arb,ctx
import json
ctx.prec=112
def vector():
    q=509
    A={}
    for x in range(1,q):
        y=arb(1)
        for i in (1,2):
            y*=1-(2*arb.pi()*pow(x,i,q)/q).cos()
        y*=(2*arb.pi()*pow(x,3,q)/q).cos()
        label=x+(2*q+1)*(x*x%q)
        assert label not in A
        A[label]=y
    Z=sum(y*y for y in A.values())
    return {l:y/Z.sqrt() for l,y in A.items()}
def cert(A,upper,lower,totalpow):
    # Every output has |z| < upper, find one point with |z| > lower.
    N=1<<18
    n=1<<totalpow
    assert n%N==0
    over=n//N
    s=arb(upper)
    b=arb(lower)
    witness=None
    for i in range(over):
        p=[acb(0)]*N
        for l,y in A.items():
            p[l%N]+=y*acb(0,-2*arb.pi()*l*i/n).exp()
        for j,a in enumerate(acb.dft(p)):
            u=abs(a)
            assert u<s,(i,j,u)
            if witness is None and u>b:witness=[i+j*over,str(u)]
    assert witness is not None
    C=sum(abs(y)*l for l,y in A.items())/sum(map(abs,A.values()))
    K=sum(abs(y)*(l-C)**2 for l,y in A.items())
    error=K*(arb.pi()/n)**2/2
    return dict(upper_grid=upper,lower_grid=lower,n=n,witness=witness,curvature=str(K),add=str(error),upper=str(s+error))
def main():
    A=vector()
    J={l:y*abs(y) for l,y in A.items()}
    out={'plus':str(sum(map(abs,A.values()))),'w2':str(sum(y**4 for y in A.values()))}
    out['J']=cert(J,'0.372','0.365',21)
    out['minus']=cert(A,'3.846','3.840',22)
    return out
if __name__=='__main__':print(json.dumps(main(),indent=2))
