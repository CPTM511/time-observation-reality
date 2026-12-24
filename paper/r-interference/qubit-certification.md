# R9 · Certifying the same qubit across settings

**Restricted affirmation.** Assuming a standard quantum frame, the path C is a credible two-level system, and the methods of dimension, initial state and internal readings of M are unknown. Measuring the average value of path X, the combined frequency of paths Z with two binary read modes, and proving that there exists a logical quantum bit in M that is separable into a pure entangled state at a definite extremum is possible. If another measurement direction is made and the four values reach a joint extremum, then the measurement result must be the same logical qubit on the state prepared. An error bound is given for deviations from the extremum.

"The 'same' here refers to a common quantum degree of freedom that is statistically verifiable." It can be encoded in many particles, and even realized through physically distinct media. The conclusion does not determine a spatial position or a unique internal evolution of the device.

## 1 scoring and upper bound

Use [R8 's path and marker](separate-carriers.md), and denote the binary labeling as $B_i=2M_i-I$, with $M_i$ representing the light-on effect. Decree

$$
v=\langle X_C\rangle,\quad b=1-s-e=-\tfrac12\langle B_1+B_2\rangle,\quad
 d=s-e=\tfrac12\langle Z_C(B_1-B_2)\rangle .
$$

Given $0<z<f<1$, define

$$
h=\frac{(1-f^2)z}{f^2-z^2},\qquad
 c=\frac{f\sqrt{(1-f^2)(1-z^2)}}{f^2-z^2},\qquad
 \Lambda=\frac{f(1-z^2)}{f^2-z^2},\qquad O=v+h b+c d .
$$

$O\le\Lambda$ Target state and marked read method are as follows:

$$
|\tau_f\rangle=\sqrt{\frac{1+f}{2}}|X+\rangle_C|0\rangle_m+
                  \sqrt{\frac{1-f}{2}}|X-\rangle_C|1\rangle_m,\qquad
 B_{1,2}^*=-z Z_m\pm\sqrt{1-z^2}X_m.
$$

Here $m$ is the qubit to be extracted, Z eigenstate to be recorded as 0 and 1. The target state is $v=f,\ b=fz,\ d=\sqrt{(1-f^2)(1-z^2)}$, and it directly reaches the upper limit.

**A common group of items.** $f=1/\sqrt2,\ z=1/\sqrt3,\ h=\sqrt3,\ c=\sqrt6,\ \Lambda=2\sqrt2$. Introduce the binary readings $N$ and $D=\langle Z_C N\rangle$ on the mark. X and Z oppose $v+D\le\sqrt2$. So...

$$
W=2v+D+\sqrt3 b+\sqrt6 d=O+(v+D)\le3\sqrt2 .
$$

The state $N=X_m$ is taken. If $N$ can jointly obtain the two lights, then [R8](separate-carriers.md) has a lower upper limit 4.

## 2 has an error, how much can it authenticate?

Set $\epsilon=\Lambda-O$. There exist isometries that act only on the marked side, denoted by $m\otimes K$, such that the extracted state satisfies **Target projection probability**.

$$
\boxed{\quad \langle\tau_f|\rho_{Cm}|\tau_f\rangle
       \ge 1-K_0\epsilon,\qquad
 K_0=\max\left\{\frac{\Lambda+\sqrt{1+c^2}}{hz},\frac f{1-z}\right\}.\quad}
$$

The lower bound is zero when the probability is negative. The fidelity is defined as the overlap probability of a pure state, and the square of the root fidelity with R1. Common group $K_0=2\sqrt2+\sqrt7=5.474178\ldots$. It may be conservatively replaced by $\epsilon$ of the group with $3\sqrt2-W$.

Pure the original state together with all other degrees of freedom, denoted as $|\Psi\rangle$. The projection of the target state gives a residual state $|\xi\rangle$ such that the trace distance between the overall system and $|\tau_f\rangle\otimes|\xi\rangle$ is at most $\sqrt{K_0\epsilon}$. Especially in the exact extremum, the path and the extracted qubits form a pure factor. All other degrees of freedom collectively lack path information. This is stronger than merely indicating that external observers are not right in the right direction.

### Proof

Any two binary effects can be projected separately on a common larger space. Each state can be fixed with an initial state auxiliary bit, and then perform their own projection expansion. Apply the Jordan theorem to the two binary projections, thereby decomposing the space into one-dimensional or two-dimensional common invariant blocks. After the base change and necessary dimensionality augmentation, each block can be expressed as:

$$
B_{1,2}=-q Z_m\pm\sqrt{1-q^2}X_m,\qquad 0\le q\le1 .
$$

Directly see $-(B_1+B_2)/2,(B_1-B_2)/2$, they are incompatible, the sum of squares is an identity, and each square commutes with the two operators. The eigen-space of one-dimensional block embedding $q=0$ or 1. The asymptotic evaluation of the integral over the infinite-dimensional available spectrum is consistent block by block. To restrict to finite-dimensional spaces, one may use standard matrix decomposition. Keep the block number at $K$, and do not perform post-processing screening on it.

Fractional operators

$$
\widehat O_q=X_C+hq Z_m+c\sqrt{1-q^2}\,Z_C X_m
$$

Commute with $X_C Z_m$. Positive and negative even-odd blocks each have two eigenvalues.

$$
\pm\sqrt{(1\pm hq)^2+c^2(1-q^2)}.
$$

The symbols within the square root are odd and even, and the external symbols are one positive and one negative. Using $c^2-h^2=h/z$, the maximum eigenvalue square of the positive block is $\Lambda^2-(c^2-h^2)(q-z)^2$, and the negative block replaces $q-z$ with $q+z$. The extrema can only be obtained from the listed objective vectors in the positive block $q=z$.

Certificates operator Disparities per Block

$$
I-|\tau_f\rangle\langle\tau_f|\ \preceq\ K_0(\Lambda I-\widehat O_q).
$$

The maximum eigenvalue of the negative block is at most $\sqrt{1+c^2}$, so the first constant is sufficient. The left of the block is the first-order projection $P_\perp$. Note $a(q)=(1+hq,c\sqrt{1-q^2})$. When $q\ne z$ is satisfied, the minimum required constant is:

$$
\operatorname{tr}\{P_\perp(\Lambda I-\widehat O_q)^{-1}\}
 =\frac{\Lambda^2-a(z)\cdot a(q)}
        {\Lambda(c^2-h^2)(q-z)^2}
 =\frac{f}{1-zq+\sqrt{(1-z^2)(1-q^2)}}\le\frac f{1-z}.
$$

The final step uses $(1-zq)^2-(1-z^2)(1-q^2)=(q-z)^2$. When $q=z$ is directly checked in the orthogonal direction of the target, it requires $1/(2\Lambda)$. Take the expectation on the block and then sum up, this proves. The following is a provable constant, and does not claim to be the optimal in all extracted channels.

### Reading itself.

The spectral upper bound gives

$$
E(q-z)^2\le\frac{2\Lambda\epsilon}{c^2-h^2},\qquad
 \|(B_i-B_i^*)|\Psi\rangle\|^2\le
 \frac{4\Lambda\epsilon}{(c^2-h^2)(1-z)} .
$$

The second equation uses the fact that the square of the distance of the two unit direction vectors is not greater than $2(q-z)^2/(1-z)$. The pronunciation here refers to the implementation after projection expansion. The conclusion does not impose constraints on the portion of the input state, nor does it impose constraints on the unused subspaces, and it does not authenticate the update rule of the post-measurement state.

For the common group setting $\Delta=3\sqrt2-W$, $N$ can be projected and expanded into the same space. Use $\widehat S_N=(X_C+Z_C N)/\sqrt2$, then
$\|(I-\widehat S_N)|\Psi\rangle\|^2\le\sqrt2\Delta$.
Replace $N$ with $X_m$, such that the $I-\widehat S$ norm is no more than 2, and it is zero on the target state. triangle inequality gives

$$
\|(N-X_m)|\Psi\rangle\|
 \le\sqrt2\left(\sqrt{\sqrt2\Delta}+2\sqrt{K_0\epsilon}\right).
$$

At the joint extremum, $N$ reads the same transverse component of the same quantum bit.

## 3 boundary counterexample and external information

* Let $z=0$ be the same measurement interchanged output. Let M preserve a uniform classical bit, given this bit, the path state vector Bloch is $(f,0,\pm\sqrt{1-f^2})$. M can read this and reproduce the two balance sheets, and can copy this position to any observer. Single-state detection methods, even when reaching visibility limits, cannot authenticate the pure entangled state.
* $z=f$ is exactly the correct light boundary. At this point, the coefficients are divergent and should not be directly substituted. If each lamp satisfies condition $s=1-f^2,\ e=0,\ V=f>0$ and reaches the equality Cauchy–Schwarz on the branch where it is extinguished. The complete condition vector $|\psi_\pm\rangle$ contains the external E and the inner product is $f$. Only the first lamp can be on in the positive branch, hence the vector of the extinguished state is $f$ times the negative branch vector. Crossing term $\operatorname{tr}_M|\psi_+\rangle\langle\psi_-|=f\rho_E^-$ after the trace M. Similarly, the other lamp is equal to $f\rho_E^+$. Thus, the path and the external state are strictly factorized. The overall purification can be performed by decomposing Schmidt on M. The error is not bounded by this equality.
* Allows M preparation signals to change after the path is set, and the same state is lost the assurance that they will be measured with the same marking. Any feasible engineering solution must be controlled separately for this vulnerability.

**Numerical example.** If the exact reading is [R8](separate-carriers.md) the result of a common group mixing $1-R$ white noise, then $O=2\sqrt2 R$. It is not required that the unknown be subjected to such noise; the above fidelity bound is valid as long as the same score is obtained. Also at R8 single point $t=1/\sqrt2$ external examination optimal discrimination $D_E$, for $R\ge\sqrt{4/5}$

$$
D_E^2\le\frac{3R^2}{2}\frac{1-R^2}{1-3R^2/4}.
$$

This is substituting $h=R\sqrt3/2,\ v=R/\sqrt2$ into the formula for the inverse. In this range, $h$ is not less than $t$ and $\sqrt{1-v^2}$, so the effective root is used. The path must be prequentially balanced, or the result is interpreted as two equivalent prequential counterparts. The example values are rounded in the conservative direction.

|The value corresponding to the measurement, $R$|Lower probability limit for extraction of state projection|The rest of the external best guess ceiling|
|---:|---:|---:|
| 1 | 1 | 50% |
| 0.999 | 98.45% | 55.46% |
| 0.995 | 92.25% | 62.00% |
| 0.990 | 84.51% | 66.62% |
| 0.980 | 69.03% | 72.59% |

Here, "the outside" refers to the combination of all systems outside of M and outside of the path, which is measured before the information has been read out. The review of reports or the replication of classical results is not subject to these constraints. The actual finite number must be assigned to the interval.

## 4 Academic Positioning

A reliable quantum state has been verified with [Two-qubit quantum theory](https://arxiv.org/abs/1803.03213), [Experiment](https://arxiv.org/abs/2001.10207), and [Any pure entangled state measurement scheme](https://arxiv.org/abs/2110.15176). The subject of this study is the specific scoring, reading compatibility, and verifiable robust constants when only one coherent mean and two direction tables are retained. No literature has designated general self-checking principles or the Jordan block as original, nor confirmed the coefficients of this group.

[Procedures](logical.py) directly constructs the four-order matrix under the 36 set of parameters to cover 57,744 angles, with spectra and targets residual and the maximum number of negative-distant rounding errors less than $4.74\times10^{-12}$. 150 controlled evolution matrix reading is calculated using three-qubit models. [Spectral inspection](results/extraction.csv) · [Three-qubit quantum computing](results/three.csv) · [Experimental design](three-qubit-plan.md)
