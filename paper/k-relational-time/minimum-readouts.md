# The minimum number of readouts

Appendix K2, · E2, E4, L9 attempted · 2026 April 12, 23.

[Four-atom example](relative-time.md) proposes a practical question. If overall staticness can be taken as a known condition, what savings would be realized in internal measurements? If this condition is only an approximation, how much information is lost in the readings?

## One: questions and answers

Two groups of m equal energy gaps, totaling $n=2m$.

$$
H=\sum_{j=1}^{2m}|1\rangle\langle1|_j,\qquad
 |a\rangle=|0^m1^m\rangle,\ \ |b\rangle=|1^m0^m\rangle .
$$

Gap and $\hbar$ take 1. Remember $O=|a\rangle\langle b|+|b\rangle\langle a|$,
$D=\operatorname{tr}\rho O$, and $F=\langle+|\rho|+\rangle$,
$|+\rangle=(|a\rangle+|b\rangle)/\sqrt2$. D is an real component of the relative phase. Multiplies one to O by $i$, and the other by $-i$, to define another fraction. F uses two burs.

A setting is made where each atom is assigned a distinct two-result orthogonal projection basis, allowing different atoms to select different axes and angles, while collecting all combined results. Can the fixed setting list be recovered from the precise probability table, allowing any classical post-processing? Multiple independent sampling is an alternative. A system without conditional feedback, auxiliary quantum systems, joint quantum gate operations, or generalized multi-result measurements is considered. Known as static $[\rho,H]=0$, including a mixture of different total energy shells.

|Prior state class|Determine the necessary and sufficient setting numbers for D.|Determine the necessary and sufficient setting numbers for F.|
|---|---:|---:|
|Any state| $2m$ | $2m+1$ |
|Overall stationary, $m\ge2$| $m$ | $m+1$ |
|Overall stationary, $m=1$| 1 | 1 |

The precise meaning is to assign truth values to the entire state class. Only when the two known candidates are distinguished, a threshold is exceeded, or deviation is allowed, the answer may change.

## Two. Upper-bound structure

Write $X_t=\cos t\,X+\sin t\,Y$, where X, Y, and Z are elements of Pauli matrix. For any state,

$$
O=\frac1{2m}\sum_{r=0}^{2m-1}(-1)^r
 X_{\pi r/(2m)}^{\otimes m}\otimes X_{-\pi r/(2m)}^{\otimes m}.
 \tag{K4}
$$

These products are only connected to complementary bit strings. Phase index is even, from $-2m$ to $2m$. isometry and retention of two extreme frequencies, just two a and b. Read Z again to calculate F. For two complementarities of any $n\ge2$, select the opposite of phase by 0 and 1 on the target string, n settings to determine D and the other population.

When the whole body is still, the group averages
$\mathcal T(B)=\int_0^{2\pi}e^{-itH}B e^{itH}dt/(2\pi)$ is projected onto the total energy block. Take

$$
M=\frac1m\sum_{r=0}^{m-1}(-1)^r X_{\pi r/m}^{\otimes m}\otimes X_0^{\otimes m}
   =\big(|0^m\rangle\langle1^m|+|1^m\rangle\langle0^m|\big)\otimes X_0^{\otimes m}.
 \tag{K5}
$$

Phase summation requires only the first group of identical particles. Projection onto the equal energy block requires the second group to be opposite to the first, hence $\mathcal T(M)=O$. In the stationary state, the expectations of both are the same. It may also be prepared or measured in an independent and uniform random phase state, actively completed. That requires an additional cost for randomization or phase settings. An unknown but fixed phase cannot be regarded as having been averaged.

When $m=1$, give $U=\sqrt{2/3}\,X+Z/\sqrt3,\ V=\sqrt{2/3}\,X-Z/\sqrt3$. Using $\mathcal T(X\otimes X)=(XX+YY)/2$, there is a relationship.

$$
|+\rangle\langle+|=\mathcal T[(I+3U\otimes V)/4].
$$

Only one tilt setting is required to determine F. This scheme differs from the setup for measuring D, with the table counting each target individually.

## III. Necessary Proofs

**Linear identification.** In a real self-adjoint operator space in a random or static state, if the target does not belong to all measured effects and linear span units of operator, take a non-zero projection W on orthogonal. It has no trace. Adding to or subtracting a small multiple of W on both sides of the completely mixed state remains a permissible density matrix, with the same probabilities but different target states. At rest, the effect must be projected $\mathcal T$. This argument allows any nonlinear post-processing. If a deterministic strategy sequentially receives a precise probability table and then selects the next setting, and the same argument is applied along the path of a completely mixed state, the two constructions will yield the same path. The probability table predicts the separation of the random noise experiment with a fixed number of trials.

**Real tensor rank lemma.** let $e_1,e_2$ For 2D real-space base,

$$
T_d=\operatorname{Re}\left[e^{i\phi}(e_1+i e_2)^{\otimes d}\right] .
$$

