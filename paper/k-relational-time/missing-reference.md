# What remains observable without a reference?

Appendix K6 · H02, H03, H04, H08, H17 · E2, E4 · 2026 12 23

**An example that can be calculated to an integer.** has three forms of energy, denoted as 0, 1, and 60, each expressed in the same unit. The two candidate pure states have opposite signs in their high-energy components, and the same sign in all other components. With the ideal phase reference synchronized with the preparation source, one can distinguish clearly. Remove it, while allowing all conservation laws to be measured collectively, with no distinction at all within 59. The first 60 was different, with the best probability of success being about $8.24\times10^{-36}$ relative to the coin toss. Achieving 95% requires **6,809 copies**. These numbers represent the theoretical discriminant limit of quantum models, and have not been subjected to physical experimental verification.

There are two separable problems here. Which historical differences can be preserved in the common record? How much should be recorded to reliably distinguish that difference? The exact solutions and asymptotic solutions of these two problems are presented in the following class of finite systems.

## I Operational conditions

With $\hbar=1$, the spectrum $0,1,D$, and integer $D\ge 2$. Each of the N identical pure states is selected with equal probability.

$$
|\psi_\pm\rangle=\sqrt{a}|0\rangle+\sqrt b|1\rangle\pm\sqrt{d}|D\rangle,\qquad
 a+b+d=1,\quad a,b,d>0 .
$$

$p_D$ with lower case d. Each share shares the same unknown time translation, allowing for any joint measurement with total energy commute. Available states are equivalent to

$$
\Omega_N^\pm=\frac1{2\pi}\int_0^{2\pi}
 (e^{-itH}|\psi_\pm\rangle\langle\psi_\pm|e^{itH})^{\otimes N}\,dt .
$$

The same conclusion applies to a common phase uniform random variable with arbitrary measurement allowed. Two problems share the same optimal value, since the positive semidefinite projection of the difference of the average states is conserved. If arbitrary measurements are allowed and the common phase is taken as the reference, the average risk is bounded from below, and the optimal measurement is invariant with respect to each phase, hence this bound is achievable.

If the phases **Independence** are all uniform and random, the two candidate states obtained are both multiplicative products of the same diagonal state N, and the number of such cases is invalid. With an ideal external reference, the inner product of two pure states is $1-2d$, so $d=1/2$ is sufficient for one. The same physical state was used in both cases, while the difference lies in the allowed phase relationships for preservation and comparison.

## II. Exact Form and First Visibility

Expand each portion in energy basis. $H_D$ is the number of occurrences of D, K is the number of occurrences of 1, total energy $E=DH_D+K$. Let $(a,b,d)$ be independently drawn N times.

$$
q_e^j=\Pr(E=e,\ H_D\bmod 2=j),\qquad
 T_N=\tfrac12\|\Omega_N^+-\Omega_N^-\|_1.
$$

**Title K6.1**

$$
T_N=2\sum_e\sqrt{q_e^0 q_e^1},\qquad P_{\rm succ}=\tfrac12(1+T_N).
$$

In each energy block, two unnormalized vectors can be expressed as $u_e\pm v_e$. u collects even-order high-energy terms, v collects odd-order terms, and they are orthogonal. The squared norm is equal to the probability of each term. The difference in the density matrix has only two possible non-zero eigenvalues, $\pm2\|u_e\|\|v_e\|$. Select the positive or negative spectrum to realize the formula. Discarding a file is permissible, therefore $T_N$ does not decrease with N.

If $N<D$, the change of one high-energy count requires at least K modifications to D, it is not possible. If $N=D$, only a pair of energy D can meet on one side, both being 1, and on the other side there is D, while the rest are 0. So, why?

$$
T_D=2\sqrt{D a^{D-1}d\,b^D}
 \le 2^{1-D}(1-D^{-1})^{(D-1)/2}.
$$

