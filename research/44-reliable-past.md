# How often does matter acquire a new shared memory?

**Research note 44 · 31 December 2026 · v0.2.0-alpha.44**

[Figure](../figures/shared-renewal.svg) · [Calculation](../experiments/shared_renewal.py) · [Results](../experiments/shared_renewal.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

Three objects each carry an accurate record of a signal. Another encounter has overwritten the surface of each one. The old signal can still be read from the relation between the surface and a second mark inside the object. How many of these objects were actually present when the first signal appeared?

**Almost none of the original witnesses may remain, even in a world full of accurate records.** In one reversible model, at least three such records are present **99.86%** of the time. At the ordinary rates chosen below, the chance that even three bonds present at the start still exist is below **1.66 per million**. Most records are inherited. Slow the formation and breakup of the material by a factor of a trillion and the distribution of every instantaneous material state stays the same. Now a stringent test of continuity succeeds in more than **97.51%** of cases, in both directions of time together.

Even in that slow version the records have a different history from the objects. In more than **97.51%** of all snapshots, at least three original bonds have lost their first mark and acquired the same value again. We can establish this without tracking which particular bonds failed.

The example works by forbidding incompatible marks throughout the system. It gives a concrete price for that assumption. Making records more abundant makes fresh common histories exponentially infrequent.

![Records remain abundant in a gas of 48 units while the probability that the original bodies survive depends strongly on the speed of bond changes.](../figures/shared-renewal.svg)

## 1. Could the same law produce matter and a common past? · E6

**Suppose the fundamental objects are elementary relations and a rule for reversibly recombining them.** A universe is an allowed history of such changes together with a law for weighting histories. There need be no metric, appointed sender, designated detector or preferred temporal end. The changes that require the same resources could identify neighbours. Recurrent groups could constitute matter and supply clocks. Alternatives that continue to make a difference to separate groups could define public information. Perhaps a common time direction would then be the direction in which evidence accumulates in these groups.

This proposal would explain part of the public character of a quantum measurement if it could produce multiple stable readings with the correct probabilities. Feedback on records could support action, and a body's continuing organization could help explain selfhood. It leaves open why one outcome occurs, why there is subjective experience and why any particular geometry should emerge.

**A way to defeat it.** Let the law choose where the bodies are. Search anywhere for three witnesses. If allowing this freedom still leaves reliable records rare, then self-assembly by itself fails as an explanation. If a correlated phase rescues the records, remove transfer of the founding signal, measure how often a fresh history actually starts and ask the same question going backwards.

[Note 29](29-loop-records.md) bounded agreement for independently distributed answers. [Note 43](43-shared-spin.md) allowed general quantum measurements in fixed disjoint regions of one ensemble. This study trades general quantum measurements for **classical physical reports whose locations, shapes and number can all vary with the state**. The distinction matters when the systems that could report have yet to form.

## 2. Let the world choose its witnesses · E2

An investigator asks about a specified fact $W$ at an ordinary observation time. Its value is one of $M$ labels, or absent. An object may decide what to report using its own material state. No addresses are reserved.

Call a set of coordinates a **witness** for a report if fixing those coordinates to their present states suffices to ensure that the report is issued, whatever the remaining coordinates do. Include the marks identifying the object, its local clock and anything needed to know which question it is answering. A report can be wrong. A witness certifies that the report exists. Truth will be tested separately. An adaptive search can use the entire state to locate these sets. A central controller that has to tell every object when or what to report would be a shared resource.

### A limit that does not count possible locations

First suppose the present elementary coordinates have a product distribution on a finite product space. They may have unequal biases. The past can be correlated arbitrarily with the present. For each label $j$ let $A_j$ mean that at least one object anywhere reports $j$. Write

$$
 p=\Pr(W\text{ present}),\qquad
 F=\sum_{j=1}^M\Pr(A_j,\ W\ne j).
$$

Thus $F$ counts **distinct false alternatives** in expectation, including when the event is absent. For an always present bit it is the probability of at least one false report. Let $\Gamma$ be $M$ times the smallest probability, over $j$, that $W=j$ and at least $k$ disjoint witnesses for reports of $j$ exist. Additional requirements on origin, retention or causality can only lower this score. For labels equally likely given presence, $\Gamma$ is $p$ times the worst conditional success rate.

The disjoint occurrence inequality of [Reimer](https://doi.org/10.1017/S0963548399004113) (U368) in its [multiple-event form](https://arxiv.org/abs/1508.05337) (U369) gives

$$
 \Pr(A_j\text{ witnessed on }k\text{ disjoint sets})\le\Pr(A_j)^k .
$$

It applies to arbitrary events, including a search for a pattern that requires both occupied and empty sites. Alternatively, the union of the first $k-1$ witnesses certifies their disjoint occurrence, so the two-event inequality suffices by induction. Since $\sum_j\Pr(A_j)\le p+F$, at least one term is at most $(p+F)/M$. Therefore

$$
 \boxed{\Gamma\le \min\{p,\ (p+F)^k/M^{k-1}\}.}
 \tag{1}
$$

For three reports of a fair bit with no false alternatives, at least one of the two values achieves at most **25%** joint success. For 90% success on both values, a wrong alternative must appear somewhere with probability at least $\sqrt[3]{3.6}-1$, about **53.26%**. Many spurious reports concentrated in a few states cannot meet that requirement. For a uniform eight-bit word with no false alternatives the corresponding ceiling is **one in 65,536**.

This is a limit on a whole population, stricter in its treatment of false claims than a test of the accuracy of a randomly selected speaker. It covers a closed permutation of initially uniform independent finite coordinates, including any fixed number of reversible updates. A chosen date of unusual agreement, an incomplete account of the search, or a stationary law correlated across the coordinates needs separate analysis. A large search volume alone does not enter (1). The result fixes which fact is in question. Picking a different event after seeing each match would require counting those alternatives too.

### What happens if the sites have correlations?

Separate two assumptions. Independence concerns probability. **Free recombination** means that any compatible partial assignments can occur together in an allowed complete state. For example a finite-temperature weight may heavily penalize some states yet still have full support. Suppose no two conflicting reports can coexist in any allowed state. This follows if every report about a single fact is always correct. Compare two snapshots $z,z'$ exhibiting $k$ disjoint witnesses of opposite answers in each respective snapshot.

Each of the first $k$ sets must intersect each of the other $k$ sets on a coordinate whose value **differs**. Otherwise both partial assignments could be completed together. The $k^2$ intersections are pairwise disjoint. Consequently

$$
 \boxed{d_{\rm H}(z,z')\ge k^2,}
 \tag{2}
$$

where $d_{\rm H}$ counts changed coordinates. This uses the consistency property of [Boolean certificates](https://arxiv.org/abs/1605.07084) (U370). The proof allows nonbinary coordinates and does not assume statistical independence.

**A perturbation test.** Sample one witness from each family independently and uniformly. If their values are compatible, realize both in one completion and audit a randomly chosen one of the two reports about the same question. At least one is wrong. Give full credit on incompatible attempts. With $d$ changed coordinates at most $d$ cross-pairs are incompatible. The error in this deliberately adversarial test is at least $(1-d/k^2)_+/2$, where the subscript means the positive part. This is a conditional prediction for accessible recombinations. It gives no lower bound on errors under an unspecified natural sampling law.

**A sharp example for (2).** Use a square of $k^2$ binary variables. A row of ones reports one. A column of zeros reports zero. They cannot coexist. When neither occurs use the top left bit to define the target, with no report. Complementing and transposing the square flips the target, so it is fair under uniform independent bits. The two constant squares attain (2). For $k=3$, among the 256 configurations of each answer, 169 issue at least one report and only one issues three. This illustrates why the upper limit (1) should not be read as a guaranteed performance. The square is an example of intersecting evidence, with no claim about physical dimension or historical origin.

## 3. A speed limit on replacing the shared answer · E2

Require that one elementary step can change at most $s$ coordinates. A change of all the physical state of a large object cannot be counted as a one-bit edit unless that object was taken as one primitive coordinate throughout. Define two sets of states $C_0,C_1$ in which at least $k$ disjoint witnesses give the respective answer. Under (2) their graph distance is at least $L=\lceil k^2/s\rceil$. More generally use any justified lower bound $L\ge2$ on the number of steps between the sets, even in a constrained system.

At stationarity let $\delta$ be the probability of being outside both sets. Count a switch on first reaching the other set after visiting either set, allowing arbitrary backtracking and returns. Write $J$ for the number of switches per step in both directions combined. Then

$$
 \begin{aligned}
 J &\le\min\{1/L,\ \delta/(L-1)\} &&\text{for stationary paths},\\
 J &\le\min\{1/L^2,\ \delta/(L-2+\sqrt2)^2\}
 &&\text{for ordinary detailed balance}.
 \end{aligned}
 \tag{3}
$$

The first line counts at least $L$ transitions and at least $L-1$ intermediate visits per switch. For the second assume a finite irreducible Markov chain with $\pi(z)P(z,z')=\pi(z')P(z',z)$ on the full states, including any controller. A hidden momentum reversed along with the history need not satisfy this condition.

**Proof.** Let $h$ be zero on $C_0$, one on $C_1$ and the probability of reaching $C_1$ first elsewhere. Its stationary Dirichlet energy is

$$
 \mathcal E(h)=\tfrac12\sum_{z,z'}\pi(z)P(z,z')[h(z')-h(z)]^2.
$$

Harmonicity off the sets and reversibility give $\mathcal E(h)=\sum_{z\in C_0}\pi(z)(Ph)(z)$. Each term counts a departure that reaches $C_1$ before returning to $C_0$. The two directions have equal rate. Hence $J=2\mathcal E(h)$. The cross term in the energy of $h+g$ vanishes if $g$ vanishes on both sets. This proves minimality among all functions with the same boundary values. See [Beltrán and Landim](https://arxiv.org/abs/0910.4088) (U371) for the capacity method.

Group states by graph distance from $C_0$, clipped at $L$. In one step the level changes by at most one. Let $q_i$ be the stationary probability of crossing from $i$ to $i+1$ in one step. The reverse flux equals it. For trial functions constant on each level the minimum energy is $(\sum_{i=0}^{L-1}1/q_i)^{-1}$ by choosing increments proportional to $1/q_i$. Also

$$
 2\sum_i q_i\le1,\qquad
 \sum_i w_i q_i\le\delta,\qquad
 w_0=w_{L-1}=1,\quad w_i=2\ \ (0<i<L-1).
$$

The second count includes only steps leaving intermediate levels. Cauchy–Schwarz gives $(\sum_i\sqrt{w_i})^2\le(\sum_i w_i q_i)(\sum_i1/q_i)$. Applying this and the same inequality with unit weights proves (3).

A path of $L$ edges with equal conductances and no holding achieves $1/L^2$. For the second term take $q_i$ proportional to $1/\sqrt{w_i}$, with $\sum w_i q_i=\delta$, no interior holds and the remaining stationary mass on holding at the endpoints when $\delta$ is small enough. A persistent traversal back and forth with direction reversed under time reversal attains $1/L$ instead. These examples test the distance bounds. The path measure need not be a product.

With one changed coordinate per step, universally consistent reports on freely recombinable states give a $k^{-4}$ ceiling on the switch rate under ordinary detailed balance. Even directed traversal is limited to $k^{-2}$. A repeated label can hide a new event. Equation (3) counts changes of answer. It does not count all events. We count actual beginnings separately below.

## 4. A repair that lets objects form and keep an older signal · E2

What if matter has a restricted set of compatible states? Permit two separately formed objects to keep the same mark, but forbid the coexistence of opposite marks. This deliberately removes free recombination and gives the proposal its best chance. We can now ask whether the objects were there when the mark first appeared, what happens after another signal arrives, and how much common history the arrangement can actually renew.

### A single reversible rule

Take an even number $N$ of interchangeable units. A material state is a partial matching. Each unit is free or paired with one other unit. A pair can dissolve. If the very same two units later join again, count a new object. No pair, source or observer is designated. The model supplies the possibility of pair bonds, the following internal states and contact between arbitrary units.

| State of a bond | Currently visible | Other local information |
|---|---|---|
| $U_i$ | An unmarked bond with an internal bit $i$ | No signal yet in this state |
| $A_x$ | A mark $x$ | The exposed signal |
| $B_{xy}$ | A new signal $y$ | A second bit $d=x\oplus y$ |

Here $i,x,y$ are binary. The index $x$ on $B$ is decoded from $y,d$ by addition modulo two. All marked bonds, of either kind $A$ or $B$, must have the same decoded $x$. There is no additional variable containing that value. When all marks disappear, either value may appear next. The constraint is as strong as testing every other marked bond for compatibility. It is nonlocal.

For each unordered pair of units and each bit $b$, propose the following involutions with the indicated rates. Inapplicable proposals act as the identity. Each line swaps the stated alternatives and leaves all other units alone.

| Proposal | Rate for each $b$ | Exchange |
|---|---:|---|
| Bind | $\epsilon/2$ | Two free units $\leftrightarrow U_b$ |
| Mark, when no other bond is marked | $1/2$ | $U_i\leftrightarrow A_i$ for both $i$, independent of $b$ |
| Mark, when another bond carries $x$ | $1/2$ | $U_b\leftrightarrow A_x$ |
| Cover | $1$ | $A_x\leftrightarrow B_{xb}$ |

The two marking cases use a single proposal. The test for another mark excludes the bond being changed, hence the reverse uses the same case. Every listed transformation preserves the allowed states and is its own inverse. A cover changes the surface to $b$ and the internal relation to $x\oplus b$ in a single step. Sometimes the new bit happens to equal the old one. Its distribution is independent of the old one.

For $\epsilon>0$ the continuous-time chain is irreducible. Uncover all covered bonds, remove the marks one by one and dissolve all pairs. The reverse paths build any allowed state. The uniform measure on the allowed labelled states is stationary by detailed balance. Relabelling all units preserves the law. Sampling unlabelled configurations with equal weight would give a different law. [Monomer–dimer counting](https://arxiv.org/abs/1612.09181) (U318) and [exclusion between unlike species](https://arxiv.org/abs/1701.09185) (U372) have established precedents. The change of display and the history test are additional ingredients here.

**What has been supplied?** Time is measured in units in which an existing bond receives one marking proposal on average. Equivalently, choose one proposal per step in proportion to its rate. The global rate is $\binom N2(3+\epsilon)$. Independent exponential waits give the continuous convention. A reversible description of the step law can include a two-sided list of proposals $a_j$. Apply the involution indexed by $a_0$ and shift the list left. The inverse shifts right and undoes the indicated move. Reversing the list by $a_j\mapsto a_{-1-j}$ conjugates the step to its inverse. The stationary product of the uniform material state and the independent proposal list is preserved.

This construction allocates an ordered supply of encounters and random choices. A random circular list gives the same finite-window statistics before reuse, with no guarantee about an unbounded past. The stochastic calculations use the unlimited list. There is no privileged low-entropy initial date. A restrictive space of allowed states, a schedule and a resource for fresh impacts remain. No speed of propagation or spatial dimension has been derived.

### The fact that the records concern

An episode begins with the transition from no marks to one mark and ends at the next return to no marks. Its founding fact is the bit $i$ on the first bond **immediately before** that first marking. The bond arises by the same binding rule as all the others. At a stationary beginning its bit is fair. Conditional on the unmarked matching and the identity of the first bond, the other internal bits are independent fair bits and give no information about it. This follows from uniform weight and the same rate of beginning on either $U_i$. The fact already exists in the complete input state. It is new to the other bonds.

Every marked bond in the episode decodes the founding bit. This follows by induction over the moves. Every $B$ has gone through an exposed state $A_x$ and then a later covering event. Reading the current surface alone gives probability $1/2$ of recovering $x$. Reading the two local bits gives certainty. The same conclusions hold for a sample selected by the uncoloured bond and stage history, since that history has the same law at either sign.

**Change only the founding bit.** Keep the matching, every other internal state and every subsequent proposal fixed. The first mark flips. Every subsequent successful transfer uses the changed sign with the same eligibility and bond identities. Removing a mark while another exists returns $U_b$ independently of $x$. Every covered surface $y$ stays fixed while its companion bit flips. At the final removal the last bond returns to $U_x$ with the changed bit. Thus the whole episode, including its length, can be compared under a controlled variation. This comparison changes a local input in a possible initial state of the episode. An inhabitant has not been shown capable of arranging the experiment.

The same present archives predict which bit the **last** bond will carry immediately after the episode ends. The first and last bonds need not coincide. In a reversed history the terminal bit becomes the input to the first marking. Both directions support the same counterfactual test. Nothing in the equilibrium selects a common past over this common future.

## 5. How often are the original bodies still there? · E2 and E4

### Counting what exists now

The number of ways to choose $\ell$ disjoint pairs and the total weight at a given matching are

$$
 w_\ell=\frac{N!}{(N-2\ell)!\,2^\ell\ell!},\qquad
 D_\ell=2\cdot5^\ell-2^\ell,\qquad Z=\sum_{\ell=0}^{N/2}w_\ell D_\ell.
 \tag{4}
$$

For one possible common sign there are two unmarked, one exposed and two covered states per bond. Sum over signs and subtract the double count of the entirely unmarked matching. Write $B$ for the number of covered bonds in probability expressions. For $r\ge1$,

$$
 \Pr(B\ge r)=\frac{2}{Z}\sum_\ell w_\ell
 \sum_{b=r}^{\ell}\binom{\ell}{b}2^b3^{\ell-b},\qquad
 R=\frac{1}{Z}\sum_\ell w_\ell\,2^\ell\ell .
 \tag{5}
$$

$R$ counts **every** episode beginning per unit time, even a repeated sign or an episode that immediately ends. From an unmarked matching each existing bond can start an episode at rate one. Its reciprocal is the long-run mean interval between beginnings. A random observation time overrepresents long episodes. These are distinct sampling procedures.

| Units | At least three covered bonds | Mean interval between beginnings |
|---:|---:|---:|
| 12 | 36.38% | 44.19 |
| 24 | 87.61% | 3,453.62 |
| 36 | 98.54% | 409,366.70 |
| 48 | 99.86% | 57,907,833.95 |
| 56 | 99.97% | 1,665,610,437.56 |

At 48 units the completely unmarked states occupy roughly **one part in 1.25 billion** of the equilibrium time. A model with no chosen initial date can still depend on very rare configurations. These states supply the opportunity to establish a new common value. The frequency of that opportunity and all the probabilities in (5) are independent of $\epsilon$.

### A generous upper bound for continuous existence

Count a bond as surviving if it was already assembled at the start of the current episode and has remained bound ever since. Give credit even when it has lost the mark and received it again or carries no mark now. A bound on the probability of at least three such survivors is

$$
 \boxed{\Pr(\text{at least three survivors})\le
 \min\left\{1,\ \frac{R\lfloor N/2\rfloor}{3}
                  \left(\frac{8}{\epsilon}+4\right)\right\}.}
 \tag{6}
$$

To verify the lifetime estimate, give a selected bond values $8/\epsilon$ in $U$, $8/\epsilon+3$ in $A$, $8/\epsilon+4$ in $B$ and zero on dissolution. In $U$ it dissolves at rate $\epsilon/2$ and becomes exposed at rate at most one. The drift of the assigned value is at most $-4+3=-1$. In $A$ removal has rate one and covering rate two, giving drift $-3+2=-1$. In $B$ uncovering has rate one. Other bonds do not change the value. Integrate until dissolution or a finite cutoff, then take the limit. This bounds the expected remaining lifetime from any configuration.

At each beginning there are at most $\lfloor N/2\rfloor$ candidates. Charge their total remaining lifetimes to that beginning, even beyond the end of the episode. Multiplying the mean charge per beginning by the stationary rate bounds the mean number of surviving candidates at a random time. Equivalently integrate, over all past ages, the arrival intensity times the expected number still alive at that age. Three are required, giving (6).

At $\epsilon=1$ and $N=48$ the bound is **0.000001658** rounded up. Very frequent agreement coexists with an almost complete absence of original witnesses. The generous survival test is distinct from the following more demanding sufficient test.

### A stringent lower bound that works in both directions

Demand at least **five** covered bonds now. Require that the whole matching has stayed unchanged since the first mark and will stay unchanged until the last removal. This allows three covered bonds to be chosen even after excluding the first and last bonds. They assembled in separate binding reactions before the episode. Each subsequently received the founding bit, underwent a later covering impact, and remains physically distinct from the others. They can be read without consulting another bond. There may be intervening removals and reacquisitions. We test continuity of the bodies and the final delayed record, with no claim of uninterrupted storage from the first instant.

Separate reactions give disjoint material supports. The common constraint correlates the histories of the bonds, so their assembly and subsequent readings cannot be treated as statistically independent. A current $B$ state certifies a local record. It does **not** certify the bond's age. Excluding the endpoint bonds and checking continuity are retrospective audits. We count their failures in the full population.

For fixed $\ell$ let $a$ be the exposed count, $b$ the covered count and $u=\ell-a-b$ the unmarked count. Write $h_\ell(a,b)$ for the probability of reaching no marks before any change of matching. At $(0,0)$ it is one. Elsewhere the following rates apply until stopping.

| Change in $(a,b)$ | Rate |
|---|---:|
| $(+1,0)$ | $u/2$ |
| $(-1,0)$ | $a$ |
| $(-1,+1)$ | $2a$ |
| $(+1,-1)$ | $b$ |
| Stop on changed matching, with value zero | $\epsilon[\binom{N-2\ell}{2}+u/2]$ |

The value at each point is the rate-weighted average of its neighbours and the stopping values. By time reversal the same solution tests the past. Past and future are independent conditional on the complete present state, and the hitting probabilities depend only on these counts. Thus for $j=1$ (past only) and $j=2$ (past and future together), the exact fractions are

$$
 S_j=\frac{1}{Z}\sum_\ell w_\ell
 \sum_{\substack{a+b\le\ell\\ b\ge5}}
 \frac{\ell!}{a!\,b!\,u!}\,2^{u+b+1}\,h_\ell(a,b)^j .
 \tag{7}
$$

| Relative rate of forming and dissolving bonds | Past test $S_1$ | Both directions $S_2$ |
|---:|---:|---:|
| 1 | $4.0342\times10^{-13}$ | $4.5216\times10^{-23}$ |
| $10^{-6}$ | 0.00147012 | 0.000002406 |
| $10^{-9}$ | 0.57478902 | 0.34394497 |
| $10^{-12}$ | 0.97585175 | 0.97513553 |

The entries are probabilities at $N=48$. We chose this size after examining the coverage counts across 12–56 units. The rates illustrate the transition and are not fits to data. In all four rows $\Pr(B\ge5)=0.97656858$ to eight decimals. A snapshot of the entire material state cannot distinguish the rows. A measurement of bond turnover relative to covering events can.

## 6. The attempt to rescue continuous memory fails · E2

A durable bond could have forgotten its first signal and learned the same value again. Ask for three bonds that were already present at the beginning, are now covered, and have each remained marked **without interruption from their own first receipt** in this episode. All three must still be the same physical bonds. Call this event $H$. This condition concerns separate storage. The population as a whole retains its sign throughout the episode by construction.

**Slowing the material does not solve this problem.** Beginning in $A$, an uninterrupted marked spell has expected total time one in $A$ before unmarking. Removal has hazard one there. Excursions to $B$ occur at rate two in $A$ and have mean duration one. The expected covered time in the spell is therefore two. There are at most $m=N/2$ first receipts by pre-existing bonds per episode. At the first receipt of each, the future obeys the stated rates. Summing these occupation times over beginnings and dividing by the three required gives

$$
 \boxed{\Pr(H)\le \frac{2mR}{3}.}
 \tag{8}
$$

This gives **less than 0.277 per million** at 48 units for every $\epsilon>0$, even when the probability in (7) is over 97%. A lost mark on a nonfinal removal leaves $U_b$, whose bit is chosen independently of the old sign. The test discounts any subsequent recovery from the rest of the population.

**A deduction about forgetting.** At the slowest rate in (7), the simultaneous event counted in $S_2$ requires five covered bonds, all of them present at the beginning. Outside $H$ at most two can have remained marked from first receipt. Thus at least three went through an intervening unmarked state and acquired the value again. The unconditional probability of this history is at least

$$
 S_2-2mR/3>0.97513525.
$$

Even a physical intervention on the founding input flips the re-acquired records correctly. Sensitivity to the original cause can survive a gap in the memory of every one of these three bodies.

### Try protecting the mark as well

Allow positive multipliers $\alpha$ on the first-mark and last-removal rule, $\beta$ on marking and unmarking in the presence of another mark, and $\gamma$ on both directions of covering. These preserve the same equilibrium. A small $\beta$ could keep a record alive for a long time while a large $\alpha$ supplies very many beginnings.

Count only episodes that ever reach **two** marks. Their arrival rate is no greater than the total stationary crossing rate from one to two marks,

$$
 R_2=\frac{\beta}{Z}\sum_\ell w_\ell\,3\cdot2^\ell\binom{\ell}{2}.
$$

There are $3\ell\,2^\ell$ states with one mark per matching. Each of the remaining $\ell-1$ bonds can mark at rate $\beta/2$. Repeated crossings in the same episode increase this allowance.

For each pre-existing bond other than the founder, start counting at its first receipt. Count only until it loses its mark **or all earlier first recipients from the original cohort have lost theirs at least once**. A candidate with no earlier survivor gets zero. Every counted interval therefore has at least two marks. At any time satisfying $H$, at least two of the three qualifying bonds are in such counted intervals. Order the three by first receipt and use the earliest as the surviving predecessor for the other two.

Each counted interval starts exposed. Its expected covered time is at most $2/\beta$. Indeed while another mark remains, the removal hazard in $A$ is $\beta$, the entry hazard to $B$ is $2\gamma$ and the return hazard is $\gamma$. Stopping sooner can only reduce covered time. The first receipt is a stopping time and the condition on earlier survivors uses only information up to that receipt. An episode reaching two marks supplies at most $m-1$ counted intervals. Using the first crossing to two marks to count such episodes gives

$$
 \boxed{\Pr(H)\le (m-1)R_2/\beta.}
 \tag{9}
$$

The right side is independent of **all four** positive rate parameters. At 48 units it is below **12.34 per million**. This weaker ceiling covers a much wider range of proposed repairs. The argument deliberately stops when no predecessor remains. A long wait as the sole marked bond can be made arbitrarily cheap by changing $\alpha$ and cannot support the simultaneous claim.

Changing the relative cost of writing and erasing, allowing a new kind of repair, or adding a separate archive would change the assumptions. This is a failure of an entire class of rate adjustments at fixed equilibrium and fixed allowed changes.

## 7. What happens in a large universe? · E2

We can compute the scale at which long-lived matter rescues the continuity test (7). The stronger memory test (8) still fails. Use natural logarithms. Write $Z_c=\sum_\ell w_\ell c^\ell$, $t_c=\sqrt{N/c}$ and $m=N/2$. Then $Z=2Z_5-Z_2$ and

$$
 Z_c\sim w_m c^m\,\frac{\exp(t_c-1/(4c))}{2},
 \qquad
 R\sim\frac{N}{4}\left(\frac25\right)^{N/2}
       \exp\left(\sqrt{N/2}-\sqrt{N/5}-\frac{3}{40}\right).
 \tag{10}
$$

In particular the time between beginnings grows exponentially with $N$ while the probability of at least five covered bonds tends to one. Both (8) and (9) vanish exponentially, since $R_2/\beta\le 3(m-1)R/2$.

**Counting proof.** For even $v=N-2\ell$ free units, the ratio of $w_\ell c^\ell$ to $w_m c^m$ is exactly

$$
 \frac{t_c^v}{v!}\prod_{i=0,2,\ldots,v-2}(1-i/N).
$$

Take the product as zero for even $v>N$. The weights without the product are proportional to a Poisson variable of mean $t_c$ conditioned to be even. This variable divided by $t_c$ tends to one in probability. Centering by $t_c$ and dividing by $\sqrt{t_c}$ gives a standard normal limit. For example in the characteristic function the parity correction comes from $\mathbb E[(-1)^v e^{izv/\sqrt{t_c}}]$ under the ordinary Poisson law, with magnitude $\exp[-t_c(1+\cos(z/\sqrt{t_c}))]$, which vanishes at fixed $z$.

On this scale the logarithm of the product is $-v(v-2)/(4N)+O(v^3/N^2)$ and tends to $-1/(4c)$. The product is bounded by one. Its mean has the corresponding limit and normalizing the reweighted law changes the even Poisson law by vanishing total variation. Multiplying by $\cosh t_c$ gives (10) for $Z_c$. This is a weighted version of the classical count of singletons in involutions [discussed by Flajolet and Sedgewick](https://algo.inria.fr/flajolet/Publications/book.pdf#page=708) (U373).

The mean $\ell$ under weight $w_\ell 2^\ell$ is asymptotic to $m$ since $\ell/m$ is bounded and tends to one. Substitution into (5) gives the second formula in (10). Under the actual matching law the subtracted $Z_2$ term is negligible. Set $t=t_5$. The variable $(\ell-(N-t)/2)/(\sqrt t/2)$ thus converges to a standard normal. At fixed large $\ell$ the covered count approaches a binomial law with parameters $\ell,2/5$ in total variation, by the same subtraction in (4).

### A threshold for keeping the entire matching

Suppose $0<\epsilon_N\le1$. Let $\Phi$ be the standard normal distribution function. For fixed $z$, set

$$
 \frac{\log(1/\epsilon_N)}{\log(5/2)}
 =\frac{N-t}{2}+z\frac{\sqrt t}{2}.
$$

Then the two stringent tests have the same limiting probability,

$$
 \boxed{S_1\longrightarrow\Phi(z),\qquad S_2\longrightarrow\Phi(z).}
 \tag{11}
$$

This window has width of order $N^{1/4}$ in the logarithm of the lifetime scale. It describes a **fixed matching through the episode**, a much stronger demand on matter than survival of three selected bonds. Equation (6) separately excludes even the latter at any fixed $\epsilon$ in the large-system limit.

**Proof.** At fixed positive $\ell$ ignore changes of matching and stop on first reaching all unmarked bonds. Until then the stage counts evolve as if each bond independently followed the three-state generator, in order $U,A,B$,

$$
 Q=\begin{pmatrix}
 -1/2&1/2&0\\
 1&-3&2\\
 0&1&-1
 \end{pmatrix}.
$$

Continue this auxiliary law through the empty state only for analysis. The one-bond stationary weights are $(2,1,2)/5$. Under their product $\mu$, the all-unmarked set has probability $p_0=(2/5)^\ell$. Away from that set the actual conditional stage law given $\ell$ is $\mu$ multiplied by $2/(2-p_0)\le2$.

The product chain has spectral gap $g=(9-\sqrt{41})/4>1/2$. Diagonalize $-Q$ and add independent eigenvalues. A function $f$ vanishing on the all-unmarked set satisfies $\operatorname{Var}_\mu f\ge p_0\|f\|_2^2$ by Cauchy–Schwarz. The generator stopped there consequently has decay rate at least $gp_0$ by the variational characterization. Applying its semigroup to the indicator of nonempty states and integrating bounds the mean hitting time from $\mu$ by $1/(gp_0)$.

The total hazard of any matching change is at most $\epsilon_N\binom N2$. Thus the chance of spoiling either side of the test, together with a qualifying present state, is at most $4\epsilon_N\binom N2/(gp_0)$ in the conditional population given $\ell$. This uses the two directions and the density ratio. Below the threshold in (11) by at least $4\log_{5/2}N$ bonds this loss tends uniformly to zero. The chance of having fewer than five covered bonds also vanishes for typical $\ell$.

In the opposite direction allow time $T=N/\epsilon_N$. Under $\mu$, the probability of touching the all-unmarked set by $T$ is at most $p_0(1+\ell T/2)$ by its initial mass and stationary entry flux. Multiply by two for our initial population. Surviving without a matching change for longer than $T$ has probability at most $12/N$ by the lifetime estimate for any one existing bond and Markov's inequality. Above the threshold by $4\log_{5/2}N$ bonds these bounds vanish. The middle band has vanishing mass by the normal limit since $\log N=o(N^{1/4})$. This proves (11).

## 8. Removing the proposed cause · E2 and E5

Three changes distinguish the transfer of a particular physical input from the appearance of a consistent archive. Each comparison specifies which observations are kept.

**Remove transfer between bonds.** Keep the same state labels, but allow different bonds to have different $x$. When another mark exists, send $U_i$ to either $A_x$ at rate $1/4$ each, independently of the other signs. Return from $A_x$ to either $U_i$ at rate $1/2$ each. Keep the first and last rule and all other transitions. This rival obeys detailed balance if each labelled state with $k>0$ marks has weight $2^{1-k}$ and an unmarked state has weight one. The weights give the required ratio of forward and backward rates.

Summing over signs gives exactly the original weight and path law for the matching and the stages $U,A,B$. Keep the later cover bits in this comparison too. Sampling three covered nonfounders by this history, their current decoded signs are independent fair draws given the founding bit. Their chance of all reproducing it is **one eighth**. Under the original rule it is one. Choosing the three after checking their signs would change the test. This control is a reversible stochastic rival with a different microscopic measure.

**Keep agreement and disconnect the founding input.** Give each possible bond an extra hidden fair bit. The original rule can leave it idle. In the rival replace only the marking rule when no other mark exists by

$$
 (U_i,H_j)\longleftrightarrow(A_j,H_i).
$$

This is still an involution on the enlarged space. All allowed material snapshots, even with marks read, have exactly the original probabilities. The common visible sign is now independent of the first bond's earlier $i$. Changing only $i$ with the hidden input and the subsequent proposals fixed leaves every visible mark unchanged throughout the episode. It would have flipped every decoded mark under the original rule. The rival still stores a common fact, but its physical origin has changed. Testing the input before the founding reaction or controlling it distinguishes these laws. The stationary archives alone cannot do so.

**Remove local storage after the last cover.** For a designated three-bond test, first isolate the three covered objects so the compatibility constraint cannot refresh them. Exchange each internal bit $d$ with an inaccessible independent fair bit, a reversible operation on a larger space. The joint law of the three surfaces stays unchanged. Even reading the three objects together now leaves the probability of the earlier fair sign at one half. This test changes the allowed space at isolation. It is a proposed comparison with a supplied intervention. Enforcing the original sign constraint even on the auxiliary systems would invalidate the test.

These controls distinguish an old bit held in a body, a newly received copy and a shared origin that an investigator may have misidentified. [Mlodinow and Brun](https://arxiv.org/abs/1310.1095) (T21) motivate testing physical memory under variations of its input. No experiment on actual matter was performed here.

## 9. What survives across the eight directions?

| Direction | What the test establishes | What remains open |
|---|---|---|
| 1. Underlying structure and dimensions | The intersections of evidence sets impose a distance in configuration space. A restriction on which states coexist changes that distance. | Derive physical neighbours, a signal cone and dimension. Checking compatibility across an entire gas is a severe spatial assumption. |
| 2. Time | A rate of fresh beginnings, a material lifetime and the duration of a local record obey different bounds. Both endpoint histories can pass simultaneously. | Explain internal time standards and a common orientation after all clocks and sources are included. |
| 3. Measurement and definiteness | Independent access, transfer from a specified input and uninterrupted storage require different tests. | Extend the varying-support argument to compatible quantum instruments. The classical proof cannot assume simultaneous values of noncommuting observables. |
| 4. Conscious experience | All the reported effects occur in a model with no variable for experience. | Establish a prediction distinguishing a theory of experience from alternatives with the same physical reports. |
| 5. Self and memory | The same physical constituents can persist while the record is lost and acquired afresh. | Characterize repair and identity through partial damage and turnover without silently counting a new observation as memory. |
| 6. Local access | Under a product law the search can range over the entire system. In the correlated gas a pair can decode a sign but cannot certify its own age. | Derive the reader, recognition rule and the resources for checking provenance. |
| 7. Causation and choice | Two laws agreeing on every instantaneous material statistic respond differently to an isolated change of the first input. | Make that intervention available to an internal agent with a traceable control history. |
| 8. Ontology | A time-symmetric history permits accurate reports and symmetric predictions. Common evidence leaves several microscopic explanations viable. | Explain the allowed states, the history measure and why one history is experienced. |

**Verdict.** The attempt to derive a shared past by simply letting a very large uncorrelated world find its own observers fails under (1). A restricted equilibrium can support paired matter and many genuine delayed copies. The price includes a global exclusion, rare opportunities to start afresh and, for long material continuity, a large separation of rates. Even that separation fails to deliver common uninterrupted memory in the specified class. The same mathematics connects visibility, turnover and renewal. A common physical principle producing space, the arrow of time, quantum outcomes and experience remains unestablished.

**Next decisive test.** Replace the global check by a finite sequence of encounters. Can a stable structure repair partial loss from its own remaining evidence, with the rest of the population cut off? Require three independently assembled structures to retain the first of two separately variable common events after the second event has changed the surroundings. Count the rate of such events and the survival of the **same** records, allow internal error correction, block reacquisition from outside and run the reflected test. A mechanism that just keeps restoring the current population value should fail when the second value differs.

## 10. Independent calculation paths and evidence limits

The [main calculation](../experiments/shared_renewal.py) uses exact integer counts, rational linear systems and the specified involutions. It enumerates all 512 binary squares of side three and all **523,890** proposal applications on the **5,821** legal six-unit states. It checks inversion, allowed signs and every aggregated change rate. It also changes the founding input in a construction with four pairs, removes the founder's mark and tests all 128 choices of initial and covering bits in both temporal directions. It checks the balance weights of the transfer control and enumerates the signs, surfaces and inaccessible replacements in the three-bond comparisons. The larger-system probabilities use (4)–(7) without sampling error. [Saved results](../experiments/shared_renewal.json) include all the sizes and the four rate choices.

The [separate verifier](../tools/verify.py) counts matchings recursively by leaving one atom free or choosing its partner. It counts flux to a second mark by the reverse move. To check (7) it avoids the triangular systems entirely. Treat a change of matching as killing the process. Given $\ell$, set

$$
 H=-Q+\operatorname{diag}(\epsilon/2,0,0),\quad
 g_i(t)=[e^{-tH}]_{iU},\quad f=\binom{N-2\ell}{2}.
$$

The auxiliary independent chain has an additional hazard $\epsilon/2$ on each unmarked bond and a common hazard $\epsilon f$ from free units. Its expected occupation time of the completely unmarked state before killing is

$$
 G(u,a,b)=\int_0^\infty e^{-\epsilon f t}g_U(t)^u g_A(t)^a g_B(t)^b\,dt .
$$

There is no occupation before first arrival. Restarting there gives $h_\ell(a,b)=G(u,a,b)/G(\ell,0,0)$. The auxiliary dynamics after arrival may differ from the real law because they cancel in this ratio. The verifier expands the three eigenmodes and integrates each exponential. It uses 86-digit decimal arithmetic and checks the four pairs of results to within $5.01\times10^{-33}$, allowing rounding to 32 decimal places. The primary rational calculation supplies the exact values. Agreement in the numerical check is not an interval proof.

The mathematical results are conditional (E2), the finite evaluations are reproducible calculations (E4), and the interventions distinguish specific candidates (E5). The proposed foundation remains conjectural (E6) and questions of subjectivity and ontology remain philosophical here (E7). The named prior results are inputs to the argument, with no claim to priority for the inequalities, combinatorics or kinetic models on which it builds. These checks are internal. There are no new observational data, experimental confirmations or external peer reviews in this study.
