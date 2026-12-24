"""Integer circuits of fixed orbits and first invariant degree, by two methods.
Torus dimension 1 (mixed) or 2 (pure, with global phase)."""
from atomic import write
from itertools import combinations,combinations_with_replacement,product
from math import gcd,pi
from flint import fmpz_mat
import numpy as np
from copies import pure3

def circuit(A,pure):
    for J in combinations(range(len(A)),2+pure):
        a,b=A[J[0]],A[J[1]]
        if pure:
            c=A[J[2]]
            v=(b-c,c-a,a-b)
        else:v=(b,-a)
        d=gcd(*v)
        row=[0]*len(A)
        for i,x in zip(J,v):row[i]=x//d
        yield row
def stats(R,r):
    if not R:return 0,int(r==0)
    F=fmpz_mat(R)
    rank=F.rank()
    if rank<r:return rank,0
    assert rank==r
    S=F.snf()
    return rank,int(S[rank-1,rank-1])

def threshold(A,pure):
    l=len(A);r=l-1-pure
    k0=1 if pure else 2
    if r==0:return k0,k0,k0
    cir=list(circuit(A,pure))
    costs=[sum(map(abs,u))//(1+pure) for u in cir]
    for k in sorted(set(costs)):
        if stats([v for v,c in zip(cir,costs)if c<=k],r)[1]==1:
            cap=k;break
    else:raise AssertionError(A)
    if cap==k0:return k0,k0,cap
    bags=[{}]
    def get(m):
        while len(bags)<=m:
            v={}
            for idx in combinations_with_replacement(range(l),len(bags)):
                e=sum(A[i] for i in idx)
                u=[0]*l
                for i in idx:u[i]+=1
                v.setdefault(e,[]).append(u)
            bags.append(v)
        return bags[m]
    R=[]
    first=0
    for k in range(k0,cap+1):
        for d in ([k] if pure else range(1,k//2+1)):
            f,g=get(d),get(k if pure else k-d)
            for e in f.keys() & g.keys():
                # All differences at this energy span the same lattice as a star.
                for u in f[e][1:]+(g[e]if d!=k-d and not pure else []):
                    R.append([x-y for x,y in zip(u,f[e][0])])
        rank,diag=stats(R,r)
        if rank==r and not first:first=k
        if diag==1:return first,k,cap
    raise AssertionError((A,pure,cap))
def survey():
    rows=[]
    for D in range(2,12):
        for pure in (False,True):
            s=[]
            for mask in range(1<<(D-1)):
                A=tuple([0]*pure+[x for x in range(1,D) if mask>>(x-1)&1]+[D])
                rank,k,cap=threshold(A,pure)
                assert rank<=k<=cap<=(D if pure else 2*D-1)
                if mask==(1<<(D-1))-1:assert k==(2 if pure else 3)
                s.append([D,int(pure),' '.join(map(str,A)),rank,k,cap])
            assert max(row[-2] for row in s)==(D if pure else 2*D-1)
            print(D,pure,max(x[-1]-x[-2] for x in s),sum(x[-2]>x[-3] for x in s),flush=True)
            rows+=s
    write('orbit_order','D pure spectrum_or_gaps rank_reached complete by_circuits',rows)
def direct():
    # Direct diagonalization after a discrete average over more than max(E) times.
    rows=[]
    for D in (2,3,4,5,6):
        for N in range(1,7):
            seq=np.array(list(product((0,1,D),repeat=N)))
            E=np.sum(seq,axis=1);a=(seq==D).sum(axis=1)
            t=np.arange(D*N+1)*(2j*pi/(D*N+1))
            F=np.exp(np.outer(E,t))
            X=F@F.conj().T/len(t)
            assert np.max(abs(X-(E[:,None]==E)))<1e-12
            for p in [(1/4,1/4,.5),(.3,.6,.1)]:
                u=np.sqrt(np.prod(np.where(seq==D,p[2],np.where(seq==1,p[1],p[0])),axis=1))
                w=u*(-1)**a
                delta=X*(np.outer(u,u)-np.outer(w,w))
                spec=np.linalg.eigvalsh(delta)
                real=np.abs(spec).sum()/2
                theory=pure3(D,N,p)[0]
                assert abs(real-theory)<1e-12
                rows.append([D,N,*p,theory,real,abs(real-theory)])
    write("orbit_matrix","D N p0 p1 pD predicted direct error",rows)
if __name__=='__main__':survey();direct()
