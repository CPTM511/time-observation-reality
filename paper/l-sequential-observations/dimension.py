"""Projected moments of two reflections under two preparations, plus an earlier probe."""
import numpy as np
from math import sqrt
from itertools import product
from ledger import write
from three import pure,model,reflection,unit,corr,meas
def raw(Q,rho):
    A,B,C=Q
    pA=meas(rho,[A])
    mB=2*meas(rho,[B])[0]-1
    mC=2*meas(rho,[C])[0]-1
    hB=2*meas(rho,[A,B]).sum(axis=0)[0]-1
    hC=2*meas(rho,[A,C]).sum(axis=0)[0]-1
    h=corr(meas(rho,[B,C]))
    u=2*corr(meas(rho,[A,B,C]).sum(axis=0))-h
    r=np.array([[(mB+mC)/2,(mB-mC)/2,h],
                [hB+hC-(mB+mC)/2,hB-hC-(mB-mC)/2,u]])
    for i,t in enumerate([rho,A@rho@A]):
        e=np.array([np.trace(t@W).real for W in [(B+C)/2,(B-C)/2,(B@C+C@B)/2]])
        assert max(abs(e-r[i]))<1e-10
    return r
def score(x):
    (s,d,y),(t,f,u)=sorted(x,key=lambda k:-k[2])
    y=np.clip(y,-1.,1.);u=np.clip(u,-1.,1.)
    a=sqrt((1+u)/2);b=sqrt((1-y)/2)
    return np.array([(1+y)/2-a-(1-a)*abs(s),(1-u)/2-b-(1-b)*abs(f)])
def between(a,b):
    t=np.vdot(a,b)
    if abs(t)>1e-14:b=b*abs(t)/t
    e=a-b
    if np.linalg.norm(e)<1e-12:return np.eye(len(a))
    return np.eye(len(a))-2*pure(e)/np.vdot(e,e)
def sumop(P,R):
    m,n=len(P),len(R)
    z=np.zeros((m,n))
    return np.block([[P,z],[z.T,R]])
def jordan(t):
    return sqrt((1+t)/2)*np.diag([1,-1]),sqrt((1-t)/2)*np.array([[0,1],[1,0.]])
def ray(t,s,d):
    z=s/sqrt((1+t)/2) if t>-1 else 0.
    x=d/sqrt((1-t)/2) if t<1 else 0.
    assert x*x+z*z<=1+1e-10
    if z<=-1+1e-14:return np.array([0.,1.])
    return np.array([sqrt((1+z)/2),(x+1j*sqrt(max(0,1-x*x-z*z)))/sqrt(2+2*z)])
def four(X):
    (s,d,y),(p,f,u)=X
    S,D=jordan(y);R,T=jordan(u)
    a=np.r_[ray(y,s,d),0,0];b=np.r_[0,0,ray(u,p,f)]
    return pure(a),[between(a,b),sumop(S+D,R+T),sumop(S-D,R-T)]
def three(X):
    (_,__,y),(_,__,u)=X
    assert y>u
    hi=(1+y)/2<=sqrt((1+u)/2)+1.e-12
    t=u if hi else y
    mark=1 if hi else -1
    p=(y-t)/(1-t) if hi else (u-t)/(-1-t)
    assert 0<=p<1
    S,D=jordan(t)
    s=-p/(1-p) if hi else 0;d=-p/(1-p) if not hi else 0
    a=np.r_[sqrt(p),sqrt(1-p)*ray(t,s,d)]
    b=np.r_[0,ray(t,0,0)]
    if not hi:a,b=b,a
    return pure(a),[between(a,b),sumop(np.array([[1]]),S+D),sumop(np.array([[mark]]),S-D)]
def scan():
    rows=[]
    rng=np.random.default_rng(404739)
    for d in [2,3,4,6]:
        for i in range(350):
            Q=[reflection(rng,d)if rng.random()>.16 else rng.choice([-1,1])*np.eye(d)for _ in range(3)]
            p=rng.random()
            rho=p*pure(unit(rng,d))+(1-p)*pure(unit(rng,d))
            X=raw(Q,rho)
            g=score(X)
            if d<4:assert min(g)<1e-9
            u,F=four(np.clip(X,-1.,1.))
            err=np.max(abs(raw(F,u)-X))
            assert err<1e-7
            rows.append([d,i,*X.ravel(),*g,err])
    write("states","dimension i s d y s2 d2 u score_plus score_minus reconstruction",rows)
    rows=[]
    for i,y in enumerate(np.linspace(-1.,1.,41)):
        for u in np.linspace(-1.,1.,41)[:i]:
            X=np.array([[0.,0.,y],[0.,0.,u]])
            g=score(X)
            if min(g)>1e-10:n=4;R,F=four(X)
            else:n=3;R,F=three(X)
            err=np.max(abs(raw(F,R)-X))
            assert err<1e-7
            rows.append([y,u,*g,n,err])
    print('needs 4',sum(r[4]==4 for r in rows))
    write('centered','y u score_plus score_minus exact_dimension reconstruction',rows)
