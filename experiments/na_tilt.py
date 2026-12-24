"""Can a mild change in the assumed mass/velocity population mimic a change in damping?
A controlled model misspecification exercise, not a claim about actual source calibration.
"""
from na_ident import *
def analyse(tau,opts,full=False):
    m,v,w=grid()
    t=signal(0,m,v,**opts)
    s=2*signal(1,m,v,**opts)
    A=clock(1,m,v)
    target=t@w
    V=(s@w/target)[idx]
    g=fit(abs(V))
    obs=predicted(abs(V),g)
    rate=A/tau
    def evaluate(p):
        p=p/p.sum()
        ratio=(t@p)/target
        ua=((s@(p*np.exp(-rate)))/(t@p))[idx]
        alt=fit(abs(ua),yobs=obs)
        ph=predicted(abs(ua),alt)
        raw=fit(abs(ua))
        val=evalv(abs(ua),raw).sum()-evalv(abs(V),g).sum()
        adj=ratio/ratio.mean()
        return dict(tv=.5*np.sum(abs(p-w)),density=summary(p/w),m=mean_std(m,p),v=mean_std(v,p),ratio=summary(ratio),
                    relT=summary(adj),scale=norm(alt),max_rel=np.max(abs(ph/obs-1)),kl=distance(obs,ph),empdiff=val)
    z=float(w@np.exp(rate))
    p=w*np.exp(rate)/z
    nm=len(np.unique(m))
    nv=len(np.unique(v))
    pv=p.reshape(nm,nv)
    independent=np.outer(pv.sum(1),pv.sum(0)).ravel()
    q=dict(fixed=evaluate(w),tilt=evaluate(p),ind=evaluate(independent),Z=z,amplification=norm(g)*z,
           gain_with_drift=summary(norm(g)*z*(t@p)/target))
    if full:
        # a separable Gaussian speed change, no shift of the mass nodes
        for dm,dv,tag in [(1.,0.,'monly'),(0.,1.,'vonly'),(1.,1.,'mplusv')]:
            b=(m-m@w)/14.66
            c=(v-158.)/9.
            def obj(co):
                prob=w*np.exp(co[0]*b*dm+co[1]*c*dv)
                return evaluate(prob)['kl']
            opt=so.minimize(obj,[.05,-.02],bounds=[(-.1,.1),(-.1,.1)],method='Nelder-Mead',options={'xatol':2.e-7,'fatol':1.e-8})
            a=opt.x
            q[tag]=dict(a=a,ok=opt.success,**evaluate(w*np.exp(a[0]*b*dm+a[1]*c*dv)))
    return q
if __name__=='__main__':emit({tag:{str(t):analyse(t,opt,t==2.84) for t in [1.,2.,2.5,2.84,3.,5.,10.]} for tag,opt in [('script',{}),('text',BRANCH)]})
