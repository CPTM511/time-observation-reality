# When can a universe rewrite a shared past?

**Research note 11 · 25 December 2026 · v0.2.0-alpha.11**

[Foundations study](https://github.com/CPTM511/time-observation-reality/issues/6) · [Charter](../paper/charter-v1.md) · [Program](../experiments/record_window.py) · [Results](../experiments/record_window.json) · [Assessment](../STATUS.md)

**Candidate · E6.** The persistent facts in a universe are collective properties of ordered matter. The changes that sustain that order also determine which places interact. Returning degrees of freedom act as clocks. A growing region of readable evidence could give separated observers one direction of recording even if the whole law is invariant under reversal.

**A consequence that could defeat it.** The same matter must be stable enough to agree and mobile enough to register an event independent of its old answer. A clock that occasionally finds the right agreement by chance would fail this test. So would an order that no local event can rewrite on the available time scale.

**Verdict.** We find a cost on both sides of the proposal and a narrow way through. In a finite closed model every reader can have a reliable, intervention-sensitive record of the same temporal side during **98.02%** of clock positions. Earlier and later count equally. Hiding the clock makes the side impossible to infer from all the displayed signs and the current source. The apparently rich history recycles just **two independent values**.

A separate theorem bounds writing time without assuming a lattice, a distance, thermal equilibrium or independent readers. Protecting agreement by making divided answers extremely rare can make recording a new event extremely slow. The closed example comes close to the classical bound. It reveals how much the source, ordering and clock contribute.

![A mobile register rewrites 100 displays. Clock positions with evidence of the earlier and later source occur equally often. The record is stable for many more ticks than a single update takes.](../figures/record-window.svg)

## 1. The two obstacles · E2

[Note 10](10-moving-relations.md) found near-total influence and extremely poor late recovery in the same system. It left open a finite interval after a signal arrives and before it becomes hard to recover. Here the test applies to **any fixed lag**. First count how likely the proposed final record is. Then ask whether a bounded change can reach it from a board that did not know the answer.

### Setup

There are $N$ fixed two-outcome readers. Each returns zero or one. They may live on an evolving graph and may share correlations. Physically separate readers must be justified by the model. In the quantum version the readouts are fixed mutually commuting projections. Let $K$ count ones. All clocks, controllers, message carriers and unobserved variables belong to the state. A step $U$ is a permutation or a finite-dimensional unitary preserving a reference law $\rho$. In the quantum case $U\rho U^\dagger=\rho$.

A fair input $Y$ selects the state's conditional preparations $\sigma_0,\sigma_1$. Use $\sigma=(\sigma_0+\sigma_1)/2$. Initially the distribution of $K$ is the same for both values. The law of motion is the same in both runs. A control depending on the input must be part of the state. We ask for mean error $\varepsilon$ across the $N$ readers after $T$ steps. Averages include both values of $Y$. The experiment can also describe a naturally occurring signal already independent of the displays.

The reference need not be uniform. Report both its assumptions and the cost of departing from it. We use the relative entropy $D(\sigma\Vert\rho)$ in bits or a density bound $\sigma\le\lambda\rho$. A classical selection of a fraction $f$ of the reference has $\lambda=1/f$. The cost of preparing the medium itself is separate. A comparison against a very ordered reference can hide this expense.

### Test A. Is there enough order to read?

Pick an integer $0\le a<N/2$. Let $V$ be the two tails $K\le a$ or $K\ge N-a$. Outside them at least $a+1$ readers must be wrong whatever the answer. Thus the final probability of $V$ is at least

$$
p_* = 1-\frac{N\varepsilon}{a+1}.
$$

Write $d_2(u\Vert v)=u\log_2(u/v)+(1-u)\log_2[(1-u)/(1-v)]$, with the usual limiting conventions. If $p_*>\rho(V)$, then

$$
D(\sigma\Vert\rho)\ge d_2(p_*\Vert\rho(V)).
$$

Apply the same evolution to both states and measure membership in $V$. Relative entropy cannot increase under this test. The reference is invariant and the binary divergence is increasing in its first argument above the second. With a density bound one also needs $\lambda\rho(V)\ge p_*$. No spatial independence enters the proof.

### Test B. Can the order change?

Assume an elementary step changes the count $K$ by at most $b\ge1$. In quantum language $\Pi_j U\Pi_k=0$ if $|j-k|>b$, where $\Pi_j$ projects onto count $j$. A moving reference frame or a change of decoding that flips many displayed answers at once must be counted in $b$. A parallel circuit can have large $b$ even when each gate is local.

Put $m=N-2a$. The following score rises from zero to one as the old answer gives way to the other.

$$
g(k)=\frac1m\sum_{j=a+1}^{N-a}\mathbf 1_{k\ge j},\qquad
B=\{a+1-b\le K\le N-a+b-1\},\qquad q=\rho(B).
$$

Intersect $B$ with the allowed counts. It includes the counts that can change the score in one step. Define

$$
\Delta=\frac12-\frac{N\varepsilon}{N-a},\qquad
c_{\rm cl}=\min(1,b/m),\qquad c_{\rm qm}=\min(1,2b/m).
$$

For $\Delta>0$ we obtain a necessary condition for a new record,

$$
\boxed{\Delta\ \le\ T\,c\,\lambda\,q.}
$$

Use the appropriate $c$ above. Every step, including an idle one, counts. These are necessary bounds. A board can have abundant intermediate states and still lack any coupling to the source. A zero $q$ precludes such an update at finite density ratio. The inequality applies equally to the inverse evolution with the corresponding fresh input. It assigns no direction to time.

**Proof.** Use $g(K)$ as a randomized guess, reporting one with that probability. For $Y=0$ its error at count $k$ is at most $k/(N-a)$. For $Y=1$ the reflected inequality holds. Its final advantage over chance is at least $\Delta$. Its initial advantage is zero. Writing $G=g(K)$ and $G_t=U^{-t}GU^t$, we have

$$
\Delta\le \tfrac12\operatorname{tr}[(\sigma_1-\sigma_0)(G_T-G)] .
$$

For a permutation, $|g(K_1)-g(K_0)|\le c_{\rm cl}\mathbf 1_B$ by the step limit.

For a unitary, consider the threshold projector $P_j=\mathbf 1_{K\ge j}$. The difference $U^\dagger P_jU-P_j$ vanishes on all input vectors with count below $j-b$ or at least $j+b$. Those subspaces cannot cross the threshold. By Hermiticity it is supported on the remaining band $B_j$. The difference of two projections has norm at most one, so the difference lies between $-B_j$ and $B_j$ in operator order, using the band symbol also for its projection. Each count occurs in at most $\min(m,2b)$ such bands. Summing gives

$$
-c_{\rm qm}B\le J=U^\dagger GU-G\le c_{\rm qm}B .
$$

In both cases the absolute signed gain at step $t$ is at most $c\,\operatorname{tr}(U^t\sigma U^{-t}B)\le c\lambda q$. This follows by bounding the two conditional expectations separately and then averaging. Telescoping proves the assertion. We did not measure the intervening counts in the quantum system.

### Can an exceptional preparation evade the bound?

There is also an average information cost when a worst-case density ratio is uninformative. Put $A=G_T-G$. The operator $|A|$ is a valid binary measurement effect since $0\le G_t\le I$. The signed gain implies $\operatorname{tr}(\sigma |A|)\ge\Delta$. For classical dynamics the triangle inequality and stationarity give $\operatorname{tr}(\rho |A|)\le Tc_{\rm cl}q$.

For quantum dynamics, the one-step support and norm bound give $J^2\le c_{\rm qm}^2 B$. The seminorm $\|X\|_\rho=(\operatorname{tr}\rho X^\dagger X)^{1/2}$ obeys the triangle inequality by writing it as the Hilbert–Schmidt norm of $X\sqrt\rho$. Therefore

$$
\operatorname{tr}(\rho |A|)\le\|A\|_\rho
\le\sum_{t=0}^{T-1}\|U^{-t}JU^t\|_\rho
\le Tc_{\rm qm}\sqrt q .
$$

Use $v=Tc_{\rm cl}q$ or $Tc_{\rm qm}\sqrt q$, respectively. For $v<\Delta$, data processing under the measurement with effect $|A|$ gives

$$
D(\sigma\Vert\rho)\ge d_2(\Delta\Vert v).
$$

The measurement is a mathematical witness. The readers need no access to it. If $q$ is exponentially small in $N$, $T$ is polynomial and $\Delta$ stays positive, even the quantum bound requires relative entropy of order at least $N$. The bounds concern resources relative to a stipulated stationary reference, without any general conversion to energy.

### Repeated writing with an internal clock

In a stationary classical history, mark disjoint writing intervals of bounded duration by a translation-invariant rule. Count each presentation once. Assume the distribution at a typical marked start satisfies the fair-input and independence hypotheses and achieves the mean error at its own marked end. Intervals may touch at an endpoint but may not use the same step. If $\nu$ is the mean number of starts per step, then

$$
\boxed{\nu\Delta\le c_{\rm cl} q .}
$$

Each interval contributes at least $\Delta$ in expected absolute score variation, by the same initial and final guessing argument. Sum the variations over disjoint intervals starting in a long window. The expected total is bounded by window length plus the maximum interval duration, multiplied by $c_{\rm cl}q$. Divide by window length and take the limit. This counts independent-of-display presentations. Statistical independence from earlier presentations is a stronger requirement.

This formulation permits an internal starting signal and a stopping rule. Initial independence must still hold **after** the selection. Searching for a successful endpoint without accounting for elapsed time or reporting many overlapping intervals as different messages would lose the bound.


## 2. How strong can either obstruction be? · E2 and E4

Take 100 readers, $a=25$, $b=1$, and target 95% mean accuracy. Then $p_*=21/26$ and $\Delta=13/30$.

* **Independent fair reference.** The two tails have probability $2^{-99}\sum_{k=0}^{25}\binom{100}{k}$, approximately $5.6363\times10^{-7}$. Test A costs at least 16.06 bits relative to this reference. It is only a lower bound.
* **Two strongly ordered populations.** Mix with equal weights a board with independent one-probability 0.01 and its inversion. Any pair agrees with probability 98.02% in this static mixture. The numerical match to the clock example below is coincidental. The two probabilities refer to different events. Now the band between counts 25 and 75 inclusive has weight

$$
q=100^{-100}\sum_{k=25}^{75}\binom{100}{k}99^k
\ \simeq\ 1.17546\times10^{-27}.
$$

At $\lambda=1$, the classical time lower bound is about $1.84\times10^{28}$ steps. The unitary lower bound is about $9.22\times10^{27}$ steps. These are necessary conditions, with no guarantee of writing even then. The time unit is a change of at most one count. The particular numbers have no cosmological calibration.

The second example need not have disconnected states. Give each displayed string of weight $k$ exactly $99^k+99^{100-k}$ equally weighted microscopic states. The displayed law is exactly the mixture. Traverse the strings in cyclic reflected binary Gray order, visiting every hidden label of one string before moving to the next. The order exists by prefixing zero to a list and one to its reverse, starting with the one-bit list. Successive strings, including the last and first, differ by one bit. The resulting permutation is one connected cycle and still faces the bound. This construction uses substantial hidden storage.

The two tests do not exhaust the possible distributions. A law with enough stationary weight at both ordered and divided outcomes could pass both. The next construction uses that possibility.

## 3. A closed universe that actually writes a public bit · E2

### Geometry and the primitive interaction

Start with $N\ge3$ labelled binary displays. Require pair comparisons to determine all relative signs **after losing any one comparison**, with the fewest edges in a simple undirected graph. This strengthens the minimum used in note 10. Every vertex needs degree at least two, hence there must be at least $N$ edges. A cycle suffices. At equality the connected graph has degree two everywhere and is a single cycle. No coordinates, pairings or physical dimension have been given. The new redundancy requirement selects a one-dimensional geometry. It does not recover three-dimensional space.

Add one mobile bit $H$, a marked home edge, a route around the cycle and a phase counter. Home and route can be chosen uniformly once. They explicitly break symmetry within a realization. Label displays $X_1,\ldots,X_N$ in route order from home. A contact visits site $i$. Send its old display on as the next mobile bit. Preserve the comparison between the incoming bit and the old display as the comparison between the two neighbouring displays just behind the contact. These two demands force

$$
H'=X_i,\qquad X'_i=X_{i-1}\oplus H\oplus X_i,\qquad X_0=X_N.
$$

Here $X_{i-1}$ has its current value at the moment of contact. Only one display changes. The inverse restores $X_i$ from $H'$ and the incoming bit from $X'_i\oplus X_{i-1}\oplus H'$. This law supplies a minimal interaction between model variables. No measured force law has been derived.

Write $A=X_N$ and $B_0=H$ just before a full sweep. The first visited display changes by $Q=A\oplus B_0$. If the preceding display changed by $Q$, its old value is now in the mobile bit. The next display therefore also changes by $Q$. Induction gives

$$
X_i^{\rm out}=X_i^{\rm in}\oplus A\oplus B_0,\qquad
X_N^{\rm out}=B_0,\qquad H^{\rm out}=A .
$$

The sweep exchanges the common orientation and the mobile bit while preserving all display differences at its end. Two sweeps restore everything. This rule needs no fresh blank at every contact. It needs the comparisons to have suitable values.

### A clock made part of the system

Let $W\ge0$ be the number of idle steps at home and $P=W+N$ the period of the phase counter. The counter $r$ takes values $0,\ldots,P-1$. In the positive traversal each step increments $r$ modulo $P$. At $r<W$ it does nothing else. At $r\ge W$ it performs contact $i=r-W+1$ before the increment. Denote this permutation by $F$. Home comprises the **cuts** $0,\ldots,W$ including the one just before departure.

To remove a preferred traversal, include a fair conserved velocity $s\in\{-1,1\}$ and advance the rest by $F^s$. Reversing $s$ conjugates this evolution to its inverse. This explicit pairing does not by itself explain why any system would choose one direction. The counter, mobile degree of freedom, route and speed are physical assumptions. There is no fresh proposal tape, external schedule or chosen first instant. The phase needs $P$ distinguishable states. We still assume discrete succession and a perfect clock, without deriving a thermodynamic clock or a duration in seconds.

Define a stationary ensemble by giving each phase equal probability. At phase zero let all displays equal one fair bit $A$, independent of the fair mobile bit $B_0$. At phase $r$ take the image of that four-state law under $F^r$. The exchange of $A$ and $B_0$ after one revolution makes this invariant under both traversals. Phase zero is a convenient section of closed orbits. The restriction to four states per phase is severe. Relative to counting all $2^{N+1}$ sign assignments at each phase its cost is $N-1$ bits. With equal weights on all signs the rule still changes every answer when the input flips, yet only the last display reliably identifies that input. The other $N-1$ readers are individually at chance.

### A test using both sides of the same cut

Take $P$ even. Fix the lag $L=P/2$ before checking a single sign. At the reference cut and at both offsets $\pm L$, require the mobile bit to be at home. At the reference cut each reader uses only its own sign. Require all readers to identify the mobile bit at one offset perfectly, to be at chance at the other offset and to satisfy a response test. Vary the bit at either offset, holding the rest there fixed. Follow the reversible rule back to the reference cut along that interval. Every display must respond to the informative source and none to the other. Both input assignments at a home cut lie in the stationary support. This compares possible histories. A reverse calculation on a history is no demonstration of physical influence into the past.

For $s=+1$ the complete result is

| Reference phase | Earlier source | Later source | Test result |
|---|---|---|---|
| $0\le r\le W-L$ | Previous home visit, value $A$ | Same visit, value $B_0$ | Each display records the earlier value |
| $L\le r\le W$ | Same visit, value $B_0$ | Next visit, value $A$ | Each display records the later value |
| Other phases | At least one of the three cuts is away from home | | Excluded and counted in the denominator |

Indeed, the two offsets have the same phase modulo $P$. For $r<L$ that phase is $r+L$ and is at home precisely when $r\le W-L$. For $r\ge L$ it is $r-L$. With one full sweep between visits the exchange formula proves both the accuracy and the response requirement. With only idle steps there is no response. For $s=-1$ the columns exchange. Once phase and velocity are supplied the test has a definite result. Across all cuts, the qualifying fraction is

$$
f_{\rm either}=\frac{2\max(0,W-L+1)}{P}.
$$

Exactly half of it favours each temporal side. Conditioning on the successful set uses only clock position. We do not choose a lag or a side separately for each reader. These are conditional accuracies over the four assignments. A wrong-side source can still happen to equal the informative one on a single trial.

**The crucial failure.** Every successful position has exactly the same present distribution of all displayed signs and the mobile bit. It consists of two independent fair values. Even an observer with every such value, but without phase and velocity, succeeds at identifying the favoured side with probability only $1/2$. Pooled over these positions a single display predicts either specified offset with probability $3/4$. A phase signal distributed to every site would change the experiment and would need its own physical explanation. The same conditional distinction is available to a researcher who knows the clock. It has yet to be made locally available to the readers.

## 4. How close does the construction come to the bound? · E2 and E4

In half the assignments no display changes. In the other half the sweep crosses each intermediate count exactly once per turn. Thus for $b=1$, $0<a<N/2$,

$$
q=\frac{m+1}{2P},\qquad c_{\rm cl}=1/m.
$$

For the positive traversal select the late home cuts $L\le r\le W$. Use the mobile bit at that cut as the input. The earlier half-turn contains only waiting and the later one writes the input to the whole board. This is an input-centred use of the same two intervals. Work in the invariant positive-velocity sector, or include the reflected cuts for negative velocity. The selected fraction is $f_+=f_{\rm either}/2$, the input is independent of the current displays and $\lambda=1/f_+$ when $f_+>0$. Test B at zero error requires

$$
T\ge\frac{m f_+}{2q}=\frac{m}{m+1}(W-L+1).
$$

For $N=100$, $a=25$, $W=9,900$, the minimum is 4,805 integer steps. The actual fixed test lag is 5,000. As $W/N$ and $m$ grow the ratio of the lower bound to the tested lag approaches one.

| Waiting steps | Lag | All displays record one side | Earlier side | Later side | Presentations per 10,000 steps |
|---:|---:|---:|---:|---:|---:|
| 0 | 50 | 0% | 0% | 0% | 100 |
| 100 | 100 | 1% | 0.5% | 0.5% | 50 |
| 300 | 200 | 50.5% | 25.25% | 25.25% | 25 |
| 900 | 500 | 80.2% | 40.1% | 40.1% | 10 |
| 1,900 | 1,000 | 90.1% | 45.05% | 45.05% | 5 |
| 9,900 | 5,000 | 98.02% | 49.01% | 49.01% | 1 |

Presentations count a sweep once, from departure to arrival. The two starting bits are independent at every departure in the stationary ensemble. The presentation rate $1/P$ nearly attains the repeated bound $(m+1)/(mP)$. The fractional gap relative to the achieved rate is $1/m$. Increasing the wait improves coverage by reusing a single event for more cuts. It reduces the rate of presentations. At zero wait a full sweep still writes perfectly, though the chosen symmetric lag test has no qualifying position.


## 5. Attempts to falsify the rescue · E2 and E4

**Remove the collective order.** More generally, at home take $A=X_N$ and $B_0=H$ independent and fair. Put independent disagreement probability $p$ on the $N-1$ edges from site 1 to site $N$ along the open route. This is consistent from one home visit to the next because the differences are unchanged. They are sampled once, without fresh noise between visits. At a qualifying cut reader $i$ has the informative value masked by the parity of $N-i$ disagreements. For $0\le p\le1/2$ its accuracy is

$$
\frac{1+(1-2p)^{N-i}}2,\qquad
\Pr(\text{all correct})=(1-p)^{N-1}.
$$

At $i=N$ the empty parity is zero, including when $p=1/2$. The all-correct event requires every open-route comparison to be zero. With $N=100$ and $p=0.01$ the worst reader succeeds about 56.77% of the time and all succeed together about 36.97% of the time. At $p=0.001$ those figures become 91.01% and 90.57%. An error near the end can be shared by many readers. A fixed positive $p$ defeats high accuracy at great distance. The entropy deficit per phase is $(N-1)[1-h_2(p)]$ bits, where $h_2$ is binary entropy.

**Remove writing.** Keep the same phase counter, freeze a common answer on the displays and place an independent fair value in the mobile register. This gives the same single-cut sign statistics at home. Across the interval nothing responds to a change of that register. It fails the intervention test. A stronger rival prepares the same ordered board and an ordinary reversible device at a boundary, samples a uniform phase and advances the same circuit. It gives exactly the same entire law and the same responses. No measurement in the model singles out a law of whole histories over that preparation. Removing the physical ring but retaining an ordered list and a controller also reproduces the update algebra. The physical distances need independent evidence.

**Count genuinely new information.** The observed home values alternate $A,B_0,A,B_0,\ldots$. Their joint entropy saturates at two bits. After seeing both, the next presentation is completely predictable. A high fraction of readable frames does not imply a rich past. At fixed phase, route and velocity a deterministic system with $M$ possible starting microstates cannot supply more than $\log_2 M$ bits of joint entropy in any transcript. For $d$ independent fair events recoverable from that state with errors $e_i$, the chain rule and binary error bound give $\sum_i [1-h_2(e_i)]\le\log_2 M$. This inequality follows by bounding the remaining entropy of each event by the entropy of its error indicator.

**Add a reservoir.** With $u$ extra slots at home, rotate the returning mobile value and those slots after every sweep. On a perfectly ordered board this maps the home register list

$$
(A,B_0,C_1,\ldots,C_u)\longmapsto (B_0,C_1,\ldots,C_u,A)
$$

for $u\ge1$. Given independent fair slots, any $u+2$ successive outgoing values are independent, then repeat exactly. The added operation requires an explicit local store and routing at home. It restores a finite supply by putting that information into the system. Moreover the old board now returns in the **last slot**, so the next mobile bit need no longer reveal it. Reusing the two-value directional score for this altered detector would be invalid. No claim of indefinite novelty survives.

**Question what a clock explains.** Doubling the dwell time can nearly double the number of favourable cuts without adding an event. Uniform sampling by presentations gives no such gain. In the base example erasing the phase and velocity from the readout removes every clue to the favoured side from the simultaneous board and source. This identifies an additional physical task for an observer. How does it acquire an orientation from local evidence without already owning a time reference?

## 6. Checks, precedents and limits

### Reproducible tests · E4 and E5

The [calculation](../experiments/record_window.py) uses exact integer and rational arithmetic. For $N=3,\ldots,8$ it uses waits $N\bmod 2$, $N$, $3N$ and $7N$, giving 24 cases. It checks 107,616 phase and sign states in the positive traversal, their inverse steps and the return after two laps. Across 1,992 ordered states it checks stationarity, both offsets, changes of the source alone and the hidden-side prediction. Phase counts do not exclude failures from the denominator. Larger examples use the formulas. The [verifier](../tools/verify.py) independently reconstructs the frequencies and tests the count bound. The [saved values](../experiments/record_window.json) also include the queue census through a selected example with 12 total bits. Displayed decimals are rounded.

An implementation of this gate law can be challenged by fixing the route, starting at a home cut and varying only the mobile input. The full-sweep prediction is inversion of **every** output relative to the paired run. With the same old comparisons, the relative display pattern must be unchanged. A different result invalidates the implementation or algebra. A physical counterexample to the bound would require independent evidence of the step size, stationary measure, preparation cost, input independence and choice of readers. Faster propagation alone could reflect simultaneous updates or an uncounted controller.

### How close are the precedents?

* [Hamazaki, U157](../evidence/sources/U.md#u157) relates macroscopic transition speeds to gradients of observables on graphs. [Rakovszky and colleagues, U158](../evidence/sources/U.md#u158) relate low-weight separating regions to quantum channel mixing. [Artymowicz, Ragone and Scalet, U159](../evidence/sources/U.md#u159) investigate slow quasi-local Gibbs sampling under phase coexistence. This study asks for a fresh binary answer at a given lag, with an explicit selection cost. It does not require convergence to the reference distribution.
* [Lee and Khitrin, U160](../evidence/sources/U.md#u160) model a wave of spin flips in an irradiated Ising chain. [Lee, Adams and Khitrin, U161](../evidence/sources/U.md#u161) report amplification in four nuclear spins. Those experiments test a different driven mechanism. They supply no observation of the clock fractions calculated here.
* [Erker and colleagues, T45](../evidence/sources/T.md#t45) incorporate a physical clock and its resources. Our counter is an ideal reversible phase variable, with no work or heat model of a clock that issues readable ticks. [Wolpert and Kipper, U137](../evidence/sources/U.md#u137) separate time-symmetric memory from records with a temporal preference. [Müller-Hermes and Reeb, U125](../evidence/sources/U.md#u125) supply the relative entropy monotonicity used in section 1.
* The combination of the two record tests, the disjoint-interval rate, the clock construction and the removal controls is the contribution under review. No priority or independent replication is claimed.

**Physical scope · E3.** The count bound is exact in its finite classical and unitary domains. It permits coherence and uses commuting final observables, without assuming intermediate measurement or a tensor factor for each region. The explicit gate example is classical. Its permutation extension to a quantum basis can copy distinguishable values, with no cloning of arbitrary quantum states. There is no derivation of a Born probability, definite outcome, entropy gradient, Hamiltonian, energy scale, continuum causal cone, cosmic clock or three-dimensional spatial geometry. The model assumes a bounded count change per tick and supplies no universal conversion from ticks to proper time. No new E1 measurements enter the study.

## 7. What survives across the charter?

| Direction | Revised assessment |
|---|---|
| Structure and dimensions | Losing one comparison gives a reason to prefer a cycle over a tree under the stated minimization. A home and route remain supplied. Independent tests must separate physical distance from a controller's list. |
| Time | A recurring internal degree of freedom can separate two sides for public records without a first instant. Its hidden phase and the reversal partner prevent an inference of one universal arrow. |
| Quantum observation | Restricted unitary transitions face a record-writing bound. A classical distribution of agreeing outcomes supplies no mechanism selecting a single outcome. |
| Consciousness | Neither the protected board nor the reader score predicts experience. A proposed bridge would need an independent observable and a test against an ordinary detector. |
| Self and memory | Long-lived readable states can recycle very few events. A model of a continuing self must distinguish new learning from repeatedly inspecting one trace. |
| Local and extended access | Even all displayed signs and the mobile value fail to identify the favoured side here. Access to phase and velocity is a separate resource. |
| Causation and agency | A controlled change of the source affects every display. The direction of an intervention, the capacity to choose it and the interpretation of inverse histories remain separate. |
| Ontology and this history | An ordinary preparation gives the same physical predictions. The stationary construction does not pick a unique history or explain why one experience occurs. |

**Three judgments.** At the level of mathematical form there is a checkable relation between stability, time and writing. Within a restricted mechanism an autonomous carrier can supply real, shared finite records. The stronger explanation fails to derive the ordered medium, the local knowledge of direction or a growing supply of new events. A common ontology is still an open philosophical proposal (E7).

**Next test · E6.** Remove the shared phase reference and the privileged home. Can an autonomous relation law generate separated subsystems that each identify the same temporal side from their own records, learn several independent events and remain reliable under perturbations? Charge the complete system for the information already present, the time spent waiting and the number of parallel changes. A successful result must distinguish the account from a specially prepared boundary and a preloaded sequence. A longer pause cannot answer the question.
