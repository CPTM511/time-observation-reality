# Why two chains propagate in opposite directions

**Research Note I: A single quantum state can correspond to several real motions ·. Finite model, analytical proof, and computational verification.**

In [Reverse problem of relative entropy](../h-dynamics/relative-entropy.md), even after complete recovery of a quantum state, only its defined modular evolution is determined. We now raise the requirements by one level. Given the energy increase caused by an entire initial state and any local phase disturbance, and the linear response of the time density, can it uniquely predict the direction in which a specified wave packet will propagate?

In the one-dimensional model, the answer may still be two. They provide the same forecast for any even number of central density moments. We provide a precise counterexample, a local operation that distinguishes between the two answers, and a proof of when only these two answers can occur in general.

## Replace the physical laws with visible records.

Take an infinite one-dimensional, spinless, particle-number-conserving free Fermi chain with lattice constant and $\hbar$ taking 1. Fix the bandwidth parameter of the bandgap transition in the unit of energy. Single Particle Color Dispersed

$$
\varepsilon_\lambda(q)=-\cos q+\lambda(1+\cos 2q),
\qquad |\lambda|<1/2 .
\tag{1}
$$

The two strands take $\lambda=0.4$ and $-0.4$. In real space the nearest-neighbor matrix element is $-1/2$ and the next-nearest is $\lambda/2$. The constant term merely sets the energy origin. When considering the physical energy changes under a fixed number of particles, the constant terms can be omitted simultaneously.

**Why the first layer records the same.** is equal to $|q|<\pi/2$ due to $\varepsilon_\lambda=-\cos q(1-2\lambda\cos q)$. The zero-temperature filled state is completely identical. The density matrix for each finite region, all entanglement spectra, modular groups, and the relative entropy after the same local operation are all identical. Additional physical data may be provided. Any lattice phase $\phi_j$ multiplies the covariance matrix $C_{ij}=\langle c_j^\dagger c_i\rangle$ by $e^{i(\phi_i-\phi_j)}$. initial state Satisfactory

$$
C_{ii}=\tfrac12,\qquad C_{ij}=\frac{\sin[\pi(i-j)/2]}{\pi(i-j)}\quad(i\ne j).
$$

All non-zero even distances have zero $C$. Thus, the energy of the next-nearest neighbor bonds after the phase pulse and the instantaneous particle flow are both zero, and the energy injected by any finite-support phase pulse is equal to the total current on both chains. This includes all initial phase probes in [First Microscopic Geometry Verification](../a-geometry/microscopic-proof.md).

**Why is the linear response of the density still the same.** Particle Cave Conversion $c_j\mapsto(-1)^j c_j^\dagger$ transforms particles at $q$ into caves at $\pi-q$. It transforms $\varepsilon_\lambda(q)$ into $-\varepsilon_\lambda(\pi-q)=\varepsilon_{-\lambda}(q)$, and the total Hamiltonian differs by a scalar. The state remains unchanged, and $\delta n_j=n_j-1/2$ is inverted. For any given operator sequence and temporal label.

$$
\langle \delta n_{j_1}(t_1)\cdots\delta n_{j_m}(t_m)\rangle_\lambda
=(-1)^m\langle\delta n_{j_1}(t_1)\cdots\delta n_{j_m}(t_m)\rangle_{-\lambda}.
\tag{2}
$$

