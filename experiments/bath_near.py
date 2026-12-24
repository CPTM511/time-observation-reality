"""Seek explicit equilibrium alternatives to the ternary rotor, used only for sample lower bounds. No claim of global optimality."""
from bath_rotor import *
from scipy.optimize import minimize
from scipy.special import softmax
def fit(cuts,seed,target,sym=False):
    L=np.repeat(np.arange(3),cuts)
    E=np.eye(3)[L]
    N=len(L)
    i,j=np.triu_indices(N,1)
    pairI=np.zeros((N,N),int);pairI[i,j]=pairI[j,i]=np.arange(len(i))
    if sym:
        pp=np.arange(N)
        pp[:cuts[0]]=np.arange(sum(cuts[:2]),N)
        pp[-cuts[0]:]=np.arange(cuts[0])
        pp[cuts[0]:-cuts[0]]=pp[cuts[0]:-cuts[0]][::-1]
        symIdx=np.r_[pp,N+pairI[pp[i],pp[j]]]
    def func(theta,ret=False):
        if sym:theta=(theta+theta[symIdx])*.5
        p=softmax(theta[:N])
        s=np.sqrt(p);w=np.exp(theta[N:]);C=np.zeros((N,N));C[i,j]=C[j,i]=w
        M=C-np.diag(C.sum(0));S=M/np.outer(s,s)
        lam,Z=np.linalg.eigh(S)
        el=np.exp(lam);X=(Z*el)@Z.T;B=X@(s[:,None]*E)
        B=np.maximum(B,1e-30)
        O=np.einsum('ui,uj,uk->ijk',B,E,B)
        F=np.sum(target*np.log(target/O))
        if ret:return dict(cuts=cuts,p=p,w=w,loss=F,pred=O,seed=seed,sym=sym)
        z=-2*target/O
        dB=np.einsum('ijk,uj,uk->ui',z,E,B)
        gs=(E*(X@dB)).sum(1)
        dx=dB@(s[:,None]*E).T
        T=Z.T@((dx+dx.T)*.5)@Z
        eps=lam[:,None]-lam[None,:]
        K=np.divide(el[:,None]-el[None,:],eps,out=np.exp((lam[:,None]+lam[None,:])/2),where=abs(eps)>1e-8)
        ds=Z@(K*T)@Z.T
        gp=.5*gs*s-np.sum(ds*S,axis=1);gp-=p*gp.sum()
        dm=ds/np.outer(s,s)
        gw=(2*dm[i,j]-dm[i,i]-dm[j,j])*w
        grad=np.r_[gp,gw]
        if sym:grad=(grad+grad[symIdx])*.5
        return F,grad
    rng=np.random.default_rng(seed)
    init=np.r_[.5*rng.normal(size=N),1.5*rng.normal(size=len(i))-np.log(N*N)]
    v=rng.normal(size=len(init))
    eps=1e-5
    gradError=abs((func(init+v*eps)[0]-func(init-v*eps)[0])/(2*eps)-func(init)[1]@v)
    assert gradError<1e-6
    opt=minimize(func,init,method='L-BFGS-B',jac=True,bounds=[(-6,6)]*N+[(-17,0)]*len(i),options=dict(maxiter=750,ftol=1e-12,gtol=1e-8))
    return dict(**func(opt.x,True),gradError=gradError,nit=opt.nit,code=int(opt.status))
if __name__=='__main__':
    q,_=model()
    results=[]
    for cut in [[1,1,1],[1,2,1],[2,2,2],[2,3,2],[3,2,3],[3,3,3],[4,4,4]]:
        for seed in range(5):
            results.append(fit(cut,seed+52,q,sym=seed<3))
    put(sorted(results,key=lambda v:v['loss']))
