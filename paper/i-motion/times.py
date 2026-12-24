"""One or two finite delays. Forward simulation is independent of the fitted model."""
from pulse import *
from scipy.optimize import least_squares

def unpack(v,R,N):
    h=np.zeros(N,complex)
    h[1:R+1]=v[:R]+1j*v[R:]
    h[-R:]=h[1:R+1][::-1].conj()
    return h

def pack(h,R):
    return np.r_[h[1:R+1].real,h[1:R+1].imag]

def fit(y,N,R,times,C):
    # Known range, state, and the prescribed phase, with no reference hopping input.
    q=2*pi*np.arange(N)/N
    a=np.outer(q,np.arange(1,R+1))
    G=np.c_[2*np.cos(a),2*np.sin(a)]
    n=np.fft.fft(C[:,0]).real
    mu=C[0,0].real
    alpha=1j-1
    def f(v,jac=False):
        z=[]
        for t in times:
            ev=np.exp(-1j*t*(G@v))
            w=np.fft.ifft(ev);c=np.fft.ifft(ev*n)
            if jac:
                W=np.fft.ifft((-1j*t*ev)[:,None]*G,axis=0)
                D=np.fft.ifft((-1j*t*ev*n)[:,None]*G,axis=0)
                z.append(2*np.real(alpha*(W*c.conj()[:,None]+D.conj()*w[:,None])
                                   +2*mu*W*w.conj()[:,None]))
            else:
                z.append(2*np.real(alpha*w*c.conj())+2*mu*abs(w)**2)
        return np.concatenate(z)
    # Initialize by the leading visible derivative; leave every invisible entry at zero.
    v=np.zeros(2*R)
    for j in range(1,R+1):
        if abs(C[j,0])>1.e-9:
            d1=(y[j]-mu)/times[0];d2=(y[N-j]-mu)/times[0]
            r=((d1+d2)+1j*(d2-d1))/(4*C[j,0].conj())
            v[j-1],v[R+j-1]=r.real,r.imag
    obs=y-mu
    def resid(x):return f(x)-obs
    opt=least_squares(resid,v,jac=lambda z:f(z,True),method='lm',ftol=1.e-13,
                      xtol=1.e-13,gtol=1.e-13,max_nfev=100)
    out=unpack(opt.x,R,N)
    return out, np.linalg.norm(opt.fun), np.linalg.svd(opt.jac,compute_uv=False)[-1], opt.nfev

def rank_test():
    from density import forms
    rows=[]
    for M in range(1,33):
        J=4*M+1
        T=forms(M,J,pi/J)
        s=np.linalg.svd(T,compute_uv=False)
        r=np.count_nonzero(s>1.e-10)
        assert r==max(1,3*M-3)
        rows.append([M,J,T.shape[1],r,s[0],s[r-1],max(s[r:],default=0)])
    table('rank','M J num_unknown Gram_rank s1 last_nonzero first_rest',rows)

def run():
    rank_test()
    rng=np.random.default_rng(170127)
    rows=[]
    # Include a case where the guaranteed one-delay condition fails: V=1 below R.
    for N,m,R,holes in [(18,9,2,False),(26,13,4,True),(35,7,6,False),
                        (39,13,5,False),(50,25,5,False),(66,33,8,False)]:
        h,C,occ=ring(N,m,R,rng,holes)
        q=N//gcd(N,m)
        V=max(j for j in range(1,R+1) if abs(h[j])>0 and j%q)
        vmax=max(j for j in range(1,R+1) if j%q)
        for t in (.005,.025,.1,.25,.5,1.,2.,4.):
            for k in (1,2):
                ts=[j*t for j in range(1,k+1)]
                truth=np.concatenate([direct(h,C,u,pi/2) for u in ts])
                for noise in (0.,1.e-7,1.e-4):
                    z=truth+rng.normal(0,noise,len(truth))
                    out,d,s,steps=fit(z,N,R,ts,C)
                    err=np.max(abs(out-h))
                    rows.append([N,m,R,V,vmax,t,k,noise,err,d,s,steps])
    table('delays','N m R V Vmax delay num_delays noise max_h_error residual sigma_min steps',rows)
    a=np.array(rows)
    for k in [1,2]:
        for noise in [0,1.e-7,1.e-4]:
            z=a[(a[:,6]==k)&(a[:,7]==noise)&(a[:,3]==a[:,4])&(a[:,5]==.25)]
            print(k,noise,len(z),np.median(z[:,8]),max(z[:,8]))
    print('worst',a[a[:,8].argmax()])

if __name__=='__main__':run()
