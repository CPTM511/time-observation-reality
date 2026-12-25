"""One pair law, complete histories, and a prepared test with two distant readers."""
import json
from itertools import product
from math import gamma, pi

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.special import beta, betainc

N = 7
I, J = np.triu_indices(N, 1)
PAIRS = len(I)
RANKS = (2, 3, 4)


def area(k):
    """Area of the unit sphere in k coordinates."""
    return 2*pi**(k/2)/gamma(k/2)


def constants(d):
    m = (N-1)*d
    p = (m-1)/2
    # The two limiting coefficients have the same omitted velocity factor.
    gas = 2*area(m)/(m-1)
    pairs = PAIRS*2**(-d/2)*area(m-d)/(m-d-1)*area(d)*beta(p-d, p)
    return m, p, gas, pairs


def prediction(d, fixed):
    m, p, gas, pairs = constants(d)
    e = None if fixed else round(float((pairs/gas)**(1/p)), 10)
    if fixed:
        p -= d*(d-1)/4
    def density(r):
        return r**(d-2)*((r-1)/r**2)**(p-1)
    base = quad(density, 1, np.inf, epsabs=1e-18, epsrel=1e-10)[0]
    top = quad(density, 1, 4, epsabs=1e-18, epsrel=1e-10)[0]
    near = 1-betainc(p-d, p, .25)
    assert abs(base/beta(p-d, p)-1) < 1e-8 and abs(near-top/base) < 1e-8
    return dict(rank=d, fixed=fixed, m=m, p=p, crossover=round(d/p, 10),
                coefficient=e, within_four=round(float(near), 10),
                compactness=[round(float(1-betainc(p-d, p, 1/s)), 10)
                             for s in (2, 4, 8)],
                kinetic_fraction=round(d/(2*p), 10))


def norm(x):
    return np.linalg.norm(x, axis=-1)


def unit_ball(rng, b, dim):
    z = rng.normal(size=(b, dim))
    return z*(rng.random(b)**(1/dim)/norm(z))[:, None]


