"""Real data with conditional kinematic envelopes. No multiplication of overlapping posteriors.
Computes amounts of a baseline posterior that pass a necessary test. Not a jet likelihood.
"""
import math,json
import numpy as np
from scipy.special import ndtr, xlogy
from scipy.optimize import brentq
from scipy.integrate import quad
import gw_ratio as G
from jet_input import mas
z=.0098
# Mpc*(mas converted to radians) per light-day, using exact AU.
unit=mas*(648000e6/math.pi)*149597870700/(299792458*86400)/(1+z)
day1,day2=74.7,230.25
def H(x):return float(-xlogy(x,x)-xlogy(1-x,1-x))/math.log(2)
def motion(mas_east,dist,theta,opening=0):
    angle=math.radians(max(0,theta-opening))
    t=dist*mas_east*unit
    r=(t*math.tan(angle/2)-(day2-day1))/day1
    rho=max(0,r)
    return dict(a=theta,app=t/(day2-day1),mass=rho,information=1-H((1+rho)/2) if rho<=1 else None)
def scenario(g,c,mas_east,opening=0,rho=0,t=day1,end=day2,form='track',mu=33.05):
    # pass if observed displacement (or conservative lower endpoint) can be realized
    # Delta y <= (end-t+t*rho)*cot((theta-opening)/2)
    a=np.arccos(abs(c))
    if form=='a0':
        # offset measured from launch, time span end
        t=0
    W=(end-t+t*rho)
    cut=g*(mas_east*unit/W)*np.tan(.5*np.maximum(0,a-np.deg2rad(opening)))
    if form=='jet27':
        cut=g*a/(.45*41) # 0.25 < D theta /41 < 0.45 for one historical approximation
    floor=np.maximum(.25,cut)
    roof=np.clip(g*a/(.25*41),.25,4.) if form=='jet27' else np.full(len(g),4.)
    lo=np.minimum(np.log(floor),np.log(roof))
    hi=np.log(roof)
    sig=np.hypot(.08,.1)*G.K
    w=g**(-3)
    v=np.log(g)-(mu-25)*G.K
    def cdf(array):return ndtr((array-v)/sig)
    low=cdf(lo);high=cdf(hi)
    prob=w@(high-low)
    denom=w@(cdf(G.lim)-cdf(-G.lim))
    q=lambda x:w@(cdf(np.clip(x,lo,hi))-low)/prob
    quantiles=[float(np.exp(brentq(lambda x:q(x)-p,-G.lim,G.lim)))for p in (.05,.5,.95)]
    def kernel(R):
        weights=w*np.exp(-.5*((np.log(R)-v)/sig)**2)
        good=(R>=floor)&(R<=roof)
        wg=weights*good
        return [float(R),float(wg.sum()/weights.sum()),G.ess(wg) if np.any(wg>0) else 0]
    return dict(proportion=float(prob/denom),pass_quantiles=quantiles,retained_ess=G.ess(w*(high-low)),
        check=[kernel(r)for r in [.5,.7,.8,.9,1.,1.1,1.2]],constants=[mas_east,opening,rho,t,end,form])
def check(g):
    # Reference construction: integrate normal SBF likelihood in D, with each sampled
    # GW point g contributing at R=g/D; truncated at logR limits. Adaptive quad per D.
    sig=np.hypot(.08,.1)*G.K
    d0=np.exp(8.05*G.K)
    def f(D):return np.exp(-.5*(np.log(D/d0)/sig)**2)/D
    x=np.linspace(.25,4,8)
    # Choose a representative subset for independent real-line quadrature.
    s=np.sort(g)[::43]; w=s**(-3)
    out=G.model(s)
    off=[]
    for R,t in zip(out['quantiles'],[.05,.5,.95]):
        def mass(hi):
            vals=[quad(f,a/hi,a*4,epsabs=1e-13,epsrel=1e-11,points=[d0] if a/hi<d0<a*4 else None)[0] for a in s]
            return float(w@np.array(vals))
        off.append(mass(R)/mass(4)-t)
    assert max(abs(z)for z in off)<2e-10
    return dict(samples=len(s),quadrature_errors=off)
def allcases(tag,dm,err):
    g,c,_=G.load(tag)
    obs={
      'profile':dm,'minus1':dm-err,'minus2':dm-2*err,'plus2':dm+2*err,
      'paper29':2.67,'paper29minus2':2.67-2*np.hypot(.19,.21)}
    res={k: scenario(g,c,d)for k,d in obs.items()}
    for k in ('profile','minus2'):
        for a in (0,5,10,20):
            for r in (0,.25,.5,1):
                res[k+'_%d_%g'%(a,r)]=scenario(g,c,obs[k],a,r)
    for a in (0,5,10,20):
        for ky,d,t in [('s75',2.41,74.7),('s230',5.07,230.25),('s75down',2.41-2*.38,74.7),('s230down',5.07-2*.40,230.25)]:
            res[ky+'_'+str(a)]=scenario(g,c,d,a,end=t,form='a0')
    res['legacy']=scenario(g,c,0,form='jet27')
    return dict(data=tag,quadrature=check(g),scenarios=res)
def report(dm,e):
    return dict(input=[dm,e,unit],orientation=[dict(mas=d,dist=40.7,items=[motion(d,40.7,a) for a in (15,20,25,27,30,32,35,40,45)])for d in (dm,dm-2*e,2.67)],sets=[allcases(tag,dm,e)for tag in G.hashes])
if __name__=='__main__':
    import sys
    if len(sys.argv)>1 and sys.argv[1]=='literature':print(json.dumps(report(2.67,np.hypot(.19,.21)),allow_nan=False))
    else:
        main=json.load(open("jet_fit.json"))['displacement']
        print(json.dumps(report(main['east'],main['error']),allow_nan=False))
