"""Scale tests, aliases and critical lattice examples. Synthetic values only."""
from math import comb
import numpy as np
from scipy.special import sici
from scipy.integrate import quad
from flint import ctx, arb
from na_model import emit
from na_scale import loss
pi=np.pi
def weights(k):return np.array([(-1)**j*j*j*comb(2*k,k-j)for j in range(1,k+1)])
def F(t):
    t=np.array(t,dtype=float)
    t2=t*t
    # stable small-argument expansion for Si(t)/t
    q=np.abs(t)<.002
    return np.where(q,t2*(1/18-t2/600+t2*t2/35280),1-sici(t)[0]/np.where(q,1,t))
def moment(k,x):
    v=weights(k)
    return F(x[:,None]*np.arange(1,k+1))@v
def via_integral(k,x):
    f=lambda t:(4*np.sin(t/2)**2)**k
    return .5*(f(x)/x+quad(lambda t:f(t)/t**2,0.,x,epsabs=2.e-12,limit=350)[0])/x
def via_ball(k):
    return sum(int(a)*(1-(arb.pi()*j).si()/(arb.pi()*j))for j,a in enumerate(weights(k),1))
def checks():
    r=np.random.default_rng(210318)
    ctx.prec=206
    table=[]
    for k in range(2,11):
        w=weights(k)
        for q in range(k-1):
            assert sum(int(v)*i**(2*q)for i,v in enumerate(w,1))==0
        x=r.uniform(.2,66.,50)
        a=moment(k,x)
        b=np.array([via_integral(k,z)for z in x])
        err=max(abs(a-b))/4**k
        assert err<1.e-10
        c=via_ball(k+1)/via_ball(k)
        assert c<4 and c>4-arb(2)/(k+1)
        t=np.linspace(1.,300.,10001)
        ratio=moment(k+1,t)/moment(k,t)
        assert max(ratio)<float(c)
        table.append(dict(k=k,C=str(c),maxgrid=max(ratio),err=err))
    # a cone check for synthetic mixtures and the 18 nm proposal
    grid=np.linspace(.05,6*pi,1500)
    C=moment(4,grid)/moment(3,grid)
    x=np.array([.7,1.7,pi,5.1,25.4])
    tau=r.exponential(size=(3000,len(x)))
    G=np.array([moment(k,x) for k in range(3,10)])
    moments=tau@G.T
    M=moments/(4.**np.arange(3,10))
    assert np.min(M)>0 and np.max(M[:,1:]/M[:,:-1])<1
    for t in range(1,7):
        assert np.min((-1)**t*np.diff(M,n=t,axis=1))>0
    # Fourth damping from an independent quadrature with the physical mass
    from na_model import massradius,nm,L,mm,const
    def make(x,rate=2.84):
        rho=massradius(171.)/(10*nm)
        a=2*L/158*(171.*mm/const.m_e)**2/1.e15/rate*9*np.sqrt(2/pi)/rho**2
        from scipy.special import spherical_jn
        return np.array([a*quad(lambda z:np.exp(-z*z/2)*spherical_jn(1,rho*z)**2*float(F(j*x*z/10)),0.,11.,epsabs=2.e-12)[0] for j in range(1,5)])
    D=make(18.)
    assert np.max(abs(D[:3]-loss(18.)))<1.e-12
    L3=weights(3)@D[:3];L4=weights(4)@D
    return dict(table=table,M3=L3,M4=L4,ratio=L4/L3,D=D,grid=grid[6::2],C=C[6::2],cone=3000,nontri=4*(1-np.cos(1.5*pi))**2*np.sin(1.5*pi)/(1.5*pi))
def example(A,B,z,ID):
    # H(s)=sin(As)sin(Bs)=(cos(as)-cos(bs))/2 with a=|A-B|, b=A+B.
    # mu=(delta_b - delta_a)/2; J mu = (b^2 delta_b-a^2 delta_a-x 1_(a,b)dx)/2
    a=abs(A-B);b=A+B
    t,w=np.polynomial.legendre.leggauss(320)
    u=.5*(a+b+(b-a)*t)
    c=.5*(b-a)*w
    # Give each spectrum a nonnegative offset so the full losses match.
    left=b*b*F(b*z)/2
    right=a*a*F(a*z)/2+F(z[:,None]*u)@(u*c)/2
    dc=(b*b-a*a)/4
    err=left-right-dc+np.sin(A*z)*np.sin(B*z)/z**2
    assert np.max(abs(err))<2.e-11
    return dict(key=ID,ab=[a,b],dc=dc,fullgap=np.max(abs(left-right-dc)),formula=np.max(abs(err)),n=len(z))
def alias():
    z=np.arange(1.,71.)
    K=[example(pi,.55,z,'single'),example(pi,.55,2*z,'nested'),example(pi,.55,np.sqrt(2)*z,'new'),
       example(pi,pi/np.sqrt(2),np.r_[z,np.sqrt(2)*z],'two'),example(pi,.55,(2+1.e-4*np.sqrt(2))*z,'almost')]
    # Four distinct irrational-ratio grids. Even product of four sine factors,
    # exactly zero total mass change. Multiply out as a signed cosine series.
    import itertools
    steps=np.sqrt([1.,2.,3.,5.])
    radii=pi/steps
    e=np.array([v for v in itertools.product([-1,1],repeat=4)if v[0]==1])
    q=np.abs(e@radii)
    mu=-np.prod(e,axis=1)/8
    assert abs(mu@(q*q))<1.e-13
    intervals=np.sort(np.r_[q,0.])
    points=[];coeffs=[]
    t,w=np.polynomial.legendre.leggauss(180)
    for a,b in zip(intervals[:-1],intervals[1:]):
        h=.5*(a+b+(b-a)*t)
        points.extend(h)
        coeffs.extend(-h*w*(b-a)/2*np.sum(mu[q>=(a+b)*.5]))
    v=np.r_[points,q];weights0=np.r_[coeffs,mu*q*q]
    probe=(steps[:,None]*z[:16]).ravel()
    out=F(probe[:,None]*v)@weights0
    u=np.linspace(.1,3.,200)
    other=F(u[:,None]*v)@weights0
    assert abs(out).max()<1.e-10 and abs(other).max()>.1
    assert np.max(abs(other+np.prod(np.sin(u[:,None]*radii),axis=1)/u**2))<1.e-10
    return dict(rows=K,crit4=dict(steps=steps,B=radii.sum(),radii=q,mix=mu,null=max(abs(out)),offgrid=max(abs(other)),total=weights0.sum()))
if __name__=='__main__':emit(dict(scale=checks(),alias=alias()))
