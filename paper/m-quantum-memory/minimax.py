"""Minimum maximum per-program total variation; candidate conic calculation.
Only the separate integer verification supplies numerical enclosures."""
from tests import *
import clarabel,scs
from scipy import sparse
from pathlib import Path
mask=np.array([u for u in product([0,1],repeat=4)if 0<sum(u)<4],np.int64)
# Programming arrays use real symmetric block embedding.
def embed(H):
    return np.concatenate([np.concatenate([H.real,-H.imag],axis=-1),
                           np.concatenate([H.imag,H.real],axis=-1)],axis=-2)
def basis_lower(Z,mode='c'):
    i,j=np.tril_indices(32) if mode=='c' else np.triu_indices(32)
    return Z[...,i,j]*np.where(i==j,1,sqrt(2))
def expand(v,mode='c'):
    i,j=np.tril_indices(32) if mode=='c' else np.triu_indices(32)
    H=np.zeros((32,32))
    H[i,j]=H[j,i]=v/np.where(i==j,1,sqrt(2))
    return H
# clarabel uses upper by columns i.e. lower by rows, SCS lower by columns.
def make(k,ppt,mode):
    P=raw[k].reshape(324,4)/N[k]
    B=np.einsum('ahb,sh->asb',G[:,:-1].reshape(324,4,204),mask).reshape(4536,204)
    blocks=[np.column_stack([B,-np.ones(len(B))])]
    rhs=[((P-.25)@mask.T).reshape(-1)]
    for H in ([Q,QT] if ppt else [Q]):
        v=basis_lower(embed(H),mode)/16
        blocks.append(np.column_stack([-v[:-1].T,np.zeros(v.shape[1])]))
        rhs.append(v[-1])
    A=sparse.csc_matrix(np.vstack(blocks));b=np.concatenate(rhs);c=np.eye(205)[-1]
    return A,b,c
def solve(k,ppt,mode='c',tol=1e-8):
    M,b,c=make(k,ppt,mode)
    if mode=='c':
        conf=clarabel.DefaultSettings()
        conf.verbose=False
        conf.tol_gap_abs=conf.tol_gap_rel=conf.tol_feas=tol
        conf.max_threads=1
        conf.max_iter=200
        cones=[clarabel.NonnegativeConeT(4536)]+[clarabel.PSDTriangleConeT(32)]*(1+int(ppt))
        ans=clarabel.DefaultSolver(sparse.csc_matrix((205,205)),c,M,b,cones,conf).solve()
        x=np.array(ans.x);z=np.array(ans.z)
        summary=[str(ans.status),ans.iterations,ans.obj_val,ans.obj_val_dual]
    else:
        data={'A':M,'b':b,'c':c}
        ans=scs.solve(data,{'l':4536,'s':[32]*(1+int(ppt))},
                 eps_abs=tol,eps_rel=tol,verbose=False,max_iters=9000,acceleration_lookback=15)
        x=ans['x'];z=ans['y'];u=ans['info']
        summary=[u['status'],u['iter'],u['pobj'],u['dobj']]
    Z=[expand(v,mode)for v in z[4536:].reshape(-1,528)]
    D=mat(np.r_[x[:-1],1.],Q)/16
    info=[*summary,np.max(abs(M.T@z+c)),np.linalg.eigvalsh(D)[0],np.linalg.eigvalsh(pt(D))[0],
          np.min([np.linalg.eigvalsh(t)[0]for t in Z]),np.max(M[:4536]@x-b[:4536])]
    return x[:-1],z[:4536],np.array(Z),info
def run():
    import sys
    mode=sys.argv[1] if len(sys.argv)>1 else 'c'
    rows=[]
    loc=out/('candidates' if mode=='c' else 'cross');loc.mkdir(exist_ok=True)
    for k in range(len(names)):
        for p in (0,1):
            x,w,Z,s=solve(k,p,mode,1.e-9 if mode=='c'else 5e-6)
            print(k,p,*s[:2],np.round(s[2:],11),flush=True)
            assert np.isfinite(s[2]) and s[5]>-.001 and s[7]>-.001
            v=np.concatenate((x,w,Z.ravel()))
            np.savetxt(loc/(str(k)+str(p)+'.txt'),v,fmt='%.17g')
            rows.append([names[k],p,*s])
    write('tv_'+mode,'time ppt status steps primal dual residual eig pt_eig z_eig cone',rows)
if __name__=='__main__':run()
