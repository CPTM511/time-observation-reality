# R1 · Two directions and the same interference pattern

**A connection that can be overturned by experiment.** presents the quantum clock with two opposite evolutions and marks the paths for both possibilities. Prepares many identical systems, sometimes checking path coherence, sometimes selecting a method to determine which branch of the clock is moving. Even if each reading is compatible with the stripes, these readings may not originate from the same classical direction record. The visibility upper bound for **Exactly reaches** can be given, calculated entirely from the frequency of all results, without depending on unknown joint tables between readings.

**Example.** names the two paths as Path A and Path B, each with equal probability. The first reading has an 75% opportunity on A light on, and never light on B. Second reading is exactly the opposite. In the classical recording model described in this work, the recording allows for a maximum of **25%** visibility. Quantum tagging can simultaneously achieve two tables and **50%** visibility. Only one restriction on 25% is removed when considering any single table. This is provided by theoretical prediction. When instruments are imperfect, [The scheme with finite error.](noise.md) should be employed.

## 1 confines the hypothesis to a checkable scope.

Use the two-dimensional path system A as the basis for $+,-$, and measure them as Z. Quantum marking exists at B. Preparation is identical, and the measurement settings are independently randomly selected after preparation. Definitions

$$
V=2|\rho^A_{+-}|,\qquad
 p_{iy}=\Pr(y\mid+,i),\quad q_{iy}=\Pr(y\mid-,i),\qquad
 f_i=\sum_y\sqrt{p_{iy}q_{iy}},\quad f=\min_i f_i .
$$

Two equal weights. The normalized sinusoidal amplitude obtained from the isophote coincident measurement is $V$, and a single-phase $\langle X\rangle$ only provides its lower bound. $f$ uses the fidelity convention. The results set of method $i$ is limited and includes unregistered and failed outputs. Each possible reading of A, Z, and B, or the measurement of A 's interference. Phase cannot be selected based on the result of this marking. The process must exclude the setting of B to A and the selection of the prepared sample.