First, perform the transformation on the periodic chain of length $4l+2$, and then take the limit. Even-order correlated states are equal, including all density commutator expectations and dynamic density structure factors. The particle-hole transformation changes the sign of the next-nearest neighbor term, as known from [Mielke Lecture 4 Page](https://www.cond-mat.de/events/correl15/manuscripts/mielke.pdf#page=4) and [The explanation of the next-nearest neighbor model.](https://pmc.ncbi.nlm.nih.gov/articles/PMC8612218/). The key lies in connecting it to the set of numbers, wave packets, and the inverse problem. If the quantity chosen has an odd number of central density values, the conclusion will change.

## Two identical holes in the same band, one to the left and one to the right.

A normalized eigenstate of the band structure, $\psi$, is removed from the system. This does not violate the Fermi occupation limit. The one-body matrix for state Slater is $C-|\psi\rangle\langle\psi|$. Since $C$ is at rest, the decrease in density is exactly $|(e^{-itH_\lambda}\psi)_j|^2$. Therefore, the positions of the holes can be determined using density maps. group velocity for

$$
v_\lambda(q)=\sin q-2\lambda\sin(2q)
=\sin q(1-4\lambda\cos q).
\tag{3}
$$

At carrier $q=\pi/6$, the values are approximately $-0.19282$ and $1.19282$. Even though the entire momentum support falls on $|q-\pi/6|<0.15$, the sign of the velocity changes at each point. The velocity of the center on an infinite chain is exactly $|\widehat\psi|^2$ -weighted group velocity, obtained from the position operator $i\partial_q$ in the momentum representation. The Fermi velocity of the two chains remains the same.

[Direct wave packet calculation](results/holes.csv) uses 12,288 grid, smooth tight momentum support, with initial center at 0. The centroid at $t=200$, units of distance grid. The center obtained by Fourier's evolution, multiplied by the weighted velocity and time, is less than $2.2\times10^{-11}$ in all 24 cases.

|Momentum half-width| $\lambda=+0.4$ | $\lambda=-0.4$ |
|---:|---:|---:|
| 0.15 | −37.978 | 237.720 |
| 0.08 | −38.397 | 238.324 |
| 0.04 | −38.522 | 238.504 |

The external time of both chains increases in the same direction. The cave is headed in reverse by color slant. This operation has a directional label with which particles are removed, which goes beyond even density observations in section I. Measuring energy removal between two models can also provide information.

## Three times, once with a local pulse, can be used to distinguish.

If it is difficult to prepare a momentum-selective hole, one can return to the same half-filled ground state and apply $U=e^{i\pi n_0}$ at the origin. At the same position, after having read the occupation probability with a known delay $t$. $X,Y$ Independence, both distributions of $|\cos q|$ when the dynamics are evenly ingested in the Burubian region. then

$$
n_0(t)=\frac12-
\mathbb E[\sin(t(X-Y))\sin(2\lambda t(X^2-Y^2))].
\tag{4}
$$

**Indication.** takes the average of the amplitude in the two conditions: occupied and unoccupied.
$A_\pm=\mathbb E e^{it(\pm X-2\lambda X^2)}$. Impulse in a single space is $I-2|0\rangle\langle0|$. After propagation, $C$ is equal to $n_0-1/2=(|A_-|^2-|A_+|^2)/2$. Express the square integral as two independent integrals and use trigonometric identities to obtain it.

**Conclusions.** For all $0<t<\pi$, type (4) the two sine-coms are almost everywhere with the same number $\lambda$. Only if $\lambda\ne0$ and $n_0-1/2$ have opposite signs. Further, in $0<t<\pi/2$,

$$
\frac{4t\sin t\cos t}{3\pi}
\ \le\ -\partial_\lambda n_0(t)\
\le\frac{4t^2}{3\pi}.
\tag{5}
$$

After differentiation, there is $2t(X^2-Y^2)\sin(t(X-Y))\cos(2\lambda t(X^2-Y^2))$. Bottom $\sin(tz)/z\ge\sin t$ and cosine is no less than $\cos t$, and upper $\sin(tz)/z\le t$ is used. Finally, $\mathbb E[(X^2-Y^2)(X-Y)]=2/(3\pi)$ is used. A single known delay probability is sufficient to invert the continuous parameters of this model family, with (5) providing an upper bound on the probability error.

For example, $t=1$, the forecasts are $[0.35174768,0.35174773]$ and $[0.64825227,0.64825232]$. **Cannot arbitrarily extrapolate early criteria.** at $\lambda=0.1,t=7$ is returned to $[0.51442723,0.51442773]$ and the early rules are used to select the wrong symbols. [Interval with integral truncation error](results/on_site.csv).

### A six-cell ring is a possible refutation.

Six hexagonal lattice points are occupied by three fermions, occupying $q=0,\pm\pi/3$. The probability that $X$ equals $1/2$ and 1 is equal to $2/3,1/3$. So, why?

$$
n_0(t)=\tfrac12-\tfrac49\sin(t/2)\sin(3\lambda t/2).
$$

Let the unit of energy be $E_0$, and let $t=\pi/3$ correspond to the experimental delay $\pi\hbar/(3E_0)$. Two groups prediction for

|Parameters| $n_0$ |
|---|---:|
| $+0.4$ | 0.369381055 |
| $-0.4$ | 0.630618945 |

[Complete three-body Hilbert space evolution](results/six.csv) verified these two items and the 14 item. If preparation is fully ideal with the door and each experiment is based on the same mechanism independent repetitions and readout binary result, with 1/2 as discrimination line, then the single misclassification probability of repeating the odd number of 77 is about 0.009626, and 75 is about 0.010438. This is [Finite binary summation](results/ideal_shots.csv), which is not counted for preparation, delayed, drift, misread or viewed multiple times. It is not the commitment to the sample size of real-world instruments.

The true verification requires the prior fixation of two candidate dispersion relations, calibration energy and pulse, confirmation of boundary transitions and particle number, and independent exclusion of any additional interactions, while preserving non-pulse and small phase reference points. If only linear density response is sufficient to distinguish between the two models, the first step should be to check the half-filled and particle-trihole relationship, nonlinear leakage, and preparation drift. If the ideal input conditions are verified experimentally and the quantity (4) exceeds the error band, then the free-chain description must be revised.

## Four. What constraints does this relationship impose?

- All reduced states and initial energy responses to phase perturbations are identical, even for even-order dynamic correlations in centrally concentrated densities. Therefore, any general predictor that relies solely on such input will err in at least one model direction when given a specified hole package.
- Pure quantum state geometry provides consistent predictions for low-energy velocities, but specific dynamical details are still required under finite wavelengths. This result clarifies the separation of information geometry and physical propagation at the observational level.
- Add a response that can exchange the sign of the particle-hole. The distinguishing feature is the physical content of the preparation and measurement. The inclusion of an aware observer does not enhance the predictive capability of the model.

[Why are only these two candidates remaining?](density-spectrum.md) · [From the local preparation, the entire chain is restored.](phase-pulses.md) · [Recover note](replication.md)
