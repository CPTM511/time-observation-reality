# What entropy and energy leave undetermined

First round of research brief · 2026, 12, 23, ·, theory and calculation, without passing external peer review

**There is a working local relationship, and there is a clearly identifiable failure condition.**, in a specific one-dimensional quantum field, the entanglement entropy and the distribution of material energy can predict the ease of distinguishing the two states after expanding the observation range. Return to the specific microscopic lattice points, the entropy and energy can be completely identical, and there are two possible answers. The information that is lost can be explained by ordinary physical phase and correlation. No consciousness participation in the collapse, extra spatial dimensions, or new fundamental laws.

## 1 made a forecast with a larger observational scope.

Imagine a small perturbation added to the same material. Two experimentalists respectively controlled one segment and the longer segment. Let the two individuals distinguish between "the state that has been disturbed" and "the original state." If independent samples can be repeatedly prepared and optimally measured, the quantum relative entropy D provides a rate of decay for the error that is exponential in the number of samples. This is the first assumption, which is to fix the ceiling of which is wrongly rejected, and the reference to the dynamic as the probability of acceptance. [Quantum Stein Theorem](https://arxiv.org/abs/quant-ph/9906090)

This does not guarantee that an existing instrument has recorded these information. If only the number of particles at the all-points were read, there would be no phase disturbance in this study. The same object can distinguish different contents depending on the available operations. No step involved human consciousness.

A conformal field theory with one spatial dimension and one temporal dimension, vacuum, infinite straight line, and fixed propagation speed of v. For local unitary perturbations, the interval entropy remains unchanged, and the quantum relative entropy equals the expected increment of the Hamiltonian's modulus. In the interval of length L, a narrow energy perturbation concentrated at x satisfies the point limit relation.

$$
\Theta_L(x)=\frac{\hbar D_L}{2\pi E}=\frac{x(L-x)}{vL}.
$$

E is the increased physical energy. For disturbances of finite width, the mean value is taken by integrating the energy density. Θ 's unit is time, and it provides the local time scale of the local flow corresponding to that state and region. The duration that the physical clock has moved and the subjective rate at which it appears to lapse require independent evidence. [Cardy and Tonni](https://arxiv.org/abs/1608.01283) · [Arias et al.](https://arxiv.org/abs/1611.08517) · [Martinetti and Rovelli](https://arxiv.org/abs/gr-qc/0212074)

Expand the interval from [0,L] to [0,B]. A=[0,x], M=[x,L], C=[L,B], c are the central denominator of the theory. Substitute the vacuum region entropy $S(l)=(c/3)\ln(l/\epsilon)+\mathrm{const}$ into the condition mutual information, and the short-distance constants cancel out.

$$
\frac{D_B}{D_L}=\frac{\Theta_B}{\Theta_L}
=\frac{L(B-x)}{B(L-x)}
=\exp\!\left[\frac{3}{c}\,I(A:C\mid M)\right].
$$

The right-hand side of the equation only uses the original static entropy. Left-side comparison of the state before and after the disturbance. This is a known theoretical deduction with explicit assumptions E3. For each region, combine the entropy $e^{3(S_x+S_{L-x}-S_L)/c}$ in energy-weighted manner, and take the ratio of the two intervals. The above constants cancel the requirements of a unified short-range convention. [Calabrese and Cardy](https://arxiv.org/abs/hep-th/0405152)

## 2: Use of a microscopic material model to determine when it fails.

The computational object is an infinite, half-filled free fermion chain. Only nearest-neighbor physical transitions are allowed. Lattice spacing, Fermi velocity, and the reduced Planck constant are all equal to 1. Alter the local phase so that the range accessible to the two experimenters increases from 128 to 256, with the pulse center located between the 64 and 65 grid positions. The table shows the phase and amplitude of the second-order response approaching zero. The result is E4.

|Disturbing|From entropy and known energy prediction|Directly calculated from the quantum state.|Relative deviation|
|---|---:|---:|---:|
|Smoothly distributed, half-width 16 grid| 1.514660 | 1.513818 | −0.05555% |
|Only changes to adjacent two squares| 1.500257 | 1.456097 | −2.94351% |

The first batch consists of 56 groups, and another high-precision algorithm verifies the small-sized 144 items with an absolute difference of $4.85\times10^{-18}$ or less. The larger system is calculated using a single algorithm with an error bound. Numerical verification confirms that the discrepancy exists in the specified model and cannot be attributed to natural measurement precision.

Second, write the forecast and then change the position. 120 is expanded to 180, with the center at 90, and the peak pulse deviation from geometric prediction is reversed to **+3.0445%**. The same centre was expanded to an 360 grid, with an ratio deviation of only **−0.00126%**, with two regions responding in absolute terms higher than prediction and **2.4341% and 2.4328%** respectively. The ratio appears to be accurate, possibly due to the cancellation of two deviations. The following must be accompanied by an absolute quantity and an ratio. [The existing long-range corrections in the microscopic model.](https://arxiv.org/abs/1703.08126) · [Continuing limit](https://arxiv.org/abs/1902.04474)

## 3 more stringent counterexample, any formula that only considers these inputs will encounter difficulty.

Eight lattice points are numbered from 0 to 7. Apply phase at 2 and 5. A sample is prepared for (+π/2,+π/2), and another for (+π/2,−π/2). These two preparations share the following common features.

- Each entire reduced state spectrum of each subinterval is identical, as the preparation employed only independent unitary transformations at each grid point.
- Every average energy increase associated with each adjacent physical bond is the same, as these bonds only observe the same phase difference cosine.
- Individual point measurements of particle numbers, even when all point measurement results are simultaneously saved, result in the same joint distribution.

The single particle association matrix with reference state is C, $h=\log[(I-C)C^{-1}]$. For the two methods described above, calculate the relative D with respect to **Common reference state**. The whole formula is...

$$
D(\phi)=-2\sum_{i<j}h_{ij}C_{ij}[1-\cos(\phi_i-\phi_j)].
$$

After subtraction, only one term remains.

$$
D_{\rm opposite signs}-D_{\rm same sign}=-4h_{25}C_{25}.
$$

Here $C_{25}=-1/(3\pi)$, calculates that $h_{25}$ falls between −0.119926 and −0.119924. Two variables, D, are equal to 13.928831 and 13.979729, with a difference of **−0.050898**, measured in natural logarithm units. Any single-valued forecaster that only receives the aforementioned common input has an absolute error of at least half the difference for at least one of the two states. The model is derived as E2, with non-zero matrix elements verified using interval arithmetic and 256 -dimensional many-body calculations. The control experiment will have a difference value of zero when the two points are set to 2, and becomes positive when set to 5.

The missing quantity can be identified. The ground state exhibits non-zero long-range correlations, and the long-range term exists in the Hamiltonian. The energy of nearest neighbor physics is retained only in the cosine of the phase difference. Record the sine component of the phase difference within the chain, and the relative phase can be restored sequentially throughout the chain. Only the initial input is allowed, and certain different preparations will leave the same record. If the observables are expanded, the ambiguity is eliminated. This does not involve superluminal signals.

## The impact on the total problem.

**H02, H08, and H17 have made partial progress.** Here is indeed a formula that connects matter, information, regional geometry, and a certain time scale. It requires a specific state, geometry, observation permissions, and scale. Microscopic counterexamples refute the attempt to unconditionally extrapolate this relationship. The research still needs to demonstrate which time scale can be consistent with an independent clock, why there is a history that can be experienced, and what certain physical systems are capable of experiencing.

**H01, H16, and H18 remain without direct evidence of addition.** Remove the new mechanism, and calculate the success and failure solely using ordinary quantum theory. No model from a single spatial dimension can account for the actual number of dimensions in the universe, the origin of consciousness, or the nature of the universe itself. The next step is to compare whether the same information allows for different spacetime and matter states, and to seek a mechanism that could break this equivalence in actual observation.

[The first design written down.](numerical-plan.md) · [Second design phase](extension-plan.md) · [Original table and independent re-calculation explanation](reproducibility.md) · [Research convention](../charter-v1.md)

[Complete derivation and limit conditions](microscopic-proof.md) · [Eight-legged proof of reasonableness](rational_witness.py)
