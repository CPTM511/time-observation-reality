"""Finite-ring structure factors and inversion. Energies in hopping units."""
import numpy as np
from math import pi
import csv
from pathlib import Path
root=Path(__file__).parent/'results'
root.mkdir(exist_ok=True)

def table(file,cols,rows):
    with (root/(file+'.csv')).open('w',encoding='utf-8',newline='') as fp:
        w=csv.writer(fp,lineterminator='\n')
        w.writerow(cols.split())
        for row in rows:
            assert len(row)==len(cols.split()), (file,row)
            w.writerow([format(v,'.10g') if isinstance(v,(float,np.floating))else v for v in row])
    print(file,len(rows),flush=True)

def band(c,q):
    return np.polynomial.chebyshev.chebval(np.cos(q),c)

def sea(c,N):
    q=2*pi*np.fft.fftfreq(N)
    e=band(c,q)
    occupied=abs(q)<pi/2
    assert N%4==2 and occupied.sum()==N//2
    assert e[occupied].max()<e[~occupied].min()
    return q,e,occupied

def modes(c,N,K=None):
    """Independent discrete sum over occupied -> empty transitions."""
    q,e,h=sea(c,N)
    K=K or N//2
    a=2*pi/N
    m=np.zeros((3,K+1))
    for j in range(K+1):
        idx=np.flatnonzero(h&~np.roll(h,-j))
        y=e[(idx+j)%N]-e[idx]
        m[:,j]=a*np.array([len(idx),y.sum(),y@y])
    return m

def first_square(a,J,delta):
    """Integral or lattice sum for the known part, by explicit quadrature."""
    from scipy.special import roots_legendre
    p=np.linspace(0,pi,J+1)
    r=np.arange(1,len(a),2)
    def val(x):
        return a[r]@np.sin(np.outer(r,x))
    if delta is None:
        u,w=roots_legendre(max(80,3*len(a)+30))
        return np.array([.5*k*np.dot(w,(val(.5*k*(1+u))+val(.5*k*(1-u)))**2) for k in p])
    return np.array([delta*np.sum((val(x)+val(k-x))**2)
                 for j,k in enumerate(p) for x in [(np.arange(j)+.5)*delta]])

