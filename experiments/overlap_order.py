"""Exact finite tests of relative orientation from overlapping pulse logs. No data files."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import comb
import json


def words(n):
    for value in range(1 << n):
        yield format(value, f"0{n}b")


def positive(w, d):
    # Count complete underlying streams, including unobserved padding to W+D.
    mass = Counter()
    for gap in range(-d, d + 1):
        for stream in words(w + abs(gap)):
            i, j = max(-gap, 0), max(gap, 0)
            mass[stream[i:i+w], stream[j:j+w]] += 1 << (d - abs(gap))
    return mass


def channel(w, d):
    mass = positive(w, d)
    n = (2*d+1) << (w+d)
    assert sum(mass.values()) == n
    forced = tv = unique = 0
    likelihood = Counter()
    for (x, y), a in mass.items():
        assert mass[x[::-1], y[::-1]] == a == mass[y, x]
        b = mass[x, y[::-1]]
        likelihood[a, b] += 1
        tv += max(0, a - b)
        if b == 0:
            forced += a
            matches = sum(x[max(g, 0):w+min(0, g)] == y[max(-g, 0):w-max(g, 0)]
                          for g in range(-d, d+1))
            assert matches > 0
            unique += a * (matches == 1)
    assert 0 <= unique <= forced <= tv < n
    # Posterior mean of the edge sign under its fair prior.
    law = Counter()
    for (a, b), count in likelihood.items():
        law[F(a-b, a+b)] += F((a+b)*count, 2*n)
    law[-1] += F(forced, 2*n)
    assert sum(law.values()) == 1 and all(law[-t] == p for t, p in law.items())
    r = sum(t*t*p for t, p in law.items())
    assert F(forced, n) <= r <= F(tv, n) == sum(abs(t)*p for t, p in law.items())
    values = dict(forced=F(forced, n), squared=r, tv=F(tv, n), unique=F(unique, n))
    return dict(w=w, d=d, **{k: str(v) for k, v in values.items()}), law


def square(law, row):
    # The two length-two paths have a common endpoint product. Combine both
    # likelihoods under the fair prior and sum over all possible reports.
    pair = Counter()
    for (x, a), (y, b) in product(law.items(), repeat=2):
        pair[x*y] += a*b
    z = score = info = 0
    for (x, a), (y, b) in product(pair.items(), repeat=2):
        z += (1+x*y)*a*b
        score += abs(x+y)*a*b
        if x*y != -1:
            info += (x+y)**2*a*b/(1+x*y)
    q, r = F(row["forced"]), F(row["squared"])
    lower, upper = 1-(1-q*q)**2, 1-(1-r*r)**2
    assert z == 1 and lower <= score and score**2 <= info <= upper
    return dict(w=row["w"], d=row["d"], success=str((1+score)/2),
                squared_posterior=round(float(info), 12), forced_path=str(lower), upper_squared=str(upper))


def consistency(q):
    # Draw four edge signs independently with erasures, then reject conflicts.
    weights = {0: 1-q, 1: q/2, -1: q/2}
    allowed = {tuple(s[i]*s[(i+1) % 4] for i in range(4))
               for s in product((-1, 1), repeat=4)}
    total = three = four = 0
    for edges in product(weights, repeat=4):
        compatible = sum(all(a == 0 or a == b for a, b in zip(edges, pattern))
                         for pattern in allowed)
        if not compatible:
            assert all(edges)
            continue
        # In a single square the cycle rank is one exactly when all four
        # edges are present. Compare planted and independent sign masses.
        planted = F(compatible, len(allowed))
        free = F(1, 2**sum(bool(e) for e in edges))
        assert planted == free * (2 if all(edges) else 1)
        mass = F(1)
        for e in edges:
            mass *= weights[e]
        total += mass
        if all(edges[:3]):
            three += mass
            if edges[3]:
                four += mass
    assert total == 1-q**4/2 and four/three == q/(2-q)
    return dict(pass_rate=str(total), aligned_close=str(q), filtered_close=str(four/three))


def orbit(w, d):
    # Independent starts modulo P. Count offsets where the two lengths overlap.
    p = 4*w-2
    overlap = sum(bool(set(range(w)) & {(g+j) % p for j in range(w)}) for g in range(p))
    assert overlap == 2*w-1
    q = channel(w, d)[0]
    return dict(w=w, d=d, period=p, overlap=overlap, **consistency(F(q["forced"])))


def single_clock_test():
    # Fix a traversal around a square. Count reports with a unique relative
    # orientation and unique signed displacement after conventions are aligned.
    m = positive(6, 1)
    gaps = Counter()
    for (x, y), count in m.items():
        if m[x, y[::-1]]:
            continue
        choices = [g for g in (-1, 0, 1)
                   if all(x[i] == y[i-g] for i in range(6) if 0 <= i-g < 6)]
        assert len(choices) == 1
        gaps[choices[0]] += count
    weights = {g: F(c, sum(m.values())) for g, c in gaps.items()}
    assert sum(weights.values()) == F(19, 32)
    consistent = F(0)
    for a, b, c, d in product(weights, repeat=4):
        if a+b+c+d == 0:
            consistent += weights[a]*weights[b]*weights[c]*weights[d]
    forced = sum(weights.values())**4
    return dict(shift_mass=[str(weights[g]) for g in (-1, 0, 1)],
                all_forced=str(forced), forced_conflict=str(forced-consistent),
                conflict_given_forced=str(1-consistent/forced))


def taps():
    # W=4, two taps three sites apart. A finite tape carries seven distinct
    # pulses past each tap. XOR gates use a separate cell at every contact.
    count = hits = 0
    conditional = Counter()
    for v, gap, bits in product((-1, 1), (-1, 0, 1), words(9)):
        state = list(map(int, bits))
        home = state[:]
        # For the reverse run put the second tap on the other side.
        delay, length = 3, 7
        contacts = [(t, 0, 0, t) for t in range(length)]
        contacts += [(t+delay+gap, 1, v*delay, t) for t in range(length)]
        def move(board, n):
            return [board[(i-n) % len(board)] for i in range(len(board))]
        def tick(board, logs, t, flip):
            for when, i, site, j in contacts:
                if when == t:
                    logs[i][j] ^= board[site]
            if flip and t == 5:
                board[0] ^= 1
            return board
        def run(flip):
            board = home[:]
            logs = [[0]*length for _ in range(2)]
            for t in range(11):
                board = move(tick(board, logs, t, flip), v)
            saved = [row[:] for row in logs]
            for t in reversed(range(11)):
                board = move(board, -v)
                if flip and t == 5:
                    board[0] ^= 1
                tick(board, logs, t, False)
            assert board == home and not any(map(any, logs))
            return saved
        live, changed = run(False), run(True)
        assert live[0] == changed[0] == [state[(-v*t) % 9] for t in range(length)]
        assert live[1] == [state[(-v*(t+gap)) % 9] for t in range(length)]
        assert [j for j in range(length) if changed[1][j] != live[1][j]] == [5-gap]
        assert live[1][5-gap] == live[0][5]
        conditional[v, gap, tuple(live[0][:4]), tuple(live[1][:4]), live[0][5]] += 1
        count += 1
        hits += live[0][5]
    assert 2*hits == count
    for (v, g, x, y, bit), n in conditional.items():
        assert conditional[v, g, x, y, bit ^ 1] == n
    return dict(inputs=count, reversible_runs=2*count, changed_downstream=count,
                history_classes=len(conditional)//2, pulse_ones=hits)


def dissemination():
    # One independent bit at the center of an odd square. Each round can
    # carry a message over one edge. Flood through previously unused nodes.
    side = 101
    center = (side//2, side//2)
    seen = frontier = {center}
    counts = [1]
    while frontier:
        following = {(x+dx, y+dy) for x, y in frontier
                     for dx, dy in ((1,0), (-1,0), (0,1), (0,-1))
                     if 0 <= x+dx < side and 0 <= y+dy < side} - seen
        if not following:
            break
        frontier = following
        seen = seen | frontier
        counts.append(len(seen))
    assert counts[-1] == side**2 and len(counts)-1 == side-1
    samples = []
    for r in (0, 10, 50, 99, 100):
        spacing = 2*r+2
        points = set(product(range(0, side, spacing), repeat=2))
        if len(points) == 1 and 2*r+1 < 2*(side-1):
            points.add((side-1, side-1))
        samples.append(dict(rounds=r, reached=counts[r], separated=len(points)))
    return dict(side=side, all_reached=len(counts)-1, samples=samples)


def main():
    rows, cells, thresholds = [], [], []
    for d in (1, 2, 3, 4):
        for w in range(d+1, d+7):
            row, law = channel(w, d)
            rows.append(row)
            if w in (d+4, d+5) and d <= 3:
                cells.append(square(law, row))
        block = rows[-6:]
        no = [r["w"] for r in block if F(r["squared"]) <= F(1, 2)]
        yes = [r["w"] for r in block if F(r["forced"]) > F(1, 2)]
        assert no == list(range(d+1, max(no)+1)) and yes[-2:] == [d+5, d+6]
        thresholds.append(dict(d=d, impossible_through=max(no), possible_from=min(yes)))
    # Compare 24 local cells at an interior grid site with 24 at a cycle site.
    wide = channel(12, 1)[0]
    lam = F(wide["tv"])
    assert lam == F(1953, 2048)
    path = lam**100
    ring = dict(link=wide, sites=200, distance=100,
                success_ceiling=round(float((1+2*path-path**2)/2), 12))
    w, d, edges = 80, 1, 10**6
    h = sum(F(1, 2**(w-abs(g))) for g in range(-d, d+1))
    other = (comb(2*edges, 2)-edges)*2*h
    mirror = edges*sum(F(1, 2**((w-abs(g))//2)) for g in range(-d, d+1))
    pairing = dict(w=w, d=d, edges=edges, unrelated=str(other), mirror=str(mirror))
    print(json.dumps(dict(channels=rows, square_thresholds=thresholds, four_sites=cells,
                          cycle=ring, controls=[orbit(w, 1) for w in (5, 6, 7)],
                          single_clock=single_clock_test(), anonymous=pairing, transport=taps(),
                          dissemination=dissemination()), indent=2))


if __name__ == "__main__":
    main()
