"""Observed and expected shape sensitivity under a shared unknown contrast.
Use exact conditional normalisation on recorded positions. kappa=1/tau, tau in 10^15 s."""
from na_fit import *
from scipy.optimize import minimize_scalar
def predicted(v,g):
    return n[:,None]*expected(1+getx(v)@g)/41
def distance(mu,nu):
    k=mu*np.log(mu/nu)+nu-mu
    return k.sum()
def trial(st,inf=False):
    return st.get('ll')
def sweep(tau,length=10.,mono=False,text=False,gfixed=None):
    law=grid(mono=mono)
    opt=BRANCH if text else {}
    t,vis=rate_table(np.r_[np.inf,tau],length=length,nz=1201 if length<=3 else 200,zmax=10. if length<=3 else 8.,law=law,**opt)
    V=np.abs(vis[idx])
    ref=V[:,0]
    if gfixed is None:g0=fit(ref)
    else:g0=gfixed
    mu0=predicted(ref,g0)
    ll0=evalv(ref,fit(ref)).sum()
    result=[]
    for j,q in enumerate(tau):
        v=V[:,j+1]
        gh=fit(v)
        target=fit(v,yobs=mu0)
        mua=predicted(v,target)
        mub=predicted(v,g0)
        train=fit(v,odd)
        test=evalv(v,train,even)
        counts_per=np.linalg.norm(v[:,None]*target-ref[:,None]*g0,axis=1)
        F=expected(1+getx(v)@target)
        rel=(mu0-mua)/mua
        logratio=np.log(mu0/mua)
        varnull=(mu0*logratio**2).sum()-np.sum((mu0*logratio).sum(axis=1)**2/n)
        result.append(dict(tau=q,scale=norm(gh),phase=np.arctan2(gh[1],gh[0]),ll=evalv(v,gh).sum()-ll0,
                           odd_scale=norm(train),test=test.sum(),alt_scale=norm(target),fixed_kl=distance(mu0,mub),kl=distance(mu0,mua),rev=distance(mua,mu0),nullsd=np.sqrt(max(0,varnull)),
                           max_amp_delta=max(counts_per),max_rel_shape=np.max(abs(rel)),bias=np.sum((y-mu0)*logratio)))
    return dict(g0=g0,ll0=ll0,values=result)
def informations():
    m,v,w=grid()
    s=signal(1,m,v)*w
    T=signal(0,m,v)@w
    rate=clock(1,m,v)
    R=2*s/T[:,None]
    V=R.sum(axis=1)[idx]
    a=R@rate
    dr=-a[idx]
    b=fit(V)
    mu=predicted(V,b)
    G=1+getx(V)@b
    def score(grad):
        D=grad/G
        U=D-(D*mu).sum(axis=1,keepdims=True)/n[:,None]
        return (U*np.sqrt(mu)).ravel()
    target=score(getx(dr)@b)
    cols=[]
    results=[]
    def compute(tag):
        if not cols:return dict(name=tag,rank=0,info=target@target)
        X=np.array(cols).T
        h,_,rank,_=np.linalg.lstsq(X/np.linalg.norm(X,axis=0),target,rcond=1.e-9)
        h/=np.linalg.norm(X,axis=0)
        e=target-X@h
        return dict(name=tag,rank=rank,info=e@e,h=h)
    results.append(compute('fixed'))
    cols.extend([score(getx(V)[:,:,j]) for j in [0,1]])
    results.append(compute('gain_phase'))
    def deriv(z,fn,step=.0001):
        f=lambda a:fn(a)[1]
        return (f(z+step)-f(z-step))/(2*step)
    for tag,z,fn in [('alpha',4.45,lambda a:transmission_vis(alpha=a)),('abslevel',1.,lambda a:transmission_vis(abslevel=a)),('waist2',540.,lambda a:transmission_vis(waist=[560.,a,575.])),('mean',158.,lambda a:transmission_vis(law=grid(mean=a))),('sd',9.,lambda a:transmission_vis(law=grid(sd=a)))]:
        e=deriv(z,fn)
        d=deriv(z,fn,.00002)
        assert np.max(abs(d-e))<1.e-6
        cols.append(score(getx(e)@b))
        results.append(compute('add_'+tag))
    for j in range(len(powerset)):
        subset=idx==j
        if np.sum(V[subset]):cols.append(score(getx(V*subset)@b))
    results.append(compute('power_gains'))
    return results
def local_sign(opts,law):
    m,v,w=law
    p=np.array([[61.62,37.966,67.86]])
    T=signal(0,m,v,power=p,**opts)@w
    B=(2*signal(1,m,v,power=p,**opts)*w/T[:,None])[0]
    A=clock(1,m,v)
    def f(k):return B@np.exp(-k*A)
    best=minimize_scalar(lambda x:-f(x),bounds=(0.,3.),method='bounded',options={'xatol':1.e-10})
    k=max([best.x,0.,3.],key=f)
    return dict(V=f(0),V10=f(.1),slope=-B@A,pos=B.clip(min=0).sum(),neg=B.clip(max=0).sum(),Dpos=B.clip(min=0)@A,Dneg=B.clip(max=0)@A,k=k,Vbest=f(k))
if __name__=='__main__':
    t=[.1,.5,1.,1.5,2.,2.5,2.84,3.,4.,5.,8.,10.,20.,50.,100.,1000.]
    sign={f'{key}_{name}':local_sign(opts,law) for key,opts in [('script',{}),('text',BRANCH)] for name,law in [('rule',grid()),('continuous',grid(mode='integral',inter=12,nv=91)),('raw',grid(inter=1))]}
    raw=sweep(t)
    ti=np.geomspace(.1,100.,375)
    continuous=sweep(ti)
    emit(dict(primary=raw,text=sweep(t,text=True),mono=sweep(t,mono=True,gfixed=pair(-2.48,.68)),continuous=continuous,
              lengths={str(k):sweep([1.,2.84,10.],length=k) for k in [1.,3.,5.,7.,10.,15.,20.,30.,50.,100.,300.]},
              Fisher=informations(),sign=sign))