The equality holds at $a=(D-1)/(2D), b=1/2, d=1/(2D)$, derived directly from the stationary points of the product or logarithm. Even if a specific selection of the most favorable habitats is allowed, the first mathematically visible difference would still decrease with the spectral width exponent.

This condition requires the source to provide an independent and homomorphic copy. Modification of preparation, directly given.
$(|1\rangle^{\otimes D}\pm|0\rangle^{\otimes(D-1)}|D\rangle)/\sqrt2$, the total energy is the same, and D units are sufficient for accurate discrimination. Removing coherence resources within the source will severely misrepresent the experimental requirements.

## III. From Linear Threshold to Quadratic Scale

Let $\phi_s$ be the central normal density of s, and define the density on the circumference of circle 2 and a function that is directly integrable.

$$
w_s(x)=\sum_{m\in\mathbb Z}\phi_s(x-2m),\qquad
 F(s)=\int_0^2\sqrt{w_s(x) w_s(x-1)}\,dx .
$$

**Theorem K6.2** takes $D\to\infty,\ N/D^2\to c\in(0,\infty)$. Allow the variable D to change, requiring $a\to a_*>0,\ b\to b_*>0,\ Nd\to\infty$. then

$$
T_N\ \longrightarrow\ F\!\left(\sqrt{c\,a_*b_* /(a_*+b_*)}\right).
$$

Fixed positive density, if $N/D^2\to0$ then $T_N\to0$, if $N/D^2\to\infty$ then $T_N\to1$.

**Proof** gives $H_D=h$, K obeys $\operatorname{Bin}(N-h,q)$, $q=b/(a+b)$. The mean total energy is $Nq+Bh$, where $B=D-q$. With B as the unit, the standard deviation condition tends toward $s=\sqrt{c\,a_*b_* /(a_*+b_*)}$ on a typical h. The probability of recording the high energy count is $\pi_h$, with extra-block zero. And...

$$
\sum_{e\in\mathbb Z}\left|q_e^j-\sum_{h\equiv j\ (2)}
 \frac{\pi_h}{B}\phi_s\big((e-Nq)/B-h\big)\right|=o(1).
$$

For error control, the $|h-Nd|\le N^{2/3}$ is given a prior limit, and the external mass disappears in the chebby-shef variant. The interval $N-h$ is of the same order as N, and q has a positive distance from both 0 and 1. Within M standard deviations, the Sterling expansion gives the binomial point mass as the product of the Gaussian point density, grid width, and $1+O_M((N-h)^{-1/2})$, for consistency within the interval h. The external two-term total mass is at most $M^{-2}$, and the Gaussian tail can be arbitrarily small. Take N large, then M large, and the variation of fixed width s is controlled by the continuity of the Gaussian density $L^1$. This simultaneously handles non-integer centers and terms beyond the original support.

Split e into $(e-Nq)/B=2n+x,\ 0\le x<2$. The summation is performed using $h=2n+\ell$. For fixed $\ell$, replace $\pi_{2n+\ell}$ with $\pi_{2n}$, because

$$
\sum_n|\pi_{2n+\ell}-\pi_{2n}|
 \le 2|\ell|\max_h\pi_h=o(1).
$$

This involves the unimodal nature of the binomial probability and $Nd(1-d)\to\infty$. Each Gaussian mass has a consistent upper bound, and the total error of $|\ell|>M$ is controlled by summable Gaussian tails. Two probability distributions are respectively designated as $\pi_{2n}w_s(x)/B$ and $\pi_{2n}w_s(x-1)/B$ in the sense of $\ell^1$. Squared by
$\|\sqrt u-\sqrt v\|_2^2\le\|u-v\|_1$
The inner product error is also zero. Each grid spacing $1/B$, the Riemann sum of the integral is consistent with the starting offset, and $2\sum_n\pi_{2n}=1+(1-2d)^N\to1$. Reverting to K6.1.

