"""Alternative shape models. All models compared with their own fitted phase and contrast."""
from na_fit import *
centred=(np.arange(41)-20)/20.
unit=(index-47.)/47.
def basis(Q,ell,variant):
    a=Q[:ell,idx]
    if variant=='abs':
        h=np.arange(1,ell+1)
        a=a*np.where(a[0]<0.,-1.,1.)**h[:,None]
    else:assert variant=='signed'
    return a
def fit_model(a,train=odd,test=even,noise='common',linear=False,rotate=False):
    orders=np.arange(1,len(a)+1)
    alpha=orders**2 if noise=='gauss' else np.ones_like(orders)
    def calculate(p,ii,grad=False):
        g,phi,b,dphi=p
        theta=angles[ii]+phi+unit[ii,None]*dphi
        F=orders[:,None,None]*theta
        A=(a[:,ii]*g**alpha[:,None])[:,:,None]
        v=A*np.cos(F)
        t=centred[None,:]
        v0=1.+np.sum(v,axis=0)
        u=v0*(1+b*t)
        value=scores(u,ii)
        if not grad:return value,u
        h=y[ii]/u-n[ii,None]/u.sum(axis=1,keepdims=True)
        dtheta=-(orders[:,None,None]*A*np.sin(F)).sum(axis=0)
        dg=((alpha[:,None,None]/g)*v).sum(axis=0)
        deriv=[dg*(1+b*t),dtheta*(1+b*t),v0*t,dtheta*(1+b*t)*unit[ii,None]]
        return -value.sum(),-np.array([(z*h).sum() for z in deriv])
    def one(start):
        return so.minimize(calculate,start,args=(train,True),jac=True,method="L-BFGS-B",
            bounds=[(1.e-7,1.),(None,None),(-.35,.35)if linear else(0,0),(-np.pi,np.pi) if rotate else (0,0)],
            options={'ftol':2.e-13,'gtol':1.e-6,'maxiter':280})
    q=fit(a[0],train)
    ang=np.arctan2(q[1],q[0])
    # In the rotating case use additional starts for opposite total slopes
    candidates=[one([norm(q),ang,0.,dphi]) for dphi in ([-2.2,-1.,0.,1.,2.2] if rotate else [0.])]
    res=min(candidates,key=lambda r:r.fun)
    # The optimizer often stops on rounding error in log probabilities. Solve the score
    # equations locally for all free coordinates and check the curvature explicitly.
    free=np.array([True,True,linear,rotate])
    def lift(x):
        a0=res.x.copy()
        a0[free]=x
        return a0
    def grad(x):return calculate(lift(x),train,True)[1][free]
    qstar=so.root(grad,res.x[free],tol=2.e-11)
    p=lift(qstar.x)
    assert 0.<p[0]<1. and abs(p[2])<.35 and abs(p[3])<np.pi
    hess=np.array([(grad(qstar.x+1.e-6*v)-grad(qstar.x-1.e-6*v))/.000002 for v in np.eye(free.sum())])
    ev=np.linalg.eigvalsh((hess+hess.T)/2)
    assert ev.min()>0 and max(abs(grad(qstar.x)))<1.e-6
    assert abs(calculate(p,train,True)[0]-res.fun)<1.e-5
    s,u=calculate(p,test)
    yhat=n[test,None]*expected(u)/41
    return dict(train=-calculate(p,train,True)[0],sum=s.sum(),fit=p,ev=ev,grad=grad(qstar.x),first_stage=res.success,attempts=[-r.fun for r in candidates],dev=2*np.sum(y[test]*np.log(y[test]/yhat)),x2=((y[test]-yhat)**2/yhat).sum(),rows=s)
def slope_each(v,ii,cols,held):
    p=fit(v,odd) # fixed training subset for parity check if called on held out even scans
    u=1+getx(v,ii)@p
    out=[]
    for i,b in zip(ii,u):
        def answer(beta,where):
            d=b[where]*(1+beta*centred[where])
            return -np.sum(y[i,where]*np.log(d/d.mean()))
        best=so.minimize_scalar(answer,args=(cols,),bounds=(-.35,.35),method='bounded').x
        out.append([best,-answer(best,held),-answer(0,held)])
    t=np.array(out)
    return dict(test=t[:,1:].sum(axis=0),slope=summary(t[:,0]))
def pipeline(classical,opts):
    t=table(6,classical,**opts)
    Q=coeff(t)
    results={}
    for variant in ['abs','signed'] if classical else ['abs']:
        for ell,noise in [(1,'common'),(6,'common'),(6,'gauss')]:
            for linear,rotate in [(False,False),(True,False),(True,True)]:
                h=basis(Q,ell,variant)
                results[f'{variant}_{ell}_{noise}_{int(linear)}{int(rotate)}']=fit_model(h,noise=noise,linear=linear,rotate=rotate)
    q=abs(Q[0,idx])
    results['slope_held']=[slope_each(q,even,np.arange(i,41,2),np.arange(1-i,41,2)) for i in (0,1)]
    return results
if __name__=='__main__':emit({tag:{k:pipeline(b,opts)for k,b in [('Q',False),('C',True)]} for tag,opts in [('script',{}),('text',BRANCH)]})
