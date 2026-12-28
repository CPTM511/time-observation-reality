# Can two bodies remember the order in which they formed?

**Research note 32 · 28 December 2026 · v0.2.0-alpha.32**

[Figure](../figures/assembly-order.svg) · [Calculation](../experiments/assembly_order.py) · [Results](../experiments/assembly_order.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

Two objects come apart. Each carries a sequence of 32 pairs of bonds. Compare them and the two sequences agree at every position. How much confidence should we have that either one tells us the order of the events that first built them?

In one reversible model, even if we know they grew together from the first bond, the probability that **the entire first sequence is correct is only 0.00117%**. In a second model, with the same equilibrium distribution of visible configurations and the same total release rate, that probability reaches **100%**. In both cases a record of all 32 events from a common beginning is extremely rare. Without knowing the origin of the objects, there is a further difficulty. A match can greatly raise the probability of a shared origin and still leave that probability very small.

![First order and final order, with three reversible ways of assembling a pair and the chance of shared origin among many possible partners](../figures/assembly-order.svg)

## 1. A proposed foundation · E6

**The universe could be an assembly of changing relations. One reversible rule for making and breaking bonds could create separate material objects and write the order of their encounters into both.** If the survival of those relations privileges one side of an internal clock, the same process might explain why many observers remember one past.

The primitives of this proposal are local incidences, distinguishable ways of joining them, and adjacency between configurations. Histories admit reversal. No metric, unit of elapsed time or privileged initial slice is specified at this level. Distance might be inferred from the cost of transmitting a change through encounters. Stable connected arrangements might serve as bodies, recurrent rearrangements as clocks, and distinguishable paths within a body as information. Feedback on retained relations could support action and continuity through replacement. A quantum version would have to explain interference, probabilities and definite reports. Even a working mechanism for agreement would leave open why a report is accompanied by experience.

**A test that could defeat the proposal.** Two agreeing objects could both have forgotten the event, have assembled separately, or be just as informative about what they will do next. Demand a fact defined before the outcome is known. Change that fact while holding the material inventory fixed. Count successes per unit of evolution, including failed assemblies. Remove the common interaction, allow any partner, replace the material and compare a complete time reversal.

[Note 29](29-loop-records.md) gave two bodies one common bit under a constraint. [Note 31](31-internal-clocks.md) gave interchangeable parts a persistent direction while almost no additional common information was available at a cut. Here the bonds store a growing number of facts. The central distinction is between **the first order experienced during construction, the order that survives, and evidence of a shared origin**.

## 2. A law that makes two separate objects

### Visible configurations and events

Start with the smallest case of two interchangeable ends. Section 7 allows every end to choose a new partner. A component can consist of a pair of growing arms joined at their active tips. When the available stock is fully incorporated, the common contact opens and leaves two disconnected directed paths. Both can later join other partners. Each path has a distinguishable base and tip, so its internal order can be read without dates. We use left and right names only to count states. Interchanging the two arms preserves the law.

A module consists of one bond of type A and one of type B in the order AB or BA, denoted by 0 or 1. The distinction can be local to the two bond shapes. A completed module uses the same quantities of both types in either order. The capacity $n\ge2$ is fixed. One can count uninstalled parts as stock returned by peeling. A common contact makes the first bond on both tips in one encounter. A second encounter completes both modules with the other type. The first can be undone before completion.

A completed level $C(x,y)$ has two binary strings of length $k$, with $0\le k\le n$. The empty pair is $C_0$. For $k<n$ there are two partially built states $H(x,y,b)$ with first bond $b$ on each tip. At $k=n$ the two paths are separate. A mismatch deeper in two paths does not prevent contact at their ends. Reuniting requires only a test of the terminal modules.

**Ordinary reversal.** Choose one rate unit $\omega$ and report times in $1/\omega$, rates in $\omega$. For each $b=0,1$ the following are all the growth and peeling edges, with numbers in the order forward, backward,

$$
 C(x,y)\ \underset{1}{\overset{1}{\rightleftarrows}}\
 H(x,y,b)\ \underset{2}{\overset{1}{\rightleftarrows}}\
 C(xb,yb).
\tag{1}
$$

Here $xb$ appends a bit. The arrow back from a complete pair exists when the two tips agree. A mismatch below them becomes relevant only if exposed. All configurations including mismatches are allowed. While separate, each path can exchange constituents independently by the symmetric rule in Section 6. Without such exchanges the dynamics can have invariant subsets. Stationary weights alone never imply mixing.

Each listed $C(x,y)$ or $H(x,y,b)$ with prefix length $k$ has weight $2^{-k}$. The incoming and outgoing fluxes of every edge in (1) agree. The normalization for the two ends is

$$
 Z=\sum_{k=0}^n 2^k+2\sum_{k=0}^{n-1}2^k=2^{n+2}-3.
\tag{2}
$$

In particular, conditional on being separate at an ordinary stationary time, the two full words are **independent and uniform**. Their chance of equality is $2^{-n}$. Conditional on a successful construction from zero, their equality at release is certain. The sampling distinction will account for a large part of the cost.

**What is supplied?** This is a classical continuous-time Markov law on graphs of restricted shape. It assumes ends, valence, stock, distinguishable bond types, a common action at a contact, a bath for exchanges, and a measure over histories. At zero there are ends and a contact, with no populated record paths. The construction does not start the population at zero. It charges every visit there. There is no prewritten source word, sequence of commanded operations, or observer in the transition rates. A two-arm contact and a preferred direction along a path are substantial structural assumptions. The law has no physical derivation of this alphabet or of the common action. Disconnection means no bond between the paths, with no claim about metric separation.

### What counts as an event?

Observe successive changes of **completed** levels, omitting visits to $H$ and returns to the same completed level. A release is a transition from completed level $n-1$ to $n$ on this trace. An unsuccessful partial peel and reclosure of the same last module is excluded. A **full passage** starts by leaving zero for level one and reaches $n$ before returning to zero. A release from a surviving prefix that never reached zero is counted in the total releases but excluded from full passages.

For each level $i=1,\ldots,n$, define $W_i$ as the order of the two constituent encounters on the **first completed** increase from $i-1$ to $i$ during a full passage. This criterion is fixed before the passage. The two objects record $V_i$, the order of the last such increase. A path can repeatedly reach and lose the same level. We charge for those lost entries. Unfinished first bonds have no score. Remembering those as well would be a stronger requirement.

Define $F=\Pr(V=W\mid\text{full passage})$. Both words at release are $V$. For an intervention, exchange the order of the two bonds on one first completed increase, preserving the number of each type, the depth path, and subsequent choices. This changes both final readings at that position exactly when the new pair never gets peeled. The difference between being right by accident and retaining a causal response is measurable.

### The physical rate of complete histories

In (1) an attempted addition at rate one for each type succeeds with probability $1/2$. The successful rise rate in time spent at a complete state is one. A permitted peel has rate two followed by probability $1/2$, giving one as well. Tracing out partial states changes holding times. We keep their stationary weight in (2) to count transitions in **physical model time**. The stationary intensity of launches from zero is $1/Z$. The total release intensity is $2^{n-1}/Z$, since all $4^{n-1}$ prefixes can grow.

When a path comes from zero its two prefixes agree throughout. Its depth on the completed trace follows a fair walk. Starting at one the chance to reach $n$ before zero is $1/n$, by solving the linear hitting equation with boundary values zero and one. Thus

$$
 \Phi_{\rm full}=\frac{1}{nZ},\qquad
 \frac{\Phi_{\rm full}}{\Phi_{\rm releases}}=\frac{1}{n2^{n-1}} .
\tag{3}
$$

At a random release the tips agree by construction, with independent uniform earlier prefixes. A fully matching pair occurs on $2^{1-n}$ of releases. Even knowing that the two words match and that a release just happened gives only $1/n$ probability of a full passage in this law. The next calculation grants that full passage for free.

## 3. How many first events survive? · E2

Call edge $i$ of the depth walk a cut if crossed exactly once before the passage ends. Let $K$ be the set of cuts. Edges one and $n$ always belong to $K$. For a fixed successful depth path the first labels are fair and independent. On a recrossed edge the last label is a fresh independent draw. The depth law depends only on whether the two growing tips match, which is automatic throughout this passage. Hence

$$
 F=\mathbb E[2^{-|K^c|}\mid\text{full passage}],\qquad
 \Pr(\text{a uniform intervention changes both records})=
 \frac{\mathbb E[|K|\mid\text{full passage}]}{n}.
\tag{4}
$$

Reading $V$ is optimal even if a decoder is told the full depth path. No information about the lost first draws remains in the two visible strings. Given the first words alone, the errors on the two sides are shared. Disjoint supports and independent evidence are different properties.

**Exact sum over all possible backtracking.** Let $h(i,j)$ be the probability, just after crossing up to $i$, of reaching $j$ before $i-1$. Put $h(i,i)=1$. The completed trace can include a direction variable so long as an upcrossing restores the same entrance law. For the fair walk $h(i,j)=1/(j-i+1)$.

For prescribed cuts $1=i_0<i_1<\cdots<i_m=n$, the unconditional probability from the first upcrossing of reaching $n$ and retaining those cuts is $\prod_{\ell=1}^m h(i_{\ell-1},i_\ell)$. At first arrival at each required edge start a new interval. Its lower failure boundary is one below the arrival. The strong Markov property gives the product. Expanding $2^{|K|-2}$ as the number of subsets of retained interior cuts therefore gives

$$
 B_1=1,\qquad B_j=\sum_{i=1}^{j-1}B_i h(i,j),\qquad
 F=\frac{B_n}{2^{n-2}h(1,n)},\qquad
 \Pr(i\in K\mid\text{full passage})=\frac{h(1,i)h(i,n)}{h(1,n)}.
\tag{5}
$$

In the fair model the intervention probability in (4) is $2H_n/(n+1)$, where $H_n=\sum_{i=1}^n 1/i$. Sum $n/[i(n-i+1)]$ over $i$ and divide by $n$. At 32 levels about **24.60%** of single changes survive, with **11.76%** at position 16. The probability of no overwriting at all is $n/2^{n-1}\simeq1.49\times10^{-8}$. The probability of an entirely correct answer including lucky redraws is $1.16575\times10^{-5}$.

## 4. Can different binding rates solve the problem? · E2

**Claim.** In an ordinary reversible assembly with no memory of the arrival direction, keeping the first sequence reliable can cost much more than the rarity of matching words. This statement allows arbitrary changes of rates with depth. Its hypotheses concern the **completed depth trace**, and they are essential.

Assume an autonomous nearest-neighbour reversible trace on a successful route's matched configurations, with a depth-only transition law, independent fair choices on every rise and complete erasure on a fall. Before conditioning on success, let $c_i>0$ be the stationary flux in one direction between matched depths $i-1$ and $i$, summed over matched words. The outgoing up and down probabilities at interior $i$ are proportional to $c_{i+1}$ and $c_i$. Use a fixed rate scale. In (1) each $c_i=1/Z$. For an arbitrary equilibrium realization this description requires the projected rates and fluxes to have these properties. A hidden controller can invalidate it.

Set $R_i=1/c_i$, $A_i=\sum_{j=1}^i R_j$, $A_0=0$. Solving the harmonic equation for reaching $n$ before zero gives $u_i=A_i/A_n$. Indeed the flux $c_i(u_i-u_{i-1})$ is constant. Consequently $h(i,j)=R_i/(A_j-A_{i-1})$ and the rate of full passages is $\Phi=c_1u_1=1/A_n$.

For $n>2$ and any fixed $1/2<f<1$ we obtain

$$
 \boxed{\quad F\ge f\ \Longrightarrow\
 \Phi\le\sqrt{c_1c_n}
 \left[\frac{2\ln(1/f)}{(n-2)(2f-1)}\right]^{(n-2)/2}.\quad}
\tag{6}
$$

**Proof.** Condition the depth walk on reaching $n$ first. Transition probabilities acquire a factor $u_{\rm new}/u_{\rm old}$ by conditioning on that next state. For $2\le i<n$ the first departure from $i$ goes down with probability

$$
 q_i=\frac{c_i}{c_i+c_{i+1}}\frac{u_{i-1}}{u_i}.
$$

These first departures are independent under the conditioned law. At each first hit the state is fixed and every lower first departure has already occurred. Every immediate retreat loses a distinct first label. Equation (4) gives $F\le\prod_{i=2}^{n-1}(1-q_i/2)$. Hence $\sum q_i\le2\ln(1/f)$ and every $1-q_i\ge2f-1$.

Define $\widetilde c_i=c_i u_{i-1}u_i$ for $2\le i\le n$. The conditioned odds satisfy $q_i/(1-q_i)=\widetilde c_i/\widetilde c_{i+1}$. Now $\widetilde c_n\le c_n$ and $\widetilde c_2\ge\Phi^2/c_1$ since $u_1=\Phi/c_1$, $u_2\ge\Phi/c_2$. Multiply the odds, bound the product of the $q_i$ by their arithmetic mean to the power $n-2$, and take a square root. This proves (6).

**A near-optimal rescue with a barrier.** Scale all four rates on every two-step connection spanning depth edge $i$ by $s^{\min(i-1,n-i)}$, where $s=(1-f)/(n-2)$. This preserves (2), both endpoint fluxes and the total release rate. The extra assumption is highly depth-dependent kinetics. On the descending side of the conductance profile $A_{i-1}/A_i\le s$ by a geometric sum, including a possible tie at the centre before the next edge. On the ascending side $c_i/(c_i+c_{i+1})\le s$. Thus $q_i\le s$ throughout. With probability at least $1-(n-2)s=f$ every first departure goes up, so no overwriting occurs. Also

$$
 \Phi\ge \frac{s^{\lfloor(n-1)/2\rfloor}}{nZ}.
$$

Together these give $\ln(\Phi_{\max} Z)=-\tfrac12 n\ln n+O(n)$ at fixed $f$ among the depth-only rate changes with endpoints fixed as in (1). This leading logarithmic cost holds even if one can tune every interior rate. It is a restriction on a model class, with no claim that all reversible physics obeys it.

At $n=32,f=0.9$, (6) bounds the full rate by $8.27\times10^{-42}$ in the chosen units. The explicit barrier reaches 95.29% accuracy at about $2.02\times10^{-48}$ full passages per time unit. We next break a premise of the proof while keeping the same visible equilibrium.

## 5. Give the contact a direction of motion · E2 and E4

Suppose a joining interface has a velocity. It can be extending or retracting. Reverse a history by interchanging these two modes, denoted $+$ and $-$. The mode disappears on separation. No mode is stored in a free arm. This extra degree of freedom evades the first-departure proof, since a depth can now be reached with two different future laws.

**One explicit generator.** Split the weight of each attached state equally between modes. Keep the full separated weights. In units of $\omega$ use the following rates.

| State | Allowed moves |
|---|---|
| $C^+(x,y)$, $k<n$ | Enter either $H^+(x,y,b)$ at rate one each. |
| $H^+(x,y,b)$ | Complete the pair at rate one, remaining in $+$ if still attached. |
| $C^-(xb,yb)$, $k+1<n$ | Enter $H^-(x,y,b)$ at rate two. |
| $H^-(x,y,b)$ | Return to $C^-(x,y)$ at rate one. |
| $C^-$ at zero or with unequal terminal modules | Reverse to $C^+$ at rate two. |
| Two free paths with equal terminal modules | Enter the corresponding $H^-$ at rate one. Mismatching tips reject the contact. |

Additional symmetric switches at rate $\kappa$ in each direction are allowed at complete attached levels with matching tips and positive depth. For example $C^+$ and $C^-$ at such a level both have total exit rate $2+\kappa$. At an unequal prefix or zero they both have exit rate two.

Write $\Theta$ for mode reversal, the identity on free paths. For the weights $\mu$ just specified and rates $Q$,

$$
 \mu(x)Q(x,y)=\mu(\Theta y)Q(\Theta y,\Theta x).
\tag{7}
$$

For the final step the weight of $H^+$ is $2^{-(n-1)}/(2Z)=2^{-n}/Z$, exactly that of the separated pair. At earlier completions the factor of two in the reverse rate accounts for the smaller weight at the next depth. The other edges satisfy (7) directly. Equal total departure rates at reflected states give equal holding-time factors, hence stationarity and equality of complete forward and reflected path weights. Ordinary detailed balance on this enlarged state space fails. Reversal here includes changing the sign of the velocity.

The rates describe stochastic reversibility. For an invertible realization one may take a uniform proposal rate exceeding all exit rates, add null steps and apply the two-coordinate interval construction in [note 31, equation (5)](31-internal-clocks.md) to the resulting transition matrix. To retain the continuous waiting times one also needs a stationary Poisson schedule or its reversible encoding. Exact infinite streams cost unbounded precision. We have no autonomous finite Hamiltonian derivation of these resources. There is no independent source of the recorded word, but randomness and temporal adjacency are still assumptions.

### A quantitative escape from the rate bound

The launch rate remains $1/Z$, since half the zero-level mass launches twice as fast. The same argument at $n-1$ gives the unchanged total release rate. Without scattering, every launch from zero reaches separation in the original order. A reverse trajectory from equal free paths can peel everything. From unequal paths it stops at the first mismatch and extends again. No comparison of entire words occurs at a contact.

At an interior matched level the probability of leaving in the opposite direction to arrival is

$$
 \rho=\frac{\kappa}{2+2\kappa},\qquad
 \lambda=\frac{\rho}{1-\rho},\qquad
 h(i,j)=\frac{1}{1+(j-i)\lambda}.
\tag{8}
$$

The first formula sums an odd number of switches before the next depth change. For the last, let $a_d$ be the chance to traverse an interval of $d$ edges starting just after the first upcrossing. We have $a_1=1$. After traversing the first $d$ edges of a longer interval, an immediate advance finishes. A retreat returns to that frontier before losing the interval with probability $1-a_d$ by reflection. Thus $a_{d+1}=a_d(1-\rho)/[1-\rho(1-a_d)]$, whose reciprocal increases by $\lambda$. At $\rho=1/2$ use the ordinary fair trace as the limiting case.

The full passage rate is $h(1,n)/Z$. Equation (5) applies since an upcrossing always arrives in $+$. The table gives the probability of recovering the **entire first sequence**, conditional on a full passage.

| Levels | Ordinary motion | Depth barrier, target 90% | Persistent motion, no switches | 1% reversal per departure | 10% reversal per departure |
|---:|---:|---:|---:|---:|---:|
| 4 | 0.708333 | 0.975900 | 1 | 0.999826 | 0.983909 |
| 8 | 0.211557 | 0.959586 | 1 | 0.998464 | 0.890315 |
| 16 | 0.010093 | 0.954754 | 1 | 0.991638 | 0.616638 |
| 32 | $1.16575\times10^{-5}$ | 0.952864 | 1 | 0.964354 | 0.219144 |
| 64 | $7.78543\times10^{-12}$ | 0.952018 | 1 | 0.873973 | 0.017935 |
| 128 | $1.73625\times10^{-24}$ | 0.951617 | 1 | 0.644868 | 0.000070 |

At 32 levels perfect persistence gives a full rate of $5.82077\times10^{-11}$. Just **one in $2^{31}$ releases** is a full passage, even in this best case. The remaining releases reuse a prefix. At 1% reversal, 76.15% of launches succeed and 96.44% of those successes have the entire first word right. The probability that **all** first entries withstand separate single-entry interventions on that same depth path is 96.16%. At fixed equilibrium the moving contact removes a large kinetic penalty. The scarcity of equal strings among separated bodies remains.

### How persistent must motion be?

Let $\rho$ depend on $n$. From (5) and (8),

$$
 \mathbb E(|K|\mid\text{full passage})=
 \frac{2[1+(n-1)\lambda]}{2+(n-1)\lambda}
 \sum_{j=0}^{n-1}\frac{1}{1+j\lambda}.
$$

This follows by adding the two partial fractions for the $i$th cut probability. If $n\rho\to\infty$, the mean fraction of cuts tends to zero by the integral bound on the sum. Markov's inequality on the event $|K|>n/2$ and (4) give $F\le 2\mathbb E(|K|\mid\text{full passage})/n+2^{-n/2}\to0$.

For $n\rho\to\theta<\infty$ there is an exact limit,

$$
 \boxed{\lim F=(1+\theta)e^{-\theta}.}
\tag{9}
$$

A monotone passage has conditional probability $(1-\rho)^{n-1}/h(1,n)$, which gives the displayed limit. For any other successful path consider the first reversal. If it erases fewer than $m$ levels before turning upward again, a second switch in direction must occur within $m$ departures, with unconditional probability at most $m\rho$. If it erases at least $m$ levels, a correct record needs at least $m$ independent lucky redraws. The extra contribution to $F$ is at most $(m\rho+2^{-m})/h(1,n)$. Take $m=\lfloor\sqrt n\rfloor$. This proves (9). Fixed positive reversal noise defeats arbitrarily long exact retention in this mechanism. A decreasing reversal probability is a further requirement.

## 6. Replace the material and remove the common writer

**Turnover · E2 and E4.** In the persistent law without switches, let every module in a free path exchange its material independently at rate one. A replacement preserves the local order with probability $1-\epsilon$ and draws it afresh with probability $\epsilon$. The latter draw is fair. This symmetric kernel preserves the free equilibrium law. The first option assumes that the relation survives substitution, for example through the way the surrounding attachments admit a new part. No mechanism for such protection has been derived. The termini and connectivity of the paths persist in this test.

Test a full passage at a fixed age $t$ after release. To remove selection by the matching rule require **no proposed reunion** up to $t$, including rejected ones, with probability $e^{-t}$ for this pair. Every one of the $2n$ modules must have been replaced at least once. For each module that probability is $1-e^{-t}$. The probability of a correct bit is $(1+e^{-\epsilon t})/2$, since random redraws are a thinned Poisson process. An unrenewed module is always correct. Consequently

$$
 \Pr(\text{both correct}\mid\text{all renewed, no proposal, full})=
 \left(\frac{(1+e^{-\epsilon t})/2-e^{-t}}{1-e^{-t}}\right)^{2n}.
\tag{10}
$$

The rate of qualifying and correct passages is this probability times $(1-e^{-t})^{2n}e^{-t}/Z$. At $n=32,t=\ln(200n)$, all modules have turned over with probability 0.99005, while only one trial in 6,400 avoids even a proposed reunion. With perfect retention the conditional score in (10) is one. At 1% random redraw per replacement it is **6.43%**. With blind replacement it is $4^{-32}$. These are the scores of the two path readings. After complete loss, two parties can improve joint guessing by giving the same fixed answer, with success $2^{-32}$ but no dependence on the actual history. High turnover alone cannot account for continuity.

**Remove the common order choice.** At each $+$ growth step allow all four pairs of orders, each at rate $1/2$. Each partial state has half the previous weight for its prefix per mode. The total partial mass stays the same. Completion still occurs at rate one. Permit peeling any two tips at rate one from an attached $-$ state and $1/2$ from a separated pair. Turn $-$ into $+$ at rate one at positive attached depths and two at zero. These choices restore (7) and equal escape rates. Use no further switches. The equilibrium distribution of completed states, total release intensity and full passage rate are unchanged. The second side agrees with the first on a full passage with probability only $2^{-n}$. The common writing operation has a detectable effect.

**A stronger rival.** A store of prearranged paired words can make the same unperturbed reports. Give it the same distribution of words and timing at each observed release. On a chosen first completion interchange A and B at the common input without changing the inventory. A persistent shared encounter changes both outputs. A replay on the second arm that does not consult this input leaves its output fixed. This intervention separates those models under specified access. A controller that reads the intervention or a probability law over complete histories including intervention responses can still duplicate the record statistics. This test does not settle whether new information came into existence.

**Remove the direction along each path.** The model supplies a distinguishable base and tip. For instance, if the only remaining data are the two possible readings of a path from opposite ends, reversing the path reverses the list of modules and interchanges AB with BA. In the ideal uniform case an unmarked word and its reversed complement are equiprobable. There are no fixed words for odd $n$ and $2^{n/2}$ for even $n$. The best probability of reconstructing the oriented word is $1/2$ for odd $n$ and $(1+2^{-n/2})/2$ for even $n$. Two identical unoriented copies do not remove this ambiguity.

## 7. Remove the assigned partner · E2 and E4

A universe consisting of one intended pair might grant the reader exactly the fact we wanted to explain. Let $M$ even, interchangeable ends participate in a population. Each can be in a connected assembly with one other end or be free as a complete path. Only a connected pair shares a growing interface. No pairing persists after separation. A free path can participate in a later assembly with any compatible free path.

Use the persistent law without switches. Let each unordered pair have a reunion opportunity at rate $\alpha=1/(M-1)$. Busy or incompatible ends reject the opportunity. At acceptance the tips are joined and enter $H^-$ as before. This is a well-mixed population with no distance penalty. Any path readout uses its own bonds. Endpoint indices are counted to compute probabilities and provide no observer with a permanent name or partner list.

### How often do matching bodies appear?

Assign each free word weight $2^{-n/2}$. Assign each attached pair its original unnormalized weight, including the split between modes, times $\alpha$. Take products over components. This satisfies (7) also across changes of partners. For instance two free words of weight product $2^{-n}$ join at rate $\alpha$, the reverse of an $H^+$ with weight $\alpha 2^{-n}$ completing at rate one. Conditional on the matching and the number of free components, the free words remain independent and fair.

Let $D=2^n$ and $T=Z-D=3D-3$ be the total attached weight before scaling by $\alpha$. Given $j$ connected pairs there are $l=M-2j$ free paths. Counting matchings and summing internal states gives

$$
 w_j=\frac{M!}{(M-2j)!\,j!\,2^j}
       \left(\frac{\alpha T}{D}\right)^j,\qquad
 \Pr(j)=\frac{w_j}{\sum_i w_i}.
\tag{11}
$$

The mean full passage rate for the population is $\mathbb E j/T$, since a connected pair has conditional probability $1/(2T)$ to be at zero in the growing mode and then launches at rate two. The rate of all releases is $2^{n-1}\mathbb E j/T$. The probability of at least one matching pair at a cut with $l$ free paths is $1-\prod_{i=0}^{l-1}(1-i/D)$ for $l\le D$, and one above $D$.

### Can two bodies identify their own origin?

The sampling question now changes. Fix the number $l\ge2$ of free paths. Draw two of them uniformly **before** reading their words. Suppose the words agree. Let $A$ be the event that their most recent releases were from the same full passage, with neither path joining another partner since. This requires actual common construction. The probability of an intact common first record can only be smaller.

$$
 \boxed{\Pr(A\mid\text{equal words},l)
 \ \le\ \frac{2(1-2^{1-l})}{l-1}.}
\tag{12}
$$

**Proof.** Reflect the stationary history. A necessary condition for $A$ is now that the two selected free paths next join **each other**, before either has joined anyone else. Until the first accepted contact of either, their prefixes cannot affect this event. Only their tips enter the acceptance rule, and the symmetric replacement of any tip is independent of the prefix.

Condition on their common tip and let $b$ of the other free paths have this tip too. Because prefixes of free arms are independent and hidden from the contact rule up to the first acceptance of either selected arm, dropping the condition on the selected prefixes leaves the probability of this mutual first contact unchanged. The other initial prefixes are still averaged with their equilibrium weights. By exchangeability there are now $b+1$ equivalent partners with the right initial tip for the first selected arm. The mutually first contact events are disjoint, so each has probability at most $1/(b+1)$. Some partners can leave and others arrive. Neither possibility invalidates this upper bound. Conditional on the original equality, $b$ is binomial with parameters $l-2$ and $1/2$. Integrating $\mathbb E x^b=((1+x)/2)^{l-2}$ from zero to one proves (12). Selecting a pair after a search over their actual histories or using additional position data is outside this argument.

**A lower bound tied to an actual shared word.** In the reflected process require that the very next opportunity involving either selected path is between the two, and that both still carry exactly the word seen at the cut. They then peel all the way to zero with certainty. This is more restrictive than asking about accepted contacts. The total opportunity rate involving either is $(2M-3)\alpha$. With the replacement law of Section 6, the probability of this route conditional on agreement is

$$
 \begin{aligned}
 L_M&=\int_0^\infty \alpha e^{-(2M-3)\alpha t}
                  \left(\frac{1+e^{-\epsilon t}}{2}\right)^{2n}dt\\
 &=4^{-n}\sum_{i=0}^{2n}\binom{2n}{i}
     \frac{1}{2M-3+(M-1)\epsilon i}.
 \end{aligned}
\tag{13}
$$

Rejected opportunities are explicit null events in this comparison. In the original time orientation the first and final words of this full passage agree with the observed word. A replacement can have changed a bit and changed it back in the meantime. We have counted content at the two ends, without asserting uninterrupted storage in between.

**Example.** With $M=1{,}024$ and $n=16$, (11) gives a mean of 444.63 free paths and a probability **77.76%** of finding at least one equal pair somewhere in the population. The most likely free count is 444. For that count, a randomly sampled pair that agrees has probability **at most 0.4515%** of having the joint origin in (12). The stricter route in (13) contributes 0.04890% with bond preservation and 0.04528% with a 1% random redraw chance. The first percentage describes a population search. The other percentages concern two preselected free paths conditional on agreement. They are not probabilities of complementary events.

**How much evidence is a match?** There is an important difference between a change in probability and its final value. Under perfect retention and persistent motion, $A$ implies equality with certainty. At fixed $l$ the prior chance of equality for the two sampled paths is $2^{-n}$. Bayes' rule gives

$$
 \Pr(A\mid\text{equal words},l)=2^n\Pr(A\mid l).
 \tag{14}
$$

At $l=444$ the prior probability of $A$ is below $6.90\times10^{-8}$. Agreement increases it by a factor of **65,536** and still leaves it below half a percent. This multiplier is the ratio of posterior to prior probability. It would be incorrect to infer that a match carries little information merely because most matches do not have the tested origin.

**Where the inference is strongest.** For two ends with perfect bond preservation, equality at a separated stationary cut in the persistent law implies a full common origin with probability one under (13). It also implies complete disassembly in the other direction. This is a useful counterexample to a universal claim that agreement can never reveal ancestry. The same record becomes weak evidence when many potential partners can produce it.

## 8. Does the record identify a past?

**Exact reflection test · E2.** At a stationary cut, reveal the sampled free paths and any other observations invariant under $\Theta$. For a past event $E$ defined on complete histories, let $E^\dagger$ be its image under time reflection and mode reversal. Equation (7) and equal holding rates imply

$$
 \Pr(E\mid\text{revealed data})=\Pr(E^\dagger\mid\text{revealed data}).
\tag{15}
$$

The proof pairs the probability of every finite path segment with that of its reverse. The conditioning event maps to itself. The result extends to finite hitting histories by summing over their lengths. In the comparison with formation, the other event is **disassembly in reverse order**, with each two-bond removal read backwards. Asking about the next unrelated assembly would be a different test. When the hypotheses are that only $E$ occurred or that only its reflected counterpart occurs, invariant data give equal weights to those two possibilities whenever their union has positive probability.

A person watching a release knows which side of the encounter the free arms occupy. A randomly chosen cut with visible words contains no such tagged transition. Selecting only just-released bodies creates a boundary condition in the observations. Even perfect evidence that a joint formation occurred need not identify a preferred time orientation. Observing an additional time-odd variable, choosing a preparation or doing an intervention requires its own comparison with the reflected experiment.

**A physical discriminator · E5.** A candidate system would need two resolvable types of attachment, observations of partial reversals, and a way to identify complete passages without using final agreement to select them. Log the first completions on an independent instrument for scoring, then allow each separated object only its own bonds. Randomly reverse the two attachment types at a nominated depth while preserving inventory. Measure the fraction changing both answers, the absolute rate of complete passages and the distribution of rejected contacts. Calibrate the time unit from the isolated outward transition, the detection efficiency for short returns and any intervention-induced change to those rates. Compare stationary samples with samples triggered by release, retaining the reflected disassembly control. If a depth-only trace verified to meet Section 4 beats (6), a premise or the proof fails. If a constant nonzero reversal probability sustains reliable arbitrarily long first words in the specified persistent walk, (9) and its large-noise limit require revision. No physical experiment or new observational test is reported here.

## 9. Precedents, checks and limitations

Persistent molecular copying and the loss of useful correlations on mixing are established thermodynamic questions [U303](../evidence/sources/U.md#u303), [U304](../evidence/sources/U.md#u304). Initiation, separation and end effects can change finite copying costs [U305](../evidence/sources/U.md#u305). In this model no given template supplies the target. We define it by first completions. All estimates of frequency count spontaneous events in equilibrium. They imply no unlimited production of usable copies at zero cost.

Lifting a walk with a direction variable [U306](../evidence/sources/U.md#u306) and skew detailed balance [U307](../evidence/sources/U.md#u307) are established methods. We explicitly assume a reversal parity for the extra variable. A sampling algorithm alone supplies no reason for this parity in physical matter. Cutpoints of nearest-neighbour walks [U308](../evidence/sources/U.md#u308), correlated first-passage problems [U309](../evidence/sources/U.md#u309), stationary transition paths [U302](../evidence/sources/U.md#u302) and complete-graph matching models [U310](../evidence/sources/U.md#u310) provide the mathematical background.

**Contribution within this project.** We connect the first-order retrieval probability to a cut-count generating function, bound the equilibrium intensity of accurate passages under arbitrary depth-only rates, and exhibit a change of reversal parity that evades the bound at the same visible weights. The many-partner calculation separates frequent matching across a population from evidence of actual joint formation. No priority claim is made.

**Numerical and mathematical review · E4.** The [program](../experiments/assembly_order.py) and [verifier](../tools/verify.py) use the Python standard library. The [replay](../tools/replay.py) regenerates the [table](../experiments/assembly_order.json). No sampling, fitted data or empirical error bars enter the calculation.

- The paired comparison uses lengths 4, 8, 16, 32, 64 and 128, a 90% barrier target and reversal probabilities 0, 0.01, 0.1 and 0.5. The last is the ordinary limit. The replacement time is $\ln(200n)$ with random redraw fractions 0, 0.01 and 1. The population comparison is a subsequent exploratory test at 16 levels and 2 to 1,024 ends.
- Exact rational sums check all subsets of required cuts through nine levels. Through five levels a second solver follows the actual stack of disagreements with the first word, keeping the maximum depth and last direction. It eliminates the transient states without using the cut formula. For all displayed sizes a second recursion decomposes the path by its **first subsequent** cut, summing the probability of lost interior entries. Independent calculations agree to the specified numerical tolerance.
- For every attached and separated state through four levels, including unequal prefixes, check the stationary generator and reversed flux of each elementary transition for ordinary, persistent and independent writing. The local checks include a symmetric scattering example. The equilibrium-preserving replacement kernel is checked separately. Paired and replayed changes of single entries are enumerated through seven levels. The population calculation also uses integer matching counts and a direct binomial sum over compatible rivals.
- The stored rounded values agree at 55 and 85 decimal digits of working precision. This is a numerical consistency check. The asymptotic statements rest on the derivations. No external replication or peer review is claimed.

**Physical limits.** The bath and encounter times are supplied. Module inventory is balanced between orders, with no microscopic conservation law for the bath derived. The graph dynamics has unrestricted encounter range. It supplies neither a relativistic light cone nor calibrated lengths or energies. Matching tip kinetics, path valence, persistent motion and a rule for preserving bonds are explicit physical hypotheses. Exact motion through unlimited steps would require protection against scattering. Classical probabilities of words give no quantum amplitudes. A classical law successful at this task still has to be reconciled with known interference and measurement statistics.

## 10. Verdict across the eight directions

| Direction | What survives and what fails |
|---|---|
| Underlying structure and dimension | Free choice of partners allows separate paths to form through reversible changes. Valence, distinguishable ends and finite stock are supplied. No spacetime geometry, stable mass or number of spatial dimensions follows. |
| Time | A moving interface provides a local order without a commanded sequence of steps. Which endpoint counts as earlier, and why new records accumulate more often on one side of many observers, remain open. |
| Quantum measurement | Two carriers can agree exactly about active changes. An independent order choice removes that effect. This establishes a classical mechanism for agreement only. There is no derivation of the Born rule or definite outcomes. |
| Conscious experience | The upper bound on what bond readings can reveal is independent of a theory of experience. There is no criterion identifying a conscious subject. |
| Self and memory | Preserving a relation through material exchange can preserve the record. Small independent losses compound rapidly. Keeping a path's termini and order intact still needs an explanation. |
| Higher dimensions and limited access | A hidden velocity alters the history at fixed visible equilibrium. An invisible variable of a stochastic model provides no evidence for a new physical dimension or a higher-dimensional observer. |
| Agency and the future | Perturbing one first encounter distinguishes responsive writing from a fixed replay. The agent choosing the perturbation has been supplied. Reflection leaves no privileged open future in the free records. |
| Ontology | A reversible history measure and a local contact description can give the same reports. The statistics rule out specific independent choices and memoryless rates, while leaving the reality of a complete block history undecided. |

**Decision.** A mathematical link survives between the kinetics of assembly and the memory of order. A common physical interaction can create two separate carriers and reliable records in this model. Neither the existence of many agreeing carriers nor the accuracy of one selected construction explains a pervasive common past. The hypothesis that changing bonds alone explain an arrow fails this test. There is no conclusion about a common ontology.

**Next decisive test · E6.** A universe might keep evidence of origin in the connections that remain after separation. Can the same law form a sparse network that lets independently chosen bodies locate likely partners, transmit later changes and check their order without a shared name, a list of past contacts or permanently wired pairs? Charge for the rarity and lifetime of such networks. Compare a population matched in all local readings but with different partners, an intervention on an intermediate encounter and the reflected future. A growing fraction of independently testable, correctly attributed histories with an internally identifiable temporal orientation would change the assessment.
