"""Exploratory search for a curved-spacetime counterexample. Certify separately."""
import numpy as np
from scipy.optimize import minimize
import time,json
import sys
masks=np.array([m for m in range(64) if 2<=m.bit_count()<6])
inside=(masks[:,None]>>np.arange(6))&1
index,i,j=np.where(inside[:,:,None]>inside[:,None,:])
groups=[len(masks),6];n=sum(groups);l=groups[0]
def sample(seed=1,p=.2,r=3,pert=.05):
    rng=np.random.default_rng(seed)
    T=rng.uniform(-1.5,1.5,6)
    X=rng.normal(size=6);Y=rng.normal(size=6)
    v=-X**2/(1+np.exp(T))-Y**2/(1+np.exp(T*p))+rng.normal(size=6)*pert
    K=3000
    w=rng.uniform(-1.5,1.5,K)
    s=rng.normal(size=K)*1.1;t=rng.normal(size=K)*1.1
    for ix in [0,1,2]:
        s[ix*K//3:(ix+1)*K//3]/=3**ix;t[ix*K//3:(ix+1)*K//3]/=3**ix
    score=v[None,:]+(s[:,None]-X)**2/(np.exp(w[:,None])+np.exp(T))+(t[:,None]-Y)**2/(np.exp(w[:,None]*r)+np.exp(T*p))
    choices=[]
    for mask in inside:
        a=score[:,mask==1].max(axis=1)
        b=score[:,mask==0].min(axis=1)
        good=np.argsort(b-a)[::-1][:3]
        choices.append(rng.choice(good))
    w=w[choices]+rng.normal(size=l)*.01
    return np.r_[np.r_[w,T],np.r_[s[choices],X],np.r_[t[choices],Y],v]
def obj(y,p,r,margin=.01,ret=False):
    U,X,Y=y[:3*n].reshape(3,n);v=y[3*n:]
    a=np.exp(U);b=np.exp(U*np.r_[np.full(l,r),np.full(6,p)])
    u=a[:l,None]+a[l:];w=b[:l,None]+b[l:]
    x=X[:l,None]-X[l:];t=Y[:l,None]-Y[l:]
    dx=x/u;dt=t/w
    F=v[None,:]+x*dx+t*dt
    err=F[index,i]-F[index,j]+margin
    if ret:return (U,X,Y,v,a,b,F,err)
    e=np.maximum(err,0)
    D=np.bincount(index*6+i,e,l*6).reshape(l,6)-np.bincount(index*6+j,e,l*6).reshape(l,6)
    gx=2*D*dx;gy=2*D*dt
    d1=D*dx**2;d2=D*dt**2
    out=np.empty_like(y)
    out[:l]=-a[:l]*d1.sum(1)-r*b[:l]*d2.sum(1)
    out[l:n]=-a[l:]*d1.sum(0)-p*b[l:]*d2.sum(0)
    out[n:n+l]=gx.sum(1);out[n+l:2*n]=-gx.sum(0)
    out[2*n:2*n+l]=gy.sum(1);out[2*n+l:3*n]=-gy.sum(0)
    out[3*n:]=D.sum(0)
    return .5*float(e@e),out
def run(seed,p,r,pert,margin=.01,limit=2300):
    st=time.monotonic()
    y0=sample(seed,p,r,pert)
    res=minimize(obj,y0,args=(p,r,margin),method='L-BFGS-B',jac=True,bounds=[(-2,2)]*n+[(-4,4)]*(2*n+6),options={'maxiter':limit,'ftol':1.e-17,'gtol':1.e-12,'maxcor':24})
    U,X,Y,v,a,b,F,err=obj(res.x,p,r,margin,True)
    dt=round(time.monotonic()-st,3)
    print(seed,p,r,pert,margin,res.nit,'loss',float(res.fun),'bad',np.unique(index[err>=margin]).size,'worst',float(err.max()-margin),dt,file=sys.stderr,flush=True)
    return dict(seed=seed,p=p,r=r,pert=pert,margin=margin,limit=limit,y=res.x.tolist(),ok=bool(err.max()<margin))
if __name__=='__main__':
    trials=[(.2,3),(.25,1.8),(1,.16),(2,2),(.3,.3),(1,3.3),(3,.3),(.1,4)]
    first=int(sys.argv[1]) if len(sys.argv)>1 else 1
    for s in range(first,first+60):
        p,r=trials[(s-1)%len(trials)]
        z=run(s,p,r,[.075,.35,.2][s%3])
        if z['ok']:
            print(json.dumps(z));break
