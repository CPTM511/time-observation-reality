"""One-site phase quench. Convention C_ij=<c_j^dagger c_i> and h_l=H_{l,0}."""
from density import np,pi,table
from scipy.linalg import circulant
from math import gcd

def two_derivatives(h,C):
    A=circulant(h)
    P=C.copy()
    P[0]*=1j
    P[:,0]*=-1j
    def comm(M):return -1j*(A@M-M@A)
    d=comm(P)
    return np.diag(d).real,np.diag(comm(d)).real

def reconstruct(C,R,q,d1,d2,tol=1.e-11):
    """Use C and two initial derivatives of site populations, no hopping input."""
    N=len(C)
    assert N>4*R
    h=np.zeros(N,dtype=complex)
    missing=[]
    for j in range(1,R+1):
        if j%q==0:missing.append(j);continue
        z=((d1[j]+d1[-j])+1j*(d1[-j]-d1[j]))/4
        h[j]=z/C[j,0].conj()
        h[-j]=h[j].conj()
    V=max([j for j in range(1,R+1) if abs(h[j])>tol],default=0)
    if V==0 and missing: raise ValueError('no visible anchor')
    for r in reversed(missing):
        j=V+r
        assert j%q
        z=((d2[j]+d2[-j])+1j*(d2[j]-d2[-j]))/4
        hh=z/C[j,0].conj()
        # convolution of known entries; smaller missing distances do not contribute
        known=sum(h[b]*h[j-b]for b in range(N))
        h[r]=(hh-known)/(2*h[V])
        h[-r]=h[r].conj()
    return h

def ring(N,m,R,rng,hole=False):
    assert 4*R<N and m<N
    j0=rng.integers(0,N)
    q0=2*pi*(j0+(m-1)*.5)/N
    occ=(np.arange(m)+j0)%N
    h=np.zeros(N,dtype=complex)
    h[1]=-.5*np.exp(1j*q0)
    for j in range(2,R+1):
        h[j]=rng.uniform(.005,.018)*np.exp(2j*pi*rng.random())/j
        if hole and j%3==0:h[j]=0.
    h[-R:]=h[1:R+1][::-1].conj()
    a=np.real(np.fft.fft(h))
    # scale perturbations if necessary, keeping an exact filled contiguous arc
    for _ in range(20):
        if np.array_equal(np.sort(np.argsort(a)[:m]),np.sort(occ)):break
        h[2:-1]*=.5
        a=np.fft.fft(h).real
    else:raise ArithmeticError('contiguous sea lost')
    v=np.exp((2j*pi/N)*np.outer(np.arange(N),occ))/np.sqrt(N)
    C=v@v.T.conj()
    return h,C,occ

def direct(h,C,t,angle):
    w=np.fft.ifft(np.exp(-1j*t*np.fft.fft(h).real))
    W=circulant(w)
    W[:,0]*=np.exp(1j*angle)
    return np.diag(W@C@W.T.conj()).real

def run():
    rng=np.random.default_rng(170122)
    rows=[]; obs=[]
    for N,m in [(14,7),(18,9),(21,7),(28,7),(30,12),(33,11),(39,13),
                (40,10),(41,18),(50,25),(51,17),(60,24),(64,16)]:
        for s in range(10):
            q=N//gcd(m,N)
            R=rng.integers(2,(N-1)//4+1)
            h,C,occ=ring(N,m,R,rng,s%2)
            d1,d2=two_derivatives(h,C)
            rec=reconstruct(C,R,q,d1,d2)
            err=np.max(abs(h-rec))
            assert err<1.e-8,(N,s,R,err)
            V=max(j for j in range(1,R+1) if j%q and abs(h[j])>0)
            rows.append([N,m,q,R,R//q,s,V,abs(h[V]),err])
            if s==0:
                for t in [.1,.05,.025,.0125,.00625,.003125,.0015625]:
                    p=direct(h,C,t,pi/2);u=direct(h,C,2*t,pi/2);v=direct(h,C,3*t,pi/2)
                    p0=m/N
                    d=(-11*p0+18*p-9*u+2*v)/(6*t)
                    y=(2*p0-5*p+4*u-v)/(t*t)
                    # Here V is externally fixed via the chosen support, no thresholding.
                    rr=h.copy()
                    for r in range(1,R+1):
                        if r>V and r%q:
                            d[r]=d[-r]=0.
                    rr=reconstruct(C,R,q,d,y)
                    obs.append([N,m,q,R,V,t,np.max(abs(d1-d)),np.max(abs(d2-y)),np.max(abs(rr-h))])
    table('phase_pulse','N filled q R blind case V visible_anchor max_h_error',rows)
    print('pulse error',max(x[-1]for x in rows),'hidden',sum(r[4]>0 for r in rows))
    table('pulse_forward','N filled q R V t d1_err d2_err h_err',obs)
if __name__=='__main__':run()
