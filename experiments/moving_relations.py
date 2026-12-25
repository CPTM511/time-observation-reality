"""Note 10. Exhaust small reversible tree walks, then evaluate finite-size sums.

No random draws, external data or model fitting. Vertices are zero based.
A row of a linear map is the mask of input bits summed modulo two.
"""
from collections import Counter, defaultdict, deque
from fractions import Fraction
from functools import cache
from itertools import combinations
from math import comb, exp, log1p, fsum
import json


@cache
def moves(tree):
    """All successful proposals. A leaf and its two possible neighbours."""
    out = []
    for x, nb in enumerate(tree):
        if nb.bit_count() != 1:
            continue
        b = nb.bit_length() - 1
        for c in range(len(tree)):
            if c != x and tree[b] & (1 << c):
                nxt = list(tree)
                nxt[x] = 1 << c
                nxt[b] ^= 1 << x
                nxt[c] ^= 1 << x
                out.append((tuple(nxt), x, b, c))
    return out


def successors(state):
    tree, rows = state
    for nxt, x, b, c in moves(tree):
        new = list(rows)
        new[x] ^= rows[b] ^ rows[c]
        yield nxt, tuple(new)


def seed(n):
    return ((2**n - 2,) + (1,) * (n - 1), tuple(1 << j for j in range(n)))


def recover(rows, target=2):
    """Read the input at vertex 1 back from the outputs by exhaustive search."""
    masks = [0]
    for row in rows:
        masks += [v ^ row for v in masks]
    assert len(set(masks)) == len(masks)
    return masks.index(target)


def edge_masks(tree, rows):
    return sorted(a ^ b for i, a in enumerate(rows) for j, b in enumerate(rows)
                  if i < j and (tree[i] >> j) & 1)


def census(n):
    start = seed(n)
    ref = edge_masks(*start)
    queue = deque([start])
    seen = {start}
    inverse = defaultdict(Counter)
    response, transported, distances = Counter(), Counter(), Counter()
    while queue:
        state = queue.popleft()
        tree, rows = state
        assert edge_masks(*state) == ref
        if not inverse[tree]:
            frontier, visited, k = 1, 1, 0
            while not frontier & 2:
                neighbourhood = 0
                for j, nb in enumerate(tree):
                    if frontier & (1 << j):
                        neighbourhood |= nb
                frontier = neighbourhood & ~visited
                visited |= frontier
                k += 1
            distances[k] += 1
        inverse[tree][recover(rows)] += 1
        response[sum(1 for v in rows if v & 2)] += 1
        # Vertex 2 as the later reader, source at 1. In the input star,
        # all leaves occurring in row 2 except the source contribute noise.
        transported[bool(rows[2] & 2), (rows[2] >> 2).bit_count()] += 1
        for nxt in successors(state):
            assert state in successors(nxt)
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    mult, = {sum(h.values()) for h in inverse.values()}
    odd = {j for j in range(1 << n) if j.bit_count() % 2}
    assert all(set(h) == odd and len(set(h.values())) == 1 for h in inverse.values())
    assert len(inverse) == n**(n-2)
    # Test every output parity on every terminal tree, including separated sites.
    by_tree = defaultdict(list)
    for tree, rows in seen:
        by_tree[tree].append(rows)
    for all_rows in by_tree.values():
        for subset in odd:
            hist = Counter()
            for rows in all_rows:
                parity = 0
                for j, row in enumerate(rows):
                    if subset & (1 << j):
                        parity ^= row
                hist[parity] += 1
            assert set(hist) == odd and len(set(hist.values())) == 1
    # Condition on exactly w mismatches. Evaluate the squared bias of
    # reader 2 against input 1 from the star truth table.
    squares = []
    for w in range(n):
        defects = [d for d in range(1 << (n-1)) if d.bit_count() == w]
        total = sum(sum((-1)**((((rows[2] ^ 2) >> 1) & d).bit_count())
                        for d in defects)**2 for _, rows in seen)
        mean = Fraction(total, len(seen)*len(defects)**2)
        assert mean == Fraction(1, len(defects))
        squares.append(str(mean))
    expected = {k: comb(n, k) * k**(k-1) * (n-k)**(n-k-1)
                for k in range(1, n)}
    assert all(response[k] * sum(expected.values()) == len(seen) * expected[k]
               for k in range(1, n))
    assert all(transported[a, k] * 2**(n-1) == len(seen) * comb(n-2, k)
               for a in (True, False) for k in range(n-1))
    return dict(n=n, trees=len(inverse), maps_per_tree=mult, states=len(seen),
                inverse_counts_by_size=[comb(n, k) * len(seen) // 2**(n-1)
                                        if k % 2 else 0 for k in range(1, n+1)],
                fixed_w_mean_squared_bias=squares,
                changed_counts=[response[k] for k in range(1, n)],
                distance_counts=[distances[k] for k in range(1, n)]), seen


