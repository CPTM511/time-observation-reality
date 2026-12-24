"""Post-hoc comparison with Herold et al., G21. Fixed independent biases on
each projected mean. Supremum tails here are over a specified directional scan.
"""
import json
from bao_data import read
from scipy.stats import norm
from scipy.special import ndtr, log_ndtr
from scipy.integrate import quad
from scipy.optimize import brentq
import numpy as np, math
def scan(d,iso,ref='raw',cut=6):
    z,y,S=read(ref,iso,cut)
    C=np.zeros((len(z),len(y)))
    a=(.295*np.log1p(.295)**2/1.295)**(1/3)
    for i,t in enumerate(z):
        if iso:C[i,[0,2*i+2]]=[-1-d,(1-d)*a*(1+t)]
        else:C[i,[2*i,2*i+1]]=[-1-d,(1-d)*np.log1p(t)*(1+t)]
    C/=np.diag(C@S@C.T)[:,None]**.5
    scores=C@y;V=C@S@C.T
    if iso:
        rho=-C[:,0]*S[0,0]**.5
        assert np.allclose(V,np.outer(rho,rho)+np.diag(1-rho**2))
        def upper(t):
            f=lambda h: -math.expm1(log_ndtr((t-rho*h)/np.sqrt(1-rho**2)).sum())*math.exp(-h*h/2)/math.sqrt(2*math.pi)
            p,e=quad(f,-12.,12.,epsabs=2e-14,epsrel=2e-13,limit=500)
            return p,e+2*norm.sf(12)
    else:
        assert np.allclose(V,np.eye(len(z)))
        upper=lambda t:(-np.expm1(len(z)*log_ndtr(t)),0.)
    th=brentq(lambda t:upper(t)[0]-.05,0,6)
    peak=max(scores);p,error=upper(peak)
    return dict(delta=d,scores=scores.tolist(),winner=z[np.argmax(scores)],peak=peak,threshold=th,
        p=p,quadrature_est_error=error,sigma=norm.isf(p),Bonferroni=min(1.,len(z)*norm.sf(peak)))
def main():
    out={}
    for iso in [False,True]:
        name='BGS' if iso else 'AP'
        delta=brentq(lambda d:scan(d,iso)['p']-.05,0,.1)
        out[name]=dict(raw=[scan(d,iso) for d in [0.,.005,.01,.02,delta]],rounded=scan(0,iso,'rounded'),critical_bias=delta,first3_raw=scan(0,iso,'raw',3),first3_table=scan(0,iso,'rounded',3))
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()
