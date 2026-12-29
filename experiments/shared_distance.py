"""Note 36. Reversible scattering, two distant records and ordering by local views."""
from fractions import Fraction as Q
from itertools import product
import json

from flint import arb, ctx


# A vacancy has phase -1 and identical ports. Occupied cells have a binary phase.
STATES = [(i, i, -1) for i in range(2)] + list(product(range(2), repeat=3))


def gate(left, right, live=True):
    l, a, u = left
    b, r, v = right
    defect = a ^ b
    if u < 0 and v < 0:
        return left, right
    if v < 0:
        return (l, l, -1), (l ^ defect, r, u)
    if u < 0:
        return (l, r ^ defect, v), (r, r, -1)
    if not live:
        return left, right
    x = u ^ v
    return (l, x, a ^ v), (x ^ defect, r, v)


def occupied(cell):
    return cell[-1] >= 0


def layer(row, start, live=True):
    out = list(row)
    for i in range(start, len(row), 2):
        j = (i+1) % len(row)
        out[i], out[j] = gate(row[i], row[j], live)
    return tuple(out)


def charges(row):
    return (sum(map(occupied, row)), tuple(a[1] ^ b[0] for a, b in zip(row, row[1:]+row[:1])))


def inverse_checks():
    stats = []
    for live in [True, False]:
        collisions = changed = 0
        for l, r in product(STATES, repeat=2):
            a, b = gate(l, r, live)
            assert a in STATES and b in STATES and gate(a, b, live) == (l, r)
            assert a[0] == l[0] and b[1] == r[1] and a[1] ^ b[0] == l[1] ^ r[0]
            assert occupied(a) == occupied(r) and occupied(b) == occupied(l)
            if occupied(l) and occupied(r):
                collisions += 1
                c, d = gate((l[0], l[1], 1-l[2]), r, live)
                changed += (a[1] != c[1] and b[0] != d[0])
                if live:
                    assert (a[1], c[1], a[2], b[2]) == (l[2] ^ r[2], 1-a[1], c[2], d[2])
        count = 0
        for row in product(STATES, repeat=4):
            for start in (0, 1):
                out = layer(layer(row, start, live), 1-start, live)
                assert charges(out) == charges(row)
                assert layer(layer(out, 1-start, live), start, live) == row
                count += 1
        stats.append(dict(live=live, gates=len(STATES)**2, collisions=collisions,
                          both_changed=changed, reversed=count))
    return stats


