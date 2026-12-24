"""Independent numerical checks: known lifetime mixtures, contour reconstruction, phase estimation and synthetic raw trials."""
import numpy as np,json, math
from scipy.integrate import quad
from numpy.polynomial.chebyshev import chebval
from numpy.polynomial.polynomial import polyfromroots
from scipy.stats import binom
from flint import arb as A,ctx
ctx.prec=340

def matching(m,r,t0=.2,tau=2.):
    # work in x=exp(-r t/m)
    a,c,b=np.exp(-r*np.array([1.,t0,tau])/m)
    y=np.cos(np.pi*np.arange(m+1)/m)
    t=-m/r*np.log((c+a-(c-a)*y)/2)
    z=(c+a-2*b)/(c-a)
    v=np.array([np.prod((z-np.delete(y,i))/(u-np.delete(y,i)))for i,u in enumerate(y)])
    assert abs(sum(abs(v))-np.cosh(m*np.arccosh(z)))<1.e-11*sum(abs(v))
    ts=[np.r_[t[::2]],np.r_[t[1::2],tau]]
    ps=[v[::2],np.r_[-v[1::2],1.]]
    ps=[p/p.sum()for p in ps]
    pred=lambda u:[np.exp(-r*np.outer(u,t))@p for t,p in zip(ts,ps)]
    g=pred(np.arange(m+1)/m)
    assert max(abs(g[0]-g[1]))<1.e-11
    h=pred(np.arange(301)/300)
    return dict(m=m,r=r,short=ts[0].tolist(),long=ts[1].tolist(),w0=ps[0].tolist(),w1=ps[1].tolist(),
       err=max(abs(g[0]-g[1])),p=ps[1][-1],difference=max(abs(h[0]-h[1])))
def checkphase(m,kmax,W,ratio):
    M=ratio*m
    # Lagrange coefficients in ordinary powers by multiplying out the nodal polynomial in Arb
    co=[[A(0)]*(M+1)for i in range(M+1)]
    for j in range(M+1):
        w=[A(1)]
        for i in range(M+1):
            if i!=j:w=[(M*prev-i*curr)/(j-i)for prev,curr in zip([A(0)]+w,w+[A(0)])]
        co[j]=w
    # cosine expansion gives leading coefficients independently of products of sines
    T0=[1];T1=[0,1]
    for i in range(1,m):
        T0,T1=T1,[v*2-u for u,v in zip(T0+[0,0],[0]+T1)]
    score=[]
    var=[]
    for q in map(A,[-1,'-.25','.5',1,2,3,4]):
        E=A(T1[0]);H=A(0)
        for l in range(1,m//2+1):
            k=min(l,kmax)
            mult=sum((-1)**(k+j+l)*math.comb(2*k,j)*(k-j)**(2*l)for j in range(2*k+1))
            Akl=A(mult)*(A(W)/(2*k))**(2*l)/math.factorial(2*l)/(4**k)
            assert abs(Akl)>=(A(W)/(12*l))**(2*l)
            for j in range(M+1):
                c=T1[2*l]*co[j][2*l]/Akl
                p=(q*W*j/(4*k*M)).sin()**(2*k)
                E+=c*p;H+=c*c*p*(1-p)
        exact=sum(w*q**i for i,w in enumerate(T1))
        score.append(float(abs(E-exact).upper()))
        var.append(float(H))
    return dict(m=m,M=M,d=kmax+1,W=W,errors=score,variance_sums=var)
def contour():
    # Two mutually independent contour evaluations of G.13 and G.14 on modest scales.
    y=.21;nu=3.2
    def f(t):return np.exp(-nu*np.pi/2)*np.cosh(nu*np.arccos((1+y)/(t+y)+0j))
    def h(t):
        z=np.arccos((1+y)/(t+y)+0j)
        return f(t)+t*np.exp(-nu*np.pi/2)*nu*np.sinh(nu*z)*(1+y)/(np.sin(z)*(t+y)**2)
    c=np.exp(-nu*np.pi/2)*np.cosh(nu*np.pi/2)
    def inverse(t):
        # Integrate against uniform y first. log(1+t/u)/t = integral_0^1 1/(u+yt)dy.
        def integrand(v):
            z=-y/2+1j*v
            return ((h(z)-c)*np.log(1-t/z)/t).real/np.pi
        ans,e=quad(integrand,0,np.inf,epsabs=3.e-12,epsrel=3.e-12,limit=400)
        return abs(c+ans-f(t))
    err=max(inverse(t)for t in [.001,.25,.75,1,1.1,1.6,2.,2.5,10.])
    assert err<1.e-10
    a=np.arccos((1-y)/(2-y));b=1.38
    def leg(x,s):
        def integrand(v):
            z=x+1j*v
            xq=(np.exp(-s*(y+(1-y)/np.cos(z)))-np.exp(-s*y))*np.exp(-nu*(z-a))*(1+a)/((1+z)*(z-a))
            return xq.real/np.pi
        return quad(integrand,0,50,epsabs=1.e-11,limit=200)[0]
    errb=max(abs((leg(b,s)-leg(0,s))-(np.exp(-2*s)-np.exp(-s*y)))for s in [.01,.2,.6,1.,3.,80.])
    assert errb<1.e-10
    return [float(err),float(errb)]
def draw():
    rng=np.random.default_rng(224087)
    rows=[]
    for item in json.load(open('dust_tails.json')):
        if item['W']!=8 or item['pp']!=100 or item['err']!=0:continue
        n=item['n'];k=item['k']
        U=rng.binomial(n,item['q'],100000)
        V=rng.binomial(n,item['r'],100000)
        row=dict(mode=item['mode'],fp=int(sum(U>=k)),fn=int(sum(V<k)))
        if item['mode']=='joint':
            # Simulate fresh y, a point-mass short time (or mixture with 1% tail), and each quantum outcome.
            b=np.asarray(item['coeff'])
            h=item['v']*np.pi/200
            v=np.arange(len(b))
            for alt in [False,True]:
                def sample():
                    y=rng.uniform(0,1,size=(100,n))
                    T=np.full_like(y,1.e-6)
                    if alt:T[rng.uniform(size=y.shape)<.01]=2.
                    S=(y*T-.5)*h
                    hit=abs(np.polynomial.polynomial.polyval(np.exp(1j*S),b))**2
                    return int(np.sum(((rng.random(size=hit.shape)<hit)&(y>=.85)).sum(axis=1)>=k))
                row['alarm_'+str(alt)]=sum(sample()for _ in range(100))
        rows.append(row)
    return rows
if __name__=='__main__':
    data0=[matching(m,r)for m in range(1,9)for r in [.5,1.,2.,4.]]
    data1=[checkphase(m,k,1,b)for b in [2,3]for m in [4,8,12]for k in [1,m//2]]
    print(json.dumps(dict(grid=data0,score=data1,cauchy=contour(),replicates=draw()),allow_nan=False))
