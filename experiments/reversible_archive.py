"""Reversible binding, pulse order and two-sided archives. All inputs synthetic."""
from collections import Counter
from itertools import permutations, product
from math import exp, log, sqrt
import json
import random

# An idle ray (I), active vacancy (C), or one of nine ordered pairs.
I, C = -1, 0
FULL = tuple(range(1, 10))
CELLS = (C,) + FULL
RAYS = (I,) + CELLS
WORDS = ("AABAAB", "ABAAAB")


def pair(a, b):
    return 1 + 3*a + b % 3


def first(p):
    return (p-1)//3


def last(p):
    return (p-1) % 3


def equal(p):
    return p > 0 and first(p) == last(p)


def affect(s, pulse):
    if equal(pulse):
        return s
    return pair(first(s), 2*first(pulse)-last(s))


def gate(s, p, mode="base"):
    if p == I:
        return s, p
    if not s or not p:
        return (s, p) if mode == "bypass" else (p, s)
    if mode == "passive":
        return s, p
    if mode == "probe" and equal(p):
        a = (2*first(s)-first(p)) % 3
        return s, pair(a, a)
    return affect(s, p), p


def row(block, p, mode="base"):
    out = []
    for s in block:
        r, p = gate(s, p, mode)
        out.append(r)
    return out, p


def send(block, rays, mode="base"):
    emitted = []
    for p in rays:
        block, q = row(block, p, mode)
        emitted.append(q)
    return block, emitted


def signals(a, b):
    return [[pair(a, b) if c == "A" else pair(b, a) for c in w] for w in WORDS]


def rounded(x):
    return float(f"{x:.10g}")


def search():
    hits = []
    for n in (2, 4, 6):
        def transform(w):
            z = 0
            for x in w:
                z = (2*int(x == 'B')-z) % 3
            return z
        ok = []
        for w in product('AB', repeat=n):
            for j in range(1, n-2):
                v = w[:j]+(w[j+1], w[j])+w[j+2:]
                if (Counter(zip(w, w[1:])) == Counter(zip(v, v[1:]))
                        and transform(w) == 0 and transform(v) != 0):
                    ok.append((''.join(w), ''.join(v)))
        hits.append(len(ok))
    assert WORDS in ok
    return hits


def site_check():
    # Weight of a microstate is w_s*w_p. A loaded pair has energy -B
    # at rest, E in flight. An active vacancy carries E+B.
    for mode in ("base", "passive", "probe", "bypass"):
        mapping = set()
        for s, p in product(CELLS, RAYS):
            r, q = gate(s, p, mode)
            mapping.add((r, q))
            assert gate(r, q, mode) == (s, p)
            assert int(p != I) == int(q != I)
            assert int(p == C)-int(s != C) == int(q == C)-int(r != C)
            assert (p > 0)+(s > 0) == (q > 0)+(r > 0)
        assert len(mapping) == 110
    switch = all_changed = released = query = removed = 0
    for a, b in permutations(range(3), 2):
        p, q = signals(a, b)
        for s in CELLS:
            x, y = (send([s], w)[0][0] for w in (p, q))
            switch += equal(x) != equal(y)
            all_changed += x != y
            x0, y0 = (send([s], w, "passive")[0][0] for w in (p, q))
            removed += x0 != y0
        # A separate, equally prepared target. Release an order from
        # the first initially vacant cell and let the same law act again.
        for t in FULL:
            u, v = [gate(t, gate(send([C], w)[0][0], C)[1])[0] for w in (p, q)]
            released += u != v
            query += equal(u) != equal(v)
    return dict(permutation_sizes=[110]*4, paired=60, full_change=all_changed,
                equality_switch=switch, passive_change=removed, targets=54,
                relay_changes=released, relay_equality=query)


def thermal(m):
    def sw(x):
        return m if x else 1
    def pw(p):
        return 90*m if p == I else sw(p)
    norm, site = sum(map(pw, RAYS)), sum(map(sw, CELLS))
    kernel = [[0]*10 for _ in CELLS]
    for s, p in product(CELLS, RAYS):
        y, q = gate(s, p)
        assert sw(s)*pw(p) == sw(y)*pw(q)
        kernel[s][y] += pw(p)
    words = signals(0, 1)
    totals = []
    for w in words:
        counts = Counter()
        for s in CELLS:
            counts[send([s], w)[0][0]] += sw(s)
        totals.append(counts)
    delta = [totals[1][i]-totals[0][i] for i in CELLS]
    switches = sum(sw(s) for s in CELLS
                   if len({equal(send([s], w)[0][0]) for w in words}) == 2)
    curve = []
    for t in range(65):
        if t in (0, 1, 8, 16, 32, 64):
            den = site*norm**t
            tv = sum(map(abs, delta))/(2*den)
            eq = sum(delta[s] for s in FULL if equal(s))/den
            assert abs(tv-eq) < 1e-14
            curve.append([t, rounded(tv)])
        delta = [sum(delta[s]*kernel[s][y] for s in CELLS) for y in CELLS]
    idle = sum(pw(p) for p in RAYS if p == I or equal(p))
    return dict(m=m, mean_pass=site-1, mean_bond=norm, order_sum=rounded(norm/(norm-idle)),
                switch=rounded(switches/site), contrast=curve)


