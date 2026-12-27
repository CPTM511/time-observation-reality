"""Note 30. Exact finite tests of surface records and reversible transport."""
from collections import Counter, deque
from fractions import Fraction as Q
from itertools import permutations, product
from math import ceil, comb, prod
import json


def pairings(seq):
    if not seq:
        yield ()
        return
    for j in range(1, len(seq)):
        for rest in pairings(seq[1:j]+seq[j+1:]):
            yield ((seq[0],seq[j]),) + rest


def corners(pairs):
    """The cycles of successor after crossing a glued edge are the vertices."""
    nxt = [0]*(2*len(pairs))
    for i,j in pairs:
        nxt[i],nxt[j] = (j+1)%len(nxt),(i+1)%len(nxt)
    roots = [-1]*len(nxt)
    for i in range(len(nxt)):
        j = i
        while roots[j] == -1:
            roots[j] = i
            j = nxt[j]
    return roots


def triangles(i,j):
    """All triangulations of the interval i through j, closed by a chord."""
    if j == i+1:
        yield ()
    for k in range(i+1,j):
        for left in triangles(i,k):
            for right in triangles(k,j):
                yield (((i,k),(k,j),(i,j)),) + left + right


def polygon_edges(pairs, faces):
    n = len(pairs)
    names = {}
    for edge,pair in enumerate(pairs):
        for i in pair:
            names[tuple(sorted((i,(i+1)%(2*n))))] = edge
    k = n
    for f in faces:
        for side in f:
            if side not in names:
                names[side] = k
                k += 1
    assert k == 3*n-3
    return [tuple(names[s] for s in f) for f in faces]


def duplicates(pairs, faces):
    """Select edge-disjoint triangles, then use loops and parallel pairs."""
    n = len(pairs)
    verts = corners(pairs)
    v = len(set(verts))
    used, singles, pending = set(), [], {}
    selected = 0
    assigned = {}
    for f in faces:
        if len(set(f)) == 3:
            for e in f:
                if e < n:
                    assigned.setdefault(e,f)
    assert len(assigned) >= n-v
    for e,tri in assigned.items():
        if not used.isdisjoint(tri):
            continue
        selected += 1
        used.update(tri)
        i = pairs[e][0]
        key = tuple(sorted((verts[i],verts[(i+1)%(2*n)])))
        if key[0] == key[1]:
            singles.append((e,))
        elif key in pending:
            singles.append((pending.pop(key),e))
        else:
            pending[key] = e
    assert 12*selected >= len(assigned)
    assert 2*len(singles) >= selected-comb(v,2)
    if n <= 4:
        for word in range(1<<n):
            value = [(word>>j)&1 for j in range(n)] + [None]*(2*n-3)
            for f in reversed(faces):
                a,b,c = f
                assert value[a] is not None and value[b] is not None
                if value[c] is None:
                    value[c] = value[a]^value[b]
                assert value[a]^value[b]^value[c] == 0
            for cycle in singles:
                original = sum(value[e] for e in cycle)%2
                copy = sum(value[t] for e in cycle for t in assigned[e] if t!=e)%2
                assert original == copy
    return len(singles)


def colorings(pairs):
    """Ordered boundary product in the group of permutations of three objects."""
    group = list(permutations(range(3)))
    mul = [[group.index(tuple(a[i] for i in b)) for b in group] for a in group]
    inv = [row.index(0) for row in mul]
    edges = [0]*(2*len(pairs))
    hits = 0
    for word in product(range(6),repeat=len(pairs)):
        for (i,j),x in zip(pairs,word):
            edges[i],edges[j] = x,inv[x]
        current = 0
        for val in edges:
            current = mul[current][val]
        hits += current == 0
    return hits


def surfaces(n):
    counts = Counter()
    for pairs in pairings(tuple(range(2*n))):
        v = len(set(corners(pairs)))
        counts[v] += 1
    assert sum(counts.values()) == prod(range(1,2*n,2))
    assert sum(c*2**v for v,c in counts.items()) == 2*(n+1)*sum(counts.values())
    return dict(n=n, vertices={str(v):c for v,c in sorted(counts.items())})


