"""Reversible growth, first passages, local order and replacement in note 32.
Only standard library modules are needed. All rates use the same time unit.
"""
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from itertools import combinations, product
from math import comb
import json


def fmt(x):
    return format(x, ".12e") if x else "0"


def base(n):
    return 2**(n+2)-3


def scores(n, segment, monotone, one):
    """Segment i..j starts at i after crossing up and stops at j or i-1.
    Expand 2 to the power of the number of internal cuts by subsets.
    """
    h = segment(1, n)
    cuts = [segment(1, j)*segment(j, n)/h for j in range(1, n+1)]
    weights = [0, one]
    for j in range(2, n+1):
        weights.append(sum(weights[i]*segment(i, j) for i in range(1, j)))
    f = weights[n]/h/2**(n-2)
    return h, f, monotone/h, sum(cuts)/n, cuts[(n-1)//2]


def exact_paths():
    # Enumerate every required set of cut edges with rational weights.
    checks = []
    for n in range(2, 10):
        for rho in (Q(0), Q(1, 100), Q(1, 10), Q(1, 2)):
            ratio = rho/(1-rho)
            def s(i, j):
                return 1/(1+(j-i)*ratio)
            h, f, m, mean, mid = scores(n, s, (1-rho)**(n-1), Q(1))
            value = 0
            for size in range(n-1):
                for required in combinations(range(2, n), size):
                    cuts = [1, *required, n]
                    chance = Q(1)
                    for u, v in zip(cuts, cuts[1:]):
                        chance *= s(u, v)
                    value += chance
            assert f == value/h/2**(n-2)
            assert 0 < m <= f <= (1+mean)/2 <= 1
            checks.append([n, str(rho), str(h), str(f)])
    return checks


def record(n, name, segment, monotone):
    h, f, m, mean, mid = scores(n, segment, monotone, D(1))
    full = h/base(n)
    return dict(model=name, passage=h, first=f, all_cuts=m, mean_cut=mean,
                central_cut=mid, full_rate=full, correct_rate=full*f,
                fraction_full=h/2**(n-1), correct_fraction=h*f/2**(n-1))


def persistence(n, rho, name):
    ratio = rho/(1-rho)
    def segment(i, j):
        return 1/(1+(j-i)*ratio)
    return record(n, name, segment, (1-rho)**(n-1))


def reversible(n, rates, name):
    resistance = [D(0)] + [1/x for x in rates]
    # Sum in the interval directly. Subtracting two cumulative sums
    # would discard the small terms after the central barrier.
    def s(i, j):
        return resistance[i]/sum(resistance[i:j+1])
    monotone = D(1)
    bound = D(1)
    for i in range(1, n):
        p = rates[i]/(rates[i]+rates[i-1])
        monotone *= p
        if i >= 2:
            q = (1-p)*sum(resistance[1:i])/sum(resistance[1:i+1])
            bound *= 1-q/2
    row = record(n, name, s, monotone)
    assert row["first"] <= bound+D("1e-44")
    return row


def turnover(n, error):
    # Before the first proposed return, independent rate-one renewals.
    unvisited = D(1)/(200*n)
    duration = -unvisited.ln()
    memory = (-error*duration).exp()
    renewed = (1-unvisited)**(2*n)
    per_site = (1+memory)/2-unvisited
    return dict(random_fraction=str(error), duration=duration,
                all_renewed=renewed, no_return=unvisited,
                correct_given_renewal=per_site**(2*n)/renewed,
                joint_rate=unvisited*per_site**(2*n)/base(n))


def population(m, n=16):
    """Sum over all possible partial matchings of m interchangeable ends."""
    stock = 2**n
    attached = base(n)-stock
    pair = D(attached)/(stock*(m-1))
    weight = [D(1)]
    for j in range(m//2):
        weight.append(weight[-1]*(m-2*j)*(m-2*j-1)*pair/(2*(j+1)))
    mass = sum(weight)
    count = sum(j*w for j, w in enumerate(weight))/mass
    # Avoid rounding artifacts in the probability of at least one equal pair.
    distinct = [D(1)]
    for i in range(m):
        distinct.append(distinct[-1]*(stock-i)/stock)
    any_equal = sum(w*(1-distinct[m-2*j]) for j, w in enumerate(weight))/mass
    modal = m-2*weight.index(max(weight[:-1]))
    assert modal >= 2
    rival_upper = 2*(1-D(1)/2**(modal-1))/(modal-1)
    # Probability of a stricter event. No rival proposal, same pair,
    # same complete word at the boundary after possible module exchange.
    def strict(e):
        return sum(comb(2*n, i)/(D(2*m-3)+e*(m-1)*i)
                   for i in range(2*n+1))/4**n
    return dict(ends=m, n=n, mean_free=m-2*count, modal_free=modal,
                modal_mass=max(weight[:-1])/mass, any_agreement=any_equal,
                modal_agreement=1-distinct[modal], complete_rate=count/attached,
                total_rate=count*2**(n-1)/attached, equal_pair_origin_upper=rival_upper,
                strict_origin_preserve=strict(D(0)), strict_origin_one_percent=strict(D(".01")))


def batch(precision):
    def show(row):
        return {key: fmt(x) if isinstance(x, D) else x for key, x in row.items()}

    with localcontext() as ctx:
        ctx.prec = precision
        rows = []
        for n in (4, 8, 16, 32, 64, 128):
            f = D(".9")
            s = (1-f)/(n-2)
            rates = [s**min(j, n-1-j) for j in range(n)]
            valley = reversible(n, rates, "barrier")
            assert valley["all_cuts"] >= f
            cap = (-2*f.ln()/((n-2)*(2*f-1)))**((n-2)//2)
            assert valley["passage"] <= cap
            even = reversible(n, [D(1)]*n, "even")
            assert show(even) == show(persistence(n, D(".5"), "even"))
            tests = [even, valley]
            for rho in ("0", "0.01", "0.1", "0.5"):
                tests.append(persistence(n, D(rho), "reversal "+rho))
            rows.append(dict(n=n, partition=base(n), separated=fmt(D(2**n)/base(n)),
                             release_rate=fmt(D(2**(n-1))/base(n)),
                             passive_equality=fmt(D(1)/2**n),
                             even_cap_rate=fmt(cap/base(n)),
                             barrier_ratio=fmt(s), smallest_rate_factor=fmt(min(rates)),
                             laws=[show(x) for x in tests],
                             replacement=[show(turnover(n, D(t))) for t in ("0", "0.01", "1")]))
        return dict(sizes=rows, populations=[show(population(m)) for m in (2, 16, 64, 256, 1024)])


def word_controls():
    # Couple a first and a later attempt at a level. On the matched
    # monotone path each changed order flips both records. With the
    # detached replay the second side ignores the event intervention.
    counts = []
    for n in range(1, 8):
        words = list(product(range(2), repeat=n))
        independent = live = replay = 0
        for w in words:
            independent += sum(w == v for v in words)
            for i in range(n):
                changed = w[:i] + (1-w[i],) + w[i+1:]
                def build(a, b):
                    arms = [[], []]
                    for pair in zip(a, b):
                        for arm, symbol in zip(arms, pair):
                            arm.extend((symbol, 1-symbol))
                    return tuple(tuple(arm[::2]) for arm in arms)
                live += build(changed, changed) == (changed, changed)
                replay += build(changed, w) == (changed, changed)
        assert independent == 2**n and live == n*2**n and not replay
        counts.append(dict(n=n, independent_pairs=4**n, agree=independent,
                           interventions=live, replay_both=replay))
    return counts


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    data = batch(55)
    assert data == batch(85)
    print(json.dumps(dict(**data, exact=exact_paths(), controls=word_controls()), indent=2))
