"""Research note 35. Exact graph tests, cubic sweeps and dates of common causes."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import factorial, prod
import json

from flint import arb, ctx, fmpq_mat


def decimal(x, digits=14, side=0):
    """Outward rounding on bounds. Require the entire ball to agree."""
    y = x*10**digits
    if isinstance(x, arb):
        v = (y.ceil() if side > 0 else y.floor() if side < 0 else (y+arb(1)/2).floor())
        k = v.unique_fmpz()
        assert k is not None, (x, digits)
        k = int(k)
    else:
        k = -(-y//1) if side > 0 else y//1 if side < 0 else (y+Q(1, 2))//1
    a, b = divmod(abs(k), 10**digits)
    return ("-" if k < 0 else "")+str(a)+"."+str(b).zfill(digits)


def ball(q):
    return arb(q.numerator)/q.denominator


def ring():
    """Tricolour, mu=3/4. Each update has denominator 24 plus site choice."""
    words = ["".join(w) for w in product("012", repeat=4)]
    n = len(words)
    # Rate numerator for a specified colour is 2 + 9 times its neighbour count.
    def weight(word, i, c):
        return 2+9*((word[i-1] == c)+(word[(i+1) % 4] == c))

    matrix = [[0]*n for _ in words]
    for i, x in enumerate(words):
        for j in range(4):
            for c in "012":
                y = x[:j]+c+x[j+1:]
                matrix[i][words.index(y)] += weight(x, j, c)
        assert sum(matrix[i]) == 96
    a = fmpq_mat(matrix)
    for i in range(n):
        a[i, i] -= 96
        a[i, 0] = 1
    pi = a.transpose().solve(fmpq_mat([[int(i == 0)] for i in range(n)]))
    p = [Q(str(pi[i, 0])) for i in range(n)]
    assert min(p) > 0 and sum(p) == 1
    assert all(sum(p[i]*matrix[i][j] for i in range(n)) == p[j]*96 for j in range(n))
    violations = sum(p[i]*matrix[i][j] != p[j]*matrix[j][i]
                     for i, j in combinations(range(n), 2))

    path = ["0002", "0102", "0112", "0012", "0002"]
    def around(seq):
        return [matrix[words.index(u)][words.index(v)] for u, v in zip(seq, seq[1:])]
    f, b = around(path), around(path[::-1])
    assert Q(prod(f), prod(b)) == Q(121, 40)
    return dict(path=path, forward=f, backward=b, denominator=96,
                ratio=str(Q(prod(f), prod(b))), current_edges=violations,
                stationary={x: str(v) for x, v in zip(words, p)})


@lru_cache(None)
def square(n, i, j, si, sj, q):
    """Test all two-coordinate cycles given just two incident edge lists."""
    # Up to a global colour permutation the first site changes from 0 to 1.
    # Other sites outside both neighbourhoods have no effect.
    support = sorted((set(si) | set(sj))-{i, j})
    state = [0]*n

    def cross(nb, x, y, other, u, v):
        # Change in conditional odds y:x when the neighbour changes u to v.
        dx = len(nb)+3*q*sum(state[z] == x for z in nb if z != other)
        dy = len(nb)+3*q*sum(state[z] == y for z in nb if z != other)
        return ((dy+3*q*(v == y))*(dx+3*q*(u == x)),
                (dx+3*q*(v == x))*(dy+3*q*(u == y)))

    for row in product(range(q), repeat=len(support)):
        for k, c in zip(support, row):
            state[k] = c
        for a, b in combinations(range(q), 2):
            x, y = cross(si, 0, 1, j, a, b)
            u, v = cross(sj, a, b, i, 0, 1)
            if x*v != u*y:
                return False
    return True


def graphs(n):
    edges = list(combinations(range(n), 2))
    count = [0, 0, 0]
    for mask in range(1 << len(edges)):
        links = [(u, v) for s, (u, v) in enumerate(edges) if (mask >> s) & 1]
        if len(links) < n-1:
            continue
        nb = [[] for _ in range(n)]
        for u, v in links:
            nb[u].append(v)
            nb[v].append(u)
        connected = {0}
        todo = [0]
        while todo:
            for v in nb[todo.pop()]:
                if v not in connected:
                    todo.append(v)
                    connected.add(v)
        if len(connected) != n:
            continue
        count[0] += 1
        complete = len(links) == len(edges)
        cycle = all(len(s) == 2 for s in nb)
        for q in (2, 3):
            passes = all(square(n, i, j, tuple(nb[i]), tuple(nb[j]), q) for i, j in links)
            assert passes == (complete or (cycle and q == 2))
            count[q-1] += int(passes)
    return dict(n=n, connected=count[0], binary=count[1], ternary=count[2])


def sweep(length):
    """Flip every spin in each direction. Check local counts on both passes."""
    dims = (length, 10, 10)
    sites = list(product(*(range(n) for n in dims)))
    def stage(s):
        return 0 if (s[1]+2*s[2]) % 5 == 0 else 2-sum(s) % 2
    order = sorted(sites, key=stage)
    plus = set()
    hist = []
    for direction in (1, 0):
        counts = Counter()
        for s in order:
            assert (s in plus) != bool(direction)
            num = 0
            for j, w in enumerate(dims):
                for step in (-1, 1):
                    t = s[:j]+((s[j]+step) % w,)+s[j+1:]
                    num += (t in plus) == bool(direction)
            counts[num] += 1
            (plus.add if direction else plus.remove)(s)
        hist.append([counts[k] for k in range(7)])
    assert not plus and hist[0] == hist[1] == [20, 60*length-40, 20, 0, 0, 0, 40*length]
    return dict(length=length, sites=len(sites), counts=hist[0])


def cubic(q, scans):
    mu = ball(q)
    f = [((3+j*mu)/(3-j*mu)).log() for j in range(4)]
    slope = (f[3]+f[2])/5
    limit = (2*f[3]-3*f[2])/5
    assert abs(f[1]-slope) < limit and 0 < limit
    witnesses = []
    for row in scans:
        v = sum(count*(f[j-3] if j >= 3 else -f[3-j])
                for j, count in enumerate(row["counts"]))/row["sites"]
        theory = limit-(f[3]-2*f[2]+f[1])/(5*row["length"])
        assert v.overlaps(theory) and 0 < v < limit
        witnesses.append(decimal(v, side=-1))
    return dict(copy=str(q), log_odds=[decimal(t) for t in f[1:]],
                ising_coupling=decimal(slope/4), loss=decimal(limit),
                factor=decimal(limit.exp()), witnesses=witnesses)


def speed(rho):
    return 2*rho/(1+rho**2)


def root(mu, s):
    a = 1+s/(2*mu)
    return 1/(a+(a*a-1).sqrt())


def age(r, gaps):
    rho = ball(r)
    mu = speed(rho)
    noise = 1-mu
    assert root(mu, 2*noise).overlaps(rho)
    z = root(mu, 3*noise)
    return [dict(distance=d, same=decimal(rho**d), order=decimal((1+rho**d-z**d)/2),
                 mean=decimal(1/noise+d/(2*(1-mu**2).sqrt()), 9))
            for d in gaps]


def isolated():
    b, guard = 4097, 60
    rho = 1-1/arb(4500)
    w = arb(b-1).log()
    mu = speed(rho)
    noise = 1-mu
    keep = (-(b*noise+mu)*w).exp()*(1-(-mu*w/2).exp())**2*(1-(-mu*w).exp())**(b-2)
    z = root(mu, 3*noise)
    # Two backwards positions in a single eligible layer.
    bad = 2*(arb(1).exp()*w/guard)**guard/keep
    gap = min(rho**j-z**j for j in (b-1-2*guard, b-1))
    assert 0 < bad < 1 and gap > 0
    return dict(b=b, guard=guard, window=decimal(w), copy=decimal(mu, 17),
                eligible_floor=decimal(keep**2, 19, -1),
                eligible_cap=decimal(keep**2, 19, 1),
                movement_failure_cap=decimal(bad, 26, 1),
                order_floor=decimal((1+(1-bad)*gap)/2, 14, -1))


def spread(mu, d):
    """Keep one labelled family intact until it reaches size d+1."""
    f, delta = arb(1), arb(1)
    for k in range(1, d+1):
        delta += k*(1-mu)/mu*f
        f += delta
    return 1/f


def far():
    rho, d, b, m = 1-1/arb(100000), 1000, 100, 8
    mu = speed(rho)
    p = rho**(d*m)
    match = ((1+rho**d)/2)**m
    no_wall = ((1+rho)/2)**(m*(b-1))
    chance = arb(1)/factorial(m)
    bound = chance+(1-no_wall)/p
    root_bound = (match/p*chance).sqrt()
    worst = rho**((d+2*(b-1))*m)
    x = 2/(1+(1+4*arb(b)).sqrt())
    top = x**2*(1-x)**2*(1-x**2)**(b-2)
    reach = spread(mu, d)
    assert 0 < reach < 1/arb(d+1)
    return dict(b=b, distance=d, channels=m, same=decimal(p), agreement=decimal(match),
                selected_floor=decimal(reach, 16, -1), selected_cap=str(Q(1, d+1)),
                eight_selected_cap=str(Q(1, (d+1)**m)),
                mean=decimal(1/(1-mu)+d/(2*(1-mu**2).sqrt()), 7),
                short_cap=decimal(bound, 14, 1), large_cap=decimal(root_bound, 14, 1),
                balanced_cap=decimal(chance*match/p, 14, 1),
                renewed_same_floor=decimal(worst, 14, -1),
                renewed_short_cap=decimal(chance+(1-no_wall)/worst, 14, 1),
                renewed_large_cap=decimal((match/worst*chance).sqrt(), 14, 1),
                renewed_balanced_cap=decimal(chance*match/worst, 14, 1),
                one_block_cap=decimal(top, 14, 1),
                all_blocks_cap=decimal(top**(2*m), 47, 1))


def numbers(prec, scans):
    ctx.prec = prec
    k = (arb(3)/2).sqrt()
    c = k.log()/(k-1)
    return dict(cubic=[cubic(q, scans) for q in (Q(1, 2), Q(3, 4), Q(9, 10),
                                               Q(99, 100), Q(9999, 10000))],
                age=age(Q(99, 100), [1, 10, 30, 60, 90, 120, 200, 400]),
                scale=dict(best=decimal(c), score=decimal((1+(-c).exp()-(-c*k).exp())/2)),
                isolated=isolated(), far=far())


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    scans = [sweep(j) for j in (4, 10, 40, 100, 1000)]
    results = numbers(192, scans)
    assert results == numbers(288, scans)
    print(json.dumps(dict(graphs=[graphs(n) for n in range(2, 7)],
                          ring=ring(), sweeps=scans, **results), indent=2))
