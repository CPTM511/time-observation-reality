"""Dimensionless illustrative homogeneous backgrounds. All transfer functions assume flat space."""
import numpy as np
from scipy.optimize import minimize_scalar
from scipy.stats import chi2
from scipy.integrate import quad
from bao_data import read
from numpy.polynomial.legendre import leggauss
import json
def estimate(y,V,g):
    c=np.linalg.cholesky(V)
    gy,gg=np.linalg.solve(c,y),np.linalg.solve(c,g)
    S=(gg@gy)/(gg@gg)
    return S,np.dot(S*gg-gy,S*gg-gy),gg@gg
def curve(z,E,bgs=False,order=48):
    zz=np.r_[.295,z] if bgs else z
    a=1/(1+zz); b=np.r_[1,a[:-1]]
    x,w=leggauss(order)
    v=(a+b)[:,None]/2+(b-a)[:,None]*x/2
    h=a**2/np.sqrt(E(a))
    m=np.cumsum((b-a)/2*((E(v)**(-.5))@w))
    t=np.cumsum((b-a)/2*((v*E(v)**(-.5))@w))
    y=np.c_[m,h].reshape(-1)
    if bgs:y=np.r_[(m[0]*m[0]*h[0]*zz[0])**(1/3),y[2:]]
    return y,float(t[-1]-t[int(bgs)])
def signal(z,gamma,gas,bgs=False,order=48):
    w=sum(x for _,x in gas)
    assert np.isclose(w,1)
    def E(a):return gamma*a**4+(1-gamma)*sum(x*np.sqrt((1-p)+p*a**2) for p,x in gas)
    return curve(z,E,bgs,order)
def report(z,y,V,g,t,cover=.95):
    S,v,h=estimate(y,V,g)
    radius=chi2.ppf(cover,len(y))-v
    result=dict(c_over_rdH0=S,chi2=v,t=t*S,chi2_max=radius+v,conditional_sd=1/np.sqrt(h),
                prediction=(S*g).tolist())
    if radius>=0:
        d=np.sqrt(radius/h)
        result.update(S_limits=[S-d,S+d],T_limits=[t*(S-d),t*(S+d)])
    return result
def fit(source='raw',bgs=False,gas=((1.,1.),),const=False,cut=None):
    z,y,V=read(source,bgs,cut)
    def f(w,final=False):
        if const:
            g,t=curve(z,lambda a:a**(2-2*w),bgs)
        else:g,t=signal(z,w,gas,bgs)
        if final:return report(z,y,V,g,t)
        return estimate(y,V,g)[1]
    lo,hi=(-1,2) if const else (0,1)
    s=minimize_scalar(f,bounds=(lo,hi),method="bounded",options={"xatol":1.e-13})
    assert s.success
    p=min([s.x,lo,hi],key=f)
    return dict(parameter='q' if const else 'gamma',best=p,**f(p,True),edge_chi2=[f(lo),f(hi)])
def sample():
    z,y,V=read()
    P=[0.01,.25,.50,.75,.95,.995,.99999]
    payload=[]
    for eps in (0.0001,.001,.005,.01,.03,.05,.1):
        gas=[(u,eps/6) for u in P[:-1]]+[(P[-1],1-eps)]
        out=fit(gas=gas)
        fix=report(z,y,V,*signal(z,.70,gas))
        payload.append(dict(eps=eps,best=out['best'],chi2=out['chi2'],fixed=fix))
    return dict(type='observed 12-vector compared with flat backgrounds and exploratory positive gas spectra',
            lcdm=fit(),gas_dust_no_lambda=fit()['edge_chi2'][0],q=fit(const=True),iso=fit(bgs=True),
            rounded=fit(source='rounded'),cut=fit(cut=5),spectrum=P,screen=payload)
if __name__=='__main__':print(json.dumps(sample(),indent=2))
