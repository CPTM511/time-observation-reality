"""Sensitivity to arbitrary dependence inside fixed independent blocks."""
from overlap import *
def uneven(m,h,k):
    if min(h)<k:return Rat(0)
    total=prod(choose(m,a)for a in h);c=0
    for j in range(k,min(h)+1):
        c+=(-1)**(j-k)*choose(j-1,k-1)*choose(m,j)*prod(choose(m-j,a-j)for a in h)
    assert 0<=c<=total
    return Rat(c,total)
def groups(n,b,m,H,k):
    # take the greatest number of b-blocks plus any smaller residual group
    g,r=divmod(n,b);sol=[]
    for v in (range(min(m,H//r)+1)if r else [0]):
        u=min(m*g,(H-r*v)//b)
        a,z=divmod(u,g)
        h=[a]*(g-z)+[a+1]*z+([v]if r else [])
        p=uneven(m,h,k)
        sol.append((p,h))
    return max(sol)
def partitions(n,b):
    if not n:
        yield []
        return
    for q in range(1,min(n,b)+1):
        for w in partitions(n-q,q):
            yield [q,*w]
def run():
    rows=[]
    for tag,h,k in [('forward',F,Jf),('reverse',R,Jr),('both',U,Jb)]:
        for extra in [0,90]:
            a=[]
            for b in range(1,N+1):
                p,c=groups(N,b,M,h+extra,k)
                if b==1:assert p==tail(N,h+extra,M,k)
                a.append(p)
                sizes=[b]*(N//b)+([N%b]if N%b else [])
                rows.append([tag,k,h,extra,b,' '.join(map(str,sizes)),' '.join(map(str,c)),float(p)])
            print(tag,extra,[float(f'{float(t):.4g}')for t in a[:6]],flush=True)
            assert a==sorted(a)
    save('blocks','task all_correct max_hits misses block_cap group_sizes group_hits p',rows)
def small():
    tests=[]
    for n,m in [(4,5),(5,3),(6,3)]:
        for b in range(1,n+1):
            d=[{}for _ in range(m+1)]
            for s in partitions(n,b):
                for h in product(range(m+1),repeat=len(s)):
                    cost=sum(i*j for i,j in zip(s,h))
                    for k in range(1,m+1):
                        p=uneven(m,h,k)
                        d[k][cost]=max(p,d[k].get(cost,0))
            for k in range(1,m+1):
                v=Rat(0)
                for H in range(m*n+1):
                    v=max(v,d[k][H])
                    sol,c=groups(n,b,m,H,k)
                    assert sol==v
                    tests.append([n,m,b,H,k,sol.numerator,sol.denominator])
    save('small_blocks','n m b H k numerator divisor',tests)
if __name__=='__main__':
    run()
    small()
