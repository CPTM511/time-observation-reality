"""Note 43. Spin conservation, frame-independent readings and repeated encounters."""
from fractions import Fraction as F
from math import comb
from itertools import combinations, product
from decimal import Decimal, localcontext
import json


def show(x):
    with localcontext() as context:
        context.prec = 48
        return format(Decimal(x.numerator)/Decimal(x.denominator), ".12f")


def mult(n, j):
    # Twice the spin is an integer.
    if n < j or (n-j) % 2:
        return 0
    m = (n-j)//2
    return comb(n, m)-(comb(n, m-1) if m else 0)


def choose(n, i):
    return comb(n, i) if 0 <= i <= n else 0


def ratio2(n, a, b, j):
    return F(choose(a, j)*choose(b, j), choose(n-b, j)*choose(n-a, j))


def verify_slices():
    out = []
    # Alternating products of pair differences span each harmonic level.
    for n, a, b in ((6, 2, 3), (8, 2, 5), (10, 6, 3), (10, 4, 6)):
        A = list(map(set, combinations(range(n), a)))
        B = list(map(set, combinations(range(n), b)))
        for j in range(min(a, b)+1):
            def h(x):
                value = 1
                for l in range(j):
                    value *= int(2*l in x)-int(2*l+1 in x)
                return value

            scale = (-1)**j*F(comb(b, j), comb(n-a, j))
            samples = {tuple(sorted(y)): h(y) for y in B}
            for x in A:
                total = sum(v for y, v in samples.items() if x.isdisjoint(y))
                assert F(total, comb(n-a, b)) == scale*h(x)
            aa = F(sum(h(x)**2 for x in A), len(A))
            bb = F(sum(h(y)**2 for y in B), len(B))
            assert scale**2*aa/bb == ratio2(n, a, b, j)
        out.append([n, a, b, len(A)*comb(n-a, b)])
    return out


def spins(n, a, b):
    # Count triples of spin irreducibles admitting a unique invariant vector.
    c = n-a-b
    pairs = {}
    for x, y in product(range(a % 2, a+1, 2), range(b % 2, b+1, 2)):
        w = sum(mult(c, z) for z in range(abs(x-y), x+y+1, 2))*mult(a, x)*mult(b, y)
        if w:
            pairs[x, y] = w
    assert sum(pairs.values()) == mult(n, 0)

    def avg(f):
        return F(sum(w*f(x, y) for (x, y), w in pairs.items()), mult(n, 0))

    def cas(x):
        return F(x*(x+2), 4)

    u, v = avg(lambda x, y: cas(x)), avg(lambda x, y: cas(y))
    ua, vb = avg(lambda x, y: cas(x)**2)-u**2, avg(lambda x, y: cas(y)**2)-v**2
    mixed = avg(lambda x, y: cas(x)*cas(y))
    r1 = (u+v-F(3*c*(n-c), 4*(n-1)))
    assert r1 >= 0 and r1**2/(4*u*v) == ratio2(n, a, b, 1)
    assert mixed > u*v and (mixed-u*v)**2/(ua*vb) == ratio2(n, a, b, 2)
    return [n, a, b, str(ratio2(n, a, b, 1)), str(ratio2(n, a, b, 2))]


