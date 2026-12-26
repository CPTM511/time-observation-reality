# Does expanding space create information?

**Research note 20 · 26 December 2026 · v0.2.0-alpha.20**

[Charter](../paper/charter-v1.md) · [Issue 6](https://github.com/CPTM511/time-observation-reality/issues/6) · [Program](../experiments/growing_space.py) · [Results](../experiments/growing_space.json) · [Assessment](../STATUS.md)

Imagine two observers on opposite sides of a growing world. Their instruments register the same sequence of unpredictable bits. Three explanations are possible. The sequence could have been stored before either observer arrived. The observers could be gaining access to a larger quantum system whose evolution was fixed from the outset. Or the world itself might be acquiring new physical degrees of freedom. What could anyone inside it measure to tell the difference?

**Candidate for a common law · E6.** Suppose the universe consists of reversible transitions between finite networks. When a region grows, the embedding of its old state into the larger space leaves constraints on the new degrees of freedom. Those constraints could give separated observers correlated records. The same records could let each observer identify the direction in which the universe grew. The strong conjecture is that growth itself forces these results and makes a special beginning unnecessary.

**Verdict.** A single reversible model can exhibit all three effects in restricted senses. The length of a path grows, each arm gains one separately addressable qubit per step, and a common sequence travels outward. But the identical growth law can also yield zero shared bits. In the case with the strongest correlations, an entire arm viewed at one instant contains no evidence of how long growth has lasted at fixed size. The sign of time is absent even from a joint snapshot if the direction register is hidden. Ordered observations recover a relative direction of transport.

**A test that survives the failure of the conjecture.** If a separate memory keeps a readable copy of part of the history, how far can the growing system retrace its steps? For a specified class of copies we obtain sharp lower and upper limits at every depth. Storing the oldest two of four bits allows an average of **2.75** steps back. Storing the newest two allows **1.25**. Both allow a full return with probability **1/4**. Reversing the copying as well restores certainty. These are ideal model probabilities.

![Four expanding pairs. Two arrangements of the same amount of saved information have unequal partial return probabilities.](../figures/growing-space.svg)

## 1. What counts as new information?

[Note 19](19-renewing-records.md) sustained surprises at equilibrium by drawing on unlimited precision. Here every active site has two basis states. We allow an unbounded set of possible sizes. This exchanges one idealization for another and makes the cost explicit.

| Quantity | Operational question | Effect of closed unitary evolution |
|---|---|---|
| Global von Neumann entropy $S$ | What is the spectrum of the density operator? | The spectrum, including all nonzero weights, is preserved. |
| Distinguishability of inputs | Can a global test tell two old preparations apart? | Trace distance is preserved. An isometry preserves it on the encoded states as well. |
| Capacity of a region | How many independent states could an arbitrary preparation put there? | The logarithm of its Hilbert dimension can grow if more sites are included. |
| Local novelty | How uncertain is the next reading given the previous readings and the available side information? | It can increase or stay positive. A Born probability is conditional on a measurement. |
| Accessible common history | Can two disjoint readers retrieve the same labels? | This depends on correlations, basis, reach and retention. |
| A unique realized future | Why did this particular outcome become actual? | Neither the entropy balance nor a unitary supplies a unique outcome rule. |

All logarithms are base two. A deterministic classical history generated from a finite random seed $W$ has $H(X_1,\ldots,X_t)\le H(W)$ for fixed dynamics and settings. The chain rule then bounds the sum of conditional surprises. This statement concerns an ensemble. It does not turn a quantum state into a list of pre-existing classical answers.

## 2. A reversible world whose length can change

**Construction · E2 under quantum postulates E3.** Give a path a distinguished central junction and two arms of $n$ sites. Each site is one qubit. At $n=0$ only the junction remains. Write the two sites nearest it first, one on each arm. Each link has the same stipulated length. With the junction as a vertex the endpoint distance is $2n$ links. One update inserts a pair next to the junction, preserving the ordering and all states farther out. In junction coordinates the old sites move outward by one place. The metric change is localized at this junction. The path does not expand homogeneously.

Let $\psi$ be a normalized, real two-qubit state. On the direct sum of finite paths define

$$
\mathcal H_n=(\mathbb C^2\otimes\mathbb C^2)^{\otimes n},
\quad \mathcal H=\bigoplus_{n=0}^{\infty}\mathcal H_n,
\quad V\phi_n=\psi\otimes\phi_n,\quad Q=I-VV^\dagger .
$$

Each insertion is isometric and misses three quarters of the dimension in its target sector. Applying it alone would leave the evolution unspecified for most inputs to the inverse. Put a two-state direction register at the junction. On the two copies of $\mathcal H$ the **one-step law** is

$$
U=\begin{pmatrix}V&Q\\0&V^\dagger\end{pmatrix},
\qquad
\Theta=\begin{pmatrix}0&I\\I&0\end{pmatrix}K ,
\tag{1}
$$

where $K$ is complex conjugation in this basis. This is a special case of a standard unitary block construction [U214](../evidence/sources/U.md#u214). Since $V^\dagger V=I$, $Q^2=Q$ and $QV=V^\dagger Q=0$, direct multiplication gives $U^\dagger U=UU^\dagger=I$ and $\Theta U\Theta^{-1}=U^\dagger$. The minus input contracts its component with the central pair in $\psi$. The orthogonal component stays at that size and switches sign. The split is coherent. No measurement has been inserted.

**Where the expansion comes from.** Write $Q_j$ for $Q$ restricted to size $j$. Its rank is one at zero and $3\cdot4^{j-1}$ otherwise. At fixed size $N$,

$$
\mathcal H_N=\bigoplus_{k=0}^N V^k Q_{N-k}\mathcal H_{N-k}.
\tag{2}
$$

Indeed split off the range of $Q_N$ and apply the same decomposition to the remaining copy of $\mathcal H_{N-1}$. Orthogonality follows from $QV=0$. A vector in one such summand has $k$ removable pairs. In the minus sector it contracts for $k$ steps, changes sign at minimum size $N-k$, then grows indefinitely. On the opposite side of the minimum the same pair pattern appears. The two minimum frames have equal size and opposite signs. A superposition of summands need not have a single definite size history.

For an arbitrary normalized state, the probability of occupying any fixed finite range of sizes tends to zero as the update number tends to either infinity. Approximate the state in norm by one with finite size support. That approximant escapes the range in both directions by (2), and unitarity keeps the approximation error fixed. The statement extends to density operators by finite mixtures and trace-norm approximation. A stationary trace-one state would therefore give every finite range zero weight. **There is no equilibrium probability distribution of this kind.** The drift is purchased by a particular unbounded shift. A finite reflecting cap removes this escape.

**Where the special condition went.** Given a maximally mixed slice of size $N$, measuring the summands of (2) gives

$$
\Pr(k\ge j\mid N)=4^{-j},\quad 0\le j\le N,
\qquad \mathbb E[k\mid N]=(1-4^{-N})/3.
\tag{3}
$$

The numerator is the dimension $4^{N-j}$ of the space with the first $j$ pairs fixed. A typical slice in this ensemble lies near its own minimum. Long expansion from a much smaller world occupies an exponentially small fraction at the later size. This dimension fraction gives a measurement probability for the stated mixture. It leaves the distribution on cosmological histories open. No prior on $N$ has been derived. For example at fixed positive minimum size, the normalized projector on the root subspace has entropy only $\log_2(4/3)$ bits below the maximum there. The construction dispenses with an instruction to prepare a pure root. It specifies an unlimited supply of pure pairs in the growth map itself.

On a definite growing branch let $A,B$ denote the two arms. For $t$ insertions from any state at a fixed size on the plus side, the reduced entropy on each arm grows by $t h$, where $h=S(\operatorname{tr}_B|\psi\rangle\langle\psi|)$. The global entropy stays fixed. For $D_A=n-S(A)$, $D_B=n-S(B)$, and quantum mutual information $I(A:B)$,

$$
D_A+D_B+I(A:B)=2n-S(AB),
\qquad
(\Delta D_A,\Delta D_B,\Delta I)=(1-h,1-h,2h)
\tag{4}
$$

per insertion. This follows by addition and tensor-product entropy. It accounts for the two bits of extra capacity. They may appear as local purity or as correlation. The newly available sector has four times as many dimensions, while the space of independent **old inputs** has exactly its original dimension. Local information and correlations have a substantial literature [U215](../evidence/sources/U.md#u215). Equation (4) alone says nothing about a subject's awareness or a temperature.

## 3. What two readers can actually learn

Choose $\psi=\sqrt{1-p}|00\rangle+\sqrt p|11\rangle$. In the computational basis $Z$ the two arms read the same bit with entropy $h=h_2(p)$, the binary entropy. A block of $t$ pairs gives the joint alternatives $|x\rangle_A|x\rangle_B$ with product Bernoulli weights. Projecting on a new label leaves all older positions untouched during expansion. Distinct strings remain orthogonal at every later outward step, even with the labels moved. Thus the class vectors for those histories are orthogonal. This avoids the fixed dimension ceiling in [note 19](19-renewing-records.md) by enlarging the carrier. It does not give simultaneous values to incompatible observables or select one string.

For $p=1/2$ each arm can read one unpredictable bit per step conditional on the earlier $Z$ readings. Conditional on its partner's matching reading the uncertainty is zero. The global pure state of the new sites is completely specified. In particular, the quantum mutual information of a Bell pair is two bits while the two $Z$ readings share one classical bit.

| Inserted pair | $S(A)$ per pair | Equal $Z$ readings | Shared $Z$ bits | $\langle X\otimes X\rangle$ |
|---|---:|---:|---:|---:|
| Bell, $p=1/2$ | 1 | 1 | 1 | 1 |
| Biased, $p=1/4$ | 0.811278 | 1 | 0.811278 | 0.866025 |
| Product $\lvert+\rangle\lvert+\rangle$ | 0 | 1/2 | 0 | 1 |
| Bell with a Hadamard on the second arm | 1 | 1/2 | 0 | 0 |
| Fixed $\lvert00\rangle$ | 0 | 1 | 0 | 0 |

Here $|+\rangle=(|0\rangle+|1\rangle)/\sqrt2$ and $X$ exchanges zero and one. **The length and all dimension counts are identical in every row.** Removing entanglement can preserve both individual streams of fair $Z$ readings while destroying their agreement. Rotating a Bell half preserves even the entire local quantum state and destroys agreement in that basis. Rotating the readout accordingly restores it. The last row gives perfect agreement with zero novelty.

**Reach costs.** Index positions outward from one. A detector held at radius $r$ first encounters a new label after $r$ insertions, then one per step. In $t$ steps it has encountered $(t-r+1)_+$ distinct new labels, with $x_+=\max(x,0)$. At a snapshot it takes access to a block of $m$ sites starting at $r$ to read the most recent $\min(m,(t-r+1)_+)$ such labels. For two detectors at radii $r_A,r_B$ with equal window $m$, the number of matching new positions is

$$
\left[\min(t,r_A+m-1,r_B+m-1)-\max(r_A,r_B)+1\right]_+.
\tag{5}
$$

This counts the intersection of radii carrying the same birth dates. With full arm access it can grow like $t$. A bounded instantaneous window saturates. A detector attached to an original outermost bead and restricted to that bead receives **zero** new labels. The spacing $r_A+r_B$ is in links. The bare outward dynamics has no return channel to bring the two readings together. Comparing them after separation requires additional operations. A shared label, an exchange of reports and an indefinitely accumulating internal observer are three different requirements.

## 4. Which way is the past?

**An age is a distance from a minimum.** The projectors in (2) are a joint observable for $k$. For $k\ge j$ the first $j$ central pairs must all pass the corresponding projector onto $\psi$. In the Bell case an ordinary test of matching $Z$ symbols accepts a maximally mixed block with probability $2^{-j}$, whereas the coherent test accepts with probability $4^{-j}$. The latter requires joint access. A long match has meaning relative to a null model.

**Local blindness · E2.** Conditional on $k$ in the maximally mixed size slice, the state is the normalized projector onto the summand. In the Bell case either complete arm has state $I/2^N$ for **every** $k$. To prove this, the first $k$ pairs are Bell pairs. If $k<N$, the next pair is the maximally mixed state on the complement of a Bell vector. Its marginal is $(2I-I/2)/3=I/2$. All remaining sites are maximally mixed. The case $k=N$ needs no complement. No local measurement on that arm at that instant can update even a nonuniform prior over these conditional states. This conclusion depends on the prepared ensembles and on fixing the present size.

**A direction is a different observable.** At equal distance from the minimum, the two mirrored histories can have exactly the same physical pairs and opposite direction registers. With equal weights, an arbitrary joint measurement of all sites excluding that register then has success $1/2$ in choosing the sign. Measuring the register would simply reveal the supplied orientation variable. Both sides of a history support growth away from the minimum. There is no preference for an external plus sign.

**What changes with an ordered log?** Give each reader access to two adjacent radii, called near and far, for $m+1$ consecutive frames. Use a mature fair stream and stay far from the center and the edge. For example start at depth at least $r+m+1$ with $r>m$, so that on either run none of the sampled pairs meets the junction during the test. Repeated $Z$ readouts on these transported sites are consistent. For frames $(a_i,b_i)$ the two hypotheses give

$$
\text{outward}\quad b_{i+1}=a_i,\qquad
\text{inward}\quad a_{i+1}=b_i.
$$

The outward data have the form $(x_{i+1},x_i)$ for $m+2$ fair independent symbols. The reverse order fits as well exactly when $x_{i+2}=x_i$ throughout. Four strings qualify. Thus the ambiguous fraction is $2^{-m}$ and the optimal error for equal signs is $2^{-m-1}$. In the overlap the probabilities are equal. Elsewhere one direction is impossible. At $m=8$ the error is $1/512$.

At matching radii the Bell readers share the same ambiguity, so their errors cannot be treated as independent evidence. The product state with fair $Z$ readings gives the same single-reader accuracy and independent strings. Both can infer the outward order even when they have no shared random bit. The two arms share a junction and a transport rule. These provide a common geometric reference. A one-port fair stream alone is invariant in distribution under reversal.

The comparison presupposes two physically distinguished ports and an ordered series of readings or an apparatus that can retain their order. The bare model contains no such autonomous apparatus. Identifying the outward ordering of a film differs from explaining why the viewer remembers one temporal side. The latter question remains open. See the distinct memory criterion discussed in [T21](../evidence/sources/T.md#t21).

## 5. How much history can survive a reversal?

The strongest remaining conjecture is that a past becomes physically consequential when records outside a reversing region constrain what can happen to the region. Quantum records and reversibility have a long history [U216](../evidence/sources/U.md#u216). We test this idea with a **partial reversal**. The meter and the controller are outside the part we reverse. We account for their preparation. No sign of time has been chosen by the closed law.

Take $t$ fresh Bell pairs. Represent their matching classical strings in chronological order, oldest first, and carry the older world along unchanged. A meter initially in a reference state interacts without changing any basis label. In the resulting state

$$
|\Psi\rangle=2^{-t/2}\sum_{x\in\{0,1\}^t}
 |x\rangle_A|x\rangle_B|e_x\rangle_M,\qquad \|e_x\|=1,
$$

the meter vectors need not be orthogonal. Earlier matter factors out. Apply $U^\dagger$ to the growing system with the meter untouched. In the plus sector each successful step removes the newest remaining Bell pair. A failed projection sends amplitude into the opposite sector, which then grows under $U^\dagger$. It cannot rejoin the maximally contracted size at that step or any later step in the infinite law.

Let $L$ count successive removals before failure, capped at $t$. For $1\le k\le t$, $S_k=\Pr(L\ge k)$ is the probability of reaching the smallest kinematically possible size after $k$ inverse updates. It equals the squared projection onto the Bell vector at all $k$ newest pairs. No sequence of intermediate measurements is needed. Write $x=yz$ with $k$ newest bits $z$. Directly taking the inner products yields

$$
S_k=2^{-(t-k)}\sum_y\left\|2^{-k}\sum_z e_{yz}\right\|^2 .
\tag{6}
$$

For a coherent state with no meter every $S_k=1$. For a complete orthogonal record $S_k=2^{-k}$. One perfectly distinguishable copy already removes the relevant coherence. Duplicating the same copy need not reduce it further. Full return here means removal of the $t$ new pairs and recovery of the original system in this protocol. It does not mean arbitrary reversal of an unknown entangled input while retaining all its data.

The survival test and the meter decoding score refer to protocols on the same preparation. A unitary acting only on the path leaves the **unconditional** meter state unchanged. Conditioning on successful contraction can change it. For example on complete success its vector is proportional to the sum of the meter vectors, whenever that sum is nonzero. Nothing here guarantees an audit trail linking an erased branch to a surviving outcome after postselection. If an additional device actually reads the meter, include that device among the retained systems.

### A sharp bound at every intermediate size · E2

Suppose the meter stores exactly a balanced $b$-bit function $f(x)$, $0\le b\le t$. Every output has $2^{t-b}$ preimages. Use orthonormal meter labels $e_x=|f(x)\rangle$, with no hidden phases or extra records. Equation (6) is then the average collision probability of $f$ conditional on the older string $y$.

* At fixed $y$ there are at most $\min(2^b,2^k)$ labels. Cauchy–Schwarz bounds the collision probability from below by the reciprocal.
* A label can occur at most $2^{t-b}$ times in that group of $2^k$ inputs. The sum of squared probabilities is at most the largest probability, giving the upper bound.

Consequently, at **every** $k$,

$$
2^{-\min(b,k)} \ \le\ S_k\ \le\ 2^{-\max(0,k+b-t)} .
\tag{7}
$$

Keeping the newest $b$ bits attains every lower bound. Keeping the oldest $b$ attains every upper bound. Indeed the respective numbers of stored bits among the $k$ removed are $\min(b,k)$ and $\max(0,k+b-t)$. All other stored bits are fixed by $y$. Summing the survival probabilities gives

$$
1-2^{-b}+(t-b)2^{-b}
\ \le\ \mathbb E[L]\ \le\
1-2^{-b}+t-b .
\tag{8}
$$

Both extremes have $S_t=2^{-b}$. For $b=0$ both depths equal $t$. For $b=t$ both equal $1-2^{-t}$. Keeping one parity bit gives $S_k=1/2$ for every positive $k$. A single bit spread across the whole string can limit the very first removal as much as a copy of the latest bit.

| What remains in a separate meter after four insertions | $S_1$ | $S_2$ | $S_3$ | $S_4$ | Mean depth |
|---|---:|---:|---:|---:|---:|
| Nothing, or copying undone coherently | 1 | 1 | 1 | 1 | 4 |
| Two oldest labels | 1 | 1 | 1/2 | 1/4 | 2.75 |
| Two newest labels | 1/2 | 1/4 | 1/4 | 1/4 | 1.25 |
| All four labels | 1/2 | 1/4 | 1/8 | 1/16 | 0.9375 |

These limits depend on the removal order. Permuting the pairs before applying the inverse can exchange the roles of oldest and newest. They do not say that an old human memory has less physical effect than a recent one.

### Imperfect records and hidden phases · E2

Allow general meter vectors again. Suppose a measurement on the meter recovers the balanced label with probability $P$. Define $\pi_k=2^{-\max(0,k+b-t)}$. When $P\ge\pi_k$,

$$
S_k\ \le\
\left(\sqrt{\pi_k P}+\sqrt{(1-\pi_k)(1-P)}\right)^2 .
\tag{9}
$$

For smaller $P$ use the trivial bound one. This form of complementarity is related to multipath guessing games [U217](../evidence/sources/U.md#u217) and symmetric detectors [U218](../evidence/sources/U.md#u218).

**Proof.** Let $\Pi$ project the $k$ newest logical pairs onto their uniform coherent vector. Implement the meter measurement by an isometry into a guess register and an auxiliary space, then let $\Gamma$ project onto agreement of the guess and $f(x)$. Explicitly for positive measurement effects $M_c$ summing to identity the isometry is $v\mapsto\sum_c |c\rangle\sqrt{M_c}v$. It commutes with $\Pi$. In the range of $\Pi$ the newest bits are uniform and independent of the remaining systems. For each $y$ and guess the fraction of matching suffixes is at most $\pi_k$. Hence $\Pi\Gamma\Pi\le\pi_k\Pi$ on the matching-label space. The normalized projections of the same state onto the two ranges have overlap at most $\sqrt{\pi_k}$. Decompose both parallel and perpendicular to that state to get

$$
\sqrt{S_k P}-\sqrt{(1-S_k)(1-P)}\le\sqrt{\pi_k}.
$$

Equivalently the sum of the two angles $\arccos\sqrt{S_k}$ and $\arccos\sqrt{P}$ is at least $\arccos\sqrt{\pi_k}$. Rearranging gives (9). A zero projection is covered directly.

For $d=2^b>1$ choose the normalized meter vector with amplitude $\sqrt{1-\epsilon}$ on the correct label and $\sqrt{\epsilon/(d-1)}$ on every other label. Reading in that basis gives $P=1-\epsilon$. In (6) at $k=t$ all labels have the same frequency. The squared norm of their mean is $(\sqrt{1-\epsilon}+\sqrt{(d-1)\epsilon})^2/d$, saturating (9) for $P\ge1/d$. For a four-bit record with 99% whole-string success the full return probability can reach **0.119420**, compared with **0.0625** for perfect success.

The lower bound in (7) needs the clean copy assumption. For example a relative minus sign on one Bell component blocks the return with no readable record at all. A failed return alone cannot certify that anyone learned something. A perfect label with unobserved extra traces still obeys the upper bound. Inverting the full coupling, including those traces, before reversing (1) restores the ideal return. This is compatible with exact microscopic reversibility.

## 6. Creation or revelation? Remove the mechanism

**Rival A. A classical archive.** Take a uniform circular word of $r$ bits with reversible rotation. At each step both ports sample its exposed symbol. Its joint $Z$ transcript has exactly the law of the Bell readings through $r$ steps. After that the total variation distance from the independent fair stream is

$$
1-2^{-\max(0,t-r)} .
$$

For $t>r$, precisely $2^r$ of $2^t$ strings are possible, all equally weighted. For $t\le r$ each prefix has the same number of extensions. More generally, any deterministic archive with at most $2^r$ possible starts has at least this distance by the support bound. This comparison concerns the record sequence only. It makes no assertion that entanglement, geometry or every possible intervention has been reproduced.

Give each port its own preloaded copy and disconnect the named source. Keeping all three words identical costs $2r$ bits of correlation relative to three independent uniform words. All passive records still match. A flip on the live source changes both corresponding connected readings and neither disconnected one. This intervention presupposes control of a specified source. Equation (1) contains no independent classical sender choosing each Bell label.

In the quantum comparison the incoherent mixture of matching $Z$ strings also reproduces all the $Z$ logs. For a fresh Bell pair, $\langle X\otimes X\rangle=1$ in the coherent model and zero in that mixture. After $t$ pairs, projection back onto the full Bell product succeeds with probabilities one and $2^{-t}$ respectively. Those tests distinguish that mixture under calibrated quantum operations. A classical simulator free to change its response to every measurement context is a different rival.

**Rival B. More access on a fixed substrate.** Fix any finite bound $C$ on the sizes a proposed experiment visits, including all its controlled branches. Encode a path by its length, sign and ordered site states in $2C$ qubits, padding unused positions with $|0\rangle$. Different lengths have orthogonal labels. This is an isometry $J$. Reflect an outward step at the cap as in the finite check below. On the fixed register implement $J U_C J^\dagger+(I-JJ^\dagger)$ and encode each control, meter and measurement on the same subspace. Unitarity and induction on the protocol give the same probabilities, including conditional protocols with feedforward. A cap above all visited sizes keeps the infinite-model results unchanged. Alternatively a countable blank array implements the encoding on finite excitations without a finite cap.

The cost is real. The encoding supplies unused clean positions, a length register, a controller and potentially complicated operations. It need not preserve a chosen notion of locality, energy or circuit depth. If an independently known bound on these resources rules it out, the comparison changes. Until then **no experiment in the specified bounded class distinguishes the birth of new fundamental degrees of freedom from access to dormant ones**. Even the successful interference test does not do so.

This distinction matters for cosmology. [Bao and colleagues](../evidence/sources/U.md#u212) consider qubits becoming entangled in a comoving region. [Cotler and Strominger](../evidence/sources/U.md#u213) study isometric evolution in settings including field theory. [Arrighi, Dowek and Durbec](../evidence/sources/U.md#u211) study expansion and an entropy arrow in a reversible particle model on changing graphs. Those works supply serious alternatives. Our path neither derives their dynamics nor refutes their conclusions under their assumptions. The contribution here is a comparison of conditional ages, local transport records and a sequence of partial returns in the same solvable example. The block dilation, entropy identities and general principle of interference loss with retained information are established ideas. We make no priority claim.

## 7. A check against spacetime physics

**Can cosmic expansion actually cut off a common supply of news? · E3 with an E2 geometric consequence.** Take an independent spatially flat, simply connected FLRW spacetime with line element $ds^2=-c^2dt^2+a(t)^2d\mathbf x^2$, dimensionless scale factor and comoving coordinates in length units. Two comoving observers are separated by $\chi>0$. Each wants to receive a subluminal or light signal from the **same localized event** emitted at cosmic time $t_e$. Allow arbitrary finite reception times, perfect storage, no attenuation and no propagation faster than light. The maximum comoving reach in the infinite future is the event horizon integral [U219, equation 28](../evidence/sources/U.md#u219),

$$
R(t_e)=c\int_{t_e}^{\infty}\frac{dt}{a(t)} .
$$

There exists such an event location exactly when $\chi<2R(t_e)$. Necessity follows from the triangle inequality and the strict inequality for any finite arrival time. Sufficiency follows by placing the event at the midpoint and using radial light rays. This is a statement about possible signals. A source need not actually exist there.

For $a(t)=a_0(t/t_0)^\alpha$ for all $t\ge t_0>0$, take emissions in that interval. When $0<\alpha\le1$, $R$ diverges. When $\alpha>1$,

$$
R(t_e)=\frac{ct_0}{a_0(\alpha-1)}
\left(\frac{t_e}{t_0}\right)^{1-\alpha}.
$$

For example with $\alpha=2$ and $\chi=ct_0/a_0$ the last possible emission times satisfy $t_e<2t_0$. At equality a midpoint signal would need infinite time. The proper separation has quadrupled by that threshold. The two observers can still retain a common older history and keep receiving previously emitted signals. New local events may also be correlated through earlier common causes. None of these requires a fresh common broadcast.

This example assumes the future scale factor and spatial geometry. It is independent of the path construction and contains no inference from a fit to our Universe. The path adds sites at a single junction, assumes one link of transport per update and provides no gravitational field equations, conserved stress tensor, relativistic propagation law, physical standard of duration or stable matter. Counting links gives no measured Hubble rate. The comparison rules out using growth of physical distance alone as a proxy for growth of jointly reachable sources.

## 8. Reproduction and possible falsifiers

The [program](../experiments/growing_space.py) and [saved results](../experiments/growing_space.json) use synthetic inputs, exhaustive counts and finite matrix operations. No parameters were fitted and no observational sample was selected. The numerical checks are E4. Equations (1)–(9) are conditional arguments. There is no new E1 evidence.

1. Cap the size at four. Replace $V$ by $V_C$ which vanishes at the cap and replace the lower left zero in (1) by the projector $T_C$ onto that size. Use $Q_C=I-V_C V_C^\dagger$. Now $V_C^\dagger V_C=I-T_C$ and the missing outgoing amplitude reflects into the other sign. Both products with the transpose are identity in dimension $2(1+4+16+64+256)=682$. Test time reversal and both products for the five states in section 3. This boundary is a numerical device. It affects eventual escape.
2. Form the five age projectors at size four, test orthogonality and completeness, and count ranks $192,48,12,3,1$ with singular-value threshold $10^{-9}$. For the Bell input trace out each arm in turn. The remaining states equal $I/16$. The field `return_after_z` is the overlap with the inserted state after complete dephasing of **both** sites in the $Z$ basis, the sum of the squared joint probabilities.
3. Enumerate all $2^{m+2}$ strings for each $m=1,\ldots,12$ and test both orders at the two ports. Exactly four strings are ambiguous at each length. Rotate rings of lengths 1, 2, 4 and 6, enumerating seeds and perturbing each position. Compare transcript distributions through $2r+1$ steps. At length six the 384 single flips change 768 connected outputs and zero disconnected outputs.
4. Run the inverse four times on the system with the meter untouched. In the plus sector count the norm at each target size. A failed component cannot reach the cap again early enough to affect those tests. Compare with pairwise averaging of amplitudes on fixed registers, then uncompute each clean copy by controlled XOR and repeat. Check the two extreme arrangements for $b=1,\ldots,4$. Exhaust the 2, 6 and 70 labelled balanced binary functions on one, two and three input bits. The two choices attaining maximum mean depth in each case encode the oldest bit and its complement. Test parity separately.
5. For $t=4$ test the symmetric meter with $b=1,2,4$ and $\epsilon=0,0.01,0.25,0.5$. All twelve full returns attain (9) within rounding. Floating matrix comparisons use absolute tolerance $2\times10^{-12}$ with zero relative tolerance. Scalar summaries are rounded to twelve places. The [verifier](../tools/verify.py) checks saved values against the formulae without importing the generating program. [Replay instructions](../REPRODUCING.md) cover the full archive.

**A laboratory test · E5 for a proposed implementation.** Prepare four Bell pairs, with two meter qubits initially zero. Randomly choose the oldest two or newest two to copy in the computational basis by controlled XOR. Apply inverse Bell preparations to the newest two pairs and score a pass only if both pairs yield all zeros. The ideal probabilities are one and one quarter. Test all four pairs in separate trials to check the common one-quarter prediction. Include no-copy, copy-then-uncopy, phase-flip and dephased controls. Bring the qubits together for the joint test. Do not count them as freely available to distant observers.

Before a physical run, independently calibrate pair preparation, gate order, crosstalk, leakage, meter fidelity and readout. Fix a joint error budget, trial count and intervals before looking at outcomes. A reproducible discrepancy outside calibrated uncertainties would challenge the proposed realization. An exact fixed-register circuit already predicts these numbers. Agreement gives no unique support to cosmic growth. A direct mathematical counterexample to (7) would need a balanced clean copy and the specified inverse order. A different compression, phase or intervention changes the premises.

## 9. What remains of the common law?

| Direction | What the example connects | What still requires an explanation |
|---|---|---|
| Structure and dimensions | A changing path length and a growing space of accessible record states. | A preferred junction, adjacency and one-dimensional arms were supplied. No dimension has been selected. |
| Time | Both arms can identify outward transport from ordered histories. A global measurement can recover distance from a minimum. | The tick order, comparison apparatus, physical clock rates and a thermodynamic arrow remain open. |
| Quantum observation | The retained part of a history bounds the probability of successive returns. | The Born rule is used. The selection of one actual history is unexplained. |
| Consciousness | A distinction between having a physical record and learning its temporal orientation. | No criterion for experience, or for why it has a direction, follows. |
| Self and memory | Equal amounts of stored information can affect partial reversal differently. | A durable observer who stores, updates and acts on these records has yet to be constructed. |
| Limits of access | An entire arm may reveal no age while a joint test identifies it. | The allowed measurements and communication channels determine the advantage. |
| Causation and agency | Intervening on a named source separates a live channel from a preloaded archive. | Control settings are supplied. A new capability for agents to influence their own past does not follow. |
| Ontology | A growing carrier and a fixed larger carrier can have identical finite observations. | No physical bound yet excludes the fixed carrier. Whether new facts become real remains open. |

**Mathematics.** The same map sets size, the capacity balance and which records interfere with a return. The sharp partial bounds depend on how the record is encoded. A dimension count alone cannot give them.

**Mechanism.** One reversible rule supports an expanding branch, fresh shared measurement alternatives and a common direction of motion. Changing the inserted state or the accessible ports separates all three. A relative direction of motion survives even with no shared random record. Full reversal with the observers included leaves no copy to witness the undoing.

**Ontology · E7.** Predictable state evolution and new knowledge inside that state are compatible. Neither the postulate of a prewritten classical future nor the literal creation of new fundamental degrees is forced by these observations.

**Next challenge · E6.** Replace the distinguished junction and fixed outgoing pairs by interactions among the material systems that also build the clocks and keep the records. Hold energy, locality, control and available fresh sites to the same budget in the fixed-carrier rival. Require two initially separated systems to exchange and verify a previously unavailable fact before their common causal reach closes. Test the mirrored history with the same physical readers. A theory that predicts the rate of new shared facts and a common memory direction from those constraints without a prescribed source would change the verdict.

[Reproduction](../REPRODUCING.md) · [Evidence](../evidence/README.md) · [Open discussion](https://github.com/CPTM511/time-observation-reality/issues/6)
