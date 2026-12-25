"""Exact two-reader checks for research note 9. Standard library, no data files."""
from collections import Counter, deque
from fractions import Fraction as F
from itertools import product
import json
from math import comb, log2, sqrt


# Conjugate the sixteen Hermitian Pauli products directly, using unnormalized
# Hadamards. Every complex component in this small calculation is integral.
I = ((1, 0), (0, 1))
X = ((0, 1), (1, 0))
Y = ((0, -1j), (1j, 0))
Z = ((1, 0), (0, -1))
H = ((1, 1), (1, -1))
S = ((1, 0), (0, 1j))
CX = ((1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 0, 1), (0, 0, 1, 0))


def tensor(a, b):
    return tuple(tuple(x*y for x in r for y in s) for r in a for s in b)


def multiply(a, b):
    return tuple(tuple(sum(x*y for x, y in zip(r, c)) for c in zip(*b)) for r in a)


def scale(a, t):
    return tuple(tuple(t*x for x in r) for r in a)


# Signed integers +/-1,...,+/-15 denote nonidentity Pauli products.
PAULI = [tensor(a, b) for a, b in product((I, X, Y, Z), repeat=2)]


def action(gate):
    adj = tuple(tuple(x.conjugate() for x in c) for c in zip(*gate))
    norm = multiply(gate, adj)[0][0]
    assert norm in (1, 2) and multiply(gate, adj) == scale(PAULI[0], norm)
    lookup = {scale(p, sign*norm): sign*j for j, p in enumerate(PAULI) for sign in (-1, 1)}
    return (0,)+tuple(lookup[multiply(multiply(gate, p), adj)] for p in PAULI[1:])


def compose(g, t):
    return tuple(g[x] if x >= 0 else -g[-x] for x in t)


def group():
    generators = [action(tensor(a, b)) for a, b in ((H, I), (I, H), (S, I), (I, S))]
    generators.append(action(CX))
    first = tuple(range(16))
    waiting = deque([first])
    found = {first}
    while waiting:
        t = waiting.popleft()
        for g in generators:
            u = compose(g, t)
            if u not in found:
                found.add(u)
                waiting.append(u)
    assert len(found) == 11520
    # Direct summation of the first and second moments on the traceless basis.
    for i in range(1, 16):
        assert Counter(t[i] for t in found) == {
            sign*j: 384 for j in range(1, 16) for sign in (-1, 1)}
        for j in range(1, i):
            moment = Counter()
            for t in found:
                moment[abs(t[i]), abs(t[j])] += 1 if t[i]*t[j] > 0 else -1
            assert not any(moment.values())
    return sorted(found)


def state(t):
    # |00><00| has three nontrivial Pauli coefficients, ZI, IZ and ZZ.
    return tuple(sorted((t[12], t[3], t[15])))


def mean(s, observable):
    return int(observable in s)-int(-observable in s)


def local(s, left):
    return tuple(mean(s, j) for j in ((4, 8, 12) if left else (1, 2, 3)))


def norm2(v):
    return sum(x*x for x in v)


def edge_test():
    """One unconstrained cell, all 256 choices for the remaining cells."""
    best, how_many, witness = F(0), 0, None
    for bits in product((0, 1), repeat=8):
        def squared(t):
            x = bits+(t,)
            rows = [sum(x[3*i:3*i+3]) for i in range(3)]
            cols = [3-sum(x[i::3]) for i in range(3)]
            return norm2(rows), norm2(cols)

        a, b = squared(F(0))
        c, d = squared(F(1))
        crossing = (b-a)/((c-a)+(b-d))
        t = max(F(0), min(F(1), crossing))
        score = min(squared(t))
        if score > best:
            best, how_many, witness = score, 1, [str(x) for x in bits+(t,)]
        elif score == best:
            how_many += 1
    assert best == F(153, 16)
    return dict(edges=256, best_squared=str(best), fixed_cell_optima=how_many, example=witness)


