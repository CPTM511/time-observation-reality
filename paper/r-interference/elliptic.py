"""Check the best finite settings independently, using Jacobi functions.
For another check, solve joint assignment models without a posterior variable.
Requires numpy scipy clarabel. No data or network."""
import numpy as np
from scipy.special import ellipk,ellipj
from scipy.optimize import brentq, minimize
from scipy.sparse import csc_matrix
from design import best,hidden,binary,upper,arc,save
from math import asin,sqrt
import clarabel as cb
def node(g,v):
    return g*ellipj(v*ellipk(g*g),g*g)[0]
def solve(fn):
    return brentq(fn,0,1,xtol=2e-15,rtol=1e-15)
def aux(f,k):
    return solve(lambda g:node(g,1-1/k)-f if g<1 else 1-f)
def stat(f,k):
    g=aux(f,k);a=node(g,1/k);phi=np.arcsin(node(g,np.arange(1-k,k,2)/k))
    return g,a,phi
def peak(k):
    g=solve(lambda g:k*node(g,1/k)-1 if g<1 else k-1)
    f=node(g,1-1/k)
    _,_,p=stat(f,k)
    c=hidden(f,p)
    return f,c,f-c
def direct(p,q):
    # Both flags may be pre-sampled since only one setting is read on each run.
    # x,y are distributions over 2**k assignments conditioned on Z, t their
    # root products; optimise sum t with feasible x,y marginals.
    p,q=np.array(p),np.array(q);k=len(p);n=1<<k
    p[p<1.e-14]=0.;q[q<1.e-14]=0.;p[p>1.-1e-14]=1.;q[q>1.-1e-14]=1.
    A=(np.arange(n)[None,:]>>np.arange(k)[:,None])&1
    def support(r):
        return np.flatnonzero(((A==r[:,None])|((r>0)&(r<1))[:,None]).all(axis=0))
    X=support(p);Y=support(q);both=np.intersect1d(X,Y)
    if not len(both):return 0.,0.
    a,b,c=len(X),len(Y),len(both)
    N=a+b+c;I=np.eye(N)
    obj=-I[-c:].sum(axis=0)
    em=[];d=[]
    for J,M,r in [(X,I[:a],p),(Y,I[a:a+b],q)]:
        keep=(r>0)&(r<1)
        em.append(M.sum(axis=0));em.extend(A[keep][:,J]@M)
        d.append(1.);d.extend(r[keep])
    K=[cb.ZeroConeT(len(d))]
    ss=[]
    for J,M in [(X,I[:a]),(Y,I[a:a+b])]:ss.extend(M[~np.isin(J,both)])
    if ss:
        K.append(cb.NonnegativeConeT(len(ss)));em.extend(-np.array(ss));d.extend(np.zeros(len(ss)))
    for j,l in enumerate(both):
        i1=I[np.searchsorted(X,l)];i2=I[a+np.searchsorted(Y,l)]
        em.extend([-i1-i2,i2-i1,-2.*I[a+b+j]])
        K.append(cb.SecondOrderConeT(3));d.extend([0.,0.,0.])
    s=cb.DefaultSettings();s.verbose=False
    s.tol_gap_abs=s.tol_gap_rel=s.tol_feas=1e-10
    r=cb.DefaultSolver(csc_matrix((N,N)),obj,csc_matrix(np.array(em)),np.array(d),K,s).solve()
    assert str(r.status)in('Solved','AlmostSolved'),str(r.status)
    return -r.obj_val,max(r.r_prim,r.r_dual,abs(r.obj_val-r.obj_val_dual))
def run():
    rows=[];pk=[];checks=[];rand=np.random.default_rng(521109)
    for k in (2,3,4,5,6,8,10,16,32,64,128,256,512,1024):
        f0,c0,gap=peak(k)
        pk.append([k,f0,c0,gap])
        for f in [.1,.25,.5,f0,.707,.8,.9,.99]:
            g,a,phi=stat(f,k)
            exact,ph2,L=best(f,k)
            half=hidden(f,phi)
            derivative=k*a
            dt=1e-5
            num=(best(f+dt,k)[0]-best(f-dt,k)[0])/(2*dt)
            K=ellipk(f*f);coeff=f*f*(1-f*f)*K**3/6
            err=max(abs(half-exact),abs(a-f*L),max(abs(phi-ph2)))
            assert err<1.e-9 and abs(derivative-num)<1e-6
            rows.append([k,f,g,a,err,derivative,num,(exact-arc(f))*k*k/coeff])
            if k<=6:
                for i in range(4):
                    if i==0:p,q=binary(f,phi)
                    if i==1:p,q=binary(f,rand.uniform(-asin(f),asin(f),k))
                    if i==2:p,q=rand.uniform(size=(2,k))
                    if i==3:
                        p,q=rand.integers(0,5,(2,k))/4
                        p[0]=1.;q[1]=0.
                    x,tol=direct(p,q);y=upper(p,q)
                    assert abs(x-y)<2e-7 and tol<2.e-7,(x,y,tol)
                    checks.append([k,f,i,y,x,abs(x-y),tol])
    print('largest elliptic, derivative and direct errors',max(r[4]for r in rows),max(abs(r[5]-r[6])for r in rows),max(r[-2]for r in checks),max(r[-1]for r in checks))
    print('max ratio error at 1024',max(abs(r[-1]-1)for r in rows if r[0]==1024))
    print('peaks',pk[:6])
    save('peaks','k f classical gap',pk)
    save('elliptic','k f modulus f_lambda err derivative numeric scaled_ratio',rows)
    save('direct','k f type formula conic difference diagnostic',checks)
if __name__=='__main__':run()
