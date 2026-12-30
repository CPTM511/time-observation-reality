"""Note 37. Reversible clusters, detached dimers and noisy local memories."""
from collections import Counter
from decimal import Decimal as D, localcontext
from fractions import Fraction as Q
from itertools import product
import json


def words(m):
    return product((0, 1), repeat=m)


def components(n, edges, bonds):
    labels = list(range(n))
    for (i, j), bit in zip(edges, bonds):
        if bit:
            x, y = labels[i], labels[j]
            labels = [x if z == y else z for z in labels]
    return labels


def exchange(s, edges, o, controls):
    masks, reservoir = controls
    bonds, out = list(o), list(reservoir)
    for k, (i, j) in enumerate(edges):
        if masks[k] and s[i] == s[j]:
            bonds[k], out[k] = out[k], bonds[k]
    return tuple(bonds), (masks, tuple(out))


def recolor(s, labels, coins, live):
    out = []
    for i, spin in enumerate(s):
        group = [k for k, label in enumerate(labels) if label == labels[i]]
        change = sum(coins[k] for k in group) % 2 if live or len(group) == 1 else 0
        out.append(spin ^ change)
    return tuple(out)


def finite(edges, live):
    """Stationary weight proportional to 2^(open bonds). The reservoir odds are 2 to 1."""
    n, m = 3, len(edges)
    states = [(s, o) for s, o in product(words(n), words(m))
              if all(not b or s[i] == s[j] for b, (i, j) in zip(o, edges))]
    controls = list(product(words(m), repeat=2))
    # Sum over the controls of either swap separately, retaining the outgoing bits.
    swaps, color, influence = Counter(), Counter(), 0
    for s, o in states:
        for c in controls:
            w, back = exchange(s, edges, o, c)
            assert exchange(s, edges, w, back) == (o, c)
            assert sum(o)+sum(c[1]) == sum(w)+sum(back[1])
            swaps[(s, o), (s, w)] += 2**sum(c[1])
        labels = components(n, edges, o)
        for q in words(n):
            y = recolor(s, labels, q, live)
            assert recolor(y, labels, q, live) == s
            color[(s, o), (y, o)] += 1
            twin = recolor(s, labels, (1-q[0], *q[1:]), live)
            for i in range(n):
                assert (y[i] != twin[i]) == (
                    labels[i] == labels[0] and (live or labels.count(labels[0]) == 1))
            influence += y[2] != twin[2]
    flows = Counter()
    for x in states:
        row = Counter({x: 2**sum(x[1])})
        for matrix in (swaps, color, swaps):
            nxt = Counter()
            for (i, j), weight in matrix.items():
                nxt[j] += weight*row[i]
            row = +nxt
        assert sum(row.values()) == 2**(sum(x[1])+n)*6**(2*m)
        for y, total in row.items():
            flows[x, y] = total
    assert all(weight == flows[y, x] for (x, y), weight in flows.items())
    return dict(edges=m, live=live, states=len(states), positive_flows=len(flows),
                weight=sum(flows.values()), paired_inputs=len(states)*2**n,
                changed_at_site_2=influence)


def two_edges(theta, t, rho):
    """Integrate all histories on one pendant pair. Condition on its parent's sign."""
    a = 2*theta/(1+theta)
    u, z = theta*(1-theta), theta**2*(1-a)*t*(1-(1-a)*t)
    obs = Counter()
    for x in (-1, 1):
        for o, spins, w in product(words(2), product((-1, 1), repeat=2), words(2)):
            p = theta**sum(o)*(1-theta)**(2-sum(o))
            for before, after, i, j in zip(o, w, (x, spins[0]), spins):
                if before:
                    p *= int(i == j)
                else:
                    p /= 2
                keep = (1-t)*before+t*a*int(i == j)
                p *= keep if after else 1-keep
            if w != (0, 1):
                obs[x, 0, 0] += p
                continue
            for m in (-1, 1):
                obs[x, spins[0], m] += p*(1+rho*m*(2*int(all(o))-1))/2
        assert obs[x, 0, 0] == 1-u
        for s, m in product((-1, 1), repeat=2):
            assert obs[x, s, m] == u*(1-rho*m)/4+rho*m*z*(x == s)
    info = Q()
    for s, m in product((-1, 1), repeat=2):
        pos, neg = obs[1, s, m], obs[-1, s, m]
        if pos+neg:
            info += (pos-neg)**2/(2*(pos+neg))
    assert info == 4*rho**2*z**2*u/(u*u-rho**2*(2*z-u)**2)
    return dict(theta=str(theta), turnover=str(t), bias=str(rho), z=str(z), information=str(info))


def fmt(x):
    # A common scientific format also for values very close to one.
    return format(x, ".18E") if x else "0"


def row(b, theta, n, t):
    one = D(1)
    a = 2*theta/(1+theta)
    d = n-1
    beta = 1-(1-a)*t
    u = theta*(1-theta)
    z = theta**2*(1-a)*t*beta
    lam = b*theta**2
    assert 0 < z < u
    hit = 1-(1-z)**b
    for _ in range(d):
        hit = 1-(1-theta*hit)**b
    peak = min(one, 1/((n+1)*(1-a)))
    sites = 1+2*(sum(b**j for j in range(1, n+1))+b**n)
    clusters = one+(sites-1)*(1-theta)
    result = dict(b=b, theta=str(theta), n=n, turnover=str(t), sites=str(sites),
                  old_and_detached=fmt(z), both_have_copy=fmt(hit**2),
                  expected_copies=fmt(b**n*theta**d*z),
                  fraction_of_events=fmt(hit**2/clusters),
                  select_upper=fmt(t*a*beta**n),
                  best_turnover=fmt(peak),
                  uniform_upper=fmt(peak*a*(1-(1-a)*peak)**n),
                  marked_select_upper=fmt(beta**d))
    scale = lam**d
    var = (1-one/b)*sum(lam**(-k) for k in range(d))
    examples = {}
    for name, rho2 in [("exact", one), ("scaled", min(one, 16/scale)),
                       ("weaker", min(one, 1/scale**2))]:
        second = (1+(u/(4*rho2*z*z)-1)/b)/scale+var
        lower = (1+1/second)/2
        terminal = 4*rho2*z*z*u/(u*u-rho2*(2*z-u)**2)
        upper = (1+min(one, (b*scale*terminal).sqrt()))/2
        assert D("0.5") <= lower <= upper <= 1
        examples[name] = dict(bias=fmt(rho2.sqrt()), squared_bias_sum=fmt(rho2*b**n),
                              success_lower=fmt(lower), both_lower=fmt(lower**2),
                              advantage_upper=fmt(min(one, (b*scale*terminal).sqrt())/2))
    result["memory"] = examples
    return result


def series(prec):
    with localcontext() as ctx:
        ctx.prec = prec
        return ([row(16, D(".75"), n, D(1)) for n in (1, 2, 4, 8, 16, 32, 64, 128, 256)]
                + [row(2, D(".6"), n, D(1)) for n in (8, 32, 128)]
                + [row(16, D(".75"), 128, D(".05"))])


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    models = [finite([(0, 1), (1, 2), (2, 0)][:m], live)
              for m in (2, 3) for live in (True, False)]
    channels = [two_edges(p, t, r) for p, t, r in product(
        (Q(1, 2), Q(3, 4)), (Q(1, 2), Q(1)), (Q(0), Q(1, 3), Q(1)))]
    values = series(64)
    assert values == series(96)
    print(json.dumps(dict(dynamics=models, channels=channels, trees=values), indent=2))
