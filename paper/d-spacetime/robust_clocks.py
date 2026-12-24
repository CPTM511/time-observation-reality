"""Noisy clock controls, projection estimator and a deterministic bound."""
from itertools import combinations
from math import sqrt
import numpy as np
from jet_clocks import matrix
from clock_tests import write,synthetic

def design(n):
    edges=np.array(list(combinations(range(n),2)),dtype=int)
    i,j=edges.T
    B=np.eye(n)[i]+np.eye(n)[j]
    P=np.eye(len(B))-B@np.linalg.solve(B.T@B,B.T)
    return edges,B,P
def edge_matrix(D,edges):
    A=np.zeros((len(edges),len(D)))
    i,j=edges.T
    A[np.arange(len(A)),i]=D[i,j]
    A[np.arange(len(A)),j]=D[j,i]
    return A
def factor(A):
    _,s,v=np.linalg.svd(A,full_matrices=A.shape[0]<A.shape[1])
    if len(s)<len(v):s=np.pad(s,(0,len(v)-len(s)))
    z=v[-1].copy()
    if z.sum()<0:z*=-1
    return z,s[-2],s[-1]
def cone(v,second,first,eta):
    """Pointwise input errors at most eta, no stochastic assumption.
    Returned scalar bounds max |estimated_ratio/true_ratio - 1|.
    Floating implementation, not an interval proof."""
    n=len(v)
    delta=sqrt(2*n-2)*eta
    if first>delta:return 'reject',np.inf
    if second<=delta:return 'unknown',np.inf
    sine=sqrt(max(0, (delta**2-first**2)/(second**2-first**2)))
    if min(v)<=sine:return 'unknown',np.inf
    # An in-cone vector with positive entries must be near +v.
    a=sine/sqrt(1-sine*sine)
    # n_i/cos(theta) is within a*sqrt(1-v_i^2) of v_i.
    err=a*np.sqrt(np.maximum(0,1-v*v))/v
    top=np.sort(err)[-2:]
    return 'finite',(1+top[0])/(1-top[1])-1
def score(v,N):
    if min(v)<=0:return np.inf
    z=v/N
    return z.max()/z.min()-1
def unit(A):
    return A/np.linalg.norm(A,axis=1)[:,None]
def embed(D):
    n=len(D);edges,B,P=design(n)
    C=P@edge_matrix(D,edges)
    consec=matrix(D)
    full=matrix(D,True)
    square=full[::2]-full[1::2]
    F=np.vstack((full,square))
    if np.max(abs(F.T@F-(n-1)*(n-2)*C.T@C))>1e-8:
        raise ArithmeticError('complete-contrast identity')
    return [unit(consec),unit(full),full,C]
def study():
    rng=np.random.default_rng(729103)
    kinds=['consecutive_unit','all_unit','all_raw','projected']
    data=[];summary=[]
    for k in [.05,.4,.8,.95]:
        for eta in [1e-8,1e-6,1e-4]:
            sub=[]
            for rep in range(300):
                L=np.r_[0,np.cumsum(rng.uniform(.4,1.4,size=5))]-2
                r=rng.uniform(.65,1.45)
                p=rng.uniform(-.43,.43)
                c=rng.choice([.5,1,2])
                _,D,N,_=synthetic(L,r,r*k,c,p)
                DW=D+rng.uniform(-eta,eta,size=D.shape)
                np.fill_diagonal(DW,0)
                rows=embed(DW)
                errs=[]
                for A in rows:
                    v,sec,fst=factor(A)
                    errs.append(score(v,N))
                outcome,b=cone(v,sec,fst,eta+1e-11)
                if outcome=='reject' or (outcome=='finite' and errs[-1]>b+1e-9):
                    raise ArithmeticError('cone violation')
                row=(k,eta,rep,p,c,r,*L,*errs,sec,fst,outcome,b)
                data.append(row);sub.append(row)
            for i,m in enumerate(kinds):
                vals=np.array([u[12+i] for u in sub])
                ok=vals<=.01
                finite=np.isfinite(vals)
                bd=sum(u[-1]<=.01 for u in sub) if i==3 else ''
                summary.append((k,eta,m,len(sub),sum(finite),sum(ok),np.median(vals),bd))
    write('held_out','k eta rep p c r ell0 ell1 ell2 ell3 ell4 ell5 consecutive_unit all_unit all_raw projected second first bound_status angle_upper',data)
    write('comparison','k eta method total positive within_1pct median angle_within_1pct',summary)
    for m in kinds:
        print(m,sum(u[5]for u in summary if u[2]==m))
    print('angle',sum(u[-1]<=.01 for u in data),'/',len(data))
if __name__=='__main__':study()
