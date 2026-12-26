"""Collision histories from an unconditioned reversible gas. All data are synthetic."""
import json
from itertools import product
from math import comb, sqrt

import numpy as np


# Dormant 0..q-1, active q..2q-1. The input order is (right mover, left mover).
def pair(a, b, q, rule="gas"):
    if rule == "bypass":
        return a, b
    if a == b:
        c = (a+q) % (2*q)
        return c, c
    if min(a, b) >= q and rule != "straight":
        return b, a
    if rule == "mixed" and min(a, b) < q <= max(a, b):
        return (a//q)*q+b % q, (b//q)*q+a % q
    return a, b


def tables(q, rule="gas"):
    tab = np.empty((2*q, 2*q, 2), dtype=np.int16)
    for a, b in product(range(2*q), repeat=2):
        c, d = pair(a, b, q, rule)
        assert pair(c, d, q, rule) == (a, b) and pair(b, a, q, rule) == (d, c)
        tab[a, b] = c, d
    return tab[..., 0].copy(), tab[..., 1].copy()


def word(r, l, q):
    seq = np.empty((r.shape[0], 2*r.shape[1]-1), dtype=r.dtype)
    seq[:, ::2], seq[:, 1::2] = r, l[:, 1:]
    use = seq >= q
    out = np.full_like(seq, -1)
    row, col = np.nonzero(use)
    out[row, np.cumsum(use, axis=1)[row, col]-1] = seq[row, col]
    return out


def eligible(r, l, q):
    ok = np.all(r >= q, axis=1)
    for j in range(1, r.shape[1]):
        a, b, c = r[:, j-1], l[:, j], r[:, j]
        ok &= np.where(b >= q, (a != b) & (b != c), a != c)
    return ok


def local(r, l, op):
    u, v = op
    new = np.zeros_like(l)
    new[:, 1:] = v[r[:, :-1], l[:, :-1]]
    return u[r, l], new


def counts(before, after):
    return [int(np.count_nonzero(a)) for a in (~before & after, before & ~after, before & after)]


def enumerate_step():
    q, k = 3, 4
    base = 2*q
    size = base**(2*k)
    totals = {}
    for rule in ("gas", "straight", "mixed", "bypass"):
        op = tables(q, rule)
        entries = np.zeros(3, dtype=int)
        live = repaired = written = intakes = 0
        for start in range(0, size, base**6):
            z = np.arange(start, start+base**6)
            w = np.array([(z//base**j) % base for j in range(2*k)], dtype=np.int16)
            r, l = w[:k].T, w[k:].T
            ok = eligible(r, l, q)
            nr, nl = local(r, l, op)
            after = eligible(nr, nl, q)
            entries += counts(ok, after)
            live += int(ok.sum())
            if rule == "gas":
                birth = ~ok & after
                assert np.array_equal(birth, eligible(r[:, :-1], l[:, :-1], q) &
                                      (r[:, -1] < q) & (r[:, -1] == l[:, -1]) &
                                      (r[:, -2] != r[:, -1]+q) & (r[:, 0] != l[:, 0]))
                assert np.array_equal(ok & ~after, ok & (l[:, 0] == r[:, 0]))
            take = ok & (l[:, 0] >= q) & (l[:, 0] != r[:, 0])
            source = word(r[take], l[take], q)
            target = word(nr[take], nl[take], q)
            # The newest k colors must be an actual one-place update.
            matches = (target[:, 0] == l[take, 0]) & np.all(target[:, 1:k] == source[:, :k-1], axis=1)
            written += int((matches & after[take]).sum())
            intakes += int(take.sum())
            ri = r[ok].copy()
            ri[:, -1] -= q
            pr, pl = local(ri, l[ok], op)
            repaired += int((after[ok] & np.all(pr == nr[ok], axis=1) &
                             np.all(pl == nl[ok], axis=1)).sum())
        totals[rule] = dict(total=size, ready=live, enter_exit_stay=entries.tolist(),
                            possible_intakes=intakes, correct_and_ready=written, repaired=repaired)
    return totals


def cyclic(seq):
    stack = []
    for a in seq:
        if stack and a == stack[-1]:
            stack.pop()
        else:
            stack.append(a)
    while len(stack) > 1 and stack[0] == stack[-1]:
        stack = stack[1:-1]
    return min((tuple(stack[i:]+stack[:i]) for i in range(len(stack))), default=())


def sectors():
    # Independent spatial check. In fixed spatial order an output pair is (left, right).
    q = 3
    changed = {}
    for rule in ("gas", "straight", "mixed", "bypass"):
        diff = 0
        for block in product(range(2*q), repeat=4):
            a, b, c, d = block
            u, v = pair(a, b, q, rule)
            x, y = pair(c, d, q, rule)
            diff += cyclic([z for z in block if z >= q]) != cyclic([z for z in (v, u, y, x) if z >= q])
        changed[rule] = diff
    assert changed["gas"] == 0 and changed["mixed"] > 0
    return dict(states=(2*q)**4, changed=changed)


def interventions():
    q, k = 3, 4
    # All eligible interiors, one representative per possible exterior input.
    w = np.array(list(product(range(2*q), repeat=2*k-1)), dtype=np.int16)
    r = w[:, :k]
    l = np.column_stack([np.zeros(len(r), dtype=np.int16), w[:, k:]])
    ready = eligible(r, l, q)
    r, l = r[ready], l[ready]
    w = word(r, l, q)
    a, b = w[:, 0], w[:, 1]
    c = 12-a-b
    trials = {}
    for rule in ("gas", "straight", "mixed", "bypass"):
        op = tables(q, rule)
        # b,c vs c,b. The c,a control also reverses the two turn types.
        cases = {}
        for key, inputs in (("bc", (b, c)), ("cb", (c, b)), ("ca", (c, a))):
            x, y = r.copy(), l.copy()
            kept = np.ones(len(x), dtype=bool)
            for event in (*inputs, *([0]*(k-1))):
                y[:, 0] = event
                x, y = local(x, y, op)
                kept &= eligible(x, y, q)
            end = word(x, y, q)
            expect = np.column_stack([inputs[1], inputs[0], a, b])
            same = np.all(end[:, :k] == expect, axis=1)
            y[:, 0] = b
            px, _ = local(x, y, op)
            cases[key] = [int(kept.sum()), int((kept & same).sum()), int((px[:, 0] < q).sum())]
            if rule == "gas":
                assert kept.all() and same.all() and np.all((px[:, 0] < q) == (key == "cb"))
        trials[rule] = cases
    return dict(interiors=len(r), cases=trials)


def grow(k):
    # Exact, finite history of formation from all dormant modes.
    q = 3
    r = (np.arange(k) % 2)[None, :].astype(np.int16)
    l = np.full_like(r, 2)
    op = tables(q)
    counts = [0]
    for t in range(2*k-1):
        l[0, 0] = t % 2 if t < k else 2
        r, l = local(r, l, op)
        counts.append(int((r >= q).sum()))
    assert eligible(r, l, q)[0] and counts == [0]+[(t+2)//2 for t in range(2*k-1)]
    return counts


def rates(q, k, horizon):
    r = (q-1)/q
    s = (1+r)/2
    p = .5*(r*s/2)**(k-1)
    hist = []
    for h in range(k):
        need = k-h
        ready = comb(k-1, h)*r**h/(1+r)**(k-1)
        b = s**(k-1)*sum(comb(t-1, need-1)*(r/2)**need*.5**(t-need)
                         for t in range(need, horizon-k+2))
        hist.append((ready, b, s**(k-1)*r**need))
    assert abs(sum(w*a for w, _, a in hist)-r**k) < 1e-12
    return dict(ready=p, entry=p/(2*q), alive=s**horizon,
                past=sum(w*b for w, b, _ in hist), both=sum(w*b*b for w, b, _ in hist),
                full=r**k, first_two_distinct=2*(q-2)/q**2,
                history_by_h=[[round(x, 10) for x in row] for row in hist])


def follow(r, l, idx, k, q, op, steps, reverse):
    # Whole periodic rings. Candidates ride consecutive right-moving slots.
    # r holds its index, l moves to the next slot after a forward scattering.
    u, v = op
    rows, cols = idx
    body = (cols[:, None]+np.arange(k)) % r.shape[1]
    alive = np.ones(len(rows), dtype=bool)
    written = np.zeros(len(rows), dtype=int)
    checked = np.zeros((len(rows), k), dtype=np.int16)
    for t in range(steps):
        if reverse:
            nxt = np.roll(l, -1, axis=1)
            r, l = u[r, nxt], v[r, nxt]
            arrival = l[rows, cols]
        else:
            r, l = u[r, l], np.roll(v[r, l], 1, axis=1)
            arrival = l[rows, (cols+k) % r.shape[1]]
        alive &= eligible(r[rows[:, None], body], l[rows[:, None], body], q)
        add = alive & (arrival >= q) & (written < k)
        checked[add, written[add]] = arrival[add]
        written[add] += 1
    return alive, written == k, checked, r, l


def audit(r, l, q, k, steps, idx=None):
    op = tables(q)
    if idx is None:
        all_ok = r >= q
        for j in range(1, k):
            a, b, c = (np.roll(x, -n, axis=1) for x, n in ((r, j-1), (l, j), (r, j)))
            all_ok &= (c >= q) & np.where(b >= q, (a != b) & (b != c), a != c)
        idx = np.nonzero(all_ok)
    rows, cols = idx
    block = (rows[:, None], (cols[:, None]+np.arange(k)) % r.shape[1])
    assert eligible(r[block], l[block], q).all()
    labels = word(r[block], l[block], q)
    h = (l[block][:, 1:] >= q).sum(axis=1)
    backward, past, old, _, _ = follow(r, l, idx, k, q, op, steps, True)
    alive, future, new, x, y = follow(r, l, idx, k, q, op, steps, False)
    assert np.array_equal(old[past], labels[past, :k])
    rev_words = labels[np.arange(len(labels))[:, None], (k+h-1)[:, None]-np.arange(k)]
    assert np.array_equal(new[future], rev_words[future])
    # Validate the entire field, including all unselected positions.
    for t in range(steps):
        z = np.roll(y, -1, axis=1)
        x, y = op[0][x, z], op[1][x, z]
    assert np.array_equal(x, r) and np.array_equal(y, l)
    return rows, labels[:, :k], h, alive, backward, past, future


def summary(q, k):
    n, width, steps = 4096, 96, 32
    seed = 230000+100*q+k
    rng = np.random.default_rng(seed)
    r, l = rng.integers(2*q, size=(2, n, width), dtype=np.int16)
    rows, labels, h, live, back, past, future = audit(r, l, q, k, steps)
    truth = rates(q, k, steps)
    ready = np.bincount(rows, minlength=n)
    def measure(num, den, theory):
        # Ratio standard error from independent ring totals. Within-ring overlap is allowed.
        obs = num.sum()/den.sum()
        se = (num-obs*den).std(ddof=1)/(sqrt(n)*den.mean())
        return [int(num.sum()), round(float(obs), 9), round(float(theory), 9), round(float(se), 9)]
    out = dict(ready=measure(ready, np.full(n, width), truth["ready"]))
    for name, mask, target in (("survive", live, "alive"), ("back", back, "alive"),
                               ("past", past, "past"), ("future", future, "past"),
                               ("both", past & future, "both")):
        out[name] = measure(np.bincount(rows[mask], minlength=n), ready, truth[target])
    hist = [[int(((h == i) & mask).sum()) for mask in (np.ones_like(past), past, future, past & future)]
            for i in range(k)]
    return dict(seed=seed, q=q, k=k, rings=n, width=width, steps=steps, counts=out,
                by_h=hist, predictions={a:round(x, 10) if isinstance(x, float) else x
                                        for a, x in truth.items()})


def remote():
    # Two fixed sites. Condition separately on the present shape at each site only.
    n, width, k, q, steps, seed = 8192, 64, 4, 3, 16, 230099
    rng = np.random.default_rng(seed)
    r, l = rng.integers(2*q, size=(2, n, width), dtype=np.int16)
    w = np.array(list(product(range(2*q), repeat=2*k-1)), dtype=np.int16)
    rr, ll = w[:, :k], np.column_stack([np.zeros(len(w), dtype=np.int16), w[:, k:]])
    take = np.flatnonzero(eligible(rr, ll, q))
    for i in (0, width//2):
        choices = rng.choice(take, size=n)
        r[:, i:i+k] = rr[choices]
        l[:, i+1:i+k] = ll[choices, 1:]
    idx = np.tile(np.arange(n), 2), np.repeat([0, width//2], n)
    _, label, _, _, _, past, future = audit(r, l, q, k, steps, idx)
    t = (label[:, 0] == label[:, 2]).astype(int)+2*(label[:, 1] == label[:, 3])
    a, b = t.reshape(2, n)
    signs = (past.astype(int)-future.astype(int)).reshape(2, n)
    both = (signs != 0).all(axis=0)
    match = (signs[0] == signs[1]) & both
    return dict(seed=seed, q=q, k=k, rings=n, width=width, steps=steps,
                turn_pairs=np.bincount(4*a+b, minlength=16).reshape(4, 4).tolist(),
                sign_pairs=np.bincount(3*(signs[0]+1)+signs[1]+1, minlength=9).reshape(3, 3).tolist(),
                equal_turns=int((a == b).sum()), both_one_sided=int(both.sum()),
                same_side=int(match.sum()))


def currents(right):
    # A different stationary law for the same vertices. Stratify by imposed current.
    n, width, k, q, steps, seed = 4096, 64, 4, 3, 16, 230400+int(100*right)
    left = 1-right
    rng = np.random.default_rng(seed)
    r, l = rng.integers(q, size=(2, n, width), dtype=np.int16)
    r += q*(rng.random(r.shape) < right)
    l += q*(rng.random(l.shape) < left)
    votes = []
    for i in (0, width//2):
        votes.append(((r[:, i:i+8] >= q).sum(axis=1)+(l[:, i:i+7] < q).sum(axis=1)) >= 8)
    same = int((votes[0] == votes[1]).sum())
    w = np.array(list(product(range(2*q), repeat=2*k-1)), dtype=np.int16)
    rr, ll = w[:, :k], np.column_stack([np.zeros(len(w), dtype=np.int16), w[:, k:]])
    take = np.flatnonzero(eligible(rr, ll, q))
    h = (ll[take] >= q).sum(axis=1)
    weight = left**h*right**(k-1-h)
    for i in (0, width//2):
        select = rng.choice(take, size=n, p=weight/weight.sum())
        r[:, i:i+k] = rr[select]
        l[:, i+1:i+k] = ll[select, 1:]
    idx = np.tile(np.arange(n), 2), np.repeat([0, width//2], n)
    _, _, _, _, _, past, future = audit(r, l, q, k, steps, idx)
    sign = (past.astype(int)-future.astype(int)).reshape(2, n)
    valid = (sign != 0).all(axis=0)
    return dict(right=right, seed=seed, rings=n, width=width, steps=steps,
                same_current=same, past=int(past.sum()), future=int(future.sum()),
                both_one_sided=int(valid.sum()), same_side=int(((sign[0] == sign[1]) & valid).sum()))


def middle_order():
    # Fix b=3 (the starting front), a=4 (the second mark), c=5 by color symmetry.
    q, k = 3, 4
    b, a, c = 3, 4, 5
    op = tables(q)
    x = np.array(list(product(range(6), repeat=7)), dtype=np.int16)
    r, l = x[:, :k], np.column_stack([np.zeros(len(x), dtype=np.int16), x[:, k:]])
    ok = eligible(r, l, q)
    r, l = r[ok], l[ok]
    w = word(r, l, q)
    reps = (w[:, 0] == b) & (w[:, 1] == a)
    r, l = r[reps], l[reps]
    outer = np.array(list(product(range(6), repeat=4)), dtype=np.int16)
    # Factor the exterior calculation. First save every edge sent to the two
    # rear slots, then compress equal rear states after the common prefix.
    def outflow(second, third, gap):
        p, v, outputs = r.copy(), l.copy(), []
        incoming = [a, second, third, a]+list(gap)+[b, a]+[a-q]*5
        for t, event in enumerate(incoming):
            v[:, 0] = event
            outputs.append(op[1][p[:, -1], v[:, -1]])
            p, v = local(p, v, op)
            if t == 6:
                assert (p == [a, third, second, a]).all() and (v[:, 1:] < q).all()
        return np.array(outputs)

    first = outflow(b, c, (1, 1, 1))
    pr = np.broadcast_to(outer[:, 0], (len(r), len(outer)))
    sr = np.broadcast_to(outer[:, 1], pr.shape)
    pl = np.broadcast_to(outer[:, 2], pr.shape)
    sl = np.broadcast_to(outer[:, 3], pr.shape)
    u, v = op
    for t in range(8):
        pr, sr, pl, sl = u[pr, pl], u[sr, sl], first[t, :, None], v[pr, pl]
    # At layer 8 the next three incoming marks are the three guards.
    code = 36*pr+6*sr+sl
    keys = np.arange(216, dtype=np.int16)
    weight = np.array([np.bincount(row, minlength=216) for row in code])
    n = int(weight.sum())
    results = {}
    for gap in product(range(q), repeat=3):
        modes = []
        for second, third in ((b, c), (c, b)):
            y = outflow(second, third, gap)
            assert np.array_equal(y[:7], first[:7])
            assert (y[7:12] == np.array([*gap, a, second])[:, None]).all()
            p, s, z = keys//36, (keys//6) % 6, keys % 6
            for incoming in (*gap, a, second):
                p, s, z = u[p, incoming], u[s, z], v[p, incoming]
            modes.append(u[s, z] >= q)
        delta = modes[0] != modes[1]
        per = weight[:, delta].sum(axis=1)
        mode_counts = [int(weight[:, 2*modes[0]+modes[1] == val].sum()) for val in range(4)]
        results["".join("bac"[j] for j in gap)] = dict(switches=int(per.sum()),
                                affected=int((per > 0).sum()), modes=mode_counts)
    assert results["aaa"]["switches"] == 0 and results["aab"]["switches"] == 16992
    return dict(representatives=len(r), outer=len(outer), total=n, guards=results)


def shared_route(d):
    """Sample a restricted spacelike cut, move it back, then evolve a closed ring."""
    q, k, n, seed = 3, 4, 256, 230300+d
    m = 4*(d+8)
    rng = np.random.default_rng(seed)
    r, l = rng.integers(2*q, size=(2, n, m), dtype=np.int16)
    u, v = tables(q)
    # At t=d the windows have distinct exterior inputs. Only the first
    # incident color b=1 must be compatible. No shared second color required.
    w = np.array(list(product(range(2*q), repeat=2*k-1)), dtype=np.int16)
    rr, ll = w[:, :k], np.column_stack([np.zeros(len(w), dtype=np.int16), w[:, k:]])
    valid = np.flatnonzero(eligible(rr, ll, q) & (rr[:, 0] != q+1))
    left, right = (rng.choice(valid, size=n) for _ in range(2))
    r[:, d:d+k], l[:, d+1:d+k] = rr[left], ll[left, 1:]
    l[:, -np.arange(k)], r[:, -np.arange(1, k)] = rr[right], ll[right, 1:]
    right_in = np.zeros((n, d), dtype=np.int16)
    left_in = rng.integers(1, q, size=(n, d), dtype=np.int16)
    expected = [word(rr[ix], ll[ix], q)[:, :k] for ix in (left, right)]
    checks = {}
    for order in ("10102", "12010", "silent"):
        a, b = right_in.copy(), left_in.copy()
        if order != "silent":
            a[:, :5] = b[:, :5] = list(map(int, order))
        x, y = r.copy(), l.copy()
        for t in reversed(range(d)):
            z = np.roll(y, -1, axis=1)
            x, y = u[x, z], v[x, z]
            # Only the two incoming edges at the boundary of the earlier cone.
            x[:, t], y[:, 0] = a[:, t], b[:, t]
        init = (x.copy(), y.copy())
        for t in range(d+9):
            if t < d:
                assert np.array_equal(x[:, t], a[:, t]) and np.array_equal(y[:, 0], b[:, t])
            if t in (d, d+5, d+8):
                views = [(x[:, d:d+k], y[:, d:d+k]),
                         (y[:, t-d-np.arange(k)], x[:, t-d-np.arange(k)])]
                for side, (first, other) in enumerate(views):
                    assert eligible(first, other, q).all()
                    actual = word(first, other, q)[:, :k]
                    if order == "silent" or t == d:
                        assert np.array_equal(actual, expected[side])
                    else:
                        s = q+np.array(list(map(int, order[:0:-1])))
                        assert (actual == s).all()
                    if t == d+8:
                        assert (other[:, 1:] < q).all()
            x, y = u[x, y], np.roll(v[x, y], 1, axis=1)
        for _ in range(d+9):
            z = np.roll(y, -1, axis=1)
            x, y = u[x, z], v[x, z]
        assert np.array_equal(init[0], x) and np.array_equal(init[1], y)
        checks[order] = n
    r0 = (q-1)/q
    p = .5*(r0*(1+r0)/4)**(k-1)
    direct = 2*q*(q-1)*(q-2)/(2*q)**10 * 4.**(5-d) * (p*r0)**2
    quiet = direct*((q-1)/q**2)**(d-5)
    return dict(distance_parameter=d, seed=seed, trials=checks, width=m,
                route=f"{direct:.9g}", guarded=f"{quiet:.9g}")


if __name__ == "__main__":
    print(json.dumps(dict(exhaustive=enumerate_step(), sectors=sectors(), growth=grow(6),
                          reversal_tests=interventions(), remote=remote(),
                          currents=[currents(p) for p in (.25, .75)],
                          middle=middle_order(),
                          routes=[shared_route(d) for d in (10, 16, 32)],
                          whole=[summary(q, k) for q in (3, 4, 8, 16) for k in (4, 6)]), indent=2))
