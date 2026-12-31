"""Note 44. Independent evidence, changes of a public label and reversible bonds."""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from math import comb, factorial
from itertools import product
import json

from flint import fmpq, fmpq_mat


def show(x, digits=15):
    with localcontext() as context:
        context.prec = 60
        return format(Decimal(int(x.numerator))/Decimal(int(x.denominator)), f".{digits}f")


def matching(n, ell):
    return factorial(n)//(factorial(n-2*ell)*2**ell*factorial(ell))


def count(ell, a, b):
    # For a specified matching, labelled by the atoms, sum over all internal bits.
    return comb(ell, b)*comb(ell-b, a)*2**(ell-a)*int(1+(a+b > 0))


def passage(n, ell, slow):
    """Reach zero marks before any bond changes. Solve the killed equations exactly."""
    pairs = [(k-b, b) for k in range(1, ell+1) for b in range(k+1)]
    pos = {s: i for i, s in enumerate(pairs)}
    size = len(pairs)
    M, rhs = fmpq_mat(size, size), fmpq_mat(size, 1)
    for i, (a, b) in enumerate(pairs):
        u = ell-a-b
        # Multiply every rate by 2*slow, with epsilon = 1/slow.
        M[i, i] = 2*comb(n-2*ell, 2)+u
        for coord, twice in [((a+1,b), u), ((a-1,b), 2*a),
                              ((a-1,b+1), 4*a), ((a+1,b-1), 2*b)]:
            if not twice:
                continue
            v = slow*twice
            M[i, i] += v
            if coord == (0, 0):
                rhs[i, 0] += v
            else:
                M[i, pos[coord]] -= v
    h = M.solve(rhs, algorithm="dixon")
    assert M*h == rhs and all(0 <= h[i, 0] <= 1 for i in range(size))
    return {s: h[i, 0] for i, s in enumerate(pairs)}


