"""Research note 5. Finite history measures and independent checks, no observations."""
from collections import defaultdict
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import product
from math import comb, prod
import json

N, L, K = 1024, 32, 12
C = D("0.99")
BITS = (-1, 1)


def ratio(c, k, repeated=False):
    if repeated:
        z = (1-c**3)/(1+c**3)
        return 2/(1+z**k)
    return (1+c**3)**k


def ring(n, length, R):
    """A fixed window, and the mass of exact balance, on a labelled even ring."""
    m = n//2
    assert n == 2*m and 1 <= length <= m and R >= 1
    a, tau = R/(1+R), (R-1)/(1+R)
    free = a**(length-1)*(1+tau**(n-length+1))/(1+tau**n)
    total = (1+R)**n*(1+tau**n)
    # Count a labelled ring by marking the start of one positive run.
    balanced = hits = 0
    for r in range(1, m+1):
        count, remainder = divmod(n * comb(m-1, r-1)**2, r)
        assert not remainder
        mass = count * R**(n-2*r)
        balanced += mass
        hits += mass * comb(m-length+1, r) / comb(m, r)
    return free, balanced/total, hits/balanced, n*R**(n-2)/balanced


def ancestry(s, t, length):
    # Error keys carry the depth, so a path can revisit a site without reusing noise.
    steps = []
    for ell in range(length, 0, -1):
        steps.append((t, ell))
        t = (t-s[t]) % len(s)
    return t, steps


def edge_sum(c, k, repeat, equal, link=True):
    """Direct sum over the unobserved bits at one edge with fair base weights."""
    records = list(product(BITS, repeat=k))
    tags = [x for x in records if not repeat or len(set(x)) == 1]
    weight = 0
    for x, y, left, right in product(tags, tags, records, records):
        weight += prod((1+c*u*a)*(1+c*v*b)*(1+c*u*v if link else 1)
                       for a, b, u, v in zip(x, x if equal else y, left, right))
    return weight / (len(tags)*len(records))**2


def tape_check(c):
    """Sum every source and error relevant to a depth-two snapshot at site 0.

    A surrogate copies the real present, then uses fresh other sources. Include
    a backtracking case where the old slot can correlate with the present.
    """
    for path in ((1,)*6, (1, 1, 1, 1, 1, -1), (-1,)*6):
        local, audit = [], []
        for fake in (False, True):
            hist = defaultdict(F)
            match = 0
            for y, prev, anchor, f1, f2, e1, e2, e3 in product(BITS, repeat=8):
                prob = prod(1+c*e for e in (e1, e2, e3))/256
                first, second = (f1, f2) if fake else (prev, anchor)
                s = path[0]
                source = {0: y, (-s) % 6: first, (-2*s) % 6: second}
                errors = {(0, 1): e1, (0, 2): e2, ((-s) % 6, 1): e3}
                tape = []
                for ell in (1, 2):
                    i, keys = ancestry(path, 0, ell)
                    tape.append(source[i]*prod(errors[k] for k in keys))
                hist[y, *tape] += prob
                match += prob*(tape[-1] == anchor)
            local.append(hist)
            audit.append(match)
        assert local[0] == local[1] and sum(local[0].values()) == 1
        coherent = path[-path[0]] == path[0]
        assert audit == [(1+c*c*coherent)/2, F(1, 2)]