def retrieve(m,R,finite=True,eps=1e-11):
    """Input contains only the two nontrivial frequency moments and their grid.
    The procedure is intended for noiseless inputs, with separated top coefficient.
    """
    J=m.shape[1]-1
    t=pi/J if finite else None
    p=np.arange(J+1)*pi/J
    M=R//2
    assert J>max(R,4*M)
    a=np.zeros(R+1)
    # DCT-I
    weights=np.ones(J+1);weights[[0,-1]]=.5
    for r in range(1,R+1,2):
        f=-2/J*np.dot(weights*np.cos(r*p),m[0])
        a[r]=f*(np.sin(r*t/2)/t if finite else r/2)
    F=m[1]-first_square(a,J,t)
    b2=np.array([0]+[-2/(J*pi)*np.dot(np.cos(2*r*p[:-1]),(F+F[::-1])[:-1]) for r in range(1,M+1)])
    even=F-p*(b2@(1-np.cos(2*np.outer(np.arange(M+1),p))))
    # Sine coefficients
    s=2/J*np.sin(2*np.outer(np.arange(2*M+1),p[:-1]))@even[:-1]
    b=np.zeros(M+1)
    if b2.max()>eps:
        L=np.flatnonzero(b2>eps)[-1]
        b[L]=np.sqrt(b2[L])
        for r in range(L-1,0,-1):
            l=L+r
            target=s[l]*(2*np.sin(l*t)/t if finite else 2*l)
            known=sum(b[j]*b[l-j] for j in range(r+1,L))
            b[r]=(target-known)/(2*b[L])
    # a_r = coefficient sin rx, b_m = coefficient cos 2mx at q = pi/2 + x
    c=np.zeros(R+1)
    for r in range(1,R+1,2):c[r]=a[r]*(-1)**((r+1)//2)
    for r in range(1,M+1):c[2*r]=b[r]*(-1)**r
    opposite=c.copy();opposite[2::2]*=-1
    return c,opposite,b2,F

def continuum(c,J):
    """Numerical integral in the original occupied momentum coordinates."""
    from scipy.integrate import quad_vec
    out=[]
    for p in np.arange(J+1)*pi/J:
        def terms(q):
            e=band(c,q+p)-band(c,q)
            return np.array([1.,e,e*e])
        val,err=quad_vec(terms,pi/2-p,pi/2,epsabs=2e-13,epsrel=2e-13)
        out.append(val)
    return np.array(out).T

def forms(M,J,t):
    """Columns use a real symmetric, Frobenius-orthonormal basis."""
    ii,jj=np.triu_indices(M)
    w=np.where(ii==jj,1,np.sqrt(2.))
    out=[]
    for l in range(J+1):
        x=(np.arange(l)+.5)*t
        v=np.cos(2*np.outer(x,np.arange(1,M+1)))
        z=v-v[::-1]
        out.append((t*(z.T@z))[ii,jj]*w)
    return np.array(out)

def project(c,F):
    """Small range M<=3 only. Uses all samples and no division by top mode."""
    M=(len(c)-1)//2;J=len(F)-1
    T=forms(M,J,pi/J)
    y,_,rank,_=np.linalg.lstsq(T,F,rcond=1.e-12)
    assert rank==M*(M+1)//2
    i,j=np.triu_indices(M)
    B=np.zeros((M,M));B[i,j]=B[j,i]=y/np.where(i==j,1.,np.sqrt(2.))
    vals,V=np.linalg.eigh(B)
    z=np.sqrt(max(0.,vals[-1]))*V[:,-1]
    u=c.copy();u[2::2]=z*((-1.)**np.arange(1,M+1))
    v=u.copy();v[2::2]*=-1
    return u,v

def random_case(rng,R,holes):
    # Uniform sign of epsilon(q)-epsilon(pi/2) controlled by |T'_r|<=r^2.
    w=rng.choice([-1.,1.],size=R-1)*rng.uniform(.5,1.3,size=R-1)
    if holes:w[rng.random(R-1)<.35]=0
    w[-1]=rng.choice([-1.,1.])*1.3
    if R%2==1 and R>2:w[-2]=rng.choice([-1.,1.])*1.5
    w*=rng.uniform(.45,.94)/np.dot(np.arange(2,R+1)**2,abs(w))
    c=np.r_[0.,-1.,w]
    assert sum(abs(c[j])*j*j for j in range(2,R+1))<1
    return c

def test():
    rng=np.random.default_rng(170121)
    rows=[];curves=[]
    for R in [2,3,4,5,6,8,10,12,16,24]:
        for finite in [True,False]:
            for j in range(24 if finite else 2):
                c=random_case(rng,R,j%2)
                J=4*(R//2)+1+(j%4)*2
                M=modes(c,2*J) if finite else continuum(c,J)
                if j==0 and finite and R==8:
                    for k in range(J+1):
                        curves.append([2*J,k,pi*k/J,*M[:,k]])
                u,v,d,F=retrieve(M[1:],R,finite,eps=5.e-12)
                mirror=c.copy();mirror[::2]*=-1
                gain=min(np.max(abs(c-u)),np.max(abs(c-v)))
                errsq=np.max(abs(d[1:]-c[2::2]**2))
                target=np.max(abs(M-(modes(mirror,2*J) if finite else continuum(mirror,J))))
                assert gain<3e-8 and target<1e-12,(R,j,gain,target,errsq)
                rows.append([R,J,int(finite),j,np.count_nonzero(c),gain,errsq,target])
    table('moments','range J finite case nonzero max_recovery_error magnitude2_error mirror_diff',rows)
    table('example_ring','N j p M0 M1 M2',curves)
    print('max',np.max(np.array(rows)[:,-3:],axis=0))
    # Collect examples outside the assumed conditions: undersampled, aliased or tiny terminal mode.
    fail=[]
    truth=np.array([0,-1,.125,.026,.04,0,-.006])
    for scale in [1.,.1,.001,1e-5,0.]:
        c=truth.copy();c[-1]*=scale
        J=13
        m=modes(c,2*J)
        for sigma in [0.,1.e-11,1.e-9,1.e-7,1.e-5]:
            e=[];f=[]
            for _ in range(60):
                z=m[1:]+sigma*rng.normal(size=m[1:].shape)
                u,v,b2,F=retrieve(z,6,eps=max(1e-13,sigma))
                e.append(min(np.max(abs(c-u)),np.max(abs(c-v))))
                u,v=project(u,F)
                f.append(min(np.max(abs(c-u)),np.max(abs(c-v))))
            fail.append([scale,sigma,np.median(e),np.max(e),np.median(f),np.max(f)])
    table('unstable','last_mode_scale noise median_err max_err median_proj max_proj',fail)
if __name__=='__main__':test()
