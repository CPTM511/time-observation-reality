"""Research note 47. Equilibrium age, autonomous motion and common records.

The interval and register checks use integers or fractions. Ordinary displayed
values are rounded. Directional bounds use rational enclosures before printing.
"""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import product
from math import isqrt, factorial
import json

PI = D("3.141592653589793238462643383279502884197169399375105820974944592307816406286")
BITS = list(product(range(2), repeat=3))


def dec(x):
    return D(x.numerator)/D(x.denominator)


def fmt(x):
    return format(x if isinstance(x,D) else dec(x), ".17g")


def root_floor(x, scale=10**32):
    return F(isqrt((x*scale**2)//1), scale)


def upper(x, digits=12):
    return str(D(-((-x*10**digits)//1)).scaleb(-digits))


def lower(x, digits=12):
    return str(D((x*10**digits)//1).scaleb(-digits))


def concentration():
    # pi > 3.14159. For the rest of the sum use c_j <= 1/sqrt(3j+1).
    k, c = 128, F(1)
    s = F(0)
    for j in range(k+1):
        m = 4*j+1
        s += c/(m*root_floor(F(m)))
        c *= F(2*j+1,2*j+2)
    s += 1/(8*k*root_floor(F(3)))
    bound = 4*s/root_floor(F(314159,100000)**3)
    log_hi = sum(F((-1)**(j-1),j*10**j) for j in range(1,22))
    assert bound*log_hi < F(7422,100000)
    u = D("1.1")
    optimum = 2*u.ln()/(u*u-1)
    return dict(terms=k+1, coefficient_upper=upper(bound), factor_1_1_upper=upper(bound*log_hi),
                exponential_success=fmt((-optimum).exp()-(-u*u*optimum).exp()),
                log_mse_even=fmt(PI**2/6), log_mse_odd_hidden_floor=fmt(PI**2/12))


def frozen(n,ratio):
    # The classes are equiprobable at inspection, not at entry.
    z = [F(ratio**j-1,ratio**j+1) for j in range(1,n)]
    bias = sum(2*(n-j)*v for j,v in enumerate(z,1))/n**2
    tau = sum(2*(n-j)*v*v for j,v in enumerate(z,1))/n**2
    return dict(classes=n, ratio=ratio, kendall=fmt(tau), accuracy=fmt((1+bias)/2),
                accuracy_ceiling=fmt((1+dec(tau).sqrt())/2))


def rotors(sizes):
    # Direct recurrence for the Gamma(shape,1) log variances.
    var = PI**2/6
    total = D(0)
    out = []
    for i in range(1,max(sizes)+1):
        total += var
        if i in sizes:
            out.append(dict(n=i, log_mse=fmt(total/i), hidden=fmt(PI**2/12+total/(2*i))))
        var -= D(1)/(i*i)
    return out


def step(u,b):
    # u is the offset on entry. w is the reflected offset on return.
    c = tuple(i^(sum(b)%2) for i in u)
    w = tuple(j^(sum(c)%2) for j in b)
    return w,c


def collisions():
    count = 0
    seen = set()
    blind = {}
    first, second = (1,0,2),(2,1,0)
    for u,b in product(BITS, repeat=2):
        w,c = step(u,b)
        assert step(w,c) == (u,b)
        seen.add((w,c))
        # Grant every phase and two of the three outgoing bits.
        for i in range(3):
            key = i,w,c[:i]+c[i+1:]
            blind.setdefault(key, [0,0])[sum(b)%2] += 1
        if not any(u):
            assert c == (sum(b)%2,)*3
            assert sum(w)%2 == 0
            for i in range(3):
                other = tuple(t^(j==i) for j,t in enumerate(b))
                assert step(u,other)[1] == tuple(1-v for v in c)
                count += 1
    assert len(seen)==64 and count==24
    assert len(blind)==96 and all(v==[1,1] for v in blind.values())
    # At both edges of the special band the inverse is reflection, action,
    # reflection. Check the ordinary stride and the band together.
    n = 5
    def move(k,b):
        if min(k)>=n-2:
            w,c = step(tuple(i-(n-2) for i in k),b)
            return tuple(1-i for i in w),c
        return tuple((i+2)%n for i in k),b
    def mirror(k,b):
        return tuple(n-1-i for i in k),b
    for k,b in product(product(range(n),repeat=3),BITS):
        assert mirror(*move(*mirror(*move(k,b)))) == (k,b)
    # Independent offsets from the two encounters, tested on all input pairs.
    for a,b in product(BITS,repeat=2):
        u,v = (step((0,0,0),q)[0] for q in (a,b))
        assert all(2+(1-i) > 1-j and 2+(1-j) > 1-i for i,j in zip(u,v))
    assert second[first[0]]==1 and first[second[0]]==2
    assert all(first[first[i]]==second[second[i]]==i for i in range(3))
    return dict(band_states=len(seen), blind_contexts=len(blind), reflection_states=n**3*8, parity_flips=count,
                input_pairs=len(BITS)**2, clockless_words=[second[first[0]], first[second[0]]])


# Inspect the last complete matching backwards. Each relevant jump
# chooses A, B or an end of the matching with equal probability.
MATCH = F(120,331)
SINGLE = 2*F(1,3)**3
BOTH = 1-2*F(1,2)+F(1,3)


def service(k):
    n, rate = 2**k, F(k,2**k)
    q = 1/(1+rate)
    # Enclose the smaller root and round each term of the sum outward.
    hi = (2+rate-root_floor(rate*rate+4*rate))/2
    lo = hi-F(1,2*10**32)
    assert 0 < lo <= hi < 1 and lo*lo-(2+rate)*lo+1 > 0 >= hi*hi-(2+rate)*hi+1
    failure = (1-q)*(1-lo*lo/(1+hi)+q/((1+lo)*(1-q*hi)))
    wrap = q**(n-1)*(1+(n-1)*(1-q))
    joint = max(F(0),1-3*(failure+wrap))
    ready = MATCH*SINGLE/n**6
    local = F(12,25)*SINGLE/n**4
    assert joint <= 1 and ready < local
    return dict(n=n, rate=str(rate), insufficient_margin_upper=upper(failure),
                wrap_upper=upper(wrap), all_three_lower=lower(joint),
                prepared_fraction=fmt(ready), local_posterior_ceiling=upper(local,36),
                certified_fraction_rounded=fmt(ready*F(lower(joint))))


def main():
    z = [factorial(6)//(factorial(6-2*i)*factorial(i)) for i in range(4)]
    assert z==[1,30,180,120]
    return dict(age=concentration(), fixed=[frozen(2,100), frozen(32,100)],
                wheels=rotors([2,8,64,256,1024,4096,16384]),
                collision=collisions(), directed_matchings=z,
                trials=[service(k) for k in (6,8,10,12,14)],
                once_fraction=str(MATCH*SINGLE), both_fraction=str(MATCH*BOTH),
                comparison_fraction=str(MATCH*SINGLE/2**6/27))


if __name__=="__main__":
    with localcontext() as ctx:
        ctx.prec = 72
        print(json.dumps(main(),indent=2))
