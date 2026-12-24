"""Exact intersection tails under per-person exchangeability with some
arbitrary exceptional clips. No registration as a primary test is implied."""
from panel import *
from math import comb,prod
from fractions import Fraction as Rat
from functools import lru_cache
from itertools import product,combinations
@lru_cache(None)
def choose(n,r):
    return comb(n,r) if 0<=r<=n else 0
@lru_cache(None)
def tail(n,H,m,k):
    if k<=0:return Rat(1)
    if k>m or H<n*k:return Rat(0)
    if H>=n*m:return Rat(1)
    a,r=divmod(H,n)
    ans=0
    for i in range(k,a+1):
        count=choose(m,i)*choose(m-i,a-i)**(n-r)*choose(m-i,a+1-i)**r
        ans+=(-1)**(i-k)*choose(i-1,k-1)*count
    denom=choose(m,a)**(n-r)*choose(m,a+1)**r
    assert 0<=ans<=denom
    return Rat(ans,denom)
def excep(n,H,m,k,s):
    # H is an upper bound on completed column hits. At most s fixed
    # exceptional rows. Conditional on all margins in ordinary rows.
    assert 0<=s<=m
    candidates=[]
    for e in range(min(k,H//n,s)+1):
        w=min(H-n*e,n*(m-s))
        candidates.append((tail(n,w,m-s,k-e),e,w))
    return max(candidates)
def calc():
    results=[];bounds=[];cert=[]
    for label,h,k in [('forward',F,Jf),('reverse',R,Jr),('both',U,Jb)]:
        for extra in [0,90]:
            H=h+extra
            vals=[excep(N,H,M,k,s)for s in range(k+1)]
            assert all(a[0]<=b[0]for a,b in zip(vals,vals[1:]))
            for s,(p,e,w)in enumerate(vals):
                results.append([label,h,k,extra,s,e,w,float(p)])
            for level in [20,60,120,1000]:
                d=next(i for i,y in enumerate(vals)if y[0]>=Rat(1,level))
                bounds.append([label,k,H,extra,level,d,float(vals[d-1][0]),float(vals[d][0])])
                for s in [0,d-1,d]:
                    p,e,w=vals[s]
                    cert.append([label,k,H,extra,level,s,e,w,p.numerator,p.denominator])
            print('sharp',label,extra,float(vals[0][0]),[a[5]for a in bounds[-4:]])
    save('exception','type raw_upper consensus miss_bound excluded best_all regular_hits p',results)
    save('threshold','type consensus max_hits miss_bound denominator first_not_rejected previous p',bounds)
    save('rational','type consensus max_hits miss_bound denominator excluded best_all regular_hits numerator divisor',cert)
def exact_score(m,counts,k):
    d={m:1}
    for z in counts:
        d={i:sum(w*choose(j,i)*choose(m-j,z-i)for j,w in d.items())for i in range(z+1)}
    a=sum(w for j,w in d.items() if j>=k)
    b=prod(choose(m,c)for c in counts)
    assert sum(d.values())==b
    return Rat(a,b)
def brute():
    rows=[]
    for m,n in [(3,4),(4,3),(5,3),(6,3),(7,2)]:
        table={}
        for counts in product(range(m+1),repeat=n):
            for k in range(1,m+1):
                p=exact_score(m,counts,k)
                key=(sum(counts),k)
                table[key]=max(table.get(key,Rat(0)),p)
        for (H,k),p in table.items():
            assert tail(n,H,m,k)==p
            rows.append([n,m,H,k,p.numerator,p.denominator])
    save('small_nulls','subjects clips total threshold numerator divisor',rows)
def verify():
    rows=[]
    for label,H,k in [('forward',F+90,Jf),('reverse',R+90,Jr),('both',U+90,Jb)]:
        for s in [0,k//3,2*k//3,k-1]:
            p,e,w=excep(N,H,M,k,s)
            a,b=divmod(w,N)
            q=exact_score(M-s,[a+1]*b+[a]*(N-b),k-e)
            assert p==q
            rows.append([label,s,e,w,float(p)])
    save('recursion','type excluded best_all regular_hits p',rows)
if __name__=='__main__':
    calc()
    brute()
    verify()
