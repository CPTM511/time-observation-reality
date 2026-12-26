# Can matter learn the order of events without a prepared past?

**Research note 23 · 26 December 2026 · v0.2.0-alpha.23**

[Charter](../paper/charter-v1.md) · [Issue 6](https://github.com/CPTM511/time-observation-reality/issues/6) · [Program](../experiments/ordered_memory.py) · [Results](../experiments/ordered_memory.json) · [Assessment](../STATUS.md)

A fossil has two jobs in an argument about history. Its physical structure must respond to events in a particular order. There must also be a reason to believe that the structure actually acquired its marks that way. A working recorder found in an otherwise unknown universe faces the same two tests.

**Proposal · E6.** Suppose a universe is a network of reversible encounters. Persistent patterns in its traffic become matter. Some patterns continually replace their constituents while preserving the order of recent encounters. Their responses to later disturbances depend on that order. Multiple descendants of the same encounters could pick out one past and thereby one direction of time. A sufficiently stable network of such systems might maintain an internal model of itself.

**Danger to the proposal.** Even a perfect local recording law could produce convincing apparent histories in equilibrium, including histories pointing in opposite directions. Agreement could also be inherited from an unchanging spatial pattern. To favor the proposal we need spontaneous assembly, rewriting, order sensitivity, correction of damage and agreement that survives comparison with accidental matches. The source, receivers and preferred temporal end cannot be written into the initial state.

**Verdict.** A uniform reversible world passes the first few tests for finite intervals. Small moving patterns form, keep receiving new marks, distinguish two orders and sometimes recover from damage. An exact calculation separates records written during the present structure's lifetime from marks it inherited. Even given **every microscopic detail inside the structure**, the same probability applies to writing in the reverse direction. Distant examples have no tendency to agree on that direction in the large-separation limit. We can construct a genuine common history at arbitrary finite separation. Its probability under one explicit route falls rapidly with distance.

![Swapping arrival order changes a later response in all 3,000 eligible interiors. Of 4,196 eligible windows in unconditioned simulations, 655 pass only the past test, 652 only the reverse test, 196 both and 2,693 neither.](../figures/ordered-memory.svg)

The [previous field model](22-shared-scattering.md) bound pulses but supplied the signal and the readers' alignment. Here there are no named devices, special sites, blank media or preferred colors in the ensemble. We give up the stability proof for a soliton. What survives here is a finite pattern with a measurable lifetime. The two models do not yet follow from a common action.

## 1. What is given to the universe?

Take a diamond lattice with vertices $(x,t)$ for integer $x+t$ even. Each vertex has two incoming edges with speeds $+1$ and $-1$ in lattice units, called R and L. It sends one of each onward. A unit step is one layer of local encounters. With spacings $\Delta x,\Delta t$ the signal bound is $\Delta x/\Delta t$. The graph, scale ratio, uniform rule and simultaneous cuts are assumptions. There is no derivation of a continuum, three spatial dimensions or a metric.

Each edge carries one of $2q$ states with $q\ge3$. Write $A_c$ for active and $D_c$ for dormant, with color $c$ in a set of $q$ labels. Dormant states carry information. No erased symbol exists. In the order (R,L), use the following **single collision rule**.

| Incoming | Outgoing |
|---|---|
| $A_a,A_b$ with $a\ne b$ | $A_b,A_a$ |
| $A_a,A_a$ | $D_a,D_a$ |
| $D_a,D_a$ | $A_a,A_a$ |
| Any remaining pair | The incoming pair unchanged |

The map is an involution and commutes with interchanging its arguments and permuting the colors. Time reversal exchanges the velocity directions and reverses the succession of encounters. On a cut between layers this reverses the dynamics exactly. The number of active marks can change by two. Overall color counts are conserved, as is the difference between right and left active counts on a ring. No Hamiltonian or rest energy is inferred from these charges. All states can be assigned equal energy. Uniform data then have maximum entropy.

**Neutral ensemble.** Choose all edges on any one cut independently and uniformly. This specifies a distribution on complete histories, with no preferred initial slice. Independent uniform inputs to a vertex give independent uniform outputs because the map is a permutation. Moving a cut through any finite set of vertices preserves the product law, including cuts that follow a sequence of incoming edges just outside a moving region. This elementary argument is a special case of the invariant-measure setting of [Kari and Taati](../evidence/sources/U.md#u238). On the infinite lattice all statements about finite observations follow from finite cuts. On a ring use them before the relevant regions wrap.

There is no external random input after the cut. A front moving at speed one encounters an independent sequence from the still unexamined side. One can expose that side one layer at a time. After exposing an incoming edge, the outward remainder is again product uniform by the cut argument. This is conditional uncertainty inside a deterministic world. It does not create global information. At fixed finite size the whole system eventually recurs.

An equilibrium ensemble is a substantive choice. The collision modes and the graph already provide considerable structure. No low-entropy boundary, alignment or marked sender is added. The ensemble alone does not guarantee that a typical laboratory shares this distribution.

## 2. A structure that assembles, renews and breaks

### A local way to find it

Scan **every** set of $k$ consecutive right-moving positions on a cut, with $k\ge4$. The same test applies by reflection to left movers. From the front toward the rear the compact interval contains

$$
R_0,L_1,R_1,L_2,R_2,\ldots,L_{k-1},R_{k-1}.
$$

The front is defined by the velocity of the candidate. A left mover $L_0$ immediately outside will hit $R_0$ next. Each $R_i$ meets $L_i$ in the layer. The outgoing R slots stay at the same indices in this moving frame. Each outgoing L goes to index $i+1$.

Call a window **eligible** when all $k$ R slots are active and its word $W$, obtained by reading all active colors in the displayed order and skipping dormant ones, has no adjacent equal colors. An eligible state need not have recorded anything. Eligibility inspects the current state only. No length of survival is part of this definition.

### Why it remembers · E2

At an encounter with two different active colors the R and L outputs exchange colors. Their spatial order also interchanges. Thus the sequence of active colors in spatial order is preserved at that encounter. A mixed pair passes without changing the active color. No interior reaction is possible because the two active inputs at any interior vertex, if present, are consecutive and distinct in $W$.

There are only three possibilities at the front.

* A dormant arrival adds no color.
* An active arrival different from the first color adds its color to the **front** of the word.
* A matching active arrival makes the first slot dormant and ends this window's continuous lifetime.

In the first two cases, discard the last letter only if an active mark exits at the rear. The retained word is still proper and has at least $k$ letters. Consequently, after $m\le k$ successful writes without a break, the first $m$ letters are exactly those inputs in reverse arrival order. A later write evicts old information eventually. The departing signal carrier traverses the window in $k$ steps. After enough dormant arrivals the recorded colors reside entirely on the co-moving slots. This argument establishes a moving record in the physics. It supplies no organ that explicitly reads the whole word.

### How often does one arise? · E2

Put

$$
r=\frac{q-1}{q},\qquad s=\frac{1+r}{2}=1-\frac{1}{2q}.
$$

If $h$ of the $k-1$ interior L slots are active, the word has $k+h$ letters. Its chance of having unequal neighbors is $r^{k+h-1}$. Averaging over the occupancy of the L slots gives

$$
\boxed{\ p_k=\Pr(\text{eligible})=\frac12\left(\frac{rs}{2}\right)^{k-1},\qquad
\Pr(h\mid\text{eligible})=\binom{k-1}{h}\frac{r^h}{(1+r)^{k-1}}.\ } \tag{1}
$$

Every eligible state has the same chance $1/(2q)$ per layer of being lost at the front. Hence the survival probability across $T$ more steps is $s^T$ and the mean waiting time up to and including the first break is $2q$ layers. At stationarity, the density of **entries from previously ineligible windows** per layer is exactly the density of exits, $p_k/(2q)$. Counting only the easily visible long-lived cases would give a biased view of births.

There is a local mechanism for every entry. Take an eligible prefix of length $k-1$ that survives the next encounter. At the rear require the two inputs to be dormant with the same color, different from the last active color of the prefix. Their collision extends the prefix by one. Its probability is $p_{k-1}s\,r/(4q)=p_k/(2q)$, exhausting the entry flux. Here (1) extends to shorter prefixes, including a single active R for $k=1$. This derivation does not assume that the long structure already existed.

A path from completely dormant modes illustrates the distinction between formation and creation of information. Give the $k$ R slots alternating dormant colors 0 and 1, all interior L slots dormant color 2. Send the matching alternating dormant sequence through the front, followed by dormant 2. The arrival numbered $i$ from zero reaches slot $i$ after $i$ further layers. It activates that slot and continues as an active mark through the remaining dormant slots. At step $2k-1$ all $k$ are active. This is a deliberately chosen trajectory with inherited colors. The unconditioned flux above is the evidence for spontaneous assembly in the specified ensemble.

### Two meanings of maintenance

1. **Renewal.** Ignore dormant arrivals. The chance that the next active input writes instead of breaking the structure is $r$. The probability of at least $m$ writes before the first break is $r^m$. The mean number is $q-1$. Any fixed number is possible. Uninterrupted writing forever has probability zero at fixed $q$ on the infinite line. The fixed-width claim concerns these specific co-moving positions. An organization able to migrate, divide or change width requires another identity test.
2. **Repair.** Flip just the last R slot from active to dormant, keeping its color $c$. Evolve the disturbed and intact systems under identical external inputs. Require that the intact structure survives and the entire interior of both becomes identical one step later. This happens exactly when the incoming interior slot at the rear is $D_c$ and the front survives. Its conditional probability given eligibility is $s/[(1+r)q]=1/(2q)$. Indeed the last L is dormant with probability $1/(1+r)$ and its hidden color is then uniform. With any other dormant color the damaged slot stays dormant. With an active neighbor of different color the undamaged slot takes the neighbor's color while the damaged slot remains dormant. In the successful case the discrepancy leaves on the outgoing L edge. No global information has been lost.

A different disturbance of the same size at the front is much harder. Restoring the original coloring while keeping the rest unchanged can fail. A collision that turns an inactive front into an active one produces two adjacent equal marks in the new interval, violating eligibility for $k\ge2$. The rule therefore has **limited local repair**. It supplies neither a general error-correcting mechanism nor energetic binding or an autonomous metabolism.

## 3. Can a later encounter read the order?

### A physical intervention

For $q=3$ take the first two active marks of any eligible four-slot interior to be $a,b$. Let $c$ be the remaining color. These names are assigned locally. Simultaneously permuting all the color names changes no answer. Compare two active arrivals in opposite orders. Send three dormant arrivals afterward so that both original carriers have exited. Then apply the same active probe $b$.

| Input order | Four retained marks, newest first | Front after the probe |
|---|---|---|
| $b,c$ | $c,b,a,b$ | Active |
| $c,b$ | $b,c,a,b$ | Dormant |

Both histories have exactly the same two new colors. In the second, the front and the probe match. Their collision changes the mode. The test works on **all 3,000 eligible interiors** out of $6^7$. It holds the interior and later probe fixed across each pair of trials. This intervention deliberately supplies a probe and two alternative settings to diagnose the law. The rates in sections 2 and 4 involve no such controls.

A disconnected archive could supply a matching answer to either test separately. It cannot switch both answers when its own initial state is held fixed and only the live order changes. If a proposed archive already includes the setting as part of an entire history, comparing the passive transcripts cannot exclude it.

### A harder test that the first probe misses

A device retaining **only the most recent mark** could pass that first probe. We therefore added a second test after the initial calculations. In this paragraph let $b$ denote the starting front and $a$ the second mark. Hold both ends of the arrival sequence fixed. Compare

$$
a,b,c,a \qquad\text{with}\qquad a,c,b,a .
$$

After the same three dormant inputs in both trials, all original carriers are gone. The stored words are $a,c,b,a$ and $a,b,c,a$. The first and last marks, multiplicities and set of adjacent equalities all agree. Send the same two active inputs $b,a$, followed by five dormant $a$ inputs. The **outgoing** stream from the rear releases $a$ and then $b$ or $c$ respectively. These are layers 10 and 11 with the first arrival at layer 0. The first outgoing color agrees and the second distinguishes the histories.

Now give the world two more R slots behind the candidate and include both of their incoming L slots. No receiver is reset. Inspect the active or dormant mode of the last R slot after layer 13. By color symmetry there are 500 representative eligible interiors with the specified first two colors, and $6^4=1,296$ outer states. Each of the 648,000 pairs holds all six starting positions fixed.

**First attempt failed.** With three dormant $a$ inputs between writing and readout, no final mode changed. The color stream still carried the order. When the first downstream R could cancel the common $a$ leaving the window, the second slot could not present the necessary alternative active color to the next mark. Changing the third dormant input to $b$ exposed 16,992 switches. This was a follow-up choice.

We then tested **all 27** dormant triples. Seventeen triples gave zero switches, eight gave 16,992 each and two gave 33,984 each. Across equally weighted triples and starting states the fraction was $203904/17496000$, about **1.17%**. The denominator concerns a particular downstream mode at a specified layer. A different measurement can do better, as the outgoing colors demonstrate. The common initial state of the downstream slots and the entire common input sequence after writing are included in the test. The code evolves the common prefix once, counts the downstream states after it and propagates their multiplicities through each continuation.

This distinguishes three achievements. A physical sequence persists, later dynamics releases it in order, and some downstream contexts convert the order into different activity. These have very different success rates. An observer that reliably exploits order still needs an explanation.

### Events without named colors

One intrinsic event compares the new active input with the active input two writes earlier. Call it a **return** if the colors coincide, a **change** otherwise. A valid comparison needs three real writes. To infer the order of two such events from four letters we require all four writes. This criterion uses equality alone. It ignores the waiting times. If $a,b$ in the trial above are previous writes, $b,c$ gives return then change. A separate control $c,a$ gives change then return, also verified for all eligible interiors.

Conditional on a successful write, each color different from the current first letter is equally likely. For any two distinct previous colors the return probability is $1/(q-1)$. The conditional distribution does not depend on the earlier turn sequence, so the successive turn types are independent up to the independent stopping decision. For $q=3$ they supply one fair bit per new comparison. A width $k$ suffices to keep the last $k-2$ comparisons after a full update. Turn type is an observable of a short history. A specific mechanism that reacts to every turn without any probe is still missing.

### The cost of making the structure live longer · E2

Given two valid previous colors, look only at active encounters. A break has probability $1/q$, a return also $1/q$ and a change $(q-2)/q$. Increasing $q$ increases lifetime but makes returns relatively uncommon. The chance that the **next two** active encounters both write, with one turn of each type, is

$$
\frac{2(q-2)}{q^2}\le\frac14 ,
\tag{2}
$$

with equality at $q=4$. Ignoring changes, a return and a break are equally likely, so the chance of at least $m$ further returns before the break is exactly $2^{-m}$. The expected number of further returns is one for every $q$. The chance of seeing both types before the break is $1/2-1/[q(q-1)]$, by subtracting the probabilities of missing each type and adding back the probability of an immediate break. These statements start with two previous colors. Requiring those to be newly written as well costs a factor $r^2$.

This trade-off has a broader version. If the reader compares each new color with the preceding $k-1$ accepted colors including the current front, at most $k-2$ distinct older colors can match it on a successful write. At each active encounter the conditional probability of a successful repetition is at most $(k-2)/q$, against break probability $1/q$. The chance of seeing a repetition before a break is at most $(k-2)/(k-1)$. Sum the pointwise inequality over encounters with neither outcome yet observed, then restart after a repetition. The chance of $m$ repetitions before a break is at most $[(k-2)/(k-1)]^m$. The expected number is at most $k-2$. This limits a fixed set of local equality comparisons. Larger alphabets also carry more information. Other encodings, access to elapsed intervals or a growing reader can change the result.

## 4. Was the apparent history ever written here?

Imagine discovering an eligible window at an arbitrary instant. Its colors may have been present upon assembly. A convincing current pattern alone does not tell us how it originated. We can test this by using the full simulated history as an independent audit.

Define $P_T$ to mean that the most recent **$k$ active entries at the front** took place in the preceding $T$ layers with no break since the earliest of them. Count only transitions that begin and end eligible. This excludes the assembly transition. The first $k$ current letters must then be those actual entries, newest first. Define $F_T$ by running exactly the same test in the reversed history. It uses the other end and the other $k$-letter prefix when read from that end. It does not require the two strings to be identical. Neither test asserts a future intervention can change a sealed past.

### A two-sided probability law · E2

Condition on the entire present interior $w$, including dormant colors. Write $h$ for its number of active L slots. Put $n=k-h$, $m=T-k+1$. Then

$$
\begin{aligned}
b_h(T)&=s^{k-1}\sum_{j=n}^{m}
  \binom{j-1}{n-1}\left(\frac r2\right)^n
  \left(\frac12\right)^{j-n},\\
\Pr(P_T\mid w)&=\Pr(F_T\mid w)=b_h(T),\\
\Pr(P_T\cap F_T\mid w)&=b_h(T)^2 .
\end{aligned}
\tag{3}
$$

An empty sum is zero. The result holds on the infinite line or before the two required exterior regions meet on a ring.

**Proof.** Trace the actual history backward. An original active entry is now an active exit. In the first $k-1$ reversed layers exactly $h$ such exits occur if the structure survives, because each of the interior counterpropagating slots traverses the remaining distance and exits. Its color can change. Its active status cannot change during an eligible transition. Subsequent exits correspond to new arrivals in the backward process, delayed by $k-1$ layers. We need $n$ additional successful active arrivals and then $k-1$ layers of survival for the last to exit.

At any arrival, the conditional chances of a successful active entry, a dormant entry and a break are $r/2,1/2,1/(2q)$. The $n$th success at step $j$ before any break requires precisely $n-1$ successes in the preceding $j-1$ steps and dormant arrivals in all remaining steps. This gives the sum. The final survival factor is independent of the detailed colors. The argument with the time directions exchanged gives the same result since the two interiors contain the same $h$. The two calculations use disjoint exterior data on the present cut. Product independence gives the last line.

Taking the time limit **after** the infinite-line limit,

$$
b_h(\infty)=s^{k-1}r^{k-h},\qquad
\Pr(P_\infty\mid\text{eligible})=\Pr(F_\infty\mid\text{eligible})=r^k .
\tag{4}
$$

The first equality follows by ignoring dormant encounters up to the required success. The second follows by averaging with (1), using $\mathbb E[r^{-h}\mid\text{eligible}]=s^{-(k-1)}$. The two events are independent given $w$. After dropping $h$ their covariance is the variance of $b_h(T)$, so the square of the mean would give the wrong two-sided probability.

For three colors and four slots the chance of a complete four-entry past is $16/81$, about **19.75%**. At fixed interior it ranges from **11.43%** to **38.58%** as $h$ goes from zero to three. The very same interior makes the opposite history more or less likely by exactly the same amount. Even the best decision using the interior to choose a side, conditional on exactly one side passing, succeeds only half the time.

### A rare long memory and a typical short one

A typical origin, an occasional fluctuation and a permanent observer are different claims. In the ensemble, the chance at one specified location of eligibility with at least $k$ prior active entries since assembly is $p_k r^k$. With $L$ possible location-time tests the chance of finding one is at most $\min(1,Lp_k r^k)$. At disjoint equal-time sites eligibility itself occurs independently. Any fixed finite positive-probability history can occur somewhere with probability approaching one as the number of disjoint opportunities grows. It is invalid to infer the likely history of a particular structure from this existence statement.

## 5. A genuine common past at two distant places

The failure of a typical window to identify a direction still permits a shared event. Here is a construction with no sender species and no alignment of the two readers' color axes. It has an explicit cost under the unconditioned distribution. This extension was designed after the single-window calculations and the first simulations.

Index a vertex by integers $i,j$ such that $x=j-i$ and $t=i+j$. An R slot travels at fixed $i$ and an L slot at fixed $j$. At $(0,0)$ let two equal dormant marks meet. Two active marks depart with a common color. At $(1,1)$ the next two inward marks have each crossed one active mark. Dormant inputs pass those marks without changing. If the inward marks match they generate the next pair. Repeat at $(2,2),(3,3),(4,4)$.

Use one of two lists of colors in the five reactions, with $a,b,c$ distinct.

| Emission order at the center | Four most recent emission colors in chronological order | Last two comparisons |
|---|---|---|
| $b,a,b,a,c$ | $a,b,a,c$ | Return, change |
| $b,c,a,b,a$ | $c,a,b,a$ | Change, return |

Both lists start with $b$ and have identical color counts. The four-letter parts are reverses of one another. A reader can use its own names for all colors. It need only compare the equality pattern of its retained marks. Even if a distant reader uses a different naming convention, it gets the same answer.

Choose $d\ge9$. The two candidate fronts meet the first two outgoing rays at $(d,0)$ and $(0,d)$, at positions $-d,+d$ in layer $d$. The receivers move inward. Require each to be eligible just before that first encounter and have first color different from $b$. They can have entirely different remaining contents. Each subsequent pulse meets each moving receiver one layer later than its predecessor. After five accepted writes, each carries the correct order. The reactions are at distinct times, separated by two central layers. A receiving structure counts them one layer apart. The recorded order survives this change of interval.

### Count the cost without prescribing a source in the law

The following is one **sufficient event per specified origin and distance**, not a model-independent bound on all common histories.

* Cut along the outward rays of the first reaction. At the apex use its two inputs. On either side take the inward input at each successive crossing up to distance $d-1$. At the ends take the two untouched exterior interiors at layer $d$. These edges belong to a single stepped cut. Equivalently one can sweep the exterior vertices first, leaving the interior cone for last. The cut law makes all named inputs independent.
* For the first five pairs require the specified matching dormant colors. Each choice of $a,b,c$ and sequence selects ten exact states. There are $2q(q-1)(q-2)$ distinct lists. The earlier activated rays meet the later dormant inputs transparently until their designated reactions.
* For the remaining $d-5$ incoming pairs require both dormant, with no color restriction. This costs $4^{-(d-5)}$. In the rectangle, an off-diagonal vertex reached by one of the first five signals receives an active outgoing color from the nearer diagonal and a dormant input from its exterior side. Induction over the crossings establishes undisturbed transmission.
* Each exterior window independently costs $p_4 r$. They are identified physically by the encounter, with their width and eligibility criterion fixed by the analysis.

Thus the probability of this route up to the reading at layer $d+5$ is

$$
\boxed{\ B_d=\frac{2q(q-1)(q-2)}{(2q)^{10}}\,4^{-(d-5)}(p_4r)^2.\ } \tag{5}
$$

For a stricter test, keep the next three encounters dormant at both fronts. A sufficient condition is that the remaining inward R colors all belong to a fixed singleton and the remaining inward L colors to its complement. Those dormant rays cannot activate one another. This further restriction costs $[(q-1)/q^2]^{d-5}$. By layer $d+8$ all of the original incoming carriers have left both interiors, leaving four co-moving active marks in each. The restriction uses a chosen partition of the colors to count a concrete subset. It is unnecessary for reading the order at $d+5$.

| $d$, three colors | Route through the first reading | Subset after the carriers leave |
|---:|---:|---:|
| 10 | $9.89\times10^{-15}$ | $5.36\times10^{-18}$ |
| 16 | $2.42\times10^{-18}$ | $1.58\times10^{-25}$ |
| 32 | $5.62\times10^{-28}$ | $1.30\times10^{-45}$ |

These small numbers cannot be used as probabilities for intelligent life or even for the best communication route in this gas. They expose the preparation implicit in an attractive demonstration. The rapid suppression belongs to this particular quiet corridor.

### A matched intervention

For each distance, hold the two exterior windows and the remaining corridor fixed while changing the order of the five events on the cut. Alternatively suppress all central emissions by giving the inward dormant streams disjoint colors. Invert the exterior to place each trial on an ordinary starting layer. Evolve the **entire closed ring** with no further switching. For all 256 sets of exterior data at each distance, both orders are read correctly at both sites, including after departure. In the silent control both words retain their former values. No output is selected by agreement.

All preparation choices live inside this one law's state space. They do not explain why a universe should select such routes. In particular, the two readers are approaching, and would eventually meet. This tests simultaneous evidence at arbitrary finite separation, not permanent contact across a cosmological horizon.

## 6. Why do distant structures fail to converge on a common past?

### Agreement at one instant

At any fixed cut, disjoint interiors are independent. Conditioning each separately on its own eligibility preserves independence. For three colors, a proper four-letter prefix has four equally likely patterns of the two return bits. To see this, choose the first two distinct colors, then each next letter has exactly two choices. One repeats the color two positions earlier. Consequently two such readers agree on the two-bit record with probability $1/4$. Agreement says nothing by itself about common origin. The shared route conditions on much more than the two shapes.

Here is a more general constraint that also charges a search for suitable observers. All entropies are in bits. Let $E$ be a selection of histories of probability $s_E>0$. Let $J$ name a chosen set of $m$ disjoint reading regions on a common cut. Allow the choice to depend on the history. Let $R_i$ be each local record, including its references. Each reader tries to recover the same finite history $Y$. In the following equation entropies are **conditional on selection**.

$$
\boxed{
(m-1)H(Y\mid J,E)
\le \log_2(1/s_E)+H(J\mid E)
  +\sum_{i=1}^{m}H(Y\mid R_i,J,E).
}
\tag{6}
$$

**Proof.** For fixed $J=j$ with positive conditional weight, restricting a history to $E,J=j$ costs $\log_2[1/\Pr(E,J=j)]$ in relative entropy from the original ensemble. A randomized search can include its independent seed. Map each history to the selected records using the rule for that **fixed** $j$. Data processing bounds their relative entropy from the original reference law. This reference is a product since the unselected cut is product and the regions are disjoint. Expanding the divergence gives the total correlation $\sum_i H(R_i)-H(R_1,\ldots,R_m)$ plus nonnegative marginal divergences, at fixed selection and $j$.

Now $\sum_i I(Y;R_i)$ equals the mutual information with the joint record plus its total correlation minus the total correlation conditioned on $Y$, all at fixed $E,j$. Bound joint information by the entropy of $Y$, drop the last nonnegative term and average over $j$. The mean selection cost is exactly $\log_2(1/s_E)+H(J\mid E)$. Rearranging gives (6). See [U179](../evidence/sources/U.md#u179) for the information inequalities. For error probability $e_i$, the last entropy for reader $i$ is at most $h_2(e_i)+e_i\log_2(|\mathcal Y|-1)$ for at least two labels, by recording whether it was wrong and, if so, which alternative occurred.

For example, if three specified disjoint readers always recover the same ten fair independent bits within a selected sample, that sample has weight at most $2^{-20}$. Searching for groups among $L$ possible placements can spend up to $\log_2 L$ bits. A selector that encodes the answer can also lower $H(Y\mid J,E)$. Counting a public lookup as local discovery would overstate the evidence. The theorem concerns simultaneous records in a product reference world. It allows influence across the whole history. Serial access, correlated equilibrium, an external reference and genuinely overlapping memories require separate accounting.

### A shared time direction is a different test

Define the signed audit $D_T=\mathbf1_{P_T}-\mathbf1_{F_T}$ on eligible windows and set it to zero on the rest. The sign tests which side alone supplied a complete set of entries. It is **not** a proposed definition of thermodynamic entropy or subjective time.

Equation (3) gives equal probabilities of the two nonzero signs at fixed interior. That fact alone would also hold in a universe with a single randomly chosen sign shared by every region. Two distant regions therefore need a separate test. When the space between intervals exceeds $2T$ lattice units, their relevant past and future cones on the present cut are disjoint. The two finite tests are independent, including after separate eligibility selection. Among the trials with exactly one side passing at each site, the signs then agree with probability $1/2$.

There is also a bound as the duration of the audit tends to infinity. If $D_T$ still differs from $D_\infty$, one direction survived for at least $T$ layers. The conditional mean absolute difference is at most $2s^T$ by a union bound over the two sides. For disjoint cones the other site's present eligibility does not change this tail bound. Expanding the difference of the two products and using $|D|\le1$ therefore gives

$$
\left|\mathbb E[D_\infty^{(1)}D_\infty^{(2)}
       \mid\text{both eligible}]\right|\le4s^T .
\tag{7}
$$

For fixed finite $q,k$, take $T$ increasing with the separation while retaining disjoint cones. The correlation vanishes. More generally the probability that either truncated sign differs from its full version tends to zero, so their full joint law tends to a product. This defeats the proposal of **spontaneous distant alignment for this audit**. It does not rule out symmetry breaking or common boundary conditions in another system.

### Can one conserved structure masquerade as a shared history?

Read all the active letters around a spatial ring. Ignore dormant marks, delete adjacent equal pairs repeatedly, including across the seam, and regard rotations as the same word. This reduced cyclic word is conserved. For a linear word the reduction can be performed with a stack, popping a matching top and otherwise pushing. Deleting an equal pair leaves the stack operation unchanged. On the ring any two first deletions either commute or overlap in a run of three identical letters with the same remainder. Each deletion shortens the word, proving uniqueness up to rotation by induction.

A mixed encounter leaves the active spatial word unchanged. Two unequal active inputs swap between velocities and retain their order in space. A reaction inserts or removes two adjacent equal letters. Every vertex therefore preserves the reduced cyclic word. Related invariants appear in [Menon and Dhar](../evidence/sources/U.md#u243) and [Caha and Nagaj](../evidence/sources/U.md#u244).

An invariant sequence in this universe is real. It can preserve distinctions without recording when anything happened. In fact the two five-event routes leave identical reduced words when the other cut data are fixed. The varied marks start dormant and the activations insert canceling pairs. The local temporal records still change. Conversely a fixed invariant can account for some order visible upon assembly. This explains why neither a static archive alone nor the mere discovery of ordered marks settles the origin of a particular record.

## 7. Would a shared current align the memories?

A universe with a preferred motion could still have no preferred beginning. Could a time-reversal-odd collective quantity synchronize the direction of memory? This is a **separate** proposal tested after the neutral trials. It changes the probability measure while retaining every collision.

Choose a latent sign $Z$ fairly. In one component R is active with probability $3/4$ and L with $1/4$. In the other interchange them. All edges are independent conditional on $Z$, with independent uniform colors. For any color $c$, the weight of $A_c,A_c$ equals that of $D_c,D_c$. Active exchange and every other vertex also preserve the product measure within a component. The mixture is stationary and time reversal interchanges the components. The current is a fluctuating sum of local differences in active occupations. Its global value on a ring is conserved. The bias per vertex is $+1/2$ or $-1/2$ in expectation.

No external choice of a temporal end is used. The sign, however, is shared in the probability law. We have put in long-range correlations, with lower entropy per edge than in the uniform trial. No spontaneous generation of that global variable from independent unbiased data has been shown.

**A locally readable common sign.** Sample eight R slots and seven L slots. Vote positive for an active R or a dormant L. Use a majority over the fifteen estimates. Each vote has chance $3/4$ of agreeing with the component. For disjoint regions the probability of matching estimates is

$$
g^2+(1-g)^2=0.965998892\ldots,\quad
g=\sum_{j=8}^{15}\binom{15}{j}(3/4)^j(1/4)^{15-j}.
\tag{8}
$$

This uses a common *spatial* orientation convention for comparing velocities. It is an intentionally favorable control.

**The memory calculation still gives no alignment.** For a right-moving window let $u$ be the active probability of an opposing L edge. The probability of eligibility is $(1-u)^k(rs_u)^{k-1}$ where $s_u=1-u/q$. The interior count $h$ has conditional binomial law with $k-1$ trials and success probability $ur/s_u$. These follow by replacing each interior probability $1/2$ in the derivation of (1) by its corresponding new weight. The backward audit traces the same R slots in reverse, so its incoming stream consists of the reversed L edges. Both sides therefore see opposing activity $u$, including when the law prefers one velocity. Replace $s,r/2,1/2$ in (3) by $s_u,ur,1-u$ respectively. The two probabilities remain equal at every fixed interior and component. Averaging the infinite-horizon expression again gives $r^k$. The lifetime and finite-horizon coverage can change substantially.

For two disjoint finite audits the signs, when both are nonzero, agree half the time **in either component** and hence in the mixture. Having more candidate structures moving one way can bias which bodies we find. It does not make their records prefer that temporal side.

**An information limit beyond this example.** If any shared variable $Z$ makes disjoint interiors independent at a cut, apply the proof of (6) conditional on $Z$. For each value the selection cost is $\log_2[1/\Pr(E\mid Z)]$ plus the conditional search cost. Averaging the first term over $Z$ given $E$ gives $\log_2(1/s_E)-D_{\rm KL}(P_{Z|E}\Vert P_Z)$, at most the original selection cost. For discrete $Z$, therefore,

$$
\begin{aligned}
H(Y\mid J,E)\le{}& H(Z\mid J,E)\\
&+\frac{\log_2(1/s_E)+H(J\mid E)+
 \sum_i H(Y\mid R_i,J,E)}{m-1},\qquad m>1.
\end{aligned}
\tag{9}
$$

We used conditioning to reduce the remaining estimation and search entropies and the chain rule for $Y,Z$. Without selection or errors at fixed sites, one shared sign supplies at most one common bit. It can orient many devices. It cannot by itself supply a growing common chronology. A field with correlated fluctuations within a component, shared causal inputs with accessible departing copies, or a nonstationary resource could change this conclusion.

## 8. Reproduction, alternative rules and physical scope

### Numerical audit · E4

The [program](../experiments/ordered_memory.py) and [outputs](../experiments/ordered_memory.json) are self-contained with NumPy. Follow [the environment instructions](../REPRODUCING.md). Dormant colors are encoded as $0,\ldots,q-1$ and active colors by adding $q$. A ring has $N$ vertices per layer. In the co-moving frame apply the stated pair map at all vertices and shift the L outputs by one place. Undo by shifting back and applying the map again. The reference checker recomputes (3) using a recurrence for the probability of accumulating $n$ successful writes in $t$ steps before a failure. With $f_0(t)=1$ and $f_n(0)=0$ for $n>0$, it uses $f_n(t+1)=[f_n(t)+rf_{n-1}(t)]/2$ and multiplies by $s^{k-1}$.

**Exhaustive controls.** For $q=3,k=4$ enumerate all $6^8=1,679,616$ inputs consisting of the seven-edge interior and the next incident edge. There are 18,000 rows with an eligible interior and 6,000 with a candidate active write. The gas has 3,000 entries, 3,000 exits and 3,000 exact one-step repairs of the tail among the eligible rows. The following changes preserve reversibility and the uniform law.

| Rule | Eligible one-step updates correct on the 6,000 candidate writes | Entries | Exact tail repairs |
|---|---:|---:|---:|
| Stated gas | 6,000 | 3,000 | 3,000 |
| Keep reactions but remove exchange between distinct active inputs | 0 | 12,168 | 1,332 |
| Also exchange colors between mixed active and dormant inputs while retaining their modes, starting from the stated gas | 2,016 | 12,168 | 1,332 |
| Let everything pass unchanged | 0 | 12,168 | 0 |

A candidate write is defined from the inputs under the original criterion. Correctness requires continued eligibility and the exact new first four letters. Entries in the controls count appearances of the **shape**. Even free motion makes shapes appear. In the separate probe trials of section 3 none of the three controls passes the full retention test for either order. A spatial check on all $6^4$ two-vertex ring inputs finds no change of the reduced cyclic word in the proposed gas, versus 72, 672 and 72 changes under the three controls respectively. These finite comparisons do not classify all reversible rules.

**Unconditioned rings.** Each combination of $q=3,4,8,16$ and $k=4,6$ uses 4,096 independent rings of width 96. We evaluate every translated right-moving window. The 3,145,728 locations are overlapping tests on 32,768 independent worlds. No selection on the outcome. Inspect 32 steps in each direction. The direct evolution tracks actual crossing colors. In every passing case the observed entries match the retained sequence in the appropriate order. The inverse recovers all original states, including unselected sites. Seeds are $230000+100q+k$.

| Colors, four slots | Eligible / 393,216 | Written on preceding side | Written on reversed side | Both | Predicted fraction on each side |
|---:|---:|---:|---:|---:|---:|
| 3 | 4,196 | 851 | 848 | 196 | 19.75% |
| 4 | 6,880 | 2,158 | 2,131 | 705 | 31.64% |
| 8 | 13,366 | 7,810 | 7,765 | 4,559 | 58.62% |
| 16 | 18,271 | 14,104 | 14,110 | 10,884 | 77.25% |

For example, in the first row 655 pass only the preceding test, 652 only the reversed test and 2,693 neither. A failed audit can reflect the finite horizon or assembly history. Standard errors in the output use independent rings. For ratio $\hat p=\sum_i X_i/\sum_i N_i$ use the sample standard deviation of $X_i-\hat p N_i$ divided by $\sqrt{4096}\,\bar N$. The first row's two fractions are $20.28\%\pm0.74$ and $20.21\%\pm0.72$ percentage points, with one estimated standard error. For $q=8,k=4$ forward survival over 32 layers was 11.89% against 12.68% predicted, about 2.09 estimated errors low. For $q=3,k=6$ neither direction had a full 32-layer survivor among 331 candidates. The resulting zero sample error is uninformative for that rare event. The exact survival probability is about 0.293%.

**Distance tests.** With $q=3,k=4,N=64,T=16$ take 8,192 new rings, seed 230099. Sample the two opposite interiors independently and uniformly conditional on eligibility, leaving all other data unbiased. Their two-bit words agree in 2,122 cases (25.90%, estimated standard error 0.48 percentage points). Of 729 cases with exactly one complete side at **each** site, 349 agree in sign (47.87%, estimated standard error 1.85 points). These are distinct denominators. No convergence claim relies on the samples alone.

**Current control.** For each of the two tilted components run 4,096 more rings with the same sizes and horizon, seeds 230425 and 230475. On unselected sites the two votes agree in 7,908 of 8,192 trials (96.53%). Then independently resample the two interiors with their correct eligibility weights inside each component. With both temporal signs defined, they agree in 190 of 381 and 75 of 149 trials respectively, together 265 of 530 (50.00%, estimated standard error 2.17 points). This is a stratified control. The two percentages describe different tests and selections.

**Constructed routes.** Use $k=4,q=3$, width $4(d+8)$, seeds $230300+d$. Set $a,b,c=0,1,2$ for the relabeling-invariant pair of trials. Draw two compatible interiors independently on the stepped cut. Beyond the five emitting pairs choose inward dormant 0 on one side and uniform dormant 1 or 2 on the other. Retain the same interiors for all three versions. The program fills the exterior of the cone by inversion and then checks the selected edges again in ordinary forward motion from one starting layer. Section 5 reports **conditional** results. The small probabilities in (5) were calculated, not inferred from finding such events in 256 unbiased samples.

### Established work, new questions and possible tests

Reversible gases and interacting cellular automata have substantial precedents, including [hard-core transport](../evidence/sources/U.md#u239), [two-species time-reversible rules](../evidence/sources/U.md#u240), [Rule 54](../evidence/sources/U.md#u241), [particle and field automata](../evidence/sources/U.md#u242) and [single-file charge transport](../evidence/sources/U.md#u245). The distinction between an invariant and a functioning record also matters for quantum dynamics. [Wang and collaborators](../evidence/sources/U.md#u246) reported different dynamics from different initial domain-wall counts at matched energy and quantum numbers in a superconducting processor (E1). That experiment gives no evidence for this gas as a fundamental physical law.

[Wolpert and Kipper](../evidence/sources/U.md#u137) discuss records accessible in both time directions. [Mlodinow and Brun](../evidence/sources/T.md#t21) emphasize robustness and freedom from tuning a memory to its subject when a thermodynamic direction exists. Our neutral ensemble has no such thermodynamic gradient. This work makes no priority claim for reversible gates, equilibrium invariance, cancellation of pairs or time-symmetric memories. Its proposed tests combine spontaneous assembly, a physical response to order, two-sided provenance at fixed interior and a route with an explicit selection cost.

**Prospective test · E5.** A reversible logic array could implement the six states per edge with two unused states in a three-bit encoding. Extend the pair permutation by the identity on any input containing an unused state. Prepare separate shots uniformly on the six valid states. Do not measure intermediate wires destructively and then interpret reversal as undisturbed. First test all 36 input pairs, both directions and the inactive extensions. Fix a gate-error budget before collecting the order data. For example, if the total probability of incorrect preparation, propagation or readout over the complete trial is bounded by 0.02, the stated gas predicts at least 0.98 correct responses for each order. The straight-through control predicts at most 0.02 for the order requiring the front to turn dormant under probe $b$. A union bound over calibrated errors suffices for the budget without assuming independent gates. If the bound fails, reassess the implementation. Such an experiment could test physical realization of the mechanism. It would not establish that spacetime consists of these gates.

No experimental records were collected, and no laboratory feasibility or cost is assumed. The system is classical, has a finite propagation cone and a distinguished lattice frame, and has no derived Lorentz symmetry, gravitational field, quantum measurement rule or continuum limit. Its order-sensitive behavior is consistent with information conservation because older marks leave the region.

## 9. What survives as a candidate theory of the universe?

| Charter direction | Surviving result | Limit of the explanation |
|---|---|---|
| Structure and higher dimensions | Local encounters support a bounded moving interval with an exact formation flux | The diamond network supplies position, rank and speed. Neither binding nor the observed spatial dimension has been derived |
| Time | Two event orders cause distinct later reactions. Entry counts give a local ordering | Layer timing is supplied. Even a bias in a conserved current fails to align the memory audit |
| Measurement and definite reality | An order change switches a physical response | The variables already have definite classical values. No quantum probabilities or unique outcome follow |
| Consciousness | No experience postulate is required to write a record | There is no test of integration, report or phenomenal awareness here |
| Self and memory | Membership can turn over, a tail can be restored and a recent history retained | No general repair, persistent identity under migration, autonomous self-model or unlimited archive |
| Local access | Complete interior data can be exactly inconclusive about temporal origin | External histories, nonlocal observables or a prepared signal alter the question |
| Causation and agency | Changing the order at fixed exterior data changes both distant records | An experimenter specifies alternatives. Deliberation and choice are not derived |
| Ontology | One local permutation supports passive invariants and active history dependence | A dynamical description and a consistent entire history can agree on all these observations |

**Reassessment.** The claim that order-sensitive local memory always requires initially blank registers fails in this model. The stronger claim that equilibrium assembly naturally explains widespread agreement about a growing past fails too. A persistent current is a concrete rival that supplies shared motion at the price of a common bias. It passes the velocity test and fails the temporal test. The result is a mathematical mechanism (E2), checked in simulations (E4), with a test of implementation (E5). The proofs and counterexamples address L1–L5, the physics audit, predictions and simulations L6–L8. Equations (3), (5)–(7) and (9) are candidates for independent mathematical review under L9. Priority and external replication remain open. A universal ontology or theory of consciousness would be a further conjecture.

**Next candidate · E6.** An interacting universe might produce a common past if the dynamics that maintains local structures also carries away damaged states and sends the same succession of changes into many independently usable records. A single conserved sign is too little. The source of correlations must have a history of its own.

The next comparison should allow energy exchange, changes of material membership and a growing region that can accept the outgoing information. Count a group as self-maintaining only if it can restore its organization under repeated independent disturbances **and preserve the order of old events through repair**. Test whether a single early perturbation changes the sequence stored in distant groups after all original carriers have gone. Compare with an ensemble that has the same current and local lifetimes but lacks shared causes. Charge every special boundary, postselection and reference. If success requires inserting a reservoir already able to absorb the disorder on one chosen temporal side, the origin of that asymmetry is still the central question.
