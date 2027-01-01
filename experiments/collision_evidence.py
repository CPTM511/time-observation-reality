"""Note 46. Count encounter histories and test the three-position contact law.

The history sums and Fourier tests use integers or rational numbers.
No sampling, external data, floating point amplitudes or nonstandard packages.
"""
from collections import Counter, defaultdict
from decimal import Decimal, localcontext
from fractions import Fraction as F
from itertools import product
from math import comb
import json


def show(x):
    return f"{Decimal(x.numerator)/x.denominator:.19g}"


def hits(n, rate=F(15,21)):
    """Radial first hit before any forbidden proposal. Start at distance j."""
    h = [F(0)]*n+[F(1)]
    for j in range(n,0,-1):
        h[j-1] = (15*h[j]/rate - ((n-j)*h[j+1] if j<n else 0))/j
    return [v/h[0] for v in h]


def lifetime(counts, matching):
    # A sufficient quiet interval has no edge changes. Choose a rate for
    # the leading term without claiming to optimize the finite-time problem.
    out = []
    assert counts[2] == 2 and counts[1] == 0
    for t in (10,100,1000,10000):
        rate = F(4,t+5)
        h = hits(12,rate)
        p = (matching/27)*(1-rate)**(t+1)*sum(m*h[j]**2 for j,m in counts.items())
        scale = matching*8*rate**4*(1-rate)**(t+1)/(27*15**4)
        out.append(dict(steps=t, rate=str(rate), per_tick=show(p), leading_ratio=show(p/scale)))
    return out


def histories():
    h, avoid = hits(12), hits(8)
    # The four possible foreign edges at the selected site end in two pairs.
    # Eight spectator links have arbitrary occupancy and independent marks.
    weights, during_by_size = Counter(), Counter()
    for incident in product((-1,0,1),repeat=4):
        size = sum(bool(i) for i in incident)
        b,c = sum(incident[:2])%3, sum(incident[2:])%3
        kind = ("during" if b else "cancel") if b==c else "partial"
        for other in range(9):
            j = size+other
            if not j:
                continue
            count = F(comb(8,other),2**size)
            if size:
                weights[kind] += count*h[j]**2
                if kind == "during":
                    during_by_size[j] += count
            else:
                quiet, touched = avoid[j], h[j]-avoid[j]
                weights["never"] += count*quiet**2
                weights["early"] += count*quiet*touched
                weights["late"] += count*touched*quiet
                weights["gap"] += count*touched**2
    p_match = F(15,2**15)
    factor = p_match*F(6,21)
    total = sum(weights.values())
    assert total == sum(comb(12,j)*h[j]**2 for j in range(1,13))
    assert weights["early"] == weights["late"]
    assert all(t>0 for t in weights.values())
    # Four triangles at the turning site with one endpoint per pair.
    # Equal polarities with probability 1/4 and consistent offsets with 1/3.
    aligned = F(4,12)*h[3]**2
    assert 0 < aligned < weights["during"]
    def row(v):
        return dict(mass_given_matching=str(v*F(6,21)), per_tick=show(v*factor),
                    given_one_turn_return=show(v/total), neutral_per_tick=show(v*factor/27))
    posterior = weights["during"]/(weights["during"]+F(2,3)*weights["partial"])
    return dict(local_nonzero_precision=show(posterior), lifetime=lifetime(during_by_size,p_match),
                matching=str(p_match), first_hits=list(map(str,h)), restricted_hits=list(map(str,avoid)),
                one_turn=row(total), classes={k:row(v) for k,v in sorted(weights.items())},
                balanced_comparison=row(2*min(weights["during"],weights["early"])),
                aligned_triangle=row(aligned), one_more_intact_step=str(F(6,21)),
                survival_ten_quiet_steps=show(F(6,21)**10))


def add_root(rows, key, phase):
    rows[key][phase%3] += 1


