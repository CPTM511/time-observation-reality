"""Exact integer coordinates (t,x1,x2,x3,x4) of a two-layer order in 4+1 dimensions.
Checks every unordered pair and outputs a direct certificate. No experimental data.
"""
from itertools import combinations
from collections import Counter
from fractions import Fraction as F
from math import sqrt
import json
A=[(0,6,0,0,0),(0,-6,0,0,0)]
sgn=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
B=[(-18,0,*[18*z for z in r]) for r in sgn]
def probe(mask):
    a=mask&3;b=mask>>2
    exceptions={0:(17,-24),63:(17,9),3:(10,0),60:(72,82)}
    if mask in exceptions:return (*exceptions[mask],0,0,0)
    one=a in (1,2);part=b not in (0,15)
    x=(1 if a==1 else -1)*(10 if part else 18 if b==0 else 14) if one else 0
    if part:
        d=[sum(s[k] for j,s in enumerate(sgn) if b&(1<<j)) for k in range(3)]
        if b.bit_count()==2:
            u=12 if one else 18 if a==0 else 14
            v=[u*z//2 for z in d]
        else:
            u=7 if one else 10 if a==0 else 8
            v=[u*z for z in d]
    else:v=[0,0,0]
    return (17,x,*v)
def maskname(m):return ''.join(str(k+1) for k in range(6) if (1<<k)&m) or 'empty'
def verify(single=False):
    sites=A+B
    offers=[m for m in range(64) if single or m.bit_count()!=1]
    cells=[(f'A{k+1}',v) for k,v in enumerate(sites)]+[('S'+maskname(m),probe(m)) for m in offers]
    gap0=float('inf');minQ=10**10;stats=Counter();near=None;eps=F(1,8)
    for i,j in combinations(range(len(cells)),2):
        u,v=cells[i][1],cells[j][1]
        dt=v[0]-u[0]
        r2=sum((a-b)**2 for a,b in zip(u[1:],v[1:]))
        Q=dt*dt-r2
        hit=(i<6<=j and bool((1<<i)&offers[j-6]))
        assert (Q>0 and dt>0) if hit else Q<0,(i,j,u,v,hit,Q)
        # Euclidean displacement <= eps for each whole spacetime vector is sufficient:
        # changes to |dt| and to ||dx|| are both <=2eps.
        if hit:assert dt>4*eps and (dt-4*eps)**2>r2
        else:assert (abs(dt)+4*eps)**2<r2
        gap=abs(sqrt(r2)-abs(dt))
        if gap<gap0:gap0=gap;near=[cells[i][0],cells[j][0]]
        minQ=min(minQ,abs(Q));stats['strict_timelike' if hit else 'spacelike']+=1
    assert len(set(v for k,v in cells))==len(cells)
    return dict(events=len(cells),pairs=sum(stats.values()),counts=dict(stats),min_abs_Q=minQ,
       min_cone_margin=gap0,one_closest_pair=near,certified_euclidean_error_per_event=str(eps),coords=dict(cells))
def weights(n,L):
    r=[*range(n+1),L]
    from math import prod,lcm,gcd
    den=[prod(u-v for v in r if v!=u) for u in r];s=lcm(*den)
    w=[s//a for a in den];g=gcd(*w);w=[z//g for z in w]
    return r,w
def main():
    print(json.dumps(dict(type='exact synthetic Minkowski order. No spacetime dimension measured',
      P6=verify(),all_probes=verify(True)),indent=2))
if __name__=='__main__':main()
