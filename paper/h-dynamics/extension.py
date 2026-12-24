"""Exact dyadic certificates for exchangeable sign alternatives.
Only integers and Fractions are used to certify the lower and upper endpoints.
"""
from itertools import combinations
from math import comb, prod, sqrt, log
from fractions import Fraction as F
from pathlib import Path
import csv
import numpy as np

root=Path(__file__).parent/'results'
root.mkdir(exist_ok=True)

def save(name,cols,rows):
    with (root/name).open('w',encoding='utf-8',newline='') as handle:
        w=csv.writer(handle,lineterminator='\n')
        w.writerow(cols.split());w.writerows(rows)
    print(name,len(rows))

def facets(N,k):
    """Endpoint roots plus separated successive pairs, all distinct."""
    for b,c in [(0,0),(0,1),(1,0),(1,1)]:
        if k<b+c or (k-b-c)%2:continue
        n=N-b-c
        m=(k-b-c)//2
        for src in combinations(range(n+1-m),m):
            yield ((0,)*b+tuple(t for i,r in enumerate(src) for t in (b+i+r,b+i+r+1))+(N,)*c)

def weights(N,R):
    return [comb(N,j)*abs(prod(j-z for z in R)) for j in range(N+1)]

def gap_values(N,num,den):
    return [2*den**N-(den+num)**x*(den-num)**(N-x) for x in range(N+1)]

def dot(a,b):return sum(x*y for x,y in zip(a,b))
def encode(items):return ';'.join(map(str,items))

def sparse(N,k,num,den,R):
    """A primal distribution with at most k+1 support points, if found."""
    g=[comb(N,x)*w for x,w in enumerate(gap_values(N,num,den))]
    for x0 in range(N+1):
        if x0 in R:continue
        sup=sorted(R+(x0,))
        vals=[]
        for j in sup:
            roots=[z for z in sup if z!=j]
            val=F(sum(g[x]*prod(x-r for r in roots) for x in range(N+1)),
                  (2*den)**N*prod(j-r for r in roots))
            if val<0:break
            vals.append(val)
        if len(vals)!=k+1:continue
        for i in range(k+1):
            assert sum(q*comb(x,i) for q,x in zip(vals,sup))==comb(N,i)*(2*F(1,2)**i-F(den+num,2*den)**i)
        return sup,vals
    return (),()

def bracket(N,k,bits=34):
    R=list(facets(N,k)); W=[weights(N,f) for f in R]
    assert len(R)==len(set(R)) and all(len(z)==len(set(z))==k for z in R)
    # Localize approximately by floating point; verify both inequalities exactly below.
    den=2**bits
    matrix=np.array(W,dtype=float)
    matrix/=matrix.sum(axis=1,keepdims=True)
    x=np.arange(N+1)
    l,r=0,den
    while r>l+1:
        t=(l+r)//2
        z=t/den
        u=(1+z)**x*(1-z)**(N-x)
        if ((matrix*u[None,:]).sum(axis=1)).max()<=2:l=t
        else:r=t
    def margins(t):
        v=gap_values(N,t,den)
        return [dot(w,v) for w in W]
    while min(margins(l))<0:
        l-=1
    while min(margins(l+1))>=0:
        l+=1
    valid=min(margins(l)); invalid=margins(l+1)
    assert valid>=0 and min(invalid)<0
    bad=R[invalid.index(min(invalid))]
    support,mass=sparse(N,k,l,den,bad)
    return [N,k,len(R),l,l+1,den,format(l/den,'.12g'),format(l*sqrt(k*(2*N-k))/den/log(2),'.10g'),
            encode(bad),valid,min(invalid)], [N,k,l,den,encode(support),encode(mass)]

def pair_test(N,num,den):
    q=F(num,den)
    mean=N*(1-q)/2
    frac=mean-int(mean)
    return N*(1-(2*N-1)*q*q)>=4*frac*(1-frac)

def run():
    rows=[];primal=[]
    for N in range(2,19):
        for k in range(2,N+1):
            t,s=bracket(N,k)
            rows.append(t);primal.append(s)
            if k==2:
                assert pair_test(N,t[3],t[5]) and not pair_test(N,t[4],t[5])
            if k==N:
                assert (t[5]+t[3])**N<=2*t[5]**N<(t[5]+t[4])**N
    assert all(r[4] and r[5] for r in primal)
    save('boundaries.csv','N k facets low high den approx normalized witness_roots min_valid_sum negative_sum',rows)
    save('primal.csv','N k num den support probabilities',primal)
    print('facets',sum(r[2] for r in rows))
    print('N=12',[(r[1],r[6])for r in rows if r[0]==12])

if __name__=='__main__':run()
