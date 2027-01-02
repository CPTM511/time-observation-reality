"""Note 51. Exact finite heaps, absorption tests and outward-rounded bounds."""
from fractions import Fraction as F
from itertools import permutations, product
from math import comb
import json
from flint import arb, ctx


def push(h, i):
    return h[:i]+(h[i]+(i,), h[i+1]+(i,))+h[i+2:]


def pops(h):
    for i in range(len(h)-1):
        if h[i] and h[i+1] and h[i][-1] == h[i+1][-1] == i:
            yield h[:i]+(h[i][:-1], h[i+1][:-1])+h[i+2:]


def pasts(h, bond):
    # Name both ends of a contact by edge and local occurrence number.
    pred = {}
    tips = []
    for stack in h:
        counts = {}
        prev = None
        for i in stack:
            counts[i] = counts.get(i, 0)+1
            v = (i, counts[i])
            pred.setdefault(v, set())
            if prev is not None:
                pred[v].add(prev)
            prev = v
        tips.append(prev)

    def below(v):
        if v is None:
            return set()
        return {v}.union(*(below(p) for p in pred[v]))
    earlier = h[bond].count(bond)-1
    suffix = len(pred)-len(below((bond, earlier))) if earlier > 0 else len(pred)
    return [below(v) for v in tips], suffix


