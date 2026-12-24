"""Exact rational primal/dual checks of all bounds for one synthetic family.
HiGHS proposes a basis; each proposal is accepted using rational arithmetic only.
No external data. Natural entropy, clock signal speed 1, c=1, hot=2, cold=1.
"""
from itertools import permutations,combinations
from pathlib import Path
import csv
import numpy as np
from scipy.optimize import linprog
from flint import fmpq as Q, fmpq_mat as Mat

def require(t,desc):
    if not t:raise ArithmeticError(desc)
def number(x):
    return int(x.p)/int(x.q)
def input_table(eta,bad):
    # x_i=i*log(2)/2, N_i as given; use a smooth positive interpolation
    # between sites for the metric. Arbitrary endpoint slopes g'_i.
    N=[Q(1),Q(6,5),Q(4,5),Q(3,2),Q(3,4),Q(9,10)]
    D={}
    for i,j in permutations(range(len(N)),2):
        h=2**abs(i-j)
        u=Q(2*(h*h+1),h*h-1)+Q(h+1,h-1)
        e=Q(((19*i+37*j+11*i*j+6)%53)-26,27)
        D[i,j]=Q(i-1,17)+(u if i>j else -u)/(6*N[i])+e*eta
    if bad:D[2,3]+=Q(1,20)
    return N,D

def lp(eta,bad,idx,ref):
    # variable vector consists of n-1 lapse ratios (ref fixed), n additive
    # nuisance terms, and optional common slack. All inequalities <= rhs.
    N,D=input_table(eta,bad)
    n=len(N)
    rows=[]
    for i,j in combinations(range(n),2):
        for t in (-1,1):
            a=[Q(0)]*(2*n)
            a[i]=t*D[i,j]-eta
            a[j]=t*D[j,i]-eta
            a[n+i]=a[n+j]=Q(-t)
            rows.append(a)
    for i in range(n):
        a=[Q(0)]*(2*n);a[i]=Q(-1);rows.append(a)
    rhs=[-a[ref]for a in rows]
    ids=list(range(2*n));ids.remove(ref)
    A=[[a[j]for j in ids]+([Q(1)]if bad else [])for a in rows]
    goal=[Q(1 if j==idx else 0)for j in ids]+([Q(1)]if bad else [])
    return A,rhs,goal,N[idx]/N[ref]
def certify(A,b,c,I):
    # Verify an exact maximum of c' x under A x <= b.
    B=Mat([A[i]for i in I])
    rhs=Mat([[b[i]]for i in I])
    obj=Mat([c])
    x=B.solve(rhs)
    dual=B.transpose().solve(obj.transpose())
    require(all(v>=0 for v in dual.entries()),'dual sign')
    require(all(u<=v for u,v in zip((Mat(A)*x).entries(),b)),'primal sign')
    val=(obj*x)[0,0]
    require(val==(dual.transpose()*rhs)[0,0],'duality gap')
    return val
def basis(A,b,c):
    m=len(c)
    res=linprog(-np.array(list(map(number,c))),np.array([list(map(number,a))for a in A]),
        np.array(list(map(number,b))),bounds=(None,None),method='highs-ds',
        options={'dual_feasibility_tolerance':1e-10,'primal_feasibility_tolerance':1e-10})
    require(res.success,res.message)
    I=sorted(range(len(A)),key=lambda e:(abs(res.ineqlin.residual[e]),res.ineqlin.marginals[e]))[:m]
    return I
def run(refresh=False):
    path=Path(__file__).parent/'results'/'linear_bounds.tsv'
    if not refresh:
        existing=list(csv.DictReader(path.open(encoding='utf-8'),delimiter='\t'))
    data=[]
    for iunit in (10**8,10**6,10**5):
        eta=Q(1,iunit)
        relative=[]
        for i,j in [*permutations(range(6),2),(-1,0)]:
            bad=i<0
            A,b,c,target=lp(eta,bad,i,j)
            I=(basis(A,b,c) if refresh else list(map(int,existing[len(data)]['basis'].split(','))))
            val=certify(A,b,c,I)
            if bad:
                require(val<0,'corruption undetected')
                print(eta,'rejection slack',number(val))
            else:
                require(val>=target,'excluded truth')
                relative.append(number(val/target-1))
            data.append([str(eta),str(i),str(j),str(val),str(target)if not bad else '',','.join(map(str,I))])
        print(eta,'max upper relative excess',max(relative))
    if not refresh:
        require([list(row.values())for row in existing]==data,'stored mismatch')
    else:
        with path.open('w',encoding='utf-8',newline='')as w:
            t=csv.writer(w,delimiter='\t',lineterminator='\n')
            t.writerow('eta i j upper true basis'.split())
            t.writerows(data)
if __name__=='__main__':
    import sys
    run('--generate' in sys.argv)
