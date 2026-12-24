"""Multinomial shape comparisons. Distances measured in nats. Arguments at scan level."""
import numpy as np
from scipy import optimize as so
from na_model import *
def pair(angle=-2.48,g=1.):
    return g*np.array([np.cos(angle),np.sin(angle)])
def norm(x):return np.linalg.norm(x)
def getx(v,ii=index):
    return np.atleast_1d(v)[ii,None,None]*design[ii]
def expected(x): # rows of unnormalised, non-negative predictions
    return x/x.mean(axis=1,keepdims=True)
def scores(u,ii=index,yobs=y):
    return np.sum(yobs[ii]*np.log(expected(u)),axis=1)
def summary_scores(s,ii=index):
    return dict(sum=s.sum(),mean=s.mean(),per_million=1e6*s.sum()/n[ii].sum(),equal_rate=1e6*(s/n[ii]).mean(),win=(s>1e-9).sum(),lose=(s< -1e-9).sum(),tie=(abs(s)<=1e-9).sum())
def hesslb(v):
    X=getx(v)
    avg=X.mean(axis=1)
    AA=(np.einsum('ijk,ijl,ij->ikl',X,X,y)/(1+np.abs(v))[:,None,None]**2)
    BB=n[:,None,None]*avg[:,None,:]*avg[:,:,None]/(1-np.linalg.norm(avg,axis=1))[:,None,None]**2
    return np.linalg.eigvalsh(AA-BB)[:,0]
def solve(X,Y,w=None,bound=1.):
    """Minimize conditional negative log-likelihood. Sphere boundary via a second multiplier.
    KKT sufficient when lower curvature bound is nonnegative. Includes repeated scans by weights."""
    if w is None:w=np.ones(len(Y))
    NN=Y.sum(axis=1)
    M=X.mean(axis=1)
    X2=X.reshape(-1,2)
    Y2=(Y*w[:,None]).ravel()
    A=np.vstack((X2,M))
    b=np.r_[Y2,-NN*w]
    H=A.T@(b[:,None]*A)
    if np.trace(H)<1.e-15:return np.zeros(2)
    p=np.zeros(2)
    prev=0.
    def gh(p):
        z=1.+A@p
        u=b/z
        return -A.T@u,A.T@((u/z)[:,None]*A)
    # Find interior optimum; project to boundary for KKT solve when clearly outside.
    for j in range(12):
        g,H=gh(p)
        step=np.linalg.solve(H,g)
        if norm(step)<3.e-13: return p
        q=p-step
        if norm(q)>bound:
            q*=bound/norm(q)
            p=q
            break
        p=q
    else: raise ValueError(('Newton failed',p,g,H))
    if bound==0:return p
    if (1+A@p).min()<=0:raise FloatingPointError(p)
    lam=-p@gh(p)[0]/bound**2
    # A scaled last row makes the iteration independent of the likelihood scale.
    for j in range(15):
        g,H=gh(p)
        kkt=np.zeros((3,3))
        kkt[:2,:2]=H+lam*np.eye(2)
        kkt[:2,2]=kkt[2,:2]=p
        r=np.r_[g+lam*p,.5*(p@p-bound**2)]
        delta=np.linalg.solve(kkt,r)
        p=p-delta[:2];lam-=delta[2]
        if norm(delta[:2])<2.e-13:
            if lam>=-2.e-8:return p
            break
    # Fallback for a first Newton step crossing the boundary with an interior optimum
    for j in range(20):
        g,H=gh(p)
        step=np.linalg.solve(H,g)
        p-=step
        if norm(step)<2.e-12 and norm(p)<=bound+1.e-10:return p
    raise ValueError(('failed KKT',g,H,p,lam))
def fit(v,ii=index,w=None,yobs=y):
    return solve(getx(v,ii),yobs[ii],w)
def evalv(v,p,ii=index,yobs=y):
    return scores(1+getx(v,ii)@p,ii,yobs)
def summarize(v,train,test,w=None):
    p=fit(v,train,w)
    s=evalv(v,p,test)
    u=1+getx(v,test)@p
    expect=n[test,None]*expected(u)/y.shape[1]
    res=(y[test]-expect)/np.sqrt(expect)
    dev=2*np.sum(y[test]*np.log(y[test]/expect))
    return dict(pair=p,scale=norm(p),phase=np.arctan2(p[1],p[0]),train=evalv(v,p,train).sum(),
                **summary_scores(s,test),pearson=(res**2).sum(),dispersion=(res**2).sum()/(len(test)*40),deviance=dev,
                lag1=(res[:,:-1]*res[:,1:]).mean()/np.mean(res**2),rows=s)
def subsets():
    return {'primary':(odd,even),'reverse':(even,odd),'early':(index[:48],index[48:]),'all':(index,index)}
def models(**opts):
    t,a=transmission_vis(**opts)
    c=transmission_vis(True,**opts)[1]
    return {'quantum':abs(a),'classical':abs(c),'signedQ':a,'signedC':c,'uniform_wave':np.ones_like(c)}
def diffinfo(table,key='quantum',cmp='classical',test=even):
    s=table[key]['rows']-table[cmp]['rows']
    return dict(**summary_scores(s,test),rows=s)
def comparisons(M):
    result={}
    for tag,(train,test) in subsets().items():
        row={k:summarize(v,train,test) for k,v in M.items()}
        for key in ('classical','signedC','uniform_wave'):
            row['vs_'+key]=diffinfo(row,cmp=key,test=test)
        result[tag]=row
    return result
def estimates(v,groups):
    data=[]
    for g in np.unique(groups):
        ii=index[groups==g]
        r=summarize(v,ii,ii)
        data.append(dict(key=g,G2=powers[ii,1].mean(),scans=ii+1,**r))
    return data
def calibrated(v,t,adj=None):
    p=fit(v) if adj is None else np.asarray(adj)
    prob=t[:,None]*(1+getx(v)@p)
    z=full*prob.sum(1)
    r=n/z
    delta=n/(41*full)-prob.mean(1)
    xstat=np.sum((n-z)**2/(full*np.sum(prob*(1-prob),axis=1)))
    rstat=np.sum((n-z)**2/z)
    return dict(ratio=summary(r),resid=summary(delta),mae=np.mean(abs(delta)),rms=np.sqrt(np.mean(delta**2)),frac_rms=np.sqrt(np.mean((r-1)**2)),total_expected=z.sum(),total_ratio=n.sum()/z.sum(),x2bin=xstat,x2pois=rstat,raw=r)
if __name__=='__main__':
    result=dict()
    for tag,opts in [('script',{}),('text',BRANCH)]:
        M=models(**opts)
        T,Q=transmission_vis(**opts)
        Q=abs(Q)
        lb={}
        for k,v in M.items():
            a=hesslb(v)
            assert a.min()>-1.e-6
            lb[k]=dict(sum=a.sum(),minpos=min(a[abs(v)>0]))
        cmp=comparisons(M)
        result[tag]=dict(fits=cmp,curvature=lb,cal=calibrated(Q,T),quenched=calibrated(Q,T,adj=np.zeros(2)),one=calibrated(Q,T,adj=pair()))
    result['emp_power']=estimates(np.ones_like(n),idx)
    result['emp_scan']=estimates(np.ones_like(n),index)
    result['mean_emp_ref']=n/(41*full)
    emit(result)
