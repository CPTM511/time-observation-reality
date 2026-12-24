"""Constructive three-level memory for a single late question.
Dense matrix implementation, rational lower bound and Arb-certified count tails.
"""
from fractions import Fraction as F
from math import sqrt
from record_memory import flip
from record_fixed import floorroot
from flint import arb,ctx
import json,numpy as np
ctx.prec=180
def four(t,z):
    u,v=z
    Q=np.array([[u,-v.conjugate()],[v,u.conjugate()]])
    return np.block([[t*np.eye(2),Q.conj().T],[Q,-t*np.eye(2)]])
def axes(d):
    h=2j*np.pi*np.arange(d)/d
    return np.array([four(1/sqrt(d),[sqrt(2/d)*np.exp(y),sqrt((d-3)/d)*np.exp(2*y)]) for y in h])
def ar(x):return arb(str(x))
def tail(n,k,p):
    v=ar(p);a=v**n;L=a
    for j in range(n-k):
        a=a*(n-j)/(j+1)*(1-v)/v
        L+=a
    return L
def counts(n,k,q,p):
    l=tail(n,k,q);h=tail(n,k,p)
    assert l<ar('.01') and h>ar('.90')
    return dict(n=n,k=k,upper_null=str(q),lower_alt=str(p),false_alarm=str(l),power=str(h))
def plan(d):
    p0=F('.93455') if d==4 else F('.91545')
    p1=F('.9045') if d==4 else F('.88284')
    q0=F('.93302') if d==4 else F('.88730')
    q1=F(1,2)+F(3,2*d)
    assert (2*q0-1)**2>=F(3,d)
    assert ((2*p1-1)*d-1)**2<=5 if d==4 else ((2*p1-1)*d-1)**2<=8
    if d==4:a,b,c=map(F,['.476','.452','.072'])
    else:a,b,c=map(F,['.446','.277','.277'])
    assert a+b+c==1
    def det(x):return (x-a)*(x+b)*(x+c)-2*a*b*(x+c)-(d-3)*a*c*(x+b)
    bound=((floorroot(d)+F(1,10**14))*(2*p0-1)+2*a-1)/2
    assert bound>0 and det(bound)<0
    G=axes(d);I=np.eye(4)
    e=max(np.linalg.norm(u@v+v@u-2*int(i==j)*I) for i,u in enumerate(G) for j,v in enumerate(G))
    W=np.diag(np.sqrt([float(x) for x in [a,0,b,c]]))[[0,2,3]]
    U=flip(G)
    K=(W@U)*sqrt(4/len(U))
    e=max(e,np.linalg.norm(sum(w.conj().T@w for w in K)-I))
    ans=[]
    for g in G:
        h=0.
        for w in K:
            M=w@g@w.conj().T
            val,L=np.linalg.eigh(M)
            R=(L*np.sign(val))@L.conj().T
            h+=np.trace(R@M).real/4
        ans.append(h)
    e=max(e,max(ans)-min(ans))
    assert e<1.e-12 and (1+min(ans))/2>float(p0)
    if d==5:
        plans=dict(returned=counts(261,224,q1,p1),late=counts(1475,1337,q0,p0))
        for m,l,q,p,n,k,boundp in [('return_guard','returned',q1,p1,309,264,F('.87701')),
                              ('late_guard','late',q0,p0,2714,2449,F('.90929'))]:
            assert boundp<=F(1,2)+F(99,100)*(p-F(1,2))-F(2,1000)
            plans[m]=counts(n,k,q+F(1,1000),boundp)
    else:
        plans=dict(returned=counts(1485,1329,q1,p1),late=counts(344178,321466,q0,p0))
    return dict(weights=list(map(float,[a,b,c])),achieved=ans,p=(1+min(ans))/2,
       peak_error=e,lower=str(p0),char_check=str(det(bound)),tests=plans)
if __name__=='__main__':print(json.dumps(dict(kind='prospective, 180 bits',table={d:plan(d) for d in [4,5]}),indent=2))
