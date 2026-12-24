"""Finite observations of a twist-free pencil: exact support formulas and synthetic tests only."""
from math import exp,log,sqrt,cosh,sinh,acosh,hypot
from scipy.optimize import brentq, minimize_scalar, minimize
import numpy as np,json
def sh(h):return sinh(h)/h if h!=0 else 1.
def front(z,y):
    h=hypot(z,y)
    # formula stable at large z by writing h-|z|=y^2/(h+|z|)
    if h==0:return 1.,1.
    d=y*y/(h+abs(z))
    a=.5*(exp(d)*(1+abs(z)/h)+exp(-abs(z)-h)*d/h)
    b=.5*(exp(abs(z)+h)*d/h+exp(-d)*(1+abs(z)/h))
    return (b,a) if z>=0 else (a,b)
def root1(a,y):
    assert y>0 and a>1
    if front(-300.,y)[0]>a:return -float('inf')
    return brentq(lambda z:front(z,y)[0]-a,-300.,300.)
def data(s,logd,ell,q):
    p=1-q
    return p*(logd-ell),sqrt(p*q)*(logd+(p/q)*ell)
def start(t,logd,ell,q):
    return (1-q*exp((1/q-1)*(logd-log(t)+ell)))/t
def route(samples,q,teacher=False):
    v=np.array(samples,dtype=float)
    t,d,g=v.T
    x,f=data(t,d,g,q)
    u=start(t[0],d[0],g[0],q)
    rows=[]
    for i in range(1,len(t)):
        T=t[i]-t[i-1]
        R=exp(x[i]-x[i-1]); y=abs(f[i]-f[i-1])
        a=(1+T*u)/R
        rows.append([a,y,u])
        if a<=1 or i==len(t)-1:return a-1,rows
        if y>0:
            z=root1(a,y)
            if not np.isfinite(z):return -1.e7,rows
            b=front(z,y)[1]
        else:b=1.
        u=(1-b/R)/T
    raise ValueError
def measures(s,g,d=None):
    return list(zip(s,np.log(np.array(s) if d is None else np.array(d)),g))
def support(q,r,x,y):
    if q==0:return r*(exp(-x)-1.)
    if r==0:return q*(exp(x)-1.)
    return 2*sqrt(q*r)*cosh(hypot(x-.5*log(r/q),y))-q-r
def cert(sample,q,lam):
    v=np.array(sample)
    t,d,g=v.T;x,y=data(t,d,g,q)
    assert len(t)==len(lam)+1
    return sum(support(u,w,x[i+1]-x[i],y[i+1]-y[i])/(t[i+1]-t[i])
              for i,(u,w) in enumerate(zip(lam,[*lam[1:],0]))) -lam[0]*start(t[0],d[0],g[0],q)
def match(tr,q):
    assert len(tr)==3
    s=minimize_scalar(lambda t:-cert(tr,q,[t,1-t]),bounds=(0,1),method='bounded',options=dict(xatol=1.e-14))
    return s.x,-s.fun

def sample():
    return np.array(measures([1,2,3],[0.,.2,.31]))
def alpha_plane(q,t,a):
    # Vary the 6 log readings at (1,2,3); gradient of convex support.
    d,l=t[:,1:].T
    x=d[1]-d[0];z=l[1]-l[0]
    p=1-q;delta=p/q;W=.5*log((1-a)/a)
    h=hypot(sqrt(p)*(x-W),sqrt(q)*(W+delta*z))
    K=2*sqrt(a*(1-a))*sh(h)*p
    u=(1-a)*p*exp(p*(d[2]-d[1]+l[1]-l[2]))
    k=a*p*exp(delta*(d[0]+l[0]))
    X=K*(x-W);Y=K*(W+delta*z)
    return np.array([k-X,k-Y,X-u,Y+u,u,-u])
def move(t,d):
    v=t.copy();v[:,1:]+=np.reshape(d,(3,2))
    return v
def nearest(t,q):
    from scipy.optimize import root
    def eq(v):
        a,z=v[6:]
        y=move(t,v[:6])
        g=alpha_plane(q,y,a)
        x,f=data(*y.T,q)
        A=1+start(*y[0],q)
        R=exp(x[1]-x[0])
        h=hypot(x[1]-x[0]-.5*log((1-a)/a),f[1]-f[0])
        w=.5*log((1-a)/a)-log(R)
        return np.r_[v[:6]+z*g,cert(y,q,[a,1-a]),A/R-front(w,abs(f[1]-f[0]))[0]]
    v=root(eq,np.r_[np.zeros(6),.16,.005],tol=1.e-11)
    assert np.max(abs(v.fun))<1.e-11
    a=v.x[6];p=move(t,v.x[:6])
    assert abs(route(p,q)[0])<2.e-9 and v.x[-1]>0
    return dict(delta=v.x[:6].tolist(),a=a,distance=np.linalg.norm(v.x[:6]),linear=alpha_plane(q,p,a).tolist())
def test():
    from itertools import combinations
    q=.25;t=sample()
    s=np.array([-1,1,1,-1,-1,1.])
    d=brentq(lambda e:route(move(t,e*s),q)[0],0.,.01)
    n=nearest(t,q)
    d3=brentq(lambda e:route(move(t,np.array([0,0,0,0,0,e])),q)[0],0.,.2)
    return dict(best=match(t,q),a=match(move(t,s*d),q),box=d,obs3=d3+.31,probes=[
        [e,*match(move(t,s*e),q),route(move(t,s*e),q)[0]]for e in np.arange(0.,.012001,.00005)],
        pairs=[route(np.array(x),q)[0]for x in combinations(t,2)],all=route(t,q),gaussian=n)
if __name__=='__main__':print(json.dumps(test(),indent=2))
