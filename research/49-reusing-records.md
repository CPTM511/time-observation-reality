# Can a reversible universe reuse yesterday’s records?

**Research note 49 · 2 January 2027 · v0.2.0-alpha.49**

[Figure](../figures/reuse-records.svg) · [Program](../experiments/reuse_records.py) · [Results](../experiments/reuse_records.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

Two observatories display the same reading. A day later both display a new reading. At every instant the signal between them looks random, even to someone who knows the entire sequence of readings. Could this happen indefinitely without a supply of blank memory?

**Yes for ideal replacement, under a preparation that matters.** A single moving part can update many displays and return home. A complete log of its journeys tells a different story from any photograph. Under stated classical conditions it must reveal every change in a common binary reading. A single dated reading then resolves the entire history. The same log can still hide the direction in which the history ran.

**Can they tell that their records are faithful?** In an unprepared version, even three displays pooling all their readings and watching all the signals cannot push the chance of being right above one in four for a uniformly distributed four-way event. They can agree on every change while sharing the same mistake about the original value.

**Repair is a different task.** If each error comes from an independent disturbance that never returns, even a controller given every correct answer needs somewhere to put the uncertainty. We calculate the best probability of keeping every display correct at every inspection, including for a controller with quantum memory. Returning the disturbance defeats the inference of a recurring cost.

The distinction changes the unification proposal. We can account for how a common history persists in specially arranged matter. Replacing it repeatedly does very little to explain why that matter forms, how it first comes to agree or why it would point in just one direction of time.

![Two complementary histories fit the same sequence of crossings. Six visible bits require 3, 15, 82 or 600 clean bits of spare memory for 99 percent success over 1, 10, 100 or 1,000 rounds under the specified faults.](../figures/reuse-records.svg)

## 1. The proposed universe and what would defeat it · E6

Suppose the primitive objects are finite physical distinctions and reversible exchanges among small sets of them. A possible universe is a complete history consistent with those exchanges. The proposal supplies incidence, the order of contacts along each strand and a measure on compatible histories. It posits neither a distance function nor a preferred orientation of that order. It still owes a derivation of succession if even unoriented order is to emerge.

The proposal is that **the same reversible exchanges continually convert old agreement into the capacity for new agreement**. Persistent groups of exchanges could constitute matter. Which groups can exchange an independently varied fact could identify a causal geometry. Repeated returns could provide clocks. An expanding set of independently usable records might give the observers inside it a common direction of time. A quantum version would need an explanation of stable alternatives, their probabilities and a particular outcome. A system that acts on its records might protect a continuing self through replacement of its parts. We lack a rule connecting that control to experience.

**Test before choosing a device.** Demand sustained agreement on new alternatives across regions that share no other history. Account for the complete traffic between them, every ready state and every fault. Can this mechanism explain the onset of agreement as well as its renewal? Can the witnesses rule out histories that run equally well in reverse? If a hidden store of correlations or a specially prepared reservoir is essential, the strong claim fails. If disconnected systems can reproduce the same readings, we also need a way to establish that an event actually changed them.

[Note 19](19-renewing-records.md) allowed old correlations to do useful work with an extended information supply. [Note 29](29-loop-records.md) tested the cost of preparing disjoint records. [Note 48](48-between-the-records.md) placed a constraint on what an intervening region must know **at one time** if it screens the two sides statistically. We drop that screening assumption here. The new tests concern information over the entire exchange, first agreement, repeated repair and what a physical instrument could learn.

## 2. What has to cross every boundary? · E2

### Conditions for an audit

At $m\ge2$ specified dates, disjoint regions on both sides of a cut each report a value. The target history is $W=(X_0,\ldots,X_{m-1})$. A value can be a word, a decision to report, or an explicit symbol for silence. Fix the inspection and comparison rules before selecting histories. Agreement alone need not certify that the events are real.

For any one of these dates $i$, call the complete physical states on the two sides $L_i,R_i$. Let $Z$ be the ordered list of everything that crosses the cut in either direction throughout the interval. Include timing, absence of a signal when informative, and any common controls. Fix the public schedule, or condition all the following quantities on its public part. No one is assumed to own a free memory storing $Z$.

We require three properties.

1. Starting at date $i$, each side can reconstruct its own readings using its state there and $Z$. Past readings can be reconstructed by reversing local steps. The bodies need never have kept an archive.
2. Starting at that date the same transcript can be generated by an ordinary deterministic exchange between the two sides. One may simulate the future and then the past. At each step the sender is fixed by the preceding messages and public protocol. A message is a function of that sender's initial state and the preceding messages. The simulated order and the original ordered list determine each other. Include private random inputs in the corresponding initial states.
3. Count all residual common information at the chosen date, in bits, as $\kappa_i=I(L_i;R_i\mid X_i)$. It may be nonzero. Conditioning on the correct reading is for the analysis. It gives neither side a new physical input.

These requirements apply to reversible local circuits that move complete systems across a boundary. A joint gate acting through the cut without recorded communication, an external history-dependent schedule, or an unread quantum exchange needs a separate analysis. Reversibility of an arbitrary global permutation alone does not guarantee property 2. Selection can change $\kappa_i$. Neither disjoint support nor distance implies $\kappa_i=0$.

### An inequality from each date

Write $e_i^L=H(W\mid L_i,Z,X_i)$ and define $e_i^R$ similarly. Then

$$
\boxed{H(W\mid Z,X_i)\ \le\ \kappa_i+e_i^L+e_i^R=\delta_i.}
\tag{1}
$$

To prove this, condition on $X_i$ and the messages so far, denoted together by $C$. When the next message $M$ comes from the left, the chain rule gives

$$
I(L_i;R_i\mid C)-I(L_i;R_i\mid C,M)
=I(M;R_i\mid C)-I(M;R_i\mid C,L_i)\ge0 .
$$

The second term vanishes. For a variable speaker, apply the corresponding identity at each value of $C$ and average. Iteration yields $I(L_i;R_i\mid Z,X_i)\le\kappa_i$. This is a standard interactive information argument. See [U398](../evidence/sources/U.md#u398) and [U399](../evidence/sources/U.md#u399). Finally, with $C'=(Z,X_i)$,

$$
H(W\mid C')=I(W;R_i\mid C')+e_i^R
\le I(L_i;R_i\mid C')+e_i^L+e_i^R .
$$

All variables are finite. If a reconstructed symbol in a $q$-letter alphabet is wrong with probability $p$, its contribution to an upper bound on the respective $e$ is $h_2(p)+p\log_2(q-1)$ by encoding the error flag and then the alternative. Sum these bounds over symbols other than $i$. No independence of errors is needed. Here $h_2$ denotes binary entropy. See [U179](../evidence/sources/U.md#u179).

It follows that

$$
I(W;Z)\ge H(W)-H(X_i)-\delta_i .
\tag{2}
$$

In particular, for $m$ independent fair bits with perfect reports and $\kappa_i=0$, every such cut carries at least $m-1$ bits about the history. This holds separately at every cut. Summing over cuts would repeatedly count the same evidence.

Suppose now that each of $T$ scheduled observations $Z_t$ of the traffic is individually independent of $W$. Let $\operatorname{TC}(Z)=\sum_t H(Z_t)-H(Z)$ and use conditional entropies to define its conditional version. Expansion gives

$$
\operatorname{TC}(Z\mid W)-\operatorname{TC}(Z)
= I(W;Z)-\sum_t I(W;Z_t)=I(W;Z).
$$

All the information can reside in relations among different dates. If each observation has at most $d$ outcomes, $I(W;Z)\le (T-1)\log_2 d$ by conditioning on any one of them. This constrains the number of exchanges necessary for a public history. To obtain a speed in physical units one would still have to derive a distance and a duration per exchange.

### For a binary event the changes themselves are fixed

With perfect reports, impose $\kappa_i=0$ **at every inspection**. By (1), at a given $Z=z$ any two possible histories that coincide at even one date must coincide everywhere. Thus there are at most two binary histories and, if two, they are complements. Every change

$$
\Delta_j=X_{j-1}\mathbin{\oplus} X_j,\quad 1\le j<m
$$

is determined by the transcript. Here $\oplus$ is addition modulo two. In particular $I(W;Z)\ge H(\Delta_1,\ldots,\Delta_{m-1})$. Knowing one dated value fixes the entire history. For a larger alphabet there are at most $q$ paths. They must differ pairwise at every position, but their numerical differences need not agree.

**Robust version.** At each date guess the most probable word from $Z,X_i$. The average error is at most $1-2^{-\delta_i}$ since the largest conditional probability is at least two to the power of minus the corresponding entropy, followed by Jensen's inequality. For each $z$, keep the candidate words that pass all these guesses when supplied with their own symbols. Two retained words sharing any symbol at the same date are equal. Read the changes from any retained word, with an arbitrary fallback if none survives. The chance of any error is at most

$$
\min\left(1,\ \sum_i(1-2^{-\delta_i})\right).
$$

For just one change use the guesses at its two end dates. Agreement at either end forces agreement at both, so the same argument uses just two summands. This distinction matters for a long history with rare failures.

**Where the hypothesis can break.** Give the right side a synchronized copy of the left side's entire future tape. Let both sides read their own tapes with no contact. When $Z$ is empty, perfect joint reading requires $\kappa_i\ge H(W\mid X_i)$, and two identical tapes with no other shared uncertainty attain equality. Any account based on a common cosmic boundary has to include this alternative.

## 3. A universe that reuses its records · E2 and E4

### A finite reversible rule

Supply a line of $L$ links, a carrier with a $b$-bit value $K$, and $r$ fixed, separate sites strictly between the two ends. Each site $j$ has a display $B_j$ of $b$ bits and a one-bit lamp. A zero lamp permits a report. At the far end a finite wheel has $M\ge2$ positions. Its rotation sign $\sigma\in\{-1,+1\}$ is stored there. One position determines the exposed word $X$. A position could expose the parity of two constituent values. Taking the parity removes a single donor with the full answer but leaves the inventory and the wheel in place.

One round has $P=2L+1$ ticks. The steps are fixed by the position and motion of the carrier.

1. Travel from home to the wheel. On arrival at any display apply $B_j\gets B_j\oplus K$ and toggle its lamp. Here and below the addition acts bit by bit.
2. In one tick rotate the wheel by $\sigma$. If the old and new exposed words are $X,Y$, apply $K\gets K\oplus X\oplus Y$. Both words are recoverable from the rotated wheel and the sign.
3. Return home. On departure from each display apply the same local operation using the returning value.

These instructions specify one autonomous permutation when the flight phase $t$ modulo $P$ is included in the state. Each leg retraces the other with arrivals exchanged for departures. The involution $\Theta$ takes $(t,\sigma)$ to $(-t\bmod P,-\sigma)$ leaving the other data fixed. For the one-tick map $F$, $\Theta F\Theta=F^{-1}$. At the central step reversing the rotation exchanges $X,Y$ and repeats the same addition. A supply of links, a rotating system, a carrier and an elementary tick remain assumptions.

At home after one round,

$$
B'_j=B_j\oplus X\oplus Y,\qquad
B'_j\oplus Y=B_j\oplus X,\qquad
K'=K\oplus X\oplus Y .
\tag{3}
$$

If each display initially reads $X$ and the lamps are zero, all now read $Y$ and the lamps have returned to zero. Changing the incoming value alone while keeping the old word fixed changes every new reading by that difference. Remove the wheel's action on the carrier and every display is frozen at homecoming. There is a physical transfer in the coupled model.

**What is conserved?** Every initial discrepancy in (3), including the discrepancy of a single defective display, persists exactly. Initial lamp errors also return. For uniform independent displays and lamps at home, the probability of the specified ready sector is $2^{-r(b+1)}$. Its relative entropy from that reference is $r(b+1)$ bits when prepared by conditioning. Three two-bit displays require nine bits in this accounting, a fraction of **1/512**. Of these nine, three specify the lamps. Conditioning on working lamps alone still leaves only one chance in 64 of all six data bits being right. For uniform independent inputs there is no approach to the ready sector, even over arbitrarily many rounds.

**Ordinary inspections.** Use a rotation-invariant distribution of wheel contents, uniform independent $K_0$ at home, and either the ready sector or all uniform displays and lamps. Propagate that law to each phase and choose the phase uniformly. These ensembles are stationary since one round preserves the home law. With balanced independent signs they are invariant under physical reversal. Sampling only the ready ensemble is a restriction on complete histories, even when no initial instant has been designated.

In the ready ensemble the lamp at $j$ permits a report at phases $t<j$ or $t>P-j$, for $2j-1$ ticks. Every permitted display matches the current wheel. For the sites $j_1<\cdots<j_r$ the fraction of joint reports is $(2j_1-1)/P$. Given any one report the worst chance of a joint report is $(2j_1-1)/(2j_r-1)$. For $L=1000$ and sites $900,920,940$ these are $1799/2001$ and $1799/1879$, about **89.91% and 95.74%**. In the uniform ensemble the probability that all sites speak and are correct at a random inspection is $1/512$ for the two-bit example, since each phase acts by invertible translations of the display and lamp values given the wheel and carrier.

This device can keep the last two events. Expose the pair $(x_i,x_{i+1})$ at wheel position $i$. A positive rotation introduces a new right entry and a negative rotation a new left entry. Without the orientation convention the slots alone do not say which is newer. Changing the entering cell while keeping the previous pair fixed requires at least three distinct positions. The program tests all six-cell binary wheels. Disjoint displays are separately readable. Their readings are highly correlated. Neither their material formation nor an autonomous repair process has been supplied.

At fixed fractional spacing a large system can retain a substantial fraction of good snapshots. High conditional reliability requires the nearest and farthest sites to be close in comparison to their distance from home. Only one update occurs per $2L+1$ ticks. And an independent uniform wheel supplies new entries relative to the previous readings only until the stored inventory is exhausted. It repeats after $M$ rotations. A finite deterministic closed system with state $S$ cannot supply more than $H(S)$ bits of joint entropy in its entire observed history.

### Each snapshot is blind

Index successive homecomings by $i$. From (3),

$$
K_i=K_0\oplus X_0\oplus X_i .
\tag{4}
$$

The carrier returns with precisely its starting value after a whole wheel circuit. In between, its marginal law is restored after every journey. At a given phase the location and value of the carrier convey zero information about the entire sequence of readings. This concerns the signal in flight. A display at the same location can of course know the value.

For a cut across any one gap, the two sides at home in the ready ensemble share only the current word. The carrier is independent of the wheel, and the left displays are fixed given that word. The sign stays on the right. Physical reversal of the flights permits reconstruction from any homecoming. The transcript across the gap in $m-1$ rounds is

$$
Z=(K_0,K_1,\ K_1,K_2,\ldots,K_{m-2},K_{m-1}).
$$

It is equivalent to an independent uniform $K_0$ and the list of changes. Thus $I(W;Z)=H(\Delta)$ for binary readings. Every change is on every route across a complete cut even though no snapshot of the traveling signal reveals the event. At home the gap is empty. The prepared state fails the equal-time screening condition in [note 48](48-between-the-records.md). There is no contradiction.

### Can the displays tell whether they were ever set correctly?

Give the lamps a correct start for free. Use unrestricted independent uniform wheel words from an alphabet of $q=2^b$ values, an independent uniform carrier and $r$ independent uniform displays. The wheel now has no overlapping slots between neighboring entries. Define success to mean that every display accurately follows the wheel at **all** homecomings, including the first. By (3) this is equivalent to all initial displays matching $X_0$.

Let $h$ of the $r$ displays pool their entire local histories, including every crossing, over any number of circuits. Exclude the wheel itself. They can tell immediately if their own initial displays disagree. If so, success is impossible. Otherwise,

$$
\boxed{\Pr(\text{all correct}\mid\text{pooled history})
=q^{-(r-h+1)},\qquad 1\le h\le r.}
\tag{4a}
$$

**Proof.** For fixed rotation direction the view is determined by the initial carrier, the initial visible displays and the successive changes. Conversely those quantities are available to the coalition. Adding the same word by bitwise addition modulo two to every wheel position preserves every change and every element of this view. It acts transitively on the possible $X_0$ and preserves their probabilities. Hence the common visible reading has probability $1/q$ of being the right one. Each unseen initial display is independent and has probability $1/q$ of matching it. Multiply. The argument applies at either sign and after mixing the signs. This bound also holds after selecting when to speak using only the pooled view, since every accepted view has at most the indicated probability.

| Participants who can compare full logs | Best chance all three are right, four equally likely values |
|---:|---:|
| One | 1/64 |
| Two | 1/16 |
| Three | 1/4 |

The single reader's evidence has **exactly the same distribution** in the fully prepared and the unprepared ensembles. Its posterior probability of full success in the latter equals the prior for every view. Even unanimous agreement leaves an unknown common offset. If the only meaningful facts are changes, the offset may be a convention. If an event is defined by a particular wheel value and a persistent reference, mistaking that value is a genuine failure. The theory needs to say which distinctions are physically meaningful. The bound relies on a symmetry, so unequal prior frequencies provide a direct challenge.

### How much history can a reader recover?

For independent fair binary readings both paths remain equally probable. A reader with the traffic alone has just one chance in two of reconstructing the entire word, no matter how long the log. With unequal frequencies the same two-path ambiguity may be quite weak. Take independent readings with $\Pr(X_i=1)=p<1/2$ for $m$ fresh positions. Of the two candidate strings choose the one with fewer ones, tossing a fair coin on ties. This is optimal in the device, and provides a guarantee for any exact binary transcript obeying the theorem. For $J$ binomial with parameters $m,p$, its error is

$$
\Pr(J>m/2)+\tfrac12\Pr(J=m/2).
$$

With $a_j=p^j(1-p)^{m-j}$ the residual uncertainty for $0<p<1$ is obtained by pairing each word with its complement,

$$
H(W\mid\Delta)=\sum_{j=0}^m {m\choose j}a_j
\log_2\frac{a_j+a_{m-j}}{a_j}.
$$

| Fresh readings at $p=1/4$ | Error for the whole word | Missing information in bits |
|---:|---:|---:|
| 2 | 0.250000 | 0.668122 |
| 9 | 0.048927 | 0.193122 |
| 17 | 0.012385 | 0.051753 |
| 33 | 0.000951 | 0.004168 |
| 65 | 0.00000708 | 0.00003212 |

Here observers need a known bias and a physical memory of crossings. The calculation gives an upper limit on what is accessible from the full log. An isolated single display keeps only the current word. An analyst's reconstruction is no substitute for deriving an observer able to perform it.

### A history with every change visible and the direction hidden

Fix the wheel `001011` and choose a starting position uniformly. The reversed string `110100` is its complement and is absent from all rotations of the original. With a known convention and the original wheel as reference, six absolute readings distinguish the two directions perfectly. Enumeration of binary rings through length six finds zero such oriented rotation classes at each shorter length and two at length six.

Yet the changes, including the return to the first bit, are `011101`. Complementation leaves them unchanged. Pairing a starting phase with the corresponding reversed phase makes the entire sequence of changes identical for arbitrarily many circuits. By (4) the full sequence of crossing values also has identical law for the two directions. With equal prior weights any decision from the crossings alone has success **1/2**. The public changes preserve every transition while losing the one distinction needed here for orientation.

This is a discrimination experiment with a supplied reference pattern. The rotation sign alone would be readable at the wheel. Neither sign constitutes thermodynamic irreversibility. The balanced mixture remains reversible. Compare the role of incomplete observation in [T28](../evidence/sources/T.md#t28).

**Stronger rival.** Synchronize private copies of the wheel at the displays and replay their entire local waveforms. Give a disconnected traveling signal the matching sequence using the same hidden initial data. Every passive observation in this comparison, including the traffic, can agree. This rival spends shared information or an agreed script. A change confined to the entering cell of the actual wheel leaves the disconnected displays unchanged. The paired intervention separates these specified models. It presupposes an independently variable cell. A rule that correlates the intervention itself with every script would require another test.

## 4. Can the same material keep correcting itself? · E2 and E4

### Which uncertainty has to go somewhere?

Grant a proposed repairer every correct reading and the schedule, collectively $S$, as fixed controls. Work in coordinates relative to those readings. A correct $k$-bit display has error word zero, where $k=rb$ includes every required data bit. The ideal update (3) preserves the error. All other writable degrees of freedom, including any workspace and parts of a controller allowed to change, form a store $A$ of dimension $D$. The lamps and copies of $S$ must remain correct or count toward the store. Test just the data bits.

After the ideal update in round $t$, a word $N_t$ flips some bits. A closed realization keeps this word in the degrees of freedom that caused the disturbance and adds it to the display modulo two. The repairer never has access to those degrees of freedom afterward. Allow correlations among faults at different dates. Their law is specified in advance and independent of the controller's decisions. The controller has no additional evidence about the faults. First take a classical permutation at each date,

$$
(A_t,E_t)=U_t(A_{t-1}, E_{t-1}\oplus N_t),\qquad E_0=0 .
$$

At fixed $S$ there is a bijection

$$
(A_0,N_1,\ldots,N_n)\ \longleftrightarrow\
(A_n,E_1,\ldots,E_n).
$$

To invert, take $(A_n,E_n)$ through $U_n^{-1}$, subtract $E_{n-1}$ by the same binary addition and continue backwards. The error sequence is an analyst's variable. The controller has no free archive of it. Thus

$$
H(A_n\mid S)-H(A_0\mid S)
= H(N_{1:n}\mid A_0,S)-H(E_{1:n}\mid A_n,S).
\tag{5}
$$

For independent flips with probability $p$ independent also of $A_0,S$, let the expected fraction of residual errors across the $kn$ positions be at most $\theta\le1/2$. Subadditivity and concavity of $h_2$ give

$$
\log_2 D-H(A_0\mid S)\ge kn[h_2(p)-h_2(\theta)].
\tag{6}
$$

This lower bound can be vacuous. With $k=6,n=1000,p=0.01,\theta=0.001$ the right side is 416.31 bits to two decimal places. This is a necessary capacity for a **mean** criterion in the classical model. A demand that *no inspection in a whole run* fail has a separate solution.

### Exact success probability with a quantum controller

Fix $S$. Let the initial auxiliary state have eigenvalues $\lambda_a$ for $1\le a\le D$. It is independent of the classical fault sequence with probabilities $p_{\mathbf v}$ for $\mathbf v=(v_1,\ldots,v_n)$. The controller can use any unitary on display and store in each round, specified in advance, conditional on $S$. It can use its stored information coherently. A successful inspection projects the display onto the one correct computational word. Consider the probability that **all** inspections succeed. A failure ends the test. Any remaining degrees of freedom left free by success belong in $D$. The inspector supplies no usable memory, reset or feedback about the disturbances.

**Claim.** Sort the products $\lambda_a p_{\mathbf v}$ in decreasing order, with multiplicities. If $q_{(j)}$ is the $j$th term, the optimum is

$$
\boxed{P_{\rm all}^{*}=\sum_{j=1}^D q_{(j)}.}
\tag{7}
$$

This finite rank bound has a causal implementation. The optimization grants arbitrary control complexity and a different operation at each date. Equation (7) remains an upper bound if the controller must arise from a single local autonomous dynamics with a counted clock.

**Upper bound.** Along the branch on which all earlier inspections succeeded, the display is zero in error coordinates and the new flip word takes it to $|v\rangle$. Define $K_{t,v}=\langle 0|U_t|v\rangle$ acting on $A$. Since $U_t$ is unitary,

$$
\sum_v K_{t,v}K_{t,v}^\dagger=I_D .
$$

For initial eigenvector $|a\rangle$ the conditional probability of a fully correct run on history $\mathbf v$ is

$$
w_{a,\mathbf v}=\left\|K_{n,v_n}\cdots K_{1,v_1}|a\rangle\right\|^2\le1 .
$$

Sum first over the orthonormal input vectors, producing the identity. Sum over $v_1$ next, obtaining the identity again. Repeat to the end and take the trace. Thus $\sum_{a,\mathbf v}w_{a,\mathbf v}=D$. Allocating weight at most one per entry, with total $D$, gives (7) as an upper bound on $\sum\lambda_a p_{\mathbf v}w_{a,\mathbf v}$. This uses classical flips and actual tests at the specified dates. It does not assign a joint history to unmeasured quantum observables.

**Attainment without seeing future faults.** Select any $D$ highest-weight pairs $(a,\mathbf v)$. At date $t$ there are at most $D$ distinct prefixes $(a,v_1,\ldots,v_t)$ of these pairs. Give them distinct auxiliary labels, starting with the actual eigenbasis labels at date zero. For each prefix, map its old label and current fault word to its new label and the zero display. Distinct prefixes give distinct input pairs and distinct output pairs. Match remaining inputs and outputs arbitrarily to complete a permutation. Do this at every date. All selected paths pass, including those sharing prefixes. No operation consults a future fault. The proof covers ties and zero-probability paths. Producing the permutations economically is a separate problem.

**Relation to earlier work.** The mass of the most likely strings is the finite, zero-distortion coding idea in [U401](../evidence/sources/U.md#u401). Here one must deliver every intermediate answer and allow mixed auxiliary states and coherent control. Work on error information and erasure [U254](../evidence/sources/U.md#u254), [U405](../evidence/sources/U.md#u405) addresses the cost of reuse. A different repeated-channel problem counts the bath and a fixed controller against arbitrary adaptive users [U402](../evidence/sources/U.md#u402). Our test grants the answer, fixes a finite horizon and allows scheduled permutations. No asymptotic or energetic conclusion from those works is needed in the proof.

### Numbers, first formation and ways out

For $B$ initially blank bits, $D=2^B$ and only one eigenvalue is nonzero. For $0<p<1/2$, rank strings by increasing number $j$ of flips. There are $\binom{kn}{j}$ strings of probability $p^j(1-p)^{kn-j}$ each. Include only the needed number of strings from the last class. We use integers with common denominator $100^{kn}$ for $p=0.01$.

| Rounds protecting six bits | Smallest $B$ for 99% | Success at $B-1$ | Success at $B$ | Bits if a first write to random cells is also required |
|---:|---:|---:|---:|---:|
| 1 | 3 | 97.0010% | 99.8636% | 9 |
| 10 | 15 | 98.5786% | 99.5025% | 21 |
| 100 | 82 | 98.6801% | 99.1527% | 88 |
| 1,000 | **600** | **98.9869%** | **99.0166%** | **606** |

A perfectly reliable run of 1,000 rounds needs 6,000 blank bits if every pattern has positive probability. With only six blank bits the best chance of 1,000 entirely correct rounds is about $1.0594\times10^{-26}$. These figures concern one controller with unrestricted access to the six bits. Requiring three isolated repairers with independent stores may cost more.

* **Charge for the first write.** If the $k$ cells start independently uniform, insert an additional initial step with a uniform unknown error relative to the intended first word. This duplicates every ranked probability $2^k$ times and divides its mass by $2^k$. With $B\ge k$ bits the result is exactly the old success probability with $B-k$ blanks. With $B<k$ it is at most $2^{B-k}$. A correct first entry therefore adds exactly six bits in the table. These six account for the raw data. They exclude identifying or assembling displays and establishing the lamp convention.
* **Remove the prepared store.** A maximally mixed independent $A$ gives $P_{\rm all}^{*}=\max_{\mathbf v}p_{\mathbf v}$ at every dimension. Initially random data with a required first write reduce this by another $2^{-k}$. An arbitrary search for bodies inside each of several independent regions also leaves their local replies independent before selection. The balanced-alternative bound of [note 29](29-loop-records.md) still applies to those replies. A common constraint on the ensemble, searches across regions or choice of a favorable date require a new calculation. The proof does not exclude spontaneous order in an interacting equilibrium.
* **Remove the loss of access.** Let the same fault carrier return before the test and apply the same controlled flips again. Every fault cancels with zero extra storage. Even without a return, if one hidden word causes the identical fault at every date, storing one word suffices for perfect repair. Independent faults introduce new uncertainty each time. For $p=0$ the update requires no recurring clean bits. At $p=1/2$ the $2^{kn}$ fault histories are equiprobable and the optimum with $B$ blanks is $\min(1,2^{B-kn})$.
* **Change the acceptance test.** A majority reading, success only at the last date, postselection on favorable noise or a freely reset memory changes the model. Allowing defects inside a macroscopic correct reading increases the dimension of the success subspace. Equation (7) uses a one-dimensional visible success and counts all spare dimensions separately.

**Where could an arrow enter?** To run a successful correction backwards one starts with the used memory and the corresponding disturbance carriers in the required correlations. Drawing independent disturbances again is a different experiment. Postulating fresh independent inputs and losing the old ones already specifies a temporal boundary condition. The bound describes what that assumption buys and costs. It cannot explain its cosmological origin. Bits of capacity alone do not measure heat. See [U400](../evidence/sources/U.md#u400) and the cosmological assumptions in [note 24](24-expansion-repair.md).

## 5. Can an observer in the gap actually read the changes? · E2 and E3

The classical theorem assumes a complete transcript. To test its operational meaning, replace one outward and return flight with a two-level quantum carrier. This is a separate single-display experiment. It uses quantum theory and the Born rule as inputs. We have no right to suppose an undisturbed classical copy of each quantum crossing. A two-time comparison can itself be the target of a measurement, as in the different construction in [U403](../evidence/sources/U.md#u403).

Use independent fair bits $K,F,\Delta$ in one trial. At the display, perform the first addition of $K$ and encode the carrier as $H^F|K\rangle$, where $H$ is the Hadamard gate. The choice $F$ stays at the display. The four states are the eigenstates of the Pauli operators $X,Z$. Here $X,Y,Z$ denote Pauli matrices only in this section. The far end applies $J^\Delta$, where $J=XZ=-iY$. This exchanges the two labels in either basis up to phase. Undo the basis choice at return. Adding the returning bit to the display completes the desired update for each classical input. No claim is made about preserving a coherent superposition of all display histories.

An intervening instrument starts independently of the inputs and has no earlier record or side channel. It applies any outward isometry $V$ from the carrier to a carrier and probe, retaining any ancillary system. On random calibration trials check the outward carrier in its correct preparation basis just before the far operation. The instrument does not know in advance which trials will be checked. Let the mean failure be at most $\epsilon$. On the other trials allow an arbitrary joint decision on the probe and the returning carrier before it reaches the display. How well can this instrument infer the change?

$$
\boxed{P_{\rm guess}^*(\Delta)
=\frac{1+\sqrt{1-[\max(0,1-4\epsilon)]^2}}{2}.}
\tag{8}
$$

**Proof.** Use a reference and the state $|\Omega\rangle=(I\otimes V)(|00\rangle+|11\rangle)/\sqrt2$. For $i=X,Y,Z$, set

$$
C_i=\tfrac12\operatorname{Tr}\big[iV^\dagger(i\otimes I)V\big]
=\langle\Omega|i^T\otimes i\otimes I|\Omega\rangle .
$$

In this formula $i$ indexes a matrix. Preparing either eigenstate of the matrix with equal probability gives mean failure $(1-C_i)/2$, by expanding the eigenstate projectors $(I\pm i)/2$. Thus $C_X+C_Z\ge2-4\epsilon$. The commuting sign operators $X^T\otimes X$ and $Z^T\otimes Z$ have product $Y^T\otimes Y$. For signs $a,b$, $ab\ge a+b-1$, so $C_Y\ge1-4\epsilon$. Compare complementary-basis tests in [U404](../evidence/sources/U.md#u404).

The outward input averaged over $K,F$ is $I/2$. The two possible return states for carrier and probe therefore have purifications $|\Omega\rangle$ and $(Y^T\otimes Y\otimes I)|\Omega\rangle$. The reference operation does not affect the reduced state. Their overlap is $C_Y$. Half the trace norm of the difference of the pure projectors is $\sqrt{1-|C_Y|^2}$ by diagonalizing on their span. Discarding the reference cannot increase this distance. For equal priors the optimal binary success is one half plus half the trace distance, obtained by projecting onto the positive eigenspace of the state difference. This proves the upper bound.

**Attainment.** For $0\le\epsilon\le1/4$, take

$$
V|\psi\rangle=\sqrt{1-2\epsilon}\,|\psi\rangle|0\rangle+
\sqrt{2\epsilon}\,Z|\psi\rangle|1\rangle .
$$

An outward check in the $Z$ basis never fails. An $X$ check fails with probability $2\epsilon$. On return apply $Z$ to the carrier controlled by probe value one. Since $ZJ=-JZ$, the carrier factors out as $J^\Delta|\psi\rangle$ and the probe has amplitudes $\sqrt{1-2\epsilon},(-1)^\Delta\sqrt{2\epsilon}$. Measure it in the $X$ basis. This attains (8) and leaves the final carrier exactly right. For larger budgets use the $1/4$ strategy.

| Allowed outward error | Best chance of reading the change | Final carrier error in the construction |
|---:|---:|---:|
| 0 | 50% | 0 |
| 1% | 64% | 0 |
| 5% | 80% | 0 |
| 25% | 100% | 0 |

**Discriminating prediction · E5.** Compare outward calibration with checking only the endpoints. The latter allows perfect inference with no final error. A reproducible score above 64% under the specified 1% outward constraint would contradict the joint circuit assumptions and quantum bound. A fixed known basis removes the obstruction because a probe can store a basis label without disturbing the corresponding eigenstate. Reuse of a correlated probe or evidence of the basis elsewhere also changes the test. A physical trial would require independent setting choices, checks for extra degrees of freedom and a prespecified statistical rule. No trial was run. Equation (8) concerns a single comparison. It supplies neither a general quantum counterpart to (1) nor an explanation of a unique outcome.

## 6. What survives across the eight questions?

Compare the proposed origin by recycling with a rival in which a boundary of the history already supplies correlations, motion and usable memory. The rival can have ordinary local interactions as well. A disconnected script tests the further claim that passive agreement proves such interactions took place.

| Direction | What the exchange law achieves | What survives the challenge |
|---|---|---|
| Physical structure and dimensions | Every complete cut imposes a communication constraint for a growing body of evidence. | A prearranged tape can bypass fresh communication using prior correlation. The model supplies the line, sites and clock. It selects no physical dimension or gravitational law. |
| Time | Recurrent contacts provide ticks, paired readings and an exact ordering of changes. | The reversed six-cell example hides orientation in the absolute labels. The law and a balanced preparation admit both directions. Independent lost faults specify an additional boundary. |
| Quantum observation | A calibrated two-level exchange makes intermediate access testable. Coherent storage cannot exceed (7) under its specific inspections. | Familiar quantum mechanics gives both results. A unique outcome, the probability rule and a passive log of quantum histories remain unexplained. |
| Consciousness | The model isolates a physical ability to use dated evidence. | A circuit with no assigned experience has the same ability. No prediction links this capacity to phenomenal awareness. |
| Self and memory | One material carrier can successively encode many accurate records. | Continuity of a carrier can conserve an error exactly. Copies with independent physical identity can have identical histories. Neither fact settles personal identity. |
| Limits of a local observer | A single sample, a complete crossing log and a log with one known reading have different predictive power. | Established correlations and a known bias can calibrate a reader. No access to an additional spatial dimension is required. |
| Causation and agency | Changing a new entry changes all the outputs in the coupled example. The disconnected rival fails this intervention. | Ordinary dynamics with a prepared source also passes. A chosen perturbation gives no account of how an agent can select an action or of free will. |
| Ontology | One can describe the example as a complete set of constraints or as an evolving state. | These descriptions assign identical probabilities to all tests given the same history measure. Neither selects why this history is experienced. |

**Mathematical judgment · E2.** A snapshot that carries no information is compatible with repeated replacement. Under (1) a history of transmissions that conceals even the changes is impossible in the exact binary case with no residual common information at each date. Equation (7) excludes cost-free sustained recovery from independent lost faults in finite memory at a fixed nontrivial target reliability. The claim follows since each path has probability at most $\max(p,1-p)^{kn}$ for $0<p<1$ and $D$ is fixed. A return of the same disturbance invalidates that premise.

**Physical judgment · E3 and E6.** Reversible circuits allow the transfers. They grant distinguishable stable states, clocked contacts and logical operations without deriving a Hamiltonian, binding, energy scales, the relativistic light cone or cosmic expansion. Information is measured in bits, separation in links, duration in ticks. The controlled cases address logical possibility. The chosen rates and wheel patterns are illustrative and carry no estimate of cosmic frequency. The explicit model fails to establish agreement from unrelated displays. The stronger proposal that reuse alone supplies matter, shared history and an arrow loses support. Other reversible laws with ordered sectors or genuinely different boundary measures remain live.

**Empirical judgment · E5.** A useful check would randomize the entering symbol locally, leave separate displays initially free of the new value, compare the same device with its coupling disabled, and measure outward and return disturbances separately. Compare defects that can return with equally frequent defects that cannot. Include unsuccessful formation attempts and missed inspections. Existing observations in this project lack that joint control and do not test these predictions. No new E1 claim or priority claim is made.

**Philosophical judgment · E7.** A common past means more than the ability to reconstruct a string consistently. It includes why these bits refer to the same physical events and why their supporting evidence is oriented the same way in different bodies. The change log alone can leave both questions unsettled.

**Next decisive test.** Remove the specified sites, wheel and ready lamps simultaneously. In a reversible ensemble of changing connections, let the same encounter that binds material generate the alternative to be recorded. Identify bodies by local persistence alone before reading any answers. Ask whether a locally recognizable departure of the error carriers predicts durable agreement under an independent variation of the encounter. Count return paths, the reverse encounters and failures to form bodies in the same measure. Compare with a model having the same binding and local lifetimes but no transfer of the alternative. If inward and outward runs are equally good once every resource is included, even successful self-assembly will have failed to select a common arrow.

## 7. Checks and scope of the evidence · E4

Run `python experiments/reuse_records.py` with Python 3.11 or newer and assertions enabled. Compare the [saved values](../experiments/reuse_records.json). Use `python tools/reuse_records_figure.py` for the diagram and the [project procedure](../REPRODUCING.md) for independent checks and replay.

* The program reverses every trajectory from 2,048 one-bit home states on four links, including both signs and all lamp and display defects. It checks the entering-symbol intervention on all 32 ready inputs, then verifies exact return and the permitted readings for 512 full circuits with two-bit windows. It counts report opportunities over whole periods at three scales.
* It enumerates the 64 different carrier sequences for six binary dates and both possible histories per sequence. Repeated values at consecutive crossings are stored once. It tests all binary rotation classes through length six. The verifier counts the classes via rotations and reflections independently.
* With working lamps, a fixed positive sign and a free three-position wheel of two-bit words, all 16,384 states are grouped by what one, two or three participating displays can see over a circuit. The verifier counts views and compatible views from independent degrees of freedom.
* The bias calculation pairs complementary paths. The verifier instead sums a binomial tail with half the ties and computes conditional log loss. Integer fault counts give the exact threshold, including partial classes. The verifier propagates individual and aggregate masses by recurrence with 70 decimal digits and checks both neighboring capacities.
* On three rounds with four possible faults per round the program completes the causal prefix assignments into full permutations, inverts the count by checking distinct outputs on all 256 inputs, and finds four fully successful paths. A second example uses initial eigenvalues $(3,1)/4$ and fault probabilities $(7,1,3,5)/16$ for $00,01,10,11$. All 576 pairs of two-bit permutations give a maximum of $36/64$. The verifier tests the weight sum on a coherent controller using exact rational rotations.
* Four input states and both possible changes are propagated through the probe with 65-digit decimal arithmetic. The verifier checks against (8). There are no random seeds, fitted rates, imported observations, external datasets or new experimental results. The examples check implementation and limiting cases. The general claims rest on the proofs and their premises.