def geometry(n):
    tested = 0
    disjoint = Counter()
    flat = {}
    for pairs in pairings(tuple(range(2*n))):
        v = len(set(corners(pairs)))
        g = (n+1-v)//2
        hits = colorings(pairs)
        assert hits == 6**(n-1)*(2+Q(2)**(2-2*g))
        flat[str(g)] = hits
        for i,tri in enumerate(triangles(0,2*n-1)):
            f = polygon_edges(pairs,tri)
            disjoint[duplicates(pairs,f)] += 1
            tested += 1
            if n < 4 or i == 0:
                masks = []
                for a,b,c in f:
                    masks.append((1<<a)^(1<<b)^(1<<c))
                syndromes = Counter(sum(((m&y).bit_count()%2)<<k for k,m in enumerate(masks))
                                    for y in range(1<<(3*n-3)))
                assert len(syndromes) == 2**(2*n-3)
                assert all(count==2**n and z.bit_count()%2==0 for z,count in syndromes.items())
    return dict(n=n, cases=tested, s3=flat, greedy={str(k):v for k,v in sorted(disjoint.items())})


def large(n,cap):
    selected = ceil(Q(n-cap,12))
    return dict(n=n, cap=cap, failure_bound=str(Q(2*(n+1),2**(cap+1))),
                pairs=max(0,ceil(Q(selected-comb(cap,2),2))))


def contact(u,v,a,b):
    if u != v:
        return u,v,a,b
    if a == b:
        return a,b,u,v
    return u,v,b,a


def do(bits, move):
    u,v,a,b = move
    bits[u],bits[v],bits[a],bits[b] = contact(bits[u],bits[v],bits[a],bits[b])


def load_bits(x,n):
    return [(x>>i)&1 for i in range(n)]


def table(move):
    entries = []
    for x in range(32):
        state = load_bits(x,5)
        do(state,move)
        y = sum(bit<<i for i,bit in enumerate(state))
        assert x.bit_count() == y.bit_count()
        entries.append(y)
        do(state,move)
        assert state == load_bits(x,5)
    return bytes(entries+list(range(32,256)))


PATH = [(0,1,2,3),(1,2,3,4),(2,3,0,1),(3,4,1,2)]
WIRE = (0,3,2,1,0,3)


def schedules():
    tabs = [table(m) for m in PATH]
    identity = bytes(range(32))
    outputs = [bytes((x>>i)&1 for x in identity) for i in range(5)]
    target = outputs[1]
    words, queue = {identity:()}, deque([identity])
    while queue:
        perm = queue.popleft()
        for j,t in enumerate(tabs):
            child = perm.translate(t)
            if child not in words:
                words[child] = words[perm]+(j,)
                queue.append(child)
    best = {}
    coherence = Counter()
    durations = Counter()
    clean = []
    rewires = 0
    for perm,w in words.items():
        if all(perm[x] == sum(perm[1<<i] for i in range(5) if x&(1<<i)) for x in identity):
            rewires += 1
        for j in range(5):
            col = bytes((x>>j)&1 for x in perm)
            if col in outputs and col != outputs[j]:
                key = str(outputs.index(col))+" to "+str(j)
                best.setdefault(key,len(w))
        if all(((x>>1)^(y>>3))&1 == 0 for x,y in enumerate(perm)):
            matches = sum(perm[x]^perm[x+2]==8 for x in range(32) if not x&2)
            coherence[matches] += 1
            durations.setdefault(matches,len(w))
            if matches == 16:
                clean.append(w)
    assert len(clean)==1 and len(clean[0])==13
    passing = []
    for w in product(range(4),repeat=6):
        perm = identity
        for j in w:
            perm = perm.translate(tabs[j])
        if bytes((x>>3)&1 for x in perm)==target:
            assert sum(perm[x]^perm[x+2]==8 for x in range(32) if not x&2) == 6
            passing.append(w)
    assert WIRE in passing
    assert best == {"1 to 3":6,"3 to 1":6} and rewires == 1
    pentagon = [(i,(i+1)%5,j,(j+1)%5) for i in range(5) for j in range(5)
                if (j-i)%5 in (2,3)]
    seq = [5,6,3,7,1,9,4,8,6,2]
    perm = identity
    for i in seq:
        perm = perm.translate(table(pentagon[i]))
    for x,y in enumerate(perm):
        a,b,c,d,e = load_bits(x,5)
        assert load_bits(y,5) == [b,c,a,d,e]
    depth = Counter(map(len,words.values()))
    return dict(reachable=len(words),layers=[depth[k] for k in range(len(depth))],
                transfers=best, coordinate_permutations=rewires, wire=WIRE,
                visibility_counts={str(k):coherence[k] for k in sorted(coherence)},
                shortest={str(k):durations[k] for k in sorted(coherence)},
                coherent=clean[0],six_pass=passing,six_total=4**6,ring=[pentagon[i] for i in seq])


