"""Convert floating candidates to rational instruments and channels.
Independent certification in classical.py is always required."""
from classical import *
from factor import D,targets,clarabel,TP,rhs4,R,sparse
from scipy.linalg import qr
from math import ceil
def recenter(k,mm,Y,t,ids):
    # Strict interior of the optimal exposed face; Y is fixed in this subproblem.
    n=len(Y)
    E=np.eye(16)[TP]
    if mm:
        A=np.vstack([np.kron(np.eye(n),E[:3]),np.tile(E[-1],n)])
        b=np.r_[np.zeros(3*n),1.]
    else:A=np.tile(E,(1,n));b=rhs4
    V=np.einsum('zij,kj->zki',D,Y).reshape(4536,n*16)
    rhs=targets(k)+float(t)
    if len(ids):
        A=np.vstack((A,V[ids[:-1]]));b=np.r_[b,rhs[ids[:-1]]]
    include=np.ones(4536,bool);include[ids]=False
    active=np.where(include)[0]
    R0=np.eye(8)[np.tril_indices(8)]
    M=sparse.csc_matrix(np.vstack((np.column_stack((A,np.zeros(len(b)))),
                                    np.column_stack((V[active],np.ones(len(active)))),
                                    np.column_stack((-np.kron(np.eye(n),R),np.tile(R0,n))))))
    q=np.r_[np.zeros(16*n),-1]
    v=np.r_[b,rhs[active],np.zeros(36*n)]
    cones=[clarabel.ZeroConeT(len(b)),clarabel.NonnegativeConeT(len(active))]+[clarabel.PSDTriangleConeT(8)]*n
    opt=clarabel.DefaultSettings();opt.verbose=False;opt.max_threads=1
    ans=clarabel.DefaultSolver(sparse.csc_matrix((len(q),len(q))),q,M,v,cones,opt).solve()
    assert np.isfinite(ans.obj_val) and ans.x[-1]>1.e-9,(k,mm,ans.status,ans.x[-1])
    return np.array(ans.x[:-1]).reshape(-1,16)
def prepare(k,mm,Z,smooth=1.e-8):
    X,Y=np.split(Z,2)
    y=Y.copy();y*=1-smooth;y[:,TP]=rhs4
    m=len(X)
    den=10**11
    a=np.rint(y*den).astype(np.int64)
    t0=json.loads((base/'integer-certificates'/f'{k}1.json').read_text())
    lo,hi,_=check(k,1,t0)
    same=lo==hi
    ids=[j for j,w in t0['weights']] if same else []
    u=smooth*40
    if not same:
        gap=max(np.einsum('zij,ij->z',D,X.T@Y)-targets(k))
        t=gap+u
    else:t=hi
    x=recenter(k,mm,a/den,t,ids)
    z=np.rint(x*den).astype(np.int64)
    if mm:z[:,TP[:3]]=0
    z[np.argmax(z[:,-1]),TP]+=np.array([0,0,0,den])-z[:,TP].sum(axis=0)
    b=[F(int(i),den)for i in z.ravel()]
    if same:
        # Enforce all active equalities except the last, which is their sum.
        J=ids[:-1];n=int(N[k])
        K=np.zeros((len(J),256),np.int64)
        K[:,sel]=L[J]
        coeff=np.einsum('lij,mj->lmi',K.reshape(-1,16,16),a).reshape(len(J),-1)
        idx=np.where(np.arange(16*m)%4!=3)[0]
        directions=np.eye(16*m,dtype=np.int64)[idx].T
        if not mm:
            pairs=np.eye(m,dtype=np.int64)[:,:-1];pairs[-1,:]=-1
            directions=np.column_stack([directions,np.kron(pairs,np.eye(16,dtype=np.int64)[:,TP])])
        compact=coeff@directions
        pick=qr(compact.astype(float),pivoting=True,mode='economic')[2][:len(J)]
        diff=[4*hi+F(int(r),n)-F(int(w),den**2)
              for r,w in zip(rhs(k)[J],coeff.astype(object)@z.ravel().astype(object))]
        inv=fmpz_mat(compact[:,pick].tolist()).inv().tolist()
        for j,row in zip(pick,inv):
            delta=den*sum(F(str(x))*v for x,v in zip(row,diff))
            for i in np.where(directions[:,j])[0]:b[i]+=int(directions[i,j])*delta
    e=lcm(*(r.denominator for r in b))
    data={'dx':int(e),'dy':den,'x':np.array([int(e*x)for x in b],dtype=object).reshape(-1,16).tolist(),'y':a.tolist()}
    val=verify(k,mm,data)
    assert not same or val==hi
    return data,val
cases=[(0,0,3,71),(0,1,6,71),(3,0,9,339),(5,0,2,71),(5,1,4,71),
       (6,0,6,71),(6,1,10,339),(7,0,4,71),(7,1,10,339),(8,0,10,339),
       (9,0,2,71),(9,1,10,339),(1,0,13,555),(2,0,22,555),(4,0,22,555)]
def make():
    loc=base/'classical-certificates';loc.mkdir(exist_ok=True)
    for k,mm,n,seed in cases:
        f=out/'smoothed'/f'{k}-{mm}-{n}-{seed}.txt'
        if '--search' in sys.argv or not f.exists():
            from search import go
            Z,_=go(k,mm,n,seed,steps={71:620,339:3400,555:4300}[seed])
        else:Z=np.loadtxt(f)
        data,t=prepare(k,mm,Z)
        path=loc/f"{k}-{'MM' if mm else 'CM'}-{n}.json"
        print(path.name,float(t),flush=True)
        path.write_text(json.dumps(data,separators=(',',':'))+'\n')
if __name__=='__main__':make()