def trial(n, slows=()):
    # The killed systems are needed only for matchings with 5 or more bonds.
    z = starts = second = empty = three = five = 0
    success = {s: [fmpq(0), fmpq(0)] for s in slows}
    for ell in range(n//2+1):
        copies = matching(n, ell)
        z += copies*(2*5**ell-2**ell)
        starts += copies*2**ell*ell
        # Stationary flux to a second mark from a single A or B.
        second += copies*2**ell*3*comb(ell,2)
        empty += copies*2**ell
        for b in range(3, ell+1):
            weight = copies*2*comb(ell, b)*2**b*3**(ell-b)
            three += weight
            if b >= 5:
                five += weight
        if ell < 5:
            continue
        for s in slows:
            h = passage(n, ell, s)
            for (a, b), v in h.items():
                if b >= 5:
                    weight = copies*count(ell,a,b)
                    success[s][0] += weight*v
                    success[s][1] += weight*v*v
    ceiling = min(F(1), F(12*(n//2)*starts, 3*z))
    row = dict(n=n, z=str(z), empty=show(F(empty,z), 21),
               rate=show(F(starts,z), 21), spacing=show(F(z,starts), 9),
               three=show(F(three,z)), five=show(F(five,z)),
               ordinary_survivor_cap=show(ceiling),
               uninterrupted_cap=show(min(1, F(2*(n//2)*starts, 3*z)), 21),
               second_rate=show(F(second,z), 21),
               varied_rates_cap=show(min(1, F((n//2-1)*second, z)), 21))
    if slows:
        row["strict"] = [dict(slow=s, past=show(p/z, 32), both=show(q/z, 32))
                         for s, (p,q) in success.items()]
    return row


def certificates():
    # A full row of ones can assert 1, a full column of zeros can assert 0.
    results, heard, triples = [0,0], [0,0], [0,0]
    for x in product((0,1), repeat=9):
        yes = sum(all(x[i:i+3]) for i in (0,3,6))
        no = sum(not any(x[i::3]) for i in (0,1,2))
        assert not (yes and no)
        w = 1 if yes else (0 if no else x[0])
        results[w] += 1
        heard[w] += int(yes+no > 0)
        triples[w] += int(yes+no == 3)
    return dict(truth=results, reports=heard, three=triples)


# An unspecified bond is absent. Internal states are U_i, A_x or B_xy.
# B stores y publicly and x XOR y privately. Use the decoded label x below.
def move(state, edge, mode, bit):
    old = state.get(edge, "")
    new = old
    if mode == "bind":
        if old == "U"+bit:
            new = ""
        elif not old and all(set(edge).isdisjoint(e) for e in state):
            new = "U"+bit
    elif mode == "mark":
        others = {v[1] for e,v in state.items() if e != edge and v[0] in "AB"}
        assert len(others) <= 1
        if not others and old:
            if old[0] == "U":
                new = "A"+old[1]
            elif old[0] == "A":
                new = "U"+old[1]
        elif others:
            label, = others
            if old == "U"+bit:
                new = "A"+label
            elif old == "A"+label:
                new = "U"+bit
    elif mode == "cover":
        if old.startswith("A"):
            new = "B"+old[1]+bit
        elif old.startswith("B") and old[2] == bit:
            new = "A"+old[1]
    else:
        raise ValueError(mode)
    out = state.copy()
    if new:
        out[edge] = new
    else:
        out.pop(edge, None)
    return out


def all_states(atoms, label=None):
    if not atoms:
        yield {}
        return
    i, *rest = atoms
    yield from all_states(rest, label)
    for j in rest:
        other = [x for x in rest if x != j]
        for v in ("U0","U1","A0","A1","B00","B01","B10","B11"):
            key = label if v.startswith("U") else v[1]
            if label is None or key == label:
                for sub in all_states(other, key):
                    yield {(i,j):v, **sub}


def microscopic():
    from itertools import combinations
    from collections import Counter
    n = 6
    tally, tested = Counter(), 0
    for state in all_states(list(range(n))):
        ell = len(state)
        a = sum(v[0]=="A" for v in state.values())
        b = sum(v[0]=="B" for v in state.values())
        u = ell-a-b
        tally[ell,a,b] += 1
        flow = Counter()
        for edge, mode, bit in product(combinations(range(n), 2), ("bind","mark","cover"), "01"):
            out = move(state, edge, mode, bit)
            tested += 1
            assert move(out, edge, mode, bit) == state
            if out != state:
                assert len({v[1] for v in out.values() if v[0]!="U"}) <= 1
                flow[state.get(edge,"-")[0]+out.get(edge,"-")[0]] += 2 if mode=="cover" else 1
        # Twice the continuous rates at epsilon = 1.
        target = Counter({"-U":2*comb(n-2*ell,2), "U-":u, "UA":u if a+b else 2*u,
                          "AU":2*a, "AB":4*a, "BA":2*b})
        assert flow == +target
    for (ell,a,b), v in tally.items():
        assert v == matching(n,ell)*count(ell,a,b)
    assert sum(tally.values()) == int(trial(n)["z"])
    return dict(n=n, states=sum(tally.values()), proposals=tested)


def interventions():
    # Four separately bound pairs. Compare both values of the founding bit
    # with the other three unmarked inputs and later displays held fixed.
    edges = [(2*i,2*i+1) for i in range(4)]
    cases = 0
    for private, later in product(product("01", repeat=3), repeat=2):
        for founder in "01":
            before = {e:"U"+i for e,i in zip(edges, (founder,)+private)}
            path = [(edges[0],"mark","0")]
            path += [(e,"mark",i) for e,i in zip(edges[1:],private)]
            path += [(edges[0],"mark","1")]
            path += [(e,"cover",i) for e,i in zip(edges[1:],later)]
            current = before
            for step in path:
                current = move(current,*step)
            assert current[edges[0]] == "U1"
            assert all(current[e] == "B"+founder+i for e,i in zip(edges[1:],later))
            for step in reversed(path):
                current = move(current,*step)
            assert current == before
            cases += 1
    return cases


def rivals():
    # Condition on three later, nonfounding records chosen without their signs.
    # Check detailed balance after stripping off transfer of the common bit.
    for k in range(1,25):
        old, new = F(1, 2**(k-1)), F(1, 2**k)
        assert old*F(1,4) == new*F(1,2)
        assert old*2**k == 2
    no_transfer, hidden, erased = {}, {}, {}
    for i in (0,1):
        no_transfer[i] = sum(signs == (i,)*3 for signs in product((0,1),repeat=3))
        hidden[i] = []
        for h in (0,1):
            shown, saved = h, i
            assert (saved,shown) == (i,h)
            hidden[i].append(shown)
        erased[i] = set()
        for y in product((0,1),repeat=3):
            d = tuple(i ^ bit for bit in y)
            assert all((u ^ v) == i for u,v in zip(y,d))
            for fresh in product((0,1),repeat=3):
                visible, removed = (y,fresh), d
                assert all((u ^ v) == i for u,v in zip(y,removed))
                erased[i].add(visible)
    assert hidden[0] == hidden[1] and no_transfer == {0:1,1:1}
    assert len(erased[0]) == 64 and erased[0] == erased[1]
    return dict(no_transfer=str(F(no_transfer[0],8)), hidden=str(F(1,2)),
                erased_states_per_input=len(erased[0]))


def run():
    return dict(grid=certificates(), microscopic=microscopic(), changed_bit_paths=interventions(), controls=rivals(),
                sizes=[trial(n, (1,10**6,10**9,10**12) if n==48 else ())
                       for n in (12,16,20,24,28,32,36,40,44,48,52,56)])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    print(json.dumps(run(), indent=2))
