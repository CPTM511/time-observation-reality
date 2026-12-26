"""Exact register tests, quadrature of a diffraction channel and synthetic cosmological budgets."""
import json
from itertools import product
from math import exp, log, pi, sqrt
import numpy as np


def rnd(x):
    return float(f"{x:.10g}")


def step(word, u, block):
    # Reversible gates, even on uninitialized cells. C is controlled by u.
    for letter in word:
        if letter == "B":
            u ^= 1
        elif letter == "A" or (letter == "C" and u):
            block ^= 7
    return u, block


def logical(x):
    return int(x.bit_count() >= 2)


def clean(x):
    return 7*logical(x)


MASK = [0, 1, 2, 4]


def swap(x, env):
    return clean(x) ^ MASK[env], MASK.index(x ^ clean(x))


def replace(x, index, fresh):
    return ((x & ~(1 << index)) | (fresh << index), (x >> index) & 1)


def enumerate_orders():
    assert {(swap(x, e)) for x in range(8) for e in range(4)} == set(product(range(8), range(4)))
    for x, e in product(range(8), range(4)):
        assert swap(*swap(x, e)) == (x, e)
    words = ["ABCA", "ACBA"]
    for w, u, x in product(words, range(2), range(8)):
        assert step(w[::-1], *step(w, u, x)) == (u, x)
    matched = disconnected = recovered = perfect = bare = wrong_history = 0
    for w, incoming in product(words, product(range(2), repeat=3)):
        u, x0 = step(w, 0, 0)
        y = int(w == "ABCA")
        assert x0 == 7*y
        # Single-site logic after delivery. The replay always receives ABCA.
        matched += int(logical(x0) == y)
        disconnected += int(logical(step(words[0], 0, 0)[1]) == y)
        x = x0
        for i, bit in enumerate(incoming):
            x, _ = replace(x, i, bit)
        bare += int(logical(x) == y)
        for bath in product(range(4), repeat=3):
            x = x0
            waste = []
            good = True
            for i, (bit, z) in enumerate(zip(incoming, bath)):
                x, old = replace(x, i, bit)
                x, out = swap(x, z)
                waste.append((old, out))
                good &= x == x0
            perfect += good
            wrong_history += int(logical(x) != y)
            for i in range(2, -1, -1):
                old, out = waste[i]
                x, z = swap(x, out)
                x, bit = replace(x, i, old)
                assert bit == incoming[i] and z == bath[i]
            assert step(w[::-1], u, x) == (0, 0)
            recovered += 1
    return dict(word_and_replacements=16, active=matched, disconnected=disconnected,
                no_repair=bare, reversed=recovered, always_clean=perfect,
                wrong_final_majority=wrong_history)


def unannounced():
    # All three-site schedules and replacement values, with a clean thermal
    # limit. Follow a previously stored order while a second word can differ.
    perfect = bare = reverse = changed = cyclic = total = 0
    for start, next_bit, which, incoming in product(range(2), range(2),
                                                   product(range(3), repeat=3),
                                                   product(range(2), repeat=3)):
        total += 1
        x = direct = 7*start
        logbook = []
        for i, bit in zip(which, incoming):
            direct = replace(direct, i, bit)[0]
            damaged, old = replace(x, i, bit)
            x, syndrome = swap(damaged, 0)
            logbook.append((i, old, syndrome))
        new = step(["ACBA","ABCA"][next_bit], 0, 0)[1]
        # A reversible probe can be toggled using both majority values.
        pointer = logical(x) ^ logical(new)
        changed += int(pointer == (start ^ next_bit))
        cyclic += int(len(set(which)) == 3)
        perfect += int(x == 7*start)
        bare += int(logical(direct) == start)
        for i, old, syndrome in reversed(logbook):
            damaged, z = swap(x, syndrome)
            x, _ = replace(damaged, i, old)
            assert z == 0
        reverse += int(x == 7*start)
    return dict(total=total, old_restored=perfect, uncorrected=bare,
                complete_turnover=cyclic, probe=changed, reversed=reverse)


def independent_labels():
    # Each station identifies the repeated endpoint. It may give the other
    # two symbols independent local names, fixed across epochs or redrawn.
    rows = []
    for policy in ("fixed", "redrawn", "disconnected"):
        counts = [0]*5
        for first, current, a, b, c, d in product(range(2), repeat=6):
            def read(z, invert):
                word = ["ACBA", "ABCA"][z]
                if invert:
                    word = word.translate(str.maketrans("BC","CB"))
                return logical(step(word, 0, 0)[1])
            old = (read(first, a), read(first, b))
            new = tuple(read(0 if policy == "disconnected" else current, sign)
                        for sign in ((c, d) if policy == "redrawn" else (a, b)))
            ans = tuple(x ^ y for x, y in zip(old, new))
            target = first ^ current
            counts[0] += old[0] == first
            counts[1] += ans[0] == target
            counts[2] += ans[1] == target
            counts[3] += ans[0] == ans[1]
            counts[4] += ans == (target, target)
        rows.append(dict(policy=policy, total=64, first_correct=counts[0],
                         change_correct=counts[1:3], agree=counts[3], both_correct=counts[4]))
    return rows


