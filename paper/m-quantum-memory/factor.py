"""Candidate classical instrument channels using alternating convex optimization.
Heuristic search. Each upper bound needs a direct feasibility check."""
from minimax import *
import sys
pair=np.array([np.kron(a.T,b)for a in sig for b in sig])
TP=np.array([3,7,11,15])
rhs4=np.array([0.,0.,0.,1.])
ind=np.tril_indices(8)
R=embed(pair).transpose(1,2,0)[ind]*np.where((ind[0]==ind[1])[:,None],.25,sqrt(2)/4)
Pa=G.reshape(324,4,205)
D=np.zeros((4536,16,16))
D.reshape(4536,256)[:,keep]=np.einsum('kmj,sm->ksj',Pa,mask).reshape(4536,205)
def targets(k):
    return ((raw[k].reshape(324,4)@mask.T)/N[k]).ravel()
def optimize(k,other,first=True,mixture=False):
    # first=True solves the first part (matrix rows), with input-normalized sum.
    sh=len(other)
    T=np.eye(16)[TP]
    if first:
        if mixture:
            A=np.vstack([np.kron(np.eye(sh),T[:3]),np.tile(T[-1],sh)])
            b=np.r_[np.zeros(3*sh),1.]
        else:
            A=np.tile(T,(1,sh));b=rhs4
        F=np.einsum('zij,kj->zki',D,other)
    else:
        A=np.kron(np.eye(sh),T);b=np.tile(rhs4,sh)
        F=np.einsum('zij,ki->zkj',D,other)
    F=F.reshape(4536,sh*16)
    E=np.kron(np.eye(sh),R)
    M=sparse.csc_matrix(np.vstack([np.column_stack([A,np.zeros(len(b))]),
           np.column_stack([F,-np.ones(4536)]),np.column_stack([-E,np.zeros(sh*36)])]))
    rhs=np.r_[b,targets(k),np.zeros(sh*36)]
    cost=np.r_[np.zeros(sh*16),1.]
    cones=[clarabel.ZeroConeT(len(b)),clarabel.NonnegativeConeT(4536)]+[clarabel.PSDTriangleConeT(8)]*sh
    opt=clarabel.DefaultSettings();opt.verbose=False;opt.max_threads=1
    opt.tol_gap_abs=opt.tol_gap_rel=opt.tol_feas=2.e-8
    ans=clarabel.DefaultSolver(sparse.csc_matrix((len(cost),len(cost))),cost,M,rhs,cones,opt).solve()
    y=np.array(ans.x)
    assert np.isfinite(ans.obj_val)
    return y[:-1].reshape(sh,16),y[-1]
def maps(k,sh,seed=71):
    U=project(inversion(archive[k]/N[k],linmap()))
    rho=np.trace(U.reshape(4,4,4,4),axis1=0,axis2=2)
    v=decomp(rho,pair);v[TP]=rhs4
    s=v.copy();s[:12]*=-.5;s[[12,13,14]]=0.
    n=v/np.max(np.linalg.svd(v.reshape(4,4)[:3,:3],compute_uv=False));n[TP]=rhs4;n[12:15]=0.
    Z=np.array([v,s,n])
    a=np.array([v,s,n]*5)[:sh].copy()
    if seed==0:return a
    rng=np.random.default_rng(seed)
    V=np.eye(2)
    for i in range(1,sh):
        Q=rng.normal(size=(2,2))+1j*rng.normal(size=(2,2))
        L=np.linalg.qr(Q)[0]
        theta=rng.uniform(-np.pi,np.pi)
        if seed==1:
            theta=(i-1)*np.pi/2
            L=np.diag([1,np.exp(1j*(theta+(.45 if k==0 else 0.)))])
        W=L.T.reshape(-1)
        a[i]=decomp(np.outer(W,W.conj())/2,pair)
    return a
def run(k,sh,seed=71,nsteps=12,mixture=False,verbose=True):
    B=maps(k,sh,seed)
    best=1
    floor=np.loadtxt(out/'candidates'/f'{k}1.txt')[:204]
    ref=max((G@np.r_[floor,1.] - raw[k].ravel()/N[k]).reshape(324,4).__matmul__(mask.T).ravel())
    for i in range(nsteps):
        A,t=optimize(k,B,True,mixture)
        B,u=optimize(k,A,False)
        t0=max(np.max(np.einsum('zij,ij->z',D,A.T@B)-targets(k)),0.)
        if verbose:print(k,sh,seed,i,'TV',round(t,10),round(u,10),round(t0,10),
               'gap',round(t0-ref,8),'weights',np.round(A[:,-1],4),flush=True)
        if t0<best:
            best=t0;X=A.copy();Y=B.copy()
        if best<=ref+1.e-7:break
    return X,Y,best
if __name__=='__main__':
    k,sh,seed,n,m=map(int,sys.argv[1:])
    A,B,t=run(k,sh,seed,n,bool(m))
    loc=out/'factored';loc.mkdir(exist_ok=True)
    np.savetxt(loc/f'{k}-{sh}-{seed}-{n}-{m}.txt',np.vstack((A,B)),fmt='%.17g')