def direct(state, fresh):
    """Bayes-optimal choice separately for each history by a truth table.

    The seed is a four-vertex star, p = 1/4. We condition on its geometry.
    Read node 2 alone, or nodes 2 and 3 separately for agreement.
    """
    tree, rows = state
    weights = [[0, 0], [0, 0]]
    agree = 0
    for bits in range(16):
        src = (bits >> 1) & 1
        out = [(bits & v).bit_count() & 1 for v in rows]
        weight = 1
        for i in range(2 if fresh else 1, 4):
            weight *= 1 if (bits ^ (bits >> i)) & 1 else 3
        weights[out[2]][src] += weight
        agree += (out[2] == out[3]) * weight
    total = sum(map(sum, weights))
    return (Fraction(sum(map(max, weights)), total), Fraction(agree, total),
            Fraction(int(bool(rows[2] & 2))))


def transient(states):
    # Half idle, otherwise one of 12 leaf and unordered neighbour proposals.
    # Keep all rejected proposals. Evolve integer path counts, without thinning.
    stats = {s: direct(s, False)[:1] + direct(s, True) for s in states}
    names = ("passive", "fresh", "pair_agreement_fresh", "changed_reader")

    def record(time, counts):
        row = {"attempts": time}
        for i, name in enumerate(names):
            value = sum(stats[s][i]*v for s, v in counts.items()) / sum(counts.values())
            row[name] = str(value) if time in (0, "limit") else round(float(value), 12)
        return row

    counts = {seed(4): 1}
    result = []
    for tick in range(257):
        if tick in (0, 4, 16, 64, 256):
            result.append(record(tick, counts))
        if tick == 256:
            break
        new = Counter()
        for s, v in counts.items():
            new[s] += (24-len(moves(s[0]))) * v
            for nxt in successors(s):
                new[nxt] += v
        assert sum(new.values()) == 24**(tick+1)
        counts = new
    result.append(record("limit", dict.fromkeys(states, 1)))
    assert result[-1]["passive"] == str((1+Fraction(3, 4)**3)/2)
    assert result[-1]["fresh"] == str(Fraction(1, 2)+Fraction(3, 4)**2/4)
    assert result[-1]["changed_reader"] == "1/2"
    return result


def prediction(n):
    """Use P(D > k) and the exact finite distance mass, truncated below 1e-23."""
    p = 10/n
    m = n-1
    survival, ds, corr, injected = 1.0, [], [], []
    for k in range(1, n):
        mass = survival*(k+1)/n
        ds.append(k*mass)
        c = mass*exp(k*log1p(-2*p))
        corr.append(c)
        injected.append(c*(1-k/m))
        survival *= 1-(k+1)/n
        if survival < 1e-23:
            break
    mean = fsum(ds)
    return dict(n=n, p=p, last_k=k, mean_distance=round(mean, 8),
                passive_agreement=round((1+fsum(corr))/2, 12),
                fresh_agreement=round((1+fsum(injected))/2, 12),
                passive_accuracy=round(.5+.5*exp(m*log1p(-p)), 12),
                fresh_accuracy=round(.5+.25*exp((m-1)*log1p(-p)), 12),
                inverse_mean=n//2,
                response_ge_99pct_bound=round(max(0., .5-mean/(4*n*.01*.99)), 10))


def main():
    cases = []
    for n in range(3, 6):
        row, states = census(n)
        cases.append(row)
        if n == 4:
            series = transient(states)
    print(json.dumps({"census": cases, "transient_n4": series,
                      "late": [prediction(10**k) for k in (2, 4, 6, 8)]}, indent=2))


if __name__ == "__main__":
    main()
