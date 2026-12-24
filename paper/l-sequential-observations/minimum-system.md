# How large a system do two identical records require?

Appendix L3 · Two groups preparation, Two fixed binary The projection of the instrument dimension · H01, H02, H08 · E2, E4 · 2026 Year 12 Month 23 Day

**To what extent can it be completely identical?**, A, B, C. Among the following two models, select one moment or any two moments, and ensure that the probability of each outcome is the same. All three times read out, the probability of all three being positive is **9/32 and 3/32**. The Leggett–Garg values of the two models are all equal to $3/2$, and the probability of two consecutive flips being in the same state is exactly $1/16$. In the model with fixed measurement and no additional shared switches, the former requires two dimensions, while the latter needs at least four dimensions. The following six numbers are provided here, along with their complete dimensional criteria for general biased data.

## One measurement rule and six numbers

Adopting the binary rule Lüders of [Appendix L2](third-observation.md), each operation is fixed three times. Definitions

$$
S=(B+C)/2,\quad D=(B-C)/2,\quad
 T=(BC+CB)/2=2S^2-I,\quad D^2=I-S^2,\quad SD=-DS .
$$

For each preparation of $\omega$, separately measure B, separately measure C, and sequentially measure BC. Three sets of data are obtained.

$$
s=\langle S\rangle_\omega,\qquad d=\langle D\rangle_\omega,\qquad
 v=(1+\langle T\rangle_\omega)/2=P_\omega(B=C\ {\rm in}\ BC).
$$

Here B and C are the same symbols that are measured in successive steps. The mean of C cannot be replaced by C after measuring B.

Take one row each for $\rho$ and $\sigma=A\rho A$, totaling six numbers. No additional preparation of $\sigma$ is required. Test A and disregard the result, then input becomes $(\rho+\sigma)/2$. Thus, the mean of the subsequent symbol in AB and AC, and the correlation of the two subsequent symbols in ABC, are multiplied by two, and then subtracted by the corresponding original readings to obtain the second line. With the symbol L2, two related equations are $y, u=2y'-y$. Swap the two to achieve $v_H\ge v_L$. The omitted A mean and the remaining related variables may provide additional constraints. This criterion is only applicable to the six projection statistical quantities claimed to be sufficient.

## Two: The feasibility and dimension of six numbers.

Mark $\mathcal E_v$ as

$$
s^2/v+d^2/(1-v)\le1
$$

The defined solid ellipsoid. Terms with a zero denominator must be set to zero and removed. For unnormalized weights $w\ge0$, $w\mathcal E_v$ represent the overall scaling by w, including $0\mathcal E_v=\{(0,0)\}$.

**Theorem L3.1** must have $0\le v\le1,\ (s,d)\in\mathcal E_v$ per line. It's enough to meet up to four dimensions. Stepwise determination of the minimal dimension.

1. Two lines v are the same, two dimensions is sufficient. Only when the two rows are the same and both B and C are given definite signs, one-dimensional space is sufficient.
2. Set $h=v_H>l=v_L$. Two-dimensional space is sufficient if there exist two sets of common signs, $r,t\in\{-1,1\}$, that satisfy $s_i=r v_i,\ d_i=t(1-v_i)$ simultaneously.
3. Still take $h>l$. Command $p_+=(h-l)/(1-l),\ p_-=(h-l)/h$. A realization in at most three dimensions exists if and only if at least one of the following two conditions holds.

$$
\begin{aligned}
 (|s_H|-p_+,d_H)&\in (1-p_+)\mathcal E_l ,\\
 (s_L,|d_L|-p_-)&\in (1-p_-)\mathcal E_h .
 \end{aligned}
$$

If none is found, it takes four dimensions.

**Prove it.** is allowed to take real number $\alpha,\beta$. The non-negativity of variance and $SD+DS=0$.

$$
(\alpha s+\beta d)^2\le\alpha^2 v+\beta^2(1-v).
$$

The optimization of the coefficient leads to an ellipse. Given $v$, let $S=\sqrt v Z,\ D=\sqrt{1-v}X$, and take $B=S+D,C=S-D$. Both are reflective. Any point inside an ellipse can be described by a pure bit state, with the corresponding mean values in the Z and X directions, and the remaining components assigned to the Y direction. If the two rows v are different, then two such blocks can be taken. Any two pure state rays can be interchanged by some self-adjoint reflection A. Reciprocal inner product Real bad, In two units vector The difference is the unit direction of the negative reflection axis, Constant when reset. The construction indeed simultaneously satisfies $\sigma=A\rho A$.

operator $S^2$ and S and D are commute. Each eigenspace is preserved by them. In eigenvalue $0<t<1$ space, S and D are standardized into two anticommutation reflections, respectively. Standardised for D to exchange S positives and negatives with eigenspace so that dimension is even and can be divided into two dimensions. At the end, S or D is zero, and the other can be diagonalization into a dimension. This directly proves the two-dimensional assertion. If there are two distinct v s, then only one one-dimensional symbol can be an endpoint, plus a two-dimensional block, or all are one-dimensional. All are one-dimensional and, when two endpoints are present, one endpoint is restricted to a single dimension, while the other two are allowed to be treated as a complete segment of the other endpoint.

If the single endpoint is 1, the symbol r is determined, and the two-dimensional block parameter t must have $t\le l$. Given any $t\le v$, the mean of this row belongs to

