"""Note 52. Exact return orbits, local replacement and cyclic encoding tests.

Signs + and - are represented by 0 and 1. Products are exclusive or.
"""
from collections import Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import comb
import json


def collision(u, v, a, b, control=False):
    x = u ^ v
    if control:
        return x ^ a, a, v, b ^ a ^ v
    return a ^ v, v, x, b ^ a ^ x


def local_checks():
    responses = [0, 0]
    for state in product(range(2), repeat=4):
        u, v, a, b = state
        for flag in (False, True):
            out = collision(*state, flag)
            assert collision(*out, flag) == state
            changed = collision(1-u, v, a, b, flag)
            responses[flag] += all(x != y for x, y in zip(out[2:], changed[2:]))
        s = collision(*state)
        assert collision(u, u ^ v, a, b, True) == (s[0], s[0] ^ s[1], s[2], s[3])
    # Sharp example: independent first sign, switch and private exception.
    def coin(p):
        return [(1, p), (0, 1-p)]
    totals = [F(0)]*5
    for (y, py), (cut, pc), (flag, pf), (fresh, pn) in product(
            coin(F(49, 100)), coin(F(1, 51)), coin(F(51, 2450)), coin(F(49, 100))):
        def later(a):
            return 1 if cut else (0 if flag else a)
        x = 1 if cut else y
        vals = [x, y == x, later(y) == x, later(fresh) == x, later(y) != later(fresh)]
        totals = [t+py*pc*pf*pn*v for t, v in zip(totals, vals)]
    return dict(both_respond=responses, cases=16, target_minus=str(totals[0]),
                first=str(totals[1]), later=str(totals[2]), after=str(totals[3]),
                changed=str(totals[4]))


def census(n, m):
    """All 2n event phases and all m incoming signs. The spectator is factored out."""
    length = 2*n
    total = 1 << (length+m)
    visited = bytearray(total)
    mask = (1 << length)-1
    best = [F(0)]*(mask+1)
    periods = Counter()
    uniform_hits = ambiguities = 0
    for initial in range(total):
        if visited[initial]:
            continue
        s = initial
        states, signs, ys = [], [], []
        while not visited[s]:
            visited[s] = 1
            x, b = s & mask, s >> length
            y = (x ^ (x >> n) ^ b) & 1
            states.append(x)
            signs.append(x & 1)
            ys.append(y)
            new_x = (x >> 1) | ((x & 1) << (length-1))
            new_b = (b >> 1) | (y << (m-1))
            s = new_x | (new_b << length)
        assert s == initial
        size = len(ys)
        periods[size] += 1
        hits = sum(x == y for x, y in zip(signs, ys))
        uniform_hits += hits
        score = F(hits, size)
        for x in set(states):
            best[x] = max(best[x], score)
        if m == n+1:
            half = n*m
            parity = states[0].bit_count() % 2
            for i, y in enumerate(ys):
                assert ys[(i+half) % size] == (y ^ parity)
                assert signs[(i+half) % size] == signs[(i+n) % size]
                ambiguities += not parity and signs[(i+n) % size] != signs[i]
    optimum = sum(best, F(0))/len(best)
    assert optimum == (1 if m == n else F(1, 2)+F(comb(2*n, n), 2*4**n))
    return dict(n=n, m=m, states=total, orbits=sum(periods.values()),
                periods=sorted([k, v] for k, v in periods.items()),
                uniform=str(F(uniform_hits, total)), best_direct=str(optimum),
                same_history_opposite_target=str(F(ambiguities, total)) if m != n else None)


def rotate(w, t):
    t %= len(w)
    return w[t:]+w[:t]


def necklace(w):
    return min(rotate(w, i) for i in range(len(w)))


def xor(a, b):
    return tuple(i ^ j for i, j in zip(a, b, strict=True))


def opposite(w):
    return tuple(1-i for i in w)


@lru_cache(None)
def classes(m):
    return sorted({necklace(w) for w in product(range(2), repeat=m)})


@lru_cache(None)
def code(w):
    n, m = len(w), len(w)+1
    k = m-(m-1).bit_length()
    odd = sum(w) % 2
    start = w.index(1) if odd else 0
    indices = tuple((start+i) % n for i in range(k))
    flip = tuple(w[i] for i in indices)
    names = list(classes(m))
    if odd:
        names = [s for s in names if s < necklace(opposite(s))]
    enc, dec = {}, {}
    for value in product(range(2), repeat=k):
        mate = xor(value, flip)
        if mate < value:
            continue
        name = names.pop(0)
        enc[value] = name
        dec[name] = value
        if odd:
            other = necklace(opposite(name))
            enc[mate] = other
            dec[other] = mate
        else:
            enc[mate] = name
    assert len(enc) == 2**k
    return indices, enc, dec


def factor(w):
    n, m = len(w), len(w)+1
    g = [0]*(2*n)
    for j in range(1, 2*n+1):
        i = (j*m) % (2*n)
        v = g[i-m] ^ w[i % n]
        if i:
            g[i] = v
        else:
            assert v == 0
    assert xor(g[n:], g[:n]) == (sum(w) % 2,)*n
    return g


