"""Full-section rejection sampling and controlled tests of bond formation in note 17."""
import json
from fractions import Fraction
from itertools import product
from math import log, sqrt
import numpy as np
from scipy.integrate import solve_ivp

N = 8
COUNT = 256
SEED = 172905
I, J = np.triu_indices(N, 1)
E = len(I)
EDGES = np.eye(N)[I]-np.eye(N)[J]
DELAY = np.array([.5, .625, .75, .875, 1.])
OUTSIDE = I >= 3


def dot(a, b):
    return np.sum(a*b, axis=-1)


def length(a):
    return np.sqrt(dot(a, a))


def section():
    # Draw radial volume with one dimension removed by delta(D).
    rng = np.random.default_rng(SEED)
    m = 3*(N-1)
    keep = []
    proposed = 0
    while sum(len(arr) for arr in keep) < COUNT:
        batch = 4096
        q = rng.normal(size=(batch, N, 3))
        q -= q.mean(axis=1, keepdims=True)
        radius = 2*sqrt(N)*rng.random(batch)**(1/(m-1))
        q *= (radius/length(q.reshape(batch, -1)))[:, None, None]
        x = 1/length(EDGES@q)
        w = x.sum(axis=1)
        k = w-.5*(x*x).sum(axis=1)
        prob = w/(2*E)*(np.maximum(k, 0)/(.5*E))**((m-3)/2)
        assert prob.max() <= 1.
        keep.append(q[rng.random(batch) < prob])
        proposed += batch
    q = np.concatenate(keep)[:COUNT]
    x = 1/length(EDGES@q)
    k = (x-.5*x*x).sum(axis=1)
    v = rng.normal(size=q.shape)
    v -= v.mean(axis=1, keepdims=True)
    v -= q*((q*v).sum(axis=(1, 2))/(q*q).sum(axis=(1, 2)))[:, None, None]
    v *= np.sqrt(2*k/(v*v).sum(axis=(1, 2)))[:, None, None]
    assert abs((q*v).sum(axis=(1, 2))).max() < 1e-10
    return np.stack((q, v), axis=1), dict(proposals=proposed,
                                          accepted=sum(len(a) for a in keep))


def charges(states):
    q, v = states[:, 0], states[:, 1]
    x = 1/length(EDGES@q)
    energy = .5*(v*v).sum(axis=(1, 2))-(x-.5*x*x).sum(axis=1)
    return np.column_stack((energy, v.sum(axis=1), np.cross(q, v).sum(axis=1)))


def integrate(z, times, tol, free=False):
    if free:
        moved = np.repeat(z[None], len(times), axis=0)
        moved[:, :, 0] += times[:, None, None, None]*z[:, 1]
        return moved

    def rhs(t, y):
        q, v = np.moveaxis(y.reshape((-1, 2, N, 3)), 1, 0)
        dx = EDGES@q
        r = length(dx)
        acc = EDGES.T@(dx*((1-r)/r**4)[:, :, None])
        return np.stack((v, acc), axis=1).ravel()

    pieces = []
    for start in range(0, len(z), 64):
        group = z[start:start+64]
        sol = solve_ivp(rhs, (0, times[-1]), group.ravel(), t_eval=times,
                        method="DOP853", rtol=tol, atol=tol*.01)
        assert sol.success
        block = sol.y.T.reshape((-1,)+group.shape)
        after = charges(block.reshape((-1, 2, N, 3))).reshape((len(times), len(group), 7))
        assert np.max(abs(after-charges(group))) < 2e-5
        pieces.append(block)
    return np.concatenate(pieces, axis=1)


def matched(z, seed):
    # Haar on the four-dimensional space orthogonal to 1 and the three columns of Q.
    rng = np.random.default_rng(seed)
    q, v = z[:, 0], z[:, 1]
    x = np.concatenate((np.ones_like(q[:, :, :1]), q), axis=-1)
    basis = np.linalg.qr(x, mode="complete")[0][:, :, 4:]
    u, r = np.linalg.qr(rng.normal(size=(len(z), N-4, N-4)))
    u *= np.sign(np.diagonal(r, axis1=1, axis2=2))[:, None, :]
    residual = basis.transpose(0, 2, 1)@v
    y = z.copy()
    w = v+basis@(u@residual-residual)
    y[:, 1] = w
    for a, b in ((x, x), (v, w)):
        left = a.transpose(0, 2, 1)@v
        right = b.transpose(0, 2, 1)@w
        assert np.max(abs(left-right)) < 1e-9
    return y


def reflect(z):
    # Fix the mean, rotation and expansion parts of the first three velocities.
    q, v = z[:, 0, :3], z[:, 1, :3]
    x = q-q.mean(axis=1, keepdims=True)
    inertia = np.eye(3)*(x*x).sum(axis=(1, 2))[:, None, None]-x.transpose(0, 2, 1)@x
    j = np.cross(x, v).sum(axis=1)
    w = np.linalg.solve(inertia, j[:, :, None])[:, :, 0]
    radial = (x*v).sum(axis=(1, 2))/(x*x).sum(axis=(1, 2))
    fixed = v.mean(axis=1, keepdims=True)+np.cross(w[:, None, :], x)+radial[:, None, None]*x
    out = z.copy()
    out[:, 1, :3] = 2*fixed-v
    assert np.max(abs(charges(z)-charges(out))) < 1e-8
    assert np.max(abs((q*(out[:, 1, :3]-v)).sum(axis=(1, 2)))) < 1e-8
    assert np.array_equal(z[:, :, 3:], out[:, :, 3:])
    return out


