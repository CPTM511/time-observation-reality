"""Reversible replacement, origin and order. Research note 34.

Exact finite enumeration, then interval calculations. No sampled inputs.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb, factorial, prod
import json

from flint import arb, ctx


def rising(x, j):
    return prod((x+i for i in range(j)), start=Q(1))


def ancestry(r, theta):
    return prod(Q(j)/(j+theta) for j in range(1, r))


def agree(r, theta):
    return 2*rising(theta/2, r)/rising(theta, r)


def partitions(k, theta):
    # Every new item sits alone or joins the block of a specified earlier item.
    pop = {(): Q(1)}
    for i in range(k):
        out = defaultdict(Q)
        for seq, mass in pop.items():
            out[seq+(i,)] += mass*theta/(i+theta)
            for parent in seq:
                out[seq+(parent,)] += mass/(i+theta)
        pop = out
        assert sum(pop.values()) == 1
    same = sum(w for s, w in pop.items() if len(set(s)) == 1)
    equal = sum(w/Q(2**(len(set(s))-1)) for s, w in pop.items())
    assert same == ancestry(k, theta) and equal == agree(k, theta)
    return dict(k=k, count=len(pop), same=str(same), equal=str(equal))


def matchings(sites):
    if not sites:
        yield ()
        return
    a, *rest = sites
    yield from matchings(rest)
    for b in rest:
        for tail in matchings([v for v in rest if v != b]):
            yield ((a, b),)+tail


def flux(n):
    """Every directed labelled move, including its reverse choice of source."""
    theta, d = Q(2, 3), Q(3, 5)
    count = arcs = alters = 0
    total = Q(0)
    for pairs in matchings(list(range(n))):
        k = len(pairs)
        f = n-2*k
        for bits in product((0, 1), repeat=k):
            count += 1
            ones = sum(bits)
            pi = (rising(theta/2, ones)*rising(theta/2, k-ones)
                  / rising(theta, k)/n**k)
            total += pi
            # A new bond makes one forward source choice. Reverse dissolution
            # makes a conditional choice consistent with the deleted bit.
            for old in [None]+list(range(k)):
                if old is None and f < 2:
                    continue
                rem = [v for i, v in enumerate(bits) if i != old]
                a = len(rem)
                channels = [(v, 1/(a+theta)) for v in rem]
                channels.extend((v, theta/2/(a+theta)) for v in (0, 1))
                mass = [sum(w for x, w in channels if x == b) for b in (0, 1)]
                assert mass[0]+mass[1] == 1
                for y, wy in channels:
                    j = sum(rem)+y
                    post = (rising(theta/2, j)*rising(theta/2, a+1-j)
                            / rising(theta, a+1)/n**(a+1))
                    if old is None:
                        assert pi*d/n*wy == post*d*wy/mass[y]
                        arcs += 2*comb(f, 2)
                        continue
                    x = bits[old]
                    for v, wv in channels:
                        if v != x:
                            continue
                        assert pi*wy*wv/mass[x]/(2*f) == post*wv*wy/mass[y]/(2*f)
                        arcs += 2*f
                        alters += 2*f*int(x != y)
    normalizer = sum(Q(factorial(n), factorial(n-2*k)*factorial(k)*(2*n)**k)
                     for k in range(n//2+1))
    assert total == normalizer
    return dict(n=n, states=count, marked_arcs=arcs, changed_replacements=alters,
                normalization=str(total))


def coexisting(n, r, theta, d):
    """One channel. Exact chance the root is after every sampled body's birth.
    State counts are bonds, active lineages and their overlap with the cohort.
    """
    states = [(k, a, i) for k in range(r, n//2+1) for a in range(1, r+1)
              for i in range(max(0, a+r-k), min(r, a)+1)]
    matrix = []
    for ix, (k, a, i) in enumerate(states):
        line = [Q(0)]*(len(states)+1)
        # First cohort loss is failure, including a root at that birth.
        line[ix] += r*d

        def advance(dest, rate):
            if rate:
                line[ix] += rate
                line[states.index(dest)] -= rate

        advance((k+1, a, i), d*comb(n-2*k, 2)/n)
        outside = k-r-a+i
        advance((k-1, a, i), outside*d)
        for h, count in ((0, a-i), (1, i)):
            for drop, rate in ((0, 1), (1, d if h == 0 else 0)):
                u = count*rate/(k-1+theta)
                # A fresh mark resolves the last lineage only.
                line[ix] += u*theta
                line[-1] += u*theta*int(a == 1)
                advance((k-drop, a-1, i-h), u*(a-1))
                advance((k-drop, a, i-h+1), u*(r-i))
                advance((k-drop, a, i-h), u*outside)
        matrix.append(line)
    for j, row in enumerate(matrix):
        pivot = row[j]
        assert pivot > 0
        row[:] = [v/pivot for v in row]
        for i, other in enumerate(matrix):
            if i != j and other[j]:
                other[:] = [v-other[j]*w for v, w in zip(other, row)]
    results = [row[-1] for row in matrix]
    assert all(isinstance(v, Q) and 0 <= v <= ancestry(s[1], theta)
               for s, v in zip(states, results))
    weights = [Q(factorial(n), factorial(n-2*k)*factorial(k)*(2*n)**k)
               for k in range(n//2+1)]
    joint = sum(weights[k]*results[states.index((k, r, r))]
                for k in range(r, n//2+1))/sum(weights)
    return dict(n=n, r=r, theta=str(theta), d=str(d), joint=str(joint),
                certificate=[list(s)+[str(v)] for s, v in zip(states, results)])


def interventions(m):
    # For every possible input word, change each bit in turn.
    # Count identical decoys without refitting any of the other branches.
    hits = decoy = both = 0
    for x, y in product(range(1 << m), repeat=2):
        same = x == y
        hits += same
        for j in range(m):
            changed = x ^ (1 << j)
            decoy += int(changed == y)
            both += int(same and changed == y)
    assert hits == 1 << m and decoy == m*hits and not both
    return dict(correct_pairs=hits, correct_after_one_change=decoy,
                tested_changes=m*4**m, correct_before_and_after=both)



def to_ball(v):
    return arb(v.numerator)/v.denominator if isinstance(v, Q) else arb(v)


def report(x, side=0, digits=15):
    """Require the whole enclosure to give the same requested decimal."""
    y = x*10**digits
    if isinstance(x, arb):
        k = (y.ceil() if side > 0 else y.floor() if side < 0 else (y+arb(1)/2).floor())
        k = k.unique_fmpz()
        assert k is not None, x
    else:
        k = -(-y//1) if side > 0 else y//1 if side < 0 else (y+Q(1, 2))//1
    a, b = divmod(abs(int(k)), 10**digits)
    return ('-' if k < 0 else '')+str(a)+'.'+str(b).zfill(digits)


def coefficients(r, m, theta):
    """Laplace transform of the maximum via expansion of its CDF."""
    rates = [j*(theta+j-1) for j in range(1, r+1)]
    coeff = {Q(0): Q(1)}
    for v in rates:
        coeff[v] = -prod(w/(w-v) for w in rates if w != v)
    assert sum(coeff.values()) == 0
    poly = {Q(0): Q(1)}
    for _ in range(m):
        after = defaultdict(Q)
        for u, p in poly.items():
            for v, q in coeff.items():
                after[u+v] += p*q
        poly = after
    return {u: to_ball(w) for u, w in poly.items()}


def during(r, m, theta, b, poly):
    kappa = (3-arb(5).sqrt())/4
    z = r*kappa*to_ball(b)
    laplace = arb(1) if not b else sum(w*z/(z+to_ball(u)) for u, w in poly.items())
    return laplace*to_ball(ancestry(r, theta)**m)


def scaled_limit(r, m, theta, b):
    kappa = (3-arb(5).sqrt())/4
    value = during(r, m, theta, b, coefficients(r, m, theta))
    return dict(b=str(b), during_lives=report(value, digits=36),
                formations_per_time=report(kappa*to_ball(b)))


def bounds(n, r, m, theta):
    """Unconditional on age, content, agreement or survival. Round outward."""
    low, high = n//8, (n+3)//4
    left, right = n//6, (2*n+8)//9
    ratio = lambda k: Q((n-2*k)*(n-2*k-1), 2*n*(k+1))
    assert ratio(left-1) >= Q(5, 4) and ratio(right) <= Q(3, 4)
    assert min(left-low, high-right) >= 1600 and low > r
    # Both geometric tails together <= 9*(4/5)^1600.
    w, turns, t = 128, 40, 2500*n
    bad = Q(1, 10**30)
    assert 9*Q(4, 5)**1600*(1+n*t) < bad
    assert 0 < theta < 1
    shared = ancestry(r, theta)**m
    d = Q(1, 10**6*n)
    # In the ordinary case the backwards merging rates are bounded on [0,w].
    fast = (to_ball(bad+factorial(r)*Q(2*w, low-1)**(r-1))
            + arb(-r*w).exp())
    # Slow formation and dissolution, unchanged one-time distribution.
    miss = dict(population=bad, life=r*d*t,
                late=arb(m*r)*(-to_ball(theta*2*t/n)).exp(),
                recent=m*theta*(1+d)*w/(low-1),
                simultaneous=r*comb(m, 2)*(1+d)*t*(theta/(low-1))**2,
                few_changes=r*arb(-w).exp()*sum(arb(w)**j/factorial(j) for j in range(turns)),
                reuse=Q(2*r*r, 2**turns)+Q(4*r*m*(r+1), n-2*high))
    lower = to_ball(shared)-sum(to_ball(v) if isinstance(v, Q) else v for v in miss.values())
    assert lower > arb('0.96') and fast < arb('0.00000000003')
    return dict(n=n, low=low, high=high, w=w, turns=turns, t=t, d=str(d),
                ordinary_cap=report(fast, 1), slow_floor=report(lower, -1),
                either_direction_failure_caps={k: report(v, 1, 18) for k, v in miss.items()},
                both_directions_floor=report(lower**2, -1),
                rate_floor=report(d*low*(1-bad), -1), rate_cap=report(d*(high+n*bad), 1))


def donor(k, theta):
    mu = theta/(k-1+theta)
    difference = (theta/(1+theta)-mu)/2
    distance = to_ball(difference)*(to_ball((2-mu)/mu)).log()
    flip = theta*(k+theta)/(2*(1+theta)*(k-1+theta))
    return dict(k=k, single_witness_nats=report(distance), change=report(flip))


def handoff(r, m, theta, check):
    # For fixed b use the increasing lifetime factor and decreasing optimal
    # turnover factor on each interval, including both endpoints by continuity.
    b = Q(1, 10**6)
    jmax = 2048
    poly = coefficients(r, m, theta)
    left = arb(1)
    best = (arb(0), 0)
    upper = arb(0)
    for j in range(1, jmax+1):
        s = Q(j, jmax)**3
        x = to_ball(s)
        lifetime = during(r, m, theta, b/s, poly)
        keep = arb(0) if j == jmax else ((2*x*x.log()/(1-x)).exp()*(1-x)**2)**r
        candidate = (lifetime*keep).lower()
        bound = (lifetime*left).upper()
        if candidate > best[0]:
            best = candidate, j
        if bound > upper:
            upper = bound
        left = keep
    assert 0 < best[0] < upper and upper-best[0] < arb("0.003")
    x = to_ball(Q(best[1], jmax)**3)
    wstar = -2*x.log()/(1-x)
    s = Q(1, 100000)
    H, n = check["high"], check["n"]
    # Use the previous outward lower certificate and budget for two extra failures.
    assert 9*Q(4,5)**1600*(1+n*check["t"]/s) < Q(1,10**30)
    held = Q(check["slow_floor"])-r*check["w"]*s-Q(4*r*r, n-2*H)
    assert held > Q(96, 100)
    return dict(grid=jmax, best_index=best[1], feasible=report(best[0], -1),
                global_cap=report(upper, 1), redraw=report(x), window=report(wstar),
                strict_s=str(s), strict_d=str(s*Q(check["d"])),
                strict_floor=report(held, -1), strict_both_floor=report(held*held, -1))



def figures(prec):
    ctx.prec = prec
    r, m, theta = 3, 8, Q(1, 512)
    n = 10**9+1
    ratio = ancestry(r, theta)/agree(r, theta)
    case = bounds(n, r, m, theta)
    table = []
    for h in (theta, Q(1, 32), Q(1, 4), Q(1), Q(4)):
        table.append(dict(theta=str(h), same=report(ancestry(r, h)**m),
                          agree=report(agree(r, h)**m),
                          single_mean_age=report(sum(1/(i*(i-1+h)) for i in range(1, r+1)))))
    return dict(r=r, m=m, theta=str(theta), examples=table,
                same_given_agreement=report(ratio**m),
                order=report(Q(1, factorial(m))),
                replacement=case, handoff=handoff(r, m, theta, case),
                limit=[scaled_limit(r, m, theta, b) for b in
                       (Q(0), Q(1, 10**6), Q(1, 10**4), Q(1, 100), Q(1, 10), Q(1), Q(10))],
                reversal=[donor(k, theta) for k in (2, 3, 100, 10**8)],
                extra_seed_cap=report(ancestry(r, theta+Q(n, 10**6))**m, 1, 55))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    results = figures(192)
    assert results == figures(288)
    print(json.dumps(dict(**results, graphs=[flux(n) for n in (3, 5, 7)],
                          decoy=interventions(results["m"]),
                          finite=[coexisting(11, 3, Q(2, 3), d)
                                  for d in (Q(1), Q(1, 10), Q(1, 1000))],
                          origins=[partitions(k, Q(2, 3)) for k in range(1, 8)]), indent=2))
