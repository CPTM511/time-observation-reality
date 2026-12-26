"""Late communication and surviving pairs in research note 18. Synthetic inputs only."""
import json
from math import exp, log, pi, sin, sqrt
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

COUNT = 256
TIMES = [0, 4, 16, 64, 128]
RADII = [1.5, 2, 3, 4, 6, 8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256]
EDGES = np.eye(4)[[0, 0, 0, 2, 1, 1]]-np.eye(4)[[1, 2, 3, 3, 3, 2]]


def norm(v):
    return np.sqrt(np.sum(v*v, axis=-1))


def section(d):
    """Zero-energy Liouville flux at D=0 with unrestricted angular momentum."""
    rng = np.random.default_rng(260018+d)
    keep, total, accepted = [], 0, 0
    m = 3*d
    while accepted < COUNT:
        n = 4096
        q = rng.normal(size=(n, 4, d))
        q -= q.mean(axis=1, keepdims=True)
        radius = 4*4**(1/d)*rng.random(n)**(1/(m-1))
        q *= (radius/norm(q.reshape(n, -1)))[:, None, None]
        x = 1/norm(EDGES@q)
        w = x.sum(axis=1)
        k = w-.5*(x*x).sum(axis=1)
        prob = w/12*(np.maximum(k, 0)/3)**((m-3)/2)
        assert prob.max() <= 1
        keep.append(q[rng.random(n) < prob])
        total += n
        accepted += len(keep[-1])
    q = np.concatenate(keep)[:COUNT]
    x = 1/norm(EDGES@q)
    k = (x-.5*x*x).sum(axis=1)
    v = rng.normal(size=q.shape)
    v -= v.mean(axis=1, keepdims=True)
    v -= q*((q*v).sum(axis=(1, 2))/(q*q).sum(axis=(1, 2)))[:, None, None]
    v *= np.sqrt(2*k/(v*v).sum(axis=(1, 2)))[:, None, None]
    assert np.max(abs((v*q).sum(axis=(1, 2)))) < 1e-10
    return np.stack((q, v), axis=1), [total, accepted]


def certificates(z):
    """Each column identifies a matching. Test all radii, with a strict buffer."""
    q, v = z[:, 0], z[:, 1]
    r = norm(EDGES@q)
    w = np.sqrt(.25*norm(EDGES@v)**2+.5*(1/r-1)**2)
    worst = np.maximum(w[:, :3], w[:, 3:])
    size = (q*q).sum(axis=(1, 2))
    dil = (q*v).sum(axis=(1, 2))
    assert np.min(dil) > -1e-9
    success = np.zeros_like(worst, dtype=bool)
    for b in RADII:
        a = np.sqrt(np.maximum(size-b*b, 0))
        eligible = (a > b+1) & (dil >= -1e-9)
        h = a[eligible]
        allowance = 2*b/((1-b/h)**3*h*(np.maximum(0, dil[eligible])+h*sqrt(2/b)))
        success[eligible] |= worst[eligible]+allowance[:, None]+1e-7 < (1-1/b)/sqrt(2)
    assert np.all(success.sum(axis=1) <= 1)
    return success


def charges(z):
    q, v = z[:, 0], z[:, 1]
    x = 1/norm(EDGES@q)
    energy = .5*np.sum(v*v, axis=(1, 2))-(x-.5*x*x).sum(axis=1)
    j = q.transpose(0, 2, 1)@v
    return np.column_stack((energy, v.sum(axis=1), (j-j.transpose(0, 2, 1)).reshape(len(z), -1)))


def sample(z, tolerance):
    """Both time orientations per independent root. Preserve the first proof on each arm."""
    initial = np.concatenate([z, z.copy()])
    initial[COUNT:, 1] *= -1
    marks = []
    max_error = 0.
    for start in range(0, len(initial), 128):
        group = initial[start:start+128]

        def rhs(t, y):
            q, v = np.moveaxis(y.reshape(group.shape), 1, 0)
            dx = EDGES@q
            r = norm(dx)
            acc = EDGES.T@(dx*((1-r)/r**4)[:, :, None])
            return np.stack((v, acc), axis=1).ravel()

        sol = solve_ivp(rhs, (0, TIMES[-1]), group.ravel(), method="DOP853", t_eval=TIMES,
                        rtol=tolerance, atol=.01*tolerance)
        assert sol.success
        mark = np.zeros(len(group), dtype=int)
        for j, state in enumerate(sol.y.T.reshape((len(TIMES),)+group.shape)):
            max_error = max(max_error, float(np.max(abs(charges(state)-charges(group)))))
            matching = certificates(state)@np.arange(1, 4)
            first = (matching > 0) & (mark == 0)
            mark[first] = 3*j+matching[first]
        marks.append(mark)
    return np.concatenate(marks).reshape(2, COUNT), max_error


