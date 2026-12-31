"""Note 45. Stationary contact, spontaneous paths and repair of overwritten heads.

No random samples or downloads. Use integer recurrences for the gas, rational
resolvents for each path and outward rounding for the final finite mixtures.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial, lcm
import json

N, L = 257, 10**7
R, B, C = F(L-1, L), F(1, 10**6), F(1, 10**5)
A, D, H = F(1, 10**5), F(1, 10**16), 16
S = 10**24


def decimal(x, up=False):
    y = -((-x*S)//1) if up else (x*S)//1
    assert y >= 0
    return f"{y//S}.{y%S:024d}"


def responses(limit, r=R, b=B, c=C):
    """For n sites store (response to forced input, passive correlation, damage response, before damage)."""
    h = r/(1+r*r)

    def modes(rate):
        end, step = (1+rate)/r, (1+rate)/h
        den = lcm(end.denominator, step.denominator)
        v = [1, int(end*den)]
        for i in range(2, limit+1):
            v.append(int(step*den)*v[-1] - den**2*v[-2])
        return [F(x, den**i) for i, x in enumerate(v)]

    u, v = modes(b), modes(c)
    out = {1: (F(0), F(0), c/(1+c), r/(1+b))}
    # Interior reversible weights are r/h, with unit weight at each end.
    dot, tilted = F(1), r*r
    for n in range(2, limit+1):
        if n > 2:
            dot += (r/h)*u[n-2]*v[n-2]
            tilted = r*tilted + (r/h)*r*r*v[n-2]
        factor = c/((1+c)*v[n-1]-r*v[n-2])
        m, f, y = factor*dot/u[n], factor*tilted, factor*v[n-1]
        assert 0 <= m <= f <= 1-y
        out[n] = m, f, y, u[n-1]/u[n]
    return out


def counts(z, size=N):
    """Z[k][m] counts graphs on m labels with k specified free heads, scaled by L**m."""
    Z = [[0]*(size+1) for _ in range(4)]
    Z[0][0] = 1
    head_mass = {}
    line = [0]+[z**(n-1)*L**n for n in range(1, size+1)]
    ring = [0]+[z**n*(L**n+(L-1)**n) for n in range(1, size+1)]
    for m in range(1, size+1):
        for k in range(min(3, m)+1):
            fall = 1
            for n in range(1, m-max(1, k)+2):
                if k:
                    term = line[n]*Z[k-1][m-n]
                    if k == 3 and m == size-1:
                        head_mass[n] = fall*term
                else:
                    term = (n*line[n]+ring[n])*Z[0][m-n]
                Z[k][m] += fall*term
                fall *= m-max(1, k)-n+1
    return Z, head_mass


def gas(z, paths):
    Z, mass = counts(z)
    assert sum(mass.values()) == Z[3][N-1]
    eligible = F(L*Z[3][N-1], Z[0][N])
    admitted = eligible/(1+R)**3
    flux = A*admitted/(1+A*admitted/B)
    hazard = D*(N+2*z*N*N)
    # All proposals for bond changes are counted, including incompatible ones.
    lost = hazard*(1/B+1/C)
    stale = F(1, 8_000_000) + H*(A+hazard)  # exp(-16) < 1/8,000,000
    assert sum(F(H**i, factorial(i)) for i in range(32)) > 8_000_000

    precision = 1000*S
    def mean(j):
        return F(sum(w*((paths[n][j]*precision)//1) for n,w in mass.items()),
                 precision*sum(mass.values()))

    m, f, y, w = (mean(j) for j in range(4))
    # One failure union across the two inputs, then across all three paths.
    # The two inputs share geometry clocks and the same destructive second sign.
    both = 1-3*((1-m)+(1-w))-lost-stale
    # Outward round the adverse coefficient. Use the same increasing heat-bath
    # maps for the two values of the later pulse, at fixed first input.
    all_four = both-3*(y+F(1,precision))
    natural = 1-3*((1-f)+(1-R))/2-lost-stale
    assert 0 < all_four < both < natural < 1
    # Equal priors on the forced contact and its exact reflection.
    direction = (1-F(1,8)+1-F(3,2)*(1-w)-hazard/B)/2
    return dict(activity=z, eligible=decimal(eligible), admitted=decimal(admitted),
                passive_flux_per_time=decimal(flux), singleton_given_eligible=decimal(F(mass[1],sum(mass.values()))),
                forced_before_damage=decimal(w), forced_head_response=decimal(m), passive_head_correlation=decimal(f), damage_response=decimal(y),
                graph_loss_upper=decimal(lost, True), freshness_loss_upper=decimal(stale, True),
                contact_direction_lower=decimal(direction),
                three_heads_without_donor_lower=decimal(direction-F(1,16)),
                one_head_without_donor="0.5",
                passive_three_lower=decimal(natural), forced_both_three_lower=decimal(both),
                forced_all_four_lower=decimal(all_four),
                forced_both_per_attempt_lower=decimal(eligible*both),
                forced_all_four_per_attempt_lower=decimal(eligible*all_four))


def gate_test():
    """All two-input gate probabilities and a balanced-entry control."""
    accepted = before = overlap = F(0)
    for heads in product((-1, 1), repeat=3):
        g = {}
        for x in (-1, 1):
            q = F(1)
            for s in heads:
                q *= (1+R*x*s)/(1+R)
            g[x] = q
            accepted += q/16
            before += q*int(all(s == x for s in heads))/16
            # Equal admission at the lowest original rate with reciprocal release.
            low = ((1-R)/(1+R))**3
            assert low == q*(B*low/q)/B
        overlap += min(g.values())/8
    e = (1-R)/2
    assert accepted == 1/(1+R)**3
    assert before/accepted == (1-e)**3
    assert overlap/accepted == 2*(e**3+3*(1-e)*e**2)
    return dict(accept_given_eligible=decimal(accepted),
                passive_correct_at_each_margin=decimal(before/accepted),
                both_inputs_ceiling_per_admission=decimal(overlap/accepted, True),
                minimum_gate_probability=decimal(low),
                balanced_three_at_release="0.125")


def ports():
    """Compare an involution with a detailed-balance excursion on the same two classes."""
    # For each input the correct class has mass 2, the wrong class mass 1.
    # Ports map W to C, one C to W, the other C to itself.
    swapped = (1, 0, 2)
    assert all(swapped[swapped[i]] == i for i in range(3))
    assert sum(i == 0 and j != 0 for i,j in enumerate(swapped)) == 1
    # Shared proposals (initial report, u) with u uniformly 0 or 1.
    successes = 0
    for sign, u in product((-1, 1), range(2)):
        def port(x):
            return 2-u if x == sign else (0 if u == 0 else None)
        successes += all(port(x) is not None and swapped[port(x)] != 0 for x in (-1,1))
    assert successes == 2
    return dict(involutive_both_per_admission="2/3", positive_kernel_ceiling="1/2")


def main():
    paths = responses(N-3)
    rows = [dict(length=n, forced_response=decimal(m), passive_correlation=decimal(f),
                 damage_response=decimal(y), before_damage=decimal(w)) for n,(m,f,y,w) in paths.items()
            if n in (1,2,3,4,8,16,32,48,64,96,128,192,254)]
    return dict(units=N, alignment=str(R), proposal=str(A), bond_rate=str(D),
                release=str(B), inspection=str(C), freshness_window=H,
                digits=24, gates=gate_test(), comparisons=ports(), lengths=rows,
                ensembles=[gas(z, paths) for z in (1,5,20)])


if __name__ == "__main__":
    print(json.dumps(main(), indent=2))
