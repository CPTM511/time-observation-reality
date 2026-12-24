"""Three prospective measurement settings. No measured trials.
Direct label probabilities, envelopes, exact integer one-sided count check.
"""
import json
from math import sqrt,hypot
from fractions import Fraction as F
from record_fixed import bins,floorroot
def estimate(g):
    return .5+(12*g+5*sqrt(1-g*g)+15*sqrt(1-.36*g*g))/64
def bracket():
    lo=0;hi=1
    for _ in range(48):
        x=(lo+hi)/2
        if 12>x*(5/sqrt(1-x*x)+5.4/sqrt(1-.36*x*x)):lo=x
        else:hi=x
    return [lo,hi,estimate(lo)]
def matrix(g,a=.8,extreme=False):
    d=sqrt(1-g*g);D=sqrt(1-(1-a*a)*g*g)
    v,w=((1-g*g)/(1+g*g),1) if extreme else ((D-a)/(1-a*D),(D+a)/(1+a*D))
    z=w/(v+w)
    rows=[(p/2,[u,-u,b,-b]) for p,b in ((z,v),(1-z,-w)) for u in (-d,d)]
    scores=[]
    def value(k,b):return sum(p*abs(b+vec[k]) for p,vec in rows)
    def M(b):return max(value(j,b) for j in range(4))
    for i in range(4):
        plus=[p*(1+r[i]) for p,r in rows]
        minus=[p*(1-r[i]) for p,r in rows]
        B=sum(sqrt(p*q) for p,q in zip(plus,minus))
        assert max(abs(sum(plus)-1),abs(sum(minus)-1),abs(B-g))<1e-12
        scores.append(dict(plus=plus,minus=minus,overlap=B,unbiased=value(i,0),biased=value(i,a)))
    l=2*z-1;h=2*z*v;t=(d-h)/l
    assert 0<=t<=w<=1
    gap=max(abs(M(x/2000)-(l*max(t,abs(x)/2000)+(1-l)*max(w,abs(x)/2000))) for x in range(-2000,2001))
    assert gap<1.e-12
    integral=l*sqrt(1-t*t)+(1-l)*sqrt(1-w*w)
    if not extreme:assert abs(M(a)-D)<1.e-12
    return dict(g=g,extreme=extreme,records=scores,score=.5+(12*g+5*M(0)+15*M(a))/64,
       D0=M(0),Da=M(a),w_flex=integral,g2=g*g,t=t,w=w,l=l,error=gap)
def saturate():
    # Clifford along a fixed axis, two different rates. Input -1 for a=4/5.
    b=F(5,13);c=F(35,37)
    p=c/(b+c);q=1-p;a=F(4,5)
    assert p*b==q*c
    g=p*F(12,13)+q*F(12,37)
    M=p*b+q*c
    D=p*abs(a+b)+q*abs(a-c)
    assert 12*g+5*M+15*D==25
    assert (1+(12*g+5*M+15*D)/32)/2==F(57,64)
    return dict(p=str(p),q=str(q),g=str(g),D0=str(M),Da=str(D))
def count(vis,err,drop,n,k):
    prob=F(1,2)+(12*F(4,5)+3+15*floorroot(481)/25)/64
    p=F(1,2)+vis*(prob-F(1,2))-err-drop
    p=F((p*10**6)//1,10**6)
    q=F(57,64)+err
    f=bins(n,k,q);s=bins(n,k,p)
    assert f<F(1,100) and s>F(9,10)
    return dict(visibility=float(vis),error=float(err),loss=float(drop),n=n,threshold=k,p=float(p),q=float(q),
        false_positive=float(f),true_positive=float(s))
def main():
    g1,g2,pm=bracket()
    return dict(kind='prospective, no measurements',clifford=saturate(),commuting=matrix(.8),
        integral_example=matrix(.6,extreme=True),common_coherence_optimum=[g1,g2,pm],
        designs=[count(F(1),F(0),F(0),8625,7749),count(F(995,1000),F(1,2000),F(1,2000),17580,15762)])
if __name__=='__main__':print(json.dumps(main(),indent=2))
