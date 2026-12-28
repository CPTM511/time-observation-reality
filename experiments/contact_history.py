"""A common activation in a reversible network. Note 33.
Integer embedded chains, Arb enclosures, exhaustive order and intervention tests.
Run with assertions enabled. No empirical data or random samples.
"""
import json
from itertools import combinations, permutations, product
from math import comb, factorial, prod
from flint import arb, ctx


def rounded(x, digits=12):
    """Require one common nearest grid value over the entire enclosure."""
    v = (x*10**digits + arb(1)/2).floor().unique_fmpz()
    assert v is not None, (x, digits)
    v = int(v)
    a, b = divmod(abs(v), 10**digits)
    return ("-" if v < 0 else "")+str(a)+"."+str(b).zfill(digits)


def outward(x, upper=False):
    k = (x*10**12).ceil() if upper else (x*10**12).floor()
    val = k.unique_fmpz()
    assert val is not None
    return rounded(arb(val)/10**12)


def curve(k):
    t = 1/k
    return 1-t*t.exp()*t.expint(1)


def limit(x):
    return curve((2*x).exp()/2)


def middle():
    a, b = arb(0), arb(1)
    for _ in range(100):
        t = (a+b)/2
        if limit(t) < arb("0.5"):
            a = t
        else:
            assert limit(t) > arb("0.5")
            b = t
    return a.union(b)


def bounds(n, c):
    k = ((2*c).exp()-1)/(2*n)
    shift = 4*(3*c).exp()/(3*n*n)
    v = curve(k)
    return v-2*shift, v+shift


def embedded(n, steps):
    """Surviving mass after each proposal, denominator n**(2*j).
    Keep a and b sorted. All numerators and transition weights are integers.
    """
    live = {(1, 1): 1}
    weights = [1]
    for _ in range(steps):
        after = {}
        for (a, b), w in live.items():
            rest = n-a-b
            stay = n*n-3*((a+b)*rest+a*b)
            assert stay >= 0
            after[a, b] = after.get((a, b), 0)+stay*w
            if rest:
                x = (a+1, b) if a < b else (a, b+1)
                after[x] = after.get(x, 0)+3*a*rest*w
                after[a, b+1] = after.get((a, b+1), 0)+3*b*rest*w
        live = after
        weights.append(sum(live.values()))
    return weights


def finite(n, cs):
    means = [c*n/3 for c in cs]
    steps = int(2*max(float(v) for v in means)+105)
    masses = embedded(n, steps)
    out = []
    for c, t in zip(cs, means):
        # Probability that the cones have not yet met.
        weight = (-t).exp()
        survive = arb(0)
        for j, num in enumerate(masses):
            survive += weight*num/n**(2*j)
            weight *= t/(j+1)
        # Remainder of the Poisson sum bounded by geometric comparison.
        assert t < steps+2
        tail = weight/(1-t/(steps+2))
        assert tail < arb("1e-22")
        hit = (1-survive-tail).union(1-survive)
        lo, hi = bounds(n, c)
        assert lo <= hit <= hi
        out.append(rounded(hit))
    return dict(n=n, contacts=[rounded(c) for c in cs],
                shared=out, uniformization_steps=steps)


def cone_union(sequence):
    """Increasing transformed age order. Return first joint edge or None."""
    left, right = {0}, {1}
    for i, j in sequence:
        a = i in left or j in left
        b = i in right or j in right
        if a and b:
            return (i, j)
        if a:
            left.update((i, j))
        if b:
            right.update((i, j))
    return None


def all_orders():
    out = []
    for n in range(2, 10):
        # A chain and a cycle with identical root positions.
        spine = [0]+list(range(2, n))+[1]
        path = list(zip(spine, spine[1:]))
        hits = sum(cone_union(word) is not None for word in permutations(path))
        assert hits == 2**(n-2)
        out.append(dict(n=n, valid=hits, total=factorial(n-1)))
    for n in range(3, 25):
        for step in (1, -1):
            for p in range(n):
                edges = [((p+step*i) % n, (p+step*(i+1)) % n) for i in range(n)]
                for other in range(1, n):
                    # Interchange site names to test every separation.
                    z = list(range(n))
                    z[1], z[other] = z[other], z[1]
                    assert cone_union([(z[a], z[b]) for a, b in edges]) is not None
    return out


