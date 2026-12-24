"""Finite ring: additional phase pairs avoid divisions by small propagator entries."""
from density import np,pi,table
from pulse import ring

def profiles(h,C,t):
    n=len(h);J=n//2
    theta=2*pi*np.arange(5)/5
    amp=np.exp(1j*np.outer(theta,np.array([1,-1])))-1
    w=np.fft.ifft(np.exp(-1j*t*np.fft.fft(h).real))
    g=np.fft.ifft(np.exp(-1j*t*np.fft.fft(h).real)*np.fft.fft(C[:,0]).real)
    readings=[]
    for r in range(1,J+1,2):
        j=[0,r]
        V=np.column_stack([np.roll(w,a) for a in j])
        D=np.column_stack([np.roll(g,a) for a in j])
        W=V[None,:,:]*amp[:,None,:]
        Y=(C[0,0]+2*np.real((W*D.conj()).sum(axis=-1))+
           ((W@C[np.ix_(j,j)])*W.conj()).sum(axis=-1)).real
        readings.append(Y)
    return np.array(readings)

def recover(records,C,t):
    n=len(C);s=n//2
    P=np.full((s,s),np.nan+0j)
    for row,z in enumerate(records):
        r=2*row+1
        y=np.exp(-4j*pi*np.arange(5)/5)@z/(5*C[0,r])
        # product w_i w_{i-r}^*
        for i in range(n):
            j=(i-r)%n
            if i%2==0:P[i//2,j//2]=y[i]
            elif r<s:P[j//2,i//2]=y[i].conj()
    assert np.isfinite(P).all()
    u,v,w=np.linalg.svd(P)
    if v[0]>=.5 or v[0]<=1.e-13:return None,v[0],v[1]
    m=.5+.5*np.sqrt(1-4*v[0]*v[0])
    f=np.zeros(n,dtype=complex)
    f[::2]=np.sqrt(m)*u[:,0]
    f[1::2]=(v[0]/np.sqrt(m))*w[0].conj()
    es=np.fft.fft(f)
    energy=-np.angle(es*es[0].conj())/t
    return energy-energy.mean(),v[0],v[1]

def run():
    rng=np.random.default_rng(170145)
    rows=[]
    for N in [10,18,26,34,50,98]:
        for rep in range(4):
            h,C,o=ring(N,N//2,2*(N//10),rng,rep%2)
            E=np.fft.fft(h).real
            t=1.2/np.ptp(E)
            Y=profiles(h,C,t)
            for noise in (0.,1e-10,1.e-7,1.e-4):
                z=Y+noise*rng.uniform(-1,1,Y.shape)
                out,a,b=recover(z,C,t)
                if out is None:err='no_scale'
                else:err=np.max(abs(E-out))
                if not noise:assert err<1.e-11
                rows.append([N,rep,t,noise,len(Y)*5,a,b,err])
    table('cross','N case time noise_bound profiles singular1 singular2 max_error',rows)
    for noise in (0.,1e-10,1.e-7,1.e-4):
        print(noise,max(t[-1] for t in rows if t[3]==noise))

if __name__=='__main__':run()
