"""Fit additive optical lengths without a designated pair or its gradients.
Two independent modes, equal c=1. Single-mode control c=2.
The forward data and truth are prepared separately from fit()."""
from itertools import combinations
from math import sqrt
import numpy as np
from scipy.optimize import least_squares
from thermal import observations
from microscopic import cutpoints,write
from scattering import clocks,require
pairs=np.array(list(combinations(range(6),2)))
def lc(x):
    return np.logaddexp(x,-x)-np.log(2)
def make(m,profile,r):
    points=cutpoints(m)
    cache={}
    def read(p,t,full):
        delta,scale=p
        if (p,t,full)not in cache:
            d=observations(m,delta,t/scale,points,full)
            cache[p,t,full]=np.array([d[0],d[2]])if full else d
        return cache[p,t,full]
    inputs=[]
    for j in [1,2,4]:
        t=j*r
        inputs.append(sum(read(p,t,True)for p in profile))
    data=[]
    for a,b in pairs:
        data.append(3*np.diff(np.array([[z[0,a,b],z[1,a,b],z[1,b,a]]for z in inputs]),axis=0))
    independent=3*sum(read(p,2*sqrt(2)*r,False)-read(p,sqrt(2)*r,False)for p in profile)
    # If H is globally multiplied by s, the local dimer clock speeds scale by s
    # and the propagation times by its inverse. Their product is unchanged.
    refs=np.array([clocks(m,p[0],points)[1]for p in profile])
    return np.array(data),independent,refs
def path(rows):
    return np.array([[int(a<=j<b)for j in range(5)]for a,b in rows],float)

def fit(rows,data,missing,count):
    """Only training edges, no times, no physical profiles or temperatures.
    The unseen indices specify which optical path is requested.
    """
    B=path(rows)
    target=data[:,:,0].T
    mean=np.maximum(.001,np.linalg.lstsq(B,np.arccosh(np.exp(target[0]/2)),rcond=None)[0])
    def terms(par):
        X=B@par.reshape(count,-1).T
        return X.T
    def residual(par):
        X=terms(par)
        return np.r_[2/count*np.sum(lc(X),axis=0)-target[0],2/count*np.sum(lc(2*X),axis=0)-target[1]]
    def jac(par):
        X=terms(par)
        return (2/count)*np.vstack([np.hstack([z[:,None]*B for z in s*np.tanh(s*X)]) for s in (1,2)])
    starts=[mean]
    if count==2:
        starts=[np.r_[mean*(1-t),mean*(1+t)]for t in
                [.23,np.array([.28,.08,-.32,-.16,.3]),np.array([.3,.1,-.2,-.23,-.05])]]
    opt=min([least_squares(residual,x,jac=jac,bounds=(1e-7,np.inf),gtol=1e-12,
                    xtol=1e-12,ftol=1e-12,max_nfev=600)for x in starts],key=lambda r:r.cost)
    X=terms(opt.x)
    inc=opt.x.reshape(count,5)
    if count==2 and np.sum(inc[0])>np.sum(inc[1]):inc=inc[::-1];X=X[::-1]
    deriv=[];cond=[]
    for i in range(6):
        mask=np.any(rows==i,axis=1)
        side=np.where(rows[mask,0]==i,1,2)
        flux=2/count*np.vstack([s*np.tanh(s*X[:,mask].T) for s in (1,2)])
        vals=data[mask][np.arange(len(side)),:,side]*np.where(side==1,-1,1)[:,None]
        d,_,_,sing=np.linalg.lstsq(flux,vals.T.reshape(-1),rcond=None)
        deriv.append(d)
        cond.append(sing[-1]/sing[0])
    rho=np.array(deriv).T
    a,b=missing
    length=(inc@path([missing])[0])
    val=2/count*sum(lc(np.sqrt(2)*length))
    rates=rho[:,[a,b]]
    J=np.linalg.svd(opt.jac,compute_uv=False)
    status='ok'
    if not opt.success:status='solver'
    elif min(min(cond),J[-1]/J[0])<1e-8 or min(inc.flat)<1.001e-7:status='degenerate'
    elif min(rho.flat)<=0:status='slope'
    time=2*length[:,None]/rates if status=='ok'else np.full((count,2),np.nan)
    return time,val,np.linalg.norm(opt.fun),min(cond),J[-1]/J[0],status,length
def run():
    tab=[];summary=[];dataout=[]
    for label,profiles in [('main',((0.,1.),(.55,1.))),('close',((.22,1.),(.47,1.))),
        ('equal',((.35,1.),(.35,1.))),('cross',((0.,.83),(.55,1.)))]:
        for m in [16,32,64]:
            for r in [.15,.3,.6]:
                data,independent,refs=make(m,profiles,r)
                cfg=dict(family=label,m=m,temp=r)
                for j,(a,b) in enumerate(pairs):
                    dataout.append({**cfg,'a':a,'b':b,**{f'q{s}_{k}':data[j,s,k] for s in range(2)for k in range(3)},
                        'unseen':independent[a,b]})
                for count in (1,2):
                    sub=[];target=[];est=[];pe=[]
                    for j,(a,b) in enumerate(pairs):
                        keep=np.arange(len(pairs))!=j
                        require((a,b)not in map(tuple,pairs[keep]),'leak')
                        time,val,err,cond,sv,status,x=fit(pairs[keep],data[keep],(a,b),count)
                        truth=refs[:,[a,b],[b,a]]
                        target.append(truth)
                        estimate=time if count==2 else np.vstack((time,time))
                        est.append(estimate)
                        pe.append(abs(val-independent[a,b])/3)
                        sub.append({**cfg,'modes':count,'a':a,'b':b,'status':status,'fit_error':err,
                            'condition_ratio':cond,'jacobian_ratio':sv,'estimate1':estimate[0,0],
                            'estimate2':estimate[1,0],'rev1':estimate[0,1],'rev2':estimate[1,1],
                            'true1':truth[0,0],'true2':truth[1,0],'trueback1':truth[0,1],'trueback2':truth[1,1],
                            'forecast_validation':val/3,'withheld_entropy':independent[a,b]/3,'abs_validation':pe[-1]})
                    # A single global label choice per sweep, never per edge.
                    e=np.array(est)
                    t=np.array(target)
                    left=np.max(abs(e/t-1),axis=(1,2))
                    right=np.max(abs(e[:,::-1,:]/t-1),axis=(1,2))
                    flip=np.nansum(right)<np.nansum(left)
                    errs=right if flip else left
                    for z,y in zip(sub,errs):z.update(flip=int(flip),max_rel=y)
                    tab+=sub
                    summary.append({**cfg,'modes':count,'flip':int(flip),'valid':sum(np.isfinite(errs)),
                        'under1':sum(errs<.01),'under5':sum(errs<.05),'worst':max(errs)if all(np.isfinite(errs))else np.inf,
                        'validation_mae':np.mean(pe),'validation_max':max(pe)})
                if m==64:print(summary[-1],flush=True)
    write('hidden',tab);write('hidden_summary',summary);write('hidden_input',dataout)
if __name__=='__main__':run()
