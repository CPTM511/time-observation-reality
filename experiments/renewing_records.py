"""Exact finite return paths and closed quantum histories for research note 19."""
from collections import Counter
from fractions import Fraction
from itertools import product
import json
from math import log2, sqrt

import numpy as np


def write(z):
    u, v, a, b = z
    x = u[0] ^ v[0]
    return (u[1:]+(a[-1],), v[1:]+v[:1], (x,)+a[:-1],
            (x ^ a[-1] ^ b[-1],)+b[:-1])


def undo(z):
    u, v, a, b = z
    return ((a[0] ^ v[-1],)+u[:-1], v[-1:]+v[:-1], a[1:]+u[-1:],
            b[1:]+(u[-1] ^ a[0] ^ b[0],))


def label(z):
    return z[0][0] ^ z[1][0]


def mismatches(z):
    return sum(a != b for a, b in zip(*z[2:]))


def flip(z, port):
    other = list(z)
    x = z[port]
    other[port] = (1-x[0],)+x[1:]
    return tuple(other)


def disconnected(visible, hidden):
    # Monitor only input ports on the first copy and reader tracks on the second.
    return write(visible)[:2], write(hidden)[2:]


def classical(length, m):
    L = length
    span = 2*L+3
    counts = [Counter() for _ in range(span+1)]
    oriented = np.zeros((2, 2, 2), dtype=np.int64)
    trial = np.zeros((2, 2, 2), dtype=np.int64)
    total = 0
    for bits in product(range(2), repeat=2*(L+m)):
        z = (bits[:L], bits[L:2*L], bits[2*L:-m], bits[-m:])
        weight = 3**(m-mismatches(z))
        total += weight
        prior, later = undo(z), write(z)
        assert undo(later) == write(prior) == z
        assert mismatches(z) == mismatches(prior) == mismatches(later)
        assert later[2][0] == label(z) and prior[2][-1] == z[0][-1]
        for sign, sides in enumerate(((prior, later), (later, prior))):
            for direction, state in enumerate(sides):
                for reader in range(2):
                    oriented[sign, direction, reader] += weight*(label(state) == z[2+reader][0])
        ports, records = disconnected(z, z)
        assert ports+records == later
        for i in range(2):
            other = flip(z, i)
            assert mismatches(other) == mismatches(z)
            changed = write(other)
            _, replay = disconnected(other, z)
            for j in range(2):
                trial[i, 0, j] += weight*(changed[j+2][0] != later[j+2][0])
                trial[i, 1, j] += weight*(replay[j][0] != later[j+2][0])
        state, word = z, ()
        for n in range(span+1):
            counts[n][bits[2*L:]+word] += 1
            if n < span:
                word += (label(state),)
                state = write(state)
                assert state[2][0] == word[-1]
    assert total == 2**(2*L+m)*4**m
    tv = []
    for n, c in enumerate(counts):
        # All roots conditioned on the same two initial reader rows have equal weight.
        assert set(c.values()) == {2**max(0, 2*L-n)}
        assert len(c) == 2**(2*m+min(n, 2*L))
        tv.append(str(1-Fraction(len(c), 2**(2*m+n))))
    assert np.all(trial[:, 0, :] == total) and np.all(trial[:, 1, :] == 0)
    accuracy = [[[str(Fraction(int(v), total)) for v in pair] for pair in sectors]
                for sectors in oriented]
    return dict(length=L, cells=m, roots=2**(2*(L+m)), weight=total,
                transcript_tv=tv, oriented_scores=accuracy,
                changes=trial.tolist())


def evolution(m, mix=True):
    # Physical basis |A,B>. Rotate both rows. Mix only the returning logical bit.
    n = 1 << m
    matrix = np.zeros((n*n, n*n))
    for a, b in np.ndindex(n, n):
        old, error = a & 1, (b ^ a) & 1
        for x in (0, 1):
            aa = (a >> 1)+(x << (m-1))
            bb = (b >> 1)+((x ^ error) << (m-1))
            matrix[aa*n+bb, a*n+b] = (-1)**(x*old)/sqrt(2) if mix else int(x == old)
    assert np.allclose(matrix.T@matrix, np.eye(n*n), atol=1e-13, rtol=0)
    return matrix


def quantum(m):
    n = 1 << m
    u = evolution(m)
    labels = np.arange(n*n)//n
    syndrome = np.array([(a ^ b).bit_count() for a, b in np.ndindex(n, n)])
    weights = 3.**(m-syndrome)/(n*4**m)
    assert abs(weights.sum()-1) < 1e-13
    assert abs((u*weights)@u.T-np.diag(weights)).max() < 1e-13
    branches = np.diag(np.sqrt(weights))[None]
    rows = []
    for t in range(1, 2*m+3):
        moved = u@branches
        branches = np.stack([moved*((labels >= n//2) == x)[None, :, None]
                             for x in (0, 1)], axis=1).reshape(-1, n*n, n*n)
        flat = branches.reshape(len(branches), -1)
        gram = flat@flat.T
        assert np.max(abs(np.diag(gram)-2.**-t)) < 1e-13
        eig = np.linalg.eigvalsh(gram)
        assert min(eig) > -1e-13
        rows.append(dict(steps=t, rank=int(np.count_nonzero(eig > 1e-10)),
                         trace_distance=round(float(abs(eig-2.**-t).sum()/2), 12)))
        if t == m:
            # Histories list oldest label first. In A the newest is most significant.
            err = 0.
            for k, state in enumerate(branches):
                record = int(format(k, f"0{m}b")[::-1], 2)
                w = (state**2).sum(axis=1)
                assert w[labels != record].sum() < 1e-13
                err += sum(p*(record ^ (j % n)).bit_count() for j, p in enumerate(w))
            assert abs(err/m-.25) < 1e-13

    def echo(matrix):
        halfway = np.linalg.matrix_power(matrix, m)
        full = halfway@halfway
        match = labels[:, None] == labels[None, :]
        coherent = np.sum(match*full**2*weights[None, :])
        # Sum probabilities of paths with a nonselective measurement of row A halfway.
        dephased = sum(np.sum(match*(halfway[:, labels == i]@halfway[labels == i])**2
                              *weights[None, :]) for i in range(n))
        return [round(float(x), 12) for x in (coherent, dephased)]

    return dict(cells=m, rows=rows, first_row_error=0, second_row_error=round(float(err/m), 12),
                echo=echo(u), bypass=echo(evolution(m, False)))


def separation(links):
    # Unobserved intermediate spins in one equilibrium chain.
    pairs = Counter()
    for chain in product((0, 1), repeat=links+1):
        equal = sum(x == y for x, y in zip(chain, chain[1:]))
        pairs[chain[0], chain[-1]] += 3**equal
    total = sum(pairs.values())
    p = Fraction(pairs[0, 1]+pairs[1, 0], total)
    info = sum((n/total)*log2(4*n/total) for n in pairs.values())
    return dict(links=links, mismatch=str(p), shared_bits=round(info, 12))


def main():
    sizes = [(1, 1), (2, 2), (2, 3), (3, 2), (4, 3), (3, 4)]
    result = dict(classical=[classical(L, m) for L, m in sizes],
                  quantum=[quantum(m) for m in (1, 2, 3)],
                  separation=[separation(w) for w in (1, 2, 4, 8)])
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
