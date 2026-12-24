"""Inverse problem with scalar relative-entropy responses only. Natural logs.
This is exact-data algebra in floating point, not a finite-shot estimator.
"""
import numpy as np
from numpy.linalg import eigh, norm
from scipy.optimize import brentq

def adj(a):
    return a.T.conj()

def pure(v):
    return np.outer(v,v.conj())

def reflector(P):
    return np.eye(len(P))-2*P

def from_eigs(a,w):
    return (w*a)@adj(w)

def negl(rho):
    e,q=eigh(rho)
    if e.min()<=0: raise ValueError('faithful states only')
    return from_eigs(-np.log(e),q)

def instrument(rho):
    k=negl(rho)
    def R(u):
        return float((k.T*(u@rho@adj(u)-rho)).sum().real)
    return R

def statelist(d):
    eye=np.eye(d, dtype=complex)
    s=list(eye)
    for j in range(d):
        for i in range(j):
            for z in (1,1j):
                s.append((eye[i]+z*eye[j])/np.sqrt(2))
    return s

def tomo(d,read):
    """Reconstruct from the d^2 standard rank one probabilities."""
    L=statelist(d)
    v=[read(pure(x)) for x in L]
    sig=np.diag(v[:d]).astype(complex)
    n=d
    for j in range(d):
        for i in range(j):
            h=(v[i]+v[j])/2
            sig[i,j]=v[n]-h-1j*(v[n+1]-h)
            sig[j,i]=sig[i,j].conj()
            n+=2
    return sig

def two(d,C):
    """C(P,Q)=R_rho^2(I-2P tensor Q), optionally via a separate reference."""
    eye=np.eye(d)
    values=[(P,C(eye,P)) for P in map(pure,statelist(d))]
    q,m=max(values,key=lambda v:v[1])
    if m<1e-12: return eye/d,m
    return tomo(d,lambda P:.5+.5*(C(P,q)-C(eye-P,q))/m),m

def basis(d):
    eye=np.eye(d,dtype=complex)
    b=[pure(e) for e in eye]
    for j in range(d):
        for i in range(j):
            a=np.outer(eye[i],eye[j])
            b.extend([(a+a.T)/np.sqrt(2),1j*(a-a.T)/np.sqrt(2)])
    return np.array(b)

def from_reflections(R,X):
    """Compute g(X) from finitely many scalar reflection responses."""
    e,v=eigh(X)
    p=[pure(u) for u in v.T]
    f=[R(reflector(P))/4 for P in p]
    s=sum(a*a*b for a,b in zip(e,f))
    for i in range(len(e)):
        for j in range(i):
            s+=e[i]*e[j]*(R(reflector(p[i]+p[j]))/4-f[i]-f[j])
    return float(s)

def form(d,g):
    b=basis(d)
    r=np.diag([g(a) for a in b])
    for j in range(len(b)):
        for i in range(j):
            r[i,j]=r[j,i]=(g(b[i]+b[j])-r[i,i]-r[j,j])/2
    return b,r

def sectors(b,h,rng):
    """Generic element of the commutant, then cluster zero pair weights."""
    val,V=eigh(h)
    small=val<1.e-9
    coeff=V[:,small]@rng.normal(size=int(small.sum()))
    _,w=eigh(np.tensordot(coeff,b,1))
    W=np.zeros((len(w),len(w)))
    for j,y in enumerate(w.T):
        for i,x in enumerate(w.T[:j]):
            a=np.outer(x,y.conj())
            u=(b.conj()*(a+adj(a))).sum(axis=(1,2)).real
            W[i,j]=W[j,i]=u@h@u
    blocks=[]
    for i in range(len(w)):
        if not any(i in l for l in blocks):
            blocks.append(np.flatnonzero(W[i]<1.e-8))
    grp=[w[:,l] for l in blocks]
    idx=[l[0] for l in blocks]
    err=max(np.ptp(W[t],axis=0).max() for t in blocks)
    assert int(small.sum())==sum(len(l)**2 for l in blocks) and err<1.e-7
    return grp,W[np.ix_(idx,idx)]

def weights(vals):
    x=np.asarray(vals)
    return (x[:,None]-x[None,:])*(np.log(x)[:,None]-np.log(x)[None,:])

def solve2(W,ranks):
    r,s=ranks
    d=r+s
    def f(t):
        return t*(np.log1p(s*t)-np.log1p(-r*t))-W[0,1]
    return [np.array([1+s*t,1-r*t])/d for t in
            [brentq(f,-(1-1e-14)/s,0,xtol=1e-15),brentq(f,0,(1-1e-14)/r,xtol=1e-15)]]

def triple(A,B,C):
    S=C-A-B
    large=(S+np.sqrt(S*S-4*A*B))/2
    r=large/A
    s=B/large
    def eq(x):
        if x==0:return s-r
        return np.expm1(s*x)/(-np.expm1(-x))-r
    P=brentq(eq,0,64/s,xtol=1.e-15)
    a=A/(P*np.expm1(P))
    b=a*np.exp(P)
    return [a,b,b*np.exp(s*P)]

def candidates(W,ranks):
    """Exact mathematical inverse, moderate gaps and condition numbers only."""
    n=len(W)
    if n==1:return [np.array([1/sum(ranks)])]
    if n==2:return solve2(W,ranks)
    i,j=np.unravel_index(W.argmax(),W.shape)
    sols=[]
    for a in (i,j):
        order=np.argsort(W[a])
        b,c=order[1],order[-1]
        x=np.zeros(n)
        x[a],x[b],x[c]=triple(W[a,b],W[b,c],W[a,c])
        for k in order[2:-1]:
            x[k]=brentq(lambda z:(z-x[a])*np.log(z/x[a])-W[a,k],x[b],x[c],xtol=1.e-15)
        if abs(x@ranks-1)<1.e-7 and np.max(abs(weights(x)-W))<1.e-8:
            sols.append(x)
    return sols

def cycle(group):
    """Send a chosen vector i to i+1 (mod 3)."""
    t=[v[:,0] for v in group[:3]]
    U=np.eye(len(t[0]),dtype=complex)
    for i,x in enumerate(t):
        U+=np.outer(t[(i+1)%3]-x,x.conj())
    return U

def reconstruct(d,g,R,rng):
    groups,W=sectors(*form(d,g),rng)
    proj=[v@adj(v) for v in groups]
    vals=candidates(W,np.array([v.shape[1] for v in groups]))
    sols=[sum(x*P for x,P in zip(p,proj)) for p in vals]
    after=sols
    if len(groups)==3 and len(sols)>1:
        U=cycle(groups)
        sig=R(U)-R(adj(U))
        def agree(t):
            oracle=instrument(t)
            return (oracle(U)-oracle(adj(U)))*sig>0
        after=[s for s in sols if agree(s)]
    return sols,after