def transfer(beta):
    # The two thermal parity bits are independent. Construct each transition
    # by enumerating the replacement value and all incoming parity pairs.
    p = exp(-beta)/(1+exp(-beta))
    weights = np.array([p**z.bit_count()*(1-p)**(2-z.bit_count()) for z in range(4)])
    dist = np.eye(8)[0]
    all_clean = 1.
    points = []
    for j in range(9):
        next_dist = np.zeros(8)
        for x, bit, z in product(range(8), range(2), range(4)):
            bad, _ = replace(x, j % 3, bit)
            new, _ = swap(bad, z)
            next_dist[new] += dist[x]*weights[z]/2
        dist = next_dist
        all_clean *= weights[0]
        assert abs(dist.sum()-1) < 1e-12
        if j in (0, 2, 8):
            points.append([j+1, rnd(all_clean), rnd(dist[0]),
                           rnd(sum(dist[x] for x in range(8) if logical(x) == 0))])
    # Four equally likely damage patterns, hidden from a local restorer.
    spectrum = np.kron(np.ones(4)/4, weights)
    optimum = sum(sorted(spectrum)[-4:])
    assert abs(optimum-weights[0]) < 1e-12
    return dict(x=beta, odd=rnd(p), optimum=rnd(optimum), checkpoints=points)


def pupil(f):
    # Quadrature in the two identical transverse coordinates separates.
    table = []
    for n in (16, 32, 64):
        pts, w = np.polynomial.legendre.leggauss(n)
        pts, w = pts/2, w/2
        kernel = np.sqrt(f*np.outer(w, w))*np.exp(-2j*pi*f*np.outer(pts, pts))
        gain = np.linalg.svd(kernel, compute_uv=False)
        power = gain[0]**4
        flat = abs(np.sqrt(w) @ kernel @ np.sqrt(w))**4
        hs = sum(gain**2)**2
        assert abs(hs-f**2) < 1e-10 and power+1e-10 >= flat
        table.append([n, rnd(flat), rnd(power), rnd(hs)])
    return dict(f=f, grids=table)


def damage():
    from itertools import combinations
    # All fair labels of a uniform three-bit word. At a fixed erased location,
    # lost conditional information is the fraction of pairs with different labels.
    edges = {}
    for a in combinations(range(8), 4):
        cut = sum(1 for x in a for j in range(3) if x ^ (1 << j) not in a)
        edges[cut] = edges.get(cut, 0)+1

    # Independent density-matrix check of the entropy step. Average over all
    # eight masks at unequal site hazards. Include a product and a GHZ state.
    def entropy(rho):
        vals = np.linalg.eigvalsh(rho)
        assert vals.min() > -1.e-10 and abs(vals.sum()-1) < 1.e-10
        return -sum(t*log(t) for t in vals if t > 1.e-13)

    def reset(rho, j):
        # Replacement by an independent maximally mixed qubit via a partial trace.
        y = rho.reshape((2,)*6)
        z = np.trace(y, axis1=j, axis2=3+j)
        return np.moveaxis(np.tensordot(np.eye(2)/2, z, axes=0), [0, 1], [j, j+3]).reshape(8,8)

    rng = np.random.default_rng(240026)
    hazards = [.2, .45, .75]
    excess = []
    for rank in [1, 2, 4, 8]:
        for _ in range(32):
            a = rng.normal(size=(8,rank))+1j*rng.normal(size=(8,rank))
            rho = a @ a.conj().T
            rho /= rho.trace()
            before = entropy(rho)
            after = 0.
            for mask in product(range(2), repeat=3):
                x, prob = rho, 1.
                for j, lost in enumerate(mask):
                    prob *= hazards[j] if lost else 1-hazards[j]
                    if lost:
                        x = reset(x,j)
                after += prob*entropy(x)
            excess.append(after-before-min(hazards)*(log(8)-before))
    prod = np.diag([1.]+[0.]*7)
    ghz = np.zeros((8,8))
    ghz[::7, ::7] = .5
    gain = [entropy(reset(v, 0))/log(2) for v in (prod, ghz)]
    assert min(excess) > -1.e-10 and np.allclose(gain, [1,2])
    return dict(boundary_counts=edges, random_matrices=len(excess), hazards=hazards,
                least_excess_nats=round(float(min(excess)), 8), one_erasure_bits=list(map(rnd, gain)))


def schedules():
    # Normalize c t0, a0, k_B T0 to one. Each contact has at least a fixed
    # fraction at risk. The sum below is only the thermal weight.
    rows = []
    for n in (10, 100, 1000, 10000):
        for p in (2/3, 1, 4/3):
            horizon = log(n) if p == 1 else (n**(1-p)-1)/(1-p)
            rows.append(dict(n=n, exponent=round(p, 6), reach=rnd(horizon),
                             thermal_weight=rnd(sum(j**(-p) for j in range(1,n+1)))))
    return rows


def epochs(sigma):
    # Fixed rulers. chi=c t0, a=(t/t0)^(2/3), K0=sqrt(chi/L0), F=1.
    emitted = paid = 0.
    rows = []
    for j in range(128):
        a = 2.**j
        b = (sqrt(a)+1/3)**2
        denom = (a*b)**sigma
        y, yr = b/denom, a/denom
        x = a*y
        assert abs(b*yr/x-1) < 1e-12
        stage = 8*(j+8)*y + 34*yr
        emitted += stage
        paid += 8*(j+8)*a*y+34*b*yr
        if j in (0, 4, 8, 16, 32, 64, 127):
            rows.append(dict(j=j, rho=rnd(b/a), send=rnd(y), receive=rnd(yr),
                             x=rnd(x), stage=rnd(stage), local_sum=rnd(emitted),
                             conformal_sum=rnd(paid)))
    return dict(sigma=sigma, selected=rows)


if __name__ == "__main__":
    print(json.dumps(dict(orders=enumerate_orders(), unknown=unannounced(), labels=independent_labels(),
                          damage=damage(), schedules=schedules(),
                          repair=[transfer(x) for x in (0, .5, 1, 2, 4, 8, 16)],
                          optics=[pupil(f) for f in (.125, .25, .5, 1, 2, 4, 8)],
                          limits=[epochs(s) for s in (0, .5, .75, 1)]), indent=2))