It is at least d in number as a general real tensor product. The factors in the product are not required to be the same. It is evident that d equals 1. If there are several real multiplicative terms, take a non-zero real linear functional to eliminate the first vector of the first term. The functional value is non-zero on $e_1+i e_2$, hence the result is a non-zero scalar multiple of $T_{d-1}$, with the phase allowed to change. Synthesis is obtained. The exchange of coordinates by complex conjugation involves only real reflections, and the conclusion remains unchanged.

**Any state.**: The entire set of operators from a local projection setup is formed by the tensor product of the spaces associated with each measurement axis $M_j$ or I. The subspace obtained by projecting onto each station's subspace with the residual component is only $\bigotimes_j M_j$. The XY plane is projected at each station, with the D target being non-zero multiples of $T_n$, and the F similarly. At least n settings.

If exactly n settings are made at the F axis in the station, and one of them has a non-zero Z component. At that station, take the real linear mapping, fix X and Y, and send Z to the exact vector that nullifies the axis. In other stations, perform standard XY projections. The full rank of F is only XY tensor and possibly $Z^{\otimes n}$. The latter is canceled by the projection from the other station, and the former is retained. At most n−1 products are left, violating the lemma. Therefore, all axes are on the equator, and it is impossible to read out any non-zero ZZ coefficients for any two stations F. At least n+1 settings. This result holds for the complementary string of an odd number $n\ge3$.

**Overall static.** Applies the first group of stations j with the second group of stations j. for each paired Untraced Two-Ds in Double Station Space subspace

$$
\mathcal Q=\operatorname{span}_{\mathbb R}
 \big\{|01\rangle\langle10|+|10\rangle\langle01|,
 i(|01\rangle\langle10|-|10\rangle\langle01|)\big\}.
$$

Each term is separately maintained in energy. Projection onto $\mathcal Q^{\otimes m}$ eliminates the term corresponding to the absence of any station, and is unaffected by $\mathcal T$. Each configuration provides only one real multiplicative vector. The projections of O and F are non-zero multiples of $T_m$, hence requiring at least m settings.

For $m\ge2$, if F is exactly set to m values, the full station coefficient is denoted as $c_r$, and the vectors of each paired projection are denoted as $u_{rj}$. This is the shortest decomposition, so all coefficients and factors are non-zero. Fix the pair j, and the remaining m tensors $\bigotimes_{\ell\ne j}u_{r\ell}$ must be linearly independent. Otherwise, express one of them as a linear combination of the others, and incorporate the coefficient into the j factor, thereby eliminating one term, leading to a contradiction.

Replace the projection of this pair with $Z\otimes Z$, and keep the other pairs projected onto $\mathcal Q$. The component of F is zero because the diagonal term does not contain other paired transverse components, and the cross term does not contain the Z component of the pair. The measurement end obtains

$$
0=\sum_r c_r z_{rj} z_{r,j+m}\bigotimes_{\ell\ne j}u_{r\ell}.
$$

Due to linear independence, each longitudinal projection on each pairing is zero. Thus, there is no non-zero $Z^{\otimes 2m}$ component of F. Therefore, m+1 settings are required. The failure of step $m=1$ is consistent with the exception mentioned above.

## Four. A missing item will be overlooked.

If only r settings are provided, and the system is in an arbitrary state $r<n$, then the system is in a stationary state $r<m$. It is always possible to construct a pair of states such that all joint probabilities are equal, and the difference between D and $2^{1-r}$ is at least. This is an explicit lower bound, and does not claim optimality for all settings.

From target string a, the j th setting is assigned a unique grid point, and the static version is assigned a unique cross-group pair. Select a subset of these units, S, and flip them to obtain $a_S$ and its complement, $b_S$. At least one unit is left unused, and $2^r$ complementary blocks are non-overlapping. Each block in the static version is located within the same shell at the total excitation number m. The full matrix elements of the product over all stations for the j -th setting are decomposed in the interval $a_S,b_S$. If a station measures only Z, all these elements are set to zero. Otherwise, the matrix element is multiplied by a unitary constant $\zeta_j$, and the setting is assigned the j -th unit, with the direction determined by $\langle b_S|\cdot|a_S\rangle$.

Let $w_S=\prod_{j\in S}(-1/\zeta_j)$ be any matrix element with zero entries. Construct

$$
\rho_\pm=\frac{1}{2^{r+1}}\sum_S
 \Big(|a_S\rangle\langle a_S|+|b_S\rangle\langle b_S|
 \ \pm [w_S|a_S\rangle\langle b_S|+\mathrm{h.c.}]\Big).
$$

Each block is positive, and the trace sum is 1. For each setting, the presence or absence of its exclusive inversion is exactly canceled. The values at each station are inherently zero, and thus the complete probability table remains the same. The empty block provides the stated difference. The maximum probability difference is less than $4\times10^{-17}$ for $n=2$ to 7 [132 instances](results/blind.csv), including tilted axes, pure transverse, vertical and repeated settings.

## Five: Mistaking approximate rest for exact rest