def decode(samples, n):
    """samples has exactly 2n+1 consecutive outputs, with its own time origin."""
    m = n+1
    assert len(samples) == m+n
    w = tuple(samples[i] ^ samples[i+m] for i in range(n))
    w = rotate(w, -m)
    g = factor(w)
    z = xor(samples[:m], g[:m])

    def y(i):
        return g[i % (2*n)] ^ z[i % m]
    assert all(y(i) == b for i, b in enumerate(samples))
    options = [(tuple(w[(o+sign*i) % n] for i in range(n)), sign, o)
               for o in range(n) for sign in (1, -1)]
    canonical, sign, o = min(options)
    assert sum(w0 == canonical for w0, _, _ in options) == 1
    transformed = [y(o+i) if sign == 1 else y(o-i-m) for i in range(m)]
    g0 = factor(canonical)
    name = necklace(xor(transformed, g0[:m]))
    indices, _, dec = code(canonical)
    value = dec[name]
    decoded = dict(zip(indices, value))

    def read(t):
        i = (t-o if sign == 1 else n+o-t) % (2*n)
        if i % n not in decoded:
            return None
        return decoded[i % n] ^ (canonical[i % n] if i >= n else 0)
    return read


def exercise(n):
    """Every source half for each asymmetry class, both orientations and a shifted view."""
    m, cases, signs, missed, controls = n+1, 0, 0, 0, 0
    types = Counter()
    for w in product(range(2), repeat=n):
        rotations = {rotate(v, i) for v in (w, w[::-1]) for i in range(n)}
        if len(rotations) != 2*n or min(rotations) != w:
            continue
        types[sum(w) % 2] += 1
        g = factor(w)
        ids, enc, _ = code(w)
        for u in product(range(2), repeat=n):
            x = u+xor(u, w)
            z = enc[tuple(u[i] for i in ids)]

            def y(t):
                return g[t % (2*n)] ^ z[t % m]
            for flip in (False, True):
                shift = cases % (2*n*m)

                def source(i):
                    return x[((n-i if flip else i)+shift) % (2*n)]

                def lane(i):
                    return y((-m-i if flip else i)+shift)
                read = decode([lane(i) for i in range(m+n)], n)
                differences = set()
                for t in range(2*n):
                    assert lane(t) ^ lane(t-m) == source(t) ^ source(t+n)
                    if read(t) is None:
                        continue
                    signs += 1
                    missed += read(t) != source(t)
                    if source(t) == source(t+n) or sum(w) % 2:
                        assert read(t) == source(t)
                    else:
                        differences.add(read(t) ^ source(t))
                    # The mask at a future collision is fully fixed by earlier data.
                    j = t + 2*n
                    for choice in (0, 1):
                        out = choice ^ source(j) ^ lane(j+n-m)
                        answer = out ^ read(t) ^ lane(j+n-m)
                        assert (answer == choice) == (read(t) == source(t))
                        controls += 1
                assert len(differences) <= 1
                cases += 1
    return dict(n=n, views=cases, covered=signs, missed=missed, paired_inputs=controls,
                classes_by_parity=[types[0], types[1]])


def numbers(n):
    with localcontext() as c:
        c.prec = 65
        def log2(x):
            return D(x).ln()/D(2).ln()

        def h(x):
            return -x*log2(x)-(1-x)*log2(1-x)
        e = D("0.01")
        half = D("0.5")
        a = 1-h(e)
        info = 2*h(half+e)+sum(p*log2(p) for p in [half, e, e, half-2*e])
        k = n+1-n.bit_length()
        def floor(x):
            return str(x.quantize(D("1e-15"), rounding="ROUND_FLOOR"))

        def ceil(x):
            return str(x.quantize(D("1e-15"), rounding="ROUND_CEILING"))
        # Keep the explicit allowance larger than the exceptional set and
        # above decimal roundoff. Otherwise a tiny subtraction disappears.
        assert (3*n-1)*10**24 < 2**(n//2)
        bad = D("1e-24")
        return dict(n=n, k=k, threshold=ceil((3-D(2).sqrt())/2),
                    info_floor=floor(info), aligned_information=floor(n*a),
                    slot_direct_upper=ceil(half+D(comb(2*n, n))/(2*4**n)),
                    window16_upper=ceil(half+(16*D(2).ln()/(2*n)).sqrt()),
                    needed_for_99=int(n*a)+1,
                    one_lower=floor(D(7)/8-D(n-k)/(2*n)-bad/2),
                    two_lower=floor(D(13)/16-D(n-k+1)/n-bad))


def main():
    print(json.dumps(dict(local=local_checks(), bounds=numbers(10000),
                          census=[census(n, m) for n in (2, 4, 6) for m in (n, n+1)],
                          necklace_checks=[exercise(n) for n in (8, 10)]), indent=2))


if __name__ == "__main__":
    main()