def repeated(blocks,word):
    length = 2*blocks+3
    moves = [tuple(2*j+k for k in PATH[i]) for j in range(blocks) for i in word]
    for x in range(1<<length):
        old = load_bits(x,length)
        s = old.copy()
        for m in moves:
            do(s,m)
        assert s[2*blocks+1] == old[1] and sum(s) == sum(old)
        for m in reversed(moves):
            do(s,m)
        assert s == old
    return dict(distance=2*blocks, contacts=len(moves), inputs=1<<length)


def probability(seq,p):
    return p**sum(seq)*(1-p)**(len(seq)-sum(seq))


def one_step(p):
    alpha = p*p+(1-p)**2
    emit = [[Q(0)]*4 for _ in range(2)]
    forward = [[Q(0)]*2 for _ in range(2)]
    for x in product(range(2),repeat=4):
        y = contact(*x)
        assert contact(*y)==x and sum(y)==sum(x)
        if x[0]==x[1]:
            emit[x[0]][2*y[2]+y[3]] += probability(x[2:],p)
        forward[x[2]][y[3]] += probability(x[:2]+x[3:],p)
    d = p*(1-p)
    assert emit == [[alpha,d,d,0],[0,d,d,alpha]]
    assert forward[1][1]-forward[0][1] == 1-3*d
    return emit,forward