def routing_check():
    """All 64 parent choices on a three-site, two-depth array, at c=2/3.

    This normalization identity needs no distinct remote anchor. Clear all
    denominators to sum the 64 assignments of memory bits per routing exactly.
    """
    n, y = 3, (1, -1, 1)
    fields = list(product(BITS, repeat=2*n))
    for routes in fields:
        total = 0
        for memories in fields:
            bits = y+memories
            total += prod(3 + 2*memories[i]*bits[(i//n)*n + (i-route) % n]
                          for i, route in enumerate(routes))
        assert total == 6**(2*n)
    return len(fields)


def exhaustive():
    c = F(2, 3)
    for repeat in (False, True):
        same, diff = (edge_sum(c, 2, repeat, match) for match in (True, False))
        assert same == (1+c**3)**2 and same/diff == ratio(c, 2, repeat)
        assert all(edge_sum(c, 2, repeat, flag, False) == 1 for flag in (True, False))
        # Optional link with prior probability 1/5. Absence contributes unit weight.
        p_equal, p_different = (x/(4+x) for x in (same, diff))
        assert p_equal/(1-p_equal) / (p_different/(1-p_different)) == ratio(c, 2, repeat)
    # Explicitly sum over all labelled sign fields. Use the ancestry walk as
    # the event, without counting runs or using a transfer matrix.
    checked = 0
    for n in (8, 10):
        length = 3
        for R in (ratio(c, 2), ratio(c, 2, True), F(1)):
            total = hits = bal = bal_hits = 0
            for s in product(BITS, repeat=n):
                mass = R**sum(v == s[i-1] for i, v in enumerate(s))
                source, _ = ancestry(s, 0, length)
                hit = source == (-s[0]*length) % n
                assert source != s[0]*length % n
                total += mass
                hits += mass*hit
                if not sum(s):
                    bal += mass
                    bal_hits += mass*hit
                if hit:
                    keys = [ancestry(s, 0, ell) for ell in range(1, length+1)]
                    assert len({i for i, _ in keys}) == length
                    assert len({key for _, path in keys for key in path}) == length*(length+1)//2
                checked += 1
            assert (hits/total, bal/total, bal_hits/bal) == ring(n, length, R)[:3]
    tape_check(c)
    # A second check on reflected histories. Reduce squared interior
    # weights at fixed signs. Fixed edges have identical endpoint records and tags.
    cp = 2*c/(1+c*c)
    assert all((1+c*b)**2 == (1+c*c)*(1+cp*b) for b in BITS)
    m, length = 6, 2
    R = ratio(cp, 2)
    total = safe = 0
    for half in product(BITS, repeat=m):
        s = half + tuple(-x for x in reversed(half))
        mass = R**sum(u == v for u, v in zip(half, half[1:]))
        total += m*mass
        for t in range(length, m-length):
            safe += mass*(ancestry(s, t, length)[0] == t-s[t]*length)
    assert safe/total == F(m-2*length, m)*(R/(1+R))**(length-1)
    return checked


def benchmark():
    with localcontext() as ctx:
        ctx.prec = 60

        def number(x):
            return format(x, ".13g")

        def results(R):
            free, probability, balanced, two_walls = ring(N, L, R)
            return {"ratio": number(R), "run_free": number(free),
                    "two_walls_given_balance": number(two_walls),
                    "mass_balanced": number(probability), "run_balanced": number(balanced),
                    "oldest_accuracy_balanced": number((1+C**L*balanced)/2)}

        cp = 2*C/(1+C*C)
        a = ratio(cp, K)/(1+ratio(cp, K))
        exact = prod((1+C**i)/2 for i in range(1, L+1))
        return {
            "parameters": {"sites": N, "depth": L, "bits": K, "strength": str(C)},
            "independent": results(ratio(C, K)),
            "repeated": results(ratio(C, K, True)),
            "conditional_normalization": results(D(1)),
            "mirror": {"effective_strength": number(cp),
                       "safe_and_coherent": number((1-D(4*L)/N)*a**(L-1)),
                       "safe_coherent_oldest_accuracy": number((1+cp**L)/2)},
            "coherent": {"oldest_accuracy": number((1+C**L)/2),
                         "best_exact_past": number(exact),
                         "all_match_likelihood_ratio": number(exact*2**L)},
            "optional_link": {"prior": "0.2",
                              "equal": number(ratio(C, K)/(4+ratio(C, K))), "opposite": "0.2"},
            "strength_scan": {str(c): [number(ring(N, L, ratio(c, K))[2]), number((1+c**L)/2)]
                              for c in map(D, ("0.5", "0.8", "0.9", "0.95", "0.99", "0.999"))},
            "ring_fields_checked_with_multiplicity": exhaustive(),
            "routes_checked": routing_check(),
            "free_routing": {"either_side_accuracy": number((1+(C/2)**L)/2),
                             "common_design_probability": number(D(2)**(-N*L))},
            "figure": {
                "run_balanced_by_bits_1_to_16": [number(ring(N, L, ratio(C, k))[2]) for k in range(1, 17)],
                "repeat_balanced_by_bits_1_to_16": [number(ring(N, L, ratio(C, k, True))[2]) for k in range(1, 17)],
                "coherent_by_depth_1_to_64": [
                    [number((1+C**i)/2), number(prod((1+C**j)/2 for j in range(1, i+1)))]
                    for i in range(1, 65)]}}


if __name__ == "__main__":
    print(json.dumps(benchmark(), indent=2))
