"""Adaptive shape bounds on a fixed common sky domain. The test design uses assumed sky locations, not visibility values.
A nonnegative moment-constrained projection suggests a separating functional.
The actual certificate is by a direct response bound over the continuum and does not use convergence of the projection.
"""
import numpy as np,math, json
import scipy.sparse as sp,clarabel
from jet_extent import data,clusters,mas,norm
from functools import lru_cache
center=[-3.5,-1.]
@lru_cache(maxsize=4)
def model(key,R,H):
    array,(K0,y,w0)=data(key)
    K=K0.copy()
    yy=y*np.exp(-1j*(K@center))
    if key==0:K[:,0]*=-1
    w=w0/w0.sum()
    target=1.5
    # grid with spacing <= .5 in x, <= .45 in y.
    x=np.linspace(-R,R,2*math.ceil(2*R)+1);v=np.linspace(-H,H,2*math.ceil(H/.45)+1)
    X,V=np.meshgrid(x,v,indexing='ij')
    P=np.stack((X.ravel(),V.ravel()),1)
    C=np.empty((len(P),len(yy)),dtype=np.complex128)
    G=np.zeros((len(P),len(P)))
    for i in range(0,len(w),2048):
        s=slice(i,i+2048)
        A=np.exp(1j*P@K[s].T)
        C[:,s]=A
        G+=((A*w[s])@A.T.conj()).real
    p=np.exp(1j*K[:,0]*target)
    g=(C@(w*p.conj())).real
    return K,w,yy,P,C,G,p,g
def propose(key,R,H,d):
    K,w,yy,P,C,G,p,g=model(key,R,H)
    n=len(P)
    B=sp.vstack((-sp.eye(n),sp.csc_matrix((P[:,0]-d)[None,:])),format='csc')
    sett=clarabel.DefaultSettings()
    sett.verbose=False;sett.max_iter=300;sett.tol_gap_abs=1e-10;sett.tol_gap_rel=1e-10
    s=clarabel.DefaultSolver(sp.csc_matrix(np.triu(G+np.eye(n)*1e-9)),-g,B,np.zeros(n+1),
        [clarabel.NonnegativeConeT(n+1)],sett).solve()
    b=s.z[-1]
    assert b>1e-12
    L=(w*(p-np.array(s.x)@C))/b
    return L,dict(status=str(s.status),coef=b,expect=(L.conj()@p).real,resid=float(np.max((C@L.conj()).real-P[:,0]+d)),norm=math.sqrt(float(np.sum(abs(L)**2/w))))
def cert(key,R=4,H=2,d=.75,alpha=.05,step=.0625):
    arr,_=data(key)
    L,o=propose(key,R,H,d)
    K,w,yy,P,C,G,p,g=model(key,R,H)
    obs=(L.conj()*yy).real
    val=obs.sum()
    t=math.sqrt(2*math.log(1/alpha))
    x=np.linspace(-R,R,2*math.ceil(R/step)+1)
    v=np.linspace(-H,H,2*math.ceil(H/step)+1)
    A=np.zeros((len(x),len(v)))
    for j in range(0,len(K),4096):
        sl=slice(j,j+4096)
        Cx=np.exp(1j*np.outer(x,K[sl,0]))*L[sl].conj()[None,:]
        Cy=np.exp(1j*np.outer(K[sl,1],v))
        A+=(Cx@Cy).real
    err=(x[1]-x[0])**2*K[:,0]**2/8+(v[1]-v[0])**2*K[:,1]**2/8
    phase=(norm(center)+math.hypot(R,H))**2*mas**2*2*math.pi*abs(arr['ww'])
    inter=abs(L)@(err+phase)+1e-7
    true=float(np.min(x[:,None]-A)-inter)
    test={}
    for mode in ('row','scan','day'):
        groups=clusters(arr,mode)
        sums=lambda u:np.bincount(groups,weights=u)
        noise=norm(sums(obs))
        penalty=norm(sums(abs(L)))
        v0=val/noise
        test[mode]=dict(stat=v0,penalty=t*penalty,fixed_limit=true-t*penalty,
            tail_bound=math.exp(-.5*max(0,v0)**2),
            rejects=bool(v0>t+1e-5))
    o.update(inter=inter,nom_visible=val,worst=true,tests=test)
    return o
def batch(R,H,ds):
    rows={}
    for d in ds:
        e=[cert(key,R,H,d)for key in (0,1)]
        summary={}
        for mode in e[0]['tests']:
            r=[m['tests'][mode]for m in e]
            summary[mode]=[sum(i['fixed_limit']for i in r),min(i['stat']for i in r),all(i['rejects']for i in r)]
        rows[str(d)]=dict(epochs=e,summary=summary)
    return rows
if __name__=='__main__':
    print(json.dumps({str((R,H)):batch(R,H,[.75,0,.25,.50]) for R,H in [(4,2),(6,3),(3,1.5)]},allow_nan=False))
