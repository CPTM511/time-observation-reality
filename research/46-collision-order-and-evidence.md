# Can three separate bodies tell when an event happened?

**Research note 46 · 1 January 2027 · v0.2.0-alpha.46**

[Figure](../figures/collision-evidence.svg) · [Calculation](../experiments/collision_evidence.py) · [Results](../experiments/collision_evidence.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

A part turns while three objects are meeting. No sender holds a message throughout the encounter. After the objects separate, can each tell whether the turn happened before contact or during it?

**In a reversible model all three can sometimes answer perfectly.** The very same device gives exactly the same final state for a turn before contact and one after contact. It records overlap and can answer a restricted question about order. It cannot orient the movie.

There is a second surprise. At the height of one such encounter all three objects can give the same answer to another question about the intermediate state. **Keeping even one perfect copy of that answer outside the collision destroys all evidence of timing in the remaining system.** With a 99% accurate copy, the best possible timing score there is at most 57.66%. This limit concerns histories distinguished by phase alone. It does not apply when a separate physical clock has already recorded the order.

![One turn can reach three pairs. Keeping an intermediate result can erase the evidence of timing. Most individual changes in the equilibrium gas are poor evidence of a shared record.](../figures/collision-evidence.svg)

## 1. The proposed foundation and its failure test · E6

**Suppose the universe consists of reversible encounters that change where a distinction can be read.** A difference accessible only in a joint state could become readable in each of several separate objects. Perhaps the same changes determine adjacency, stabilize matter and give an internal meaning to the past. Distances would have to follow from how many interactions a change must cross. Recurrent motions might supply clocks. Independent access to compatible alternatives could explain the public part of measurement. Feedback on surviving records might support choices and continuity of a self.

The risky prediction is that the side on which a distinction becomes accessible tells each participant the direction of time. Remove the permanent source used in [note 45](45-writing-and-repair.md). Require the identity of the event, the evidence for its order and the direction of the history to survive separate tests. Reverse the encounters. Try a model with hidden incoming variables that makes no new quantum outcome. If the apparent time direction disappears, mere redistribution of information fails as the foundation for a shared arrow.

The calculation below supplies a discrete move law, quantum mechanics and a probability measure. It assumes no spatial embedding or distinguished first date. It does assume elementary units, three internal alternatives, a notion of adjacency, a choice of allowed operations and a sequence of proposals. It does not explain why a single alternative is experienced or which material structures could experience it.

## 2. A reversible gas with no designated transmitter · E2

Each unit has a coordinate $x_i$ taking values $0,1,2$ with arithmetic modulo three. Its conjugate basis is

$$
 |p\rangle=3^{-1/2}\sum_{x=0}^2 \omega^{px}|x\rangle,\qquad
 \omega=\exp(2\pi i/3).
$$

A turn $R_s^a$ at site $s$ adds $a=\pm1$ to the coordinate and multiplies a momentum state by $\omega^{-a p_s}$. Momentum here means the dimensionless label of a cyclic shift. It is not mechanical momentum in space.

An undirected edge $ij$ carries a polarity $\sigma_{ij}=\pm1$ and an offset $b_{ij}$ in the same three positions. Reversing the written order of the endpoints negates $b_{ij}$ and preserves the polarity. On adding that edge multiply the coordinate wave function by

$$
 \omega^{\sigma_{ij}\mathbf1[x_i-x_j=b_{ij}]} .
 \tag{1}
$$

On deleting the edge apply the inverse phase using its own marks. Each link thus compares only two positions. It stores enough information to undo that comparison. Choosing the unit phase in (1) is an exact coupling assumption. All these link operations commute. Denote their product on a graph by $W_G$. The complete state includes the graph and its marks.

### No selected low-entropy date

For a concrete count take six units. At each tick choose uniformly from fifteen unordered pairs and six sites. A pair proposal toggles its edge. Draw fresh fair polarity and uniform offset independently on creation. A site proposal turns that site with fair sign. No proposal addresses a specified body or carries a universal message.

The stationary distribution has independent edges, present with probability $1/2$, uniform marks on present edges and the maximally mixed six-unit quantum state at every graph. Across a toggle the probability ratio of the marked present state to the absent one is $1/6$, matching the ratio of forward to reverse proposal probabilities. Conditional on the proposal history the quantum operations are unitary. Every inverse sequence has equal stationary path weight including its boundary probabilities. For spinless physical reversal by complex conjugation one can additionally reverse all polarities and momenta. Complex conjugation of the inverse contact operation is then the prescribed reversed contact, and a turn reverses its sign. The uniform mark law has this symmetry.

Random proposals are a specified history measure. The gas does not derive randomness, and discarded marks would need a history or an environment for a deterministic implementation. The clock counts proposals. Every allowed pair can meet, so no metric light cone, energy budget for switching or relativistic completion follows from this construction.

### What can a separate body read?

For any connected component $A$, let $Q_A=\sum_{i\in A}p_i$ modulo three. This is the charge of a simultaneous cyclic shift of all its units. Internal links depend only on differences, and all turns commute with this shift. Thus internal changes, even changes of internal bonds, preserve the total charge of an isolated set. A connected component can split or merge. We track the same constituents explicitly.

A nonzero charge can be distinguished from zero without comparing the signs of different bodies. Local changes of coordinate origins merely change the offsets. Reversing the cyclic convention of an entire body swaps its two nonzero labels. Comparing signed labels across bodies uses a consistent cyclic convention. The transported offsets and the three-position structure are real resources. We assume the ability to measure the charge of a pair locally. A physical reader and its memory have yet to be constructed.

## 3. How a turn leaves three records · E2

Suppose an observed configuration consists of three disjoint pairs $A,B,C$. Follow an excursion in which extra links appear and disappear, no original pair breaks and exactly one turn occurs. End at the first return to the three original pairs. Call the extra graph at the turn $S$. All the creation and deletion phases on other intervals cancel. The entire action on the six units is

$$
 U=W_S^\dagger R_s^a W_S .
 \tag{2}
$$

Neither a programmed inverse pulse at an appointed time nor a particular order of the deletions is required. An excursion with the stated properties is required. We count its frequency below.

Let $L$ be the signed graph Laplacian of $S$, with off-diagonal entries $-\sigma_{ij}$ on edges and diagonal entries equal to the incident signed sums. The exponent $f(x)$ of $W_S$ is quadratic since $\mathbf1[u=0]=1-u^2$ modulo three. Its gradient is $Lx-\beta$, where $\beta_i=\sum_j\sigma_{ij}b_{ij}$. In coordinate space (2) shifts the argument to $x-a e_s$ and contributes the phase difference $f(x-ae_s)-f(x)$. Its linear part is $-a(Le_s)\cdot x$. Consequently

$$
 \Delta p=-a L e_s .
 \tag{3}
$$

The constant phase depends on offsets but cancels in the readout. The support of the change away from $s$ identifies exactly its neighbours at that instant. This is an operational link between a response and adjacency. The endpoints permitted to interact were supplied.

For $s$ in pair $A$, write $b,c$ for the sums of the polarities from that site to pairs $B,C$ respectively. These two sums are unrelated to the offsets in (1). Then

$$
 (\Delta Q_A,\Delta Q_B,\Delta Q_C)=a(-b-c,b,c).
 \tag{4}
$$

There are just three possibilities.

| Condition | Local changes | Consequence |
|---|---|---|
| $b=c\ne0$ | All three equal and nonzero | Each pair can detect the overlap from a known neutral start. |
| $b=c=0$ | All zero | This includes no contact at the site and cancellation of opposite polarities. |
| $b\ne c$ | One zero and two opposite | Two pairs can change while a third sees nothing. |

The number three has a simple origin. A common nonzero change of $k$ charges is compatible with zero total change only when $k$ is a multiple of three. The arithmetic was supplied by the local degrees of freedom. It is no argument for three spatial dimensions.

**The order test.** Compare an early turn before the site has any external link with a turn at $b=c\ne0$. With all three initial pair charges zero, the same yes-or-no question on each outgoing pair distinguishes the two cases exactly. This works for either sign of the turn and for arbitrary offsets. Move the turn instead to after the last link at that site. Both early and late actions on the full material reduce to the very same $R_s^a$. Even a joint quantum measurement on all six units cannot distinguish them for matched $s,a$ and the same incoming state. An extra history of the switches could do so. Thus calling the first comparison a detection of the past would give the device credit for an assumption about the allowed histories.

**Remove the mechanism.** Replace (1) with the identity. The graph, all formation times and every stationary one-time distribution survive. Now all orders leave the same outgoing charge. Alternatively keep (1) but set the turn to zero. Every link operation is undone. Neither the material encounter alone nor the rotation alone suffices.

## 4. Count the opportunities and the resources · E2, E4

### What is hidden in a neutral start?

The stationary quantum state is maximally mixed even conditional on the entire independently drawn move schedule. For any two schedules ending at the same graph and with no access to their histories, every material measurement has the same distribution. This holds for the joint system, including any unobserved internal momenta. On equal priors its order accuracy is exactly $1/2$.

Selecting a neutral sector on each of three independent pairs costs a factor of $1/27$. Each pair still has three internal states in that sector. The conditional result requires no specific pure state, but it does require a local entropy deficit. The selection is made at the beginning, before examining any output. An observer who cannot certify the input has no automatic right to use this preparation. In the stationary gas this is a subensemble, not a claim about what happens at a generic instant.

There is a more general cost when the signal acts as either direction of a shift. Fix one geometry of the comparison and conjugate away any actions common to both hypotheses. On each receiving body suppose the two nontrivial alternatives act by $V_i$ and $V_i^2$, with $V_i^3=I$ up to phase. In (3) the shifts in momentum have exactly this property. For the turning pair, the common rotation can be put before the shifts by commuting them up to a scalar. If it depends on $a$, use a neutral, momentum-diagonal ensemble as above, or require the same baseline state for both signs. The following bound assumes such a common baseline.

For a perfect binary test the support $D_i$ of the baseline local state must be orthogonal to $V_iD_i$ and $V_i^2D_i$. These translates are also orthogonal to each other by cyclicity. Hence $\dim D_i\le d_i/3$ for local dimension $d_i$. A joint state with those marginals is supported on their tensor product, even if correlated. A selection of weight $P$ from the maximally mixed ensemble has $P\rho\le I/d$, where $d$ is the full dimension. Thus

$$
 P\le 3^{-k}
 \tag{5}
$$

for $k$ disjoint receivers. Unused degrees of freedom cancel. This applies to selection of an existing ensemble, not arbitrary preparation by an apparatus. A distinct baseline for each sign, a later announcement of the sign or filtering successes at the end changes the problem.

**Errors.** If the binary test errs with probability at most $\epsilon\le1/2$ on each of the three alternatives, consider their artificial uniform mixture. The Holevo information of its label is at most $\log_2 d_i-S(\rho_i)$. Split the label into the binary question of baseline versus changed and then, conditional on a change, the two signs. The first detector answers the initial question. Its rotation by $V_i$ distinguishes the signs in the second question. The chain rule, data processing and the binary entropy bound for an erroneous guess give at least $\log_2 3-(1+2/3)h_2(\epsilon)$ bits. Separate measurements suffice to bound the two conditional information terms. They need not commute. Subadditivity and $S(\rho)\ge\log_2(Pd)$ now give

$$
 P\le\min\{1,\;3^{-k}2^{5k h_2(\epsilon)/3}\}.
 \tag{6}
$$

Here $h_2$ is binary entropy in bits. See [Preskill, section 10.6.2](https://arxiv.org/pdf/1604.07450) (U378) for the accessible-information bound.

### All lengths of the excursion

There are 15 perfect matchings of the six units, giving $M=15/2^{15}$ at an ordinary tick. Start there. The next move must create an external edge. Until the first return to no external edges, allow any external toggles and exactly one turn. Charge every broken original pair and every extra turn as a failure. This test counts a particular class of spontaneous encounters. More elaborate histories might also be useful.

There are 12 possible extra edges. With $n$ allowed edges let $h^{(n)}_j$ be the probability of hitting the empty set from $j$ occupied edges before any forbidden proposal. With one of the 21 proposals per tick,

$$
 h_0^{(n)}=1,\qquad
 21 h_j^{(n)}= j h_{j-1}^{(n)}+(n-j)h_{j+1}^{(n)}.
 \tag{7}
$$

The last term vanishes at $j=n$. Write $h_j=h^{(12)}_j$. Fix a nonempty set $S$ of size $j$ at the turn and a site $s$. The sum of all allowed approach weights equals $h_j$ by reversing the paths from first arrival at the empty set. The departure sum is independently $h_j$. The fresh marks on present edges are uniform, irrespective of the path. So the mass per ordinary initial tick for this $S,s$ is $Mh_j^2/21$ before averaging the marks. Summing over all sets and sites gives

$$
 \frac{6M}{21}\sum_{j=1}^{12}\binom{12}{j}h_j^2
 =4.22912641089\times10^{-6}\quad\text{(rounded)} .
 \tag{8}
$$

For an explicit count inspect the four potential edges from $s$ to the other pairs. For each vector in $\{-1,0,1\}^4$ with $r$ present edges and each $m=0,\ldots,8$ other edges, use weight $\binom8m 2^{-r} h_{r+m}^2$ and (4), skipping the empty set. Multiply by $6M/21$. When none of the four edges is present, put $u=h_m^{(8)}$. The two sides each have weight $u$ if the site never touches an external link on that side and $h_m-u$ if it does. Their products separate early, late, never and between two visits. Early and late have equal masses.

| What happened at the turning site | Fraction of one-turn returns |
|---|---:|
| No external contact at that site on either side | 62.19485% |
| Turn before its first external contact | 1.44657% |
| Turn after its last external contact | 1.44657% |
| Turn in a gap between contacts | 0.03694% |
| Active links cancel at the turn | 0.10246% |
| Two charges change | 34.56472% |
| All three charges change together | **0.20788%** |

A reader chosen uniformly from the three pairs, in the **neutral** subensemble, sees a nonzero answer on every full change and on two thirds of partial changes. Given that it sees a change, the chance of a change in all three is

$$
 \frac{P_{\rm all}}{P_{\rm all}+(2/3)P_{\rm partial}}=0.00894067788\ldots .
 \tag{9}
$$

The perfect local test in section 3 had a promise about two possible schedules. In this larger population a positive answer is weak evidence that all three changed together. Counting the initial matching, the return and neutrality, three common nonzero records occur about **once per 3.07 billion starting ticks** under this stringent test. This is an ensemble frequency. The reciprocal need not be a waiting time from an arbitrary state. The saved balanced comparison thins the more frequent early case to match the rarer case for a test with equal priors.

### How long can a common record last?

Allow a total probability $\lambda$ of a link proposal per tick, uniform over the 15 links, and $1-\lambda$ for a turn. The stationary measure is unchanged. Keeping the same three isolated pairs for another $T$ ticks requires no toggles. All rotations preserve their charges. At the original rate this survival probability is $(2/7)^T$.

In (7) replace $21$ by $15/\lambda$. Let $c_j$ count size-$j$ sets at a fixed turning site, weighted by the fraction of signs that give three common changes. Then $c_1=0$ and $c_2=2$. There are four ways to choose one edge to each other pair and half the polarity choices work. The full neutral success frequency with the extra holding time is

$$
 Y_T(\lambda)=\frac{M}{27}(1-\lambda)^{T+1}
 \sum_{j=1}^{12}c_j h_j(\lambda)^2 .
$$

Near zero, $h_j=j!(\lambda/15)^j+O(\lambda^{j+2})$. The shortest successful paths delete all links in any order. Further paths need at least two extra moves, and the finite resolvent is analytic there. Thus the sum is $8(\lambda/15)^4+O(\lambda^6)$. At fixed positive distance from zero the survival probability decays exponentially, while $\lambda=4/(T+5)$ already gives a polynomial yield. Any maximizing sequence must approach zero. The leading factor $\lambda^4(1-\lambda)^{T+1}$ is maximized at $4/(T+5)$, so the uniform small-rate expansion bounds the optimum from both sides and gives

$$
 \boxed{\max_\lambda Y_T(\lambda)\sim
 \frac{8M}{27\,15^4}\left(\frac4e\right)^4 T^{-4}.}
 \tag{10}
$$

At $T=100$, choosing $4/105$ gives about $1.118\times10^{-16}$ per initial tick. The exponent counts two links acquired and two released before a shared change can be retained in this class of histories. It need not survive a different valence, several turns, collective link changes, tolerance of replacement or a different definition of time. The original three pairs are particularly fragile.

## 5. Can the same bodies also keep a record of the encounter itself? · E2, E5

### One informative arrangement

Focus on the turning site and one endpoint in each of the other two pairs. At the turn let the only extra edges be their triangle, with all three polarities equal and with offsets summing to zero around the cycle. This last condition means a choice of origins can absorb all offsets. At a fixed turning site there are four triangles, probability $1/4$ of equal polarities and $1/3$ of consistent offsets. Its mass in (8) uses $(4/12)h_3^2$ in place of the sum. Including neutrality gives about $1.07\times10^{-12}$ per initial tick. The triangle is a discriminating case, not a typical encounter.

Take positive polarity and choose aligned origins. The negative case conjugates the phases. The three equality tests in (1) give phase one if all three positions agree or are all different, and $\omega$ if exactly two agree. The first two cases are exactly those with position sum zero. Fourier expansion therefore gives

$$
 W_\triangle=\alpha I+\beta(D+D^\dagger),\qquad
 \alpha=(1+2\omega)/3,\quad\beta=(1-\omega)/3.
 \tag{11}
$$

Here $D$ raises all three endpoint momenta by one. Indeed the right side has eigenvalue $\alpha+2\beta=1$ at zero sum and $\alpha-\beta=\omega$ otherwise. All three amplitudes have squared magnitude $1/3$.

Within each pair use as local coordinates the total charge and the momentum of the endpoint outside the triangle. Only the former changes under $D$. The incoming neutral state can be completely mixed on the latter three spectator coordinates. In this basis the intermediate charge state is

$$
 |\psi\rangle=\alpha|000\rangle+\beta|111\rangle+\beta|222\rangle .
$$

Each pair alone can now give a perfectly correlated, uniformly distributed ternary answer. There was no input labeled by that answer. This is a statement about a compatible measurement, not an assertion that an unobserved value was selected. The equal-position interaction is a simple three-level graph operation. See [Bahramgiri and Beigi](https://arxiv.org/abs/quant-ph/0610267) (U379) for the graph-state formalism. General echo experiments also use a perturbation between a transformation and its inverse, as in [Braumüller and colleagues](https://arxiv.org/abs/2102.11751) (U380).

### A direct intervention on a possible witness

Compare two words with the same edge history. Turn the selected endpoint before its first external link or at the triangle. One can form the opposite edge first so both options are inside the excursion. In the first experiment the turn supplies only a spectator phase for each incoming momentum. In the second it multiplies branch $q$ by $\omega^{-a q}$ in addition. Take $a$ equally likely to be $+1$ or $-1$, independent of the input, with no sign flag available to the reader or the witness. The same removal of the three links completes both experiments. The first returns all charges to zero. The second returns three equal nonzero charges.

Projectively read the charge of just one pair at the triangle, leaving the result outside the rest of the process. The three branches are now an incoherent mixture for all remaining operations. The turn phases no longer affect any remaining probability. All final charges still agree but are uniformly distributed in both experiments. Thus a correct record of the intermediate charge can coexist with complete ignorance of the timing. With no lasting intermediate witness the final timing test was perfect.

This extends the distinction between a coherent state and copies of a mixture in [note 4](04-primitive-changes.md). Here the lost distinction would have been converted into **three locally readable answers about order** by the same spontaneous edge deletions. To compare the two schedules experimentally, the controls, selection of the triangle and isolation of the witness must be the same under both hypotheses. The two order alternatives have equal prior weights in this comparison.

### A bound for any surviving record of the intermediate charge

Let $p$ be the optimal probability of guessing the intermediate charge $q$ from a witness $E$ that will never interact with the system again. Use a nondemolition coupling, which preserves the charge branches while correlating $E$ with them. All other accessible degrees of freedom are grouped into $R$. Both histories have the same branch states and weights and differ only by the phase above. There must be no independent timing tag in $R$. A later interaction with $E$ could erase its record and lies outside the comparison.

Write $\rho$ for the early reduced state on $R$ and $\mathcal D$ for dephasing between its three orthogonal charge branches. Summing all three phase choices removes every off-diagonal block. The during state, averaged only over the two nontrivial phases, is $(3\mathcal D\rho-\rho)/2$. With equal priors, the optimal binary discrimination probability is therefore

$$
 P_{\rm opt}=\tfrac12+\tfrac34 D(\rho,\mathcal D\rho),
 \qquad D(\rho,\sigma)=\tfrac12\|\rho-\sigma\|_1 .
$$

This follows by projecting onto the positive part of the difference. Subsequent common processing cannot improve the optimum. For this **binary** question one hypothesis is a mixture of two phases. It differs from identifying all three phases separately in the [duality games of Bagan and colleagues](https://arxiv.org/pdf/1708.03968#page=3) (U381).

**Claim.** For $1/3\le p\le1$,

$$
 \boxed{P_{\rm opt}\le \tfrac12+\tfrac34 d(p),\qquad
 d(p)=\frac{1-p+\sqrt{(1-p)(1+15p)}}{4}.}
 \tag{12}
$$

**Proof.** Measure $E$ by its optimal guessing measurement in the analysis only. Ignoring its outcome leaves $\rho$ unchanged. Conditional on an outcome let $u$ be the largest of the three posterior probabilities. Averaging $u$ gives $p$. Purifying a conditional state on the reader's side can only increase the trace distance. In the purification the three branch vectors are orthogonal. Let their squared norms be $r_i$. The difference from its dephased version in the normalized branch basis is

$$
 vv^\dagger-\operatorname{diag}(r),\qquad v_i=\sqrt{r_i}.
$$

It has trace zero and at most one positive eigenvalue since it is a rank-one addition to a negative semidefinite matrix. Its trace distance from zero in the above convention equals that positive eigenvalue, or zero for a single occupied branch. For positive eigenvalue $t$, the eigenvector equation gives $\sum_i r_i/(t+r_i)=1$. At fixed $u$ the other two terms are maximal for equal weights $(1-u)/2$ by concavity. The sum decreases with $t$, so this choice also maximizes the root. The positive root of $t^2-(1-u)t/2-u(1-u)=0$ is $d(u)$. Convexity of trace distance and concavity of $d$ give $D(\rho,\mathcal D\rho)\le\mathbb E d(u)\le d(p)$. The endpoint follows by continuity.

The bound is attainable if the reader gets an additional copy of the witness **guess**. Prepare a uniform superposition of branches and, conditional on $q$, attach $\sum_j\sqrt{P(j|q)}|j\rangle_E|j\rangle_F$, with diagonal probability $p$ and off-diagonal probabilities $(1-p)/2$. Only $F$ is accessible. The witness has a diagonal state for each branch. Reading the flag gives the reader the pure conditional problems above in orthogonal sectors. The optimal binary measurement in each attains (12). This construction grants a flag and joint measurement. It is a sharp bound on that larger class of readers.

**Just read a released pair.** In the original charge-preserving marking experiment, let $F_0$ be the early probability of a neutral return under the unchanged inverse contact. The probability for the during case is $(1-F_0)/2$. For a conditional branch distribution $r$, the neutral projection has probability at most $(\sum_i\sqrt{r_i})^2/3$ by the triangle inequality. Here the witness may mark the three branches but the final readout is the original balanced projection on the charge space, tensored with identity on any spectator. Maximizing at fixed $u$, then using concavity as above, gives

$$
 P_{\rm pair}=\frac{1+3F_0}{4}\le
 \frac{3-p+2\sqrt{2p(1-p)}}4 .
 \tag{13}
$$

This is the score of the fixed rule “neutral means early”. Taking detector states with components $\sqrt{P(j|q)}$ in a common basis attains the bound. Measurement in that basis scores $p$. A better witness measurement would contradict (13), whose right side is strictly decreasing above $1/3$. Equation (13) is also the symmetric three-path limit associated with U381, Lemma 1, expressed as a binary decision.

| Best intermediate charge guess | Released pair, fixed rule | Optimal timing with extra access, upper bound |
|---:|---:|---:|
| 33⅓% | 100% | 100% |
| 66⅔% | 91.67% | 92.15% |
| 90% | 73.71% | 74.45% |
| 99% | 57.29% | 57.65% |
| 100% | 50% | 50% |

Values in the table are rounded to the nearest 0.01 percentage point. The equations give the bounds. A single external witness with the stated accuracy suffices. Defining an observer to include that witness changes who has access to the experiment. A perfectly readable early clock, or a contact that alters populations directly, evades the phase-only premise.

## 6. Could the result be entirely classical? · E2, E5

Yes for a substantial part of the evidence. There is a model in which the positions were definite all along.

Give each unit two classical variables, a position $x_i$ and a momentum $p_i$. Initially draw positions independently and uniformly, and momenta from the stated diagonal input distribution. On adding a link shift the two momenta by opposite amounts $\sigma_{ij}(x_i-x_j-b_{ij})$ and its negative. On deletion subtract the shift evaluated at the **current** positions. On a turn change only the position of the selected unit. Every move has an inverse. A turn between creation and deletion gives precisely (3). A turn outside the interval leaves no net shift. A measurement of a group charge reads the sum of the momenta and then translates the measured positions together by a uniformly random amount. This last disturbance is essential.

### Which experiments agree exactly?

For any number of units $n$, define the finite phase-space representation

$$
 W(x,p)=3^{-n}\sum_z\omega^{-p\cdot z}
 \langle x+z/2|\rho|x-z/2\rangle ,
$$

where division by two is modulo three. A momentum-diagonal input has uniform positions independent of its momentum distribution. In a link update the difference $f(x+z/2)-f(x-z/2)$ equals $\nabla f(x)\cdot z$ exactly for a quadratic. This gives the classical shift. A rotation translates $x$. For a charge measurement $v\cdot p=q$ the projective update on both sides of the density matrix gives the unnormalized distribution

$$
 W'(x,p)=\mathbf1[v\cdot p=q]\frac13\sum_{r=0}^2 W(x-rv,p).
$$

To see this, expand both projectors in translations along $v$. The difference of their two exponents produces the charge indicator by Fourier summation. The mean exponent translates $x$ uniformly. These two linear combinations are independent since two is invertible. All the updates preserve nonnegativity. Induction gives the joint probabilities for arbitrary sequences of the stated operations, even when later charge questions depend on previous answers. This is an application of the established odd-dimensional discrete Wigner formalism [Gross](https://arxiv.org/abs/quant-ph/0602001) (U382) and [Catani and Browne](https://arxiv.org/abs/1701.07801) (U383).

In the triangle the common intermediate reading can thus be an old relation between hidden positions. The random disturbance caused by a measurement can erase the timing information. Even observing both effects does not establish that a fact came into existence during the encounter. In both descriptions the later charges genuinely respond to moving the turn. A causal response and the creation of new information are different claims.

### A test beyond the classical imitation

Consider a different experimental arm in which the triangle is stopped before the turn, after any required correction for offsets. This requires isolation without undoing the phases. On each pair measure one of two observables acting as Pauli $X$ or $Y$ on charges 1 and 2 and as $-1$ on charge 0. Keep **every** outcome. These are coherent changes of charge basis outside the preceding set of allowed questions.

Use the [Mermin sum](https://doi.org/10.1103/PhysRevLett.65.1838) (U384), with the convention in [DiCarlo and colleagues](https://arxiv.org/pdf/1004.4324#page=4) (U385),

$$
 \mathcal M=\langle XXX\rangle-\langle XYY\rangle-
 \langle YXY\rangle-\langle YYX\rangle .
$$

Assign six local predetermined signs. Grouping terms by the first party gives two coefficients, one zero and the other $\pm2$. Mixing cannot exceed two in magnitude. In (11) the two charged amplitudes are equal. Their normalized superposition contributes four with weight $2/3$. The neutral branch contributes two with weight $1/3$. The observables are block diagonal, giving $\mathcal M=10/3$. Uniform admixture of the **maximally mixed three-qutrit state** would have $\mathcal M=2/27$ because each local observable has trace $-1$. For a mixture with a source producing **unbiased random readout signs** instead, the latter has zero correlators, and the required ideal fraction is strictly greater than $3/5$.

There is a physical cost. Averaging the nine consistent offset patterns without a reference translates the three amplitudes cyclically with equal weights. They are three orthogonal columns of the unitary on the common-charge subspace. The resulting state is the equal mixture of the three product readings. It gives $\mathcal M=2/3$ with those fixed settings. The link marks can still undo their own phases and yield a perfect timing test. The measurement of $\mathcal M$ needs calibrated relative phases, independent setting choices, no communication after the choices, unbiased trial inclusion, and a physical causal separation or a justified isolation bound. None of these resources has been derived from the gas. No experiment has been run here. An observed violation under those conditions could reject locally predetermined values for this enlarged menu. It could not decide when a single outcome became real.

## 7. What changes for the proposed foundation?

| Direction | What survives | What failed or is missing |
|---|---|---|
| 1. Structure and dimension | Equation (3) reads adjacency from who can respond. Components can appear and separate without a fixed grid. | Possible links and local alternatives are primitive. There is no observed dimension, binding potential, propagation cone or stable species. |
| 2. Time | Separate pairs can record overlap. Repeated reversal of edges can turn phase differences into local reports. | Early and late turns remain indistinguishable. The tick, inverse operations and asymmetry of input selection have to be explained. |
| 3. Measurement and definite outcomes | A public intermediate result and a later public order test compete quantitatively. | All charge transcripts permit a classical rival. A larger test needs extra settings and still leaves the selection of one outcome unresolved. |
| 4. Experience | Every computed success rate is defined without an experience variable. | A model of subjective succession must discriminate itself from systems with the same transcripts. |
| 5. Self and memory | A component charge can persist through internal activity. A lasting record can remove information about order elsewhere. | The original pairs are short lived. Continuity through replacement and an accumulating autobiography remain open. |
| 6. Local access | Each pair can answer a restricted question with no pooled readings or shared phase origin. | It cannot certify that the question applies or that the other pairs acquired the same answer. |
| 7. Causation and agency | Moving one turn changes all three outcomes. Removing its interaction eliminates that response. | No subsystem chooses the move, implements the comparison autonomously or pays for the measurement controls. |
| 8. Ontology | The same physical reports support different accounts of an intermediate fact. | A law selecting histories and explaining why one is experienced is still missing. |

**Verdict.** Redistribution of a distinction can link connectivity, a common record and evidence for temporal overlap in one mathematical operation. A common physical origin of the arrow does not follow. The strongest local success depends on independent material sectors prepared or found in a rare configuration. The very act of protecting one intermediate fact can prevent the protected chronology from forming. The mechanism survives as a conditional account of accessibility. It fails as a sufficient principle for a common past or an ontology of experience.

**Next decisive test.** Could the same dynamics create an internal clock that leaves a stable record of the **order** while a separate record of the **intermediate value** persists? A successful proposal must identify which other physical variable escapes the phase-only bound, where its initial capacity comes from and what happens when it is removed. Test a sequence of at least two encounters with the same separated bodies. Require each to distinguish before from after without being told which alternatives occurred, then include the clock and the reversed sequence in the count. A hidden timing variable supplied by the experimenter is the first rival to try.

## 8. Reproduction and evidence boundaries

The [main program](../experiments/collision_evidence.py) counts all excursion lengths by rational recurrence. It sums signed incident edges and the eight other edge occupancies, compares the entire Fourier intensity distribution with the classical momentum shifts for all $7^3=343$ marked three-site graphs and checks 2,058 signed turns. The seven options on each edge are absence or either polarity with any of three offsets. The tests use integer coefficients of $1,\omega,\omega^2$. The [saved table](../experiments/collision_evidence.json) uses rational masses and rounded decimal values.

The [separate implementation](../tools/verify.py) diagonalizes the killed walk on the $n$-dimensional occupancy cube by its sign characters. A character of weight $k$ has eigenvalue $\lambda(n-2k)/15$. The Green function to the empty graph from a set of size $j$, apart from a common factor, is

$$
 G_j=\sum_{u=0}^j\sum_{v=0}^{n-j}
 \frac{(-1)^u\binom ju\binom{n-j}v}
 {1-\lambda(n-2u-2v)/15}.
$$

Restarting at first arrival gives $h_j=G_j/G_0$. The verifier enumerates all 4,095 nonempty unsigned cross graphs and averages polarities by the number of possible cancellations. It checks the exact masses against the radial method. A separate complex-amplitude calculation varies all 27 incoming endpoint momenta, nine consistent offset assignments and each site and turn. It checks the erasure of timing, averaging over frames, the Mermin sum and the timing bounds. Floating point agreement to $2\times10^{-12}$ is an implementation check. The proofs supply the exact statements.

The contact law, comparison and parameters are exploratory. The results are conditional mathematics (E2), use established quantum mechanics (E3), and include finite computations (E4). The discrimination tests are proposals (E5). The foundation remains conjectural (E6) and its subjective interpretation philosophical (E7). The graph formalism, echoes, complementarity, finite phase-space simulation and Bell inequalities have substantial prior literature. We make no priority claim. There are no new observations, independent external replications or peer reviews here.
