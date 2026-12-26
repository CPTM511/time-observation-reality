"""Note 21. Synthetic constrained histories and autonomous readout comparisons."""
import json
from itertools import combinations, permutations, product
from math import comb, exp, pi, sqrt

import numpy as np

SEED = 210026
COUNT = 256


def check(a, b, tol=2e-9):
    assert np.allclose(a, b, atol=tol, rtol=0), np.max(np.abs(a-b))


def rounded(a):
    return round(float(a), 10) or 0.0


def dot(a, b):
    return np.vdot(a, b).real


def basis(n):
    rows = []
    for i in range(1, n):
        rows.append(np.diag([1]*i+[-i]+[0]*(n-1-i))/sqrt(i*(i+1)))
    for i, j in combinations(range(n), 2):
        for phase in (1, 1j):
            m = np.zeros((n, n), complex)
            m[i, j] = phase
            rows.append((m+m.conj().T)/sqrt(2))
    rows = np.array(rows)
    check(np.einsum("iab,jba->ij", rows, rows), np.eye(n*n-1))
    return rows


def charges(a, p):
    j = a @ p-p @ a
    check(j[0]+j[1], 0)
    check(dot(a[0], p[1]), dot(a[1], p[0]))
    return j


def channel(x, v):
    w, u = np.linalg.eigh(x)
    h = u.conj().T @ v @ u
    speed = h.diagonal().real
    sep = w[:, None]-w[None, :]
    assert np.min(np.diff(w)) > 1e-10
    np.fill_diagonal(sep, np.inf)
    accel = (2*abs(h)**2/sep).sum(1)
    check(accel.sum(), 0)
    check(dot(speed, speed)+dot(w, accel), dot(v, v))
    return accel


def history(a, p):
    g = np.array([dot(v, v) for v in p])
    check(dot(p[0], p[1]), 0)
    assert g[0] > g[1] > 0
    j = charges(a, p)
    delta = np.array([dot(x, v) for x, v in zip(a, p)])
    check(delta.sum(), 0)
    roots = -delta/g
    off, residual = 0., 0.
    for i in range(2):
        w, u = np.linalg.eigh(p[i])
        b = a[i]+roots[i]*p[i]
        q = u.conj().T @ j[i] @ u
        d = w[None, :]-w[:, None]
        cross = abs(d) > 1e-10
        off += np.sum(abs(q[cross]/d[cross])**2)
        residual += np.sum(abs((u.conj().T @ b @ u)[~cross])**2)
    inertia = dot(a, a)
    lag = (roots[0]-roots[1])**2/(1/g[0]+1/g[1])
    check(lag+off+residual, inertia)
    flipped = a+2*roots[:, None, None]*p
    check(charges(flipped, p), j)
    check(dot(flipped, flipped), inertia)
    for i in range(2):
        check(dot(flipped[i], p[i]), -delta[i])
    signs = []
    for t in (-.25, .25):
        state = a+t*p
        check(dot(state, state), inertia+g.sum()*t*t)
        check(dot(state, p), g.sum()*t)
        check(charges(state, p), j)
        rates = [dot(y, v) for y, v in zip(state, p)]
        signs.append(int(rates[0]*rates[1] < 0))
        for x, v in zip(state, p):
            channel(x, v)
    return roots, off, residual, lag/inertia, signs


def random_family(n):
    # Project a fresh Gaussian onto the orthogonal complement of the constraint rows.
    rng = np.random.default_rng(SEED+n)
    b = basis(n)
    m = len(b)
    rates, offsets, nonzero = [], [], 0
    for _ in range(COUNT):
        h = rng.standard_normal((2, m))
        _, u = np.linalg.eigh(h @ h.T)
        # Fix arbitrary eigensolver signs for replay with the same Gaussian draw.
        if u[np.argmax(abs(u[:, 0])), 0] > 0:
            u[:, 0] *= -1
        if np.linalg.det(u) > 0:
            u[:, 1] *= -1
        h = u[:, ::-1].T @ h
        h *= sqrt(14/dot(h, h))
        p = np.einsum("ai,ijk->ajk", h, b)
        rows = [h, np.stack((h[1], -h[0]))]
        for k in 1j*b:
            tangent = k @ p-p @ k
            rows.append(np.einsum("aij,kji->ak", tangent, b).real)
        c = np.array(rows).reshape(len(rows), -1)
        assert np.linalg.matrix_rank(c, tol=1e-10) == n*n+1
        ortho, _ = np.linalg.qr(c.T, mode="reduced")
        x = rng.standard_normal(2*m)
        x -= ortho @ (ortho.T @ x)
        x *= sqrt(14/dot(x, x))
        a = np.einsum("ai,ijk->ajk", x.reshape(2, m), b)
        roots, off, residual, z2, signs = history(a, p)
        assert min(roots) < 0 < max(roots)
        if n == 2:
            check([off, residual, z2], [0, 0, 1])
        nonzero += int(off > 1e-9)
        rates.append(signs)
        offsets.append(z2)
    return dict(n=n, samples=COUNT, charged=nonzero, opposite=np.sum(rates, axis=0).tolist(),
                mean_lag_fraction=rounded(np.mean(offsets)))


