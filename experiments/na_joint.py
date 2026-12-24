"""Joint sensitivity of transmission and shape, using synthetic means only.
Fixed nominal source at k=0 vs k=1/2.84. No raw position counts enter residuals
after choosing the nominal first harmonic amplitude and phase.
"""
from na_ident import *
from scipy.special import xlogy
def kls(u,v):
    r=(v-u)/u
    return np.sum(u*(r-np.log1p(r)))
def shadow(text=False,nh=1,cal='ideal'):
    m,v,w=grid()
    opts=BRANCH if text else {}
    U=2*signal(1,m,v,**opts)@w/(signal(0,m,v,**opts)@w)
    g=fit(U[idx])
    phi=np.arctan2(g[1],g[0])
    ell=np.arange(1,nh+1)
    z=ell[:,None,None]*(angles[None,:,:]+phi)
    B=np.vstack([np.ones((1,*x.shape)),2*np.cos(z)])
    rates=np.array([clock(k,m,v,nz=451,zmax=10.) for k in range(nh+1)])
    original=np.array([signal(k,m,v,**opts) for k in range(nh+1)])
    gauss=np.arange(nh+1)**2
    def obs(h,a,blank=False):
        harmonic=a**gauss
        if blank and cal=='compound':
            # Additional mass-independent compound shift in the k=0 experiment
            rate0=np.array([clock(k,np.array([171.]),np.array([158.]),nz=451,zmax=10.)[0] for k in range(nh+1)])
            g1=a*np.exp(rate0[1]/2.84)
            assert g1<1.
            harmonic=g1**gauss * np.exp(-rate0/2.84)
        return np.sum(h[:,idx,None]*harmonic[:,None,None]*B,axis=0)*full[:,None]
    mu=obs(original@w,norm(g),True)
    assert np.min(mu)>0.
    atten=np.exp(-rates/2.84)
    centre=(m-w@m)/14.66
    spread=(v-158)/9
    @lru_cache(maxsize=6)
    def shifted(a):
        return original if a==0 else np.array([signal(k,m,v,abslevel=1.+a,**opts) for k in range(nh+1)])
    def residual(param,detail=False):
        dm,dv,lngain,scale,absorb=param
        P=w*np.exp(dm*centre+dv*spread)
        P=P/P.sum()
        h=shifted(absorb)
        t=np.sum(h*atten[:,None,:]*P,axis=2)
        nu=obs(t,lngain)*scale
        if not detail:return ((nu-mu)/np.sqrt(mu)).ravel()
        kl=kls(mu,nu)
        b=full[:,None]
        norm=nu/nu.sum(axis=1,keepdims=True)*mu.sum(axis=1,keepdims=True)
        return dict(kp=kl,kb=kl+kls(b-mu,b-nu),kt=kls(mu.sum(axis=1),nu.sum(axis=1)),ks=kls(mu,norm),maxr=np.max(abs(nu/mu-1)),
                    tv=.5*np.sum(abs(P-w)),m=mean_std(m,P),v=mean_std(v,P),param=param,t0=mu.sum(),t1=nu.sum())
    out={}
    cases=[[2],[0,1,2],[0,1,2,3]]
    if nh<=2 or cal=='compound':cases+=[[0,1,2,3,4]]
    for key in cases:
        def lift(param):
            init=np.array([0.,0.,.945,1.,0.])
            init[key]=param
            return init
        def dev(p):return residual(lift(p))
        initial=np.array([.05,-.02,norm(g)*1.404,1.0066,0.])[key]
        low=np.array([-.1,-.1,0.,.98,-.015])[key]
        high=np.array([.1,.1,1.,1.02,.015])[key]
        res=so.least_squares(dev,initial,bounds=(low,high),max_nfev=18,ftol=1.e-10,xtol=1.e-10)
        param=lift(res.x)
        round5=np.round(param,5)
        out[str(len(key))]=dict(**residual(param,True),ans=res.success,grad=res.optimality,evals=res.nfev,coarse=residual(round5,True))
    return dict(g0=norm(g),phi=phi,by=out)
if __name__=="__main__":emit({**{str(k):shadow(False,k) for k in (1,2,6)},"poisson6":shadow(False,6,"compound")})
