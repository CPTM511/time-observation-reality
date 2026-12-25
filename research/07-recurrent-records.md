# Can a universe earn a past by repeating its local interactions?

**Research note 7 · 25 December 2026 · v0.2.0-alpha.7**

[Foundations study](https://github.com/CPTM511/time-observation-reality/issues/6) · [Charter](../paper/charter-v1.md) · [Calculation](../experiments/recurrent_records.py) · [Numbers](../experiments/recurrent_records.json) · [Assessment](../STATUS.md)

**Candidate.** A universe consists of finite systems that exchange conserved signals reversibly. The links, the signals and the histories are all variable. Give greater weight to histories in which the same registers keep providing accurate, responsive records. No end is privileged and no fresh memory enters. Could a sufficiently long history make a spatial network, an internal direction of time and a continuing store of new information typical together?

**Result.** In a closed, exactly solvable test of this idea, the weight selects two different failures. Favour agreement and the records become almost insensitive to a change in their source. Pay enough for responsiveness and almost every pair responds, yet almost every pair repeats its state four steps later. On either side of a precise tie, the amount of *additional independent information* in the moving registers per cell goes to zero. At the tie there are longer optimal cycles. None of the three regimes selects an extended lattice with a positive density of independent local loops under the given prior.

The reason for the spatial failure is general. If sufficiently many histories can attain the best score by repeating simple patterns, a longer history also rewards those patterns for longer. We give a test for when even an unlimited number of local comparisons cannot offset the number of possible networks.

![Two bounds on responsiveness as the number of frames grows and three exact examples of repeating histories.](../figures/recurrent-records.svg)

*Left, ensemble bounds for 1,000 cells. Right, solutions of the equations of motion. The twelve-step counterexample concerns equal weights. All results are conditional mathematical statements or computations.*

## 1. What would defeat the proposal?

[Note 6](06-space-and-records.md) found that a fixed reward per cell could not overcome the abundance of irregular connections. Its comparison involved two snapshots. A score earned at every step for arbitrarily many steps escapes that particular bound. [Note 5](05-neutral-histories.md) used an array for each memory depth. Here the same six moving bits per cell must do all the work, however long the history.

We require three consequences from the same law.

1. It should make an extended network with polynomial neighbourhood growth and many independent local routes typical. This is a minimal target for a lattice description of ordinary space.
2. A location sampled without first looking at its history should be able to distinguish a successful recording operation from a pre-existing match. A continuing observer would also need to distinguish successive events. [Mlodinow and Brun](https://arxiv.org/abs/1310.1095) likewise emphasize the difference between recording a system and starting with a specially matched memory.
3. A positive density of records should be able to contain new, mutually independent information beyond the wiring and the fixed labels. A law that puts almost all its weight on repetitions could fail this test even when every channel responds to an input.

These requirements define the strong proposal tested here. An isolated small observer, a geometry encoded in long collective operations, or a universe whose relevant information grows only with surface area could evade them. We provide no criterion for being conscious.

## 2. A closed reversible universe

### Objects and reference law

There are $N=2m\ge 4$ labelled cells. Three permutations $\pi_1,\pi_2,\pi_3$ give possible steps from each cell. The undirected graph $G$ is required to be connected. Start with independent uniform permutations conditioned on this requirement. The colours of the moves and the cell decomposition are supplied. Distance counts steps, and repeated neighbours and self-links are allowed. We assume no embedding or continuum metric.

Each cell $v$ has a reference bit $A_v$ and six moving bits $B_{i,+}(v),B_{i,-}(v)$ for $i=1,2,3$. The $A_v$ stay fixed. We draw their field uniformly among assignments with exactly $m$ ones. For each $i$ there are exactly $N$ ones across its $2N$ moving slots, also chosen uniformly and independently across colours. Fixing these counts excludes the trivial all-zero solution. All six bits take part at each step. There are no discarded registers, blank inputs, thermal baths or independent random draws between steps.

Write $U$ for this reference law on $G,A,B_0$. A trajectory with $F\ge5$ frames contains states $B_0,\dots,B_{F-1}$. The full history is determined by these initial data. Frame order and an elementary update are assumptions. We are testing the origin of a *direction* and of usable clock readings within that order.

### Reversible collision and transport

At each cell, form the majority of the six incoming bits, choosing zero in a three-to-three tie. If the majority equals the local reference, exchange the two entries of **each** pair. Otherwise let them pass unchanged. Call this simultaneous operation $C_A$. Next carry every positive entry along $\pi_i$ and every negative entry along $\pi_i^{-1}$. Call the transport $P$. One step is

$$
B_{t+1}=V_A B_t,\qquad V_A=P C_A .
$$

The rule is a deliberately simple model of a switch. The majority convention is an extra assumption. Changing the tie choice to one and complementing every bit conjugates the models. Both the collision and the transport conserve each of the three particle counts separately. We prescribe no Hamiltonian or cost in joules.

Let $J$ exchange the signs in every pair. The majority is invariant under these exchanges. Hence $C_A^2=J^2=1$, $J C_A=C_A J$ and $J P J=P^{-1}$. With $R_A=C_AJ$,

$$
R_A^2=1,\qquad R_A V_A R_A=C_A P^{-1}=V_A^{-1}.
$$

Thus reading a trajectory in reverse and applying $R_A$ to every frame gives another legal trajectory. Since all maps are bijections within the stated counts, the uniform reference law gives both histories equal probability.

### The history weight

Write $M_t$ for the number of the $6N$ moving bits different from their current local $A_v$. Write $D_t$ for the number of the $3N$ pairs with different entries. A counterfactual change of $A_v$ with the six incoming bits held fixed interchanges transmission and reflection. Exactly the unequal pairs then change both outgoing bits. Thus $D_t$ measures a causal response of the stipulated gate. It does not count independent messages. A single control changes several outputs. To preserve global balance in this comparison one can exchange opposite reference values at two cells and score their outgoing ports separately. No such intervention is performed during a sampled history.

Let $M=\sum_t M_t$ and $D=\sum_t D_t$. The proposed weight and its repair are

$$
H_\eta=M-\eta D,\qquad
Q_{\beta,\eta}(h)=\frac{U(h)\,2^{-\beta H_\eta(h)}}{Z_{\beta,\eta}},
\qquad \beta\ge0,\quad\eta\ge0 .
$$

All scores are dimensionless. The original proposal with $\eta=0$ rewards agreement alone. A positive $\eta$ adds a reward per responsive pair. Both terms are invariant under $R_A$. The score includes the same potential response at each frame, including the endpoints. The interpretation as a physical selection law is conjectural (E6). The comparison of specified ensembles makes conditional predictions (E5).

Let $W_t$ count pairs in which both entries disagree with the reference, and let $U_t^{=}=3N-D_t$ count equal pairs. Set $W=\sum_t W_t$ and $U^{=}=\sum_t U_t^{=}$. Counting the three possible pair types gives the central identity

$$
M=D+2W,\qquad
H_\eta=(1-\eta)M+2\eta W
        =(1-\eta)3NF+(\eta-1)U^{=}+2W .
$$

A pair of perfect copies has no response to this switch. A responsive pair always has one wrong entry by the specified readout. This local tradeoff is built into the gate. The conclusions about geometry, recurrence and available information below require additional arguments.

## 3. Why length alone cannot buy spatial order

### A bound independent of the number of frames · E2

For any finite reference law $U$, let $H_*$ be the lowest score on its support. Suppose a set of histories of reference probability at least $2^{-c}$ attains $H_*$. For a law $Q$ proportional to $U\,2^{-\beta H}$,

$$
Q(E)\le 2^c U(E)
\quad\text{for every event }E,\qquad
D_{\rm KL}(Q\Vert U)+\beta\,\mathbb E_Q[H-H_*]\le c .
$$

Indeed the normalizer after subtracting $H_*$ lies between $2^{-c}$ and one. Taking the expected base-two logarithm of the likelihood ratio proves the second inequality. The same argument with histories within $s$ of the optimum replaces $c$ by $c+\beta s$. This test applies regardless of how large the score range becomes. Its premise about the prior mass of good competitors is essential.

### Competitors that reach the exact optimum · E2

Let $L=\lfloor F/2\rfloor$. At least one move must cross between the two reference classes because the graph is connected. A permutation crosses equally often in both directions. Counting the inverse lanes as well gives at least four transported slots that cross on every step. A bit on such a route is wrong at one of its two ends. Collision preserves the count of wrong bits at its cell, so $M_t+M_{t+1}\ge4$. Pairing successive frames gives $M\ge4L$.

**When $0\le\eta\le1$.** Choose the first move to be a full cycle with all zero-tagged cells consecutive and all one-tagged cells consecutive. Choose moves two and three arbitrarily within the two classes. Start every moving bit equal to the local reference. After one step the two cut edges create four wrong entries at four distinct cells. Each affected pair has one wrong entry. The majority still agrees locally, every cell reflects and all entries return to their initial values after two steps. This cycle uses the same registers forever. It has $M=D=4L$ and $W=0$, and so attains the lower bound $H_*=(1-\eta)4L$.

For fixed balanced labels, the first move has $(m!)^2$ choices by ordering the two consecutive blocks, with the start of the zero block fixed by the change of label. Each remaining move has $(m!)^2$ choices too. The single aligned moving field is one of $\binom{2N}{N}^3$ equally likely fields. Conditioning the graphs on connectivity can only increase the probability of this family. The preceding bound therefore applies with

$$
c_- = 3\log_2\binom{N}{m}+3\log_2\binom{2N}{N}\ \le\ 9N .
$$

**When $\eta\ge1$.** Now choose a first full cycle alternating between the two classes, and let every move exchange the classes. Start every positive entry at zero and every negative entry at one. All pairs have unequal entries. All cells have a tied majority. Both inputs arriving in a given pair come from the other reference class. Inductively the ordered pair is common to each class and remains unequal. On successive steps the operation alternates between reflection and transmission along a path. The state returns after four steps. Here $D=M=3NF$, $W=0$ and $H_*=(1-\eta)3NF$.

There are $m!(m-1)!$ alternating first cycles and $(m!)^2$ choices for each of the other moves. The same counting argument gives

$$
c_+=c_-+\log_2 m .
$$

Both constructions are exact at $\eta=1$. The graph laws need not put most of their probability on these explicit families. Their existence is enough to bound the weight of **every other** family.

### Geometry, including a graph chosen after observing the motion · E2

For the uniform reference the probability of a connected graph with $|\mathcal B_s(v)|\le c_0(1+s)^d$ for fixed $c_0,d$ and every vertex and radius is $2^{-2N\log_2 N+O(N)}$ for $c_0\ge2,d\ge1$. Here $\mathcal B_s(v)$ is the set reachable within $s$ steps. [Note 6, Section 2](06-space-and-records.md) proves the required count by recursively separating graphs of bounded polynomial growth. The upper count for labelled undirected graphs on $n$ cells is $n!2^{O(n)}$, also for disconnected graphs with this bound. This follows from the same separator encoding, or from [Dvořák and Norine, Theorem 4](https://www.math.mcgill.ca/snorin/papers/besmall.pdf#page=4) after the separator estimate. The connectivity condition on the reference costs at most $\log_2 N$ bits since a full first cycle suffices.

Consequently the probability of the spatial event under $Q$ is at most $2^{-2N\log_2 N+O(N)}$ **uniformly in $F,\beta,\eta$**. Even an arbitrarily long local test has not overcome the count of competing networks.

Perhaps only a subset of active routes defines physical space. There is a stronger obstruction. Fix $\gamma>0$. Even after seeing the history, try to select any subset of the cells and any subset of the actual links between them. Demand a connected simple graph with the growth bound above, $n$ selected cells and at least $n+\gamma N$ distinct edges. This last condition requires a number of independent loops growing linearly in $N$. A cubic lattice on a macroscopic fraction of the cells passes this requirement for sufficiently small $\gamma$.

For each $n$ there are at most $2^N$ subsets and $n!2^{O(n)}$ candidate graphs on each. Their degree is bounded by the radius-one growth test. For a fixed candidate with $r$ edges, assign each edge a direction and one of three move colours in at most $6^r$ ways. For a consistent assignment of $r_i$ distinct entries of permutation $i$, its reference probability before conditioning on connectivity is $(N-r_i)!/N!$. Inconsistent specifications have zero probability. Since

$$
\frac{N!}{(N-r_i)!}\ge (N!)^{r_i/N}\ge(N/e)^{r_i},
$$

the three permutations contribute at most $(e/N)^r$. The first inequality compares the geometric mean of the largest factors with the overall mean. Summing over all candidates uses $n!\le N^n$, $r\le3N$ and $r-n\ge\gamma N$. Including connectivity and the history bound gives

$$
Q(\text{some such spatial subgraph})\le 2^{-\gamma N\log_2 N+O(N)} .
$$

This bound already covers searching over all frames because the underlying links never change. It leaves open a line, a tree with few extra edges, a small subsystem, a geometry based on composite operations or a theory in which the elementary links themselves change. The choice of reference law also matters.

## 4. What will an internal observer find?

Draw a history from $Q$. Sample frames, cells and relevant ports uniformly unless a different conditioning is stated. All percentages here are bounds for that joint draw, not measurements in nature. The tests use many steps of the same closed system.

### Agreement wins, $0\le\eta<1$ · E2

For $\beta>0$ the excess score is at least $(1-\eta)(M-4L)$. Therefore

$$
\frac{\mathbb E M}{6NF}
\le \frac{4L+c_-/[\beta(1-\eta)]}{6NF},\qquad
\frac{\mathbb E D}{3NF}\le 2\,\frac{\mathbb E M}{6NF}.
$$

As both $N$ and $F$ grow at fixed parameters, agreement tends to one while the fraction of responsive pairs tends to zero. The successful histories need no external erasure mechanism. They spend most of the comparison slots repeating the same fixed references. This result does not exclude a small exceptional population of devices.

### Response wins, $\eta>1$ · E2

Write $u=\mathbb E U^{=}/(3NF)$. The second form of the score gives

$$
u\le\frac{c_+}{3NF\beta(\eta-1)},\qquad
\left|\frac{\mathbb E M}{6NF}-\frac12\right|\le\frac{u}{2}.
$$

The second inequality follows because each unequal pair has exactly one wrong bit and each equal pair has zero or two. Almost every pair responds, while agreement under the uniform single-port readout approaches one half. A decoder that knows the lane and its phase can do better. In the alternating example, a positive bit after the first step tells the receiver whether the sending cell reflected the initial pair. A chance average across lanes is compatible with a real signal.

**Why do the bits come back after four steps?** Call a cell at a given frame good if all three pairs have unequal entries. At such a cell the majority is tied. The reflection bit is then the time-independent $r(v)=1-A_v$. Let $y_t(v)$ denote the positive bit of one chosen colour and $w=\pi_i(v)$. At a good cell the negative bit is $1\oplus y_t(v)$. Follow the positive bit to $w$ and then use its partner to return. If $v,w,v$ are good at the respective three frames,

$$
y_{t+1}(w)=y_t(v)\oplus r(v),\qquad
y_{t+2}(v)=y_t(v)\oplus r(v)\oplus r(w).
$$

The same two flips cancel on the next round trip. If $v,w,v,w,v$ are good on five consecutive frames, the **ordered pair** at $v$ is identical at the first and fifth frames. In particular, a completely responsive trajectory repeats after at most four steps, independently of network size. This is more restrictive than eventual recurrence in any finite reversible system.

Let $J_4$ count unequal comparisons of an ordered pair with itself four frames later, over the $3N(F-4)$ possible tests. Each bad cell and frame can spoil at most three colour choices in each of the five positions in a test. The inverse move is unique. Every bad cell has at least one equal pair. Hence

$$
J_4\le 15U^{=},\qquad
\frac{\mathbb E J_4}{3N(F-4)}
\le\frac{15c_+}{3N(F-4)\beta(\eta-1)}.
$$

This is an average over tests. At finite bias it does not guarantee a common four-step period for the entire universe. A signal carried by the exceptional pairs can still matter.

### A quantitative comparison · E4

At $N=1000$, $F=1001$ and $\beta=1$, the [finite sums](../experiments/recurrent_records.json) give $c_-\simeq8966.65$ and $c_+\simeq8975.61$ bits.

| Test | Agreement only, $\eta=0$ | Strong response reward, $\eta=2$ |
|---|---:|---:|
| Individual moving bit matches its reference | At least 99.817% | Between 49.850% and 50.150% |
| Pair changes its outputs if the local control changes | At most 0.366% | At least 99.701% |
| Ordered pair repeats four steps later | At least 99.26% by the simple error bound below | At least 95.49% |

For the agreement case a failed four-step test needs at least one wrong bit at either end. Thus $J_4\le2M$, giving a failure fraction at most $2\mathbb E M/[3N(F-4)]$. All percentages in the table round outwards. The results are conservative inequalities, with no sampling uncertainty. Removing the preference entirely, $\beta=0$, gives expected agreement $1/2$ and response $N/(2N-1)$ by drawing two bits without replacement. Reversibility preserves this uniform law at every frame.

### The tie is a genuine exception · E2 and E4

At $\eta=1$ the score counts twice the number of pairs that are both wrong. Both simple competitors in Section 3 minimize it. It would be incorrect to extend the four-step conclusion to every optimum.

Here is a counterexample. Number cells from zero, take $A=(0,0,1,1)$, and write the images of the three permutations in order,

$$
(1,2,3,0),\quad (2,0,1,3),\quad (0,2,1,3).
$$

The initial strings in the order $(1+,1-,2+,2-,3+,3-)$ are `100110`, `011001`, `100101` and `101001`. There are four ones of each colour. The first twelve frames have

$$
M_t=D_t=(12,8,12,8,10,10,12,6,12,10,10,8).
$$

The state first returns after twelve steps. No pair is ever wrong in both slots. This cycle has optimal weight at the tie for any length. A search for a counterexample preceded the exhaustive check. For this one graph and these labels, the 343,000 balanced moving fields form 28,590 cycles. Among cycles with zero tie score throughout, there are 4, 126, 224, 64 and 64 cycles of periods 1, 2, 4, 6 and 12 respectively. The longest cycle without the score restriction has period 318. This fixed-graph census does not estimate probabilities across all networks.

There is also room for many different fields at the tie. Use the first construction in Section 3 and let the second move be the identity. Flip the positive bit of colour two at $k$ sites of each reference class. The count stays balanced. These defects alternate between signs in their own cells and never meet another wrong bit of their pair. At most two entries in a cell are now wrong, so every cell still reflects. All $\binom{m}{k}^2$ choices are optimal and repeat after two steps. At $k=\lfloor m/2\rfloor$ this is exponential in $N$. Diversity of initial fields need not give a long clock.

We leave the typical information content at the tie open. The bounds also lose force in a shrinking range where $\beta F|1-\eta|$ stays bounded. The spatial obstruction of Section 3 still holds.

## 5. Can a more ingenious decoder recover a long history?

The four-step comparison alone cannot rule out a code hidden in small differences across many sites. We now allow access to **all** moving registers simultaneously, with the entire network and reference field available as side information.

### An entropy bound on both sides of the tie · E2

Write $S_B=H_{\rm Sh}(B_t\mid G,A)$ in bits under the weighted history law. At fixed $G,A$ the dynamics is bijective, so this conditional entropy is the same at every fixed frame. Briefly write $h_2$ for binary entropy.

For $\eta<1$ the error mask relative to $A$ uniquely specifies all moving bits. Subadditivity over its entries and concavity of binary entropy, averaged over frames, give

$$
S_B\le6N h_2\!\left(\frac{\mathbb E M}{6NF}\right).
$$

For $\eta>1$ one must still account for which member of an unequal pair is positive. Define the mask $e_t(i,v)$ to be one if that pair has equal entries and zero otherwise. It is unchanged by the collision. Let $z(v)$ be the positive outgoing bit of colour $i$ immediately after collision. Its negative companion equals $1\oplus z(v)\oplus e_t(i,v)$. The next mask at $\pi_i(v)$ therefore satisfies

$$
z(v)\oplus z(\pi_i^2 v)=
e_{t+1}(i,\pi_i v)\oplus e_t(i,\pi_i^2 v).
$$

Given two consecutive masks, one seed bit per cycle of each $\pi_i^2$ suffices to reconstruct the entire outgoing field. Apply the inverse collision to recover $B_t$. Write $K(G)=\sum_i k(\pi_i^2)$ where $k$ counts permutation cycles. Conditional entropy is consequently bounded by the mean number of seeds plus the entropies of the two masks. Average over $F-1$ pairs of frames and put $x=\min\{1/2,\mathbb E U^{=}/[3N(F-1)]\}$. The two masks collectively use at most twice the total count of defects, so

$$
S_B\le \mathbb E_Q K(G)+6N h_2(x).
$$

The masks at two times are an **encoding proof**. They are not extra storage supplied to the universe.

We must bound the number of seeds under the actual selected graph distribution. A cycle splits into at most two under squaring. For a uniform permutation on $N$ elements,

$$
\mathbb E_{\rm unif} z^{k(\pi)}
=\frac{z(z+1)\cdots(z+N-1)}{N!}.
$$

Insert each new element as a singleton cycle or immediately after any existing element in its cycle. This proves the product and connects with the [Feller construction](https://arxiv.org/abs/1907.09587). At $z=N$ it is $\binom{2N-1}{N}<2^{2N}$. The three moves are independent before connectivity conditioning, which increases this moment by at most $N$. The probability ratio in Section 3 gives another factor at most $2^{c_+}$. Applying Jensen's inequality to the logarithm yields

$$
\mathbb E_Q K(G)\le
\frac{2(c_++\log_2 N+6N)}{\log_2 N}.
$$

Combining these estimates proves

$$
\lim_{N,F\to\infty}\frac{S_B}{N}=0
\quad\text{for fixed }\beta>0,\quad \eta\ge0,\quad \eta\ne1.
$$

Both sizes must grow. No order of these two limits is needed. In deriving the limit one uses that $h_2$ is increasing on $[0,1/2]$, where the upper bounds on the error or defect fractions eventually lie. At $\beta=0$ the moving entropy is instead $3\log_2\binom{2N}{N}$, approaching six bits per cell.

### Meaning for memory and quantum readout

Suppose $k$ independent fair event bits $Y$ remain independent of $G,A$, and a reader can estimate each one from a specified snapshot and that side information with mean bit error $\epsilon<1/2$. For classical data,

$$
k[1-h_2(\epsilon)]\le I(Y;B_t\mid G,A)\le S_B .
$$

Indeed, given the estimates, an error bit specifies the true bit. Bound the conditional entropy of the error vector by summing its individual entropies and apply concavity. Thus the density $k/N$ of recoverable additional bits tends to zero at fixed error below chance. The condition concerns an ensemble in which the stated law of the registers holds. Injecting arbitrary new inputs can change that law.

A restricted quantum extension is possible. Promote the basis permutation to a unitary. For any encoding of the independent classical bits whose conditional average state has the above diagonal, its von Neumann entropy is at most the entropy of that diagonal. With the same classical side information, the Holevo bound limits the accessible information of a joint readout by this entropy. For distinct measurements requested one bit at a time, conditional independence of the source bits gives $\sum_j I(Y_j;B_t\mid G,A)\le I(Y;B_t\mid G,A)$ by the chain rule and strong subadditivity. Applying data processing to each decoder gives the same lower bound, as in [Nayak's random access argument](https://arxiv.org/abs/quant-ph/9904093). No extra entangled memory is supplied to the reader. This conclusion requires the diagonal assumption. It does not derive a classical basis, quantum probabilities or one realized outcome.

These results do not limit bits already stored in $G,A$, the accumulated output of an external reader with its own memory, or the number of distinguishable events in a sparse subsystem. A short conditional description of the mobile field also need not be easy to compute.

## 6. Is a history law different from a boundary condition?

### A rival with exactly the same predictions for a fixed duration · E2

Let $x=(G,A,B_0)$, and let $\Phi_F(x)$ be the full deterministic history of length $F$. Prepare the initial data with probability

$$
\nu_F(x)=Z_{\beta,\eta}^{-1}U(x)\,2^{-\beta H_\eta(\Phi_F(x))}.
$$

Remove the history weight and simply run the reversible update. The resulting probability of every trajectory is exactly $Q_{\beta,\eta}$. The same construction can use a specified frame in the middle, since the map is invertible. This includes the graph distribution. A rival restricted to a fixed independent graph prior and a local thermal preparation need not have this freedom.

If the same intervention or observer selection is applied to both sampled populations, the resulting joint probabilities also coincide. For example, drawing the starting state and replacing two tags during a later comparison is common to both. Rescoring entire histories after changing a control defines a different response rule. It cannot be inferred from the passive weights and would require its own causal and no-signalling analysis. The preparation above can be very nonlocal and expensive to specify. The equivalence gives no derivation of a simple low-entropy Big Bang.

### A consistency test that the finite law fails · E2

Could these probabilities describe arbitrary observation windows of **one** universe with no designated endpoints? Marginalizing the final frame from a length-$F+1$ distribution must then recover the length-$F$ distribution for the same start. Write $h_t=M_t-\eta D_t$. The ratio of the two probabilities for the same initial data is

$$
\frac{\nu_{F+1}(x)}{\nu_F(x)}=\frac{Z_F}{Z_{F+1}}\,2^{-\beta h_F(x)} .
$$

For positive $\beta$ this ratio equals one everywhere only if $h_F$ is constant. The dynamics is onto. A frame with all six slots matching their tags and one with every slot wrong are both allowed and have scores 0 and $6N$ for every $\eta$. Thus even consistency under one extra frame fails. This is an obstruction to treating these finite measures as interchangeable windows. Calculations at a specified physical duration remain valid.

A simple example uses the two phases of the first competitor in Section 3. Starting with the perfect frame or with the four-error frame gives equal odds for six frames. For seven frames the odds of starting perfect become $2^{4\beta(1-\eta)}$ to one, or **16 to 1** at the agreement benchmark. Extending a mathematical score changes the selected ensemble. Watching an already prepared system for longer cannot change the odds of its recorded initial state. This is a test of the probabilistic interpretation, with no backwards intervention implied.

### Repair by a stationary limit · E2

Hold $N$ fixed. The joint update is a permutation on a finite set, partitioned into cycles. Extend the history length and sample the origin uniformly in the resulting window. For a cycle of period $p$ the total score is $F$ times its mean score plus a remainder bounded by $p$ times the frame score range. At fixed positive $\beta$, cycles above the smallest mean therefore lose all probability as $F$ grows. Randomizing the origin makes any limiting distribution uniform within each surviving cycle. Relative weights **between** tied cycles may depend on the subsequence. This construction removes the privileged first frame but retains a choice of closed finite dynamics.

- **Below the tie**, every cycle has mean $M_t\ge2$ and the first competitor attains mean score $2(1-\eta)$. Any minimizing cycle must have mean $M_t=2$. Every adjacent pair of its frames must therefore attain $M_t+M_{t+1}=4$. Exactly four transported slots cross the reference classes and no same-class slot can carry an error. All wrong entries must arrive on crossing routes. Only one move colour can cross, with at most two incoming slots at any cell. Hence at most two of six entries are wrong at a cell. Every cell reflects. The update on this orbit is $PJ$ and $(PJ)^2=1$. The period divides two.
- **Above the tie**, minimizing the mean requires every pair to be unequal at every frame. The four-step proof applies throughout. The period divides four.
- **At the tie**, minimizing the mean requires only $W_t=0$ throughout. The twelve-step orbit survives that criterion. We have no general upper bound independent of $N$ on the period in this case.

These are conclusions about a particular order of limits. We have not exchanged fixed-size infinite time with an infinite network limit. Away from the tie, the selected closed cycles can transmit a signal or encode a clock phase. A record of arbitrarily many distinct successive states cannot accumulate inside a state that repeats in at most four steps. An external counter keeping track of the repetitions would add memory.

## 7. What remains of the proposal?

[Margolus](https://arxiv.org/abs/0806.0127) discusses reversible computation by collisions and transport. [Garrahan et al.](https://arxiv.org/abs/0810.5298) study transitions between active and inactive trajectory ensembles. [Buča et al.](https://arxiv.org/abs/1901.00845) solve a large-deviation problem for a reversible cellular automaton with stochastic boundary driving. [Gutiérrez et al.](https://arxiv.org/abs/2304.13754) study rare deterministic trajectories via modified dynamics. The closed model here has no stochastic boundary and its response score measures a switch under changed input. It is different from a count of all dynamical activity. The finite counting argument, tied exception, four-step bound and memory encoding address this specific proposal. No priority claim is made.

| Direction in V1.0 | Result of the attack | Missing physical step |
|---|---|---|
| Space and dimensions | Even very long histories cannot select the tested family of spaces, including a large lattice chosen among the active links. | Explain the measure on elementary moves or derive spatial distances from different collective variables. |
| Time and entropy | Reversal is exact. Consistent stationary limits away from the tie have periods dividing two or four at fixed size. | A step and time order are inputs. A thermodynamic gradient, proper time and cosmic expansion remain unexplained. |
| Quantum measurement | The reversible basis dynamics has a unitary realization. The information bound survives a specified diagonal constraint. | No selection of a basis, definite quantum outcome or unique history follows. |
| Consciousness | Nearly perfect copying or nearly maximal response is compatible with very little additional memory per cell. | Tests of subjective experience and report require independent evidence. Neither low entropy nor repetition decides whether there is a subject. |
| Self and memory | Reusing every mobile register prevents silently counting an external transcript as internal memory. | Static tags, graph information and sparse observers are outside the density conclusion. Identity across a cycle remains open. |
| Access beyond a local observer | The entropy test allows a collective decoder with all mobile registers. | Such access has not been physically derived. No access to other histories or higher-dimensional experience is implied. |
| Causality and agency | A controlled change can alter almost every tested output even on a four-step orbit. | An external variation of a tag supplies no internal choice mechanism or evidence of free will. |
| Ontology | A finite history law has an exactly equivalent, generally complicated preparation. | It does not select why one reality is experienced. A history-dependent intervention rule would be additional physics. |

**Physical limits.** A local change travels at most one graph step per update. This cannot be identified with a relativistic speed limit without a physical metric, clocks and a mapping to matter. Three conserved counts do not provide a stress-energy tensor or gravitational dynamics. All entropy bounds refer to specified ensembles and partitions. Fine-grained entropy is conserved in the fixed reversible dynamics. Selection of a low conditional entropy ensemble is distinct from production of heat. No claim is made about an equilibrium fluctuation rate in our universe. The importance of specifying what one conditions on also arises in [Wolpert, Rovelli and Scharnhorst](https://arxiv.org/abs/2507.10959).

**What would change the verdict?** A configuration violating the score minima or the four-step implication under the exact switch rule would invalidate a proof. A proposed natural realization would first need independent calibration of its reference bits, available moves, conservation sector, weight and sampling procedure. The predicted frequencies concern uniformly sampled cells and frames. For a subset of probability $p$, a uniform failure bound $q$ gives only $\min(1,q/p)$ after selection. Extremely rare observers may evade it. No such physical realization is identified here. This is E2 and E4 work with a restricted E3 quantum consequence. There is no new E1 observation or experimental confirmation.

**Next central test.** A genuinely different proposal must explain why the same physical degrees of freedom that transmit signals also determine which links exist. Allow the links to evolve reversibly under the same conservation law as the records. Count the memory carried by the links, include any clock and test whether short recurrent configurations can still match the best score at modest probability cost. Demand consistency across observation windows and a difference from a physically restricted boundary preparation. Changing the graph at each step by an outside random draw would silently introduce another source of information.

## 8. Reproduction and error checks

Run `python3 experiments/recurrent_records.py` with assertions enabled and compare with [the saved output](../experiments/recurrent_records.json). See the [offline verifier](../tools/verify.py), [figure source](../tools/recurrent_figure.py) and [replay instructions](../REPRODUCING.md). The calculations use the Python standard library. No private inputs, experimental measurements or random sampling enter the replay.

- Check both reference values against all 64 local configurations. Test inversion, charge balance, response, the two-frame mismatch inequality and mask reconstruction on the explicit histories. Count the individual allowed moves and the permutation cycle moment directly at sizes 4, 6 and 8.
- For the tied graph use a separate bit representation to trace every orbit of all $\binom84^3$ allowed moving fields. This is an exhaustive census at one graph and labelling. The analytic spatial and asymptotic bounds have separate proofs.
- Exchange one zero and one one within the first colour in all 256 such choices of a specified 16-cell alternating example. Of these preparations, 240 have at least one failed four-step comparison within 13 frames. The exact recurrence needs its hypotheses. The bound with defects and the two-mask reconstruction are checked in every case.
- The verifier uses an independent update for the twelve-step example and recomputes the finite bounds. The stored logarithmic costs are rounded to nine decimal places and probabilities to twelve. Small examples test identities and exceptions. They do not establish large-size limits.
