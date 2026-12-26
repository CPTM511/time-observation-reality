"""Finite, exact checks for research note 27. No external inputs or random seed."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import permutations, product
from math import comb
import json


def change(word, mask):
    return (word ^ (word >> 1)) & mask


def transport(t):
    """Evolve actual spins on a ring, including unused sites. Bits start at site 0."""
    n = 2*t + 4
    width = 4*(n+4)
    full = (1 << width) - 1
    even = full // 3
    target = (1 << t)-1
    m = width//2

    def step(s, k):
        # Update one color only. Periodic neighbors are roots of the same update.
        left = ((s << 1) & full) | (s >> (width-1))
        right = (s >> 1) | ((s & 1) << (width-1))
        return s ^ ((left ^ right) & (even if k % 2 == 0 else full ^ even))

    def wall(s, pos):
        return ((s >> (pos % width)) ^ (s >> ((pos+1) % width))) & 1

    def fields(a, b, mirror):
        # b starts with index -1, a with index 0. The padding tests transport only.
        walls = [0]*width
        for j in range(m):
            walls[-1-2*j] = (a >> j) & 1
            walls[2*j] = (b >> ((j+1) % m)) & 1
        if mirror:
            assert all(walls[i] == walls[(-3-i) % width] for i in range(width))
        else:
            walls[width//2] ^= sum(walls) % 2
        s = 0
        for i in range(1, width):
            s |= (((s >> (i-1)) ^ walls[i-1]) & 1) << i
        assert wall(s, -1) == walls[-1]
        return s

    def read(s):
        a = sum(wall(s, n-1-2*j) << j for j in range(t+1))
        b = sum(wall(s, -n+2*j) << (j+1) for j in range(-1,t))
        return a, b

    def run(s, intervention=-1):
        history = 0
        energy = sum(wall(s, i) for i in range(width))
        for k in range(n):
            if k == 2*intervention:
                assert wall(s, -1) != wall(s, 0)
                s ^= 1
            u = step(s, k)
            if k % 2 == 0 and k < 2*t:
                history |= ((s ^ u) & 1) << (k//2)
            s = u
        assert sum(wall(s, i) for i in range(width)) == energy
        return history, s

    def invert(s, intervention=-1):
        for k in reversed(range(n)):
            s = step(s, k) ^ int(k == 2*intervention)
        return s

    active, matched, wrong, frozen, repeated = 0, 0, 0, 0, None
    net_slot, net_histories = 0, 0
    for a in range(1 << (t+1)):
        s = fields(a, a, True)
        y, final = run(s)
        assert read(final) == (a, a) and y == change(a, target)
        assert invert(final) == s
        active += 1
        for j in range(t):
            if not ((y >> j) & 1):
                continue
            h, test = run(s, j)
            assert invert(test, j) == s and h == y
            ra, lb = read(test)
            assert ra == a ^ (1 << j) and lb == a ^ (2 << j)
            matched += 1
            wrong += int(not (((change(ra, target) | change(lb, target)) >> j) & 1))
            net = h ^ (1 << j)
            net_slot += int(((change(ra,target) | change(lb,target) | net) & (1 << j)) == 0)
            net_histories += int(change(ra,target) == net == change(lb,target))
            # Freeze all future gates immediately after this contact.
            start = s
            for k in range(2*j):
                start = step(start, k)
            u, v = step(start, 2*j), step(start ^ 1, 2*j)
            frozen += int(read(u) == read(v))
            assert u ^ v == 1
    # All independent central incident words, no weighting by ancillary padding.
    if t <= 6:
        repeated = 0
        for a, b in product(range(1 << t), repeat=2):
            s = fields(a, 2*b, False)
            y, final = run(s)
            assert (y, read(final), invert(final)) == (a ^ b, (a, 2*b), s)
            repeated += 1
    return dict(slots=t, updates=n, sites=width, independent_words=repeated,
                mirror_words=active, switched_pairs=matched, both_deny_flip=wrong,
                frozen_unchanged=frozen, net_slot=net_slot, both_net=net_histories)


def posterior(t):
    """Group all single-site changes by one wing's entire relevant input."""
    target = (1 << t)-1
    by_input = defaultdict(Counter)
    groups = Counter()
    simultaneous = 0
    def select(word):
        for i in range(0, t, 2):
            if ((word >> i) & 3) in (0,3):
                return i
        return -1
    for a in range(1 << (t+1)):
        y = change(a, target)
        z = a ^ sum(1 << i for i in range(1,t+1,2))
        parity = sum((z >> i) & 1 for i in range(1,t+1,2)) % 2
        groups[z.bit_count(), parity] += 1
        for j in range(t):
            if y & (1 << j):
                u, v = a ^ (1 << j), a ^ (2 << j)
                by_input[u][y] += 1
                simultaneous += int(select(u) == select(v) == j)
    # The net-change task uses a different truth. Each incident edge still
    # calls for a different answer, including at the two endpoints.
    for local in range(1 << (t+1)):
        possible = [i for i in range(t) if not change(local,target) & (1 << i)]
        for offset in (0,1):
            alternatives = {change(local ^ (1 << (i+offset)),target) ^ (1 << i) for i in possible}
            assert len(alternatives) == len(possible)
    cap = sum(2*min(groups[k,0], groups[k,1]) for k in range(t+2))
    assert simultaneous == cap
    counts = Counter(len(c) for c in by_input.values())
    total = sum(c.total() for c in by_input.values())
    hits = sum(max(c.values()) for c in by_input.values())
    assert hits == 2*((1 << t)-1) and total == t*(1 << t)
    return dict(slots=t, observed_inputs=len(by_input), cases=total, best_hits=hits,
                both_hits=simultaneous, parity_bound=cap,
                multiplicities=[counts[i] for i in range(1, t+1)])


