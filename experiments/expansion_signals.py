"""Reversible capture and two records. Synthetic, dimensionless N-body checks."""
from itertools import product
import json
from math import pi, sqrt

import numpy as np
from scipy.integrate import solve_ivp

RANKS = (2, 3, 4)
SPEEDS = (64, 256, 1024, 4096, 16384)


def norm(x):
    return np.linalg.norm(x, axis=-1)


def isolated():
    # Inward integration in coordinate time from the nominal encounter.
    def f(t, state):
        x, v = state
        return [v, 2*(1-x)/x**3]
    end = solve_ivp(f, [1, 0], [1, 1.5], rtol=1e-13, atol=1e-15, method="DOP853")
    assert end.success
    return end.y[:, -1]


SEED = isolated()


def axes(d):
    n = np.zeros((2, d))
    n[:, 1] = 1
    for k in range(2, d):
        n[k-2, 1] = sqrt(.96)
        n[k-2, k] = .2
    return n


def setup(d, speed, sign, miss=0):
    q, v = np.zeros((2, 7, d))
    q[:3, 0] = [-6, 0, 6]
    v[:3, 0] = [-speed, 0, speed]
    v[:3, 1] = sign*np.array([.5, -1., .5])/sqrt(speed)
    for j, n in enumerate(axes(d)):
        start = 3+2*j
        center = .5*n
        center[0] = (2*j-1)*(6+speed)
        center[1] += 1.5/sqrt(speed)+miss
        for i, side in [(start, -1), (start+1, 1)]:
            q[i] = center+.5*side*n*SEED[0]
            v[i] = .5*side*n*SEED[1]
    assert np.linalg.matrix_rank(q-q.mean(axis=0)) == d
    assert np.max(abs(v.sum(axis=0))) < 1e-10
    assert np.max(abs(q.T@v-v.T@q)) < 1e-8
    return np.stack([q, v])


def potential(r):
    return (.5/r-1)/r


def reader(states):
    q, v = states[:, 0], states[:, 1]
    r = norm(q[:, (3, 5)]-q[:, (4, 6)])
    speed = norm(v[:, (3, 5)]-v[:, (4, 6)])
    return speed**2/4+potential(r)


def solve(initial, end, times, method="DOP853", cut=False, tol=4e-11):
    # Resolve the close pass with a restart at the nominal crossing.
    i, j = np.triu_indices(initial.shape[1], 1)
    edges = np.eye(initial.shape[1])[i]-np.eye(initial.shape[1])[j]
    mask = np.ones(len(i))
    if cut:
        mask[(i < 3) & (j >= 3)] = 0
    def rhs(t, y):
        q, v = y.reshape(initial.shape)
        dr = q[i]-q[j]
        r = norm(dr)
        force = dr*(mask*(1-r)/r**4)[:, None]
        return np.stack([v, edges.T@force]).ravel()
    limits = [0, 1, end] if end > 1 else [0, end]
    z = initial.ravel()
    chunks = []
    for k, (a, b) in enumerate(zip(limits, limits[1:])):
        grid = times[((times >= a) if k == 0 else (times > a)) & (times <= b)]
        sol = solve_ivp(rhs, (a, b), z, method=method, rtol=tol, atol=tol*.01,
                        dense_output=True)
        assert sol.success
        z = sol.y[:, -1]
        if grid.size:
            chunks.append(sol.sol(grid).T.reshape((-1,)+initial.shape))
    states = np.concatenate(chunks)
    q, v = states[:, 0], states[:, 1]
    r = norm(q[:, i]-q[:, j])
    energy = .5*(v*v).sum(axis=(1, 2))+(potential(r)*mask).sum(axis=1)
    drift = np.max(abs(energy-energy[0]))/max(1., abs(energy[0]))
    return states, drift


def prediction(d, sign):
    beta = 1.5-.5*sign
    kick = pi/(2*beta**2)
    return .0625-.75*axes(d)[:, 1]*kick+.25*kick**2


def trial(d, speed, sign, miss=0, cut=False, method="DOP853"):
    initial = setup(d, speed, sign, miss)
    times = np.r_[0., 1., np.arange(2, 43, 2)]
    states, drift = solve(initial, times[-1], times, method=method, cut=cut)
    pair = reader(states)
    assert np.max(abs(pair[0]-.0625)) < 1e-9
    late = pair[2:]
    return dict(rank=d, speed=speed, input=sign,
                closest_at_one=norm(states[1, 0, (0, 2)]-states[1, 0, (3, 5)]).tolist(),
                low=float(late.min()), high=float(late.max()),
                error=float(np.max(abs(late-prediction(d, sign)))),
                drift=float(drift))


