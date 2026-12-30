"""Note 39. Exchange at contact, independent storage and partial reunion."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json
import math
import numpy as np


def full_balance(n, live):
    """Microscopic stationary flows on a one-dimensional torus."""
    points = list(product(range(n), repeat=2))
    h, gamma = F(1, 4), F(1, 7)
    drift, flip = F(1, 2) if live is not None else F(), F(1, n)
    flow, weights = Counter(), {}
    for z in points:
        for v in (-1, 1):
            x = (z, None, v)
            weights[x] = h/gamma
            flow[x, (z, z, v)] = h
            for direction in ((v,) if live else (-1, 1) if live is False else ()):
                nxt = (z[0], (z[1]+direction) % n)
                flow[x, (nxt, None, v)] = weights[x]*(1-gamma)*drift/(1 if live else 2)
            flow[x, (z, None, -v)] = weights[x]*(1-gamma)*flip
            flow[x, x] = weights[x]*(1-gamma)*(1-drift-flip)
            for u in points:
                x = (z, u, v)
                weights[x] = F(1)
                for j, k, delta in product(range(2), range(2), (-1, 1)):
                    y = [list(z), list(u)]
                    y[j][k] = (y[j][k]+delta) % n
                    flow[x, (*map(tuple, y), v)] += F(1, 16)
                flow[x, x] = F(1, 2)-h*(z == u)
                if z == u:
                    flow[x, (z, None, v)] = h

    def reverse(x):
        return (x[0], x[1], -x[2])

    rows, cols = Counter(), Counter()
    for (x, y), weight in tuple(flow.items()):
        assert weight == flow[reverse(y), reverse(x)] > 0
        rows[x] += weight
        cols[y] += weight
    assert rows == cols == weights
    return dict(n=n, live=live, states=len(rows), transitions=len(flow),
                mass=str(sum(weights.values())))


def circle(n, gamma):
    """Average squared predictability even with the age and entry state revealed."""
    # One representative of k and n-k. All sizes here are multiples of four.
    k = np.arange(1, n//2, 2)
    theta = 2*np.pi*k/n
    w = 8/(n*np.sin(theta/2))**2
    assert abs(w.sum()-1) < 1e-12
    live = passive = 0.
    for ang, weight in zip(theta, w):
        a, v = (1+math.cos(ang))/2, math.sin(ang)/2
        step = np.array([[a, -v], [v, a-2/n]])
        # vec(E[(B^t e_1)(B^t e_1)^T]) under a geometric distribution.
        terms = np.linalg.solve(np.eye(4)-(1-gamma)*np.kron(step, step),
                                [gamma, 0, 0, 0])
        live += weight*(terms[0]+terms[3])
        passive += weight*gamma/(1-(1-gamma)*a*a)
    return theta, w, live, passive


def green(n, m, mu, angles):
    """Tilt by A's phase displacement. Sum the first spatial axis analytically."""
    c = (1-mu)/(2*m)
    grid = np.arange(n//2+1)
    cos = np.cos(2*np.pi*grid/n)
    weights = np.full(len(cos), 2/n)
    weights[[0, -1]] *= .5
    terms = np.array([0.])
    prob = np.array([1.])
    for _ in range(m-2):
        terms = np.add.outer(terms, 1-cos).ravel()
        prob = np.multiply.outer(prob, weights).ravel()

    def integrate(u, mass):
        # Diagonal Green function of one periodic coordinate.
        tot = 0.
        for start in range(0, len(terms), 256):
            sl = slice(start, start+256)
            delta = mu+c*(terms[sl, None]+u)
            root = np.sqrt(delta*(delta+2*c))
            un = (c/(delta+c+root))**n
            tot += np.sum((1+un)/((1-un)*root)*mass*prob[sl, None])
        return tot

    g0 = integrate(1-cos, weights)
    half = np.cos(2*np.pi*(np.arange(n//2)+.5)/n)
    # For every odd Fourier mode the shifted angular grid is the same.
    g = [integrate(1-math.cos(x/2)*half, 2/n) for x in angles]
    return g0, np.array(g)


def escape(n, m, mu, distance, offset):
    c = (1-mu)/(2*m)
    delta = mu+(1-mu)*offset
    root = np.sqrt(delta*(delta+2*c))
    u = c/(delta+c+root)
    return 2*mu*u**distance*(1-u**(n-2*distance+1))/((1-u)*root*(1-u**n))


def results(n, d):
    m, h = d+1, .25
    gamma, mu = n**(-1.25), n**(-1.5)
    distance = math.ceil(.5/(m*mu)**.5)
    assert 0 < distance <= n//2
    theta, w, live, passive = circle(n, gamma)
    g0, g = green(n, m, mu, theta)
    survive = 1/(1+(1-mu)*h*g0)
    free = escape(n, m, mu, distance, 0.)
    reach = free*survive
    # Relative displacement without a tilt and single-carrier displacement
    # with a tilt. The averages are joint with survival and distance.
    costs = (1-np.cos(theta))/(2*m)
    ab = survive*np.dot(w, escape(n, m, mu, distance, costs))
    ax = np.dot(w, escape(n, m, mu, distance, costs/2)/(1+(1-mu)*h*g))
    both = (reach+ab+2*ax)/4
    flux = h*gamma/(h+n**m*gamma)
    assert 0 < live < passive < 1 and 0 < both <= reach <= survive <= 1
    gap = math.sin(math.pi/n)**2/(2*m)
    ceiling = (1+math.sqrt(h/(4*n**m*gap)))/2
    out = dict(ordinary_upper=ceiling, bound_time=1/gamma, delay=(1-mu)/mu, live=live,
               passive=passive, change_live=(1-live)/2, change_passive=(1-passive)/2,
               survival=survive, reach=reach, conditional_both=both/reach,
               fraction_all=both, per_tick=flux, credited_rate=flux*both,
               before_deadline=flux*math.ceil(1/mu))
    return dict(n=n, space=d, distance=distance, **{k: f"{v:.9e}" for k, v in out.items()})


def ordinary():
    """Exact prediction of the last split at a uniform detached time, N=8, d=1.

    Use time symmetry to solve for the next fusion. The spatial difference
    and two absolute angles suffice. Group equivalent states under reflection,
    carrier exchange and simultaneous translation by half a turn.
    """
    n = 8
    states = list(product(range(n), repeat=3))

    def orbit(i, a, b):
        i = min(i, (-i) % n)
        return min((i, *sorted(((j+k) % n, (l+k) % n)), 1 if k == 0 else -1)
                   for j, l in ((a, b), (3-a, 3-b)) for k in (0, 4))

    representatives = sorted({orbit(*s)[:3] for s in states})
    size = len(representatives)
    index = {s: i for i, s in enumerate(representatives)}
    equations = []
    for j, (i, a, b) in enumerate(representatives):
        contact = int(i == 0 and a == b)
        row = [F(0)]*(size+1)
        row[j] = F(8+4*contact)
        row[-1] = F(4*contact*(1 if a < 4 else -1))
        for p, weight in enumerate((2, 1, 1)):
            for step in (-1, 1):
                t = [i, a, b]
                t[p] = (t[p]+step) % n
                x, y, z, sign = orbit(*t)
                row[index[x, y, z]] -= sign*weight
        equations.append(row)
    for j, pivot in enumerate(equations):
        assert pivot[j]
        pivot[:] = [v/pivot[j] for v in pivot]
        for k, row in enumerate(equations):
            if k != j and row[j]:
                row[:] = [a-row[j]*b for a, b in zip(row, pivot)]

    def field(i, a, b):
        x, y, z, sign = orbit(i, a, b)
        return sign*equations[index[x, y, z]][-1]

    u = {s: field(*s) for s in states}
    # Check all ungrouped equations, including signed orbits fixed by reversal.
    for (i, a, b), val in u.items():
        lhs = 8*val
        if i == 0 and a == b:
            lhs += 4*(val-(1 if a < 4 else -1))
        rhs = sum(2*u[(i+j) % n, a, b]+u[i, (a+j) % n, b]+u[i, a, (b+j) % n]
                  for j in (-1, 1))
        assert lhs == rhs
    assert sum(u.values()) == 0
    variance = sum(v*v for v in u.values())/n**3
    score = (1+sum(map(abs, u.values()))/n**3)/2
    corr = sum(u[0, j, j] for j in range(4))/4
    return dict(states=len(states), squared=str(variance), optimal=str(score),
                exit_correlation=str(corr))


def endpoint_test():
    # Conductance between the two matching states after eliminating
    # two nonmatching states, with the same port weights on both sides.
    cases = []
    for x in (F(1, 99), F(1), F(99)):
        # Flip a sign with probability 1/2 per refresh. Off-diagonal
        # boundary hitting probability is half the decorrelation.
        p = x/(2*(1+x))
        cases.append(dict(activity=str(x), change=str(p), odds=str(2*p/(1-2*p))))
    return cases


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps(dict(boundary=endpoint_test(),
                          gates=[full_balance(n, live) for n in (4, 6, 8)
                                 for live in (None, False, True)],
                          ordinary=ordinary(),
                          trials=[results(8, 1)]+[results(n, d) for n in (16, 32, 64, 128, 256, 512, 1024, 2048)
                                  for d in (1, 2, 3) if n <= {1: 2048, 2: 512, 3: 128}[d]]),
                     indent=2))
