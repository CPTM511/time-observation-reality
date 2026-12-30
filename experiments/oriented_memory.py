"""Note 40. Time-odd order, records made in contact and independent repairs."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from itertools import product
from math import comb, prod
import json

# Rate of contact sets the unit. All inputs other than the ordered-phase
# magnetization and infinite-row occupancy are rational.
JOIN, SPLIT, WEIGHT = Q(1), Q(1), Q(4)
BITS = (0, 1)
TRIPLES = list(product(BITS, repeat=3))


def decimal(x):
    return x if isinstance(x, D) else D(x.numerator)/D(x.denominator)


def display(x):
    return format(decimal(x), ".11f")


def push(t, bit, direction):
    if direction == 1:
        return (bit, t[0], t[1])
    return (t[1], t[2], bit)


def contact():
    # A microstep shifts through three slots and trades with one fair sign.
    for t, bit, s in product(TRIPLES, BITS, (-1, 1)):
        u = push(t, bit, s)
        out = t[2] if s == 1 else t[0]
        assert push(u, out, -s) == t

    # Start at a split with a specified word. Follow the contact backward.
    cases = []
    for signs in product((1, -1), repeat=2):
        scores = []
        for x, y in product(BITS, repeat=2):
            hits = 0
            for c, a, b in TRIPLES:
                q = push((c, x, y), a, -signs[0])
                r = push(q, b, -signs[1])
                hits += (q[0], r[0]) == (x, y)
            scores.append(Q(hits, len(TRIPLES)))
        assert len(set(scores)) == 1
        cases.append(str(scores[0]))

    # Replaying two distinct inputs at the end of three forward updates.
    swaps = 0
    for t, a, last in product(TRIPLES, BITS, BITS):
        def output(newer, older):
            q = push(t, older, 1)
            r = push(q, newer, 1)
            return push(r, last, 1)[1:]
        assert output(a, 1-a) == (a, 1-a)
        assert output(1-a, a) == (1-a, a)
        swaps += 1
    return dict(backward=cases, swapped=swaps)


def solve(up, down, lam, hit):
    """Tridiagonal first-step equations. A majority loss kills the path."""
    size = len(up)
    diag = [lam+u+d for u, d in zip(up, down)]
    rhs = [lam]*size
    upper = list(up)
    if hit:
        rhs = [Q(0)]*size
        diag[0] = rhs[0] = Q(1)
        upper[0] = Q(0)
    for k in range(1, size):
        c = down[k]/diag[k-1]
        diag[k] -= c*upper[k-1]
        rhs[k] += c*rhs[k-1]
    result = [Q(0)]*(size+1)
    for k in reversed(range(size)):
        result[k] = (rhs[k]+upper[k]*result[k+1])/diag[k]
    return result[:-1]


def repair(n, z, nu, death):
    ell, lam = n//2, JOIN+2*death
    assert n == 2*ell+1 and ell >= 1
    weights = [comb(n, k)*z**k for k in range(ell+1)]
    pi = [w/sum(weights) for w in weights]
    up = [nu*(n-k)*(Q(1, 2) if k == ell else z/(1+z)) for k in range(ell+1)]
    down = [nu*k/(1+z) for k in range(ell+1)]
    hit = solve(up, down, lam, True)
    stay = solve(up, down, lam, False)
    one = (sum(p*h for p, h in zip(pi, hit))*up[0]/(up[0]+lam)*hit[1]*stay[0])
    all_replaced = prod(nu*j/(lam+nu*j) for j in range(1, 4*n+1))
    lower = JOIN/lam*max(0, all_replaced-4*(1-one))
    upper = JOIN/lam*min(one, all_replaced)
    lost = min(1, 4*pi[-1]*up[-1]/lam)
    age = Q(1) if lost >= Q(1, 2) else 1/(2*(1-lost))
    assert 0 <= lower <= upper <= 1
    return dict(n=n, z=str(z), nu=int(nu), death=str(death),
                excursion=display(one), replaced=display(all_replaced),
                lower=display(lower), upper=display(upper), age_max=display(age)), (lower, upper)


def inspect_interfaces():
    # Three pieces per majority. z=1/2, conditional weights given the sign.
    blocks = list(product(BITS, repeat=3))
    sign = {s: int(sum(s) >= 2) for s in blocks}
    weight = {s: Q(2 if sum(s) in (0, 3) else 1, 5) for s in blocks}
    for v in BITS:
        assert sum(weight[s] for s in blocks if sign[s] == v) == 1
    for s, j in product(blocks, range(3)):
        u = list(s)
        u[j] ^= 1
        u = tuple(u)
        rate = weight[u]/(weight[u]+weight[s])
        reverse = weight[s]/(weight[s]+weight[u])
        assert weight[s]*rate == weight[u]*reverse
    count = 0
    for x, y, w, v in product(blocks, repeat=4):
        if (sign[x], sign[y]) != (sign[w], sign[v]):
            continue
        prob = weight[x]*weight[y]*weight[w]*weight[v]
        for c in BITS:
            birth = (WEIGHT/8)**2*prob*JOIN/2
            z = WEIGHT**2*JOIN/(16*SPLIT)
            assert birth == z/8*SPLIT*prob
            count += 1
    return count


def four_spins():
    # A finite square with free edges. exp(2K)=3, site rate one.
    # Here the observation delays are exponential, with no repair filter.
    states = list(product((-1, 1), repeat=4))
    weights = [Q(3)**sum(s[j] == s[j-1] for j in range(4)) for s in states]
    generator = []
    for s, w in zip(states, weights):
        row = [Q(0)]*16
        for j in range(4):
            t = list(s)
            t[j] *= -1
            k = states.index(tuple(t))
            row[k] = weights[k]/(w+weights[k])
        row[states.index(s)] = -sum(row)
        generator.append(row)

    def average(rate, v):
        aug = [[rate*int(i == j)-x for j, x in enumerate(row)]+[rate*v[i]]
               for i, row in enumerate(generator)]
        for j, pivot in enumerate(aug):
            pivot[:] = [x/pivot[j] for x in pivot]
            for i, row in enumerate(aug):
                if i != j and row[j]:
                    row[:] = [x-row[j]*y for x, y in zip(row, pivot)]
        return [row[-1] for row in aug]

    m1 = average(3, [s[0] for s in states])
    m2 = average(3, m1)
    field = average(1, [u/2+v/4 for u, v in zip(m1, m2)])
    return [str(sum(w*s[j]*y for w, s, y in zip(weights, states, field))/sum(weights))
            for j in range(4)]


def calculate(precision):
    with localcontext() as ctx:
        ctx.prec = precision
        g, a, b = WEIGHT, JOIN, SPLIT
        dimer = g*g*a/(16*b)
        root = decimal((1+g)**2+4*dimer).sqrt()
        large = (decimal(1+g)+root)/2
        eligible = decimal(g*g/16)/(root*large)
        single = decimal(g)/(8*large)
        rows = []
        for n in (3, 5, 7, 9, 11, 13):
            row, bracket = repair(n, Q(1, 100), Q(2000), Q(1, 1000))
            rows.append(row)
            if n == 11:
                witness = bracket
        for z, nu, death in ((Q(1, 50), 2000, Q(1, 1000)),
                             (Q(1, 100), 200, Q(1, 1000)),
                             (Q(1, 100), 2000, Q(1, 10))):
            rows.append(repair(11, z, Q(nu), death)[0])

        phases = []
        for sh, coupling, speed in ((1, 1, 1000), (2, 1, 1000), (4, 1, 1000),
                                    (4, Q(1, 2), 1000), (4, 0, 1000), (4, 1, 10)):
            order = (1-D(1)/sh**4).sqrt().sqrt().sqrt()
            bias = decimal(coupling)*order
            p = (1+bias)/2
            k = (speed/(speed+b))**3
            low, high = [decimal(k*u) for u in witness]
            gap = D("0.75")*bias
            strict = low*max(0, 3*p-2)
            assert 0 <= strict <= low <= high <= 1
            phases.append(dict(sinh=sh, chi=str(coupling), rate=speed,
                               order=display(order), gap=display(gap), far=display(gap*order),
                               audited_gap_min=display(low*gap), audited_gap_max=display(high*gap),
                               correct_min=display(low*((1+p)/4+bias/2)),
                               reverse_max=display(high*(1+3*(1-p))/4),
                               genuine_min=display(strict), edge_min=display(eligible*strict),
                               two_distant_min=display(max(0, 2*strict-1))))
        return dict(contact=contact(), links=inspect_interfaces(), square=four_spins(),
                    eligible=display(eligible), single=display(single),
                    per_site=display(decimal(g)/root), repair=rows, phases=phases)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    result = calculate(60)
    assert result == calculate(96)
    print(json.dumps(result, indent=2))
