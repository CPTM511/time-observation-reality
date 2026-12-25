"""Note 11. Closed clock, mobile bit, persistent displays and the cost of rewriting.

Exact enumeration and rational arithmetic. No data files or random sampling.
The tuple (phase, head, displays) omits the independent direction sign.
Changing that sign exchanges the two step functions below.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
import json


def advance(state, wait):
    phase, head, x = state
    n = len(x)
    if phase >= wait:
        j = phase-wait
        new = x[j-1] ^ head ^ x[j]
        head, x = x[j], x[:j]+(new,)+x[j+1:]
    return (phase+1) % (wait+n), head, x


def retreat(state, wait):
    phase, head, x = state
    phase = (phase-1) % (wait+len(x))
    if phase >= wait:
        j = phase-wait
        old = x[j-1] ^ head ^ x[j]
        head, x = old, x[:j]+(head,)+x[j+1:]
    return phase, head, x


def move(state, wait, ticks):
    op = advance if ticks >= 0 else retreat
    for _ in range(abs(ticks)):
        state = op(state, wait)
    return state


def audit(n, wait, a):
    period = n+wait
    assert period % 2 == 0 and 0 < a < n/2
    half = period//2
    # All possible states, including those outside the ordered sector.
    baseline = Counter()
    for h, *x in product(range(2), repeat=n+1):
        x = tuple(x)
        start = (0, h, x)
        state = start
        for _ in range(period):
            after = advance(state, wait)
            assert retreat(after, wait) == state
            assert sum(i != j for i, j in zip(state[2], after[2])) <= 1
            state = after
        assert state == (0, x[-1], tuple(t ^ h ^ x[-1] for t in x))
        assert move(state, wait, period) == start
        baseline.update(k for k, y in enumerate(state[2]) if h == y)
    assert all(baseline[k] == 2**n for k in range(n-1))
    assert baseline[n-1] == 2**(n+1)

    # Four equally likely starts at the dock. Follow actual orbits.
    phases = [[] for _ in range(period)]
    band_visits = 0
    for old, new in product(range(2), repeat=2):
        state = (0, new, (old,)*n)
        for r in range(period):
            assert state[0] == r
            phases[r].append(state)
            band_visits += int(a <= sum(state[2]) <= n-a)
            state = advance(state, wait)
    assert len(set(v for row in phases for v in row)) == 4*period
    assert Counter(advance(s, wait) for row in phases for s in row) == Counter(
        s for row in phases for s in row)
    side = Counter()
    blind = Counter()
    for r, row in enumerate(phases):
        assert len(row) == 4
        if r > wait:
            side["excluded"] += 1
            continue
        checks = {}
        for sign in (-1, 1):
            endpoints = [move(state, wait, sign*half) for state in row]
            if endpoints[0][0] > wait:
                break
            match = [sum(s[2][j] == e[1] for s, e in zip(row, endpoints))
                     for j in range(n)]
            changed = []
            for state, end in zip(row, endpoints):
                # Vary the distant-in-time source alone. Count readers at the cut.
                flip = (end[0], end[1] ^ 1, end[2])
                out = move(flip, wait, -sign*half)
                changed.append(sum(u != v for u, v in zip(out[2], state[2])))
            checks[sign] = match, changed
        if len(checks) < 2:
            side["excluded"] += 1
            continue
        correct, = [s for s in checks if checks[s] == ([4]*n, [n]*4)]
        assert checks[-correct] == ([2]*n, [0]*4)
        side["earlier" if correct < 0 else "later"] += 1
        for s in row:
            blind[s[1], s[2], correct] += 1
    for h, x, sign in blind:
        assert blind[h, x, sign] == blind[h, x, -sign]
    good = max(0, wait-half+1)
    assert side["earlier"] == side["later"] == good
    assert side["excluded"] == period-2*good
    assert band_visits == 2*(n-2*a+1)
    return dict(n=n, wait=wait, full_states=period*2**(n+1), ordered_states=4*period,
                earlier=side["earlier"], later=side["later"], excluded=side["excluded"],
                band_frequency=str(F(band_visits, 4*period)))


def window(n, wait, a):
    period = n+wait
    half = period//2
    m = n-2*a
    assert 2*half == period
    q = F(m+1, 2*period)
    one = F(max(0, wait-half+1), period)
    lower = one*m/(2*q)
    assert lower <= half
    return dict(n=n, wait=wait, a=a, lag=half, either=str(2*one), one_side=str(one),
                band_frequency=str(q), lower_time=str(lower), nonoverlap_rate=str(F(1, period)),
                rate_ceiling=str(2*q/m), period_with_two_values=2*period)


def queue_census(length):
    # Extra slots at the dock. The board sign, the head and the queue rotate.
    assert length >= 2
    histories = set()
    for start in product(range(2), repeat=length):
        cycle = start
        transcript = []
        for _ in range(length):
            transcript.append(cycle[1])
            cycle = cycle[1:]+cycle[:1]
        assert cycle == start and cycle[1] == transcript[0]
        histories.add(tuple(transcript))
    assert len(histories) == 2**length
    return dict(total_bits=length, distinct_transcripts=len(histories),
                additional_values_next_round=0)


def static_and_dynamic(n=100, a=25):
    # Two stationary display laws. Rare orderly endpoints vs a rare interior.
    m = n-2*a
    aligned = F(2*sum(comb(n, k) for k in range(a+1)), 2**n)
    # Symmetric mixture of Bernoulli(1/100) and Bernoulli(99/100).
    q = F(sum(comb(n, k)*99**k for k in range(a, n-a+1)), 100**n)
    error = F(1, 20)
    delta = F(1, 2) - error*n/(n-a)
    return dict(n=n, a=a, fair_tail=str(aligned), ordered_band=str(q), error=str(error),
                endpoint_mass_required=str(1-error*n/(a+1)), delta=str(delta),
                classical_time_at_density_1=str(m*delta/q),
                quantum_time_at_density_1=str(m*delta/(2*q)))


def noise(n, p):
    # Site 1 carries the parity of n-1 errors. Site n receives the head exactly.
    theta = 1-2*p
    return dict(n=n, p=str(p), worst=str((1+theta**(n-1))/2),
                all_correct=str((1-p)**(n-1)), best="1")


def main():
    data = dict(census=[audit(n, w, (n+1)//4) for n in range(3, 9)
                        for w in (n % 2, n, 3*n, 7*n)],
                windows=[window(100, w, 25) for w in (0, 100, 300, 900, 1900, 9900)],
                comparison=static_and_dynamic(),
                noise=[noise(100, p) for p in (F(1, 2), F(1, 100), F(1, 1000))],
                queue=[queue_census(j) for j in (2, 3, 8, 12)])
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    main()