def example():
    p = np.array([np.diag([2., 0., -2.]), np.diag([1., -2., 1.])])
    c = np.zeros((3, 3))
    c[0, 1] = c[1, 0] = 1
    a = np.array([p[0]+c, -4*p[1]/3-2*c/3])
    roots, off, residual, lag, _ = history(a, p)
    moved = a.copy()
    moved[0] += p[0]/2
    check(charges(moved, p), charges(a, p))
    table = []
    for t in (-1.5, -1., -.5, 0., .5, 1., 4/3, 2.):
        def gap(i, s, base=a):
            w = np.linalg.eigvalsh((base[i]+s*p[i])[:2, :2])
            return w[1]-w[0]
        radii, rates = [], []
        for i in (0, 1):
            q = a[i]+t*p[i]
            radii.append(rounded(dot(q, q)))
            rates.append(rounded(dot(q, p[i])))
            ds = .001
            g = gap(i, t)
            second = sum(w*gap(i, t+j*ds) for j, w in
                         zip(range(-2, 3), (-1, 16, -30, 16, -1)))/(12*ds*ds)
            check(g**3*second, 16, 1e-4)
        check(gap(1, t, moved), gap(1, t))
        check(gap(0, t, moved), gap(0, t+.5))
        table.append(dict(t=rounded(t), size_squared=radii, dilation=rates))
    return dict(minima=list(map(rounded, roots)), charge_cost=rounded(off),
                residual=rounded(residual), lag_fraction=rounded(lag), frames=table)


def vacancy(n):
    # Direct sum of all active subsets, each occupied position having energy 1 or 2.
    words = list(product(range(3), repeat=n))
    active = [(indices, labels) for k in range(n+1)
              for indices in combinations(range(n), k) for labels in product((1, 2), repeat=k)]
    dim = len(words)
    j = np.zeros((dim, dim))
    direct = np.zeros_like(j)
    for col, (indices, labels) in enumerate(active):
        state = dict(zip(indices, labels))
        word = tuple(state.get(i, 0) for i in range(n))
        j[words.index(word), col] = 1
        for site, label in state.items():
            if label == 2:
                for other in set(range(n))-set(indices):
                    d = dict(state)
                    d[site] = d[other] = 1
                    new = tuple(sorted(d))
                    row = active.index((new, tuple(d[i] for i in new)))
                    direct[row, col] = direct[col, row] = 1
    check(j.T @ j, np.eye(dim))
    # Construct the fixed-carrier generator separately from two-site operators.
    lower = np.eye(3)[[1]].T @ np.eye(3)[[2]]
    create = np.eye(3)[[1]].T @ np.eye(3)[[0]]
    carrier = np.zeros_like(j)
    for i, h in permutations(range(n), 2):
        term = np.ones((1, 1))
        for k in range(n):
            term = np.kron(term, lower if k == i else create if k == h else np.eye(3))
        carrier += term+term.T
    check(carrier @ j, j @ direct)
    energy = np.diag([sum(w) for w in words])
    check(energy @ carrier, carrier @ energy)
    count = np.count_nonzero(words, axis=1)
    state = np.array([int(sum(w) == 2 and max(w) == 2) for w in words])/sqrt(n)
    w, v = np.linalg.eigh(carrier)
    a, b = np.linalg.eigh(direct)
    values = []
    for fraction in (0, .25, .5, .75, 1.):
        t = pi*fraction/sqrt(2*(n-1))
        out = v @ (np.exp(-1j*w*t)*(v.T @ state))
        other = b @ (np.exp(-1j*a*t)*(b.T @ j.T @ state))
        check(j @ other, out)
        check(np.vdot(out, energy @ out), 2)
        values.append(rounded(count @ abs(out)**2))
    return dict(sites=n, dimension=dim, occupied=values)


