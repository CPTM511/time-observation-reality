"""East coordinate of U25 Table at p.57, different reduction from U28; not additional epochs.
Assumption-conditional information minima for unresolved ballistic emissivity and zero-information tests.
"""
import math,json,itertools
import numpy as np
from scipy.special import xlogy
from scipy.optimize import minimize
from scipy.stats import chi2
from jet_test import unit
DAY=np.array([75.,206.,230.])
X=.015*math.cos(math.radians(-23.3814972))*np.array([175.,297.,368.])
SD=np.array([.12,.21,.17])
C=np.diag(SD**2+.15**2)+(.32**2+.18**2)*np.ones((3,3))
L=np.linalg.cholesky(C)
def fit(C=C,free=False):
    a=np.stack([DAY,np.ones_like(DAY)],1)if free else DAY[:,None]
    v=np.linalg.solve(a.T@np.linalg.solve(C,a),a.T@np.linalg.solve(C,X))
    r=X-a@v
    q=r@np.linalg.solve(C,r)
    return dict(beta=v.tolist(),chi_square=q,df=3-len(v),tail=chi2.sf(q,3-len(v)),fit=(a@v).tolist())
def H(x):return (-xlogy(x,x)-xlogy(1-x,1-x))/math.log(2)
def I(p):return H(p.mean())-H(p).mean()
def grad(p):
    q=p.mean()
    return np.log(p/(1-p)*(1-q)/q)/(len(p)*math.log(2))
def closest(axes,pc=.95):
    # Min squared Mahalanobis distance to the convex hull of these paths.
    V=np.linalg.solve(L,np.transpose(axes))
    y=np.linalg.solve(L,X)
    best=None
    for d in range(1,5):
        for sub in itertools.combinations(range(len(axes)),d):
            h=V[:,sub]
            z=h[:,1:]-h[:,0,None]
            a=np.linalg.lstsq(z,y-h[:,0],rcond=None)[0]
            v=np.r_[1-a.sum(),a]
            if min(v)<-1e-10:continue
            ref=h@v
            dis=(ref-y)@(ref-y)
            if best is None or dis<best[0]:best=(dis,ref)
    assert np.max((y-best[1])@(V-best[1][:,None]))<1.e-7
    return dict(min_chi=best[0],feasible=bool(best[0]<=chi2.ppf(pc,3)),closest=(L@best[1]).tolist())
def budget(deg,d=40.7,pc=.95):
    V=1/math.tan(math.radians(deg/2))
    dt=np.diff(np.r_[0,DAY])
    cap=V/(unit*d)
    g=cap*DAY
    a=[np.cumsum(dt*np.array(k))*cap for k in itertools.product([0,1],repeat=3)]
    dec=[np.minimum(DAY,t)*cap for t in [0.,*DAY]]
    lo=closest([np.zeros(3),g],pc);slower=closest(dec,pc);rate=closest(a,pc)
    s=X/g;G=L/g[:,None];R=math.sqrt(chi2.ppf(pc,3))
    out=dict(degrees=deg,D=d,pc=pc,V=V,cap=cap,obs_p=s.tolist(),constant=lo,slowing=slower,varying=rate,exact=float(I(s))if max(s)<=1 else None)
    if not rate['feasible']:return out
    if lo['feasible']:out.update(bits=[0.,0.]);return out
    # Any position vector in the current polytope can be attained by changing weights on constant trajectories.
    z=np.linalg.solve(L,np.array(rate['closest'])-X)
    def fun(z):
        u=s+G@z
        p=np.clip(u,1e-13,1-1e-13)
        return (I(p)+grad(p)@(u-p))*1e5,(grad(p)@G)*1e5
    x=minimize(fun,z,jac=True,method='SLSQP',constraints=(
        dict(type='ineq',fun=lambda v:R*R-v@v,jac=lambda v:-2*v),
        dict(type='ineq',fun=lambda v:s+G@v-1e-10,jac=lambda v:G),
        dict(type='ineq',fun=lambda v:1-1e-10-s-G@v,jac=lambda v:-G)),options=dict(ftol=1e-13,maxiter=1500))
    u=x.x
    u*=min(1.,R*(1-1e-11)/np.linalg.norm(u))
    p=s+G@u
    assert min(p)>0 and max(p)<1 and u@u<R**2
    j=grad(p)
    lower=I(p)+j@(s-p)-R*np.linalg.norm(G.T@j)
    out.update(bits=[max(0.,lower),I(p)],p=p.tolist(),offset=(p*g).tolist(),n2=float(u@u),optimizer=[x.status,str(x.message)])
    return out
def run():
    rows=[budget(deg)for deg in [5,10,12,13,14,15,16,17,18,19,20,21,25]]
    errs=[fit(np.diag(C.diagonal())),fit(np.diag(SD**2+.15**2)),fit(C+np.ones((3,3))*.2**2)]
    return dict(x=X.tolist(),C=C.tolist(),time=DAY.tolist(),fit=fit(),floating=fit(free=True),other=errs,rows=rows,sens=[budget(15,d,q)for d in [38,40.7,43]for q in [.90,.95,.975,.99]])
if __name__=='__main__':print(json.dumps(run()))
