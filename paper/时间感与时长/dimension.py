"""Rank-one regression audit under conditional Gaussian assumptions.
Scores based on the publication's 42 common complete rows, no outcome filter."""
from trials import *
from scipy.linalg import eigh
def residual(X,Y):return Y-X@np.linalg.lstsq(X,Y,rcond=None)[0]
def fit2(Z,b,Y):
    n=len(Z);p=Z.shape[1];df=n-p-b.shape[1]
    V=residual(b,Y)
    W=residual(b,Z)
    assert np.linalg.matrix_rank(W)==p and np.linalg.matrix_rank(b)==b.shape[1]
    A=np.linalg.lstsq(W,V,rcond=None)[0]
    E=residual(W,V);S=E.T@E;H=(W@A).T@(W@A)
    val,U=eigh(H,S)
    low,high=val
    w=U[:,0];G=A-np.outer(A@w,w@S)/(w@S@w)
    R=V-W@G
    assert np.linalg.matrix_rank(G,tol=1.e-8)==1
    assert abs(np.linalg.det(R.T@R)/np.linalg.det(S)-1-low)<1.e-9
    se=R.T@R/n
    lam=np.max(eigh((W@G).T@(W@G),se)[0])
    assert abs(lam-n*high)<1e-7
    return np.array([n,p,df,np.sqrt(high/(1+high)),np.sqrt(low/(1+low)),
              low,high,n*np.log1p(low),
              stats.f.sf(low*df/(p-1),p-1,df),stats.f.sf(low*df/p,p,df),lam])
def parametric(p,df,lam,low,B=100000):
    # In residual coordinates and after whitening: independent p-dimensional
    # standard Gaussians with one nonzero mean, and df noise rows.
    rng=np.random.default_rng(1542608);count=0
    for i in range(0,B,5000):
        z=rng.normal(size=(min(5000,B-i),p+df,2))
        z[:,0,0]+=np.sqrt(lam)
        R=z[:,:p];E=z[:,p:]
        H=R.transpose(0,2,1)@R
        S=E.transpose(0,2,1)@E
        D=H-low*S
        # low eigenvalue >= observed iff H-low*S is positive semidefinite
        flag=(D[:,0,0]>=0)&(np.linalg.det(D)>=0)
        count+=int(flag.sum())
    return [(1+count)/(B+1),count,B]
def run():
    rows=[];loo=[];profiles=[];pred=[]
    for mode in ['original','cap','omit']:
        use=Y[:,0]<=10 if mode=='omit'else np.ones(len(Y),dtype=bool)
        z=X[use].copy();a=Y[use].copy();ix=ref[use]
        if mode=='cap':a[:,0]=np.minimum(10.,a[:,0])
        for scale in ['seconds','ratio','log','ranks']:
            Z=z[:,1:].copy();base=np.c_[np.ones(len(z)),z[:,0]]
            t=a.copy()
            if scale=='ratio':t[:,1]/=z[:,0]
            if scale=='log':t[:,1]=np.log(a[:,1]);base[:,1]=np.log(z[:,0])
            if scale=='ranks':
                t=stats.rankdata(t,axis=0)
                base[:,1]=stats.rankdata(z[:,0])
                Z=stats.rankdata(Z,axis=0)
            v=fit2(Z,base,t)
            n,p,df=map(int,v[:3]);low=v[5];lam=v[-1]
            rows.append([mode,scale,*v,*parametric(p,df,lam,low)])
            if mode=='original':
                for i in range(n):
                    keep=np.arange(n)!=i
                    x=fit2(Z[keep],base[keep],t[keep])
                    loo.append([scale,ix[i],x[4],x[8]])
                for signal in [0,1,lam,100,1e4]:
                    profiles.append([scale,signal,*parametric(p,df,signal,low,30000)])
    save('rank','version scale n p df r_big r_small eig_small eig_large LR p_bound p_plain signal p_boot count trials',rows)
    save('rank_drop','scale row r_small p_bound',loo)
    save('rank_signal','scale signal p_boot count trials',profiles)
if __name__=='__main__':run()
