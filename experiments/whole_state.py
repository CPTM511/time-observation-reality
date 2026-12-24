"""Synthetic finite universes, research note 3. NumPy only. No empirical inputs."""
from itertools import combinations
import json

import numpy as np

I = np.eye(8)
x = np.array([[0, 1], [1, 0]])
y = np.array([[0, -1j], [1j, 0]])
z = np.diag([1, -1])


def site(a, i):
    return np.kron(np.kron(np.eye(2**i), a), np.eye(2**(2-i)))


sites = np.array([[site(p, i) for p in (x, y, z)] for i in range(3)])
X, Y, Z = sites.transpose(1, 0, 2, 3)
n = (I-Z)/2
pairs = [(0, 1), (1, 2)]


def check(a, b):
    np.testing.assert_allclose(a, b, atol=2e-10, rtol=0)


def fn(h, f):
    e, u = np.linalg.eigh(h)
    return (u*f(e)) @ u.conj().T


def gibbs(h):
    g = fn(h, lambda w: np.exp(-w))
    return g/np.trace(g)


def center(h):
    return h-np.trace(h)*I/8


def bracket(a, b):
    return 1j*(a@b-b@a)


def inner(a, b):
    return (np.vdot(a, b)/8).real


def graph(k, parts):
    return [(i, j) for i, j in combinations(range(3), 2)
            if max(np.linalg.norm(bracket(bracket(k, a), b))
                   for a in parts[i] for b in parts[j]) > 1e-8]


def infer(k, directions):
    # Neither the original factor labels nor the original Pauli bases enter.
    g = np.array([[inner(d, e) for d in directions] for e in directions])
    v, u = np.linalg.eigh(g)
    assert min(v) > 1e-8
    basis = np.einsum("ij,jkl->ikl", (u/np.sqrt(v)).T, directions)
    h = directions[0]
    adj = np.array([[inner(a, bracket(h, b)) for b in basis] for a in basis])
    check(adj, -adj.T)
    w, q = np.linalg.eigh(adj.T@adj)
    check(w[:3], 0)
    blocks = []
    for j in (3, 5, 7):
        assert w[j]-w[j-1] > 1e-6
        check(w[j], w[j+1])
        a, b = np.einsum("ij,jkl->ikl", q[:, j:j+2].T, basis)
        blocks.append([a, b, bracket(a, b)/2])
    for i, part in enumerate(blocks):
        for a in part:
            check(a@a, I)
            for other in blocks[:i]:
                for b in other:
                    check(bracket(a, b), 0)
    edges = graph(k, blocks)
    if not edges:
        return edges, None
    assert len(edges) == 2
    i, j = [v for v in range(3) if sum(v in edge for edge in edges) == 1]
    u = fn(k, lambda a: np.exp(-1j*np.pi*a))
    m = np.array([[inner(u.conj().T@b@u, a) for a in blocks[i]] for b in blocks[j]])
    return edges, np.linalg.svd(m, compute_uv=False)


def recover(k, rng):
    # Hide both the computational basis and the site grouping.
    u = np.linalg.qr(rng.normal(size=(8, 8))+1j*rng.normal(size=(8, 8)))[0]
    h = u@k@u.conj().T
    mix = np.linalg.qr(rng.normal(size=(9, 9)))[0]
    lines = np.einsum("ij,jkl->ikl", mix, sites.reshape(9, 8, 8))
    log0 = fn(gibbs(h), np.log)
    lines = [center(log0-fn(gibbs(h+0.2*u@d@u.conj().T), np.log)) for d in lines]
    return infer(-center(log0), lines)


def trial(h, rng):
    rho = gibbs(h)
    k = -center(fn(rho, np.log))
    check(k, center(h))
    edges = graph(k, sites)
    gains = None
    for _ in range(4):
        recovered, values = recover(k, rng)
        assert len(recovered) == len(edges)
        if values is not None:
            # Compare with the physical transfer computed directly in the original axes.
            propagator = fn(h, lambda a: np.exp(-1j*np.pi*a))
            ref = [[inner(propagator.conj().T@b@propagator, a)
                    for a in sites[0]] for b in sites[2]]
            check(values, np.linalg.svd(ref, compute_uv=False))
            gains = [round(abs(float(v)), 9) for v in values]
    u = fn(k, lambda a: np.exp(-1j*np.pi*a))
    check(u@rho@u.conj().T, rho)
    change = u@(X[0]@rho@X[0]-rho)@u.conj().T
    signal = np.trace(n[2]@change).real
    return len(edges), signal, u, gains


def main():
    rng = np.random.default_rng(314159)
    isolated = 2*n[0]+3*n[1]+4*n[2]
    diagonal = 2*n[0]+sum(w*(I-Z[i]@Z[j])/2 for w, (i, j) in zip([3, 4], pairs))
    transfer = 3*sum(n)+sum((X[i]@X[j]+Y[i]@Y[j])/(2*np.sqrt(2)) for i, j in pairs)
    spectrum = [0, 2, 3, 4, 5, 6, 7, 9]
    expected = (np.tanh(1)+2*np.tanh(1.5)+np.tanh(2))/4
    out = {}
    for name, h in zip(("isolated", "diagonal", "transfer"), (isolated, diagonal, transfer)):
        e, v = np.linalg.eigh(h)
        check(e, spectrum)
        check(v.conj().T@gibbs(h)@v, np.diag(np.exp(-e)/np.exp(-e).sum()))
        count, gain, u, gains = trial(h, rng)
        assert count == (0 if name == "isolated" else 2)
        if name == "transfer":
            check(u.conj().T@n[2]@u, n[0])
            check(gain, expected)
        else:
            check(gain, 0)
            gain = 0.0
        if count:
            check(gains, [int(name == "transfer"), 0, 0])
        out[name] = dict(edges=count, endpoint_change=round(float(gain), 10),
                         endpoint_singular_values=gains)
    # A stationary change of reference at fixed physical dynamics.
    alt = gibbs(transfer+sum(n))
    check(bracket(transfer, alt), np.zeros_like(I))
    one = [1, 2, 4]
    gaps = []
    for r in (gibbs(transfer), alt):
        k = -fn(r, np.log)
        gap = np.linalg.eigvalsh(k[np.ix_(one, one)]) - k[0, 0].real
        gaps.append(np.rint(gap).astype(int).tolist())
        check(gap, gaps[-1])
    assert gaps == [[2, 3, 4], [3, 4, 5]]
    # Removing the elementary distinction can generate the entire traceless algebra.
    # Ignore Pauli phases. Anticommuting strings generate their product by a bracket.
    basis = {tuple(p if i == j else 0 for i in range(3)) for p in (1, 2, 3) for j in range(3)}
    basis.update({(3, 3, 0), (0, 3, 3)})
    while True:
        more = {tuple(a^b for a, b in zip(r, s)) for r, s in combinations(basis, 2)
                if sum(bool(a and b and a != b) for a, b in zip(r, s)) % 2}
        if more <= basis:
            break
        basis.update(more)
    assert len(basis) == 63
    print(json.dumps(dict(spectrum=spectrum, models=out, reference_gaps=gaps, mixed_basis_cases=12,
                          expanded_dimension=len(basis)), indent=2))


if __name__ == "__main__":
    main()