def recover(block, backwards):
    # Earlier inputs are recovered right to left. Later outputs are
    # decoded left to right. No time coordinates or waiting gaps.
    known = []
    for s in (reversed(block) if backwards else block):
        for p in known:
            s = affect(s, p)
        known.append(s)
    return list(reversed(known)) if backwards else known


def exact_intervals():
    data = []
    for n in range(1, 6):
        checks = changed = 0
        seen = [set(), set()]
        for states in product(FULL, repeat=n):
            past = recover(states, True)
            future = recover(states, False)
            seen[0].add(tuple(past))
            seen[1].add(tuple(future))
            # Initial right flank is immaterial. The leading vacancy
            # moves one position on each active row.
            x = [C] + [pair(0, 2)]*n
            filled, _ = send(x, past)
            assert filled == list(states)+[C]
            # The first n outputs must ignore these arbitrary later inputs.
            _, out = send([C]+list(states), [pair(1, 0)]*n)
            assert future == out
            checks += 1
            changed += past != future
        assert [len(s) for s in seen] == [9**n]*2
        data.append([n, checks, changed])
    return data


def ensemble(m):
    rng = random.Random(250000+m)
    n, half = 4096, 128
    def active():
        r = rng.randrange(1+9*m)
        return C if not r else 1+(r-1)//m
    s = [active() for _ in range(n)]
    levels = []
    for t in range(2*half):
        p = active()
        before = bytearray([p])
        for j, x in enumerate(s):
            s[j], p = gate(x, p)
            before.append(p)
        levels.append(before)
        if t+1 == half:
            now = s.copy()
    gaps = [i for i, r in enumerate(now) if r == C]
    checks = different = long_blocks = covered = longest = shared = shared_symbols = 0
    for i, j in zip(gaps, gaps[1:]):
        L = j-i-1
        if L > half:
            long_blocks += 1
        if not 0 < L <= half:
            continue
        block = now[i+1:j]
        past = [v[i+1] for v in levels[half-L:half]]
        future = [v[j] for v in levels[half:half+L]]
        assert recover(block, True) == past and recover(block, False) == future
        if L >= 2:
            d = L//2
            second = [v[i+1+d] for v in levels[half-(L-d):half]]
            assert recover(block[d:], True) == second == past[d:]
            shared += 1
            shared_symbols += L-d
        different += past != future
        checks += 1
        covered += L
        longest = max(longest, L)
    return dict(m=m, gaps=len(gaps), checked=checks, different=different,
                decoded_sites=covered, longest=longest, too_long=long_blocks,
                shared_suffixes=shared, shared_symbols=shared_symbols,
                edge_sites=(gaps[0]+n-1-gaps[-1] if gaps else n))

def physical_ring(m):
    n, steps = 4096, 80
    rng = random.Random(251000+m)
    def pick(beam):
        val = rng.randrange(1+(99 if beam else 9)*m)
        if val > 9*m:
            return I
        return 0 if val == 0 else 1+(val-1)//m
    s, p = [pick(False) for _ in range(n)], [pick(True) for _ in range(n)]
    start = s.copy(), p.copy()
    captures = releases = contacts = dropped = 0
    for _ in range(steps):
        nxt = [I]*n
        for j, u in enumerate(p):
            x = s[j]
            y, q = gate(x, u)
            if u != I:
                # A moving slot is to the left before and right after.
                assert (bool(u), bool(x)) == (bool(y), bool(q))
                captures += x == C and u > 0
                releases += x > 0 and u == C
                contacts += x > 0 and u > 0
                dropped += x > 0 and u > 0 and x != y
            s[j], nxt[(j+1) % n] = y, q
        p = nxt
    for _ in range(steps):
        p = p[1:]+p[:1]
        for j in range(n):
            s[j], p[j] = gate(s[j], p[j])
    assert (s, p) == start
    return dict(m=m, captures=captures, releases=releases, loaded_contacts=contacts,
                resident_changes=dropped, recovered=True)