def readout(m, dims, weights, length, mixed=False):
    # A single relative-phase standard, no access to superpositions of total energies.
    d = sum(dims)
    assert d <= m and len(dims) == len(weights)
    h = np.repeat(np.arange(len(dims)), dims)
    fourier = np.exp(2j*pi*np.outer(np.arange(d), np.arange(m))/m)/sqrt(m)
    enc = np.sqrt(np.repeat(m*np.array(weights)/dims, dims))[:, None]*fourier
    ref = np.sin(pi*np.arange(1, length+1)/(length+1))*sqrt(2/(length+1))
    joint = np.kron(enc, ref[:, None])
    total = (h[:, None]+np.arange(length)).ravel()
    decision = np.zeros((m, m))
    for level in np.unique(total):
        loc = np.flatnonzero(total == level)
        frame = fourier[loc//length]
        check(frame @ frame.conj().T, np.eye(len(loc)))
        if mixed:
            for k in range(length):
                sub = loc % length == k
                decision += abs(frame.conj().T @ (joint[loc]*sub[:, None]))**2
        else:
            decision += abs(frame.conj().T @ joint[loc])**2
    check(decision.sum(0), 1)
    # The columns are conditional outcome distributions for individual inputs.
    acc = np.trace(decision)/m
    vec = np.sqrt(np.multiply(dims, weights))
    corr = np.correlate(vec, vec, mode="full")
    r = np.zeros((length, length))
    for i, k in product(range(length), repeat=2):
        if abs(i-k) < len(dims) and (not mixed or i == k):
            r[i, k] = corr[len(dims)-1+i-k]/m
    check(ref @ r @ ref, acc)
    optimum = np.linalg.eigvalsh(r)[-1]
    if len(dims) == 2:
        check(optimum, acc)
    return dict(m=m, dims=dims, weights=weights, levels=length, mixed=mixed,
                score=rounded(acc), optimum=rounded(optimum)), decision


def symmetrize(table):
    m = len(table)
    perms = np.array(list(permutations(range(m))))
    return table[perms[:, :, None], perms[:, None, :]].mean(axis=0)


def experiment():
    runs, tables = [], []
    for dims in ([2, 2], [3, 3]):
        for length in (1, 2, 3, 5):
            for mixed in (False, True):
                row, table = readout(8, dims, [.5, .5], length, mixed)
                runs.append(row)
                if length == 2:
                    tables.append(symmetrize(table))
    check(tables[0], tables[3])
    check(tables[0].diagonal(), 3/8)
    check(tables[1].diagonal(), 1/4)
    # Attack the product premise. A degenerate ancillary qubit has a constant
    # marginal, yet the joint Bell labels carry two of the three challenge bits.
    bells = np.array([[1,0,0,1], [1,0,0,-1], [0,1,1,0], [0,1,-1,0]])/sqrt(2)
    states = []
    for x in range(8):
        v = bells[x % 4]
        check(v.reshape(2, 2).T @ v.reshape(2, 2), np.eye(2)/2)
        states.append(np.kron(np.eye(2)/2, np.outer(v, v)))
    povm = [rho.copy() for rho in states]
    check(sum(povm), np.eye(8))
    assisted = sum(np.trace(e @ rho) for e, rho in zip(povm, states))/8
    for dims in ([1, 2, 1], [1, 3, 2]):
        for length in (2, 4, 6):
            runs.append(readout(8, dims, [.2, .3, .5], length)[0])
    n = 1024
    def chance(u, v, indices):
        return sum(comb(n, j)*u**j*(v-u)**(n-j) for j in indices)/v**n
    tails = [chance(1, 4, range(320, n+1)), chance(3, 8, range(320))]
    return dict(readouts=runs, assisted=rounded(assisted), matched=[rounded(x[0, 0]) for x in tables],
                binomial=[format(p, ".8g") for p in tails],
                error_ceiling=rounded(exp(-2*n*(1/16-.01)**2)))


def main():
    result = dict(seed=SEED, example=example(), histories=[random_family(n) for n in (2, 3, 4)],
                  equivalent=[vacancy(n) for n in (2, 3, 4)], **experiment())
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
