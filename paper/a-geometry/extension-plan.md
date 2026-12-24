# Extended test design

Shanghai time 2026 12 23 13 06 minutes. The following are exploratory predictions after the first round of 56 data, with the new parameters not yet calculated. The cross-validation with the same initial state and code shares a common assumption. No external registration.

### A Change only observation window

Use a perturbation with equal phase quadrature. Fix two adjacent grid points, enlarge L so that the ratio of x to L is fixed. Set $z=x(L-x)/L^2$, $z'=x(D-x)/D^2$. According to the asymptotic form of the long-range Hamiltonian and the positive coefficient series derived in this project, the limit of $R_K/R_x-1$ is expected to have the same sign as $z'-z$.

|Group| x/L | D/L |Projections|
|---|---|---|---|
|Aichi.| 3/4 | 3/2 |First, correct the deviation in the primary group of the first round.|
|A-di.| 3/4 | 3 |Zero, but the absolute deviation of the two regions is simultaneously positive.|
|A-three.| 2/3 | 2 |As above, swap the positions of the mirrors.|
|A-four.| 1/2 | 2 |Negative, used as a primary group calculation verification.|

The first three groups L take 24, 48, 72, 96, 120. There is a high-precision difficulty in retaining failure records. Add the original group of L=16 to 128. Store the original values and the deviation from the analytical limit line by line. Do not truncate the size or adjust the coefficient to meet the conclusion. The zero deviation of L is not guaranteed.

### The same amount of energy is injected using different methods.

Select two positions at a distance r≥2 apart within a chain and apply a local phase of magnitude π/2. Two phases have the same sign or opposite signs. Each input energy is the same for every physical key, and the entropy of each interval and the joint distribution of all particles are the same. Only two places in the phase difference change the real part of the cross-term in the energy of the modulated system. relative entropy difference between the expected relative common reference

$$
D_{\rm different}-D_{\rm same}=-4 h_{ij} C_{ij}.
$$

On a half-filled chain, r=2 is zero, r=3 is expected to be negative, and r=5 is expected to be positive. Use the same second-order perturbation limit as a contrast. Phase symbols or current values not included in static input can be detected during the two preparation processes if direct current reading is possible. To preserve this simple explanation.

L takes 8, 16, 24, 32, 64, 96, 128, 192, 256, r takes 2, 3, 5, i takes the lower of (L−1−r)/2. Another direct low-dimensional check on the Hilbert space of many-body systems, without using the single-particle relative entropy formula as a validation criterion. If the difference holds, only those propositions which are uniquely predicted by all interval entropy and local average energy contours can be excluded.

See [Eisler and Peschel](https://arxiv.org/abs/1703.08126) and [Eisler, Tonni and Peschel](https://arxiv.org/abs/1902.04474) for reference. The asymptotic prediction of A depends on the limit of the matrix elements at fixed distance. The finite-dimensional equation of B is not dependent on it.
