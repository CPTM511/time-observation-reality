# How uniform can a clock remain while a quantum state writes a classical record?

**Research note 1 · 24 December 2026 · v0.2.0-alpha.1**

[Question 2](https://github.com/CPTM511/time-observation-reality/issues/2) · [Calculation](../experiments/clock_frontier.py) · [Numerical enclosures](../experiments/clock_frontier.json) · [Status](../STATUS.md)

A proposed link between clock rates and volume faces two different tests. The first asks whether a quantum state can set an average clock rate directly. The second asks how uniform the rates can be if each trial yields a whole classical volume profile, and the clock responds to that profile.

**Result.** The direct branch rule fails a no-signalling test. For a single qubit writing a normalized profile under standard measurement rules, we give the exact maximum of a clock-rate moment ratio, including a lower bound on local volume. At contrast 0.4, retention 0.4 and a volume floor of 0.5 in four dimensions, a ratio of 0.965 would pass the earlier necessary inequality and violate the sharp one. This is a possible discriminating result. No observation is claimed.

The project’s local study of 24 December, *Can a quantum clock determine its own spacetime?*, was outside the v0.1.2 archive. Its single-point argument and the weaker inequality in its Proposition 6 are derived below. The new step is the sharp optimization over **all** outcome mixtures. This note does not incorporate the other sections of that study.

## 1. Operational assumptions

In the conformal model of [H.2](../appendix/H/2.md), a material metric equal to $A^2 g$ multiplies proper time on the same timelike tangent by $A$ and the spacetime volume element by $Z=A^d$. Assume integer spacetime dimension $d\ge2$ and put $p=1/d$. Every rate is a dimensionless comparison to an independently specified reference. A common change of units is unobservable.

The question reverses the direction of explanation in [H.3](../appendix/H/3.md). Instead of a known source preparing both a wave and the clocks, the only preparation-dependent input to the apparatus is **one qubit**. Its state is $\rho=(I+\boldsymbol r\cdot\boldsymbol\sigma)/2$. Auxiliary systems, controls and randomness start independent of the preparation. A local quantum instrument produces a classical outcome $\omega$ and may return a quantum system. No trials are dropped. For the profile test it must commit to a whole integrable curve before the queried direction and sign are disclosed.

Use $\langle f\rangle=\int_0^{2\pi} f(u)\,du/(2\pi)$ and $\boldsymbol n_u=(\cos u,\sin u,0)$. Require, on every trial,

$$
Z_\omega(u)\ge b,\qquad 0\le b<1,\qquad \langle Z_\omega\rangle=1,\qquad A_\omega=Z_\omega^p .
$$

If $b=0$, zero values are allowed mathematically. A nonsingular metric needs strict positivity. The optimizing profiles at interior parameter values are strictly positive. No upper cap, gradient bound or dynamical field equation is imposed. The angle is a reference coordinate for sampling. Weighting by physical volume or sampling along a moving trajectory changes the problem.

## 2. Remote preparations and clock bias

**E2 under the stated branch rule.** At one position let $F$ have eigenstates $|0\rangle,|1\rangle$ with eigenvalues $0<l<h$. Suppose each pure branch produces a clock reading of mean $\langle F\rangle^p$. Prepare the bipartite state

$$
\sqrt{1-q}|00\rangle+\sqrt q|11\rangle,\qquad 0<q<1 .
$$

A remote measurement in the computational basis prepares the two eigenstates with weights $1-q,q$. A measurement in the plus/minus basis prepares the equal mixture of $\sqrt{1-q}|0\rangle\pm\sqrt q|1\rangle$. Both give the same reduced state. Applying the proposed rule to each branch and then averaging predicts two different **unconditional** means,

$$
(1-q)l^p+qh^p < ((1-q)l+qh)^p .
$$

At $l=0.5,h=1.5,q=0.5,d=4$ the difference is 0.026210833 in reference-rate units. Standard instruments give identical unconditional outcome laws, since every event probability is linear in the reduced state. The discrepancy is a contradiction for the branch rule under ordinary remote preparation and mixture assumptions. A rule defined only on the unsplit reduced state evades this specific comparison but must address the affine statistics of local mixtures. See [Q27](../evidence/sources/Q.md#q27), [U78](../evidence/sources/U.md#u78) and [U79](../evidence/sources/U.md#u79).

The minimum uniform bias for approximating the nonlinear mean with an ordinary instrument, with no retention requirement or upper readout cap, is also exact. Let $m=(h^p-l^p)/(h-l)$ and $x_*=(p/m)^{1/(1-p)}$. Restrict to mixtures of eigenstates. Any affine estimate within error $e$ at the endpoints lies at most $e$ above their chord. At the maximum gap, where the derivative is $m$, this implies

$$
e\ge e_*=\tfrac12[x_*^p-l^p-m(x_*-l)] .
$$

Measuring $F$ and adding $e_*$ to each endpoint rate attains equality for all input states. Here $e_*\simeq0.013422157$. Estimating the mean over many copies and then taking a root is a different task.

## 3. The sharp profile bound

Now take the root **after a classical profile is recorded on each trial**. Denote the outcome law at $I/2$ by $\mu$. Define three observables.

* The contrast $\lambda$ is the absolute value of half the uniform angular average of $\mathbb E_{+\boldsymbol n_u}Z(u)-\mathbb E_{-\boldsymbol n_u}Z(u)$. The signs describe antipodal inputs.
* The retention requirement is $\max(0,2F_e-1)\ge R$, where $0\le R\le1$. Feed half of a maximally entangled pair through the same instrument. $F_e$ is the recovered pair’s overlap probability with its initial state after deterministic recovery, which may use the outcome. A demonstrated recovery suffices for a lower bound. $R=0$ removes this requirement.
* The clock ratio is $\chi=\mathbb E_\mu\langle A\rangle/(\mathbb E_\mu\langle A^d\rangle)^{1/d}=\mathbb E_\mu\langle Z^p\rangle$. A fixed calibration factor cancels. Normalizing each experimental trial afterward would change the test.

**Theorem (E2).** For $\lambda>0$, feasibility requires and suffices that $R<1$ and $s=\lambda/\sqrt{1-R^2}<1-b$. Put $k=1/(1-p)$. There is a unique $a>t>0$ such that

$$
Y(u)=\max\{b,(a-t\cos u)^{-k}\},\qquad
\langle Y\rangle=1,\qquad \langle Y\cos u\rangle=s .
$$

The maximum is $\boxed{\chi_{\max}=\langle Y^p\rangle}$. The same value is attainable if the entire mean profile must equal $1+\lambda\boldsymbol r\cdot\boldsymbol n_u$. For zero contrast the identity channel and constant profile give $\chi=1$ even at $R=1$.

### Step 1. Reduce the instrument to a moment constraint

Relative to $\mu$, the effect density has trace two and can be written $E_\omega=I+\boldsymbol m_\omega\cdot\boldsymbol\sigma$, with $|\boldsymbol m_\omega|\le1$. Put $\boldsymbol z_\omega=\langle Z_\omega\boldsymbol n_u\rangle$ and $v_\omega=|\boldsymbol z_\omega|$. Integrating over inputs gives $\lambda=|\mathbb E_\mu\,\boldsymbol z\cdot\boldsymbol m|$. Each $v<1-b$ because a positive mass of an integrable function cannot be supported on one angle.

Include recovery in qubit Kraus densities $K_{\omega j}$ with $\sum_j K^\dagger K=E_\omega$. The maximally entangled overlap gives $4F_e=\mathbb E_\mu\sum_j|\operatorname{tr}K_{\omega j}|^2$. By the singular-value trace bound,

$$
|\operatorname{tr}K|^2\le\operatorname{tr}(K^\dagger K)+2|\det K|,\qquad
\sum_j|\det K_{\omega j}|\le\sqrt{\det E_\omega}.
$$

For the second inequality, conjugate a pair of positive matrices by the inverse square root of the first. For the two eigenvalues $x,y$ of the transformed second matrix the claim reduces to $\sqrt{(1+x)(1+y)}\ge1+\sqrt{xy}$. Iterate and use continuity for singular matrices and limits of sums. Therefore

$$
R\le\mathbb E_\mu\sqrt{1-|\boldsymbol m|^2},\qquad
\lambda^2\le(1-R^2)\mathbb E_\mu v^2 .
$$

Here the second inequality uses Cauchy–Schwarz twice. It explains why optimizing at the mean of $v$ alone would miss outcome mixtures.

For comparison, rotate each profile so $v=\langle Z\cos u\rangle$. Cauchy–Schwarz gives $\langle\sqrt Z\rangle^2\le (1-xv)/\sqrt{1-x^2}$ for $0\le x<1$, using the circular mean of $(1-x\cos u)^{-1}$ from the tangent half-angle substitution. Setting $x=v$ and applying concavity first to the power $2p$ and then to $(1-v^2)^{p/2}$ as a function of $v^2$ gives the earlier bound $\chi\le(1-s^2)^{p/2}$.

### Step 2. Optimize one profile

Write $c=\cos u$. For fixed $t\ge0$ choose $a>t$ so $Y_t=\max\{b,(a-tc)^{-k}\}$ has mean one. As $a$ decreases to $t$ the integral diverges near zero. As $a$ increases it falls to $b$, strictly until the floor covers the circle. Thus $a$ exists uniquely. At $t=0$, $a=1$.

For each $c$, this profile maximizes $y^p-p(a-tc)y$ over $y\ge b$ by strict concavity. It therefore maximizes $\langle Z^p\rangle$ at its mass and cosine moment $v(t)=\langle cY_t\rangle$. Write $F(v(t))=\langle Y_t^p\rangle$.

On the active set $Y_t>b$ let $W=(a-tc)^{-k-1}$, and set $W=0$ elsewhere. Differentiation of the mass and moment, then integration by parts around the circle, give

$$
a'=\bar c=\frac{\langle Wc\rangle}{\langle W\rangle},\qquad
v'=k\langle W(c-\bar c)^2\rangle>0,\qquad
v=kt\langle W(1-c^2)\rangle .
$$

The last identity integrates the derivative of $Y_t\sin u$. On compact parameter intervals $a-t$ stays positive, and the moving floor produces no jump in $Y_t$. These derivatives follow by dominated differentiation, including at first contact where the equality set is null. As $t$ grows, $Y_t-b$ vanishes uniformly away from $u=0$ since $a-tc\ge t(1-c)$. Its mass stays $1-b$. Hence the range of $v$ is $[0,1-b)$. On the active set $pY_t^{p-1}=p(a-tc)$, so differentiation gives $F'(v)=-pt$.

### Step 3. Why mixing cannot help

We need $F(\sqrt x)$ concave. Its derivative is $-pt/(2v)$, so it suffices to prove $tv'\le v$. By Step 2 this amounts to

$$
\langle W(c-\bar c)^2\rangle\le\langle W(1-c^2)\rangle .
$$

**Without clipping.** For the full weight $(a-t\cos u)^{-k-1}$ let $C_j$ be its cosine moments. The inequality is $C_0C_2\le C_1^2$. Factor $a-t\cos u$ as a positive constant times $(1-r e^{iu})(1-r e^{-iu})$ with $r=t/(a+\sqrt{a^2-t^2})$. The Fourier coefficients of the weight are proportional to the convolution of a sequence with its reflection. The sequence has $b_0=1$, $b_j=0$ for negative indices and

$$
b_{j+1}/b_j=r(j+k+1)/(j+1)\quad(j\ge0).
$$

These ratios decrease. For clarity, any nonnegative sequence with interval support and decreasing successive ratios gives a Toeplitz matrix $(b_{i-j})$ with nonnegative ordered two-by-two minors. Each minor compares a product at two inner indices with a product at two outer indices of equal index sum. The ratio property gives the sign, including zeros outside the support. Reflection transposes the matrix. Matrix multiplication convolves the sequences and the two-by-two Cauchy–Binet expansion preserves nonnegativity. Truncate the intermediate indices and pass to the limit by absolute convergence. Consecutive minors give the desired inequality. At $t=0$ it follows by symmetry.

**With clipping.** The active set restricts $c$ to $c>h$ for some cutoff. For a partial arc let $-1<h<1$ and set

$$
w(c)=(a-tc)^{-k-1},\qquad f(c)=w(c)/\sqrt{1-c^2},\qquad
M(h)=\int_h^1 f(c)\,dc,\qquad m(h)=M(h)^{-1}\int_h^1 cf(c)\,dc .
$$

Keep $a,t$ fixed as the cutoff varies. Up to a positive constant the difference to be bounded is

$$
D(h)=\int_h^1[(c-m(h))^2-(1-c^2)] f(c)\,dc .
$$

The derivative of the centering term integrates to zero. Thus $D'=f(h)[1-h^2-(m-h)^2]$. At the left endpoint $D(-1)\le0$ by the full-circle proof. At the right endpoint $D(1)=0$ by continuity. For $h\ge0$, $m-h\le1-h\le\sqrt{1-h^2}$, so $D'\ge0$.

For $h<0$ let $g=m-h-\sqrt{1-h^2}$. At any zero of $g$,

$$
m'=\frac{f(h)(m-h)}{M(h)}=\frac{w(h)}{M(h)}
\le\frac1{\arccos h}<1,\qquad
g'=m'-1+\frac{h}{\sqrt{1-h^2}}<0 .
$$

The inequality uses monotonicity of $w$. Since $g$ starts positive at $-1$ and is negative at zero, it crosses exactly once, downward. Thus $D$ first decreases and then increases. Both endpoint values are nonpositive. This proves the clipped inequality and the required concavity, extended to zero by continuity.

Now apply Jensen and the instrument bound,

$$
\chi\le\mathbb E_\mu F(v)\le F\!\left(\sqrt{\mathbb E_\mu v^2}\right)\le F(s).
$$

### Step 4. Attainment

Take a uniform reference measure on $\phi$ with effect density $I+\sqrt{1-R^2}\boldsymbol n_\phi\cdot\boldsymbol\sigma$. Its integral is the identity. Use its positive square root as the Kraus density and output $Y(u-\phi)$. The uncorrected Bell overlap is $(1+R)/2$, already optimal for these effects by Step 1. The conditional density of $\phi$ is $1+\sqrt{1-R^2}\boldsymbol r\cdot\boldsymbol n_\phi$. Convolution with the even profile keeps just the constant and first harmonic, giving exactly the required mean at every angle. The instrument attains $F(s)$. This is an existence result for a continuous outcome space.

## 4. Numerical checks and a falsifiable difference

**E4 with numerical enclosures.** The inputs are synthetic. Each row assumes a single qubit, normalized profiles and the indicated dimension. The earlier column is a rounded comparison, while the final column gives outward bounds.

| Dimension | Floor | Contrast | Retention | Earlier ceiling | Sharp maximum enclosed |
|---:|---:|---:|---:|---:|---:|
| 2 | 0 | 0.40 | 0.40 | 0.94854384 | 0.94854382–0.94854385 |
| 4 | 0 | 0.40 | 0.40 | 0.97393215 | 0.96090353–0.96090356 |
| 4 | 0.5 | 0.40 | 0 | 0.97844160 | 0.96661046–0.96661050 |
| 4 | 0.5 | 0.40 | 0.40 | 0.97393215 | **0.95688891–0.95688894** |
| 4 | 0.5 | 0.49 | 0 | 0.96626123 | 0.92089414–0.92089419 |
| 4 | 0.5 | 0.18 | 0.80 | 0.98828038 | 0.98242103–0.98242106 |
| 8 | 0.5 | 0.40 | 0.40 | 0.98688001 | 0.97499365–0.97499368 |

At $d=2,b=0$ the earlier inequality is sharp. The normalized profile proportional to $(1-s\cos u)^{-2}$ has first moment $s$ by differentiation of the half-angle integral and saturates Cauchy–Schwarz. At $d=4$ the gap persists even without a floor. With the floor fixed at 0.5, dropping the retention guarantee alone raises the ceiling above 0.965. An experiment testing that value needs an independent retention check.

### How the enclosures work

Run `python experiments/clock_frontier.py` in the [pinned environment](../REPRODUCING.md). The [source](../experiments/clock_frontier.py) uses a floating-point fit on 16,384 midpoints only to propose $a-t,t$. It then treats the proposed decimals as fixed inputs to 128-bit Arb arithmetic. The fit need not solve either moment equation exactly.

* **Upper bound.** For any proposed $a>t>0$, define $G(c)=\sup_{y\ge b}[y^p-p(a-tc)y]$. Step 2 gives its maximizer. As a supremum of affine functions, $G$ is convex. Join its endpoint values by a chord on each cosine interval resulting from 8,192 equal angular bins on $[0,\pi]$. The exact mean cosine on $[l,h]$ is $(\sin h-\sin l)/(h-l)$. The chord at that mean bounds the cell average of $G$ from above. Add $p(a-ts)$ to the overall mean of these chord values to bound $F(s)$.
* **Lower bound.** On each bin take the optimizer at the mean cosine and reflect the resulting steps about zero. Rescale the excess above $b$ to mass $1-b$. If its moment is high, mix with the constant profile. If low, mix with a profile placing the entire excess uniformly on $|u|\le\pi/16$. Its first moment is $(1-b)16\sin(\pi/16)/\pi$, checked to exceed the target when used. The mixing weight is the ratio of the required moment change to the available change. These identities give exact normalization and moment, and the program checks interval consistency and strict feasibility of the mixing weight. Evaluating the mean of the resulting powers gives an achievable lower bound.
* **Stress tests.** The program checks 175 combinations of dimension, concentration and cutoff by Gauss–Legendre quadrature. It also constructs 64 qubit effects and their square roots, checks completeness and Bell overlap, and compares unconditional probabilities from both remote ensembles at three mixture weights. These finite checks supplement the proof. They do not turn a 64-outcome device into the continuous optimal instrument.

### What would change the conclusion?

A proposed test should lock the reference scale, independently measure rates and volume, randomize antipodal preparations and interleave entanglement checks with identical instrument settings. Retain every trial. Use simultaneous lower confidence limits on contrast, recovered retention and the clock ratio, with a justified lower floor. The upper bound decreases as each of the first two requirements or the floor rises. A lower limit on the clock ratio above that conservative upper bound would reject the assumptions jointly. Without a cap or tail control on the profile and a bound on angular discretization error, a finite grid alone cannot certify the continuous test. This is a design criterion. No apparatus data have been collected.

**A counterexample when the preparation leaks.** Let the source send its Bloch vector label on a separate wire. The device can pass the qubit through unchanged and output $1+0.4\boldsymbol r\cdot\boldsymbol n_u$. For Bell trials let the source supply the zero label. Then $R=1$, the floor 0.5 is respected and the contrast is 0.4, impossible under the single-input theorem. This is an explicit change of the available information. The same reduced input can now arrive with different metadata.

**Remove the geometric mechanism.** A classical controller can generate the entire display from the same instrument record, including a synthetic clock trace obtained by taking the fourth root. All display statistics survive. If the observed count profile reflects efficiency alone, an independent material clock can instead stay uniform with $\chi=1$. The assumed link $A^d=Z$ then fails. Compare [H.35](../appendix/H/35.md) and [the independent clock test](https://github.com/CPTM511/time-observation-reality/issues/1). The distinction requires a physical clock external to the computation.

## 5. Relation to prior work and the larger question

| Comparison | What transfers and what changes |
|---|---|
| [Hybrid feedback](../evidence/sources/U.md#u81) and [diffusion versus decoherence](../evidence/sources/U.md#u82) | A classical record can carry quantum measurement noise. Here there is a single use and a spatial moment, without a stochastic gravitational evolution law. No diffusion coefficient is inferred. |
| [Fidelity balance](../evidence/sources/U.md#u83) and [square-root measurements](../evidence/sources/T.md#t74) | The trace argument and the use of a least-disturbing implementation have precedents. We impose a specific Bell recovery score and first angular moment, rather than a mean state-estimation score. |
| [Joint qubit measurements](../evidence/sources/U.md#u84) | One classical record supplies many readouts. Here the outputs are nonnegative normalized functions with a floor. Universal visibility thresholds for noisy qubit POVMs do not specify their rate moments. |
| [Spherical uncertainty](../evidence/sources/U.md#u86) and [quantum rotors](../evidence/sources/U.md#u88) | Angular localization is relevant, but the output here is a classical profile on a circle. There is no bound on angular momentum or gradient energy, and the proof does not cover a sphere. |
| [Circular densities](../evidence/sources/U.md#u93) and [log-concave convolution](../evidence/sources/U.md#u94) | Before clipping the optimizing profile belongs to the Jones–Pewsey family with $\psi=-1/k$ and $\tanh(\kappa/k)=t/a$. The convolution step uses a classical preservation property. The cutoff and the curvature in squared first moment are the steps needed to optimize over mixtures here. |

The proposed contribution is the combination of the sharp profile bound, its attaining instrument and a test separating it from the weaker ceiling. We make no priority claim. The derivation and internal numerical checks reach L8 in the [charter](../paper/charter-v1.md). Independent proof review, experimental validation and a systematic novelty search remain open.

**Mathematical structure.** One relation now connects information extracted from a phase, disturbance of an entangled input, spatial volume and the uniformity of elapsed time under an explicit response law. **Physical mechanism.** The response law remains an assumption. The construction alone cannot make a quantum state the source of a real metric. **Ontology and experience.** An unattended device implements the mathematics. Neither the selection of a unique outcome nor the origin of experience follows from the bound.
