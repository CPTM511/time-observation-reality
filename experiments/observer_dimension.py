"""Reproducible tests of a common response law for heat, force and local records."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb, log2
import json


def solve(matrix, target):
    """Gaussian elimination for one or more columns, over the rationals."""
    n = len(matrix)
    a = [list(map(F, row+rhs)) for row, rhs in zip(matrix, target)]
    for i in range(n):
        pivot = a[i][i]
        assert pivot
        a[i] = [v/pivot for v in a[i]]
        for j in range(n):
            if i != j and a[j][i]:
                f = a[j][i]
                a[j] = [v-f*w for v, w in zip(a[j], a[i])]
    return [row[n:] for row in a]


def inverse(matrix):
    return solve(matrix, [[int(i == j) for i in range(len(matrix))]
                          for j in range(len(matrix))])


def submatrix(m, ids):
    return [[m[i][j] for j in ids] for i in ids]


def quadratic(x, a):
    return sum(x[i]*a[i][j]*x[j] for i in range(len(x)) for j in range(len(x)))


def grounded(n, links, drains):
    a = [[0]*n for _ in range(n)]
    for i, j, w in links:
        a[i][i] += w
        a[j][j] += w
        a[i][j] -= w
        a[j][i] -= w
    for i, w in drains:
        a[i][i] += w
    return a


def networks():
    yield "path", 0, grounded(9, [(i, i+1, 1) for i in range(8)], [(8, 1)])
    yield "branch", 0, grounded(11, [((i-1)//2, i, i % 3+1) for i in range(1, 11)],
                                [(i, 1) for i in range(5, 11)])
    yield "cycle", 0, grounded(9, [(i, (i+1) % 9, 1+i % 4) for i in range(9)], [(3, 1), (7, 3)])
    yield "cube", 0, grounded(8, [(i, i ^ b, 1) for i in range(8) for b in (1, 2, 4)
                                  if i < i ^ b], [(7, 1)])
    edges = [(i, i+1, 1) for i in range(9) if i % 3 < 2]+[(i, i+3, 1) for i in range(6)]
    yield "square", 4, grounded(9, edges, [(i, 4-sum(i in e[:2] for e in edges)) for i in range(9)])
    yield "intersecting circuits", 1, grounded(10, [(i, (i+1) % 10, 1) for i in range(10)]
        + [(1, 5, 2), (2, 6, 1), (0, 8, 2), (3, 5, 3)], [(5, 1), (9, 2)])


def frequency_response(a, omega, step):
    # R = (L + cI + i sI)^-1. The sampled model takes c+i s =
    # (exp(i angle)-1)/step, with tan(angle/2) = omega.
    if step:
        c = -2*omega**2/(1+omega**2)/step
        s = 2*omega/(1+omega**2)/step
    else:
        c, s = F(0), omega
    idx = range(len(a))
    b = inverse([[sum(a[i][k]*a[k][j] for k in idx) + 2*c*a[i][j]
                  + (i == j)*(c*c+s*s) for j in idx] for i in idx])
    spectrum = [[sum(a[i][k]*b[k][j] for k in idx) for j in idx] for i in idx]
    real = [[spectrum[i][j]+c*b[i][j] for j in idx] for i in idx]
    return real, [[-s*v for v in row] for row in b], spectrum


def boundary_tests():
    samples = [F(0), F(1, 8), F(1, 2), F(1), F(2), F(8)]
    rows = []
    for name, o, a in networks():
        idx = range(len(a))
        step = F(1, 2*max(a[i][i] for i in idx))
        responses = [frequency_response(a, w, z) for z in (0, step) for w in samples]
        g = inverse(a)
        assert g == responses[0][0]
        inside = {o}
        while len(inside) < len(a):
            d, e = sorted(inside), sorted(set(idx)-inside)
            gd = inverse(submatrix(a, d))
            gap = g[o][o]-gd[d.index(o)][d.index(o)]
            h = [-sum(a[i][j]*gd[d.index(j)][d.index(o)] for j in d) for i in e]
            assert gap > 0 and min(h) >= 0
            assert quadratic(h, submatrix(g, e)) == gap
            gains = []
            for real, imag, spectrum in responses:
                precision = inverse(submatrix(spectrum, e))
                gain = sum(quadratic([mat[i][o] for i in e], precision) for mat in (real, imag))
                assert 0 <= gain <= gap
                gains.append(gain/gap)
            assert gains[0] == gains[len(samples)] == 1
            rows.append(dict(graph=name, hidden=d, source=o, tail=str(gap),
                             step=str(step), continuous=[round(float(x), 12) for x in gains[:len(samples)]],
                             discrete=[round(float(x), 12) for x in gains[len(samples):]]))
            inside |= {i for i in e if any(a[i][j] for j in d)}
    return dict(frequencies=[str(x) for x in samples], samples=2*len(rows)*len(samples), cuts=rows)


def shell(d, order):
    # Dimensionless ratios for a doubled radius with the same source profile.
    power = d+2*order
    return dict(dimension=d, degree=order, static_ratio=str(F(2)**(4-power)),
                response_gap_ratio=str(F(2)**(2-power)), stable_orbit=(d < 4))


def finite_path_cost(n):
    # Exact finite-chain check of the trade-off, first n links on a path.
    a = grounded(n, [(j, j+1, 1) for j in range(n-1)], [(n-1, 1)])
    g = inverse(a)
    assert g[0][0] == n
    return [int(g[0][0]-inverse(submatrix(a, range(m)))[0][0]) for m in range(1, n)]


def binary_entropy(x):
    p = float(x)
    return -p*log2(p)-(1-p)*log2(1-p) if p not in (0, 1) else 0


def scatter(word):
    a, b, c, d, e, f = word
    y = a ^ b
    return a, b, c ^ y, d ^ y, e ^ y, f ^ y


def direction_error(p, k):
    # Compare counts on one lane in each direction, breaking ties at random.
    def prob(n, x):
        return comb(k, n)*x**n*(1-x)**(k-n)
    fair = [prob(n, F(1, 2)) for n in range(k+1)]
    return sum(prob(n, p)*(sum(fair[:n])+fair[n]/2) for n in range(k+1))


def junction(p):
    score, joint, mass = Counter(), F(0), F(0)
    paired, bypass = F(0), F(0)
    law = Counter()
    for word in product((0, 1), repeat=6):
        w = sum(word[2:])
        weight = p**w*(1-p)**(4-w)/4
        out = scatter(word)
        assert scatter(out) == word
        a, b, u, v, s, t = out
        c, e = word[2], word[4]
        y = a ^ b
        assert scatter((a ^ 1,)+word[1:])[2:] == tuple(x ^ 1 for x in out[2:])
        assert scatter((a,b ^ 1)+word[2:])[2:] == tuple(x ^ 1 for x in out[2:])
        # Each arm also keeps its own matching earlier flag.
        paired += weight*((c ^ u) == y and (e ^ s) == y)
        # Removing the interaction leaves each reader only its own input.
        bypass += weight*(c == y)
        mass += weight
        joint += weight*(u == y and s == y)
        law[out] += weight
        for report in ((a, u, v), (b, s, t)):
            score[report, y] += weight/2
    assert mass == 1 and len(law) == 64 and paired == 1 and bypass == F(1, 2)
    for i in range(6):
        assert sum(w*x[i] for x, w in law.items()) == F(1, 2)
    optimal = sum(max(score[report, y] for y in (0, 1)) for report in product((0, 1), repeat=3))
    assert optimal == 1-p and joint == (1-p)**2
    entropy = -sum(float(w)*log2(float(w)) for w in law.values())
    assert abs(entropy-(2+4*binary_entropy(p))) < 1e-12
    classify = direction_error(p, 32)
    return dict(error=str(p), best=str(optimal), both_first=str(joint),
                paired_both=str(paired), bypass_first=str(bypass),
                blind_score_32=str((1-classify)*optimal+classify/2),
                input_order_bits=round(6-entropy, 10),
                lane_error=[dict(window=k, probability=str(direction_error(p, k)))
                            for k in (1, 4, 8, 16, 32, 64)])


def exposure():
    # 2-node path. Unit drive, noise scale 1, step 1/4. Observe the outer
    # node after each update. Compare the KL of its sum to the path ceiling.
    p = [[F(3,4), F(1,4)], [F(1,4), F(1,2)]]
    c = inverse([[F(i == j)+p[i][j] for j in range(2)] for i in range(2)])
    def move(x):
        return [sum(v*w for v, w in zip(row, x)) for row in p]
    mean, corr = [0, 0], [2*c[0][1], 2*c[1][1]]
    seen, variance, lag_sum = 0, 0, 0
    rows = []
    for n in range(1, 2049):
        mean = move(mean)
        mean[0] += F(1, 4)
        seen += mean[1]
        variance += 2*c[1][1]+2*lag_sum
        corr = move(corr)
        lag_sum += corr[1]
        if n in (1, 8, 32, 128, 512, 2048):
            ratio = 8*seen**2/(n*variance)
            assert 0 <= ratio <= 1
            rows.append(dict(steps=n, fraction=round(float(ratio), 12)))
    return rows


def delay_check():
    # Both arms have equal round-trip length. A contact consumes the
    # first incoming word, and the outputs take that word's place in line.
    rows = []
    for period in (8, 18, 66):
        baseline = [tuple((i >> b) & 1 for b in range(6)) for i in range(period)]
        checks = 0
        for word in product((0, 1), repeat=6):
            for version in (word, (word[0] ^ 1,)+word[1:]):
                line = [version]+baseline[1:]
                origin = list(line)
                for tick in range(2*period):
                    line.append(scatter(line.pop(0)))
                    if tick < period:
                        assert line[period-1-tick] == scatter(version)
                    if tick+1 == period:
                        assert line == list(map(scatter, origin))
                assert line == origin
                checks += 1
        rows.append(dict(lap=period, restored=checks, return_step=2*period))
    return rows


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps(dict(networks=boundary_tests(), finite_path_tails=finite_path_cost(9),
                          exposure=exposure(), delays=delay_check(),
                          shells=[shell(d, order) for d in (3, 4, 5) for order in (0, 1)],
                          junctions=[junction(p) for p in (F(1, 10), F(1, 4), F(1, 2))]), indent=2))


if __name__ == "__main__":
    main()
