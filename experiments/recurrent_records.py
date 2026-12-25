"""Finite checks for research note 7. No data, fitting, or random number generator."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb, factorial, log2
import json

# A state is six bits per vertex, paired in (+,-) order for each of three moves.
TIE_GRAPH = ((1, 2, 3, 0), (2, 0, 1, 3), (0, 2, 1, 3))
TIE_BITS = "100110011001100101101001"


def exchange(cell):
    return tuple(cell[j ^ 1] for j in range(6))


def collide(tag, cell):
    return exchange(cell) if tag == int(sum(cell) > 3) else cell


def local_checks():
    for cell in product((0, 1), repeat=6):
        for a in (0, 1):
            out = collide(a, cell)
            assert collide(a, out) == cell
            assert collide(a, exchange(cell)) == exchange(out)
            switches = sum(cell[i] != cell[i+1] for i in (0, 2, 4))
            assert 2*switches == sum(x != y for x, y in zip(out, collide(1-a, cell)))
            wrong = sum(x != a for x in cell)
            assert wrong-switches == 2*sum(cell[i] == cell[i+1] != a for i in (0, 2, 4))


def cycle(order):
    perm = [0]*len(order)
    for i, v in enumerate(order):
        perm[v] = order[(i+1) % len(order)]
    return tuple(perm)


def check_encoding(graph, tags, state, nxt):
    """Reconstruct a whole state from two defect masks and one bit per square cycle."""
    n = len(tags)
    seed = [collide(a, state[6*v:6*v+6]) for v, a in enumerate(tags)]
    masks = [[int(frame[j] == frame[j+1]) for j in range(0, 6*n, 2)]
             for frame in (state, nxt)]
    post = [[None]*6 for _ in range(n)]
    for i, p in enumerate(graph):
        for start in range(n):
            if post[start][2*i] is not None:
                continue
            z = seed[start][2*i]
            v = start
            while post[v][2*i] is None:
                post[v][2*i] = z
                post[v][2*i+1] = 1 ^ z ^ masks[0][3*v+i]
                z ^= masks[1][3*p[v]+i] ^ masks[0][3*p[p[v]]+i]
                v = p[p[v]]
            assert v == start and post[v][2*i] == z
    recovered = tuple(x for v, a in enumerate(tags) for x in collide(a, tuple(post[v])))
    assert recovered == state


def history(graph, tags, bits, frames):
    n = len(tags)
    assert all(sorted(p) == list(range(n)) for p in graph)
    assert sum(tags)*2 == n and len(bits) == 6*n
    def reversal(state):
        return tuple(x for v, a in enumerate(tags)
                     for x in exchange(collide(a, state[6*v:6*v+6])))

    def advance(state):
        out = [None]*(6*n)
        for v, a in enumerate(tags):
            post = collide(a, state[6*v:6*v+6])
            for i, p in enumerate(graph):
                out[6*p[v]+2*i] = post[2*i]
                out[6*p.index(v)+2*i+1] = post[2*i+1]
        return tuple(out)

    states, mismatches, activity = [], [], []
    s = tuple(bits)
    for _ in range(frames):
        assert all(sum(s[2*i::6])+sum(s[2*i+1::6]) == n for i in range(3))
        states.append(s)
        mismatches.append(sum(x != tags[j//6] for j, x in enumerate(s)))
        activity.append(sum(x != y for x, y in zip(s[::2], s[1::2])))
        nxt = advance(s)
        check_encoding(graph, tags, s, nxt)
        assert advance(reversal(nxt)) == reversal(s)
        s = nxt
    assert all(a+b >= 4 for a, b in zip(mismatches, mismatches[1:]))
    failures = sum(x[j:j+2] != y[j:j+2] for x, y in zip(states, states[4:])
                   for j in range(0, n*6, 2))
    assert failures <= 15*sum(3*n-a for a in activity)
    return {"m": mismatches, "d": activity, "period": states[1:].index(states[0])+1
            if states[0] in states[1:] else None, "lag_four_misses": failures}


def examples():
    cases = []
    for n in (4, 8, 16):
        m = n//2
        tags = (0,)*m+(1,)*m
        same = tuple(range(n))
        g = (cycle(list(range(n))), same, same)
        aligned = tuple(a for a in tags for _ in range(6))
        quiet = history(g, tags, aligned, 13)
        assert quiet["m"] == quiet["d"] == [0, 4]*6+[0]
        alternate = cycle([v for pair in zip(range(m), range(m, n)) for v in pair])
        h = (alternate,)*3
        active = history(h, tags, (0, 1)*(3*n), 13)
        assert active["m"] == active["d"] == [3*n]*13
        assert active["period"] == 4
        cases.append({"n": n, "aligned": quiet, "responsive": active})
    tie = history(TIE_GRAPH, (0, 0, 1, 1), tuple(map(int, TIE_BITS)), 13)
    assert tie["m"] == tie["d"] and tie["period"] == 12 and tie["lag_four_misses"] > 0
    return {"families": cases, "tie": {"graph": TIE_GRAPH, "bits": TIE_BITS, **tie}}


def perturbations():
    # Perturb one opposed pair pattern while conserving its species population.
    # Each perturbation interchanges a zero and a one in the starting state.
    n = 16
    tags = (0,)*8+(1,)*8
    turn = cycle([v for a in range(8) for v in (a, a+8)])
    records = []
    for i, j in product(range(n), repeat=2):
        bits = [0, 1]*(3*n)
        bits[6*i], bits[6*j+1] = 1, 0
        case = history((turn,)*3, tags, bits, 13)
        d = sum(3*n-x for x in case["d"])
        if not d:
            assert case["lag_four_misses"] == 0
        records.append((d, case["lag_four_misses"]))
    return {"cases": len(records), "with_lag_four_change": sum(y > 0 for _, y in records),
            "total_equal_pairs": sum(x for x, _ in records),
            "total_lag_four_misses": sum(y for _, y in records)}


def graph_counts():
    # Independence of the move choices makes it enough to enumerate individual
    # permutations for a fixed labelling. Also verify the cycle moment directly.
    out = []
    for n in (4, 6, 8):
        m = n//2
        keep = cross = blocks = zigzag = moment = 0
        for p in permutations(range(n)):
            k = sum((v < m) != (p[v] < m) for v in range(n))
            seen = set()
            number = 0
            for start in range(n):
                if start not in seen:
                    number += 1
                    v = start
                    while v not in seen:
                        seen.add(v)
                        v = p[v]
            moment += n**number
            keep += k == 0
            cross += k == n
            blocks += k == 2 and number == 1
            zigzag += k == n and number == 1
        assert keep == cross == blocks == factorial(m)**2 == m*zigzag
        assert moment == factorial(n)*comb(2*n-1, n)
        out.append({"n": n, "quiet_triples": blocks*keep*keep,
                    "active_triples": zigzag*cross*cross, "cycle_moment_sum": moment})
    return out


def orbit_census():
    """One fixed labelled four-cell graph. Every allowed starting field exactly once.

    Bit packing here is independent of the tuple implementation used for examples.
    """
    n = 4
    tables = []
    for v in range(n):
        row = []
        for six in range(64):
            tag = int(v >= 2)
            reflect = (six.bit_count() > 3) == tag
            m = 6-six.bit_count() if tag else six.bit_count()
            d = ((six ^ (six >> 1)) & 21).bit_count()
            pos = 0
            for i, p in enumerate(TIE_GRAPH):
                for side, target in enumerate((p[v], p.index(v))):
                    bit = (six >> (2*i+(side ^ reflect))) & 1
                    pos |= bit << (6*target+2*i+side)
            row.append((pos, m, d))
        tables.append(row)
    choices = [sum(1 << (6*(j//2)+(j % 2)) for j in group)
               for group in combinations(range(8), 4)]
    remaining = {x | (y << 2) | (z << 4) for x, y, z in product(choices, repeat=3)}
    assert len(remaining) == 343000
    orbit_counts = Counter()
    tied = Counter()
    all_active = Counter()
    while remaining:
        start = remaining.pop()
        s = start
        length, min_tie, min_active = 0, True, True
        while True:
            nxt = m = d = 0
            for v in range(4):
                pos, mv, dv = tables[v][(s >> (6*v)) & 63]
                nxt |= pos
                m += mv
                d += dv
            length += 1
            min_tie &= m == d
            min_active &= d == 12
            s = nxt
            if s == start:
                break
            remaining.remove(s)
        orbit_counts[length] += 1
        if min_tie:
            tied[length] += 1
        if min_active:
            assert 4 % length == 0
            all_active[length] += 1
    assert sum(n*k for n, k in orbit_counts.items()) == 343000 and tied[12] > 0
    return {"states": 343000, "cycles": sum(orbit_counts.values()),
            "max_period": max(orbit_counts), "all_tie_optimal_by_period": dict(sorted(tied.items())),
            "all_responsive_by_period": dict(sorted(all_active.items()))}


def bounds(n, frames):
    assert n % 2 == 0 and frames % 2 == 1 and frames >= 5
    c = 3*log2(comb(n, n//2))+3*log2(comb(2*n, n))
    a = c+log2(n//2)
    # beta = 1 and response rewards zero or two.
    q = (2*(frames-1)+c)/(6*n*frames)
    f = a/(3*n*frames)
    return {"n": n, "frames": frames, "quiet_cost": round(c, 9), "active_cost": round(a, 9),
            "quiet_error_upper": round(q, 12), "quiet_response_upper": round(2*q, 12),
            "active_response_lower": round(1-f, 12), "active_agreement_upper": round((1+f)/2, 12),
            "active_lag_four_lower": round(max(0, 1-15*a/(3*n*(frames-4))), 12)}


if __name__ == "__main__":
    local_checks()
    print(json.dumps({"examples": examples(), "counts": graph_counts(), "census": orbit_census(),
                      "perturbations": perturbations(),
                      "bounds": [bounds(1000, f) for f in (11, 101, 1001, 10001)]}, indent=2))
