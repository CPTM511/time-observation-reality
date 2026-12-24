"""Joint model with one hidden bit, arbitrary correlated readout, two times.
Fit by likelihood, test a strictly larger affine family with an exact bias bound
up to floating point precision. The bit precedes the first readout."""
from tests import split,levels
from program import *
from scipy.optimize import minimize,brentq
from scipy.special import xlogy
def groups(i):
    return np.array([0,7,14])+i*3
def prep(p0):
    p=p0.reshape(18,18,2,2)
    q=p[:,:,0].sum(-1).mean(1)
    B=np.array([q.max(),q.min()])
    u=(q-B[1])/(B[0]-B[1])
    H=p[groups(0)].mean(0);L=p[groups(1)].mean(0)
    C=np.stack((H,L),axis=0)
    C=(C[...,0]+1e-5)/(C.sum(axis=-1)+2e-5)
    return np.r_[u,B,C.ravel()]
def process(v):
    t=v[:18];X=np.c_[t,1-t]
    b=v[18:20];B=np.c_[b,1-b]
    c=v[20:].reshape(2,18,2)
    C=np.stack([c,1-c],axis=-1)
    K=B[:,None,:,None]*C
    return X,B,C,K,(X@K.reshape(2,-1)).reshape(18,18,2,2)
def fitbit(p0):
    p=p0.reshape(18,18,2,2)
    def objective(v):
        X,B,C,K,P=process(v)
        d=-p/P
        gt=np.einsum('izmn,zmn->i',d,K[0]-K[1])
        gk=(X.T@d.reshape(18,-1)).reshape(K.shape)
        gb=np.sum(gk*C,axis=(1,3))
        gc=gk*B[:,None,:,None]
        return np.sum(xlogy(p,p/P)),np.r_[gt,gb[:,0]-gb[:,1],(gc[...,0]-gc[...,1]).ravel()]
    y0=prep(p)
    sol=minimize(objective,y0,jac=True,method='L-BFGS-B',bounds=[(1.e-9,1-1.e-9)]*len(y0),
        options=dict(ftol=1.e-13,gtol=1.e-7,maxiter=2400,maxcor=40))
    assert sol.success,sol.message
    return sol.x
def bern(p,n,r):
    def g(q):
        return n*(xlogy(p,p/q)+xlogy(1-p,(1-p)/(1-q)))-r
    a=1.e-15
    L=0. if p<a or g(a)<0 else brentq(g,a,p)-1e-10
    U=1. if p>1-a or g(1-a)<0 else brentq(g,p,1-a)+1e-10
    return np.array([L,U])
alpha=.025/6
threshold=log(300/alpha)
def slopebox(p,n):
    # Independent Bernoulli draws need not have identical means across anchors.
    # KL Chernoff for their average. One box for each whole-study table.
    r=log(2*(10*2*37)/alpha)
    def box(i):
        X=p[groups(i)].mean(0)
        q=bern(X[:,0].sum()/18,n*18*3,r)
        V=np.array([bern(x,n*3,r)for x in X[:,:,0].ravel()]).reshape(18,2,2)
        return q,V
    a,x=box(0);b,y=box(1)
    d=a-b[::-1]
    assert d[0]>0
    W=(x-y[:,:,::-1])[...,None]/d
    return W.min(axis=(2,3)),W.max(axis=(2,3)),d
def betting(f,lo,hi,te,n):
    # sum over the 18 preparations/early measurements vanishes, elementwise
    assert abs(f.sum(axis=0)).max()<1e-10
    center=(hi+lo)/2;rad=(hi-lo)/2
    g=f[:,:,:,0]-f[:,:,:,1]
    offset=(f[:,:,0,1]-f[:,:,1,1]).sum(1)
    h=offset+np.einsum('izm,zm->i',g,center)
    err=np.einsum('izm,zm->i',abs(g),rad)
    z=f.copy()
    z[:,:,0]-=h[:,None,None]/18
    # Small residual from floating arithmetic charged per outcome.
    slack=np.sum(abs(f.sum(axis=0)))*(1+max(abs(lo).max(),abs(hi).max()))*2+1.e-8
    low=z.copy();low[:,:,0]-=err[:,None,None]/18
    # All five strengths are fixed BEFORE choosing any confidence box.
    # For fixed D a nonpositive factor would switch the bet to cash.
    # The data tested below admit all strengths on the entire box.
    assert low.min()>-.96
    for level in levels:
        r=level
        ell=np.sum(te*np.log1p(z*r))
        u=(te[:,:,0]/(1+z[:,:,0]*r)).sum(axis=(1,2))/18
        slope=np.einsum('i,izm->zm',u,g)
        first=np.sum(abs(slope)*rad)*r
        second=.5*np.sum(te[:,:,0]*(r*err[:,None,None]/18/(1+r*low[:,:,0]))**2)
        score=(ell-first-second-r*slack)*n
        yield level,r,ell*n,first*n,second*n,score,score>threshold
def directions(tr,P):
    q=P[:,:,0].sum(-1).mean(1)
    # Conditional scores give weight to the final output, not just imbalance
    # in the early marginal. Retain only components orthogonal to 1 and q.
    X=np.c_[q,1-q];H=np.eye(18)-X@np.linalg.pinv(X)
    for lab,wt in [('unweighted',np.full(P.shape,4.)),('smooth',1/(.98*P+.005)),('rare',1/(.999*P+.00025))]:
        d=wt*(tr-P)
        d-=(P*d).sum(axis=3,keepdims=True)/P.sum(axis=3,keepdims=True)
        yield lab,(H@d.reshape(18,-1)).reshape(d.shape)
def stats(p,P,n):
    a=abs(p-P)
    return [np.sqrt(np.mean(a*a)),np.max(a.sum(axis=(-1,-2)))/2,2*n*np.sum(xlogy(p,p/P)),
            n*np.sum((p-P)**2/P)]
def run():
    rng=np.random.default_rng(170410)
    rows=[];models=[];best=[];full=[]
    for k,tag in enumerate(names):
        n=int(N[k]);a=raw[k].reshape(18,18,2,2)/n
        lo,hi,d=slopebox(a,n)
        v=fitbit(a)
        X,B,C,K,P=process(v)
        models.extend([tag,i,x]for i,x in enumerate(v))
        assert np.max(abs(P.sum(axis=(2,3))-1))<1.e-12 and np.min(P)>0
        full.append([tag,*stats(a,P,n),B[0,0],B[1,0],*d])
        p,q=(t.reshape(a.shape)for t in split(raw[k],n,rng))
        lines=[]
        for side,(tr,te)in enumerate(((p,q),(q,p))):
            train=process(fitbit(tr))[-1]
            for lab,f in directions(tr,train):
                for res in betting(f,lo,hi,te,n//2):
                    lines.append([tag,side,lab,*res])
        top=max(lines,key=lambda z:z[-2])
        print(tag,np.round(full[-1][1:7],6),top[1:3],round(top[-2],3),top[-1],flush=True)
        rows.extend(lines);best.append(top)
    cols='time fold score level scale center loss_linear loss_second logE_lower reject6'
    write('latent_test',cols,rows);write('latent_best',cols,best)
    write('latent_model','time index parameter',models)
    write('latent_fit','time rms tv deviance pearson B00 B10 contrast_min contrast_max',full)
if __name__=='__main__':run()
