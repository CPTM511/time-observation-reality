# Who can remember which part of the history?

**Appendix N4: Different Implications of Incoherent and Readable Records Compared to Prediction**
From [Extreme example of phase control.](inaccessible-history.md). The information here refers to a readable information task. External records can be photons, measurement devices, other qubits, or parts of them. Is the subjectively experienced not a variable of computation.

## Exactly remember k−1 relationships, and the complete interference remains intact.

k binary branches, $m=2^k$. Path x is a prior. If the path is measured in the basis state Z, then the external system is in the state $|r_x\rangle$. Coherent whole

$$
{1\over\sqrt m}\sum_x|x\rangle|r_x\rangle,\qquad
 \langle r_x|r_x\rangle=1 .
$$

Let $\bar x$ denote bit-wise inversion. Each of the second branches is multiplied by i, and the last value is read as $Y^{\otimes k}$. Their expectations are:

$$
v={1\over m}\sum_x {\rm Re}\langle r_{\bar x}|r_x\rangle,\qquad V=|v|.
 \tag{N4}
$$

The derivation should focus on $S^\dagger Y S=X$, where $S={\rm diag}(1,i)$ holds. Thus, the final inspection actually compared x with $\bar x$. V is the total variation of the positive and negative indicators in this reading.

If the record is only written as $x_1\oplus x_j,\ j=2,\ldots,k$, and the labels are in orthogonal states, and the two sets of records are complementary, they are completely identical. External entities can accurately recite k−1 independent relationships, and these classical tags can be replicated any number of times. Exactly one of the individual guesses is correct, and the entire sequence is correct in half. $V=1$. If k≥2, then each individual coherence can disappear. Conversely, if one perfectly records any given digit in any other place, then there exists $V=0$.

Adding labels simply will miss the most important point. The effect of this interference is determined by whether the external environment can distinguish **Opposite branch pairs**. If the record is written separately for you, $|r_x\rangle=\bigotimes_j|r_{j,x_j}\rangle$, then $v=\prod_j{\rm Re}\langle r_{j0}|r_{j1}\rangle$ under the fixed phase above. The phase is optimized to reach the product of each mode. The relationship does not possess this decomposition, and it is not possible to bring the product formula of independent records into consideration.

### Three possible upper bounds are achievable.

Let any physical allowable measurement be made by the outside, yielding classical reading J. The total best success rate is G, the readable mutual information is $\sup I(x;J)$, the information Holevo is $\chi$, and the binary entropy $h_2$ is measured in bits. Set $p=(1-\sqrt{1-V^2})/2$. then

$$
G\le1-p,\qquad I(x;J)\le k-h_2(p),\qquad
 \chi\le k-1+h_2((1+V)/2).
 \tag{N5}
$$

**Prove it.** is free to inform c of the complementary number, and leave b. For this pair, the two equal prior pure states are given by $z_c$. Variance operator Non-zero on 2D support eigenvalue is $\pm\sqrt{1-z_c^2}$, So the best two-by-one success rate $(1+\sqrt{1-z_c^2})/2$. Concave and $V\le\mathbb E z_c$ first equation. The average state spectrum provides information Holevo about the pair $h_2((1+z_c)/2)$, and the most k−1 bits of the third equation are used.

For the middle one, fix c and any measurement. Let the posterior positive sign rate be t, and $u=2\sqrt{t(1-t)}$. Inner pair J average, $\mathbb E u=\sum_j\sqrt{P(j|0)P(j|1)}\ge z_c$ measured by triangle inequality and Cauchy inequality. Functions

$$
e(u)=h_2((1-\sqrt{1-u^2})/2)
$$

Strictly increasing. Write $w=\sqrt{1-u^2}$ as the second derivative of $({\rm atanh}(w)-w)/(w^3\ln 2)\ge0$. $H(x|J)\ge H(b|c,J)=\mathbb E e(u)\ge e(V)$ therefore. Proof. Mixed tagging can achieve the same upper bound by expanding the purification space.

**The same structure simultaneously achieves.** uses orthogonal subspaces with different numbering, and each pair consists of two records, namely $(\sqrt{1-p},\sqrt p)$ and $(\sqrt p,\sqrt{1-p})$. Directly reading coordinates is equivalent to knowing the identifier and a probability of error p. For example, $k=3,V=0.8$, the best overall success rate 0.8, can provide approximately 2.278 bits of information, and Holevo information can be approximately 2.469 bits. The two subsequent numbers are not equal. [Numerical verification](results/record_cost.csv)

### Which relaxation will invalidate the phase count conclusion?

If each early position copies the branch without loss to a coherent auxiliary state, the final state will be $m^{-1/2}\sum_x|x\rangle|x\rangle$. Look at the system alone, interference disappears. If the readout system and the support bit are simultaneously $Y^{\otimes k}$, the two readings are multiplied consistently at $(-1)^k$, changing the system end instrument symbol is the constant inverse. No local phase gate is required. At this point, the joint coherent information obtained is record-breaking, and the menu has been expanded. If you press the access button first, Z Copy to Uncontrolled Outside, Tracking that outsider will destroy the union prediction.

This allows the identification of the boundary of the previous theorem. Classical feedback, physically written but not read marks, jointly manipulable quantum storage, and uncontrollable environments all contribute to different experimental outcomes. Changing the base for the auxiliary bits does not alter the marginal frequency that has already been frozen.

## Two knows only the distribution of measurements, and at most, external records can predict the properties of another set.

Use a more general state. All external degrees of freedom are incorporated into purified E, denoted as follows:

$$
|\psi\rangle=\sum_{z\in\{0,1\}^k}|z\rangle|e_z\rangle,\quad
 w_z=\|e_z\|^2.