def flight(a, b, seed, kind):
    # Set approaching trajectories on the layer just before the birth at (0,1).
    n = 8*(a+b+2)
    h = n//2
    row = [STATES[(7*i+i//3+seed) % 10] for i in range(n)]
    for i in range(1, a+1):
        row[h-2*i] = STATES[(i+seed) % 2 + 2*(i == a)]
    for j in range(1, b+1):
        row[h+1+2*j] = STATES[(j+seed) % 2 + 2*(j == b)]
    row[h] = (0, seed % 2, 0)
    row[h+1] = (seed//2, 1, seed % 2)
    if kind == "clean":
        # Fill each gap with one sign, including the periodic seam.
        prev = max(i for i, x in enumerate(row) if occupied(x))
        for k in range(prev+1, n+prev+1):
            j = k % n
            c = row[(j-1) % n][1]
            row[j] = (c, row[j][1], row[j][2]) if occupied(row[j]) else (c, c, -1)
    defects = charges(row)[1]
    if kind == "clean":
        assert not any(defects)
    # A local intervention varies exactly one incoming phase at birth.
    movie = []
    for bit in (0, 1):
        x = row[:]
        x[h] = x[h][:2]+(bit,)
        x = layer(x, 0)
        movie.append(x)
    ids = list(range(n))
    ids[h], ids[h+1] = ids[h+1], ids[h]
    i, j = h, h+1
    distances = []
    counts = [0]*6
    for t in range(a+b):
        if t:
            for k in range(t % 2, n, 2):
                l = (k+1) % n
                ids[k], ids[l] = ids[l], ids[k]
            before = movie[0]
            def follow(z):
                adj = z+1 if z % 2 == t % 2 else z-1
                return z if occupied(before[adj]) else adj
            i, j = follow(i), follow(j)
            movie = [layer(x, t % 2) for x in movie]
        assert i == h+max(-t, 1+t-2*a) and j == h+min(t+1, 2*b-t)
        assert j > i and not any(occupied(z) for z in movie[0][i+1:j])
        assert (ids[i] != h+1) == (t >= a) and (ids[j] != h) == (t >= b)
        assert (ids[i] not in (h, h+1) and ids[j] not in (h, h+1)) == (t >= max(a, b))
        for bit, x in enumerate(movie):
            assert charges(x)[1] == defects
            for pos, port in ((i, 1), (j, 0)):
                parity = sum(defects[min(pos, h):max(pos, h)]) % 2
                assert x[pos][port] == bit ^ (seed % 2) ^ parity
        assert movie[0][i][1] != movie[1][i][1] and movie[0][j][0] != movie[1][j][0]
        if t >= max(a, b):
            # Locate the nearest outward-going free rays, using only each side.
            u = next(z for z in range(1, n, 2) if occupied(movie[0][i-z]))
            v = next(z for z in range(1, n, 2) if occupied(movie[0][j+z]))
            assert (u, v) == (2*(t-a)+1, 2*(t-b)+1)
        distances.append(j-i)
        for g in range(1, 7):
            counts[g-1] += max(0, j-i-g+1)
    assert j == i+1 and (a+b) % 2 == i % 2
    assert counts[0] == 2*a*b and max(distances[max(a, b):]) == 2*min(a, b)-1
    return distances, counts


def trajectories():
    count = gates = 0
    chosen = []
    for a, b in product(range(1, 9), repeat=2):
        for seed, kind in product(range(4), ["rough", "clean"]):
            seq, sums = flight(a, b, seed, kind)
            count += 1
            gates += len(seq)
        if (a, b) in [(1, 1), (3, 6), (5, 5), (8, 3)]:
            chosen.append(dict(a=a, b=b, distances=seq, sums=sums))
    return dict(paired_movies=count, paired_cuts=gates, examples=chosen)


def fmt(z, places=13):
    # Require that the entire ball rounds to one value.
    k = (z*10**places+arb(1)/2).floor().unique_fmpz()
    assert k is not None, z
    a, b = divmod(int(k), 10**places)
    return f"{a}.{str(b).zfill(places)}"


def fixed(m, q, ratio):
    p = 1-q
    f = 4*(m-1)
    odds = arb(f).sqrt() if ratio == "1/2" else arb(f)**int(ratio)
    k = (odds-1)/(odds+1)

    def z(r):
        return r**(m-1)*(m-(m+1)*r+r**(m+1))/(1-r)**2

    def geom(r):
        return (1-r**m)/(1-r)

    norm = z(q)
    a = q**(m-1)*(geom(k*k)-q*geom(q*k*k))/(p*norm)
    b = z(q*k*k)/norm
    left, right = (1+a)/2, (1+k*a)/2
    score = (1+(1+k)*a+k*b)/4
    assert 1/4 < score < right < left < 1
    return dict(ratio=ratio, defect=fmt(1/(odds+1)), left=fmt(left),
                right=fmt(right), both=fmt(score), all_births=fmt(score*p*p*q**(2*m-2)*norm))


def row(m):
    p = 1/arb(m)
    q = 1-p
    reach = q**(2*m-2)
    clock = q**(3*m-3)*(p+q**(m+1))
    tie = p/(2-p)
    # The optimal threshold has q**j nearest 1/2.
    j = int(((1/(1+q)).log()/q.log()).ceil().unique_fmpz())
    u = q**j
    both = 2*u*(1-u)/(1-tie)
    assert u*(1+q) <= 1 and q**(j-1)*(1+q) > 1
    return dict(m=m, distance=2*m-1, reach=fmt(reach), density=fmt(p*p*reach/2, 17),
                fixed=fmt(clock), inbound=fmt(reach/(2*(2-p))),
                tie=fmt(tie), threshold=j, joint=fmt(both), individual=fmt((1+both)/2),
                reads=[fixed(m, q, r) for r in ["1/2", "1", "2"]])


def numbers(precision):
    ctx.prec = precision
    e = arb(1).exp()
    a = e*(1-1/e)**2/2
    b = (1+1/e**2)/4
    return dict(rows=[row(m) for m in (2, 4, 8, 16, 64, 256, 1024, 4096)],
                limits=dict(reach=fmt(1/e**2), density_times_m2=fmt(1/(2*e**2)),
                            fixed=fmt(1/e**4), critical=fmt((1+2*a+b)/4)))


def gapped():
    # Break each excursion into growth, a plateau and contraction.
    out = []
    for p in (Q(1, 2), Q(1, 3), Q(1, 7)):
        q = 1-p
        values = []
        for g in range(1, 11):
            # Average the number of cuts at distance g. The odd widths occur
            # twice. Each even width appears for the difference of arrival times.
            j, k = (g+2)//2, (g+1)//2
            r = q*q
            rise = 2*r**(j-1)*((2*j-g)/(1-r)+2*r/(1-r)**2)
            flat = 2*q*r**(k-1)*((2*k+1-g)/(1-r)+2*r/(1-r)**2)
            area = rise+flat
            assert p*p*area/2 == q**(g-1)
            values.append(str(area))
        out.append(dict(p=str(p), expected_areas=values))
    return out


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    values = numbers(192)
    assert values == numbers(288)
    print(json.dumps(dict(gates=inverse_checks(), flights=trajectories(),
                          gapped=gapped(), **values), indent=2))
