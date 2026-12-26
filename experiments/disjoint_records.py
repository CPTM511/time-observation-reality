"""Equilibrium reaction, transfer and independent readout on a periodic line."""
from collections import Counter
from itertools import product
from math import comb
import json
import numpy as np

# Edge value = 16 * spectator + 8 * phase + 2 * mode + bit. Modes 0, L, R0, R1.
# A pair packs the two low triples into six bits. Phases never change.
H, LO = 32, 20
N, TRIALS = 208, 32768
assert N//2 > 3*H+1


def bare(a, b):
    return 8*a+b


def body(s, b, x):
    return (2+b)*8 + (4+2*s+(b ^ x))


O = {bare(i,j):(i,j) for i,j in product(range(2), repeat=2)}
D = {body(s,b,x):(s,b,x) for s,b,x in product(range(2), repeat=3)}


def table(mode="base"):
    f = np.arange(4096).reshape(64,64)
    t = np.zeros_like(f, dtype=np.int8)
    def connect(i,j,k,l,code):
        assert t[i,j] == t[k,l] == 0
        f[i,j], f[k,l] = 64*k+l, 64*i+j
        t[i,j], t[k,l] = code, -code if code == 1 else code
    for i in O:
        for j in O:
            a,b = O[i]
            c,d = O[j]
            if mode == "other":
                a,b,c,d = b,a,d,c
            x = a ^ c
            connect(i,j,body(a,b,x),body(c,d,x),1)
    for i, (s,b,x) in D.items():
        for j,(u,v) in O.items():
            z = u ^ v
            if mode == "retain":
                connect(i,j,bare(b,b ^ x),body(s,u,z),2)
            else:
                connect(i,j,bare(b,b ^ s),body(z,u,x),2)
    f = f.ravel()
    assert np.array_equal(f[f], np.arange(4096))
    assert all(f[(i%64)*64+i//64] == (k%64)*64+k//64 for i,k in enumerate(f))
    return f.astype(np.uint16), t.ravel()


BASE = table()
OTHER = table("other")
RETAIN = table("retain")
LABEL = np.array([D[i][2] if i in D else -1 for i in range(64)], np.int8)


def pairs(a):
    return ((a & 7) << 3) | (np.roll(a, -1, axis=-1) & 7)


def scatter(a, b, law=BASE):
    gate, reaction = law
    g = ((a ^ b) >> 3) & 1
    active = (g == 0) & (np.roll(g,-1,axis=-1) == 1)
    # Only entries whose two modes can react are inspected in the table.
    mask = active & ((a & 4) == 0) & ((b & 4) == 0)
    i, j = np.nonzero(mask)
    k = (j+1) % a.shape[1]
    u = (a[i,j].astype(np.uint16) & 7)*8 + (a[i,k] & 7)
    v = (b[i,j].astype(np.uint16) & 7)*8 + (b[i,k] & 7)
    ix = 64*u+v
    sel = reaction[ix] != 0
    i,j,k,ix = i[sel],j[sel],k[sel],ix[sel]
    val = gate[ix]
    for ar, m, shift in ((a,j,9),(a,k,6),(b,j,3),(b,k,0)):
        ar[i,m] = (ar[i,m] & 24) | ((val >> shift) & 7)
    # Optional extra passive bit on each edge, set to zero in base trials.
    # At a transfer mask both phases by the same XOR, leaving eligibility
    # unchanged. The two new phases are uniform conditional on new bits.
    for col in (j,k):
        mask = (((a[i,col]^b[i,col]) & 16) >> 1) * (reaction[ix]==2)
        a[i,col] ^= mask
        b[i,col] ^= mask
    return i,j,reaction[ix]


def evolve(a, b, steps, law=BASE, reverse=False):
    a, b = a.copy(), b.copy()
    reactions = np.zeros((steps,)+a.shape, np.int8)
    for t in range(steps):
        if reverse:
            a,b = np.roll(a,-1,axis=1),np.roll(b,1,axis=1)
        i,j,r = scatter(a,b,law)
        reactions[t,i,j] = r
        if not reverse:
            a,b = np.roll(a,1,axis=1),np.roll(b,-1,axis=1)
    return a,b,reactions


def verify_reversal():
    rng = np.random.default_rng(260001)
    n = 1024
    out = []
    for rule,limit in ((BASE,16),(OTHER,16),(RETAIN,16),(BASE,32)):
        a,b = rng.integers(limit,size=(2,8,n),dtype=np.uint8)
        u,v,t = evolve(a,b,64,rule)
        y,z,back = evolve(u,v,64,rule,True)
        assert np.array_equal(a,y) and np.array_equal(b,z)
        assert np.all(t[::-1] == np.where(back==2,2,-back))
        # Physical reversal = velocity exchange then streaming on this cut.
        ar,br = np.roll(v,1,axis=1),np.roll(u,-1,axis=1)
        y,z,rb = evolve(ar,br,64,rule)
        assert np.array_equal(y,np.roll(b,1,axis=1))
        assert np.array_equal(z,np.roll(a,-1,axis=1))
        assert np.array_equal(rb,back)
        out.append([int((t==i).sum()) for i in (1,-1,2)])
    return out


def follow(t, starts, left, at, starts_at=0):
    # Return a reaction time in [1,H-1] when the first reaction is a
    # transfer and it remains the only reaction. Report all first reactions.
    rows, col = starts
    width = t.shape[2]
    pos = col.copy()
    direction = np.full(len(rows), -1 if left else 1)
    first = np.zeros(len(rows), int)
    when = np.zeros(len(rows), int)
    later = np.zeros(len(rows), bool)
    for j in range(1,H):
        pos = (pos+direction) % width
        code = t[starts_at+j,rows,pos]
        hit = (first == 0) & (code != 0)
        assert not np.any(hit & (code==1))
        later |= (first==2) & (code!=0)
        when[hit], first[hit] = j,code[hit]
        direction[hit & (code==2)] *= -1
    pos = (pos+direction) % width
    window = (first == 2) & (when >= LO)
    ok = window & ~later
    label = at[rows,pos]
    assert np.all(label[ok] >= 0)
    return first, when, window, ok, pos, label


def score(t, starts, x, plus, minus, starts_at=0):
    # Initially positive-going material becomes negative-going on transfer.
    pr = follow(t,starts,False,minus,starts_at)
    pl = follow(t,starts,True,plus,starts_at)
    r,l = pr[3],pl[3]
    both = r & l
    uniform = (pr[2] & pl[2])
    late = (pr[1] == H-1) & (pl[1] == H-1) & both
    same = (pr[5] == pl[5]) & both
    correct = (pr[5] == x) & same
    first = lambda z: [int((z[0]==i).sum()) for i in (0, -1, 2)]
    metrics = np.array([len(x),x.sum(),uniform.sum(),late.sum(),(~r & ~l).sum(),
                        (r ^ l).sum(),both.sum(),same.sum(),correct.sum(),
                        (both & (x == 1)).sum(),*first(pr),*first(pl)],dtype=np.int64)
    return metrics, both,pr,pl


def report(a):
    return dict(zip(("births","positive","turn_window","last_step","neither",
                     "one","two","agree","both_correct","two_positive",
                     "right_clear","right_absorb","right_transfer",
                     "left_clear","left_absorb","left_transfer"),map(int,a)))


def spontaneous():
    rng = np.random.default_rng(260002)
    rings,width,duration = 16,4096,128
    a,b = rng.integers(16,size=(2,rings,width),dtype=np.uint8)
    t = np.zeros((duration+H, rings, width),np.int8)
    candidates = []
    labels = []
    for j in range(duration+H):
        if j >= H:
            labels.append((LABEL[pairs(a)],LABEL[pairs(b)]))
        heads = (a ^ b) & 1
        i,k,r = scatter(a,b)
        t[j,i,k] = r
        if j < duration:
            i,k = i[r==1],k[r==1]
            # The parity of the head bits before the birth must come from
            # the subscript of each right endpoint after a birth.
            e = (k+1) % width
            x = ((a[i,e]^b[i,e]) >> 1) & 1
            assert np.array_equal(x,heads[i,k])
            candidates.append(((i,k),heads[i,k]))
        a,b = np.roll(a,1,axis=1),np.roll(b,-1,axis=1)
    counts = np.zeros(16,np.int64)
    per_ring = np.zeros((rings,2),int)
    for j,(start,x) in enumerate(candidates):
        m,both,_,_ = score(t,start,x,*labels[j],j)
        counts += m
        np.add.at(per_ring[:,0],start[0],1)
        np.add.at(per_ring[:,1],start[0][both],1)
    return dict(possible=rings*width*duration, by_ring=per_ring.tolist(),
                **report(counts))


def source(rng, n):
    a,b = rng.integers(16,size=(2,n,N),dtype=np.uint8)
    k = N//2
    a[:,k:k+2] &= 9
    b[:,k:k+2] = (b[:,k:k+2] & 1) | ((a[:,k:k+2] & 8) ^ [0,8])
    return a,b


def sample(a,b,rule=BASE):
    k = N//2
    x = (a[:,k]^b[:,k]) & 1
    u,v,t = evolve(a,b,H,rule)
    assert np.all(t[0,:,k]==1)
    rows = np.arange(len(x))
    sc,ok,r,l = score(t,(rows,np.full(len(x),k)),x,LABEL[pairs(u)],LABEL[pairs(v)])
    return sc,ok,r,l,u,v


def experiments():
    # Simulate every branch from the same material fields. Counterfactuals
    # include paths whose altered information changes a subsequent reaction.
    rng = np.random.default_rng(260003)
    batch = 1024
    result = {k:np.zeros(16, np.int64) for k in ("base","flip","other","retain")}
    joint = np.zeros(6,np.int64)
    disabled = np.zeros(2,np.int64)
    counts = np.zeros((2,8,8),np.int64)
    k = N//2
    for _ in range(TRIALS//batch):
        a,b = source(rng,batch)
        m,ok,r,l,u,v = sample(a,b)
        result["base"] += m
        i = np.nonzero(ok)[0]
        def full_pair(ar,cols):
            return pairs(ar)[i,cols[i]]
        # Right-moving copies after handoff are the left branch.
        y,z = full_pair(u,l[4]), full_pair(v,r[4])
        assert np.all(l[4][i] <= k-8) and np.all(r[4][i] >= k+8)
        assert np.all(l[4][i] > k-H+1) and np.all(r[4][i]+1 < k+H)
        x = ((a[i,k]^b[i,k]) & 1)
        np.add.at(counts,(x, (y//8%2)*4+y%4, (z//8%2)*4+z%4),1)
        assert np.all(LABEL[y] == x) and np.all(LABEL[z] == x)
        changed = a.copy()
        changed[:,k] ^= 1
        m2,ok2,r2,l2,_,_ = sample(changed,b)
        result["flip"] += m2
        same_path = ok & ok2 & (r[1]==r2[1]) & (l[1]==l2[1])
        switched = same_path & (r[5]!=r2[5]) & (l[5]!=l2[5])
        joint += [ok.sum(), ok2.sum(), (ok & ok2).sum(), same_path.sum(),
                  switched.sum(), (~ok & ~ok2).sum()]
        for name, law in (("other",OTHER),("retain",RETAIN)):
            m3,ok3,r3,l3,_,_ = sample(a,b,law)
            result[name] += m3
        # At read time retain one pair only. Erase the other data from
        # the decoder. Damage one of the two retained payloads after separation.
        disabled += [(LABEL[y ^ 1] == x).sum(), (LABEL[z] == x).sum()]
    return dict(cases={k:report(v) for k,v in result.items()}, paired=joint.tolist(),
                damage=disabled.tolist(), observed_full_pairs=counts.tolist())


def extended():
    rng = np.random.default_rng(260004)
    m = np.zeros(16,np.int64)
    same_turn = 0
    for _ in range(TRIALS//1024):
        a,b = source(rng,1024)
        a |= rng.integers(2,size=a.shape,dtype=np.uint8) << 4
        b |= rng.integers(2,size=b.shape,dtype=np.uint8) << 4
        row,ok,r,l,_,_ = sample(a,b)
        m += row
        same_turn += int((r[2] & l[2] & (r[1]==l[1])).sum())
    return dict(same_turn=same_turn, **report(m))


def independence():
    # Conditional on both first transfers in the same round. Each pair's
    # two routing phases are a two-bit integer. Tag 01 has integer value 1.
    counts = [[Counter() for _ in range(2)] for _ in range(2)]
    total = 0
    def state(i):
        return (2*D[i][0]+D[i][1])
    for i,j,e,g in product(O,O,O,O):
        val = int(BASE[0][64*i+j])
        a,b = divmod(val,64)
        x = O[i][0]^O[j][0]
        oldr,r = divmod(int(BASE[0][64*a+e]),64)
        l,oldl = divmod(int(BASE[0][64*g+b]),64)
        assert D[r][2] == D[l][2] == x
        assert D[r][1] == O[e][0] and D[l][1] == O[g][0]
        assert O[oldr][0] == O[i][1] and O[oldl][0] == O[j][1]
        for p, sr, sl, nr, nl in product(range(4),repeat=5):
            qr,ql = p^1, p
            mr,ml = qr^sr^nr, ql^sl^nl
            # Both phases on each contact change by the same bit mask.
            assert (p^sr^nr)^mr == 1 and (p^1^sl^nl)^ml == 1
            assert (mr^sr^nr,ml^sl^nl) == (qr,ql)
            counts[0][x][(state(r),qr,nr,state(l),ql,nl)] += 1
            counts[1][x][(state(r),mr,nr,state(l),ml,nl)] += 1
            total += 1
    rows = []
    for mode in counts:
        for joint in mode:
            r,l = Counter(),Counter()
            for z,n in joint.items():
                r[z[:3]] += n
                l[z[3:]] += n
            assert len(set(r.values()))==len(set(l.values()))==len(set(joint.values()))==1
            num = sum(joint.values())
            assert num == total//2
            rows.append([len(r),len(l),len(joint),num])
    # The local reading can trigger disassembly of an independently
    # calibrated third body. Test all eight single-pair states against
    # both guesses. The unwanted partner is never used.
    tests = fired = 0
    for x,(s,b,value) in D.items():
        for guess in (0,1):
            probe = body(s^guess,0,guess)
            fires = BASE[1][64*x+probe] == -1
            assert fires == (guess==value)
            tests += 1
            fired += int(fires)
    return dict(configurations=total, marginals_joint_count=rows,probe=[tests,fired])


def provenance():
    # Saturation when r=1. Each independent coordinate generates k
    # identical reports. The common input exists on a pre-output event.
    examples = []
    for d,n,k in ((2,2,1),(2,8,1),(2,4,2),(3,3,2),(2,1,16)):
        outputs = Counter()
        correct = born = total = 0
        for raw in product(range(d),repeat=n):
            active = all(z == 0 for z in raw[1:])
            code = (raw[0],) + tuple((raw[0]+z)%d for z in raw[1:])
            outputs[code] += 1
            born += active
            total += 1
            correct += sum(k for y in code if active and y==raw[0])
        assert len(outputs)==d**n and born == d
        assert correct == born*n*k
        examples.append([d,n*k,k,total,born,correct])
    return examples


def direction():
    # At the instant before collision, a dimer's previous and next partners
    # are in disjoint slots. Condition on the local phases and pair.
    per_side = []
    for q,mark in product(D,range(4)):
        one = 0
        for other,p in product(range(64),range(4)):
            one += int((p^mark) == 1 and BASE[1][64*q+other] == -1)
        per_side.append(one)
    assert set(per_side) == {2}
    yes = per_side[0]
    no = 256-yes
    return dict(local_inputs=len(per_side), neither=no**2, birth_only=yes*no,
                absorption_only=no*yes,both=yes**2)


def limits():
    # Perfect accuracy for both choices under a fixed parity readout.
    # k counts positives sent to the original positive parity class.
    distribution = [comb(8,k)**2 for k in range(9)]
    assert sum(distribution) == comb(16,8)
    # Exact upper envelope on average accuracy for an event with
    # given probability among independent, unbiased local votes.
    envelope = []
    for n in (2,4,8,16,32,64):
        for divisor in (1,4,64):
            target = 2**n
            remaining = target
            score = 0
            for k in sorted(range(n+1), key=lambda k:-abs(n-2*k)):
                take = min(remaining,comb(n,k)*divisor)
                remaining -= take
                score += max(k,n-k)*take
            assert remaining == 0
            envelope.append([n,divisor,score,n*target])
    survive = 1-3/128
    earliest = (survive**(H-2)/64)**2
    turn = (sum(survive**j/64 for j in range(LO-1,H-1)))**2
    return dict(bijection_weights=distribution, envelope=envelope,
                window=[earliest,turn])


if __name__ == "__main__":
    print(json.dumps(dict(reversal=verify_reversal(), spontaneous=spontaneous(),
                          experiments=experiments(), independence=independence(),
                          extended=extended(), provenance=provenance(), direction=direction(),
                          limits=limits()),indent=2))
