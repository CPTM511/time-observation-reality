"""Note 42. Reversible assembly, ancestry and reverse encounters. No sampled paths."""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from itertools import product
from math import factorial, prod
import json


def show(x):
    return format(Decimal(x.numerator)/Decimal(x.denominator), ".12f")


def solve(matrix, rhs):
    rows = [[F(x) for x in row]+[F(y)] for row, y in zip(matrix, rhs)]
    n = len(rows)
    for j in range(n):
        k = next(i for i in range(j, n) if rows[i][j])
        rows[k], rows[j] = rows[j], rows[k]
        rows[j] = [x/rows[j][j] for x in rows[j]]
        for i in range(n):
            if i != j and rows[i][j]:
                rows[i] = [x-rows[i][j]*y for x, y in zip(rows[i], rows[j])]
    return [row[-1] for row in rows]


def hidden(n, width, case):
    # Conductances between consecutive levels and within each. Arbitrary
    # holding weights cancel from every next-exit calculation.
    def link(i, a, b):
        if not case:
            return 1
        return 1+((a+3)*(b+1)*(case+3)+(i+1)*(a+1)+case*b) % 17

    def side(i, a, b):
        return 0 if a == b else 1+((a+b+1)*(i+2)+a*b*case) % 11

    def one(back):
        order = list(range(1, n+1))
        if back:
            order.reverse()
        W = range(width)
        p = [F(1)]*width
        for i in reversed(order):
            def incoming(a, b):
                return link(i, a, b) if back else link(i-1, b, a)

            def outgoing(a, b):
                return link(i-1, b, a) if back else link(i, a, b)

            mat = []
            for a in W:
                rate = sum(incoming(a, b)+outgoing(a, b)+side(i, a, b) for b in W)
                mat.append([rate if a == b else -side(i, a, b) for b in W])
            p = solve(mat, [sum(outgoing(a, b)*p[b] for b in W) for a in W])
        entering = [sum(incoming(a, b) for b in W) for a in W]
        return sum(entering), sum(x*y for x, y in zip(entering, p))

    left, flux = one(False)
    right, other = one(True)
    assert flux == other
    total = sum((float(flux/j))**(1/n) for j in (left, right))
    assert (case and total < 1) or (not case and 2**n*flux == left == right)
    return [n, width, case, left, right, str(flux), format(total, ".10f")]


def multiply(a, b, n):
    return {k: v for k in range(n+1)
            if (v := sum(x*b.get(k-i, 0) for i, x in a.items() if i <= k))}


def power(a, r, n):
    out = {0: F(1)}
    while r:
        if r % 2:
            out = multiply(a, out, n)
        a = multiply(a, a, n)
        r //= 2
    return out


