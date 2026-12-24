"""VLBI U28 visibility-domain profile fits for an unresolved point, conditional on calibrated data.
No new calibration or attempt to reproduce the structured-jet posterior of Gourdji et al.
"""
import json, math
import numpy as np
from numpy import exp
from scipy.optimize import minimize,brentq
from jet_input import uv,mas
import hashlib

def select(a,mode="I",mask=None):
    if mask is None:mask=slice(None)
    Y,W=a['Y'][mask],a['W'][mask]
    if mode=="I":
        y=Y.mean(1);w=4/(1/W).sum(1)
    elif mode=="all":
        y=(Y*W).sum(1)/W.sum(1);w=W.sum(1)
    elif mode=="uniform":
        y=Y.mean(1);w=np.ones(len(Y))
    else:y=Y[:,int(mode)];w=W[:,int(mode)]
    return a['K'][mask],y,w
def score(K,y,w):
    # AIPS sign convention checked with published HSA absolute positions.
    v=w*y/w.sum()
    def ge(s):
        r=v*np.exp(-1j*(K@s))
        return -r.real.sum(),-(r.imag@K)
    return ge
def coarse(K,y,w,mid):
    # global grid of specified local field, followed by continuous refinement.
    x=np.arange(-10,1.001,.25)-mid[0];v=np.arange(-5,4.001,.25)-mid[1]
    s=np.zeros((len(x),len(v)))
    a=w*y/w.sum()
    for j in range(0,len(w),10000):
        k=K[j:j+10000]
        s+=np.real((np.exp(-1j*np.outer(x,k[:,0]))*a[j:j+10000][None,:])@np.exp(-1j*np.outer(k[:,1],v)))
    i,j=np.unravel_index(np.argmax(s),s.shape)
    return np.array([x[i],v[j]]),[x+mid[0],v+mid[1],s]
def lookup(K,y,w,init,mid,box=1.4):
    f=score(K,y,w)
    fit=minimize(f,init,jac=True,method='L-BFGS-B',bounds=[(u-box,u+box) for u in init],
                 options={'ftol':1e-13,'gtol':1e-9,'maxiter':300})
    val,d=f(fit.x)
    return [*(fit.x+mid),float(-val),float(np.linalg.norm(d)),int(len(w))]
def estimates(K,y,w,s,rows,return_matrix=False):
    # expected local Fisher and observed curvature, common residual scale.
    r=y*np.exp(-1j*(K@s))
    flux=w@r.real/w.sum()
    n=len(w)
    sigma2=w@(abs(r-flux)**2)/(2*n-3)
    fisher=(K.T*w)@K*flux**2
    obs=(K.T*(w*r.real))@K*flux
    assert np.linalg.eigvalsh(obs)[0]>0 and flux>0
    base=np.linalg.inv(fisher)*sigma2
    est=np.linalg.inv(obs)
    a=(w*r.imag*flux)[:,None]*K
    rv=np.column_stack([np.bincount(rows,weights=v) for v in a.T])
    robust=est@(rv.T@rv)@est
    if return_matrix:return robust
    out=dict(amp_error=math.sqrt(sigma2/w.sum()),chi_unit=sigma2,
         fisher=base.tolist(),curvature=(est*sigma2).tolist(),row_cov=robust.tolist(),
         fisher_se=np.sqrt(base.diagonal()).tolist(),obs_se=np.sqrt(est.diagonal()*sigma2).tolist(),
         grouped_se=np.sqrt(robust.diagonal()).tolist())
    return out
def mainfit(a,mid):
    K,y,w=select(a)
    init,grid=coarse(K,y,w,mid)
    en=lookup(K,y,w,init,mid);s=np.array(en[:2])-mid
    assert en[3]<1.e-3 and np.max(abs(s-init))<1
    e=estimates(K,y,w,s,a['row'])
    e.update(pos=en[:2],flux=en[2],grad=en[3],snr=en[2]/e['amp_error'],grid=[(x if x.ndim==1 else np.round(x,4)).tolist() for x in grid])
    return e
def subsets(a,base,mid):
    p=np.array(base['pos'])-mid
    def fit(mask=None,mode='I'):
        return lookup(*select(a,mode=mode,mask=mask),p,mid)
    days=np.unique(a['sub'])
    if len(days)==1:
        group=np.floor((a['t']-min(a['t']))/((max(a['t'])-min(a['t']))/3+1e-7)).astype(int)
        days=np.unique(group)
    else:group=a['sub']
    names={}
    for k in ('0','1','all','uniform'):names[k]=fit(mode=k)
    if a['nif']>1:
        for i in (0,1):
            m=(a['band']%2==i)
            if m.sum()>10:names['parity'+str(i)]=fit(m)
    for day in days:
        names['omit'+str(day)]=fit(group!=day)
        names['part'+str(day)]=fit(group==day)
    for lim in [40,70,100,130]:
        sel=np.linalg.norm(a['K'],axis=1)<(lim*1e6*2*math.pi*mas)
        if sel.sum()>100:names['short'+str(lim)]=fit(sel)
    return names
def analyze(i):
    a=uv(i)
    mid=np.array([(a['theta'][0]%360-197.4502875)*math.cos(math.radians(-23.3814972222)),a['theta'][1]+23.3814972222])*3600000
    m=mainfit(a,mid)
    t=subsets(a,m,mid)
    r=dict(sha256=a['sha'],total=a['n']*a['nif'],ng=a['n'],good=len(a['K']),pols=a['ns'],freq=np.unique(a['f']).tolist(),
        center=list(a['theta']),mid=mid.tolist(),jd=[min(a['t']),max(a['t'])],phase_error_bound=2*math.pi*max(abs(a['ww']))*(np.linalg.norm(mid)+15)**2*mas**2,
        fit=m,subsets=t)
    return r
def run():
    out=[analyze(i)for i in range(3)]
    a,b=[o['fit']for o in out[:2]]
    dx,dy=np.subtract(b['pos'],a['pos'])
    def errs(method):return np.sqrt(np.diag(np.add(a[method],b[method])))
    errorstat=errs('row_cov')
    error=np.hypot(errorstat,[np.sqrt(2)*.14,np.sqrt(2)*.49])
    diffs={}
    for k in out[0]['subsets'].keys()&out[1]['subsets'].keys():
        diffs[k]=np.subtract(out[1]['subsets'][k][:2],out[0]['subsets'][k][:2]).tolist()
    return dict(data=out,displacement=dict(east=dx,north=dy,error=error[0],errorN=error[1],both=error.tolist(),row=errorstat.tolist(),fisher=errs('fisher').tolist(),diagnostics=diffs))
if __name__=='__main__':print(json.dumps(run(),allow_nan=False,sort_keys=True))