def reading(p,length):
    emit,forward = one_step(p)
    probs = [Q(0),Q(1)]
    for _ in range(length):
        probs = [sum(a*b for a,b in zip(row,probs)) for row in forward]
    def correct(h,bit):
        return probs[bit] if h else 1-probs[bit]
    score, joint = [], []
    for h in (0,1):
        score.append(sum(w*correct(h,i//2) for i,w in enumerate(emit[h])))
        joint.append(sum(w*correct(h,i//2)*correct(h,i%2) for i,w in enumerate(emit[h])))
    d = p*(1-p)
    order = sum(score)/2
    assert order == (1+(1-2*d)*(1-3*d)**length)/2
    scale = 10**12
    return dict(p=str(p),hops=length,order_trials=str(2*d*d),order=int(order*scale),
                both_words=int(prod(joint)*scale),given_0=int(score[0]*scale),given_1=int(score[1]*scale))


def finite(p,f):
    # Two selected source pairs and their targets, conditioned on even total parity.
    t = 1-2*p
    selected = both = total = Q(0)
    for x in product(range(2),repeat=8):
        prob = probability(x,p)*(1+(-1)**sum(x)*t**(f-8))/(1+t**f)
        total += prob
        if x[0]==x[1] and x[4]==x[5] and x[0]!=x[4]:
            selected += prob
            if contact(*x[:4])[2:] == x[:2] and contact(*x[4:])[2:] == x[4:6]:
                both += prob
    assert total == 1
    assert selected == 2*(p*(1-p))**2*(1+t**(f-4))/(1+t**f)
    assert both == selected*(1-2*p*(1-p))**2*(1+t**(f-8))/(1+t**(f-4))
    return dict(faces=f,p=str(p),eligible=str(selected),both_given_eligible=str(both/selected))


def torus(m):
    """Actual triangular faces on a periodic grid, with two disjoint receiving rows."""
    from functools import lru_cache
    width, height = 4*m+4, 8

    @lru_cache(None)
    def vertices(cell):
        i,j,upper = cell
        return tuple(((i+u)%width,(j+v)%height) for u,v in
                     ((0,0),(1,1),(0,1) if upper else (1,0)))

    @lru_cache(None)
    def links(cell):
        a,b,c = vertices(cell)
        return frozenset(tuple(sorted(e)) for e in ((a,b),(b,c),(c,a)))

    cells = list(product(range(width),range(height),range(2)))
    initial = {e:(3*e[0][0]+7*e[0][1]+e[1][0]+2*e[1][1])%5 < 2
               for f in cells for e in links(f)}
    assert len(initial) == 3*width*height

    def charge(f):
        return sum(signs[e] for e in links(f)) % 2

    @lru_cache(None)
    def shared(a,b):
        edge, = links(a) & links(b)
        return edge

    def apply(fs):
        before = tuple(map(charge,fs))
        after = contact(*before)
        for i in (0,2):
            if after[i]!=before[i]:
                signs[shared(fs[i],fs[i+1])] ^= 1
        assert tuple(map(charge,fs)) == after

    writes, transfers, ends = [], [], [[],[]]
    for j in (1,5):
        writes.append(((0,j+1,1),(0,j+1,0),(0,j,1),(0,j,0)))
        for side in (0,1):
            path = [(0,j+1-side*2,side),(0,j,1-side)]
            for i in range(1,m+1):
                k = i if side else -i
                path.extend(((k,j,side),(k,j,1-side)))
            path.append((m+1 if side else -m-1,j,side))
            ends[side].append(path[-2])
            for k in range(m):
                for g in WIRE:
                    transfers.append(tuple(path[2*k+h] for h in PATH[g]))
    for fs in writes+transfers:
        shared(*fs[:2])
        shared(*fs[2:])
        assert any(links(a)&links(b) for a in fs[:2] for b in fs[2:])
    supports = [set(vertices(f)) for arm in ends for f in arm]
    assert len(set.union(*supports)) == 12
    accurate = cases = 0
    for bit in (0,1):
        for targets in product(range(2),repeat=4):
            signs = initial.copy()
            for k,fs in enumerate(writes):
                word = (bit^k,bit^k,*targets[2*k:2*k+2])
                others = set.union(*(set(links(f)) for f in fs))
                for j,f in enumerate(fs):
                    if charge(f) != word[j]:
                        outside = others - set.union(*(set(links(t)) for t in fs if t != f))
                        signs[min(outside)] ^= 1
                assert tuple(map(charge,fs)) == word
            saved = signs.copy()
            for fs in writes:
                apply(fs)
            expected = [[charge(fs[i+2]) for fs in writes] for i in (0,1)]
            for fs in transfers:
                apply(fs)
            observed = [list(map(charge,arm)) for arm in ends]
            assert observed == expected
            accurate += int(observed == [[bit,1-bit]]*2)
            cases += 1
            for fs in reversed(writes+transfers):
                apply(fs)
            assert signs == saved
    assert accurate == 8 and cases == 32
    return dict(width=width,height=height,hops=2*m,links=len(initial),contacts=len(transfers)+2,
                cases=cases, both=accurate, terminal_vertices=12)


def run():
    words = schedules()
    return {
        "units":"Exact counts or fractions. Integer scores in readings are floored in units of 10^-12.",
        "surfaces":[surfaces(n) for n in range(2,8)],
        "geometry":[geometry(n) for n in range(2,5)],
        "tail":large(10**6,60),
        "torus":[torus(m) for m in (1,5,50)],
        "schedule":words,
        "route":[repeated(b,w) for w in (WIRE,words["coherent"]) for b in (1,2,3,4,5)],
        "readings":[reading(p,l) for p in (Q(1,2),Q(1,10),Q(1,100),Q(1,1000))
                    for l in (0,2,10,100,1000)],
        "finite":[finite(Q(1,10),n) for n in (8,12,24,64)]
    }


if __name__=="__main__":
    print(json.dumps(run(),indent=2))