**Model C.** has a classic record $\lambda$ at first, distributed as $\mu$. A given record, A has a legal quantum state $\rho_\lambda$ and the same state is responsible for answering two complementary path measurements. Each pronunciation of B should be answered according to $K_i(y|\lambda)$. Allow any dimension, additional randomness, and related noise. This is the projection of the local hidden state model from B to A on finite data, referencing [Wiseman, Jones and Doherty](https://arxiv.org/abs/quant-ph/0612147). It encompasses separable states, and its negation still requires A to be trusted, and does not achieve complete device independence. It also allows for the recording of a variable that is a predictive variable, without requiring that a particular path has already been selected.

**Model Q.** allows A and B to coexist in any quantum state, and the different readings of B are incompatible.

**Optional additional conditions.** If there is an independent physical justification, you can require that the records in C have a pair of $R^2=1$ under the exchange path and $Q=R_*P$, of which $P,Q$ is the probabilities of the records after the given path. Unexamined, one cannot infer this matter from the surface of two equal weights. The first conclusion does not require this condition.

## 2: What is the exact upper bound of the given arbitrary reading?

**Quantum mechanics** is $V_Q=f$. Overall purification, written as

$$
|\Psi\rangle= (|+\rangle|b_+\rangle+|-\rangle|b_-\rangle)/\sqrt2 .
$$

Each operator of each marked read is decomposed into $\langle b_-|b_+\rangle$, and Cauchy–Schwarz is given as an upper bound for $f_i$. Take two normalized vectors and let their inner product be a real number $f$. $i$ is mapped by a distance-preserving transformation to two sets of vectors.

$$
\sum_y\sqrt{p_{iy}}|y\rangle|u\rangle,\qquad
 \sum_y\sqrt{q_{iy}}|y\rangle|v\rangle,\qquad
 \langle v|u\rangle=f/f_i .
$$

When $f_i=0$ is satisfied, any auxiliary vector may be taken. Two groups of Gram matrices are identical, and the isometry exists within the original formed space. A further measurement of $y$ is sufficient, as a single pair of pure marked states is sufficient to achieve all the specified readings. Add a phase to A to continuously decrease the visibility. No requirement is placed on any arbitrary measurement axis to achieve equality.

**Classical recording domain.** Definitions

$$
H(t)=\max_i\sum_y[(1-t)p_{iy}-(1+t)q_{iy}]_+,\qquad -1\le t\le1 .
$$

The left is extended as $-2t$, and the right is extended as 0. Only include the tables that swap two rows each time there is an additional requirement to reverse the correspondence. If the line is $t_j$ and the angle jumps at the end point,

$$
\pi_j=\tfrac12(H'_+(t_j)-H'_-(t_j)),\qquad
 \boxed{\quad V_C=\sum_j\pi_j\sqrt{1-t_j^2}.\quad}
$$

Whether or not there are zeros in the table is established.

**Prove it.** is defined in terms of C as $P=2\rho_{\lambda,++}\mu,\ Q=2\rho_{\lambda,--}\mu$. Both are unified, $S=(dP-dQ)/(dP+dQ)=\operatorname{tr}(Z\rho_\lambda)$. By the second-order sub-form, non-negative and phase triangle inequality,

$$
V\le \int\sqrt{1-S^2}\,d\mu=\int\sqrt{dP\,dQ}.
$$

Given any record, one may take the value of the pure state with non-zero off-diagonal elements and constant diagonal elements.

The posterior difference of each reading method is $S_i(y)=(p_{iy}-q_{iy})/(p_{iy}+q_{iy})$, and $(p_{iy}+q_{iy})/2$ is taken as the average. Zero-probability cases are ignored. $2E(S-t)_+\ge H(t)$ for $S_i=E[S|y,i]$, Jensen In reverse, the convex hull of the line, with a boundary slope of −2 and 0, leads to $\pi$ being a zero-mean probability distribution, and twice the positive part of the expected value is equal to $H$. It rules every $S_i$ on the buff. The binary experiment's Blackwell comparison or finite martingale coupling yields a nuclear state from each $\pi$ starting point, and $dP=(1+S)d\pi,dQ=(1-S)d\pi$ is restored to its original table. If the reversal table is added, the law remains symmetric, and $R(S)=-S$ is taken. Finally, $s\mapsto-\sqrt{1-s^2}$ is a convex function, hence the minimal distribution that dominates all readings simultaneously maximizes visibility. Details are available in [Multiple proofs and pollution expansion](../p-reversed-video/multiple-readouts.md). Proof.

This process also provides an explicit, separable model. Construct an orthonormal basis of $t_j$ to represent B with probability $\pi_j$, and use the diagonal reading for the path. This implies that only improving the proof is insufficient to tighten these bounds; to achieve stronger restrictions, new observable quantities or physical conditions must be introduced.

## 3 The simplest separation

When the reading is performed in a single direction without any reversal requirements, the recording is set to the specified output, $V_C=V_Q$. If there is a reversal requirement, let $p,q$ be the probability of the light being on, and $d=|p-q|,\ a=1-|p+q-1|$, then:

$$
V_C=1-a+\sqrt{a^2-d^2}.
$$

Using the same table and swapping two rows without assuming symmetry, the bound is obtained. Any multi-output measurement along with its swap table satisfies $V_C\ge f^2$, since $P=p\otimes q,\ Q=q\otimes p$ achieves the merging of root fidelity $f^2$ by swapping two components. $p=1-f^2,\ q=0$ is equal to the set of all possible states. Such a reading differs from the correct one by at most $f-f^2\le1/4$. The configuration at the beginning exactly satisfies the global equality. [Optimal solution of additional settings](optimal-direction.md) proves that the upper bound remains the same even when the two binary readings are completely free.

**What is the difference from the usual complementarity?** total variation of the best single-species estimate path, $D$ see $V^2+D^2\le1$, see [Englert 1996](https://doi.org/10.1103/PhysRevLett.77.2154). $V=1/2,\ D_{\rm light on}=3/4$, sum of squares only $13/16$ in the example. The new test employs multiple directionally biased conditional distributions to specifically constrain whether they can share a classical record. Only one correct rate is reported in each setup, which results in a loss of discriminant power.

## 4 ensures that the label truly comes from a clock.

Let $H_B=\hbar\theta\sigma_x/\tau$, initial state $|0\rangle$, and let the clock evolve according to the reference frame $+\tau$ and $-\tau$. Two states are $\cos\theta|0\rangle\mp i\sin\theta|1\rangle$, with their conjugate exchanged, $2\theta=\arccos f$. The axes for reading can be globally rotated to any equivalent basis. Time-independent Hamiltonian, initial state pure, and two numbers located on the same orbital condition.

$$
2\tau\,\Delta H_B/\hbar\ \ge\ \arccos f
$$

[Mandelstam–Tamm The geometric form of velocity.](https://arxiv.org/abs/1209.0362) is applied here. The pure marked internal absolute value of the table is at most $f$, hence the presented lower bound holds. The construction is taken at equality. If a real quantum clock and two clock paths are used, two real time delays and couplings should be assigned, with [The study of the invariant time delay.](https://arxiv.org/abs/1105.4531). The relative phase can be generated by forward pulses, and the coordinate time does not need to reverse. The state-of-the-art system differs from the total records lost by the marker during reading, not including the energy costs associated with preparation, reading, or resetting.

## 5 discusses the significance of the unified hypothesis in relation to existing research.

* From the direction of the film, to the quantum clock, two questions share the same statistical object, that is, the posterior difference of the two possibilities after the recording. The former must retain the least amount of directional information, while the latter still retains a certain degree of coherence. Ordinary human responses do not require superposition, and human consciousness is not involved in any quantum prediction.
* Binary comparison grid has [The proposition 16 of Bertschinger and Rauh.](https://arxiv.org/abs/1401.3146), quantum verification region is [Buscemi and Gour](https://arxiv.org/abs/1607.05735), and dispersion is [Hirche and Tomamichel](https://arxiv.org/abs/2306.12343). [Reverse preparation fidelity](https://arxiv.org/abs/1006.0302) requires the preparation of a given pair of classical variables, and this paper only requires the reproduction of the specified table and path coherence. Two feasible sets are different.
* The upper bound indicates the condition for excluding a certain record in an observational projection. It cannot be inferred that the unique result has been selected, that observation leads to collapse, that the quantum clock possesses experience, or that humans and the clock use the same underlying physical mechanism. Remove all additional assumptions, and all of the above predictions remain valid.