def compare():
    a=np.array([sqrt(3),sqrt(3),1,1])/sqrt(8)
    B=np.diag([1,-1,1,-1])
    C=np.diag([1,-1,-1,1])
    A=between(a,(B-C)@a)
    q=[A,B,C]
    y=raw(q,pure(a))
    assert np.max(abs(y-[[0,0,.5],[0,0,-1.]]))<1e-11
    from three import axis
    from math import pi
    z=[axis(u)for u in [0,pi/3,2*pi/3]]
    # Classical switch +/- known in advance to the instrument. Uses a qubit
    # within each branch. The two copies are simultaneous sign reversals.
    t=np.array([sqrt(.75),.5])
    I=np.eye(2);w=[between(t,np.array([0.,1.])),I,np.diag([1,-1])]
    rows=[]
    for r in [(0,),(1,),(2,),(0,1),(0,2),(1,2),(0,1,2)]:
        p=meas(pure(a),[q[k]for k in r])
        h=meas(np.eye(2)/2,[z[k]for k in r])
        m=meas(pure(t),[w[k]for k in r]);m=(m+m[(slice(None,None,-1),)*len(r)])/2
        assert np.max(abs(m-p))<1e-10
        if len(r)<3:assert np.max(abs(h-p))<1e-10
        for k in np.ndindex(p.shape):rows.append([''.join('ABC'[v] for v in r),''.join('+-'[c]for c in k),h[k],p[k],m[k]])
    print('four',np.round(model(pure(a),q),7))
    write('protocols','times outcomes qubit four switch',rows)
    rows=[]
    for y,u in [(.5,-1),(1.,-1.)]:
        for noise in np.linspace(0,1,101):
            X=np.array([[0.,0.,y],[0.,0.,u]])*(1-noise)
            g=score(X)
            rows.append([y,u,1-noise,*g,min(g)>0])
    write('visibility','ideal_y ideal_u contrast score_plus score_minus need_four',rows)
if __name__=='__main__':compare();scan()

# Full two-row projected criterion including biased means.
def inside(s,d,v,eps=1.e-9):
    if min(v,1-v)<-eps:return False
    if v<1.e-14:return abs(s)<=eps and abs(d)<=1+eps
    if v>1-1.e-14:return abs(d)<=eps and abs(s)<=1+eps
    return s*s/v+d*d/(1-v)<=1+eps
def which(x):
    (s,d,y),(t,f,u)=sorted(x,key=lambda k:-k[2])
    h=np.clip((1+y)/2,0,1)
    l=np.clip((1+u)/2,0,1)
    if abs(h-l)<1.e-11:return 2,0
    for r,w in product([-1,1],repeat=2):
        if max(abs(s-r*h),abs(t-r*l),abs(d-w*(1-h)),abs(f-w*(1-l)))<1e-10:
            return 2,1
    p=(h-l)/(1-l)
    if p<1 and inside((abs(s)-p)/(1-p),d/(1-p),l) or p>=1 and abs(abs(s)-1)<1e-10 and abs(d)<1e-10:
        return 3,1
    p=(h-l)/h
    if p<1 and inside(t/(1-p),(abs(f)-p)/(1-p),h) or p>=1 and abs(abs(f)-1)<1.e-10 and abs(t)<1.e-10:
        return 3,-1
    return 4,0
def small(X):
    (s,d,y),(t,f,u)=X
    assert y>u
    h=(1+y)/2;l=(1+u)/2
    n,mark=which(X)
    if n==2:
        a,b=np.array([sqrt(h),sqrt(1-h)]),np.array([sqrt(l),sqrt(1-l)])
        S=np.diag([1 if s>0 else -1,0]);D=np.diag([0,1 if f>0 else -1])
        return n,pure(a),[between(a,b),S+D,S-D]
    if n==4:return n,*four(X)
    w=u if mark==1 else y
    S,D=jordan(w)
    z=1 if (s if mark==1 else f)>=0 else -1
    pair=[]
    for (r,k,_) ,p in zip(X,[(h-l)/(1-l),0] if mark==1 else [0,(h-l)/h]):
        j=ray(w,(r-z*p*(mark==1))/(1-p),(k-z*p*(mark==-1))/(1-p)) if p<1-1.e-12 else np.array([0.,1.])
        pair.append(np.r_[sqrt(p),sqrt(max(0,1-p))*j])
    return n,pure(pair[0]),[between(*pair),sumop(np.array([[z]]),S+D),sumop(np.array([[mark*z]]),S-D)]
def biased():
    rng=np.random.default_rng(710223)
    rows=[]
    for _ in range(800):
        src=rng.choice([2,3,4])
        if src<4:
            v,t=sorted(rng.uniform(-1,1,2))
            if src==2:
                B=np.eye(2)*rng.choice([-1,1])
                C=np.diag([-1,1])
            else:
                S,D=jordan(t)
                B=sumop(np.array([[rng.choice([-1,1])]]),S+D)
                C=sumop(np.array([[rng.choice([-1,1])]]),S-D)
            x=raw([reflection(rng,src),B,C],pure(unit(rng,src)))
            X=np.array(sorted(x,key=lambda k:-k[2]))
        else:
            X=[]
            for t in sorted(rng.uniform(.001,.999,2),reverse=True):
                u=unit(rng,2,True)*rng.random()**.3
                X.append([sqrt(t)*u[0],sqrt(1-t)*u[1],2*t-1])
            X=np.array(X)
        assert X[0,2]>X[1,2]
        n,p,Q=small(X)
        R=raw(Q,p)
        resid=np.max(abs(R-X))
        assert n<=src and resid<1.e-7
        rows.append([src,*X.ravel(),n,resid])
    write('biased','source s d y s2 d2 u dimension residual',rows)
if __name__=='__main__':biased()