def norm_sq(coeff):
    """Squared norm of a + b omega + c omega^2."""
    a,b,c = coeff
    return a*a+b*b+c*c-a*b-b*c-a*c


def dot(x,y):
    return sum(i*j for i,j in zip(x,y))


def phases():
    """Exact amplitudes for all assignments on three linked ends."""
    basis = list(product(range(3),repeat=3))
    edges = [(0,1),(1,2),(2,0)]
    counts = Counter()
    cases = 0
    for switches in product(range(-1,2),repeat=3):
        options = [range(3) if s else [0] for s in switches]
        for offsets in product(*options):
            def action(x):
                return sum(s*int((x[i]-x[j]-o)%3==0)
                           for (i,j),s,o in zip(edges,switches,offsets))%3
            def force(x):
                k = [0,0,0]
                for (i,j),s,o in zip(edges,switches,offsets):
                    t=s*(x[i]-x[j]-o)
                    k[i] += t
                    k[j] -= t
                return tuple(a%3 for a in k)
            # Charge intensities, without a rotation, vs a classical random position.
            hist = Counter(force(x) for x in basis)
            amplitudes = defaultdict(lambda: [0]*3)
            action_at = {x:action(x) for x in basis}
            for q in basis:
                for x in basis:
                    add_root(amplitudes,q,action_at[x]-dot(q,x))
                assert norm_sq(amplitudes[q]) == 27*hist[q]
            counts[len(hist)] += 1
            if len(set(switches))==1 and switches[0] and sum(offsets)%3==0:
                assert set(hist)=={(0,0,0),(1,1,1),(2,2,2)}
                counts["aligned"] += 1

            for site,a in product(range(3),(-1,1)):
                # Conjugate an actual coordinate permutation by the two contacts.
                # Check phase gradients and the output of the whole interferometer.
                base = force((0,0,0))
                src = tuple(a if i==site else 0 for i in range(3))
                pred = tuple((u-v)%3 for u,v in zip(base,force(src)))
                phase = []
                for x in basis:
                    old = tuple((u-v)%3 for u,v in zip(x,src))
                    phase.append((action_at[old]-action_at[x]-dot(pred,x))%3)
                assert len(set(phase)) == 1 and sum(pred)%3==0
                cases += 1
    return dict(contact_patterns=sum(counts[j] for j in (1,3,9)),
                support_counts={str(j):counts[j] for j in (1,3,9)},
                aligned=counts["aligned"], signed_turns=cases)


def comparison():
    # X,Y act on the two charged levels. Each is -1 on the neutral level.
    # The two charged amplitudes have equal phase.
    def term(ny):
        return F(-1+2*(1,0,-1,0)[ny],3)
    local = []
    for x,y,u,v,s,t in product((-1,1),repeat=6):
        local.append(x*u*s-x*v*t-y*u*t-y*v*s)
    assert set(local)=={-2,2} and term(0)-3*term(2)==F(10,3)
    bounds = []
    for p in (F(1,3),F(1,2),F(2,3),F(9,10),F(99,100),F(1)):
        t = Decimal(p.numerator)/p.denominator
        visibility = (1-t)/2+(2*t*(1-t)).sqrt()
        d = (1-t+((1-t)*(1+15*t)).sqrt())/4
        # Upper bounds for binary timing, not three equiprobable phase values.
        assert (1+visibility)/2 <= Decimal('.5')+3*d/4+Decimal("1e-60")
        bounds.append(dict(witness=str(p), ordinary=f"{(1+visibility)/2:.14f}",
                           best_with_side_information=f"{Decimal('.5')+3*d/4:.14f}"))
    return dict(local_max=max(local), mermin=str(term(0)-3*term(2)),
                visibility_threshold="3/5", timing_limits=bounds)


if __name__ == "__main__":
    with localcontext() as ctx:
        ctx.prec = 75
        print(json.dumps(dict(stationary=histories(), contacts=phases(), tests=comparison()),indent=2))
