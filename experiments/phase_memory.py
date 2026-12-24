"""Classical-record null for a trusted clock and two delayed settings.
Prospective designs only. Exact model of three outcomes incl. missed clicks.
An independent, rounded interval certificate is in phase_bets.py.
"""
import numpy as np
from scipy.special import expit
from scipy.optimize import brentq,least_squares
from math import sqrt,sin,cos,log,atan,ceil,pi,tan
import json
def costs(theta,m):
    return np.array([[0.,m+theta,1.],[0.,m+m*(m-1)/theta,1.]])
def table(a,d):
    return np.array([d*(1+a)/2,d*(1-a)/2,1-d])
def hull(P,h=0):
    m=2/(1-h)
    x,z=np.minimum(P[:,0],P[:,1])
    return P[:,2].sum()+m*(x+z)+2*sqrt(m*(m-1)*x*z)
def kl(p,q):
    return float(sum(a*log(a/b) for a,b in zip(p,q) if a>0))
def triple(ax,az,dx,dz,h=0):
    p=np.stack([table(ax,dx),table(az,dz)]);m=2/(1-h)
    assert p.min()>0
    res=dict(objective=p.tolist(),h=h,null_cost=hull(p,h),
             zero_filled_square=(ax*dx)**2+(az*dz)**2)
    if hull(p,h)>=1:return {**res,"rate":0.}
    def unpack(y):
        t=np.exp(y[0]);C=costs(t,m);k=expit(y[1:])/C[:,1]
        H=p/(1.-k[:,None]*C);A=H.sum(axis=1)
        q=H/A[:,None]
        return t,C,k,A,q
    def residual(y):
        t,C,k,A,q=unpack(y)
        r=[kl(a,b) for a,b in zip(p,q)]
        return [2*log(t)-log(m*(m-1)*q[1,1]/q[0,1]), (q*C).sum()-1,(r[0]-r[1])/(r[0]+r[1]+1.e-15)]
    t0=log(m*(m-1)*p[1,1]/p[0,1])/2
    r=least_squares(residual,[t0,-1.,-1.],bounds=([-12,-18,-18],[12,18,18]),xtol=1.e-13,ftol=1.e-13,gtol=1.e-13)
    t,C,k,A,q=unpack(r.x)
    pi0=A[1]*k[1]/(A@k)
    assert np.max(abs(r.fun))<1.e-8 and q[:,1].max()<=.5 and q[0,0]>=q[0,1] and q[1,0]>=q[1,1]
    bets=p/q;drift=np.array([kl(a,b) for a,b in zip(p,q)])
    weights=np.array([pi0,1-pi0])
    assert np.abs(hull(q,h)-1)<1.e-10 and np.min(bets)>0.
    assert abs(weights@A-weights[0]*A[0]*k[0]-1)<1.e-10
    return {**res,"rate":float(weights@drift),"closest":q.tolist(),"lambda":float(t),"k":k.tolist(),"scale":A.tolist(),
            "pX":float(pi0),"multipliers":bets.tolist(),"upper_wald":(log(100.)+log(bets.max()))/min(drift)}
def simple(a,g):
    assert a>0 and g>0 and a*a+g*g>1
    p=np.stack([table(a,1),table(g,1)])
    def gap(z):
        x=sqrt(1-z*z)
        return kl(p[0],table(x,1))-kl(p[1],table(z,1))
    # At most one entry has zero true probability per non-erased row
    z=brentq(gap,max(1.e-10,sqrt(max(0,1-a*a))),min(1-1.e-12,g),xtol=5.e-15)
    x=sqrt(1-z*z)
    L=(a-x)/(1-x*x)/x;R=(g-z)/(1-z*z)/z
    pi0=R/(L+R)
    s=np.array([x,z]);q=np.stack([table(t,1) for t in s])
    f=p[:,:2]/q[:,:2]
    w=np.array([pi0,1-pi0])
    # independent check of support over the full disk
    base=w@f.mean(1);v=w*(f[:,0]-f[:,1])/2
    assert abs(base+np.linalg.norm(v)-1)<1.e-12
    assert abs(hull(q)-1)<1.e-12
    K=kl(p[0],q[0])
    assert abs(kl(p[1],q[1])-K)<1.e-12
    return dict(objective=p.tolist(),closest=q.tolist(),pX=pi0,multipliers=f.tolist(),rate=K,
            upper_wald=(log(100.)+log(f.max()))/K)
def summaries():
    out={}
    for g in [1.,.9,.5,.2,.1,.05,.01]:
        out['g'+str(g)]=simple(1.,g)
    out['read98']=simple(.98,.49)
    for name,a,d,ex,ez,h in [('unequal',.99,.495,.94,.91,.02),('miss15',.98,.49,.85,.85,.02),
        ('miss15_ideal_axes',.98,.49,.85,.85,0),('miss20',.98,.49,.8,.8,.02),
        ('miss25',.98,.49,.75,.75,.02),('wrong_axes',.98,.49,.85,.85,.2),
        ('close',.99,.9,.99,.99,0)]:
        out[name]=triple(a,d,ex,ez,h)
    return out
if __name__=='__main__':
    ob=summaries()
    print(json.dumps(dict(kind='prospective minimax, iid target vs sequential classical answer model',
                    cases=ob),indent=2))
