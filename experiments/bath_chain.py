"""Equilibrium path competitors by length. A nuisance fit on the ideal design only."""
from bath_near import *
def fit_path(n,target):
    p=np.r_[.325,np.repeat(.35/(n-2),n-2),.325]
    xi=np.r_[np.log(p),np.log(np.repeat(.057*n,n-1))]
    X=np.eye(3)[np.r_[0,np.repeat(1,n-2),2]]
    e=np.arange(n-1)
    def fun(x,ret=False):
        p=softmax(x[:n]);w=np.exp(x[n:])
        s=np.sqrt(p)
        H=np.diag(w,1)+np.diag(w,-1);H-=np.diag(H.sum(1))
        G=H/np.outer(s,s)
        lam,Z=np.linalg.eigh(G)
        y=np.exp(lam)
        M=(Z*y)@Z.T
        B=M@(s[:,None]*X)
        q=np.einsum('ia,ij,ib->ajb',B,X,B)
        obj=np.sum(target*np.log(target/q))
        if ret:return dict(n=n,p=p,w=w,loss=obj)
        db=np.einsum('ajb,ij,ib->ia',-2*target/q,X,B)
        ds=((M@db)*X).sum(1)
        dm=(db@(s[:,None]*X).T)
        t=lam[:,None]-lam[None,:]
        f=np.divide(y[:,None]-y[None,:],t,out=np.exp((lam[:,None]+lam[None,:])/2),where=abs(t)>1e-8)
        dg=Z@(Z.T@((dm+dm.T)*.5)@Z*f)@Z.T
        gp=.5*(ds*s)-(dg*G).sum(1);gp-=p*gp.sum()
        dh=dg/np.outer(s,s)
        gw=(2*dh[e,e+1]-dh[e,e]-dh[e+1,e+1])*w
        return obj,np.r_[(gp+gp[::-1])*.5,(gw+gw[::-1])*.5]
    res=minimize(fun,xi,method='L-BFGS-B',jac=True,bounds=[(-9,2)]*n+[(-5,5)]*(n-1),options={'ftol':1e-12,'gtol':1e-8,'maxiter':750})
    return dict(**fun(res.x,True),nit=res.nit,code=int(res.status))
if __name__=='__main__':
    q,_=model()
    put([fit_path(n,q)for n in list(range(4,13))+[16,24,32,48,64]])
