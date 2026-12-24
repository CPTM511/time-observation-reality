"""Reconstruct inclination quantiles for one posterior under a distance substitution.
Check the amplitude-ratio derivation using a second D integral, no extra detections.
"""
import gw_ratio as r
import numpy as np,json
from scipy.integrate import quad
from scipy.special import ndtr
from scipy.optimize import brentq
def go(key):
    g,c,a=r.load(key)
    j=np.rad2deg(np.arccos(c))
    ix=np.argsort(j)
    w=g**(-2)*np.exp(-.5*((g-40.7)/2.36)**2)
    a=np.cumsum(w[ix])/w.sum()
    q=j[ix][np.searchsorted(a,[.05,.5,.95])]
    # second, direct integration of the marginal likelihood on the distance-ratio scale
    em=np.exp((33.05-25)*r.K)
    sig=np.hypot(.08,.1)*r.K
    def like(x):
        d=g/x
        h=np.exp(-.5*(np.log(d/em)/sig)**2)/d
        return np.sum(h/(x*x*g*g))
    denom=quad(like,.25,4,epsabs=1e-13,points=[.5,.9,1.2])[0]
    quant=[brentq(lambda x:quad(like,.25,x,epsabs=1e-13)[0]/denom-y,.25,4)for y in [.05,.5,.95]]
    base=r.model(g)
    dist=max(abs(np.array(quant)-base['quantiles']))
    assert dist<5e-9
    return dict(key=key,angles=q.tolist(),ess=r.ess(w),error=dist,ratio=quant)
if __name__=='__main__':print(json.dumps([go(k) for k in r.hashes]))
