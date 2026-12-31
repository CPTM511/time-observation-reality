# Can two objects tell that they share a past?

**Research note 42 · 31 December 2026 · v0.2.0-alpha.42**

[Figure](../figures/twin-origins.svg) · [Calculation](../experiments/twin_origins.py) · [Results](../experiments/twin_origins.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

Suppose two small objects meet. They are made of different parts, but each bears the same twelve marks in the same order. Could each have formed on its own? Did they witness one event together? Could the marks predict their next meeting as reliably as their last?

**A shared birth can be very credible once two objects match, even though almost every object in the world has lost its twin.** In one reversible model at an ordinary time, at least **98.12%** of matching pairs have a common birth. Fewer than **0.97%** of individual objects have a surviving twin. The contrast persists even when the rule that allows single births and deaths operates extremely slowly.

A second version lets almost every object keep a twin. It pays a substantial price in restrictions on the populations of different shapes. In this version we can certify a common sequence through replacement of every constituent. We can also predict a later reunion and a physical undoing of the sequence in reverse order. The same evidence supports two directions.

![Two ways of sampling an equilibrium of 126 units. The chance a matching pair has one origin and the chance a single object has a surviving twin are very different.](../figures/twin-origins.svg)

## 1. A candidate for the underlying law · E6

**Suppose the universe consists of reversible changes in the relations among interchangeable constituents. Perhaps the interaction that makes organized matter persist also creates the common past its inhabitants can use.** Start with possible contacts, compatible changes and weights on complete histories. No metric, designated source, observers or preferred end of time enter this conjecture. The number and duration of possible contacts might define geometry. Repeated internal changes might provide clocks. The alternatives that survive a change of material might constitute accessible information.

If one interaction leaves independently usable evidence in several regions, it could help explain public agreement on a measurement. Structures using these records to alter subsequent encounters could act. Sustained organization could give a physical basis for personal continuity. The proposal leaves open why outcomes obey quantum probabilities, why one outcome is experienced and why there is a subject.

**A way to defeat it.** The very processes that make common records convincing could force equally convincing evidence for a common future. The apparent agreement might also disappear when sampled from the perspective of one inhabitant. If even a very favourable mechanism fails either test, the stability of matter alone cannot do all the explanatory work.

[Note 40](40-oriented-memory.md) aligned directions without sending event contents. [Note 41](41-return-times.md) delivered common contents on prescribed routes. Here we remove both the external direction field and the prescribed paths. The working model has no spatial grid, permanent recorders or designated partners. We supply a stochastic time parameter, possible molecular shapes and an encounter law. It addresses formation and common origin. It does not establish spatial remoteness.

## 2. A prediction about the future of a verified record · E2

Sample at a stationary time. Choose a present report, such as a pair of objects with equal marks. Let $G$ denote acceptance of the report, $A$ the event that the **reported pair** has the claimed common history, and $B$ the physical time reverse of that history for the same pair. Include the rule for picking the report in the experiment. Require the sampling, present report and acceptance test to be invariant under physical reversal. One can include a random seed held fixed under reversal for a random present selection. Write $p=\Pr(A\mid G)>0$.

For a reversal-invariant law $\Pr(B\mid G)=p$. Without any Markov assumption,

$$
 \Pr(A\cap B\mid G)\ge \max(0,2p-1).
 \tag{1}
$$

Now suppose the complete present state $Z$ separates past and future probabilistically and all its variables are time-even. This holds for an ordinary stationary reversible Markov chain with its full state. Set $h(Z)=\Pr(A\mid Z)$ including the selection seed in $Z$. Reflection makes $\Pr(B\mid Z)=h(Z)$. Conditional independence and Jensen's inequality give

$$
 \boxed{\Pr(A\cap B\mid G)=\mathbb E[h^2\mid G]\ge p^2,\qquad
 \Pr(B\mid A,G)\ge p.}
 \tag{2}
$$

A report correct about the past 90% of the time predicts the corresponding future process in at least 90% of those verified cases. At most a quarter of accepted cases can have the claimed history on the past side alone because $h(1-h)\le1/4$. The lower bound in (2) is sharp at constant $h$. This is a version of the forward and backward hitting probability argument in [transition path theory](https://pmc.ncbi.nlm.nih.gov/articles/PMC1100744/) (U357).

There is an important exception. If physical reversal acts by $\Theta$ on the complete state, the product is $h(Z)h(\Theta Z)$ and

$$
 \Pr(A\cap B\mid G)=p^2+\operatorname{Var}(h\mid G)
 -\tfrac12\mathbb E[(h(Z)-h(\Theta Z))^2\mid G].
 \tag{3}
$$

For example, take a stationary deterministic walk around a four-state circle, advancing by one each tick. Reverse by $z\mapsto -z$ modulo four. Accept states 1 and 3 without distinguishing them. The previous state is zero in half the cases and the next state is zero in the other half. No case has both. Even observations can hide odd motion. Applying (2) to the visible record alone would be wrong.

A further distinction concerns identity. For a single object with mutually exclusive possible partners $i$, put $h_i(Z)=\Pr(A_i\mid Z)$. In the even Markov case the probability of the **same** partner on both sides is $\mathbb E[\sum_i h_i^2\mid G]$. The probability of any past partner is $\mathbb E[\sum_i h_i\mid G]$. Squaring this last number would allow two different partners. Below we track the same pair even when every constituent has changed.

## 3. How often can a reversible assembly preserve every step? · E2

We need a test that allows many microscopic ways of assembling a body. Suppose a finite continuous-time Markov chain obeys ordinary detailed balance. Partition its states into levels $0,\ldots,n+1$ with $n\ge1$. Changes can move one level or stay within a level. Level zero is unassembled and the last level is release. Each occupied interior component must eventually exit its level. Internal transitions, including arbitrarily many rearrangements, can have arbitrary finite rates. The level process need not be Markov.

Let $J_0,J_n>0$ be the stationary rates of upward crossings of the first and last interfaces. The downward rates separately equal them. Let $J$ count passages per unit time from 0 to $n+1$ that never step down after entry. Reversal gives the same rate of strict descending passages. Each milestone is a physical act whose undoing loses that step's causal history. If a different store preserves it, a less restrictive test is needed.

**Claim.** The successful fraction of entries and the successful fraction of releases obey

$$
 \boxed{\left(\frac{J}{J_0}\right)^{1/n}
       +\left(\frac{J}{J_n}\right)^{1/n}\le 1 .}
 \tag{4}
$$

With equal endpoint traffic this gives at most $2^{-n}$ of releases with the full uninterrupted origin. A line with equal conductances attains it. More generally a single state at each level with constant upward exit probability $p$ attains equality with fractions $p^n,(1-p)^n$ by choosing successive interface conductances in ratio $p/(1-p)$. A high fraction of good releases is possible at the cost of many failed entries.

### Proof with unresolved internal motion

In level $i$ kill the process on leaving the level. Let $P_s(x,z)$ denote its substochastic transition probability after time $s$, and $r(y,b)$ the rate of an outward edge $b$ from $y$ to a neighbouring level. The bridge from entrance state $x$ to the next crossing includes a random time $2s$ spent in the level, a midpoint $z$ and final state $y$ just before the crossing. Its probability element is

$$
  2 P_s(x,z) P_s(z,y) r(y,b)\,ds .
$$

This follows by splitting the killed semigroup in half and changing the duration variable. Define $D(s,z)=\sum_{y,b}P_s(z,y)r(y,b)$. First sample $(s,z)$ with density $2P_s(x,z)D(s,z)$, summed over $z$. It integrates to one by eventual exit. Given this midpoint and duration, the probabilities of the outward edges are proportional to $P_s(z,y)r(y,b)$. Let $p_i$ be their total fraction going up. It depends on the midpoint and duration, with no dependence on the entrance edge once those are given.

A strict path in reverse visits precisely the same midpoints for the same durations. Its probability of the required downward direction there is $1-p_i$. This uses ordinary microscopic reversibility. The stationary flux measure of paths, with all crossing edges and midpoints retained, reverses exactly. It follows directly by multiplying the detailed-balance identities on each edge and for the killed semigroups.

For $J>0$ let $\mathbb E_*$ average over these successful paths normalized by their flux. Consider a directed sampling procedure starting from a typical upward entrance. Draw each midpoint normally and then force an upward exit using the conditional edge law. Stop unsuccessfully if its probability is zero. Its total probability mass on completed paths is at most one. On each original success this procedure divides the path density by $\prod_i p_i$. Applying the same argument from the other end gives

$$
 \frac{J}{J_0}\mathbb E_*\!\left[\prod_i p_i^{-1}\right]\le1,\qquad
 \frac{J}{J_n}\mathbb E_*\!\left[\prod_i(1-p_i)^{-1}\right]\le1 .
$$

Set $V=(\prod_i p_i)^{1/n}$. Convexity of $v^{-n}$ on positive $v$ and the arithmetic-geometric mean inequality give

$$
 (J/J_0)^{1/n}\le(\mathbb E_*V^{-n})^{-1/n}
 \le\mathbb E_*V\le\mathbb E_*\frac{\sum_i p_i}{n}.
$$

The descending expression is bounded by the average of $1-p_i$. Adding proves (4). The case $J=0$ is immediate. When times have physical units $D$ has inverse time units and every flux ratio is dimensionless.

This sharpens the scope of a test in [note 32](32-assembly-order.md). That study allowed some lost writes and bounded the fidelity of the first choices for a depth-only walk. Here the microscopic state graph inside each stage is unrestricted but a lost stage disqualifies the path. The claim concerns interlevel reversals. It does not charge fluctuations invisible to the milestones. A large jump bypassing stages, a time-odd internal motion or a timing rule supplied from outside can evade this proof.

## 4. Let the same contact form two objects and write a word · E2

Consider $N$ interchangeable units. They can be free, bound into pairs, or in a four-unit complex. A two-unit bond outside a complex will be called a **dimer**. The entire dimer has one of $M=2^k$ observable bond shapes represented by a binary word of length $k$. Its positions are distinguishable. The shape belongs to the bond, with no separate memory on either unit. No constituent identity can be read. Temporary labels allow us to trace descent.

A four-unit complex contains a possible partition into two pairs and a growing sequence $s$ of choices between two bond configurations. The prospective partition is drawn uniformly from the three possibilities when four free units meet. It dissolves if the complex falls apart. The indices of the marks are physical structure supplied by the model. Calling the result a word does not derive an alphabet or explain why two emerging bonds can carry the same shape.

Let $F$ count free units, $K_w$ dimers of shape $w$ and $C_s^+,C_s^-$ complexes with prefix $s$ and internal direction $+$ or $-$. The direction reverses under time reversal. It exists only in a complex. Use falling factorials $(F)_j=F(F-1)\cdots(F-j+1)$, zero for $F<j$. Choose positive dimensionless weights $\mu,\lambda$ and inverse time rates $b,\nu$. Write $j=M b\lambda^2/2$ and $n=k+1$.

| Change | Rate |
|---|---|
| Four free units form $C_\emptyset^+$ | $j(F)_4/\mu^4$ in total, with uniform choices of units and partition |
| Add one of two marks to $C_s^+$, $\lvert s\rvert<k$ | $\nu/2$ per choice per complex |
| Release $C_w^+$ into two separate dimers of shape $w$ | $\nu$ per full complex |
| Two dimers with the same shape $w$ join as $C_w^-$ | $b$ per unordered matching pair |
| Remove the last mark of a nonempty $C_s^-$ | $\nu$ per complex |
| Dissolve $C_\emptyset^-$ into four free units | $\nu$ per complex |
| Reverse a complex's internal direction | $h\ge0$ per complex |
| Replace a member of a dimer by a free unit, keeping the bond shape | $\rho/\mu$ for each specified member and free unit |
| Optional single formation of shape $w$ or single dissolution | $d\lambda(F)_2/\mu^2$ in total for each $w$, or $d$ per dimer |

A replacement releases the member displaced. The continuing dimer always shares one member with its preceding instance. It ends on dissolution or joining. The two released dimers have disjoint constituents, can exchange separately and have no permanent link. Their hazards still depend on a common population. They can only join through a fresh contact. The contact physically tests equality of the shapes. A single dimer has no list of potential partners.

With $h=0$, formation from free units produces $k$ fresh fair choices, made at the encounter and independent of the earlier material given the current prefix. The total rate of the next choice is independent of its value. Interchanging two distinct choices while holding the other local draws fixed interchanges both released records. We can couple the release times and all unaffected choices using the same clocks. Interactions **after** release may depend on the altered word. We do not assume that two different words meet the same later partners.

This is stochastic reversibility of histories. The random choices remain primitive in the specified material process. An implementation by a complete deterministic state and exchange partners would have to locate the randomness in that state. No new microscopic degrees of freedom have been derived.

### Equilibrium and the role of a conserved population

Give $F,K_w,C_s^\pm$ independent Poisson weights with respective parameters

$$
 \mu,\qquad \lambda,\qquad c_s=\frac{j}{2^{|s|}\nu}
$$

and condition on $F+2\sum_w K_w+4\sum_{s,\pm}C_s^\pm=N$. Assign uniform microscopic identities and pair partitions given the counts. The numbers $\mu,\lambda,c_s$ are weights **before** imposing the finite inventory. They need not equal the constrained means.

Compare each stationary transition flux to the transition with reversed endpoints and exchanged directions. At formation the payment of four free factors leaves $j=\nu c_\emptyset$. At an addition, $(\nu/2)c_s=\nu c_{sa}$ for either bit $a$. At release, $\nu c_w=b\lambda^2/2$ supplies the unordered-pair factor. Single births and deaths satisfy ordinary detailed balance. Replacements are symmetric and direction flips have symmetric weights. The escape rate of a state and of its reverse agree since the complex contribution is $(\nu+h)$ times the number of complexes. These identities prove stationarity and physical reversal of the jump histories. They also apply to marked transitions because the choices of actual parts and partitions on the corresponding edges are uniform by permutation symmetry.

At $d=0$ each $K_w$ has conserved parity. The same law admits both the unrestricted stationary mixture and the stationary law conditioned on **even numbers of every shape**. The second law does not require empty matter at a special instant. It is a strong restriction on entire histories. Any $d>0$ breaks those parities. The unrestricted law is then the unique stationary count law at fixed $N$. One can dissolve every dimer individually, run each complex to an exit and dissolve its products. Every state can thus reach the all-free state. Reversing paths and signs gives reachability back. This proves uniqueness for finite positive rates including $h=0$.

This is a well-mixed model. Any compatible pair can meet at rate $b$ however rare that shape is. There is no supplied travel route or metric. The price is that no finite speed of propagation follows. A local theory of spacetime would have to account for this encounter law.

## 5. Persistent motion, ordinary fluctuations and recycling · E2

In the directed model, a complex that has just arrived with a given sign keeps that sign at its next change of level with probability

$$
 p=\int_0^\infty \nu e^{-\nu t}\frac{1+e^{-2ht}}2\,dt
   =\frac{\nu+h}{\nu+2h}.
$$

The fraction of releases whose complex came straight from four free units, with no loss of an added mark and no prior join, is $H=p^n$. Run backwards from a release into the complex with negative direction. All $n$ exits must go down. Flips between those exits are allowed. For the less demanding question of reaching the other end before returning to the same end, the probability is

$$
 U=\frac{p}{p+n(1-p)} .
 \tag{5}
$$

To verify it, let $a_i,b_i$ be the forward completion probabilities at levels $1\le i\le n$ on arrival moving up or down. With $b_0=0,a_{n+1}=1$ they satisfy $a_i=p a_{i+1}+(1-p)b_{i-1}$ and $b_i=(1-p)a_{i+1}+p b_{i-1}$. Then $a_i-b_{i-1}=a_{i+1}-b_i$ is constant, equal to $a_1$. Each increment $a_{i+1}-a_i=(1-p)a_1/p$. Summing yields (5). A complete crossing with retreats may have overwritten the first symbols.

**Remove persistence.** Ignore the direction and let every complex leave its level at rate $\nu$, equally likely to exit on either side. An upward step with two possible marks chooses uniformly. The collapsed weights $2c_s$ have ordinary detailed balance with the same free and dimer reactions. If desired, attach a fresh fair direction label to each complex on entry to a level, independent of its exit choice. This matches the stationary snapshots with signs. The exact unmarked rule has $p=1/2$ and attains (4) for a complex sampled by entry and exit flux. One can regard this as a reversible finite network of transient prefixes coupled to the two endpoint fluxes. Background reactions never affect an existing complex's exit law.

For twelve marks the strict fraction is **one in 8,192** and the fraction allowing retreats is $1/14$. At $p=0.99$ the strict fraction is about 87.75%. At $h=0$ the directed law has $H=U=1$ even at equal endpoint traffic. Its time-odd motion violates the even-state premise of (4). No net choice of direction is made in the stationary ensemble.

**Remove transmission completely.** At $h=0$ block the interface between lengths $k-1$ and $k$. Instead of crossing, an upward complex at length $k-1$ turns into its negative mode. A downward complex at full length turns into its positive mode. Both turns have rate $\nu$. Each turn reverses into itself under exchange of signs, and the removed incoming flux is replaced because $\nu c_s/2=\nu c_{sa}$. The equilibrium and all endpoint rates are unchanged. Now every release recycles a word from two previously matching dimers. Every change of a choice during assembly from free units has **zero** effect on released words through that complex. The fraction of releases carrying a new uninterrupted construction is zero.

The three laws thus agree on encounter rates at the two ends and on every present-state statistic. Even an observed joint release need not be a new source. A discriminating test traces the earlier entrance or perturbs a branch there and follows it through the internal steps. The control blocks the final link. It makes no claim of matching the time correlations at all intermediate levels.

## 6. What would a typical inhabitant find? · E2

We calculate rates per unit stationary time and probabilities in two distinct samples. For any indicator, count all qualifying instances over many independent stationary snapshots and divide by the count of all sampled instances. Equivalently take a ratio of equilibrium expectations. This gives frames with many eligible objects more weight. A single trajectory in a fixed conserved sector need not sample the unrestricted mixture.

* **One dimer.** Count every dimer. A success requires another present dimer descended from the **same release**, without either having joined or dissolved since. A replacement counts as continuation. When testing a fresh history also require the full construction in section 5.
* **One matching pair.** Count every ordered pair of distinct current dimers with equal shape. A success requires that these particular two share that release. Ordering simplifies counting and cancels in the ratio. No search of the past is used to choose the sample.

Write $f(x)=\cosh x$ for the even sector and $f(x)=\exp x$ for unrestricted counts. Define

$$
 Z_l=[x^l]\exp(\mu x+2nj x^4/\nu)\,f(\lambda x^2)^M ,
 \qquad m_l=\mathbb E_l K_w .
 \tag{6}
$$

The subscript $l$ fixes total units. The chamber term counts the two signs and each of $n$ levels. The mean $m_l$ is obtained by replacing one $f(y)$ by $y f'(y)$ with $y=\lambda x^2$ and dividing the coefficient by $Z_l$. We use $N\ge4$ and positive sampling intensities. The elementary identity $f''=f$ gives

$$
 \mathbb E_N[K_w(K_w-1)]=\lambda^2 Z_{N-4}/Z_N,\qquad
 R_N=\frac{\lambda^2 Z_{N-4}}{m_N Z_N}.
 \tag{7}
$$

Here $R_N$ is the mean number of same-shape candidates per dimer. The mean rates of both entries and releases are $j Z_{N-4}/Z_N$ by the same coefficient shift. If a particular matched pair has success probability $S$ in the pair sample, the corresponding rate of success in the single-dimer sample is **$R_N S$**. Each dimer has at most one surviving twin from its own birth. Matching candidates can be numerous, but the genuine events for different candidates are exclusive.

### Removing a sampled pair without approximating the rest

In the matching-pair sample remove the two selected dimers for purposes of calculation. At fixed word $w$ the factor $K_w(K_w-1)$ cancels the last two factors in $K_w!$. Removing two preserves every parity. The remaining state has exactly the stationary law on $t=N-4$ units with the **same parameters**. Conditional on the counts, free identities are exchangeable. Until either target joins or dies, the other counts evolve by that residual law. Replacement of one of the four tracked members changes no counts. Exchange of labels with the free population affects no rate.

By time reversal the probability of a shared last release equals that of a mutual next join before either target is lost. In the residual process write $K(s)$ for the number of other dimers of this shape. The two targets join each other at rate $b$, join outsiders at total rate $2bK(s)$ and die individually at total rate $2d$. Thus

$$
 Q=\int_0^\infty b e^{-(b+2d)v}
 \mathbb E_t\exp\!\left[-2b\int_0^v K(s)\,ds\right]\,dv .
 \tag{8}
$$

The true origin probability in the matching-pair sample is $Q$ for a common release, $QH$ for a strict new construction in the unblocked law. The history of the complex on the other side of a mutual join in reverse has constant internal rates independent of the residual state. The negative mode at the join starts the same descending test. Symmetric bond shapes also ensure all words have the same success probability. This calculation does not presume that two dimers which are matched **now** spent their lives isolated.

Convexity of the exponential, first over histories and then over time along a single history, gives

$$
 q_*=\frac{b}{b+2d+2b m_t}\le Q\le
 q^*=\mathbb E_t\frac{b}{b+2d+2bK(0)} .
 \tag{9}
$$

For the lower bound replace integrated occupancy by its mean. For the upper, bound the exponential of the time average of $-2bvK(s)$ by the time average of the exponential. Stationarity and integration of the resulting exponential in $v$ give the formula. No assumption about the speed of competing assemblies is required.

### The same two objects on both sides

Ask that these two dimers came from a common release **and** will rejoin one another before either is lost. Integrate the two competing hazards over the intervals of lengths $v_-,v_+$ before and after the observation. The residual paths conditioned on the present are the backward and forward stationary residual laws. They concatenate to one stationary path. By stationarity only $v=v_-+v_+$ matters, yielding

$$
 Q_2=\int_0^\infty b^2 v e^{-(b+2d)v}
 \mathbb E_t\exp\!\left[-2b\int_0^v K(s)\,ds\right]\,dv
 \ \ge\ q_*^2 .
 \tag{10}
$$

Requiring the shared formation and reverse dissolution to traverse all stages without retreat multiplies this probability by $H^2$. The two complex tests have independent internal clocks given the endpoints and identical success probabilities. This argument allows odd modes in the surrounding material. Equation (2) alone would not justify it.

### Turnover and a unique candidate

The chance that there is an additional matching dimer in the pair sample is $C=1-f_0$, where $f_0$ is the coefficient in (6) at $t$ with exponent $M-1$ instead of $M$, divided by $Z_t$. This uses $f(0)=1$. For one specified member the probability of no replacement before a mutual encounter, counting only successful encounters, is bounded above by

$$
 D=\mathbb E_t\frac{b}{b+\rho F(0)/\mu}.
$$

Drop the competing losses in (8) and use the upper-bound argument of (9) on the replacement hazard. The same bound applies on the other side. In the single-dimer sample two conservative lower bounds are therefore

$$
\begin{aligned}
 P_{\rm origin}&\ge R_N H\,[q_*-C-4D]_+,\\
 P_{\rm both}&\ge R_N H^2\,[q_*^2-C-8D]_+ .
\end{aligned}
\tag{11}
$$

Here $[x]_+=\max(0,x)$. The first test requires exactly one candidate, a shared strict origin and replacement of all four positions since release. The second also requires the same partner on rejoining, reverse erasure in order and another replacement of every position before reunion. These are union bounds, with no assumption of independent damage histories. A position counts as replaced once the constituent has actually left it. A constituent can later return. Nothing here corrects arbitrary corruption of the logical shape. The exact transfer of that shape during replacement is a physical assumption.

## 7. What changes when single reactions become possible? · E2 and E4

Use $b=1$ as the unit of inverse time. Choose $N=126$, $k=12$, $M=4096$, $\mu=100$, $\lambda=1/20$, $\nu=100$, $\rho=2000$ and $h=0$. This is an illustrative choice favouring rapid exchange. The following are deterministic bounds from finite sums. Percent bounds are rounded outwards.

| Stationary sample | Every shape has even count, $d=0$ | Unrestricted, $d=10^{-6}$ |
|---|---:|---:|
| Mean dimers, out of at most 63 | 10.125 | 40.586 |
| Mean joint releases per time unit | 5.066 | 0.197 |
| Mean lifetime of a dimer | 0.999 | 102.893 |
| Candidates per dimer | 1.00076 | 0.00972 |
| Common fresh birth given a matching pair | 99.54% to 99.91% | 98.12% to 99.37% |
| Random dimer with a surviving twin | 99.62% to 99.99% | 0.95% to 0.97% |
| Unique twin, common history and turnover since birth | at least 99.30% | at least 0.93% |
| Same pair meets again, both strict histories and turnover on both sides | at least 98.64% | at least 0.91% |

Lifetime equals the mean population divided by the total birth rate of individual dimers, $M m_N/[2j Z_{N-4}/Z_N+d M m_N]$, by integrating time occupied over lifetimes. Long survival can be associated with the **absence** of a surviving partner. A lone dimer in the unrestricted model may have to wait for another copy of its rare shape.

An individual can use its own word. By symmetry no particular word improves its chance of having a twin. The body cannot count all other copies or pick out a partner remotely. The encounter tests equality on contact. The high probability of a unique match is a statement about the population. It is not a certificate held by the dimer. Nor does a common birth show that two previously independent, fully formed observers registered an external event.

**The main change comes from the histories allowed.** In the unrestricted stationary law at $d=0$ the same bounds for one dimer are already about 0.95% to 0.97%. This mixture also includes frozen count configurations, for example 63 dimers of distinct shapes with no free units. Those dimers have no finite birth in the stationary history and count as failures. We withhold the mean lifetime in this mixture because dividing total occupancy by the birth rate would include permanent residents in the numerator. Both displayed lifetime cases exclude that problem. A positive $d$ gives every dimer a death clock, and in the even sector every dimer always has at least one possible partner until it joins. The probability of the all-even sector at the same total $N$ is $Z_N^{\rm even}/Z_N^{\rm unrestricted}$. Its negative base-two logarithm is **116.3796 bits**. This is the relative entropy of the conditioned ensemble with respect to the unrestricted one. It measures selection of a sector, without any identification with heat or a change of thermodynamic entropy over time.

Even at a fixed count $l$ of dimers, unrestricted shapes are independent and uniform. Other candidates per dimer then average $(l-1)/M\le62/4096$. No change in the total number of dimers within this inventory can by itself restore the high success of the even sector.

**A weak perturbation can take a long time.** Starting in the even sector, couple the two processes until the first single reaction. The extra hazard is at most $d[N/2+M\lambda N(N-1)/\mu^2]$. Thus the probability of no discrepancy for time $T$ is at least the exponential of minus this bound times $T$. At the quoted rates and $T=100$ it exceeds 96%. This is no estimate of the full mixing time. Taking the stationary limit for positive $d$ and then sending $d$ to zero selects the unrestricted ensemble. Setting $d=0$ first preserves each initial sector. A rare process does not instantly erase a living population.

### Can more partners rescue an unrestricted population?

As a separate check, remove the conditioning on $N$ and use the independent Poisson weights. This mixes inventories. Each trajectory conserves its own finite total. For unrestricted counts $K$ is Poisson with mean $\lambda$ and removing a sampled pair leaves the same count law. Now $R=\lambda$. Even granting perfect writing, no turnover requirement and $d=0$, (9) bounds the single-dimer chance of a surviving twin by

$$
 g(\lambda)=\lambda\,\mathbb E\frac1{1+2K}
 =\lambda\int_0^1 e^{-\lambda(1-u^2)}\,du
 <\frac{9}{14}\quad(\lambda>0).
 \tag{12}
$$

To see the integral, integrate $u^{2K}$ and average the Poisson series. Differentiation and integration of the derivative of $u e^{-\lambda(1-u^2)}$ give $g'=1/2+(1/(2\lambda)-1)g$. At $g=9/14$ the derivative is positive below $9/4$ and negative above it. Also $g(0)=0$ by continuity and $g(9/4)<0.642374<9/14$. Hence a crossing on either side is impossible. To certify the middle value put $x=9/4$ and $t_i=x^i/i!$. In $x\sum_i t_i/(2i+1)$ keep terms through 20 and add $x t_{20}x/(21-x)$ as an upper tail. Divide by $\sum_{i=0}^{20}t_i$ as a lower bound for the denominator. All terms are rational.

This obstruction to high typical success holds for every positive shape weight in that unconditioned population model. It concerns the equilibrium law and the specified uniform matching rates. Conditional matches, a fixed finite inventory, spatially organized encounters and alternative schemes of inheritance require separate tests.

## 8. What could disprove this account? · E5

**First choose the denominator.** Sample individuals in proportion to their presence at ordinary times. Separately count all matching pairs under the same rule. Before inspecting origins, measure the count histogram and fix the meaning of a continuing body under replacement. In this model the single success fraction must equal the pair success fraction times the mean candidate count in (7). A verified violation could reveal a release with more than one surviving partner, a hidden selection effect or an incorrect account of identity.

**Then trace the motion.** With the direction of each internal change withheld, measure incoming and outgoing fluxes and the fraction of completed histories with no lost stage. Equal fluxes and more than one strict success per 8,192 releases at twelve marks reject the ordinary even Markov account under (4). A persistent internal motion is a rival. It predicts (5) with $p$ calibrated from the turns, without fitting the accuracy of final words. A separate barrier that blocks the last mark defeats the claim of new writing while preserving endpoint traffic. Trace that link directly.

**Finally test the future.** Select pairs and report the accepted past histories before following their futures. Include losses and failures to reunite. Under the occupancy law and rates above, (9)–(11) predict a lower frequency of reunion and reverse erasure. For the even-sector numerical example at least 98.64% of individual dimers pass the full two-sided test, including turnover in each direction. Requiring only a strict common past and ignoring the future would miss this prediction. If ending observations early, measure or bound censoring before comparing with an eventual-event prediction.

The physical reverse of recording here is a join followed by an ordered removal of marks. The records do not predict that every microscopic replacement returns in reverse order. Reversing the full stationary experiment, including direction signs and sampling rules, gives the same law. Two bodies can agree on an internal ordering convention. Nothing in the model identifies one end as the universal past. Persistence is a kinetic variable and does not on its own select a thermodynamic arrow.

## 9. Sources, checks and remaining alternatives

[Best and Hummer](https://pmc.ncbi.nlm.nih.gov/articles/PMC1100744/) (U357) use forward and backward splitting probabilities to identify transition paths, including reversal of momenta. [Apers and Miclo](https://arxiv.org/abs/2402.07809) (U358, section 3.2) discuss the Varopoulos–Carne estimate on travel in a given number of steps. Our flux inequality addresses a different observable, with an arbitrary number of internal steps and a fixed number of level exits. It uses the physical reversal of the midpoint of each sojourn.

[Anderson, Craciun and Kurtz](https://arxiv.org/abs/0803.3042) (U359, theorem 4.1) derive product stationary weights for complex-balanced stochastic reaction systems. [Deloubrière and colleagues](https://arxiv.org/abs/1603.01460) (U360) treat parity conservation in reversible pair creation. [Coeurjolly, Møller and Waagepetersen](https://arxiv.org/abs/1512.05871) (U361, section 5.1) explain removing sampled points of a Poisson process. Here we derive the two-unit shift in each shape count, four-unit shift in the inventory, and the resulting survival and reunion tests directly. We make no priority claim.

[Note 34](34-renewed-bodies.md) followed a bond through turnover with donors throughout the population. Here both records have to originate in a specified shared physical assembly. No choice of a donor after separation can restore an interrupted genealogy. Unlike the directed-field example in [note 40](40-oriented-memory.md), no independent sign field acts across the population. The persistent growth variable, possible complexes and matching law are still supplied. The model can have many disjoint records of different events. It establishes two records of a single ordered series. It does not establish dissemination of that series to an arbitrary number of autonomous systems.

**Computational checks · E4.** The [program](../experiments/twin_origins.py) evaluates (6)–(12) with exact fractions apart from logarithms and displayed roots. It checks the decimal evaluation at 54 and 82 digits. For a separate eight-unit system with $k=1$, $\lambda=1/2$, $\mu=2$, $\nu=3$ and $b=1$, it enumerates all count states, tests both directions of every transition including the blocked link, and checks the pair removal distribution. Cases use the even sector with $d=0$ and the unrestricted weights with $d=1/4$, each at $h=0$, $h=\nu$ and with the barrier at $h=0$.

For a direct check of (8) and (10), let $L$ be the residual count generator. Solve $(\operatorname{diag}(b+2d+2bK)-L)v=b\mathbf1$ for the chance of a mutual join. The equation follows by conditioning on the next jump. Average $v$ and $v(z)v(\Theta z)$ under the residual measure. In the even eight-unit example with persistent motion these give $35636/41025$ and $1058195093/1346440500$. These fractions concern release and reunion only. With the barrier they are $389/435$ and $6493/7569$ even though fresh construction fails completely. The [results](../experiments/twin_origins.json) include four further cases.

The program also solves exit equations in five layered reversible networks with up to four states per level and internal cycles. It computes the two endpoint fluxes of strict crossings separately and checks their equality exactly. The roots in (4) for the nonsymmetric rate examples are numerical illustrations. The equal-rate example saturates the bound by exact arithmetic. The [verifier](../tools/verify.py) independently differentiates the generating function using $(\tanh x)'=1-\tanh^2 x$ and obtains the occupancy bounds by a coefficient recurrence. It checks (12) with an alternating expansion. The [core replay](../tools/replay.py) regenerates all stored results for this study.

## 10. What survives across the eight directions?

| Direction | Result | Still missing |
|---|---|---|
| Structure and higher dimensions | Four-unit contacts form separate bonds with no prescribed partner list or fixed paths. The set of material connections changes. | Any compatible pair can meet. There is no derived distance, dimension, local speed or relativistic causal structure. |
| Time | Persistent microscopic motion can evade the strict crossing bound. Reliable records can predict the physical undoing of the same sequence. | Explain why internal readers privilege the same direction, and derive the clock law and entropy gradient. |
| Quantum observation | Distinct material supports can preserve the same classical outcomes through turnover. | No amplitude, unique quantum event or Born probability has been derived. Classical marks do not test the copying of an unknown quantum state. |
| Consciousness | Reports can agree on order without selecting a direction for the universe. | No criterion for subjective presence or the feeling of passage follows. |
| Self and memory | A bond can continue through complete replacement at all positions. Mean lifetime alone is a poor predictor of shared ancestry. | Continuity by one shared member per exchange and exact preservation of shape are assumptions. Autonomous error correction and personal continuity remain open. |
| Limits of local access | A matched pair, a randomly met body and an observer with the whole population have very different evidence. | One body cannot locally certify a surviving twin. No physical protocol finds a distant counterpart in a derived space. |
| Causation and agency | A change in the assembly sequence reaches both products. Blocking the final transfer preserves equilibrium and endpoint activity. | The comparison is chosen by an investigator. No self-directed choice of a test or use of its consequences is established. |
| Ontology | A law on complete reversible histories can include formation, replacement and high agreement. Restricting the possible histories can dominate the result. | The measure, primitive random changes, alphabet, special sector and binding rules require explanation. |

**Verdict.** A mathematical relation among formation, record reliability and the corresponding future encounters survives (E2, with E3 ingredients). The construction gives a limited common physical mechanism for producing two copies. Its success for a typical inhabitant required a special conserved sector or comparably strong correlations. A single reaction law without that sector gives very different typical histories. The inference from reliable shared records to a unique past fails in this family. Equating the persistence of a relation with a conscious subject remains a philosophical conjecture (E7). The foundational proposal is E6.

**Next decisive test.** Replace exact matching of every word and its conserved parity by a small set of local conservation laws shared by all the matter. Require a finite density of self-maintaining bodies to acquire actual common histories after forming separately. Test whether local transport and internal error correction can keep the typical success high without an extensive list of constraints. Measure reverse encounters in the same population. A law that only gives rare, exceptional matches or symmetric cycles still owes an account of a common past.

The classical dynamics conserves constituent count. Its degrees of freedom, reaction rates and stationary weights have no derivation from a Hamiltonian or a relativistic quantum field theory. It supplies no energy balance for an implementation, unique physical arrow or experimental validation. This study addresses the charter's L9 question with conditional bounds and counterexamples. No new observations, outside replication or external peer review are claimed.
