# When a change reaches everyone, who remembers it?

**Research note 10 · 25 December 2026 · v0.2.0-alpha.10**

[Foundations study](https://github.com/CPTM511/time-observation-reality/issues/6) · [Charter](../paper/charter-v1.md) · [Program](../experiments/moving_relations.py) · [Results](../experiments/moving_relations.json) · [Assessment](../STATUS.md)

**Candidate · E6.** Suppose the primitive physical facts are comparisons. Keep just enough comparisons to relate every pair. Allow one comparison to move across a neighbouring comparison while preserving what it says. Could this give one origin for distance, interactions, conservation of information and the past shared by distant observers?

**Test.** A local change should be able to affect many distant sites. Readers at those sites should be able to tell which change took place, even when the answer was independent of their previous state. A common preparation can explain agreement without meeting that second requirement. The test concerns a single event. An account of a shared history needs to explain at least this much for the events it claims to record.

**Result · E2.** There are histories in which almost every site would have answered differently had the event changed. Almost every pair of readers agrees. Yet their common answer can have essentially no predictive value about that event. All the information survives if the whole system and its sequence of attempted moves are available. In the long run, exact recovery for every possible input requires reading half the sites on average.

![The same model gives almost certain agreement between readers and accuracy close to chance about a new bit.](../figures/moving-relations.svg)

These statements have different quantifiers. In the limit specified below, about half the histories produce a nearly system-wide response. Agreement can approach one and accuracy can approach one half even within that half of the histories. The calculation makes no estimate of the age or size of the physical universe.

## 1. What the principle buys and what it costs

Take $N\ge3$ distinguishable sites with binary signs $z_i$ in $\{0,1\}$. A comparison has value $d_{ij}=z_i\oplus z_j$, where $\oplus$ denotes addition modulo two. The inversion of all signs leaves every comparison unchanged. The signs are locally readable relative to a common convention. Treating the overall sign as gauge would remove precisely the question being asked.

A set of pair comparisons determines all pair differences exactly when its graph is connected. A path supplies the sum of its comparisons. If there are two components, flipping one defeats determination. A cycle contains a redundant comparison, and deleting any edge of a tree breaks connectivity. Thus every inclusion-minimal complete set is a **tree** with $m=N-1$ edges. We use equal counting on labelled minimal sets. Invariance under changing the labels alone would also allow many other weights, including concentration on stars.

The elementary move replaces $xb$ by $xc$ on a path $x$–$b$–$c$ and carries the old value on $xb$ to $xc$. It leaves every other comparison unchanged. Require that only $x$ may change sign and that the move work for **every** assignment. This forces $x$ to be a leaf. Any other neighbour would forbid changing the sign at $x$ when $b$ and $c$ disagree. For a leaf the unique update is

$$
z'_x=z_x\oplus z_b\oplus z_c,\qquad z'_j=z_j\quad(j\ne x).
$$

The new attachment and the new sign are fixed by the same condition. The two other signs interact with $x$ in a measurable sense. Changing either alone reverses its output. Transporting a comparison conserves the multiset of edge values and the number $W=\sum_e d_e$ of disagreements. The move undoes itself when the two attachment points are exchanged. **Reversibility here follows from the restricted change we allowed.** Conservation of a scalar alone would permit erasure. Keeping the graph fixed and preserving every comparison allows only the identity and the global inversion. A change at one site then does nothing.

No metric, root, lattice, sign pattern or earlier endpoint is given. We did give the theory elementary sites, a binary alphabet, pair relations, minimality, a uniform counting measure, a locality restriction on edits and a discrete succession of attempts. Measuring distance by the fewest comparisons along a path is operationally useful. It need not be the time to transmit a signal. The law offers a possible interaction between material variables. It has yet to produce particles, forces, masses or a relativistic spacetime.

### Distance before any interaction · E2

For distinct uniformly selected labels let $D$ be their distance. Write $(a)_k$ for a falling factorial. Then

$$
\Pr(D=k)=\frac{(k+1)(N-2)_{k-1}}{N^k},\quad
\Pr(D>k)=\prod_{j=2}^{k+1}(1-j/N).
$$

Choose the ordered interior of the path. A specified path on $k+1$ sites extends to $(k+1)N^{N-k-2}$ trees. To see this, contract it to one site of weight $k+1$, all other weights one. Each incident edge can attach to any of the contracted sites. In the Prüfer sequence of a tree on $q$ vertices each vertex occurs its degree minus one times. Thus the weighted count is the product of the weights times their sum to the power $q-2$. For a spanning path the count is one directly. Divide by the total $N^{N-2}$ and telescope to obtain the tail.

At $k=\lfloor x\sqrt N\rfloor$, taking logs gives limiting tail $\exp(-x^2/2)$. The bound $1-u\le e^{-u}$ controls the tail sum, so $\mathbb E D\sim\sqrt{\pi N/2}$. The expected shell size at radius $k$ is at most $k+1$ and asymptotic to it for $k=o(\sqrt N)$. This is average quadratic growth of balls. It supplies neither three macroscopic dimensions nor a uniform volume bound at all sites. Compared with [note 6](06-space-and-records.md), the change in the counting measure is decisive. Minimality excludes all cycles before counting.

## 2. No first instant and no hidden blank memory

At each integer step do nothing with probability one half. Otherwise choose $x$ and an unordered pair $\{b,c\}$ of other labels uniformly. When $bc$ is present and the leaf $x$ touches one of them, switch its attachment by the rule above. All other proposals leave the state alone. The idle probability removes periodicity. **Keep rejected attempts**. Choosing uniformly only among legal moves could favour graphs with many moves.

Use all integer times. The proposal sequence $\omega$ is independent and identically distributed in both directions. At any chosen cut, use a uniform tree, one fair reference sign and independent edge disagreements of probability $p$, $0\le p\le1/2$. Each sign assignment then has conditional mass

$$
\Pr(z\mid T)=\tfrac12 p^W(1-p)^{m-W}.
$$

This expression is independent of the reference site. Every proposal is an involution preserving this measure. Together these facts give a consistent stationary law for every finite window, invariant under reversing that window and its proposals. In particular a proposal list is independent of the terminal state in this stationary ensemble. The state alone cannot say which independent attempts occurred. Which attempts succeeded is a different question.

For a closed reversible description include the two-sided proposal tape. Advance by applying its current entry and shifting the tape by one. The inverse shifts it back and applies the same entry. Reflection $\omega_j\mapsto\omega_{-1-j}$ conjugates the advance to its inverse. Each fixed list acts by a permutation on tree and signs, preserving all distinguishability of joint inputs. Forgetting the tape gives a stochastic process. We have supplied a source of ordered randomness with unbounded storage. The model has no distinguished direction, but succession and the probability law of attempts remain inputs.

**Unweighted test.** Counting all sign states equally gives $p=1/2$. Every pair of distinct signs is then independent at any one time. There is no reliable common sign.

**Repair with a cost.** Allow $p<1/2$. This adds order throughout the history without naming an initial end. Relative to uniform signs the entropy deficit at fixed tree is $m[1-h_2(p)]$ bits, with $h_2$ the binary entropy. The cost approaches one bit per edge as $p$ tends to zero. A symmetric history can be highly special. The principle alone does not select these weights.

Put $\theta=1-2p$. Along any path the average of the product of the factors $(-1)^{d_e}$ is $\theta^D$. The probability of matching signs is $(1+\theta^D)/2$. For fixed $p>0$ a random distant pair approaches chance. High agreement requires suppressing disagreements on the scale of a typical path.

**Strong rival.** Pick any root, draw its sign fairly, then copy outwards with independent errors $p$. This construction reproduces the entire stationary snapshot, even if all signs and links are observed. A uniformly chosen root independent of the tree has posterior probability $1/N$ for each location. Copying from a selected origin and an unrooted equilibrium are indistinguishable by these data. This equivalence concerns a single cut. It makes no claim about all interventions or repeated observations.


## 3. What a long series of local moves does · E2

Fix the initial tree. A history gives a terminal tree and an invertible binary linear map on signs. Two histories giving this same pair are counted together. The limit in this note always takes **the number of attempts to infinity at fixed finite $N$ first**. It only then varies $N$. We prove no mixing time uniform in $N$.

**Lemma.** Conditional on any terminal tree, the parity of any fixed odd subset of its signs pulls back to a uniformly random odd subset of the initial signs in this limit. The reverse statement holds as well. Edge disagreements are carried by a uniformly random permutation between the two edge sets. These two random objects need not be independent.

*Proof.* On reachable pairs of tree and map, each proposal is an involution, including when rejected. The resulting finite transition matrix is symmetric, connected on that orbit and lazy. Its limiting distribution is uniform. All trees are reachable. To make a star about a chosen centre, move a deepest leaf towards the centre one edge at a time until attached directly. Repeat until the total distance to the centre cannot decrease. Reverse such a construction for any destination.

Use a star with centre $a$ and name the comparisons by their leaves. Changing the centre to leaf $b$ moves every other leaf across $ab$, leaving the sign at $b$ unchanged. Now change the centre to $c$, then back to $a$. Write $u=d_{ab}$ and $v=d_{ac}$ before the three changes.

| Centre | Sign there | Comparison values on the other two named vertices |
|---|---|---|
| $a$ | $z_a$ | $b$ has $u$, $c$ has $v$ |
| $b$ | $z_a\oplus u$ | $a$ has $u$, $c$ has $v$ |
| $c$ | $z_a\oplus u\oplus v$ | $a$ has $u$, $b$ has $v$ |
| $a$ | $z_a\oplus v$ | $b$ has $v$, $c$ has $u$ |

Other comparison values are unchanged. The loop swaps any two comparison coordinates. Twice around restores them and adds $u\oplus v$ to the reference sign. Such pair sums generate every even subset of comparisons.

Every odd sign parity has a unique expression as the reference sign plus a subset of comparisons. Indeed, the reference and the $m$ differences are independent coordinates, and odd parities change under global inversion. Double loops move its subset to any other with the same parity of size. A single loop swaps coordinates and adds one comparison, changing the parity of size. Thus the action is transitive on all $2^m$ odd sign parities. It is also transitive on edge permutations. Conjugating by a path to the star transports the argument to any tree. The star is a device for proving reachability. It need not be a typical intermediate geometry.

Conditional on a terminal tree, composing the uniform family of maps before or after with any allowed loop permutes that family. Transitivity proves the uniform marginals in both directions. This argument also applies to any symmetric, irreducible, lazy reweighting of the same transition graph on tree and map, independent of the sign values. A rule suppressing long paths may change the time needed to reach this distribution.

**Consequence for exact recovery.** Supply the reader with the initial tree and every attempted move. To recover one earlier sign exactly, it must evaluate the parity of an odd set of later signs. Omitting any member allows a sign flip that changes the answer and preserves all observed entries, provided all assignments are possible. The size $K$ of the required set has law

$$
\Pr(K=k)=2^{1-N}\binom Nk\quad(k\text{ odd}),\qquad
\mathbb E K=N/2,\qquad \mathrm{Var}(K)=N/4 .
$$

Here $N\ge3$ makes every pair of inclusion indicators independent. With full support, reading nearly half the system is typical, even if the schedule tells the reader exactly where to look. The requirement is worst-case exact recovery from individual site values. A previously computed parity or a restriction on allowed inputs changes the question.

## 4. How far one event reaches · E2

Choose a leaf $r$ by its position alone at a reference cut. Compare two runs under the same moves with opposite values there, keeping all other signs identical. A separate test will replace this sign by a new fair bit $Y$ independent of the rest. This is an intervention for testing a channel. It could be realized by swapping with a fresh register and retaining the old value outside the readers. The time and register for this challenge are supplied. It is the passive ensemble in section 2 that needs no prepared event.

Linearity makes the difference of the two runs obey the same rule on the same trees. Initially it has just one disagreement, on the leaf edge. At late times this edge is uniform on the final tree, dividing it into two parts. One part changes and the other does not. In particular the effect never vanishes globally.

Both choices of the affected part are equally probable. On the terminal tree a double loop can add the sole nonzero comparison plus a zero one to the difference reference, without changing any comparison. This pairs the two possibilities. Let $F$ be the fraction of changed sites. For any two distinct sites the separating edge lies on their path with probability $D/m$. Counting ordered pairs across the cut gives

$$
F\overset{\rm law}=1-F,\qquad
\mathbb E[2F(1-F)]=\frac{\mathbb E D}{N},\qquad
\Pr(F\ge 1-\epsilon)\ge
\frac12-\frac{\mathbb E D}{4N\epsilon(1-\epsilon)}
$$

for $0<\epsilon<1/2$. For the inequality, bound the probability of the middle interval by its minimum value of $F(1-F)$ and use reflection. As $N$ grows, about half the histories change nearly all sites and half change nearly none. This is a comparison of two possible runs. An observer living in one run has no access to their difference.

### A limit on how soon the effect can spread

Choose a uniform tree and a uniform vertex jointly, then condition on the vertex being a leaf. This sampling convention weights trees by their number of leaves. Put $\ell=(1-1/N)^{N-2}$, the chance that a given vertex is absent from the Prüfer word. Let $F_j$ be the changed fraction after $j$ successful slides. For $qN>1$,

$$
\Pr\!\left(\max_{0\le j\le s} F_j\ge q\right)
\le \frac{s}{N\ell(qN-1)} .
$$

Start instead with a uniform tree and an independently uniform mark on one of its $m$ edges. Condition on the event $A$ that the marked edge touches a leaf. Each such edge has exactly one leaf endpoint, so $\Pr(A)=N\ell/m$ and this gives precisely the source sampling above. A slide transports edge identities bijectively. Conditional on any sequence of trees and slides chosen without consulting the mark, the unconditioned mark is uniform at each step. Only slides **across** the marked edge can change a sign difference. Their expected number in $s$ slides before conditioning is $s/m$. Conditioning on $A$ raises this bound by at most $1/\Pr(A)$. At least $qN-1$ such crossings are necessary to reach the target even once. Markov's inequality proves the claim. The argument needs no independence between successive crossings.

For the stated lazy rule, in a uniform tree the mean probability of a successful attempt is $2\ell/m^2$. Given a particular leaf, deleting it leaves a uniform smaller tree and its attachment is a uniform vertex therein. The mean number of eligible neighbours is its mean degree $2(N-2)/(N-1)$. Multiply by $\ell$ and divide by twice the number $\binom{N-1}{2}$ of proposed pairs. The unconditioned uniform tree stays stationary. Replacing $s$ above by the unconditioned expected count in $t$ attempts gives the bound $2t/[Nm^2(qN-1)]$ for reaching the target by attempt $t$.

Thus at fixed $q>0$ the probability vanishes for $o(N^2)$ successful slides, or for $o(N^4)$ attempted moves with this proposal law. The former bound also covers other schedules blind to the mark. These are lower limits on the work required for a nonvanishing chance of wide influence. They supply no upper bound on waiting time. Attempts are dimensionless, with no conversion to physical seconds.

## 5. What a reader can infer · E2

### One sign and a complete list of moves

Use the early sign at $r$ as the fair reference $Y$. Any single late sign has form

$$
Z_i=Y\oplus\bigoplus_{e\in B_i}d_e .
$$

The reader knows the set $B_i$ from the entire schedule, including rejected moves. It does not know the values of the early signs. At a fixed history the best probability of guessing $Y$ is one half plus half the absolute mean of the parity factor. The lemma makes $B_i$ uniform over all subsets of the **input** edges in the long run. This holds for any reader chosen by the endpoint trees alone.

* In the passive test all terms are independent with mean factor $\theta$. The average advantage over chance is $\tfrac12\mathbb E\theta^{|B_i|}=\tfrac12(1-p)^m$.
* In the fresh test the edge at $r$ carries a fair disagreement independent of $Y$ and the other disagreements. The neighbour's sign before replacement was fair even given all remaining comparisons. Inclusion of this special edge gives zero advantage. Exclusion has probability one half and leaves a uniform subset of the other $m-1$ comparisons.

For a distinct pair of specified late sites, only the presence of that transported special edge on their path eliminates the usual correlation. Thus, averaging over histories and signs,

| Test | Probability two late signs agree | Best accuracy for one late sign about $Y$ |
|---|---|---|
| Passive | $\tfrac12[1+\mathbb E\theta^D]$ | $\tfrac12+\tfrac12(1-p)^m$ |
| Fresh | $\tfrac12[1+\mathbb E(1-D/m)\theta^D]$ | $\tfrac12+\tfrac14(1-p)^{m-1}$ |

The expectation for agreement uses a uniform terminal tree and two fixed distinct labels. It also holds for a uniformly sampled distinct pair. For a pair at known distance, use its actual $D$. In this model an observer benefits from a short path for agreement. Remembering a particular event depends on how many comparisons were crossed in parity over the whole evolution.

**A separation of scales.** Take $p\sqrt N\to0$ and $pN\to\infty$, for instance $p=N^{-3/4}$. Pair disagreement tends to zero by $1-\theta^D\le2pD$. The best accuracy about $Y$ tends to one half. The conditional accuracy advantage and conditional disagreement are nonnegative. Restricting to any schedule event of probability bounded away from zero divides their upper bounds by at most that probability. This proves the simultaneous claim even for histories where at least 99% of sites would change. It applies to readers selected independently of the schedule given the endpoint trees. We address wider access below.

**Boundary cases matter.** At $p=0$ the passive answer was already everywhere and is perfectly retained. A fresh input against that background gives average accuracy $3/4$. In the large-response histories nearly all sites then carry it perfectly. Pre-existing order can support real writing, but its origin still needs explaining. At $p=1/2$, a fixed reader has late accuracy $1/2+2^{-N}$. Even at finite times at most one of any collection of disjoint readers can recover the fair leaf bit with any advantage in the uniform ensemble. The required nonempty parity must be wholly inside that reader's access set. Any omitted independent fair sign erases the bias.


### Larger readers and non-independent preparations

Let $Y$ be fair and independent of the entire vector of initial comparisons, whose distribution $\nu$ is arbitrary given the input tree. Define $C=\sum_d\nu(d)^2$, the probability that two independent draws agree on the full vector. A reader gets $s$ specified sites, possibly widely separated, chosen by the endpoint trees. It can use the full schedule to decode. For a fixed history let $a$ be its optimal probability of guessing $Y$ and $b=2a-1$ its bias. In the same long-time limit,

$$
\mathbb E b^2\le\min(1,2^{s-1}C).
$$

For one fixed site there is equality with $C$. To prove it, let $g(y)$ be the expectation of $(-1)^Y$ times the indicator that the $s$ observed signs equal $y$, conditional on the history. The optimal bias is $\sum_y|g(y)|$. By Cauchy–Schwarz and orthogonality of the binary parity functions,

$$
b^2\le 2^s\sum_y g(y)^2
=\sum_{A\subseteq [s]}
\left(\mathbb E\left[(-1)^{Y+\sum_{i\in A}Z_i}\mid\text{history}\right]\right)^2 .
$$

Even subsets contribute zero by the fair global flip. Each odd subset contributes the square of $\sum_d\nu(d)(-1)^{B\cdot d}$ for a uniform comparison mask $B$ after averaging over histories. Averaging the square kills every cross term with different $d$ and leaves $C$. For one site $g(0)=-g(1)$, making the inequality exact. The mask proof needs the history distribution to be independent of the signs. The distribution $\nu$ itself need not factorize.

* **Exactly one disagreement.** Freeze $W=1$ as a sector and choose its location uniformly. There is no perfectly aligned configuration in this ensemble. Pair agreement is $1-\mathbb E D/m\to1$, yet a specified reader has mean accuracy at most $1/2+1/(2\sqrt m)$. More generally at fixed $W=w$ with equal weights, $C=1/\binom{m}{w}$. Ordering the sector is still a strong assumption.
* **A fresh challenge to that control.** Put the one uniformly placed disagreement on the $m-1$ edges away from the chosen leaf, then supply the independent leaf bit. Now $C=1/[2(m-1)]$. At most two edges disagree. A uniform pair still agrees with probability tending to one by the union bound on the two transported locations.
* **A necessary resource.** For mean accuracy $1/2+\delta$ the reader needs $s\ge 1+\log_2(4\delta^2/C)$. This bound applies to specified access sets. It can be weak if their size is large or if many histories have exactly the same initial comparisons.

### Can an informed reader choose what to inspect?

In the independent-edge tests it can choose adaptively and still fail. The inverse parity set of the source is uniform over odd subsets conditional on the terminal tree. A uniform labelled tree has $(e^{-1}+o(1))N$ leaves with high probability. In its uniform Prüfer word of length $N-2$ a leaf is an absent label. Single and double absence probabilities are $(1-1/N)^{N-2}$ and $(1-2/N)^{N-2}$. The variance of the fraction therefore tends to zero. Pairwise independence of parity membership puts $(1/(2e)+o(1))N$ leaves in the required parity with high probability.

Give the reader all non-leaf signs for free. Conditional on these, the schedule and the endpoint trees, the leaf disagreements are still independent. This follows by transporting the independent input comparisons and using a fair non-leaf reference. In the fresh test one transported disagreement may be fair instead of biased. After any adaptive queries, uninspected leaf disagreements retain their laws. If $L$ necessary leaves remain unread, the conditional bias is at most $\theta^L$. Hence when $Np\to\infty$, even choosing up to $\alpha N$ leaves for any fixed $\alpha<1/(2e)$ gives vanishing advantage. This version permits a decoder tailored to each history. It concerns instantaneous access to signs. A device with a separately stored account of earlier values has extra physical variables.

## 6. Try to break the conclusion

**Let matter affect geometry.** So far the geometry moves without consulting the signs. Add a second kind of proposal that switches the leaf only if $z_b\ne z_c$. Mix it with an unrestricted proposal with both probabilities positive. This gives actual feedback and is still an involution because the two controlling signs stay fixed. The equal-time distribution is unchanged. The full list of proposals no longer determines a linear map on signs at fixed initial tree. The uniform mask theorem cannot simply be reused.

There is a separate exact test if the tape is hidden. With or without this feedback, every sector $W=w>0$ is connected on tree and signs. The star loops permute all comparisons. With both values present, a double loop using unequal values flips the reference while keeping the comparison vector. If every comparison is one, a single loop already does it. At $w=0$ the two constant signs remain separate. The reversible lazy chain mixes uniformly on each such component. With a fair independent reference and comparisons, $W$ carries no information about $Y$. Even an observer of **the entire final tree and all signs**, without the tape or early signs, therefore has limiting success exactly

$$
\tfrac12+\tfrac12\Pr(W=0).
$$

This equals the one-site averages in the two independent-edge examples. Revealing the tape and the full final configuration instead gives certainty. Feedback alone has failed this hidden-tape test. We leave the feedback case with partial access to the proposal history open.

**Remove the history.** The rooted copying law in section 2 and a frozen draw from the same distribution reproduce passive snapshots. They make different predictions under the leaf intervention. With every link and sign frozen, no other site changes. The moving model has mean response $1/2$ for any fixed site in the long run. A deliberately programmed circuit could reproduce a given sequence of permutations. Nothing here uniquely identifies a cosmic mechanism.

**Reverse it.** Under the stationary law, a sign prediction test and its reflected version with the same access rules have identical success. The fresh intervention singles out a cut by design. It cannot count as an explanation for a preferred past. A global reversal symmetry still allows particular subsystems to distinguish their two sides, as in [note 5](05-neutral-histories.md). We have not ruled out such observers or unusually informative finite intervals.

**A concrete falsifier · E5.** For the stated random rule one can fix a small tree, vary an independent leaf bit, preserve every attempted move, and count output differences, agreement and correct guesses separately. A reproducible failure of the odd parity census, or sustained advantage above the bounds under the specified limiting law and access, would defeat this calculation. A real physical test would additionally need an independently identified carrier, a way to measure the moves and evidence that these are the correct transition weights. No such identification is asserted.


## 7. Numerical checks and limits · E4

The [program](../experiments/moving_relations.py) enumerates reachable pairs of tree and sign map from a star. It verifies every reverse transition, transported comparisons, all odd output parities at every terminal tree, the inverse mask of a specified source, and the mean squared bias in each fixed sector. The starting star makes the census easy to describe. Connectivity makes the limiting predictions independent of that choice.

| Sites | Terminal trees | Tree and map pairs | Counts by number of changed sites, from 1 to $N-1$ |
|---:|---:|---:|---|
| 3 | 3 | 12 | 6, 6 |
| 4 | 16 | 384 | 144, 96, 144 |
| 5 | 125 | 24,000 | 7,680, 4,320, 4,320, 7,680 |

An independent check on the counts marks a uniformly oriented edge whose removal leaves $k$ sites on its chosen side. Choose the sites, two component trees and their joining endpoints. The probability of each size is

$$
\Pr(NF=k)=\frac{\binom Nk k^{k-1}(N-k)^{N-k-1}}{2mN^{N-2}}.
$$

For four sites the program also propagates **finite** path counts and optimizes guesses by evaluating all 16 sign assignments at each map. The initial star has centre 0, source 1, reader 2 and comparison reader 3. With $p=1/4$, the fresh accuracy is 50% before any attempts, 57.24% after 64 attempts and 61.28% after 256. Its limit is $41/64$. Pair agreement after replacement tends to $115/192$. A finite episode can differ substantially from a late prediction.

For a size comparison hold the expected background disagreement count close to ten by setting $p=10/N$. The last column is a lower bound. All columns concern the time limit at the specified finite size.

| Sites | Mean distance | Pair agreement after replacement | Correct fresh answer from one sign | Chance that at least 99% change |
|---:|---:|---:|---:|---:|
| 100 | 11.32 | 57.6795% | 50.00082% | ≥ 0% |
| 10,000 | 124.01 | 88.8763% | 50.00113% | ≥ 18.68% |
| 1,000,000 | 1,251.98 | 98.7071% | 50.00113% | ≥ 46.83% |
| 100,000,000 | 12,531.81 | 99.8686% | 50.00113% | ≥ 49.68% |

These values come from finite sums and powers. We did not simulate trajectories at these sizes. The distance sum stops below remaining mass $10^{-23}$, giving a truncation error below $10^{-15}$ for the mean at the largest size, before floating-point rounding. With $p=10/N$ the accuracy tends to $1/2+e^{-10}/4$, slightly above chance. The limit **exactly** at chance in section 5 uses a growing expected count. No parameters have been fitted to observations.

## 8. Relation to physics and earlier work

* [Janson, U151](../evidence/sources/U.md#u151) gives the labelled tree counting background. [Durhuus and Napolitano, U152](../evidence/sources/U.md#u152) study Ising signs on random trees and their geometry. [Mossel and Peres, U153](../evidence/sources/U.md#u153) treat transmission from a root through tree channels. These precedents already connect geometry, correlations and inference.
* [Forman and colleagues, U154](../evidence/sources/U.md#u154) study a different leaf reattachment process on binary trees. [Arrighi, Martiel and Perdrix, U136](../evidence/sources/U.md#u136) formulate reversible dynamics on evolving bounded-degree graphs. The present trees can have unbounded degree, and scheduling an attempt by labels is an extra structure.
* [Hosur and colleagues, U155](../evidence/sources/U.md#u155) study the loss of local information in quantum channels. [Mi and colleagues, U156](../evidence/sources/U.md#u156) investigate operator spreading in quantum circuits. [Wolpert and Kipper, U137](../evidence/sources/U.md#u137) distinguish kinds of physical memory and their time orientation. The separation of propagation and local recovery has precedents. Our specific contribution under review is the loop argument and the joint predictions for response, agreement and recovery in this changing geometry. No priority claim is made.
* **Physical scope · E3.** The algebra is classical. A permutation of the joint configuration basis has a unitary extension. This does not derive the Born rule, decoherence, a definite outcome or the dynamics of arbitrary quantum states. $W$ is dimensionless. Assigning an energy per disagreement would conserve that assigned energy. No stress tensor, continuous duration, Lorentz invariance, gravitational equation, interaction strength or continuum limit is established. Local edits on a changing tree need not respect a fixed background light cone. The stationary measure gives no derivation of thermodynamic initial conditions. There is no new E1 evidence.

## 9. What the result changes across the charter

| Direction | Consequence and remaining test |
|---|---|
| Structure and dimensions | Minimal comparisons give distances and rule out loops by construction. Recover spatial dimensions, stable regions and finite propagation scales from less restrictive inputs. |
| Time | A two-sided law permits strong influence. The symmetry still leaves the direction of reliable internal records unexplained. |
| Quantum observation | Two readable signs can agree for the wrong reason. A shared outcome requires a specified physical channel and, in quantum theory, a separate account of measurement. |
| Consciousness | No criterion for experience follows from agreement or reconstruction. A proposed link would need an independent prediction. |
| Self and memory | A globally reversible record may require access far beyond a local system. Persistent identity needs a mechanism that maintains usable information across updates. |
| Local and extended access | Even the attempt list can be inadequate for a reader of few signs. A global decoder has a different information set, with no implication of higher-dimensional experience. |
| Causation and agency | Altering a local sign can alter almost every answer. An intervention test and inference from one observed answer measure different things. Neither establishes autonomous choice. |
| Ontology | Many imagined origins yield the same snapshot. No particular history, root or unique experienced reality is selected. |

**Three judgments.** One mathematical rule links geometry, interaction and the distribution of stored information in this class. The strong conjecture that these suffice for reliable common memories fails. A shared physical origin in nature remains unverified. A shared ontology remains a philosophical possibility (E7).

**Next decisive question · E6.** Could the same autonomous law protect some coarse observables while dispersing the rest of the microscopic information? Test for an interval in which a local disturbance has reached separated regions, several of them can still read it, and their records independently identify the same temporal side. Derive the accessible regions and any record medium without marking the source in advance. Count the ordering and clock resources of the entire system. Compare with stationary common preparation, an explicit low-entropy boundary and the same dynamics with storage removed. A short engineered copying sequence or a permanently frozen answer would leave the central problem open.
