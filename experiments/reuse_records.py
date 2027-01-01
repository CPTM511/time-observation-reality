"""Research note 49. Reversible rewriting, crossing sequences and repair.

Counts and fault probabilities use integers or fractions. The spin test
uses real state vectors (XZ and Y differ by a global phase per branch).
"""
from collections import defaultdict
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import product
from math import comb
import json


def dec(x):
    return x if isinstance(x,D) else D(x.numerator)/D(x.denominator)


def show(x):
    return format(dec(x),".17g")


def h(x):
    x = dec(x)
    if x in (0,1):
        return D(0)
    return -(x*x.ln()+(1-x)*(1-x).ln())/D(2).ln()


def pulse(tape,k,rows,lamps,sign):
    """Four links. Three displays. Phase zero has the carrier at home."""
    states = []
    def visit(j):
        nonlocal rows,lamps
        rows = tuple(x^k if i==j else x for i,x in enumerate(rows,1))
        lamps ^= 1<<(j-1)
    def save(pos):
        states.append((pos,k,tape,rows,lamps))
    save(0)
    for j in range(1,5):
        if j<4:
            visit(j)
        save(j)
    old = tape[0]
    tape = tape[sign:]+tape[:sign]
    k ^= old^tape[0]
    save(4)
    for j in range(4,0,-1):
        if j<4:
            visit(j)
        save(j-1)
    return states


def route():
    checks = ready = 0
    for tape in product(range(2),repeat=3):
        for k,rows,lamps,sign in product(range(2),product(range(2),repeat=3),
                                         range(8),[-1,1]):
            seq = pulse(tape,k,rows,lamps,sign)
            _,k1,w1,r1,f1 = seq[-1]
            assert seq == pulse(w1,k1,r1,f1,-sign)[::-1]
            assert f1==lamps and k^k1==tape[0]^w1[0]
            assert all(x^tape[0]==y^w1[0] for x,y in zip(rows,r1))
            for j in range(1,4):
                assert sum(not (f & (1<<(j-1))) for _,_,_,_,f in seq[:-1]) in (2*j-1,10-2*j)
            checks += 1
            if not lamps and all(x==tape[0] for x in rows):
                ready += 1
                for _,_,word,r,f in seq:
                    assert all((f>>i)&1 or z==word[0] for i,z in enumerate(r))
                new = list(tape)
                new[sign] ^= 1
                perturbed = pulse(tuple(new),k,rows,lamps,sign)
                assert all(a!=b for a,b in zip(perturbed[-1][3],r1))
    # Rotate a two-place reading through six successive cells. The right
    # slot is newest for positive rotation and the left for negative.
    pairs = 0
    for a in product(range(2),repeat=6):
        w = tuple(2*a[i]+a[(i+1)%6] for i in range(6))
        for k,sign in product(range(4),[-1,1]):
            start = k,w,(w[0],)*3,0
            state = start
            for _ in range(6):
                v,u,r,f = state
                seq = pulse(u,v,r,f,sign)
                assert all((fl>>i)&1 or b==word[0] for _,_,word,row,fl in seq
                           for i,b in enumerate(row))
                state = seq[-1][1:]
            assert state==start
            pairs += 1
    return dict(all_inputs=checks,ready_inputs=ready,rolling_pairs=pairs)


def timing(scale):
    length = 100*scale
    sites = [90*scale,92*scale,94*scale]
    reports = [0]*3
    joint = 0
    for t in range(2*length+1):
        flags = [t<i or t>2*length+1-i for i in sites]
        reports = [x+y for x,y in zip(reports,flags)]
        joint += all(flags)
    return dict(length=length,sites=sites,ticks=2*length+1,declared=reports,
                joint=joint,frequency=show(F(joint,2*length+1)),
                precision=show(F(joint,max(reports))))