Command $\eta=\|\rho-\mathcal T(\rho)\|_1/2$. This is the trace distance of the average over the group. K5 and O are completely identical on the target complementary block, and the acting block is orthogonal to it, therefore $\|M-O\|=1,\ \mathcal T(M-O)=0$. Given $\eta\le\epsilon$, the systematic error in the measurement of $y=\langle M\rangle$ is at most $2\epsilon$. At the same time $|D|+|y-D|\le1$. Gives all possible values for y, D

$$
[y-2\epsilon,y+2\epsilon]\cap[(y-1)/2,(y+1)/2] .\tag{K6}
$$

Sufficiency is achieved by applying the signed weight $|D|$ and $(0^{2m},1^{2m})$ on the target block, and $|y-D|$ on the remaining diagonal state. Only the second block contributes $\eta=|y-D|/2$. Each allowable point can be realized.

Only for these m fixed settings, even if the exact distribution of all results is preserved, the minimum worst-case absolute error of D is exactly:

$$
\boxed{\min(2\epsilon,1/2)}.
$$

The midpoint of the interval K6 is taken as the upper bound. Let y be zero, and take two complementary blocks each occupying half of the target block, with $\pm\min(2\epsilon,1/2)/2$ 's real off-diagonal elements in one block and the opposite sign in the other block. Both groups provide the complete results for the m settings in the same order, as the first group is identical, and the second group's X product is indifferent to the direction. For the fixed K5 design, the circumstances in which the replacement design was permitted are not asserted to be very small. [Maximum deviation](results/twirl.csv) · [Table: Extreme case](results/interval.csv)

## Six: Finite sample, compared to all joint measurements.

Assume independent and identical preparation of N copies, with only D taken. Select K4 or applicable K5, and independently draw a single r each time; multiply all single-atom results and multiply by $(-1)^r$. Obtain $Z_i=\pm1$ under the condition that the selected configuration is accurate. After randomizing the average, $\mathbb E Z_i=D$. So there was.

$$
\boxed{\inf_{\rm measurement,estimator}\sup_\rho
    \mathbb E_\rho(\widehat D-D)^2=\frac{1}{(1+\sqrt N)^2},
 \qquad \widehat D_*=\frac{\sum_i Z_i}{N+\sqrt N}.}
 \tag{K7}
$$

The lower bound allows for the measurement of any arbitrary number of N quantum joint measurements, and both state classes are valid. Estimator has a contraction bias, and the risk is constant when substituting $\operatorname{Var} Z_i=1-D^2$.

On the lower boundary, take $|\pm\rangle=(|a\rangle\pm|b\rangle)/\sqrt2$ and two orthogonal states to mix with $p,1-p$, to satisfy static and $D=2p-1$. Any N number of joint measurements can be first drawn N independent classical labels, and then generate measurement results according to the probability of the corresponding pure product state. Even if all labels were freely provided, it would still be impossible to achieve a lower optimal risk than this classical problem. Take $p\sim{\rm Beta}(\sqrt N/2,\sqrt N/2)$, if the positive label contains j, the average posterior value of $2p-1$ was $(2j-N)/(N+\sqrt N)$ for the square loss. The risk is exactly equal to the aforementioned constant, and the prior average provides the required lower bound. This is the application of the classical two-parameter minimax estimation in this problem. [63 combinations of probability and sample size.](results/risk.csv) provides numerical verification.

K7 assumes that the corresponding intergroup phase is realized in each portion, and there is no common drift or selection. The precise identifiability of any number of settings, the optimal risk with respect to the sample size, and the fixed design system deviation are three distinct quantities. Allow the joint gate directly to measure the eigenbasis of O without requiring the local projection lower limit.

## Seven. Argumentation of Position and Limitation

[Gühne et al. 2007](https://arxiv.org/abs/0706.2432) has given an n+1 configuration for GHZ fidelity. [Zhou et al. 2019, theorem 4](https://arxiv.org/pdf/1902.07496) provides a linear lower bound on symmetric local settings. [The witness study is not set up.](https://arxiv.org/abs/1902.07869) considers the entanglement detection in the presence of noise. [Multi-quantum coherent scheme](https://arxiv.org/abs/1905.05720) also employs the highest-order Fourier term. This paper attempts to prove an exact lower bound under the condition that each grid can independently choose its axis, and provides evidence of energy symmetry changes, explicit counterexamples under the explicit anti-symmetry, and approximate static cost. No priority is given to the equivalent rank formulation of the covariant tensor. K4, the Fourier cancellation principle, and the contraction estimate of the binomial probability are not considered as new discoveries.

[11 target projection](results/projectors.csv) and [14: Coherent readout](results/isolate.csv) are consistent with matrix calculations within the same class of corresponding states. Code and conditions are given in [Reproduction Note](reproducibility.md). It is not equivalent to prove that a static correlation is equivalent to an experience. It indicates that, when the total energy symmetry is known, the external measurement choices required to identify a particular internal phase can be reduced, and precisely identifies the components that would be introduced by incorrectly breaking the symmetry.
