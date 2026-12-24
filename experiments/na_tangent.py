"""Intersection of tangent tests for three independent binomial estimates.
Works for every (v1,v2,v3) with 5 log v1-8 log v2+3 log v3 <= B (positive v).
Only for independent draws; not an estimate for the April 22 scans.
"""
from na_scale import *
from scipy.special import ndtr
p=5/8
q=3/8
b=3.5
def tail(z,n):
    b0=1.12/np.sqrt(n)
    return max(.35**2/(.35**2+z*z),ndtr(-z/.35)+b0/.35,ndtr(-z)+b0)
def tangent_params(v,B):
    vv=v[::2]
    gm=np.exp(-B/8.)*vv[0]**p*vv[1]**q
    return gm,gm*np.array([p,q])/vv
def criterion(v,B,ntotal,z=1.7,t=.92):
    u,c=tangent_params(v,B)
    a=np.array([c[0],1.,c[1]])
    ns=np.ceil(ntotal*a/np.sum(a)).astype(int)
    S0=np.sqrt(np.sum(a*a/ns))
    e=(b+z)/(v[::2]*np.sqrt(ns[::2]))
    if max(e)>=1.:return None
    loss=max(p*(1+s*e[0])+q*(1-s*e[1])-(1+s*e[0])**p*(1-s*e[1])**q for s in [-1.,1.])
    h0=tail(z,min(ns))
    h1=tail(t,min(ns))+4.*np.exp(-b**2/2.)
    diff=u-v[1]-(z+t)*S0-u*loss
    ok=(h0<alpha and h1<1-power and diff>0.)
    return dict(N=ns.sum(),nj=ns,eps=e,gap=u-v[1],loss=loss,scale=S0,u=u,c=c,alpha=h0,beta=h1,margin=diff,z=z,t=t,b=b,ok=ok)
def improve(row):
    if 'bound' not in row:return None
    v=np.array(row['least_v'])
    B=row['limit']
    z,t=(1.70,.92) if row['V']<.3 else (1.84,1.03)
    def succ(k):
        g=criterion(v,B,k,z,t)
        return g and g['ok']
    lo,hi=1000,50000
    while not succ(hi): hi*=2
    while lo+1<hi:
        m=(lo+hi)//2
        if succ(m):hi=m
        else:lo=m
    unit=10**max(2,int(np.log10(hi))-2)
    rounded=int(np.ceil(1.002*hi/unit))*unit
    data=criterion(v,B,rounded,z,t)
    assert data['ok']
    return dict(width=row['x'],err=row['err'],V=row['V'],g=row['g'],original=row['point']['N'],B=B,v=v,**data)
def decide(estimate,nj,z,B):
    """Exact-rational Sturm test using flint; positive velocities assumed only in model.
    c chosen so lambda'=(c1/p)^p*(c3/q)^q <= exp(-B/8).
    The example B=0 uses the exact value lambda'=1. For positive B use a proven
    lower Taylor bound for exp(-B/8), odd truncation degree 21 (works for 0<=B<=1).
    """
    from flint import fmpq,fmpq_poly
    from math import factorial
    from fractions import Fraction
    def rat(v):return fmpq(str(Fraction(str(v))))
    assert 0<=B<=1
    r=fmpq_poly([0,1])
    est=list(map(rat,estimate))
    zz=rat(z)
    f=rat(B)/8
    # choose a lower rational with exact 8th power structure to avoid algebraic coefficients;
    # lambda' below is precision-safe and the planning proof separately uses its actual value.
    C=sum((-f)**k/factorial(k) for k in range(22))
    x1=5*C/8
    x3=3*C/8
    a=(x1*r**8,-r**5,x3)
    m=sum(u*s for u,s in zip(a,est))
    f=m*m-zz**2*sum(u*u/int(j) for u,j in zip(a,nj))
    if m(1)<=0 or f(0)<=0 or f.degree()!=16 or f.leading_coefficient()<=0:return False
    seq=[f,f.derivative()]
    while True:
        rem=-(seq[-2]%seq[-1])
        if not rem:break
        seq.append(rem/abs(rem.leading_coefficient()))
    def changes(a):
        v=[s for s in a if s!=0]
        return sum(u*q<0 for u,q in zip(v,v[1:]))
    return changes([c(0)for c in seq])==changes([c.leading_coefficient()for c in seq])
if __name__=='__main__':
    import json
    r=json.load(open('na_scale.json'))
    results=[improve(s) for s in r['rows']]
    # Exercise decision routine on integer readings (rounded true mean) and on a flat control.
    tests=[]
    for y0 in results:
        if y0 is None:continue
        estimates=[]
        for a in [y0['v'],np.ones(3)*.1]:
            plus=np.rint((1+a)*y0['nj']/2).astype(int)
            estimate=[str(int(2*i-l))+'/'+str(int(l)) for i,l in zip(plus,y0['nj'])]
            estimates.append(decide(estimate,y0['nj'],y0['z'],y0['B']))
        assert estimates==[True,False]
        tests.append(estimates)
    emit(dict(rows=results,controls=tests))
