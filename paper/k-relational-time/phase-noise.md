# Phase noise and internal records

Appendix K3, · E1, E2, E4, · 2026, 12, 23

[Light clock further analysis](relative-time.md) indicates that the same clock's decay time varies with the fitting selection. Here, the test is conducted without relying on the shape of the entire curve. Each time interval is examined separately. The same figure can be interpreted under various assumptions; it is essential to clarify which assumptions allow the identification of specific features.

## Five numbers of one measurable

Use [Schine 's original figure 4 and supplementary material F](https://arxiv.org/pdf/2111.14653) and [Archives](https://doi.org/10.5281/zenodo.6626065). Defines two collage a, b. The single-atom amplitude in units of $2S_z$ is $|a|$. For Bell the second-harmonic parity amplitude is $|b|$. Both are at most 1. Absorb the fixed pulse phase and symbol, ensuring the in-phase coherence product is positive. Let t represent the common analysis angle, and the two ideal signals can be expressed as $\operatorname{Re}(a e^{it})$ and $\operatorname{Re}(b e^{2it})$.

The model requires that, once the common condition is given, the elements within the array share the amplitude and phase parameters, while the conditions of different elements are independent. The average phase must be fully uniform, with all related constant terms eliminated and finite-sample biases from single-atom second-order statistics removed. The probability scale calibration is identical to the original expression. Uniform phase integration gives rise to...

|Symbolic calculation|Figure input|Model values|
|---|---|---|
| $A=2Z$ |Twice the single-atom spin-correlated, 4b gray| $\mathbb E\lvert a\rvert^2$ |
| $B=2P$ |Twice Bell is odd and 4b is blue.| $\mathbb E\lvert b\rvert^2$ |
| $K=4Q$ |Four times the odd-even and single-atom quadratic quantities are related, 4c blue.| $\mathbb E\operatorname{Re}(a^2\bar b)$ |
| L |The single-atom amplitude of the laser beam in the relative direction, 4a| $\lvert\mathbb E a\rvert$ |
| M |The odd parity amplitude of the laser beam, 4a blue| $\lvert\mathbb E b\rvert$ |

For example, the mean of $Q=\operatorname{Cov}(\operatorname{Re}(b e^{2it}),[\operatorname{Re}(a e^{it})]^2)$ and t is left with only a quarter of the third-order product. If the shared symbols in Appendix K1 or the phase shifts at different positions of the array are not identical, then the table may not hold. The following test is a simplified explanation. The original file does not provide the original details necessary to verify these conditions at each moment.

## Two, add only one unknown phase

Take $a=a_0 e^{i\theta}, b=b_0 e^{2i\theta}$, where the fixed $a_0,b_0\ne0$ allows for variation over time, and $\theta$ is a common random phase for each trial. amplitude only,

$$
u=L/\sqrt A=|\mathbb E e^{i\theta}|,\qquad
 v=M/\sqrt B=|\mathbb E e^{2i\theta}|.
$$

There is no justification for predefining the phase distribution as Gaussian. The precise bounds of each hypothesis are as follows:

$$
\begin{array}{ll}
 \text{arbitrary common phase}&0\le u,v\le1,\quad v\ge\max(0,2u^2-1),\\
 \text{single Gaussian, phase taken modulo}&v=u^4,\\
 \text{same center, closure of Gaussian mixtures with variable variance}&u^4\le v\le u,\\
 \text{necessary condition for an infinitely divisible phase distribution}&v\ge u^4 .
\end{array}\tag{K8}
$$

The following three lines simultaneously require u and v to be valid modulo values. A single Gauss at $u=0$ uses the limit. Any phase row is a low-order [Triangle rectangle problem](https://www.math.kth.se/optsyst/forskning/forskarutbildning/SF3881/KTH_Lecture2.pdf). The following is a detailed proof.

Let $Z=e^{i\theta}$ be rotated to obtain $\mathbb E Z=u$. $|\mathbb E Z^2-u^2|\le \mathbb E |Z-u|^2=1-u^2$ Reverse construction with $\pm\arccos u$ probability mixture produces second-order moment $2u^2-1$, and phase variables 0 and $\pi$ are mixed according to $(1+u)/2,(1-u)/2$ to produce 1. The first-order moments of both schemes are equal to u, and interpolation yields the required non-negative v. Gaussian epoch $R=e^{-\sigma^2/2}$, two moduli $R,R^4$. Mix with the center to $\mathbb E R,\mathbb E R^4$, Jensen variant and $R^4\le R$ to the boundary, with constants and endpoints to give sufficiency. If it is infinitely divisible, the modulus of the n convolutional roots is $u^{1/n},v^{1/n}$. Substituting any phase row and taking the n -th power limit, we obtain the last row. Only one marginal quantity of constant duration is compared here. They do not guarantee that each moment constitutes a stationary process or has independent increments.

The internal three terms of the fixed amplitude model require.

$$
K=A\sqrt B\cos\delta,\qquad \delta=2\arg a_0-\arg b_0 .
$$

Thus, $|K|\le A\sqrt B$ is taken as the upper bound when fully aligned and of the same sign. If two complex phase terms are provided as a priori, additional phase constraints can be added. Cannot replace the two modulars in the table with complex measurements.

## III. Necessary and Sufficient Conditions for Allowable Amplitude Fluctuations

Only for the three internal numbers, let $X=|a|^2,\ Y=|b|$. Any arbitrary shared wave function and any arbitrary relative angle $\delta$. Give $0\le A,B\le1$, with this condition in the condensed necessary and sufficient condition and the minimum variance

$$
\boxed{|K|\le\min(A,\sqrt{AB}),\qquad
  \min\operatorname{Var} X=\max(0,K^2/B-A^2).}\tag{K9}
$$

If B is zero, then K must be zero, and the minimum variance is zero. By $|K|\le\mathbb E XY\le A$ and Cauchy–Schwarz,
$K^2\le B\,\mathbb E X^2\le BA$, the necessity and lower bound. If $|K|\le A\sqrt B$, take constant X, Y and appropriate angle. Otherwise, let X take only values in 0 and $K^2/(AB)$, with probability $A^2 B/K^2$. Let $Y=BX/|K|$, its maximum $|K|/A\le1$, angle $\cos\delta=\operatorname{sgn}K$. Substitution satisfies all requirements, including variance. Allowed single-atom polarization and off-diagonal elements of the Bell subspace can be realized by the two-level density matrix.

If each Bell is divisible, then $Y\le1/2$ must hold. All possible values of Y within this range can be realized via equatorial single-atom products and mixing. The double-frequency phase is determined by the sum of two phases, and the terms that are independent of the first-frequency can be eliminated by relative angular randomization. Scale Y by a factor of two to satisfy condition $B\le1/4,\ |K|\le\min(A/2,\sqrt{AB})$ of the model. The model excludes cross-group shared DC offset, thereby making $P\le1/8$ and K1 more consistent with $3/8$.

## What magnitude of deviation is sufficient to explain the point in the figure?

For each input at the same time interval, it is allowed to move it within r times the error bar in the central value. Find the smallest r that makes all the assumptions valid. Rectangles are used only for deterministic pressure testing and are not treated as joint confidence intervals for these marginal error bars. In the phase-constrained scenario, the four inputs are divided into two pairs, forming intervals u and v under a fixed r. The intersection of the equation K8 can be directly verified. Internal constraints are monotonic in A, B, and require the interval of K, followed by a binary partition of r. Different tests can have different numerical values, **Cannot separately pass through and jointly pass through once.**.

|Restrictions on input at the same time instant|12 time instant requires the maximum r.|The time at which the maximum value is maintained.|
|---|---:|---:|
|For any common phase, consider only the two normalized external amplitudes.| 0.048 | 0.271 s |
|Single Gaussian phase| 3.002 | 3.261 s |
|Central Gaussian variance mixture| 0.965 | 0.761 s |
|Internal fixed amplitude, variable angle.| 1.185 | 4.261 s |
|Internal amplitude and angle can vary.| 0.641 | 0.271 s |

At 3.261 seconds, $u\approx0.372,\ v\approx0.275$, according to a single Gaussian, should be $v\approx0.0191$. The amplitude is a non-negative fitted value, and may exhibit an upward bias in the presence of noise. Multi-time-scale, optical field perturbations, finite number of trials, non-uniform arrays, and unmodeled direct current correlations can also alter this contrast. The central value at 0.271 seconds is even $K>A$, and cannot be directly substituted into the inverse cosine angle without examination. These deviations reveal the sensitivity of the model, and cannot be used to claim the existence of a new phase noise or a new time dynamics.

[Schedule](results/references.csv) · [Error margin radius](results/radii.csv) · [200: Reverse construction](results/constructions.csv) · [Code and Replication Methods](reproducibility.md)

The next experiment should preserve the signed sine and cosine coefficients for each analysis phase, the identifier of the synchronized pairs, the conditions for data acquisition, and the unfiltered results. Use K1 's out-of-phase setting to separate the DC component, and then jointly model the shared data. If this calibration still excludes a single Gaussian phase, it can only be rejected by the corresponding phase model. Stronger ontological conclusions require additional distinguishable predictive outcomes.
