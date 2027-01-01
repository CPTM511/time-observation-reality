"""Note 48. Separated announcements, a fluctuating ordered interval, and cuts.

Exact rational arithmetic for the graph, weights, and first-hit equations.
Displayed decimal probabilities and entropies use 65 significant digits before
rounding. No data files or random seeds are required.
"""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import product
import json


def dec(x):
    return x if isinstance(x, D) else D(x.numerator) / D(x.denominator)


def show(x):
    return format(dec(x), ".17g")


def entropy(p):
    p = dec(p)
    if p in (0, 1):
        return D(0)
    return -(p*p.ln() + (1-p)*(1-p).ln()) / D(2).ln()


def cost(c, rates):
    # Verified labels are uniform on eight words. Ask what would change
    # if the entire separating system carried no information on success.
    h = entropy(c) + 3*dec(c)
    losses = sum(dec(d) * entropy(c/d) for d in rates if d)
    return show(max(D(0), (len(rates)-1)*h-losses))


def bridge(r):
    p = D(2)**(-D(1)/r)
    k = 1/(2*p-1)
    # Independent yes signals. The target is yes exactly on unanimity.
    assert abs(k*(p-D("0.5")) - D("0.5")) < D("1e-60")
    return dict(readers=r, factor=show(k), equalizing_rate=show(p),
                honest_95_erased_bits=cost(F(19,20), [F(1)]*r))


def interval(n, s, gamma=F(1,50)):
    assert n%2 and 1 <= s and 6*s < n
    m = (n+1)//2
    z = (n*n+5*n+2)//2
    end = F((m-s)*(m+s), z)
    center = F(m*m,z)
    all_active = F((m-s)**2,z)
    beta = 2/(2+gamma)
    c = all_active*beta
    ring = [end,center,end]
    upper = 2*beta*n/(z*(2*s+2/gamma))
    lower = beta*(2*s+1)/(z*(4*s+1/gamma))
    assert 0 < lower <= upper and c <= end < center
    return dict(n=n, spacing=s, gamma=str(gamma), partition=z,
                edge=show(end), center=show(center), all_active=show(all_active),
                authentic=show(c), precision=show(c/center),
                both_directions=show(beta*c), first_word=show(all_active*(1+beta)/2),
                middle_error=show(center-c),
                pair_bound=show((D(2).sqrt()+1)*dec(end-c)),
                erased_bits=cost(c,ring), first_entries=show(gamma*beta*n/z),
                successes_lower=show(lower), successes_upper=show(upper))


def balance(alpha, gamma):
    # Enumerate legal configurations, including which word and which prefix.
    n = 6
    W, q = {}, {}

    def link(x,y,a,b):
        assert x!=y and (x,y) not in q and (y,x) not in q
        assert sum(i!=j for i,j in zip(x,y))==1
        q[x,y],q[y,x] = a,b

    for j in range(n+1):
        w = "L"*j+"R"*(n-j)
        W[w] = F(1)
        if j:
            link(w,"L"*(j-1)+"R"*(n-j+1),1,1)
    for j,p in product(range(n),range(4)):
        before, after = "L"*j, "R"*(n-1-j)
        x = before+"abcd"[p]+after
        W[x] = F(1,4)
        for b in "LR":
            link(before+b+after,x,F(1,4),1)
        for v in range(2):
            link(x,before+str(2*p+v)+after,gamma/2,gamma)
    for left,right,c in product(range(n),range(1,n+1),"01234567"):
        if left>=right:
            continue
        x = "L"*left+c*(right-left)+"R"*(n-right)
        W[x] = alpha**(right-left-1)/8
        if left:
            link(x,"L"*(left-1)+c*(right-left+1)+"R"*(n-right),alpha,1)
        if right<n:
            link(x,"L"*left+c*(right-left+1)+"R"*(n-right-1),alpha,1)
    for (x,y),v in q.items():
        assert v*W[x]==q[y,x]*W[y]
    partition = sum(W.values())
    assert partition == 2*n+1+sum((n+1-k)*alpha**(k-1) for k in range(1,n+1))
    # Conditional independence of the two sides of each single-site cut.
    for j in range(1,n-1):
        for value in set(x[j] for x in W):
            wt, a, b = {}, {}, {}
            for x,t in W.items():
                if x[j]!=value:
                    continue
                i,k = x[:j],x[j+1:]
                wt[i,k] = t
                a[i],b[k] = a.get(i,0)+t,b.get(k,0)+t
            mass = sum(wt.values())
            assert all(wt.get((i,k),0)*mass==a[i]*b[k] for i in a for k in b)
    return dict(alpha=str(alpha),gamma=str(gamma),states=len(W),flows=len(q),
                partition=str(partition))


