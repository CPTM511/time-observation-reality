# What does a reliable past predict in a universe with no preferred time direction?

**Research note 8 · 25 December 2026 · v0.2.0-alpha.8**

[Foundations study](https://github.com/CPTM511/time-observation-reality/issues/6) · [Charter](../paper/charter-v1.md) · [Calculations](../experiments/record_forecasts.py) · [Exact results](../experiments/record_forecasts.json) · [Assessment](../STATUS.md)

**Candidate.** The universe consists of complete reversible histories of changing relations. A contact can carry a signal, change in response to matter and preserve a record of that change. Count each state once on the closed histories. Suppose the resulting law, with no favoured moment or orientation, suffices to make space, observers with aligned arrows and a predictable common reality typical.

**Decisive test.** A working recorder somewhere in a large model is a weak requirement. Can an observer check the source of every available record and thereby establish which histories deserve weight, how far its recording direction extends, and whether other observers will agree? A missing spatial measure, an extra supply of ready memory or an equally consistent law predicting the opposite continuation defeats the corresponding sufficiency claim.

**Answer.** A local recording direction is possible. The proposed explanation of its prevalence fails. We give the model a spatial scaffold and let the links themselves record information. Three stationary, reversal-symmetric laws then agree on the entire current display, including the original signal values. Each also assigns the same probability to finding every record correct. Conditional on this finding, the chance that the next equally long batch is entirely correct can be **zero, one, or anything in between**. A restriction on the probability law can restore uniqueness. Knowing that the update acts locally does not impose that restriction.

![All three laws agree on the probability of 16 verified records. Their forecasts for 16 more differ even though the dynamics are identical.](../figures/record-forecasts.svg)

*The endpoint probabilities refer to error-free checks. No observations of our universe enter this figure. The three laws use the same gates. They differ in the weights of complete histories.*

## 1. Which universe is being sampled?

We supply a finite set of configurations, an invertible update $F$, an involution $R$ with $RFR=F^{-1}$ and a probability law $P$ invariant under both. The histories are the cycles of $F$. An integer indexes neighbours on a cycle. There is no first point. Reversing the index and applying $R$ preserves the law. This supplies succession and a discrete step. It does not explain why succession exists, provide proper time or amount to invariance under arbitrary changes of time coordinate.

Draw a point and read any number of neighbours in either direction. Integrating out a neighbour leaves the shorter window with exactly its old probability. This removes the inconsistency of the horizon-dependent weights in [note 7](07-recurrent-records.md). Uniform weight on states weights a cycle in proportion to its length. Stationarity alone allows other weights. Counting cycles equally, sampling a site and asking whether a configuration occurs anywhere are distinct procedures.

### Spatial obstruction even with changing links · E2

Take $N$ cells with three labelled reversible moves, each a permutation, and require the undirected graph to be connected. Every move triple has the same number of possible matter states. In the first proposal give each joint state equal weight $U$. Allow **any bijection on this entire space**, including rewiring controlled by matter and feedback from links to matter. The graph can change completely between two frames.

Let $A$ require every ball of radius $s$ in the instantaneous graph to have at most $c(1+s)^d$ cells for fixed $c\ge2,d\ge1$. The [count in note 6, Section 2](06-space-and-records.md) gives

$$
p=U(A)=2^{-2N\log_2 N+O(N)}.
$$

Briefly, labelled graphs of the required growth admit a separator encoding in $N!2^{O(N)}$ choices. Bounded degree adds at most exponentially many assignments of moves. A cycle with two identity moves supplies the matching lower count to leading order. Conditioning three uniform permutations on connectivity costs at most $\log_2 N$ bits.

A permutation preserves counting measure. Thus $U(F^{-j}A)=p$ for every integer $j$. In any $T$ consecutive frames the expected number of visits is $Tp$ and the probability of at least $L$ visits is at most $\min(1,Tp/L)$ for $1\le L\le T$. No mixing assumption enters. Even a search over a very long history cannot increase the expected **fraction** of time spent in that sector. The chance of at least one visit can behave differently. If a selected observer event has probability $f>0$, the instantaneous upper bound after selection is only $\min(1,p/f)$.

This is a statement about the specified counting measure. An interaction-dependent state count, an invariant subspace, a different prior or an effective geometry built from many moves can change it. For a finite quantum version with one orthogonal basis state per configuration and the maximally mixed state, unitary invariance gives the same single-frame probability by the rank of the projector. This argument supplies no joint law for incompatible measurements at different times.

## 2. Give the proposal a space and let that space remember

To isolate the remaining question we now **change the prior and the allowed configurations**. This is a separate repair. We supply a connected three-dimensional torus, a set of tracks and two interfaces on each track. The purpose is to give the proposal a good opportunity to produce real, checkable records. The repair has already paid for a spatial scaffold and separate recording systems.

### A bit stored in a route · E2

Use the periodic grid of sizes $6K,M,2r$ with $K\ge1,M\ge4,r\ge2$. Retain the unit moves $X,Z$. The third move $Y$ normally increases the second coordinate by one. On each even $z$ layer, at each $y$, group the first coordinate in triples $(3j,3j+1,3j+2)$ for $0\le j<2K$. The link bit $b_j$ swaps the two $Y$ destinations of the first two sites if it equals one. The last site stays unchanged. Slots on a line of fixed $y,z$ form a track. Odd layers keep their original moves.

These disjoint swaps preserve bijectivity. Each new edge can be simulated in at most two original steps, and conversely an old $Y$ step needs at most one additional $X$ step to correct its destination. Thus the distances in the two undirected graphs differ by at most a factor of two in either direction. A single read compares the paths $YZ$ and $ZY$ starting from the first site in the triple. They end at different sites exactly when the bit is one. Both endpoints of the swapped pair and the two adjacent vertical comparisons give exactly four failed comparisons per active bit over the full graph. The test uses incidence and move labels. It needs no external numbering of the destination.

There are $N/6$ independent link slots for $N=12KMr$. Recording in the graph therefore survives a polynomial growth requirement. The construction assumes an identifiable grid, grouping and interfaces. It does not derive the number of physical dimensions.

### A closed rule with feedback · E2

Each slot carries two matter bits $a,u$ in addition to the link bit. Slots $0,\ldots,K-1$ form the display. The remaining $K$ slots supply the next batch. In one orientation every triple $(a,u,b)$ moves one slot forward, with the following operations on crossing the two interfaces. Addition $\oplus$ is modulo two.

| Crossing | Values at the destination | Physical role |
|---|---|---|
| Last slot to slot 0 | $(a,u,b\oplus a)$ | Matter writes a link. A blank target produces a copy. |
| Slot $K-1$ to slot $K$ | $(u\oplus b,a,b\oplus a)$ | The link changes the outgoing signal. The original signal remains accessible on the second channel. |
| Elsewhere | $(a,u,b)$ | Transport |

Call this map $V$. The first gate is its own inverse. The second sends $(a,u,b)$ to $(c,d,f)$ with inverse $(d,c\oplus f\oplus d,f\oplus d)$. All operations use a bounded neighbourhood along the grid and the route test above. No new random inputs, clocks or blank targets enter during evolution. Each bit may be represented by a choice between two ports with one occupied, and each rewiring preserves the in-degree and out-degree of the moves. These are constrained counts. There is no derived Hamiltonian, momentum law or gravitational field equation.

Give a track a conserved sign $\sigma=\pm1$, equally likely. Its update in the common bookkeeping index is $F=V^\sigma$. The involution $R$ flips the sign without changing the display, so $RFR=F^{-1}$. A coherent sign along a track and the distinction between the interfaces are supplied. The sign tells which way transport goes for a given increment of the index. It cannot by itself certify that any record is accurate.

Define the error bit of a slot by

$$
e_i=\begin{cases}
b_i\oplus a_i & 0\le i<K,\\
b_i & K\le i<2K .
\end{cases}
$$

The first gate converts a raw bit into a copying error. The second converts it back. Consequently the error word simply rotates. Conditional on the errors the map on $(a,u)$ at exit is the permutation $(a,u)\mapsto(u\oplus a\oplus e,a)$. Its third power is the identity for either error value. Every track returns within $6K$ steps in the sense that $F^{6K}=1$. The error pattern repeats after $2K$. The longer forecast below tests a new batch of slots before their reuse.

Any rotation-invariant law of $e$, with independent fair matter bits and a fair independent sign, now gives a stationary and reversal-invariant law of entire histories. All three examples use precisely this family. The two settings of the sign have equal weights even after observing the display contents. One can represent a track sign locally by identical signs along the track, at the cost of a perfect alignment constraint. We refer to the direction in which $V$ acts as the writing direction. A forecast is evaluated in that direction, which can be calibrated by following signals. An unoriented snapshot alone does not identify its sign relative to the common index.

## 3. Can there be a genuine local arrow?

Let $H$ be the event that all $K$ display entries pass an exact comparison with their retained sources. Follow one displayed parcel in the writing direction. The slot index $j$ counts completed transport steps since its copy was made. Conditional on $H$, the link at $j$ predicts the signal $a$ just before entry perfectly. It predicts the visible signal $u\oplus b$ just after exit with probability $1/2$, since $u$ is independent and fair. Reversing the sign exchanges which side of the common time index has perfect agreement. The reversal partners have equal weight.

There is a physical response. Holding the raw target fixed, flipping the entering signal flips the recorded link. Flipping the link just before exit flips the visible outgoing signal. Removing the first gate destroys the first response even if one arranges identical displayed values by hand. An incorrect record can also respond perfectly to a flip. Response and accuracy test different properties.

This direction has a precise limitation. The hidden output at exit equals the entering signal exactly. A reader with both channels can recover it from either side. Even a present reader who sees $u$ and $b$ can calculate the outgoing signal. The asymmetry concerns the information in the link **alone** about a fixed visible channel at two interfaces. It uses restricted access, a supplied transport direction and verified records. It gives a relative age within one transit. It supplies neither an absolute clock nor a growing thermodynamic entropy. The display keeps losing old entries. In particular, we have not derived the experience of passage.

## 4. Three probability laws with the same observable display

### Construction and forecasts · E2

Pair the slots $i$ and $i+K$ for $0\le i<K$. Each consecutive block of $K$ slots contains one member of every pair. The following sampling rules assign probabilities to complete orbits through their configurations. Here **Stop** means a whole extra batch cannot pass after a perfect batch. A single next entry can still pass. The sampling order is discarded. It has no role in the dynamical update.

- **Uniform.** All $2K$ error bits are independent and fair.
- **Stop.** Choose one pair uniformly. Set its two bits opposite using a fair random orientation. All other bits are independent and fair. At least one error must occur during a lap.
- **Continue.** Choose a uniformly random order of the pairs. Draw an independent fair bit for each successive pair and set both members equal to it. Stop coupling at the first pair equal to $11$. Fill all remaining positions independently and fairly. If no such pair occurs, all bits are zero.

The laws are invariant under permuting pairs and interchanging their members. In particular they are invariant under rotation. In any fixed selection of one member per pair, each newly exposed bit is fair conditional on the previous ones, even if they determine whether coupling has ended. Thus the selected bits are independent and fair. The same holds in Stop even given the chosen pair. Adding the independent matter channels and changing variables from $e$ to $b$ preserves the identity of all three marginals.

This proves agreement for **every possible state** of a contiguous $K$-slot window at one time, including the $K$ sources, the auxiliary bits, the link settings and any functions of those values. It also proves agreement for the last $K$ incoming triples at the writer, since they correspond bijectively to the display. It does not cover a movie of the entire display, observations straddling more than $K$ distinct parcels or a probe of the unseen half. A reader who sees only the current link values has $P(H\mid b_{\rm display})=2^{-K}$ because the fair signals conceal the errors. We give the observer the stronger source check.

Given $H$, Uniform leaves all incoming bits fair. Stop puts a certain error opposite the selected slot, with the others still fair. In Continue a coupled $11$ would have been visible, so the entire track must be clean. The equality of forecast probabilities given any particular perfectly checked display follows from independence of the matter bits. Write $J$ for a correct next entry and $B$ for all $K$ next entries correct.

| Law | $P(H)$ | $P(J\mid H)$ | $P(B\mid H)$ |
|---|---|---|---|
| Stop | $2^{-K}$ | $(K-1)/(2K)$ | $0$ |
| Uniform | $2^{-K}$ | $1/2$ | $2^{-K}$ |
| Continue | $2^{-K}$ | $1$ | $1$ |

Mixing Stop and Continue in any proportions preserves the dynamics, both symmetries and every displayed probability. The mixture weight of Continue is exactly $P(B\mid H)$. Even a demand for positive weights on every history leaves the endpoints approachable by adding a small fraction of Uniform. For any **fixed** accuracy of the forecast away from the endpoints a strictly positive mixture suffices. Any two laws with the same display likelihood also retain their prior odds upon seeing that display.

The forecast is for a new sequence of correct copies. The future **signal values** remain random under these laws at this horizon. Continue conditions the observer onto an orbit that recycles clean targets forever. It has not created a store of unlimited fresh information.

### When does an observer occur at all?

For a sampled track ask whether $H$ ever occurs, allowing any point on the same orbit. The answer can reverse the ranking one might expect from the forecasts. In a cyclic word of length $2K$ there can be at most one run of at least $K$ zeros preceded by a one. The all-zero word is separate. By stationarity the probability of a one just before $K$ zeros equals the probability of a one just after them, both $P(H)-P(0^{K+1})$. Hence

$$
P(\text{ever }H)=P(0^{2K})+2K P(H)[1-P(J\mid H)] .
$$

The respective values for Stop, Uniform and Continue are $(K+1)2^{-K}$, $K2^{-K}+4^{-K}$ and $2^{-K}$. The law in which a perfect batch can never be followed by another has the **largest** probability of ever exhibiting one. These probabilities refer to a track reached by sampling a state, with its whole orbit then inspected.

For $m$ independent tracks at a single instant the probability of at least one $H$ is $1-(1-2^{-K})^m$ under all three laws. At $K=16,m=65{,}536$ it is approximately 0.63212. Choosing the first passing track in a fixed list leaves its conditional forecast as above. Counting much larger universes can make an appearance likely without selecting a continuation. Even after conditioning on which $n\ge1$ tracks pass, independent signs give a probability $2^{1-n}$ that they all write in the same direction relative to the common index. A single shared fair sign gives probability one with identical one-track statistics and intact global reversal symmetry. That repair inserts a common cause of alignment. Interactions that could establish it are absent here.

## 5. How different are the laws of entire histories?

Two global laws can approach one another while disagreeing maximally after the same rare observation. This point requires more than equality of the observed marginals. All logarithms below are base two. Write $U$ for Uniform on one track and $D$ for relative entropy in bits. Since the dynamics, sign and conditional matter laws coincide, it suffices to compare error words. A complete history with a marked point contains exactly the same information as its state there.

### Per-track distance tends to zero · E2

For Stop the likelihood ratio to Uniform is $2D_0/K$, where $D_0$ counts opposite pairs. Under Uniform this is a rescaled binomial count with mean ratio one and variance $1/K$. Thus the total variation distance is at most $1/(2\sqrt K)$. Also $D(P\Vert U)\le\log_2\mathbb E_U[(P/U)^2]$ by Jensen's inequality under $P$, so the relative entropy tends to zero.

For Continue, truncate coupling after at most $s$ pairs, $1\le s\le K$. Call this law $T_s$. For a fixed order, stopping at pair $j\le s$ requires $j-1$ pairs of $00$ followed by $11$. This has Uniform probability $4^{-j}$ and likelihood ratio $2^j$. The remaining case of $s$ equal-zero pairs has probability $4^{-s}$ and ratio $2^s$. Each of the $s+1$ disjoint cases contributes one to the second moment of the ratio. The variance is $s$.

Partition a random permutation into $b=\lfloor K/s\rfloor$ disjoint ordered groups of size $s$, ignoring a remainder. For a fixed partition the average of their $b$ likelihood ratios has variance $s/b$ under Uniform by independence. Averaging this average over permutations gives the density of $T_s$. Convexity of the squared deviation shows its variance is at most $s/b$. The full and truncated samplers can use the same draws unless the first $s$ coupled bits are zero, of probability $q=2^{-s}$. Consequently

$$
\operatorname{TV}(P_{\rm continue},U)\le q+\tfrac12\sqrt{s/b}.
$$

There is a similar bound for relative entropy. The two laws share a mixture component of mass $1-q$ on stopping by $s$. Calling the other component of the full law $C$, its divergence from Uniform is at most $2s+2$. Indeed, at fixed order the first $2s$ bits there are forced, and each further coupled pair costs one bit with expected count at most $\sum_{i\ge0}2^{-i}=2$. Averaging over orders only decreases this upper bound. Adding the binary mixture label to the truncated law increases relative entropy against Uniform times the label prior by at most its entropy $h_2(q)$, since the increase is mutual information. Dropping the nonnegative contribution from the truncated tail and using convexity for the full mixture gives

$$
D(P_{\rm continue}\Vert U)\le\log_2(1+s/b)+h_2(q)+q(2s+2).
$$

Taking $s=\lceil\log_2 K\rceil$ for $K\ge2$ sends both bounds to zero. The two adversarial laws therefore converge to each other in total variation by the triangle inequality. They need not be close in reverse divergence. Both exclude some words.

### Why there is no contradiction · E2

On the rare branch $H$, Continue fixes all $K$ remaining errors. Its conditional relative entropy from Uniform there is exactly $K$ bits. More generally a conditional success probability $v$ for $B$ requires conditional divergence of at least

$$
v\log_2(v/2^{-K})+(1-v)\log_2[(1-v)/(1-2^{-K})]
$$

by grouping outcomes into success and failure, with zero terms defined by continuity. The branch weighs only $2^{-K}$. For any event $E$ with the same nonzero probability $p$ under two laws, the difference of conditional probabilities of any other event is at most their total variation divided by $p$. Large discrepancies at vanishing $p$ are therefore possible.

The closeness claim is **per track**. For the $m$-track search above, the event that a first passing track exists and its next batch passes separates Continue from Stop by $1-(1-2^{-K})^m$. Hence the full product laws stay at least this far apart. A typicality claim must specify both the population being sampled and what the observer can inspect.

## 6. Try to remove the ambiguity

### A local law for probabilities as well as dynamics · E2

A strong objection to the counterexample is that the special laws correlate opposite ends of a long track. A local update can preserve correlations that have no local origin in the model. Suppose instead that the **probability** on the error word has the finite Gibbs form

$$
\log_2 P(e)=c_0+\sum_A f_A(e_A),
$$

where every interaction set $A$ fits in a contiguous block of at most $K$ sites. Suppose all such block marginals agree with Uniform. Since each term then has equal expectations, we have

$$
D(P\Vert U)+D(U\Vert P)
=\mathbb E_P\log_2(P/U)-\mathbb E_U\log_2(P/U)=0.
$$

Thus $P=U$. A hard forbidden pattern on such a set would already contradict the full local marginals. This proof needs equality of the **distributions** on all required sets. One observed batch, even a perfect batch, cannot establish it. Integrating out unobserved fields can induce extended interactions. A general local history action, an infinite system with distinct phases and a Gibbs law for a larger set of variables require their own analysis.

Even without marginal equality, suppose every unseen bit has conditional odds of being blank at most $t$ given every setting of all other bits with positive probability. Suppose the selection uses only variables included in those other bits or independent of the errors. Averaging over missing variables preserves the resulting probability ceiling $t/(1+t)$. Applying it successively gives

$$
P(B\mid H)\le[t/(1+t)]^K,\qquad
P(B\mid H)\ge v>0\ \Longrightarrow\ t\ge (v^{-1/K}-1)^{-1}
$$

for $v<1$. The first bound is attained by independent errors with constant odds $t$, at the cost of changing the observed distribution if $t\ne1$. A uniform finite bound on the change of log probability when flipping a bit would bound $t$. For success at least 90% over 16 new entries the required odds ceiling is above 151.360 to one. Over 1,024 entries it exceeds 9,718.510 to one. This stringent criterion asks for **zero** errors across the batch. Error correction, tolerating a positive fraction of mistakes and allowing the observer to refresh its targets are different tests.

A local Gibbs prior with the specified marginals therefore selects the uniform forecast. It still fails to deliver sustained accurate recording on the selected branch. Strictly positive mixtures approximating guaranteed success over longer and longer tracks must evade a fixed finite odds bound. A proposal for a natural universe needs a physical reason for the weights and the supply of reliable targets.

### Noisy verification · E2 and E4

Suppose an independent audit flips each reported error flag with probability $\eta$ between zero and $1/2$. Call a display reported clean $\widehat H$. All three laws still give $P(\widehat H)=2^{-K}$. The true displayed errors conditional on the report are independent with probability $\eta$ of error. Write $p=1-\eta$.

| Law | $P(J\mid\widehat H)$ | $P(B\mid\widehat H)$ |
|---|---|---|
| Stop | $1/2+(\eta-1/2)/K$ | $\eta 2^{1-K}$ |
| Uniform | $1/2$ | $2^{-K}$ |
| Continue | $1/2+(p-1/2)\sum_{j=0}^{K-1}p^j/K$ | $p^K$ |

In Stop the opposite-pair position is uniform even after the report. Its hidden bit is zero exactly when its displayed bit is one. In Continue the random order remains uniform because every order induces the same display law. A position of rank $j+1$ is still coupled with probability $p^j$. While coupled its hidden bit is clean with probability $p$, otherwise with probability one half. The entire hidden bank is clean exactly when all the displayed bits are truly clean. These facts give the table.

For $K=16,\eta=0.1$, the Continue forecast for a single success falls to about 0.70367 and that for the whole batch to 0.18530. Stop gives 0.475 and about 0.00000305. At fixed positive noise the one-step differences vanish as $K$ grows. Apparent reliability inferred from a very long series of imperfect checks is a sensitive diagnostic.

### Removing the proposed mechanism

1. **Remove changing space.** On the fixed grid use a matter bit for each switch and route each attempted $Y$ move according to it. This uses bounded local control and gives the same destination and comparison test, and the same equations for every update. Mapping each rewiring intervention to a switch change preserves the full transcript by induction, even for choices based on previous outcomes. This comparison holds at the stipulated step resolution. An independent metric or a resolved travel cost could distinguish implementations. The graph interpretation has no demonstrated necessity.
2. **Replace the orbit law by an ordinary preparation.** Draw a configuration from the stated invariant distribution at a reference frame and evolve it. This reproduces all windows. Under the same convention of intervening on the current state and then evolving without reweighting, it reproduces all future intervention responses. For the favourable forecast after $H$, a still simpler preparation sets all $2K$ errors to zero and draws the matter bits fairly. It costs $2K$ bits of divergence from Uniform on that track and exactly matches Continue conditional on $H$. It predicts $H$ with probability one before selection, a different unconditional prediction.
3. **Supply known targets.** Swap the next $K$ raw bits with independently prepared blanks before entry and all three forecasts become one. Replace them with independent fair bits and each becomes $2^{-K}$. This costs a supply of reset or randomized slots outside the closed track. Flipping only the input signal tests the gate and leaves the correctness flag unchanged. A discriminating check must retain and audit the old targets or test subsequent agreement under known preparation conditions.

## 7. What changes for a unified theory?

| Direction | What survives | What the comparison rules out or leaves open |
|---|---|---|
| Space and dimensions | Relations can store an extensive number of bits while preserving distance bounds. | Uniform reversible rewiring cannot make the specified spatial sector typical at a sampled time. The repaired grid assumes its dimension. |
| Time | Reversal partners support opposite local associations and relative ages. | Stable, aligned arrows require more than the existence of successful episodes. There is no relativistic clock or account of felt passage. |
| Quantum observation and definite outcomes | The three mixtures can be represented by diagonal density matrices with permutation unitaries. Equal reduced states give equal probabilities for every measurement confined to the current display. | The construction presumes distinguishable classical labels. Coherent phases, collapse, the Born rule and selection of one result remain open. |
| Consciousness | The device performs a causal registration with specified accuracy. | No test here determines whether a device has experiences or why there would be a subject. |
| Self and memory | An error-free current archive can support consistent retrodiction in this channel. | It cannot by itself identify a particular continuation or guarantee another accurate batch. A history of records does not individuate a self. |
| Limits of an observer | Access to the second outgoing channel removes the directional deficit. Reading raw targets changes the forecast. | Such access has an ordinary physical realization here. No extra spatial dimension or access to multiple experienced times follows. |
| Causality and agency | Intervention on a link changes a later material signal. Adaptive interventions can be compared explicitly. | The fixed-space rival reproduces them. A channel response gives no criterion of autonomous choice. |
| Ontology and selection | A stationary law on complete orbits gives consistent probabilities without picking a first instant. | Neither occurrence somewhere nor perfect finite evidence picks this law, an actual world or a unique experienced history. |

**Assessment.** At the level of mathematical form, one bijection relates contact, memory, sequence and response. At the level of mechanism, verified information is directional only under restricted access and a selected supply of targets. A static substrate with ordinary routing preserves the predictions. At the level of ontology, whether the whole exists timelessly and why one perspective is experienced remain E7 questions. The stronger sufficiency claim fails in this class. The specific repair with a common sign is an assumption about the whole, and the special history weights are E6 proposals without an independent physical derivation.

**Next decisive comparison.** Can one independently motivated local constraint on a larger set of physical degrees of freedom make connected spatial growth, reliable records and a common direction typical at once? Allow local interactions between the recorders. Compare with a common preparation and with the same interactions removed. Require a prediction for correlations between **separated** recording directions at fixed single-site accuracy, with the selection of sites specified in advance. Derive the effective probability law after tracing out hidden degrees of freedom. A recovery of the same predictions by a boundary preparation or control on fixed space would leave the common cause unestablished.

## 8. Precedents, checks and scope

### Closest precedents

- [Arrighi, Martiel and Perdrix](https://arxiv.org/abs/1502.04368) treat reversibility and locality on changing graphs. [Konopka, Markopoulou and Severini](https://arxiv.org/abs/0801.0861) study dynamical graphs and emergent locality. The grid repair here assumes its scaffold and proves a local routing equivalence.
- [Mlodinow and Brun](https://arxiv.org/abs/1310.1095) discuss memory robustness and preparation. [Wolpert and Kipper](https://arxiv.org/abs/2309.10927) distinguish different kinds of memory. Our readout asks about a particular channel and loses its direction under a specified enlargement of access.
- [Srednicki and Hartle](https://arxiv.org/abs/0906.0042) distinguish the law of a large universe from probabilistic assumptions about location among copies. [Wolpert, Rovelli and Scharnhorst](https://arxiv.org/abs/2507.10959) examine how conditioning bears on reliability and entropy. Our comparison fixes the selection of a track and tests several invariant laws. We make no estimate of the abundance of spontaneous human observers.
- [Goldstein, Kuna, Lebowitz and Speer](https://arxiv.org/abs/1508.04448) treat translation-invariant extensions of local probabilities, including periodic and maximum-entropy extensions. [Weis, Knauf, Ay and Zhao](https://arxiv.org/abs/1406.0833) study Gibbs families and relative entropy. Nonuniqueness of extensions and the underlying entropy principles are established topics. The particular comparison here combines matching every half-track, opposite conditional forecasts, a small per-track divergence, a reversible link memory and explicit selection and noise tests. No priority claim is made.

### Reproduction

Run `python3 experiments/record_forecasts.py` with standard-library Python and assertions enabled. [Saved results](../experiments/record_forecasts.json) use the order Stop, Uniform, Continue. No hidden inputs, fitted constants or sampled data enter. The calculations use the following checks.

- Enumerate 4,096 states of the four-slot update, both inverse identities, return after three laps and 8,192 bit changes at the two gates. Among 2,048 link reads from clean displays there are 2,048 entrance matches, 1,024 visible exit matches and 2,048 hidden exit matches. The signs use the inverse maps. Check 18 switch settings on a 192-cell grid.
- For $K=1$ through $7$, enumerate every $2K$-bit word. Check normalization, cyclic invariance, display probabilities, occurrence anywhere and forecasts with perfect and noisy audits. Through $K=4$ also integrate the sampler over every order and every fair input. Exact integer masses share denominator $K!4^K$ before conditioning.
- For larger cases group words by counts $z,h$ of pairs $00,11$. The multiplicity is $\binom Kz\binom{K-z}h 2^{K-z-h}$. For Continue the density relative to Uniform is $2^K$ if $z=K$. Otherwise it is $\sum_{j=0}^z 2^{j+1}(z)_j h/(K)_{j+1}$, with falling factorials. This sums over the probability of ordering $j$ zero pairs before the first $11$, times the likelihood ratio of those coupled outcomes. Stop uses the density in Section 5. At $K=128$ the total variations from Uniform are approximately 0.03519 and 0.07039 for Stop and Continue. Relative entropies are approximately 0.00566 and 0.02290 bits. Variation uses rational arithmetic. Logarithms for this illustrative table use floating point rounded to ten decimal places. The limiting result is analytic.
- For $K=8,16,64,1024$ bracket the minimum odds for a 90% batch probability to one thousandth using integer powers. [Offline checks](../tools/verify.py) also reconstruct the conditional counts, the perfect and noisy forecasts and the odds brackets. [Full replay](../REPRODUCING.md) regenerates the stored results.

The proofs are conditional E2 results with limited E3 statements about finite quantum states and E4 computational checks. The distinguishing forecasts are model predictions. No actual recording population with independently established weights has been identified. No E1 observation, external replication or test of conscious experience is claimed.
