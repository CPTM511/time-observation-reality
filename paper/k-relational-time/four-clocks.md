# Four clocks in the same world

Appendix K4 · E2 Theorem, E4 Model Numerical, L9 Attempt · 23 December 2026

**Main results** The four six-level clocks have the same total frequency differences and multiplicities, and the same return probability for each state at each moment. The spectral structure of the system before coupling is fixed. The combined state of the clock and the system must be stationary, and the state of the system must have the same specified form. The maximum number of coherence s that four bells can support.

$$
1,\quad 1/3,\quad (5-\sqrt5)/10\simeq0.276393,\quad 1/5 .
$$

Without connecting the clock to the system, the performance indicators of a single clock will not reveal any differences. If the experiment could directly measure the spectrum with energy tags, it would be able to distinguish four clocks alone. The same limitation applies to the aforementioned indicators.

## One, where does the problem come from?

[Page and Wootters 1983](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.27.2885) proposes that the correlation described in the overall stationary state can be locally evolved. Invariant time observation and condition dynamics are related as described in [Höhn, Smith and Lock](https://arxiv.org/abs/1912.00033). Mixed states and interactions will alter the conditions, as shown in [Related promotion](https://arxiv.org/abs/2204.11740). This work first sets the interaction to zero, while preserving the discrete limits of finite resolution and energy levels. What is being asked is **Reverse problem**. Given the entire condition curve that the system wishes to read out, can one find a globally static world that is compatible with the given clock?

Set clock and have integer energy spectrum $C=\{c_i\}$ and $S=\{s_j\}$ without degeneracy. Take the common energy unit $\hbar\omega_0$, and denote the dimensionless phase as $t=\omega_0 t_{\rm phys}$, with a period $2\pi$. The Hamiltonian is specified as $H_C+H_S$, and the tensor product is omitted. Read the covariant clock reading.

$$
|t\rangle_C=\sum_i e^{-ic_i t}|i\rangle,\qquad
 \mathcal E_C(dt)=|t\rangle\langle t|\,dt/(2\pi).
$$

Since energy is represented by distinct integer values, the integral equals the unit operator. These vectors do not need to be orthogonal, therefore continuous labels do not indicate that a perfect distinction can be made between any arbitrarily close moments.

If $[\rho,H_C+H_S]=0$, the total energy is partitioned into blocks of E. System Tabs for Each Piece

$$
I_E=\{j:E-s_j\in C\}.
$$

Within this block, $j$ uniquely determines the clock label $i$. Embed the block matrix into the system space by system-numbering it as $B_E\succeq0$. Conditioned on the clock, directly paired with the given.

$$
\langle t|\rho|t\rangle_C=e^{-itH_S}\sigma_0e^{itH_S},\qquad
 \boxed{\sigma_0=\sum_E B_E,\quad {\rm supp}\,B_E\subseteq I_E,\quad\sum_E\operatorname{tr} B_E=1.}
 \tag{K10}
$$

The trace on the left is 1, and the time reading is uniform relative to $dt/(2\pi)$. In reverse, place any matrix that satisfies the right side into the corresponding total energy block, resulting in a positive, normalized stationary entangled state, with the condition curve exactly matching. This is a necessary and sufficient condition. If a general covariant clock is used, and each block is multiplied term by term with an appropriate transposition of a positive semi-definite, unit-diagonal nuclear kernel, the result remains positive semi-definite and maintains its support. Allow the use of this clock to expand the feasible set of K10.

There are three points that are easily confused.

- If the total energy is defined as the unique E, then the entire curve must be supported by this block. If only static, E may be mixed together. Even if mixing is allowed, the entire support of pure $\sigma_0$ must be contained within some $I_E$, since the sum of a rank-one matrix consists of all its elements on a single line.
- From the above equation, we obtain $i\partial_t\sigma(t)=[H_S,\sigma(t)]$. Spectrum, sign, period, and decomposition have been incorporated into the premises, and the derivation provides a rule for marking one system with a reading of another, without arbitrarily selecting the Hamiltonian of the universe. Finite period cannot identify how many times it has gone through.
- For any composite state, let $\mathcal T$ be the average total energy. Only the observation of **Common translation invariant**, $\rho$ and $\mathcal T\rho$ are completely identical for all these observations. If the initial point of external evolution is uniformly erased, the same average is produced. A single joint record can only be inferred within this equivalence class and cannot be used to exclude external parameters.

## What energy gaps can be combined to form the historical?

The necessary condition is that $s_j-s_k$ must be equal to the difference in energy of $(\sigma_0)_{jk}\ne0$. When C is a continuous integer interval, this condition combined with $\sigma_0\succeq0$ is also sufficient. In ascending order of $s_j$, eliminate Cholesky from the lowest energy. If the diagonal elements are zero, the corresponding rows and columns are zero due to positivity. Otherwise, subtract the sum of the column products divided by the diagonal elements, and the remainder is positive semi-definite Schur. This column concerns only labels whose energy difference does not exceed the width of a clock, and all can be placed in the same $I_E$. Eliminate any new elements that do not exceed the width, and the recursion follows. This is a special case of [String Chart Half-Definition](https://hankyang.seas.harvard.edu/Semidefinite/Structure.html).

For the missing tone series, all individual frequency differences pass, yet no block can accommodate the pure state. A simple example is $S=C=\{0,1,3\}$, where each total energy is at most associated with two different system labels. If the clock spectrum is changed to $3-S$, the total energy 3 is exactly three system labels. Two scenarios support the same single-clock retracing probability, but only in the latter scenario is an equal-weight pure state history allowed.

More loosely, consider the fidelity of $\sigma_0$ with respect to $|u\rangle=d^{-1/2}\sum_{j=1}^d |j\rangle$. Write $k=\max_E|I_E|$, then

$$
\max\langle u|\sigma_0|u\rangle=k/d .
$$

Each positive block has an overlap with u not exceeding the square root of the trace of the support on u, and the maximum block's equiangular pure state bound. The principle is related to [Multi-level coherent number witnesses](https://doi.org/10.1103/PhysRevX.8.041007). All matrix elements are retained, leading to a stronger criterion.

## Three identical frequency differences, four different limiting limits.

To reproduce

$$
\sigma_v=(1-v)I/d+v|u\rangle\langle u|,\qquad 0\le v\le1 .
$$

v is the common scaling of all off-diagonal elements of equal-weight pure states. Take

$$
S=\{0,1,4,10,12,17\},\qquad T=\{0,1,8,11,13,17\}.
$$

These two point sets are [Bloom 's classical counterexample](https://doi.org/10.1016/0097-3165%2877%2990013-9) and [Specific points listed by Ranieri et al.](https://arxiv.org/pdf/1308.3058). The difference on both sides is exactly 1, 17, 14, and 15, with each appearing only once. Therefore, $d^{-2}|\sum_{c\in C}e^{-ict}|^2$ is the same for all four clocks. d is equal to 6. $17-S$ acts on each element individually.

|Bell C|Maximum number of system labels supported simultaneously|The maximum equal-weight fidelity of any state.|Max. v for $\sigma_v$|
|---|---:|---:|---:|
| $17-S$ | 6 | 1 | 1 |
| $17-T$ | 3 | 1/2 | 1/3 |
| $T$ | 3 | 1/2 | $(5-\sqrt5)/10$ |
| $S$ | 2 | 1/3 | 1/5 |

The second and third rows in the table have the same maximum block size. Distinguish the occupation of the same energy level in different blocks.

### Achievable structure

In equation K10, multiply each block by $d/v$. All required off-diagonal elements are 1, and each label's diagonal elements are $1/v$. The differences in frequency are not repeated, so each pair of labels is located in exactly one common block. If the sum of allocations has not been exhausted, the available energy eigenstates can be fully utilized. Assign the system energy value as the label.

- $17-S$ uses a six-order block with all 1. S uses all binary blocks, each containing 1, and each energy level appears five times.
- The tripartite block of $17-T$ is $\{0,1,17\},\{0,10,12\},\{1,4,10\},\{4,12,17\}$. There is a binary block $\{0,4\},\{1,12\},\{10,17\}$. Take all 1, and each energy level appears three times.
- The trinary block of T is $\{0,4,17\},\{1,4,12\},\{1,10,17\}$, and all of 1 are taken. Note $A=\{0,10,12\}, B=\{1,4,17\}$. Three binary edges in A are also taken from 1. Three other cross-group $(0,1),(10,4),(12,17)$, in order of listing

$$
\begin{pmatrix} z & 1\\1& 1/z\end{pmatrix},
 \qquad z=(\sqrt5-1)/2 .
$$

The matrix is rank one and positive semi-definite. The total use of each tab in A is $3+z$ and $2+1/z$ in B, which is equal. Taking the reciprocal gives the listed v.

### Proof of the upper bound

Each energy level is assigned a positive length $l_j$. The first three simple equal-dose constructions are taken as 1. Take T for A length 1 and B length z. Construct the system matrix W with diagonal elements $l_j^2$. There's more than two of them $I_E$ Internal, Use length as $l_j$, vector Press the original one vector Weighted and zero real vector Do it Gram matrix. Binary blocks meet the triangle conditions by using the opposite direction, modulus as specified above in vector, and the tri-strength of T is $1,z,z$. The squares are single. Since each label appears only once, these instructions are non-conflicting. $W_{I_E}\succeq0$, therefore, has an $\operatorname{tr} W\sigma_0\ge0$ for any viable state.

For binary cross-group edges, the rank of the original matrix is $(\sqrt z,1/\sqrt z)$, and the witness block is $(1,-z)^\top(1,-z)$, which are orthogonal. Other structures are determined by the zero vector and the zero inner product. All blocks reach zero at the critical $v_*$ values.

$$
\operatorname{tr}W\sigma_v=\frac{\operatorname{tr}W}{d}(1-v/v_*) .
 \tag{K11}
$$

Any higher v violates the necessary condition. Lower v can be achieved by mixing with a uniform diagonal state. W itself does not need to be positive semi-definite; only the individual allowed sub-blocks must be positive semi-definite.

## IV. General Calculation Formula

If any system frequency difference is absent within the clock, then $v_*=0$ occurs. All frequency differences can be paired, and each pair of system labels corresponds to a unique block. Allowed blocks are classified by different E. Definitions

$$
r_I(l)=\big(2\max_{j\in I} l_j-\sum_{j\in I}l_j\big)_+ .
$$

Yes.

$$
\frac1{v_*}=\max_{l_j\ge0,\,\sum l_j^2=1}
 \sum_I\left(\sum_{j\in I}l_j^2-r_I(l)^2\right).\tag{K12}
$$

This also explains why different weights were assigned to different positions in the previous construction.

**Prove it.** The original problem is equivalent to finding a positive semi-definite matrix $X_I$ within each block, where the off-diagonal elements are 1, and the diagonal total of each label does not exceed t, while minimizing t. If a monatomic block is encountered, it may be directly discarded. Existence of a strictly feasible solution requires increasing each diagonal element and t sufficiently. Introduce the multiplier $y_j\ge0$ into the budget constraint to eliminate t, resulting in $\sum y_j=1$. Strong duality for finite-dimensional positive semidefinite optimization problems states that the optimal value equals the maximum of the minimum weighted diagonal sum of each block. For a block, if $Q\succeq0$ and $Q_{jj}=y_j$, then

$$
\sum_{j\in I} y_j (X_I)_{jj}
 \ge \sum_{j\in I} y_j-{\bf1}^\top Q{\bf1}.
$$

This is the rearrangement of $\operatorname{tr}(Q X_I)\ge0$. The diagonal elements can be freely adjusted and strictly positive definite, and the dual constraints of introducing diagonal variables in an iterative manner are exactly $Q_{jj}=y_j$, allowing for the attainment of optimal lower bounds, while the y boundary also applies. Let the matrix Gram be written as Q, then the last quadratic form equals the modulus of the sum of a vector of length $l_j=\sqrt{y_j}$. The smallest modulus is $r_I(l)$. The lower limit is triangle inequality edible, sufficiency can rotate by segment, and the length c can be added to the range $[\max(a-c,c-b,0),b+c]$ at $[a,b]$. By a single segment. Combining is defined as K12. If there are multiple matches for the frequency difference, the contribution of each block to the same off-diagonal element must be optimized, and they should not be treated as independent contributions.

### Allowing for ordinary correlation, when still required to entangle.

If the four states are entangled, then the exact bound is given by $v\le1/d=1/6$. The total energy group is calculated in sequence, and the rest frame remains invariant. For any normalized product vector $x\otimes y$, each pair of ordered non-diagonal elements corresponds to a unique frequency difference, and the two sets of ordered frequency differences are matched one-to-one. And...

$$
\sum_{j\ne k}|(\sigma_0)_{jk}|
 \le\sqrt{(1-\sum_i|x_i|^4)(1-\sum_j|y_j|^4)}
 \le1-1/d .
$$

The first step is Cauchy–Schwarz, and the convex mixture remains valid. Left side, the target is $(d-1)v$. The equally weighted sum of the product vectors exactly gives $v=1/d$, and the lower values are achieved through diagonal mixing. This result also applies to any d that satisfies one-to-one pairing. The emergence of conditional evolution does not prove entanglement. If the whole is defined as **Single** energy shell, which is divisible and non-degenerate, only the diagonal states of the system are allowed. Each product vector of the mixed system must lie within the shell, and all combinations of the product support possess the same total energy, and each may occupy only one energy level.

### The gap obscured by the same indicators can be expanded.

Take any non-repeating positive d set S, such as $s_j=2^j-1,\ 0\le j<d$. Let the maximum value be M. Each difference $2^i(2^{j-i}-1)$ is determined by two exponent s, first i and then j. k subsystems are composed with $2M+1$ as the base for integer positions, and the system and the two types of clocks take S, S, or $M-S$ in each position. All single-clock return probabilities remain the same, as the factors multiply. The total energy is calculated without carry-over and the maximum block size is multiplied. So one clock allows the joint system to have an pure state condition for fidelity to 1 and the other to only $(2/d)^k$, even if the transposition is allowed to be relevant. The system dimension and the required energy range also increase with k, and [42 Test Item](results/dilation.csv) fails to conceal these costs. The frequency difference is accounted for by the maximum block formula, and thus only the maximum block formula was used here.

## Five. How to read out, not consider small deviations as precise resonance.

Total energy is denoted by H. Consider the mapping of the general state $\rho$.

$$
(\mathcal A\psi)(t)=e^{iH_S t}\langle t|\psi\rangle_C,\qquad
 \mathcal C(\rho)=\int (\mathcal A(t)\rho\mathcal A(t)^\dagger)\,\frac{dt}{2\pi}.
$$

The integral of $[-\pi,\pi]$ is taken. The trace is always equal to 1, and equals $\sigma_0$ after applying K10 to $\mathcal T\rho$. In other words, if only the records after removing the common phase are used, even though external parameters are evolving, all of the above upper bounds still hold. The eigenbasis of measurable quantity W is determined and measured in the clock phase rotation basis. Alternatively, the nominal phase can be selected with equal probability, using the normalized $|t\rangle/\sqrt{d_C}$ for binary projection; in case of success, the system measurement value multiplied by the clock dimension $d_C$ is contributed; in case of failure, zero is counted. Only those that are not excluded will be counted in the calibration of the system when there is an error.

All total energy is between 0 and 34. L equal spaced phase states, if $L\ge35$, then all non-zero gap energies are suppressed in the discrete average. Only the formation of the phase itself in the context of a valid probability measurement is required, $L=18$ is sufficient. At this time, the total energy difference between the two layers is 18. In [Lattice verification](results/grid.csv), when L of T was 18, the projective base was about $3.4\times10^{-15}$ and the combined W was the smallest eigenvalue −1. Ideally, this value should not be negative without mixing. 35 is the sufficient design used here, without claiming to be the minimum for all readings.

Let the total energy diagonal offset be $\Delta$, and after eliminating the common constant, $\|\Delta\|_{\rm op}\le\delta$. The unit remains $\hbar\omega_0$. Under a precise or above-mentioned non-combined disassembly design, $\mathcal A$ equals build up from the combined space to the band t vector space is isometry. Let $\widetilde{\mathcal A}$ be the phase with the offset. Expanding term by term,

$$
(\widetilde{\mathcal A}\psi)(t)=\sum_{j\ge0}
 \frac{(it)^j}{j!}(\mathcal A\Delta^j\psi)(t).
$$

So $\|\widetilde{\mathcal A}-\mathcal A\|\le e^{\pi\delta}-1$. Using the unselected linear readings.

$$
|\operatorname{tr}W[\widetilde{\mathcal C}(\rho)-\mathcal C(\rho)]|
 \le (e^{2\pi\delta}-1)\|W\|_{\rm op} .\tag{K13}
$$

For example, if the T clock is observed in the $\sigma_{0.31}$, the negative vector balance after W normalization is approximately 0.04184. When no other errors are present, a diagonal phase shift less than approximately 0.00652 is still insufficient to explain the negative value. Additional budget must be reserved for statistical, preparation, inter-symbol interference, and substrate deviation. [260 resonance check](results/detune.csv) covers four types of tuning forks and five magnitudes of deviation. K13 is restricted to phase implementation within a single time window, and **Nothing.** demonstrates that the infinite-time average or real energy is valid for any small out-of-phase continuity. The long-term average can separate any non-zero frequency difference, completely altering the energy block.

## Six. The Boundary of the Conclusion

[Four states that reach the boundary.](results/clock_states.csv), [Four witness matrices](results/clock_witness.csv), [Each energy block](results/energy_shells.csv), [121 time point, repeated per hour.](results/histories.csv), and [Summary](results/clock_summary.csv) respectively provide the results. The maximum probability of return for a single clock is approximately $1.78\times10^{-15}$, and the maximum difference of the conditional curve is below $2\times10^{-15}$. The determination of the distance to the historical equality remains dependent on pre-defined system labels. Directly defining the required historical conditions as the measured conditional curves and declaring the arrival of time from this would result in a circular argument.

Earlier work has revealed [The ambiguity of the clock's choice](https://doi.org/10.1103/PhysRevD.77.063506), the ambiguity of the difference set, and the sparse positive matrix decomposition. The present candidate increase is a fixed system, fixed single-clock return probability, and an **All-block constraints** that allows for a repetition of history, giving four sharp lines and limited phase readout disharmony estimates. No regard for the energy level sets or general duality as new discoveries. This result does not address why the world exhibits this spectrum, why observers can only experience a single moment, or why a single result exists. Even without eliminating the extra dimensions and the hypothesis of consciousness participation, the same results are still derived from ordinary quantum theory.