def census(n, stop=7):
    layer = {((),)*n}
    rows = []
    for m in range(stop+1):
        yes = volume = tops = outside = 0
        nxt = set()
        for h in layer:
            d, suffix = pasts(h, (n-2)//2)
            outside += suffix
            assert d[0] & d[-1] == set.intersection(*d)
            assert len(set.union(*d)) == m
            yes += bool(d[0] & d[-1])
            volume += len(d[0] & d[-1])
            tops += len(list(pops(h)))
            if m < stop:
                for i in range(n-1):
                    child = push(h, i)
                    assert h in pops(child)
                    nxt.add(child)
        rows.append([len(layer), yes, volume, tops, outside])
        layer = nxt
    return rows


def additions(h):
    # A surviving descendant covers a contiguous interval.
    return [push(h, i) for i in range(len(h)-1) if h[i] or h[i+1]]


def cones(stop=8):
    layer = {push(((),)*(2*stop+2), stop)}
    rows = []
    for m in range(1, stop+1):
        nxt = set()
        moves = 0
        for h in layer:
            children = additions(h)
            moves += len(children)
            if m < stop:
                nxt.update(children)
        assert len(layer) == comb(2*m, m)//2
        assert moves == (4**m+comb(2*m, m))//2
        rows.append([len(layer), moves])
        layer = nxt
    return rows


def absorption(cap, n=5):
    """On edge 1, stop when site n is reached or volume cap is reached."""
    root = push(((),)*n, 0)
    states, where = [root], {root: 0}
    for h in states:
        if sum(map(len, h)) < 2*(cap-1):
            for k in additions(h):
                if not k[-1] and k not in where:
                    where[k] = len(states)
                    states.append(k)
    count = len(states)
    a = [[F(0)]*(count+2) for _ in states]
    for i, h in enumerate(states):
        for moves, rate in [(additions(h), 1), (pops(h), 4)]:
            for k in moves:
                a[i][i] += rate
                if k in where:
                    a[i][where[k]] -= rate
                elif k[-1]:
                    a[i][-2] += rate
                    a[i][-1] += rate
                elif any(k):
                    assert sum(map(len, k)) == 2*cap
                    a[i][-1] += rate
                else:
                    assert h == root
    for i in reversed(range(count)):
        b = a[i][i]
        for j in range(i):
            if a[j][i]:
                c = a[j][i]/b
                a[j] = [x-c*y for x, y in zip(a[j], a[i])]
    return [cap, count, *(str(y/a[0][0]) for y in a[0][-2:])]


def round_out(x, places, upper):
    y = x * 10**places
    v = int((y.ceil() if upper else y.floor()).unique_fmpz())
    assert v >= 0
    return f"{v//10**places}.{v%10**places:0{places}d}"


def reach(n, width):
    r = (n-1)//2-width
    m = int((r*r/(4*arb(n).log())).floor().unique_fmpz())
    assert m > r > 0
    u = arb(r)/m
    c = 1/(arb.pi()/(n+1)).cos()**2
    bulk = c**m/m
    side = (c/(1-u*u))**m*(1-u)/(2*u)*((1-u)/(1+u))**r
    p = bulk+side
    return dict(sites=n, end_width=width, r=r, cutoff=m,
                volume_upper=round_out(bulk, 25, True),
                extent_upper=round_out(side, 25, True),
                probability_upper=round_out(p, 23, True),
                rate_upper=round_out(p*(n-1)*c/4, 20, True))


def inspection(n, width):
    assert n % width == 0
    harmonic = arb(n+1).digamma()+arb.const_euler()
    p = 2*(harmonic-1)/((n-1)*(n+2))
    d = (n+1)**3
    eps = F(1, 10**18*d)
    k = 15*10**12*d
    rank, duration, bins = 1024, 256, 2**192
    missing = d/(2*arb.pi()**2)
    expected_upper = int(1/eps)-1+missing
    mask = F((n//width)*(width+1), 2**width)
    small = arb(k)/eps.denominator
    suffix = ((n-1)*(2*rank)*(2*missing+1)+n//2)/k
    tie = expected_upper/bins
    churn = (n-1)*arb(3*duration//2).exp()/2**rank
    err = small+suffix+tie+arb(str(mask))+churn
    assert 1-arb(1)/eps.denominator > 1-(arb.pi()/(n+1)).sin()**2
    return dict(sites=n, block=width, blocks=n//width, rank=rank, duration=duration,
                quarter_common_upper=round_out(p, 24, True),
                quarter_conditional_mean_floor=int((1/(3*p)).floor().unique_fmpz()),
                tuned_gap=str(eps), cutoff=k, mean_volume_lower=int(1/eps)-1,
                uncovered_upper=str(mask), priority_bins=bins,
                small_upper=str(k*eps),
                suffix_upper=round_out(suffix, 24, True),
                tie_upper=round_out(tie, 30, True), churn_below_1e_minus_130=bool(churn < arb('1e-130')),
                joint_success_lower=round_out(1-err, 15, False))


def interventions():
    """Five contacts in the figure. Break predecessor ties in favor of the left."""
    def read(order, marks):
        tips = [None]*5
        for i, edge in enumerate((1, 2, 1, 0, 3)):
            sources = [p for p in tips[edge:edge+2] if p is not None]
            pair = (None if not sources else sources[0][0], i)
            report = min([pair]+[p[1] for p in sources], key=lambda v: order[v[1]])
            tips[edge] = tips[edge+1] = (i, report)
        return [(tip[1], tuple(None if k is None else marks[k] for k in tip[1]))
                for tip in (tips[0], tips[-1])]

    selected = changed = control = 0
    for order in permutations(range(5)):
        if order[1] != 0:
            continue
        for marks in product(range(2), repeat=5):
            before = read(order, marks)
            assert before == [((0, 1), marks[:2])]*2
            selected += 1
            for coupled in (True, False):
                trial = list(marks)
                trial[1] ^= int(coupled)
                both = all(old != new for old, new in zip(before, read(order, trial)))
                if coupled:
                    changed += both
                else:
                    control += both
    return dict(selected=selected, responses=[changed, control],
                detached_successes=[sum(all(y^x == x for y in stores)
                                    for x in range(4) for stores in product(range(4), repeat=k))
                                    for k in range(1, 5)])


def main():
    ctx.prec = 200
    d = dict(heap_columns=["states", "shared", "common_count", "maximal_count", "outside_second_on_middle_bond"],
             heaps={str(n): census(n) for n in range(2, 7)},
             cone_columns=["states", "growth_choices"], cones=cones(),
             absorption_columns=["cap", "transient", "lower", "upper"],
             five_sites_edge_one_quarter=[absorption(c) for c in range(4, 8)],
             inspection=inspection(10**6, 64),
             fresh=[reach(n, 1) for n in (256, 1000, 10000, 10**6)]+[reach(10**6, 64)])
    d["intervention"] = interventions()
    inspect = d["inspection"]
    arrivals = inspect["duration"]*F(d["fresh"][-1]["rate_upper"])
    d["same_interval"] = dict(arrivals_upper=str(arrivals),
                              persistence_without_first_arrival_lower=str(
                                  F(inspect["joint_success_lower"])-arrivals))
    print(json.dumps(d, indent=2))


if __name__ == "__main__":
    main()
