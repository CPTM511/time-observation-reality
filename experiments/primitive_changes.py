"""Note 4. Finite response, independent record checks and one published summary.
Run from any directory with pinned NumPy and assertions enabled.
"""
from itertools import combinations, permutations, product
from fractions import Fraction as F
import json
import math
from pathlib import Path

import numpy as np

P = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])


def at(a, j, n):
    return np.kron(np.kron(np.eye(2**j), a), np.eye(2**(n-j-1)))


def check(x, y):
    np.testing.assert_allclose(x, y, atol=1e-8, rtol=0)


def inner(a, b):
    return np.vdot(a, b).real/len(a)


def bracket(a, b):
    return 1j*(a@b-b@a)


def comm_matrix(a):
    eye = np.eye(len(a))
    return np.kron(a, eye)-np.kron(eye, a.T)


def synthetic_response(weights, rng):
    """The site labels and the physical axes stay inside this input generator."""
    n = len(weights)
    d = 2**n
    u = np.linalg.qr(rng.normal(size=(d, d))+1j*rng.normal(size=(d, d)))[0]
    r = np.zeros((d*d, d*d), complex)
    for i, j in combinations(range(n), 2):
        if weights[i, j]:
            for a, b in product(P, repeat=2):
                f = u@at(a, i, n)@at(b, j, n)@u.conj().T
                r += weights[i, j]**2*(np.eye(d*d)-np.kron(f, f.T))/2
    return r


