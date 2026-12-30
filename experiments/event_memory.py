"""Note 38. Stationary innovations, kinetic reversal and a two-event record."""
from collections import Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from itertools import product
import json


def words(n):
    return product((0, 1), repeat=n)


def micro(s, w, parity, tape, live):
    """Apply one layer, retaining every auxiliary bit."""
    y, v, out = list(s), list(w), list(tape)
    for k, i in enumerate(range(parity, len(s), 2)):
        left, right = w[i-1], w[i]
        v[i-1], v[i] = right, left
        if left != right:
            y[i] = s[i-1] if left else s[(i+1) % len(s)]
        if left and right and live:
            y[i], out[k] = out[k], y[i]
    return tuple(y), tuple(v), tuple(out)


def compatible(s, w):
    return all(w[i-1] or x == s[i-1] for i, x in enumerate(s))


def view(s, edge, c):
    # Rightward wall has its next active vertex on the right.
    i, j = edge, (edge+1) % len(s)
    return (s[i], s[j]) if j % 2 == c else (s[j], s[i])


def check_ring(n, live):
    states = paths = switches = 0
    for w in words(n):
        valid = [s for s in words(n) if compatible(s, w)]
        assert len(valid) == 2**max(sum(w), 1)
        for s, c in product(valid, (0, 1)):
            states += 1
            for tape in words(n//2):
                y, v, out = micro(s, w, c, tape, live)
                assert compatible(y, v) and sum(w) == sum(v)
                # Kinetic reversal flips 1-c before the inverse layer.
                assert micro(y, v, c, out, live) == (s, w, tape)
                paths += 1
                for k, i in enumerate(range(c, n, 2)):
                    if w[i-1] and w[i]:
                        twin = list(tape)
                        twin[k] ^= 1
                        z = micro(s, w, c, tuple(twin), live)[0]
                        assert [j for j in range(n) if z[j] != y[j]] == ([i] if live else [])
                        switches += z[i] != y[i]
    return dict(n=n, live=live, states=states, enlarged_inputs=paths, changes=switches)


def flight(n):
    """Check both readers at every step, with both choices of the next write."""
    half, tests = n//2, 0
    for i, older, new, replacement in product(range(n), *[(-1, 1)]*3):
        w = tuple(int(e in ((i-1) % n, i)) for e in range(n))
        s = tuple(older for _ in w)
        for t in range(n):
            c = (i+t) % 2
            tape = ((new if t == 0 else replacement),)*(n//2)
            s, w, _ = micro(s, w, c, tape, True)
            walls = [e for e, b in enumerate(w) if b]
            assert len(walls) == 2
            expected = (new, older) if t < half else (replacement, new)
            assert all(view(s, e, 1-c) == expected for e in walls)
            assert s[i] == new
            tests += 1
    return dict(n=n, ordered_pair_checks=tests)


def projection(n, e):
    """Follow marked mass on the whole two-wall class, with no decoder chosen."""
    states = []
    for l in range(0, n, 2):
        for r in range(1, n, 2):
            for a, b, c in product((0, 1), repeat=3):
                w = tuple(int(k in (l, r)) for k in range(n))
                s = tuple(a if (k-1-l) % n < (r-l) % n else b for k in range(n))
                assert compatible(s, w)
                states.append((s, w, c))
    kernel, signal, count = {}, Counter(), Q()
    for st in states:
        s, w, c = st
        row = Counter()
        for active, weight in ((c, 1-e), (1-c, e)):
            for bit in (0, 1):
                y, v, _ = micro(s, w, active, (bit,)*(n//2), True)
                target = y, v, 1-c
                row[target] += weight/2
                if active == 0 and w[-1] and w[0]:
                    signal[target] += (2*bit-1)*weight/2
                    count += weight/2
        kernel[st] = row
    assert count*n*(n//2) == len(states)
    for (s, w, c), row in kernel.items():
        for (y, v, j), weight in row.items():
            assert kernel[y, v, 1-j][s, w, 1-c] == weight
    values = []
    for t in range(n+3):
        value = sum(x*x for x in signal.values())/count
        if e == 0:
            assert value == int(t < n)
        if e == Q(1, 2):
            assert value <= (Q(t**t, (1+t)**(1+t)) if t else 1)
        values.append(str(value))
        out = Counter()
        for st, mass in signal.items():
            for target, prob in kernel[st].items():
                out[target] += mass*prob
        signal = out
    return dict(n=n, reverse=str(e), states=len(states), curve=values)



def quantum_test():
    # Project onto Z, then prepare a qubit of Bloch vector (b/3,0,s/2+b/3).
    vectors = {(s, b): (Q(b, 3), Q(s, 2)+Q(b, 3))
               for s, b in product((-1, 1), repeat=2)}
    assert max(x*x+z*z for x, z in vectors.values()) == Q(29, 36)
    h = tuple(sum(b*v[i] for (s, b), v in vectors.items())/4 for i in range(2))
    assert h == (Q(1, 3), Q(1, 3))
    # The input effect of each outcome is I/2.
    gram = h[0]**2+h[1]**2/(1-Q(1, 2)**2)
    assert gram < 1
    return dict(first=str(sum(u*u for u in h)), total=str(gram),
                squared=[str(h[1]**2/4**t+(h[0]**2 if not t else 0)) for t in range(7)])


def race(l, e, far=False):
    """Backward exit probabilities for each distance between two moving walls."""
    phases = [j for j in range(l) if not far or min(2*j+1, 2*l-2*j-1)*2 >= l]
    if e == Q(1, 2):
        def left(j):
            return Q(l-j, l+1)
    else:
        r = e/(1-e)

        def left(j):
            return (1-r**(l-j))/(1-r**(l+1))
    latest = sum(map(left, phases))/len(phases)
    both = latest*left(l-1)
    swapped = (1-latest)*(1-left(0))
    answer = both+swapped/2+(latest-both)/2+(1-latest-swapped)/4
    assert 0 <= both <= answer <= 1
    return latest, both, swapped, answer


def fmt(x):
    if isinstance(x, Q):
        x = D(x.numerator)/x.denominator
    return format(x, ".17E") if x else "0"


def counts(l, p):
    q = 1-p
    conditional = q**(2*l-2)
    density = p*p/(1+q**(2*l))
    return dict(wall_probability=fmt(p), two_given_encounter=fmt(conditional),
                fraction_two_opposite=fmt(l*l*density*conditional),
                per_fixed_opposite_pair=fmt(density*conditional))


def tables(precision):
    with localcontext() as ctx:
        ctx.prec = precision
        delays = []
        for t in (1, 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024):
            g = Q(t**t, (t+1)**(t+1))
            delays.append(dict(delay=t, sharp_squared=fmt(g),
                               normal_accuracy=fmt((1+(D(g.numerator)/g.denominator).sqrt())/2)))
        competition = []
        for l in (4, 16, 128, 512):
            for e in (Q(0), Q(1, 10), Q(1, 4), Q(9, 20), Q(49, 100), Q(1, 2)):
                m, a, b, p = race(l, e, True)
                competition.append(dict(half=l, reverse=str(e), newest=fmt(m),
                                        genuine_order=fmt(a), opposite_order=fmt(b),
                                        two_values=fmt(p),
                                        all_distances=fmt(race(l, e)[1])))
        sizes = []
        for l in (4, 16, 128, 512):
            low, high = D(0), D(1)
            for _ in range(160):
                p = (low+high)/2
                if l*p > 1+(1-p)**(2*l):
                    high = p
                else:
                    low = p
            sizes.append(dict(half=l, best=counts(l, (low+high)/2),
                              dilute=counts(l, D("0.01")/l),
                              fixed=counts(l, D("0.1"))))
        return dict(delays=delays, races=competition, sizes=sizes)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    numbers = tables(64)
    assert numbers == tables(96)
    print(json.dumps(dict(rings=[check_ring(n, flag) for n in (4, 6, 8) for flag in (True, False)],
                          flights=[flight(n) for n in (4, 6, 8, 16, 32, 64)],
                          projections=[projection(n, e) for n in (4, 6, 8)
                                       for e in (Q(0), Q(1, 4), Q(1, 2))],
                          qubit=quantum_test(), **numbers), indent=2))
