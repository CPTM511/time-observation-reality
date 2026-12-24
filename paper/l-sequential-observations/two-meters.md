# How many dimensions can two meters distinguish?

Appendix L4 · state space, Control of memory and target leaks · H01, H08, H10, H18 · E2, E4 · 2026 Year 12 Month 23 Day

The four-dimensional example of [Previous](minimum-system.md) can be simulated by a small system with a pre-shared coin. Here, the random targets are employed so that **Any pre-shared randomness.** can still be determined by two fixed binary readings and their chronological correlation, excluding any given finite-dimensional space. The cost can be calculated. If the control switch obtains information related to the current target, even a single bit could completely offset the advantage of doubling the dimension in this test.

This conclusion has a key limitation. Provided that the instruments can rewrite the state according to other rules, the four classical memory states can be restored in their entirety, and any number of target states is equivalent. Check this reverse case at [Statistical cost and device counterexample](statistical-cost.md).

## One, experiment and score.

The dimension of the excluded state space is d. Each round, a random selection of $2d$ targets is made.

$$
s_j=-1+\frac{j+1/2}{d},\qquad j=0,\ldots,2d-1.
$$

The preparation of the target state allows the transmission of any d -dimensional quantum state. The two indicating devices at the input end are described by B and C. Measurement of the binary rule Lüders using L2. Select single measurement of B, single measurement of C, or measurement of B followed by measurement of C. B cannot change its operation based on whether C is measured later, and the apparatus for C cannot be configured differently based on whether B was measured earlier. Changes in the system resulting from measurements are routinely accounted for. Allow the preparation end and the measurement end to use any shared random number $\Lambda$, and the two instruments can use this to determine their respective physical operations, which must be arranged in the same manner. Take $\Lambda$ independently of the current goal, and later relax this condition.

Use $S=(B+C)/2$. For each target, define the observable loss.

$$
W_j=P(BC\text{ same sign}\mid j)-s_j(\langle B\rangle_j+\langle C\rangle_j)+s_j^2
   =\operatorname{Tr}[\rho_j(S-s_j I)^2] .
$$

The middle two terms are single mean values. The final equation arises from the sequential association of $S^2=I/2+\{B,C\}/4$ and binary projection. If there is shared control, the equation is established conditionally, and then averaged. Single-point evaluation can be negative, **The overall mean value is non-negative.**. Loss of small implies that many different eigenvalues are obtained from the preparation of a batch approaching the same operator. No assumption is made regarding the target itself being energy or time.

## Two-dimensional numbers' exact cost

If $\Lambda$ is independent of the target, then the d -dimensional optimal value and 2d -dimensional optimal value of the average loss are respectively **Theorem L4.1** and $W=\sum_j W_j/(2d)$.

$$
\boxed{\min_{d}W=\frac{1}{4d^2},\qquad\min_{2d}W=0.}
$$

The same d -dimensional structure is optimal for the worst-case objective loss.

**Down bounds.** is a fixed control value, and the loss for each target is at least the square of the distance from it to the closest point in S 's spectrum. Allowing d free choice will lower the lower bound. Group $2d$ targets by nearest point, and fix one side in case of parallel groups. Each group is a continuous point. A set of k points with spacing $1/d$, centered around the group mean, has a minimum sum of squares equal to $k(k^2-1)/(12d^2)$. This cost is associated with non-negative integers k, hence the optimal partition for d consists of two elements each, and the average cost $1/(4d^2)$. The randomness is independent, and the lower bounds of the individual values can be averaged. The worst case is at least equal to the average.

The diagonal of **Achieved.** to S is the midpoint of d groups $\lambda_j=-1+(2j+1)/d$. J is inverted,

$$
D=\sqrt{I-S^2}\,J,\qquad B=S+D,\quad C=S-D .
$$

Symmetric spectrum J and S anticommutation, square with commute. D is self-adjoint and $D^2=I-S^2$ is self-adjoint, and B and C are reflections. Each target emits the corresponding eigenstate at the midpoint. Each point loss is uniformly $1/(4d^2)$. Use all the target states as the 2d eigenvalues. If d is an even number, B and C have as many positive and negative eigenvalue s each, it can be achieved by the same binary projection and a fixed unitary rotation.

**Extension.** vs. $N=md$ equidistance midpoints, covering the same $[-1,1]$ range, with the optimal average loss being $(1-m^{-2})/(3d^2)$. The continuous and uniform objective is $1/(3d^2)$, and the optimal worst-case loss given a fixed spectrum is $1/d^2$. The former can be directly proven by dividing the interval into d parts, and the latter requires that the length of the interval covered by d radii of radius R is 2, and the midpoint of each interval reaches the boundary $R\ge1/d$. If the random scheme is averaged separately for each target, the final covering argument indicates the worst-case loss for a single fixed spectrum, and care must be taken to distinguish between the two worst-case scenarios. The research allows for the pre-shared randomness at time $N=2d$ without altering the optimal value.

## Three instruments are aware of a single piece of target information.

Maintain the target as uniform, allowing two instruments to use control quantity $\Lambda$, with distribution related to the target. $I(J;\Lambda)$ is measured in bits, and J refers to the target number. It calculates the additional classical information received at the readout end beyond the state prepared. The information encoded by the main system is not included in this item. The output port may also use any shared random number that is independent of the target, and all read configurations are calculated together for $\Lambda$. If two independent variables collectively reveal the target, the joint information must be calculated.

