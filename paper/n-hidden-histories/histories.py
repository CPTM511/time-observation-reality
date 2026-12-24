"""Finite homogeneous-program histories. All branch indices are big-endian.
The order of the two bits is P0,P1. Dot skips a test. 's' inserts phase i."""
from pathlib import Path
import csv,numpy as np
from functools import reduce
from itertools import product
from math import comb
root=Path(__file__).resolve().parent
out=root/'results';out.mkdir(exist_ok=True)
def table(name,header,rows):
    header=header.split()
    with (out/(name+'.csv')).open('w',encoding='utf8',newline='')as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(header)
        for r in rows:
            assert len(r)==len(header)
            w.writerow([format(x,'.12g')if isinstance(x,(float,np.floating))else x for x in r])
    print(name,len(rows),flush=True)
I,X,Y,Z=np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])
rows={'0':np.array([1,0]),'1':np.array([0,1]),'.':np.array([1,1]),'s':np.array([1,1j])}
def v(u):return rows[u]if isinstance(u,str)else np.array([1,np.exp(1j*u)])
def tensor(L):
    return reduce(np.kron,L,1)
def pure(a):
    return np.outer(a,np.conj(a))
def random_source(n,d,rng,real=False,ranks=None):
    def normal(shape):
        v=rng.standard_normal(shape)
        return v if real else v+1j*rng.standard_normal(shape)
    a=normal(d);a/=np.linalg.norm(a)
    gates=[]
    for j in range(n):
        r=(max(1,d//2)if ranks is None else ranks[j])
        col=np.linalg.qr(normal((d,r)))[0]
        gates.append(col@col.conj().T)
    return a,gates
def step(U,P,s):
    a,b=v(s)
    return b*U+(a-b)*(P@U)
def apply(source,word):
    u,G=source
    for P,c in zip(G,word,strict=False):u=step(u,P,c)
    return u
def prob(source,word):
    u=apply(source,word)
    return np.vdot(u,u).real
def contrast(source,word):
    a=apply(source,word)
    return 2*np.vdot(a,source[1][len(word)]@a).real-np.vdot(a,a).real
def lift(A,B):
    return np.stack([A,B],axis=1).reshape(A.shape[0]*2,A.shape[1]) if A.ndim==2 else np.stack([A,B],axis=-1).reshape(-1)
def branches(source):
    u,G=source
    T=u.reshape(-1,1)
    for P in G:
        a=P@T
        T=lift(a.T,(T-a).T).T
        yield T
def cross(B):
    D=B.conj().T@B
    return D,D[::2,::2]-D[1::2,1::2]
def check(source):
    prev=np.ones((1,1))
    seq=[]
    for T in branches(source):
        D,M=cross(T)
        assert np.linalg.norm(D[::2,1::2])<5e-12
        assert np.linalg.norm(D[::2,::2]+D[1::2,1::2]-prev)<5.e-12
        seq.append((D,M));prev=D
    return seq
def parametrization(n,k,real=False):
    def width(m):
        return sum(comb(m,i)*3**(m-i)for i in range(0,min(m,k)+1,2 if real else 1))
    return sum(width(m)for m in range(n))
def witness(k,sign,extra=0):
    d=2**k
    psi=np.ones(d)/np.sqrt(d)
    P=[np.diag((np.arange(d)>>(k-1-i)&1)==0).astype(float)for i in range(k)]
    P+=[(np.eye(d)+sign*tensor([Y]*k))/2]
    return psi,P+[np.eye(d)]*extra
def verify():
    # For a full-rank history, reading at the next slot is Pauli tomography
    # in the prefix-word coordinates. Test the dimensions by exact row ranks.
    from flint import fmpz_mat
    stats=[];counts=[]
    for n in range(1,25):
        for k in range(n):
            c=parametrization(n,k)
            r=parametrization(n,k,True)
            stats.append([n,k,c,(4**n-1)//3,r,sum((4**j+2**j)//2 for j in range(n))])
    for v0 in ['0','1','.','s']:
        M=pure(rows[v0])
        counts.append([int(np.trace(U@M).real)for U in (I,Z,X,Y)])
    assert fmpz_mat(counts).det() in (8,-8)
    # Triangularity by inclusion of the costly symbol proves the general rank.
    small=[]
    for t in range(1,5):
        for k in range(t+1):
            A=np.array(counts,dtype=np.int64)
            B=reduce(np.kron,[A]*t)
            y_count=np.array([z.count(3)for z in product(range(4),repeat=t)])
            active=B[y_count<=k]
            for real in (0,1):
                cols=y_count%2==0 if real else y_count>=0
                C=active[:,cols]
                expected=parametrization(t+1,k,real)-parametrization(t,k,real)
                actual=fmpz_mat(C.tolist()).rank()
                small.append([t,k,real,len(C),C.shape[1],expected,actual])
                assert expected==actual
    table('dimension','slots cost accessible all real_accessible real_all',stats)
    table('integer_rank','prefix cost real rows cols predicted exact',small)
if __name__=='__main__':verify()
