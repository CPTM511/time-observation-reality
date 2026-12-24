"""Several independent checks, including a full many-particle density matrix.
No input from the asymptotic dispersion formulas."""
from bridge import *
from scipy.special import j1
from scipy.integrate import quad_vec
from itertools import combinations

def from_wick(n):
    # <s|rho|t> = <create(t) prod_j (1-n_j) annihilate(s)>
    # Normal ordering all terms gives signed minors. Recompute -log sector by sector.
    import mpmath as mp
    mp.mp.dps=48
    def C(i,j):
        return mp.mpf('0.5') if i==j else mp.sin(mp.pi*(i-j)/2)/(mp.pi*(i-j))
    def element(a,b):
        rem=sorted(set(range(n))-set(a)-set(b))
        v=mp.mpf(0)
        for k in range(len(rem)+1):
            for t in combinations(rem,k):
                if not a and not t:
                    v+=1
                else:
                    M=mp.matrix([[C(i,j) for j in b+t] for i in a+t])
                    # recursive determinant avoids a singular pivot in mp.det
                    def det(L):
                        if len(L)==1:return L[0][0]
                        return sum((-1)**j*x*det([r[:j]+r[j+1:] for r in L[1:]])
                                   for j,x in enumerate(L[0]) if x!=0)
                    v+=(-1)**k*det(M.tolist())
        return v
    rho=np.zeros((1<<n,1<<n))
    H=np.zeros_like(rho)
    for k in range(n+1):
        I=list(combinations(range(n),k))
        J=[sum(2**j for j in r)for r in I]
        B=mp.matrix([[element(a,b)for b in I]for a in I])
        w,U=mp.eigsy(B)
        assert min(w)>0
        S=U*mp.diag([-mp.log(p)/n for p in w])*U.T
        rho[np.ix_(J,J)]=B.tolist()
        H[np.ix_(J,J)]=S.tolist()
    return rho,H

def subsystem(n):
    # Wick's formula in mode space. Reconstruct the full Fock state via Slater determinants.
    p,V=np.linalg.eigh(correlation(np.arange(n)))
    labels=np.array([[int((s>>j)&1) for j in range(n)]for s in range(1<<n)])
    rho=np.zeros((1<<n,1<<n))
    for k in range(n+1):
        I=list(combinations(range(n),k))
        J=np.array([sum(2**j for j in r)for r in I])
        F=np.array([[np.linalg.det(V[np.ix_(a,b)])if k else 1. for b in I]for a in I])
        prob=np.prod(np.where(labels[J],p,1-p),axis=1)
        B=(F*prob[None,:])@F.T
        rho[np.ix_(J,J)]=B
    assert abs(rho.trace()-1)<1e-11
    w,U=np.linalg.eigh(rho)
    assert w.min()>0
    H=-(U*np.log(w)[None,:])@U.T/n
    rho64,H64=rho,H
    rho,H=from_wick(n)
    print('n/smallest/eigensolver drift',n,w.min(),np.max(abs(H-H64)))
    assert np.max(abs(rho-rho64))<1e-12
    proj=2**np.arange(n)
    G=H[np.ix_(proj,proj)]-H[0,0]*np.eye(n)
    def cost(z):
        W=np.where(labels,z[None,:],1).prod(axis=1)
        return np.trace(H@((W[:,None]*rho)*W.conj()[None,:]-rho)).real
    def cost64(z):
        W=np.where(labels,z[None,:],1).prod(axis=1)
        return np.trace(H64@((W[:,None]*rho64)*W.conj()[None,:]-rho64)).real
    return cost,G,w.min(),cost64

def fock(rng):
    rows=[]
    for n in range(3,7):
        pos=np.arange(n)
        read,G,smallest,read64=subsystem(n)
        mod=modular(n)
        for trial in range(4):
            k=rng.uniform(-pi,pi)
            f=rng.normal(size=n)+1j*rng.normal(size=n)
            f/=np.linalg.norm(f)
            ψ=f*np.exp(1j*(k+pi/2)*pos)
            for r in [1,2]:
                value,amp=contrast(pos,f,k,r,read)
                ref=analytic(G,pos,ψ,r)
                independent=analytic(mod,pos,ψ,r)
                v64,_=contrast(pos,f,k,r,read64)
                rows.append([n,trial,r,smallest,abs(v64-independent),value,ref,independent,abs(value-ref),abs(value-independent)])
    print('Fock errors',np.max(np.array(rows)[:,-2:],axis=0))
    assert np.max(np.array(rows)[:,-2:])<1e-8
    report('fock','n case derivative min_eig err_original_float mask one_particle independent err_block err_arb',rows)

