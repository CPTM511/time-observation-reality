"""Exact finite tests of orientation, shared histories and cyclic rivals in note 28."""
from collections import Counter, deque
from itertools import product
from math import comb
from fractions import Fraction as Q
import json


def source_moments(n):
    """Weighted matrix-tree minors counting sets of nominated sources."""
    return [n**(n-2)*2**(n-1)] + [
        comb(n,j)*(n-j)**(j-1)*(2*n-j)**(n-j-1) for j in range(1,n)]


def coefficients(moments):
    return [sum((-1)**(j-k)*comb(j,k)*moments[j] for j in range(k,len(moments)))
            for k in range(len(moments))]


def partition(n, bits, moments):
    # Homogeneous Horner evaluation of 2^(b(n-1)) G(2^-b).
    m = 2**bits
    z = moments[-1]
    for i,c in enumerate(reversed(moments[:-1]),1):
        z = z*(1-m) + (c << (bits*i))
    return Q(n**(n-1) * m**(n-2), z)


def scaled(p):
    """Integer floor in parts per trillion. Zero can mean positive and tiny."""
    return p.numerator*10**12//p.denominator


def weighting(n):
    a = source_moments(n)
    threshold = 3*(n.bit_length()-1)//2
    two = sum((-1)**(i-2)*comb(i,2)*a[i] for i in range(2,n))
    return dict(n=n, two_to_one=str(Q(two, n**(n-1))) if n<=64 else None,
                ratio_floor=two//n**(n-1),
                tests=[[b, scaled(partition(n,b,a))] for b in
                       sorted({0, 4, 8, threshold-4, threshold, threshold+4})])


