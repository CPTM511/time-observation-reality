"""Exploratory stress probes for small-rank Clifford contractions, not certificates."""
import numpy as np
from math import sqrt
import json
I,X,Y,Z=np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1.,-1.])
def spin(d):
    if d==1:return np.ones((1,1,1))
    if d==2:return np.array([X,Y])
    lower=spin(d-2)
    return np.array([np.kron(X,np.eye(len(lower[0]))),np.kron(Y,np.eye(len(lower[0])))]+[np.kron(Z,w) for w in lower])
def test(d,k,wt,attempts=12,it=120,flat=False):
    rng=np.random.default_rng(137+d)
    g=spin(d);m=len(g[0])
    assert k<=m
    res=[]
    for j in range(attempts):
        v=rng.normal(size=(m,k))+1j*rng.normal(size=(m,k))
        u=np.linalg.qr(v)[0]
        M=u@u.conj().T/sqrt(k)
        for _ in range(it):
            N=sum((p*qi@M@qi) for p,qi in zip(wt,g))
            a,U=np.linalg.eigh(N+sum(wt)*.6*M);U=U[:,-k:]
            b=np.maximum(a[-k:],0);b/=np.linalg.norm(b)
            if flat:b[:]=1/sqrt(k)
            M=(U*b)@U.conj().T
        r=np.array([np.trace(M@qi@M@qi).real for qi in g])
        res.append((wt@r,r,b))
    ix=int(np.argmax([y[0] for y in res]));R=res[ix]
    return [R[0],list(R[1]),list(R[2])]
if __name__=='__main__':
    out={}
    for d in range(4,11):
        for flat in [True,False]:
            out[f'{d}_{flat}']=test(d,3,np.ones(d),8,180,flat)
    print(json.dumps(out,indent=1))