def exp_series(weight, step, n, parity=None):
    return {step*j: F(weight)**j/factorial(j)
            for j in range(n//step+1) if parity is None or j % 2 == parity}


def population(n, k, mu, lam, speed, replace, single, even):
    # Set b=1. Count the total number of units exactly, including chambers.
    assert not (single and even)
    m = 2**k
    j = m*lam**2/2
    free = exp_series(mu, 1, n)
    rooms = exp_series(2*(k+1)*j/speed, 4, n)
    base = exp_series(lam, 2, n, 0 if even else None)
    rest = multiply(rooms, power(base, m-1, n), n)
    no_target = multiply(free, rest, n)
    occupied = multiply(rest, base, n)
    z = multiply(free, occupied, n)
    deriv = exp_series(lam, 2, n, 1 if even else None)
    first = multiply(no_target, deriv, n)

    def mean(t):
        return lam*first[t-2]/z[t]

    t = n-4
    pairs = lam**2*z[t]/z[n]
    ratio = pairs/mean(n)
    residual = mean(t)
    other = 1-no_target[t]/z[t]
    loss = sum(u*occupied.get(t-i, 0)/(1+F(replace*i, mu))
               for i, u in free.items() if i <= t)/z[t]
    q = 1/(1+2*single+2*residual)
    upper = sum(v*no_target[t-i]/(1+2*single+i)
                for i, v in base.items() if i <= t)/z[t]
    assert q <= upper <= 1
    assert sum([mu*z[n-1]/z[n], 2*m*mean(n),
                8*(k+1)*j/speed*z[t]/z[n]]) == n
    ans = dict(N=n, k=k, even=even, single=str(single))
    values = dict(bonds=m*mean(n), free=mu*z[n-1]/z[n], releases=m*pairs/2,
                  candidates=ratio, residual=residual, crowded=other, slot_loss=loss,
                  pair_min=q, pair_max=upper, one_min=ratio*q, one_max=ratio*upper,
                  unique_turnover_min=ratio*max(0, q-other-4*loss),
                  both_turnover_min=ratio*max(0, q*q-other-8*loss),
                  mean_duration=(m*mean(n))/(m*pairs+single*m*mean(n)))
    ans.update({key: show(v) for key, v in values.items()})
    # Distinct singletons can persist forever in the unrestricted zero-rate
    # mixture. Occupancy divided by total births then has no duration meaning.
    if not single and not even:
        ans["mean_duration"] = None
    return z[n], ans


def small(even, single, case):
    # Eight units. Empty, 0, 1 prefixes each carry a polarity. Solve the
    # killed chain after removal of two tagged 0 bonds, leaving four units.
    mu, lam, speed = 2, F(1, 2), F(3)
    j = lam**2
    masses = (mu, lam, lam, j/speed, j/speed, *(4*[j/(2*speed)]))

    def rev(x):
        return (*x[:3], x[4], x[3], x[6], x[5], x[8], x[7])

    def law(n):
        w = {}
        for cnt in product(range(n//4+1), repeat=6):
            left = n-4*sum(cnt)
            for a in range(0, left//2+1, 2 if even else 1):
                for b in range(0, left//2-a+1, 2 if even else 1):
                    x = (left-2*a-2*b, a, b, *cnt)
                    w[x] = prod(F(t)**v/factorial(v) for t, v in zip(masses, x))
        return {x: v/sum(w.values()) for x, v in w.items()}

    def moves(x):
        transitions = {}

        def add(rate, *changes):
            if not rate:
                return
            y = list(x)
            for i, delta in changes:
                y[i] += delta
            y = tuple(y)
            transitions[y] = transitions.get(y, 0)+rate

        free = x[0]
        add(j*prod(range(free-3, free+1))/mu**4, (0, -4), (3, 1))
        add(speed*x[4], (4, -1), (0, 4))
        for i in (0, 1):
            a, plus, minus = 1+i, 5+2*i, 6+2*i
            if case == "wall":
                add(speed*x[minus], (minus, -1), (plus, 1))
            else:
                add(speed*x[3]/2, (3, -1), (plus, 1))
                add(speed*x[minus], (minus, -1), (4, 1))
            add(speed*x[plus], (plus, -1), (a, 2))
            add(F(x[a]*(x[a]-1), 2), (a, -2), (minus, 1))
            add(single*lam*free*(free-1)/mu**2, (0, -2), (a, 1))
            add(single*x[a], (a, -1), (0, 2))
        if case == "wall":
            add(speed*x[3], (3, -1), (4, 1))
        if case == "flip":
            for a in (3, 5, 7):
                add(speed*x[a], (a, -1), (a+1, 1))
                add(speed*x[a+1], (a+1, -1), (a, 1))
        return transitions

    full, rest = law(8), law(4)
    pair_norm = sum(p*x[1]*(x[1]-1) for x, p in full.items())
    for y, p in rest.items():
        x = (y[0], y[1]+2, *y[2:])
        assert full[x]*x[1]*(x[1]-1) == p*pair_norm
    edges = 0
    for state in (full, rest):
        for x in state:
            rates = moves(x)
            assert sum(rates.values()) == sum(moves(rev(x)).values())
            for y, rate in rates.items():
                assert state[x]*rate == state[rev(y)]*moves(rev(y))[rev(x)]
                edges += 1
    mat = []
    for x in rest:
        rates = moves(x)
        total = 1+2*single+2*x[1]+sum(rates.values())
        mat.append([total if y == x else -rates.get(y, 0) for y in rest])
    h = dict(zip(rest, solve(mat, [1]*len(rest))))
    q = sum(p*h[x] for x, p in rest.items())
    dual = sum(p*h[x]*h[rev(x)] for x, p in rest.items())
    lo = 1/(1+2*single+2*sum(p*x[1] for x, p in rest.items()))
    hi = sum(p/(1+2*single+2*x[1]) for x, p in rest.items())
    assert lo <= q <= hi and lo**2 <= dual <= hi
    return dict(even=even, single=str(single), mode=case, states=len(full),
                edges=edges, pair=str(q), both=str(dual), minimum=str(lo), maximum=str(hi))

def passage(k, persistence):
    n = k+1
    p = F(persistence)
    mat = []
    for x in range(n):
        for d in (0, 1):
            row = [F(0)]*(2*n)
            row[2*x+d] = 1
            if x > 0:
                row[2*(x-1)] -= p if not d else 1-p
            if x < n-1:
                row[2*(x+1)+1] -= p if d else 1-p
            mat.append(row)
    full = solve(mat, [0]*(2*n-2)+[1-p, p])[1]
    assert full == p/(p+n*(1-p))
    return [k, str(p), str(p**n), str(full)]


def poisson_bound():
    # Bound g(9/4) by an upper Taylor tail for the numerator and a
    # lower partial sum for exp(9/4).
    x = F(9, 4)
    terms = [x**j/factorial(j) for j in range(21)]
    s = sum(y/(2*j+1) for j, y in enumerate(terms))
    bound = x*(s+terms[-1]*x/(21-x))/sum(terms)
    assert bound < F(9, 14)
    return show(bound)


def calculate(precision):
    with localcontext() as ctx:
        ctx.prec = precision
        examples = []
        partition = []
        for even, single in ((True, F(0)), (False, F(0)), (False, F(1, 10**6))):
            z, one = population(126, 12, 100, F(1, 20), 100, 2000, single, even)
            examples.append(one)
            partition.append(z)
        cost = partition[1]/partition[0]
        bits = (Decimal(cost.numerator)/Decimal(cost.denominator)).ln()/Decimal(2).ln()
        return dict(samples=examples, conditioning_bits=format(bits, ".10f"),
                    poisson_bound=poisson_bound(),
                    hidden=[hidden(n, w, v) for n, w, v in
                            ((1, 2, 3), (3, 3, 0), (3, 3, 1), (5, 4, 2), (8, 3, 7))],
                    small=[small(e, d, s) for e, d in ((True, F(0)), (False, F(1, 4)))
                           for s in ("direct", "flip", "wall")],
                    chronology=[passage(12, p) for p in (F(1, 2), F(2, 3), F(99, 100), F(1))])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    result = calculate(54)
    assert result == calculate(82)
    print(json.dumps(result, indent=2))
