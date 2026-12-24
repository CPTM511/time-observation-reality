"""Synthetic path-scale test. Locked phase, binary outputs and independent accepted trials.
Input parameters are proposed targets, NOT observations or extrapolated detector efficiencies.
"""
from na_model import *
from scipy import optimize as so
from scipy.stats import binom
from scipy.special import betaincinv,rel_entr
from functools import lru_cache
w0=np.array([5.,-8.,3.])
j=np.arange(1,4)
mass=171.
velo=158.
alpha=.05
power=.8
basewidth=d*xi0(mass,velo)/nm
def loss(x,length=10.,tau=2.84,nz=1001):
    r=massradius(mass)/(length*nm)
    z=np.linspace(1.e-9,10,nz)
    t=j[:,None]*(x/length)*z
    s=2*L/velo*(mass*mm/const.m_e)**2/1.e15/tau*9*np.sqrt(2/pi)/r**2
    return s*np.trapezoid(np.exp(-z*z*.5)*sp.spherical_jn(1,r*z)**2*(1.-sp.sici(t)[0]/t),z,axis=1)
def witness(x,**opts):
    return -w0@loss(x,**opts)
def kl(p,q):return rel_entr(p,q)+rel_entr(1-p,1-q)
def geometry(v,limit=0):
    gap=w0@np.log(v)-limit
    assert gap>0
    p=(1+v)/2.
    # A feasible simple null with equal log gap is always available,
    # improve it by locally equalizing the three forward KL costs.
    gap0=gap/np.abs(w0).sum()
    h0=np.full(3,gap0)
    def target(h):
        v0=v*np.exp(-np.sign(w0)*h)
        d=kl(p,(1+v0)/2)
        return np.r_[np.diff(d/d.mean()),(np.abs(w0)@h-gap)/gap]
    initial=h0/v
    initial*=gap/(np.abs(w0)@initial)
    h=so.least_squares(target,initial,bounds=(0.,1.),xtol=1.e-13,ftol=1.e-13,gtol=1.e-13).x
    assert h.min()>0
    h+=(gap-np.abs(w0)@h+1.e-10)/np.abs(w0).sum()
    v0=v*np.exp(-np.sign(w0)*h)
    d=kl(p,(1+v0)/2)
    assert v0.max()<1 and w0@np.log(v0)<limit
    lower=kl(power,alpha)/max(d)
    return dict(competing=v0,K=d,lower=lower,log_perturb=h)
def split(v):
    p=(1+v)*.5
    root=(np.abs(w0)*np.sqrt(p*(1-p))/v)**(2/3)
    return root/root.sum()
def bounds(p,n):
    k=np.stack([binom.ppf(1-power**(1/3),n,p),binom.ppf(power**(1/3),n,p)])
    cut=np.where(w0>0,k[0],k[1]).astype(int)
    p0=np.where(w0>0,betaincinv(cut,n-cut+1,alpha),betaincinv(cut+1,n-cut,1-alpha))
    v0=2*p0-1
    value=w0@np.log(v0) if np.min(v0)>0 else -np.inf
    tails=lambda p:np.where(w0>0,binom.sf(cut-1,n,p),binom.cdf(cut,n,p))
    return dict(N=n.sum(),sizes=n,cut=cut,p0=p0,edge=value,alt_probs=tails(p),joint=tails(p).prod(),check=tails(p0))
def certify(v,limit):
    a=split(v)
    p=(1+v)/2.
    geom=geometry(v,limit)
    def feasible(n):
        q=bounds(p,np.ceil(a*n).astype(int))
        return q['edge']>limit+1.e-7 and q['joint']>.800001
    l,h=0,int(geom['lower'])*2+50000
    for _ in range(40):
        if feasible(h):break
        h*=2
    assert feasible(h)
    while h-l>1:
        i=(l+h)//2
        if feasible(i):h=i
        else:l=i
    # Seek a round, reproducible sufficient size, not the smallest feasible size.
    step=max(100,10**(int(np.log10(h))-2))
    r=int(np.ceil(1.01*h/step))*step
    while not feasible(r):r+=step
    b=bounds(p,np.ceil(a*r).astype(int))
    # Move the null margins slightly into the null side, for strict binomial verification.
    pr=b['p0']-np.sign(w0)*2.e-10
    check=np.where(w0>0,binom.sf(b['cut']-1,b['sizes'],pr),binom.cdf(b['cut'],b['sizes'],pr))
    edge=w0@np.log(2*pr-1)
    assert check.max()<.05 and edge>limit
    return dict(bound=geom,fraction=a,point=b,pr=pr,check=check,limit=limit,edge=edge)
def case(x,V=.1,g=.95,err=0.,length=10.):
    base=V*g**(j*j)
    d=loss(x,length)
    true=base*np.exp(-d)
    minV=true*np.exp(-err*np.sign(w0))
    r=w0@np.log(true)
    obj=dict(x=x,length=length,err=err,V=V,g=g,D=d,contrast=true,W=r,threshold=r/32,tolerance=r/16,least_v=minV)
    if r>32*err:obj.update(certify(minV,16*err))
    return obj
def run():
    size=np.linspace(1.,140.,279)
    W=np.array([witness(t)for t in size])
    i=W.argmax()
    peak=so.minimize_scalar(lambda x:-witness(x),bounds=(size[i-1],size[i+1]),method='bounded',options={'xatol':1.e-8})
    preferred=18.
    rows=[case(a,v,.95,k) for a in [preferred,basewidth] for v in [.1,.5] for k in [0.,.005,.01]]
    rows.extend([case(preferred,.1,g) for g in [.8,.9,.99]])
    return dict(width=basewidth,peak=peak.x,best=-peak.fun,grid=size,W=W,rows=rows,
                scan=[dict(width=t,W=witness(preferred,length=t))for t in [2.,5.,10.,20.,50.,100.]],
                p=.5*(1+np.array([.1,.1,.1])))
if __name__=='__main__':emit(run())
