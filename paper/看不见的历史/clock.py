"""Coherent memory registers, conditional histories and a positive
propagation Hamiltonian. Direct vector calculations independent of recover."""
from histories import *
from math import pi
from scipy.sparse import csr_matrix,eye,kron
from scipy.linalg import eigvalsh
def propagate(k,sgn,acts):
    # System k qubits, reusable record slots k, and final record. All unused
    # record slots start in |0>. Each program produces one coherent history.
    d=2**k
    r=np.arange(2*d*d)
    s=r//(2*d)
    read=r%2
    a=np.zeros(len(s),complex)
    a[r%(2*d)==0]=1./np.sqrt(d)
    def perm(q):
        return csr_matrix((np.ones(len(q)),(q,r)),shape=(len(q),)*2)
    unitaries=[]
    for j,c in enumerate(acts):
        t=(s>>(k-j-1))%2
        if c=='s':
            L=csr_matrix((1j**t,(r,r)),shape=(len(r),)*2)
        elif c=='m':
            L=perm(r^(t<<(k-j)))
        else:
            assert c=='.';L=eye(len(r),format='csr')
        unitaries.append(L)
    B=csr_matrix((np.eye(d)+sgn*tensor([Y]*k))/2)
    R=kron(B,eye(2*d),format='csr')
    F=perm(r^1)
    E=eye(len(s),format='csr')
    unitaries.append((E-R)+F@R)
    Q=[a]
    for u in unitaries:
        assert np.linalg.norm((u.conj().T@u-E).data)<1e-11
        Q.append(u@Q[-1])
    h=np.array(Q)/np.sqrt(len(Q))
    res=np.zeros_like(h)
    for j,u in enumerate(unitaries):
        diff=h[j+1]-u@h[j]
        res[j+1]+=diff/2;res[j]-=u.conj().T@diff/2
    p=np.sum(abs(Q[-1][read==1])**2)
    assert np.max(abs(np.sum(abs(h)**2,axis=1)-1/len(Q)))<1.e-12
    return p,np.linalg.norm(res),h,unitaries
def spectral():
    # Compare full Hermitian spectra with the path Laplacian, twice checked
    # against a literal matrix multiplication on a normalized stationary state.
    rows=[]
    for k in [1,2,3]:
        p,r,h,U=propagate(k,1,'s'*k)
        L,D=h.shape
        a=np.zeros((L,D,L,D),complex)
        for j,u in enumerate(U):
            a[j,:,j,:]+=np.eye(D)/2;a[j+1,:,j+1,:]+=np.eye(D)/2
            a[j+1,:,j,:]-=u.toarray()/2
            a[j,:,j+1,:]-=u.toarray().conj().T/2
        H=a.reshape(L*D,L*D)
        ref=np.repeat(1-np.cos(pi*np.arange(L)/L),D)
        diff=np.max(abs(eigvalsh(H)-ref))
        resid=np.linalg.norm(H@h.ravel())
        assert max(resid,diff)<1.e-11
        rows.append([k,D,L*D,resid,diff,ref[D]])
    table('stationary','early_slots register_dim total_dim residual spectrum_error first_gap',rows)
def run():
    spectral()
    seq=[];rows=[]
    for k in range(1,9):
        h=2**k
        # Compare every possible ordinary/phase experiment through k=6.
        # For larger k use contractions in the local product representation.
        hit=0;total=0;peak=0.;exact=0.;s=set()
        for w in product('01.s',repeat=k):
            u=tensor([v(c)/np.sqrt(2) for c in w])
            flip=(1j**k)*np.array([(-1)**i.bit_count()for i in range(h)])
            d=np.vdot(u,(flip*u)[::-1]).real
            peak=max(peak,abs(d))if w.count('s')<k else peak
            if w.count('s')==k:exact=d
            assert abs(d-int(w.count('s')==k))<1.e-12
            hit+=int(abs(d)>.99);total+=1
        seq.append([k,h,total,hit,peak,exact])
        if k<=4:
            for w in product('.sm',repeat=k):
                for z in [1,-1]:
                    y,r,H,_=propagate(k,z,w)
                    t=(1+z*int(w.count('s')==k))/2
                    assert max(r,abs(y-t))<2.e-12
                    rows.append([k,z,''.join(w),y,t,r])
    table('hidden','phase_count dim events different worst_low all_high',seq)
    table('clock','k sign program positive target residual',rows)
if __name__=='__main__':run()
