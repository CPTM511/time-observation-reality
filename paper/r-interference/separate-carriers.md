# R8 · Can two carriers store the information separately?

**Testable question.** can read out the path of a system in two different ways and observe interference between the two paths. Could the first type of data come from one device and the second type from another, and are they merely coincidentally related? Allow two devices to share random information, including quantum entanglement, provided that the readings from both devices can be taken together. The following provides the precise boundaries for such an explanation, along with a direct scoring method for counterexample.

First, consider the simplest example. The probability of correctly identifying the direction is approximately 93.30%, and there are two conditions for lighting up, each with a probability of 75% of lighting on the specified branch. Two lighting operations are mutually incompatibility. If the direction reading can be completed in conjunction with any one of the lamp operations, the maximum visibility of the interference fringes is **25%**. A quantum marked entity allows reaching **50%**. This time, "the lighting is quantum, but the direction recording is separated" can also be treated as a specific competing theory for examination.

## 1 General Conditions and Proofs

Balance path is $+,-$, coherence $V=2|\rho_{+-}|$. A primary reading $N$, with distribution $P_n,Q_n$. There are several pronunciations, $F_i$, each corresponding to a table, $p^i_y,q^i_y$. Unlike R1, here **Only requires** $N$ has joint measurement for each $F_i$ and each combined $N$ has the same operator edge. No requirements are imposed between different $F_i$. See only the same $N$ output frequency and not enough to prove the same operator edge. The measurement of two non-overlapping quantum systems must satisfy this requirement. Regarding the background of common reading and projection expansion, see [Pellonpää, Designolle and Uola](https://arxiv.org/abs/2208.13588).

For each $i$, take two non-negative tables $p^i_{ny},q^i_{ny}$, and use $(P,p^i)$ and $(Q,q^i)$ as the margins on each side. if the maximum visibility is allowed by compatible reading

$$
\boxed{\quad V_{\rm sep}=\max \sum_n h_n,\qquad
 0\le h_n\le\sum_y\sqrt{p^i_{ny}q^i_{ny}}\quad(\text{all }i,n).\quad}
$$

Index sep denotes a separable reading, and no requirement is made for the overall quantum state to be separable. Replace each square root with an upper bound of an auxiliary variable to convert the problem into a second-order cone programming problem, where the unknown joint table is an optimization variable.

**Upward.**, after $N=n$ is given, the unnormalized state of the path is fixed, and the absolute value of the off-diagonal elements is twice recorded as $h_n$. It is determined by the operator $N$ and is independent of the reading chosen. Take this one second moment Press $y$ Split into joint measurement Positive Matrixs, For each item determinant nonnegativity gives the constraint, And finally $n$ summation take triangle inequality.

**Accessibility.** defines the first carrier as an orthogonal register $n$. The second carrier can also remember $n$ and include a quantum bit. Sum the two vectors with weights $P_n/2,Q_n/2$ within each $n$, and the inner product of the marked vector is $h_n/\sqrt{P_nQ_n}$. [R1 's isometric construction](common-fringes.md) can simultaneously support each of the given condition tables. A probability-zero state is directly used by another preparation. Different $n$ s are mixed, and the off-diagonal elements take the same direction, reaching the aforementioned values. For these statistics, **Allowing separate compatibility and separation on two different carriers with completely identical boundaries.**. This does not imply that every real apparatus can be disassembled without damage into two parts.

## 2: Complete criterion for binary case

The positive probability of $N$ on two separate items is $(1+D)/2,(1-D)/2$, and $D\ge0$. The probability of correct direction is $(1+D)/2$. Two markers have a probability of illumination $(s,e)$ and $(e,s)$. Definitions

$$
h(t)=|s-e|+|1-s-e|\,t,\qquad
 G_{V,D}(t)=\tfrac12\sum_{\pm}\sqrt{(1\pm Dt)^2-(1-t^2)V^2}.
$$

**necessary and sufficient condition** for

$$
V^2+D^2\le1,\qquad h(t)\le G_{V,D}(t)\quad(0\le t\le1).
$$

**Prove it.** is exchanged, $N$ is flipped, and the two bulbs are swapped, and the table remains unchanged. Interchange any feasible solution with its counterpart and the concavity of the square root remains feasible. If coherence is required to be $V$, then each grid should have $h_n=V/2$. As in the preceding section, within each $n$, one only needs to take the inner product of $\chi=V/\sqrt{1-D^2}$ 's two pure states. Can any given bright lamp be attributed to the given quantum state, which is associated with a classical label, is equivalent to determining whether it lies within the convex region formed by all binary effects.

The big value for each of the weights is $(1-t,-1-t)$
$(1-t)P_n|\psi_{n,+}\rangle\langle\psi_{n,+}|-(1+t)Q_n|\psi_{n,-}\rangle\langle\psi_{n,-}|$
The sum of the principal eigenvalues. The sum of the two is $G_{V,D}(t)-t$. Alternating the path, taking the event of the bright lamp, and allowing both symbols $t$, the strongest condition on the left is $h(t)\le G_{V,D}(t)$. Only same-sign weights are assigned to probabilities between 0 and 1. The support function has been evaluated for all directions, therefore it is sufficient. If $D=1$, then $V=0$ must hold, and any table can be realized by complete directional records. If there are additional pairs of identical reading methods, they can be verified separately, and they can use the same set of conditions for the pure state.

**The use of prior knowledge without relying on the original prior.** experiment can directly take $v=\langle X_C\rangle,\ D=\langle Z_C N\rangle$, and define $s,e$ as the joint event according to [R3](noise.md). Half of the trials are reversed, and the path remains unchanged, X. Thus, the symmetry table remains constrained by the compatible model. $|v|$ is a necessary condition for $V$. If there are still unrecorded information before the reversal, it cannot be claimed that it also conforms to the compatibility description.

## 3 how much more can you tell the outside world?

All external factors not subjected to the trial should be combined into a system E, and let it select the optimal direction for the determination of the reading. The trace distance $D_E=\tfrac12\|\rho_E^+-\rho_E^-\|_1$ of the E status given by two paths is the advantage of the best binary discrimination. The pronunciation on E is compatible with that on the test mark, and thus the restrictions of the previous section apply equally. This enables joint quantum measurement between the outside and the inside, as well as the entanglement of it with a marked entity prior to the measurement. It shall be ensured that no new messages are received by the external party during the marking readout.

**If there is no faulty light and $s<1$**: There is a simple and precise bound.

$$
\boxed{\quad V_{\rm sep}=\sqrt{1-D^2}\sqrt{1-s},\qquad
 D_E^2\le 1-\frac{V^2}{1-s}.\quad}
$$

The proof is in two grids, $q_{n,\text{bright}}=0$, therefore $h_n^2\le (P_n-p_{n,\text{bright}})Q_n$. $V/2$, i. e. $p_{n,\text{bright}}\le P_n(1-\chi^2)$, summation to $s\le1-\chi^2$ for each cell in symmetry. Allocate the lights in proportion. Example taken as $s=3/4,\ D=\sqrt3/2$. Once the experimental data $V=\sqrt{1-s}$ is obtained, even if all the remaining external factors are combined, it is still impossible to distinguish the two branches. The absence of any observed errors does not prove that the true error rate is zero; a finite sample must be analyzed using an allowance for errors.

**Even with a wrong light.** vs. $0<t<1$, $G_{V,D}(t)$ at $V>0$ dropped sharply with $D>0$ because $x\mapsto\sqrt{x^2-a}$ is hard in the right dent. Therefore, provided that $h(t)=G_{V,0}(t)$ at an interior point, it is required that $D_E=0$. Only at point $t=0$ tangency is insufficient; the equilibrium method of reading can be replicated for many external records. Information redundancy and classical objective reality are discussed in [Blume-Kohout and Zurek](https://arxiv.org/abs/quant-ph/0505031). This conclusion only excludes the independent identification of the binary label, and does not prove the factorization of the entire path state with E. More significant results are required [The next section of the measurement certificate.](qubit-certification.md).

## 4 A fixed linear contradiction.

Take $t=1/\sqrt2$. Function $G_{V,D}$ is concave with respect to $(V,D)$, and each $\sqrt{x^2-y^2}$ is within the positive cone of X. At $V=D=2/3$, take the support plane. The function value $2/\sqrt6$, with the first partial derivative equal to $-2/\sqrt6,-1/\sqrt6$. So as long as the two records are separate readout, there must be

$$
\boxed{\quad W=2v+D+\sqrt6(s-e)+\sqrt3(1-s-e)\le4.\quad}
$$

Any quantum realization will have $W\le3\sqrt2$ and [R9](qubit-certification.md) providing spectral proof. The upper limits on both sides can be attained. If $N$ is taken as the optimal reading of all external factors, then $4-2v-\sqrt6(s-e)-\sqrt3(1-s-e)$ can be considered as a conservative upper bound of $D_E$. The actual $N$, when present on the trial marker, cannot be equated with the external reading.

## 5 which experiment can bear the sound of even noise?

Prepares two paths with the same pure marked states, vectors $f_0$, Bloch, $(\pm D_0,0,f_0)$, $D_0=\sqrt{1-f_0^2}$. $N$ reads the horizontal axis, and the two axes are marked with $(\pm\sqrt{1-z^2},0,-z)$. With probability $1-R$ replaced by white noise, all binary read methods exhibit a uniform response to white noise. then

$$
v=R f_0,\quad D=R D_0,\quad s,e=\tfrac12[1-R f_0z\pm R D_0\sqrt{1-z^2}].
$$

Command $x=D_0^2,\ y=t^2,\ g^2=x+y-xy$. The same $t$ drops $z=f_0t/g$, which maximizes $h$ to $Rg$, and also reaches any binary projection that can be supported. substituting $G$ squared, critical strength is

$$
1-R_{\rm crit}^2=\frac{xy(1-x)(1-y)}{(x+y-xy)(1-xy)} .
$$

Specifically, let $a=R^2g^2,\ b=R^2xy$, and the equation is $a+b/a=1+b-R^2f_0^2(1-y)$. Take the root of $a\ge\sqrt b$. Due to $g^2\ge2\sqrt{xy}-xy$, the root satisfies the requirements. When $R$ increases, $h$ strictly increases, and $G$ decreases, hence the critical point is unique. At a given value of $xy$, the numerator is maximized at $x=y$ and the denominator is minimized. Command $x=y=l$, residual $l(1-l)/[2+l(1-l)]$, maximum at $l=1/2$.

So $f_0=D_0=1/\sqrt2,\ z=1/\sqrt3,\ R_{\rm crit}=2\sqrt2/3$. At this time, there is $W=3\sqrt2 R$. The acceptable noise level is approximately 5.719%. Critical proportion and R3 are the same, but the angle of the lamp is different, and here the compatibility of $N$ with each lamp is tested. Optimality is restricted to the specified symmetric direction reading and uniform noise classes, and no optimization is performed for any asymmetric primary reading or any dimension of biased noise.

## 6 numerical and evidence boundary

[Re-calculation program](carriers.py) checks [125 Table](results/compatibility.csv) with an unpredicted symmetrical joint table conic programming with a one-dimensional support function, with a maximum visibility difference below $1.93\times10^{-10}$. There is [56 critical combination](results/critical.csv) and [10 noise condition](results/separation.csv). In the noise-free most tolerant axis, the two carrier limits are approximately 0.55007 and the quantum marker is approximately 0.70711. The following is a design prediction; previous ion experiments lacked path control and these two markers, and therefore, it cannot be claimed that the equation has been verified.

"The carrier can be read out separately" has operational meaning. Eliminate the possibility that this is not equal to the unique object, spatial position, or conscious subject. A logical qubit can be encoded on multiple spatially separated objects. It is not correct to interpret the absence of discoverable external records as indicating that no other physical changes have occurred in the universe.