def overlap(n, length):
    """Pairs of distinct readers. The root is independently uniform."""
    assert 1 <= length < n
    # D is a common denominator for all t_m needed here.
    D = n**(2*length)
    weights = [D, D]
    for i in range(2,2*length+1):
        weights.append(weights[-1]*max(0,n-i)//n)
    ps, pm = [0], [0]
    for i,w in enumerate(weights):
        ps.append(ps[-1]+w)
        pm.append(pm[-1]+i*w)

    def total(l,r):
        return ps[r+1]-ps[l] if r>=l else 0

    def first(l,r):
        return pm[r+1]-pm[l] if r>=l else 0

    def common(h):
        # Triangular multiplicities for two positive distances and a line for
        # the two cases where a reader is the attachment point itself.
        stop = 2*length-h+1
        return (first(h+1,length+1) - h*total(h+1,length+1)
                + (stop+1)*total(length+2,stop) - first(length+2,stop)
                + 2*total(h+1,length))

    denom = n*D
    # Open histories with at least one short list. Group by smaller arm a.
    short = 0
    for a in range(length):
        start = max(1,2*a)
        short += 2*total(start,start+length-a-1)
        if a:
            short -= weights[2*a]-weights[length+a]
    # Both histories have full length and a common strictly earlier entry.
    hidden = (2*first(length+1,2*length) - (2*length+1)*total(length+1,2*length)
              + 2*total(length+1,2*length-1))
    hits = [common(h) for h in range(1,length+1)]
    assert short-hits[0] == 2*D-total(length+1,2*length)
    assert 0 <= hidden <= min(hits[0],denom-short)
    assert denom>=hits[0] and all(x>=y>=0 for x,y in zip(hits,hits[1:]))
    return dict(any=Q(hits[0],denom), mean=Q(sum(hits),denom),
                prior=Q(sum(hits),n*denom), short=Q(short,denom),
                shared_full=Q(hidden,denom), block16=Q(hits[15],denom) if length>=16 else Q(0),
                expected_slots=Q((n-1)*total(1,length),denom))


def geometry(n, length):
    return dict(n=n, length=length,
                **{k:scaled(v) for k,v in overlap(n,length).items()})


def trees(n):
    for code in product(range(n), repeat=n-2):
        degree = [1+code.count(i) for i in range(n)]
        edges = []
        for v in code:
            u = degree.index(1)
            degree[u] = 0
            degree[v] -= 1
            edges.append((u,v))
        yield edges + [tuple(i for i,x in enumerate(degree) if x)]


def ancestors(edges, root):
    n = len(edges)+1
    links = [[] for _ in range(n)]
    for a,b in edges:
        links[a].append(b)
        links[b].append(a)
    paths = [None]*n
    paths[root] = ()
    queue = deque([root])
    while queue:
        v = queue.popleft()
        for u in links[v]:
            if paths[u] is None:
                paths[u] = (v,)+paths[v]
                queue.append(u)
    return paths


def enumerate_trees(n):
    sources, reach, totals = Counter(), Counter(), Counter()
    for edges in trees(n):
        for signs in product(range(2),repeat=n-1):
            starts = set(range(n))
            arcs = [[] for _ in range(n)]
            for (x,y),k in zip(edges, signs):
                a,b = (y,x) if k else (x,y)
                starts.discard(b)
                arcs[a].append(b)
            sources[len(starts)] += 1
            # Two fixed distinct vertices instead of all pairs by exchangeability.
            for s in starts:
                seen = {s}
                queue = [s]
                for v in queue:
                    queue.extend(arcs[v])
                    seen.update(arcs[v])
                if 0 in seen and 1 in seen:
                    reach[len(starts)] += 1
                    break
        for root in range(n):
            paths = ancestors(edges,root)
            for m in range(1,n):
                x, y = paths[0][:m], paths[1][:m]
                shared = len(set(x) & set(y))
                full = len(x) == len(y) == m
                totals[m,"any"] += bool(shared)
                totals[m,"short"] += not full
                totals[m,"shared_full"] += bool(shared) and full
                totals[m,"mean"] += shared
                totals[m,"expected_slots"] += len(x)
    count = n**(n-1)
    for m in range(1,n):
        for k,v in overlap(n,m).items():
            if k in ("any","mean","short","shared_full","expected_slots"):
                assert totals[m,k] == count*v
    a = [sources[i] for i in range(n)]
    assert a == coefficients(source_moments(n))
    return dict(n=n, orientations=sum(a), sources=a, common_ancestor=[reach[i] for i in range(n)],
                rooted_cases=count, lengths=n-1)


def transfer():
    # Two leaves at unequal depths. The histories use strictly earlier vertices.
    parent = [None,0,1,2,1,4,5]
    length = 3
    slots = []
    for v in range(len(parent)):
        a = v
        for depth in range(1,length+1):
            a = parent[a]
            if a is None:
                break
            slots.append((v,depth))
    slots.sort(key=lambda x:x[1])
    addresses = {(v,0):v for v in range(len(parent))}
    gates = []
    for v,h in slots:
        addresses[v,h] = len(addresses)
        gates.append((addresses[parent[v],h-1],addresses[v,h]))

    def run(s, reverse=False):
        for x,y in reversed(gates) if reverse else gates:
            s ^= ((s >> x) & 1) << y
        return s

    def read(s):
        return tuple((s >> addresses[v,h]) & 1 for v,h in ((3,2),(6,3)))

    possible = 2**len(parent)
    toggles = 0
    for x in range(possible):
        saved = run(x)
        assert run(saved,True) == x
        event = (x >> 1) & 1
        assert read(saved) == (event,event)
        assert read(run(x ^ 2)) == (1-event,1-event)
        # A static copy leaves the same visible words while the source changes.
        assert read(saved ^ 2) == (event,event)
        toggles += 1
    # Enumerate every initial target pattern, with two source settings.
    both = switches = trace = 0
    columns = [set(), set()]
    for u in range(1 << len(slots)):
        value = u << len(parent)
        a,b = run(value), run(value ^ 2)
        assert run(a,True) == value and run(b,True) == value ^ 2
        both += read(a) == (0,0) and read(b) == (1,1)
        switches += all(i!=j for i,j in zip(read(a),read(b)))
        for c,r in enumerate((a,b)):
            columns[c].add(r >> len(parent))
        trace += int((a >> len(parent)) == (b >> len(parent)))
    assert len(columns[0]) == len(columns[1]) == len(columns[0] & columns[1]) == 1 << len(slots)
    return dict(targets=len(slots), prepared=possible, prepared_switches=toggles,
                unprepared=1 << len(slots), unprepared_switches=switches, unprepared_correct=both,
                mixed_trace=trace, common_images=len(columns[0] & columns[1]))


def align():
    # The entries 0,1,2 form the true shared tail. The input identifiers are hidden.
    x, y = [3,2,1,0], [5,4,2,1,0]
    results = []
    for h in (1,2,3):
        false, accepted, correct = 0, 0, 0
        for bits in product((0,1),repeat=6):
            a = [bits[i] for i in x]
            b = [bits[i] for i in y]
            matches = [(i,j) for i in range(h-1,len(x)) for j in range(h-1,len(y))
                       if a[i-h+1:i+1] == b[j-h+1:j+1]]
            false += any(x[i]!=y[j] for i,j in matches)
            offsets = {j-i for i,j in matches}
            if len(offsets) == 1:
                accepted += 1
                correct += offsets == {1}
        results.append(dict(block=h, trials=64, false_endpoint=false,
                            accepted=accepted, correct=correct))
    return results


def cyclic_check(n, length):
    # Exact distributions of the two anonymous words in the open and closed laws.
    open_log, closed_log = Counter(), Counter()
    short = 0
    for edges in trees(n):
        for r in range(n):
            paths = ancestors(edges,r)
            p = [a[0] if a else None for a in paths]
            for label in product((0,1),repeat=n):
                pair = tuple(tuple(label[i] for i in path[:length]) for path in paths[:2])
                open_log[pair] += n
                short += n * int(any(len(a)<length for a in pair))
                for x in range(n):
                    p[r] = x
                    words = []
                    for start in (0,1):
                        v = start
                        word = []
                        for _ in range(length):
                            v = p[v]
                            word.append(label[v])
                        words.append(tuple(word))
                    closed_log[tuple(words)] += 1
    total = open_log.total()
    assert total == closed_log.total()
    difference = (open_log-closed_log).total()
    assert difference == short == overlap(n,length)["short"]*total
    return dict(n=n, length=length, weight=total, short=short, positive_excess=difference)


def dephasing(n):
    # The distinguished event has no outgoing copy if it is a non-root leaf.
    return dict(n=n, lost=scaled(1-Q(n-1,n)**(n-1)))


def noisy(n, length, denominator):
    # Cut off at the last depth with single-coordinate accuracy at least 3/4.
    p = Q(1,denominator)
    signal = 1-2*p
    accessible = 0
    for h in range(1,length+1):
        if signal**h < Q(1,2):
            break
        accessible = h
    return dict(n=n, length=length, denominator=denominator, cutoff=accessible,
                last_accuracy=scaled((1+signal**length)/2),
                available=scaled(overlap(n,accessible)["any"]) if accessible else 0)


def output():
    return {
        "units":"weighting tests and geometry metrics floored at 10^-12",
        "trees":[enumerate_trees(n) for n in range(2,7)],
        "weighting":[weighting(4**k) for k in range(2,6)],
        "geometry":[geometry(n,m) for n,m in ((100,10),(10000,10),(10000,50),
            (10000,100),(10000,200),(1000000,100),(1000000,500),(1000000,1000))],
        "noisy":[noisy(10**6,1000,d) for d in (2,10,100,1000,3000)],
        "cycle":[cyclic_check(4,length) for length in (1,2,3)],
        "dephasing":[dephasing(n) for n in (4,64,1024,10000)],
        "transfer":transfer(), "alignment":align()
    }


if __name__ == "__main__":
    print(json.dumps(output(),indent=2))
