"""Checks on synthetic experiments. No physical measurement.
Verify the resource curves by direct dense complex matrices, independent
one-dimensional quadrature and by exact evaluation at piecewise-linear knots.
"""
import numpy as np,json
from scipy.integrate import quad
from scipy.special import ellipk,ellipe
from record_mark import rt,norm1
from record_compress_probe import spin
from math import sqrt,atanh
def rho(v,g):
    m=len(g[0])
    return (np.eye(m)+np.tensordot(v,g,axes=1))/m
def sample(rng,d,n):
    p=rng.uniform(.3,1,n);p/=sum(p)
    v=rng.normal(size=(n,d))
    v=(v-p@v)
    v*=rng.uniform(.02,.9999)/max(np.linalg.norm(v,axis=1))
    return p,v
def calc(p,v,g,a,S):
    y=rt(S)
    H=a*np.eye(len(S))+np.einsum('ik,kjl->ijl',v,g)
    D=sum(pi*norm1(y@h@y) for pi,h in zip(p,H))
    return D
def curve(p,v,a,r):
    b=np.linalg.norm(v,axis=1)
    c=a+v@r
    m=1-r@r
    values=np.where(b>abs(a),np.sqrt(np.maximum(0,c*c+m*(b*b-a*a))),abs(c))
    return p@values
def slack(p,v,a,r):
    b=np.linalg.norm(v,axis=1)
    return p@np.maximum(abs(a),b)+(p*np.clip(a/b,-1,1))@v@r
def mixcheck(rng):
    me=0;upper=0;der=0;count=0
    for d in [2,3,4,5,6]:
        g=spin(d);m=len(g[0])
        for _ in range(100):
            p,v=sample(rng,d,rng.integers(2,11))
            x=rng.normal(size=(m,m))+1j*rng.normal(size=(m,m))
            S=x@x.conj().T;S/=np.trace(S)
            r=np.einsum('ij,kji->k',S,g).real
            b=np.linalg.norm(v,axis=1)
            n=rng.normal(size=d);n/=np.linalg.norm(n)
            for a in [rng.uniform(-1,1),0,b[0],-b[0],1.]:
                h=calc(p,v,g,a,rho(r,g))
                me=max(me,abs(h-curve(p,v,a,r)))
                upper=max(upper,calc(p,v,g,a,S)-h,h-slack(p,v,a,r))
                u=1.e-5
                diff=(calc(p,v,g,a,rho(n*u,g))-calc(p,v,g,a,rho(-n*u,g)))/(2*u)
                der=max(der,abs(diff-(p*np.clip(a/b,-1,1))@v@n))
                count+=1
    assert me<1e-12 and upper<1e-12 and der<2e-9
    return dict(tests=count,closed_form_error=me,failure_of_upper_bound=upper,derivative_error=der)
def directions(p,b):
    k=np.argsort(b);M=(p@b)/2
    m=(p*b)[k];t=np.cumsum(m)
    lo=np.maximum(0,np.minimum(m,M-t+m));hi=m-lo
    # Return a collinear experiment, allowing a split of a velocity class
    P=np.r_[lo/b[k],hi/b[k]]
    B=np.r_[-b[k],b[k]]
    return P,B
def integrate(p,x):
    # integral of a D'(a)/sqrt(1-a^2), using the prior-optimized orientation.
    # Integrate intervals where the same velocities are active and D is linear.
    knots=np.unique(np.r_[0,abs(x),1])
    def h(a):return max(p@abs(a+x),p@abs(a-x))
    r=0
    for l,u in zip(knots[:-1],knots[1:]):
        if u-l<1e-14:continue
        m=(h(u)-h(l))/(u-l)
        r+=m*(sqrt(1-l*l)-sqrt(1-u*u))
        if abs(h((u+l)/2)-(h(u)+h(l))/2)>1.e-10:raise ValueError("crossing")
    return r
def sharp(rng):
    err=0;slack=0;count=0
    for _ in range(800):
        n=rng.integers(2,30)
        b=rng.uniform(.01,.999,n)
        p=rng.uniform(.2,1,n);p/=p.sum()
        r=np.sqrt(1-b*b)
        R=p@r
        P,x=directions(p,b)
        assert max(abs(P@x),abs(1-sum(P)))<1.e-12
        Z=x/(1+np.sqrt(1-x*x))
        val=R-(P*abs(x))@Z
        q=(1-R)/(1+R);z=max(Z)
        bound=R-(1-R)*(z*z-q)/(z*z+q)
        err=max(err,abs(val-integrate(P,x)))
        slack=max(slack,bound-val,R*R-bound)
        count+=1
    assert err<1.e-10 and slack<1.e-12
    return dict(tests=count,knot_check=err,failed_bound=slack)
def endpoint(r,z):
    q=(1-r)/(1+r);y=q/z
    d=2*z/(1+z*z);e=2*y/(1+y*y)
    p=e/(d+e)
    val=integrate(np.array((p,1-p)),np.array((d,-e)))
    target=r-(1-r)*(z*z-q)/(z*z+q)
    assert max(abs(val-target),abs(p*sqrt(max(0,1-d*d))+(1-p)*sqrt(1-e*e)-r))<1.e-10
    return dict(r=r,z=z,fast=d,slow=e,weight=p,value=val)
def general(g):
    # Envelope and values for finite grids, constructing the actual commuting label pairs.
    a0=1-g*g
    t=ellipe(g*g)-a0*ellipk(g*g)
    val=quad(lambda q:g*g*np.sin(q)**2/sqrt(a0+g*g*np.sin(q)**2),0,np.pi/2,epsabs=1e-13)[0]
    assert abs(t-val)<1.e-11
    cases={}
    for N in [2,4,8,16,64,256]:
        a=np.arange(N)/N
        d=np.sqrt(a0+(g*a)**2)
        v=(d-a)/(1-a*d);w=(d+a)/(1+a*d)
        z=w/(v+w)
        assert max(abs(z*np.sqrt(1-v*v)+(1-z)*np.sqrt(1-w*w)-g))<1.e-10
        # maximum of tangent lines and a. Leading slopes increase.
        m=np.r_[2*z-1,1]
        c=np.r_[2*z*v,0]
        b=-np.diff(c)/np.diff(m)
        assert min(b)>-1.e-13 and max(b)<1+1.e-13 and min(np.diff(b))>=0
        val=np.diff(m)@np.sqrt(1-b*b)
        assert val>=t-1.e-13
        cases[N]=val
    return dict(g=g,lower=t,attained_grids=cases)
def main():
    rng=np.random.default_rng(369)
    return dict(kind='numerical checks on synthetic experiments',seed=369,
        matrices=mixcheck(rng),paths=sharp(rng),
        examples=[endpoint(r,z) for r,z in [(.2,1),(.6,1),(.8,1),(.8,.5),(.99,.2)]],
        comparisons=[general(g) for g in [.2,.6,.8,.99]])
if __name__=='__main__':print(json.dumps(main(),indent=2))