def quartet():
    # Direct 16-dimensional real matrices and rational projectors.
    size = 16
    words = list(product(range(2), repeat=4))
    unit = [[F(i == j) for j in range(size)] for i in range(size)]

    def linear(*terms):
        return [[sum(c*m[i][j] for c, m in terms) for j in range(size)] for i in range(size)]

    def mul(a, b):
        return [[sum(u*v for u, v in zip(row, column) if u and v)
                 for column in zip(*b)] for row in a]

    def tr(a):
        return sum(a[i][i] for i in range(size))

    def exchange(i, j):
        matrix = []
        for w in words:
            row = list(w)
            row[i], row[j] = w[j], w[i]
            matrix.append(unit[words.index(tuple(row))])
        return matrix

    # For four spins J^2 is the sum over all transpositions in units hbar=1.
    jj = linear(*[(1, exchange(i, j)) for i, j in combinations(range(4), 2)])
    ev = (0, 2, 6)
    project = []
    for x in ev:
        mat = unit
        for y in ev:
            if x != y:
                mat = mul(mat, linear((F(1, x-y), jj), (F(-y, x-y), unit)))
        assert mul(mat, mat) == mat
        project.append(mat)
    assert [tr(mat) for mat in project] == [2, 9, 5]

    def pair(i):
        return [linear((F(1, 2), unit), (F(sign, 2), exchange(i, i+1))) for sign in (-1, 1)]

    swap = exchange(1, 2)
    local = [mul(left, right) for left, right in product(pair(0), pair(2))]
    out = []
    for pi in project:
        blocks = [mul(pi, x) for x in local]
        blocks = [x for x in blocks if tr(x)]
        rows = []
        for x in blocks:
            turned = mul(mul(swap, x), swap)
            # Cross terms have zero diagonal trace in the input block basis.
            probs = [F(2, 3)*tr(mul(y, turned))/tr(x)+F(x == y, 3) for y in blocks]
            assert sum(probs) == 1
            rows.append([str(p) for p in probs])
        out.append(rows)
    return out


def local_counts(lengths):
    # Integer frequencies in the three-state spin-one chain.
    # First reading is unconditioned and has equal weights on ST, TS, TT.
    # The final certification asks for ST at tick L+1.
    states = [(1, 1, 1)]
    result = {}
    for ell in range(max(lengths)+1):
        if ell in lengths:
            threshold = (5*ell+11)//12
            good = F(sum(comb(ell, i) for i in range(threshold, ell+1)), 2**ell)
            other = F(sum(a for a, _, _ in states[threshold:]), 3*6**ell)
            result[ell] = (threshold, good, other)
        steps = [[0, 0, 0] for _ in range(len(states)+1)]
        for count, (a, b, c) in enumerate(states):
            for label, (value, row) in enumerate(zip((a, b, c), ((3, 1, 2), (1, 3, 2), (2, 2, 2)))):
                target = steps[count+int(label == 0)]
                for i in range(3):
                    target[i] += value*row[i]
        states = steps
        assert sum(sum(row) for row in states) == 3*6**(ell+1)
    return result


def monitoring(n, counts, product_state=False):
    # Probability of one pair-label block within each quartet sector.
    if product_state:
        d = [F(2*j+1, 16) for j in range(3)]
        one = F(1, 4)
    else:
        d = [F(mult(n-4, 2*j), mult(n, 0)) for j in range(3)]
        one = F(mult(n-2, 0), mult(n, 0))
    assert 2*d[0]+3*d[1]+d[2] == 1
    assert d[0]+d[1] == one
    out = []
    for length, (threshold, good, other) in counts.items():
        true = d[0]*good
        false = 3*d[1]*other
        out.append(dict(L=length, threshold=threshold, accept=show(true+false),
                        both=show(true), false=show(false),
                        precision=show(true/(true+false)), retained=show(good)))
    return dict(n=n, weights=[str(2*d[0]), str(3*d[1]), str(d[2])],
                solo=str(d[0]/one), table=out)


def run():
    counts = local_counts([0, 12, 48, 96, 192, 384, 768])
    return dict(slices=verify_slices(),
                spins=[spins(*sizes) for sizes in ((4, 2, 2), (6, 2, 2), (8, 3, 4),
                       (10, 6, 3), (12, 3, 3), (24, 4, 5), (100, 2, 2), (100, 10, 10),
                       (100, 36, 64), (120, 40, 40), (120, 12, 12))],
                transitions=quartet(),
                monitoring=monitoring(100, counts),
                unrestricted=monitoring(100, counts, product_state=True))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps(run(), indent=2))