def classify(labels):
    return [[int(good.any(axis=0).sum()), int(good.all(axis=0).sum())]
            for i in range(1, len(TIMES)+1) for good in [(labels > 0) & (labels <= 3*i)]]


def census(d):
    z, counts = section(d)
    loose, e1 = sample(z, 1e-8)
    tight, e2 = sample(z, 1e-10)
    common = np.where((loose > 0) & (tight > 0) & (loose % 3 == tight % 3),
                      np.maximum(loose, tight), 0)
    def encoding(x):
        return ["".join(format(a, "x") for a in arm) for arm in x]

    assert e1 < 1e-6 and e2 < 1e-8
    return dict(rank=d, seed=260018+d, proposed_accepted=counts,
                drift_below=[1e-6, 1e-8],
                first_loose=encoding(loose), first_tight=encoding(tight),
                at_least_one_and_both=classify(common),
                changed_arms=int((loose != tight).sum()))


def crossing_example():
    # Two resting dimers of length one, transverse relative motion of their centers.
    out = []
    for p, coeff, depth in ((2, 2., .5), (3, 2.75, 1.)):
        b, size = 1.5, 31.75
        a = sqrt(size-b*b)
        assert a-b > 2 and size < 4*(2*4**.25)**2
        allowance = coeff*b/((1-b/a)**3*a*a*sqrt(2/b))
        at_b = .5/b**2-1/b if p == 2 else b**-3-b**-2-1/b
        assert allowance < sqrt(depth+at_b)
        out.append(dict(core=p, excitation_bound=round(allowance, 10),
                        escape_threshold=round(sqrt(depth+at_b), 10)))
    return out


def mixed(z):
    """Return S and S+zS' without subtracting two nearly equal monopoles."""
    f, g = 0., 0.
    for a, weight in ((4, 1), (3, -2), (2, 1), (1, -2)):
        v = (a*z)**2
        term = 2*weight*v*v/(1-v)
        f += term
        g += term*(5+2*v/(1-v))
    return f, g


def phase_check():
    rows = []
    for t in (16, 32, 64, 128, 256):
        # All remaining interaction, in units with hbar = 1.
        def integrand(x):
            s, g = mixed(.5*x/t)
            return s/x-.5*g/t if x else 0.

        value = quad(integrand, 0, 1, epsabs=1e-21, epsrel=1e-12)[0]
        series = sum(2*(4**(2*k)-2*3**(2*k)+2**(2*k)-2)*(.5/t)**(2*k)
                     *(1/(2*k)-.5/t) for k in range(2, 22))
        assert abs(value-series) < series*1e-12
        rows.append(dict(start=t, phase_scaled=round(value*t**4, 9),
                         advantage=round(.5*sin(.5*value), 17)))

    # Direct four-configuration check including the sum of the two local phases.
    for z in (.125, .04, .015625):
        for invt in (0., .01, .0625):
            energies = np.zeros((2, 2))
            for i, j in np.ndindex(2, 2):
                for u in (-1, 1):
                    for v in (-1, 1):
                        r = 1+((1+i)*u+(1+j)*v)*z
                        energies[i, j] += -1/r+.5*invt/r**2
            local = energies[:, :1]+energies[:1, :]-energies[0, 0]
            s, g = mixed(z)
            assert abs((energies-local)[1, 1]+s-.5*invt*g) < 5e-14
            assert abs(local[0, 0]+local[1, 1]-local[0, 1]-local[1, 0]) < 5e-14

    def one_gate(log_start):
        # Integrate in y = log(log t/log T) to keep very late times representable.
        def rate(y):
            u = log_start*exp(y)
            s, g = mixed(.25/u**.25)
            return u*(s-.5*exp(-u)*g)

        def error(stop):
            return quad(rate, 0., stop, epsrel=1e-12, epsabs=1e-12)[0]-pi

        end = brentq(error, 0., 5.)
        assert abs(error(end)) < 1e-10
        return log_start*exp(end)

    windows = []
    for start in (16., 64., 256.):
        first = one_gate(start)
        second = one_gate(first)
        windows.append(dict(log_start=start, log_first=round(first, 7), log_second=round(second, 7)))
    return dict(fixed=rows, widening=windows)


def main():
    result = dict(times=TIMES, radii=RADII, samples=COUNT, tolerance=[1e-8, 1e-10],
                  witness=crossing_example(), phases=phase_check(), census=[census(d) for d in (2, 3, 4)])
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
