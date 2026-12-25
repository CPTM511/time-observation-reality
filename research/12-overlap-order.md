# Can distant observers agree on the order of events?

**Research note 12 · 25 December 2026 · v0.2.0-alpha.12**

[Foundations study](https://github.com/CPTM511/time-observation-reality/issues/6) · [Charter](../paper/charter-v1.md) · [Program](../experiments/overlap_order.py) · [Results](../experiments/overlap_order.json) · [Assessment](../STATUS.md)

Imagine a universe in which nobody can see a master clock. Each observer finds a collection of short records. Some of the events in one record also occur in another. Could the pattern of overlaps tell the observers who their neighbors are, which way to read each other's histories and why they remember a common past?

**Candidate · E6.** Take local sequences and coincidences between them as fundamental. Two places are near if they can compare events directly. Consistency along all available routes might turn local order into a common time, and the propagation of a new event along those routes might make that time observable from inside.

**A test that could defeat it.** Give the observers independent events, permit shifts and reversals, and remove a privileged source. Can relative order survive across an arbitrarily large world? Even if it does, can the inferred shifts fit one start time per observer? Can the records distinguish an earlier cause from an equally good reversed account?

**Verdict.** The first question has a conditional yes. On a known square grid, allowing a mismatch of up to one pulse, **five readings per end of a link lose all advantage at large distance. Six retain an advantage.** On a line every fixed finite length fails. The successful model already assumes compatible reading conventions and enough overlap. We test both assumptions below.

The other two questions separate sharply from the first. Four records can agree on their reading direction while the clock offsets contradict one another. Even perfect relative order leaves a reversal of the whole history invisible. This narrows what a theory of a shared past must explain.

![Two six-pulse logs align uniquely. Four shifts around a square can fail to sum to zero even with consistent direction. Among squares with four unique matches, 77.19 percent fail the offset test.](../figures/overlap-order.svg)

## 1. What an observer gets

[Note 11](11-record-window.md) gave 100 readers an ordered display. Two values circulated. Without access to the moving clock the display concealed which temporal side supplied an answer. Here every link carries its **own independent sequence of fair bits**. Nothing broadcasts a common value to the universe.

First grant a known undirected comparison graph $G$. Each observer $i$ has a private reading convention $s_i\in\{-1,+1\}$, independent and fair. The same convention applies at all its ports. A port means one input on one link. Take consecutive length-$W$ windows from a link's sequence. In an arbitrary reference order their starting indices differ by $g$, uniform on the integers from $-D$ to $D$, with $W>D$. Different links draw their shifts independently. Each end presents its window in its own convention, reversing it when the sign is negative.

There is no common starting pulse, externally visible sign or designated home. **There is a common pulse resolution, bounded misalignment and an assumption that each reader uses one convention across its ports.** Start positions may differ from port to port. There are no dropped or corrupted pulses. We will remove the overlap guarantee and compare a law without preassigned reader signs.

The target for sites $u,v$ is $s_us_v$. A correct answer tells them whether one must turn a log around to compare it with the other. It tells them neither the date of an event nor which way entropy increases. We allow messages or a joint analysis of the logs. Alone, an observer sees independent fair words with exactly the same law under both signs.

**Long-range recovery** means that the best success probability stays above $1/2$ by a positive amount as separation grows. It need not approach one, include every site or use a bounded number of communication rounds. We first allow arbitrarily large finite boxes containing the two sites, then increase the separation. See [Abbe and colleagues, U162](../evidence/sources/U.md#u162) for the general synchronization problem.

## 2. What one comparison reveals · E2

Write $x,y$ for the two words and $y^R$ for the reversed second word. Indices start at zero. At shift $g$ the shared positions must satisfy $x_i=y_{i-g}$ wherever both indices are valid. The union uses $W+|g|$ independent bits. Thus the two likelihoods for relative sign $+1$ and $-1$ are

$$
P_+(x,y)=\frac{1}{2D+1}\sum_{g=-D}^{D}
  2^{-W-|g|}\,\mathbf 1\{x_i=y_{i-g}\text{ throughout the overlap}\},
\qquad P_-(x,y)=P_+(x,y^R).
$$

Reversing both words exchanges $g$ and $-g$, leaving the distribution unchanged. Conditional on all signs, links are independent. For example, `001011` and `010111` admit only the same reading direction and shift $+1$ at $D=1$. Two strings of zeros permit either direction.

Let $t=(P_+-P_-)/(P_++P_-)$ on the support. Under the equal mixture of the two likelihoods define

$$
q=\Pr(|t|=1),\qquad r=\mathbb E[t^2],\qquad
\eta=\mathbb E|t|=\tfrac12\sum_{x,y}|P_+-P_-|.
$$

* $q$ counts pairs that **force** the relative sign. Accept these and erase all ambiguous answers. The accepted links occur independently with probability $q$, even conditional on the reader signs.
* $r$ includes ambiguous evidence. It controls an upper bound on how much the entire network can reveal.
* $(1+\eta)/2$ is the optimal single-link success probability. On a path the reliability $\eta$ multiplies along successive links.

These are different quantities. In particular a high chance of answering one comparison correctly can coexist with no reliable inference across large distances.

## 3. How space changes the answer · E2 and E3

Let $C_p(u,v)$ be the probability that $u$ and $v$ are connected if each link independently survives with probability $p$. Let $P^*$ be optimal success using **all** raw words. Then

$$
C_q(u,v)\ \le\ 2P^*-1\ \le\ \sqrt{C_r(u,v)}.
$$

**Lower bound.** Along a path of forced signs multiply them. Every intermediate convention cancels. If no path survives, guess. On the reports consisting only of signs and erasures this rule is optimal, since every disconnected component can be flipped independently.

**Upper bound.** This is the symmetric binary information-percolation bound of [Abbe and Boix, U163, Theorem 3.6](../evidence/sources/U.md#u163). Reversing $y$ is the required involution. Here is a direct derivation for this finite channel.

Let $X=s_us_v$, and $Z$ be the sign product at one edge. Given all other observations write $b=\mathbb E[Z]$ and $c=\operatorname{Cov}(X,Z)$ under that conditional law. Conditional on $a=|t|$, the sign of $t$ is an observation of $Z$ with probability $(1+a)/2$ of being correct. Use a fair coin at zero. The magnitude has the same distribution at either input, and the likelihood ratio depends only on $t$.

Averaging over the two possible reports, the increase in the mean square of the posterior mean of $X$ is

$$
\frac{a^2c^2}{1-a^2b^2}\ \le\ a^2\frac{c^2}{1-b^2}.
$$

Indeed, report $z=\pm1$ has probability $(1+zab)/2$ and changes the conditional mean by $zac/(1+zab)$. When $|b|=1$ both gains vanish. After averaging over $a$, revealing $Z$ perfectly with probability $r$ and erasing it otherwise gives at least as much squared information. Replace one edge at a time. In the resulting graph the squared posterior mean is exactly the indicator of connection. Finally use $\mathbb E|\mathbb E[X\mid\text{logs}]|\le\sqrt{\mathbb E[(\mathbb E[X\mid\text{logs}])^2]}$.

### A sharp change on the square grid

On the infinite nearest-neighbor square grid, independent bonds have critical probability $1/2$, with no infinite cluster at equality [U164](../evidence/sources/U.md#u164). Below or at that value, connection to a distant site requires the origin's finite cluster to reach that distance. Its probability tends to zero. Above it there is a unique infinite cluster almost surely [U165](../evidence/sources/U.md#u165). Two fixed sites both belong to it with probability at least $\theta(p)^2>0$, by positive association of independent bonds. Here $\theta(p)$ is the probability that a given site belongs. One can also obtain the limiting lower bound by approximating membership by connection to large, disjoint finite-box boundaries.

The [exact count](../experiments/overlap_order.json) gives the following transitions. Each row compares two consecutive lengths. The negative result includes any use of ambiguous words. The positive result needs only forced signs.

| Largest shift $D$ | Last length ruled out | $r$ there | First length proved sufficient | $q$ there |
|---|---:|---:|---:|---:|
| 1 | 5 | $11/24$ | 6 | $19/32$ |
| 2 | 6 | $3553/8400$ | 7 | $41/80$ |
| 3 | 7 | $2431883/5381376$ | 8 | $131/256$ |

All shorter admissible lengths satisfy the upper test. For each row the next length after the first success also passes. Cropping both ends by the same amount preserves the relative shift and commutes with reversal. This extends success to every longer length of either parity. At $D=4,W=8$ the bounds straddle one half, with $q\simeq0.4083$ and $r\simeq0.5244$. The case is open. Extrapolating the table would be premature.

Even on a **single square**, optimal diagonal accuracy rises from 71.53% to 83.18% between five and six at $D=1$. Those finite values are useful checks. The infinite-distance conclusion follows from the bounds and the lattice theorem.

### Equal local storage, different reach

On a chain of length $d$, the edge signs are independent before reading. The posterior mean of the endpoint product is the product of the individual means. Hence $2P^*-1=\eta^d$. Every finite $W$ permits both signs for some observations, so $\eta<1$.

On a cycle with two paths of lengths $d$ and $N-d$,

$$
2P^*-1\le \eta^d+\eta^{N-d}-\eta^N.
$$

To see this, split each channel into its common probability mass $\min(P_+,P_-)$ of total weight $1-\eta$ and the two disjoint remainders. A channel that reveals the true sign with probability $\eta$ can simulate the raw output by sampling the corresponding remainder or the common part. Use the union of the two path events.

Give a site **24 raw bits**. Four six-bit ports permit long-range recovery on the grid at $D=1$. Two twelve-bit ports on a cycle give $\eta=1953/2048$. Even using every word, opposite sites on a 200-site cycle succeed at most **50.862%** of the time. This compares record sizes only. More links, routing, computation and communication have their own physical costs. It also leaves open which geometries a universe would produce.


## 4. Did we put a common time in by hand? · E2

### A direction can fit while a clock fails

Orient a square by following its edges around once. Suppose all four comparisons fix a relative sign. Their product is positive under the model. Choose either common reading direction. If one start index $h_i$ per observer explains the shifts after correcting for known travel times, the oriented shifts must be $g_{ij}=h_j-h_i$. Their sum around **every** closed route must be zero. This is sufficient too. Integrate shifts along a spanning tree and use the closed routes to check every remaining edge.

At $W=6,D=1$ every forced sign also fixes its shift. For a given edge the unconditional masses of a forced match at shifts $-1,0,+1$ are $7/32,5/32,7/32$. They sum to $19/32$. The orientation used for the count can be reversed without changing the test.

All four matches are unique with probability $(19/32)^4\simeq12.43\%$. Among these, zero sum requires equal numbers of positive and negative shifts. Its conditional probability is

$$
\frac{\sum_{j=0}^2 {4\choose 2j}{2j\choose j}7^{2j}5^{4-2j}}{19^4}
=\frac{29731}{130321}.
$$

So **77.19% of the selected squares** conflict, or **9.59% of all squares** by this sufficient witness alone. For $m$ edge-disjoint squares the probability of at least one such conflict is $1-(1-50295/524288)^m$. It approaches one even in the regime with long-range relative orientation.

This rejects one start per reader with the specified delay correction. Each port in our model can start separately. Unknown propagation delays or clock drift could absorb the mismatch. The test says nothing against global time coordinates in general. It shows exactly why matching a direction cannot by itself supply synchronization.

### What if the law requires only consistency?

The model above **plants** one orientation at each reader. Try a rival. On each edge independently draw the two words using an independent fair relative sign. Then retain a configuration precisely when **some** choice of reader conventions explains all pairs. Ambiguous edges permit either sign. A consistent assignment exists if and only if the forced sign product on every closed route is positive, the balance criterion of [Harary, U166](../evidence/sources/U.md#u166). Propagating a root sign on a spanning tree proves sufficiency.

Let $A$ contain the forced edges among $M$ links on $N$ vertices, and $k(A)$ count components including isolated sites. The $2^N$ assignments yield $2^{N-k(A)}$ distinct sign patterns on $A$. The independent rival thus passes with conditional probability $2^{-\beta(A)}$, where $\beta(A)=|A|-N+k(A)$ counts independent cycles. On a forest there is no check at all.

After selection the edge set has law

$$
\Pr(A\mid\text{passes})\ \propto\
q^{|A|}(1-q)^{M-|A|}\,2^{-\beta(A)}.
$$

This is a finite [random-cluster weight, U167](../evidence/sources/U.md#u167) with cluster parameter $1/2$ and bond parameter $q/(2-q)$. The filter pays a statistical price for every independently checkable circuit. Given all other forced edges, an additional edge is forced with probability $q$ if it joins two components and $q/(2-q)$ if it closes a circuit.

**A discriminating test · E5.** Use an isolated square and condition on the first three comparisons being forced. For $W=6,D=1$ the chance that the fourth is forced is **$19/32$** under planted conventions and **$19/45$** under compatibility alone. Both laws prohibit contradictory forced signs. Counting only contradictions would miss the difference. On the forced reports the planted law is recovered by weighting consistent patterns by $2^{\beta(A)}$. Weighting only by the $2^{k(A)}$ compatible assignments would leave a factor $2^{N-|A|}$ after summing over signs, favoring fewer forced edges. The full ambiguous words may supply additional tests.

These probability bounds still hold when we average over edges we have yet to inspect. Reveal one edge at a time using a fresh uniform random number for all three graphs. The filtered graph then contains the independent graph at rate $q/(2-q)$ and lies inside the independent graph at rate $q$. For $W=7,D=1$ the lower rate is $133/251>1/2$. Even without preassigned signs, a forced relation can then reach arbitrarily far with positive probability on large grids. For six pulses these bounds leave the filtered case open. Here a relation means agreement across **all** compatible assignments. There need be no hidden true reader sign in the filtered law.

The filter is a proposed global selection, with a cost. For $m$ edge-disjoint squares its acceptance probability is at most $(1-q^4/2)^m$. The same loops that extend reach also expose incompatible local histories. A physical theory must explain how it generates the surviving patterns.

## 5. Can the records supply their own neighbors? · E2

Now hide the pairing of $2M$ ports. Keep the grouping into observers. Compare each pair in both directions, allowing all shifts. A genuine pair always matches. For unrelated ports, the two words are independent, so the probability of any match is at most $2h$, where

$$
h=\sum_{g=-D}^{D}2^{-(W-|g|)}.
$$

For a true pair, an accidental reversed fit through $\ell=W-|g|$ positions requires equalities under a reflection of the underlying sequence indices. At most one position is fixed. Each nontrivial pair appears at most twice and distinct reflection pairs are disjoint. There are at least $\lfloor\ell/2\rfloor$ independent equalities. This argument conditions on the actual shift before trying a wrong direction.

Consequently a sufficient upper bound on failure to recover the pairing **and** every relative edge direction is

$$
2h\left[\binom{2M}{2}-M\right]
+ M\sum_{g=-D}^{D}2^{-\lfloor(W-|g|)/2\rfloor}.
$$

With a million links, $D=1,W=80$, this is less than $4.55\times10^{-6}$. No clock phase or preferred source enters the search. It needs access to the pool of logs, potentially many comparisons, and the stated prior on matching. It infers shared streams. A common preparation can imitate them. Physical distance, the means of collecting the data and the division into observers remain inputs or open questions. **The six-bit grid result assumes the pairing is known.**

### Remove the overlap guarantee

On each edge use an independent cyclic tape of $P\ge2W$ fair bits and independently uniform start positions. The chance of any shared pulse is $(2W-1)/P$. Even an oracle that flags overlaps and reveals the true relative sign on every overlapping edge can simulate the raw observations. On disjoint windows the two words are independent and convey no sign information. The overlap flags are independent across links under this sampling rule.

For $P\ge4W-2$ the oracle itself fails at long range on the square grid. Six-pulse logs already fail for periods of 22 or more. Removing the common phase did not remove the need for observers to sample related events. Correlated start times across several links would require a new calculation.

## 6. From overlap to a physical memory · E2 and E4

**Is there a new event to record?** Use a finite reversible realization of one link. Nine fair bits circulate by one site per step. Two stations sit three steps apart along the motion. At step $t=0,\ldots,6$ the first station adds its passing bit modulo two to cell $t$ of a seven-cell blank record. At step $t+3+g$ the second station does the same at its port, for $g=-1,0,1$. Taps act before the shift. Each shift is a permutation and each controlled addition is its own inverse. The scheduled choice of cells and gates is supplied.

Take the first four observations at each end in acquisition order. The bit at the first station at step 5 is still independent of both of these initial logs, even given $g$ and the direction of motion. It later reaches cell $5-g$ at the second station. Flip that bit **after** the first tap at step 5. The first record stays fixed and exactly that one downstream cell changes. A pair of preloaded logs independent of the intervention gives the same passive data and fails this test. An ordinary traveling signal explains the response perfectly. A table allowed to anticipate the intervention remains a rival, as in [note 2](02-shared-record.md).

The [program](../experiments/overlap_order.py) enumerates both travel directions with the second tap placed downstream, all three shifts and all 512 tape states. It checks exact balance of the fresh bit in all 160 classes of initial evidence, the paired change in all 3,072 cases and reversal of 6,144 runs. Changing the travel direction while relocating a tap is a geometry check. The inverse run separately undoes the gates and motion. A finite tape eventually repeats. This construction supplies a mechanism for a fresh record over the tested interval. It does not explain the supply of blank cells, the schedule or indefinitely increasing information.

**Can an ordinary unprepared state supply the records?** Fix the graph, a time of reading and disjoint physical cells for every port. Under a uniform reference on all bits, the event that some assignment of reader signs makes every pair match has probability at most

$$
\min\left(1,2^{N-1}h^M\right).
$$

For each assignment take a union over shifts at each pair and multiply across disjoint pairs. A simultaneous sign flip is redundant. Any reversible permutation of the uniform full state preserves the bound at each fixed time. Selecting among $T$ times costs a further union factor at most $T$, without assuming independent times.

For $W=6,D=1$ one has $h=5/64$. On a large square with $M/N\to2$, a preparation that guarantees this event needs at least $2\log_2(64/5)-1\simeq6.36$ bits per site of relative entropy from that reference in the limit. This follows by restricting the reference to the event. It is a probability cost under a specified measure, with no implied conversion into energy. It applies to simultaneous distinct memories. Two readings of a single carrier at different times do not by themselves meet that condition.

**Which side is the past?** In the planted law the entire observed likelihood depends only on products $s_i s_j$. Flipping every sign leaves it unchanged. More generally, pair each eligible history with its reversal at equal weight. For any target that flips under reversal and any data that stay fixed, the best success is exactly one half. This applies after any reversal-invariant selection. An absolute sign can even be a convention with no physical content. A directed experimental protocol, a velocity readout or a prepared record may change the symmetry. See [Feng and Crooks, U168](../evidence/sources/U.md#u168) and [Wolpert and Kipper, U137](../evidence/sources/U.md#u137).

The physically important question is whether independent interventions, durable memories and entropy gradients point to the **same side relative to one another**. Those comparisons can survive global reversal. The sign calculation alone gives no such alignment.


## 7. How long before everyone can know one fact?

**Conditional bound · E2.** The orientation result permits pooling all observations. Now require **each reader** to recover the same fair binary event $Y\in\{-1,+1\}$ from the evidence that actually reaches it. The event can depend on the whole history. Even a cleverly chosen common question has to pass this test.

Use the planted law with independent local resources. Permit arbitrary computation and messages along each edge for $R$ rounds, one hop per round. There is no other shared random state. Before communication each site has only its own logs and private variables. Locations, a public deterministic protocol and known wiring are free. Selecting on the success of the run is disallowed.

Pick $K$ sites whose mutual graph distances exceed $2R+1$. Their final information sets $F_i$ depend on **disjoint independent inputs**. Each is confined to the sites at distance at most $R$ and the streams on incident edges. The extra one in the separation criterion accounts for an edge shared by two boundary vertices.

For optimal local success $p_i$ set $f_i=\mathbb E[Y\mid F_i]$. These functions have mean zero and are mutually orthogonal. Also $\mathbb E[Y f_i]=\mathbb E[f_i^2]$. Expanding $\mathbb E[(Y-\sum_i f_i)^2]\ge0$ and using $2p_i-1=\mathbb E|f_i|$ gives

$$
\sum_{i=1}^{K}(2p_i-1)^2\le\sum_{i=1}^{K}\mathbb E[f_i^2]\le1,
\qquad \min_i p_i\le\frac{1+1/\sqrt K}{2}.
$$

This extends the [orthogonality test in note 9](09-shared-past.md) to separated regions after communication. It needs no bound on message size. Preexisting correlations across regions, additional communication paths or conditioning on a global filter can violate the independence premise.

**An exact time in one example.** On a $101\times101$ open square, ten rounds allow 25 sites spaced 22 edges apart along each axis in a five-by-five arrangement. At least one reader succeeds at most **60%** of the time. Even at round 99 the opposite corners are 200 edges apart, so one of them scores at most $(1+1/\sqrt 2)/2\simeq85.36\%$. No fair event can be known with 90% reliability by every reader before round 100.

That lower bound is attainable for a chosen source. Give the central site one fresh fair bit and let every informed site relay it. After 99 rounds only the four corners are missing. After **100 rounds** all 10,201 sites know it exactly. This upper construction supplies the central source, propagation rule and storage. It solves delivery in this example. Explaining why the universe supplies those resources is a different task.

## 8. What changes for the whole proposal?

| Charter direction | What this calculation licenses | What it still needs |
|---|---|---|
| Structure and dimensions | Which comparison routes exist can decide whether order is recoverable at large distance. | A law that generates those routes, their physical lengths and the observed dimensions. |
| Time | Relative reading order can persist while the inferred time offsets fail a closed-route test. | A common account of clock rates, physical delays and the direction of reliable memory. |
| Quantum observation | The calculation starts with definite classical entries. Reversible copying is demonstrated for bits. | An account of quantum alternatives, actual outcomes and who can access them. |
| Consciousness | A device without any proposed subjective states can perform the comparison. | An independent prediction about experience beyond successful comparison. |
| Self and memory | A register can acquire an independent event within a finite interval. | A reason for a stable boundary, a lasting observer and a continuing supply of writable memory. |
| Higher dimensions and limited access | Access to an entire network can reveal relations absent from any local log. | Evidence that the hidden structure has physical dimensions. A missing sign gives no such evidence. |
| Causation and agency | Changing a traveling pulse tests the dependence of a later entry on the carrier. | A physical account of the intervention and how internal agents can choose among alternatives. |
| Ontology and this particular reality | Counting compatible assignments and counting each admissible pattern once give different predictions. | A justified measure on histories and an observation that favors it over ordinary preparation. |

**Mathematical unity** has gained a specific link between spatial connectivity, record length and recoverable order. **Physical unity** remains open. A reversible signal and prepared cells reproduce the effect. **Ontological unity** has gained no independent evidence. No claim here equates a shared order with a shared event, an objective past or an experience of time.

### Next attempt to break the proposal · E5 and E6

Replace independent port starts by clocks and delays generated by the **same reversible interactions** that create the comparisons. Hold out some routes. Use fresh interventions on the others to predict arrival times, which records become writable, and which side of a local entropy gradient retains them. Test those predictions on the held-out routes before fitting any extra delay. Count the probability of finding the clocks and prepared memory in the whole system, including observers for whom the test fails.

A successful result must explain why distant observers can check **the same new event**. The present network passes relative orientation through many independent streams. It need never carry a single event all the way across. If a prepared boundary with ordinary propagation makes every tested prediction at the same cost, the proposed deeper law has supplied no independent physical explanation.

### Scope and reproduction

The [calculation](../experiments/overlap_order.py) enumerates source words and shifts for 24 small channels plus the twelve-pulse comparison. It also combines both paths of a four-site square by their full likelihoods, checks all 81 sign-or-erasure patterns on a square, tests finite transport and follows a broadcast on the 101-by-101 square. For path posterior means $x,y$ under separate fair priors, the joint likelihood relative to independent paths is $1+xy$ and the combined mean is $(x+y)/(1+xy)$ on the support. This gives the reported finite accuracies. Counts and threshold comparisons use exact integers and fractions. The saved four-site squared means and the cycle ceiling are rounded to twelve decimal places.

The [verifier](../tools/verify.py) fixes the first word and enumerates possible completions of the other end separately. It checks the thresholds and counts zero-sum routes by multiplicity. A separate distance count checks the broadcast. [Reproduction instructions](../REPRODUCING.md) distinguish those checks from independent replication. The synchronization, balance and percolation theorems cited above are prior work. Our application to these particular windows, competing measures and clock tests remains subject to review. All numerical examples are synthetic. No new observational evidence, test on people or demonstration of a cosmic arrow is claimed.
