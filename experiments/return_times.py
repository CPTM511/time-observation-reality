"""Note 41. Enumerate stationary paths, route interventions and independent relays."""
from collections import Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from itertools import product
from math import prod
import json

BITS = (0, 1)
HALF = Q(1, 2)
ETA = Q(1, 100)


def words(n):
    return product(BITS, repeat=n)


def turn(s):
    return tuple(a[::-1] for a in s)


def advance(s, u, v):
    x, y = s
    return (u, *x[:-1]), (v, *y[:-1])


def exchange(s, u, noise):
    x, y = s
    return advance(s, u, x[0] ^ noise), x[-1], y[-1] ^ x[-2]


def choose(s, u, coin):
    # 0 means pass the new input. When the previous comparison was
    # inconclusive, use a newly supplied choice even if this step ties.
    x, y = s
    route = coin if x[0] == x[2] else y[0] ^ x[0]
    return advance(s, u, x[1] if route else u), route


def stationary(r, rule):
    # Generate Y from oldest to newest. At the oldest active mismatch
    # the hidden choice has a fair law even given the entire X sequence.
    law = Counter()
    for x in words(r+2):
        for draws in words(r):
            if rule == "runs":
                w = 1
                y = []
                for i in reversed(range(r)):
                    if i == r-1 or x[i+1] == x[i+3]:
                        choice = draws[i]
                    y.append(x[i+2*choice])
                y = tuple(reversed(y))
            else:
                shift = 0 if rule == "immediate" else 1
                y = tuple(a ^ b for a, b in zip(x[shift:], draws))
                w = weight(rule, sum(draws), r)
            law[x, y] += w
    norm = sum(law.values())
    return {s: Q(w, norm) for s, w in law.items()}


def weight(rule, ones, size):
    p = HALF if rule in ("cut", "runs") else ETA
    return p.numerator**ones * (p.denominator-p.numerator)**(size-ones)


def step(s, u, coin, rule):
    if rule == "runs":
        return choose(s, u, coin)[0]
    if rule == "immediate":
        return advance(s, u, u ^ coin)
    return exchange(s, u, coin)[0]


def check_paths(r, rule):
    law = stationary(r, rule)
    flux, incoming, locked = Counter(), Counter(), Counter()
    assert sum(law.values()) == 1
    for s, p in law.items():
        for u, coin in words(2):
            end = step(s, u, coin, rule)
            z = p * Q(weight(rule, coin, 1), 2*sum(weight(rule, i, 1) for i in BITS))
            flux[s, end] += z
            incoming[end] += z
            if rule == "delay":
                after, out, bit = exchange(s, u, coin)
                assert exchange(turn(after), out, bit) == (turn(s), u, coin)
                assert z == law[after]*HALF*(ETA if bit else 1-ETA)
        if rule == "delay":
            _, out, bit = exchange(s, 0, 0)
            end = exchange(s, out, bit)[0]
            locked[end] += p
            assert exchange(turn(end), end[0][0], end[1][0] ^ end[0][1])[0] == turn(s)
    assert incoming == law
    if rule == "delay":
        assert locked == law
    bad = sum(w != flux[turn(t), turn(s)] for (s, t), w in flux.items())
    assert (bad > 0) == (rule == "immediate")
    scores = []
    for lag in range(3):
        joint = Counter()
        for (x, y), p in law.items():
            joint[x[lag:lag+2], y[:2]] += p
        direct = sum(joint[a, a] for a in words(2))
        best = sum(max(joint[a, b] for a in words(2)) for b in words(2))
        scores.append([str(direct), str(best)])
    return dict(rule=rule, R=r, states=len(law), transitions=len(flux),
                failed_reverse_edges=bad, direct_and_best=scores,
                checked_inverse_inputs=4*len(locked))


def causes():
    # Redraw both inputs at fixed prior material and prospective coins.
    passes = Counter()
    for s, p in stationary(4, "runs").items():
        for a, b in words(2):
            identity = True
            for u, v in words(2):
                middle, first = choose(s, u, a)
                end, second = choose(middle, v, b)
                same = end[1][:2] == (v, u)
                identity &= same
                passes["correct"] += p*same/16
                passes["both_direct"] += p*(first == second == 0)/16
            passes["all_interventions"] += p*identity/4
    return {k: str(v) for k, v in passes.items()}


def independent():
    # Noisy input selection is unnecessary. Allow every deterministic
    # four-label decoder of a local bit, including a silence symbol.
    actions = tuple(product(range(5), repeat=2))
    best = 0
    for left, right in product(actions, repeat=2):
        hits = sum(left[a] == right[b] == 2*(a ^ b)+a for a, b in words(2))
        best = max(best, hits)
    return dict(policies=len(actions)**2, best=str(Q(best, 4)))


