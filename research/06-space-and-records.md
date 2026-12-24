# Can the same law make space and a past?

**Research note 6 · 24 December 2026 · v0.2.0-alpha.6**

[Charter](../paper/charter-v1.md) · [Foundations study](https://github.com/CPTM511/time-observation-reality/issues/6) · [Calculations](../experiments/space_records.py) · [Results](../experiments/space_records.json) · [Assessment](../STATUS.md)

**Candidate.** Give every elementary system a finite number of reversible moves. Favour histories in which alternative routes reach the same place and independent records agree about the same event. Use one strength of preference for both, with no preferred end of time. Could this make an extended space, a direction of entropy increase and observers with reliable records typical together?

**Verdict.** This proposal fails twice. Fixing the number of neighbours leaves too many ways of connecting them. A bounded preference per cell cannot make the tested spatial geometries typical under the stated prior. Even imposing a spatial lattice leaves a second failure. A symmetric reward for agreement at both ends makes good records common without favouring their creation in either direction.

**What a repair teaches us.** Reward the end with better agreement, without specifying which end wins. A measurable direction appears. Yet the distribution of *complete histories* then approaches that of choosing a special end by a fair coin. We give a bound on the difference, including tests that apply the same intervention to both populations. A successful prediction of this arrow would give little evidence for choosing between those explanations.

![A diagram comparing four record mechanisms at 90 percent present agreement, and a plot of the discrepancy between two candidate laws.](../figures/space-records.svg)

## 1. What enters the law?

[Note 5](05-neutral-histories.md) allowed every pair to interact at fixed prior odds. Its world became too densely connected. Its recording trees also retained exactly the prior on their wiring. The first change here is to impose an exact limit on the number of moves. The second is to distinguish a readable record from an operation that actually writes one.

- **Possible places.** At each of $N$ cells there are three types of move. A move of type $i$ carries cell $v$ to $\pi_i(v)$, where each $\pi_i$ is a permutation. We allow inverses, repeated neighbours and loops. The graph $G$ is the ordered triple of permutations. Its undirected distance counts the fewest moves. This gives degree at most six, with neither coordinates nor a choice of metric in metres. Labels serve for counting. We test below how much they matter.
- **Possible events.** Put one bit $A_v$ and three target bits per cell. The outgoing link $e=(v,i)$ uses target $B_e$ at $\pi_i(v)$ in register $i$. All $E=3N$ target registers are different. An elementary operation preserves the sources and acts as
  $B_e^1=B_e^0\oplus f_e(A_v)$.
  Each table $f_e$ maps one bit to one bit. The two entries can be chosen independently. Each operation is its own inverse. The superscripts name the two ends of a comparison. Swapping the ends preserves the rule. The model supplies one reversible step and no continuous time.
- **Reference probability.** Choose the three permutations independently and uniformly. Choose all truth tables, all sources and the targets at end 0 by independent fair bits. This gives a uniform distribution $U$ over allowed histories. The same definition starting at end 1 gives exactly $U$. The graph, operations and state are all random in this ensemble. A fixed but unknown operation in an actual apparatus would require separate calibration.
- **Score.** Let $C(G)$ count successes of $\pi_i\pi_j(v)=\pi_j\pi_i(v)$ over $i<j$ and all $v$. Let $R_t$ count targets at end $t$ that equal the corresponding source. Each of these three counts is between 0 and $E$. The same dimensionless weight $w=2^\lambda\ge 1$ rewards each success.

$$
P_{\rm both}(h)=\frac{U(h)}{Z}\,w^{C(G)+R_0+R_1}.
$$

This is a law on complete assignments. It is unchanged by relabelling the cells or exchanging ends. Three colours, the existence of bits and memory registers, a way to compare paths and a class of reversible interactions are inputs. We ask whether the arrangement and the use of those resources follow. The proposal has no definition of a subject built into its score.

**Defeat conditions.** At fixed $\lambda$, spatial neighbourhoods should have bounded polynomial growth on an increasing range of scales. In the large system test below the bound holds at every radius. On such a geometry, extensive regions should display a reproducible difference in the creation of new records and in coarse entropy, even without selecting the direction by hand. Failing either test defeats this particular common explanation. An observer need not track every bit in these tests.

## 2. Fixing the degree does not solve the problem of space

### A counting obstruction · E2

Let $\mathcal L_N$ consist of connected triples satisfying, for every cell and integer $s\ge 0$,

$$
|\mathcal B_s(v)|\le c_0(1+s)^d .
$$

Here $\mathcal B_s$ is a ball in move distance, $d\ge1$ and $c_0\ge 2$ are fixed independently of $N$. The test is deliberately permissive about collapse to lower dimension. A line or a cycle can pass. This is a test of spatial growth with all short-distance links counted as elementary. Negatively curved growth at all scales, scale-dependent effective distances or a spatial subgraph hidden among other connections can evade this test.

**Claim.** Under the reference law for graphs,

$$
-\log_2 U_G(\mathcal L_N)=2\log_2(N!)+O(N)=2N\log_2 N+O(N).
$$

For $b$ fixed move types in place of three the leading coefficient is $b-1$. This is a relative probability cost. A short instruction can specify an enormously improbable graph.

**Proof.** There are $(N!)^b$ triples or, more generally, tuples. A single cycle for the first move and identities for the others already give $(N-1)!$ allowed tuples. For the upper bound we provide the counting argument, related to the separator method for small graph classes in [Dvořák and Norine, Theorem 4](https://www.math.mcgill.ca/snorin/papers/besmall.pdf#page=4).

1. Any induced subgraph with $n$ vertices has the same upper growth bound because deleting vertices cannot shorten a path. Take $r=\lfloor n^{1/(2d)}\rfloor$. For sufficiently large $n$, every radius-$r$ ball has size at most $c_0(1+r)^d\le n/3$.
2. Grow a ball from any remaining vertex. The product of the $r$ successive ratios of ball sizes is at most $c_0(1+r)^d$. At some step the next layer therefore has at most $O(\log n/r)$ times the current ball's size. Cut out that ball. At most $2b$ directed moves touch each vertex of the outer layer, so the number crossing the cut is at most $O(b\log n/r)$ times the removed volume.
3. Repeat in the remainder using the original $n,r$ until the removed set first reaches size $n/3$. Its size is at most $2n/3$. The two sides together have at most $O(b n^{1-1/(2d)}\log n)$ crossing moves. Recurse on both sides.
4. Encode the ordered binary partition tree in $O(N)$ bits by a traversal, subdividing constant-sized pieces to leaves. Give the leaf labels by one of $N!$ permutations. At a split of size $n$ encode each crossing move by type and ordered endpoint indices within the node, using $O(\log n)$ bits per move plus the count. Record internal moves in the constant-sized pieces directly. No move is lost or encoded at two distinct splits. The non-leaf cost charged to each cell at that split is $O(n^{-1/(2d)}\log^2 n)$. Along a branch sizes decrease by at least a fixed factor, so the sum per cell is bounded independently of $N$.

Thus at most $N!2^{O(N)}$ tuples pass. The two counts prove the claim. For connected graphs, an automorphism preserving all move colours and directions is determined by the image of any one cell, hence has at most $N$ choices. Each isomorphism class has between $N!/N$ and $N!$ labelled realizations. Conditioning the reference on connectivity costs at most $\log_2 N$ bits because the first move alone is a full cycle with probability $1/N$. Giving connected unlabelled classes equal weights therefore changes the log probability by at most another $\log_2 N$. The leading cost survives both changes.

### Which additional laws could overcome it?

For any positive weight whose largest to smallest ratio is at most $2^{aN}$, including weights involving unobserved matter histories, the probability of $\mathcal L_N$ is at most

$$
2^{aN} U_G(\mathcal L_N)=2^{-2N\log_2 N+O(N)}.
$$

This follows by bounding the numerator by the largest weight and the normalizer by the smallest. The candidate has $a=9\lambda$. Even selecting observations that cost another $O(N)$ bits of log probability cannot offset this bound. For example, at either end of the reference ensemble the probability of all $3N$ matches is $2^{-3N}$. Its probability under the tilt is at least $2^{-(3+a)N}$. Conditioning on that event still leaves the tested spatial class scarce.

A weaker premise also suffices **before** conditioning. If $D(P\Vert U)\le aN$ in bits and $p=P(\mathcal L_N)$, grouping by the binary event gives

$$
aN\ge p\log_2(1/U_G(\mathcal L_N))-1 .
$$

The subtraction is the upper bound on binary entropy. Thus $p=O(1/\log N)$. This weaker guarantee need not survive conditioning on rare evidence. Neither proof applies to a different starting measure already concentrated on geometric graphs, forbidden configurations, an unbounded interaction strength or a history score growing as $N\log N$ or faster. A bounded contribution per cell **per step** over a growing number of steps need not satisfy the premise.

The underlying entropy problem has a clear precedent. [Konopka, equations 29–43](https://arxiv.org/pdf/0805.2283#page=9) compared contributions of regular and low-energy graphs and obtained inverse temperature scales proportional to $\ln N$. [Chen and Plotkin](https://arxiv.org/abs/1210.3372) found a related size effect in an ensemble favouring approximate manifolds. Here the explicit event, reference over moves and treatment of additional records delimit the conclusion.

### A joint information bound for geometry and records · E2 and E3

Replace the classical state at a selected end by any conditional quantum state $\rho_G$ of the $4N$ qubits. Compare the resulting classical-quantum ensemble with $U_G$ and the maximally mixed register state $\tau$. Suppose the law is supported on a graph class $\mathcal A$. Measure the registers in the stipulated product basis and let the mean error of the $E$ targets relative to their associated sources be $\delta\le 1/2$. Then

$$
D(P_G\rho_G\Vert U_G\tau)\ \ge\
-\log_2 U_G(\mathcal A) + E[1-h_2(\delta)] .
$$

Here $h_2$ is binary entropy and $P_G\rho_G$ denotes the block-diagonal state with blocks $P_G(g)\rho_g$. To prove the result, split the relative entropy into its graph term and the conditional mean of $D(\rho_G\Vert\tau)$. The graph term is at least $-\log_2 U_G(\mathcal A)$ by comparison with the uniform reference conditioned on $\mathcal A$. Read the $E$ error bits $A_v\oplus B_e$ and discard the sources. Under $\tau$ the errors are jointly fair even when several targets share one source. By [data processing](https://arxiv.org/abs/1512.06117) the conditional state term is at least $E$ minus the conditional entropy of these errors. Subadditivity and concavity bound that entropy by $E h_2(\delta)$ after averaging over graphs.

The bound is tight. Take the conditioned graph reference, fair independent sources and independent bit errors with probability $\delta$, all diagonal in that basis. A reversible controlled flip from targets initially carrying those errors produces the equality state. The same state can simply persist without ever being written in the comparison. This bound concerns a specified contemporaneous readout. A single bit transported through equilibrium without a surviving copy is outside this claim. A relative entropy in bits specifies neither an energy cost nor the thermodynamic entropy of a gravitational universe.

## 3. Can exact path agreement rescue space?

### An exact solution and a second obstruction · E2

At fixed graph and sources, each initial target and the truth-table entry actually used are two independent fair bits under $U$. They determine the two endpoint errors bijectively. Thus both error vectors are independent fair bits under $U$, also across links. The unused entry of each table remains fair. Summing the record factors in $P_{\rm both}$ gives the same constant $[(1+w)/2]^{2E}$ for every graph. It follows that

$$
P_G(g)\propto U_G(g)w^{C(g)},\qquad
\delta=\frac{1}{1+w}.
$$

The errors are mutually independent with this probability in the full ensemble, before fixing the operations. Consequently the relative entropy of the complete law with respect to $U$ is $D(P_G\Vert U_G)+2E[1-h_2(\delta)]$. In the coordinates consisting of the graph, sources, two error vectors and unused entries, only the graph and the error probabilities change. The two parts share a parameter but in this model they exert no further statistical selection on one another. Deleting the square score leaves perfectly unchanged record statistics and uniformly random moves.

Let $\mathcal F_p$ require **both** connectedness and exact closure of every square on an odd prime number $p$ of cells. In a connected commuting action the cycles of any one permutation have equal length. A word in the other moves and inverses transports any starting cell to any other and preserves that length. At prime size every nonidentity move must therefore be a full cycle. Every permutation commuting with that cycle is one of its powers, since the image of one point determines all other images. Choose the first nonidentity move. There are $(p-1)!$ cycles, with $p^2$, $p$ or 1 choices left depending on its position. Hence

$$
T_p=(p-1)!(p^2+p+1),\qquad
g_p=-\log_2 U_G(\mathcal F_p)=\log_2\frac{p(p!)^2}{p^2+p+1}.
$$

Even an arbitrarily large square reward has a problem. Split the cells into two orbits of sizes $i$ and $p-i$, with $1\le i\le (p-1)/2$. On each orbit choose a full first cycle and two powers. The number of **disconnected** tuples with the same perfect score is at least

$$
\sum_i\binom{p}{i}(i-1)!i^2(p-i-1)!(p-i)^2
=p!\frac{p(p^2-1)}{12}.
$$

The smaller orbit is distinguished by size, so this count has no duplicate splits. All these configurations have identical graph weight and integrated matter weight to each member of $\mathcal F_p$. Consequently for any $w\ge1$,

$$
P_G(\mathcal F_p)\le
\frac{T_p}{T_p+p!\,p(p^2-1)/12}=O(p^{-2}).
$$

This argument applies even at size-dependent strength. It rules out concentration on this *exact* connected solution. It does not exclude an extended geometry with a small density of open squares. Conditioning on connectedness explicitly removes this two-orbit obstruction.

**Numerical cross-check, E4.** Take $p=1009$, $E=3027$ and $w=9$. One end then has 90% agreement. Selecting the exact connected commuting class costs 17,228.33 bits under the graph reference. Achieving the stated simultaneous record accuracy on that class costs another 1,607.35 bits at minimum. At this $w$, $P_G(\mathcal F_p)\le w^{3p}2^{-g_p}<2^{-7632}$. Even allowing any $w$, the two-orbit bound is below $1.18\times 10^{-5}$.

Under a reference explicitly conditioned on connectivity, $P_G(\mathcal F_p)\le p w^{3p}2^{-g_p}$. For at least half the mass to be there, the common law would require

$$
\delta\le\frac{1}{1+2^{(g_p-1-\log_2 p)/(3p)}}.
$$

At $p=1009$ the error ceiling is about 1.903%. This is a necessary condition. The scaling is $O(p^{-2/3})$. The same coupling cannot retain fixed nonzero register error and make this exact spatial solution typical even after the connectivity repair. This cross-check is specific to this ensemble and to a single common weight.

### Hard constraints as a separate proposal

Now **assume** connectivity and exact square closure from the start. All paths reduce to three signed move counts. Every radius-$s$ ball contains at most $(2s+1)^3$ cells. To test whether three independent directions actually occur, choose uniformly within $\mathcal F_p$. Identify a full cycle with translation by one on a circle of $p$ cells. A tuple is represented by a nonzero triple of step sizes modulo $p$, up to a common nonzero multiplier. Every class has $(p-1)!$ labelings because precisely $p$ translations preserve the three moves. Thus a uniform nonzero triple gives the correct distribution of ball sizes.

The number of integer displacement vectors with sum of absolute coordinates at most $s$ is

$$
V_3(s)=\sum_{j=0}^3 2^j\binom{3}{j}\binom{s}{j}.
$$

Choose the nonzero coordinates, their signs and positive lengths with sum at most $s$. Two different displacements in a radius-$s$ ball can coincide only if a nonzero displacement of length at most $2s$ closes. For $2s<p$, each such displacement imposes one nonzero linear equation on three step sizes. Choosing two freely leaves one determined and the all-zero triple is excluded. A union bound gives

$$
P(|\mathcal B_s|=V_3(s)\mid\mathcal F_p)
\ \ge\ 1-(V_3(2s)-1)\frac{p^2-1}{p^3-1}.
$$

For $s=o(p^{1/3})$ the probability tends to one, simultaneously at every site by translations. At $p=1009$, $s=2$ the lower bound is 87.31% to two decimals. At $p=101$ exhaustive enumeration gives 5,928 of 10,303 classes at full radius-two volume. The bound there is vacuous. These are statements about reachable volumes. They provide no Lorentzian metric. Three kinds of move were chosen in advance. The hard constraints give neither a reason for that number nor for the constraints themselves. For related counting and random graph results see [Abdesselam et al.](https://link.springer.com/article/10.1007/s40993-024-00531-8) and [Marklof and Strömbergsson](https://arxiv.org/abs/1103.3152).

## 4. A readable record and an act of recording

### Rewarding both ends · E2

For a specified set of $m$ links let $\Delta$ count the change in the number of matches from end 0 to end 1. Conditional on $G$, the tables and all sources, links with $f_e(A_v)=0$ give zero change. Each remaining link necessarily matches at exactly one end. The score of its two ends is constant, so its initial target is fair and independent. Its contribution is a fair sign. Using the moment bound $\cosh t\le e^{t^2/2}$ for each sign, applying Markov's inequality and optimizing at $t=\gamma$ gives

$$
P_{\rm both}(|\Delta|\ge\gamma m\mid G,f,A)
\le 2\exp(-m\gamma^2/2).
$$

This permits regions chosen using the graph, sources and operations before looking at targets. A union bound still suppresses a fixed positive gap over any family with log count $o(m)$. Searching every subset after observing its records can defeat that conclusion. It also says nothing about a local direction measured by an entirely different observable.

Because the step is an involution and the score treats both ends equally, even for each fixed graph and tables the endpoint state distributions are identical. The sum of marginal register entropies has zero expected change. This is a stronger limitation than zero mean direction across a population of highly asymmetric universes. Here large, predetermined regions rarely show a material difference in the number of correct records in a single history.

### A causal comparison with no new experimental data

Use a specific response rule. Draw a history, keep the gates and the targets at one end fixed, replace the sources there by fresh independent fair challenge bits, apply the same operation and score the targets at the opposite end against the new challenge. Repeat in the opposite direction on a separate copy. The intervention is stipulated. Reweighting the resulting history would answer a different question.

A challenge equals the old source half the time. Then the old endpoint accuracy $1-\delta$ applies. Otherwise the independent unused table entry makes the result fair. Hence **both** directional success rates are

$$
a_{\rm both}=\tfrac12(1-\delta)+\tfrac14 .
$$

At 90% passive agreement they are 70% each. The data selection in this law can correlate a table with its source. Keeping that table fixed during replacement matters. Treating the selected populations as if they were freely prepared inputs could give an incorrect causal conclusion.

## 5. Repair the time law and try to distinguish it from a boundary

### One marked end · E2

Select an end $T$ independently by a fair coin. Reward $R_T$ alone, retaining $w^{C(G)}$. Call the two normalized conditional laws $P_0,P_1$ and their equal mixture $Q$. The same graph marginal appears in all three. At the marked end the target equals its source with independent error probability $\delta$. In this construction the tables remain independent and uniformly distributed, also conditional on the marked-end bits. Generate the other end by the inverse step.

At fixed tables let $K$ count those for which $f_e(0)\ne f_e(1)$. For each of these responsive gates the target at the unmarked end is an error bit or its complement, independent of the source. For an unresponsive gate the target there is a possibly inverted copy of the old noisy record. These copies are already correlated. At fixed tables each target is fair at the marked end. Thus the increase from the unmarked to the marked end in the sum of individual register entropies and the challenge advantage obey

$$
\begin{aligned}
\Delta S_{\rm registers} &= K[1-h_2(\delta)],\\
a_{\to T} &= \tfrac12+\frac{K}{E}(\tfrac12-\delta),\qquad
a_{\leftarrow T} = \tfrac12.
\end{aligned}
$$

For the first challenge only responsive gates transmit the new source through the old error. For the reverse challenge the marked targets are fair relative to the new sources, before applying the inverse. The fine-grained joint entropy is conserved. The marginal sum depends on the given partition into registers, and the formula compares ensemble entropies conditional on a design. It does not measure heat production.

Uniform tables give mean $K/E=1/2$. At the benchmark the directed rates are 70% and 50% and the mean marginal entropy increase is 0.26550 bits per link. The unmarked end has 50% passive agreement averaged over tables. A **uniformly sampled** end in $Q$ has 70% passive agreement. Observing the marked end gives 90%. That distinction is necessary for comparing the laws fairly.

| Mechanism at $w=9$ | Agreement at inspected end | Fresh challenge toward it | Fresh challenge away | Increase in marginal entropy per link toward it |
|---|---:|---:|---:|---:|
| Reward both ends, inspect either | 90% | 70% | 70% | 0 |
| Reward one end, inspect that end | 90% | 70% | 50% | 0.26550 bits on average |
| Ordinary controlled copying from biased independent targets | 90% | 90% | 50% | 0.53100 bits |
| Static correlated registers, identity operation | 90% | 50% | 50% | 0 |

In the last two rows fix the operations by hand and use the same distribution of inspected register values. Their inspected-state information cost is identical, including the graph term if the graph is matched. They differ in their physical preparations and in the chosen tables. Their full history priors need not have the same cost. The special preparation in the third row is an explicit low-entropy boundary rival. Matching only a present snapshot cannot choose among these four possibilities.

### A symmetric rule with no marked end · E2

A bolder repair lets the better-recorded end win within each history. No coin or endpoint label enters the new weight.

$$
P_{\max}(h)\propto U(h)w^{C(G)+\max(R_0,R_1)}.
$$

The maximum is taken **after** summing over all links. This couples regions however far apart they are. Replacing it by a sum of linkwise maxima removes the common choice. For a single link the four match patterns then have weights $1,w,w,w$, with 1 for two mismatches. Each end has accuracy $2w/(1+3w)$ and no persistent advantage. At $w=9$ the two accuracies are both $9/14$. The nonlocal comparison is doing work.

**Can the whole-history rule be told apart from choosing a boundary?** Write $\eta=\sum_h\min(P_0(h),P_1(h))$. Because both endpoint normalizers coincide, the normalized pointwise maximum of $P_0,P_1$ is exactly $P_{\max}$. This normalization has a precedent in [normalized maximum likelihood](https://research.ibm.com/publications/strong-optimality-of-the-normalized-ml-models-as-universal-codes-and-information-in-data). Decomposing the mixture into its maximum and minimum gives

$$
Q=(1-\eta/2)P_{\max}+(\eta/2)P_{\min}
$$

where $P_{\min}$ is the normalized pointwise minimum. For total variation distance $d_{\rm TV}=\tfrac12\sum_h |P(h)-Q(h)|$, this proves $d_{\rm TV}(P_{\max},Q)\le\eta/2$.

Bound each minimum by the geometric mean. Under the reference law the two match indicators on each link are independent fair bits. In $P_0$ one is rewarded and the other fair, with roles exchanged in $P_1$. The graph law is identical, and conditional on the match vectors the remaining variables have identical distributions. The [Bhattacharyya overlap](https://arxiv.org/abs/1401.4788) therefore factors,

$$
d_{\rm TV}(P_{\max},Q)\le
\frac12\sum_h\sqrt{P_0(h)P_1(h)}
=\frac12\left(\frac12+\sqrt{\delta(1-\delta)}\right)^E .
$$

**What emerges?** In $Q$, conditional on the marked end, the mean difference in match fractions toward it is $1/2-\delta$. The differences are independent bounded variables across links. Their mean has variance at most $1/E$. Thus for fixed $\delta<1/2$ the marked end wins by a macroscopic fraction with probability tending to one. The probability of inferring the wrong end from the larger count, breaking ties fairly, is exactly $\eta/2$ because this rule selects the larger of two equally likely likelihoods. The absolute match gap has the same limiting concentration under $P_{\max}$ by the distance bound. Each sign of a nonzero gap remains equally likely by reflection. This is a statistical direction in a single pair of snapshots.

For any response rule applied identically to the two distributions of complete histories, the difference of probabilities for a resulting event is at most their total variation. To see this, weight the signed probability differences by the conditional event probabilities in $[0,1]$ and bound by the sum of the positive differences. This covers the specified fresh challenges, including choosing the better end **before** the challenge. Using the inferred end in $P_{\max}$ instead of the marked end in $Q$ adds at most another $\eta/2$ error. Hence the advantage of the directed challenge approaches the same value in both laws. A history-dependent intervention that changes the physical law itself, rare conditional subsamples or access to an extra hidden marker are outside this comparison.

| Number of links at $w=9$ | Exact sum for $d_{\rm TV}$, rounded | Upper bound, rounded |
|---:|---:|---:|
| 3 | 0.08045 | 0.256 |
| 24 | 0.0005713 | 0.002361 |
| 48 | 0.000002016 | 0.00001115 |
| 96 | $3.241\times10^{-11}$ | $2.487\times10^{-10}$ |

At 3,027 links the bound is below $2.26\times10^{-294}$. This is an analytic upper bound on a difference of probabilities in the stipulated model. It is **not** a measured significance or a probability for a cosmic theory. The argument applies at any fixed $w>1$. At $w=1$ both laws coincide exactly, the arrow vanishes and the bound is loose.

A symmetric maximum can thus yield a directional signature while nearly reproducing the predictions of an explicitly chosen boundary. Removing the proposed global maximum in favour of the boundary mixture preserves these successful predictions up to the displayed error. The result shows why witnessing a strong arrow alone can leave the explanation of that arrow unresolved.

## 6. Reassessment of the whole proposal

| Direction in V1.0 | Consequence | Remaining obstacle |
|---|---|---|
| Space and higher dimensions | Sparse moves alone fail. Hard commuting and connected moves yield local three-dimensional volume growth in a prime-size limit. | The move count, inverses and consistency constraint were supplied. The law has no metric calibration, curvature dynamics or common light cone. |
| Time | Equal endpoint rewards suppress extensive changes in accuracy. A common maximum produces an ordered pair of ends. | Two snapshots give no long-lived clock or accumulated duration. An explicit boundary can do almost exactly the same job. |
| Measurement and reality | The information bound covers quantum states read in a fixed basis. | The history model uses commuting data. It does not derive that basis, Born probabilities, decoherence or the realization of one outcome. |
| Consciousness | Report accuracy and causal sensitivity are distinct. | No observable here establishes experience, a subject or a neural mechanism. |
| Self and memory | Several persistent copies can carry a common past report even when no fresh source would be recorded. | The architecture is given. Continuity of a self across an extended sequence remains untested. |
| Access beyond the local observer | A global rule can align the scores of distant regions. | No internal observer has been shown able to compute the maximum or access a whole history. |
| Causality and agency | A fresh source distinguishes several mechanisms with identical inspected registers. | The replacement operation is specified externally. No account of autonomous choice or of free will follows. |
| Ontology | There is an explicit error bound between two explanations of a directional history. | Neither selects a unique experienced world. Different reference measures change typicality. |

**Physical assessment.** A fixed graph supports one-link operations, executable in a bounded number of layers since the degree is bounded. All gate maps are reversible on the given classical states and extend to unitary permutations on a computational basis. The copying example preserves orthogonal input labels. No claim of copying arbitrary quantum states is involved. A diagonal ensemble is a classical special case. A microscopic theory would have to account for energy, charges, preparation and recycling of targets, and the relation of a gate step to proper time. No stress-energy dynamics or physical no-signalling result for the global weights is available. The entropy differences here are information in bits under a specified coarse graining. [Zwolak, Quan and Zurek](https://arxiv.org/abs/0911.4307) study mixed recording environments in a decoherence model. [Huber et al.](https://arxiv.org/abs/1404.2169) analyse energy and correlation in a thermodynamic setting. Neither calculation licenses treating the present scores as energies.

**Empirical assessment, E5.** The table in Section 5 gives a possible test on an ensemble of reversible gates and targets calibrated independently. Classify the initial states, fix the inspected end and replacement procedure, and freeze the score before observing challenge responses. Use independently prepared histories as sampling units. Repeated targets of the same challenged source can be correlated. Compare errors and missing reads to a stated measurement model. The ordinary copying and static rivals predict visibly different responses. The two global explanations at the end of Section 5 give no comparable opportunity with the same prescribed interventions. We have identified no physical ensemble in which these preparations, both ends and the graph prior are available for a cosmological test. There are no new observations or experiments in this release.

**Relation to prior work.** [Quantum graphity](https://arxiv.org/abs/0801.0861) already asks whether geometry can arise from graph dynamics. Graph entropy, the counting of commuting actions, the data-processing inequality, maximum likelihood and overlap bounds all have precedents. The present comparison puts the spatial event, a record cost, a change of inputs and two rival endpoint laws in one model. The restricted proofs stand on their assumptions. Originality and independent review remain open.

**Next discriminating test, E6.** The strongest surviving mechanism here compares two whole ends at once. Can a local, reversible rule with conserved resources create *both* a sparse effective geometry and successive, independently testable records through many steps without a global comparison, a fixed supply of blank cells or a special initial end? A growing number of steps escapes the bounded-score premise. Test whether the same registers can actually be reused and whether the apparent history weight reduces to an endpoint term. Compare with a special boundary under the same dynamics, accessible interventions and observer selection. A reduction to that rival would remove the case for a distinct mechanism.

## 7. Reproduction and checks · E4

Run `python3 experiments/space_records.py` from the repository root with assertions enabled. It uses only the standard library. See [saved output](../experiments/space_records.json), [figure](../tools/space_figure.py) and the [replay guide](../REPRODUCING.md).

- Enumerate every ordered triple of permutations at sizes 2 through 5 and check the transitive commuting counts against $(n-1)!\sum_{abc=n}bc^2$ from the counting formula of [Abdesselam et al.](https://link.springer.com/article/10.1007/s40993-024-00531-8). Enumerate the translation classes at size 101. These small checks cannot establish the asymptotic proofs.
- Enumerate all 1,024 one-source, three-target histories including all truth tables, both values of a fresh source and both directions. Check the target marginals and responses separately in each of the 64 fixed designs at a marked end. Compare the directly computed total variation with an independent sum using the relative match count. At $w=9$ the difference in successes on one link has weights $1,10,9$ on $-1,0,1$ when the right end is marked. Convolution gives the exact rational sums. The likelihood ratio depends only on the total difference, so this reduction preserves total variation.
- [Independent offline checks](../tools/verify.py) use a different sum over the two match counts and a separate evaluation of the graph and entropy costs. The combinatorial probabilities are exact integer ratios before display rounding. Logarithms use floating point. The very small large-system upper bound uses decimal arithmetic. No sample frequencies or fitted parameters enter this comparison.
