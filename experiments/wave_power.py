"""Search synthetic witnesses in power-law vacuum waves. Candidates must pass independent rational tests."""
from wave_seek import np,inside,masks,index,i,j,n,l,time,json,minimize,sys
def axes(U,r):
    a=np.exp(U)
    s=a.copy();s[l:]*=-1.
    y=1+s
    assert y.min()>0
    b=np.expm1(r*np.log1p(s));b[l:]*=-1.
    return a,b,r*a*y**(r-1)
def sample(seed=1,r=7,pert=.05):
    rng=np.random.default_rng(seed)
    T=rng.uniform(-3,-.01,6)
    X=rng.normal(size=6)*.65;Y=rng.normal(size=6)
    v=-X**2/(.205+np.exp(T))-Y**2/((1.205)**r-(1-np.exp(T))**r)+rng.normal(size=6)*pert
    K=5000
    w=rng.uniform(-3.7,.37,K)
    s=rng.normal(size=K)*.9;t=rng.normal(size=K)*1.6
    for ix in [0,1,2]:
        s[ix*K//3:(ix+1)*K//3]/=3**ix;t[ix*K//3:(ix+1)*K//3]/=3**ix
    score=v[None,:]+(s[:,None]-X)**2/(np.exp(w[:,None])+np.exp(T))+(t[:,None]-Y)**2/((1+np.exp(w[:,None]))**r-(1-np.exp(T))**r)
    choices=[]
    for mask in inside:
        a=score[:,mask==1].max(axis=1)
        b=score[:,mask==0].min(axis=1)
        good=np.argpartition(b-a,-6)[-6:]
        choices.append(rng.choice(good))
    w=w[choices]+rng.normal(size=l)*.01
    return np.r_[np.r_[w,T],np.r_[s[choices],X],np.r_[t[choices],Y],v]
def obj(y,r,margin=.01,ret=False):
    U,X,Y=y[:3*n].reshape(3,n);v=y[3*n:]
    a,b,slope=axes(U,r)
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
    out[:l]=-a[:l]*d1.sum(1)-slope[:l]*d2.sum(1)
    out[l:n]=-a[l:]*d1.sum(0)-slope[l:]*d2.sum(0)
    out[n:n+l]=gx.sum(1);out[n+l:2*n]=-gx.sum(0)
    out[2*n:2*n+l]=gy.sum(1);out[2*n+l:3*n]=-gy.sum(0)
    out[3*n:]=D.sum(0)
    return .5*float(e@e),out
def run(seed,r,pert,margin=.003,limit=3000):
    st=time.monotonic();y0=sample(seed,r,pert)
    res=minimize(obj,y0,args=(r,margin),method='L-BFGS-B',jac=True,bounds=[(-5.,.8)]*l+[(-5.,-.02)]*6+[(-4,4)]*(2*n+6),options={'maxiter':limit,'ftol':1.e-17,'gtol':1.e-12,'maxcor':24})
    U,X,Y,v,a,b,F,err=obj(res.x,r,margin,True);dt=round(time.monotonic()-st,3)
    print(seed,r,pert,margin,res.nit,'loss',float(res.fun),'bad',np.unique(index[err>=margin]).size,'worst',float(err.max()-margin),dt,file=sys.stderr,flush=True)
    return dict(seed=seed,r=r,pert=pert,margin=margin,limit=limit,y=res.x.tolist(),ok=bool(err.max()<margin))
if __name__=='__main__':
    trials=[7,7,7,13,4,17,12,5,9,7]
    first=int(sys.argv[1]) if len(sys.argv)>1 else 1
    for s in range(first,first+90):
        r=trials[(s-1)%len(trials)]
        z=run(s,r,[.075,.35,.2][s%3])
        if z['ok']:
            print(json.dumps(z));break