def sample(d, radius, count, seed):
    """Importance check of the finite cutoff. No simulated times in this part."""
    m, p, gas, pairs = constants(d)
    e = (pairs/gas)**(1/p)
    energies = [0., e*radius**(-d/p), 1.]
    rng = np.random.default_rng(seed)
    # Orthonormal coordinates on the centered space, first axis q_01/sqrt(2).
    u = np.eye(N)[:, :-1]-np.eye(N)[:, 1:]
    basis = np.linalg.qr(u, mode="reduced")[0]
    assert np.allclose(abs(basis[:2, 0]), 2**(-.5))
    # Mixture of uniform volume and a radial proposal on one uniformly chosen pair.
    # Proposal radius r = 2 X/(1-X), X ~ Beta(d,p-d), no radial cutoff.
    scale = 2.
    rel_coeff = (area(m)/m)/(area(m-d)/(m-d))*2**(d/2)/(area(d)*scale**d*beta(d, p-d))
    stats = np.zeros((4, 4))
    blocks = []
    batch = 2048
    assert count % (2*batch) == 0
    for repeat in range(count//(2*batch)):
        before = stats.copy()
        for mode in (0, 1):
            if mode:
                x = rng.beta(d, p-d, size=batch)
                z = rng.normal(size=(batch, d))
                z *= (scale*x/(1-x)/norm(z)/np.sqrt(2))[:, None]
                a = np.concatenate([z, radius*unit_ball(rng, batch, m-d)], axis=1)
            else:
                a = radius*unit_ball(rng, batch, m)
            length = norm(a)
            q = basis @ a.reshape(batch, N-1, d)
            r = norm(q[:, I]-q[:, J])
            # All reported statistics are symmetric, so fixing the proposal pair
            # is equivalent to averaging its label. The denominator sums all pairs.
            relative = .5*(1+radius**d*rel_coeff*np.mean((1+r/scale)**(-p), axis=1))
            attraction = (1/r).sum(axis=1)
            available = attraction-(1/r**2).sum(axis=1)
            close = (r <= 4).sum(axis=1)
            eig = np.linalg.eigvalsh((q.transpose(0, 2, 1)@q)/radius**2)
            i1, i2 = np.triu_indices(d, 1)
            jacobian = np.sqrt((eig[:, i1]+eig[:, i2]).prod(axis=1))
            assert np.all(jacobian > 0)
            for j, energy in enumerate(energies+[0.]):
                fixed = j == 3
                exponent = p-1-(d*(d-1)/4 if fixed else 0)
                w = ((2*energy+attraction)*np.maximum(available+energy, 0)**exponent
                     *(length <= radius)/(length*relative))
                if fixed:
                    w /= jacobian
                stats[j] += [w.sum(), w@w, w@(close > 0), w@(close == 0)]
        blocks.append(stats-before)
    rows = []
    for idx, regime, energy, (total, sq, near, zero) in zip(range(4),
            ("zero", "crossover", "positive", "zero_fixed_J"), energies+[0.], stats):
        assert abs((near+zero)/total-1) < 1e-9
        weights = np.array(blocks)[:, idx]
        deleted = (near-weights[:, 2])/(total-weights[:, 0])
        rows.append(dict(omit_block_range=[float(f"{val:.7g}") for val in
                                           (deleted.min(), deleted.max())],
                         energy=round(float(energy), 10), regime=regime,
                         any_close=float(f"{near/total:.7g}"),
                         mass_ratio=None if regime == "zero_fixed_J" else
                         round(float(total/count*area(m)/m*radius /
                            (gas*energy**p+pairs/radius**d)), 7),
                         effective_count=round(float(total**2/sq))))
    return dict(rank=d, radius=radius, draws=count, seed=seed, estimates=rows)


def setup(d, bit, bend=.08, offset=8., tilt=.4):
    """Prepare two pairs at rest internally, and change only the central velocities."""
    q = np.zeros((N, d))
    q[:, 0] = [-6, 0, 6, -71, -69, 69, 71]
    q[3:, 1] = offset
    for axis in range(2, d):
        a = 2*axis-1
        q[a:a+2, 0] = (2*axis-5)*70+np.array([-1., 1.])*np.sqrt(1-tilt**2)
        q[a:a+2, axis] = [-tilt, tilt]
    q -= q.mean(axis=0)
    v = np.zeros_like(q)
    v[:, 0] = [-1, 0, 1, 3/70, 3/70, -3/70, -3/70]
    v[:3, 1] = np.array([1, -2, 1])*bend*bit
    r = norm(q[I]-q[J])
    v *= np.sqrt(2*np.sum((r-1)/r**2)/np.sum(v*v))
    assert abs(np.sum(q*v)) < 1e-10 and np.max(abs(v.sum(axis=0))) < 1e-12
    assert np.linalg.matrix_rank(q) == d
    assert np.max(abs(q.T@v-v.T@q)) < 1e-10
    return np.array([q, v])


def evolve(z, time, tol=1e-10, cut=False):
    mask = np.ones((N, N))
    if cut:
        mask[:3, 3:] = 0
        mask[3:, :3] = 0
    def rhs(t, y):
        q, v = y.reshape(z.shape)
        x = q[:, None]-q[None, :]
        rr = np.sum(x*x, axis=-1)+np.eye(N)
        f = (mask*(2-np.sqrt(rr))/rr**2)[:, :, None]*x
        return np.stack([v, f.sum(axis=1)]).ravel()
    sol = solve_ivp(rhs, (0, time[-1]), z.ravel(), t_eval=time,
                    method="DOP853", rtol=tol, atol=tol/100)
    assert sol.success
    states = sol.y.T.reshape((-1,)+z.shape)
    q, v = states[:, 0], states[:, 1]
    r = norm(q[:, I]-q[:, J])
    energy = .5*(v*v).sum(axis=(1, 2))+((1-r)/r**2*mask[I, J]).sum(axis=1)
    dil = (q*v).sum(axis=(1, 2))
    assert abs(energy-energy[0]).max() < 2e-7
    if not cut:
        assert abs(energy[0]) < 1e-11 and np.all(np.diff(dil)*np.sign(time[-1]) > 0)
    sep = norm(q[:, [3, 5]]-q[:, [4, 6]])
    pair = norm(v[:, [3, 5]]-v[:, [4, 6]])**2/4+(1-sep)/sep**2
    return states, pair


def verlet(d):
    """Second integrator. Step both signs and both time directions in a batch."""
    order = list(product([1, -1], repeat=2))
    z = np.stack([setup(d, bit) for side, bit in order])
    q, v = z[:, 0], z[:, 1]*np.array([s for s, _ in order])[:, None, None]
    edges = np.eye(N)[I]-np.eye(N)[J]
    def force(x):
        delta = x[:, I]-x[:, J]
        r = norm(delta)
        f = (delta*((2-r)/r**4)[:, :, None]).transpose(0, 2, 1)
        return (f@edges).transpose(0, 2, 1)
    def reading():
        r = norm(q[:, [3, 5]]-q[:, [4, 6]])
        return norm(v[:, [3, 5]]-v[:, [4, 6]])**2/4+(1-r)/r**2+.25
    out = [reading()]
    steps = 40
    dt = 1/steps
    a = force(q)
    for t in range(300*steps):
        v += .5*dt*a
        q += dt*v
        a = force(q)
        v += .5*dt*a
        if (t+1) % steps == 0:
            out.append(reading())
    return dict(zip(order, np.stack(out).transpose(1, 0, 2)))


def ready_bound(d, eps):
    q, v = setup(d, 1)
    dimension = (N-1)*d-1-d*(d-1)//2
    inertia = (q*q).sum()
    kinetic = .5*(v*v).sum()
    x = 2*eps/kinetic/(1-4/inertia)
    return dict(rank=d, inertia=round(float(inertia), 10), kinetic=round(float(kinetic), 10),
                epsilon=eps, upper=round(float(1-(1-x)**((dimension-2)/2)), 12))


def report(d):
    t = np.arange(301)
    independently = verlet(d)
    records = []
    for side, bit in product([1, -1], repeat=2):
        z = setup(d, bit)
        assert np.allclose(z[:, 3:], setup(d, -bit)[:, 3:])
        states, pair = evolve(z, side*t)
        mirror = z.copy()
        mirror[1] *= -1
        reversed_states, _ = evolve(mirror, -side*t)
        reversed_states[:, 1] *= -1
        assert np.max(abs(states-reversed_states)) < 1e-7
        q = states[:, 0]
        approach = norm(q[:, [0, 2]]-.5*(q[:, [3, 5]]+q[:, [4, 6]]))
        excess = pair+.25
        assert pair.max() < 0
        window = excess[100:]
        threshold = .002 if side == 1 else .0003
        assert np.all((window > threshold) == (side == bit))
        alt = independently[side, bit][100:]
        assert np.all((alt > threshold) == (side == bit))
        err = np.max(abs(alt-window))
        assert err < 1e-4
        records.append(dict(rank=d, branch=side, bit=bit,
                            lower=round(float(window.min()), 9),
                            upper=round(float(window.max()), 9),
                            closest=approach.argmin(axis=0).tolist(),
                            peak_pair_energy=round(float(pair.max()), 8),
                            second_method_error=round(float(err), 9)))
    # Suppress all forces between the central triple and the other four particles.
    for side in [1, -1]:
        bare = [evolve(setup(d, b), side*t, cut=True)[1] for b in [1, -1]]
        assert abs(bare[0]-bare[1]).max() < 1e-8
    return records


def apsides():
    # Same two turning radii, same energy and radial motion, different angle.
    up, ua = .001, .001*3/47   # eccentricity defined from turning radii is .88
    rows = []
    for b, h in ((1, 0), (1, 1), (-1, 1)):
        combined = (1-h*(up**2+up*ua+ua**2))/(up+ua)
        kinetic = combined-b
        assert kinetic > 0
        def integrand(phi):
            u = .5*(up+ua+(up-ua)*np.cos(phi))
            return np.sqrt(kinetic/(combined+h*(up+ua+u)))
        angle = 2*quad(integrand, 0, pi, epsabs=1e-12)[0]
        change = angle-2*pi
        assert change*b < 0
        rows.append(dict(inverse_square=b, core=h, radial_coefficient=round(combined, 12),
                         shift_radians=round(change, 12)))
    return rows


def main():
    data = dict(apsides=apsides(),
                limits=[prediction(d, fixed) for d in RANKS for fixed in (False, True)],
                samples=[sample(d, r, 65536, d+r) for d in RANKS for r in (10**4, 10**6)],
                readers=[x for d in RANKS for x in report(d)],
                preparation=[ready_bound(d, .0001) for d in RANKS])
    print(json.dumps(data, indent=2))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions")
    main()
