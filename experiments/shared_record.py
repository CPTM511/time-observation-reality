"""Synthetic tests for research note 2. No data files or network access."""
from fractions import Fraction as F
from itertools import combinations, product
import json
from math import sqrt

import numpy as np

I = np.eye(2)
Z = np.diag([1., -1.])
signs = (-1, 1)
axes = np.array([[1., 0.], [-.5, sqrt(3)/2], [-.5, -sqrt(3)/2]])
c, eta = .6, .56


def spin(v):
    x, y = v
    return np.array([[0, x-1j*y], [x+1j*y, 0]])


def check(a, b):
    np.testing.assert_allclose(a, b, atol=2e-13, rtol=0)


def valid(effects):
    check(sum(effects), I)
    for e in effects:
        check(e.conj().T, e)
        assert np.linalg.eigvalsh(e)[0] >= -2e-13


def root(a):
    return np.diag(np.sqrt(np.diag((I+a*c*Z)/2)))


def sequential():
    # Each entry is the effect for the observable pair (early flag, late answer).
    out = {}
    for j, n in enumerate(axes):
        for a, b in product(signs, repeat=2):
            k = root(a)
            out[a, j, b] = k @ ((I+b*eta/sqrt(1-c*c)*spin(n))/2) @ k
            check(out[a, j, b], (I+a*c*Z+b*eta*spin(n))/4)
        valid([out[a, j, b] for a, b in product(signs, repeat=2)])
    return out


def planar_parent(js, visibility):
    """A mixture of projective measurements and fair output noise."""
    entries = []
    for s in product(signs, repeat=len(js)):
        if s[0] < 0:  # one representative per antipodal pair
            continue
        v = np.array(s) @ axes[list(js)]
        length = np.linalg.norm(v)
        if length < 1e-12:
            continue
        weight = visibility*length/(2**(len(js)-1))
        for t in signs:
            entries.append((dict(zip(js, (t*x for x in s))),
                            weight*(I+t*spin(v/length))/2))
    remainder = I-sum(e for _, e in entries)
    for s in product(signs, repeat=len(js)):
        entries.append((dict(zip(js, s)), remainder/2**len(js)))
    valid([e for _, e in entries])
    for j in js:
        for b in signs:
            check(sum(e for bits, e in entries if bits[j] == b),
                  (I+b*visibility*spin(axes[j]))/2)
    return entries


def local_models(table):
    def parent(js, score):
        entries = planar_parent(js, score/sqrt(1-c*c))
        joint = [(a, bits, root(a) @ e @ root(a)) for a in signs for bits, e in entries]
        valid([e for _, _, e in joint])
        for j in js:
            for a, b in product(signs, repeat=2):
                target = (I+a*c*Z+b*score*spin(axes[j]))/4
                check(sum(e for flag, bits, e in joint if flag == a and bits[j] == b),
                      target)
                if score == eta:
                    check(target, table[a, j, b])
    for js in combinations(range(3), 2):
        parent(js, eta)
    planar_parent((0, 1, 2), eta)
    parent((0, 1, 2), 2*sqrt(1-c*c)/3)  # exact boundary


def history(table):
    # Eight trusted input states. Enumerate every map from the flag to a query.
    states = [(I+s*op)/2 for op in [Z, *map(spin, axes)] for s in signs]
    count = 0
    for rho in states:
        prob = {key: np.trace(e @ rho).real for key, e in table.items()}
        static = {}
        for a in signs:
            p = sum(prob[a, 0, b] for b in signs)
            for answers in product(signs, repeat=3):
                # This construction knows rho. Its weights need not be affine in rho.
                static[a, answers] = p*np.prod([prob[a, j, b]/p
                                                for j, b in enumerate(answers)])
        check(sum(static.values()), 1)
        assert min(static.values()) >= 0
        for rule in product(range(3), repeat=2):
            for a, j in zip(signs, rule):
                for b in signs:
                    check(sum(w for (x, ans), w in static.items() if x == a and ans[j] == b),
                          prob[a, j, b])
            count += 1
    return count


def report():
    # An exact flip of a designated stored bit. A separate copy can bypass it.
    gains = []
    for flip in (1, -1):
        for route in ("memory", "copy"):
            correlation = F()
            for y, noise in product(signs, repeat=2):
                mass = (F(99, 100) if noise == 1 else F(1, 100))/2
                memory = y*flip
                response = (memory if route == "memory" else y)*noise
                correlation += mass*y*response
            gains.append(correlation)
    assert gains == [F(49, 50), F(49, 50), -F(49, 50), F(49, 50)]
    return [float(x) for x in gains]


def main():
    table = sequential()
    local_models(table)
    # Construct the supporting witness from the observed effects.
    flag = sum(a*table[a, 0, b] for a, b in product(signs, repeat=2))
    early = np.trace(flag @ Z).real/2
    late = sum(b*np.trace(e @ spin(axes[j])).real/6
               for (a, j, b), e in table.items())
    check([early, late], [c, eta])
    norms = [np.hypot(.6*a, .4*np.linalg.norm(np.array(bits) @ axes))
             for a in signs for bits in product(signs, repeat=3)]
    check(max(norms), 1)
    witness = .6*early+1.2*late
    assert witness > max(norms)
    result = dict(early=c, late=eta, subsets_of_three=4,
                  common_limit=round(2*sqrt(1-c*c)/3, 10),
                  pair_construction_limit=round((sqrt(3)-1)*sqrt(1-c*c), 10),
                  witness=round(witness, 10), witness_limit=round(max(norms), 10),
                  static_policy_checks=history(table),
                  report_correlations=report())
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
