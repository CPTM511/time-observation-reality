"""Certify continuous clock-rate optima by step profiles and integrated dual chords."""
import json
from math import log, pi, exp, sqrt
from flint import arb, ctx
from scipy.optimize import least_squares
import numpy as np

ctx.prec = 128
CASES = [(2, "0", "0.4", "0.4"), (4, "0", "0.4", "0.4"),
         (4, "0.5", "0.4", "0"), (4, "0.5", "0.4", "0.4"),
         (4, "0.5", "0.49", "0"), (4, "0.5", "0.18", "0.8"),
         (8, "0.5", "0.4", "0.4")]


def propose(d, b, s):
    """Approximate only. A poor proposal can widen the enclosure but cannot certify it."""
    c = np.cos((np.arange(16384)+0.5)*np.pi/16384)

    def residual(z):
        h, t = np.exp(z)
        y = np.maximum(b, (h+t*(1-c))**(-d/(d-1)))
        return [y.mean()-1, y @ c/len(c)-s]

    fit = least_squares(residual, [log(0.5), log(1.0)], gtol=1e-13,
                        ftol=1e-13, xtol=1e-13)
    assert fit.cost < 1e-14
    return [format(exp(x), ".13g") for x in fit.x]


def certify(case, n):
    d, floor, contrast, retention = case
    b, lam, r = map(arb, case[1:])
    p = arb(1)/d
    k = arb(d)/(d-1)
    s = lam/(1-r*r).sqrt()
    assert n % 16 == 0 and 0 < s < 1-b
    h, t = map(arb, propose(d, float(b), float(s)))
    a = h+t
    step = arb.pi()/n

    def profile(c):
        return ((a-t*c)**(-k)).max(b)

    def dual(c):
        y = profile(c)
        return y**p - p*(a-t*c)*y

    # Each cell has mass 1/n for normalized Lebesgue measure on [0, pi].
    edges = [(step*i).sin_cos() for i in range(n+1)]
    vals = [dual(c) for _, c in edges]
    upper = p*(a-t*s)
    excess, cosines = [], []
    for i in range(n):
        (l, u), (j, v) = edges[i:i+2]
        c = (j-l)/step
        w = (c-v)/(u-v)
        assert 0 < w < 1
        upper += (w*vals[i]+(1-w)*vals[i+1])/n
        excess.append(profile(c)-b)
        cosines.append(c)

    # Convert the trial profile into an exactly feasible even step function.
    # Correct its first moment by mixing with the constant or a narrow top hat.
    scale = (1-b)*n/sum(excess)
    base = [b+scale*x for x in excess]
    moment = sum(x*c for x, c in zip(base, cosines))/n
    if moment > s:
        aux = [arb(1)]*n
        other = arb(0)
    elif moment < s:
        aux = [b+16*(1-b) if i < n//16 else b for i in range(n)]
        other = (1-b)*16*(arb.pi()/16).sin()/arb.pi()
        assert other > s
    else:
        raise ArithmeticError("Moment sign unresolved. Increase precision.")
    alpha = (s-moment)/(other-moment)
    assert 0 < alpha < 1
    y = [x+alpha*(z-x) for x, z in zip(base, aux)]
    assert (sum(y)/n-1).contains(0)
    assert (sum(x*c for x, c in zip(y, cosines))/n-s).contains(0)
    lower = sum(x**p for x in y)/n
    earlier = (1-s*s)**(p/2)
    assert upper > lower and upper-lower < arb("0.000001")
    if d == 2:
        assert lower < earlier < upper
    else:
        assert upper < earlier
    # Round outward to a grid of 1e-8 and verify both rounded endpoints in Arb.
    unit = 100_000_000
    lo = int(float(lower)*unit)-1
    hi = int(float(upper)*unit)+2
    assert arb(lo)/unit < lower and upper < arb(hi)/unit
    return dict(d=d, b=floor, contrast=contrast, retention=retention,
                previous=round(float(earlier), 8), lower=lo/unit, upper=hi/unit)


def steering():
    # Opposite and transverse ensembles have identical mean Bloch vectors.
    p = arb(1)/4
    a, b = arb(1)/2, arb(3)/2
    m = (b**p-a**p)/(b-a)
    x = (p/m)**(1/(1-p))
    error = (x**p-a**p-m*(x-a))/2
    gap = 1-(a**p+b**p)/2
    assert arb("0.02621083") < gap < arb("0.02621084")
    assert arb("0.01342215") < error < arb("0.01342216")
    return dict(branch_gap=round(float(gap), 9), minimax_bias=round(float(error), 9))


def check_instrument():
    # Explicit square roots of 64 qubit effects and the Bell-state overlap.
    r = 0.4
    m = sqrt(1-r*r)
    identity = np.eye(2, dtype=complex)
    complete = np.zeros_like(identity)
    fe = 0.0
    for i in range(64):
        z = np.exp(2j*pi*i/64)
        e = (identity+m*np.array([[0, z.conjugate()], [z, 0]]))/64
        vals, vecs = np.linalg.eigh(e)
        op = (vecs*np.sqrt(vals)) @ vecs.conj().T
        complete += op.conj().T @ op
        fe += abs(np.trace(op))**2/4
    assert np.max(abs(complete-identity)) < 1e-13
    assert abs(2*fe-1-r) < 1e-13



def challenge_mixing():
    """Search for a failed curvature sign using quadrature independent of the certificate."""
    from scipy.special import roots_legendre
    nodes, weights = roots_legendre(256)
    checks = 0
    for d in (2, 3, 4, 8, 32):
        for x in (0.001, 0.12, 0.7, 0.97, 0.999):
            for end in (0.1, 0.8, 1.6, 2.0, 2.7, 3.0, pi):
                u = end*(1+nodes)/2
                c = np.cos(u)
                w = weights*(1-x*c)**(-1-d/(d-1))
                w = w/w.sum()
                var = w @ ((c-w @ c)**2)
                assert var <= w @ (np.sin(u)**2) + 1e-11
                checks += 1
    return checks


def steering_check():
    # Check both ensembles at the level of outcome probabilities, before sorting.
    for t in (0.1, 0.5, 0.85):
        z = np.diag([1-t, t])
        states = [np.array([sqrt(1-t), sign*sqrt(t)]) for sign in (1, -1)]
        x = sum(np.outer(v, v) for v in states)/2
        assert np.max(abs(x-z)) < 1e-14
        for phi in np.arange(64)*2*pi/64:
            a = np.exp(1j*phi)
            e = np.array([[1, a.conjugate()], [a, 1]])/64
            assert abs(np.trace(e @ (x-z))) < 1e-14

if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    check_instrument()
    steering_check()
    rows = [certify(case, 8192) for case in CASES]
    print(json.dumps({"bits": ctx.prec, "half_circle_bins": 8192,
                      "curvature_checks": challenge_mixing(), "steering": steering(), "bounds": rows}, indent=2))