def small_hit(n,s,gamma):
    # Solve the probability of reaching every reader before the first return
    # to a prefix. Coordinates are inclusive and start at one.
    m = (n+1)//2
    states = [(l,r) for l in range(1,n+1) for r in range(l,n+1)]
    transient = [x for x in states if not (x[0]<=m-s and x[1]>=m+s)]
    A = []
    for x in transient:
        l,r = x
        adj = [(a,b) for a,b in [(l-1,r),(l+1,r),(l,r-1),(l,r+1)] if 1<=a<=b<=n]
        row = [F(-(y in adj)) for y in transient]
        row[transient.index(x)] += len(adj)+(gamma if l==r else 0)
        A.append(row+[F(sum(y not in transient for y in adj))])
    # Exact Gaussian elimination on the grounded Laplacian.
    for i,row in enumerate(A):
        d = row[i]
        for j in range(i,len(row)):
            row[j] /= d
        for k,other in enumerate(A):
            if k==i or not other[i]:
                continue
            scale = other[i]
            for j in range(i,len(row)):
                other[j] -= scale*row[j]
    p = dict(zip(transient,(row[-1] for row in A)))
    assert all(0<t<=1 for t in p.values())
    cap = gamma * sum(p[j,j] for j in range(1,n+1))
    assert (2*s+1)/(4*s+1/gamma) <= cap <= 2*n/(2*s+2/gamma)
    return dict(n=n, spacing=s, gamma=str(gamma), capacity=str(cap),
                fraction_of_first_entries=show(cap/(gamma*n)))


def matrix_product(A,B):
    cols = list(zip(*B))
    return [[sum(a*b for a,b in zip(row,col)) for col in cols] for row in A]


def power(M,n):
    R = [[int(i==j) for i in range(len(M))] for j in range(len(M))]
    while n:
        if n%2:
            R = matrix_product(R,M)
        n //= 2
        if n:
            M = matrix_product(M,M)
    return R


