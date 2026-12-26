"""Reversible polarization records. Analytic scattering, controls and field checks."""
import json
from math import sqrt
import numpy as np

SPEED = np.array([4., -1., -3., 2., 0., -4.])
START = np.array([0., 24., 80., 104., 288., -24.])
WRITE = [(0, i) for i in range(1, 5)]
READ = [(1, 2), (3, 4)]


def close(a, b, tol=1e-10):
    assert np.allclose(a, b, atol=tol, rtol=0), (a, b)


def rnd(x):
    return round(float(x), 8) or 0.


def project(p):
    return p[..., :, None]*p[..., None, :].conj()


def polarization(z):
    p = np.tile(np.array([1., 0.], complex), (6, 1))
    p[0] = [sqrt(1-z), sqrt(z)]
    p[5] = [-sqrt(z), sqrt(1-z)]
    return p


def collide(p, i, j, speed=SPEED, width=None, inverse=False):
    """Fast i overtakes slow j. Input and output rays stored as columns."""
    d = (speed[i]-speed[j])/2
    assert d > 0
    a, b = (1., 1.) if width is None else (width[i], width[j])
    x, y = p[..., i, :].copy(), p[..., j, :].copy()
    s = abs(np.sum(x.conj()*y, axis=-1))**2
    l = d*d+(a-b)**2
    norm = l+4*a*b*s
    op = 2*(a*project(x)+b*project(y))-(a+b)*np.eye(2)
    u = (d*np.eye(2)+(-1j if inverse else 1j)*op)/np.sqrt(norm)[..., None, None]
    p[..., i, :] = np.einsum("...ij,...j->...i", u, x)
    p[..., j, :] = np.einsum("...ij,...j->...i", u, y)
    return .5*np.log((l+4*a*b)*norm/l**2)


def contrast(p):
    return [1-abs(np.sum(p[..., i, :].conj()*p[..., j, :], axis=-1))**2
            for i, j in READ]


def prediction(z):
    p = polarization(z)
    q = project(p).sum(axis=0)
    remaining = []
    for i, j in WRITE:
        collide(p, i, j)
        remaining.append(rnd(abs(p[0, 1])**2))
    marks = contrast(p)
    delays = [collide(p, i, j) for i, j in READ]
    close(contrast(p), marks)
    close(project(p).sum(axis=0), q)
    for i, j in reversed(WRITE+READ):
        collide(p, i, j, inverse=True)
    close(project(p), project(polarization(z)))
    return dict(z=z, remaining=remaining, contrast=list(map(rnd, marks)),
                advance=list(map(rnd, delays)))


def advance(state, k, dt, steps):
    half = np.exp(-.5j*dt*k*k)
    whole = half**2
    state = np.fft.ifft(half*np.fft.fft(state))
    for j in range(steps):
        state *= np.exp(2j*dt*np.sum(abs(state)**2, axis=0))
        state = np.fft.ifft((half if j == steps-1 else whole)*np.fft.fft(state))
    return state


def field(z, dx, dt, scale=1.):
    # Independent of collide(). Each initial direction is a classical complex amplitude.
    x = np.arange(-512, 512, dx)
    k = 2*np.pi*np.fft.fftfreq(len(x), d=dx)
    offsets = x[None, :]-START[:, None]
    peak = (1+scale)/2
    pulses = peak*np.exp(.5j*SPEED[:, None]*offsets)/np.cosh(np.clip(scale*offsets, -700, 700))
    state = polarization(z).T @ pulses
    init = state.copy()
    def energy():
        grad = np.fft.ifft(1j*k*np.fft.fft(state))
        return dx*(np.sum(abs(grad)**2)-np.sum(np.sum(abs(state)**2, axis=0)**2))
    en = energy()
    def window(i, t):
        u = x-(START[i]+SPEED[i]*t)
        use = abs(u) <= 8
        y = state[:, use]
        mass = np.sum(abs(y)**2, axis=0)
        q = y @ y.conj().T
        return q/q.trace(), u[use] @ mass/mass.sum(), mass.sum()*dx

    # Symmetric half linear steps at the two ends of each observation interval.
    frames = {}
    now = 0
    for t in (18, 40, 79, 108):
        steps = round((t-now)/dt)
        close(now+steps*dt, t)
        state = advance(state, k, dt, steps)
        frames[t] = [window(i, t) for i in range(1, 5)]
        now = t
    def score(t, i):
        u, v = frames[t][i][0], frames[t][i+1][0]
        return rnd(1-np.trace(u @ v).real)
    marks = [[score(t, i) for t in when] for i, when in [(0, (18, 40, 108)), (2, (79, 108))]]
    shift = [rnd(frames[b][i][1]-frames[a][i][1]) for i, a, b in [(0, 18, 40), (2, 79, 108)]]
    close(np.sum(abs(state)**2)*dx, 12*peak**2/scale, 1e-6)
    rays = polarization(z)
    for i, j in WRITE+READ:
        collide(rays, i, j)
    disagreement = max(np.linalg.norm(project(rays[i+1])-win[0]) for i, win in enumerate(frames[108]))
    return dict(z=z, dx=dx, dt=dt, scale=scale, contrast=marks, advance=shift,
                ray_gap=rnd(disagreement),
                mass_error=rnd(max(abs(w[2]-2) for w in frames[108])),
                energy_error=rnd(abs(energy()-en)),
                charge_error=rnd(np.linalg.norm(state @ state.conj().T-init @ init.conj().T)*dx))


