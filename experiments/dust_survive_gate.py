"""Search over rate schedules fixed before a trial with sign scores allowed to depend on the recorded Y bin."""
import numpy as np,json,math
from scipy.optimize import linprog
import scipy.sparse as sp
from dust_survive_fit import q

def solve(p,nb=12,R=100):
    grid=np.geomspace(.6,R,20)
    t=np.unique(np.r_[np.linspace(0,1,450),np.linspace(1.,2,40),np.linspace(2,2.5,25),np.geomspace(1.e-6,.06,70)])
    for it in range(3):
        rates=(grid[:,None]*np.arange(1,nb+1)[None,:]/nb).ravel()
        lows=(grid[:,None]*np.arange(0,nb)[None,:]/nb).ravel()
        mat=q(t,rates)*np.exp(-np.outer(t,lows))
        # average e^{-tyr} over [j/nb,(j+1)/nb] = e^{-trj/nb} q(t,r/nb)
        mat=q(t,np.repeat(grid/nb,nb))*np.exp(-np.outer(t,lows))/nb
        n=len(grid);k=mat.shape[1]
        def bounds(s,a,b,c):return sp.hstack([s,sp.csr_matrix((len(s),n)),np.broadcast_to([a,b,c],(len(s),3))])
        x=sp.kron(sp.eye(n),np.ones((nb,1)))
        col=sp.csr_matrix((k,3))
        A=sp.vstack([bounds(mat[t<=1],-1,0,0),bounds(-mat,0,1,0),bounds(-mat[t>=2],0,0,1),
           sp.hstack([sp.eye(k),-x,col]),sp.hstack([-sp.eye(k),-x,col]),sp.csr_matrix(np.r_[np.zeros(k),np.ones(n),np.zeros(3)])],format='csr')
        b=np.zeros(A.shape[0]);b[-1]=1
        result=linprog(np.r_[np.zeros(n+k),1,p-1,-p],A,b,bounds=[(None,None)]*k+[(0,None)]*n+[(None,None)]*3,
            method='highs',options={'primal_feasibility_tolerance':1.e-10,'dual_feasibility_tolerance':1.e-10})
        if not result.success:raise RuntimeError(result.message)
        c=result.x[:k].reshape(n,nb)
        keep=np.where(np.max(abs(c),axis=1)>5.e-10)[0]
        if it<2:
            from scipy.optimize import minimize_scalar
            def f(x):
                z=(grid*x/nb)[:,None];Q=-np.expm1(-z)/np.maximum(z,1.e-300)+(z==0)
                return np.sum(c*Q*np.exp(-z*np.arange(nb)[None,:]))/nb
            H=mat@c.ravel();roots=[]
            for j in range(1,len(t)-1):
                if (H[j]-H[j-1])*(H[j+1]-H[j])<0:
                    sign=np.sign(H[j-1]-H[j])
                    roots.append(minimize_scalar(lambda x:sign*f(x),bounds=(t[j-1],t[j+1]),method='bounded',options={'xatol':1.e-12}).x)
            t=np.unique(np.r_[t,roots])
    return dict(p=p,nb=nb,maxr=R,guesses=result.x[-3:].tolist(),gap=-result.fun,schedule=[[int(round(grid[j]*1.e12))]+np.rint(c[j]*1.e12).astype(np.int64).tolist()for j in keep])
if __name__=='__main__':
    print(json.dumps([solve(p)for p in [.1,.01,.001]]))
