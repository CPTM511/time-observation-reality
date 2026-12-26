# Can matter remember an event without choosing a direction of time?

**Research note 25 · 26 December 2026 · v0.2.0-alpha.25**

[Charter](../paper/charter-v1.md) · [Open question](https://github.com/CPTM511/time-observation-reality/issues/6) · [Model and tests](../experiments/reversible_archive.py) · [Saved results](../experiments/reversible_archive.json) · [Assessment](../STATUS.md)

**Candidate foundation · E6.** Suppose a universe consists of reversible encounters between moving and bound degrees of freedom. Each encounter can bind material, change an internal relation or release material into a signal. Regions would be distinguished by how far an intervention can travel. Recurrent exchanges would supply local clocks. A sufficiently stable pattern could use its own past to control later encounters. If the same dynamics also produced shared growing records, it might explain why distant observers have a common temporal orientation.

**What would defeat it?** Grant the candidate a spatial line, an update order and stable interaction sites. Strengthen binding while keeping the cost of a loaded signal fixed. If that protects a body but destroys access to its history, the proposed link between stability and memory fails. If one and the same spontaneous structure can recover incoming and outgoing sequences equally well, the mere existence of an ordered record cannot select a temporal sign. The strongest alternative is that a pre-existing division of the world into information channels, and a bias in how the channels were prepared, supply the apparent unity.

[Note 23](23-ordered-memory.md) found temporary order records in a neutral gas. [Note 24](24-expansion-repair.md) allowed a device to repair them with a prescribed supply of modes. Here we derive the loss, response and release rates together in a different closed model. No source, observer or low-entropy starting slice is marked in the equilibrium law. We state separately when we condition on a particular input, select a location, add a readout or prescribe external cooling.

![One observed block determines two different sequences. The mean bond lifetime grows by orders of magnitude while the effective duration of a local order signal stays below 16.5 ticks.](../figures/reversible-archive.svg)

**Three results.** The most stable material in the comparison is nearly insensitive to order *as a source of readable evidence*, even though reversing two arrivals changes every final microscopic state in the paired test. A whole group can retain an exact sequence that no single site can recover. In the base model, the same group determines a sequence of future departures. A modified interaction can read a protected relation while other records change. It still requires a physical reference, and it does not choose a direction of time.

## 1. A universe of exchanges

### Primitives and assumptions

Use an infinite line of identical sites. A stationary slot holds a vacancy $0$ or a bound pair $s=(r,z)$ of colors in $\mathbb Z_3$. We call $r$ the anchor because it survives a loaded encounter and $z$ the variable that encounter can change. At every tick a flight slot arrives, interacts and advances one site to the right. It contains one of the following.

| State | Meaning | Energy |
|---|---|---:|
| $I$ | No carrier | $0$ |
| $C$ | Active empty carrier | $E+B$ |
| $H_{ab}$ | Active carrier loaded with pair $(a,b)$ | $E$ |

The vacant stationary slot has energy zero and an occupied one has energy $-B$, with $E>0$ and $B\ge0$. The carrier gains $B$ on capture and loses it on release. A negative energy is measured relative to an empty slot. This is a lattice binding model with a finite level structure. There is no potential well in continuous space, no derived inertia and no derivation of the stationary slots. A tick and a lattice spacing are given. All speeds are measured relative to that frame.

**One collision table.** An idle flight or two vacancies have no effect. The remaining alternatives are

$$
(0,H_{ab})\ \longleftrightarrow\ ((a,b),C),\qquad
((r,z),H_{ab})\ \longmapsto\ ((r,R_{ab}(z)),H_{ab}),
\tag{1}
$$

where $R_{aa}(z)=z$ and $R_{ab}(z)=2a-z\pmod 3$ for $a\ne b$. The latter fixes color $a$ and exchanges the other two. Thus any simultaneous renaming of all three colors gives the same physics. No numerical ordering of colors is needed. The distinction between first and second entries in a pair is supplied. The two appearances of zero in the notation are distinguished by type. A site can be vacant or hold a pair such as $(0,0)$.

Each local map is an involution preserving energy, carrier number and total occupied slots. Together with streaming it is a bijection. A passive material label can travel with each occupied slot. At full encounters exchange the two labels, retaining the color transformation (1). This reversible extension lets the original occupant leave while a relation persists. It is an explicit transfer rule. It does not show that a molecule can rebuild its own substrate. Without these labels the question of material identity is underdetermined.

**Direction audit.** One stream has a preferred propagation direction. Write a tick as $U=SG$ for collision $G$ then shift $S$. Spatial reflection $J$ commutes with $G$ and takes $S$ to $S^{-1}$. On the chosen cut $R=SJ$ satisfies $R^2=1$ and $RUR=U^{-1}$. This reverses the evolution together with a reflection. If ordinary velocity reversal without reflecting space is wanted, adjoin a mirrored, independent stream with its own stationary slots and let $J$ exchange the two streams. The same algebra applies. This doubling assumes a second sector and gives no interaction between the sectors. The calculations below use one stream. Selecting a propagation direction already grants considerable structure.

### Stationary histories without a designated writer

Use the Gibbs product law at inverse temperature $\beta=1/(k_B T)$. On each finite set the weights are proportional to the product of its local Boltzmann factors. Introduce

$$
m=e^{\beta B},\quad f=\frac{9m}{1+9m},\quad u=1-f,\quad
D=1+9e^{-\beta E}+e^{-\beta(E+B)} .
$$

A stationary slot is full with probability $f$ and vacant with probability $u$. On the moving line the probabilities of idle, empty and loaded are

$$
v=1/D,\qquad c=e^{-\beta(E+B)}/D,\qquad h=9e^{-\beta E}/D .
$$

Write $w=c+h$. Then $c=wu$ and $h=wf$. Conditional on occupancy each pair is uniform among nine possibilities. All probabilities and $m$ are dimensionless.

A gate permutes input pairs of exactly equal joint weight. Consequently both outputs together have the same product distribution. Moving any finite cut across vertices preserves independence on that cut. At a fixed site the incoming sequence is independent and identically distributed in equilibrium. One direct proof exposes the upstream half-line one tick at a time. After each update, the exiting slot is independent of the entire updated upstream half. Induction separates it from later arrivals. The same statement holds conditional on an initial resident chosen independently of the upstream side. On a finite ring this argument is used only before a return can occur.

Selecting an equilibrium history supplies a measure. It imposes no distinguished low-entropy date. The probability law is invariant under the stated reversal. A particular series of incoming signals can nevertheless be extremely atypical. We count that selection below. There is no noise added by an external generator to the closed dynamics.

## 2. One interaction, three different time and distance scales

### An order test that defeats a count of neighboring pairs

For two distinct colors $a,b$, let $A=H_{ab}$, $B'=H_{ba}$. Use the letter B in the words for $B'$ and reserve the symbol $B$ in energy formulas for binding. Compare

$$
W_0={\tt AABAAB},\qquad W_1={\tt ABAAAB}.
$$

Only the second and third arrivals exchange places. Both words start with A, end with B, contain four A and two B, and have the same directed pair counts, two AA, two AB and one BA. The search over even lengths 2, 4 and 6 found 0, 0 and 12 ordered tests with the endpoint and neighbor conditions, an adjacent interior exchange, identity for the first word and a nonzero translation for the second.

For a full resident a sequence of six reflections with centers $k_i$ adds $2\sum_{i=1}^6(-1)^i k_i$ to $z$. This follows by composing $z\mapsto 2k_i-z$ successively. In the two cases the shift is zero or $4(b-a)=b-a$ modulo three. Put $d=b-a\ne0$. Thus

$$
(r,z)\mapsto(r,z)\quad\hbox{or}\quad (r,z+d).
\tag{2}
$$

For an initially empty site, A deposits $(a,b)$ instead of reflecting a pair. Its effective starting value for (2) is $2a-b=a-d$, since the first reflection would take that value to $b$. The final pair is $(a,a-d)$ for $W_0$ and $(a,a)$ for $W_1$. Equality of the two local colors distinguishes the orders without knowing the names. All six original waves can have left. This is an order record created at an ordinary vacancy. In the complete world a vacancy itself has a history.

### Changing the state and learning the order

Choose the order fairly and independently of the site. Observe the entire final resident after the six arrivals with no later disturbance. Write $V$ for the total variation distance between the two laws, so optimal success is $(1+V)/2$. Define $S$ using a different experiment. Fix the same initial site, send each order in a separate history and ask whether the equality indicator changes. Average over the equilibrium initial site.

**Proposition · E2.** At fixed distinct $a,b$, and also if the ordered names are randomized independently of the order,

$$
V=u,\qquad S=u+\frac{2f}{3},\qquad
P(\text{microscopic state changes between histories})=1 .
\tag{3}
$$

Indeed the initially full component is uniform and both transformations (2) are permutations. It contributes exactly zero to the difference of laws. The initially vacant component gives disjoint final supports under the two words. Its contribution is $u$. Equality attains this distance because $W_1$ yields equality on vacancy and $W_0$ does not. For every fixed full input the two results differ, and exactly two of three initial values of $z$ switch equality. Every initially vacant input switches it. This proves (3).

The distinction matters to an observer living in a single history. With a uniformly occupied starting pair, even perfect knowledge of the final pair gives **zero information** about the order. A comparison of two counterfactual histories still detects a change every time. This claim concerns the specified local variables. A retained copy of the starting pair, a wider block or outgoing carriers changes the information available.

**Physical consequence.** Release the result of the vacancy test with one $C$. On the next site an equal loaded pair acts trivially and an unequal one reflects the target. Over all six choices of ordered names and all nine full target pairs, the two orders give different target states in 36 of 54 trials and different equality indicators in 24. Changing the order can therefore affect other material after the initial waves leave. The target is matched across trials. In an uncontrolled uniform target ensemble the two target distributions are again identical.

**Removal control.** Disable the reflection but keep capture, release and all energies. The entire history of occupancies, binding times and physical motion is unchanged for the same initial occupations. Every one of the 60 paired single-site tests now gives the same final state for both orders. The control can still deposit sequences across multiple vacancies. It eliminates this one-site mechanism only.

### The binding law fixes the contrast decay

Once a site is occupied, a $C$ releases the bond. Its mean unbroken lifetime in ticks, counting the final encounter, is $\tau_b=1/c$. The mean wait for a vacant site to capture is $1/h$. At an arbitrary equilibrium time capture and release fluxes are equal, $uh=fc$. A particular loaded wave encounters a geometric run of full sites before its first capture, of mean $\ell=f/u$ lattice spacings passed. One may add one to count the terminal encounter. This follows from the independent product cut in front of a wave. It describes the path of the incoming pair up to deposition. Color information can move again later.

After the order test, let fresh equilibrium arrivals act for $t$ ticks. An unequal loaded wave has a uniform first color. Averaging the three reflections makes $z$ uniform for every fixed $r$. A release resets the site to vacancy. The two post-word laws have the same anchor marginal, so either event removes their difference completely. Idle and equal loaded waves leave the difference unchanged. Thus

$$
V_t=u\lambda^t,\qquad
\lambda=v+h/3,\qquad
\tau_o=\sum_{t=0}^{\infty}\frac{V_t}{V_0}
=\frac{1}{c+2h/3}.
\tag{4}
$$

Here $\tau_o$ is an integrated duration of local evidence in ticks. It is not a stopping time for erasure in one trajectory. It assumes an observer without a separate log of the subsequent arrivals. A reader who knows the rotations can undo them.

**Joint identity · E2.** Eliminating the thermal probabilities gives

$$
\boxed{\displaystyle
\frac{\tau_b}{\tau_o}=1+\frac{2\ell}{3}=\frac{S}{V},
\qquad V=\frac{1}{1+\ell}.}
\tag{5}
$$

A single physical rule fixes all four measurements. Longer propagation through occupied material, greater persistence of a bond and weaker local order evidence can occur together. The relation uses the specified gate and equilibrium. It is not a proposed universal constant.

For $e^{\beta E}=90$ the exact values are $\ell=9m$, $\tau_b=99m+1$ and $\tau_o=(99m+1)/(6m+1)$. The change in $m$ here varies binding at fixed temperature and fixed $E$.

| Binding weight $m$ | Sites passed, mean | Bond lifetime | Integrated local order duration | Paired equality switches | Best single-site accuracy |
|---:|---:|---:|---:|---:|---:|
| 1 | 9 | 100 | 14.286 | 70.00% | 55.00% |
| 4 | 36 | 397 | 15.880 | 67.57% | 51.35% |
| 100 | 900 | 9,901 | 16.474 | 66.70% | 50.0555% |
| 10,000 | 90,000 | 990,001 | 16.500 rounded | 66.67% | 50.00056% |

The first row is the zero-binding limit. As $m$ increases without bound, $V$ tends to zero and the normalized duration approaches 16.5 from below. At exactly zero initial contrast a normalized duration would be undefined. Cooling at fixed energies changes both $m$ and $e^{\beta E}$. Section 5 treats that different limit.

## 3. A spontaneous record that also determines what will leave

The one-site result misses a collective memory. Its exact geometry also exposes a limitation of the proposed universe.

### Follow the right objects

In physical space order all resident slots, including vacancies, together with every active moving slot, including $C$. Omit $I$. A moving slot stands just to the left of the resident before a collision and just to the right afterward. Write 1 for occupied and 0 for vacant, keeping those slots in spatial order. **The resulting binary sequence never changes**, up to the choice of origin on a ring.

To prove this, the incoming order is (moving, resident) and the outgoing order is (resident, moving). Rule (1) exchanges their occupancies in the slot description. In spatial order the two exchanges cancel. Idle ticks add nothing. A color can change through two occupied neighbors. At a mixed encounter the colors stay at the same occupied rank. Consequently a vacant rank separates the color dynamics of the two adjacent groups. A perturbation changing colors alone cannot get across it. An intervention changing occupancy, or following a fixed location as different groups pass, poses a different question.

Conditional on a moving slot being active, its occupied probability is $f$, exactly that of a resident. The initial ordered binary sequence is therefore independent Bernoulli with parameter $f$. For a run between vacancies the probability per candidate start of $0\,1^L\,0$ is $u^2 f^L$. Given a left vacancy the number of successive occupied ranks has mean $f/u$. Conditioned on a chosen occupied rank, staying in the same group for the next $d$ ranks to its right has probability $f^d$. Every group is finite almost surely when $u>0$. An infinite line contains arbitrarily long finite runs, which is consistent with this local tail.

This distinction changes the interpretation of assembly. A stationary slot can bind, lose and regain occupants. A group can move across an instrument. Yet the partition into communicating groups was already present in the ordered occupations. Stable **group membership by rank** is inherited here. No self-assembly of that partition has been shown.

### A cut through the collisions

Follow one moving slot across successive sites and inspect each resident immediately after passage. This is a staggered set of readings, not a simultaneous spatial photograph. Label successive active rays through the region by their order of arrival. An idle ray does nothing. Let $S_i^k$ be the state at site $i$ after active row $k$, and $P_i^k$ the pulse on that row just before site $i$. One application of (1) gives $S_i^k,P_{i+1}^k$ from $S_i^{k-1},P_i^k$. Denote occupation by $o$. Then

$$
o(S_i^k)=o(P_i^k)=o(S_{i-1}^{k-1}),\qquad
o(P_{i+1}^k)=o(S_i^{k-1}).
\tag{6}
$$

A vacancy advances one site per active row. The rule is an equal-capacity carrier shift for occupation, with noncommuting changes in the colors. On any finite such cut the resident states have the product law. One can start with the left-edge slot and the independent resident inputs just ahead of it and expose successive outputs using the local product property. The same argument works in the reverse direction.

There is a sufficient way to obtain the same residents at a common physical time. For sites $0,\ldots,L+1$, require the next $L+1$ successive flight slots to be idle. When the selected wave reaches the far end, no later active slot has changed the near end. This sufficient condition costs $v^{L+1}$ at an unconditioned section. We do not silently identify staggered access with simultaneous access. Even a simultaneous distributed record still needs a physical comparison protocol.

### The two-sided theorem

Observe a block of resident states on the cut

$$
0,\ s_1,\ldots,s_L,\ 0,\qquad s_i=(r_i,z_i).
$$

There is no requirement to know its previous contents. At the left edge of the interior take the last $L$ active inputs through site 1, including the current row. At the other end take the next $L$ active outputs from site $L$, starting with the following row. Suppose these rows exist, as they do almost surely for constant $w>0$ on the infinite equilibrium line.

**Proposition · E2.** The block determines both sequences exactly. All these pulses are loaded. In each direction the map from the $9^L$ possible blocks to words of length $L$ is a bijection. Neither the physical waiting gaps nor new independent inputs after the observed row are determined by this claim.

**Incoming sequence.** The right vacancy is the end of a diagonal of vacancies. Tracking (6) back $L$ rows places it at site 1 immediately before the first relevant input. The observed full sites guarantee $L$ loaded inputs there, in order $b_1,\ldots,b_L$. Pulse $b_i$ crosses the already full sites $1,\ldots,i-1$ unchanged and is captured at $i$. It emits $C$. Every later pulse acts on that site before being captured farther to the right. For a pulse $p$ define $F_p(r,z)=(r,R_p(z))$. The final value is

$$
s_i=F_{b_L}\circ\cdots\circ F_{b_{i+1}}(b_i).
\tag{7}
$$

Read $b_L=s_L$ first. For $i=L-1,\ldots,1$ apply the already known reflections in the order $b_L,b_{L-1},\ldots,b_{i+1}$ to $s_i$. Each is its own inverse. This determines all the earlier pulses with no guessed colors.

**Outgoing sequence.** Now follow the left vacancy forward. On the next active row site 0 sends $C$ to site 1 regardless of what entered site 0. It releases $s_1$ and moves the vacancy to site 1. The released pair encounters every remaining full site before leaving. On the following row the advancing vacancy releases the updated second site. In general the future outputs are

$$
o_1=s_1,\qquad o_i=F_{o_{i-1}}\circ\cdots\circ F_{o_1}(s_i).
\tag{8}
$$

Here $o_i$ denotes a pair, distinct from the occupancy function $o(\cdot)$. This triangular map also has a unique inverse. The next $L$ departing pairs follow from what is inside the block. New arrivals control whether and when these steps occur. Their colors cannot overtake the vacancy.

For example the three stored pairs $01,20,11$ give earlier inputs $00,20,11$ and later outputs $01,20,12$. The two lists can differ. Each contains $L\ln 9$ nats conditional on this block geometry in equilibrium. Together they contain only $L\ln 9$ because each list determines the other. Counting both as independently acquired histories would double the information.

**What this means for time.** The same physical state supports a reconstruction of what came in and a prediction of what will leave. Reversing the local encounters with reflected propagation interchanges these tasks. This is no prediction of a freely chosen future input. In particular it gives no way to read a fresh bit before it is transmitted. A common transport direction also need not give a common thermodynamic orientation. Reversal symmetry by itself would still permit a world with two globally aligned sectors of opposite signs. Here the additional obstruction to universal color alignment is the separation into independent finite groups.

### What if there is no designated receiver?

At any specified entrance start with an equilibrium row. The first vacant resident lies at a finite distance almost surely. Send six successive loaded active rays. All six arrive at the already full sites before this vacancy and transform them. The vacancy advances six places, leaving the sequence encoded in the six residents behind it by (7). The first two anchors record equal first colors in $W_0$ and distinct first colors in $W_1$. This survives arbitrary later loaded rows as long as no vacancy passes through those residents. The entire sequence can also be found relative to the first remaining vacancy when it is in view.

For actual equilibrium traffic no experimenter has to generate a test word. Any six preceding loaded arrivals have an archive at the appropriate position. A given entrance sees a six-loaded run with probability $f^6$ in active time. Finding the end and reading the chain requires spatial access. The event that the six pulses are one of the specially matched test words, allowing all names, has the much smaller probability $12(f/9)^6$. We use those words to isolate order experimentally in the model. Typical traffic need not resemble them.

### How far does a common history extend?

There is a direct connection between (5) and (7). At a fixed entrance on the staggered cut let $K$ be the number of full residents up to the first vacancy, excluding the vacancy. The incoming reconstruction uses the right vacancy alone. In equilibrium,

$$
P(K=k)=u f^k,\qquad E[K]=\ell,\qquad
P(K\ge d+j)=f^{d+j}.
\tag{9}
$$

The first reader, given this interval, can reconstruct $K$ consecutive loaded inputs. For a second entrance $d$ sites farther along the same ray, $K\ge d+j$ guarantees that the last $j$ inputs passed both entrances. Indeed each of those pulses passed through the first $d$ already full sites on its way to a later vacancy. Equivalently, the last $K-d$ steps of the first reconstruction use just the suffix of the original block and are exactly the second reconstruction. Thus $f^{d+j}$ is the probability of this particular shared route. It need not exhaust other ways to share evidence.

**Increasing binding can lengthen the collective archive and simultaneously blind a local reader.** In the $m=100$ example the mean full run from an arbitrary entrance is 900. The optimal one-site order test succeeds only about 50.0555% of the time. The two reconstructions in (9) rely on overlapping material. They recover a common history but do not constitute independent copies. They also require access to the end of the run. Those distinctions motivate the next test.

## 4. Can separate structures agree about the same event?

A record distributed over six sites is different from six sites each able to answer the question. The next test sends one pair of alternative histories through a line of possible readers. It concerns a common segment of a path. No branching signal source is assumed or derived.

### A signal that affects everyone can inform nobody

Condition on $n$ consecutive full sites just before the selected six waves. All six waves pass unchanged. Under $W_0$ the full block stays as it was. Under $W_1$ each second color shifts by $d$. Consequently the two microscopic outputs differ at **every** site for **every** initial block. For independent uniform colors the entire final distribution is identical for both orders. Even an observer collecting all $n$ final pairs and knowing $a,b$ has probability $1/2$ of guessing the order. This remains true for arbitrary $n$. The carrier itself, if intercepted, would answer a different question. A local reader with a separately stored initial reference also changes the premise.

Now let the original second colors equal their own anchors. Every site tests equality after the pulses and knows the answer. No shared naming of the colors at readout is required. The initial equality relation rather than a common value of the anchor is doing the work. This convention gives equality for $W_0$. A site initially vacant gives equality for $W_1$. Treating unlike preparations as if they were synchronized instruments would invert one report.

**How can the alignment be generated?** Pass one active vacancy followed by $n$ loaded equal pairs, allowing their colors to vary from pulse to pulse. Equation (6) sends a vacancy down the line. Each equal pair deposits at the next site, leaving earlier sites unchanged. After the sequence, the first $n$ sites are ready for the common order test whatever their original contents. In the equilibrium active stream, the probability per prescribed start for the complete pattern, with either test word and any consistent names, is

$$
u\left(\frac f3\right)^n\,12\left(\frac f9\right)^6.
\tag{10}
$$

Arbitrary waiting between active waves is allowed. To keep these $n$ final answers on the same physical slice a sufficient extra factor is $v^{n-1}$ for an idle tail. There is no spatial propagation shortcut. The farther sites receive each pulse later. On an infinite stream such opportunities can recur for every fixed finite $n$. This does not make the selected alignment typical at large $n$.

**Disconnected rival.** Replay the same order at all prepared sites while drawing the fresh challenge independently. The observers still agree every time. Averaged over the two fresh orders they are jointly right half the time. Once the preparation is held fixed, changing only the middle pair separates live delivery from this rival. Records of the replay alone cannot.

### The minimum bias needed for local reading

There is a sharper price than the example of perfect alignment. Give every site the common choice of $a,b$ for decoding. All $n$ sites are initially full. The preparation law $P$ on the pairs can be correlated but is independent of the order. Let $Q$ be the uniform product law conditional on being full. Limit each decoder to its own final pair. If the average of their optimal success probabilities must reach $(1+\delta)/2$, then

$$
\boxed{\displaystyle
D_{\rm KL}(P\Vert Q)\ \ge\ n J(\delta),\qquad
J(\delta)=\sup_{s\ge0}
\left[s\delta-\ln\frac{e^s+1+e^{-s}}{3}\right].}
\tag{11}
$$

This bound is attainable for fixed known $d$ and is measured in nats of preparation bias. It is not a work requirement. A shared auxiliary record available to the decoders changes the problem.

**Proof.** For fixed anchor let $p$ be the distribution of the second color. Its total variation distance from a cyclic shift is $\max p-\min p$, since the sum of the three absolute adjacent differences is twice the range. Order the three outcomes from most to least probable and assign them values $1,0,-1$. The mean score equals this range. Relative entropy to the uniform distribution is at least the expression in brackets for every $s\ge0$, by nonnegativity of relative entropy to the normalized weights $(e^s,1,e^{-s})$ in that order. Conditional distances average over anchors because the anchor is visible and unchanged. The relative entropy of each anchor marginal contributes a nonnegative extra term. Sum over sites, using the fact that divergence from a product law is at least the sum of marginal divergences. The average local distance is at least $\delta$. Taking the common supremum proves (11).

Take independent sites, uniform anchors and conditional probabilities proportional to the three tilted weights. Write $y=e^s$. For $0\le\delta<1$ solve $(y-y^{-1})/(y+1+y^{-1})=\delta$ to obtain

$$
y=\frac{\delta+\sqrt{4-3\delta^2}}{2(1-\delta)} .
$$

This saturates the estimate. At $\delta=1$ take a point mass for each anchor. For accuracy 75% the cost is about 0.19738 nats per site. At 95% it is about 0.76429. At perfect accuracy it is $\ln 3$ per site. Conditioning every pair on local equality attains this last cost and works even for unknown color names. Conditioning an initially unselected equilibrium region on also being full adds $n\ln(1/f)$.

Shared records are possible in this world. A relay carrying the right perturbation is insufficient by itself. The apparent spontaneous preparation in (10) pays for the aligned state by selecting a rare incoming history. Other preparations are covered by (11) within the stated gate, measurement and independence assumptions.

## 5. Try to save a lasting and accessible past

### A protected relation that responds to a probe

The anchor $r$ survives while $z$ changes. Can one store a real event there? Start at the first vacancy reached by the words in section 2. After two loaded rows the next two anchors are the successive first colors, irrespective of the original second site's contents. At the first encounter the vacancy captures the first pair and emits $C$, making the next site vacant. On the second row the next pair passes the newly full first site and fills the second. Later loaded arrivals preserve both anchors. Hence the relation $r_1=r_2$ holds for $W_0$ and fails for $W_1$. It can retain the order after the one-site contrast of (4) has disappeared.

In the base rule the anchors cannot influence a through-going loaded wave. They will be released at a vacancy, costing the binding. The trade-off is between **access while still bound** and protection against the very interaction that would reveal the record.

**Modified law · E2.** Add one branch to the table. At a full resident only, an equal incoming pair $H_{kk}$ now leaves the entire resident unchanged but emerges as $H_{k'k'}$ with $k'=2r-k$. Unequal loaded pairs still apply (1). This is an involution on a disjoint sector, preserves the same energies and product law and leaves the occupancy histories unchanged. The test orders use only unequal pairs, so the original writing mechanism is retained. A single equal probe crossing both full sites exits with color

$$
k_{\rm out}=k+2(r_2-r_1)\pmod3 .
\tag{12}
$$

It returns to its input color exactly for $W_0$. This comparison does not require common color names with the writer. It **does** require the probe to reach the intended two sites, and somebody or something to retain a reference to its input. With an unrecorded uniform $k$, the observed output is uniform in both cases. The same distinction between physical response and available evidence has returned one level higher. Local renamings at the two sites cancel if the transmission maps consistently transport the colors and the input and output are compared in the same frame. An unknown net permutation on the path can mimic a change. For instance, an independent uniform final permutation makes either answer uniform. The model supplies compatible transport.

This branch is a counterexample to the conjecture that making a classical record perfectly stable under an interaction must make it invisible to that interaction. A read operation can leave orthogonal classical states unchanged. Nothing here copies an unknown quantum state. We do not apply the base decoder (7)–(8) to arbitrary streams under the modified rule without a new proof.

### Can natural cooling supply protected intervals?

First consider the closed stationary model. At positive temperature with finite energies, $c>0$. At any fixed site the probability of uninterrupted binding for $t$ more ticks is $(1-c)^t$. The probability of permanent binding at that site is zero. This says nothing about the longevity of a group moving through different sites, or the impossibility of retrieving an old event from a larger region.

**Separate hypothesis · E2 given independent, changing inputs.** Replace the stationary upstream supply at the entrance by independent draws with inverse temperatures $\beta_j$ and fixed $B,E$. This is an externally specified cooling schedule. The local law is unchanged. Write $h_j,c_j,v_j$ for the corresponding probabilities. An initially bound pair at the entrance survives continuously with probability $\prod_j(1-c_j)$. If the first two sites are full and no $C$ arrives, both remain full. In contrast, normalized one-site order evidence from (4) survives by a factor

$$
\prod_j(1-c_j-2h_j/3).
\tag{13}
$$

The second expression follows by applying the same kernel argument at each step. It concerns the first site. The transmitted field at a downstream site need not be an independent thermal bath.

Take $\beta_j E=s\ln(j+1)$ for $j\ge1$ and $s>0$. Up to bounded factors $h_j$ scales as $(j+1)^{-s}$ and $c_j$ as $(j+1)^{-s(1+B/E)}$. For $B>0$ there is a window

$$
\frac{1}{1+B/E}<s\le1 .
\tag{14}
$$

The sum of the release hazards is finite while the sum of loaded probabilities diverges. The probability of no further release starting sufficiently late tends to one by a union bound. There are infinitely many loaded arrivals almost surely by independence. Equation (13) tends to zero, yet the two anchors on the no-release histories retain their old relation and the modified probe can still inspect it. The two carriers can exchange material labels indefinitely. There is no contradiction with note 24. The protected anchors violate its assumption of continuing independent losses on every potential store.

The same cooling makes writing a **new** anchor history difficult. There are almost surely only finitely many releases at that entrance. After the last one and a new capture, further loaded arrivals can change $z$ but cannot install a different protected anchor. The mechanism permits an old protected comparison alongside new transient responses. It fails to produce an indefinitely growing protected archive at a fixed pair of sites. It also draws infinitely many positive-energy loaded waves. It is no finite cumulative energy solution.

If instead $\beta_j$ grows as a positive power of $j$, as for a fixed gap in the ideal power-law radiation cooling of note 24 sampled at regular proper times, both sums converge. Indeed $\sum_j\exp(-Kj^p)$ converges by the integral test for $p,K>0$. Almost surely only finitely many active inputs then arrive in this particular finite-slot sampling model. Suppressing release by that route suppresses fresh contact as well. A cosmological spectrum, a growing collecting area or changing gaps could alter the arrival law. Neither cooling schedule is derived from this gas.

### Remove the separation imposed by vacant ranks

Give each carrier an extra conserved flag. A fraction $\eta$ of active rays, independently drawn at equilibrium, bypass mixed encounters, keeping both states in place in the slot description. A flagged loaded carrier therefore travels through a vacancy and still acts on occupied sites. Full encounters are unchanged. This modified dynamics is reversible with an extra carrier type. Occupancy need no longer be preserved in spatial rank. The flagged rays can carry a color comparison across any finite number of vacant ranks.

For a direct test compare $H_{00}$ and $H_{10}$ through a vacant site followed by an arbitrary full target. In the base model both deposit at the vacancy, release $C$ and empty the target. No target distinguishes them. A bypass sends both through and changes the final target between cases for six of nine initial pairs. A vacancy-bounded block now fails to determine the next output in general. A flagged carrier can enter from beyond its left vacancy, pass through and exit with a freely varying pair. This is a counterexample even for a block of one occupied site.

For $0<\eta<1$, equilibrium at the first site has release hazard $(1-\eta)c$ while the unequal loaded hazard stays $2h/3$. There is positive probability that a loaded carrier never deposits anywhere because its flag persists. Its unconditional mean distance to deposition is infinite. Equation (5) therefore fails as a relation involving that distance. In particular, neither locality nor reversibility forces the joint identity. A rare unconstrained channel repairs a failure of reach while sacrificing the exact two-sided conclusion. The modified law still has a stationary reversal-symmetric measure. Adding a route for shared information does not select a universal orientation.

## 6. Reproduction, sensitivity and prior work

[Program](../experiments/reversible_archive.py) · [Complete numerical summaries](../experiments/reversible_archive.json) · [Checks from separate formulas](../tools/verify.py) · [Environment and replay](../REPRODUCING.md)

### Exact and synthetic checks · E2 and E4

* **Local rule.** Enumerate all 110 input pairs for the base, passive, protected read and bypass tables. Each is a permutation with an exact inverse preserving both independent energy coefficients. In the base case integer weights for a single input pair are products of resident weights $1,m$ and moving weights $90m,1,m$ for idle, active empty and each loaded state. A ten-state transition matrix propagates the difference of the two order distributions at ticks 0, 1, 8, 16, 32 and 64. Equation (4) checks these values without using that matrix.
* **Two-sided words.** Enumerate every fully occupied interior of lengths 1 to 5, with both boundary vacancies. Test (7) by feeding the recovered word through a leading vacancy. Test (8) by propagating an independent subsequent input through the same geometry. Verify uniqueness separately for the two maps. All 66,429 interiors pass. The numbers whose earlier and later words differ are 0, 54, 660, 6,306 and 58,440 at the five lengths. A single color pair is an especially weak direction test.
* **Unselected surroundings.** Draw 4,096 resident states and 256 consecutive active inputs at each $m=1,4,100$ using the exact integer law and seeds $250000+m$. $I$ rows are skipped because they do not change any state. At row 128 take every nonempty block bounded by vacancies with $L\le128$. Compare the two decoded words with the actual edge traffic on both sides. No word is selected for agreeing with a prediction.
* **Physical ticks.** Use separate periodic rings with 4,096 stationary and 4,096 moving positions for 80 ticks including idle slots, with seeds $251000+m$. Reverse the stream shift and invert every gate. Every original slot is recovered. At $m=1,4,100$ the respective numbers of releases were 2,851, 660 and 28. These checks include moving positions in the rank comparison. They are separate from the active-row trial.
* **Controls.** Exhaust all initial resident states for $n=1,\ldots,4$ and both words with the alignment sequence in section 4, giving 22,220 cases for a representative color choice. In the uniform fully occupied comparison the two histograms of complete final blocks agree exactly. At $n=4$ there are 6,561 initial blocks and 17,496 changes in the 26,244 paired equality tests. With a passive material tag every one of 18 paired-color and order combinations for a full site releases the initial tag, retains the anchor and reverses with its outputs.
* **Protected probe.** For six choices of colors, both words, ten choices of the second initial site after a leading vacancy, two more arbitrary loaded arrivals and three probe colors, (12) gives 29,160 correct comparisons in 29,160 trials. The unchanged probe in the base rule yields 14,580. This tests all the stated settings with the input reference retained. The same trials make no claim of spontaneous routing.

| $m$ | Vacancies on cut | Blocks checked | Pairs decoded in each direction | Different words | Blocks too long | Sites outside the two outermost vacancies |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 390 | 339 | 3,705 | 303 | 0 | 1 |
| 4 | 112 | 107 | 3,636 | 100 | 2 | 7 |
| 100 | 7 | 2 | 46 | 2 | 4 | 495 |

All 448 eligible blocks passed both comparisons. As a further check after the block test, take a second entrance halfway through each block of length at least two, rounding its displacement down. All 416 such comparisons returned the identical suffix in both entry streams and in the reconstruction, covering 3,781 common symbols. These are overlapping records. The strongest binding left very few complete short blocks in a fixed width. **Only two** such blocks at $m=100$ enter this test. These counts check an exact construction, not a statistical estimate of its prevalence in nature. Longer runs are covered by the proof, not by a claim of observing them in this table.

### Where independent evidence stops

Reversible aggregation with energy exchange was studied by [D'Souza and Margolus, U259](../evidence/sources/U.md#u259). The occupancy shift has a direct precedent in the equal-capacity box-ball system of [Croydon and Sasada, Proposition 2.17, U260](../evidence/sources/U.md#u260). Their [work on detailed balance, U261](../evidence/sources/U.md#u261) and [Kari and Taati, U238](../evidence/sources/U.md#u238) give context for invariant measures. Related studies of constrained transport and conserved structures include [U262](../evidence/sources/U.md#u262), [U245](../evidence/sources/U.md#u245) and [U264](../evidence/sources/U.md#u264). Those laws do not imply our color rule.

The distinction between perturbed histories and a readable signal is related to [classical damage spreading, U263](../evidence/sources/U.md#u263), [causal influence, F27](../evidence/sources/F.md#f27) and [records in initially mixed environments, U126](../evidence/sources/U.md#u126). [Mi and colleagues, U156](../evidence/sources/U.md#u156) measured the spread of perturbations using correlation functions in quantum circuits (E1). Their observations do not test (5) or the emergence of matter in this model. The entropy price (11) uses ordinary relative entropy and is distinct from work in a specified cycle such as [U127](../evidence/sources/U.md#u127).

[Wolpert and Kipper, U137](../evidence/sources/U.md#u137) already distinguish systems capable of revealing both temporal sides. [Mlodinow and Brun, T21](../evidence/sources/T.md#t21) discuss robustness and the thermodynamic arrow. A dynamical geometry such as [Arrighi, Dowek and Durbec, U211](../evidence/sources/U.md#u211) changes the fixed-volume premise of this study. We claim no priority for reversible memory, a carrier shift, single-file motion, a thermal measure or sensitivity to order. The particular combinations (5), (7)–(8), (11) and their failures under the modified collisions are proposed for independent review.

### A prospective discriminator · E5

A reversible logic implementation could draw the equilibrium input distribution with measured preparation error. Measure the mean deposition distance and the no-release survival curve first. Predict $V=1/(1+\ell)$ and $\tau_o=\tau_b/(1+2\ell/3)$ without using order data. Then use balanced orders and separately record the paired equality changes and the accuracy of a decoder blind to the starting state. At $m=4$ the base model predicts $S=25/37$, $V=1/37$ and $\tau_o=15.88$ ticks. The passive rule predicts zero paired changes for the single-site comparison despite the same occupancies.

Use separate runs for invasive starting-state inspection. If the probability of an incorrect paired preparation or paired output is calibrated below 0.02, the switch fractions in the two models can shift by at most 0.02 each before sampling error. This bound is sufficient to distinguish the large switch difference. It is too loose to certify the much smaller blind advantage of $1/74$. Measuring that advantage requires tighter calibration and an independent sampling plan. No apparatus, shots or empirical fit are reported here. A successful gate experiment would test this implementation, not establish a cosmological ontology.

## 7. Does the proposed universe explain a common past?

| Charter direction | What the rule explains | Remaining dependency or failure |
|---|---|---|
| Structure and dimensions | One binding energy fixes both the occupied fraction and a typical flight distance. Hidden rank boundaries restrict color influence | The line, stationary sites, a preferred propagation frame and the state space were granted. No dimension or force law for our world follows |
| Time | An event count parametrizes the two exact sequences. Binding and response have different effective durations | Removing idle ticks preserves all color results. The sequence alone fixes neither elapsed time nor a shared arrow |
| Quantum observation | A permutation extends linearly to a unitary on basis states. The calculation concerns the diagonal ensemble | No derivation of quantum probabilities, basis selection or a definite outcome. Coherent probes need a new analysis |
| Consciousness | The response, retention and comparison tests make no premise about experience | They therefore cannot discriminate a conscious subject from a system performing the same transformations |
| Self and memory | Occupants can change while a relation persists. A protected comparison can survive extensive further activity | The rule supplies the persistent slots. No autonomous reconstruction after arbitrary damage, model of self or continuity of experience is established |
| Limits of local access | A single final pair, a block and a probe with a reference give different answers about the same order | The full decoder needs access to the appropriate region. An intrinsic agent that collects, compares and acts on the result has yet to be generated |
| Causation and agency | Interchanging two internal arrivals can change subsequent material behavior with counts and endpoints fixed | The analyst supplies the controlled alternatives. No account of freely generated choices follows |
| Ontology | The underlying rule is reversible and a finite history can equally be specified by consistent local constraints | The two descriptions agree here. No experiment in the study chooses between a complete history and an evolving reality |

**Eliminated.** In this candidate it is false that longer binding guarantees more durable local history, that a change visible in every paired run supplies readable information, or that ordered records suffice to select the past. A vacancy permits genuine writing but also partitions the color dynamics. Protecting the first color and exposing it with a different interaction defeats a blanket claim that stable storage must be inaccessible.

**Still viable.** A reversible universe can have local temporary bonds and exact collective histories without a low-entropy starting slice. Correlated local preparations can let many distant sites respond to one common sequence. Both time orientations remain admissible. The preparations, their spatial availability and the operation used for comparison are part of the explanation. This study gives no reason all distant observers must eventually converge on a common past.

**Three levels of unity.** Equation (5) is a mathematical relation. Equations (1) and (12) are different physical mechanisms in explicitly defined models. Removing one preserves trajectories while changing memory, and adding a bypass changes reach without choosing a time direction. Identifying the survival of a pattern with the existence of a continuing subject would add a philosophical premise (E7). Neither the identity nor the collision mechanism entails it.

**Next decisive comparison · E6.** Test a reversible world in which vacancies or domain boundaries can themselves be created and removed by the binding interaction. A source, a reader and an unused storage region should be different histories of the same matter. Compare regions matched on density, currents and local lifetimes. Can one change a spontaneous event and obtain an increasing number of separately readable records across formerly isolated groups, while older relations survive and the two-sided equality of access fails locally? Compare the reversed histories at the same statistical cost, and a relay which transmits the signal but supplies no prepared readers. If the effect disappears on counting the preparation of the readers or on changing the cut, the candidate still owes an explanation of the common past.

The version remains an interim mathematical study. Independent reproduction, adversarial review of the proofs and a physical test beyond the programmed rule are outstanding.