def trajectories():
    # The crossing on the far side of each refresh carries k'.
    words,seen = defaultdict(set),[defaultdict(list) for _ in range(6)]
    for w in product(range(2),repeat=6):
        for k in (0,1):
            seq = [k]
            for x,y in zip(w,w[1:]):
                seq.append(seq[-1]^x^y)
            words[tuple(seq)].add(w)
            for j,v in enumerate(seq):
                seen[j][w].append(v)
    assert all(sorted(values)==[0,1] for cut in seen for values in cut.values())
    for z,choices in words.items():
        assert len(choices)==2
        assert all(all(a^b==x^y for a,b,x,y in zip(z,z[1:],w,w[1:])) for w in choices)
    chiral = []
    for size in range(1,7):
        def orbit(w):
            return {w[i:]+w[:i] for i in range(size)}
        rings = {min(orbit(w)) for w in product(range(2),repeat=size)}
        chiral.append(sum(w[::-1] not in orbit(w) for w in rings))
    example = (0,0,1,0,1,1)
    assert tuple(1-i for i in example)==example[::-1]
    def changes(s):
        return tuple(x^y for x,y in zip(s,s[1:]+s[:1]))
    assert orbit(example).isdisjoint(orbit(example[::-1]))
    assert orbit(changes(example))==orbit(changes(example[::-1]))
    return dict(crossing_classes=len(words),paths_per_class=2,
                oriented_rings=chiral,example="001011",changes="".join(map(str,changes(example))))


def recognition():
    # Uniform unrestricted two-bit wheel. All three lamps work. Include every
    # crossing and the readings of a coalition for an entire circuit.
    totals = [defaultdict(lambda:[0,0]) for _ in range(3)]
    runs = 0
    for w,key,row in product(product(range(4),repeat=3),range(4),
                             product(range(4),repeat=3)):
        states = [(key,row)]
        for x,y in zip(w,w[1:]+w[:1]):
            k,r = states[-1]
            states.append((k^x^y,tuple(v^x^y for v in r)))
        assert states[-1]==states[0]
        for h,d in enumerate(totals,1):
            # Intermediate readings follow from the home states and crossings.
            view = tuple((k,b[:h]) for k,b in states)
            d[view][0] += 1
            d[view][1] += all(v==w[0] for v in row)
        runs += 1
    result = []
    for h,d in enumerate(totals,1):
        posterior = {F(ok,count) for count,ok in d.values()}
        assert max(posterior)==F(1,4**(4-h))
        assert (min(posterior)==0)==(h>1)
        result.append(dict(readers=h,views=len(d),compatible=sum(ok>0 for _,ok in d.values()),
                           maximum=show(max(posterior))))
    return dict(runs=runs,coalitions=result)


def bias(n):
    # All paths and their complements, grouped by count of ones, p=1/4.
    miss,remaining = F(0),D(0)
    for j in range(n+1):
        a,b = F(3**(n-j),4**n),F(3**j,4**n)
        freq = F(comb(n,j),2)
        miss += freq*min(a,b)
        remaining += dec(freq*(a+b))*h(a/(a+b))
    return dict(readings=n,error=show(miss),uncertainty_bits=show(remaining),
                changes_bits=show(n*h(F(1,4))-remaining))


def repair(n):
    # Descending path mass. Each distinct pattern of j flips has
    # numerator 99**(m-j) relative to the denominator 100**m.
    m = 6*n
    den = 100**m
    target = 99*den//100
    count = total = 0
    for j in range(m+1):
        u = 99**(m-j)
        block = comb(m,j)
        if total+block*u >= target:
            needed = count+(target-total+u-1)//u
            bits = (needed-1).bit_length()
            break
        total += block*u
        count += block
    def best(bits):
        left,acc = 2**bits,0
        for j in range(m+1):
            a = min(left,comb(m,j))
            acc += a*99**(m-j)
            left -= a
            if not left:
                return acc
        return den
    lo,hi = best(bits-1),best(bits)
    assert lo<target<=hi
    best64=best(6)
    # A separate first write to six independent uniform cells precedes n
    # rounds. Every fault pattern now has 64 equiprobable first writes.
    first_count = 64*count+(64*(target-total)+u-1)//u
    first_bits = (first_count-1).bit_length()
    assert first_bits==bits+6
    return dict(rounds=n,including_formation_bits=first_bits,six_blank_bits=show(F(best64,den)),bits_for_99=bits,
                one_bit_less=show(F(lo,den)),attained=show(F(hi,den)),
                perfect_bits=m,mean_error_floor_bits=show(m*(h(F(1,100))-h(F(1,1000)))))