def reading(z):
    x, v = EDGES@z[..., 0, :, :], EDGES@z[..., 1, :, :]
    r = length(x)
    pair = .25*dot(v, v)+(.5/r-1)/r
    close = (r >= 1) & (r <= 2) & (dot(x, v) < 0) & (dot(v, v) <= 1)
    return pair, (pair <= -.1) & (r <= 3), close


def separated(levels):
    # levels: choices, times, histories, pairs. No order of energies is imposed.
    low = levels.min(axis=1)
    high = levels.max(axis=1)
    perm = low.argsort(axis=0)
    lo = np.take_along_axis(low, perm, axis=0)
    hi = np.take_along_axis(high, perm, axis=0)
    return np.all(lo[1:]-hi[:-1] >= .05, axis=0)


def test(z, tol, free=False):
    energy, _, approach = reading(z)
    paths = integrate(z, DELAY, tol, free)
    ep, bound, _ = reading(paths)
    feasible = (energy >= 0) & bound.all(axis=0)
    totals = dict(approach=approach.sum(axis=1), capture=feasible.sum(axis=1),
                  initial=(energy < 0).sum(axis=1))
    # Only histories with at least one candidate in the unchanged arm can pass.
    for key in ("two_inputs", "one_bit", "two_bits", "shared"):
        totals[key] = np.zeros(len(z), dtype=int)
    pick = np.where(feasible[:, OUTSIDE].any(axis=1))[0]
    if len(pick):
        alternative = integrate(reflect(z[pick]), DELAY, tol, free)
        ae, ab, _ = reading(alternative)
        both = feasible[pick] & ab.all(axis=0) & OUTSIDE
        one = both & separated(np.stack([ep[-3:, pick], ae[-3:]]))
        totals["two_inputs"][pick] = both.sum(axis=1)
        totals["one_bit"][pick] = one.sum(axis=1)
        selected = np.where(one.any(axis=1))[0]
        if len(selected):
            first = paths[-1, pick[selected]]
            second = alternative[-1, selected]
            four = np.stack([first, reflect(first), second, reflect(second)])
            final = integrate(four.reshape((-1, 2, N, 3)), np.array([.5, .75, 1.]), tol, free)
            levels, remains, _ = reading(final.reshape((3, 4, -1, 2, N, 3)))
            two = one[selected] & remains.all(axis=(0, 1)) & separated(levels.swapaxes(0, 1))
            totals["two_bits"][pick[selected]] = two.sum(axis=1)
            for idx, row in zip(pick[selected], two):
                a, b = I[row], J[row]
                totals["shared"][idx] = int(((a[:, None] != a) & (a[:, None] != b)
                                             & (b[:, None] != a) & (b[:, None] != b)).any())
    return totals


def collect(tol):
    z, count = section()
    both = np.concatenate([z, z.copy()])
    both[COUNT:, 1] *= -1
    results = []
    for idx, state in enumerate((both, integrate(both, np.array([.5]), tol)[0])):
        fake = matched(state, SEED+idx+1)
        modes = {"law": test(state, tol), "rotation": test(fake, tol),
                 "free": test(state, tol, True)}
        row = dict(start=idx*.5)
        for name in modes["law"]:
            sample = {}
            for label, data in modes.items():
                y = data[name].reshape(2, COUNT)
                sample[label] = dict(counts=y.sum(axis=1).tolist(),
                                     histories=int(np.count_nonzero(y.sum(axis=0))))
            diff = (modes["law"][name]-modes["rotation"][name]).reshape(2, COUNT).sum(axis=0)
            sample["difference_square_sum"] = int(diff@diff)
            row[name] = sample
        results.append(row)
    return dict(section=count, seed=SEED, independent=COUNT, arms=results)


def powers(d, p):
    # Per-particle kinetic scale in units of log(N) on the line, N elsewhere.
    compression = Fraction(1, p-1) if d == 1 else max(Fraction(0), Fraction(p-d, d*(p-1)))
    power = 1+compression if d == 1 else 1-compression
    regular = Fraction(1) if d == 1 else 1-Fraction(1, d)
    clock = -power/2 if d == 1 else Fraction(1, d)-power/2
    return dict(d=d, p=p, base="log N" if d == 1 else "N",
                kinetic=str(power), cost=str(d*power/2),
                clock=str(clock), regular=str(d*regular/2))


def lattice(d, p, side):
    # Finite compressed core. Group unordered pairs by absolute displacement.
    m = side**d
    if d == 1:
        width = m/log(m)**(1/(p-1))
    elif p == d:
        width = log(m)**(1/(p-1))
    else:
        width = max(1., m**((p/d-1)/(p-1)))
    step = 8*width/side
    offsets = np.array(list(product(range(side), repeat=d)), dtype=np.int64)
    weights = np.prod(np.where(offsets, 2*(side-offsets), side), axis=1)[1:]//2
    assert weights.sum() == m*(m-1)//2
    r = step*length(offsets[1:])

    def gain(r):
        x = 1/r
        return x-.5*x*x if p == 2 else x+x*x-x**3

    k = weights@gain(r)
    if side == 4:
        a, b = np.triu_indices(m, 1)
        direct = gain(step*length(offsets[a]-offsets[b])).sum()
        assert abs(k-direct) <= 1e-10*k
    assert k > 0
    return round(float(k), 7)


def main():
    table = []
    for d, p in product(range(1, 5), (2, 3)):
        row = powers(d, p)
        row["grid_energy"] = [lattice(d, p, side) for side in (4, 8, 16)]
        table.append(row)
    a = collect(2e-9)
    b = collect(2e-11)
    assert a == b
    print(json.dumps(dict(rates=table, diagnostic=a, relative_tolerances=[2e-9, 2e-11]),
                     indent=2))


if __name__ == "__main__":
    main()
