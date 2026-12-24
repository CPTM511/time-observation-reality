"""Adaptive reconstruction in branch coordinates. The only real input from
the experiment is oracle(word), a signed joint probability at the next slot.
The candidates are chosen without reading a state vector or a projector."""
from histories import *
from scipy.linalg import qr
from math import log2
def basis(d,real=False):
    R=[]
    for j in range(d):
        M=np.zeros((d,d),complex);M[j,j]=1;R.append(M)
        for k in range(j):
            for a in ([1.] if real else [1.,1j]):
                M=np.zeros((d,d),complex)
                M[j,k]=a/np.sqrt(2);M[k,j]=np.conj(M[j,k]);R.append(M)
    return np.stack(R)
def features(V,B):
    X=np.array([v for word,v in V])
    return np.einsum('nij,sji->ns',X[:,:,None]*np.conj(X[:,None,:]),B).real
def select(V,real=False,tol=2.e-8):
    R=features(V,basis(len(V[0][1]),real))
    f=R.shape[1];S=[]
    for q in range(max(w.count('s')for w,v in V)+1):
        group=[i for i,(w,_)in enumerate(V)if w.count('s')==q]
        T=R[group].T
        if S:
            U=np.linalg.qr(R[S].T)[0]
            T-=U@(U.T@T)
        Q,A,p=qr(T,mode='economic',pivoting=True)
        m=min(f-len(S),sum(abs(np.diag(A))>tol))
        S.extend(group[i]for i in p[:m])
        if len(S)==f:break
    return [V[i]for i in S],R[S]
def gram_recover(n,d,oracle,real=False,cost=None):
    # Retain full Hermitian features even with a real prior. Imaginary
    # components can be rotated back to real by a later phase.
    k=min(n-1,d.bit_length()-1) if cost is None else cost
    if real:k-=k%2
    V=[('',np.ones(1,dtype=complex))]
    dimension=1
    maps=[];stat=[]
    for j in range(n):
        tests,A=select(V,real)
        size=basis(dimension,real)
        if len(tests)<len(size):
            raise ArithmeticError(('insufficient span',j,dimension,len(tests),len(size)))
        h=np.array([oracle(w)for w,_ in tests])
        cond=np.linalg.cond(A)
        coeff=np.linalg.solve(A,h)
        obs=np.einsum('k,kij->ij',coeff,size)
        e,g=np.linalg.eigh(obs)
        err=max(0,max(abs(e))-1)
        if err>1.e-4:raise ArithmeticError(('edge',j,err))
        F=[]
        for sg in (1,-1):
            q=(1+sg*e)/2
            m=q>5.e-8
            F.append(np.sqrt(q[m,None])*g[:,m].conj().T)
        u,t=(len(a)for a in F)
        P=np.vstack([F[0],np.zeros_like(F[1])])
        M=np.vstack([np.zeros_like(F[0]),F[1]])
        maps.append((P,M))
        stat.append([j+1,dimension,len(tests),max(w.count('s')for w,_ in tests),u,t,cond,err])
        dimension=u+t
        if dimension>d:raise ArithmeticError(('bad rank',j,u,t))
        if j==n-1:break
        grown=[(w+s,(a*P+b*M)@v)for w,v in V for s,(a,b)in rows.items()
               if w.count('s')+int(s=='s')<=k]
        V,_=select(grown)
    return maps,stat
def predict(maps,word):
    x=np.ones(1,complex)
    for s,(P,M)in zip(word,maps):
        a,b=v(s)
        x=(a*P+b*M)@x
    return np.vdot(x,x).real
def regauge(maps):
    # Build an ordinary pure state and one projector per slot in a *common*
    # final Hilbert space by transporting all preceding prefix subspaces.
    d=len(maps[-1][0]);V=np.eye(d)
    G=[]
    for A,B in maps[::-1]:
        used=np.diag(np.linalg.norm(A,axis=1)>1.e-10).astype(float)
        G.append(V@used@V.conj().T)
        V=V@(A+B)
    return V[:,0],G[::-1]
def verify(n,d,s,rng,real,k0=None):
    test=lambda w:contrast(s,w)
    L,info=gram_recover(n,d,test,real,k0)
    q=regauge(L)
    res=0;trials=0
    for _ in range(250):
        w=[rng.choice(['0','1','.','s'])if rng.random()<.53 else rng.random()*np.pi*2 for j in range(n)]
        a,b,c=prob(s,w),predict(L,w),prob(q,w)
        res=max(res,abs(a-b),abs(a-c));trials+=1
    # An additional phase-only probe has unit branch weight.
    for _ in range(15):
        w=[rng.uniform(-np.pi,np.pi)for j in range(n-1)]+['0']
        res=max(res,abs(prob(s,w)-prob(q,w)));trials+=1
    gram=0
    if n<=9:
        for A,B in zip(branches(s),branches(q)):
            gram=max(gram,np.linalg.norm(A.conj().T@A-B.conj().T@B))
    else:gram=np.nan
    v=np.array(info)
    return [n,d,int(real),max(v[:,3]),sum(v[:,2]),int(sum(min(d*d,4**i)for i in range(n))),len(q[0]),max(v[:,-2]),res,gram,trials],info
def run():
    rng=np.random.default_rng(407602)
    records=[];rows=[]
    for real in [False,True]:
        for d in range(1,11):
            for n in [4,7,9,20]:
                s=random_source(n,d,rng,real)
                try:
                    r,z=verify(n,d,s,rng,real)
                except ArithmeticError as e:
                    print('warning',real,d,n,e,flush=True);continue
                records.append(['random',*r])
                rows.extend([['random',n,d,int(real),*a]for a in z])
    for k in range(1,5):
        for sg in [1,-1]:
            r,z=verify(k+1,2**k,witness(k,sg),rng,k%2==0)
            records.append([f'parity{sg}',*r])
            rows.extend([[f'parity{sg}',k+1,2**k,int(k%2==0),*a]for a in z])
    table('reconstruct','case n d real cost queries cap final_rank conditioning max_prob_error gram_error probes',records)
    table('stages','case n d real step rank queries cost plus minus conditioning edge',rows)
    print('max prob',max(r[-3]for r in records),'max gram',np.nanmax([r[-2]for r in records]))
if __name__=='__main__':run()
