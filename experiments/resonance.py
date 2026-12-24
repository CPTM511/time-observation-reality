"""Exact, finite enumeration for the order and clock examples. Synthetic only.
Python >=3.10. Units of energy gaps are hbar omega. No search outside the stated finite sets.
"""
from collections import defaultdict
from itertools import combinations_with_replacement, product
from math import sqrt, fsum, comb
import json

def multiplicity(k,n,levels,neg,rvec):
    # A record contains total excitation, product sign and count.
    state={(0,1):1}
    for _ in range(n):
        out=defaultdict(int)
        for (j,s),a in state.items():
            for unit in levels: out[j+unit,s*int(1-2*(unit in neg))]+=a
        state=out
    ans=defaultdict(lambda:[0,0])
    for (j,s),a in state.items():
        for i,w in enumerate(rvec):
            if w: ans[j+i][int(s<0)]+=a*w
    m=len(levels)
    denom=m**n*sum(rvec)
    assert sum(sum(r) for r in ans.values())==denom
    return {j:v for j,v in ans.items() if v[0]*v[1]},denom

def traceval(blocks,denom):
    return 2*fsum(sqrt(t*s) for t,s in blocks.values())/denom
def free_moment_delta(levels,neg,n):
    # Constant term of (|P_plus|^2/m)^n-(|P_minus|^2/m)^n, by 1D Laurent arithmetic.
    def c(M):
        density=defaultdict(int)
        for j in levels:
            for i in levels:density[j-i]+=1-2*((j in M)^(i in M))
        state={0:1}
        for r in range(n):
            new=defaultdict(int)
            for j,a in state.items():
                if a:
                    for i,b in density.items():new[j+i]+=a*b
            state=new
        return state[0]
    return c(set())-c(neg),len(levels)**n

def guarded(k,m):
    # Choose each new integer above all previous ones, with no nearly cancelling
    # relation of total absolute multiplicity at most 2k using that index.
    levels=[0,1,k]
    for _ in range(m-3):
        # For each distinct nonzero coefficient l=1..2k on new integer M
        # consider all previous integer combinations with L1 norm <=2k-l.
        sums={0}
        step=set(levels[1:])|{-i for i in levels[1:]}|{0}
        forbidden=set()
        for l in range(2*k,0,-1):
            for s in sums:
                for p in range(max(levels[-1]+1,-((k-s)//l)),(s+k)//l+1):
                    if abs(l*p-s)<=k:forbidden.add(p)
            sums={x+y for x in sums for y in step}
        p=levels[-1]+1
        while p in forbidden:p+=1
        levels.append(p)
    return tuple(levels)

def full_boundary(k,levels,neg):
    # Independent verification by explicit strings at exact threshold.
    ncases=0
    for n in range(1,k+1):
        b=k-n
        s=defaultdict(lambda:[[],[]])
        for u in product(levels,repeat=n):
            for off in range(b+1):
                s[sum(u)+off][sum(i in neg for i in u)%2].append((u,off))
        cases={j:v for j,v in s.items() if min(map(len,v))>0}
        assert list(cases)==[k],cases
        a,d=cases[k]
        assert a==[((1,)*n,b)],a
        assert len(d)==n and all(z==0 and sorted(w)==[0]*(n-1)+[k] for w,z in d),d
        ncases+=1
    return ncases
def main():
    counts={'dp':0,'threshold_strings':0,'fourier':0,'misses_if_reference_diagonal':0}
    samples=[]
    for k in range(2,14):
        amps=[(0,1,k)]
        if k<=4:amps+=[guarded(k,m) for m in range(4,7)]
        if k==5:amps+=[guarded(k,4)]
        for L in amps:
            m=len(L)
            for extra in product([0,1],repeat=m-3):
                neg={k}|{j for j,x in zip(L[3:],extra) if x}
                if k<=9:counts["threshold_strings"]+=full_boundary(k,L,neg)
                for n in range(1,k+1):
                    if m==3 or (m<=5 and k<=4):
                        v,d=free_moment_delta(L,neg,n)
                        assert v==(4*k if n==k else 0)
                        counts["fourier"]+=1
                    for b in range(0,k+1):
                        rvec=[1]*(b+1)
                        cross,total=multiplicity(k,n,L,neg,rvec)
                        assert bool(cross)==(n+b>=k),(k,n,b,L,neg,cross)
                        if n+b==k:
                            assert cross=={k:[1,n]}
                            assert traceval(cross,total)==2*sqrt(n)/(m**n*(b+1))
                        if n<k and b>=k-n:
                            assert not multiplicity(k,n,L,neg,[1])[0]
                            counts['misses_if_reference_diagonal']+=1
                        if m==3 and k in (2,3,4,6,9,12,13) and (n+b==k or (n==1 and b==k)):
                            samples.append(dict(k=k,n=n,b=b,pairs=cross,denominator=total,distance=traceval(cross,total),success=(1+traceval(cross,total))/2))
                        counts['dp']+=1
    # Dense spectra defeat the threshold. k=5 now contains extra energy 4.
    # Signs +,+,+,- change only at 5. 5+0 = 4+1 opens an order 2 test.
    premature,den=multiplicity(5,2,(0,1,4,5),{5},[1])
    assert premature=={5:[2,2]}
    # k=5, n=1, b=9, only ends coherent. Support reaches a large gap but misses 4,5.
    assert not multiplicity(5,1,(0,1,5),{5},[1]+[0]*8+[1])[0]
    return dict(conditions="coherent reference with weights r_i interpreted as unnormalized populations, all hidden phases common",counts=counts,guarded={f"{k},{m}":guarded(k,m) for k,m in [(2,6),(3,6),(4,6),(5,4)]},counterexample=[premature,den,traceval(premature,den)],samples=samples)
if __name__=='__main__': print(json.dumps(main(),ensure_ascii=False,indent=2))
