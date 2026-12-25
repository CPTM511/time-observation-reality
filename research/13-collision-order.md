# Can collisions make a clock and a common past?

**Research note 13 · 25 December 2026 · v0.2.0-alpha.13**

[Foundations study](https://github.com/CPTM511/time-observation-reality/issues/6) · [Charter](../paper/charter-v1.md) · [Program](../experiments/collision_order.py) · [Results](../experiments/collision_order.json) · [Assessment](../STATUS.md)

Imagine taking away the grid, the clocks on the walls and the broadcaster at the center of [our last model](12-overlap-order.md). What remains that could define a place, an interaction or a time?

**Candidate · E6.** Start with interchangeable quantities and the smallest changes that preserve their sum. Let an indivisible return of these changes determine which ones can occur directly. Require a collision to preserve a second quantity, the sum of squares. Perhaps the encounters themselves can supply clocks, the spreading of evidence and an explanation of why observers remember the same past.

**How it could fail.** A choice of elementary changes might already encode geography. Different orders of independent collisions might predict different travel times. Signals might circulate without leaving a trace. Even if many traces exist, a reader without a timing cue might almost never find them. We test all four possibilities.

**Result.** A restricted version produces a circle of interactions and two propagation paths. Observers can count local encounters to predict the return of a tracer, without giving distant clocks a common phase. The simplest dynamics only rearranges the carriers. It supplies no mechanism for multiplying records.

A second, explicitly stronger law can write one collective fact across the circle without designating a source. The same encounters erase it again. In a balanced example with 100 carriers, every opposing pair can read the answer at one selected stage. At an unannounced encounter the best local accuracy is **50.25%**, even after starting with blank memory. In a quantum extension, the data can lose coherence and later recover it. None of these effects selects a unique past.

![After one sweep each opposing pair can read the global parity. After two the registers are blank. With no phase label, local accuracy falls toward one half as the system grows.](../figures/collision-order.svg)

## 1. Which changes can be elementary? · E2

Take $N\ge4$ interchangeable slots holding integers $z_i$ with $\sum_i z_i=0$. The names used in the calculation carry no spatial or temporal meaning. Use the squared norm in this **space of quantities**. The shortest nonzero changes with zero sum have one entry $+1$ and one entry $-1$. Write $r_{ij}=e_j-e_i$. These are the familiar type A roots [U169](../evidence/sources/U.md#u169). There is initially a direction of change for every ordered pair. This alone gives no sparse physical space.

**Selection principle.** Admit one collection of shortest directions whose sum vanishes, which touches every slot and which contains no nonempty proper subcollection with zero sum. The collection is unordered. Its sum is a relation between possible changes, before choosing a history. A direct collision may use a multiple of one admitted direction.

Draw $i\to j$ for $r_{ij}$. Vanishing sum means that as many arrows arrive at each vertex as leave it. Following arrows until the first repeated vertex gives a simple directed cycle. Its arrows already sum to zero. Irreducibility therefore leaves just that cycle. Spanning forces it to visit all $N$ slots. Conversely any such cycle works. Its neighbors can also be recognized from the inner products of the admitted directions. Consecutive ones have inner product $-1$, disjoint ones zero.

Thus all $(N-1)!$ labelled possibilities have the same circular geometry. A uniform draw gives no preferred slot. Each history uses one fixed choice. The two ends of an edge are one step apart by definition. At distances smaller than half the circumference each ball grows linearly with radius.

**First defeat.** We derived a shape within a postulate that already favors one irreducible circuit. We supplied slots, integer quantization, a quadratic form and the persistence of the chosen family. Without irreducibility, unions of small circuits can realize every connected graph by including both directions on every edge. Allowing every minimum change at every encounter makes any two slots direct neighbors. This principle in its current form also predicts only one large spatial dimension. It fails as a literal account of the observed spatial world.

## 2. What interaction does conservation force?

For an admitted pair write a change as $(x,y)\mapsto(x-\lambda,y+\lambda)$. Preservation of $x^2+y^2$ gives $2\lambda(\lambda+y-x)=0$. The sole nontrivial possibility is $\lambda=x-y$, an exchange. This determines the output, leaving the occasion of the collision open.

**Additional premise.** Work in the fully occupied sector $z_i\ne0$. Use the orientation of the circuit to call positive carriers right-moving and negative carriers left-moving. Only an approaching pair $(+,-)$ can exchange. Neither carrier overtakes a carrier of its own sign. All available contacts eventually occur. We take histories to differ only by their physically distinct contacts and dependencies, identifying reorderings of disjoint encounters. There is no specified waiting time between independent events.

This premise is consequential. If every exchange is permitted, a single pair can undo itself indefinitely. Distant regions can remain inactive. A zero entry frozen by the sign rule can cut the circuit. The quadratic law by itself gives neither a working clock nor a speed.

There are $K$ positive and $M=N-K$ negative carriers. In the minimum squared-norm sector with every slot occupied and even $N$, all magnitudes are one and neutrality forces $K=M$. The general counts below also allow unequal populations, using appropriate integer magnitudes. The signs follow the local exchange of an occupied site and a hole in an exclusion process on a ring [U171](../evidence/sources/U.md#u171). We supply no stochastic rates. The contact condition is related to scheduling by edge reversal [U170](../evidence/sources/U.md#u170).

**Is this a force?** A slot's next value depends on its neighbor. Yet a description in terms of moving carriers gives free passage with their original values intact. A theory that calls this a new force must distinguish the descriptions. This model cannot. When two histories differ only in passive labels on $s$ carriers, their displayed labels can differ at at most $s$ slots at any common cut. A cut specifies a stage between events on each carrier, respecting their dependencies. This bound assumes the same sign paths in both histories. Changing a sign could also change the event order.

## 3. Time from encounters · E2

A bond is a pair of neighboring slots. Its local tick is one contact on that bond. Two eligible contacts never share a slot. Performing one leaves the other available, with unchanged inputs. A contact that is ready can be brought to the front of any continuing schedule by commuting it past earlier, disjoint events. Repeating this argument makes finite predictions independent of the order in which such events are listed. There is always an approaching pair on a ring containing both signs.

Let $n_i$ count contacts at the bond from $i$ to $i+1$ since any reference cut. Write $b_i$ for the indicator of a positive carrier there. Conservation gives

$$
b_i' - b_i = n_{i-1}-n_i.
$$

Neighboring counts differ by at most one, so counts at sites $d$ edges apart differ by at most $d$. They grow without bound on an infinite continuing history of this finite system. All their asymptotic ratios are one. No common reading of zero was physically sent. An actual instrument that stores its count would require memory. Counting occurrences is an operational definition of elapsed time here.

### The return prediction

Follow the outgoing positive from an event to its next contact, an operation $R$. Follow the negative instead, an operation $L$. These reach the next bonds to the right and left. Immediately after a contact its two slots have signs $(-,+)$. Each must change through the neighboring bond before the original bond can fire again. The two incoming replacements meet at its next contact. Hence $RL=LR=T$, one local tick on the original bond.

Same-sign carriers keep their cyclic order. Between two visits of a particular positive to the same bond, each other positive crosses that bond exactly once. Counting the return and excluding departure gives **$K$ ticks**. A negative takes **$M$ ticks**. Thus

$$
R^N=T^K,\qquad L^N=T^M,\qquad R^M=L^K .
$$

The last identity follows by cancelling the common $R^K$ from the first relation using $T=RL$, or by following the same pair to its next meeting. Cancellation is valid on a history extended in both directions. Each incoming carrier has a unique preceding contact. A tracer can be an extra passive label. Identical unmarked carriers do not by themselves tell an observer which one returned.

A **test on an unused route** follows. Given the circumference and the positive return count at one bond, the negative return count at any other bond must equal the circumference minus that count. No fitted propagation delay is available. The identities survive changes in the initial sign order. They fail if carriers overtake or some encounters go uncounted.

### What kind of speed follows?

On the unwrapped event diagram, take $u$ right and $v$ left steps from an origin. Set $t=(u+v)/2$ in local ticks and $x=u-v$ in bonds. A local tick increases both $u$ and $v$ by one. Any forward path obeys

$$
|x|\le 2t,\qquad t^2-x^2/4=uv.
$$

For $0\le u<M$ and $0\le v<K$, the paths between the origin and that event fill a rectangle of $(u+1)(v+1)$ events including the endpoints. Indeed, paths to the same bond have step-count differences with $\Delta u-\Delta v$ a multiple of $N$. Replacing a full positive circuit by $K$ local ticks identifies $(M,-K)$ with zero. After that reduction an extra local tick would be a distinct event. No other nonnegative representative connects the given endpoints in this range.

This is a discrete causal cone, in the spirit of [event-counting constructions, U172](../evidence/sources/U.md#u172). A passive bit travels along one boundary. A dependence on both incoming values needs a coupling, as in Section 4. Counting possible paths alone can overstate the actual spread of evidence.

On the circle the identification changes $(t,x)$ by $((M-K)/2,N)$. The coordinate $t'=t-(M-K)x/(2N)$ is single valued and preserves local tick intervals. It assigns right and left steps durations $K/N$ and $M/N$. The measured full-circuit speeds are $N/K$ and $N/M$ bonds per local tick. In the balanced case both equal two. These are ratios of counts. An overall rescaling, arbitrary delays in an external description or a different definition of a clock need additional physical tests. The model predicts no speed in meters per second, no equivalence of real clocks and no continuous Lorentz symmetry.

For $N=100$ with equal populations, a tagged signal needs **50 local ticks** in either direction to return. That prediction has used neither a master clock nor a distinguished emitting site.


## 4. Can the same encounters write one common fact?

**First repair fails.** Give each carrier one additional bit. Assume a reversible binary collision treats the two roles symmetrically, so exchanging input roles exchanges output roles. The gate must permute the fixed pair $00,11$ within itself and the pair $01,10$ within itself. There are just four rules, each a swap or identity with optional simultaneous complementation. None increases the number of bits affected by a change. Dropping role symmetry or adding internal states changes the question.

### A second repair · E6 with conditional results E2

Give each carrier a data bit $a$ and a separate register $w$. These internal states have equal assigned cost in the original quadratic form. Let data stay with the carrier. Require each register to update reversibly from just its old value and the other carrier's datum. Zero leaves the register unchanged and one must have some effect. The only remaining binary permutation flips the register. For a positive $p$ and a negative $j$ the rule is

$$
w_p\gets w_p\oplus a_j,\qquad w_j\gets w_j\oplus a_p.
$$

Here $\oplus$ means addition modulo two. Either incoming datum changes a measurable outgoing value on the other carrier. A passive exchange would fail this test. The coupling follows from the **added** memory conditions. The original norm cannot distinguish it from leaving both registers alone. The two-bit construction suffices. We have made no minimality claim about three-state carriers.

**A sweep** from any cut contains one meeting of each positive with each negative. It has exactly $KM$ contacts. Its definition uses the events, with no simultaneous instruction to fire or reset. To prove it defines a possible later cut, number the slots in circuit order just for calculation. List each initial pair $(p,j)$ by the forward gap $g=(j-p)\bmod N$ from positive to negative. At that encounter the positive will have passed the negatives in the open gap. The negative will have passed the positives there. These earlier contacts all have smaller gaps. After them the pair is adjacent, since those two numbers sum to $g-1$. Process the pairs by increasing gap. Equal gaps give disjoint pairs. This constructs the sweep, and reordering independent encounters leaves the result unchanged.

Every positive moves $M$ slots forward. Every negative moves $K$ slots back. Both are the same rotation modulo $N$. Follow carrier identities to compare registers across cuts. Define $A_+$ and $A_-$ as the parities of the data in the two populations. For example a parity is one when the number of ones is odd. After a sweep

$$
w_p'=w_p\oplus A_-,\qquad w_j'=w_j\oplus A_+.
$$

From blank registers **any opposing pair** can read the collective fact $Y=A_+\oplus A_-$ by comparing its registers. When the data are independent fair bits, every proper subset of the original bits leaves $Y$ completely unknown. There is no selected broadcaster. This is a fact about the whole configuration. It is conserved and was already mathematically defined before the first contact.

### How many readers, and for how long?

Pairs about to meet are disjoint and require no long-distance collection. Let $m$ be the number of $(+,-)$ boundaries on the initial cut. The rotated cut after the sweep has the same $m$ ready pairs. A uniform ordering at fixed $K,M$ gives

$$
\mathbb E[m]=N\frac{K}{N}\frac{M}{N-1}=\frac{KM}{N-1}.
$$

At $K=M=50$ this is about 25.25 simultaneous readers. An alternating arrangement gives 50, including pairs half a circumference apart. A segregated arrangement gives one. These readers are measurements of two adjacent carriers. We have yet to build observers with enduring identities.

Repeat the same contacts for a second sweep. Every register returns to its original value. For balanced populations the rotation also cancels, and **every bond has fired $N/2$ times**. The sign pattern is restored, so the count identity makes all counts equal. Divide $2KM$ contacts by $N$ to obtain the result. Thus the same winding count that predicts a tracer's return predicts the exact loss of the record. With unequal populations, $B=\operatorname{lcm}(2,N/\gcd(N,M))$ sweeps suffice to restore the full labelled state. A smaller period may suffice on special inputs.

### A new local intervention

A newly flipped datum brings a sharper test than a value fixed forever. Choose any positive carrier. Flip its data bit just after its first contact in a sweep, holding the rest fixed. The first negative missed the change. Every other negative registers it. Readers containing one of those later negatives recover the updated global parity at the sweep boundary. The gate that changes the input is a test intervention, outside the autonomous rule.

In a twelve-slot alternating case choose each positive in turn. Use all 4,096 data words and an independent fair choice of flip or no flip. Five of six pairs always get the updated parity, and the one that missed the change succeeds half the time. Across 294,912 pair readings the accuracy is **$11/12$**. Yet the parity answer agrees with the flip choice only **half** the time. The original unknown parity masks the intervention. The local registers respond to a new occurrence while failing to identify that occurrence in isolation. A before-and-after comparison with a stored old parity would add a resource.

## 5. When would an internal reader actually see the record? · E2

The successful sweep comparison used a particular cut. Now give the reader no announcement of that cut. Assume $K,M\ge2$, independent fair data, initial blanks and no later intervention. Sample one of the $2KM$ contacts uniformly across two sweeps. At the contact the reader sees exactly the four incoming bits $(a_p,a_j,w_p,w_j)$. Reading the outgoing bits would supply the same information because the gate is invertible. There is no retained history. This is sampling by encounter count, with no claim that observers in nature sample that way.

For a given initial sign arrangement there are two chances to read the parity at a contact.

1. **First sweep.** Each register contains the parity of the opposite carriers already met. The two data bits supply the current pair. Every other carrier must lie in the initial open gap from $p$ to $j$. Otherwise a missing fair bit makes $Y$ unknowable. This is precisely an initially adjacent $(-,+)$ pair, considered in the other direction around the ring. There are $m$ such contacts. The decoder uses all four bits.
2. **Second sweep.** Each register starts with the whole opposite parity. Already repeated contacts now cancel. Any earlier repeated partner is a missing independent bit. Thus only pairs initially adjacent as $(+,-)$ work. There are again $m$ such contacts. The decoder uses just $w_p\oplus w_j$.

A reader given the initial sign geometry, identities and position in the sequence knows when one of these cases holds. Its accuracy is $1/2+m/(2KM)$. For a reader given **only the four bits**, the two exceptional cases produce identical uniform distributions over the sixteen reports. In either case each register includes at least one independent unknown bit beyond the two displayed data. The two correct answers disagree precisely when the displayed data differ, half the time. All other contacts give equal weight to both target values for each possible report. The best accuracy therefore falls to $1/2+m/(4KM)$. Simply answering with the register parity attains it.

Average over uniformly ordered signs at fixed population counts. These are exact results for the stated law.

| Information given to the reader | Best accuracy | 100 carriers, 50 of each sign |
|---|---:|---:|
| Ready pair at the announced end of the first sweep | $1$ | 100% |
| Random contact, with geometry and stage supplied | $1/2+1/[2(N-1)]$ | 50.51% |
| Random contact, four incoming bits only | $1/2+1/[4(N-1)]$ | 50.25% |
| Independent fair starting registers, using a contact selected without inspecting the bits | $1/2$ | 50% |

The third result concerns a local observer at one event. A device with remembered clock readings or a different selection rule would need its own analysis. **The larger this model becomes, the more readers can share one answer at a chosen cut, and the less a typical single encounter tells a reader.**

## 6. Try to remove the hidden direction · E2

**Remove the blank preparation.** For independent fair initial registers the conditional update on all registers is a permutation for every data word. They remain uniform and independent of the data at any cut selected independently of these bits. Each local reader lacks at least one other fair data bit. Its success is exactly one half. The blank condition costs $N$ bits of relative entropy against the uniform register reference at a specified cut. This is a cost of this preparation, with no assertion of minimality or heat dissipation. With independent register error probability $p$ at the initial cut, the parity of a ready pair after a sweep is correct with probability $(1-p)^2+p^2$.

**How much order is actually needed?** Requiring every register to start at zero is stronger than necessary. Fix the sign layout and $r$ disjoint opposing pairs at the end of a sweep, independently of the register contents. Their prescribed register comparisons all equal $Y$ exactly when the two initial register bits within each chosen pair agree. Under independent fair registers this has probability $2^{-r}$. For 25 pairs it is **one in 33,554,432**. Requiring the comparison to work for every possible opposing pair forces all $N$ registers to be equal, with probability $2^{1-N}$.

For the fixed decoder these exponents are sharp preparation costs in bits of relative entropy for certainty. Conditioning the uniform reference on the required equalities attains them. Even if an observer can select among $J$ candidate cuts and pair lists specified independently of the bits, the union bound gives at most $J2^{-r}$ for success somewhere. The probability refers to the stated reference measure. Choosing pairs after seeing their contents or supplying a different physical measure changes the test. The equalities reveal how much special order the writing rule was borrowing.

**Try both temporal sides.** Reverse the contact order and negate the signs of the charges. Each reversed exchange is eligible and each register gate undoes itself. In the balanced case the readable cut lies between two identical blank cuts. Starting from either blank boundary, the register response at the middle to a flipped datum is the same, after tracking carrier identity. This compares two separate boundary interventions. It does not say that a later laboratory choice can change an already fixed past.

Even a reader knowing the stage can recover a fact without identifying a privileged writing direction. Assign equal weight to a history and its reversal. The statistics of the middle parity comparison give no preference between them. A velocity reference or an instrument instructed to record only after a chosen input is additional physical structure. A local arrow could still arise relative to other asymmetric processes. We have not derived a common direction of retention, dissipation and agency from the rule.

### A quantum test of the distinction · E3

Keep the charge paths fixed. Implement the reversible bit operations as permutations of computational basis states. This is a unitary model for internal qubits, with no superposition of geometries required. In carrier coordinates a sweep translates the register word by a binary mask $f(a)$ containing $A_-$ on positives and $A_+$ on negatives. The data density matrix element between words $a$ and $a'$ is multiplied by

$$
\operatorname{Tr}\!\left[\rho_W X^{f(a)\oplus f(a')}\right],
$$

where $\rho_W$ is the initial register state independent of the data and $X^v$ flips the bits selected by $v$. Compare three preparations.

| Register state | Coherence between different parity sectors | What the registers reveal about a fair $Y$ |
|---|---|---|
| All zero | Vanishes | One opposing pair reads $Y$ perfectly. |
| Maximally mixed | Vanishes by the trace of a nonidentity bit flip | Even the entire register system has the same conditional state for each input. |
| Tensor product of equal positive superpositions | Unchanged because each flip leaves the state invariant | No record. |

For a uniform coherent superposition of all data words the first two preparations give the same reduced data purity $1/4$, since the four joint parity sectors have equal weight. They have radically different records. The second sweep restores the original joint state in carrier coordinates if no outside measurement intervenes. An accessible purification of the mixed registers would change the observer's resources. Nothing here copies an arbitrary unknown quantum state or selects a single experienced outcome.

[Zwolak, Quan and Zurek, U126](../evidence/sources/U.md#u126) study mixed environments and accessible information. [García-Pérez and colleagues, U173](../evidence/sources/U.md#u173) compare decoherence and objectivity in collision models. This calculation ties the distinction to the same finite return that determines the internal clock. It uses an explicit conditional unitary and makes no claim of a new general decoherence theorem.


## 7. Assessment of the proposed foundation

**The strongest rival** is a fixed one-dimensional track carrying two streams of particles. Give it the same collision table and the same preparation. Deleting the construction from minimum changes leaves every timing and record prediction intact. In a second control, deleting only the writing gate keeps the timing and removes the record. Reversible collision computation has established precedents [Margolus, U130](../evidence/sources/U.md#u130). The account from elementary changes needs an additional prediction to win against ordinary propagation.

| Charter question | Surviving conclusion and boundary |
|---|---|
| Structure and dimensions | The allowed local directions follow from one spanning minimal return. Its circular geometry fails as a model of three large spatial dimensions. |
| Time | Counts of the same contacts fix relative clock rates, winding delays and a causal cone. No absolute scale or common thermodynamic arrow follows. |
| Quantum observation | The same dephasing can coexist with perfect or absent register evidence. The definite outcome remains open. |
| Consciousness | None of the readout predictions requires subjective experience. A reason for experience remains missing. |
| Self and memory | A local reader without stored timing has vanishing advantage at large size. A persisting subject would need a physical history of its own. |
| Higher dimensions and access | The high-dimensional configuration space and the accessible one-dimensional circuit have different meanings. No additional physical dimension was detected. |
| Causation and agency | Intervening on an input separates a passive crossing from a writing interaction. A source of independent interventions within the closed universe remains unexplained. |
| Ontology and this reality | Permutation symmetry selects no named origin. An ordinary prepared track explains the same observations. The measure on actual histories is open. |

**Mathematical unity** survives in a restricted sense. The same contact counts predict a propagation time and, for the extra register rule, an exact recurrence of memory. **Physical unity** fails in the strong proposal. The circuit selection, approach condition, writing coupling and low-entropy registers play distinct roles. **Ontological unity** has no independent support from this example. The model predicts that a large number of simultaneous records can coexist with no preferred past.

### What would change that judgment? · E5 and E6

Test a family of **intersecting** returns. A nontrivial scattering law would have to determine both which changes can turn into one another and how long newly created records survive. Fit no separate graph, travel delay or memory lifetime after seeing the answer. Reject a candidate that requires a global selector of readable times, reduces to free passage under relabelling, or predicts the same input response when its writing mechanism is removed.

One decisive test would generate an unpredictable local event within the model. Identify several separated devices before seeing that event. Predict its arrival and the interval in which each can identify it, with independent evidence of which temporal side was the source. Compare the fraction of successful internal observations in both directions with the probability under an equally costly prepared boundary. Keep failed observers and missed events in the denominator. Such a result would go beyond recovering a conserved global parity at a designated cut.

### Reproduction and scope · E4

The [program](../experiments/collision_order.py) counts directed choices through six slots. For four through ten slots it checks all 1,920 sign arrangements having at least two carriers of each sign, including unequal populations. It compares a direct formula for the contact location with two different orders of executing local exchanges. Passive labels test winding times. Register masks identify informative events among 74,456 contacts. Explicit counts of 597,248 local reports at sizes four, six and eight check the optimum without timing information. The two boundary interventions give identical middle responses in all 3,224 single-bit comparisons on balanced arrangements through ten slots. The memory test enumerates all initial registers on alternating cuts through twelve slots. The quantum check counts equal masks and traces of bit flips for four and six carriers.

The [separate verifier](../tools/verify.py) advances all eligible bonds in parallel until each has fired $N$ times. It reconstructs winding delays, counts of interfaces and the stated decision probabilities without importing the model. See the [saved results](../experiments/collision_order.json) and [reproduction guide](../REPRODUCING.md). These are synthetic checks of conditional mathematics. They supply no new observational data, independent replication, experimental demonstration or priority claim.
