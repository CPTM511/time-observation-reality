"""One delay, five adjacent phase patterns. Finite aperture is only a numerical test."""
from density import np,pi,table,sea,band

def simulate(c,N,t):
    q,e,f=sea(c,N)
    w=np.fft.ifft(np.exp(-1j*t*e))
    g=np.fft.ifft(f*np.exp(-1j*t*e))
    cov=np.fft.ifft(f.astype(float))
    d=[0,1]
    H=np.column_stack([np.roll(w,r) for r in d])
    K=np.column_stack([np.roll(g,r) for r in d])
    C=cov[np.subtract.outer(d,d)]
    θ=2*pi*np.arange(5)/5
    profiles=[]
    for a in θ:
        V=H*(np.exp(1j*a*np.array([1,-1]))-1)
        y=cov[0]+2*np.real(V*K.conj()).sum(axis=1)+(V@C*V.conj()).sum(axis=1)
        assert np.max(abs(y.imag))<1e-13 and y.real.min()>=0 and y.real.max()<=1
        profiles.append(y.real)
    z=np.exp(-2j*θ)@np.array(profiles)/(5*C[0,1])
    err=np.max(abs(z-w*np.roll(w,1).conj()))
    assert err<2.e-14
    return np.array(profiles),C[0,1],w,err

def inverse(Y,C,t,K):
    """No hopping range given to the inverse. Solve one relative scale by row orthogonality."""
    N=Y.shape[1]
    z=np.exp(-4j*pi*np.arange(5)/5)@Y/(5*C)
    if np.min(abs(z[np.arange(-K+1,K+1)]))<5.e-16:return None
    u=np.zeros(N,complex)
    u[0]=1
    for r in range(1,K+1):
        u[r]=z[r]/u[r-1].conj()
        u[-r]=z[-r+1].conj()/u[-r+1].conj()
    E=u[::2]
    O=u[1::2]
    a=np.array([np.vdot(v,np.roll(v,lag)) for v in (E,O) for lag in range(1,K)]).reshape(2,-1)
    denom=np.vdot(a[0],a[0]).real
    if not denom>0:return None
    t4=-np.vdot(a[0],a[1]).real/denom
    if not t4>0 or not np.isfinite(t4):return None
    x=t4**.25
    u[::2]*=x;u[1::2]/=x
    spec=np.fft.fft(u)
    e=-np.unwrap(np.angle(spec))/t
    return u,e-e.mean(),np.max(abs(abs(spec)-1))

def run():
    rng=np.random.default_rng(170142)
    N=2046
    rows=[]
    for i,c in enumerate([[0,-1,.4],[0,-1,-.4],[0,-1,.12,.03,.04]]):
        for t in (1.,4.,12.,35.):
            Y,C,w,err=simulate(c,N,t)
            q,e,f=sea(c,N)
            for K in sorted(set([4,10,20,40,60,80,100])):
                for noise in [0.,1e-12,1e-8,1e-5]:
                    y=Y+rng.normal(0,noise,Y.shape)
                    obj=inverse(y,C,t,K)
                    if obj is None:
                        rec=['scale_failed','','']
                    else:
                        u,E,s=obj
                        rec=['candidate',np.max(abs(E-e)),s]
                    rows.append([i,t,K,noise,err,np.min(abs(w[np.arange(-K,K+1)])),
                                 np.linalg.norm(w[K+1:-K]),*rec])
    table('five_phase','band t K noise product_error weakest tail_norm status band_error modulus_error',rows)
    print('scale fail',sum(row[7]=='scale_failed' for row in rows))

if __name__=='__main__':run()
