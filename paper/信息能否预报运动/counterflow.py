"""Counter-propagating holes, parity response at a site and a finite ring."""
from density import *
from flint import arb as A,ctx
from math import comb
from fractions import Fraction as F
ctx.prec=110

def population(t,l,L=8192):
    # composite midpoint with an analytic bound on absolute complex error
    def one(sign):
        u=v=A(0)
        theta=A.pi()/(4*L)
        for j in range(L):
            c=(theta*(2*j+1)).cos()
            phase=t*(sign*c-2*l*c*c)
            u+=phase.cos();v+=phase.sin()
        return (u/L)**2+(v/L)**2
    val=(1+one(-1)-one(1))/2
    bound=A.pi()**2/(96*L**2)*(t*(1+4*abs(l))+t*t*(1+2*abs(l))**2)
    # both quadrature means and exact means have modulus <= 1
    return val+A(0,2*bound)

def clean_bounds(v,d=8):
    d10=10**d
    lo=int((v*d10).lower().floor().unique_fmpz())
    hi=int((v*d10).upper().ceil().unique_fmpz())
    assert v>=A(lo)/d10 and v<=A(hi)/d10
    return f'{lo/d10:.{d}f}',f'{hi/d10:.{d}f}'

def tests():
    rows=[]
    for a,b,t in [(2,5,A(1)),(2,5,A.pi()/3),(2,5,A(3)),(1,10,A(7))]:
        l=A(a)/b
        n=population(t,l)
        if float(t)>6:assert n>A(1)/2
        for s in [1,-1]:
            u=n if s>0 else 1-n
            rows.append([s*a/b,float(t),*clean_bounds(u)])
    table('on_site','lambda t n0_min n0_max',rows)
    print(rows)
    p=A(1)/2-A(2)/9*(A.pi()/5).sin()
    # exact binomial tail for odd n, conditional on faithful independent occupations
    out=[]
    for threshold in [20,100,1000]:
        for n in range(1,1000,2):
            v=sum(comb(n,j)*p**j*(1-p)**(n-j) for j in range(n//2+1,n+1))
            if v<A(1)/threshold:
                out.append([1/threshold,n,*clean_bounds(v,10),*clean_bounds(prev,10)])
                break
            assert v>A(1)/threshold
            prev=v
    table('ideal_shots','target odd_n lo hi prev_lo prev_hi',out)
    print(out)

def wave():
    # An occupied mode is removed. Its missing density follows the evolved orbital.
    n=12288
    q=2*pi*np.fft.fftfreq(n)
    k=pi/6
    x=np.arange(-n//2,n//2)
    rows=[];profiles=[]
    for width in [.15,.08,.04]:
        y=(q-k)/width
        g=np.zeros_like(y)
        keep=abs(y)<1
        g[keep]=np.exp(1-1/(1-y[keep]**2))
        g/=np.linalg.norm(g)
        assert np.all(np.cos(q[keep])>0.)
        for lam in [.4,-.4]:
            vel=np.sin(q)-2*lam*np.sin(2*q)
            pred=(vel*g**2).sum()
            assert (np.max(vel[keep])<0 if lam>0 else np.min(vel[keep])>0)
            freq=-np.cos(q)+lam*(1+np.cos(2*q))
            for t in [0.,80.,200.,450.]:
                p=abs(np.fft.fftshift(np.fft.ifft(g*np.exp(-1j*freq*t),norm='ortho')))**2
                mean=x@p
                edge=p[abs(x)>5000].sum()
                err=abs(mean-t*pred)
                assert err<1.e-6 and edge<1.e-10,(width,t,err,edge)
                rows.append([width,lam,t,mean,np.sqrt((x-mean)**2@p),pred,err,edge])
                if width==.08 and t in (0.,200.) and (lam>0 or t>0):
                    profiles.extend([lam,t,a,float(p[n//2+a])]for a in range(-200,401))
    table('holes','width lambda t center rms_width mean_velocity drift_error tail',rows)
    table('profiles','lambda t site missing_density',profiles)
    print('max center error',max(a[-2] for a in rows))
    print([r for r in rows if r[2]==200])

if __name__=='__main__':
    tests()
    wave()
