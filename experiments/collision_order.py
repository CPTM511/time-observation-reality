"""Finite checks for note 13. Only integer counts, rational probabilities and synthetic inputs."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations, product
from math import factorial, gcd, lcm
import json


def returns(n):
    # Enumerate simple directed edge sets. A repeated edge cannot occur in
    # an irreducible balanced return because it contains a simple cycle.
    edges = list(permutations(range(n), 2))
    count = 0
    for chosen in combinations(edges, n):
        out = dict(chosen)
        if len(out) < n or len(set(out.values())) < n:
            continue
        i = out[0]
        length = 1
        while i != 0:
            i, length = out[i], length+1
        count += length == n
    assert count == factorial(n-1)
    return count


def routes(signs):
    """A contact is indexed by an initial positive and negative carrier."""
    n = len(signs)
    plus = [i for i in range(n) if signs[i]]
    minus = [i for i in range(n) if not signs[i]]
    result = []
    for p, m in product(plus, minus):
        gap = (m-p) % n
        before = sum((j-p) % n < gap for j in minus)
        result.append((gap, (p+before) % n, p, m))
    return sorted(result)


def execute(signs, rightmost=False):
    # Independent construction using only the current neighbors. Each
    # labeled pair can be used once in the chosen finite interval.
    n = len(signs)
    slots = list(range(n))
    seen, histories = set(), [[] for _ in signs]
    while True:
        ready = []
        for site, p in enumerate(slots):
            m = slots[(site+1) % n]
            if signs[p] and not signs[m] and (p, m) not in seen:
                ready.append((site, p, m))
        if not ready:
            break
        site, p, m = ready[-1 if rightmost else 0]
        assert all((site+1) % n != j and (j+1) % n != site for j, _, _ in ready)
        histories[site].append((p, m))
        seen.add((p, m))
        slots[site], slots[(site+1) % n] = m, p
    shift = n-sum(signs)
    assert slots == list(range(n))[-shift:]+list(range(n))[:-shift]
    assert len(seen) == sum(signs)*shift
    return histories


def windings(signs, logs):
    # A moving label serves as a passive tracer. Count only visits by
    # local contacts at the same bond, without a global time assignment.
    n, k = len(signs), sum(signs)
    m = n-k
    last, checked = {}, set()
    ticks = [0]*n
    period = lcm(2, n//gcd(n, m))
    for sweep in range(max(period, 2*n)):
        for start, entries in enumerate(logs):
            i = (start+sweep*m) % n
            for pair in entries:
                ticks[i] += 1
                for label in pair:
                    if (i, label) in last:
                        assert ticks[i]-last[i, label] == (k if signs[label] else m)
                        checked.add((i, label))
                    last[i, label] = ticks[i]
        if sweep+1 == period:
            assert set(ticks) == {period*k*m//n}
    assert len(checked) == n*n


def diagnostic(signs, route):
    # Symbolic masks record which source bits occur in each register.
    n = len(signs)
    k, m = sum(signs), n-sum(signs)
    registers = [0]*n
    all_bits = (1 << n)-1
    pos = sum(1 << i for i, b in enumerate(signs) if b)
    useful = [0, 0]
    for sweep in range(2):
        for _, _, p, j in route:
            inputs = (1 << p, 1 << j, registers[p], registers[j])
            support = {0}
            for vec in inputs:
                support |= {s ^ vec for s in support}
            useful[sweep] += all_bits in support
            registers[p] ^= 1 << j
            registers[j] ^= 1 << p
        if sweep == 0:
            assert all(x == (all_bits ^ pos if signs[i] else pos)
                       for i, x in enumerate(registers))
        else:
            assert not any(registers)
    interfaces = sum(signs[i-1] > signs[i] for i in range(n))
    assert useful == [interfaces, interfaces]
    return 2*k*m, sum(useful)


def raw_reports(n):
    # Use actual binary records without access to a phase, label or schedule.
    k = n//2
    counts = Counter()
    simple_score = 0
    for positive in combinations(range(n), k):
        s = tuple(int(i in positive) for i in range(n))
        meetings = routes(s)*2
        for data in product((0, 1), repeat=n):
            memory = [0]*n
            target = sum(data) % 2
            for _, _, p, j in meetings:
                report = data[p], data[j], memory[p], memory[j]
                counts[report, target] += 1
                simple_score += (memory[p] ^ memory[j]) == target
                memory[p] ^= data[j]
                memory[j] ^= data[p]
            assert not any(memory)
    total = sum(counts.values())
    optimal = sum(max(counts[z, y] for y in (0, 1)) for z in product((0, 1), repeat=4))
    accuracy = F(optimal, total)
    assert simple_score == optimal
    assert accuracy == F(1, 2) + F(1, 4*(n-1))
    return dict(sites=n, cases=total, correct=optimal, accuracy=str(accuracy))


def complete(n):
    cases = contacts = readable = 0
    for signs in product((0, 1), repeat=n):
        if min(sum(signs), n-sum(signs)) < 2:
            continue
        route = routes(signs)
        logs = [[] for _ in signs]
        for _, i, p, j in route:
            logs[i].append((p, j))
        assert execute(signs) == logs == execute(signs, True)
        windings(signs, logs)
        c, r = diagnostic(signs, route)
        cases += 1
        contacts += c
        readable += r
    assert F(readable, contacts) == F(1, n-1)
    return dict(sites=n, cuts=cases, encounters=contacts, phase_readable=readable)


def example(n):
    k = n//2
    usable = F(1, n-1)
    return dict(sites=n, each_return=k, sweep=k*k,
                pairs_at_sweep=str(F(k*k, n-1)), readable=str(usable),
                informed=str((1+usable)/2), local=str(F(1, 2)+usable/4))


def binary_rules():
    # Bits follow carriers. Exchange the roles of the two carriers.
    switch = (0, 2, 1, 3)
    rules = []
    for gate in permutations(range(4)):
        if all(switch[gate[i]] == gate[switch[i]] for i in range(4)):
            assert all(gate[gate[i]] == i for i in range(4))
            assert all((gate[i] ^ gate[i ^ b]) in (1, 2) for i in range(4) for b in (1, 2))
            rules.append(list(gate))
    assert len(rules) == 4
    return rules


def probes(n):
    k = n//2
    masks = []
    for source in range(1 << n):
        registers = 0
        for p, m in product(range(k), range(k, n)):
            registers ^= ((source >> p) & 1) << m
            registers ^= ((source >> m) & 1) << p
        masks.append(registers)
    # Conditional memory states for an initially blank or maximally mixed
    # memory. For an equal superposition of all inputs the overlap factors
    # determine purity. A uniform coherent memory is invariant under shifts.
    size = 1 << n
    assert len(set(masks)) == 4
    unchanged = 0
    for x, y in product(masks, repeat=2):
        same = sum((z ^ x) == (z ^ y) for z in range(size))
        assert same == size * (x == y)
        unchanged += (x == y)
    for mask in set(masks):
        assert sorted(z ^ mask for z in range(size)) == list(range(size))
    for a, mask in enumerate(masks):
        for i in range(n):
            assert (mask ^ masks[a ^ (1 << i)]).bit_count() == k
        for p, m in product(range(k), range(k, n)):
            assert (((mask >> p) ^ (mask >> m)) & 1) == a.bit_count() % 2
    purity = F(unchanged, size*size)
    assert purity == F(1, 4)
    return dict(sites=n, classes=len(set(masks)), single_flip_targets=k,
                blank_purity=str(purity), mixed_purity=str(purity),
                blank_readout="1", mixed_readout="1/2")


def preparation(n):
    # Alternate signs on a balanced cut. Keep the data arbitrary.
    # The masks cancel the correct target from each local equation.
    count = Counter()
    matched = range(0, n, 2)
    for memory in product((0, 1), repeat=n):
        count["tried"] += 1
        count["ready"] += all(memory[i] == memory[i+1] for i in matched)
        count["any_opposite_pair"] += all(memory[i] == memory[j]
                                       for i in matched for j in range(1, n, 2))
    assert count["ready"] == 2**(n//2) and count["any_opposite_pair"] == 2
    return dict(sites=n, **count)


def reversal(n):
    # Check the two interventions that start on opposite blank boundaries.
    checked = 0
    for positive in combinations(range(n), n//2):
        s = tuple(int(i in positive) for i in range(n))
        route = routes(s)
        for chosen in range(n):
            # A single flipped datum relative to the all-zero word tests
            # a column of the linear response. Keep carrier labels fixed.
            starts = []
            for rev in (False, True):
                slots = list(range(n))
                registers = [0]*n
                shifted = [(g, (i+n//2) % n, p, m) for g, i, p, m in route]
                for _, i, p, m in (reversed(shifted) if rev else route):
                    j = (i+1) % n
                    assert (slots[i], slots[j]) == ((m, p) if rev else (p, m))
                    assert s[slots[i]] ^ rev and not (s[slots[j]] ^ rev)
                    registers[p] ^= int(chosen == m)
                    registers[m] ^= int(chosen == p)
                    slots[i], slots[j] = slots[j], slots[i]
                starts.append((slots, registers))
            assert starts[0] == starts[1]
            assert sum(starts[0][1]) == n//2
            checked += 1
    return dict(sites=n, responses=checked)


def challenge():
    # Alternate signs on twelve slots. Every positive carrier in turn
    # supplies a potential test. All other input bits are unknown and fair.
    n = 12
    s = tuple(i % 2 == 0 for i in range(n))
    pairs = [(p, j) for _, _, p, j in routes(s)]
    totals = Counter()
    for p0 in range(0, n, 2):
        target = (p0+1) % n
        for word in range(1 << n):
            for toggle in (0, 1):
                new = word ^ (toggle << p0)
                # A single intervention just after this carrier's first contact.
                # The pair's other contacts see the new value.
                b = 0
                for p, j in pairs:
                    source = word if (p, j) == (p0, target) else new
                    b ^= ((source >> p) & 1) << j
                    b ^= ((source >> j) & 1) << p
                for i in range(0, n, 2):
                    j = i+1
                    bit = ((b >> i) ^ (b >> j)) & 1
                    assert bit == ((new.bit_count() % 2) ^ (toggle if j == target else 0))
                    totals["readers"] += 1
                    totals["current_parity"] += bit == new.bit_count() % 2
                    totals["intervention"] += bit == toggle
    assert totals["intervention"]*2 == totals["readers"]
    assert totals["current_parity"]*12 == 11*totals["readers"]
    return dict(totals)


def local_case():
    # Compare three durations of a pulse on one carrier against zeros.
    n = 12
    signs = tuple(i % 2 == 0 for i in range(n))
    events = routes(signs)
    def run(start, stop):
        regs = [0]*n
        active = 0
        for _, _, p, m in events:
            if p == 0:
                regs[m] ^= int(start <= active < stop)
                active += 1
        return [j for j, b in enumerate(regs) if b]
    full, late, finite = run(0, 6), run(1, 6), run(1, 4)
    assert full == [1, 3, 5, 7, 9, 11] and late == full[1:] and finite == full[1:4]
    return dict(sites=n, full=full, after_first=late, three_contacts=finite)


def main():
    if not __debug__:
        raise SystemExit("Enable assertions")
    result = dict(binary=binary_rules(), probes=[probes(n) for n in (4, 6)],
                  preparation=[preparation(n) for n in (4, 6, 8, 10, 12)],
                  reversal=[reversal(n) for n in (4, 6, 8, 10)],
                  intervention=local_case(), challenge=challenge(),
                  cycles=[dict(slots=n, choices=returns(n)) for n in range(3, 7)],
                  clocks=[complete(n) for n in range(4, 11)],
                  transcripts=[raw_reports(n) for n in (4, 6, 8)],
                  examples=[example(n) for n in (4, 6, 8, 10, 20, 50, 100, 1000)])
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
