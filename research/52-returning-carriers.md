# Two records or one message read twice?

**Research note 52 · 2 January 2027 · v0.2.0-alpha.52**

[Figure](../figures/returning-carriers.svg) · [Program](../experiments/returning_carriers.py) · [Results](../experiments/returning_carriers.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

Two distant objects each give the right answer about a collision 99 times out of 100. Could a single message have visited them in turn? Suppose we can exchange the earlier object for another sampled independently from the same distribution. How well should the later object still answer?

**A test of dependence.** If the earlier object and its surroundings had a product state before the exchange, the later accuracy falls to **at most 51.02%**. The bound is sharp. For records that cannot influence one another, 99% accuracy on both sides instead requires at least **0.85827 bits** of mutual information between their binary reports. Neither statement assumes equally frequent positive and negative reports. The event itself is a fair bit.

**A test of persistence.** We then allow the objects to share correlations. In a reversible circulation model two separate carriers can take an accurate record away from each encounter. Keep the scattering rule and lengthen one return path by a single step. With 10,000 steps on the original route, the best direct reading on the other route falls from 100% to **50.2821%**. Even the complete history of the second route cannot raise the score above **87.5%**. With carefully arranged correlations a reader can get within 0.066 percentage points of that ceiling.

![A local replacement tests whether a second reader depends on the first. With shared correlations, a single extra step on a returning path can destroy accurate direct reading. A larger archive helps but leaves an ambiguity.](../figures/returning-carriers.svg)

## 1. A candidate foundation and a reason to reject it · E6

**Suppose the universe consists of finite alternatives that travel between reversible encounters.** An encounter redistributes the alternatives. Its participants can leave with new properties, move independently and eventually meet again. A complete history specifies which encounters fit together and an order along each path up to reversal. No universal clock reading, privileged sender, selected starting date or conscious reader is part of this proposed principle.

Possible routes and their delays might determine geometry. Patterns surviving repeated scattering could be material bodies. Their returns could supply clocks. An arrow might arise if these bodies acquired evidence on just one side of a common collision. Quantum alternatives that leave separate, usable records might explain the public character of measurement. A body might act on those records and preserve its organization across a change of parts. Neither a law for definite outcomes nor any connection between that organization and subjective experience follows yet.

**Defeat test.** Require separately readable records of new, independently variable events. Allow the recording material to leave, and charge the theory for what returns. If reliable observers must lie on a single route of influence, the proposal has explained a relay. If distinct routes work only with a specially coordinated history, the proposal still owes the origin of that coordination. Remove transfer of the tested event, preserve the observed motion and compare both temporal orientations.

[Note 51](51-local-pasts.md) required every separation to undo an encounter. Here detachment leaves the new state intact. [Note 36](36-shared-distance.md) counted how much information must cross spatial cuts. Here we ask whether accuracy by itself forces a causal ordering and how little a change in the return geometry can destroy the ability to read a fact. [Note 41](41-return-times.md) tested reflection and relative launch times. We now fix an actual scattering rule, include every return, and give one observer access even to its whole stream.

## 2. When accuracy implies a route of influence · E2

### Replace what the first object contains

Fix a classical event $X\in\{-1,1\}$ with equal probabilities. At a cut after this event let $A$ be the entire first reporting object and $C$ everything else that can enter the rest of the experiment. Its binary reading is $Y$. The later binary answer is $Z$. Denote the respective errors against $X$ by $e_A,e_B$. All examples below with a numerical accuracy use **all** trials under the stated law. A rule that remains silent must still give a guess for this test.

Assume $P_{AC}=P_A P_C$ before conditioning on $X$. The information about $X$ can be distributed over the two parts in any way. The analyst's label is outside the downstream inputs. Any physical copy used downstream belongs in $A$ or $C$. Count the timing, reference and control systems as well. An independent choice of addresses or a schedule can be fixed first if the premises still hold with that choice.

Keep the original $X$, replace $A$ by an independent draw from its marginal and run the same subsequent dynamics. Call the resulting answer $Z'$. This replacement can be an exchange with an independent object, retaining the displaced one out of reach. The test requires a supply of such objects and control of the order of operations.

The replacement leaves the complete input law $P_{AC}$ for the later experiment unchanged. Thus $Z'$ has the marginal of $Z$, and $Z'$ is independent of the discarded object's report $Y$. Write $\mu_Y=E[Y]$ and likewise for $Z$. Since $X$ is fair, $|\mu_Y|\le 2e_A$ and $|\mu_Z|\le2e_B$. If $Z'=X$, either $Y$ was wrong or $Z'=Y$. It follows that

$$
\begin{aligned}
\Pr(Z'=X)&\le e_A+\frac{1+\mu_Y\mu_Z}{2}
\le\frac12+e_A+2e_Ae_B,\\
\Pr(Z=X)-\Pr(Z'=X)&\ge
1-\frac{(1+2e_A)(1+2e_B)}{2}.
\end{aligned}
\tag{1}
$$

The first inequality with measured biases can be stronger. For 99% on both sides the guaranteed loss is **47.98 percentage points**. If the earlier reading is balanced, the later accuracy after replacement is at most 51%.

**An equality case.** Write $+$ for $+1$. Let $\Pr(Y=+)=0.51$. The independent surroundings contain a switch activated with probability $1/51$ and a flag with probability $51/2450$, also independent. When the switch is on set $X=Z=-$. Otherwise $X=Y$, and $Z$ is $Y$ except that the flag changes a negative answer to positive. The target is fair because $(50/51)0.51=1/2$. The first error is $0.51/51=0.01$ and the second is $(50/51)0.49(51/2450)=0.01$. After replacing $Y$, the answer is correct with probability $2551/5000$. The flag and switch stay fixed in the comparison. These rational probabilities can be realized on uniform finite sets. One may regard $X$ as an earlier input by mapping its two equal-sized classes bijectively onto these configurations, preserving a residual index within each class.

### A consequence for geometry

In a directed acyclic network of local permutations with uniform independent inputs, a cut is obtained by applying gates in a permissible order. The full law stays uniform and independent on the wires of **every such cut** when the gates map the full local input space bijectively onto the full product output space. The same argument works under any other law preserved in product form on those cuts.

Take each report at a local event with its complete readout inputs. Two incomparable events, meaning neither can send anything to the other, can have their input sets exposed together. Apply all strict predecessors of either event first. The sets are disjoint for wires with one consumer, and their unconditional readings are independent. Equivalently, replacing either cannot affect the other. Equation (1) requires

$$
 (1+2e_A)(1+2e_B)\ge2.
 \tag{2}
$$

Consequently all events that read the **same fair fact** with individual accuracy strictly greater than

$$
q_*=\frac{3-\sqrt2}{2}=0.792893\ldots
\tag{3}
$$

must be pairwise comparable. In a finite network they lie along one directed path, by ordering them and concatenating paths between successive events. This does not mean that the same particle carried the fact throughout. Equation (1) additionally tests whether changing an earlier object has a measurable effect on a later reading. With a causal speed limit $v$, two such readings a distance $D$ apart need at least $D/v$ between them in the chosen coordinates.

This gives a conditional way to infer **comparability** without postulating metric distances. It does not reconstruct a unique graph or orient the entire path from agreement. It uses a common event identity, specified readout operations, and product structure on the relevant cuts. A global search that first finds two agreeing records, a nonlocal constraint, a hidden common clock or an adaptive address informed by the answer can defeat those premises. Nor does a gas being in equilibrium imply a product law.

**Sharpness of the threshold.** Let $Y,Z$ be independent with $\Pr(Y=+)=\Pr(Z=+)=1/\sqrt2$. Set $X=+$ exactly when both are positive. Then $X$ is fair and each reading has accuracy $q_*$. The construction is a probability law. For finite uniform reversible realizations approximate the marginal by rational values, keep the displays independent and adjust the target on a vanishing fraction of states using an independent finite coordinate to make it exactly fair. The resulting two equally large classes again admit a bijection from a fair input and a residual index.

### A quantum version and a diagnostic for violations

A classical event can label an ensemble of quantum states of $AC$ whose average is $\rho_A\otimes\rho_C$. Measure the discarded $A$ for $Y$, replace it by an independent $\rho_A$, and perform the later experiment on the replacement and $C$. Without conditioning on $X$, the discarded result and $Z'$ are independent. Compare with the later experiment on untouched $AC$ in a separate set of trials. Their later marginals coincide. This proves (1) without assuming that a measurement on the first object would have left the original process undisturbed. It uses a specified classical label, local quantum operations and the ordinary measurement probabilities (E3).

More generally put $\delta=\tfrac12\|\rho_{AC}-\rho_A\otimes\rho_C\|_1$, or use total variation in the classical case. Applying the two readout channels, the actual law of $(Y,Z')$ is within $\delta$ of the independent law with those same marginals. Thus

$$
 \Pr(Z'=X)\le e_A+\frac{1+\mu_Y\mu_{Z'}}2+\delta .
\tag{4}
$$

The post-replacement bias must be measured here. It need not equal the original one. A breach of (1) is evidence to check the product premise, the accuracy of the replacement, the accessible references and the sampling rule. It cannot on its own establish a particular microscopic ontology.

## 3. How much correlation must detached reports have? · E2

For a fair target and two binary reports each with error at most $e\le(\sqrt2-1)/2$, the **minimum** mutual information of their joint readings is

$$
\boxed{ I_{\min}(e)=2h(1/2+e)-H(1/2,e,e,1/2-2e) . }
\tag{5}
$$

Here $h$ is binary entropy and $H$ is Shannon entropy in bits, with zero terms omitted. The result concerns two readings with a joint distribution, including compatible measurements on separate quantum objects. It allows biased readings, correlated errors and arbitrary internal structure. It does not assume that either reader knows when it is wrong.

**Proof.** Write the positive probabilities as $1/2+s$ and $1/2+t$, with $|s|,|t|\le e$. The disagreement probability $d$ is at most $2e$ by the union bound. Independence would give $d_0=1/2-2st\ge1/2-2e^2\ge2e$. With fixed marginals mutual information is convex in the joint probabilities and minimized at independence. Moving $d$ up to $2e$ therefore only lowers the cost. This step can relax the joint constraint with $X$. We give an attaining example below.

Set $u=(s+t)/2$, $v=(s-t)/2$ and $g(x)=h(1/2+x)$. The probabilities in order $++,+-,-+,--$ are $(1-d)/2+u,d/2+v,d/2-v,(1-d)/2-u$. Interchanging readers and reversing both signs allow $u,v\ge0$, with $u+v\le e$. At $d=2e$ the information is

$$
g(u+v)+g(u-v)-h(d)-(1-d)g(u/(1-d))-d\,g(v/d).
$$

For fixed $u$ the derivative in $v$ is nonnegative. To see this, use $g'(x)=-2\operatorname{arctanh}(2x)/\ln2$ and the subtraction identity. The required comparison is $4v/(1-4u^2+4v^2)\le 2v/d$, which follows from $1-4e^2\ge2d$. At $v=0$ the derivative in $u$ is nonpositive by $4u/(1+4u^2)\ge2u/(1-d)$, using the same inequality. The minimum is at $u=e,v=0$. Continuity includes endpoints and $e=0$.

To attain it, assign the positive event to $++$ with mass $1/2$. On the negative event assign mass $e$ to each disagreement and the remainder to $--$. The two error sets are disjoint and the marginals have the required bias. At threshold the information vanishes. Above that error budget the independent example in Section 2 suffices. At 1% error the price is **0.85827678 bits** or more. Local reading cannot increase mutual information between the two underlying objects.

**Selection also has a cost.** If the readings were independent before selecting trials of probability $\alpha$, the relative entropy of their selected law against the original is at most $\log_2(1/\alpha)$ by data processing from the full trial. Against a product law this divergence is the selected mutual information plus two nonnegative marginal divergences. When the selected target is still fair, $\alpha\le 2^{-I_{\min}(e)}$. The bound is for one fact. Summing prices for different facts requires another argument about their joint encoding.

## 4. A reversible collision that leaves separate records · E2

### Local law and global cost

Test a repair that explicitly permits the two outgoing bodies to carry correlated signs. There are four finite loops, each holding one binary sign per slot. Every tick one sign arrives from each loop at the same junction. An outgoing sign takes the stated loop length to return. Three lengths are $n$ and the fourth is $m$. The two incoming physical signs $U,V$ define a relative sign $X=UV$. The other arrivals are $A,B$. Write the scattering in the equivalent coordinates

$$
 (X,V,A,B)\ \longmapsto\ (A,V,X,XAB).
\tag{6}
$$

The physical outgoing first sign is $AV$. The operation exchanges $X$ and $A$ and preserves $AB$, so it is its own inverse. The two recording loops carry the departed signs $X$ and $Y=XAB$. They cease interacting at the junction and can be read on separate paths. Nothing has to undo the encounter when they part. Propagation is a permutation. Reversing the circulation and exchanging the incoming and outgoing roles retraces the microscopic dynamics.

This deliberately grants a graph, a scattering site, transport without loss, a tick, distinguishable paths, stable carriers, two available input degrees of freedom and known access to the streams. No extra sign is appended at a collision. The bound on memory per slot is fixed as loop size grows. We have not derived why such material and routes exist. The graph remains available for future meetings. The detached systems are out of contact during flight, with no claim of permanent causal isolation.

Use integer collision dates. Let $x_t$ be the incoming relative sign and $y_t$ the second emitted sign at date $t$. The first recording loop brings back $x_{t-n}$, and the second brings back $y_{t-m}$. Thus

$$
x_{t+n}=x_{t-n},\qquad x_{t+2n}=x_t,\qquad
w_t=x_t x_{t+n}=w_{t+n},\qquad
y_t=w_t y_{t-m}.
\tag{7}
$$

These equations also reconstruct the active incoming slots from the two streams. The spectator $V$ circulates with period dividing $n$. Fix a stationary law in which the $2n$ signs in one $x$ period are independent and fair. Permit **any** stationary coupling to the other loop, including one containing a description of future events. An independent uniform $V$ tape completes the physical state. Independence is across a block of $2n$ consecutive events, with exact repetition after that. The long-run entropy rate of each finite closed device is zero. Different sizes give arbitrarily long fresh-looking intervals. No single finite device creates a never-ending supply of independent inputs.

### Matched return times

For $m=n$ take independent discrepancies $d_t=d_{t+n}$ with $\Pr(d_t=-1)=\eta$ on one period, independent of $x$. Then $y_t=x_t d_t$ satisfies (7). This is stationary without selecting a special date. It is also invariant under reversal. With $\eta=0$, every one of the $2n$ independent collision signs before repetition gets two exact records. There is one emission per tick. Even after both carriers return, the next input overwrites both signs and the discrepancy survives.

For any $0\le\eta\le1/2$ the second reading is correct with probability $1-\eta$. A pair of consecutive entries gives the correct ordered pair with probability $(1-\eta)^2$ for $n\ge2$. Choose flight positions far from the junction on distinct loops. Two interrogations can be simultaneous and neither record needs the other to arrive. The ordering follows the travel convention. The relevant signs on a common flight snapshot form $n$ independent pairs. Their mutual information is exactly

$$
I(\text{first arm}:\text{second arm})=n[1-h(\eta)].
\tag{8}
$$

That is also their entropy deficit relative to independent uniform arms. With $n=10{,}000$ and $\eta=0.01$, the price is over **9,192 bits**. With $\eta=0$ only a fraction $2^{-n}$ of the independent uniform arm configurations qualify. The law conserves the returned disagreement. It does not make it small. This explains how (1) can fail here. Replacing a first record during free flight leaves its separated partner alone, and destroys their statistical relationship.

More copies are possible by replacing $B$ with several arrivals $B_i$ and sending $XAB_i$ on each corresponding loop. Every $AB_i$ is conserved by the involution. Match all return times and take independent discrepancies conditional on the original sign. The extra arms then carry conditionally independent noisy copies. With $k$ extra arms, the entropy deficit relative to $k+1$ independent uniform arms is $kn[1-h(\eta)]$. Increased junction size, material and the preparation of these correlations are extra resources.

### Remove the recording of this event

The seriousness of the test comes from which incoming part we can vary. Compare (6) with

$$
(X,V,A,B)\longmapsto(X,A,V,VAB).
$$

This second collision preserves $X$ and exchanges $V$ with $A$. It is the conjugate of (6) by interchanging $X$ and $V$ on equal-length loops. Transform the initial law in the same way. The physical first sign $U=XV$ is unchanged by the interchange. **All** passive trajectories of $U$ and the two recording loops then agree frame by frame. The omitted $V$ and the identity of the written variable matter.

Flip $U$ at a collision with $V,A,B$ fixed. In (6) both outgoing recordings flip. In the rival neither does, and the changed $X$ never feeds a recording arm. All 16 local inputs obey this distinction. In the matched, zero-discrepancy sector both records follow either value. With completely uniform independent inputs both outputs still flip in the main model, yet the second sign is correct only half the time. Sensitivity and readability require different tests.

## 5. One extra step destroys accurate direct reading · E2

From now on take even $n\ge2$ and $m=n+1$. The physical change is one additional slot on the second recording path. The junction, the other three lengths and the event distribution are unchanged. We reoptimize over stationary laws. We do not presume that a sudden change of length preserves the old stationary state.

**Theorem.** The largest probability that the second outgoing sign equals the current event sign is

$$
 \boxed{q_n=\frac12+\frac{\binom{2n}{n}}{2\,4^n}
 =\frac12+\frac{1+o(1)}{2\sqrt{\pi n}}.}
\tag{9}
$$

This also bounds the best guess from just that sign at an ordinary date. The four deterministic binary decoders read it directly, negate it, or give one of the two constants. Negating every second-arm sign preserves the equations and the two constant scores are $1/2$.

**Proof.** Put $r_t=x_t y_t$. A return gives

$$
r_{t+m}=r_t x_t x_{t+1}.
\tag{10}
$$

Indeed (7) cancels the factor $x_{t+m}$, leaving $x_{t+m+n}=x_{t+1}$. Follow one returning slot for $2n$ encounters. The indices $t+jm$ visit every phase modulo $2n$ since $\gcd(m,2n)=1$. In ordinary phase order the signs $x_i x_{i+1}$ form a uniform list subject only to product $+1$. Each allowed list has two preimages related by global sign reversal. The return order permutes that list. Hence the $2n$ successive $r$ signs along this slot are a uniformly distributed sign list **up to a common flip**. A starting sign can favor the more frequent answer. It cannot improve on its majority.

For $2n$ independent fair signs with sum $S$, the majority fraction is $1/2+|S|/(4n)$. The expectation of $|S|$ is $2n\binom{2n}{n}/4^n$. For example, sum over more than $n$ positive signs and telescope using $(j-n)\binom{2n}{j}=n[\binom{2n-1}{j-1}-\binom{2n-1}{j}]$. Stationarity identifies the single-date mean with the mean over all these visits. This proves the upper bound. Stirling's formula gives the asymptotic term.

For attainment, for each $x$ word choose the initial sign of each returning slot to give the majority, with either choice on ties. The slots are separate once $x$ is fixed. All return comparisons close after $2nm$ ticks. Average over shifts of this full period. The $x$ marginal remains uniform and every slot attains its maximum. Reflection also preserves direct agreement, as shown in Section 8, so we can mix in the reflected law. The optimization grants exceptional prior coordination even here.

| Length $n$ | Second length $n$, best direct | Second length $n+1$, best direct | Independent uniform inputs, either length |
|---:|---:|---:|---:|
| 2 | 100% | 68.75% | 50% |
| 4 | 100% | 63.671875% | 50% |
| 6 | 100% | 61.279297% | 50% |
| 10,000 | 100% | 50.282091% | 50% |

The extra delay changes **who returns to whom**. An aligned discrepancy can travel indefinitely with its partner. With this mismatch a slot must face every phase. This is a consequence of the return map, not a general claim about small timing errors in physical clocks.

## 6. Could a larger reader recover the missing facts? · E2

### A fixed set of readings

Let a reader use $\ell$ second-arm signs at any fixed offsets from the target date, with its own decoder. We even give it the complete $w$ sequence. The reader has no other correlated state. For its optimal error $e\le1/2$,

$$
 n[1-h(e)]\le \ell,\qquad
 1-e\le\frac12+\sqrt{\frac{\ell\ln2}{2n}} .
 \tag{11}
$$

**Proof.** For each $w$ choose a sign sequence $g$ of period $2n$ with $g_0=+1$ and $g_t=w_t g_{t-m}$. The step $m$ cycles through all phases. The product of the multipliers over $2n$ steps is one, so there is exactly one such choice. Then

$$
 y_t=g_t z_{t\bmod m},\qquad g_{t+n}=P g_t,\qquad
 P=\prod_{i=0}^{n-1}w_i .
 \tag{12}
$$

The first statement follows from (7). For the second, $n$ advances of length $m$ use every $w$ entry once, and $nm$ equals $n$ modulo $2n$. A shift by $2n$ fixes the entire $x$ word and $g$ but rotates $z$ by $2n$ slots. Those rotations generate every rotation of the $m$ slots. Thus conditional on $x$ the word $z$ has a rotation-invariant distribution.

Take the $\ell$ indicated offsets from $z$ once and call this vector $J$. For each target $t=0,\ldots,n-1$, the **same** $J$, multiplied entrywise by the corresponding $g$ values supplied by $w$, reproduces the conditional distribution of the requested observations. This is separate simulation for each question. No claim of a joint simulation of all actual outputs is required. Therefore from $J,w$ one can estimate each $x_t$ at the original average error. The first $n$ signs are independent fair signs given $w$. Using the entropy of each error indicator and concavity of $h$,

$$
 n=H(x_{0:n-1}\mid w)
 \le H(J\mid w)+\sum_{t=0}^{n-1} H(x_t\mid J,w)
 \le\ell+n h(e).
$$

The second inequality in (11) uses $1-h(e)\ge2(1/2-e)^2/\ln2$, obtained by differentiating twice about $1/2$. If the entire $2n$-word has entropy at least $2n-c$, the identical argument gives $n[1-h(e)]\le\ell+c$, since $H(w)\le n$. The phase argument still needs stationarity.

With $n=10{,}000$ the 16-sign ceiling from (11) is **52.355%**. A 99% score would require at least 9,193 signs even under this generous test. This necessary condition is far from sufficient. A finite device with an internal state accumulated adaptively over its entire lifetime is not automatically a fixed set of $\ell$ observations. The next bound grants the reader every sign.

### The entire history of the second path

Let $p_r$ be the chance of correctly reporting the complete ordered block $(x_t,\ldots,x_{t+r-1})$, with $1\le r<n$. Supply the full two-sided $y$ history and any independent decoder randomness. Then

$$
 \boxed{p_r\le\frac34+2^{-(r+2)}.}
 \tag{13}
$$

In particular the best score is at most **87.5%** for one sign and **81.25%** for a pair. These are upper bounds for this circuit and source law, even if readers know which date to query.

**Proof.** Shift a history by $nm$. Equation (12) implies $y_{t+nm}=P y_t$ at every date. Meanwhile $x_{t+nm}=x_{t+n}=w_t x_t$. Thus when $P=+1$ the entire observed stream is unchanged. The desired block differs if any of its $w$ signs is negative. These two conditions together have probability $(1-2^{-r})/2$, since $w$ is a uniform $n$-word and at least one unqueried sign remains. The shift preserves probabilities. On this invariant ambiguous set, pair the two shifted accounts of the same observations. Any decoder can be right on at most half their total weight. This proves (13). In particular a quarter of single-date trials have an equally weighted partner with **identical complete evidence and the opposite target**.

### Fresh interventions instead of a replay

Immediately before date $t$, give a decoder the whole second-arm past. Replace the next $r<n$ relative inputs by independent fair test signs $i_j$ while keeping the other arriving material fixed in paired trials. The next $r$ second-arm outputs are

$$
 y^{\rm test}_{t+j}=i_j\, x_{t+j-n}\,y_{t+j-m},\qquad 0\le j<r .
\tag{14}
$$

All mask factors come from before the block. The new output word is uniform and independent of the masks given the earlier transcript. Recovering the test word amounts to guessing the old $x$ block in the mask. Even granting the entire **unperturbed** stream cannot improve this past-block guess beyond (13). The new output then converts a correct guess to a correct answer for every test word. Equivalently, for fixed past evidence a decoder successful for all assignments must have selected the correct mask, since each possible mask prescribes a different inverse on the whole input alphabet.

This bound concerns decoding **at delivery** using earlier evidence and the current test outputs. Later consequences of the intervention, extra input probes or a clock correlated with the hidden phase are different resources. On matched paths with $d_t=+1$, (14) has a unit mask and both records respond perfectly for every test word.

## 7. How close can a coordinated universe get? · E2

There is a serious alternative to using the most recent sign. The stationary ensemble could have encoded much of the event history in the pattern of the second arm. We test this alternative even though it requires substantial prior structure. The following construction approaches (13) for each fixed block size. It also works in a time-reversal invariant ensemble.

Let $k=m-\lceil\log_2 m\rceil$. A *necklace* is a word considered up to rotation. Every length-$m$ necklace contains at most $m$ words, so there are at least $2^m/m\ge2^k$ binary necklaces. Because $m$ is odd, complementing every sign pairs these necklaces with no fixed point. A complement changes the number of positive signs.

### How to set up the joint distribution

1. Draw the $2n$ input signs uniformly. Separate them into the $n$-word $w$ of products and one uniform half $u=(x_0,\ldots,x_{n-1})$. The other half is $w u$, with componentwise multiplication.
2. First suppose the $n$ rotations of $w$ and the $n$ rotations of its reversal are all distinct. The lexicographically least of these words specifies an origin modulo $n$ and a preferred way **to describe this sample**. Work in those coordinates. When reversing, use the physical transformation in Section 8. That transformation permutes the possible $u$ words at fixed $w$, preserving uniformity.
3. Select a consecutive cyclic set $J$ of $k$ indices among the $n$. If $P=-1$, make it include an index with a negative $w$ sign, for example by starting at the first negative sign. Otherwise start at zero. Encode $u_J$ as the necklace of the word $z$ in (12). Use the rules just below. Draw a uniformly random rotation of the assigned necklace.
4. Use $g$ and that rotation to form $y$. Transform the description back to the original coordinates. If $w$ has a rotational or reflection symmetry, draw $z$ uniformly with no message and allow guesses. Include these cases in the score.

The main consistency requirement is that the observer cannot distinguish two choices of origin separated by $n$ simply by being given an external date. Changing the origin by $n$ replaces $u$ by $wu$ and the necklace by its product with $P$, from (12).

- For $P=+1$, assign a distinct necklace to each class $\{u_J,w_J u_J\}$. Classes of size one are allowed. Both descriptions of the same class use the same necklace.
- For $P=-1$, the two projected words in each class are distinct because $J$ contains a negative position. Give each class a distinct pair of complementary necklaces, one for each projected word. There are at most $2^{k-1}$ classes and enough complementary pairs.

This makes the assignment independent of the choice of half. A shift by $2n$ can only rotate the assigned word. Uniform rotation makes its law independent of that choice too. Equivalently, start with a canonical word for each asymmetric orbit of $w$, choose $u$ uniformly, encode, and sample uniformly over shifts of $2nm$ and the reflected orbit, with the original probability of that orbit of $w$. This explicitly gives stationarity and reflection symmetry. Uniform $z$ on exceptional orbits has those symmetries as well.

### What one arm can decode

A run of $m+n=2n+1$ successive signs of $y$ suffices to obtain $n$ successive $w_t=y_t y_{t-m}$ values. Periodicity gives all of $w$. With $w$ known, recurrence (7) extends the observed stream both ways using any $m$ consecutive values. The reader can therefore choose the canonical coordinates, compute $g$, and recover the necklace of $z$. This needs a codebook, a representation of positions in the run and enough local working memory. It needs no knowledge of the unobserved input half.

When $P=-1$ the projection is uniquely specified. When $P=+1$ the reader knows the pair of possible projected words and can choose either representative. If all signs of $w$ in the queried block are positive, both representatives give the same answer there. Otherwise the two choices are equiprobable and exactly one block is right. Extend the candidate through the next half by multiplying by $w$ before reading a block that straddles a boundary. This accounts for the entire ambiguity in (13) on covered, asymmetric cases. It also allows recovery of the old block used in (14) from an earlier run, before deciding how to interpret a new test output.

The probability of a symmetry of $w$ is bounded by

$$
 b_n=\min\{1,(3n-1)2^{-n/2}\}.
\tag{15}
$$

A nonidentity rotation leaves at most $n/2$ independent signs, giving $(n-1)2^{-n/2}$ by a union bound. A reflection fixes at most two positions individually. The rest come in pairs, giving at most $n/2+1$ freely chosen signs. Sum over $n$ reflections. The excluded indices also form a cyclic interval. An $r$-block hits it on at most $(n-k+r-1)/n$ of the starting positions, capped at one. Reflection preserves that count. Giving up the entire score on those cases yields an attainable lower bound

$$
p_r\ \ge\ \frac34+2^{-(r+2)}-\frac{n-k+r-1}{n}-b_n .
\tag{16}
$$

For $r=1$ guess fairly on uncovered or exceptional cases. The two losses can then be halved. At $n=10{,}000$, $k=9{,}987$.

| Best achievable score with a designed stationary law | Guaranteed attainable | Upper bound for any stationary law with the specified input |
|---|---:|---:|
| One sign on the delayed arm, read directly | 50.28209% | 50.28210% |
| One event with a long local run | 87.4349% | 87.5000% |
| Two consecutive events in order with a long local run | 81.1099% | 81.2500% |

The best ensemble for a direct sign and the archive construction need not coincide. The lower bounds allow prearranged information about $u$ in a distant arm. This is a test of how much the most favorable rival could explain. It is **not** a derivation of that arrangement from independent inputs. The code uses $O(n)$ observed signs and a potentially expensive common decoding convention. An individual sign stays binary.

## 8. Which way is the past?

For signs even under reversal, the reflected streams of the local involution are

$$
 x^R_t=x_{n-t},\qquad y^R_t=y_{-t-m},\qquad w^R_t=w_{-t}.
\tag{17}
$$

At the reflected encounter the incoming event is the earlier outgoing first-loop coordinate, and the emitted second sign is the earlier arriving one. Substitution in (7) verifies the equations. Direct agreement survives because $x_{n-t}y_{-t-m}=x_{-t}y_{-t}$. The matched family has the same distribution in reverse, and the optimized examples above can be made symmetric.

This gives three distinct conclusions about time.

- Report reliability can force an order of possible influence under the product premise. It cannot assign a sign to that order without further information.
- A reader can use a specified direction of circulation to read consecutive signs. On the matched paths the same material also contains the signs that will return. The chosen entry direction of a controlled input or a replacement operation is an additional physical asymmetry.
- In an equally weighted mixture of a history and its physical reverse, observing the oriented process without an external label cannot reveal which of the two sampling procedures was used. Their laws are identical. A particular history can have an internally recognizable pattern or direction, including the orientation convention in Section 7. That convention alone does not imply entropy production, memory accumulating on only one side, or a direction of experience.

### Overall comparison

| Direction | What the candidate explains conditionally | What an ordinary system of prepared signals still explains |
|---|---|---|
| Geometry and underlying structure | Accurate records constrain causal comparability. An integer change of path length can alter recoverability. | The directed connections, loops, lengths, units and carriers are inputs. No dimension or gravitational field follows. |
| Time and its arrow | Recurrent motion measures delays and orders a block. | The same statistics survive reversal. A common physical time orientation is missing. |
| Quantum observation and definite outcomes | Replacement works for classical labels in quantum systems with a product average. | Local measurement theory suffices. No unknown quantum state was duplicated and no outcome law derived. |
| Consciousness | There is a test of access that can be performed on nonliving devices. | No variable here tests awareness. |
| Self and memory | Two pieces of material can leave with accurate entries, later returning to be used again. | Persistent organization, self-maintenance and identity under replacement are assumed or absent. |
| Access to a larger structure | An entire stream can be compatible with opposite facts. The ambiguity is calculable. | A finite circulation model explains it without adding physical dimensions. |
| Agency and causation | Local replacement and changes of one input distinguish mechanisms that passive observation cannot. | Control of those changes and a stable agent able to perform them have not emerged. |
| Ontology | A rule on complete histories and an update on signs give the same observable predictions here. | Neither view selects the experienced world or supplies the reason for the ensemble (E7). |

**Verdict.** The claim that separating and recirculating carriers by themselves turn uncorrelated material into a redundant public history fails. The claim that reversible dynamics forbids physically separate, responsive copies also fails. Matched paths can do this repeatedly from a coordinated sector. The sector, the carriers and the delays must be explained together. The observed loss of reliability when return partners change is a prediction of (6) and (7). It is not a universal law of timing noise.

**Next decisive test (E5).** Instead of imposing the loops, let the trajectories and their return partners change in response to local encounters. Compare the frequency of true common records against the frequency at which the dynamics creates or repairs the correlations needed for them. Hold the supply of low-entropy material, the total traffic and the accessible history fixed. Count failed and reversed repairs. Can the same interaction choose which routes stay matched and which side of an encounter becomes independently knowable? A successful answer must survive an equally mobile rival with the event transfer disabled.

## 9. Evidence, prior work and ways to check the claims

[He, Sandomirskiy and Tamuz](../evidence/sources/U.md#u419) analyze the information independent signals can carry about one state. [Arieli and colleagues](../evidence/sources/U.md#u420) characterize feasibility of joint beliefs for a binary state. They are the closest conceptual comparisons for Sections 2 and 3. We use binary decision accuracy, prove the displayed replacement and correlation inequalities directly and make no priority claim for the threshold in isolation. The causal test draws on [Pollock and colleagues](../evidence/sources/F.md#f15) and [Cotler and colleagues](../evidence/sources/F.md#f27). Mixed recording environments have been studied by [Zwolak, Quan and Zurek](../evidence/sources/U.md#u126).

[Margolus](../evidence/sources/U.md#u130) gives physical context for reversible computation by collision and transport. The bound in (11) uses the random access argument of [Nayak](../evidence/sources/U.md#u135). The new step here is the reduction from stationarity under returns to a common message for all phases. [Adamson](../evidence/sources/U.md#u421) treats binary words under cyclic shifts and relabelling. We only need a counting argument. The proposed contribution is the combination of an operational replacement test with the exact return comparison, whole-history obstruction and near-attaining reflected construction. This targeted literature check cannot establish originality.

**Checks and evidence grades.** The probability arguments and circuit consequences are conditional E2 results. The local quantum extension uses established E3 measurement rules. The [program](../experiments/returning_carriers.py) and [saved results](../experiments/returning_carriers.json) cover all 16 local inputs, exact rational replacement probabilities, every active state for matched and delayed circuits at $n=2,4,6$, and encodings for asymmetric words at $n=8,10$. It tests both orientations and changed input values. The counts of decoded views use representative words and shifted views to check the construction. They are not samples from a physical experiment or estimates of the optimal large-system success rate.

The [separate verifier](../tools/verify.py) enumerates small biased error tables, follows a single carrier for every small event word, counts symmetries independently and checks the numerical bounds by a second evaluation. The printed large examples use finite formulas. The analytic inequalities supply the bounds. Numerical comparisons have internal checks only. These calculations address definitions, derivation, counterexamples and testable predictions through L7, with exact finite checks. No external replication, claim to priority or empirical validation follows.

**Limits of the physical comparison.** The permutations conserve the count of alternatives. They supply no Hamiltonian for the slots, cost of controlling clocks, real signal speed, relativistic dynamics, material binding law or mechanism that prepares the correlations. An actual test of (1) would need verified separation of all remaining reference systems, controlled replacement errors and independent calibration of the event. A test of (9) or (13) would need the specific closed return law and its input statistics. No such data were used.
