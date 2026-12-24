"""Verify admissibility of rounded delayed-choice bets and rate brackets using
rational arithmetic. The scientific stack is not needed. KL and log evaluations
use an exact odd series with signed truncation and a geometric tail bound.
"""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import itertools,json
base=json.loads((Path(__file__).parent/'phase_memory.json').read_text())["cases"]
S=10**21
def lower(x):return (x*S//1)/F(S)
def upper(x):return -lower(-x)
def bracket(x):
    assert x>0
    a=(x-1)/(x+1);u=abs(a)
    if not u:return F(0),F(0)
    # Floor each series term separately. A global power-of-two bound
    # is not needed because every quotient is evaluated exactly.
    m=u.numerator;n=u.denominator;h=m;b=n
    num=0;j=1
    while True:
        num+=(2*S*h)//(b*j)
        h*=m*m;b*=n*n;j+=2
        if 2*S*h*n*n<=j*b*(n*n-m*m):break
    lo=F(num,S);hi=F(num+(j-1)//2+1,S)
    return (lo,hi) if a>0 else (-hi,-lo)
def ceilroot(x):return F(isqrt(x.numerator*S*S//x.denominator)+1,S)
def plausible(q,h):
    # using symmetric outputs and a possible exact hidden construction
    m=2/(1-h)
    assert all(sum(t)==1 and min(t)>=0 for t in q)
    x,z=[min(w[:2]) for w in q]
    gap=1-q[0][2]-q[1][2]-m*(x+z)
    return gap<=0 or gap*gap<=4*m*(m-1)*x*z
def fr(x):return F(format(x,'.13f'))
def row(T):
    a,b=map(fr,T[:2]);return [a,b,1-a-b]
def expectation(bets,p,h):
    t=[]
    for j,k in itertools.product([0,1],repeat=2):
        a=F(0);l=[]
        for clicked,f,w in zip((j,k),bets,(p,1-p)):
            a+=w*((f[0]+f[1])/2 if clicked else f[2])
            l.append(w*abs(f[0]-f[1])/2 if clicked else F(0))
        t.append(a+ceilroot(l[0]**2+l[1]**2+2*h*l[0]*l[1]))
    return max(t)
def trial(y):
    h=fr(y.get('h',0));p=list(map(row,y['objective']))
    if y['rate']==0:
        assert plausible(p,h)
        return dict(interval=['0','0'],null_contains_target=True)
    assert not plausible(p,h)
    a=fr(y['pX'])
    f=[list(map(fr,t))+([F(0)] if len(t)==2 else []) for t in y['multipliers']]
    norm=max(F(1),expectation(f,a,h))+F(1,10**17)
    f=[[v/norm for v in line] for line in f]
    assert expectation(f,a,h)<1
    q=[]
    for t in y['closest']:
        u,v,w=row(t)
        gap=(u-v)/10**11
        q.append([u-gap,v+gap,w])
    assert plausible(q,h)
    lo=sum(w*sum(u*bracket(t)[0] for u,t in zip(P,F0) if u>0)
        for w,P,F0 in zip([a,1-a],p,f))
    hi=max(sum(u*bracket(u/t)[1] for u,t in zip(P,Q) if u>0) for P,Q in zip(p,q))
    assert 0<lo<hi<lo+F(1,10**9),(float(lo),float(hi))
    assert lo-F(1,10**13)<F(str(y['rate']))<hi+F(1,10**13)
    wald=upper((bracket(F(100))[1]+bracket(max(map(max,f)))[1])/lo)
    return dict(interval=[str(lower(lo)),str(upper(hi))],decimals=[float(lo),float(hi)],
          pX=str(a),factors=[list(map(str,t)) for t in f],admissible_q=[list(map(str,t)) for t in q],
          log_threshold='log(100)',upper_mean_successful_rounds=float(wald))
def main():
    return dict(status='rational checks, synthetic model, admissible versus all 9 answers with arbitrary hidden qubit',
        cases={name:trial(y) for name,y in base.items()})
if __name__=='__main__':print(json.dumps(main(),indent=2))