**Theorem L4.2** is equal to $0\le b\le1$, provided that $I(J;\Lambda)\le b$ holds, and $q\in[0,1/2]$ is the only value satisfying $h_2(q)=1-b$, where $h_2$ is a binary entropy. then

$$
\boxed{d^2 W\ge q(1-q).}
$$

d is even, and every point can be reached. No-leak $q=1/2$, restore L4.1. One bit allows $q=0$.

|Additional information limit, approximately Bohr.| q |Allowed minimum $d^2 W$, even d|
|---:|---:|---:|
| 0 | 0.50 | 0.2500 |
| 0.02905 | 0.40 | 0.2400 |
| 0.18872 | 0.25 | 0.1875 |
| 0.53100 | 0.10 | 0.0900 |
| 1 | 0 | 0 |

### Proof

Use the natural logarithm. Fix a set of spectral points, scale them by unit distance, and let $a_j=d\,\operatorname{dist}(s_j,\operatorname{spec} S)$. For any $\beta>0$

$$
f_2(\beta)=\max_{0\le x\le1}\{e^{-\beta x^2}+e^{-\beta(1-x)^2}\}.
$$

Yes.

$$
\sum_j e^{-\beta a_j^2}\le d f_2(\beta).
$$

The reason is that the centre is responsible for the k unit spacing points, the most recent two contributing at most $f_2$, the remaining at least 1 each, and at most $e^{-\beta}\le f_2-1$. The total contribution of $k\ge1$ does not exceed $1+(k-1)(f_2-1)$, and k=1 also holds. The right-hand side of the group is $2-f_2\ge0$. d is filled to the top.

For each control value, the posterior target distribution is compared to a distribution proportional to $\exp(-\beta a_j^2)$, with the relative entropy being non-negative, and then averaged over the control values.

$$
H(J\mid\Lambda)\le\beta d^2 W+\ln d+\ln f_2(\beta).
$$

And $H(J\mid\Lambda)\ge\ln d+(1-b)\ln2$. Apply the same variational formula to the two-point partition function and minimize the quadratic loss with respect to the central variable x.

$$
\ln f_2(\beta)=\max_{0\le t\le1}\{h(t)-\beta t(1-t)\},\qquad h=h_2\ln 2.
$$

When $0<q<1/2$, take $\beta=\ln((1-q)/q)/(1-2q)$. This expression is obtained by taking the maximum of q and $1-q$. Divide the derivative by $1-2t$, and the ratio $2\,\operatorname{artanh}(1-2t)/(1-2t)$ strictly decreases in the left half zone, approaching 2. Therefore, q increased before the target and decreased after it. Combining these facts proves the claim. The endpoint is obtained by continuity or direct substitution.

### How to leak a useful bit

d is even. Divided in order of increasing size into adjacent target pairs. Each pair is on the same side at the zero point and has a mirror image. The target is an outward or inner side of this pair, which is a fair bit. Flip this bit with probability q to the readout configuration. For each pair, take the conditional mean as the spectral point; all mirror pairs remain in symmetric pairs about zero; this can be realized by the reflection of L4.1. preparation ends simply send the group's primary label, which has nothing to do with the leaking position. The within-group variance is exactly $q(1-q)/d^2$ bits, and the information used is $1-h_2(q)$ bits.

**A barrier in an odd-dimensional space.** The targets are in open areas and there are no zeros. Each non-zero eigenvalue of S has an opposite eigenvalue associated, as stated in L3. When d is an odd number, the maximum number of targets that can be hit is $d-1$, and at least $\log_2(2d/(d-1))$ bits are required to achieve zero loss, $d\ge3$. This threshold is reached, so that the control value specifies the $(d-1)/2$ pairs from d to mirror targets, waiting for the probability selection subset and then evening the target from it. This prior distribution is equivalent to selecting a subset containing the target, given the target. Use the eigenstates of the subset for preparation, and add zeroing in one dimension. d=1 can only take the eigenvalues 0 or ±1, and cannot be precisely determined. The intermediate leakage interval for odd-dimensional spaces is given here as a lower bound.

## Four. Review

[Dimensional witness robustness](https://arxiv.org/abs/1207.2574), [The dimensional bounds of quantum behavior in preparation and measurement.](https://arxiv.org/abs/1809.02414), [Using information constraints to limit communication.](https://arxiv.org/abs/2007.16145), and [Ordered Projection dimension Authentication](https://arxiv.org/abs/2102.04608) each provide background. Finite-center squared loss is a known scalar quantization problem, and the binary entropy difference quotient is also a standard tool. The results of the connection attempt are two fixed projection, symmetric spectral representations, and precise scoring and control information limitations under closed-loop curves. No direct precedents have been found for the same entire derivation, and thus, the equivalence work cannot be excluded.

[Repeated table](replication.md) includes 1,176 discrete optimal values, 128 groups of reflection matrices, 96 groups of leaky structures, and 1,800 groups of partition and check. The discrete partition defines the scalar domain after the spectral restriction has been relaxed, and it is treated as a reachable value only when the physical construction is provided. High-dimensional time statistical cost is given by [Recuplic](statistical-cost.md).

This connection has a clear direction. The records obtainable by the observer and the updating rules of measurements jointly constrain the dimensionality of the model required. A small amount of external information can cancel out the dimensional requirements. It does not provide evidence of target information from the future. Random switch, experimental scheduling, and controller cache may carry these information in advance.