def causal():
    # Four initial auxiliary states, only state 0 occupied. Fill unused
    # transitions to make each round a permutation on all 16 states.
    words = sorted(product(range(4),repeat=3), key=lambda w:sum(v.bit_count() for v in w))
    best = words[:4]
    labels = {():0}
    domain = set(product(range(4),repeat=2))
    rules = []
    for j in range(3):
        nxt = {w:i for i,w in enumerate(sorted({x[:j+1] for x in best}))}
        rule = {(labels[w[:-1]],w[-1]):(a,0) for w,a in nxt.items()}
        missing = sorted(domain-set(rule))
        rule.update(zip(missing,sorted(domain-set(rule.values()))))
        assert set(rule)==set(rule.values())==domain
        rules.append(rule)
        labels = nxt
    seen = set()
    successes = []
    for start,w in product(range(4),words):
        a,y = start,0
        errors = []
        for f,t in zip(rules,w):
            a,y = f[a,y^t]
            errors.append(y)
        if not any(errors):
            successes.append((start,w))
        seen.add((a,tuple(errors)))
    assert len(seen)==256
    assert set(successes)=={(0,w) for w in best}
    # Mixed initial register, two faults correlated across dates. Compare
    # each two-round basis permutation pair with the spectral upper bound.
    from itertools import permutations
    spectrum = [3,1]
    weights = {(0,0):7,(0,1):1,(1,0):3,(1,1):5}
    rules = list(permutations(range(4)))
    optimum = 0
    for first,last in product(rules,repeat=2):
        score = 0
        for a,(x,y) in product(range(2),weights):
            b = first[2*a+x]
            if b%2==0 and last[b+y]%2==0:
                score += spectrum[a]*weights[x,y]
        optimum = max(optimum,score)
    assert optimum==sum(sorted((u*v for u in spectrum for v in weights.values()),reverse=True)[:2])
    return dict(bijective_inputs=len(seen),perfect_paths=len(successes),
                mixed_controller_pairs=len(rules)**2,mixed_optimum=show(F(optimum,64)))


def probe(e):
    # Computational basis of carrier first, then two amplitudes of the meter.
    # Probability to apply Z coherently is 2e. J=XZ flips the two test bases.
    half = D("0.5")
    a,b = (1-2*e).sqrt(),(2*e).sqrt()
    h0 = half.sqrt()
    states = [(D(1),D(0)),(D(0),D(1)),(h0,h0),(h0,-h0)]
    test = guess = D(0)
    for x,y in states:
        v = [x*a,x*b,y*a,-y*b]
        test += ((x*v[0]+y*v[2])**2+(x*v[1]+y*v[3])**2)/4
        for d in (0,1):
            f = list(v) if not d else [-v[2],-v[3],v[0],v[1]]
            f[3] *= -1
            s,t = (x,y) if not d else (-y,x)
            assert abs(sum((s*f[j]+t*f[j+2])**2 for j in (0,1))-1) < D("1e-56")
            sign = 1-2*d
            guess += ((f[0]+sign*f[1])**2 + (f[2]+sign*f[3])**2)/16
    assert abs(1-test-e) < D("1e-56")
    return dict(outward_error=show(e),best_change_score=show(guess),final_error="0")


def main():
    return dict(route=route(),timing=[timing(s) for s in (1,10,100)],
                trajectories=trajectories(),recognition=recognition(),
                biased=[bias(n) for n in (2,9,17,33,65)],
                repair=[repair(n) for n in (1,10,100,1000)],online=causal(),
                probe=[probe(D(str(e))) for e in ("0","0.001","0.01","0.05","0.125","0.25")])


if __name__=="__main__":
    with localcontext() as ctx:
        ctx.prec = 65
        print(json.dumps(main(),indent=2))
