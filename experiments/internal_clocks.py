"""Stationary internal motion, last and next visits, and two disjoint records.
Standard library only. No Monte Carlo. Run with assertions enabled.
"""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
import json


def display(x):
    # Strings keep rare rates far below the precision of 1 minus a probability.
    if isinstance(x, D):
        return format(x, ".12e") if x else "0"
    if isinstance(x, dict):
        return {k: display(v) for k, v in x.items()}
    if isinstance(x, list):
        return [display(v) for v in x]
    return x


def even_checks():
    # Assign a mark (active in either orientation, or idle) to each edge.
    # Eliminate arbitrarily many idle moves by solving hitting equations.
    vertices = range(4)
    edges = list(combinations(vertices, 2))
    weights = (1, 2, 3, 4, 5, 7)
    counts = {"assignments": 0, "all_forward_equalities": 0, "length": 6}
    for marks in product((-1, 0, 1), repeat=6):
        if not any(marks):
            continue
        # A = degree minus inactive weights, B = two blocks of active weights.
        # Self waits cancel, even if their weights depend on the state.
        rows = [[F(0)] * 12 for _ in vertices]
        for (x, y), a, w in zip(edges, marks, weights):
            for i, j, s in ((x, y, a), (y, x, -a)):
                rows[i][i] += w
                if s:
                    rows[i][(4 if s < 0 else 8) + j] += w
                else:
                    rows[i][j] -= w
        mass = sum(sum(row[4:]) for row in rows)
        law = {(j, s): sum(row[j+offset] for row in rows) / mass
               for s, offset in ((-1, 4), (1, 8)) for j in vertices}
        for i in vertices:
            rows[i] = [x / rows[i][i] for x in rows[i]]
            for j in vertices:
                if j != i:
                    rows[j] = [x - rows[j][i] * y for x, y in zip(rows[j], rows[i])]
        assert all(sum(row[4:]) == 1 and min(row[4:]) >= 0 for row in rows)
        for ell in range(1, counts["length"] + 1):
            assert sum(law.values()) == 1
            hist = {j: sum(law[i, j] for i in vertices) for j in range(-ell, ell+1, 2)}
            assert all(hist[j] == hist[-j] for j in hist)
            tilt = sum(w * 3**((ell+j)//2) for j, w in hist.items()) / 2**ell
            assert tilt <= 1 and hist[ell] * 2**ell <= 1
            if ell == counts["length"]:
                counts["assignments"] += 1
                counts["all_forward_equalities"] += int(hist[ell] * 2**ell == 1)
                break
            new = {}
            for (i, j), weight in law.items():
                for s, offset in ((-1, 4), (1, 8)):
                    for h in vertices:
                        key = (h, j+s)
                        new[key] = new.get(key, 0) + weight * rows[i][offset+h]
            law = new
    return counts


def sigmoid(x):
    return 1 / (1 + (-x).exp())


def rate(v):
    return ((1+v) * (1+v).ln() + (1-v) * (1-v).ln()) / 2


def fixed_point(beta):
    if beta <= 1:
        return D(0)
    m = D(1)
    for _ in range(300):
        m = 2 * sigmoid(2 * beta * m) - 1
    return m


def budget(n, pi, m):
    # Given the positive sign (split ties evenly), microstates at fixed
    # half-counts are conditionally uniform in each half, independently.
    b = n // 2
    c = [D(comb(b, i)) for i in range(b+1)]
    density = [pi[k] * (1 if k == b else 2) / comb(n, k) if k >= b else D(0)
               for k in range(n+1)]
    marg = [sum(density[i+j] * c[j] for j in range(b-i, b+1)) for i in range(b+1)]
    assert abs(sum(x*y for x, y in zip(c, marg))-1) < D("1e-40")
    tv = sum(c[i]*c[j] * abs(density[i+j]-marg[i]*marg[j])
             for i in range(b+1) for j in range(b+1)) / 2
    logp, logq = ((1+m)/2).ln(), ((1-m)/2).ln()
    rel = sum(D(comb(n, k)) * x * x.ln() for k, x in enumerate(density) if x)
    mutual = rel - 2*sum(a*x*x.ln() for a, x in zip(c, marg))
    kl = rel - sum(D(comb(n, k))*x*(k*logp + (n-k)*logq)
                   for k, x in enumerate(density) if x)
    assert 0 <= 2*tv*tv <= mutual <= kl
    return {"conditional_tv": tv, "fresh_joint_limit": min(D(1), 2-D(2).sqrt()+tv),
            "conditional_bits": mutual/D(2).ln(), "tilt_bound_bits": kl/D(2).ln()}


def groups(n, pi, hit, size=15):
    # Sample two disjoint blocks. Count all allocations of plus signs in
    # their union, then split between blocks. A is correct on an upper label
    # if its majority is positive. Use reflection for a lower label.
    denom = D(comb(n, size*2))
    a = both = D(0)
    for r in range(2*size+1):
        w = 2*sum(pi[k]*hit[k]*comb(k, r)*comb(n-k, 2*size-r)
                  for k in range(r, n-2*size+r+1)) / denom / comb(2*size, r)
        for i in range(size//2+1, size+1):
            if 0 <= r-i <= size:
                part = w * comb(size, i) * comb(size, r-i)
                a += part
                if 2*(r-i) > size:
                    both += part
    return {"block_size": size, "one_majority": a, "both_majorities": both}


def long_window(n, beta, pi):
    length, v, u = 400000, D(".25"), D(".4")
    b = n//2
    threshold = int((1+u)*b/2)
    bad = 4*sum(pi[k] * sum(comb(k, i)*comb(n-k, b-i) for i in range(threshold+1))
                for k in range(b, n+1)) / comb(n, b)
    flip = sigmoid(-2*beta*(n-1)/n)
    costs = {"block_order": length*bad, "cross": (length-1)*pi[b],
             "missing_flip": n*(1+flip/n)**(1-length),
             "turn_count": 2*(-D(length)/18).exp(),
             "motion": 2*(-length*(u-v)**2/6).exp()}
    return {"active": length, "v": v, "u": u, "losses": costs,
            "total_loss_bound": sum(costs.values()),
            "even_log10_bound": (D(2).ln()-length*rate(v))/D(10).ln()}


def calculate(n, beta):
    b = n//2
    weights = [D(comb(n, k)) * (beta*(2*k-n)**2/(2*n)).exp() for k in range(n+1)]
    z = sum(weights)
    pi = [x/z for x in weights]
    p = [D(n-k)/n * sigmoid(2*beta*(2*k-n+1)/n) for k in range(n+1)]
    a, mass = 0, pi[0]
    while mass < D(".25"):
        a += 1
        mass += pi[a]
    assert a < b and mass < D(".5")
    r = [1/(pi[i]*p[i]) for i in range(a, n-a)]
    resistance = sum(r)
    h = [D(0)] * (a+1)
    for x in r:
        h.append(h[-1]+x/resistance)
    h[n-a:] = [D(1)]*(a+1)
    assert abs(h[b]-D(".5")) < D("1e-40")
    # First entry after an uncorrelated preparation, using differences
    # of mean hitting times on the left, then reflection.
    step = 1/(2*p[b])
    times = [D(0)]*(b+1)
    for k in range(b-1, a, -1):
        times[k+1] = step
        step = (1 + p[k]*step) / p[n-k]
    times[a+1] = step
    for k in range(a+1, b+1):
        times[k] += times[k-1]
    first = sum(t*comb(n, k)*(2 if k < b else 1)
                for k, t in enumerate(times)) / (2**n*n)
    freq = 2/resistance
    m = fixed_point(beta)
    nu = sum(pi[k]*(2*k-n)*(2*h[k]-1) for k in range(n+1))/n
    error = sum(x*min(y, 1-y) for x, y in zip(pi, h))
    # -log(1-f) via its series near zero, avoiding cancellation.
    logterm = -(1-freq).ln() if freq > D("1e-10") else sum(freq**i/i for i in range(1, 7))
    result = {"N": n, "beta": str(beta), "a": a, "one_band_mass": mass,
              "speed_relative_to_last": nu, "spin_accuracy": (1+nu)/2,
              "optimal_error": error, "interior_error": error/(1-2*mass),
              "past_next_disagree": 2*sum(x*y*(1-y) for x, y in zip(pi, h)),
              "switch_rate_per_refresh": freq, "mean_switch_sweeps": 1/(n*freq),
              "entropy_bound_bits_per_refresh": ((1-freq)*logterm-freq*freq.ln())/D(2).ln(),
              "uniform_first_sweeps": first, "uniform_cost_nats": (z/D(2**n)).ln()-beta/2 if beta else D(0),
              "m_limit": m, "exponent": beta*m*m/2-rate(m),
              **groups(n, pi, h), **budget(n, pi, m)}
    if n == 400 and beta == D("1.5"):
        window = long_window(n, beta, pi)
        result["window"] = window
        eps = D(".01")
        result["collective_flip"] = {
            "probability": eps, "rate_floor": 2*mass*eps,
            "sweeps_upper": 1/(2*mass*eps*n),
            "motion_upper": (1+1/eps)/(window["active"]*window["v"]**2)}
    return result


def table(digits):
    with localcontext() as ctx:
        ctx.prec = digits
        return display([calculate(n, D(beta)) for beta in ("0", "1", "1.5")
                        for n in (40, 100, 200, 400, 800)])


if __name__ == "__main__":
    assert __debug__
    rows = table(55)
    assert rows == table(85)
    print(json.dumps({"even": even_checks(), "equilibria": rows}, indent=2))