def exact_contacts():
    rows = []
    for n in range(2, 6):
        edges = list(combinations(range(n), 2))
        hits = []
        for k in range(6):
            hits.append(sum(cone_union(seq) is not None for seq in product(edges, repeat=k)))
        rows.append(dict(n=n, ordered_hits=hits))
    return rows


def gate_test():
    # Input order is (left reader, u, v, right reader).
    def action(bits, which, mark, forward, coupled):
        l, u, v, r = bits
        if which == "M":
            if forward:
                v ^= u
                u ^= mark
                v ^= mark
            else:
                u ^= mark
                v ^= mark
                v ^= u
        if coupled and which == "L":
            l ^= u
        if coupled and which == "R":
            r ^= v
        return (l, u, v, r)

    rows = []
    for coupled in (False, True):
        for seq in permutations("LMR"):
            changed = 0
            tables = [set(), set()]
            for bits in product(range(2), repeat=4):
                readings = []
                for b in (0, 1):
                    z = bits
                    for edge in seq:
                        z = action(z, edge, b, True, coupled)
                    tables[b].add(z)
                    readings.append((z[0], z[3]))
                    for edge in reversed(seq):
                        z = action(z, edge, b, False, coupled)
                    assert z == bits
                changed += int(all(x != y for x, y in zip(*readings)))
            assert len(tables[0]) == 16 and tables[0] == tables[1]
            assert changed == (16 if coupled and seq[0] == "M" else 0)
            rows.append(dict(relay=coupled, order="".join(seq), both_changed=changed))
    return rows


