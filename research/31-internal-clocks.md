# Can clocks agree on a direction without sharing a history?

**Research note 31 · 28 December 2026 · v0.2.0-alpha.31**

[Figure](../figures/internal-clocks.svg) · [Calculation](../experiments/internal_clocks.py) · [Results](../experiments/internal_clocks.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

Imagine opening a clock with 400 hands. Most are going the same way. Pick two disjoint groups of 15. Each group can tell you which of two extreme configurations the clock visited last. They are both right **99.9990%** of the time. Now ask which configuration the clock will visit next. They are both right **just as often**.

How much else do they remember? Give each group half the entire machine and tell both the direction of the majority. For any past yes-or-no question that remains evenly balanced given that direction, their chance of **both** getting it right is below **66.89%**. For one question about the order of actual internal events, even the entire visible machine scores only **50%**.

These are results for a specified mathematical model. They distinguish four tasks that a theory of our universe would have to connect. Material must organize into separate bodies. Bodies must establish a usable relative direction. Events must leave multiple readable traces. Those traces must distinguish a shared past from an equally predictable future.

![Turn direction, matched past and future accuracy, and the upper bound for a fresh bit](../figures/internal-clocks.svg)

## 1. A proposal for the universe and a way it could fail · E6

**Conjecture. A common time direction is a collective state of matter. The same reversible encounters that sustain that state make and renew the records by which its inhabitants recognize a past.**

Start with interchangeable degrees of freedom, reversible changes and an adjacency relation between configurations. There is no distinguished end of a history. A possible distance would depend on the number and cost of encounters needed to exert influence. Recurring, self-maintaining groups would supply material objects. Circulation within them would let one group order another's changes. A common orientation might emerge in either of two equally weighted sectors. The stronger proposal says that a sequence of independently variable facts would then become recoverable on the same side of many internal clocks.

In a quantum version alternative routes would need amplitudes and interference, with durable agreement on the recorded alternatives. Feedback on such records could support agency. Preserving that organization through replacement might support a continuing self. None of these proposals supplies a probability rule for definite outcomes, a reason for subjective experience, or an explanation for why this particular history is experienced. They are obligations of the conjecture.

**A failure that matters to the entire proposal.** If a single slowly changing variable explains both the apparent direction and all impressive agreement about events, the mechanism may give a common compass and almost no common history. A frozen variable, a replay or a time-reversed history could then account for the same evidence. Remove the external contact list used in [note 30](30-geometry-and-news.md). Count progress in actual turns. Test whether the order persists after all the moving signs have changed, whether two parts can read a new fact beyond that order, and whether swapping past and future changes their performance.

The calculation proceeds in two stages. We first put a restriction on an entire class of stationary reversible laws. Then we deliberately break one premise, giving collective motion its best chance in a model with unlimited range. We grant the readers a common sign convention and access to very large regions. Failure under those favourable conditions bears on the proposed explanation. Success would still require a derivation of the readers and their access.

## 2. How far can an equilibrium clock advance on its own turns? · E2

**Assumptions.** A finite irreducible Markov chain is stationary with law $\pi$. All its state variables are even under time reversal. Include any internal control variables needed for the Markov property. A transition from $x$ to $y$ carries a fixed mark $a\in\{-1,0,1\}$ for retreat, waiting or advance. Allow several marked ways to move between the same states. Require ordinary detailed balance including the marks,

$$
\pi(x)P(x,a,y)=\pi(y)P(y,-a,x).
\tag{1}
$$

The rate $\eta=\Pr_\pi(|a|=1)$ is positive. Sample a typical **active transition** in the stationary sequence, equivalently condition a nominated step on activity. Include it and continue through the $L$th active transition. This weights starting states by activity. Waiting for the first tick after a uniformly sampled date would give different weights. Let $T$ count all steps in the segment, including waits, and $J=\sum_{i=1}^T a_i$.

**Bound.** For $0<v\le1$, with natural logarithms and $0\ln0=0$,

$$
\begin{aligned}
\mathbb E e^{\lambda J}&\le(\cosh\lambda)^L,\qquad \lambda\in\mathbb R,\\
\Pr(|J|\ge vL)&\le 2e^{-L I(v)},\\
I(v)&=\tfrac12\big[(1+v)\ln(1+v)+(1-v)\ln(1-v)\big].
\end{aligned}
\tag{2}
$$

This controls a current even when the chain can wait arbitrarily long, return to a hub or choose which part moves next. A symmetric random walk around a cycle of at least three sites with independent fair turns attains the moment bound. At $v=1$ its probability of an uninterrupted run in either direction attains $2^{1-L}$.

**Proof.** For an allowed segment of length $t$ its probability is $\pi(x_0)\prod_i P(x_{i-1},a_i,x_i)/\eta$. The first and last steps are active and there are exactly $L$ active steps. These conditions are unchanged by reversing the segment and negating each reversed mark. Multiplying (1) along the segment gives equal probabilities in the two directions.

Let $m(x)=\mathbb E[a\mid x]$ for an ordinary, possibly inactive next step. For $|c|<1$ form

$$
F=(1+c a_1)\prod_{i=2}^{T}\frac{1+c a_i}{1+c m(x_{i-1})}.
$$

The first factor has mean one by the symmetry of the active flux. Each later ratio has conditional mean one before stopping. Stop first at the smaller of $T$ and an integer cutoff. The resulting nonnegative product has mean one. Recurrence gives $T<\infty$ almost surely, so Fatou's lemma gives $\mathbb E F\le1$. Repeat the construction on the reversed segment with parameter $-c$, obtaining $B$ with $\mathbb E B\le1$. Every interior state now contributes both signs of its drift in the denominators. Cauchy–Schwarz gives

$$
1\ge\mathbb E\sqrt{FB}
=\mathbb E\left[
\prod_{i=1}^{T}(1+c a_i)
\prod_{j=1}^{T-1}(1-c^2m(x_j)^2)^{-1/2}
\right]\ge\mathbb E\prod_{i=1}^T(1+c a_i).
$$

At $c=\tanh\lambda$ the last product is $e^{\lambda J}/(\cosh\lambda)^L$. Apply Markov's inequality to each tail and optimize at $\tanh\lambda=v$, taking a limit at one. This proves (2).

**Where the bound stops.** Searching $M$ specified windows or score rules under a common sampling law costs at most a factor $M$ by a union bound when each satisfies (2). Reporting only a fraction $f$ of trials can further inflate a probability by $1/f$. A changing rule designed after the path is known needs its own accounting. A two-state oscillator can alternate with perfect regularity. Counting both directions as positive requires a separate register and violates the antisymmetry in (1). Growth of distance from a retrospectively selected origin is a different score too. Equation (2) concerns signed progress, with no general restriction on unsigned activity, computation or clock precision.

**Quantum check · E3.** Suppose a closed interval of evolution with a time-independent real symmetric Hamiltonian $H$ is followed each time by a complete rank-one projective measurement in that real basis. The Born transition matrix $P_{xy}=|\langle y|e^{-iH\tau/\hbar}|x\rangle|^2$ is symmetric by transposition. Within an irreducible component at uniform stationarity, fixed antisymmetric marks obey (2). This argument supplies both the measurement times and the Born rule. It gives no classical path law for an unmeasured superposition. An inertial degree of freedom that changes sign under reversal also falls outside (1).

## 3. Give the universe internal velocities · E2

Take even $N$ interchangeable hands with positions $q_i\in\mathbb Z_K$ and signs $s_i\in\{-1,+1\}$. Let $K=5$ unless specified, with $K\ge3$ so the two steps are distinguishable. The sign plays the role of a velocity. Write $M=\sum_i s_i$, $k=(M+N)/2$ and $\Theta(q,s)=(q,-s)$. At each attempt choose a hand uniformly and one of two actions with equal probability.

- **Turn.** Replace $q_i$ by $q_i+s_i$ modulo $K$. Count one signed turn.
- **Refresh.** Keep the positions and redraw the chosen sign, with probability $\sigma(2\beta(M-s_i)/N)$ of a positive sign, where $\sigma(t)=1/(1+e^{-t})$.

This is one time-homogeneous law with no prescribed contact list or preferred sign. It assumes an elementary succession of attempts, a common cyclic convention, a decomposition into hands, a random choice mechanism and a dimensionless alignment strength $\beta\ge0$. No physical second or propagation speed is assigned. Every sign can affect every refresh. There is no ambient metric and no demonstration that genuinely distant objects can influence one another this way.

The stationary law, with $Z_N$ summing the sign weights, is

$$
\mu(q,s)=\frac{1}{K^N Z_N}\exp\left(\frac{\beta M^2}{2N}\right),
\qquad
\pi_k=\Pr(k)=\frac{\binom Nk e^{\beta(2k-N)^2/(2N)}}{Z_N}.
\tag{3}
$$

A refresh uses exactly the conditional Gibbs law in (3). Each specified turn is a permutation of equal-weight states. For a labelled action $a$ taking $x$ to $y$, the reverse action $a^*$ takes $\Theta y$ to $\Theta x$ with

$$
\mu(x)p_{x,a}=\mu(\Theta y)p_{\Theta y,a^*}.
\tag{4}
$$

A reversed turn advances according to the negated sign. A reversed refresh swaps and negates its old and new signs. At finite $\beta$ the chain is irreducible and the two orientations have equal weight. Formula (4) is weaker than (1) for a signed position current. In the proof above the backward drift at the reflected state now changes sign, so the useful product of denominators is lost.

**An invertible realization.** To see exactly what the random choices cost, append two uniform independent coordinates $u,w\in[0,1)$. Partition the unit interval at each $x$ into action intervals with left endpoints $b_{x,a}$ and lengths $p_{x,a}$. Let $u$ select an action. With stars denoting the reverse interval at $\Theta y$, apply

$$
(x,u,w)\longmapsto
\left(y,\frac{u-b_{x,a}}{p_{x,a}}, b^*+p^* w\right).
\tag{5}
$$

Swapping $u,w$ and applying $\Theta$ before and after the map gives its inverse. Within a branch the Jacobian is $p^*/p_{x,a}=\mu(x)/\mu(y)$. The product of (3) and uniform area is invariant. The new first coordinate is uniform given the branch, yielding the stated stochastic law when the coordinates are ignored. No initially blank tape is necessary. The two real coordinates have unbounded precision. The site and action type alone have $t\log_2(2N)$ bits of entropy over $t$ independent attempts. A finite deterministic seed cannot supply this distribution indefinitely. An arbitrarily long finite replay can mimic a finite test if charged for the stored choices. This construction offers a reversible representation of probability, with no derivation of a physical heat bath or a Hamiltonian conserving energy.

**Can a one-time observation distinguish motion?** Sampling (3) once and freezing the configuration has exactly the same snapshot law. Alternatively replace each turn by an independent fair positive or negative step while retaining the sign dynamics. The full law of the sign histories and every one-time reading remains the same. All signed progress now obeys (2). A dynamical test reads the product of the sign immediately before a turn and its signed displacement. The mean is one in the coupled law and zero under this modification. Reading it requires a two-time comparison. In both models the phases at a cut are independent uniform variables. Directional motion supplies neither aligned dial positions nor a counter recording how many revolutions have passed.

## 4. Shared motion through changes of every sign · E2 and E4

Choose two fixed halves $A,B$ before looking at any history. Start at a typical turn in (3). Measure each half's signed sum divided by its own number of turns. The following joint test was chosen before calculating the scores. Set $N=400$, $\beta=1.5$, $L=400{,}000$. Require at least $L/3$ turns in each half, rates in the same direction of magnitude at least $v=1/4$, and **every sign to have flipped at least once** between the first and last turns. The last condition concerns internal state changes. It does not replace any hand.

**Result.** The joint probability exceeds **0.999999347**. In an all-even equilibrium satisfying (1), the two rate requirements alone imply $|J|\ge L/4$ and have probability below $10^{-5486}$ for the combined current. Reversibility by itself therefore does not forbid long, aligned, signed motion. Which variables reverse matters.

**Derivation.** Let $b=N/2$ and let $u=0.4$ be a floor for each half's mean sign times the global majority sign at a turn. Count ties as failures. The probability that either half fails this test at one turn is at most

$$
D=4\sum_{k=b}^N\pi_k
\sum_{j\le(1+u)b/2}\frac{\binom{k}{j}\binom{N-k}{b-j}}{\binom{N}{b}}.
\tag{6}
$$

The factors count both halves and both orientations. Binomial coefficients outside their range are zero. Conditional on the sequence of action types, (3) holds at every step. The number of refreshes between successive turns has mass $2^{-r-1}$ for $r\ge0$, with mean one. Changing the majority across turns requires a visit to $k=b$ at a refresh unless the first turn is already tied. This gives the first two terms in the loss bound below.

A specified sign flips on any refresh with conditional probability at least $p_0/N$, where $p_0=\sigma(-2\beta(N-1)/N)$. Average $(1-p_0/N)^r$ over each waiting interval and take a union over hands. Turn counts have a fair binomial split. For the last cost, expose the two group labels of successive turns in advance, leaving the site within each group uniform. Stop scoring increments at the first breach of the floor or change of the initial majority, before drawing that turn's site. Up to that stopping time the mean displacement along the initial sign is at least $u$. One can replace subsequent increments by the constant $u$ for the concentration calculation. This avoids conditioning on future survival. For $n$ turns in one group the bounded-increment lower tail is at most $e^{-n(u-v)^2/2}$ by the conditional Hoeffding bound on $[-1,1]$. Thus

$$
\begin{aligned}
\Pr(\text{failure})\le{}&
 LD+(L-1)\pi_b+N(1+p_0/N)^{1-L}\\
 &+2e^{-L/18}+2e^{-L(u-v)^2/6}.
\end{aligned}
\tag{7}
$$

The first term is about $6.52205\times10^{-7}$, the next two are below $6.1\times10^{-17}$ and $7.3\times10^{-19}$. The [integer checks](../tools/verify.py) enclose the combined loss below $6.53\times10^{-7}$. No trajectory was selected for its direction. At fixed finite size the process eventually changes sides. There is no nonzero stationary mean signed current.

**Could the halves themselves be emergent bodies?** A restriction follows from symmetry. Suppose a rule acting only on the visible snapshot partitions the hands into disjoint bodies, respects every relabelling of the hands and uses no extra tags. It may leave some hands as singletons. If a body with at least two members contains one hand of a given type $(q,s)$ and omits another identical hand, swapping these two produces an overlapping, distinct body in the same partition. This is impossible. Hence each such body contains the complete type class of every member.

For fixed $K$ and finite $\beta$, the probability of finding any such body of size between two and a fixed constant tends to zero. For each type the probability of that type at a specified site conditional on all other sites is at least $\sigma(-2\beta)/K$. The same bound holds when revealing sites successively, by averaging over the remaining sites. Coupling each reveal to a uniform variable bounds the count below by a binomial with that success probability. Apply a union bound over the $2K$ types. This argument leaves macroscopic classes, extra relational bonds, histories and randomized partitions open. It explains why choosing two disjoint samples gives no proof that separate bounded objects form.

## 5. The previous event and the next event · E2

We now allow the machine to define its own events. At refresh epochs use the two outer bands $k\le a$ and $k\ge N-a$, where $a$ is the first lower quantile reaching probability $1/4$ under (3). The cases tabulated have $a<N/2$. Call the two bands lower and upper. The target $Y_-$ is the band visited most recently and $Y_+$ is the band reached next. A present visit counts in both directions. We give interior results separately. Thresholds are functions of the ensemble chosen for comparison. No message or list of target times is inserted. These coarse events can repeat for a very long time.

Write $p_k$ and $d_k$ for an increase and a decrease in the number of positive hands per refresh. Counting choices and using the conditional law gives

$$
p_k=\frac{N-k}{N}\sigma\left(\frac{2\beta(2k-N+1)}{N}\right),
\qquad d_k=p_{N-k}.
$$

**Exact symmetry of the two inferences.** In the projected sign process the forward and reverse refresh laws coincide by ordinary detailed balance. Turns leave signs alone. Even when the present positions are known, they give no information on the sign path, since adding any prescribed offset to an independent uniform position preserves uniformity. Thus at a stationary cut, for each visible state $x=(q,s)$,

$$
\Pr(Y_-=\text{upper}\mid x)
=\Pr(Y_+=\text{upper}\mid x)=h_k.
\tag{8}
$$

Past and future labels are independent conditional on the present state. This is an equality for these sign events in a process whose position current violates (1). It need not hold for events defined using position and velocity together. Conditioning on an observed majority and reflecting all signs preserves the equality with the bands relabelled.

Define $r_i=1/(\pi_i p_i)$ and $R=\sum_{i=a}^{N-a-1}r_i$. The hitting probability $h$ is zero on the lower band, one on the upper and, in between,

$$
h_k=\frac{1}{R}\sum_{i=a}^{k-1}r_i,\qquad
\Phi=\frac{2}{R}.
\tag{9}
$$

Indeed $p_i(h_{i+1}-h_i)=d_i(h_i-h_{i-1})$. Multiplying by $\pi_i$ makes the flux constant by detailed balance. The boundary difference normalizes it to $1/R$. Each completed passage from lower to upper has a unique final departure from $a$ before reaching the upper band. The stationary frequency of such departures is $\pi_a p_a h_{a+1}=1/R$. Reflection doubles this to give the frequency $\Phi$ of changes of $Y_-$ per refresh. The mean interval **between changes**, measured from a typical change, is $1/(N\Phi)$ sweeps, with a sweep defined as $N$ refreshes. The residual wait seen at an arbitrary date may differ. The entropy rate of the label stream is at most $h_2(\Phi)$ bits per refresh, since a first label and the sequence of binary change indicators specify it and entropy is subadditive. Here $h_2$ denotes binary entropy.

**Which measurements appear to be memories?** Encode upper as $+1$ and lower as $-1$. The average turn measured along the last label and the probability $A_1$ that one sign gets that label right satisfy

$$
\nu_N=\sum_k\pi_k\frac{2k-N}{N}(2h_k-1)=2A_1-1.
\tag{10}
$$

By (8) the same identity holds with the next label. The smallest error for either label from the whole visible machine is $\sum_k\pi_k\min(h_k,1-h_k)$. Their probability of differing is $2\sum_k\pi_k h_k(1-h_k)$. At $k=N/2$ no reader beats chance on either label. At $N=400,\beta=1.5$ the lower threshold is 28, with band mass 0.25413. Even considering only cuts strictly between the two bands, the best error is about $1.98\times10^{-20}$. The two labels disagree at about $1.82\times10^{-20}$ of all cuts. Near-perfect symmetric inference survives removing all present visits.

For the two groups of 15 in the opening example take a majority vote separately in each group. Given $k$, the probability of $i,j$ positive signs in the groups is

$$
\frac{\binom{15}i\binom{15}j\binom{N-30}{k-i-j}}{\binom Nk}.
$$

Sum over $i,j\ge8$, multiply by $\pi_k h_k$, sum over $k$ and double by reflection. This yields the probability that both votes are correct for **either** question. Disjoint supports allow separate readings. Statistical independence is a further question.

| $N$ | $\beta$ | $a$ | Mean signed turn along last band | Both groups correct on last, or on next | Mean sweeps between changes |
|---:|---:|---:|---:|---:|---:|
| 400 | 0 | 193 | 0.03671 | 30.7954% | 1.907 |
| 400 | 1 | 162 | 0.18713 | 57.8749% | 58.77 |
| 40 | 1.5 | 3 | 0.82063 | 99.2044% | 1,284 |
| 100 | 1.5 | 7 | 0.84820 | 99.9901% | $1.1931\times10^6$ |
| 200 | 1.5 | 14 | 0.85370 | 99.9980% | $1.1773\times10^{11}$ |
| 400 | 1.5 | 28 | 0.85619 | 99.9990% | $1.1820\times10^{21}$ |
| 800 | 1.5 | 57 | 0.85739 | 99.9993% | $1.2078\times10^{41}$ |

Without alignment ($\beta=0$) two independent votes need not reach 50% **joint** accuracy. For two independent fair guesses the joint benchmark is 25%. The event thresholds move across rows. The statements comparing past with future hold for any fixed pair of disjoint bands.

**A relation between speed and renewal.** For fixed $\beta>1$, write $m_*>0$ for the solution of $m_*=\tanh(\beta m_*)$. With $N$ tending to infinity through even sizes,

$$
\nu_N\longrightarrow m_*,
\qquad
-\frac{\ln\Phi}{N}\longrightarrow
\Delta=\tfrac12 m_*\operatorname{atanh}m_*-I(m_*)
=\frac{m_*^4}{12}+O(m_*^6).
\tag{11}
$$

To prove this let $m=2k/N-1$ and $g(m)=\beta m^2/2-I(m)$. Stirling's formula gives $\ln\pi_k=N(g(m)-\max g)+O(\ln N)$ uniformly, including endpoints by the binomial entropy bounds. Since $\operatorname{atanh}(m)/m$ increases from one to infinity on $(0,1)$, the two maxima are at $\pm m_*$, and the minimum between them is at zero. Hence the two quartile boundaries converge in magnetization to the two maxima. In (9) the factors $p_i$ stay bounded away from zero on this interval for fixed $\beta$. One central resistance is $e^{N\Delta+o(N)}$ and at most $N$ terms have at most this exponential scale. The normalized resistances concentrate near zero magnetization. Thus $h_k$ tends to one near the positive peak and zero near the negative peak. Substitution in (10) proves the velocity limit. The expansion follows by integrating $I'(m)=\operatorname{atanh}m$. For $\beta\le1$ the sole maximum is zero, so $|\nu_N|\le\mathbb E|M|/N\to0$. The positive-barrier argument assumes fixed $\beta>1$ and is not uniform in a critical window.

Here a shared direction of finite strength makes the very event most accurately read by the clocks exponentially slow to change. At the 400-hand operating point the label stream has at most $1.70\times10^{-22}$ bits of entropy per refresh. This says nothing yet about the many other events in the machine.

## 6. Can any other event leave two good records? · E2 and E4

Give reader A every present position and sign in one fixed half and reader B everything in the other. Give both the sign $Z$ of the present majority, using an independent fair coin on ties. They can each search their half, process it arbitrarily and use private randomness. Both must answer at the cut without communication. No previous observations or external diaries are included. The variables $u,w$ of (5) are outside the visible machine. The dependence bound below also holds if one independent coordinate is assigned to each half. Access to the complete deterministic state can change the single-reader inference in (8).

Call a past bit $S$ **fresh relative to the sign** when $\Pr(S=1\mid Z=z)=1/2$ for both signs. This is a test of additional content. It does not require independence from the readers, assume that the bit has just been created, or guarantee that the event is unpredictable from other past data. The previous band fails this test.

**Two-reader bound.** For $z=+$ define $\delta$ as the total variation distance between the conditional joint law of the halves and the product of its conditional marginals. The negative sign gives the same distance by reflection. Then for **every** such bit and every pair of permitted rules,

$$
\Pr(\widehat S_A=\widehat S_B=S)\le 2-\sqrt2+\delta .
\tag{12}
$$

To see this, work at fixed $z$. Let $p,q$ be the two marginal probabilities of answering one. The success contributed by each bit value cannot exceed either its probability $1/2$ or the mass of the corresponding equal answers. Replacing the two equal-answer masses by those under the product law costs at most $\delta$ in total, since the two sets are disjoint and only positive increases matter. Thus the upper bound is

$$
\min(1/2,pq)+\min(1/2,(1-p)(1-q))+\delta .
$$

The two square roots of the products sum to at most one by Cauchy–Schwarz. On the line $x+y=1$ the sum of the two capped squares is largest at $x=1/\sqrt2$ or $y=1/\sqrt2$ by convexity between the caps and monotonicity outside them. This gives (12). If the conditional bit probabilities deviate from one half by at most $\epsilon$, add at most $\epsilon$. The bound holds even if a clever encoding spreads each answer across its entire half.

**Computing the dependence without discarding hidden correlations.** Conditional on the two counts $i,j$, all words in each half are equiprobable and the halves are independent. Positions add only independent noise. With $b=N/2$ the exact conditional table is

$$
P_{ij}=\binom bi\binom bj
\frac{\pi_{i+j}}{\binom N{i+j}}
\left(\mathbf1_{i+j\ge b}+\mathbf1_{i+j>b}\right),
\qquad P_i=\sum_jP_{ij}.
\tag{13}
$$

Consequently $\delta=\tfrac12\sum_{ij}|P_{ij}-P_iP_j|$ even for the **complete** half states. At $N=400,\beta=1.5$ we find $\delta\simeq0.08309476$. Integer enclosures give $\delta<0.083095$, so (12) gives **less than 0.6689**. The two groups of 15 cannot be made into two independent archives by adding the rest of the machine to their reach. Equation (12) is an upper bound. It does not claim that a physical event and two readers attain it.

**A real ordering question inside the model.** At a stationary cut, which half made the more recent turn? Equivalently, compare the last A turn with the last B turn. Given any finite past sequence of sites and action types the present visible state has exactly (3), because each specified component kernel preserves it. The last turn lies at finite lookback almost surely. Its site is uniform and independent of the visible state by summing over that lookback. Thus this common, internally generated order bit is perfectly balanced even given the **whole** present visible machine. Its best success probability is $1/2$, attainable jointly by constant answers. Aligning every sign more strongly cannot improve it. A phase dial that moves on each turn retains no usable evidence for this order under stationary uniform phases.

### A limit for growing histories

Suppose $S$ now ranges over $2^r$ possible words and the whole-word errors on the two sides are $e_A,e_B$. Entropies in this paragraph are in bits. The chain rule and Fano's inequality give

$$
\begin{aligned}
H(S\mid Z)
&\le I(A;B\mid Z)+H(S\mid A,Z)+H(S\mid B,Z)\\
&\le I(A;B\mid Z)+h_2(e_A)+h_2(e_B)+(e_A+e_B)r .
\end{aligned}
\tag{14}
$$

For the first line, use $I(S;A\mid Z)\le I(S,B;A\mid Z)$ and bound $I(S;A\mid B,Z)$ by $H(S\mid B,Z)$. For the second line encode each error flag and, on error, the true word. At the 400-hand point, (13) gives $I(A;B\mid Z)\simeq0.04786$ bits. The total shared information even without disclosing $Z$ is at most $1+I(A;B\mid Z)$ bits by the chain rule. A long repeated sentence need have very little entropy. The restriction concerns many independently variable facts.

For every $\beta$ the mutual information in (14) is bounded by $\log_2(b+1)$ using the counts in (13). For any **fixed** $\beta>1$ it stays bounded even as both halves grow. Here is a derivation of the stronger statement. Use natural units for relative entropy and let $Q$ be the product law of signs of mean $m_*$, with the same uniform phases. At $Z=+$, relative entropy to $Q$ equals the mutual information in nats plus the two nonnegative marginal divergences. Write $\rho=1-\beta(1-m_*^2)>0$. Completing the square in $\ln(\mu(\cdot\mid Z=+)/Q)$ gives

$$
\begin{aligned}
D(\mu_+\Vert Q)
={}&(1-\pi_b)\ln2-\ln Z_N+N(\ln2+\Delta)\\
&+\frac{\beta}{2N}\mathbb E_+[(M-Nm_*)^2]\\
\longrightarrow{}&\tfrac12\left[\ln\rho+(1-\rho)/\rho\right].
\end{aligned}
\tag{15}
$$

The tie term arises because sign conditioning doubles weights strictly on one side and leaves the tie weight unchanged. To verify the limit, in a fixed neighbourhood of either peak Stirling gives the weight at $m$ as $\sqrt{2/[\pi N(1-m^2)]}\exp[N(\ln2+g(m))]\big(1+O(1/N)\big)$. Here $\pi$ in the square root is the circle constant. The curvature at the positive peak is $g''(m_*)=-\rho/(1-m_*^2)$. In $t=\sqrt N(m-m_*)$ the mesh is $2/\sqrt N$. The quadratic expansion gives a Gaussian integral, with a dominating constant times $(1+t^2)e^{-c t^2}$ for some $c>0$ by negative curvature on a small neighbourhood. Outside the two neighbourhoods the weight is exponentially smaller even after multiplying by $N^2$. Thus $Z_N\sim 2e^{N(\ln2+\Delta)}/\sqrt\rho$ and the last expectation divided by $N$ tends to $(1-m_*^2)/\rho$. This proves (15) and the bounded information claim after conversion by $\ln2$.

If the word is uniform conditional on the sign and both error rates are at most a fixed $e<1/2$, (14) requires $(1-2e)r\le I(A;B\mid Z)+2h_2(e)$. An unlimited number of hands can maintain a strong collective orientation with only a bounded capacity for independently retrievable common words at a single cut. Growing external memories, signalling between readers, choosing the split using both answers or additional bonds between particular hands change the problem. This extends the question in [note 27](27-common-history.md) to a model where every site interacts with every other site.

## 7. Try to rescue the proposal · E2, E4 and E5

### Allow far more changes

The slow rate in (11) could be an artefact of refreshing only one sign at a time. After seeing the result we tested an extra mechanism. With probability $\epsilon=0.01$ **replace** a refresh by a simultaneous inversion of all signs. This preserves $M^2$, the law (3) and reversal symmetry. It is an explicitly nonlocal operation. From either outer band it makes an immediate switch. If $w$ is the probability in one band, the new switch rate is at least $2w\epsilon$. At the main operating point this gives a mean interval below **0.492 sweeps**, down from roughly $1.18\times10^{21}$. The exponent in (11) therefore depends on the dynamical rule.

What happens to the direction? Write $P$ for the ordinary single-site sign refresh kernel and $F$ for global inversion. On functions odd under inversion, $P'=(1-\epsilon)P+\epsilon F$ has eigenvalues at most $1-2\epsilon$, since $P$ is self-adjoint, commutes with $F$ and has norm at most one. At turn epochs the sign kernel is

$$
G=\sum_{j\ge0}2^{-j-1}(P')^j=(2\,\mathrm{Id}-P')^{-1}.
$$

Its odd eigenvalues are positive and at most $1/(1+2\epsilon)$. For turns $\ell$ apart the signed covariance is $\langle M/N,G^\ell M/N\rangle_\pi$ for $\ell\ge1$, because each turn samples a uniform hand independently of the signs and leaves them unchanged. Here the inner product uses the equilibrium sign law. Summing the geometric bound on covariances and including the diagonal gives

$$
\mathbb E J^2\le L(1+1/\epsilon),\qquad
\Pr(|J|\ge L/4)\le\frac{16(1+1/\epsilon)}{L}=0.00404
\tag{16}
$$

at the specified $L,\epsilon$. Equation (13) is unchanged, so the same fresh-bit limit applies. Faster switches can defeat the inference of slow renewal from static order. In this repair they also destroy reliable persistent motion, while adding no capacity to the two archives.

### Start completely disordered

One might worry that equilibrium already supplies order. Start instead with all sign words equally likely and retain the same heat bath with $\beta=1.5$. For the first visit to either band, let $t_i$ be the mean number of refreshes starting at $k=i$, with $t_a=0$ and reflection about $b$. First-step conditioning gives, for $z_i=t_i-t_{i-1}$,

$$
z_b=\frac{1}{2p_b},\qquad z_i=\frac{1+p_i z_{i+1}}{d_i}\quad(a<i<b).
$$

Sum these differences, reflect, set times to zero inside the bands and average against $\binom Ni/2^N$. At 400 hands the mean first visit takes **11.085 sweeps**. The large waiting time in Section 5 concerns repeated changes in equilibrium. The two tests answer different questions.

A uniform preparation maximizes the sign entropy under unweighted counting. It is far from the equilibrium selected by this interaction. Since $\mathbb E_{\rm uniform}M^2=N$,

$$
D(U\Vert\mu)=\ln Z_N-N\ln2-\beta/2\simeq46.27\ \text{nats}.
$$

Here $U$ includes uniform phases. For a canonical heat bath at physical temperature $T_{\rm bath}$ the excess free energy is $k_{\rm B}T_{\rm bath}D(U\Vert\mu)$ for the same energy function. This is a conditional thermodynamic interpretation. The model supplies the bath, the choice of preparation time and the interaction. First entry from a quench is evidence that order can form under those assumptions. It cannot explain the origin of the quench.

### Remove the mechanism entirely

A stationary sign sample with frozen hands reproduces all one-cut statistics. A random walk independent of the signs additionally reproduces all sign histories, including the matched last and next accuracies. A controller repeating a stored sequence can reproduce signed comparisons over a finite window. To test a simple replay, change one selected velocity immediately before its nominated turn, keeping the stored program fixed. A coupled turn changes displacement by two steps in magnitude on the lifted cycle, while a program insensitive to this intervention repeats its displacement. With an unknown causal program allowed to respond to every test this distinction can vanish. A full distribution over complete histories, including intervention responses, can remain observationally equivalent. Neither ontology wins by relabelling the same probabilities.

## 8. Evidence, precedents and ways to overturn the result

**Prior work.** Autonomous clock models already distinguish an oscillator from a counter [T45](../evidence/sources/T.md#t45). Odd variables in stochastic time reversal [U297](../evidence/sources/U.md#u297) and the inertial clock counterexample [U298](../evidence/sources/U.md#u298) motivate checking the parity assumption. Bounds for the time to reach a prescribed current [U299](../evidence/sources/U.md#u299) ask a different question from (2), which fixes the number of active steps. The proof uses standard nonnegative martingale methods [T56](../evidence/sources/T.md#t56) on a path and its reverse. The reversible extension in (5) belongs to the tradition of multibaker maps [U208](../evidence/sources/U.md#u208).

Long-lived order in the Curie–Weiss model is established [U289](../evidence/sources/U.md#u289), [U300](../evidence/sources/U.md#u300). The transition between small and extensive samples is studied in [U301](../evidence/sources/U.md#u301). Last and next hitting probabilities and the rate of passage are standard objects in transition path theory [U302](../evidence/sources/U.md#u302). Memory and the direction of inference have been studied under several definitions of a memory system [U137](../evidence/sources/U.md#u137). Equation (14) uses standard information inequalities [U179](../evidence/sources/U.md#u179).

**Contribution within this project.** We derive a signed bound on the clock's own active steps, construct an explicit parity-sensitive counterexample with a finite turnover test, compare the speed and renewal exponent for the same events, and bound joint answers for arbitrary other fair bits after conditioning on the common direction. These connect a clock's mechanism with a restriction on what its material can record. We make no claim of priority over all earlier work.

**Reproduction · E4.** The [program](../experiments/internal_clocks.py) requires only the Python standard library. Run it with assertions enabled and compare the output with the [saved table](../experiments/internal_clocks.json). The [replay](../tools/replay.py) does this in a separate working directory. These calculations use finite sums and recurrences. They have no sampling uncertainty and no fitted observations.

- For (2) the finite test uses a four-state complete graph with symmetric edge weights $1,2,3,4,5,7$ in lexicographic order. Try all $3^6-1=728$ nonempty ways to mark each edge in one orientation, the other or inactive. Start from active edge flux. Eliminate arbitrary waits by solving the next-active-transition equations with exact fractions. Check reversal, normalization and the two product inequalities at $c=1/2$ and $c=1$ through six active steps. The general proof is separate.
- For (3) to (16) compute all combinations of $N=40,100,200,400,800$ and $\beta=0,1,1.5$ for the equilibrium and band comparisons. The long motion test and collective inversion use the 400-hand operating point only. The 15-hand votes and the inversion repair are exploratory diagnostics. The table agrees to its displayed 13 significant digits at 55 and 85 decimal digits of working precision. These comparisons are numerical checks.
- The [verifier](../tools/verify.py) enumerates all 1,944 labelled branches for three hands with three positions, checks reverse weights and a round trip inside each branch of (5). It reconstructs the equilibrium by transition ratios, solves the hitting problem by first differences from the boundary, checks first entry by summing edge resistances against mass and recomputes the vote by counting all compatible words. It tests the main probabilities separately from the replay.
- For (7) and (12) the verifier also brackets $e^x$ for $0\le x\le300$ with integer arithmetic. At Taylor order 1,450 the omitted tail is smaller than the last retained term by a geometric bound. Horner evaluation rounds outwards in units of $10^{-48}$. The relative width of each needed weight is checked below $10^{-40}$. Normalizing the lower weights in (13) then costs at most $10^{-40}$ in total variation and their product marginals at most twice that. The tail in (2) at $v=1/4$ reduces to an integer comparison. These enclosures do not certify every decimal in the table.

**Adversarial review.**

| Perspective | Strong challenge | What would change the verdict |
|---|---|---|
| Mathematics · E2 | Waiting, search and an unknown initial drift could bias the clock test. Collective moves could erase the barrier. | A process meeting (1) and the stated sampling law that violates (2), or a local pair of rules beating (12) with a verified conditional bit law, would contradict a proof. Global flips already defeat a universal reading of (11). |
| Physics · E3 | An all-to-all thermal update can transmit dependence in one step, has no prescribed energy-conserving bath dynamics and lacks a relativistic causal structure. | A finite-range model must derive its speed, interactions and stable carriers and reproduce the comparison with a finite reservoir. The current model is unsuitable as a literal cosmology. |
| Observation · E1 and E5 | Static agreement could come from a slow variable, an external program or a conditioned choice of readers. | With the specified access and equilibrium, a repeatable excess of history over prediction for the band labels would falsify the model or its preparation. One would need independently logged visits, measured parity, blind cuts, error calibration and matched interventions. No such observations are reported. |
| Meaning · E7 | A hand moving clockwise, agreement about a sign, thermodynamic irreversibility and the experience of time are different propositions. | A theory of experience would have to predict a distinction left open by systems with the same motion, reports and memories. None follows from the inequalities. |

## 9. What this changes for a unified theory

| Direction | Comparison after the test |
|---|---|
| Underlying structure and dimension | Exchange symmetry allows order without a spatial grid. It also obstructs the identification of small separate bodies from a snapshot. [Changing bonds](29-loop-records.md) can support distinct carriers. Neither model derives ordinary space, three dimensions or stable matter. |
| Time and its direction | Ordinary balance sharply limits signed progress. Odd variables and a collective interaction support long common motion with no chosen sign. The same mechanism gives equal evidence about both temporal sides for the events tested. |
| Quantum measurement | Measured symmetric transitions can obey (2). Coherent alternatives need an additional account. The classical sign and its redundancy supply no Born rule, collapse law or explanation of a unique outcome. |
| Conscious experience | Readers here are mathematical decision rules. Even perfect agreement on a fact gives no criterion for experience. No new evidence favours a consciousness-dependent dynamics. |
| Self and memory | A direction can survive changes in every sign. The arms lack an independent repair mechanism and store very little additional common information. Continuity of a person would require a further argument. |
| Higher dimensions and observer access | Two hidden continuous coordinates suffice for a reversible realization with unlimited precision. Their availability changes inference. A bookkeeping dimension gives no evidence for extra spatial dimensions or an observer outside the universe. |
| Causation, agency and the future | Reversing one velocity tests causal coupling against a fixed replay. The controller performing that intervention is supplied. Prediction symmetry concerns these labels and does not settle free will or an open future. |
| Ontology | A stochastic law and a deterministic extension agree on all visible path distributions. Explaining why this history is realized requires additional physics or a selection principle with consequences. |

**Decision.** Reject collective direction alone as a sufficient foundation for a growing, redundantly readable past in this family. Retain collective motion as a possible ingredient. A stationary universe can contain long episodes of common motion without an imposed sign or a special low-entropy start. This result relies on specified velocity variables, a Gibbs measure and a comparison convention. It gives no reason for separate structures in our universe to remember the same events in one temporal direction.

**Next decisive test · E6.** Can reversible changes of the bonds themselves create persistent, bounded, interacting carriers whose motion orders encounters and whose internal relations record those encounters? Combine the fission test of [note 29](29-loop-records.md) with the autonomous motion test here. Withhold identity tags, a preferred split and any prepared blank registers. Count how often two structures form and survive before scoring their reports. At matched cuts change the relative order of two endogenous encounters while keeping the final collective sign and all conserved quantities fixed. Demand that each body recover the order after separating and replacing constituents. Test the reversed preparation and the next encounters under the same rule. Remove the bonds while matching the collective motion. A reproducible advantage for a growing sequence of facts after these controls would change the global assessment.
