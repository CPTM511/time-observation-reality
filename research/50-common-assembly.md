# Did the same events build all three records?

**Research note 50 · 2 January 2027 · v0.2.0-alpha.50**

[Figure](../figures/common-assembly.svg) · [Program](../experiments/common_assembly.py) · [Results](../experiments/common_assembly.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

Three pieces of matter grow together. Each carries a long sequence of marks. Look at any of them and you can read the same sequence. Watch a new mark appear on all three. How confident should you be that you have seen a step in the **formation of a common history**, rather than a temporary replacement during repeated dismantling and repair?

We construct two reversible worlds in which **every film of up to 101 consecutive frames has exactly the same probability**. A frame can contain all the visible material, including every mark on all three bodies. Yet in one world **99.90%** of changes pass a test for building a lasting history. In the other **0.10%** do. The two probabilities concern the history of assembly. Individual marks are accurate in both worlds.

The distinction is testable. In these examples the shortest distinguishing film spans 102 frames. Sampling just the two endpoints and remembering one bit can extract all its distinguishing power, given an accurate clock. In general the interval of exact agreement can exceed **any proposed finite observation time** if the hidden dynamics are unconstrained. Different models are needed for different intervals. No single pair with identical probabilities for every finite film could disagree on an event defined by those visible trajectories.

![All three transmission laws agree on films of 101 frames. A film including both changes across a pause can reveal the difference. The fraction of changes retained in a new assembly varies from 99.90 percent to 0.10 percent.](../figures/common-assembly.svg)

## 1. A candidate foundation and a way to lose · E6

Suppose a universe consists of relations that can bind and separate in reversible encounters. The contacts that create stable groups also rearrange the alternatives carried by free material. Perhaps that single process allows the same event to become a property of several bodies while old discrepancies leave in other degrees of freedom.

The primitive proposal supplies an incidence rule, an order of neighboring encounters up to reversal and weights on whole histories. It supplies no spatial dimension, absolute clock, permanent sender or preferred endpoint. Propagation through successive contacts might yield a geometry. Recurrent changes might serve as clocks. If separate bodies can infer which side of their present state contains the events that built them, they might share a direction of time. Repeatedly accessible alternatives could help explain agreement on quantum observations. Control based on those alternatives could support agency and continuity through physical change. A probability rule, a unique quantum outcome and any relation between control and experience are still missing.

**Defeat test.** Start with the ability to identify a body and a change using just its material. Include all attempts at formation, all losses and the physical time reverse. If an equally reversible rival has the same observable record of growth but a radically different origin for those records, an inference from observation alone fails. If good performance requires a special allocation of physical states, the origin of that allocation becomes part of the question. Finally, remove the transfer of the event itself.

This follows [note 49](49-reusing-records.md), where accurate rewriting conserved every initial discrepancy. We allow the material to form from zero length and export its old content. [Note 42](42-twin-origins.md) tested passages in which **no** step could be lost. We allow arbitrarily many retreats and ask about the history of the entries that survive. The answer changes even in ordinary equilibrium.

## 2. A test that counts failed attempts · E2

### The statement an observer makes

Let $n$ be the number of rows of material in each of three separate strands. A row adds one unit to each strand. Only the exposed end can change. Growth adds a row, retraction removes one, and a wait leaves the row count unchanged. Take $n=0$ as absence of these objects and $n=N$ as a specified complete length. There may be many microscopic states for each $n$. These levels are a physical assumption, with $N$ fixed before inspection.

A reader sees two adjacent frames of one strand. If the length changes, orient the comparison **from shorter to longer**. All three readers can make this choice separately. In that orientation consider a change from $n$ to $n+1$. We distinguish three questions.

1. **Origin.** Looking back from the shorter frame, including that frame, was the most recent boundary $0$ rather than $N$?
2. **Retention.** Looking forward from the longer frame, does the system reach $N$ before it returns to $n$? This asks that the new row and the whole prefix survive unchanged.
3. **Content.** Was the target event actually responsible for the shared value in each row, including under a change of that event?

Call a change **retained in a new assembly** when it passes 1 and 2. We give 3 its own intervention test. The distinction matters. Even a mark that fails 1 or 2 can encode its immediate cause correctly. The history tested here consists of the last surviving writes in order, not every attempt that ever occurred. A later erasure after reaching $N$ is allowed. We neither call this eternal memory nor assume that a coordinate called the future is already available to the reader.

### One count per interface

Use stationary sampling, unit time steps, no jumps over levels and a finite chain in which both boundaries are reached recurrently. Write $c_n>0$ for the unconditional frequency of $n\to n+1$ per tick in an arbitrary coordinate orientation. In stationarity the reverse crossing has the same rate, by balancing the indicator of length above $n$. Let $J$ be the rate of passages from zero to full, counted once on reaching full for the first time since the last zero. Repeated visits to either boundary count only once until the other is reached.

During each such passage take the **last** upcrossing of each interface. Its row survives to completion. Every earlier upcrossing there has lost its row. Conversely a change passing 1 and 2 is one of these last crossings. This establishes, by counting along the trajectory,

$$
F_n=\frac{J}{c_n},\qquad
F=\frac{NJ}{\sum_{n=0}^{N-1}c_n},\qquad
D=2\sum_{n=0}^{N-1}c_n,\qquad
P_{\rm inspection}=DF=2NJ .
\tag{1}
$$

Here $F_n$ is the fraction passing at interface $n$, $F$ the fraction among all changes, and $D$ the fraction of ordinary adjacent pairs that show a change. An incomplete passage at either end of a finite sample contributes at most one crossing per interface per end to this count. Reversal symmetry gives the same success fraction for the physically reversed film, so (1) applies to the readers' length comparison. Silence is a failure in $P_{\rm inspection}$. The units of $J,c_n$ are counts per tick. Fractions are dimensionless.

This argument allows motion within levels, memory of earlier changes and arbitrary returns. Prefix integrity is essential for the material interpretation. Replacing underlying units without tracking their identity would require a different audit.

### What if the complete dynamics have no time-odd variable?

Suppose now the full finite microscopic chain has stationary distribution $\pi$ and transition probabilities $P_{xy}$ satisfying $\pi_xP_{xy}=\pi_yP_{yx}$. The projection to lengths need not be Markov. Then

$$
\boxed{\quad \sum_{n=0}^{N-1} F_n\le 1,\qquad F\le 1/N .\quad}
\tag{2}
$$

**Proof.** Set $h(x)$ equal to the probability of reaching full before empty with the present state included. Its boundary values are 0 and 1, and it is harmonic elsewhere. The rate of successful departures from zero is $\sum_{x:n(x)=0}\pi_x\sum_y P_{xy}h(y)=J$. By stationarity this equals the flux on the full boundary in the opposite potential difference. Expanding the square gives

$$
J=\frac12\sum_{x,y}\pi_xP_{xy}[h(x)-h(y)]^2 .
$$

This energy is minimal among functions with the same boundary values. For a perturbation vanishing on the boundary, the cross term vanishes by detailed balance and harmonicity. Use a trial function constant on each level with successive increments $c_n^{-1}/\sum_i c_i^{-1}$. Its energy gives

$$
J\le\frac{1}{\sum_n 1/c_n}.
$$

Substitute into (1) and apply $(\sum c_n)(\sum 1/c_n)\ge N^2$. This is the disjoint-cut resistance argument of [Nash-Williams](../evidence/sources/U.md#u406), with the finite form derived here. See also [U407](../evidence/sources/U.md#u407) and the transition path framework in [U302](../evidence/sources/U.md#u302).

A symmetric nearest-neighbor walk on a line with reflection by holding at the ends has constant traffic and a linear hitting probability. It saturates (2). At 32 rows, one in 32 changes belongs to a surviving assembly. The probability of reaching the other end with no retreat after the first upward move is only $2^{-31}$. Confusing the first attempt with the surviving record can give a very large error. With $N=1$ every crossing succeeds.

A velocity that changes sign under reversal invalidates the use of ordinary detailed balance on the complete state. Observing only even variables does not restore the Markov property. This is where the two candidate worlds part company.

## 3. One contact makes three bodies and writes a relation · E2, E3 and E4

### Material and information

A state contains three disjoint paths of bound units of length $n$ and an inaccessible list of expelled material. At zero length there are no paths. The first contact makes three separate units. Subsequent contacts can add one unit to each exposed end. A bound unit cannot be removed through the interior. The support and continuity of a body are defined by its bonds before consulting its contents. The three positions in a contact are interchangeable. No path is given a special job as a source or an observer. The ends are distinguishable by their binding ports. This supplies a valence, a way to recognize the tip, a rule synchronizing the three ends and a strong form of stability. The model has no theory of the distance separating the paths.

Each growth contact has eight independent binary alternatives, uniform at that contact,

$$
(a,b,u_1,u_2,u_3,z_1,z_2,z_3).
$$

The event is whether two incoming orientations agree, $X=a\oplus b$, with 1 for disagreement. Put $Y=a$. Neither separated incoming orientation alone predicts $X$. The symbol $\oplus$ means addition modulo two. Unit $i$ arrives with an arbitrary internal value $z_i$ and a frame bit $u_i$. The binding operation leaves

$$
\text{bound unit }i=(u_i,u_i\oplus X),\qquad
\text{expelled material }=(Y,z_1,z_2,z_3).
\tag{3}
$$

The reader compares two features of its own unit. A simultaneous reversal of both features changes nothing. This readout needs no agreement on an absolute direction. The target $X$ is invariant under a common reversal of the two incoming orientations. It still presupposes a local comparison at contact. With $X$ fixed the three units have independent private frames. They have disjoint support and separately readable records. Their readings are correlated without conditioning.

Every allowed output reconstructs $X$ from a unit and $a=Y,b=X\oplus Y$ from the corresponding expelled part. All old $z_i$ are recovered. Retraction returns the expelled material for the top row and undoes that row. No permanent sender, ready lamp or previously calibrated display is used. The cost lies in having a place for the displaced material, the allowed output relations and the statistics of successive contacts. The expelled parts are arranged for exact return in reverse order. This is a substantial physical restriction.

**Remove the transfer.** Write $Y$ on all three units instead, expelling $(X,z_1,z_2,z_3)$. Since $X,Y$ are independent fair bits, the entire law of the bound and expelled material, with the incoming pair excluded, is unchanged. The same is true of movies of this material of any duration under the growth rules below. Couple the two laws by exchanging the input coordinates $X,Y$. Now vary only $b$ while keeping every other contact variable and the length history fixed. In (3) all three readings switch in all 256 cases. In the control none switches. The effect lasts until the row is removed. This is a paired intervention on possible incoming states. It does not produce the experimenter who can choose them.

### Where did the extra capacity come from?

If the only retained degrees are the three new units, each with four states, and an expelled part with $w$ states, the dimension for correct records of a fixed $X$ is $2^3 w$. There are 128 incoming alternatives for each $X$. A reversible operation with the input law above is therefore bounded by

$$
\Pr(\text{all three read the event correctly})\le \min(1,w/16).
\tag{4}
$$

For a closed embedding of the 256 inputs one must have $64w\ge256$. For classical states the bound follows by counting distinct outputs. With a quantum isometry and orthogonal input alternatives of equal prior weight, sum the success probabilities for each event over the corresponding orthonormal images. This sum cannot exceed the trace of its success projector, $8w$. Divide the total by 256. Include any other writable system in $w$. The projection is onto correct simultaneous readings in the specified basis. An uncounted reservoir, a different input distribution or acceptance only on selected contacts changes the test.

| States of the expelled part | Maximum joint fidelity | Correct inputs in a reversible assignment |
|---:|---:|---:|
| 4 | 25% | 64 of 256 |
| 8 | 50% | 128 of 256 |
| 12 | 75% | 192 of 256 |
| 16 | 100% | 256 of 256 |

To attain the intermediate bounds, allocate distinct correct outputs to as many inputs per value as possible, then inject the remaining inputs into outputs with inconsistent readings. For $4\le w\le16$ there are $48w$ such outputs and at most $256-16w$ remaining inputs. The table is checked by explicit assignments. Equation (3) attains the last line. The unconstrained output space at that line has dimension 1,024. Its allowed image has dimension 256. Relative to an unrestricted uniformly weighted output, two bits of constraints have been supplied per row. A reversible circuit on a fixed larger space could supply two ready bits instead, or a physical law could restrict allowed states. Ordinary reversibility does not choose the restriction.

The same rank proof for $m$ rows gives the ceiling $\min(1,(w/16)^m)$ when all $256^m$ alternatives are equally likely, all designated records must be correct and the entire remaining space has dimension $w^m$. Allowing rejected attempts to leave side information would require counting it. This argument concerns capacity, not an energy or heat measurement.

## 4. Two physically reversible histories with the same short films · E2

### A complete rule including the turns

Take $H\ge2$ intervals of $L\ge1$ rows each. There are $H+1$ stopping lengths $jL$, $0\le j\le H$, and $N=HL$. The length moves one row per tick between stops. At a stop it is visible for $S\ge1$ consecutive frames including the arrival. The next frame changes length by one. Thus arrivals are $T=L+S-1$ ticks apart.

At an interior stop $j$ the motion continues in the incoming direction with probability $\tau_j>0$, reversing with probability $1-\tau_j$. At the two ends it always reverses. These probabilities have no dependence on the letters. A letter is one complete allowed output of (3), including its expelled part. Append a fresh uniform letter on each growth step and undo the last letter on retraction. This is one time-homogeneous rule with an internal phase of the passage. It supplies a common motion of the three tips and scheduled pauses. We have yet to derive either from binding alone.

At the stops use the $2H$ possible directed traversals of adjacent stops, each with probability $1/(2H)$. This distribution is invariant. At an interior stop each outgoing traversal receives weights $\tau_j$ and $1-\tau_j$ from the two incoming traversals. At the ends there is a single reversal. Choose the within-traversal phase uniformly from $0,\ldots,T-1$. Given the length, take the current word uniform among $B^n$ possibilities with $B=256$. A uniform append and a deterministic deletion respectively map this law to the appropriate uniform law at lengths $n+1$ and $n-1$. This defines a stationary model without selecting the empty configuration as a starting time.

**Physical reversal.** A stop transition $i\to j\to k$ has the same weight as $k\to j\to i$, with velocity reversed. On a single growth step the weight of a specified word and the extra letter is $B^{-n}/B=B^{-(n+1)}$, exactly the reverse weight of a specified longer word and deletion. The equal holding lengths reverse as well. A whole finite path and its reversed path therefore have the same weight. Even the unobserved stopping times and registers must be reversed. The path law is time symmetric. A claim of ordinary detailed balance on length and word alone would incorrectly discard the incoming velocity.

**Where do the draws live?** For a closed, deterministic realization, consider the chain at arrivals with state $x=(i,j,k,w)$, storing previous, current and next stops and the present word. The next state has overlapping stops and a word updated by $L$ letters. The reversal $\Theta$ swaps $i,k$. Denote the arrival kernel by $P$ and its stationary weights by $\pi$. The identities just proved give

$$
\pi_xP_{xy}=\pi_{\Theta y}P_{\Theta y,\Theta x},\qquad \pi_{\Theta y}=\pi_y.
$$

For each state add a unit square. Partition its first coordinate into intervals of lengths $P_{xy}$ with left endpoints $l_{xy}$. On the strip for $y$ send $(x,u,v)$ to

$$
\left(y,\frac{u-l_{xy}}{P_{xy}},
  l_{\Theta y,\Theta x}+vP_{\Theta y,\Theta x}\right).
$$

The images partition the target square horizontally up to null boundaries. The Jacobian is $\pi_x/\pi_y$, so weighted area is invariant. Swapping $u,v$ and applying $\Theta$ conjugates this map to its inverse. Initially uniform area gives the required conditional branch probabilities because the rescaled first coordinate stays uniform. Insert the fixed $T$ frames between arrivals using the two adjacent words and their prefixes, retaining the phase. Reversing a film reflects the phase within the holding interval and retraces the unit steps. This construction trades independent draws for unlimited precision and a prescribed partition of phase space. It is related to [multibaker maps](../evidence/sources/U.md#u208). It does not explain the physical origin of unlimited information.

### The exact observational equivalence

A frame exposes all three strands and may even include the expelled list. Hide the microscopic turn state and the square. A change into a stop, its $S$ frames there, and a change out of it take **$S+2$ frames**. Every shorter consecutive film can show motion on at most one side of any stop. Its distribution is determined entirely by the uniform traversal, phase, and the conditional word process along a single traversal. These are independent of all $\tau_j$. This also covers $L=1$ and $S=1$.

For two constant transmission probabilities $t,u$, the total variation distance between film laws of length $S+2$ is exactly

$$
\boxed{\operatorname{TV}_{S+2}
=\frac{H-1}{HT}|t-u|.}
\tag{5}
$$

Only a film beginning one frame before arrival at an interior stop can see both changes. Its probability is $(H-1)/(HT)$, from the uniform traversal and phase. The revealed decision is Bernoulli. Given the decision, both models generate the same words. The length sequence identifies the decision and whether the film was informative. The total variation is therefore the product in (5). At the endpoints reversal is compulsory. For a protocol triggered on a known approach to an interior stop the conditional distance is $|t-u|$. A trigger with a long observation history must count that history too.

### How much does the reader need to remember?

**One bit is sufficient at the first informative delay.** Sample just the two lengths $n_0,n_1$ at the ends of $S+2$ frames, separated by $S+1$ ticks. At the first reading store

$$
b(n_0)=\left\lfloor n_0/2\right\rfloor\bmod 2.
$$

At the second reading compare it with $b(n_1)$. For an informative film, continuation changes length by two in either direction and therefore flips the bit. A reversal restores the original length and preserves the bit. For the remaining starting phases the film probabilities are identical in the two models, so those contributions cancel in the difference of output probabilities. Thus the binary decision has exactly the full distance in (5). With no retained first measurement or other history a single length sample has zero distinguishing power. The comparison presumes reliable local counting and the required delay. Only the stored *reading* costs one bit here. No autonomous clock or counter has been provided for free by the derivation.

**Waiting longer can substitute for choosing when to look.** For $1\le q\le L$, take $S+1+q$ frames. Exactly $q$ start phases per interior arrival include both changes at that stop. Such a window cannot include both changes at two stops. For a window spanning the stop, let $i,j$ be the strictly positive numbers of steps before and after the pause. They sum to $q+1$, and each is at most $L$. Continuation gives absolute length difference $q+1$, while reflection gives $|i-j|<q+1$. The other start phases again contribute identically. Testing the two endpoint lengths for absolute difference $q+1$ therefore attains the upper bound from counting informative starts,

$$
\operatorname{TV}_{S+1+q}=\frac{q(H-1)}{HT}|t-u|.
\tag{5a}
$$

One bit need not suffice for this longer delay. The sufficiency of the two endpoints assumes a known interval and accurate lengths. It permits a passive observer at a single strand to attain the same distance as one watching every visible piece of matter.

An instrument may process the visible film coherently, including adaptive processing of earlier frames. For passive access, each film $z$ gives a fixed final probe state $\rho_z$ under the same protocol in either model. Half the trace norm of $\sum_z(P(z)-Q(z))\rho_z$ is at most the classical total variation by the triangle inequality. Reading the lengths already attains (5). This does not bound a probe that changes the turn or measures hidden motion directly. The specification of an instrument matters in the general quantum problem [U411](../evidence/sources/U.md#u411).

## 5. How different can the underlying histories be? · E2 and E4

Let $R_j$ be the probability of hitting the full end before the empty end after arriving at stop $j$ from below. Let $Q_j$ give the corresponding probability on arrival from above. Write $\eta_j=(1-\tau_j)/\tau_j$. Then $R_H=1$, $Q_0=0$ and for $1\le j<H$,

$$
R_j=\tau_j R_{j+1}+(1-\tau_j)Q_{j-1},\qquad
Q_j=(1-\tau_j)R_{j+1}+\tau_jQ_{j-1}.
$$

Adding gives $R_j-Q_{j-1}=R_{j+1}-Q_j=R_1$. Subtracting the first equation from $R_{j+1}$ gives $R_{j+1}-R_j=\eta_j R_1$. Therefore

$$
R_1=\frac{1}{1+\sum_{j=1}^{H-1}\eta_j}.
\tag{6}
$$

This resistance-like sum is familiar from persistent walks and lifted sampling algorithms [U309](../evidence/sources/U.md#u309), [U342](../evidence/sources/U.md#u342). Here it has a direct interpretation for surviving material.

There is one departure from zero per $2HT$ ticks in stationary rate units. Each individual row interface also has upward frequency $1/(2HT)$. Consequently

$$
J=\frac{R_1}{2HT},\qquad F_n=F=R_1,\qquad
D=\frac{L}{T},\qquad P_{\rm inspection}=\frac{L}{T}R_1.
\tag{7}
$$

**Separate the past from retention.** Consider an upward change on the traverse from stop $k$ to $k+1$. Reverse the path from this traverse. The probability the last boundary was empty is $1-Q_k$, namely

$$
A_k=\frac{1+\sum_{j=k+1}^{H-1}\eta_j}{1+\sum_{j=1}^{H-1}\eta_j}.
$$

The chance of reaching full before undoing the new row is the same hitting problem with lower end at stop $k$, since a return traversal will undo the row. It is $1/(1+\sum_{j=k+1}^{H-1}\eta_j)$. The choices on the two sides are independent given the directed traversal. Their product gives (7), even conditional on the visible word in the two frames. For constant transmission the average origin probability over all intervals is $(1+F)/2$. On the **last interval**, origin alone has probability $F$. Thus the difference between the two worlds persists even for a purely retrospective question there. On the first interval origin is certain and all uncertainty concerns survival.

### A finite example

Take 1,000 intervals of 10,000 rows each. Each stop lasts 100 visible frames. A complete assembly has ten million rows. All probabilities below follow from the stationary law. None conditions on finding a successful passage.

| Chance of continuing through an interior stop | Last boundary empty, among changes | Retained in a new assembly, among changes | Retained in a new assembly, all inspections | Empty-to-full passages per million ticks in one coordinate direction |
|---:|---:|---:|---:|---:|
| 99.9999% | 99.9501% | **99.9002%** | 98.9209% | 0.0494604 |
| 99.9% | 75% | **50%** | 49.5099% | 0.0247550 |
| 50% | 50.05% | **0.10%** | 0.09902% | 0.00004951 |

A change is visible in 99.0197% of inspections in all three worlds. If a reader also requires the longer length to exceed half capacity, the fractions of **all** inspections passing both tests are respectively 49.4604%, 24.7549% and 0.04951%. The calculation allows long separate bodies. Each successful assembly yields many retained changes. The table counts their frequency separately from the rate of completing new assemblies.

The first and last models have distance zero for any 101 consecutive frames. For 102 frames sampled without a trigger the distance is about **0.00004946**. With a correct trigger the distance is **0.499999**. To convert those distances to the optimal success probability for choosing between equally probable models use $(1+\operatorname{TV})/2$. A single triggered film then gives just under 75% success. Without a trigger, two full length readings 10,099 ticks apart give **74.73%** success by (5a). No finite cutoff common to *all* models can certify that the changes have the desired history. For any proposed cutoff choose $S$ at least that long, take $L$ much larger so that waiting is infrequent, take $H$ large and compare $\tau=1/2$ with $\tau$ sufficiently close to one. Equations (5)–(7) give the separation.

**Remove the persistence completely.** Build an ordinary Markov chain on the visible material using just its stationary one-step conditional law. Physical reversal makes the visible pair distribution symmetric. This chain is therefore reversible and has the same single frames, adjacent pairs, holding frequencies and crossing rates. With the velocity removed, lengths move by symmetric edge traffic, and the hitting probability $n/N$ is harmonic because upward and downward move probabilities at each interior length are equal. The retained fraction is exactly $1/N$, here **one in ten million**. It generally fails to reproduce longer films. The 50% model in the table is the stronger observational competitor. It keeps motion within each interval and matches all 101 frames.

### Could one direction last indefinitely?

In the finite model the strands return to zero repeatedly. In the balanced ensemble every increasing film is as probable as its reverse. A pair of frames enables a common choice of direction by the growth convention. A single frame supplies no coordinate sign. In particular the high successful fraction can include what a fixed external orientation would call the dismantling of a past assembly, viewed in reverse.

There is a more demanding limit. Keep the transmission rule at each finite stop fixed and send the final stop to infinity. For a specified outward traversal of a fixed interval, ask whether the last boundary on its smaller side is zero and the new row remains present through reaching every larger finite size on its other side. The finite tests are nested as the upper boundary grows. Conditional on the traversal, transitions at any finite interior stop and their reversed probabilities are unchanged. The incoming and outgoing halves can be generated separately from that traversal. By continuity of probability,

$$
F_\infty=\left(1+\sum_{j=1}^{\infty}\frac{1-\tau_j}{\tau_j}\right)^{-1}.
\tag{8}
$$

Reaching an arbitrarily high stop before undoing the row is equivalent here to never undoing it on an escaping path. With positive transmission at every finite stop there is zero probability of staying forever in a bounded interval without exit, by repeated finite trials. The comparison uses a conditional path law at a specified traversal. A uniform probability on all directed traversals of the unbounded line does not exist.

* At **any constant** $\tau<1$, the fraction tends to zero, however impressive it is at finite length.
* A positive limit requires a finite sum of turning odds. This is equivalent to a nonzero product $\prod_j\tau_j$, since $-\log\tau_j=\log(1+\eta_j)$ and the latter is comparable to $\eta_j$ near zero. In fact at each new upward run the chance of never turning is bounded below by that product. The chance of infinitely many failed upward runs is zero. Downward runs must turn by zero. Eventual uninterrupted motion is built into the surviving family.
* For $\eta_j=1/[j(j+1)]$ the sum telescopes to one and $F_\infty=1/2$. This rescue imposes progressively more persistent motion with size. A uniform nonzero turning probability at an infinite subsequence destroys it.

One must specify which limit is meant. For each finite world the probability of **eternal** retention is zero. Equation (8) moves the boundary away before requiring permanent retention. A scale-free origin measure over observers has yet to be derived.

## 6. The price of apparent spontaneity · E2 and E4

**Count the histories differently.** Equal crossing traffic in (7) is an assumption with consequences. At length $n$ there are $B^n$ possible complete words. In the high-performing example each particular word therefore has crossing weight proportional to $B^{-n}$. Large numbers of words do not automatically put most of the traffic at large lengths. The assumed transition law precisely compensates for them.

Consider the alternative of **equal upward traffic per possible shorter word**, aggregated over the new letter. Its distribution of interface indices among upward crossings is $q_n=B^n/Z$ with $Z=\sum_{j=0}^{N-1}B^j$. This is one specific competing measure. Uniform weights on states alone do not fix the rates of leaving those states. For any model satisfying the counting argument (1), including models with hidden velocity, write $p_n=c_n/\sum c_j$. Since $J\le\min_n c_n$,

$$
F\le N\min_n p_n .
\tag{9}
$$

Thus under the alternative measure $F\le N(B-1)/(B^N-1)$. Even for only 100 rows and 256 letters this is about $3.82\times10^{-237}$. The earlier numerical table uses a different size. The alternative can be realized by a reflected walk that chooses uniformly among the parent and all children on a tree of words, giving equal equilibrium flow on each edge. It has the identical contact alphabet. The rarity comes from how many different levels must be traversed for the history to count.

**How little must this alternative be changed?** For $F\ge f$ one needs $p_n\ge f/N$ for every $n$. Minimize the divergence in bits $\sum_n p_n\log_2(p_n/q_n)$ subject to these necessary constraints and normalization. The solution is

$$
p_n^*=\max(f/N,\lambda q_n),\qquad\sum_n p_n^*=1 .
\tag{10}
$$

For $0\le f<1$ the normalization fixes $\lambda$. At $f=1$ all entries are fixed. On coordinates above the floor the derivative of the divergence is constant at the proposed point. On pinned coordinates it is at least this constant. Any feasible variation sums to zero and can only increase the pinned coordinates, giving a nonnegative first variation. Convexity proves the minimum. These are lower bounds on the change in **traffic statistics**. No guarantee of realizability by a given local dynamics follows.

| Required fraction $f$ at 100 rows | Minimum divergence from equal traffic per word |
|---:|---:|
| 1% | 3.8150 bits |
| 50% | 193.7242 bits |
| 99% | 385.4073 bits |
| 100% | 389.3618 bits |

No cosmological initial slice has been selected. The success instead uses a growth rule, a vastly different weighting of crossings and a remarkably persistent motion. The rank cost in (4) compares alternative spaces within a contact. Equation (10) compares distributions over length changes. Adding these two numbers would have no justification. Neither is a heat cost. The role of alternative multiplicities in models of a molecular zipper is discussed in [U396](../evidence/sources/U.md#u396).

**What if writing is imperfect?** In a separate check, independently corrupt each of the three readings of each surviving row with probability $e$, keeping the trajectory fixed. The probability that every reading in a completed assembly is correct is $(1-e)^{3N}$. At ten million rows, 99% reliability of the entire uncorrected word requires $e\le 3.351\times10^{-10}$, rounded upward. This is an exact-word test with independent faults. Majority decisions, error-correcting material, correlated errors and errors that can be undone by returning carriers require their own costs. The ideal growth result does not provide those mechanisms.

## 7. How could an internal observer tell? · E5

The two questions require different experimental controls.

* **For formation**, choose approaches to a specified interior stopping length without looking ahead. Record the sign of the incoming change, all repeated frames and the sign of the outgoing change. Count even the immediate returns. The predicted probability of equal signs is $\tau_j$. A film of the records that omits either change need not help. If the motion itself is measurable, test that stronger access separately. In the example, observation of the hidden intended exit can shorten the wait. Compare the measured continuation frequencies with independently measured passages per change using (6). Unequal spacing, duration-dependent continuation, a shared controller with longer memory or a discrepancy in the passage counts would challenge this model.
* **For causation**, change the second incoming orientation at a specified physical encounter while keeping the first and the motion controls fixed. Test the new three readings individually before sharing data. Turning off the coupling to that orientation leaves the entire passive record distribution unchanged but removes the response. Include the expelled material in the reversal test. This intervention has a direction. If the observed encounter is a retraction in laboratory time, varying its time-reversed input could require conditioning a laboratory output. The ability to do so is an extra assumption. The paired algebraic test alone cannot identify the laboratory arrow.

Two successive lengths are a minimal comparison, not a self-maintaining apparatus. A tester with a memory in another system could perform it. A strand exposing just one current snapshot would have to acquire a clock and store an earlier length to do the same. The three strands have synchronized lengths by construction. Comparing lengths does not derive synchrony from physical separation. In particular the mixture of a movie and its reverse in this model cannot explain why an embedded agent has access to earlier settings but not later ones.

The test using successive changes around a stop is motivated by studies of partially observed processes [U408](../evidence/sources/U.md#u408), [U409](../evidence/sources/U.md#u409) and hidden state information [U410](../evidence/sources/U.md#u410). The quantities estimated here are the persistence of motion and the survival of a particular origin. The full path distribution in equilibrium is invariant under the specified reversal. Inferring thermodynamic dissipation from our successful-change fraction would be an error.

## 8. What has changed across the eight directions?

The rival to a single origin by binding is a world with a special distribution of physical resources and ordinary reversible contacts. A second rival changes the hidden motion and leaves every short observation intact. A third changes which event writes the marks and preserves even long passive records.

| Question | What survives | What the rivals expose |
|---|---|---|
| Physical structure and dimensions | The interaction can make three independently readable connected components and extend their internal distances in units of bonds. | The number of ports, comparison rule and ability to bring all three ends together are given. No dimension, interbody metric, propagation speed or relativistic light cone follows. |
| Time and its direction | Adjacent frames can identify a common growth direction with high reliability for an assembly episode. A velocity changes the equilibrium bound. | The physical reverse is equally probable. Permanent survival in the tested unbounded family requires asymptotically persistent motion. The tick and the capacity limit are inputs. |
| Quantum observation | The storage bound applies to orthogonal inputs under an isometry. A quantum probe of the same classical film cannot recover information absent from it. | Born probabilities and the choice of measured basis enter the test. A coherent intervention is a different experiment. No unique outcome has been derived. |
| Conscious experience | A physical criterion now distinguishes faithful marks from evidence of a common episode. | The calculation needs no subjective experience. No observation connects this distinction to a particular conscious state. |
| Self and memory | A surviving prefix has a verifiable sequence of last writes despite repeated attempts. | The same visible object can have different origins. Equating survival of a prefix with survival of a subject would add an identity postulate. |
| Limits of an internal observer | The hidden direction can be probed by waiting across a stop. There is no universal finite duration of passive viewing sufficient for the class. | A clock, sampling rule and storage for earlier frames change access. A hidden variable need not be another spatial dimension. |
| Causation and agency | Varying one part of an encounter distinguishes physical transfer from a control with identical observations. | A choice of counterfactual input and a system able to execute it are different requirements. The latter, autonomy and free will are unexplained. |
| Ontology | An entire history and a dynamical rule with the same trajectory weights agree on every stated test. | The probabilities do not select a unique actual history, an interpretation of the hidden square or the origin of experience. |

**Assessment.** Repeated agreement and short, apparently coordinated movies are inadequate as a foundation for a shared past. The retraction test survives replacement of *other* rows. Good performance is possible without choosing an exceptional initial date, if one supplies coordinated encounters, storage for the expelled material, persistent motion and the appropriate traffic across lengths. The explicit construction supplies them. It does not yet derive them from a single independently justified physical principle. Models with unrestricted equilibrium traffic or with rapid reversals can fail by large factors.

**What the mathematics adds.** The resistance bound, persistence equations, reversible maps and dimension counting have established precedents. The contribution here is to combine a count of surviving writes across *all* interfaces with a matched-film example, an exact observation horizon, a causal control and a quantitative test of the weighting needed for common formation. The argument does not depend on a claim of priority. It reaches the charter's level of conditional proofs and counterexamples for this class. It offers no empirical support for this particular cosmology.

**Next decisive comparison.** Remove the common motion of the three tips. Let contacts and returns occur at different places and times. Give the material a conserved local quantity that can carry influence between the tips. Ask whether separate, locally recognizable changes still pick out the same successful passage at a nonvanishing rate when the separation grows. Preserve binding but cut propagation. Check for synchronization by a common preparation, include the physical clocks and compare the full time reverse. A model that needs the same prearranged sequence of pauses at every location has already assumed much of the common time it set out to explain.

## 9. Reproduction and limitations · E4

Run `python experiments/common_assembly.py` and compare with the [saved results](../experiments/common_assembly.json). Run `python tools/common_assembly_figure.py` to rebuild the illustration. See the [reproduction guide](../REPRODUCING.md) for the offline checks. All inputs are specified in the program. There are no external observations, new datasets, random seeds or parameter fits.

* The contact test enumerates every input, inverts both assignments and compares all output frequencies. It constructs the constrained reversible assignments in (4).
* For a reduced alphabet of two equiprobable letters, the program enumerates each possible film and its reverse for $(H,L,S)=(3,2,1),(3,2,3),(2,1,4)$. With transmission $7/8$ versus $1/3$, the first nonzero distances are $13/72,13/144,13/192$. The enumeration also groups the films by the two endpoint lengths and by the single-bit comparison at the shortest informative delay. It checks the full distance and the reduced tests independently. The proof of (5) applies to the larger alphabet. The large example uses exact hitting equations, not an enumeration of ten million rows.
* The program propagates affine hitting probabilities as rational numbers. The [verifier](../tools/verify.py) separately solves the directed hitting equations by rational elimination for 64 combinations of three different stopping locations, including perfect continuation. It uses the closed form for the large example. It also counts possible short films by sweeping both directions around a reflecting trajectory.
* For the relative entropy bound the program sorts coordinates implicitly by length and finds the first one above the floor. The verifier solves the normalization by bisection. Decimal calculations use 70 and 80 digits respectively. Saved noninteger estimates are compared to relative tolerance $10^{-16}$. The independent-error threshold is checked by substituting the stored probability back into the reliability condition.
* No energy function, temperature, microscopic time unit or experimental resolution has been fitted. Polymer-like binding is a rule for preserving a graph, without a demonstrated Hamiltonian or force law. The closest physical experiment would need measured contact, turn, exposure and return statistics. No such experiment was conducted. The validation is internal.
