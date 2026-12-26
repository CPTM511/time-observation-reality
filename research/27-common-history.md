# How much history can two parts of a universe share?

**Research note 27 · 27 December 2026 · v0.2.0-alpha.27**

[Illustration](../figures/common-history.svg) · [Exact calculations](../experiments/common_history.py) · [Results](../experiments/common_history.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

Suppose two regions of a universe can each see a perfectly random sequence of changes at a distant location. They agree on every entry. Does the universe keep creating a public past? In the example below, each region also contains the information needed to read a sequence of future changes. One intervention exposes how much of the agreement depended on a relation that was already there.

## 1. A candidate at the scale of the universe · E6

**Conjecture.** The fundamental objects are finite local states, reversible encounters and the constraints that let encounters fit together. The universe occupies a correlated phase of that network. Distances would follow from how much influence and information can pass between regions. Persistent collective patterns would be matter. Repeated changes inside them would provide clocks. An ordered phase might let them keep acquiring the same fresh facts in one direction, thereby selecting a common past.

This proposal could connect the public records of quantum measurements, feedback in agents and continuity of a self through the replacement of matter. Richer access to a history could change what an internal observer knows. We have no rule that turns such access into experience, selects a quantum outcome or infers the number of subjects. Treating the network as all that exists is a further philosophical claim.

**How the proposal could fail.** An ordered phase might give everyone the same sign or the same clock reading while providing too little information for a growing common history. A competing account assigns a spatial relation to a whole reversible history. It could make distant reports agree even when the mechanism fails under an isolated change. To distinguish the accounts, grant the readers enormous resources and ask whether they can each say *when something actually changed*, including the quiet intervals. Compare an ordinary equilibrium, a spatially correlated stationary state, a noisy version, an unknown spatial reference, a local perturbation, removal of propagation and exact reversal.

**Verdict in brief.** A finite classical region that screens off the two sides limits how much independently readable history they can share in one snapshot. The limit survives long-range order if the screening condition holds. A stationary mirror constraint evades it at a calculable cost. With that constraint and a shared spatial convention, two wings can recover every entry. With one unannounced, energy-preserving intervention, their optimal probability of getting an entire 16-entry history right falls to **255/2,048**. The natural rule still gets at least 14 of 16 entries right on each side. This defeats a claim about robust joint history and its direction. It leaves approximate records very much alive.

The [preceding study](26-disjoint-records.md) asked whether a collision could leave two physically separate copies of one relation. Here we change the test. We allow correlated backgrounds, include every scheduled absence, and ask how much of an ordered history two distant regions can recover. We relinquish the previous model of bodies. A reader in this note is an upper bound on what any structure confined to its region could infer.

## 2. What must connect two records? · E2

### A bound that counts false alarms

Take the full accessible classical states $L,R$ of two disjoint regions at one reading time, with joint law $P$. Each side can search its own region, choose a local subsystem, use private randomness and return a label $j$ or abstain. Its rule is fixed before the trial. No messages after the snapshot are free. Include a shared reference that carries information in the states, or condition the whole analysis on its value. Selecting a successful pair with a view of both sides changes this problem.

For finite states remove rows and columns of zero probability and define

$$
C_{\ell r}=\frac{P(\ell,r)}{\sqrt{P_L(\ell)P_R(r)}},
\qquad
K_d=\sum_{i=1}^{d}\sigma_i(C),
\tag{1}
$$

with decreasing singular values padded by zeros. These are the singular values of a conditional expectation operator, including its constant mode [U275](../evidence/sources/U.md#u275). Each is at most one by conditional Jensen. For independent states $K_d=1$. If a variable $S$ with $K$ possible values makes the sides conditionally independent, $P$ is a sum of $K$ product matrices. Diagonal rescaling preserves rank, so $K_d\le\min(d,K)$. The variable can describe a phase or a boundary. Nobody has to be able to read it.

Let the target event have probability $p>0$, with $d$ possible labels of positive conditional weights $w_j$. On a trial with no event an issued report is a false alarm. Write $r$ for the smallest probability of both reporting the right label conditional on each particular target label. Let $q_L,q_R$ be each reader's probability of a valid event and correct label given that it reports, and $Q=\sqrt{q_Lq_R}$. With positive reporting rates,

$$
\boxed{\displaystyle rQ\le \frac{K_d}{(\sum_j\sqrt{w_j})^2}.}
\tag{2}
$$

For equiprobable labels this gives $rQ\le K_d/d$. With $K_d=1$ this recovers the two-reader product case of [note 26, equation (11)](26-disjoint-records.md). A single shared binary phase can increase this upper bound by at most a factor of two if it screens off everything else. Treating one phase as a source of arbitrarily many independent facts would be an extra assumption.

**Proof.** Write $a_j,b_j$ for the unconditional probabilities of reporting $j$, $a,b$ for their respective sums, and $s_j$ for the probability of a joint report of $j$ *and* a valid target with that label. Omit unused labels in the following sums. The case $r=0$ is immediate. First,

$$
\sum_j\frac{s_j}{\sqrt{a_j b_j}}
\le \sum_j\frac{P(\text{both report }j)}{\sqrt{a_j b_j}}
\le K_d .
\tag{3}
$$

For a deterministic readout, the normalized indicators on the left have disjoint supports and unit norm in the probability inner product. Write their Euclidean columns as $\sqrt{P_L(\ell)}\,1_{\{f(\ell)=j\}}/\sqrt{a_j}$ and likewise for the right. The middle sum is the trace of $C$ between two such orthonormal systems. In a singular vector expansion, each coefficient is a dot product of the two projected singular vectors. Its absolute value is bounded by half the sum of their squared projected norms. Those weights are at most one and sum to at most $d$. This proves the last inequality. For randomized outputs append a private random seed on each side. This replaces $C$ by an isometric embedding with the same nonzero singular values.

Cauchy–Schwarz applied twice now gives

$$
\left(\sum_j\sqrt{s_j}\right)^2
\le K_d\sum_j\sqrt{a_j b_j}
\le K_d\sqrt{ab}.
\tag{4}
$$

Use $s_j\ge prw_j$ and $Q\le p/\sqrt{ab}$ to obtain (2). This argument allows the event to depend on the entire history. Conditional independence **after selecting the event** is insufficient for (1).

**Equality test.** Take two unbiased bits on each side. Each left bit agrees with its right partner with probability $3/4$, independently across pairs. The singular values are $1,1/2,1/2,1/4$ by tensoring the two single-pair matrices. Declare a target when the first pair agrees, with their common bit as label. Reading the first bit gives $r=1$, $Q=3/4$ and $K_2/2=3/4$. Of the $3^4\times3^4=6,561$ local deterministic rule pairs with abstention, 625 have positive worst-label recall and just one saturates this bound. The target in this sharpness example is defined by agreement. It establishes no past cause.

### Robustness to errors in the common account

Now ask both sides to report **the same** word describing a history $Y$. Accept the word $j$ if $Y$ falls in a specified set $B_j$, for example a Hamming ball. Count an incompatible report, a disagreement or an abstention as failure. In (3)–(4) take $s_j$ to mean success with this word. Even if balls overlap, successful reports are disjoint. With $b_*=\max_j P(Y\in B_j)$,

$$
P(\text{common acceptable account})
=\sum_j s_j\le \sqrt{b_*}\sum_j\sqrt{s_j}
\le \sqrt{b_* K_d}.
\tag{5}
$$

This uses $s_j\le b_*$. For $T$ independent fair changes, a common binary word with at most $\delta T$ errors, $0\le\delta<1/2$, has

$$
b_*=2^{-T}\sum_{k=0}^{\lfloor\delta T\rfloor}\binom{T}{k}
\le 2^{-T[1-h_2(\delta)]}.
$$

Here $h_2$ is binary entropy in bits. The bound follows by weighting the partial binomial sum with Bernoulli parameter $\delta$. Each included word has probability at least $2^{-T h_2(\delta)}$, with the zero-error case immediate. Two different close approximations are a weaker task than this one. For exact reports of a uniform $T$-bit word, (2) bounds the product of worst-case recall and precision, whereas (5) bounds average joint success.

### Where geometry enters

Consider a finite classical equilibrium whose constraints factor on a graph. Suppose the removal of $s$ vertices separates the regions, each removed variable has at most $q$ states, and conditioning on those variables factors the remaining law. The last property follows by multiplying local nonnegative factors on either side of the separator and normalizing for each allowed boundary value. Every interaction must be covered, including constraints on the total system. A mixture of global sectors can leave additional dependencies. One may have to include its sector label. On an infinite graph check the screening property separately.

If $c$ classical bits of communication are allowed after the snapshot, the rank bound becomes $q^s 2^c$ for a binary protocol of depth at most $c$. At each leaf, the input pairs consistent with that transcript form a rectangle because each speaker uses its own input and preceding messages. Restricting a product component to that rectangle and mapping locally to outputs still gives a product of subprobabilities. Sum over leaves and separator values. Apply (3) to the resulting report table with identity readouts. For an average success test, independent shared coins can be fixed to a value attaining at least the average. Sender identities, timing and silence must carry no undeclared messages.

For a probability of common success at least $\eta>0$, (5) therefore requires

$$
\boxed{s\log_2 q+c\ \ge\ T[1-h_2(\delta)]+2\log_2\eta.}
\tag{6}
$$

At $\delta=0.1$, $\eta=0.9$ and $T=1000$ the right side is about 530.7 bits. Growing the interiors while keeping a fixed screening boundary and communication budget cannot sustain such a record. No assumption about a low-entropy starting date entered the proof.

**A conditional dimensional test.** If a family admits separators $s=O(R^{D-1})$, $R=O(T^\alpha)$, with fixed alphabet and $c=o(T)$, positive sustained success requires $\alpha(D-1)\ge1$. Diffusive growth of accessible radius would require at least three spatial dimensions in that family. Ballistic growth permits two dimensions by this test. These are necessary conditions only. We have derived neither the growth law nor an area law for arbitrary spacetime. A highly connected graph, an infinite local alphabet, a special correlated state or an observer accumulating outside records can evade the premises. This result concerns a **valid separator of the full accessible state**. A physically narrow channel can transmit an arbitrarily long history over time if the stored outputs change that state.

The result is related to thermal mutual-information area laws [U206](../evidence/sources/U.md#u206). A bound on the mean mutual information does not by itself imply a finite rank. We use exact classical screening and do not extend the rank argument to general quantum Gibbs states.

## 3. A reversible world in which nothing gets lost · E1/E2

We now test whether the abstract obstruction has any physical content. Use the **known** staggered Rule 150 dynamics of Wilkinson, Prosen and Garrahan [U272](../evidence/sources/U.md#u272). Spins $s_i$ on the integer line are bits. At step $t$ update the sites with $i\equiv t\pmod 2$ simultaneously, leaving the others fixed,

$$
s_i(t+1)=s_{i-1}(t)\oplus s_i(t)\oplus s_{i+1}(t).
\tag{7}
$$

Here and below $\oplus$ is addition modulo two. Each layer is its own inverse. Reversing the order of layers reverses a history. A wall $D_i=s_i\oplus s_{i+1}$ marks a change of spin across edge $i$. Updating $i$ exchanges $D_{i-1}$ and $D_i$. The wall count, or energy in units of the cost per wall, is conserved on a ring. On the infinite line we only use local energy changes. The wall variables move freely at one edge per layer. This is a stringent test of perfectly transmitted information with no scattering loss. It supplies a line, a clock, a parity convention and a propagation rule. These walls do not self-assemble into living or self-repairing bodies.

At time zero give every edge an independent wall of probability $\theta$, $0<\theta\le1/2$, and one spin an independent fair value. All other spins follow by taking differences. This is the infinite open-chain equilibrium with wall energy $\Delta$ and $\theta=1/(1+e^{\beta\Delta})$. On a finite open chain, changing variables from spins to one spin and all walls factors the Boltzmann weights immediately. The layer permutes walls and respects global spin inversion. The law is stationary with no distinguished initial time. The spins can have long correlations, with sign correlation $(1-2\theta)^\ell$ at separation $\ell$.

### What the universe is asked to remember

Audit a site designated only for scoring, called 0. Whenever it updates at $t=2j$, ask whether the spin flips. For $j=0,\ldots,T-1$, write

$$
A_j=D_{-1-2j}(0),\qquad B_j=D_{2j}(0),\qquad
Y_j=A_j\oplus B_j.
\tag{8}
$$

The two walls enter from opposite sides. The ordered record $Y$ includes every absence as a zero. Neither input alone determines the change. The same definition works at other compatible sites in the homogeneous law. Extend $A_j,B_j$ to all integer indices to describe the rest of the field. After $n$ layers their edge locations are $n-1-2j$ and $-n+2j$.

At $n=2T+4$, grant the right side *all spins* on $i\ge3$, and the left side all spins on $i\le-3$. They are told the target, elapsed time, orientation and update convention. They may agree on an arbitrary strategy in advance. No communication is allowed during the read. We can increase the separation by waiting longer and moving the inner edges out accordingly. No apparatus inside this universe was shown to locate these coordinates.

The right side sees the entire outgoing $A$ word. The left sees the entire outgoing $B$ word. Each side can describe its wing by its internal walls and its nearest spin. Extra walls are independent of the two words in this ensemble. The nearest spins differ by the parity of the missing gap walls, also independent of the words, with one fair overall orientation. Thus all the extra data can be supplied as shared and private randomness independent of the input pair. A joint reader of the two sides knows $Y$ exactly.

### The optimal separated recovery probability

Let $P_T^*$ be the best probability that both reports equal the true $Y$. It is

$$
\boxed{P_T^*=[(1-\theta)^2+\theta^2]^T.}
\tag{9}
$$

**Proof.** Given its own input and a correct answer, each side knows the other's word. For a fixed input pair $a,b$ let $W_{ab}$ be the probability of simultaneous success. Each row sums to at most one. With $a$ fixed, the right side must give distinct answers for different $b$, and its output distribution cannot depend on $b$. The column argument is identical. This reasoning even grants arbitrary no-signalling assistance independent of the original inputs. It is a two-party instance of a guessing game [U273](../evidence/sources/U.md#u273), with a special reversible relation between the answers and inputs [U274](../evidence/sources/U.md#u274).

Write $\mu$ for the common word law. By $2\mu(a)\mu(b)\le\mu(a)^2+\mu(b)^2$ and the row and column bounds,

$$
\sum_{a,b}\mu(a)\mu(b)W_{ab}\le\sum_a\mu(a)^2 .
$$

Always answering **no changes at all** attains equality because it wins exactly when $a=b$. The product distribution gives (9). This is an optimum for an average score. That particular strategy has zero recall for every nonempty history. At $\theta=1/2$ the events themselves are independent fair bits and even the best joint success is $2^{-T}$. Each wing separately then carries zero information about $Y$. At small $\theta$ an apparently better score can result entirely from fewer events. For $\theta=1/4$ and 16 updates, (9) is about 0.0005421.

Giving the two sides a communication channel changes the task. At $\theta=1/2$ exchanging the two words costs $2T$ bits and suffices. It is optimal for certainty with ordinary interactive binary communication and no other informative resource. At each deterministic protocol leaf both sides must recover the other input. A rectangle can contain at most one pair if that recovery always works. All $2^{2T}$ pairs have positive probability. Fix independent coins for zero error on this finite support. The lower bound counts information in both directions. A physical implementation also owes a travel delay, storage and a clock.

## 4. A stationary universe with two perfect archives · E2

### Add correlations without setting a starting date

Keep (7) exactly. Choose independent fair $A_j$ for all integers. Independently draw $Z_j$ with probability $\epsilon$ of one, $0\le\epsilon\le1/2$. Impose

$$
B_j=A_{j+1}\oplus Z_j .
\tag{10}
$$

Keep one independent fair spin. Geometrically, the paired edges are $i$ and $-3-i$, reflected about site $-1$. The law assigns independent pairs of unbiased walls with mismatch probability $\epsilon$. Reflection preserves which sites update at each layer. The wall exchange commutes with this reflection, permuting the pairs and possibly exchanging their members. The joint law of each pair is symmetric. This proves stationarity under each layer and allows exactly the same ensemble for reversal. At $\epsilon=0$ the spins themselves have reflection symmetry and site $-1$ never flips.

This state is highly structured. A single wing lying wholly on one side of the axis has independent fair walls and one independent fair spin, just as in the $\theta=1/2$ equilibrium. At the audited site the incoming walls at any one encounter are independent fair bits. Even the entire flip word $Y$ is uniform for every $\epsilon$. Indeed $Y_j=A_j\oplus A_{j+1}\oplus Z_j$, and for fixed noise, either choice of $A_0$ determines a unique remaining $A$ for each specified word. These statements concern a single wing at a fixed time and the event process by itself. Joint tests and other locations can reveal the distinction.

**Cost.** Relative to independent fair walls, $N$ complete mirror pairs have an entropy deficit $N[1-h_2(\epsilon)]$ bits. This is their relative entropy in base two and the mutual information of the paired lists. The mean energy per wall position is unchanged. At zero noise, exact equality of $N$ specified pairs under the independent law has probability $2^{-N}$. There is no special date of low entropy. Instead the hypothesis has imposed an extensive correlation across space at every date. Conditioning on the spin at the axis does not screen off the two sides. For $N$ matched pairs the normalized matrix in (1) is a tensor power with singular values $1,1-2\epsilon$ per pair, so its full singular-value sum is $(2-2\epsilon)^N$. At zero noise the rank is $2^N$.

### What each side can read

At the read time the right wing includes $A_0,\ldots,A_T$. The left includes $B_{-1},\ldots,B_{T-1}$. Their local answers are

$$
\widehat Y^R_j=A_j\oplus A_{j+1},\qquad
\widehat Y^L_j=B_{j-1}\oplus B_j.
\tag{11}
$$

The respective errors are $Z_j$ and $Z_{j-1}$. At zero noise both answers are perfect. At nonzero noise,

$$
(1-\epsilon)^{T+1}\le P_T^*\le(1-\epsilon)^T.
\tag{12}
$$

The lower bound needs all $T+1$ relevant noise bits to vanish. For the upper bound, even given the entire right wing the $T$ relevant opposite bits remain independently uncertain with crossover $\epsilon$. Each remote partner is outside its wing. The fair orientation adds no evidence. A single reader's best probability bounds joint success. Thus (12) fixes the exponential rate exactly. For $\epsilon=0.01$ and $T=64$ the interval is 0.52034 to 0.52560, rounded. The per-entry error of either rule (11) is still only 1%. At $\epsilon=1/2$, (9) attains the upper end.

**The arrow test.** With exact reflection the very same snapshot also reveals a complete future sequence. For $j\ge T+5$, the right wing already holds $B_{j-1},B_j$ and the left holds $A_j,A_{j+1}$. Use (11) with roles exchanged. These inputs have yet to reach the center. Both distant regions can each specify its future flips under undisturbed evolution just as well as past flips. Time reversal maps the equally weighted stationary law into itself with the gate schedule reversed. The two lists of future inputs occupy different edges from the outgoing records of earlier changes. It is the same accessible regions and the same local reading procedure that work both ways. This explicit two-sided access defeats an inference from record redundancy to an information arrow even in a single sector. Reversal symmetry alone would have left open a mixture of two oppositely oriented sectors.

### Remove the common spatial reference

For a separate test replace (10) by $B_j=A_{j+b}$ with a single uniformly random $b\in\{1,\ldots,M\}$. This is reflection about site $-b$. Supply enough delay to hold all candidate words. For inner wing edges at $\pm L$ choose $L>M$ and even $n\ge 2(T-1+M)+L+1$. The target location and time are still known.

Each wing alone has the same law for every $b$, so its posterior on the axis stays uniform. The right wing's candidates are $(A_i\oplus A_{i+b})_{0\le i<T}$. Two different offsets coincide in their predictions with probability $2^{-T}$. The $T$ equality constraints on $A_{i+b}$ and $A_{i+b'}$ form chains with nonzero constant displacement and no cycles. The maximum multiplicity of a candidate word is at most one plus the number of colliding pairs. Hence the best single-wing probability is at most

$$
\frac1M+\frac{M-1}{2}\,2^{-T}.
\tag{13}
$$

The same reasoning applies on the left using negative shifts. A joint analyst compares the actual $B$ with each candidate shifted $A$. The probability of more than one compatible offset is at most $(M-1)2^{-T}$. In the complete $T=10,M=4$ enumeration the best right-only decision wins 16,456 of 65,536 cases. The joint check has a unique compatible offset in 65,400 cases. Granting a common frame makes a measurable difference even when every event is physically determined.

## 5. Change one encounter without changing its energy · E2

The exact mirror construction predicts local changes from a background relation. Does it still record the event when a single encounter varies independently of that relation?

Draw $J$ uniformly from the $T$ slots, then draw the perfect mirror ensemble conditional on $Y_J=1$. Equivalently draw the pair independently and condition on a flip at the chosen index. This weights histories in proportion to their number of flips. It differs from choosing one flip uniformly within each nonempty history. Hold all other inputs fixed. Just before layer $2J$ toggle spin 0 in the second version. This swaps the incoming wall pair $01\leftrightarrow10$ and preserves its energy. Both versions still flip at the center. The direction of the entering wall changes. All other audited flips are unchanged because the two altered walls propagate away and never return on the line.

This one operation violates the perfect reflection constraint. It is a controlled test of dependence on the background. It is **not** a typical fluctuation under that singular measure, and the zero change of wall energy does not fund an actuator. If reflection were a fundamental identification of the two sides, such a local change would be forbidden. That account must also explain in what sense the two systems have independent physical degrees of freedom.

Let $a=(A_0,\ldots,A_T)$, $N=T+1$ and $(Da)_i=a_i\oplus a_{i+1}$, where $D$ now denotes the difference of a string. Number coordinates starting at zero. List the left input starting at $B_{-1}$. The two observed lists and correct answer in a changed trial are

$$
u=a\oplus e_J,\qquad v=a\oplus e_{J+1},\qquad y=Da ,
\tag{14}
$$

where $e_j$ toggles coordinate $j$. Each record has changed. Rule (11) reports **no change at slot $J$ on both sides in every such trial**. There can be one more mistake per side, at the adjacent slot. Freezing the field immediately after the selected layer removes propagation to both wings. This control leaves the two versions identical outside the center. Separately, the completely static identity evolution preserves the entire one-time spatial law, while producing no flips at all. The two controls test different claims.

![Two outgoing lists in a reversible spin model. A local change switches different coordinates. Both natural readers deny the true flip. The chart compares optimal reconstruction over longer histories.](../figures/common-history.svg)

### Can a better decoding rule repair the failure?

Give the readers the complete protocol, including the knowledge that one intervention occurred, but withhold its location. They may replace their algorithms entirely. No communication is allowed. Their optimal exact success probabilities are

$$
\boxed{\begin{aligned}
P_{\rm one}^*&=\frac{2^{T+1}-2}{T\,2^T},\\
P_{\rm both}^*&=\frac{2^{T+1}-2^{\lceil (T+1)/2\rceil}}{T\,2^T}.
\end{aligned}}
\tag{15}
$$

The first line applies to either wing. The second allows different strategies on the two sides. Here exact means getting every entry of $Y$ right, with all its absences. Both optima are asymptotic to $2/T$.

**What is observed.** The pair $(a,J)$ ranges over $T2^T$ equally likely cases. Besides $u$ or $v$, the remaining walls in a single wing involve only independent $A$ indices outside $0,\ldots,T$. In the right wing, right movers have index at most $T$ and left movers at least $T+4$. On the left, left movers have index at most $T$ and right movers at least $T+4$. The extra $B_T$ on the left is $A_{T+1}$. The one absolute spin per wing is fair even given all walls and $J$ by global inversion. Consequently a wing's marginal observation given a case depends only on its own list. Correlations between the additional observations cannot invalidate the row and column bounds used below.

**One reader.** For a given $u$, a position $j$ is possible precisely when $u_j=u_{j+1}$. Each such $j$ gives the same posterior weight and specifies a unique original $a=u\oplus e_j$. The candidate answers are all different. In fact the kernel of the difference map consists of the two constant strings. Two distinct toggles among positions $0$ through $T-1$ cannot differ by the all-ones string. The analogous statement on the left uses positions 1 through $T$. A reader can therefore get credit for one case per possible input. Only the two alternating strings have no equal adjacent positions. This proves the first line of (15).

**Two readers.** Make two copies of the set of length-$N$ words. An edge between $u$ and $v$ is possible precisely when one can switch an equal adjacent pair $00\leftrightarrow11$ to get from one word to the other. Each edge is one case. At a vertex, different incident edges require different correct reports as just proved. Sum the probabilities of winning along incident edges. The sum is at most one because the marginal answer distribution at that vertex is the same for all those cases. The following argument needs no independence of the two decisions.

Toggle every odd coordinate of both lists for the purpose of this proof. Edges now exchange unlike adjacent bits $01\leftrightarrow10$. They preserve the number $k$ of ones and swap the parity of the sum of occupied positions. For each $k$, let $n_{k,0}$ and $n_{k,1}$ count the two parities on one copy. Between either parity on the right and the opposite parity on the left the total possible winning weight is at most the smaller count. At least $\sum_k|n_{k,0}-n_{k,1}|$ of the $2^N$ units of right-side capacity cannot be used. The coefficients giving these differences are

$$
\sum_k(n_{k,0}-n_{k,1})z^k
=(1+z)^{\lceil N/2\rceil}(1-z)^{\lfloor N/2\rfloor}
=(1-z^2)^{\lfloor N/2\rfloor}(1+z)^{N\bmod 2}.
$$

The sum of absolute coefficients is $2^{\lceil N/2\rceil}$ for either parity of $N$.

**Attainment.** Return to the original lists. Each reader chooses the first equal pair among the fixed disjoint pairs $(0,1),(2,3),\ldots$. For the edge that toggles that pair, it stays equal, and all earlier pairs stay unchanged. Thus both readers choose the same correct position on that edge. They reconstruct $a$ from their own list by undoing the corresponding bit in (14), then report $Da$. Exactly $2^{\lceil N/2\rceil}$ input words have no such disjoint equal pair, counting a possible unpaired bit. Abstaining on them attains the upper bound. No entangled auxiliary devices with no signalling and independent preparation can increase this success probability for these classical inputs.

| Length $T$ | Ordinary fair equilibrium, optimum both | Exact mirror, unperturbed | Mirror with one hidden switch, optimum both | Mirror with 1% noise, both using (11) |
|---:|---:|---:|---:|---:|
| 8 | 0.00390625 | 1 | 0.234375 | 0.913517 |
| 16 | 0.00001526 | 1 | 0.124512 | 0.842943 |
| 32 | $2.33\times10^{-10}$ | 1 | 0.062499 | 0.717731 |
| 64 | $5.42\times10^{-20}$ | 1 | 0.031250 | 0.520341 |
| 128 | $2.94\times10^{-39}$ | 1 | 0.015625 | 0.273489 |

The columns have different sampling conditions. The noisy column gives an achieved probability. Equation (12) gives its upper bound. The hidden switch column uses a selected event and is exact. The table does not estimate a prevalence in nature.

### Does counting the intervention as part of the event reverse the conclusion?

There are two reasonable questions about slot $J$. Did the prescribed interaction flip the spin? Yes. Did the spin change between the instant before the intervention and the instant after the interaction? No. For this second definition the target is $y^{\rm net}=y\oplus e_J$. Both natural reports are correct at the altered slot. They can now miss one adjacent entry each. At $T=9$ both get the net change at the selected slot right in all 4,608 cases, yet they never both get the entire net history right.

The **optimal** result (15) is unchanged even though the net event really does change between the two trials. At fixed $u$ the possible net answers are $Du\oplus e_{j-1}$, taking an out-of-range unit vector as zero. At fixed $v$ they are $Dv\oplus e_{j+1}$. Each set still distinguishes every possible incident edge. The upper bounds are identical. On a matched edge the readers know $j$ and can correct the target. This sensitivity check matters because changing the definition of the event changes the diagnosis of the local error.

### What information would suffice to repair this?

At one extreme, an external announcement of $J$ costs at most $\lceil\log_2 T\rceil$ fixed-length bits. With that announcement each side can undo its own toggle. At the other extreme, each announcement value can cover at most the winning weight in (15). Indeed freeze the announced value and extend those decoding rules to the original game. The number of successful cases with that announcement is bounded by the full-game optimum times the number of cases. For a guarantee with a deterministic common message, at least $1/P_{\rm both}^*$ distinct values are necessary. This bound also holds for a randomized message generated from the case alone by averaging over deterministic choices independent of the readers' private data. A message constructed after inspecting other correlated side information requires additional accounting.

A sharper zero-error argument is available for a fixed-length announcement based only on $(a,J)$ with independent decision aids. The word $u=00\ldots0$ permits all $T$ locations. Each demands a different answer and the rest of that wing has the same conditional distribution for all of them. They must receive distinguishable announcements. The simple location message is optimal in this setting. Although the unassisted exact success goes to zero, the missing reference costs only logarithmically many bits. The physical means of generating, distributing and aligning the reference remain unspecified.

## 6. Checks, alternatives and scope

**Reproduction · E4.** Run `python3 experiments/common_history.py` from the repository root. The [saved output](../experiments/common_history.json) contains exact counts and rational probabilities. The script has no inputs outside the standard library. No data were downloaded or fitted. The model calculations use assertions. Leave Python optimization disabled.

* The spin calculation updates alternating sites using periodic neighbors and compares the result with the wall description. It inverts every run, including the timed toggle when present. It uses widths $4(2T+8)$ so no tested signal wraps. Unused walls are padded, with a remote parity adjustment for independent words. These are transport checks on finite strings. Probability statements refer to the infinite-line law.
* All $4^T$ incident word pairs are checked at $T=3,6$. The larger $T=9$ spin calculation checks only the reflection construction. All 1,024 relevant mirror words and all 4,608 eligible perturbations at that length satisfy (14). The original readers deny the selected flip in 4,608 cases. The frozen control changes neither distant input in any case.
* At $T=16$, all 1,048,576 admissible word and position pairs give 131,070 optimal single-reader hits and 130,560 joint hits. A separate augmenting-path calculation in [the verifier](../tools/verify.py) uses no fixed-pair strategy and obtains the same joint optima for $T=1,2,4,8$ as the bound. All 40,320 permutations of eight input words are checked for each of three equilibrium biases in (9).
* The finite noise check sums every seven-bit input and mismatch pattern at four noise rates, verifying all 64 six-slot event histories have equal weight. The separate axis test enumerates every 14-bit word and four offsets. The exact expressions, rather than an extrapolation from short runs, give the longer rows in the table. Roundoff affects displayed decimals only.

**Relevant work · E1.** The dynamics and the free propagation of walls are established [U272](../evidence/sources/U.md#u272). The general tasks of guessing another party's input and recovering a common latent value are established [U273](../evidence/sources/U.md#u273), [U274](../evidence/sources/U.md#u274). Correlation distillation [U209](../evidence/sources/U.md#u209) can seek common output without tying it to a particular event. Here the label and false reports are fixed before the read. The operator in (1) is standard [U275](../evidence/sources/U.md#u275). The screening test complements the thermal area argument [U206](../evidence/sources/U.md#u206) and the equilibrium example in [note 19](19-renewing-records.md). Compare the role of robust memories in [T21](../evidence/sources/T.md#t21) and special initial conditions in cellular models of time asymmetry [U276](../evidence/sources/U.md#u276). The application to history precision, the stationary comparison and the count for a local switch are derived here. We make no claim of priority.

**What could overturn this assessment? · E5.** An explicit classical distribution violating (2) under its premises, a deterministic matching exceeding (15), or an additional variable in either wing correlated with the intervention site at fixed local list would require correction. To test a physical implementation, first calibrate the layer operation, clock phase, single-wall trajectories, unwanted communication and preparation correlations. Then score every flip and absence against a separately logged central trajectory, keeping that log inaccessible to both readers. Randomize a hidden swap only in the second protocol, check the sampling weights and compare both time orders. A discrepancy could be leakage or hardware error. No physical trial was run. The wall model has no relativistic continuum or account of gravitational dynamics.

## 7. What survives across the eight directions?

| Direction | What this test establishes | What the competing account still explains or leaves open |
|---|---|---|
| Structure and dimensions | A screening boundary limits common history at fixed alphabet and communication. Radius growth changes the necessary dimension. | The interaction graph and its separator growth were supplied. A nonlocal reflection sector defeats local screening. |
| Time | Event order can be recovered perfectly in a stationary spatial sector. | Exact access to future flips survives in that very sector. There is no preference for the thermodynamic or subjective past. |
| Quantum measurement | No-signalling aids cannot improve the two guessing bounds for the specified classical inputs. | The microscopic model is classical. It predicts no Born rule, collapse, unique outcome or new quantum effect. |
| Consciousness | Any process confined to a given snapshot has an information limit in this model. | Neither a successful report nor a failed one identifies the presence of experience. |
| Self and memory | A history can be jointly usable while the origin of one entry is fragile. | The two regions have neither self-maintenance nor a criterion for continuity of a subject. |
| Higher dimensions and access | Joint access or a known axis changes what is knowable at fixed dynamics. | A joint analyst needs a larger observation region. No extra physical dimension or higher subject follows. |
| Causation and agency | A local change that preserves wall energy distinguishes propagation from a frozen state. | The test supplies the intervention and a schedule. A spontaneous choice by an internal agent is unexplained. |
| Ontology | Temporal redundancy can be imposed by a spatial constraint invariant at every layer. | A constrained whole history and an evolving field can give identical readings. Spatial identification would forbid the independent intervention. |

**Three levels of unity.** A common mathematical relation survives in (2) and (6). The physical model connects a local exchange, transport and conditional readout. Removing exchange preserves the static law but loses the response. Removing spatial reflection preserves the local dynamics but loses the long public record. A common ontology has not been selected.

**Next decisive test · E6.** Seek a reversible law in which the accessible boundary grows and the internal systems themselves locate the events and transport the missing reference. Count the capacity of the full interface, including previously stored messages. Compare a spatially prepared duplicate with a growing network that accepts genuinely independent local variations. Require continued approximate agreement on new events after old matter is replaced, and a persistent difference between past and future accessibility at equal preparation cost. Permit alternative geometries and opposite time sectors. If both directions retain equal explanatory power, a theory of an accumulating common past still needs another physical ingredient.