def recover(r, rng):
    """Input is just the matrix of the response superoperator in row-major order."""
    d = math.isqrt(len(r))
    unit = np.eye(d).flatten()/np.sqrt(d)
    proj = np.eye(d*d)-np.outer(unit, unit)
    choi = r.reshape([d]*4).transpose(0, 2, 1, 3).reshape(r.shape)/d
    cov = -2*proj@choi@proj
    ev, vec = np.linalg.eigh(cov)
    assert ev.min() > -1e-9
    active = vec[:, ev > 1e-9]
    # Dagger invariance gives a Hermitian basis within degenerate eigenblocks.
    swap = np.arange(d*d).reshape(d, d).T.flatten()
    check(cov, cov.conj()[np.ix_(swap, swap)])
    # Rebuild R from the middle term, including the part erased by projection.
    middle = d*cov.reshape([d]*4).transpose(0, 2, 1, 3).reshape(r.shape)
    square = (middle@np.eye(d).flatten()).reshape(d, d)
    check(r, (np.kron(square, np.eye(d))+np.kron(np.eye(d), square.T)-2*middle)/4)
    # Solve the normalizer of the range, then check the full covariance symmetry.
    orth = np.eye(d*d)-active@active.conj().T
    gram = np.outer(unit, unit).astype(complex)
    for f in active.T:
        m = orth@comm_matrix(f.reshape(d, d))
        gram += m.conj().T@m
    vals, vs = np.linalg.eigh(gram)
    null = vs[:, vals < 1e-9]
    for v in null.T:
        b = comm_matrix(v.reshape(d, d))
        check(b@cov, cov@b)
    size = null.shape[1]
    if 2**(size//3) != d:
        return size, None

    # Resolve the ideals with a generic element of the symmetry algebra.
    a = rng.normal(size=(d, d))+1j*rng.normal(size=(d, d))
    h = (null@(null.conj().T@(a+a.conj().T).flatten())).reshape(d, d)
    vals, vs = np.linalg.eigh(null.conj().T@comm_matrix(h)@null)
    assert sum(vals > 1e-7) == size//3
    assert np.min(np.diff(vals[vals > 1e-7])) > 1e-7
    triples = []
    for v in vs[:, vals > 1e-7].T:
        f = (null@v).reshape(d, d)*np.sqrt(d/2)
        x, y = f+f.conj().T, 1j*(f-f.conj().T)
        triples.append([x, y, bracket(x, y)/2])
    for i, t in enumerate(triples):
        for a in t:
            check(a@a, np.eye(d))
            for b in triples[:i]:
                for c in b:
                    check(bracket(a, c), 0)

    def q(a):
        return inner(a, (r@a.flatten()).reshape(d, d))

    w2 = np.zeros((len(triples), len(triples)))
    for i, j in combinations(range(len(triples)), 2):
        guesses = [(q(a)+q(b)-q(a@b))/8 for a, b in product(triples[i], triples[j])]
        check(guesses, guesses[0])
        w2[i, j] = w2[j, i] = guesses[0]
    # Use higher supports, absent from the pair inversion, as a consistency test.
    for k in range(1, len(triples)+1):
        for group in combinations(range(len(triples)), k):
            a = np.eye(d)
            for i in group:
                a = a@triples[i][0]
            check(q(a), 6*w2[list(group)].sum()-4*w2[np.ix_(group, group)].sum())
    return size, w2


def graph_checks(length):
    rng = np.random.default_rng(271828)
    tests = {
        "weighted_star": (4, [(0, 1, 1), (0, 2, 0.5), (0, 3, 1/3)]),
        "path": (4, [(0, 1, 1), (1, 2, 1), (2, 3, 1)]),
        "complete": (4, [(i, j, 1) for i, j in combinations(range(4), 2)]),
        "triangle": (3, [(0, 1, 1), (1, 2, 1), (0, 2, 1)]),
    }
    result = {}
    for name, (n, edges) in tests.items():
        g = np.zeros((n, n))
        for i, j, w in edges:
            g[i, j] = g[j, i] = w
        size, recovered = recover(synthetic_response(g, rng), rng)
        if name == "triangle":
            assert size == 36 and recovered is None
        else:
            assert size == 3*n
            error = min(np.max(np.abs(recovered[np.ix_(p, p)]-g*g))
                        for p in permutations(range(n)))
            assert error < 1e-8
            if name == "weighted_star":
                central = np.argmax(np.sum(recovered > 1e-8, axis=1))
                links = recovered[central]
                predicted = np.pi/4*np.sqrt(np.sum(1/links[links > 1e-8]))
                check(predicted, length)
        result[name] = dict(symmetry_dimension=size, recovered=recovered is not None)
    return result


def star(g, angles, s):
    """Exact matrix propagation. Angles are desired Bloch rotations at unit parameter."""
    n = len(g)+1
    h = sum(a/2*at(P[2], 0, n)@at(P[0], j+1, n) for j, a in enumerate(angles))
    val, vec = np.linalg.eigh(h)
    u = (vec*np.exp(-1j*s*val))@vec.conj().T
    basis = np.eye(2**n)[:, [0, 2**(n-1)]]
    states = u@basis
    differences, means = [], []
    for j in range(1, n):
        bits = np.array([np.diag(states.conj().T@at(a, j, n)@states).real for a in P])
        differences.append(np.linalg.norm(bits[:, 0]-bits[:, 1])/2)
        means.append(bits.mean(axis=1))
    check(differences, np.abs(np.sin(s*np.array(angles))))
    length = abs(s)*np.linalg.norm(np.array(angles)/2/np.array(g))
    return float(length), np.array(differences), np.array(means), states


def record_checks():
    g = [1, 0.5, 1/3]
    full = [math.pi/2]*3
    length, reads, _, states = star(g, full, 1)
    check(length, math.pi*math.sqrt(14)/4)
    check(reads, 1)
    left = star(g, full, -0.5)
    right = star(g, full, 0.5)
    check(left[1], right[1])
    check(left[2], right[2])
    # Test the coherent and branch-dephased states on all proper subsystems.
    psi = states.sum(axis=1)/np.sqrt(2)
    delta = np.outer(psi, psi.conj())-states@states.conj().T/2
    for i in range(4):
        check(np.trace(delta.reshape([2]*8), axis1=i, axis2=i+4), 0)
    check(np.trace(delta@np.kron(P[0], np.kron(P[2], np.kron(P[2], P[2])))), 1)

    # One shared blank boundary, one fixed generator, four memories.
    def mixed(u):
        return star([1]*4, [1, 1, 1, 2], u)
    t, h = math.pi/3, 1e-5
    _, r, _, _ = mixed(t)
    check(r, math.sqrt(3)/2)
    def total(rec):
        x = (1+np.sqrt(np.clip(1-rec**2, 0, 1)))/2
        return -np.sum(x*np.log(x)+(1-x)*np.log(1-x))
    a, b = mixed(t-h)[1], mixed(t+h)[1]
    check((b-a)/(2*h), [0.5, 0.5, 0.5, -1])
    slope = (total(b)-total(a))/(2*h)
    check(slope, np.sqrt(3)*np.log(3)/4)
    ratios = [float(np.linalg.norm(np.ones(4), ord=q)) for q in (1, 2, np.inf)]
    assert ratios == [4, 2, 1]
    return dict(weighted_perfect_length=round(length, 10),
                four_to_one_ratios=ratios,
                readout_success=round(float((1+r[0])/2), 10),
                contrast_slopes=[0.5, 0.5, 0.5, -1],
                total_correlation_slope=round(float(np.sqrt(3)*np.log(3)/4), 10))


def ion_check():
    """Published five-ion column. Use rational arithmetic on rounded inputs."""
    data = json.loads(Path(__file__).with_name("monz_five.json").read_text())
    p, dp, c, dc = [F(data[key]) for key in ("agreement", "agreement_sd", "coherence", "coherence_sd")]
    levels = []
    for m in (0, 3):
        a, b = p-m*dp, c-m*dc
        threshold = F(9, 10)
        cap = threshold*(1-a)/(1-threshold)
        assert cap < b <= a
        levels.append(dict(sd_shift=m, dephasing_ceiling=float(cap),
                           coherence=float(b), critical_threshold=str(b/(1-a+b)),
                           retained_fraction_min=str((b-cap)/(a-cap))))
    return levels


if __name__ == "__main__":
    records = record_checks()
    graphs = graph_checks(records["weighted_perfect_length"])
    print(json.dumps(dict(graphs=graphs, records=records, ions=ion_check()), indent=2))