def draw(n,rng):
    G=rng.normal(size=(n,n)); G=(G+G.T)/np.sqrt(n)
    f=rng.normal(size=n)+1j*rng.normal(size=n);f/=np.linalg.norm(f)
    return G,f

def arcs(rng):
    rows=[]
    for n in [5,9,21]:
        pos=np.sort(rng.choice(3*n,n,replace=False))
        d=pos[None,:]-pos[:,None]
        for m in range(6):
            G,f=draw(n,rng)
            a,b,c=sorted(rng.uniform(.05,pi-.05,size=3))
            coeff=[1,-1,1] if m%2 else [0,0,1]
            C=sum(w*correlation(pos,q)for w,q in zip(coeff,(a,b,c)))
            k=rng.uniform(-pi,pi)
            ψ=lambda r:f*np.exp(1j*(k+r)*pos)
            for r in (1,2):
                first=2*pi*np.vdot(ψ(0.),(G*C*(1j*d)**r)@ψ(0.)).real
                second=sum(w*(analytic(G,pos,ψ(q),r)-analytic(G,pos,ψ(-q),r))
                           for w,q in zip(coeff,(a,b,c)))
                rows.append([n,m,r,first,second,abs(first-second)])
    report('arcs','n case derivative v_contraction v_boundary error',rows)
    print('arcs',max(r[-1]for r in rows));assert max(r[-1]for r in rows)<1e-10

def disks(rng):
    rows=[]
    for n in [5,13,21]:
        pos=rng.integers(0,16,size=(n,2))
        pos=np.unique(pos,axis=0);n=len(pos)
        d=pos[None,:,:]-pos[:,None,:]
        length=np.linalg.norm(d,axis=2)
        z=length>0
        for k0 in [.4,1.7,2.9]:
            G,f=draw(n,rng)
            C=np.full((n,n),k0*k0/(4*pi))
            C[z]=k0*j1(k0*length[z])/(2*pi*length[z])
            k=rng.random(2)
            ψ=f*np.exp(1j*pos@k)
            W=ψ.conj()[:,None]*G*ψ[None,:]
            grad=np.einsum('ij,ija->a',W*C,1j*d).real
            Hess=-np.einsum('ij,ija,ijb->ab',W*C,d,d).real
            def integrand(t):
                r=np.array([np.cos(t),np.sin(t)])
                K=W*np.exp(1j*k0*(d@r))
                V=np.einsum('ij,ija->a',K,1j*d).real
                return k0/(4*pi*pi)*np.outer(r,np.r_[K.sum().real,V])
            boundary,err=quad_vec(integrand,0.,2*pi,epsabs=1e-12,epsrel=5e-12)
            diff=abs(np.c_[grad,Hess]-boundary).max()
            rows.append([n,k0,*grad,*Hess.ravel(),err,diff])
    report('disk','n radius grad1 grad2 Hess11 Hess12 Hess21 Hess22 quadrature_est err',rows)
    print('disks',max(r[-1]for r in rows));assert max(r[-1]for r in rows)<1e-10

def circle(rng):
    rows=[]
    for n in [6,14,42,94]:
        pos=np.sort(rng.choice(n,n//2+1,replace=False))
        d=pos[None,:]-pos[:,None]
        for M in [1,n//2,n-1]:
            for r in [1,2]:
                G,f=draw(len(pos),rng)
                q=np.arange(-(M//2),M//2+1)*(2*pi/n)
                assert len(q)==M
                C=np.mean(np.cos(q[:,None,None]*d),axis=0)*M/n
                k=rng.uniform(-pi,pi)
                ψ=lambda h:f*np.exp(1j*(k+h)*pos)
                fn=lambda h:np.vdot(ψ(h),(G*C*(1j*d)**(r-1))@ψ(h)).real
                a=n*(fn(pi/n)-fn(-pi/n))
                b=analytic(G,pos,ψ(M*pi/n),r)-analytic(G,pos,ψ(-M*pi/n),r)
                rows.append([n,M,r,a,b,abs(a-b)])
    report('ring','L M order finite_difference arc_ends err',rows)
    print('ring',max(r[-1]for r in rows));assert max(r[-1]for r in rows)<1.e-10

if __name__=='__main__':
    rng=np.random.default_rng(531076)
    fock(rng);arcs(rng);disks(rng);circle(rng)
