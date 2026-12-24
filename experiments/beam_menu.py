"""Candidate schedules and supporting planes for max path and endpoint growth ratio."""
from beam_fit import *
from scipy.optimize import minimize,nnls,brentq
opts={'main':{},'R1':dict(R=1.),'R2':dict(R=2.),'positive':dict(E=1.5),'short':dict(cut=5),'rounded':dict(source='rounded')}
def here(y,f):return np.linalg.norm(np.linalg.solve(f.C,y-f.y))
def pieces(f,v,extreme=False):
    z=f.z;a=(1+z[:-1]);b=(1+z[1:]);E=f.E
    L=np.diff(v[::2]);A=v[1:-1:2];B=v[3::2]
    r=(A/B)**(1/E)
    # lower bound follows A*(u/a)^-E to ar then B; upper is A then B*(u/b)^-E
    dl=(a*(1-r**(1-E))/(E-1),b-a*r)
    du=(b/r-a,b*(r**(E-1)-1)/(E-1))
    if extreme:return dl,du
    return np.r_[L-dl[0]*A-dl[1]*B,du[0]*A+du[1]*B-L,
                  A-B,B-A*(a/b)**E,v[0]-a[0]*0-z[0]*v[1],
                  v[1]*(a[0]**E-a[0])/(E-1)-v[0]]
def diff(f,v):
    n=len(v)
    return np.column_stack([np.imag(pieces(f,v+k*1.e-15j))/1.e-15 for k in np.eye(n)])
def ratios(f,t,sig):
    y=np.array(t['prediction']);z=f.z;m=len(y)
    wh=lambda y:np.linalg.solve(f.C,y-f.y)
    fwd=lambda a:f.y+f.C@a
    R=f.R-4.e-9
    p=lambda r:sig*(np.eye(m)[1]-r*np.eye(m)[-1])
    r0=brentq(lambda x:p(x)@f.y+f.R*np.linalg.norm(p(x)@f.C),0.,12.)
    def jac(a):
        v=fwd(a)
        return -p(v[1]/v[-1])@f.C/v[1]
    q=minimize(lambda a:-sig*np.log(fwd(a)[1]/fwd(a)[-1]),wh(y),jac=jac,method='SLSQP',
            constraints=[dict(type='ineq',fun=lambda a:np.r_[pieces(f,fwd(a)),R**2-a@a],
                        jac=lambda a:np.vstack([diff(f,fwd(a))@f.C,-2.*a]))],
            options=dict(ftol=2.e-14,maxiter=350))
    w=fwd(q.x)
    left=pieces(f,w)
    assert min(left)>-5.e-10 and here(w,f)<f.R
    active=np.where(left<1.e-7)[0]
    if len(active):
        u=diff(f,w)[active]
    else:u=np.zeros((0,m))
    v,err=nnls(np.column_stack([q.x,-f.C.T@u.T]),p(w[1]/w[-1])@f.C)
    mu=np.zeros_like(left)
    mu[active]=v[1:]
    feasible=w*(1-2.e-8)+y*2.e-8
    if min(pieces(f,feasible))<1.e-12:
        feasible=w*(1-2.e-6)+y*2.e-6
    assert min(pieces(f,feasible))>0
    return dict(sig=sig,pure=r0,mid=w.tolist(),inner=feasible.tolist(),ratio=feasible[1]/feasible[-1],
        mu=mu.tolist(),err=err,residual=left.tolist(),active=active.tolist())
def run():
    records={}
    for name,kwargs in opts.items():
        f=Fit(**kwargs)
        R=f.R
        f.R-=1.e-7
        row=f.fit()
        f.R=R
        row.update(R=R,cov=f.V.tolist())
        row['bounds']=[ratios(f,row,k)for k in [-1,1]]
        records[name]=row
    return records
if __name__=='__main__':print(json.dumps(run(),indent=2))
