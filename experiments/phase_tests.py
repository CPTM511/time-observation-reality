"""Finite, fixed-size binomial design. Analytic tail probabilities, no trials claimed."""
from phase_windows import margin,expanded,probability
from phase_family import t0
import numpy as np
from scipy.stats import binom
from math import sqrt,pi,cos,sin,log,ceil,fsum
import json
def tests(n,p,q,alpha):
    # null <= q, alternative >= p. Reject for > cut, randomize at cut.
    cut=int(binom.isf(alpha,n,q))
    a=binom.sf(cut,n,q)
    lam=float((alpha-a)/binom.pmf(cut,n,q))
    assert -.0000001<=lam<=1.0000001
    lam=min(1.,max(lam,0.))
    non=binom.sf(cut,n,p)
    return dict(n=int(n),at=cut,randomize=lam,
                size_nonrandom=float(a),power_nonrandom=float(non),
                power_random=float(non+lam*binom.pmf(cut,n,p)))
def design(p,q,alpha=.01,power=.9):
    if not p>q:return dict(possible=False)
    b=1
    while tests(b,p,q,alpha)['power_random']<power:b*=2
    l=b//2 if b>1 else 0
    while b-l>1:
        m=(l+b)//2
        if tests(m,p,q,alpha)['power_random']>=power:b=m
        else:l=m
    # actual (nonrandomized) designs do not vary monotonically in n
    first=tests(b,p,q,alpha)
    prev=tests(b-1,p,q,alpha) if b>1 else dict(power_random=alpha)
    # By subsampling, randomized optimum is nondecreasing. No smaller n can work.
    while True:
        t=tests(b,p,q,alpha)
        if t['power_nonrandom']>=power:break
        b+=1
    return dict(p=p,q=q,alpha=alpha,goal=power,min_random=first,
        previous_power_random=prev['power_random'],min_nonrandom=t)
def trig(a,b,m):
    h=pi/2+m;w=sqrt(7/18);u=sqrt(2)/3;x=1/sqrt(60);z=sqrt(14/15)
    odd=w*z*(3*sin(a)*cos(b)+sin(3*a)*cos(3*b)+cos(h)*(3*cos(a)*sin(b)+cos(3*a)*sin(3*b)))
    odd+=2*w*x*sin(h)*sin(b)*cos(3*a)*(1+cos(2*a)+cos(2*b))
    even=u*x*sin(h)*sin(2*b)*(cos(4*a)-cos(2*a))
    return .5+(odd+even)/4
def coef(e):
    w=sqrt(7/18);u=sqrt(2)/3;x=1/sqrt(60);z=sqrt(14/15);c=.75;d=.81
    return (w*z*(4*c*c*(c+sqrt(2))+(3*c+9*d)/2+c*(4*e*e+12*e))+12*w*x*c*(1+e)+15*u*x)/4
def main():
    q,w,p1,q1=margin(.5,-1)
    c=coef(.05)
    assert c<2 and .75>cos(pi/4-.05) and .81>cos(pi/4-.15)
    rng=np.random.default_rng(24219)
    err=rat=0.
    for da,db,m in rng.uniform(-.05,.05,size=(2000,3)):
        p=probability(expanded(q,.5,-1,da,db,m),w,-1)
        err=max(err,abs(p-trig(pi/2+da,pi/4+db,m)))
        rat=max(rat,(p1-p)/max(da*da,db*db,m*m))
    assert err<1.e-12 and rat<=c
    table={}
    for v in [1.,.99,.95,.9,.88,.87,.865]:
        p=(1+v)/2
        table[f'tetra_{v}']=design(p,t0)
    for name,e,v,spam,drop in [('ideal',0,1.,0.,0.),('99',0,.99,0.,0.),('phase',.05,1.,0.,0.),
             ('guarded',.05,.995,.001,.001),('break',.05,.99,.002,.003)]:
        # drop = upper bound on unconditional fraction of all attempted preparations.
        # count every dropped outcome as failure. No independence of the drops required
        # when this bound holds conditionally for the next trial.
        p=.5+v*(p1-2*e*e-.5)-spam-drop
        t=design(p,q1+spam)
        t.update(angles=e,v=v,sp=spam,loss=drop,p_lower=p,q_upper=q1+spam)
        table['reversal_'+name]=t
    return dict(type='fixed design, prospective, binary outcomes; no experimental shots',
         constant_bound=c,max_numeric_trig_error=float(err),n_stress=2000,seed=24219,
         max_observed_coefficient=float(rat),all_hits_n={str(x):ceil(log(x)/log(t0)) for x in [.05,.01,.001,1.e-6]},
         cases=table)
if __name__=='__main__':print(json.dumps(main(),indent=2))