def skew(t, m):
    """Random mirror location. Also let a joint analyst compare the two wings."""
    mask = (1 << t)-1
    patterns = 1 << (t+m)
    same, hits, ambiguous = 0, 0, 0
    for a in range(patterns):
        answers = Counter((a ^ (a >> b)) & mask for b in range(1,m+1))
        hits += max(answers.values())
        same += sum(comb(v, 2) for v in answers.values())
        ambiguous += sum(v for v in answers.values() if v > 1)
    assert same == comb(m, 2)*(1 << m)
    return dict(slots=t, offsets=m, trials=patterns*m, best_hits=hits,
                candidate_collisions=same, joint_ambiguous=ambiguous)


def noise(t, num, den):
    """Expand every noisy reflection word. Multiplicities use integer weights."""
    target = (1 << t)-1
    length = 1 << (t+1)
    left, right, both = 0, 0, 0
    events = Counter()
    for z in range(length):
        w = num**z.bit_count()*(den-num)**(t+1-z.bit_count())
        for a in range(length):
            b = a ^ z  # first bit has index -1
            y = (a ^ (b >> 1)) & target
            events[y] += w
            one, two = change(a, target) == y, change(b, target) == y
            right += w*one
            left += w*two
            both += w*(one and two)
    assert len(events) == 1 << t and len(set(events.values())) == 1
    return dict(slots=t, epsilon=str(F(num,den)), weight=events.total(), right=right,
                left=left, both=both, histories=len(events))


def matching(t, num, den):
    """All deterministic perfect matchings. All edge weights are positive."""
    weights = [num**x.bit_count()*(den-num)**(t-x.bit_count()) for x in range(1 << t)]
    best, count = 0, 0
    for perm in permutations(range(len(weights))):
        score = sum(weights[i]*weights[j] for i,j in enumerate(perm))
        if score == best:
            count += 1
        if score > best:
            best, count = score, 1
    return dict(slots=t, wall_law=str(F(num,den)), total_weight=den**(2*t),
                best_weight=best, optimal_permutations=count)


def spectrum():
    """Two unbiased binary pairs with cross correlations 1/2. Label is bit 0 on agreement."""
    rows = [(a, b, 3**(2-(a ^ b).bit_count())) for a, b in product(range(4), repeat=2)]
    assert sum(w for _, _, w in rows) == 64
    maps = list(product((-1,0,1), repeat=4))
    live = ties = 0
    best = F(0)
    for f, g in product(maps, repeat=2):
        mass = [0,0]
        reports = [0,0]
        valid = [0,0]
        for a,b,w in rows:
            answer = a & 1
            x,y = f[a],g[b]
            reports[0] += w*(x >= 0)
            reports[1] += w*(y >= 0)
            if answer == (b & 1):
                mass[answer] += w*(x == y == answer)
                valid[0] += w*(x == answer)
                valid[1] += w*(y == answer)
        if not min(mass):
            continue
        live += 1
        score = F(min(mass),24)**2 * F(valid[0]*valid[1],reports[0]*reports[1])
        if score > best:
            best, ties = score, 0
        if score == best:
            ties += 1
    assert best == F(3,4)**2
    return dict(pairs=len(maps)**2, positive=live, saturating=ties,
                max_squared=str(best), singular_values=["1","1/2","1/2","1/4"])


def output():
    return {
        "transport":[transport(t) for t in (3,6,9)],
        "perturbation":[posterior(t) for t in (1,2,4,8,12,16)],
        "axis":skew(10,4),
        "noise":[noise(6,x,y) for x,y in ((0,1),(1,100),(1,8),(1,2))],
        "matching":[matching(3,x,y) for x,y in ((1,10),(1,4),(1,2))],
        "spectrum":spectrum(),
        "examples":[dict(slots=t, fair_both=str(F(1,2)**t),
                         quarter_both=str(F(5,8)**t),
                         single_switch=str(F(2*((1 << t)-1), t*(1 << t))),
                         joint_switch=str(F((2 << t)-(1 << ((t+2)//2)), t*(1 << t))),
                         noisy_both=str(F(99,100)**(t+1)),
                         noisy_one=str(F(99,100)**t)) for t in (8,16,32,64,128)]
    }


if __name__ == "__main__":
    print(json.dumps(output(), indent=2))
