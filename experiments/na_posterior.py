"""Recalculate the actual archive's fixed-calibration benchmark and conditional perturbations.
tau is in 10^15 s, length in nm. Fixed working likelihoods only.
"""
from na_fit import *
from scipy.integrate import cumulative_trapezoid as cumt
from scipy.special import logsumexp as lse
from scipy.optimize import minimize_scalar as ms
def prior(taus,length=10.):
    m=np.array([masslaw()[0].mean()])
    half=clock(1,m,np.array([158.]),length,point=True)[0]/2
    r=.25*np.exp(-4*half/taus)
    out=half/taus**2*np.sqrt(r/(np.sqrt(1-r)*(1+np.sqrt(1-r))))
    return out/out.max()
def reports(taus,logweights):
    f=np.exp(logweights-logweights.max())
    df=trweights(taus)
    a=df*f
    a/=a.sum()
    cdf=cumt(f,taus,initial=0)
    b=cdf/cdf[-1]
    quant=np.interp([.025,.05,.5,.95,.975],b,taus)
    delta=np.diff(taus)
    q=f*np.r_[delta,delta[-1]]
    index=np.searchsorted(q.cumsum(),.05*q.sum())
    return dict(mode=taus[f.argmax()],author=taus[index],idx=index,quant=quant,mean=taus@a,std=np.sqrt(a@(taus-a@taus)**2),f=f)
def statpost(*args):
    return {k:v for k,v in reports(*args).items() if k!='f'}
def llgrid(T,V,mode='bin',phase=-2.48):
    # Input V dimension power by tau. Separate brightness term and shape at each scan.
    unit=design@pair(phase)
    rows=[]
    for i,k in enumerate(idx):
        flux=1+unit[i,None,:]*V[k,:,None]
        a=np.log(flux)@y[i]
        if mode=='bin':
            a+=np.log1p(-T[k]*flux)@(full[i]-y[i])
        elif mode=='pois':
            a-=T[k]*full[i]*flux.sum(axis=1)
        elif mode=='conditional':
            a-=np.log(flux.mean(axis=1))*n[i]
        else: raise ValueError(mode)
        rows.append(a-a.max())
    return np.stack(rows)
def trace(tau,T,V,mode='bin',phase=-2.48,length=10.,fulltrace=False):
    v=abs(V)
    ll=llgrid(T,v,mode,phase)
    lp=np.log(prior(tau,length))
    out=reports(tau,ll.sum(axis=0)+lp)
    out['ll']=ll.sum(axis=0)-ll.sum(axis=0).max()
    if fulltrace:
        c=ll.cumsum(axis=0)
        out['course']=[statpost(tau,w+lp) for w in c]
    else:
        for k in ('ll','f'):out.pop(k)
    return out
def fixed_gain(tau,V,gain=1.,phase=-2.48,exponent=1.,law='Jeffreys',length=10.):
    ll=llgrid(None,abs(V)*gain,'conditional',phase).sum(axis=0)
    logprior=np.log(prior(tau,length)) if law=='Jeffreys' else -np.log(tau)
    return statpost(tau,exponent*ll+logprior)
def marginal_gain(tau,V,phase=-2.48,exponent=1.,law='Jeffreys',length=10.,degree=150):
    # phase fixed. Adaptive 1D quadrature by scan: for each tau use exact Gauss rule in gain
    # for p(g)=1 and p(g)=2g; stable even at high tau. Per-row likelihood via moments in g.
    u=design@pair(phase)
    phi=np.vstack((u.ravel(),)).ravel()
    Nterms=28
    g,a=sp.roots_legendre(degree)
    g=.5*g+.5
    S=np.array([((-1)**(k-1)/k)*(np.sum(y*u**k,axis=1)-n*u.mean(1)**k) for k in range(1,Nterms+1)])
    powers=np.arange(1,Nterms+1)
    C=np.sum(S[:,:,None]*abs(V[idx][None,:,:])**powers[:,None,None],axis=1)
    ll=(g[:,None]**powers)@C
    lp=np.log(prior(tau,length)) if law=='Jeffreys' else -np.log(tau)
    err=2*n.sum()*np.max(abs(V))**(Nterms+1)/((Nterms+1)*(1-np.max(abs(V))))
    return dict(uniform=statpost(tau,lse(exponent*ll+np.log(a[:,None]),axis=0)+lp),disk=statpost(tau,lse(exponent*ll+np.log((a*g)[:,None]),axis=0)+lp),termerr=err)
def run():
    tau=np.geomspace(.1,10,400)
    T,V=rate_table(tau)
    R=dict(taus=tau,author=trace(tau,T,V,fulltrace=True),prior=statpost(tau,np.log(prior(tau))))
    R.update({k:trace(tau,T,V,k) for k in ['pois','conditional']})
    tt,vv=rate_table(tau,**BRANCH)
    R['body']=trace(tau,tt,vv)
    R['body_cond']=trace(tau,tt,vv,'conditional')
    R['gains']={str(g):fixed_gain(tau,V,g) for g in [1.,.9,.85,.8,.79,.78,.75,.7,.68]}
    R['phase']={str(p):trace(tau,T,V,'bin',p)for p in [-2.23,-2.37,-2.50,-2.60,-2.73]}
    R['grid']={}
    for tag,law in [('default',None),('raw',grid(inter=1)),('full',grid(mode='integral',nv=61))]:
        t=np.geomspace(.1,10.,1501)
        a,b=rate_table(t,law=law)
        R['grid'][tag]=trace(t,a,b)
    R['uncert']={}
    for cap in [10.,100.,1000.]:
        t=np.geomspace(.1,cap,1801)
        a,b=rate_table(t)
        for law in ['Jeffreys','log']:
            q={}
            for pw in [1.,1./3.7]:
                args=dict(law=law,exponent=pw)
                q[str(pw)]=dict(marginal=marginal_gain(t,b,degree=480,**args),coarse=marginal_gain(t,b,degree=320,**args),fixed1=fixed_gain(t,b,**args),fixed78=fixed_gain(t,b,.78,**args),fixed68=fixed_gain(t,b,.68,**args))
            R['uncert'][f'{law}_{cap}']=q
    return R
if __name__=='__main__':emit(run())