Increasing s is equivalent to continuing the convolution on the circle with a strictly positive kernel. Cauchy inequality Increases the overlap integral above by equals in two densities. When s is finite and the first Fourier coefficient is opposite in sign and non-zero, it strictly increases. s tends to zero, and two probability concentrations are concentrated at different points, F tends to zero. s tends to infinity, and the non-zero Fourier terms vanish, F tends to one. The fixed endpoint of the N endpoint is constrained by monotonicity. When a sub- N is passed down to the negative $\pi/D$ without affecting the mean, the high energy symbol is offset. Get it from an average of two pure state above the border

$$
T_N\le\sqrt{1-\big[1-4b(1-b)\sin^2(\pi/(2D))\big]^N}.
$$

It approaches zero uniformly for all occupied areas at time $N=o(D^2)$. Proof.

**Mechanisms.** The two types of record differ from a high energy sub, and the centre of the low-energy count is staggered to approximately D. The intrinsic counting rate itself is limited to approximately $\sqrt N$. Only when these two classes of events have very little overlap do conservation measurements have little opportunity to compare their signs. Square scale arises from this quantifiable resolution limit.

## Four: Allocating more budget to high-energy components may further complicate the distinction.

**Theorem K6.3** allows three population s to be arbitrarily optimized with D on a square scale of K6.2 with the best $T_N$ to $F(\sqrt c/2)$. If the desired external reference is forced, it can be best distinguished in one, i. e. $d=1/2$, the best value is $F(\sqrt{c/8})$.

$b_r=\Pr(K\equiv r\bmod 2D)$, and $x_r,y_r$ indicates the $H_D$ as a random and odd mass. Note that E and K model $2D$ are identical and D differ in these two categories. K6.1 Group e as residual, then merge r and $r+D$ and double Cauchy inequality

$$
T_N\le 2\sum_{r=0}^{2D-1}\sqrt{x_r y_{r+D}}
 \le\sum_{r=0}^{2D-1}\sqrt{b_r b_{r+D}} .
$$

The subscript is taken modulo $2D$. $K\sim\operatorname{Bin}(N,b)$ now. Take any convergent subsequence $b\to b_*$. If the limit is at a point, and the same local Gaussian approximation is summed over $2D$, scaled by D, then a natural upper bound $F(\sqrt{c b_*(1-b_*)})$ is obtained. Specifically, compression occurs under $\ell^1$, and the central integral is only affected by the shift in the integration start. If $b_*=0,1$, then the pure state distance bound is zero. Thus, the upper bound is at most $F(\sqrt c/2)$. $b=1/2,\ d=1/(2D)$ has $Nd\to\infty$, and K6.2 reaches the boundary.

Fix $d=1/2$, and let $ab/(a+b)\le1/8$ be the boundary, and take $a=b=1/4$ to achieve. The boundary of $a\to0$ must be excluded. $\pi/(D-1)$ is first flattened to negative state, aligning 1 and D with relative phase. At this moment, the pure state distance boundary is replaced by a for b and $D-1$ for D, and it approaches zero. Proof.

The limits of any $1/2<y<1$, threshold fractions divided by $D^2$ can be determined only by $F(s)=2y-1$, as the limit curves have been strictly increased and the maximum value of the limited N has not been reduced. The table presents the numerical integration and root-finding results.

|Bouguet scheme|75%|90%|95%|99%|
|---|---:|---:|---:|---:|
|Orthogonal optimal limit with reference.| 0.77249 | 1.40908 | 1.92268 | 3.18293 |
|Three equal parts.| 0.57937 | 1.05681 | 1.44201 | 2.38720 |
|population Optimal limit of freedom| 0.38625 | 0.70454 | 0.96134 | 1.59147 |

The high-energy term in the last line can approach zero, but d cannot be directly set to zero. d is zero when the two candidates are identical. Limiting order is crucial. At times D=144 and N=20,736, the above rare high-energy scheme is employed, providing a success rate of approximately 95.4832%. At the time of taking $a=b=1/4$, there is approximately 82.2872%. This is a design difference that can be independently verified in the table.

