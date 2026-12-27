"""Research note 29. Stationary changes of links, local repair and the cost of selection."""
from collections import Counter
from decimal import Decimal as D, localcontext, ROUND_FLOOR, ROUND_CEILING
from fractions import Fraction as Q
from itertools import permutations, product
from math import comb, factorial, isqrt
import json

SCALE = 10**12


def walk(links, start):
    v = start
    path = []
    while True:
        path.append(v)
        v = links[v]
        if v == start:
            return tuple(path)


def frame(links, signs, g):
    return tuple(x ^ g[i] ^ g[j] for i, (x, j) in enumerate(zip(signs, links)))


def contact(links, signs, b):
    # By symmetry we may order the marked tails as 0 and 1.
    return (links[1], links[0], *links[2:]), (signs[1] ^ b, signs[0] ^ b, *signs[2:])


def enumerate_contacts(n):
    counts, shapes, shadow = Counter(), Counter(), Counter()
    trials = neutral = 0
    for links in permutations(range(n)):
        parent = walk(links, 0)
        split = 1 in parent
        for signs in product(range(2), repeat=n):
            for b in range(2):
                trials += 1
                new, out = contact(links, signs, b)
                assert contact(new, out, b) == (links, signs)
                # One flip at a time generates all frame changes.
                for j in range(n):
                    g = tuple(int(i == j) for i in range(n))
                    assert contact(links, frame(links, signs, g), b ^ g[0] ^ g[1]) == (
                        new, frame(new, out, g))
                p_in = sum(signs[i] for i in parent) % 2
                if not split:
                    p_in ^= sum(signs[i] for i in walk(links,1)) % 2
                p_out = sum(out[i] for i in walk(new,0)) % 2
                if split:
                    p_out ^= sum(out[i] for i in walk(new,1)) % 2
                assert p_in == p_out  # gating by total parity keeps the inverse
                if not split:
                    continue
                p = sum(signs[i] for i in parent) % 2
                # Old arc 1 -> 0 closed by the contact. Computed before rewiring.
                event = (b + sum(signs[i] for i in parent[parent.index(1):])) % 2
                a, c = walk(new, 0), walk(new, 1)
                assert set(a).isdisjoint(c) and set(a+c) == set(parent)
                values = lambda y: tuple(sum(y[i] for i in path) % 2 for path in (a, c))
                left, right = values(out)
                assert (left, right) == (event, p ^ event)
                assert values(contact(links, signs, b ^ 1)[1]) == (left ^ 1, right ^ 1)
                counts[left, right] += 1
                shapes[len(a),len(c)] += 1
                if p == 0:
                    neutral += 1
                    for unused in range(2):
                        replay = values(contact(links, signs, unused)[1])
                        assert replay[0] == replay[1]
                        shadow[event, replay[0]] += 1
    assert trials == factorial(n) * 2**(n+1)
    assert set(shapes) == {(a,b) for a in range(1,n) for b in range(1,n+1-a)}
    assert set(shapes.values()) == {trials // (n*(n-1))}
    assert len(counts) == len(shadow) == 4
    assert set(counts.values()) == set(shadow.values()) == {trials // 8}
    return dict(n=n, proposals=trials, splits=sum(counts.values()), neutral=neutral,
                shapes=len(shapes), pairs=[counts[k] for k in sorted(counts)],
                control=[shadow[k] for k in sorted(shadow)])


def selections(d, readers):
    # A uniform product law, with the unselected outputs recorded as well.
    # B is a fresh toggle, each remaining word supplies its own independent mask.
    counter = Counter()
    accepted = Counter()
    for target in range(d):
        for masks in product(range(d), repeat=readers-1):
            out = (target, *(x ^ target for x in masks))
            counter[out] += 1
            if not any(masks):
                accepted[target] += 1
    assert len(counter) == d**readers and max(counter.values()) == 1
    assert len(accepted) == d and max(accepted.values()) == 1
    return dict(words=d, readers=readers, total=len(counter), common=len(accepted))


def minority(bits):
    return min(sum(bits), len(bits)-sum(bits))


def attempt(bits, j, z):
    trial = list(bits)
    trial[j] ^= 1
    energy = z + minority(bits) - minority(trial)
    return (tuple(trial), energy) if energy in (0,1) else (bits, z)


def kernel(r, p):
    """Signed transition on minority distance. One half of attempts are idle."""
    h = r//2
    rows = []
    for d in range(h+1):
        down = Q(d,2*r)*(1-p)
        up = Q(r-d,2*r)*p if d < h else Q(0)
        cross = Q(r-d,2*r) if d == h else Q(0)
        rows.append((down, 1-down-up-2*cross, up))
    mass = [comb(r,d)*p**d*(1-p)**(r-d) for d in range(h+1)]
    rho = [x/sum(mass) for x in mass]
    return rho, rows, rho[-1]*Q(h+1,2*r)


def micro(r):
    """Compare the lumped rule to the full reversible contact and bath bit."""
    p = Q(1,10)
    rho, rows, flux = kernel(r,p)
    paired = 0
    weights = Counter()
    crosses = 0
    for state in product(range(2), repeat=r):
        d = minority(state)
        weight = p**d * (1-p)**(r-d)
        weights[d] += weight
        row = Counter({d: Q(1,2)})
        for j in range(r):
            for z in (0,1):
                paired += 1
                y, t = attempt(state,j,z)
                assert attempt(y,j,t) == (state,z)
                assert minority(y)+t == d+z
                assert attempt(tuple(1-x for x in state),j,z) == (tuple(1-x for x in y),t)
                flip = (sum(state)>r//2) != (sum(y)>r//2)
                prob = (p if z else 1-p)/(2*r)
                row[minority(y)] += (-1 if flip else 1)*prob
                if flip:
                    crosses += prob*weight
        assert tuple(row[k] for k in (d-1,d,d+1)) == rows[d]
    assert [weights[d]/sum(weights.values()) for d in range(len(rho))] == rho
    assert crosses/sum(weights.values()) == flux
    return dict(width=r, pairs=paired, crossing=str(flux))


def binary_power_sum(q, k):
    """Return q**k and sum of the first k powers. All expressions are positive."""
    a, s, u, v = D(1), D(0), q, D(1)
    while k:
        if k & 1:
            s, a = s + a*v, a*u
        v, u = v + u*v, u*u
        k >>= 1
    return a, s


def geometry(n, cutoff):
    """Directed bounds for the chance per proposal, including neutral selection."""
    if cutoff == 0 or n == 2:
        return 0
    end = min(2*cutoff, n, isqrt(100*n)+1)

    def bound(rounding):
        with localcontext() as ctx:
            ctx.prec = 42
            ctx.rounding = rounding
            total = D(0)
            for s in range(2,end+1):
                q = D((n-s)*(n-s-1))/(n*(n-1))
                lo, hi = (s+1)//2, min(s-1,cutoff)
                factor = binary_power_sum(q,lo)[0]
                tail = binary_power_sum(q,hi-lo)[1]
                total += factor*(1 + s%2 + 2*q*tail)
            result = total / (2*n*(n-1))
            if rounding == ROUND_CEILING and end < min(n,2*cutoff):
                result += D("1e-43")
            return int(result*SCALE)
    low, high = bound(ROUND_FLOOR), bound(ROUND_CEILING)
    assert low == high, (n,cutoff,low,high)
    return low


def reader(r, denominator, common=0, horizon=1000):
    """Outward rounding of Markov propagation, including optional whole-bundle errors."""
    p = Q(1,denominator)
    rho, rows, flux = kernel(r,p)
    shared = Q(1,common) if common else Q(0)
    assert all(min(row) >= 0 for row in rows)

    def trace(mode):
        with localcontext() as ctx:
            ctx.prec = 42
            ctx.rounding = mode
            cv = lambda x: D(x.numerator) / x.denominator
            pi = [cv(v) for v in rho]
            mat = [tuple(cv(x) for x in line) for line in rows]
            v = [D(1)]*len(pi)
            signal, shock = D(1), D(1)
            good = 0
            for s in range(1,horizon+1):
                for _ in range(r):
                    w = [D(0),*v,D(0)]
                    v = [a*w[i]+b*w[i+1]+c*w[i+2] for i,(a,b,c) in enumerate(mat)]
                shock *= cv(1-2*shared)
                signal *= shock*sum(wt*x for wt,x in zip(pi,v))
                if signal >= D("0.98"):
                    good = s
                if signal < D("1e-18"):
                    break
            return good, int((1+signal)*SCALE/2)

    lower, upper = trace(ROUND_FLOOR), trace(ROUND_CEILING)
    assert lower == upper, (r,denominator,lower,upper)
    cost = r*flux+shared
    guaranteed = max(s for s in range(horizon+1) if s*(s+1)*cost <= Q(1,50))
    good, success = lower
    assert guaranteed <= good
    return dict(width=r, p=str(p), common=str(shared), horizon=horizon, crossing=str(flux),
                guaranteed=guaranteed, qualifying=good, accuracy=success,
                both_available=geometry(10**6,good))


def baseline():
    # Same one-link activation cost as going from zero to one defect.
    # Use bath occupancy as a control, leaving the bath bit unchanged.
    return {str(length): int((1+Q(9,10)**(length*(length+1)//2))*SCALE/2)
            for length in (1,4,10,1000)}


def output():
    return {
        "units":"probabilities stored as integers are floored at 10^-12. Accuracy cutoff 0.99 per reader.",
        "contacts":[enumerate_contacts(n) for n in range(2,7)],
        "balanced":[selections(d,k) for d,k in ((2,2),(2,8),(4,4),(16,3),(64,2))],
        "bare":baseline(),
        "micro":[micro(r) for r in (1,3,5,7,9)],
        "intact":[dict(n=n,full=geometry(n,n),limited=geometry(n,isqrt(n)))
                  for n in (10,100,1000,10000,100000,1000000)],
        "tours":[reader(r,10) for r in (1,3,9,15,21,27,33,39,45)] +
                [reader(45,4),reader(45,2),reader(45,10,1000)]
    }


if __name__ == "__main__":
    print(json.dumps(output(),indent=2))
