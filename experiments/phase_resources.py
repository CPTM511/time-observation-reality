"""Auditable prospective probability bounds. Rebuild the one-sided error bound
with Arb balls, count every clock preparation, including failed local filters.
The scale factor for gravitational redshift uses official 88Sr T79 and the local
example acceleration T01. h is the integral of height difference in metre seconds.
"""
from flint import arb,ctx
from fractions import Fraction as F
from scipy.optimize import minimize_scalar
import numpy as np
import json
from pathlib import Path
from math import ceil,log,sqrt,cos,sin,acos
from phase_bets import base,fr,row
from phase_flag import factor
ctx.prec=180
A=lambda v:arb(str(v))
root=Path(__file__).absolute().parent
bets=json.loads((root/'phase_bets.json').read_text())['cases']
bf=arb.pi()*A('429228066418007.008')*A('9.803')/(2*299792458**2)
def bounds(name,height,g,alpha='0.01',miss='0.1'):
    y=base[name];x=bets[name]
    p0=F(x['pX'])
    acts=[F(u) for a in x['factors'] for u in a]
    pr=[w*v for w,U in zip([p0,1-p0],y['objective']) for v in row(U)]
    f=np.array(list(map(float,acts)));p=np.array(list(map(float,pr)))
    f=f[p>0];p=p[p>0]
    b=bf*A(height)
    if height=='top':raise ValueError('numeric height expected')
    assert b>0 and b<arb.pi()/4
    ph=2*b.sin()**2
    assert (f>0).all()
    t=-log(float(alpha));loss=-log(float(miss))
    def cost(s):
        v=float(ph)*(-np.sum(p*np.expm1(-s*np.log(f))))
        if v<=0:return 1.e80
        return (loss+s*t)/(-np.log1p(-v))
    r=minimize_scalar(cost,bounds=(.00001,1.),method='bounded')
    s=round(float(r.x),7)
    # Include candidate endpoints, handle deterministic log evidence.
    if np.max(f)-np.min(f)<1.e-14:
        s=1.
        for k in [5.,10.,20.,30.,50.,70.,90.]:
            if cost(k)<cost(s):s=k
    a=A(alpha);eps=A(miss);tilt=A(s)
    u=1-ph+ph*sum(A(w)*A(v)**(-tilt) for w,v in zip(pr,acts) if w>0)
    assert u<1
    cap=(eps.log()+tilt*a.log())/u.log()
    N=ceil(float(cap))
    if not cap<=N:N+=1
    tail=u**N*a**(-tilt)
    assert tail<=eps
    L=(1+(1-A(g)**2*(2*b).sin()**2).sqrt())/2
    d=(a*(1-eps)).sqrt()+((1-a)*eps).sqrt()
    bound=2*d.log()/L.log()
    Nlow=ceil(float(bound))
    assert L**(Nlow-1) > d*d and L**Nlow <= d*d
    return dict(height_m_s=height,phase_b=float(b),p_herald=float(ph),lower_independent_preparations=Nlow,
             sufficient_all_attempts=N,tilt=s,moment=str(u),failure_bound=str(tail),
             mean_upper=float(x['upper_mean_successful_rounds']/float(ph)))
def main():
    ob={}
    for name,g in [('g1.0',1.),('g0.5',.5),('g0.1',.1),('miss15',.5),('miss20',.5)]:
        ob[name]=[bounds(name,h,g) for h in (.01,.1,.54,1.,6.495,10.)]
    return dict(type='prospective bounds, every preparation counted, 180-bit Arb verification',
             sr_hz='429228066418007.008',accel=9.803,b_per_m_s=str(bf),alpha=.01,beta=.1,scenarios=ob)
if __name__=='__main__':print(json.dumps(main(),indent=2))
