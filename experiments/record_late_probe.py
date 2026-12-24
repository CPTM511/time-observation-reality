"""Synthetic best response search, not certificates."""
import numpy as np,json
from record_memory import grades
def run(d,k,seed):
    rng=np.random.default_rng(seed)
    H=grades(d)
    X=rng.normal(size=(4,k))+1j*rng.normal(size=(4,k))
    X=X/np.linalg.norm(X)
    x=X.flatten()
    q=0.
    for _ in range(400):
        A=X.conj().T@H@X
        m,U=np.linalg.eigh(A)
        y=(U*np.sign(m[:,None,:]))@U.conj().transpose(0,2,1)
        L=sum(np.kron(B,Y.T) for B,Y in zip(H,y))
        w,v=np.linalg.eigh(L)
        X=v[:,-1].reshape(4,k)
        if w[-1]-q<1.e-13:break
        q=w[-1]
    m,U=np.linalg.eigh(X.conj().T@H@X)
    ev,V=np.linalg.eigh(X@X.conj().T)
    r=np.einsum('i,kij,j->k',V[:,0].conj(),H,V[:,0]).real
    z=np.einsum('ki,ikl->l',H[0],H) if False else np.array([np.trace(g@X@X.conj().T).real for g in H])
    return dict(aux=d,seq=seed,score=float(np.sum(abs(m))/d),ev=ev.tolist(),null=r.tolist(),means=z.tolist(),answers=m.tolist(),iterations=_+1)
if __name__=='__main__':
    print(json.dumps({d:[run(d,3,j+100*d) for j in range(36)] for d in [4,5]},indent=1))