def isolated(mark):
    # Hold centers, velocities and phases fixed. Change only the relative polarization.
    dx, dt = .125, .005
    x = np.arange(-64., 64., dx)
    k = 2*np.pi*np.fft.fftfreq(len(x), d=dx)
    u = x[None, :]+np.array([[16], [-16]])
    base = np.exp(.5j*np.array([[1], [-1]])*u)/np.cosh(u)
    initial = np.array([[1., sqrt(1-mark)], [0., sqrt(mark)]]) @ base
    out = advance(initial, k, dt, 6400)
    take = abs(x-16) <= 8
    mass = np.sum(abs(out[:, take])**2, axis=0)
    back = advance(out.conj(), k, dt, 6400).conj()
    error = np.linalg.norm(back-initial)/np.linalg.norm(initial)
    assert error < 1e-7
    return dict(mark=rnd(mark), advance=rnd((x[take]-16) @ mass/mass.sum()),
                reversed_error_below_1e_7=True)


def preparation(eps):
    n = 4096
    rng = np.random.default_rng(220026)
    # Uniform area cap on each polarization sphere. Same draws for both challenges.
    r = eps*rng.random((n, 4))
    phase = 2*np.pi*rng.random((n, 4))
    packets = np.stack([np.sqrt(1-r), np.sqrt(r)*np.exp(1j*phase)], axis=-1)
    both, flips, success, means = [], [], [], []
    for z in (0., .5):
        rays = np.tile(polarization(z), (n, 1, 1))
        rays[:, 1:5] = packets
        before = np.array(contrast(rays))
        for i, j in WRITE+READ:
            collide(rays, i, j)
        bypass = np.tile(polarization(z), (n, 1, 1))
        bypass[:, 1:5] = packets
        for i, j in READ:
            collide(bypass, i, j)
        close(contrast(bypass), before)
        after = np.array(contrast(rays))
        means.append([rnd(m) for m in after.mean(axis=1)])
        decisions = after > .02
        correct = decisions == bool(z)
        both.append(int(np.sum(correct.all(axis=0))))
        success.append([int(v) for v in correct.sum(axis=1)])
        flips.append(decisions)
        # Complex conjugate, reverse the order and exchange fast/slow roles.
        rev = rays.conj()
        for i, j in reversed(WRITE+READ):
            collide(rev, j, i, speed=-SPEED)
        close(contrast(rev), before)
        close(project(rev[:, 1:5].conj()), project(packets))
        close(project(rev[:, 0].conj()), project(polarization(z)[0]))
    responsive = (flips[1] & ~flips[0]).all(axis=0)
    return dict(cap=eps, draws=n, both=both, correct=success, means=means,
                both_respond=int(responsive.sum()))


def reorder():
    # Two allowed schedules of three different-speed packets with identical incoming rays.
    rng = np.random.default_rng(220027)
    p = rng.normal(size=(1024, 3, 2))+1j*rng.normal(size=(1024, 3, 2))
    p /= np.linalg.norm(p, axis=2, keepdims=True)
    speed, width = (4., 1., -2.), (1.3, .8, 1.1)
    schedules = [[(0, 1), (0, 2), (1, 2)], [(1, 2), (0, 2), (0, 1)]]
    outputs = []
    for schedule in schedules:
        trial = p.copy()
        for i, j in schedule:
            collide(trial, i, j, speed, width)
        outputs.append(project(trial))
    close(outputs[0], outputs[1])
    return dict(samples=len(p), projector_difference_below_1e_10=True)


def main():
    predictions = [prediction(z) for z in (0., .5)]
    controls = [preparation(e) for e in (0., .001, .01, .1, 1.)]
    transfers = [isolated(d) for d in [0., *predictions[1]["contrast"]]]
    schedules = reorder()
    grids = [(.25, .02, 1.), (.125, .01, 1.), (.125, .005, 1.),
             (.125, .01, 1.5), (.125, .005, 1.5)]
    cases = [field(z, dx, dt, scale) for dx, dt, scale in grids for z in (0., .5)]
    print(json.dumps(dict(predictions=predictions, preparation=controls,
                          isolated=transfers, ordering=schedules, field=cases), indent=2))


if __name__ == "__main__":
    main()