$$
\frac{v-t}{1-t}(r,0)+\frac{1-v}{1-t}\mathcal E_t .
$$

The key is that the set will only expand when t increases to l. Orientation $(a,b)$, ellipse support function $f(t)=\sqrt{ta^2+(1-t)b^2}$, with top support value

$$
ra+(1-v)\frac{f(t)-ra}{1-t}.
$$

Due to f being concave and $f(1)=|a|\ge ra$, the trade is non-decreasing. So you can use $t=l$ directly, so low-lines only require their own ellipse conditions, high-lines require the first type listed, and select the most liberal number of r and $s_H$. At the endpoint 0, exchange S, D, and $v,1-v$ with the second equation. For the two rows that satisfy the conditions, superpose the pure state between the symbol block and the two-dimensional block according to the specified probability, and exchange them using the above reflection A. This includes the statistical quantities achievable through mixed preparation methods. Proof.

**Unbiased outlier.** If both lines are equal, $s=d=0$, and $h>l$, The four dimensions are necessary and sufficient

$$
\boxed{h^2>l,\qquad (1-l)^2>1-h.}
$$

Only the detection of an unequal correlation is sufficient to exclude the two-dimensional fixed scheme; however, it is still possible that a three-dimensional explanation exists. General non-zero bias should revert to the ellipse criterion. It is necessary to verify that all groups of confidence intervals for the finite sample are within the exclusion region; one should not only examine the central point.

## Three models that are individually verifiable.

Two-dimensional source is $I/2$. Read the reflection defined by L2 at $Q(0),Q(\pi/3),Q(2\pi/3)$. Four-dimensional source and two reflected rays

$$
\psi=(\sqrt3,\sqrt3,1,1)^\top/\sqrt8,\qquad
 B=\operatorname{diag}(1,-1,1,-1),\
 C=\operatorname{diag}(1,-1,-1,1).
$$

Let A exchange $\psi$ with $(B-C)\psi$, where the latter is a unit vector orthogonal to $\psi$. Take the difference vector as the unique negative reflection axis.

Both models provide fair binary results. In the case of pairwise measurements, the complete probability is $(1+ab C_{ij})/4$, where $x=y=1/2,\ z=-1/2$. The distribution for measurements at all three times is invariant under simultaneous sign reversal. We list only the half with a positive first outcome.

|Records|two-dimensional|four-dimensional|
|---|---:|---:|
| +++ | 9/32 | 3/32 |
| ++− | 3/32 | 9/32 |
| +−+ | 1/32 | 1/32 |
| +−− | 3/32 | 3/32 |

Two-dimensional $y'=1/2,\ z'=1/4$. Four-dimensional $y'=-1/4,\ z'=-1/2$. At $K=3/2$, L2 contains $b=a+c$, and $c\cdot d=1/2$, and the inner product of $a\cdot d$ in $[-1,1/2]$ is achieved at both ends. The total difference is 3/8, but the former is modified by inserting B to change AC, and the latter is modified by inserting A to change BC. This leads to **The same level of violation cannot be identified as resulting from a particular operation.**.

Four-dimensional example with no bias, $h=3/4,l=0$, strictly required for four-dimensional. If all relevant variables are reduced by a factor of $\lambda$, while maintaining unbiasedness, $h=1/2+\lambda/4,\ l=1/2-\lambda/2$, and the projection of six numbers is four-dimensional exactly at

$$
\lambda>\max(\sqrt{40}-6,(\sqrt{13}-3)/2)=\sqrt{40}-6\approx0.32456
$$

Time to go. This boundary is designated for the specified proportional degeneration. It does not establish a three-dimensional sufficiency condition for the omitted remaining statistics and does not cover any device noise.

## Four, delete the High-Vittle hypothesis and do it again.

Allow sharing of a random coin during each preparation, and configure the device accordingly. qubit, take vector $(\sqrt3,1)/2$, give B a straight answer, C is Z, A for vector and $(0,1)^\top$. The other side of the coin will have all three symbols, A, B, and C, reversed. After equal weighting, **Including three full measurements, 26 probability** is identical to the four-dimensional case in each item. B is revealed in a fixed single device through its single measurement, while random switching obscures it. Including this additional classical degree of freedom, the entire system can be expressed as two two-dimensional blocks.

Thus, these records witness the state space or control memory required for the fixed description. It is impossible to exclude the presence of classical memory in small systems, and it is also impossible to deduce the existence of extra spatial coordinates. [Next article](two-meters.md) allows for the verification of dimensionality even when the experimental input is altered.

**There are methods and calculations.**, [Binary variables are effectively exchangeable.](https://arxiv.org/abs/1402.5722), [Binary measurement and commutative structure](https://arxiv.org/abs/1702.06845), and [Ordered projection measurement certification of quantum dimensions](https://arxiv.org/abs/2102.04608) are all relevant precedents. Here, the provided criteria are for fixed two reflectors and only two specified statistical inferences, and they cannot replace research into more general measurements and shared control. No declaration of originality is made regarding this exception.

[Numerical verification](replication.md) includes direct models of 1,400 group, unbiased points of 820 group, and biased reverse constructs of 800 group. In the 820 grid point, the 532 group requires four dimensions. In the partial test, the 272 group is entered in four dimensions, the 168 group takes only three dimensions, the six numbers are Reproduction, and the 104 group takes four dimensions. This statistical analysis refers to a predefined grid and random sampling, without implying any meaning in relation to the natural frequency.
