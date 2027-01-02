# Can a shared past keep growing?

**Research note 51 · 2 January 2027 · v0.2.0-alpha.51**

[Figure](../figures/local-pasts.svg) · [Program](../experiments/local_pasts.py) · [Results](../experiments/local_pasts.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

Imagine a world with no broadcast station. Every encounter involves two neighbors. Each can meet someone else before the first two meet again. Can many separate pieces of this world agree on two particular events, including which came first? Can they keep adding to that history?

**Those tests can give opposite answers in the same world.** In a deliberately tuned example, at a random time the chance exceeds **99.997%** that at least **15,625** disjoint pairs can each read the same two events in order and keep doing so for 256 local time units. Change the sampling question. Take a new encounter anywhere on the chain. Even with perfect transmission, its chance of ever reaching both outer regions is **below 2.32 in ten billion**. This second limit holds for every stationary activity in the model.

The pairs occupy distinct sites and can be read separately. Their records rely on an unbroken network of earlier contacts. Requiring independent existence after all connecting contacts have been undone changes the answer to **impossible** under this rule. A different reversible rule can leave detached copies at a cost.

![Local encounters spread an ordered pair to both ends. In a tuned million-site world many pairs can keep reading the same events while a new encounter has extremely little chance of reaching both outer regions.](../figures/local-pasts.svg)

## 1. The proposed universe and its failure test · E6

**Conjecture.** The elementary constituents of reality are alternatives and reversible encounters. Each participant retains the order of the encounters on which its present state depends. Independent encounters need no order relative to each other. A geometry could arise from paths of influence, matter from recurring groups of participants and clocks from changes within them. A common past would consist of actual encounters accessible by several routes. Its direction might be the one in which many separate groups acquire evidence of the same new alternatives.

In the quantum version, only alternatives that can survive redistribution into many accessible regions would be public facts. A system might act on those facts and maintain a history across a change of parts. This leaves three distinct gaps. What fixes the probabilities? Why is a single result experienced? What, if anything, makes such a system a subject?

**What could defeat this account?** Remove the synchronized growth of [note 50](50-common-assembly.md). Allow local reversals. Count all new events, including those that disappear. If enormous numbers of reliable records can arise even when the total rate of new events joining the common history vanishes with distance, agreement fails as a sufficient explanation of an accumulating past. If the time reverse gives the very same local evidence, an orientation of the universe needs another argument. Test the proposed cause by changing an incoming part, removing transmission and allowing genuine separation.

The rival is ordinary reversible storage on supplied subsystems. Long retention can favor a few old events in any inspection. It needs no law selecting an objective past. We compare the accounts in a system favorable to the conjecture, then identify the assumptions on which the verdict turns.

## 2. A reversible dynamics without simultaneous steps · E2

### What we supply

Take a path of $n\ge2$ sites, called ports, with one possible contact on each neighboring bond $j=(j,j+1)$. A contact pushes one entry onto each incident stack. A contact can be undone only when it is exposed on both stacks. Erasing both entries restores the previous tips exactly. If each end points to the other at the top, they are the same contact because the occurrences on a given bond have identical order on both sides.

Every bond adds a contact at rate $z$ and attempts to undo its exposed contact at rate one, independently. An ineligible attempt has no effect. Time is measured in inverse units of the local removal rate, so $z$ is a dimensionless ratio. Rates are independent of the information carried. There is no common **tick**. The model still assumes the path, the ports, a common rate convention, a time parameter, local memory with no size limit and physical access to it. No spatial dimension or complete material substrate has been derived.

A state $H$ is a finite word of surviving contacts with exchanges of adjacent disjoint contacts identified. Equivalently it is a partially ordered set obtained by ordering contacts at each port and taking the transitive closure. This is a *heap* in the combinatorial sense. We count each heap once, regardless of how many total time orders realize it. There is no chosen first event, sender, special reader or empty starting condition in the stationary calculation.

Write $m=|H|$. Give a heap weight $z^m$ and each of its contacts an independent label with probability law $q$. Deterministic summaries computed from earlier entries carry no extra statistical weight. For an extension with label $\ell$ the probability ratio is $zq(\ell)$, exactly the ratio of forward to reverse rates. Thus when the weights sum to a finite number, the process obeys detailed balance. All finite heaps communicate through the empty heap. The total attempt rate is bounded by $(n-1)(1+z)$. In equilibrium every finite history eventually returns to empty in both directions almost surely. Each surviving contact has an actual most recent birth.

**What does reversible mean here?** The random update by itself forgets information. A reversible realization keeps the incoming and outgoing choices. On a selected bond partition a unit interval into birth cells of lengths $zq(\ell)/(1+z)$ and a deletion cell of length $1/(1+z)$. Exchange a birth cell at $H$ with the deletion cell at the extended state, preserving the fractional position within each cell. Leave a blocked deletion cell unchanged. This is an involution on state and choice. The probability ratio above makes the exchanged cells equal in stationary mass. An independent tape of choices and the reversed order of the Poisson attempts allow exact retracing with the outgoing choices. The tape, available states and clock process are resources. We have not derived the inexhaustible supply of alternatives, Hamiltonian energy conservation or a thermodynamic reservoir from nothing.

### What is a record?

A contact's mark is $X=a\oplus b$, the relative orientation of two incoming independent fair bits. The label includes both inputs, an independent priority and a fair choice of predecessor when both incoming tips exist. Use the only nonempty tip if there is just one. A contact with neither is minimal. Choosing a tip picks an **actual earlier occurrence**, even if another contact carries an identical mark.

Store the mark and, for a nonminimal contact, the ordered pair consisting of its chosen predecessor's mark and its own. For the report, propagate the candidate of smallest priority among the new contact and the reports at the incident tips. Copy its priority, validity flag and ordered payload into the two new entries. Use a fixed local tie rule. The induction is simple. The accessible events are the union of the two incoming pasts and the new event. The minimum of that union is the minimum of the three minima. Undoing a maximal contact restores both earlier answers. No list of distant identities travels in a message. The proof tracks actual occurrences separately to reject accidental equality of bits.

A reader can recover the report on either side of an occupied bond. A report at depth $h$ uses the $h$th most recent contact **on that bond**, skipping other partners. This requires an addressable local store or a search, with no bound on search time assumed. Communication uses bounded data per entry in the finite-priority example. A common priority convention, distinguishable input slots and the encoding of order are supplied. The reader is a test of accessibility. The dynamics does not construct a measuring organism.

## 3. What two distant sites inherit at a random time · E2

### Counting states

Let $Z_n=\sum_H z^{|H|}$ after summing labels and $Q_n=1/Z_n$. The maximal contacts of a nonempty heap are disjoint. In the product of $Z_n$ and the alternating weight sum of disjoint bond sets, the coefficient contributed by a heap with $k$ maxima is $(1-1)^k$ by deleting a subset of its maxima. Only the empty heap remains. Sorting disjoint sets by use of the last port gives

$$
Q_0=Q_1=1,\qquad Q_n=Q_{n-1}-zQ_{n-2},\qquad
Q_n=\prod_{k=1}^{\lfloor n/2\rfloor}(1-z/z_{n,k}),
\quad z_{n,k}=\frac{1}{4\cos^2(k\pi/(n+1))}.
\tag{1}
$$

Indeed $Q_n=z^{n/2}\sin((n+1)\theta)/\sin\theta$ with $2\sqrt z\cos\theta=1$ solves the recurrence and yields all the roots. Use continuity at $z=1/4$. The stationary range is $0<z<z_c=z_{n,1}$. At the first pole there is no normalizable law of this form. At zero the system is empty. Write

$$
M_n=E[m]=-zQ'_n/Q_n=\sum_k\frac{z}{z_{n,k}-z}.
$$

At $z=1/4$, (1) and its derivative give $Q_n=(n+1)2^{-n}$ and $M_n=n(n-1)/6$ by induction.

### Why a mean can be deceptive

Let $D_i$ be the downset of the current tip at port $i$, including the tip, or empty if unused. For any set $S$ of ports, split the heap into the union of their downsets and the rest. The rest is an arbitrary heap avoiding $S$. Conversely concatenating these two parts yields precisely this split, since the suffix cannot change the tips at $S$ or their predecessors. The weights multiply. The expected number outside $D_1$ is therefore $M_{n-1}$, and outside both endpoint pasts it is $M_{n-2}$. At the quarter activity,

$$
E|D_1\cap D_n|=M_n-2M_{n-1}+M_{n-2}=\frac13 .
\tag{2}
$$

Any event in that intersection reaches **every** port. To get to the endpoints, paths of overlapping contacts must cross every intervening site. Once a site is reached, later surviving contacts there inherit the event in their downsets.

Here is the probability of a nonempty intersection. The left prefix covers an initial interval of $r$ ports, counting the empty prefix as width one. Its total weight for width at most $r$ is $A_r=Z_r/Z_{r-1}=Q_{r-1}/Q_r$ by the same split. Thus $a_1=1$ and $a_r=A_r-A_{r-1}=z^{r-1}/(Q_rQ_{r-1})$ for $r\ge2$ by (1). The right prefix has the corresponding weights.

The two prefixes are disjoint exactly when their widths sum to at most $n$. If their supports meet, contacts through the same port are comparable and the earlier is in both downsets. Empty prefixes obey the convention because an opposite prefix reaching that endpoint would make it nonempty. For disjoint prefixes the remaining heap can use any interior port. Hence

$$
\Pr(D_1\cap D_n=\varnothing)=
\frac{Q_n}{Q_{n-2}}\sum_{\substack{r,s\ge1\\r+s\le n}}a_r a_s .
\tag{3}
$$

At $z=1/4$, $a_r=2/[r(r+1)]$. With $H_n=\sum_{j=1}^n1/j$, the sum in (3) divided by four is
$\sum_{r=1}^{n-1}(1-1/(n-r+1))/(r(r+1))$.
Expanding $1/[r(r+1)]=1/r-1/(r+1)$ and pairing the reciprocal factors gives $1-2H_n/(n+1)+2(H_n-1)/(n+2)$. Therefore

$$
\boxed{\Pr(D_1\cap D_n\ne\varnothing)=
\frac{2(H_n-1)}{(n-1)(n+2)}}.
\tag{4}
$$

For two ports this is $1/4$, the chance that the single bond is occupied. At a million it is below $2.679\times10^{-11}$. On the rare successes the mean number of common events is **over 12.44 billion**, by (2). The apparently size-independent mean masks a probability going to zero. These are structural ancestors, giving an upper bound even to a reader with unlimited access to its full past.

## 4. A repair that works for old events · E2

Move very close to the pole without crossing it. This choice is a new assumption. We ask for more than a common ancestor. We want disjoint pairs identified by the present arrangement, the correct ordered pair of marks in separate local stores, physical survival of those entries and a stable readout throughout a time interval. We include empty states, ties, missing predecessors and losses as possible failures.

### How much material is available?

By (1), $E[s^m]=Z_n(sz)/Z_n(z)$ is the generating function of a sum of independent geometric counts on $0,1,\ldots$ with ratios $z/z_{n,k}$. This is a statement about the distribution of the total. It implies no physical decomposition into independent modes. Set $\epsilon=1-z/z_c$ and choose any positive integer $K$. The first count alone gives $\Pr(m<K)\le1-(1-\epsilon)^K\le K\epsilon$.

For $n\ge3$ let $B=(n+1)^3/(2\pi^2)$. Monotonicity in $z$ follows from (1). Differentiating the sine representation at $\theta=\pi/(n+1)$ gives

$$
M_{n-1}(z)\le M_{n-1}(z_c)
=\frac{n+1}{2}\cot^2\theta-\frac{n-1}{2}\le B,
\qquad
\epsilon^{-1}-1\le M_n\le \epsilon^{-1}-1+B.
\tag{5}
$$

For the last upper bound use $z_{n,k+1}\ge z_{n-1,k}$ for each remaining root. The same root comparison shows $M_j\le M_{n-1}$ for $j<n$.

### How far below the surface can the same event be read?

For a fixed bond $j$, split off the downset of the $s$th most recent contact on that bond. If there are fewer than $s$, the downset is empty. Let $R_j$ count the remaining contacts. We claim $E[R_j]\le s(2B+1)$, uniformly in the bond.

To see this, multiply the activity on bond $j$ by $x$. In the matching polynomial the term for using this bond excludes its two endpoints. The corresponding partition function becomes

$$
Z_n(x)=\frac{1}{Q_jQ_{n-j}-xzQ_{j-1}Q_{n-j-1}}
=\frac{1}{Q_jQ_{n-j}}\sum_{t\ge0}(xv)^t,\qquad
v=\frac{zQ_{j-1}Q_{n-j-1}}{Q_jQ_{n-j}} .
\tag{6}
$$

For exactly $t$ occurrences, take the logarithmic derivative $z\,d/dz$ of the coefficient of $x^t$ to obtain the conditional mean volume

$$
(t+1)(M_j+M_{n-j})+t(1-M_{j-1}-M_{n-j-1})
\le (t+1)(2B+1).
$$

If the chosen downset is nonempty, it has a unique maximal contact on $j$. Any such prefix can be followed by any heap with exactly $s-1$ occurrences on that bond. The split is unique because all occurrences on that bond are comparable. Consequently the suffix has precisely the conditional law just computed with $t=s-1$. If the prefix is empty, use the same estimate for each $t<s$. This proves the claim.

Give every contact an independent continuous priority for the moment. Conditional on the heap, the global winner is a uniform contact. At most $\lfloor n/2\rfloor$ contacts are minimal. For $m\ge K$ the chance that the winner lacks a predecessor or lies outside at least one required downset is at most $(\lfloor n/2\rfloor+\sum_j R_j)/K$. This bound also charges a missing rank as failure. If the winner is inside every required downset, **every one of the most recent $s$ entries on every bond** has inherited that winner and its chosen predecessor. The two occurrences are fixed independently of their marks, so all four binary payloads have probability $1/4$ on this guaranteed event.

Use $L$ equally likely priority bins. To bound ties couple them to continuous uniforms. Given minimum $u$ and $m>1$, each other draw has conditional chance at most $1/[L(1-u)]$ of sharing its bin. Integrating the union bound against $m(1-u)^{m-1}$ gives at most $m/L$. For zero or one draw there is no tie. The total extra cost is at most $M_n/L$. The proof only uses a unique global minimum. Ties elsewhere cannot displace it.

### What constitutes a separate structure?

Select all bonds with a maximal contact **at inspection**. Each such pair is identified by mutual exposure, locally, with no selected pair sharing a site with another. Any one contact can be undone without undoing any other maximal contact. Their deeper entries occupy separate ports. Fix $n$ divisible by $w$. For the proof only, divide the path into $n/w$ blocks of $w$ ports. If every block has an internal maximal bond there are at least $n/w$ pairs, including pairs in the two outer blocks. The readers do not need block numbers.

Any specified disjoint set of $b$ bonds is simultaneously maximal with probability $z^b$, by deleting their top entries and appending them to an arbitrary heap. Overlapping bonds cannot be maximal together. Inclusion and exclusion gives the probability of no internal maximum in a particular block as $Q_w(z)$. For $1/4\le z<z_c$ this is at most $(w+1)2^{-w}$ by (1). Use a union bound over blocks.

Read rank $h$ on each of the selected bonds. Set $s=2h$. In time $T$ the total number of proposals on each bond is Poisson with mean $(1+z)T\le3T/2$ for $n\ge3$. The chance of at least $h$ proposals is at most $e^{3T/2}2^{-h}$ by the generating function at two. With fewer than $h$ proposals the original rank-$h$ entry cannot disappear. At every moment the current rank-$h$ entry also comes from the original top $2h$. The same ordered pair remains readable **throughout** the interval, even if the exposed contacts change. The conclusion tracks the originally selected sites. It does not require their topmost bond to stay exposed.

Putting the failures together, the probability of the entire success criterion is at least

$$
1-K\epsilon
-\frac{(n-1)\,2h(2B+1)+\lfloor n/2\rfloor}{K}
-\frac{\epsilon^{-1}-1+B}{L}
-\frac{n}{w}\frac{w+1}{2^w}
-(n-1)\frac{e^{3T/2}}{2^h}.
\tag{7}
$$

There is no assumption of independence between the successes. The maximal contacts used to identify a pair can change, but a buried connection of the very same two ports survives. In particular the pairs are **disjoint physical locations in this model**. Correlations, an ongoing path of contacts and an assumed substrate remain. No demonstration of molecular binding, repair or autonomy follows.

| Input for (7) | Value |
|---|---|
| Ports $n$, block width $w$ | 1,000,000 and 64 |
| Read rank $h$, duration $T$ | 1,024 and 256 removal time units |
| Priority bins $L$ | $2^{192}$ |
| Relative gap $\epsilon$ | $10^{-18}/(n+1)^3$ |
| Proof cutoff $K$ | $15\times10^{12}(n+1)^3$ |

The probability in (7) exceeds **0.99997116**. No special low-entropy starting instant was selected. The price is elsewhere. The relative gap is about $10^{-36}$, the expected number of contacts exceeds $10^{36}$ and a common memory convention is built into the available states. The calculation samples equilibrium. It gives no short route to this ensemble from a typical state of some other law. Starting empty, even the mean time to see $K$ births is $K/[(n-1)z]$, before paying for any losses. Neither this amount of material nor this tuning is claimed necessary for every successful rule.

## 5. A limit that survives all tuning of the activity · E2

### Start the count at birth

Fix any new contact $e$ on any bond $j$. Give the model the benefit of perfect access to every ancestor. Count a hit if the surviving causal influence of $e$ ever reaches both outer groups of $w$ ports, allowing **different times**. An encounter may have an arbitrarily long lifetime and any number of retries. A hit is necessary for both groups to have counterfactually responsive copies within this rule. It need not be sufficient for a successful local read.

**Claim.** For fixed $w$ and every $0<z<z_c(n)$ the hit probability per birth is $O(\log n/n^2)$, uniformly in $j$. Even after adding up the births on **all** bonds the rate is $O(\log n/n)$. This is a bound on the supply of distinct common events. Reading the same event repeatedly does not increase it.

### The moving set of descendants

Keep only $e$ and its surviving descendants, called the upper cone $U$. At birth it is a singleton. A new contact joins it precisely when it touches a port already in its support. The last contact on a touched port must itself be a descendant. An exposed contact of $U$ is exposed in the full heap, since any contact above it would be a descendant too. Thus the cone evolves autonomously. It can die only by removing its sole remaining contact $e$. This argument removes any dependence on the size and age of the background at the time of birth.

The cone is a heap with unique minimum $e$. Its support is an interval with $x$ additional ports to the left and $y$ to the right of its root bond. To count such heaps on a path with $a,b$ available extra ports, distinguish any occurrence of that bond in a full heap. Split the heap into everything outside the upper cone, followed by the cone. The outside is an arbitrary heap and the cone has one minimum. This is a bijection. The total weight of cones is therefore the expected number of occurrences on the root bond. Differentiating (6) with respect to $x$ there at $x=1$ gives, with activity now denoted by $t$,

$$
W_{a,b}(t)=\frac{tQ_a(t)Q_b(t)}{Q_{a+b+2}(t)} .
\tag{8}
$$

For counting only, take the infinite line at $t=(1-u^2)/4$ with $0<u<1$. Put $\lambda_\pm=(1\pm u)/2$ and $\rho=\lambda_-/\lambda_+$. The recurrence gives $Q_a=(\lambda_+^{a+1}-\lambda_-^{a+1})/u$. Letting both sides grow in (8) gives

$$
W_\infty(t)=\frac{1-u}{2u},\qquad
\sum_{U:x\ge r}t^{|U|}=W_\infty-W_{r-1,\infty}=W_\infty\rho^r
\quad (r\ge1).
\tag{9}
$$

The same identity holds on the right. On the line each cone has $x+y+3$ possible additions. Summing the two tails gives the generating function for all growth choices

$$
G(t)=W_\infty\left(3+\frac{2\rho}{1-\rho}\right)
=\frac{1}{2u^2}+\frac{1}{2u}-1,\qquad
G_m=[t^m]G(t)=\frac{4^m+\binom{2m}{m}}2\le4^m
\quad(m\ge1).
\tag{10}
$$

The coefficient bound also holds on the finite path. We never use the infinite series at a physical activity above its radius of convergence.

### Why repeated attempts cannot overcome the bound

Choose the more distant outer group, breaking a tie arbitrarily. For $r=\lfloor(n-1)/2\rfloor-w\ge1$, the cone must have reached at least $r$ extra ports on that side just **before** its first entry into the group. Indeed the farther endpoint is at least $\max(j-1,n-j-1)\ge\lfloor(n-1)/2\rfloor$ steps beyond the original bond on its side. Subtract $w-1$ for the group depth and one for the last step.

Stop at death, entry into that group or cone size $M>r$. Count either of the last two as success. This is a finite upper comparison. Assign weight $z^{|U|}$ to each cone. The conductance of an addition from size $m$ is $z^{m+1}$ in either direction, and the edge from the death state to the singleton has conductance $z$. Suppress attempts with no effect.

For completeness, give the death state value zero and success states value one. The actual probability of success before death is harmonic at all other states by conditioning on the first jump. It minimizes the sum of conductance times squared value differences over unordered edges. Expanding around the harmonic solution, the cross term vanishes by collecting at each interior vertex. The minimum equals the current entering death, since summing value times net outward current leaves only the unit boundary, with equal and opposite current at zero. The only edge at death has conductance $z$, so dividing the minimum by $z$ gives the success probability at the singleton.

Try value $m/M$ before success. After division by $z$, the death edge and the ordinary increments contribute at most

$$
\frac{1+\sum_{m=1}^{M-1}G_m z^m}{M^2}\le\frac{(4z_c)^M}{M}.
$$

An addition to the target may require a larger jump in value. There is at most one such bond per cone. Charge the full squared jump bound of one for it, even if already counted. Those starting cones have extent at least $r$ on the chosen side. Reweight each term from $z^m$ to $t^m$ at cost at most $(z_c/t)^M$ and use (9). Thus the probability $p_j$ of the original, harder two-group event satisfies

$$
\boxed{
p_j\le P_n(M,u)=
\frac{(4z_c)^M}{M}
+\left(\frac{4z_c}{1-u^2}\right)^M
\frac{1-u}{2u}\left(\frac{1-u}{1+u}\right)^r } .
\tag{11}
$$

One may cap the right side at one. The argument keeps arbitrary returns before absorption. There is no independence assumption on successive attempts to reach the target.

For large $n$, choose $M=\lfloor r^2/(4\log n)\rfloor$ and $u=r/M$. Then $\log(4z_c)=O(n^{-2})$, so the first term is $O(\log n/n^2)$. The exponent in the second term apart from the prefactor is

$$
M\log(4z_c)-M\log(1-u^2)+r\log\frac{1-u}{1+u}
=-r^2/M+O(M/n^2+r^4/M^3)=-4\log n+o(1).
$$

Its prefactor is $O(n/\log n)$. This proves the claimed single-birth order. Each bond produces $z$ births per unit time. Linearity of expectation gives the rate bound $(n-1)z_c P_n$ for births that will ever succeed. At stationarity the rate of **first completions** is the same as the rate of successful births. To see this, shift each successful birth by its delay to first completion. Integrating the indicator of landing in a unit interval over the birth date gives one for any finite delay. This counts a particular event only once.

| Ports | Width at each end | Probability per birth, upper bound | Entire chain per local time unit, upper bound |
|---:|---:|---:|---:|
| 256 | 1 | 0.001557 | 0.09923 |
| 1,000 | 1 | 0.00012172 | 0.03040 |
| 10,000 | 1 | 0.000001577 | 0.003942 |
| 1,000,000 | 1 | $2.312\times10^{-10}$ | 0.00005779 |
| 1,000,000 | 64 | $2.312\times10^{-10}$ | 0.00005780 |

For the last row the cutoff is 4,522,724,715. The number of arrivals in 256 time units has mean below 0.0148. By the union bound, combining (7) and (11), **with probability above 98.51% the old common report persists throughout the interval and no new event first completes even the weaker two-region reach test in it**. This requires no independence between old and new. A previously completed event can still be read, rediscovered or promoted.

The result uses a fixed local rate scale. A requirement of one new common event per time **proportional to chain length** would be weaker than a nonvanishing rate per local time unit. The bound does not settle that weaker requirement. Nor does it exclude every eventually successful birth on an infinite time horizon at finite $n$.

## 6. Try to remove the mechanism · E2 and E5

**Change an input.** Compare $X=a\oplus b$ with an interaction that writes only $a$. Keep all growth, erasure, priorities and predecessor choices. Excluding the incoming bits and their retained microscopic copies, every passive sequence of displayed marks, including the shared reports, has the same law because each list of new marks is independent and fair under either interaction. At a birth flip only $b$ in paired histories. On every successful report selecting that encounter the corresponding bit changes in the proposed interaction and never changes in the rival. This prediction requires control of a specified input, a common schedule for the comparison and a way to recognize which encounter was selected. Passive agreement does not supply those abilities. In the figure the second contact has the lowest priority. Across all 24 such rankings and 32 initial mark strings, changing the second input there changes both terminal reports in all 768 cases under relative coding and zero cases under the control.

**Cut transmission.** At one bond keep binding and priority selection but send a fixed dummy in place of any payload crossing to the other side. Keep separate summaries on its two sides, using local inputs and the dummy for unavailable values. This preserves all unmarked heaps and the structural reach test. Changing a mark strictly to one side has no effect on a report strictly on the other. One can even feed each side independent fair proxy marks for remote events, reused consistently for repeated appearances of the same event. Conditional on the schedule and priorities this reproduces each side's individual display statistics. The latter rival pays for a script containing remote identities and routing. Joint tests and interventions distinguish it.

**Actually separate the bodies.** Form the graph of bonds with at least one surviving contact. If two entries refer to one actual ancestral occurrence by the local update rule, both have paths of surviving contacts to it. They belong to the same connected component. Undoing every intervening link while retaining both inherited records is impossible. The independence in (7) concerns location, local readout and survival. Statistical independence of entire displays would itself be inconsistent with perfectly shared varying marks. Conditional independence of all other internal variables has not been shown.

**Test a distinct repair.** Let a moving two-bit register carrying the ordered payload $x$ encounter detached stores $y_i$. At each encounter use $(x,y_i)\mapsto(x,y_i\oplus x)$ with bitwise addition modulo two. This map is its own inverse. For $k$ initially zero stores the payload remains on each after the register leaves. For independent uniform initial stores the chance that all $k$ outputs equal $x$ is $4^{-k}$, and their joint distribution carries no information about $x$. For one through four stores, enumerating all inputs gives exactly four successes in each case, one for each possible payload. The repair assumes a carrier, access to a source, prepared stores or an outlet for old information, and a path of motion. It violates the rule that removing a contact cancels every effect of the contact. It refutes an extension of the impossibility to general reversible dynamics. See [note 49](49-reusing-records.md) for a repair using preexisting agreement.

**Give the reader a quantum memory.** Condition on a schedule independent of a balanced intervention bit. For each appended contact let a local unitary act on its two ports and local auxiliaries. Undo it by its inverse only when maximal. Disjoint actions commute, so canceled operations can be moved next to their inverses. Assume that all affected degrees of freedom participate in the cancellation, that the intervention is a local choice of operation on a common prestate and that no escape channel or stored measurement bypasses the rule. On a schedule where the farther region never lies in the cone, a final observable there, pulled back through the surviving circuit, misses the intervention. Its statistics coincide for both bit values even with prior entanglement.

Give the decoder the schedule for free. It does no better than chance on those histories and at most perfectly on the others. Equation (11) also bounds reach of the chosen farther group **alone** by its construction. Single-region discrimination at any schedule-selected inspection is therefore at most $(1+P_n)/2$. A retained outcome outside the inverse circuit, feedback changing the schedule, or transport of an uncanceled quantum system changes the premise. No copying of arbitrary unknown quantum states is assumed. This is an operational consequence of local unitary quantum mechanics, conditional on that circuit model (E3).

## 7. Does the same order point toward one past?

**Two kinds of order.** Within the surviving heap, a predecessor must have been added before its child. All successful readers can use this order without comparing clock readings. Disjoint contacts with no connecting path need have no determined order. A common pair does not establish a universal sequence of simultaneous moments.

Now choose the inspection as time zero. Conditional on the entire marked heap there, detailed balance gives identical laws for paths followed outward in either time direction. In one coordinate direction the earlier births of the surviving entries obey the heap order. On the other side those entries are eventually removed in the inverse order of dependence. Run that side back toward zero and it too supplies the same ordered preparation. The labels seen today specify the labels to be removed just as exactly as those that were written.

In an equal-prior test that asks which side of the current state was sampled as the approach to it, no statistic of this state beats **one half**. Giving every reader the same pair still leaves that likelihood ratio at one. A reader may distinguish an ongoing addition from an undo operation using neighboring frames. Nothing here equates an unpredictable new input with an unpredictable future deletion, or rules out a local arrow during an episode. The finding concerns the choice of an external orientation from the present evidence. Neither entropy production nor a subjective direction of time was derived.

## 8. What changes for the overall proposal?

| Direction in the charter | What survives comparison with ordinary reversible storage | Where the proposal still fails or remains open |
|---|---|---|
| Structure and dimensions | Order of overlapping contacts defines a route of influence. | The path, ports and rates are given. There is no prediction of dimension, a dynamical metric, gravitation or expansion. |
| Time | Many locations can agree on a genuine precedence relation. | A reversed approach is equally probable. The rate of acquiring new common events vanishes at the specified scale. |
| Quantum observation | Local reversible circuits obey the conditional reach restriction. | The model assumes quantum probabilities in this comparison. No outcome selection follows. |
| Consciousness | Accessible evidence can be specified without invoking a subject. | No test here distinguishes experience from a nonexperiencing register. |
| Self and memory | An entry and its report can persist despite many new encounters. | Continuity of the body, self-maintenance and identity across replacement are separate requirements. |
| Access to a larger structure | Bounded messages can convey a selected pair from a much larger partial order. | The full order, its embedding and the origin of the encoding are unavailable from that report alone. |
| Agency and causation | Changing one incoming bit distinguishes passive agreement from causal writing. | The schedule is independent of the report. No autonomous controller or source of interventions has emerged. |
| Ontology | A measure on complete histories and a stochastic update give the same sampled evidence here. | A unique realized history or a higher-dimensional reality is not selected by this equality (E7). |

**Verdict.** Reject the sufficiency of this contact-and-undo law for a continually renewed, disconnected common history at nonzero rate per local time unit. Retain partial order and local inheritance as conditional explanations of agreement. The strong result uses the same reversible law for assembly and transmission, but the allowed state space and the weighting of histories do much of the explanatory work. Reversibility does not force those choices. The negative result does not refute a universe with reversible microscopic laws.

**Next decisive test (E5).** Keep encounter rates and available degrees of freedom per site bounded. Let a contact separate while a physical carrier retains a trace, and allow that carrier to return. Can the same interaction generate distinguishable long-lived groups, give at least two disconnected groups fresh correct ordered reports at a nonvanishing rate and make one side of those groups' lives a better guide to the records? Count ordinary times, failed attempts, spent capacity and the reversed return of every carrier. Compare with a carrier that moves equally well but cannot carry the event. A positive result without a supply of ready targets would defeat the main alternative offered here. Another demonstration of long retention alone would leave it intact.

## 9. Prior work and reproducibility

The ingredients have precedents. [Lamport](../evidence/sources/U.md#u416) formalized partial event order in distributed systems. [Di Francesco and Guitter](../evidence/sources/U.md#u412) treat inversion for heaps of dimers. [Abbes and Mairesse](../evidence/sources/U.md#u413) analyze the relevant trace polynomials and probability measures. [Abbes and Jugé](../evidence/sources/U.md#u414) use decompositions by occurrences, and [Abbes](../evidence/sources/U.md#u415) studies local synchronization. [Broder](../evidence/sources/U.md#u417) supplies the shared random ranking idea. [Beltrán and Landim](../evidence/sources/U.md#u371) give the reversible capacity framework. [Arrighi, Nesme and Werner](../evidence/sources/U.md#u418) study quantum causal locality under different dynamics.

The proposed contribution is the comparison of (4), (7) and (11) under a single growth and erasure law, including the distinction between persistence and the **rate of first arrivals**. All three are derived here. This is a targeted comparison with prior work, with no claim of priority. The assumptions are explicit enough to change the law and test where the derivation breaks.

- **E2, conditional derivations.** Equations (1)–(11) use dimensionless probabilities and rates in the stated units. The work supplies proofs and counterexamples through L5, a limited physics compatibility assessment and quantitative predictions through L7. The asymptotic bound is a proposed mathematical result for review. There is no claim of an independently certified L9 advance.
- **Computational checks.** The [program](../experiments/local_pasts.py) enumerates heaps on two through six ports through seven entries and rooted cones through eight. It solves rational hitting equations on five ports at $z=1/4$ for a birth on the first bond. With volume cutoff seven, counting an unresolved cutoff as failure or success brackets the chance of reaching port five between 0.02700 and 0.04179. The large cases use 200-bit interval arithmetic with outward rounding, not simulated million-site histories.
- **Separate implementation.** The [verifier](../tools/verify.py) checks coefficients of five series, including the number outside a second-ranked prefix, and small absorbing walks as words with explicit probabilities. It evaluates the real bounds again with decimal arithmetic. The [replay](../tools/replay.py) regenerates the saved results. These are internal mathematical checks on synthetic systems, with no new observations, third-party replication or external peer review.
- **Limits of physical inference.** The Poisson model has no strict relativistic speed limit or physical length scale. It gives no field dynamics, particle spectrum, entropy budget for constructing the memory or empirical calibration of the activity. No evidence here determines a cosmological measure, a conscious experience or the reason for a particular universe.