def clifford_readers(ops):
    orbit = Counter(map(state, ops))
    assert len(orbit) == 60 and set(orbit.values()) == {192}
    products, entangled, seen = set(), 0, Counter()
    balance, direction = 0, [[0]*3, [0]*3]
    for t in ops:
        s = state(t)
        a, b = local(s, True), local(s, False)
        assert norm2(a) == norm2(b)
        if norm2(a) == 0:
            entangled += 1
            f = 1 if seen[s] < 96 else -1
        else:
            assert norm2(a) == 1
            products.add((a, b))
            i = next(j for j in range(3) if a[j])
            j = next(j for j in range(3) if b[j])
            # This is a deterministic sign of the setting within each state.
            f = a[i] if i == 0 or (i == j == 2 and seen[s] < 144) else b[j]
        seen[s] += 1
        balance += f
        for v, r in zip(direction, (a, b)):
            for i, x in enumerate(r):
                v[i] += f*x
    assert balance == 0 and len(products) == 36 and entangled == 24*192
    assert direction == [[2304, 0, 576], [1536, 1536, 960]]
    bounds = [F(norm2(v), len(ops)**2) for v in direction]
    assert bounds == [F(17, 400)]*2
    return dict(operations=len(ops), states=len(orbit), products=len(products),
                multiplicity=192, signed_sums=direction, squared_bias=str(bounds[0]),
                success=round((1+sqrt(bounds[0]))/2, 12), certificate=edge_test())


def route_family(ops):
    """Pair each setting U with X on the first logical system times U."""
    flip = action(tensor(X, I))
    done = set()
    scored = Counter()
    right = Counter()
    deterministic = 0
    for g in ops:
        if g in done:
            continue
        t = compose(flip, g)
        assert t in ops and g != t
        done.update((g, t))
        # The first setting has positive ZI if this bit is deterministic.
        pair = [state(g), state(t)]
        if mean(pair[0], 12) < 0:
            pair.reverse()
        for f, s in enumerate(pair):
            deterministic += abs(mean(s, 12))
            right[f, local(s, False)] += 1
            # Embedding |a,b> -> |a,1-a,b,1-b>. Read positions one and two.
            for a in (0, 1):
                p = F(1+(-1)**a*mean(s, 12), 2)
                rail = (a, 1-a)
                scored[f, rail[0], 1-rail[1]] += p
    assert done == ops
    assert Counter({v: n for (f, v), n in right.items() if f == 0}) == Counter({
        v: n for (f, v), n in right.items() if f == 1})
    assert all(a == b or not p for (f, a, b), p in scored.items())
    p = sum(v for (f, a, b), v in scored.items() if f == a)/len(ops)
    return p, deterministic


def routes(ops):
    p, n = route_family(set(map(action, PAULI)))
    q, m = route_family(set(ops))
    assert (p, n, q, m) == (1, 16, F(3, 5), 2304)
    return [dict(full_fraction=str(t), first=str((1-t)*p+t*q),
                 partner_after_inversion=str((1-t)*p+t*q), other_pair="1/2",
                 partner_agreement="1")
            for t in (F(0), F(1, 100), F(1, 4), F(1))]


def cost(e):
    """Unconditional agreement test and the entropy deficit needed on two qubits."""
    p = 1-2*e
    penalty = sum(x*log2(2*x) for x in (p, 1-p) if x)
    return dict(error=str(e), required_agreement=str(p), bits=round(penalty, 12))


def charge(n):
    """Uniform states at half filling. Ordered sites are read with opposite signs."""
    d = comb(n, n//2)
    opposite = 2*comb(n-2, n//2-1)
    q = F(opposite, d)
    assert q == F(n, 2*(n-1))
    if n <= 12:
        words = [w for w in product((0, 1), repeat=n) if sum(w) == n//2]
        assert len(words) == d
        assert sum(w[0] != w[1] for w in words) == opposite
        alternating = [w for w in words if all(x != y for x, y in zip(w, w[1:]))]
        assert len(alternating) == 2 and all(x != y for x, y in zip(*alternating))
    return dict(n=n, states=d, baseline_agreement=str(q),
                pair_upper=str((1+q)/2), deficit=round(n-log2(d), 10))


def independent_signs():
    """Check equal priors and a fair tie break in the two-bit first-moment example."""
    rows = [(a, b, a if a == b else c) for a, b, c in product((0, 1), repeat=3)]
    assert sum(f for a, b, f in rows) == 4
    return [str(F(sum(x[i] == x[2] for x in rows), 8)) for i in (0, 1)]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Keep assertions enabled.")
    group_elements = group()
    data = dict(clifford=clifford_readers(group_elements), routing=routes(group_elements),
                first_moment=independent_signs(),
                sectors=[charge(n) for n in (2, 4, 8, 12, 100, 1000)],
                input_cost=[cost(F(x, 100)) for x in (0, 1, 5, 10, 15, 20, 25)])
    print(json.dumps(data, indent=2))
