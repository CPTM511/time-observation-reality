"""Integer lower and upper envelopes for the fixed-clock crossing probability.
All decisions here are in integers/rationals. No third-party code. Independent
of clock_verdict's transition implementation. X=1 means match.
"""
from fractions import Fraction as F
from math import isqrt,comb
from pathlib import Path
import json
root=Path(__file__).parent
scale=10**21
def probs(flat):
    if flat:
        return [scale*j//16 for j in (1,4,10,1)]
    t=json.loads((root/'bridge_exact.json').read_text())['tau_squared_exact']
    B,E,D,A=[F(t[k]) for k in ['bc','ac','bd','ad']]
    r=B*A/(E*D)
    k=scale**2
    n=isqrt(isqrt((k**4*r.numerator)//r.denominator))
    assert F(n,k)**4<r<F(n+1,k)**4
    l=F(n,k+n);h=F(n+1,k+n+1)
    z=[]
    for g in [(0,),(1,),(2,3),(4,)]:
        a,b=[sum(comb(4,j)*p**j*(1-q)**(4-j) for j in g) for p,q in [(l,h),(h,l)]]
        y=int(scale*a)
        assert F(y,scale)<=a<=b<F(y+1,scale)
        z.append(y)
    return z
def audit(flat):
    # u[d] = chance to hit score 48 when d more points are required.
    # u[d<=0] = 1, u[d>5*n] = 0; round all operations downward.
    base=scale
    a,b,c,d=probs(flat)
    assert base-4<=a+b+c+d<=base
    u=[base]*5;out={}
    for n in range(1,2001):
        m=len(u)
        w=u+[0]*8
        # d=1 corresponds to index 5, previous d+3, d+1,d,d-5
        u=[base]*5+[(a*w[i+3]+b*w[i+1]+c*w[i]+d*w[i-5])//base for i in range(5,m+5)]
        if n not in (50,100,200,300,400,500,750,1000,1500,2000):continue
        # sup-norm error increases by at most five units at each step.
        lo=u[52];hi=lo+n*5
        out[n]=dict(lower=lo,upper=hi,approx=lo/scale)
    return out
def poly():
    def f(n):
        a=n+1
        B=a**4-2*a+1
        D=a**4+10*a+1
        return 12*a*(3*a**4-1)*n*D+12*a*(a+1)*(6*a**2+4*a**3)*B-(a+1)**5*B*D
    z=[0,0,544,1696,944,-3200,-7240,-7492,-4888,-2220,-708,-148,-18,-1]
    assert all(f(u)==sum(x*u**j for j,x in enumerate(z)) for u in range(14))
    assert f(F(1,2))>0
    return dict(increasing_degree=z,at_half=str(f(F(1,2))))
def main():
    out=dict(type='integer enclosure of design probabilities, not empirical data',
        denominator=scale,target=audit(False),balanced_null_limit=audit(True),sign_poly=poly())
    old=json.loads((root/'clock_verdict.json').read_text())
    for k in ['target','balanced_null_limit']:
        for n,u in out[k].items():
            c=old['power_and_controls'][k]['at_or_before'][str(n)]
            assert abs(c-u['approx'])<1.e-12
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
