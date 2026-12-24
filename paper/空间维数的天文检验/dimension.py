"""Structural identification of a single smooth power-law crossover.
Distances are comoving distances in Mpc. Only synthetic curves here."""
from inputs_gw import *
from scipy.special import expit
from scipy.optimize import least_squares,brentq
def height(t,n,r):
    return np.logaddexp(0,n*(t-r))/n
def signal(t,b,n,r,a=0.,c=0.):
    return a+c*t+b*height(t,n,r)
def observed(t,y,mode):
    if not mode:return y
    s=np.diff(y)/np.diff(t)
    return s if mode==1 else np.diff(s)
def parameters(t,y,mode,b):
    obs=observed(t,y,mode)
    assert min(obs)>0
    # For the 3 drift cases the difference target must lie within a
    # known analytic open interval. An optimizer only locates an example.
    if not mode:assert b>np.diff(y)[0]/np.ptp(t)
    if mode==1:assert b>obs[-1]
    if mode==2:assert b>sum(obs)
    def fun(x):
        r,z=x
        pred=observed(t,b*height(t,np.exp(z),r),mode)
        return (pred-obs)/np.maximum(1.e-5,obs)
    def jac(x):
        r,z=x
        n=np.exp(z)
        u=expit(n*(t-r));w=(t-r)*u-height(t,n,r)
        return np.column_stack([observed(t,-b*u,mode),observed(t,b*w,mode)])/np.maximum(1.e-5,obs[:,None])
    sol=None
    for dn in [1.5,.4,4.,.1,12.]:
        for v in [np.mean(t),np.max(t)+.7,np.min(t)-.7]:
            p=least_squares(fun,[v,np.log(dn)],jac=jac,bounds=([-100,-8],[120,9]),
                            gtol=2.e-14,ftol=1.e-14,xtol=1.e-14)
            if sol is None or sol.cost>p.cost:sol=p
            if sol.cost<1.e-24:break
        if sol.cost<1.e-24:break
    r,z=sol.x;n=np.exp(z)
    e=y-b*height(t,n,r)
    c=(e[-1]-e[0])/np.ptp(t)if mode==2 else 0.
    a=e[0]-c*t[0]if mode else 0.
    assert max(abs(signal(t,b,n,r,a,c)-y))<1.e-9,(mode,b,sol.cost)
    return b,n,r,a,c
def jacobian(t,b,n,r,mode):
    H=height(t,n,r)
    ell=expit(n*(t-r))
    return np.column_stack([b*H,b*((t-r)*ell-H),-b*ell,*[np.ones_like(t),t][:mode]])
def run():
    tb=np.log(np.array([40.,200.,800.,1800.,3600.])/100.)
    z=np.array([.5,2.,np.log(2.5)])
    ht=signal(tb,*z)
    output=[];alias=[]
    for j in range(3):
        t=tb[:2+j];y=ht[:len(t)]
        s=np.diff(y)/np.diff(t)
        threshold=s[-1]-(s[0]if j==2 else 0)
        for d in [5,6,7,10,24,100]:
            b=(d-4)/2
            p=parameters(t,y,j,b)
            _,n,r,a,c=p
            fitted=signal(tb,*p)
            e=max(abs(fitted[:len(t)]-y))
            J=jacobian(tb[:len(t)+1],b,n,r,j)
            cond=np.linalg.cond(J)
            output.append([j,len(t),d,threshold,100*np.exp(r),n,np.exp(a),c,e,np.exp(fitted[len(t)]-ht[len(t)])-1,cond])
            alias.extend([[j,d,i+1,i<len(t),np.exp(u)*100,np.exp(v),np.exp(w),np.expm1(v-w)]for i,(u,v,w)in enumerate(zip(tb,fitted,ht))])
            if d in [5,6,10]:print('alias',j,d,np.round(output[-1][4:],9),flush=True)
    save('alternatives','calibration count D minimum_b Rc n normalization tilt error extra_fraction jac_condition',output)
    save('predictions','calibration D location measured distance model nominal relative',alias)
    # A deliberately naive local inverse used only for an ill-conditioning test.
    design=[]
    for j in range(3):
        for Rc in np.geomspace(.25,1e7,30):
            for n in [.5,1.,2.,4.,8.]:
                t=tb[:j+3]
                u=signal(t,.5,n,np.log(Rc/100.))
                B=jacobian(t,.5,n,np.log(Rc/100.),j)
                v=np.linalg.svd(B,compute_uv=False)
                cond=v[0]/v[-1]if v[-1]>1.e-15*v[0]else None
                design.append([j,Rc,n,min(u),max(u),max(v),min(v),cond])
    save('local','calibration Rc n y_min y_max sigma_max sigma_min condition_if_resolved',design)
if __name__=='__main__':run()
