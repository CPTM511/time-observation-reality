"""Conditional amplitude-distance comparison using two LVC posterior files and Cantiello et al. SBF.
The samples are not new detections. Their distance prior is proportional to distance squared.
"""
from pathlib import Path
import json,hashlib,gzip
from math import log,sqrt,exp,pi
import numpy as np
from scipy.special import ndtr
from scipy.optimize import brentq,minimize_scalar
from scipy.integrate import quad

hashes={'low':'c641b776bc4a65fc101d84989b8f12597d2936031219c65d69a5c824d69c464a',
        'high':'619c3469e23a3fb324bc6f2cf12229c15cac907e424c2fc4f134294cdca4bb2c'}
K=log(10)/5;lim=log(4)
def load(key):
    f=Path('gw_'+key+'.dat.gz')
    assert hashlib.sha256(f.read_bytes()).hexdigest()==hashes[key]
    a=np.genfromtxt(f,names=True)
    assert np.isfinite(a.view(float)).all()
    assert len(a.dtype.names)==10 and a.dtype.names[:2]==('costheta_jn','luminosity_distance_Mpc')
    g=a['luminosity_distance_Mpc']
    c=a['costheta_jn']
    assert min(g)>0 and abs(c).max()<=1
    return g,c,a
def ess(w):
    return float(np.sum(w)**2/(w@w))
def model(g,mu=33.05,ms=np.hypot(.08,.1),bias=-3,tilt=0,lin=False,amp=0,full=False):
    center=log(40.7) if lin else (mu-25)*K
    sig=np.hypot(float(ms*K),amp)
    z=np.log(g)-center;w=g**bias;w=w/w.sum()
    def wt(x):
        if lin:
            D=g*np.exp(-x)
            return D*w*np.exp(-.5*((D-40.7)/2.36)**2)/2.36
        return np.exp(-.5*((x-z)/sig)**2)*w/sig
    def pdf(x):
        return float(wt(x).sum()/sqrt(2*pi))
    def cum(x):
        if lin:return float(w@ndtr((40.7-g*np.exp(-x))/2.36))
        return float((w*np.exp(tilt*z+.5*(tilt*sig)**2))@ndtr((x-z-tilt*sig**2)/sig))
    vals=np.linspace(-lim,lim,201)
    dens=np.array([pdf(x)for x in vals])
    i=np.argmax(dens)
    opt=minimize_scalar(lambda x:-pdf(x),bounds=(vals[i-1],vals[i+1]),method='bounded',options={'xatol':1.e-12})
    peak=opt.x
    bottom=cum(-lim);delta=cum(lim)-bottom
    cdf=lambda x:(cum(x)-bottom)/delta
    q=[exp(brentq(lambda x:cdf(x)-s,-lim,lim))for s in [.05,.5,.95]]
    out=dict(moment_prior_ess=ess(w),quantiles=q,ratio4=[u**4 for u in q],
        p_below_one=cdf(0),L1_rel=pdf(0)/(-opt.fun),mode_L=exp(peak),ess1=ess(wt(0)),ess_mode=ess(wt(peak)),
        prior_mass_outside=float(1-delta) if tilt==0 else None)
    if full:
        truth=quad(lambda x:pdf(x)*np.exp(tilt*x),-lim,lim,epsabs=1.e-10)[0]
        assert abs(truth-delta)<1.e-9
        out['table']=[(i/200, pdf(log(i/200))/(-opt.fun),ess(wt(log(i/200))))for i in range(70,311)]
        out['anchors']=[(r,pdf(log(r))/(-opt.fun),ess(wt(log(r))))for r in [.5,.7,.8,.9,1.,1.1,1.2,1.3,1.5,2**.25,2**(-.25)]]
        out['std_test']=dict(lt=cdf(-.0035),central=cdf(.0035)-cdf(-.0035))
    return out
def run(key):
    g,c,a=load(key)
    group={}
    for L,H in zip([0,.5,.75,.9,.95],[.5,.75,.9,.95,1.00001]):
        z=g[(abs(c)>=L)&(abs(c)<H)]
        if len(z)>1:group[L]=[len(z),*np.quantile(z,[.05,.5,.95])]
    opts=dict(main={},flat_R=dict(tilt=1),raw_ratio=dict(bias=0),statistical=dict(ms=.08),lower=dict(ms=.08,mu=32.95),
              upper=dict(ms=.08,mu=33.15),linear=dict(lin=True),jensen21=dict(mu=33.023,ms=np.hypot(.076,.09)),
              scatter10=dict(amp=.1),scatter30=dict(amp=.3))
    results={tag:model(g,full=tag in ['main','raw_ratio','linear','flat_R'],**args) for tag,args in opts.items()}
    splits=[]
    for i in range(8):
        ans=model(g[i::8])
        splits.append(ans['quantiles']+[ans['L1_rel']])
    H=np.array(splits)
    support=[np.quantile(g,[0,.05,.5,.95,1]).tolist(),np.quantile(c,[0,.05,.5,.95,1]).tolist()]
    return dict(key=key,sha256=hashes[key],count=len(g),distinct=len(np.unique(a)),support=support,
        spmax=float(max(abs(a['spin1']).max(),abs(a['spin2']).max())),
        corr=np.corrcoef(g,abs(c))[0,1],groups=group,
        versions=results,split_range=[H.min(0).tolist(),H.max(0).tolist()])
if __name__=='__main__':print(json.dumps([run(key) for key in hashes],allow_nan=False))
