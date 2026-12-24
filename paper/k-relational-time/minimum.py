"""Verify lower-bound examples against ALL local outcomes, including tilted axes."""
from parity import *
from scipy.linalg import svdvals

def axes(r,n,rg,trial):
    s=rg.normal(size=(r,n,3))
    if trial==1:s[:,:,2]=0.
    if trial==2:
        for i in range(r):s[i,rg.integers(n),:]=[0,0,1]
    if trial==3 and r:
        s[:,:,:]=s[0,:,:]
    return s/np.linalg.norm(s,axis=2,keepdims=True)

def design(v):
    return np.array([[v[2],v[0]-1j*v[1]],[v[0]+1j*v[1],-v[2]]])

def witness(n,stationary,r,rg,trial):
    # q_A = x with the selected sites flipped. A pair of sites for each flip if stationary.
    assert not stationary or n%2==0
    m=n//2
    x=(1<<m)-1
    full=(1<<n)-1
    ns=1<<r
    s=axes(r,n,rg,trial)
    blocks=[(k,k+m) if stationary else (k,) for k in range(r)]
    weights=[]
    for h,row in enumerate(s):
        z=1.
        for k in blocks[h]:
            bit=(x>>(n-1-k))&1
            term=design(row[k])[1-bit,bit]
            if abs(term)>0:z*=term.conjugate()/term
        weights.append(-1./z)
    P=np.zeros((1<<n,1<<n),complex)
    W=P.copy()
    for mask in range(ns):
        i=x
        c=1.
        for h in range(r):
            if (mask>>h)&1:
                c*=weights[h]
                for k in blocks[h]:i^=(1<<(n-1-k))
        j=i^full
        P[i,i]=P[j,j]=1.
        W[i,j]=c;W[j,i]=c.conjugate()
    P/=2*ns;W/=2*ns
    plus,minus=P+W,P-W
    assert abs(P.trace()-1)<1.e-12
    eig=min(np.linalg.eigvalsh(a).min()for a in [plus,minus])
    assert eig>-1.e-12
    if stationary:
        assert np.max(abs(W-diag_weight(W,sample(n).sum(1))))<1e-12
    contrast=abs(4*W[x,full^x].real)
    assert abs(contrast-2./ns)<1.e-12
    maxgap=0.
    for row in s:
        U=kron(*[np.linalg.eigh(design(v))[1]for v in row])
        # Difference between the probabilities for each full product outcome
        maxgap=max(maxgap,2*np.max(abs(np.diag(U.conj().T@W@U))))
    assert maxgap<1e-12
    return [n,int(stationary),r,trial,ns,eig,maxgap,contrast]

def projectors():
    # Reconstruct the full projector on the admitted state class.
    rows=[]
    Z=np.diag([1.,-1.])
    for n in range(2,9):
        m=n//2;l=(1<<m)-1;r=l^((1<<n)-1)
        p=np.zeros(1<<n);p[l]=p[r]=1/np.sqrt(2)
        Q=np.outer(p,p)
        for stationary in ([False,True] if n%2==0 else [False]):
            P=np.diag(np.diag(Q)).astype(complex)
            k=m if stationary else n
            for j in range(k):
                t=j*pi/k
                M=kron(*([X(t)]*(n-m)+[X(0 if stationary else -t)]*m))
                P+=(-1)**j*M/(2*k)
            if stationary:
                P=diag_weight(P,sample(n).sum(1))
            diff=np.max(abs(P-Q))
            one=''
            if n==2 and stationary:
                U=np.sqrt(2/3)*X(0)+Z/np.sqrt(3)
                V=np.sqrt(2/3)*X(0)-Z/np.sqrt(3)
                M=diag_weight((np.eye(4)+3*kron(U,V))/4,sample(2).sum(1))
                one=np.max(abs(M-Q))
                assert one<1e-12
            assert diff<1.e-12
            rows.append([n,int(stationary),k+1,diff,one])
    write('projectors','sites invariant ordinary_scheme_settings max_difference special_one_setting',rows)

def leakage():
    rows=[]
    for m in range(1,5):
        n=2*m
        for eps in (0,.005,.2,.35,.5):
            # Mix two complementary cat states with equal and opposite reported response.
            p=np.zeros((1<<n,1<<n))
            q=p.copy()
            target=(1<<m)-1;rest=target^((1<<n)-1)
            for op,i,j,v in [(p,0,(1<<n)-1,1),(q,target,rest,-1)]:
                op[i,i]=op[j,j]=.5;op[i,j]=op[j,i]=v*.5
            rho=2*eps*p+(1-2*eps)*q
            ideal=rho[target,rest]*2
            wrong=sum((-1)**j*np.trace(rho@kron(*([X(j*pi/m)]*m+[X(0)]*m))).real/m for j in range(m))
            d=np.sum(svdvals(rho-diag_weight(rho,sample(n).sum(1))))/2
            bias=abs(ideal-wrong)
            assert abs(d-eps)<1e-12 and abs(bias-2*eps)<1e-12
            rows.append([n,eps,d,ideal,wrong,bias])
    write('twirl','N eps distance ideal read error',rows)

if __name__=='__main__':
    rg=np.random.default_rng(47091)
    rows=[witness(n,st,r,rg,j)for n in range(2,8)for st in ([True,False]if n%2==0 else [False])
          for r in range(n//2 if st else n)for j in range(4)]
    write('blind','sites invariant settings trial count min_eig max_outcome_difference target_difference',rows)
    print('maximum probability discrepancy',max(r[-2]for r in rows))
    projectors();leakage()
