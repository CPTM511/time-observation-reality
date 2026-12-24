"""Independent primal/dual certificates for the state version of (C1).
No semidefinite solver. Constructs the inference ensemble by enumerating the
true labels and then checks feasibility of a POVM and a Lagrange dual matrix.
"""
import csv,itertools,math,sys
from pathlib import Path
import numpy as np

I=np.eye(2)
Y=np.array([[0.,-1j],[1j,0.]])
rng=np.random.default_rng(20261223)


def verify(ok,message):
    if not ok:raise ArithmeticError(message)


def tensor(factors):
    a=np.ones((1,1),complex)
    for b in factors:a=np.kron(a,b)
    return a


def twirl(a):return np.real(a)


def absolute(a):
    v,u=np.linalg.eigh(a)
    return (u*np.abs(v))@u.conj().T


def observer(rho):
    A=(rho-rho.conj())/2
    v,u=np.linalg.eigh(A)
    sign=(u*np.where(np.abs(v)>1.e-10,np.sign(v),0))@u.conj().T
    return {(s): (np.eye(len(rho))+s*sign)/2 for s in [-1,1]},sum(abs(v))


def build(groups,bases,W):
    n=sum(map(len,groups))
    N=2**n
    dim=math.prod(len(rho) for rho in bases)
    hats=[observer(rho)for rho in bases]
    labels=list(itertools.product([-1,1],repeat=n))
    def key(x):return tuple(math.prod(x[i]for i in range(n)if k>>i&1)for k in W)
    def product_twirl(ops):return tensor([twirl(tensor([ops[i] for i in g]+[ops[n+b]])) for b,g in enumerate(groups)]).real
    ensemble={key(x):np.zeros((dim,dim))for x in labels}
    povm={k:np.zeros((dim,dim))for k in ensemble}
    for x in labels:
        ops=[rho if s==1 else rho.conj()for s,rho in zip(x,bases)]+bases[n:]
        ensemble[key(x)]+=product_twirl(ops)/N
    for z in itertools.product([-1,1],repeat=n+len(groups)):
        y=list(z[:n])
        for b,g in enumerate(groups):
            for i in g:y[i]*=z[n+b]
        povm[key(y)]+=product_twirl([h[0][s] for s,h in zip(z,hats)])
    verify(np.max(abs(sum(povm.values())-np.eye(dim)))<1e-10,'complete')
    verify(min(np.linalg.eigvalsh(p).min()for p in povm.values())>-1e-10,'positive')
    success=sum(np.sum(ensemble[k]*povm[k])for k in ensemble)
    cols=list(ensemble)
    dual=np.zeros((dim,dim))
    answer=0
    verify(len(cols)==len(W),'character count')
    for a,k in enumerate(W):
        piece=sum(q[a]*ensemble[q]for q in cols)
        dual+=absolute(piece).real/len(cols)
        d=math.prod(hats[i][1]for i in range(n)if k>>i&1)
        r=math.prod(hats[n+b][1]for b,g in enumerate(groups)if sum(k>>i&1 for i in g)%2)
        answer+=d*r/len(W)
    smallest=min(np.linalg.eigvalsh(dual-s).min()for s in ensemble.values())
    error=max(abs(success-answer),abs(np.trace(dual)-answer),-smallest)
    verify(error<1e-9,(groups,W,success,answer,np.trace(dual),smallest))
    return dict(n=n,groups=str(groups),subspace=str(W),q=int(math.log2(len(W))),dim=dim,
                formula=answer,measurement=success,dual=np.trace(dual),min_slack=smallest,error=error)

def spaces(n):
    base={frozenset([0])}
    for a in range(1,2**n):base|={w|frozenset(i^a for i in w)for w in base}
    return sorted(tuple(sorted(w))for w in base)


def state(d):
    a=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
    p=a@a.conj().T
    return p/np.trace(p)


def run(out):
    path=Path(out);path.mkdir(exist_ok=True,parents=True)
    rows=[]
    for n in [1,2,3,4]:
        g=[list(range(n))]
        split=[[i for i in range(n)if i%2==k]for k in range(min(2,n))]
        for groups in ([g]if n==1 else [g,split]):
            for w in spaces(n):
                a=[state(2)for i in range(n+len(groups))]
                rows.append(build(groups,a,w))
    for n in [2,3]:
        for w in spaces(n):
            rows.append(build([list(range(n))],[state(3)for i in range(n)]+[state(2)],w))
    clock=lambda d:(I+d*Y)/2
    for d0,d1 in [(0.,0.),(.7,.5),(1.,1.)]:
        rows.append(build([[0],[1]],[clock(.8),clock(.6),clock(d0),clock(d1)],(0,3)))
    rows.append(build([[0,1]],[clock(.8),clock(.6),clock(0)],(0,3)))
    print('checked',len(rows),'primal/dual certificates, max discrepancy',max(r['error']for r in rows))
    print('two-clock examples',[round(r['measurement'],5)for r in rows[-4:]])
    with (path/'povm.csv').open('w',newline='')as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)

    # Direct comparison with one imperfect reference vs independent repetitions.
    d=.6
    usage=[]
    for n in range(1,16):
        p=(1+d)/2
        one=.5*sum(math.comb(n,j)*abs(p**j*(1-p)**(n-j)-p**(n-j)*(1-p)**j)
                     for j in range(n+1))
        usage.append(dict(n=n,common=d,independent=one))
    with (path/'shared.csv').open('w',newline='')as f:
        w=csv.DictWriter(f,fieldnames=list(usage[0]));w.writeheader();w.writerows(usage)
    print('shared vs independent',usage[-1])


if __name__=='__main__':run(sys.argv[1]if len(sys.argv)>1 else 'reproduction')
