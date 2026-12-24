"""Finite counting and intervention checks for note 6. Standard library only."""
from collections import Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import permutations, product
from math import comb, factorial, log2

import json

W = 9   # Multiplicative weight per successful comparison
P = 1009


def connected(moves):
    seen, pending = {0}, [0]
    while pending:
        v = pending.pop()
        for perm in moves:
            u = perm[v]
            if u not in seen:
                pending.append(u)
                seen.add(u)
    return len(seen) == len(moves[0])


def small_graphs(n):
    """Ordered triples. Compare moves at each site, allowing loops and repetitions."""
    perm = list(permutations(range(n)))
    idx = range(len(perm))
    close = [[sum(i[j[v]] == j[i[v]] for v in range(n)) for j in perm] for i in perm]
    scores = [0]*(3*n+1)
    good = 0
    for i, j, k in product(idx, repeat=3):
        score = close[i][j]+close[i][k]+close[j][k]
        scores[score] += 1
        if score == 3*n:
            good += connected((perm[i], perm[j], perm[k]))
    assert sum(scores) == factorial(n)**3
    assert good == factorial(n-1)*sum(b*c*c for b in range(1, n+1)
                                     for c in range(1, n//b+1) if n % (b*c) == 0)
    tilted = F(good*W**(3*n), sum(count*W**k for k, count in enumerate(scores)))
    assert tilted <= F(good, scores[-1])
    return {"n": n, "by_closed_square_count": scores, "connected_commuting": good,
            "connected_commuting_probability_at_w9": str(tilted)}


def lattice_ball(r):
    return sum(2**j*comb(3, j)*comb(r, j) for j in range(4))


def image_ball(p, moves, r):
    cover = {0}
    for _ in range(r):
        cover |= {(x+sign*v) % p for x in cover for sign in (-1, 1) for v in moves}
    return len(cover)


def ball_check(p, r):
    # One representative per nonzero triple up to common rescaling.
    count = Counter()
    for first in range(3):
        for tail in product(range(p), repeat=2-first):
            moves = (0,)*first + (1,) + tail
            count[image_ball(p, moves, r)] += 1
    assert sum(count.values()) == p*p+p+1
    full = count[lattice_ball(r)]
    lower = 1-F((lattice_ball(2*r)-1)*(p*p-1), p**3-1)
    assert F(full, p*p+p+1) >= lower
    return {"p": p, "radius": r, "full": full, "total": p*p+p+1,
            "union_lower_bound": str(max(F(0), lower))}


def prime_graph(p):
    assert p >= 3 and all(p % i for i in range(2, int(p**0.5)+1))
    flat_count = factorial(p-1)*(p*p+p+1)
    # Count only two-orbit triples for which the first move cycles each orbit.
    rivals = factorial(p)*sum(i*(p-i) for i in range(1, (p+1)//2))
    assert rivals*12 == factorial(p)*p*(p*p-1)
    cost = 3*log2(factorial(p))-log2(flat_count)
    bound = flat_count/(flat_count+rivals)
    threshold = (cost-log2(p)-1)/(3*p)
    return {"p": p, "bits_for_connected_commuting": round(cost, 8),
            "any_weight_upper_bound": str(F(flat_count, flat_count+rivals)),
            "any_weight_bound_decimal": format(bound, ".8g"),
            "log2_upper_bound_at_w9": round(min(0, 3*p*log2(W)-cost), 8),
            "connected_prior_half_mass_error_ceiling": round(1/(1+2**threshold), 10),
            "radius_two_injective_lower": str(max(F(0), 1-F((lattice_ball(4)-1)*(p*p-1), p**3-1)))}


def gate_audit():
    """One shared source, three links, two ends and every control table."""
    table = list(product(range(2), repeat=2))
    laws = ("both", "right", "mixture", "maximum", "per_link")
    weights = {k: [] for k in laws}
    stats = []
    designs = {g: [] for g in product(table, repeat=3)}
    for bits, gates, a in product(product(range(2), repeat=3), product(table, repeat=3), range(2)):
        def step(b, value):
            return tuple(x ^ f[value] for x, f in zip(b, gates))

        end = step(bits, a)
        assert step(end, a) == bits
        left, right = ([x == a for x in b] for b in (bits, end))
        l, r = sum(left), sum(right)
        weights["both"].append(W**(l+r))
        weights["right"].append(W**r)
        weights["mixture"].append(W**l+W**r)
        weights["maximum"].append(W**max(l, r))
        weights["per_link"].append(W**sum(x or y for x, y in zip(left, right)))

        def challenge(b):
            return F(sum(x == z for z in range(2) for x in step(b, z)), 6)

        stats.append((F(l, 3), F(r, 3), challenge(bits), challenge(end)))
        designs[gates].append((W**r, bits, end, *stats[-1][2:]))
    # Condition on each fixed design with the right end marked. Count the
    # target marginals and both fresh challenges without an entropy formula.
    for gates, outcomes in designs.items():
        total = sum(row[0] for row in outcomes)
        sensitive = sum(f[0] != f[1] for f in gates)
        for j, f in enumerate(gates):
            left, right = [F(sum(row[0]*row[t][j] for row in outcomes), total) for t in (1, 2)]
            assert right == F(1, 2)
            assert left == (F(1, 2) if f[0] == f[1] else F(9 if f[0] else 1, 10))
        rates = [sum(row[0]*row[t] for row in outcomes)/total for t in (3, 4)]
        assert rates == [F(1, 2)+F(2*sensitive, 15), F(1, 2)]
    result = {}
    for name, v in weights.items():
        row = [sum(x*w for x, w in zip(col, v))/sum(v) for col in zip(*stats)]
        result[name] = list(map(str, row))
    assert result["both"] == ["9/10", "9/10", "7/10", "7/10"]
    assert result["right"] == ["1/2", "9/10", "7/10", "1/2"]
    assert result["per_link"][:2] == ["9/14"]*2
    for k in ("both", "mixture", "maximum", "per_link"):
        row = result[k]
        assert row[0] == row[1] and row[2] == row[3]
    mix, high = weights["mixture"], weights["maximum"]
    tv = sum(abs(F(u, sum(mix))-F(v, sum(high))) for u, v in zip(mix, high))/2
    assert tv == overlap(3)[1]
    return {"histories": len(stats), "designs": len(designs), "columns": ["left", "right", "left_to_right_fresh",
            "right_to_left_fresh"], "rates": result, "max_vs_mixture_tv": str(tv)}


def overlap(edges):
    """Exact independent count by differences in the number of matching records."""
    # With the right end rewarded, one link contributes -1, 0, +1 to R_right-R_left.
    x = [1]
    for _ in range(edges):
        y = [0]*(len(x)+2)
        for i, v in enumerate(x):
            y[i] += v
            y[i+1] += (1+W)*v
            y[i+2] += W*v
        x = y
    total = (2*(1+W))**edges
    assert sum(x) == total
    shared = F(sum(min(a, b) for a, b in zip(x, reversed(x))), total)
    max_norm = sum(max(a, b) for a, b in zip(x, reversed(x)))
    tv = sum(abs(F(max(a, b), max_norm)-F(a+b, 2*total))
             for a, b in zip(x, reversed(x)))/2
    assert tv <= shared/2 <= F(4, 5)**edges/2
    return shared, tv


def main():
    with localcontext() as ctx:
        ctx.prec = 40
        err = 1/(1+W)
        deficit = 1+err*log2(err)+(1-err)*log2(1-err)
        row = {"weight": W, "small": [small_graphs(n) for n in (2, 3, 4, 5)],
               "prime": [prime_graph(p) for p in (5, 17, 101, P, 10007)],
               "ball": [ball_check(101, r) for r in (1, 2, 3)],
               "gates": gate_audit(),
               "three_links_per_cell": {"n": P, "record_cost_one_end": round(3*P*deficit, 8),
                   "expected_register_entropy_rise_per_link_marked": round(deficit/2, 10),
                   "maximum_mixture_tv_upper": format((D(4)/5)**(3*P)/2, ".10E")},
               "comparison": []}
        for e in (1, 3, 6, 12, 24, 48, 96):
            shared, tv = overlap(e)
            row["comparison"].append({"links": e, "overlap": format(float(shared), ".10g"),
                "tv": format(float(tv), ".10g"), "upper": format(float(F(4, 5)**e/2), ".10g")})
    print(json.dumps(row, indent=2))


if __name__ == "__main__":
    main()
