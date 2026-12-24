"""Fixed-number Fock-space verification. Fermion signs include all boundary hops."""
from density import np,pi,modes,table,retrieve
from pulse import ring,two_derivatives,reconstruct,direct
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import expm_multiply
from itertools import combinations
from math import gcd

def build(h,occ):
    n=len(h); m=len(occ)
    labels=np.array(list(combinations(range(n),m)))
    D=len(labels)
    F=np.zeros((D,n),np.int8)
    F[np.arange(D)[:,None],labels]=1
    key=1<<np.arange(n)
    ids=F@key
    index=np.full(1<<n,-1,dtype=int)
    index[ids]=np.arange(D)
    ii=[];jj=[];vv=[]
    for a in range(n):
        for b in range(n):
            if a==b or h[a-b]==0:continue
            j=np.flatnonzero((F[:,a]==0)&(F[:,b]==1))
            i=index[ids[j]+key[a]-key[b]]
            assert i.min()>=0
            mask=F[j,min(a,b)+1:max(a,b)].sum(axis=1)%2
            ii.append(i);jj.append(j);vv.append((1-2*mask)*h[a-b])
    i=np.concatenate(ii);j=np.concatenate(jj)
    mat=coo_matrix((np.concatenate(vv),(i,j)),shape=(D,D)).tocsr()
    assert (mat-mat.getH()).nnz==0
    P=np.exp((2j*pi/n)*np.outer(np.arange(n),occ))/np.sqrt(n)
    psi=np.linalg.det(P[labels,:])
    assert abs(np.linalg.norm(psi)-1)<1.e-11
    return F,mat,psi

def many(h,occ,R):
    N=len(h)
    F,H,psi=build(h,occ)
    E=np.vdot(psi,H@psi).real
    res=np.linalg.norm(H@psi-E*psi)
    assert res<1e-10
    ediff=None
    if len(F)<=400:
        ediff=E-np.linalg.eigvalsh(H.toarray())[0]
        assert abs(ediff)<1.e-10
    P=psi*np.exp(.5j*pi*F[:,0].astype(float))
    d=-1j*(H@P)
    dd=-1j*(H@d)
    d1=2*(P.conj()*d).real@F
    d2=2*((P.conj()*dd).real+abs(d)**2)@F
    v=np.exp((2j*pi/N)*np.outer(np.arange(N),occ))/np.sqrt(N)
    C=v@v.T.conj()
    dc=two_derivatives(h,C)
    dh=np.max(abs(h-reconstruct(C,R,N//gcd(N,len(occ)),d1,d2)))
    ddiff=max(np.max(abs(d1-dc[0])),np.max(abs(d2-dc[1])))
    assert dh<2e-8 and ddiff<1e-10
    diff=0.
    for t in [.37,pi/3]:
        y=expm_multiply(-1j*t*H,P)
        diff=max(diff,np.max(abs((abs(y)**2@F)-direct(h,C,t,pi/2))))
    assert diff<1.e-10
    return [N,len(occ),R,len(F),res,ediff if ediff is not None else 'n/a',ddiff,dh,diff],(H,E,F,psi)

def fock_modes(data):
    H,E,F,psi=data
    N=F.shape[1]
    out=[]
    for i in range(1+N//2):
        v=(F@np.exp((2j*pi*i/N)*np.arange(N))-(F[0].sum() if i==0 else 0))*psi
        w=H@v-E*v
        out.append([np.vdot(v,v).real,np.vdot(v,w).real,np.vdot(w,w).real])
    return np.array(out).T*(2*pi/N)

def run():
    rows=[];dsf=[];time=[]
    rng=np.random.default_rng(170123)
    for n,m,R in [(6,3,1),(9,3,2),(10,5,2),(12,4,2),(13,5,3),(14,7,3),(15,5,3)]:
        h,C,occ=ring(n,m,R,rng)
        row,data=many(h,occ,R)
        rows.append(row)
    for n,c in [(10,[0,-1,.4]),(18,[0,-1,.132,.01,-.02])]:
        h=np.zeros(n,dtype=complex)
        h[1:len(c)]=np.array(c[1:])/2
        h[1-len(c):]=h[1:len(c)][::-1]
        occ=np.flatnonzero(abs(np.fft.fftfreq(n))<.25)
        R=len(c)-1
        row,data=many(h,occ,R)
        rows.append(row)
        M=fock_modes(data)
        d=np.max(abs(M-modes(c,n)))
        u,v,_,_=retrieve(M[1:],R)
        err=min(np.max(abs(c-u)),np.max(abs(c-v)))
        assert d<1.e-10 and err<1.e-9
        dsf.append([n,len(data[2]),R,d,err])
        print(n,len(data[2]),d,err,flush=True)
        del data
    for z in [-.4,.4]:
        n=6
        h=np.array([0,-.5,z/2,0,z/2,-.5],dtype=float)
        F,H,psi=build(h,np.array([0,1,5]))
        P=psi*(1-2*F[:,0])
        for t in [pi/12,pi/6,pi/3,pi/2,2*pi/3,pi,4,7]:
            y=expm_multiply(-1j*t*H,P)
            n0=abs(y)**2@F[:,0]
            pred=.5-4/9*np.sin(t/2)*np.sin(1.5*z*t)
            assert abs(n0-pred)<2.e-12
            time.append([z,t,n0,pred,abs(pred-n0)])
    table('manybody','N m R dim eigen_residual energy_error derivatives hopping pulse_read',rows)
    table('many_moments','N dim R max_moment_err max_band_err',dsf)
    table('six','lambda t n0 exact abs_err',time)
    print('max many error',np.max(np.array([r[-3:]for r in rows]),axis=0))

if __name__=='__main__':run()