def flags(x):
    h = arb(1)/2
    q = (-h).exp()
    p, p1, p2 = limit(x), limit(x-h/2), limit(x-h)
    # A bit denotes the absence of fast contacts. Cells 00, 01, 10 and 11.
    weights = [(1-q)**2, q*(1-q), q*(1-q), q*q]
    yes = [p-2*q*p1+q*q*p2, q*p1-q*q*p2, q*p1-q*q*p2, q*q*p2]
    no = [w-z for w, z in zip(weights, yes)]
    def score(a, b):
        total = arb(0)
        for k in range(4):
            if a[k//2] == b[k % 2]:
                total += (yes if a[k//2] else no)[k]
        return total
    rules = list(product(range(2), repeat=2))
    scores = [rounded(score(a, b)) for a in rules for b in rules]
    assert max(map(float, scores)) == .5
    assert all(t > 0 for t in yes+no)
    return dict(h=rounded(h), neither_fast_probability=rounded(q*q),
                one_absent_hit=rounded(p1), both_absent_hit=rounded(p2),
                single=rounded(p+q*(1-2*p1)), pooled_or=rounded(p+q*q*(1-2*p2)),
                both=rounded(score((1, 0), (1, 0))),
                true_cells=list(map(rounded, yes)), false_cells=list(map(rounded, no)),
                joint_scores=scores)


def falling(n, k):
    return prod(range(n-k+1, n+1))


def trees(n, c, k, r):
    """Sample a snapshot, then r of its isolated k-vertex trees without replacement.
    No opportunity is scored when fewer than r exist. Also bound conditional sampling.
    """
    def moment(j):
        v = j*k
        return (falling(n, v)*(arb(k**(k-2))/factorial(k))**j
                *(c/n)**(j*(k-1))*(-c*v*(2*n-v-1)/(2*n)).exp())

    mean = moment(r)
    second = sum(comb(r, i)**2*factorial(i)*moment(2*r-i) for i in range(r+1))
    cv2 = second/mean**2-1
    deviation = cv2.sqrt()
    # The chance that a snapshot has at least r objects by Cauchy-Schwarz.
    enough = 1/(1+cv2)
    # Union bound over all births, allowing the past to include deleted links.
    coeff = arb((n-1)*k**r*factorial(r+1))/(2*r*falling(n, r))
    a, b = r*(k-1), r*c
    assert coeff < 1 and b > a
    t = -coeff.log()/b
    upper = (-a*t).exp()+coeff*a*(((b-a)*t).exp()-1)/(b-a)
    # p <= upper + deviation*sqrt(p) by Cauchy-Schwarz.
    adjusted = ((deviation+(cv2+4*upper).sqrt())/2)**2
    assert 0 < upper < adjusted < enough < 1
    return dict(k=k, r=r, mean=rounded(moment(1)), enough_floor=outward(enough),
                planted_cap=outward(upper, True), relative_sd_cap=outward(deviation, True),
                conditional_cap=outward(adjusted/enough, True),
                limit=rounded(arb(-4*(r-1)*(k-1)).exp()),
                frontier=rounded(arb(-k*(r-1)*(k-1)).exp()))


def component_counts():
    """Enumerate simple graphs to check the coefficients of the Poisson count.
    Columns count marked ordered tuples, grouped by total edge count.
    """
    n = 6
    edges = list(combinations(range(n), 2))
    rows = {(k, j): [0]*(len(edges)+1) for k in (2, 3) for j in range(1, n//k+1)}
    for mask in range(1 << len(edges)):
        groups = [{i} for i in range(n)]
        used = [e for t, e in enumerate(edges) if mask >> t & 1]
        for u, v in used:
            g = groups[u] | groups[v]
            for i in g:
                groups[i] = g
        count = {2: 0, 3: 0}
        for i, g in enumerate(groups):
            k = len(g)
            if i == min(g) and k in count and sum(u in g for u, _ in used) == k-1:
                count[k] += 1
        for (k, j), row in rows.items():
            row[len(used)] += falling(count[k], j)
    out = []
    for (k, j), row in rows.items():
        occupied = j*(k-1)
        rest = comb(n-k*j, 2)
        factor = falling(n, k*j)*k**((k-2)*j)//factorial(k)**j
        assert row == [factor*comb(rest, t-occupied) if t >= occupied else 0
                       for t in range(len(row))]
        out.append(dict(k=k, j=j, counts=row))
    return out



def checks(digits):
    ctx.prec = digits
    x = middle()
    half = arb("0.5")
    small = [finite(n, [arb(n).log()/2 + shift for shift in (arb(0), x)])
             for n in (4, 8, 16, 32, 64)]
    large = []
    for n in (10**6, 10**9, 10**12):
        c = arb(n).log()/2 + x
        lo, hi = bounds(n, c)
        u, v = bounds(n, c-half)
        # Fast contacts have mean life 1 and slow ones c^4.
        delta = (half+3*c.log())/c**3
        neither = (-(2*n-3)*half/n).exp()
        guarantee = lo+neither*(1-2*(v+2*delta))
        assert guarantee > hi and guarantee > 1-lo
        large.append(dict(n=n, c=rounded(c), lower=outward(lo), upper=outward(hi, True),
                          ratio=rounded(c**4), fast_absence_hit_cap=outward(v+2*delta, True),
                          pooled_or_floor=outward(guarantee)))
    n, c = 10**9, arb(6)
    a = (-arb("0.99")*c).exp()
    b = (-c/2).exp()
    # For k larger than n/100, enlarge the tail by starting at 100.
    r, s = c*arb(1).exp()*a, c*arb(1).exp()*b
    assert 0 < r < 1 and 0 < s < 1 and 100 < n//100
    miss = 2*(a/(1-r)+b*s**99/(1-s))
    sparse = dict(n=n, c=6, connected_floor=outward(1-miss),
                  fork_cap=outward(((2*c).exp()-1)/(2*n), True))
    grid = [dict(offset=rounded(arb(i)/8), probability=rounded(limit(arb(i)/8)))
            for i in range(-16, 17)]
    size = 10**12
    tests = [trees(size, arb(size).log()/4, k, r) for k in (2, 3) for r in (2, 3, 4)]
    return dict(median_offset=rounded(x), limit=grid, small=small, large=large,
                objects=dict(n=size, degree_scale="ln(n)/4", cases=tests),
                flags=flags(x), sparse=sparse)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    data = checks(192)
    assert data == checks(256)
    print(json.dumps(dict(**data, paths=all_orders(), contacts=exact_contacts(),
                          components=component_counts(), interventions=gate_test()), indent=2))
