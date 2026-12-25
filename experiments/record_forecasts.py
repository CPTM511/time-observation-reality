"""Finite time-neutral histories for note 8. No data files or random draws."""
from collections import Counter
from fractions import Fraction as F
from itertools import permutations, product
import json
from math import comb, factorial, fsum, log2

LAWS = ("stop", "uniform", "continue")


def weights(k):
    """Integer densities times k! for k pairs with z equal zeros and h equal ones."""
    fact = factorial(k)
    coeff = []
    for z in range(k):
        total = 0
        for j in range(z+1):
            total += factorial(z)//factorial(z-j) * factorial(k-j-1) * 2**(j+1)
        coeff.append(total)
    return {(z, h): (2*(k-z-h)*factorial(k-1), fact,
                     h*coeff[z] if z < k else fact*2**k)
            for z in range(k+1) for h in range(k-z+1)}


def kind(w):
    k = len(w)//2
    pairs = list(zip(w[:k], w[k:]))
    return pairs.count((0, 0)), pairs.count((1, 1))


def generate(k):
    """Independent sampler integrated exactly over every order and every random bit."""
    n = 2*k
    hist = [Counter() for _ in LAWS]
    for order in permutations(range(k)):
        for raw in product((0, 1), repeat=n):
            stop = list(raw)
            stop[order[0]+k] = 1-stop[order[0]]
            keep = list(raw)
            for j in order:
                keep[k+j] = keep[j]
                if keep[j]:
                    break
            for tally, seq in zip(hist, (tuple(stop), raw, tuple(keep))):
                tally[seq] += 1
    return hist


def forecast(k, eta):
    p = 1-eta
    one = F(1, 2)
    reach = sum(p**j for j in range(k))/k
    return ([one+(eta-one)/k, one, one+(p-one)*reach],
            [eta*one**(k-1), one**k, p**k])