def overlap():
    out = []
    for k in range(1, 6):
        for h in range(1, 7):
            pairs = Counter((a[:k], a[h:]) for a in words(k+h))
            same = sum(n for (x, y), n in pairs.items() if x == y)
            out.append([k, h, len(pairs), str(Q(same, 2**(k+h)))])
    return out


def triple(bit, mask):
    return tuple(bit ^ (i == mask) for i in range(1, 4))


def repair():
    masks = range(4)
    weights = (3, 1, 1, 1)
    decode = {triple(x, m): (x, m) for x in BITS for m in masks}
    assert set(decode) == set(words(3))
    for old, (bit, m) in decode.items():
        assert bit == int(sum(old) >= 2)
        for new in masks:
            end = triple(bit, new)
            assert triple(decode[end][0], m) == old
    repaired = sum(prod(weights[i] for i in seq)
                   for seq in product(masks, repeat=3) if seq[0] == seq[2] == 0 and seq[1])
    return dict(inputs=len(decode)*len(weights), repair=str(Q(repaired, sum(weights)**3)))


def relay(f):
    # Direct reversed conditional law compared to separate reversed channels.
    def prob(j, p):
        return p if j else 1-p

    def dec(q):
        return D(q.numerator)/D(q.denominator)

    mass, sink = {}, Counter()
    for a, b, c, d in words(4):
        w = HALF*prob(a ^ b, ETA)*prob(a ^ c, f)*prob(b ^ d, f)
        mass[a, b, c, d] = w
        sink[c, d] += w
    kl = D(0)
    for (a, b, c, d), p in mass.items():
        if p:
            null = sink[c, d]*prob(a ^ c, f)*prob(b ^ d, f)
            kl += dec(p)*dec(p/null).ln()/D(2).ln()
    return [str(f), str(sink[0, 1]+sink[1, 0]), format(kl, ".12f")]


def terminal(l):
    # Explicit optimal discrimination for noiseless terminals. m frames
    # are specified by m+1 successive symbols. Locked histories cycle.
    out = []
    for m in range(l-2, l+4):
        cycles = Counter(tuple(w[j % l] for j in range(m+1)) for w in words(l))
        tv = sum(abs(Q(cycles[w], 2**l)-Q(1, 2**(m+1))) for w in words(m+1))/2
        out.append([l, m, str(tv)])
    return out


def spatial_rank(r, eta):
    # Joint probability table of aligned substrings, without a common
    # normalization. Integer row operations over the rationals.
    from math import gcd

    matrix = []
    for x in words(r):
        row = []
        for y in words(r):
            errors = sum(a ^ b for a, b in zip(x, y))
            row.append(eta.numerator**errors * (eta.denominator-eta.numerator)**(r-errors))
        matrix.append(row)
    rank = 0
    for j in range(2**r):
        pivot = next((i for i in range(rank, len(matrix)) if matrix[i][j]), None)
        if pivot is None:
            continue
        matrix[pivot], matrix[rank] = matrix[rank], matrix[pivot]
        a = matrix[rank]
        for i in range(rank+1, len(matrix)):
            b = matrix[i]
            if b[j]:
                reduced = [a[j]*v-b[j]*u for u, v in zip(a, b)]
                g = gcd(*reduced) or 1
                matrix[i] = [t//g for t in reduced]
        rank += 1
    return rank


def calculate(precision):
    with localcontext() as ctx:
        ctx.prec = precision
        rows = [check_paths(r, case) for r in (4, 6)
                for case in ("runs", "delay", "cut", "immediate")]
        return dict(independent=independent(), paths=rows, routes=causes(), overlap=overlap(), repair=repair(),
                    relay=[relay(f) for f in (Q(0), Q(1, 1000), ETA, Q(1, 10), HALF)],
                    terminal=[row for l in (6, 8) for row in terminal(l)],
                    separator=[[r, str(p), spatial_rank(r, p)] for r in (2, 4, 6)
                               for p in (Q(0), ETA, Q(49, 100), HALF)],
                    density=[[n, str(Q(1, 2*n*(n+1))), 2*n+3] for n in (1, 2, 10, 100, 1000)])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    data = calculate(48)
    with localcontext() as ctx:
        ctx.prec = 88
        assert data["relay"] == [relay(Q(f)) for f, _, _ in data["relay"]]
    print(json.dumps(data, indent=2))