$$

External systems may take less records, but they must not retrieve new copies after the system has already read them out. Current data only reveals the Z base distribution w. If the measurement of each X is obtained as y. Care y arbitrary r separate binary combination $Ay$. It may be the entire string, a single bit, or whether the two are consistent or the global parity. Matrix A is full rank in the binary domain. L is A line space, C is a moving class, $W_C=\sum_{z\in C}w_z$ that travels through L.

**Theorem N4.** is constrained only by w, and the optimal prediction probability for the best external record is exactly equal to the maximum Holevo information.

$$
\begin{aligned}
 G_A(w)&=2^{-r}\sum_C\left(\sum_{z\in C}\sqrt{w_z}\right)^2,\\
 \chi_A^{\max}(w)&=H(w)-H(W).
 \end{aligned}\tag{N6}
$$

The same overall preparation achieves these two upper bounds for all A. The same external measurement output, after different post-processing, can achieve the first equation for all A. No claim is made that a classical readout achieves all Holevo information.

**Probabilistic proof.**, after the normalization, becomes the unnormalized external vector X.

$$
|f_y\rangle=m^{-1/2}\sum_z(-1)^{y\cdot z}|e_z\rangle .
$$

The normalizing operator for $Ay=a$ is $\sum_{Ay=a}|f_y\rangle\langle f_y|$. According to the orthogonal property of binary character, the cross terms where z and $z'$ are not similar are eliminated. Same phase must be taken from the group as a representative, $y_a$. Measuring effects on guess a, $M_a$, with total probability of success

$$
{1\over 2^r}\sum_C\sum_a
 \left\|\sum_{z\in C}(-1)^{y_a\cdot z} M_a^{1/2}e_z\right\|^2 .
$$

Use a as an orthogonal straight and indicator, with triangle inequality for z. The norm of the direct sum of each z is $\|e_z\|$, since $\sum_a M_a=I$. Get N6. Take $e_z=\sqrt{w_z}|z\rangle_E$, and the outside world will check every X to s. The probability of error $s\oplus y$ taking value u is

$$
m^{-1}\left|\sum_z(-1)^{u\cdot z}\sqrt{w_z}\right|^2 .
$$

The sum of $Au=0$ is equal to N6, therefore the answer using As is optimal.

**Information proves.** eliminates $\rho={\rm Tr}_E|\psi\rangle\langle\psi|$, $\Delta_A$, and X in the subspace of $Ay$. The purified state, after measurement, exhibits a non-zero spectrum on both sides of a.

$$
H(Ay|E)=S(\Delta_A\rho)-S(\rho)
 =D_2(\rho\|\Delta_A\rho).
$$

$D_2$ denotes the usual quantum relative entropy with base 2. Further measurement of Z will only decrease the relative entropy. Z distribution is evenly distributed as $W_C/2^r$ in each C because $\Delta_A$ is equal to the same mix of X flips for all $l\in L$. And...

$$
H(Ay|E)\ge r+H(W)-H(w).
$$

At the same time, $H(Ay)\le r$, provide an upper bound for the second equation. The orthogonal marker above makes $\rho$ an Z diagonal, y even and equal in both. The external records can be considered as a purification and discarding of some portion, with no better prediction.

### Two common pronunciations.

- If A is given as the entire string, then $G=(\sum_z\sqrt{w_z})^2/m$. The total mass of different rare events is important and cannot be estimated by discarding zero-counting grids.
- If only a non-zero mask l is specified, then $G_l=\tfrac12(1+\sum_z\sqrt{w_z w_{z\oplus l}})$. This examines how many times the entire distribution overlaps during a single specific flip. If only the total mass of certain categories is known, the upper limit is given in the class Cauchy inequality.

[Numerical testing](results/functions.csv) generates 84 tasks, each verified by standard purification and purification reaching the upper limit. Compute the probability and entropy directly from the condition density matrix, and compare them with N6; in the case of equality, the difference is less than $1.3\times10^{-13}$. [Ion-experiment reanalysis](ion-bounds.md) requires the processing of a single type of reading, with explicit handling of results that have not been seen before.

**It is not possible to infer what the environment recorded.** command $\rho=I/m$. If this is only an independent mixture of the external world and irrelevant to it, the probability of success in obtaining the X string is $1/m$. If the external system holds the maximum entanglement purification, the success rate is 1. All measurements performed only on the system are identical. It must be clarified that who has access to which records in the physical sense. The upper bound of the environment, the readings of the actual instruments, and the subjective experience are three different levels.

## III. How this work differs from previous studies

The relationship of the two paths coherence with distinguishability, path information and complementarities base entropy has been systematically studied. See [Wave-Particle Duality and Equivalence with Entropy Uncertainty](https://arxiv.org/abs/1403.4687), [Multi-path entropy framework](https://arxiv.org/abs/1512.09081), [Coherence and path information](https://arxiv.org/abs/1509.04592), [Precise quantification of multi-path knowledge](https://arxiv.org/abs/2601.13083). The optimal readout of a symmetric pure state is related to [square-root measurement](https://arxiv.org/abs/quant-ph/0005132). [Environmental redundancy record](https://arxiv.org/abs/quant-ph/0505031) and [Delayed-choice erasure experiment](https://arxiv.org/abs/quant-ph/9903047) also have independent literature.

The candidate increment is restricted to combining the complementary pairs, the common reachability of any set of binary linear readings, the phase budget for the complete history, and the finite count test. The two-state part of N5 has a mature theoretical foundation with respect to N6 's entire series of examples. This work does not exhaust all references to symmetry states discrimination or entropy measurement literature and does not claim sole priority for any single formula.
