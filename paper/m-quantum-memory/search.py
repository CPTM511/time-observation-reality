"""Independent simultaneous search using normalized positive channel factors.
Only a search heuristic. Final witnesses are checked by integer arithmetic."""
import sys
import numpy as np
from scipy.optimize import minimize
from scipy.sparse import csr_matrix
from estimate import mat,decomp,pauli,base,out,raw,archive,linmap,project,inversion,N,names,sig
from tests import G,keep
from itertools import product
from fractions import Fraction
import json
R=np.array([np.kron(a.T,b)for a in sig for b in sig])
op=csr_matrix(G)
mask=np.array([m for m in product([0,1],repeat=4)if 0<sum(m)<4],float)
def star(z):return z.conj().swapaxes(-1,-2)
def lift(K):return np.kron(K,np.eye(2))
def partial(B):return np.trace(B.reshape(*B.shape[:-2],2,2,2,2),axis1=-3,axis2=-1)
def normalize(Y,individual):
    # Y: (components,4,4) matrix factors of unnormalized Choi matrices.
    V=Y@star(Y)
    P=partial(V)
    if not individual:P=P.sum(axis=0,keepdims=True)
    w,U=np.linalg.eigh(P)
    f=np.sqrt(w)
    r=1/(np.sqrt(2)*f)
    X=lift((U*r[...,None,:])@star(U))
    Z=X@V@X
    def vjp(g):
        t=partial(g@X@V+V@X@g)
        if not individual:t=t.sum(axis=0,keepdims=True)
        fp=f[...,None,:];fq=f[...,:,None]
        grad=U@((star(U)@t@U)*(-1/(np.sqrt(2)*fp*fq*(fp+fq))))@star(U)
        return 2*(X@g@X+lift(grad))@Y
    return Z,vjp
def build(k,m,mixture,rng,second=None,jitter=.18):
    W=project(inversion(archive[k]/N[k],linmap()))
    U=np.trace(W.reshape(4,4,4,4),axis1=1,axis2=3)
    V=np.trace(W.reshape(4,4,4,4),axis1=0,axis2=2)
    def start(C):
        w,x=np.linalg.eigh(C)
        return x*np.sqrt(np.maximum(w,1e-8))
    Z=np.stack([np.tile(start(c)[None],(m,1,1))for c in [U,V]])
    Z+=jitter*(rng.standard_normal(Z.shape)+1j*rng.standard_normal(Z.shape))
    if second is not None:
        X,Y=np.split(second,2)
        Z=np.stack([[start(mat(t,R)/4) for t in a]for a in [X,Y]])
    z=Z.ravel().view(float)
    if mixture:
        init=np.zeros(m)if second is None else np.log(np.maximum(X[:,-1],1e-7))
        z=np.r_[z,init]
    y=(raw[k].reshape(-1)/N[k])
    def objective(z,target=None):
        T=z[:m*64].view(complex).reshape(2,m,4,4)
        A,du=normalize(T[0],mixture)
        B,dv=normalize(T[1],True)
        x=decomp(A,R);b=decomp(B,R)
        weights=np.ones(m)
        if mixture:
            q=z[-m:]
            weights=np.exp(q-q.max())
            weights/=weights.sum()
        a=weights[:,None]*x
        C=(a.T@b).ravel()
        delta=((op@C[keep]-y).reshape(324,4)@mask.T).ravel()
        if target is None:
            return np.vstack([a,b]),delta
        diff=np.maximum(0,delta-target)
        L=diff@diff/2
        h=np.zeros(256)
        h[keep]=op.T@(diff.reshape(324,-1)@mask).reshape(-1)
        h=h.reshape(16,16)
        ga=b@h.T;gb=a@h
        out=np.stack([du(mat(ga*weights[:,None],R)),dv(mat(gb,R))]).ravel().view(float)
        if mixture:
            w=np.sum(ga*a,axis=1)
            out=np.r_[out,w-weights*w.sum()]
        return L,out
    return z,objective
def bound(k,pos=False):
    a=json.loads((base/'integer-certificates'/f'{k}1.json').read_text())
    b=np.loadtxt(out/'candidates'/f'{k}1.txt')
    r=b[:204]
    t=np.max(((G@np.r_[r,1.]-raw[k].ravel()/N[k]).reshape(324,4)@mask.T))
    active=np.array([i for i,w in a['weights']])if not a['positive']else np.array([],int)
    return t,active
def go(k,kinds,m,seed,second=None,verbose=True,steps=620,jitter=None):
    rng=np.random.default_rng(seed)
    if jitter is None:jitter=(.13 if k==0 else .04)
    z,f=build(k,m,bool(kinds),rng,second,jitter)
    t,active=bound(k)
    margin=.001 if k==0 else .00008
    target=np.full(4536,t-margin)
    target[active]+=margin
    x=f(z)[1]
    u=rng.standard_normal(len(z));u/=np.linalg.norm(u)
    L,g=f(z,target)
    a=f(z+1.e-5*u,target)[0];b=f(z-1.e-5*u,target)[0]
    assert abs((a-b)/2.e-5-u@g)<1.e-6*(1+np.linalg.norm(g))
    best=1.
    niter=0
    for stage in range(4):
        opt=minimize(f,z,args=(target,),method='L-BFGS-B',jac=True,options={'gtol':2.e-13,'ftol':1.e-20,'maxiter':steps,'maxcor':20})
        niter+=opt.nit
        Z,e=f(opt.x)
        if max(e)<best:best=max(e);sol=Z
        if len(active)>0 and best-t<3e-9:break
        z=opt.x
        target[:]=t+(best-t)*.45
        if len(active):target[active]=t
        steps=steps//2
    if verbose:print(k,kinds,m,seed,round(best,10),round(best-t,9),niter,np.round(sol[:m,-1],3),flush=True)
    return sol,best
def store(k,kinds,m,seed,Z):
    loc=out/'smoothed';loc.mkdir(exist_ok=True)
    np.savetxt(loc/f'{k}-{kinds}-{m}-{seed}.txt',Z,fmt='%.17g')
if __name__=='__main__':
    for arg in sys.argv[1:]:
        cfg=list(map(int,arg.split(',')))
        Z,t=go(*cfg)
        store(*cfg,Z)
