"""Finite checks for research note 20. Print JSON, no external inputs."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json
from math import log2, sqrt

import numpy as np


def near(a, b):
    assert np.allclose(a, b, atol=2e-12, rtol=0)


def dec(x):
    return round(float(x), 12) or 0.0


def entropy(prob):
    return -sum(p*log2(p) for p in prob if p > 1e-14)


def pair_stats(name, psi):
    amp = psi.reshape(2, 2)
    joint = amp**2
    eigen = np.linalg.eigvalsh(amp @ amp.T)
    h = entropy(eigen)
    z = entropy(joint.sum(0)) + entropy(joint.sum(1)) - entropy(joint.flat)
    xx = psi @ psi[::-1]
    return dict(pair=name, local_entropy=dec(h), shared_z=dec(z),
                equal_z=dec(joint.trace()), xx=dec(xx),
                return_after_z=dec(np.sum(joint**2)))


def sector(n):
    # Consecutive pairs from newest to oldest. The two sign blocks are separate.
    return slice((4**n-1)//3, (4**(n+1)-1)//3)


def finite_step(psi, top):
    dim = sector(top).stop
    v = np.zeros((dim, dim))
    for n in range(top):
        v[sector(n+1), sector(n)] = np.kron(psi[:, None], np.eye(4**n))
    bottom = np.eye(dim) - v @ v.T
    cap = np.zeros_like(v)
    cap[sector(top), sector(top)] = np.eye(4**top)
    step = np.block([[v, bottom], [cap, v.T]])
    near(step.T @ step, np.eye(2*dim))
    near(step @ step.T, np.eye(2*dim))
    swap = np.r_[dim:2*dim, :dim]
    near(step[swap][:, swap], step.T)
    return step, v, bottom


def ages(v, q, n, bell):
    power = np.eye(len(v))
    total = np.zeros((4**n, 4**n))
    ranks = []
    for age in range(n+1):
        sub = power[sector(n), sector(n-age)]
        defect = q[sector(n-age), sector(n-age)]
        proj = sub @ defect @ sub.T
        near(proj @ proj, proj)
        near(total @ proj, 0)
        total += proj
        ranks.append(int(np.linalg.matrix_rank(proj, tol=1e-9)))
        if bell:
            # Interleave to group the two arms and trace each one out.
            axes = [*range(0, 2*n, 2), *range(1, 2*n, 2)]
            order = np.arange(4**n).reshape([2]*(2*n)).transpose(axes).ravel()
            rho = proj[order][:, order].reshape([2**n]*4)/ranks[-1]
            for i in (0, 1):
                near(np.trace(rho, axis1=i, axis2=i+2), np.eye(2**n)/2**n)
        power = v @ power
    near(total, np.eye(4**n))
    return ranks


def log_index(x, t):
    # The oldest bit is the most significant in x but the last pair in the path.
    return sum(3*((x >> j) & 1)*4**(t-1-j) for j in range(t))


def reverse(step, t, meter):
    # Keep the meter untouched. Do not collapse the sign after failed removals.
    state = np.zeros((len(step), meter.shape[1]))
    for x in range(2**t):
        state[sector(t).start+log_index(x, t)] = meter[x]/sqrt(2**t)
    survival = []
    for k in range(1, t+1):
        state = step.T @ state
        near(np.sum(state**2), 1)
        survival.append(dec(np.sum(state[sector(t-k)]**2)))
    return survival


def split_return(meter):
    # Separate calculation with a fixed register of logical pairs.
    rows = meter.copy()
    result = []
    while len(rows) > 1:
        rows = (rows[::2]+rows[1::2])/2
        result.append(dec(np.sum(rows**2)/len(rows)))
    return result


def partitions(step, t):
    m = 2**t
    scores = Counter()
    for indices in combinations(range(m), m//2):
        labels = np.zeros(m, dtype=int)
        labels[list(indices)] = 1
        meter = np.eye(2)[labels]
        curve = reverse(step, t, meter)
        near(curve, split_return(meter))
        scores[sum(curve)] += 1
    parity = [x.bit_count() % 2 for x in range(m)]
    curve = reverse(step, t, np.eye(2)[parity])
    return dict(t=t, binary_maps=sum(scores.values()), parity=curve, minimum=min(scores),
                maximum=max(scores), at_maximum=scores[max(scores)])


def codes(step, t, b):
    d = 2**b
    x = np.arange(2**t)
    rows = []
    for order, labels in (("oldest", x >> (t-b)), ("newest", x % d)):
        meter = np.eye(d)[labels]
        curve = reverse(step, t, meter)
        near(curve, split_return(meter))
        # XOR the function out of the register before reversing.
        undone = meter[np.arange(len(x))[:, None], np.arange(d) ^ labels[:, None]]
        near(reverse(step, t, undone), np.ones(t))
        rows.append(dict(order=order, survival=curve, depth=sum(curve)))
    return dict(t=t, bits=b, codes=rows)


def weak(step, t, b, error):
    d = 2**b
    labels = np.arange(2**t) >> (t-b)
    meter = np.where(np.eye(d)[labels], sqrt(1-error), sqrt(error/(d-1)))
    curve = reverse(step, t, meter)
    near(curve, split_return(meter))
    return dict(t=t, bits=b, error=error, full_return=curve[-1])


def direction(m):
    # Each ordered pair is (near, far). Time reversal reverses the frames.
    counts = [0, 0]
    for letters in product((0, 1), repeat=m+2):
        rows = list(zip(letters[1:], letters))
        for i, seq in enumerate((rows, rows[::-1])):
            fits = [all(u[j] == v[1-j] for u, v in zip(seq, seq[1:])) for j in (0, 1)]
            assert fits[i]
            counts[i] += int(fits[1-i])
    return dict(transitions=m, strings=2**(m+2), ambiguous=counts)


def replay(r):
    words = list(product((0, 1), repeat=r))
    changes = [0, 0]
    def outputs(source, left, right, connected):
        # Read both ports for one period in the same order.
        a, b = [], []
        for _ in range(r):
            a.append(source[0] if connected else left[0])
            b.append(source[0] if connected else right[0])
            source, left, right = (w[1:]+w[:1] for w in (source, left, right))
        return (tuple(a), tuple(b))

    for word in words:
        baseline = outputs(word, word, word, True)
        assert baseline == outputs(word, word, word, False)
        for j in range(r):
            altered = word[:j]+(1-word[j],)+word[j+1:]
            for i, connected in enumerate((True, False)):
                current = outputs(altered, word, word, connected)
                changes[i] += sum(a != b for x, y in zip(current, baseline)
                                  for a, b in zip(x, y))
    tv = []
    for t in range(1, 2*r+2):
        hist = Counter((w*3)[:t] for w in words)
        diff = sum(abs(Fraction(hist[x], len(words))-Fraction(1, 2**t))
                   for x in product((0, 1), repeat=t))
        tv.append(str(diff/2))
    return dict(period=r, changed_ports=changes, transcript_tv=tv)


def main():
    top = 4
    pairs = {"Bell": np.array([1, 0, 0, 1])/sqrt(2),
             "biased": np.array([sqrt(3), 0, 0, 1])/2,
             "product": np.ones(4)/2,
             "rotated": np.array([1, 1, 1, -1])/2,
             "fixed": np.array([1., 0, 0, 0])}
    results = []
    for name, psi in pairs.items():
        step, v, q = finite_step(psi, top)
        ranks = ages(v, q, top, name == "Bell")
        results.append(dict(**pair_stats(name, psi), ranks=ranks))
        if name == "Bell":
            bell = step
    data = dict(top=top, dimension=len(bell), pairs=results,
                codes=[codes(bell, top, b) for b in range(1, top+1)],
                partitions=[partitions(bell, t) for t in (1, 2, 3)],
                weak=[weak(bell, top, b, e) for b in (1, 2, 4) for e in (0, .01, .25, .5)],
                direction=[direction(m) for m in range(1, 13)],
                replay=[replay(r) for r in (1, 2, 4, 6)])
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