def mixture(d, sign, gap=20000):
    # An expanding fourteen-body world with one reverse preparation.
    # Construct the reverse packet from the isolated motion before joining.
    start = setup(d, 64, sign)
    grid = np.array([0., 1., 2.])
    packet, _ = solve(start, 2., grid, tol=1e-12)
    reverse = packet[-1].copy()
    reverse[1] *= -1
    z = np.concatenate((start, reverse), axis=1)
    z[0, :7, 1] -= gap/2
    z[0, 7:, 1] += gap/2
    z[1, :7, 1] -= 1
    z[1, 7:, 1] += 1
    states, drift = solve(z, 2., grid, tol=1e-12)
    q, v = states[0]
    q = q-q.mean(axis=0)
    dil = np.sum(q*v)
    i, j = np.triu_indices(14, 1)
    energy = .5*np.sum(v*v)+sum(potential(norm(q[i]-q[j])))
    fwd = reader(states[:, :, :7])
    rev = reader(states[:, :, 7:])
    return dict(rank=d, input=sign, D=float(dil), E=float(energy),
                forward=[float(fwd[0].min()), float(fwd[-1].max())],
                backward=[float(rev[0].max()), float(rev[-1].min())],
                drift=float(drift))


def cube(side):
    """Conditional crossing law, exact displacement multiplicities on a unit grid."""
    from scipy.special import betainc
    n = side**3
    i, j = np.indices((side, side))
    def weight(x):
        return np.where(x == 0, side, 2*(side-x))
    mult = weight(i)*weight(j)
    k = 0.
    pairs = 0
    for z in range(side):
        r = np.sqrt(i*i+j*j+z*z)
        count = mult*weight(z)*(r > 0)
        pairs += int(count.sum())
        k -= .5*np.sum(potential(np.maximum(r, 1))*count)
    assert pairs == n*(n-1)
    inertia = n*(side**2-1)/4
    edges = 3*(side-1)*side**2
    x, weights = np.polynomial.legendre.leggauss(24)
    counts = []
    for fixed in (False, True):
        m = 3*n-4-3*fixed
        lam = 1-x*x/(2*inertia)-fixed*3*(1-x*x)/(4*inertia)
        prob = .5*weights@betainc(1.5, (m-3)/2, .5/(lam*k))
        counts.append(round(float(prob*edges), 9))
    return dict(side=side, particles=n, kinetic_per_n53=round(float(k/n**(5/3)), 12),
                free=counts[0], fixed=counts[1])


def scales(d, n, p):
    # alpha=1. Read duration in cycles of the corresponding isolated pair.
    radius = n**(1/d)
    speed = sqrt(n/radius)
    duration = sqrt(2*sqrt(2)*radius**3/n/(1-1/n)**1.5)
    omega = sqrt(2) if p == 2 else sqrt(8)
    tube = radius*speed**(-(d-1)/p)
    return dict(rank=d, particles=n, core=p, cycles=round(duration*omega/(2*pi), 10),
                encounters=float(f"{tube:.10g}"), filtered=float(f"{tube/speed**d:.10g}"))


def packet_checks():
    out = []
    errors, drifts = [], []
    for d, speed, bit in product(RANKS, SPEEDS, (1, -1)):
        row = trial(d, speed, bit)
        assert row["high"] < -.1
        assert row["high"] < -.4 if bit == 1 else row["low"] > -.25
        assert row["error"] < .6/sqrt(speed)
        drifts.append(row["drift"])
        out.append(dict(rank=d, speed=speed, input=bit, min_energy=round(row["low"], 7),
                        max_energy=round(row["high"], 7), max_error=round(row["error"], 7),
                        scaled_b=[round(b*sqrt(speed), 6) for b in row["closest_at_one"]]))
        if speed == 1024:
            other = trial(d, speed, bit, method="RK45")
            errors.extend(abs(row[name]-other[name]) for name in ("low", "high"))
    assert max(errors) < 1e-6 and max(drifts) < 1e-8
    return out


def controls():
    cases = []
    for d, bit in product(RANKS, (1, -1)):
        missed = trial(d, 1024, bit, miss=1)
        removed = trial(d, 1024, bit, cut=True)
        mix = mixture(d, bit)
        assert min(missed["low"], removed["low"]) > .06
        assert mix["D"] > 120000 and mix["E"] > 8000 and mix["drift"] < 1e-8
        assert mix["forward"][0] > .06 and mix["forward"][1] < -.1
        assert mix["backward"][0] < -.1 and mix["backward"][1] > .06
        cases.append(dict(rank=d, input=bit, miss_min=round(missed["low"], 7),
                          removed_min=round(removed["low"], 7),
                          D=round(mix["D"], 4), E=round(mix["E"], 4),
                          forward=[round(x, 6) for x in mix["forward"]],
                          backward=[round(x, 6) for x in mix["backward"]]))
    return cases


def main():
    results = dict(cubes=[cube(2**i) for i in range(2, 8)],
                   scaling=[scales(d, n, p) for d, n, p in
                            product(RANKS, [10**3, 10**6, 10**9, 10**12], [2, 3])],
                   initial=[round(float(x), 10) for x in SEED],
                   packets=packet_checks(), controls=controls())
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