## Five. Credibility and Verifiability

Take $a=b=1/4,d=1/2$. $A_e^\pm$ is the $(1+x\pm 2x^D)^N$ e coefficient. then

$$
q_e^{0,1}=(A_e^+\pm A_e^-)/(2\cdot4^N).
$$

The polynomial differential provides a recurrence relation, with negative indices taken as zero, and the constant term is 1.

$$
eA_e^\pm=(N+1-e)A_{e-1}^\pm\ \pm\ 2\big(D(N+1)-e\big)A_{e-D}^\pm .
$$

The coefficient is divided, symbols, total mass and end item by item, calculated in integer. Multiply two probabilities to the bottom of $2^{182}$, using the geometric average of integer and the upper integer, and matching the integer openings, to the upper and lower limits of the success rate. 40 checkpoints inspected 80 adjacent sides on each side. Case D=60 at 95% when N=6808 is 0.949993974313, and when N=6809 is 0.950012589332, the interval width is less than $1.34\times10^{-49}$, and the listed decimals are rounded.

| D |75% of the first number|90%|95%|99%|
|---:|---:|---:|---:|---:|
| 2 | 3 | 5 | 7 | 10 |
| 3 | 7 | 11 | 14 | 23 |
| 8 | 45 | 81 | 110 | 182 |
| 20 | 295 | 538 | 733 | 1,213 |
| 60 | 2,737 | 4,990 | 6,809 | 11,271 |

Without simplifying the small system, perform 60 term testing using discrete phase averaging and complete matrix diagonalization within an absolute maximum difference of $2.32\times10^{-15}$. The square scale is used to 105 group parameters, D=144 15 group with trace distance of their respective limit functions with a maximum deviation of about 0.00391. Finite grid points are subject to deviation, and the integer threshold remains determined by item-by-item calculation. See [Reproduction Note](reproducibility.md).

**Feasible small-scale experiments.** starts at D=2. Unselected symbols, compare N=1, 2, and 3. N=2: energy, 2: block, $|11\rangle$: equal amplitude and difference, $(|02\rangle+|20\rangle)/\sqrt2$: other blocks, random guess. Prediction success rate 0.625. N=3 is read out in the positive and negative spectral domains as described, predicting approximately 0.753. The random phase and independent random phases are applied in sequence, with the latter being 0.5. Independently calibrate the reference, energy level discrepancies, the relevance of each sample, and whether labels can be read from unrelated channels. Below the optimal resolution may be due to poor measurement. If, after these controls, the result is still significantly higher than the decision bound, then it constitutes a counterexample to the model.

## VI. The scope of this study has been investigated.

[Hiai, Mosonyi and Hayashi](https://arxiv.org/abs/0904.0704) has investigated invariant hypothesis tests and asymptotic error exponents, and 6.5 involves two pure states under circular symmetry. [Skotiniotis, Dür and Sekatski](https://arxiv.org/abs/1705.07053) provides the square scale required for distinguishing macroscopic superposition and mixture, and discusses multiple interacting reference devices. The square law itself is not considered as the original contribution of this study. The specific problem that is attempted here is that three energy level **Positive or negative pure state** copies cross-reference the first visible value, the entire critical curve, the maximum constant for two population constraints and the integer certificate when no external device is available. The non-finalized exclusive ownership right proof.

Remove any additional high-dimensional mechanisms, consciousness intervention, or assumptions of a universe without time, and all numerical results derived from ordinary quantum mechanics are already given. This supports the distinction of different observational permissions for the same physical state. It cannot infer the nature of the experience, nor can it distinguish between the actual static state of the entire universe and the external time origin unknown. The next section [What is the phase relationship restored to?](phase-recovery.md) extends the distinction between positive and negative to the recovery of the entire state vector.
