# Can a reversible world give its records a direction?

**Research note 40 · 30 December 2026 · v0.2.0-alpha.40**

[Figure](../figures/oriented-memory.svg) · [Calculation](../experiments/oriented_memory.py) · [Results](../experiments/oriented_memory.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

Two pieces of matter display the same pair of symbols. Every constituent that stored those symbols has been replaced. Each of the four groups of constituents has suffered damage and recovered. Could the order still refer to two events in a real encounter between these particular pieces? Could similar pieces far away agree on which side of time their records describe?

**Both effects are possible in a stationary model. They come apart.** A sign far away can predict which side of a local encounter the records favour while giving exactly zero information about the two new symbols. Interchanging how half the contacts use that sign destroys the directional advantage even in a strongly ordered phase.

In one example a comparison of current readings selects **3.58%** of horizontal edges at an ordinary time. Of these, at least **97.09%** pass the full test for a genuine local history on the favoured side. A carrier working alone has at most **9.63%** probability of finding even a qualifying partner in the direction it faces. We derive all three denominators below.

![A shared contact releases two separate carriers. A comparison of both readings, a test for genuine history and a single carrier looking for a partner have different denominators.](../figures/oriented-memory.svg)

## 1. What could set the direction of a universe? · E6

**Suppose the universe is a distribution over reversible histories of local exchanges. A phase in which motion spontaneously aligns might also align the direction in which material systems acquire memories.** The primitive objects would be possible local changes, relations of compatibility and the weights of histories. There need be no distinguished first event. The reach of changes could define geometry. Recurrence could supply clocks. Matter could consist of patterns that maintain their organization through replacement. Alternative histories that such patterns distinguish would carry information.

If the same interaction also writes a result in many separate places, it could help explain how measurements become public. A pattern that uses those records to control its next encounters could support agency and continuity of a self. This leaves the quantum probability law, definite experience and the existence of a subject unexplained. A dynamics of records alone supplies none of them.

**A way to defeat the proposal.** If the effect of reversing an ordered phase can be undone by a symmetry that preserves the readers and their question, even an infinite amount of order cannot tell a past from a future by that test. And if the only information available at long distances is the sign of the phase, distant records can point the same way without referring to a single common event.

[Note 31](31-internal-clocks.md) gave a direction of motion with almost no additional common information. [Note 39](39-after-separation.md) found that recent arrivals could be read by timing an inspection from a split. At a typical detached time the advantage vanished in its dilute limit. Here we keep a positive density of potential readers, sample at ordinary times, require actual repairs and score a pair of ordered events. The strongest rival is allowed the **same complete distribution of present states**.

## 2. A symmetry test before building a recorder · E2

Let $\Theta$ reverse a history, including reversal of all variables odd under time reversal. Suppose it exchanges two stationary laws $\mathbb P_+$ and $\mathbb P_-$. For every permitted decoder $d$ let $L_-(d)$ and $L_+(d)$ be scores in $[0,1]$ for identifying specified events on the two sides of a present observation. These scores can include failure to find the right source. Define the two audits by reflection, with the nearest event listed first on each side.

Suppose a relabelling $G$ takes the reversed sector back to the original one. Require that $G\Theta$ preserve the sampling rule, and exchange the two scores up to a bijection $d\mapsto d'$ of the permitted readouts. Then

$$
 \sup_d\,\mathbb E_+ L_-(d)=\sup_d\,\mathbb E_+ L_+(d).
 \tag{1}
$$

Indeed $G\Theta$ preserves the path law in that sector. Change variables in the expectation and take the supremum. If the two path laws differ in total variation by at most $\epsilon$, the two optima differ by at most $\epsilon$, because the scores are bounded. Use the laws **after** any conditioning for a conditional claim. The same proof applies to a fixed report when $d'=d$.

Breaking reversal symmetry of a phase rules out one symmetry. Equation (1) asks about all ways of restoring it that preserve the actual comparison. We will give a counterexample with a strongly ordered phase, then remove its extra symmetry by changing a single probability.

## 3. A finite-density material model · E2 and E3

Use a square lattice with horizontal rows of sites. The centres of horizontal edges also form a square lattice. They carry signs $\sigma_i=\pm1$ that change sign on physical reversal. The signs can be regarded as local senses of circulation. Give them the zero-field Ising weight proportional to

$$
 \exp\!\left(K\sum_{\langle i,j\rangle}\sigma_i\sigma_j\right).
$$

Each sign is resampled from its conditional equilibrium law at independent unit rate. This process runs whether or not its edge contains a contact. No message from the material changes the signs. This one-way dependence is a substantial input to the test.

Take finite boxes first. For the ordered phases take increasing boxes with plus or minus spin boundary conditions and use the corresponding infinite-volume stationary dynamics. The symmetric ensemble gives the two limiting phases equal weight. A finite box with a symmetric law has zero mean sign. Using the [square-lattice magnetization formula](https://arxiv.org/abs/1203.1456), set

$$
 m=\mathbb E_+\sigma_i=
 \begin{cases}
 (1-\sinh^{-4}(2K))^{1/8},&\sinh(2K)>1,\\
 0,&\sinh(2K)\le1 .
 \end{cases}
 \tag{2}
$$

Taking an ordered phase is a spatial and statistical assumption. We have no account here of its preparation from disordered material at a finite time.

### Material and transitions

A site can be vacant, part of a horizontal two-site contact, or occupied by a free carrier. No site belongs to two contacts. Each free carrier has a facing direction along its row and two groups of $n=2l+1$ binary pieces each, $l\ge1$. Its word consists of the majority signs of these two groups in a fixed physical order. Facing direction and binary pieces are even under time reversal.

If a group has $k$ pieces disagreeing with its majority, give that configuration weight $z^k$ with $0<z\le1$. Write

$$
 B=\sum_{k=0}^l {n\choose k}z^k.
$$

Given a majority the probability of an individual configuration is $z^k/B$. Each piece is replaced at rate $\nu$ and its new sign drawn from the conditional distribution given its neighbours in that group. Even a replacement that restores the same sign counts as a new piece. This is a heat-bath model of exchange. It assumes a reservoir and fixed positions within each group.

The weights of a vacancy, a free carrier and a contact, summed over their internal states, are $1,g$ and $w$ respectively. A new free carrier has a fair facing direction and a uniform word. Given the word the two groups are independent. A contact has three binary coordinates $q=(c,x,y)$, uniform over eight values, and a hand $h=\pm1$ drawn with $\Pr(h=+1)=(1+\chi)/2$, where $-1\le\chi\le1$. The hand is even under reversal. It fixes which way the current moves the three coordinates during that contact.

1. **Formation and loss.** A vacancy acquires a free carrier at rate $g\delta$. Each free carrier disappears at rate $\delta>0$. Fresh configurations are drawn with the weights above.
2. **Meeting.** Two unbound neighbours facing each other with the same word $(x,y)$ join at rate $a$. They form $q=(c,x,y)$ with a fair $c$ and a new hand.
3. **Change during contact.** At rate $r$ draw a fresh fair bit $u$. For $s=h\sigma_i$ the update is

$$
 \begin{aligned}
 s=+1:\quad (c,x,y)&\longmapsto (u,c,x),\\
 s=-1:\quad (c,x,y)&\longmapsto (x,y,u).
 \end{aligned}
 \tag{3}
$$

4. **Release.** At rate $b$ replace the contact by two free carriers facing one another, both with word $(x,y)$. Draw their microscopic configurations independently conditional on that word. The contact disappears. Until the next meeting, either carrier can change or disappear without affecting the other.

All rates are positive and have units of inverse time. All energies in the weights have been divided by thermal energy. Here $z$ is a defect weight and $w$ a contact weight. A tick of (3) is counted even if it leaves the visible triple unchanged. There is no globally synchronized schedule.

### Why this law is reversible

Take the product of the spin measure with the row weights subject to exclusion. For specified facing carriers with matching word let $p$ be the conditional probability of their four groups. The forward flux into a specified $c,h$ is proportional to $(g/8)^2 p\,a\Pr(h)/2$. The reverse flux is $(w/8)\Pr(h)\,b p$. They coincide for

$$
 w=\frac{g^2a}{16b}.
 \tag{4}
$$

Formation, loss and heat-bath replacements balance directly. For (3) retain the outgoing bit, $y$ for positive motion and $c$ for negative motion. The opposite shift with that bit inverts the step. The three slots and the exchanged bit have uniform weight. Reversing all $\sigma$ exchanges these two moves without changing the hand. Thus the marked rates obey generalized detailed balance, with equal escape rates under reversal. The symmetric measure is invariant under reversing entire paths. In a pure phase the reversed process belongs to the opposite phase.

For each fixed spin trajectory the material updates preserve the same row law. In particular (3) preserves uniform triples separately for either sign. Starting from the product measure, different rows are independent conditional on the spin trajectory. At one time the material configuration is independent of the whole spin trajectory. Several observations in time can reveal its effects.

**Scope.** A contact is created and destroyed dynamically. The model supplies the possible sites, facing directions, local majority groups, two-word positions and a special way to read the contact. No particular pair, signal value or starting date is selected. Independent draws, a thermal environment and stochastic time are assumed. A reversible law for paths with exchanges does not derive closed deterministic microscopic dynamics, energy conservation for a full universe or the origin of fresh degrees of freedom.

## 4. How many possible records are there? · E2

Choose a horizontal edge independently of the state at a stationary time. Let $G$ denote the observation of two free carriers facing each other **and displaying the same word**. It requires access to both readings. Each individual reports its own word locally.

For a row of length $L$ with open ends, $Z_0=1$, $Z_1=1+g$ and $Z_L=(1+g)Z_{L-1}+wZ_{L-2}$ by inspecting the first site. Write

$$
 \Delta=\sqrt{(1+g)^2+4w},\qquad
 \Lambda=(1+g+\Delta)/2 .
$$

The other root is $\Lambda-\Delta$. On a ring the partition sum is $Z_L+wZ_{L-2}$, since a contact may span the closing edge. Fixing one or two adjacent free sites leaves an open path. Dividing their weights by the ring sum and taking $L\to\infty$ gives

$$
 \Pr(\text{free site})=\frac{g}{\Delta},\qquad
 \Pr(G)=\frac{g^2}{16\Lambda\Delta},\qquad
 \Pr(G\text{ ahead}\mid\text{own free state})=\frac{g}{8\Lambda}.
 \tag{5}
$$

The two facing choices cost a factor of four and independent matching words cost another four. A given free carrier knows its own direction and word. Its chosen neighbour is free with probability $g/\Lambda$, faces it with probability $1/2$ given that, and matches with probability $1/4$ given both. Exactly the same answer holds for each internal configuration of that carrier. No filter based on its own current pieces alone improves the last probability in (5). For $k$ independent fair word positions in this construction the bound is $g/(2^{k+1}\Lambda)$ with the corresponding contact weight. A longer apparent history can make independent identification of a partner exponentially harder.

For $g=4,a=b=1$ the free-site fraction is 74.28%. The fraction of all edges passing $G$ is 3.5762%. An individual free carrier has a 9.6291% chance of a qualifying neighbour ahead. All of the following conditional scores retain false matches in the denominator unless the additional filter is specified.

## 5. Did the two carriers actually keep a common record? · E2

Start at $G$ and trace both carriers backward. Demand a joint split before either carrier's separate birth, no loss of any majority in the interval, replacement of **every one of the $4n$ pieces**, and a complete episode of damage and repair in every group. Such an episode means that the group was unanimous, developed at least one defect, and returned to unanimity. We require the original majority throughout, so a double error that restores the right answer receives no credit. Denote the probability of this entire audit given $G$ by $H$.

The time-reversed detached kinetics have the original rates by (4). Both carriers face inward, so their engagement with other neighbours is impossible until this test has succeeded or failed. As long as the majorities hold, the competing clocks are a joint split in the past at rate $a$ and two individual births at rate $\delta$ each. Equivalently, propose a duration $T$ exponential with rate $\lambda=a+2\delta$, with a joint winner of probability $a/\lambda$ independent of $T$. Run the four independent groups to $T$ and fail on the first majority change. The forward test for the next contact has exactly the same duration and repair law.

### A check that includes damage

In one group, until loss, $k=0,\ldots,l$ records the number of defects. Initially $\pi_k={n\choose k}z^k/B$. The upward and downward rates are

$$
 u_k=(n-k)\nu\begin{cases}z/(1+z),&k<l,\\1/2,&k=l,\end{cases}
 \qquad d_k=k\nu/(1+z).
 \tag{6}
$$

At $k=l$ the other pieces tie when a majority piece is removed. Its replacement changes the majority with probability one half. That transition kills the path. Let $F_k$ be the probability of reaching unanimity before loss or the proposed deadline, and $V_k$ the probability of reaching the deadline before loss. The competing exponential clocks give

$$
 \begin{aligned}
 (\lambda+u_k+d_k)F_k&=u_kF_{k+1}+d_kF_{k-1} &&(k>0),\\
 (\lambda+u_k+d_k)V_k&=\lambda+u_kV_{k+1}+d_kV_{k-1} &&(k\ge0).
 \end{aligned}
$$

Here $F_0=1$, $F_{l+1}=V_{l+1}=0$ and terms with coefficient zero are omitted. By restarting at the first unanimous state, the first subsequent damage and the return to unanimity, the one-group success probability is

$$
 D=\left(\sum_k\pi_k F_k\right)
 \frac{u_0}{u_0+\lambda}\,F_1 V_0 .
$$

The probability of at least one replacement at every position by the proposed deadline is

$$
 U=\int_0^\infty \lambda e^{-\lambda t}(1-e^{-\nu t})^{4n}\,dt
   =\prod_{j=1}^{4n}\frac{j\nu}{\lambda+j\nu}.
$$

The last identity follows by successively waiting for a replacement at any as yet untouched position. The deadline is common to the four groups. Replacement and damage are also dependent. A union bound and the inclusion of a successful path in every individual test give

$$
 \frac{a}{\lambda}\max(0,U-4(1-D))\ \le H\le\
 \frac{a}{\lambda}\min(U,D).
 \tag{7}
$$

All these bounds are rational for rational rates and $z$. The test is symmetric under reflection of the interval. A carrier may have arrived already containing a defect. The required complete excursion can occur later.

### Which part of the repair is essential?

With three pieces the single-defect state has a rate at least as high for loss as for repair. Hence $F_1\le1/2$ for any parameters. Fast turnover alone cannot give the strict history high probability. For $l\ge2$ consider $z\downarrow0$ and $\nu=\nu_0 z^{-\alpha}$ with $1<\alpha<l$. The equilibrium rate of crossing the majority boundary is

$$
 j_*=\pi_l u_l=O(\nu z^l).
$$

The expected number of crossings by the deadline is $j_*/\lambda$ even when the initial majority is fixed, by the symmetry of the two majority signs. This goes to zero. The initial chance of any defect is $O(z)$. From unanimity the first defect rate grows as $n\nu z$, and after one defect the chance of direct restoration before the next damage or the deadline tends to one. Thus $D,U\to1$ and $H\to a/\lambda$. This limit uses increasing internal rates and increasing energetic protection. It still pays for two separate births competing with a shared origin.

### Can a complete reading date the split?

Keep $G$, a common split and uninterrupted majorities. Drop the requirements of full turnover and a complete repair for this **separate age test**. Ask if the time since the split exceeds $(\log 2)/\lambda$. In the proposal above the answer is fair and independent of the whole current snapshot, even after specifying that the joint clock wins. Rejecting paths with any majority crossing removes at most $4j_*/\lambda$ of these trials in expectation. Any fixed guess was right on half of the original trials. Removing trials can only reduce the mass of correct guesses. The conditional optimum is therefore bounded by

$$
 P_{\rm age}\le \min\!\left(1,\frac{1}{2(1-4j_*/\lambda)}\right)
 \quad\text{when }4j_*<\lambda .
 \tag{8}
$$

Otherwise use the trivial bound of one. This test concerns the age of the record at an ordinary time. Counting the order of events will be much easier.

## 6. Which side of the contact do the records describe? · E2

A contact duration ends at rate $b$ and the slot updates occur at rate $r$. Let $q_j$ be the triple after update $j$ and $c_j$ its first coordinate. $q_0$ is the state on joining. With $N$ updates before release require $N\ge3$. This costs a factor $k_3=(r/(r+b))^3$ in **each** audit. The two questions at a matched free pair are

* Did both readings $(x,y)$ give the two **interior** values $(c_{N-1},c_{N-2})$ of their last shared contact?
* Will they give the two interior values $(c_1,c_2)$ of their next shared contact?

In both cases start at the end nearest the present and skip the state right at that end. The first coordinate is even under reversal. Thus reflection interchanges these questions about an actual state variable. We do not compare an outgoing random draw on one side with an unrelated input label on the other.

Award one point only if the appropriate source, replacement, repair, duration and content tests all pass, and zero otherwise. Write the scores as $I_-$ for the previous contact and $I_+$ for the next. Either can be one. Given $G$, each direction has audit probability $C=H k_3$ before checking content. These two probabilities need not describe the same subset of histories.

### The directional difference does not require independent ticks

Start at the split and inspect the final two updates in reverse order. Denote their original directions by $s_1,s_2$, nearest first. The terminal state is $(c,x,y)$ with a fair hidden $c$. By the uniform equilibrium of the triple the two backward draws are also fair and independent for a fixed sign path. Inverting (3) yields the following probabilities for a correct ordered reading.

| $s_1,s_2$ | Reconstructed pair for the past | Probability $F(s_1,s_2)$ |
|---|---|---:|
| $+,+$ | $(x,y)$ | 1 |
| $+,-$ | $(x,\text{fair bit})$ | 1/2 |
| $-,+$ | $(\text{fair bit},c)$ | 1/4 |
| $-,-$ | Two independent fair bits | 1/4 |

For the forward inspection use $F(-s_1,-s_2)$ with the first two actual directions at the next meeting. In particular

$$
 F(s_1,s_2)-F(-s_1,-s_2)=s_1/2+s_2/4 .
$$

The detached audit, tick counts and delays do not use the spin process. The controller spins alone are stationary and reversible even without flipping them, because their heat-bath law is reversible within a phase. The hand is drawn independently at each meeting. Thus the distribution of the two signs at the specified offsets is the same in the two audits. In the plus phase both means are $\chi m$. Consequently

$$
 \boxed{\displaystyle
 \frac{\mathbb E_+[I_--I_+\mid G]}{C}=\frac34\chi m .}
 \tag{9}
$$

The left side is a difference of two conditional content accuracies with matched audit rates. It is not a probability of determining the absolute past. In the minus phase the sign reverses. The unweighted difference vanishes in the symmetric mixture.

For $\chi m\ge0$ put $p=(1+\chi m)/2$. The probability of two positive signs lies between $2p-1$ and $p$. The table gives the past accuracy conditional on its audit as $(1+p)/4+\Pr(+,+)/2$. Therefore the past score per $G$ is at least $C(3+5\chi m)/8$ and the future score at most $C(5-3\chi m)/8$. No independence of nearby signs or of distant readers is used.

### Is the right answer genuine?

The table deliberately includes lucky guesses. A stricter sufficient condition is that the last **three** updates are all positive. Then $c_{N-2}$ and $c_{N-1}$ are two fresh inputs to (3) and the final two positions contain exactly these two values in the prescribed order. Conditional on the entry state, the orientation sequence and the contact duration, these inputs are independent fair bits. This holds also for the shortest admitted contact with three updates.

Change either of these inputs and the matching position in **both** released copies changes. Couple the subsequent thermal replacements by using exactly the same defect patterns relative to the changed majority, a symmetry of their transition law. Both sets of carriers remain matched, with the same hazard clocks and eligibility. The other input can be held fixed. For the half of the trials with different values, swapping the inputs exchanges the reported order at fixed symbol counts. Equal values show no visible permutation. This is an intervention on model histories. It is unavailable to a carrier handed just the final word.

A union bound gives the following lower bound on the probability per $G$ of genuine, continuously retained records with complete replacement and repair in the plus phase.

$$
 P_{\rm genuine}\ \ge\ C\max(0,1-3(1-p)).
 \tag{10}
$$

In the opposite phase apply the reflected test. Requiring distinct values as well divides this lower bound by two. Any positive score in (10) refers to two carriers of **one** ordered pair of local events. We have yet to ask whether the events themselves travel between distant regions.

## 7. What can travel arbitrarily far? · E2 and a model prediction

In the symmetric ensemble a reader who sees only present material, with no controller signs, cannot infer which phase it inhabits. Both give the same material distribution. Now let a distant comparison use one controller sign $\sigma_j(0)$ at the inspection time. Define

$$
 D_{ji}=\frac{\mathbb E[\sigma_j(0)(I_--I_+)\mid G_i]}{C},
 \qquad R_{ji}(t)=\mathbb E[\sigma_j(0)\sigma_i(t)] .
$$

This product is invariant under physical reversal. Both factors change sign. The statistic measures alignment of the local reading advantage with an odd physical reference. An internal user would need access to such a reference and a convention for its sign.

Conditional on the detached audit let $T$ have its **accepted** age distribution. It is generally biased by the replacement and repair tests. Conditional on at least three updates, the first three waiting times into the contact from the inspected end are independent exponentials of rate $r+b$. This follows by competing clocks, since the waiting time is independent of which clock wins. Call the first two $S_1,S_2$. They are independent of $T$ and the controller. Weight the signed table difference by the present sign at $j$. Stationarity and reversibility of the controller alone allow the same positive lags for both questions, giving

$$
 D_{ji}=\chi\,\mathbb E\left[
 \tfrac12 R_{ji}(T+S_1)+\tfrac14 R_{ji}(T+S_1+S_2)\right].
 \tag{11}
$$

In the infinite symmetric mixture the large-distance limit is

$$
 \boxed{\displaystyle\lim_{|j-i|\to\infty}D_{ji}=\tfrac34\chi m^2 .}
 \tag{12}
$$

**Why the square?** In a pure Ising phase, fixing a finite set and taking the other sign far away makes these observations independent in the limit. Here is a justification sufficient even for a time-delayed observation. For a local increasing indicator $f$, its conditional mean given all spins outside a large box is bounded above in the plus phase by the expectation with plus boundary. This monotonicity follows by using identical uniforms for single-spin heat-bath updates with ordered boundaries. The upper bound decreases to the plus expectation by its definition, and the conditional mean has that same unconditional expectation. Its mean absolute deviation thus tends to zero. A bounded local function is a linear combination of increasing indicators, by expanding products of binary indicators and their complements. For fixed $t$ approximate the bounded function $\mathbb E[\sigma_i(t)\mid\sigma(0)]$ in mean by local functions, using increasing finite boxes. The covariance with the distant bounded sign tends to zero. Spin reflection proves the same in the minus phase. In either phase the product of the means is $m^2$. Bounded convergence in (11) finishes the proof. The thermodynamic limit precedes the separation limit.

This gives a test with a second measurement. Determine $m^2$ from the static long-distance sign correlation and $\chi$ from the contact hand frequencies. Measure the two admission rates and the signed difference using histories withheld from those determinations. The model predicts (12) with no time correlation or lifetime fitted to the difference. A persistent discrepancy would defeat this particular coupling or its independence assumptions. Finite boxes, insufficient separation and different sampling of the two sides must first be excluded. No physical measurements are claimed.

### Common direction without common contents

Pick two edges in different rows at any separation. At a stationary time condition on both passing $G$. Each has exactly the same lower bound (10), since the other row's present state is independent of the entire controller path and of the first row's material history. In the symmetric mixture select the appropriate reflected audit within each phase. If the lower bound is $p_*$, both edges have genuine records facing the same way with probability at least $\max(0,2p_*-1)$. This statement concerns **two different contacts**.

Conditional on the controller path, different rows use independent material randomness. Moreover, on the genuine histories constructed in (10), the ordered bits in one row are uniform even given that path and the repair audit. The latter depends only on relative defects and facing directions. For any observation $Y$ of the other row and all controller spins, therefore,

$$
 \Pr\big((x,y)=v\mid Y,\text{successful three-shift route in this row}\big)=1/4
$$

for each word $v$. The reverse route gives the same conclusion. The distant system gains **zero bits** about the content. A weak statistic of a distant sign can align the reading of histories without any physical route for their symbols to cross rows.

### Allow the carriers to travel

Give each horizontal edge an independent exchange clock of rate $u>0$. When neither site belongs to a contact, exchange their entire free or vacant states. This is its own inverse and preserves the product weights. It removes fixed positions for individual free carriers. Ignore all errors and grant perfect tracing of each carrier until it disappears or enters a contact. Two specified free carriers currently $L$ edges apart in a row must have come within one edge before a joint split can occur on the backward trace.

While separated, at most four exchange clocks incident on the two carriers can fire at total rate $4u$. A move changes the separation by at most one. Their separate deaths in the backward dynamics have total rate $2\delta$. Other encounters can only disqualify a claim of a **most recent joint** contact. Counting even blocked moves as progress gives

$$
 \Pr(\text{common latest split}\mid\text{present free states})
 \le \left(\frac{4u}{4u+2\delta}\right)^{L-1}.
 \tag{13}
$$

This holds even after reading the whole current configuration. It uses competition with state-independent loss while free. For any present-based choice of one pair at that separation the bound still holds. It does not bound the chance that some pair exists in a growing search area. It becomes uninformative at zero loss. Replication through intermediaries would pose a different question. The exact scores (7)–(12) use stationary sites without this exchange channel.

## 8. Try to remove the mechanism · E2

**Restore a symmetry within the ordered phase.** Let each hand be fair, $\chi=0$. In a particular contact the shifts can still all run the same way. A simultaneous change of sign of all contact hands takes the physically reversed law back to the original sector when combined with a change of sign of the controller spins. More explicitly, after $\Theta$ apply $G_{\rm relabel}$ which flips every controller spin and every hand without reversing time. The product $h\sigma_i$ is unchanged by this relabelling. The transformed phase is again plus and the distribution of newly chosen hands agrees. All material readings and the question about $c$ remain intact. Equation (1) applies to the comparison with access closed under these relabellings. Equations (9) and (12) give zero. Spontaneous alignment alone is insufficient. Making the hand bias nonzero is the additional physical assumption that rescues the effect.

**Stop transmission entirely.** Keep every weight, hand, clock and matching rule. Replace (3) by $q\mapsto(u,x,y)$ irrespective of direction. This preserves the stationary triple law and reverses by exchanging the first bit with its discarded predecessor. Upon splitting, both carriers have their incoming word. The two interior first-coordinate values are independent fair bits unrelated to that word. Each conditional content accuracy is $1/4$, even though the populations, contact lengths, repair probabilities and distribution of complete snapshots agree with the writing model. The paired variation in section 6 changes neither report.

**Reverse the bias.** Replacing $\chi$ by $-\chi$ reverses (9) and (12), keeping $m$, the material state law and the total exchange rate. It interchanges hand frequencies, which could be checked if hands are accessible. A mechanism that fixes the material law alone cannot determine the sign of the effect.

**Does one coupling explain both matter and direction?** No such necessity appears here. The stationary material weights are independent of $K$, and (9) after division by the acceptance rate is independent of $z$ and $\nu$. A separate source of ordered directions coupled to an otherwise ordinary recorder accounts for the positive result. A unified theory would have to predict that coupling and the protection and turnover costs together.

## 9. Finite calculations, limits and checks · E2 and E4

Set $g=4$, $a=b=1$, $\delta=1/1000$, $\nu=2000$, $z=1/100$. The unit of time is $1/a$. The first small design with three pieces per majority fails the repair test. We vary the group size to find out whether the obstruction survives redundancy. These are illustrative parameter choices made in model development.

| Pieces per group | One group repairs and survives | Lower bound on $H$ | Upper bound on $H$ | Upper bound on age accuracy in (8) |
|---:|---:|---:|---:|---:|
| 3 | 1.59% | 0% | 1.59% | 100% |
| 5 | 37.45% | 0% | 37.38% | 100% |
| 7 | 92.07% | 67.95% | 91.89% | 100% |
| 9 | 99.04% | 95.74% | 98.84% | 51.18% |
| 11 | 99.47% | 97.46% | 99.27% | 50.05% |
| 13 | 99.55% | 97.78% | 99.35% | 50.00% |

Entries are rounded to the nearest 0.01 percentage point. A zero lower bound or a 100% upper bound can be uninformative. At 13 pieces the unrounded age ceiling is about 50.0021%. At 11 pieces changing the defect weight to $1/50$ brings the lower repair bound to 96.65%. Slowing replacement to rate 200 gives 77.84%. Increasing the loss rate to $1/10$ gives 81.01%, changing one parameter at a time.

Take **11 pieces**, so that two free carriers together replace at least 44 constituents in the full audit. At $r=1000$, $\chi=1$ and $\sinh(2K)=4$, $m\approx0.99951088$. The following comparisons are ordinary-time results in the plus phase, with the reflected conclusions in the minus phase.

* Given $G$, the prior contact passes all tests including correct contents with probability at least **97.13%**. The next contact passes the reflected tests with probability at most **24.77%**. The difference, with every failure counted, lies between 72.83 and 74.20 percentage points.
* The sufficient causal test (10) alone gives at least **97.09%** per $G$, at least **3.47%** per horizontal edge. Requiring a visibly distinct ordered pair gives at least **1.73%** per edge. These are densities of current readings. The rate of splitting per edge is $a\Pr(G)$ by balance.
* For two edges in different rows at arbitrary separation, conditional on both passing $G$, the probability of two genuine local histories in the same orientation is at least **94.19%**. The fraction of edge pairs passing both initial screens is $\Pr(G)^2$, about **0.128%**. Neither edge contains the other's event.
* In the symmetric ensemble (12) gives about **0.74927** for the distant signed contrast. At $\sinh(2K)=2$ it gives 0.73800, and at or below one it vanishes. Halving $\chi$ halves the contrast. Reducing the contact tick rate from 1,000 to 10 leaves this normalized contrast unchanged but reduces the lower bound in (10) to 73.16% at the original temperature.

### Independent arithmetic

The [program](../experiments/oriented_memory.py) uses fractions for local flux, repair, replacement and short contact tests, and checks the reported decimals at 60 and 96 digits for the algebraic inputs. It checks 2,048 interface choices at three pieces per group and $z=1/2$. It inverts each elementary shift with the exchanged bit and tests both orders of distinct inputs. The [verifier](../tools/verify.py) enumerates the shifts in the opposite direction, computes the ring ratios from a finite recurrence, solves a separate linear system that tracks progress through the damage episode and sums the inclusion-exclusion formula for replacement. The ring of 19 sites agrees with the infinite-row values to the tested precision. The [core replay](../tools/replay.py) regenerates the [results](../experiments/oriented_memory.json).

For a separate finite check of (11), take four signs on a cycle with $e^{2K}=3$ and unit heat-bath rates. Give $T$ an exponential law of rate one, $S_1,S_2$ rate three and set $\chi=1$. This checks the correlation calculation without a repair filter. For controller generator $L$ exponential observation at rate $\rho$ acts as $A_\rho=\rho(\rho I-L)^{-1}$ by integrating the transition semigroup. In all 16 states the program solves for $A_1(A_3/2+A_3^2/4)\sigma_0$ and averages against each current sign. The four scores in order are

$$
 (63879,51375,44871,51375)/139264.
$$

Independently, the conditional mean of a refreshed sign is $2/5$ times the sum of its two neighbours. The four decay rates on single-sign observables are $1/5,1,9/5,1$ by the four spatial Fourier modes. The equal-time correlations at distances $j=0,1,2,3$ are $(t^j+t^{4-j})/(1+t^4)$ with $t=\tanh K=1/2$, obtained by expanding the four bond weights and keeping even powers at each site after including the measured pair. Applying the scalar resolvents to these modes reproduces the four fractions. The finite test checks the weights in (11). Equation (12) requires the infinite-volume argument.

## 10. What survives across the eight directions?

| Direction | Result in the model | Remaining obligation |
|---|---|---|
| Structure and higher dimensions | Directional correlation can extend across rows that exchange no event data. The geometry of agreement differs from the geometry of transmission. | The square lattice, row couplings and contact graph are supplied. No unique dimension, gravity or spacetime metric follows. |
| Time | A reversal-invariant mixture permits a nonzero relative orientation in (12). Order can be accessible while age is nearly hidden. | The hand bias and the rule that a controller sign reverses are inputs. No low-entropy endpoint is used, and no universal thermodynamic arrow is derived. |
| Quantum observation | Two distinct systems can hold the same ordered classical outcome after all their storage pieces change. | The alphabet and stochastic probabilities are given. There is no derivation of amplitudes, measurement outcomes or the Born rule. |
| Consciousness | The test separates physical access to content, order and elapsed time. | None is a test of subjective presence or a feeling of passage. |
| Self and memory | An ordered word can persist across turnover and actual repair of every group. | The locations and group architecture persist. The survival of a person or even an autonomous organism has not been established. |
| Local access | Two readings together select likely histories. One carrier cannot recognize a partner with comparable confidence. | The comparison needs access to both sides. There is no autonomous protocol to find a remote source. |
| Causation and agency | Changing two internal contact events changes both reports. Removing transfer preserves all snapshots. | The intervention is chosen by the audit. A physical agent capable of selecting and remembering such interventions remains to be derived. |
| Ontology | A stationary measure and a rule for exchanging material support a relative direction of records. | The stochastic reservoir and a separate controlling field remain. Information new to a subsystem need not be new to the universe. |

**Verdict.** Equations (9)–(12) give a common mathematical relation between order and the directional accuracy of two records. A local mechanism survives the tests for a fixed pair with access to a comparison. The stronger explanation by spontaneous order alone fails the hand-symmetry test. The proposed identity of the mechanisms of matter, time and experience has no support from this example. Interpreting an ordered sequence as a conscious self remains a philosophical step (E7).

**Next decisive test.** Remove the separate direction field. Let the objects that repair also carry the orientation through actual encounters. Require two regions to identify the **same** two causes in order at an ordinary time, with access restricted to their own changing material. Count unrelated matches and losses at fixed density, allow relays and compare the conditional direction score with a system whose event channels have been cut. A theory of a common past must explain which interactions carry the contents as well as which side the readers favour.

## 11. Prior results and physical limits

[Carbone, De Gregorio and Rondoni](https://arxiv.org/abs/2104.13767) study generalized reversals in magnetic systems (U348). We use a related symmetry question about available records and their labels. [Yang](https://doi.org/10.1103/PhysRev.85.808) derived the square-lattice spontaneous magnetization (U349). [McCoy and Maillard](https://arxiv.org/abs/1203.1456) give the explicit formula in section 3.2 (U350), and [Aizenman, Duminil-Copin and Sidoravicius](https://arxiv.org/abs/1311.1937) discuss the infinite-volume states (U351). [Derzhko and Richter](https://arxiv.org/abs/cond-mat/0604023) use the one-dimensional hard-dimer transfer matrix in a different physical system (U352).

[Ouldridge and ten Wolde](https://arxiv.org/abs/1609.05554) address the thermodynamic cost of persistent copies (U303). Here the unconditional free words factor given free occupancy. A contact is admitted only at a match. Screening for such pairs is essential to the high score. [Mlodinow and Brun](https://arxiv.org/abs/1310.1095) consider robust memories where a thermodynamic arrow exists (T21). [Wolpert and Kipper](https://arxiv.org/abs/2309.10927) distinguish physical types of memory and their temporal scope (U137). We test a specific relative orientation of records in a stationary ensemble. We make no claim of priority or contradiction of those results.

The kinetic rules have finite range and finite rates at each chosen setting. Poisson clocks permit arbitrarily many moves in a finite interval with small probability. They impose no strict relativistic speed limit. In particular the distant correlation (12) supplies no faster-than-light communication. The ordered mixture and rate choices have physical costs that this model does not derive. A lack of a preferred date in the probability law resolves neither cosmological initial conditions nor why we experience a particular history.

The derivations are conditional mathematics (E2), use established ingredients (E3) and include numerical checks (E4). Equation (12) supplies a test of the proposed model under independent calibration, with no demonstrated realization. The work addresses the charter's L9 question. The foundation is conjectural (E6). No new observations, outside replication or external peer review are claimed.