def broadcast():
    # The source edge is on the incoming side of one active row. Check
    # arbitrary starting material on the right, including a vacancy.
    counts = []
    for n in (1, 2, 3, 4):
        cases = 0
        for initial in product(CELLS, repeat=n):
            for i, w in enumerate(signals(0, 1)):
                equal_rays = [pair(j % 3, j % 3) for j in range(n)]
                ready, _ = send(initial, [C]+equal_rays)
                assert all(equal(x) for x in ready)
                final, passed = send(ready, w)
                assert passed == w and all(equal(s) == (i == 0) for s in final)
                assert send(ready, w, "passive")[0] == ready
                cases += 1
        counts.append(cases)
    # Test the unprepared contrast. Switch both middle pulses at fixed
    # interior and compare the entire joint output law, not one marginal.
    matching = []
    for n in (1, 2, 3, 4):
        totals = [Counter(), Counter()]
        flips = 0
        for s in product(FULL, repeat=n):
            x, y = (tuple(send(s, w)[0]) for w in signals(0, 1))
            totals[0][x] += 1
            totals[1][y] += 1
            flips += sum(equal(u) != equal(v) for u, v in zip(x, y))
        assert totals[0] == totals[1] and len(totals[0]) == 9**n
        matching.append([n, flips, len(totals[0])])
    return dict(ready_cases=counts, neutral=matching)


def protected():
    # Two consecutive bonds begin behind the same vacancy. The first
    # two heads distinguish the words by their equality alone.
    success = baseline = tests = 0
    for a, b in permutations(range(3), 2):
        for i, w in enumerate(signals(a, b)):
            for original, h1, h2, k in product(CELLS, FULL, FULL, range(3)):
                block, _ = send([C, original], w)
                assert (first(block[0]) == first(block[1])) == (i == 0)
                block, _ = send(block, [h1, h2])
                # No vacancy has passed. The read pulse leaves both
                # protected anchors and both resident payloads in place.
                key = pair(k, k)
                probed, answer = row(block, key, "probe")
                assert probed == block
                success += (answer == key) == (i == 0)
                baseline += (row(block, key)[1] == key) == (i == 0)
                tests += 1
    # The new mode can cross an empty position. The original collision
    # would have deposited the message there.
    bypass_changed = original_changed = 0
    for s in FULL:
        for h in FULL:
            bypass_changed += row([C, s], h, "bypass")[0][1] != s
            original_changed += row([C, s], h)[0][1] != s
    return dict(cases=tests, probe=success, base=baseline, bypass_changes=bypass_changed,
                base_after_vacancy=original_changed)


def stability():
    # Witness that the unflagged and bypass laws have different causal reach.
    # The baseline ejects the first resident for both signals. Behind a
    # vacancy only the bypass law can distinguish their colors.
    p, q = pair(0, 0), pair(1, 0)
    differences = []
    for mode in ("base", "bypass"):
        differences.append(sum(row([C, s], p, mode)[0][1] != row([C, s], q, mode)[0][1]
                               for s in FULL))
    # A complete tag exchange at every full/full impact keeps the same
    # old anchor in the cell even as the material label leaves it.
    checked = changed = 0
    for x, w in product(FULL, signals(0, 1)):
        tag, s = 0, x
        outgoing = []
        for j, p in enumerate(w, 1):
            t, q = gate(s, p)
            assert first(t) == first(x)
            outgoing.append((tag, q))
            s, tag = t, j
        changed += tag != 0 and outgoing[0][0] == 0
        for u, q in reversed(outgoing):
            s, _ = gate(s, q)
            tag = u
        assert (s, tag) == (x, 0)
        checked += 1
    return dict(color_behind_gap=differences, tagged=checked, original_gone=changed)


def prices():
    rows = []
    for delta in (0, .25, .5, .75, .9, 1):
        if delta == 1:
            p = (1., 0., 0.)
        else:
            y = (delta+sqrt(4-3*delta*delta))/(2*(1-delta))
            total = y+1/y+1
            p = y/total, 1/total, 1/(y*total)
        assert abs(max(p)-min(p)-delta) < 1e-14
        rows.append([delta, *map(rounded, p), rounded(sum(x*log(3*x) for x in p if x))])
    return rows


if __name__ == "__main__":
    samples = (1, 4, 100)
    print(json.dumps(dict(shortest=search(), site=site_check(),
                          thermal=[thermal(m) for m in (*samples, 10000)],
                          intervals=exact_intervals(), cuts=[ensemble(m) for m in samples],
                          rings=[physical_ring(m) for m in samples],
                          broadcast=broadcast(), protected=protected(),
                          stability=stability(), price=prices()), indent=2))