def audit(k):
    """Enumerate words and check the first block. Symmetry covers other selections."""
    table = weights(k)
    den = factorial(k)*4**k
    gen = generate(k) if k <= 4 else None
    marg = [Counter() for _ in LAWS]
    seen = [0]*3
    atom = [0]*3
    run = [0]*3
    renew = [0]*3
    eta = F(1, 10)
    noisy = [[F(0) for _ in LAWS] for _ in range(3)]
    for w in product((0, 1), repeat=2*k):
        row = table[kind(w)]
        assert table[kind(w[1:]+w[:1])] == row == table[kind(w[::-1])]
        if gen:
            assert row == tuple(g[w] for g in gen)
        # Pair exchange invariance gives all transversal marginals from the first half.
        a, b = w[:k], w[k:]
        hits = any(not any((w+w)[i:i+k]) for i in range(2*k))
        likelihood = eta**sum(a)*(1-eta)**(k-sum(a))
        for i, q in enumerate(row):
            marg[i][a] += q
            seen[i] += q*hits
            if not any(a):
                atom[i] += q
                renew[i] += q*(b[-1] == 0)
                run[i] += q*(not any(b))
            for t, event in enumerate((True, not b[-1], not any(b))):
                if event:
                    noisy[t][i] += likelihood*q
    for m in marg:
        assert len(m) == 2**k and set(m.values()) == {den//2**k}
    assert atom == noisy[0] == [den//2**k]*3
    for r, f in zip((renew, run, noisy[1], noisy[2]), forecast(k, F(0))+forecast(k, eta)):
        assert [F(x, y) for x, y in zip(r, atom)] == f
    ever = [F(s, den) for s in seen]
    assert ever == [F(k+1, 2**k), F(k, 2**k)+F(1, 4**k), F(1, 2**k)]
    return dict(k=k, word_count=4**k, orders_enumerated=factorial(k) if gen else 0,
                mass_denominator=den, display_mass=atom, next_ok_mass=renew,
                all_next_ok_mass=run, ever_mass=seen,
                noisy_next=[str(x) for x in forecast(k, eta)[0]],
                noisy_all=[str(x) for x in forecast(k, eta)[1]])


def distance(k):
    """Sum over all pair types. The total variation numerator is integral."""
    table = weights(k)
    den = 4**k*factorial(k)
    counts = [0]*3
    dev = [0]*3
    info = [[] for _ in LAWS]
    for (z, h), w in table.items():
        size = comb(k, z)*comb(k-z, h)*2**(k-z-h)
        for i, a in enumerate(w):
            counts[i] += size*a
            dev[i] += size*max(0, a-w[1])
            if a:
                info[i].append((size*a/den)*log2(a/w[1]))
    assert counts == [den]*3
    tv = [F(v, den) for v in dev]
    kl = [fsum(v) for v in info]
    assert tv[0]**2 <= F(1, 4*k) and kl[2] <= 2-2**(1-k)+1e-12
    return dict(k=k, tv=[str(x) for x in tv], bits=[round(v, 10) for v in kl])


def forward(s):
    """Physical signals a, z and actual link bits b. The display starts at 0."""
    k = len(s)//2
    out = []
    for j, (a, z, b) in enumerate(s):
        if j == 2*k-1:
            b ^= a
        if j == k-1:
            a, z, b = z ^ b, a, b ^ a
        out.append((a, z, b))
    return tuple(out[-1:]+out[:-1])


def backward(s):
    k = len(s)//2
    out = []
    for j, (a, z, b) in enumerate(s):
        if j == 0:
            b ^= a
        if j == k:
            a, z, b = z, a ^ b ^ z, b ^ z
        out.append((a, z, b))
    return tuple(out[1:]+out[:1])


def errors(s):
    return tuple(b ^ (a if i < len(s)//2 else 0) for i, (a, z, b) in enumerate(s))


def dynamics():
    k = 2
    levels = weights(k)
    counts = Counter()
    n = 0
    for s in product(tuple(product((0, 1), repeat=3)), repeat=2*k):
        n += 1
        assert backward(forward(s)) == forward(backward(s)) == s
        assert errors(forward(s)) == errors(s)[-1:]+errors(s)[:-1]
        assert levels[kind(errors(s))] == levels[kind(errors(forward(s)))]
        t = s
        for _ in range(6*k):
            t = forward(t)
        assert t == s
        for site in (k-1, 2*k-1):
            t = list(s)
            a, z, b = s[site]
            if site == k-1:
                t[site] = (a, z, b ^ 1)
                assert forward(t)[k][0] ^ forward(s)[k][0] == 1
            else:
                t[site] = (a ^ 1, z, b)
                assert forward(t)[0][2] ^ forward(s)[0][2] == 1
        if not any(errors(s)[:k]):
            for j in range(k):
                earlier, later = s, s
                for _ in range(j+1):
                    earlier = backward(earlier)
                for _ in range(k-j):
                    later = forward(later)
                record = s[j][2]
                counts["readouts"] += 1
                counts["entrance"] += record == earlier[-1][0]
                counts["exit"] += record == later[k][0]
                counts["hidden"] += record == later[k][1]
    assert counts["entrance"] == counts["hidden"] == 2*counts["exit"] == counts["readouts"]
    return dict(states=n, single_bit_changes=2*n, **counts)


def graph():
    """All settings of one track and two other configurations on a small torus."""
    nx, ny, nz = 12, 4, 4
    vertices = list(product(range(nx), range(ny), range(nz)))
    slots = list(product(range(nx//3), range(ny), range(0, nz, 2)))
    tested = []
    for bits in product((0, 1), repeat=4):
        tested.append({(j, 0, 0) for j, b in enumerate(bits) if b})
    tested.extend((set(slots), set(slots[1::3])))
    for active in tested:
        def ymove(v):
            x, y, z = v
            dx = (1, -1, 0)[x % 3] if (x//3, y, z) in active else 0
            return ((x+dx) % nx, (y+1) % ny, z)

        def zmove(v):
            x, y, z = v
            return (x, y, (z+1) % nz)

        assert len({ymove(v) for v in vertices}) == len(vertices)
        failures = {v for v in vertices if ymove(zmove(v)) != zmove(ymove(v))}
        assert len(failures) == 4*len(active)
        assert {(j, y, z) for j, y, z in slots if (3*j, y, z) in failures} == active
        for x, y, z in vertices:
            u = ymove((x, y, z))
            assert u[1:] == ((y+1) % ny, z) and abs(u[0]-x) <= 1
    return dict(vertices=len(vertices), graph_bits=len(slots), settings=len(tested))


def odds_floor(k):
    """Least real odds t giving (t/(1+t))**k >= 9/10, bracketed in thousandths."""
    lo, hi = 0, 10000*k

    def passed(x):
        return 10*x**k >= 9*(x+1000)**k

    assert not passed(lo) and passed(hi)
    while hi-lo > 1:
        mid = (hi+lo)//2
        if passed(mid):
            hi = mid
        else:
            lo = mid
    return dict(k=k, low=lo, high=hi)


def main():
    return dict(laws=LAWS, graph=graph(), dynamics=dynamics(), noise="1/10",
                audit=[audit(k) for k in range(1, 8)],
                odds_thousandths=[odds_floor(k) for k in (8, 16, 64, 1024)],
                distances=[distance(k) for k in (2, 4, 8, 16, 32, 64, 128)],
                display_example=dict(k=16, tracks=65536,
                                     all_next=[str(x) for x in forecast(16, F(0))[1]],
                                     noisy_next=[str(x) for x in forecast(16, F(1, 10))[0]],
                                     noisy_all=[str(x) for x in forecast(16, F(1, 10))[1]]))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Keep assertions enabled")
    print(json.dumps(main(), indent=2))