def softened(n,s,den):
    # Zero denotes no cuts. Otherwise each cut has fugacity 1/den.
    # Use all 14 symbols with common integer scaling, fact labels 6..13.
    v = [8,8]+[2]*4+[1]*8
    M = [v,[0,8]+[0]*12]+[[0,8]+[0]*12 for _ in range(4)]
    M += [[8*int(i in (1,j)) for i in range(14)] for j in range(6,14)]
    B = [[(den or 1)*x + (v[j] if den else 0) for j,x in enumerate(row)] for row in M]
    lo = (n+1)//2-s
    H = power(B,lo-1)
    G = power(B,s)
    col = [[1] for _ in range(14)]
    left = matrix_product([v],H)
    right = matrix_product(H,col)
    cen_l = matrix_product(left,G)
    cen_r = matrix_product(G,right)
    z = matrix_product(cen_l,cen_r)[0][0]
    uncut = ((n*n+5*n+2)//2) * 8**n * (den or 1)**(n-1)
    at_center = sum(cen_l[0][j]*cen_r[j][0] for j in range(6,14))
    matching = sum(left[0][j]*G[j][j]**2*right[j][0] for j in range(6,14))
    assert 0<matching<=at_center<=z and uncut<=z
    return dict(n=n,spacing=s,cut=str(F(1,den) if den else 0),no_cut=show(F(uncut,z)),
                center=show(F(at_center,z)),agree=show(F(matching,z)),
                precision_ceiling=show(F(matching,at_center)))


def bodies(n,s,p,g=F(1,50)):
    # Audit three current connected components. Count an isolated cell
    # as silent and repeated use of the same component as a joint failure.
    m = (n+1)//2
    a,z = m-s,(n*n+5*n+2)//2
    beta = 2/(2+g)
    b = 1-(1-p)**2
    outside = b-(b-p)/a
    cover = F(a*a,z)
    distinct = b*outside**2-2*outside*p**s+p**(2*s)
    c = beta*cover*distinct
    def rate(i):
        return ((i-1)*(n-i)*b+(n-1)*p)/z
    d,dm = rate(a),rate(m)
    assert 0<c<=d<=dm and s>=3
    return dict(n=n,spacing=s,bond=str(p),gamma=str(g),edge=show(d),center=show(dm),
                authentic=show(c),precision=show(c/dm),both_directions=show(beta*c),
                erased_bits=cost(c,[d,dm,d]),same_component=show(cover*(2*p**s-p**(2*s))))


def links(p):
    # Small exhaustive check of elongation with a new bond, its reversal
    # and release or return of each bond in the interior. Refresh rate one.
    n = 7
    stations = 0
    checks = 0
    total = F(0)
    def weight(e):
        return p**sum(e)*(1-p)**(len(e)-sum(e))
    for lo in range(n):
        for hi in range(lo,n):
            for bonds in product([0,1],repeat=hi-lo):
                stations += 1
                u = weight(bonds)
                for j,b in enumerate(bonds):
                    if b==0:
                        v = bonds[:j]+(1,)+bonds[j+1:]
                        assert u*p==weight(v)*(1-p)
                        checks += 1
                for possible,ext in [(lo>0,(1,)+bonds),(hi<n,bonds+(1,))]:
                    if possible:
                        assert u==weight(ext)/p
                        checks += 1
                if (lo,hi)==(0,6):
                    # Sites 0, 3, 6. They must lie in three different bodies.
                    if bonds[0] and bonds[5] and any(bonds[2:4]) and not all(bonds[:3]) and not all(bonds[3:]):
                        total += u
    assert total==(1-(1-p)**2)*p**2-2*p**4+p**6
    return dict(p=str(p),interval_states=stations,balanced_edges=checks,
                three_bodies_given_cover=str(total))


def blanks():
    # Adjacent swaps deliver the first register to each target in turn.
    # Undo every transport swap, but keep the controlled modular addition.
    count = 0
    for a,b,c in product(range(8),repeat=3):
        x = [a,b,0,c,0]
        for t in (2,4):
            for i in range(t-1):
                x[i],x[i+1] = x[i+1],x[i]
            x[t] = (x[t]+x[t-1])%8
            for i in reversed(range(t-1)):
                x[i],x[i+1] = x[i+1],x[i]
        assert x==[a,b,a,c,a]
        count += 1
    return count


def main():
    return dict(bridge=[bridge(r) for r in (2,3,5)], swaps=blanks(),
                balance=[balance(a,g) for a in [F(1,2),F(1),F(2)] for g in [F(1,50),F(2)]],
                inspections=[interval(n,s) for n,s in [(101,1),(1001,10),(10001,100)]]+
                            [interval(1001,10,F(2)),interval(1001,10,F(20))],
                first_hit=[small_hit(n,s,g) for n,s in [(7,1),(13,2)] for g in [F(1,50),F(2)]],
                bodies=[bodies(10001,100,F(9,10),g) for g in [F(1,50),F(2),F(20)]]+
                       [bodies(10001,100,F(999,1000)),bodies(7,3,F(1,2))],
                links=[links(p) for p in [F(1,2),F(9,10)]],
                cuts=[softened(1001,10,d) for d in [0,10**10,10**8,10**6,10**4,100,1]])


if __name__ == "__main__":
    with localcontext() as ctx:
        ctx.prec = 65
        print(json.dumps(main(),indent=2))
