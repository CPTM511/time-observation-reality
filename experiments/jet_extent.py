"""One-sided finite-support centroid bound based on calibrated HSA visibilities.
Statistical guarantee is conditional on fixed design, independent centrally symmetric group errors,
same brightness across a concatenated epoch, and a fixed sky support. Exploratory in this data set.
"""
import math, json, numpy as np
from scipy.optimize import brentq
from scipy.linalg import solve
from jet_input import uv,mas
from jet_fit import select
from functools import lru_cache
from collections import defaultdict
from numpy.linalg import norm
@lru_cache
def data(key):
    a=uv(key)
    return a,select(a)
def weights(K,w,R,lam=.01,n=11,scheme="ridge"):
    # cos and sin chosen by weighted dual ridge. scale inference is design-based.
    s=np.linspace(-R,R,n)
    X,Y=np.meshgrid(s,s,indexing='ij')
    P=np.column_stack([X.ravel(),Y.ravel()])
    z=P@K.T;d=n**2
    ans=[]
    for fun,target in [(np.sin,P[:,0]),(np.cos,np.ones(d))]:
        A=fun(z)
        B=(A*w)@A.T
        c=solve(B+lam*d*np.eye(d),target,assume_a='pos')
        ans.append(w*(c@A))
    return ans
def field(a,b,K,R,n=65):
    # tensor grid with bounded interpolation error.
    s=np.linspace(-R,R,n)
    A=np.zeros((n,n))
    B=np.zeros_like(A)
    for i in range(0,len(K),4096):
        m=K[i:i+4096]
        L=np.exp(1j*np.outer(s,m[:,0]))
        Rg=np.exp(1j*np.outer(m[:,1],s))
        A+=((L*a[i:i+4096][None,:])@Rg).imag
        B+=((L*b[i:i+4096][None,:])@Rg).real
    h=s[1]-s[0]
    kh=h*h*(K*K).sum(1)/8
    return s,A,B,kh
def clusters(arr,unit,units=None):
    if units is not None:return units
    if unit=='row':return arr['row']
    if unit=='scan':
        groups=np.zeros_like(arr['row'])
        v=arr['t']*86400
        o=np.argsort(v)
        groups[o]=np.cumsum(np.r_[False,np.diff(v[o])>30])
        return groups
    if unit=='day':return arr['sub']
    raise ValueError(unit)
def certify(key,R=1,lam=.01,cen=None,n=65,alpha=.025,modes=('row','scan','day')):
    a,(K0,y,w)=data(key)
    K=K0.copy()
    if cen is None:cen=[[-5,-1],[-2,-1]][key]
    yy=y*np.exp(-1j*(K@cen))
    if key==0:K[:,0]*=-1
    w=w/np.sum(w)
    co,cf=weights(K,w,R,lam)
    x,X,F,kh=field(co,cf,K,R,n=n)
    fx=yy.imag*co;ff=yy.real*cf
    stat=fx.sum();flux=ff.sum()
    # l1 upper bounds on unmodelled noncoplanar phase from brightness support and measured w
    theta=(norm(cen)+math.sqrt(2)*R)*mas
    # Adopt standard direction-cosine sky coordinates. 1-sqrt(1-theta^2)<=theta^2
    extra=theta**2*(2*math.pi)*abs(a['ww'])
    bound=kh+extra
    t=math.sqrt(2*math.log(1/alpha))
    smallF=F.min()-bound@abs(cf)-1.e-9
    diag=dict(center=cen,rad=R,reg=lam,alpha=alpha,minF=smallF,flux=flux,pivot=stat/flux,
       worst_X=np.max(abs(x[:,None]-X))+abs(co)@bound,worst_F=np.max(abs(F-1))+abs(cf)@bound)
    for mode in modes:
        g=clusters(a,mode)
        sums=lambda v:np.bincount(g,weights=v)
        GX,GF=map(sums,(fx,ff))
        BF=norm(sums(abs(cf)))
        def sig(l):return stat+l*flux-t*norm(GX+l*GF)
        def radius(l):return norm(sums(np.hypot(co,l*cf)))
        tests=(flux-t*norm(GF),smallF-t*BF)
        note=dict(groups=len(np.unique(g)),sdF=norm(GF),BX=radius(0),BF=BF,dF=tests[0],dm=tests[1],limit=-R,informative=False)
        if min(tests)>1.e-7:
            h=1
            while not sig(-h)<0<sig(h):h*=2
            root=brentq(sig,-h,h,xtol=1e-12)
            # go above the data root, a smaller lower bound
            l=root+1.e-7
            assert sig(l)>0
            env=x[:,None]-X-l*F
            bias=np.hypot(co,l*cf)@bound+1e-8
            slack=t*radius(l)
            raw=env.min()-bias-slack
            note.update(l=l,grid_min=env.min(),bias=bias,noise_slack=slack,limit=max(float(-R),float(raw)),raw=raw,informative=bool(raw>-R))
        diag[mode]=note
    return diag
def run():
    pairs={}
    for k,R,lam,cen in [('main',1,.01,None),('tiny',.5,.01,None),('touch',1.5,.01,None),('wide',2,.01,None),
        ('low',1,.001,None),('high',1,.1,None),('same',3,.01,[-3.5,-1]),('origin',2.5,.01,[-3.5,-1]),('adjacent',1.5,.001,None)]:
        q=[certify(i,R,lam,cen) for i in (0,1)]
        sep=q[1]['center'][0]-q[0]['center'][0]
        lim={m:sep+sum(y[m]['limit']for y in q) for m in ('row','scan','day')}
        pairs[k]=dict(epochs=q,trivial=sep-2*R,lower=lim,jitter28=lim['row']-.56)
    return pairs
if __name__=='__main__':print(json.dumps(run(),allow_nan=False))
