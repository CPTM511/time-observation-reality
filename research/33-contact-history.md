# Can the shape of space reveal a shared past?

**Research note 33 · 28 December 2026 · v0.2.0-alpha.33**

[Figure](../figures/contact-history.svg) · [Calculation](../experiments/contact_history.py) · [Results](../experiments/contact_history.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

**A candidate foundation · E6.** Space could be the pattern of interactions that persist. A single reversible law on changing incidences might make bodies by joining parts, give them a neighbourhood through contact, and let the history of those same contacts distinguish past from future. The primitive objects are interchangeable sites, relations and a measure on their possible histories. The proposal assumes an ordering up to reversal. It supplies no coordinates, metric, preferred initial surface, message, privileged system or reader.

Under this proposal one would infer distance from transmission, duration from recurrent changes, and information from distinguishable alternatives. Several bodies that can each recover the same event could give operational meaning to a public past. Feedback using those records might support agency and continuity of the self. A quantum version must explain interference, probabilities and the availability of definite reports. The existence of a subject and the experience of duration would still require an explanation.

**What could defeat it?** Demand separate bodies at an ordinary cut and a fresh event during their joint existence. Count even the most generous opportunities to receive it. Then hide the order in which the current connections formed. If replacing that order makes a common origin unrecognizable, if removing transmission preserves the observations, or if reflection predicts an equally accessible future, the shape alone fails as a foundation for public history.

**Result.** One law does make separate, temporary structures. In this family adding contacts also destroys the isolation that defines them. With one trillion sites in a specified regime, about 3.45 million isolated pairs exist on average. Choose two of these bodies at random. Even with perfect storage and access to contacts that have disappeared, the probability that *any* new event could reach both is below **2.8%**. For three bodies it is below **0.07%**. Among individual sites, even the entire current network can become useless for telling which pairs share a particular kind of history. A second lifetime helps prediction. It helps just as much in the other direction.

![A connection that closes too late, the tradeoff between contact and isolation, and how two imperfect clues affect prediction](../figures/contact-history.svg)

[Note 29](29-loop-records.md) exhibited a shared bit under a constraint. [Note 31](31-internal-clocks.md) separated common motion from fresh information. [Note 32](32-assembly-order.md) showed how matching bodies could lose the same event and mistake a stranger for a former partner. Here even the partners, the receiving components and the putative common event can be left unspecified by the law.

## 1. One law and two questions · E2

Every unordered pair among $n$ sites gains a link at Poisson rate $c/(n\tau)$. Each link expires independently at rate $1/\tau$. Parallel links are distinct. All pairs follow the same law on the whole real line in stationarity. At a fixed cut the count for each pair is Poisson with mean $c/n$, independently across pairs. Multiplying the probability of count $j$ by the birth rate gives exactly the probability of count $j+1$ times $(j+1)/\tau$. Reflection exchanges births and deaths. The mean degree counting multiplicity is $c(1-1/n)$.

Given the current graph, the age and residual life of each current link are independent exponential variables of mean $\tau$. This follows by writing the intensity for an interval covering the cut, in units of $\tau$, as $(c/n)e^{-a-b}\,da\,db$ for age $a$ and residual life $b$. The intervals wholly before or wholly after the cut form independent Poisson processes on disjoint regions. These statements use the marking and restriction properties of Poisson processes [U315](../evidence/sources/U.md#u315).

Grant the strongest possible relay **at activation**. At each birth anything already available at either endpoint can reach both. A site can retain everything without error or capacity cost. These are bounds on opportunities. A successful physical record additionally requires transmission, storage and a means of reading it. Persistent links that exchange information at will between activations would be a different law.

- **Separate bodies, all contacts.** Define objects from the graph itself. Can any one birth reach every chosen body *after all of them have formed*, even if the transmitting links have since vanished?
- **Individual sites, surviving contacts.** Could the links still present account for a common event at two sites? Could someone given the whole snapshot identify such a history?

The first test lets old routes disappear. The second asks what the present structure itself can witness. Requiring surviving routes between currently disconnected objects would make the answer trivially negative.

The cost of this model is substantial. It assumes enduring sites, all-to-all proposals, continuous stochastic time, independent lifetimes and a stationary measure. Reversibility means equality of the forward and reflected path laws. The graph at a single cut does not determine an invertible microscopic trajectory. There is no selected low-entropy start. The law still grants a scale of time and a source of stochastic variation. No specific message is injected in either reachability test. One could put all intervals in the state and translate the cut along them. That gives an invertible flow at the cost of storing the entire schedule, including the future. It leaves the origin of that schedule unexplained.

## 2. How much common history can separate objects have?

### Objects selected by the same law

Count every component of $k\ge2$ sites joined by exactly $k-1$ links in a tree, with no other incident links. Its current skeleton has existed since its youngest bond formed. Allow encounters and temporary attachments during that lifetime. Requiring isolation throughout would exclude the very encounters we want to test. Current disjoint support, statistical independence and dynamical autonomy are three different properties. These objects can break and cannot repair themselves.

Take a stationary snapshot and sample $r\ge2$ such components uniformly without replacement when enough exist. Demand one birth strictly after the last skeleton formed, with chronological routes to at least one member of each component. The signal may wait, branch and use intermediate sites. A direct meeting of all the objects is unnecessary. We even grant a reader the whole component. Keep $k,r$ fixed as $n$ grows.

Write $(m)_j=m(m-1)\cdots(m-j+1)$ and let $N$ count the objects. For $jk\le n$,

$$
 M_j=\mathbb E(N)_j=(n)_{jk}
 \left(\frac{k^{k-2}}{k!}\right)^j
 (c/n)^{j(k-1)}
 \exp\left[-\frac{c\,jk(2n-jk-1)}{2n}\right].
\tag{1}
$$

Choose ordered disjoint sets of vertices and a tree on each by Cayley's formula [U317](../evidence/sources/U.md#u317). Require one point for each chosen bond, zero others on every pair touching the union. There are $\binom n2-\binom{n-jk}2$ such pairs. In particular $M_1\sim n k^{k-2} c^{k-1}e^{-kc}/k!$ for $c=O(\ln n)$. If $M_1\to\infty$, then $M_j/M_1^j\to1$ for fixed $j$ and $N/M_1\to1$ in probability. If $c/\ln n\to\alpha>1/k$, these objects disappear with high probability. At $c=(\ln n)/k$ their number still diverges.

### The tradeoff

For $c/\ln n\to\alpha>0$ and $M_1\to\infty$, the fraction of all ordered selections in a typical single history that have a shared opportunity converges in probability to

$$
 \boxed{p_{k,r}(\alpha)=\exp[-(r-1)(k-1)/\alpha]
 \ \le\ \exp[-k(k-1)(r-1)].}
\tag{2}
$$

The upper envelope is attained in this limit at $c=(\ln n)/k$. At smaller order $c=o(\ln n)$ with diverging abundance the fraction tends to zero. The threshold for abundance and the threshold for joint reachability come from the same interaction rate. This result is about sampling arbitrary objects, without selecting them for a known common cause.

| Sites per body | Two recipients | Three recipients | Four recipients |
|---|---:|---:|---:|
| 2, best limiting fraction | 13.5335% | 1.8316% | 0.2479% |
| 3, best limiting fraction | 0.2479% | 0.0006144% | 0.00000152% |

These are rounded limits for each fixed number of recipients. A particular event could reach many objects in a large population. The fraction of randomly chosen groups it reaches is a separate question.

### Proof of the time needed to reach everyone

First condition on specified disjoint trees at the cut. The smallest age $T$ among all their links, in units of $\tau$, is exponential of rate $a=r(k-1)$. Conditional on $T=t$, no surviving link incident to a selected site was born in the open interval of length $t$ before the cut. Births that already expired remain available. At backward age $u$ they have intensity $c(1-e^{-u})/n$ per incident pair. Outside the objects **all** births still have intensity $c/n$. The number of activation opportunities is thus bounded above by a homogeneous process with all births present.

**Too little time.** Use $s=cu$ and follow a single activation forward in the dominating process. Starting at two endpoints, the number reached grows at rate $m(n-m)/n$ in state $m$, at most the unit per-capita birth rate of a Yule process. Its $r$th rising factorial has expectation $(r+1)!e^{rs}$ from two founders, by applying the birth generator to that factorial. This bounds the falling factorial as well. Averaging over the starting pair gives a permutation-invariant reached set. Each choice of one site per body is then covered with probability at most $(r+1)!e^{rs}/(n)_r$. Sum over $k^r$ choices and integrate the rate $(n-1)/2$ of possible initial activations. The chance of any success is at most

$$
 \min(1,L(e^{rct}-1)),\qquad
 L=\frac{(n-1)k^r(r+1)!}{2r(n)_r}.
\tag{3}
$$

The Poisson sum over candidate starts uses the independence of later proposals, equivalently the Mecke equation [U315](../evidence/sources/U.md#u315). The bound tends to zero if $\alpha t<1-1/r$.

**Enough time.** Suppose $\alpha t>1-1/r$. Choose $\delta>0$ and $p$ such that $1-1/r<p<\min(1,\alpha(t-\delta))$. Explore backwards from one member of each body. During ages $(0,\delta)$ each has a Poisson number of expired contacts to outsiders with mean $(1-rk/n)c(\delta-1+e^{-\delta})\to\infty$. We can start at $r$ distinct outsiders with probability tending to one.

In the older interval use only outsider pairs. Grow $r$ disjoint sets simultaneously by admitting only fresh sites to the first set that touches them. Freeze each at $m=\lceil n^p\rceil$. Before freezing, a set of size $i$ grows at rate at least $i(1-(rk+rm)/n)$ in $s$ units. Its hitting time is dominated by a sum of exponential waits at these lower rates. The sum has mean $p\ln n+O(1)$ and bounded variance since $\sum i^{-2}<\infty$. With high probability every set is ready with at least one unit of $s$ left. Use a final, previously unexamined unit of older births. Each remaining outsider independently touches all $r$ frozen sets with probability $(1-e^{-m/n})^r$. The expected number doing so grows as $n^{1-r(1-p)}$. Thus at least one succeeds with probability tending to one. Its oldest contact with the sets can relay to all the others through that outsider and then down the constructed routes.

Consequently the indicator of a shared opportunity differs from

$$
 \mathbf 1\{T>t_*\},\qquad t_*=(1-1/r)/\alpha
\tag{4}
$$

with probability tending to zero. Equality has zero mass. Integrating over $T$ gives (2). When $\alpha=0$ the upper bound suffices by dominated convergence.

**From a marked sample to one universe.** Write $W=(N)_r$. Conditioning on specified trees and averaging over placements weights histories in proportion to $W$. The expected number of exceptions to (4) divided by $M_r$ therefore tends to zero. Markov's inequality and $W/M_r\to1$ give a vanishing fraction of exceptions in an ordinary snapshot. Given the graph, the $N$ skeleton ages are independent exponentials of rate $k-1$. The fraction older than $t_*$ concentrates at $e^{-(k-1)t_*}$. The fraction of ordered groups all passing the test converges to its $r$th power. This proves the single-history claim.

**A test of the arrow.** Repeat the argument from the reflected side, up to the first loss of a current bond. Ages and residual lives are independent given the graph. In a typical cut the fractions with opportunities on both sides, one specified side only, and neither tend respectively to $p_{k,r}^2$, $p_{k,r}(1-p_{k,r})$ and $(1-p_{k,r})^2$. An oracle revealing all ages would almost settle the first question in this limit. The undated snapshot has asymptotically no advantage over the base rate for an ordinary selection, since (4) is independent of its shape. The side on which an opportunity exists can differ in a particular history. The law assigns no preference to one side.

### Finite bounds without a simulation · E2 and E4

For $L<1$ and $b=rc>a$, integrate the looser $\min(1,L e^{bt})$ at the split $t_0=-\ln L/b$. This gives a cap $U=e^{-at_0}+aL(e^{(b-a)t_0}-1)/(b-a)$ for the weighted selection. To remove its preference for crowded snapshots use

$$
 v=\frac{\mathrm{Var}(W)}{M_r^2}
 =\frac{\sum_{i=0}^r\binom ri^2 i!\,M_{2r-i}}{M_r^2}-1 .
$$

The coefficient counts overlaps of two ordered lists. Let $X$ be the successful fraction, zero if $W=0$, and $z=\mathbb E X$. Cauchy–Schwarz gives $\Pr(W>0)\ge1/(1+v)$ and $z\le U+\sqrt{v z}$ since $X^2\le X$. Thus for a snapshot sampled first, conditional on enough objects,

$$
 \mathbb E[X\mid W>0]\le(1+v)
 \left(\frac{\sqrt v+\sqrt{v+4U}}{2}\right)^2 .
\tag{5}
$$

At $n=10^{12}$ and $c=(\ln n)/4$, the mean number of isolated two-site trees is 3,453,877.64. For two, three and four such recipients the probability of enough bodies exceeds 0.999995 in each case. The respective upper bounds on a common opportunity are **2.794%, 0.0691% and 0.00271%**, rounded up. For three-site trees the mean is 23,858.54 and the two-recipient cap is 0.151%. The bound can be loose when the population is smaller. The [saved output](../experiments/contact_history.json) separates finite bounds from limits.

**What breaks this result?** Replace the requirement that the bodies already exist with inheritance of events from their parts. Allow bonds to be renewed without losing identity. Choose receivers by following a message from its source. Any of these changes alters the test. In particular, if all past contacts are usable and no formation times constrain the search, any fixed pair of sites almost surely has a direct contact in its infinite past. Explaining physical retention across replacements then becomes essential.

## 3. What can the links still present tell us?

Now give two distinct sites chosen in advance a less demanding task in one respect. They can be anywhere in the network and need no prior assembly. Restrict their evidence to **births of links still present**. Write $E_-$ for the event that some such birth can reach both sites through later such births. Use $P_n(c)=\Pr(E_-)$.

Transform backward age $u$ to $s=c(1-e^{-u})$. On each pair the surviving activations are a Poisson process of rate $1/n$ over $0<s<c$. Given the graph their $s$ values are independent uniforms. This transformation preserves order. It measures expected contact volume and supplies no physical clock to the sites.

Start one search from each site. Scan from youngest to oldest. Each contact with just one reached set admits its other endpoint to that set. The first contact joining the two sets supplies a common activation. Parent edges in the two disjoint searches construct a simple path with ages increasing to a single maximum and decreasing afterwards. Conversely such a path gives two chronological arms from its oldest link, allowing one arm to be empty. Any actual common activation would cause the two searches to meet by its scan time, since scanning back accumulates every possible predecessor until the first meeting. Call a path with this property a **fork**.

On a specified simple path of $j$ edges the chance is

$$
 w_j=2^{j-1}/j!.
$$

Place each rank except the oldest to the left or right of the peak. Its position on that side is forced. For three edges four of six orders work. The middle edge itself is the common source in only two of them.

On **any** graph of maximum degree $D$ with independent identically distributed continuous dates, the mean over distinct ordered pairs is bounded by $\sum_{j\ge1}D^j w_j/(n-1)=(e^{2D}-1)/(2(n-1))$, using walks to bound paths. A bounded degree therefore defeats typical reachability in this test even on a connected lattice. In the Poisson network the expected number of length $j$ witnesses for the preselected pair is

$$
 W_j=(n-2)_{j-1}(c/n)^j w_j\le \bar W_j=c^j w_j/n,\qquad
 P_n(c)\le K=\frac{e^{2c}-1}{2n}.
\tag{6}
$$

There are no paths longer than $n-1$. The counts include choices of parallel links.

**A finite separation.** At $n=10^9,c=6$, the two sites are connected in the snapshot with probability above **99.44%**. Their chance of a fork is below **0.00814%**. For the first bound, disconnection requires one of the two components to have size $j\le n/2$. The probability for one root at size $j$ is at most

$$
 \binom{n-1}{j-1} j^{j-2}(c/n)^{j-1}e^{-cj(n-j)/n}
$$

by summing spanning trees and forbidding all crossing links. Use $j^{j-2}/(j-1)!\le e^{j-1}$ from $j!\ge(j/e)^j$ for $j\ge3$ and direct checks at 1 and 2. For $j\le n/100$ sum a geometric bound with first term $a=e^{-0.99c}$ and ratio $eca$ where $e$ is Euler's number. For the rest take $b=e^{-c/2}$ and enlarge the sum to start at 100. The failure probability is at most $2[a/(1-eca)+b(ecb)^{99}/(1-ecb)]$.

**Remove independent timing.** On the same degree-two cycle let a single travelling front renew one edge per step in cyclic order. Take a uniform phase and either direction with equal probability. Time reflection reverses the motion. The most recent $n$ activations have a monotone spanning path after dropping the most recent edge. Every pair succeeds. Independent ranks on the identical cycle obey the vanishing bound above. The repair supplies a fixed cycle, a coordinated moving degree of freedom and correlated renewal order.

**Remove the survival restriction.** If sites can store all births within a time $H$, including expired links, replace $c$ in the search by $cH/\tau$ using the homogeneous birth law. Even at fixed $c$ the transition below is then crossed near $H=\tau\ln n/(2c)$. Section 2 showed what a random limit to such storage time can cost.

## 4. A finite error bound for the transition · E2

Let $A,B$ be the sizes of the two backward searches before meeting. At state $(a,b)$ their respective rates of growth in $s$ are $a(n-a-b)/n$ and $b(n-a-b)/n$. The meeting rate is $ab/n$. Remove this last transition and start the two growing sets at $(1,1)$. Conditioning on this growth gives

$$
 P_n(c)=\mathbb E f(I),\qquad
 I=\int_0^c A_s B_s\,ds/n,\qquad f(z)=1-e^{-z}.
$$

For independent unit exponential variables $V_1,V_2$, put

$$
 \Psi(K)=\mathbb E f(KV_1V_2)
 =1-\int_0^\infty\frac{e^{-u}}{1+Ku}\,du .
$$

Then with $K$ from (6),

$$
 \boxed{\Psi(K)-\frac{8e^{3c}}{3n^2}
 \le P_n(c)\le\Psi(K)+\frac{4e^{3c}}{3n^2}.}
\tag{7}
$$

**Growth lost to already occupied sites.** Dominate $A,B$ by two independent pure birth processes $Y_1,Y_2$ with unit per-capita rate and one founder each. Thin their births from matched individuals by the unoccupied fraction. Write $J=\int_0^c Y_1(s)Y_2(s)\,ds/n$. At time $s$ each $Y$ has geometric law on the positive integers with parameter $e^{-s}$, as substitution into $p'_j=(j-1)p_{j-1}-jp_j$ shows. Thus $\mathbb E Y^2=2e^{2s}-e^s$. The product deficit $D(s)=e^{2s}-\mathbb E[A_sB_s]$ starts at zero and satisfies

$$
 D'=2D+2\mathbb E[AB(A+B)]/n\le2D+8e^{3s}/n.
$$

Integrating first with factor $e^{-2s}$ and then over $s$ yields $\mathbb E(J-I)\le8e^{3c}/(3n^2)$. The slope of $f$ on nonnegative arguments is at most one.

**Fluctuations from early branching.** Each $e^{-s}Y(s)$ is a martingale by conditional mean growth. Its bounded second moment gives convergence in mean square. The geometric tail gives its limiting unit exponential law, a classical Yule result [U316](../evidence/sources/U.md#u316). Independence gives
$Z_s=e^{-2s}Y_1(s)Y_2(s)=\mathbb E[V_1V_2\mid\mathcal F_s]$ for the joint history. Thus $J/K$ is a weighted average of conditional means. Jensen's inequality, first over times and then over unresolved histories, gives $\mathbb E f(J)\ge\Psi(K)$. Apply it also to the convex function $f(z)+z^2/2$. The excess is at most half the difference of the second moments of $KV_1V_2$ and $J$.

For $s<t$, $\mathbb E[Z_sZ_t]=(2-e^{-s})^2$. Its gap from 4 is at most $4e^{-s}$. After symmetry cancels the half, the excess is at most $n^{-2}\int_0^c\int_0^t4e^{s+2t}\,ds\,dt\le4e^{3c}/(3n^2)$. This proves (7).

At $c=(\ln n)/2+x$ the limiting probability is $F(x)=\Psi(e^{2x}/2)$. Monotonicity also gives limits zero and one for offsets tending to minus and plus infinity. The unique midpoint is $x_*=0.593674383075$ to twelve decimal places.

| Sites | $c$ at this offset | Probability or enclosing interval |
|---:|---:|---:|
| 4 | 1.2868 | 0.392044 |
| 16 | 1.9800 | 0.423941 |
| 64 | 2.6731 | 0.453504 |
| 1,000,000 | 7.5014 | [0.48417080, 0.50791451] |
| 1,000,000,000 | 10.9553 | [0.49949943, 0.50025029] |

The first three rows use the finite chain. The others use (7). The offset fixes a limiting midpoint. Small networks need not be balanced there.

## 5. Could an observer with the entire map identify the past?

At fixed $x$ reveal the full undated multigraph, including distinct handles for parallel links. Independently on each link one may also reveal a symbol $z$ drawn from the same channel $p_z(s)$ given its age coordinate. Write $\mathcal G$ for this information and define

$$
 \bar p_z=c^{-1}\int_0^c p_z(s)\,ds,\qquad
 B=\sup_{s,t}\sum_{z:\bar p_z>0}\frac{p_z(s)p_z(t)}{\bar p_z}.
$$

Here $B$ is a channel parameter, unrelated to the search size above. With no clues $B=1$. For $b$ equiprobable age bins $B=b$.

**Claim · E2.** If $B=o(c)$ then $\mathrm{Var}(\Pr(E_-\mid\mathcal G))\to0$. Moreover the chance of correctly selecting even one link on any valid simple fork from this information tends to zero. An older event feeding into the fork may lie off this path. The naming claim concerns the path itself. At the limiting midpoint the best success rate on the yes-or-no question tends to one half. Unlimited computation on the present map cannot repair the missing order. This is an average over the specified ensemble and pair, with no adversarial choice of dates.

### Proof by two histories of the same map

Truncate witnesses at length $L=\lceil8c\rceil$. The omitted probability is bounded by $\sum_{j>L}\bar W_j=o(1)$ from the upper tail of a Poisson variable of mean $2c$. Draw the hidden dates twice independently conditional on $\mathcal G$. Let $R$ be the expected sum of shared link counts over all pairs of valid truncated paths, one in each draw.

If $q_e$ is the conditional probability that link $e$ lies on some truncated witness, then $\mathbb E\sum_e q_e^2\le R$. Any rule selecting one link has success at most $\sqrt R$ plus the omitted tail. For the truncated posterior $g$, the Poisson Poincaré inequality bounds its variance by the integral of the expected squared change on adding one marked point. Adding a point preserves the conditional age law of all existing ones. A change requires a new witness using the added point. Bound the change by the conditional expected number of such witnesses, square using the two draws, then use the Mecke equation to sum over the shared point. This gives $\mathrm{Var}(g)\le R$ [U315](../evidence/sources/U.md#u315). Independent continuous handles can distinguish coincident marks. Removing truncation costs $o(1)$ also in mean square.

It remains to show $R\to0$. Conditional on a symbol the density of an age relative to uniform is $p_z(s)/\bar p_z$. Averaging the product for two histories bounds the joint density on each shared link by $B$. Thus for paths of lengths $j,l$ with $d$ common links the joint success probability is at most $w_jw_l B^d$. Plant the first path using the multivariate Mecke equation, leaving an independent Poisson process of additional links.

1. If every link of the second path is planted, simplicity and the fixed endpoints force the same entire path. Its contribution, summed over lengths, is at most
$$
 \sum_j j\bar W_j w_j B^j
 =\frac1{4n}\sum_{j\ge1}\frac{j(4cB)^j}{(j!)^2}
 \le\frac{y e^{2y}}{4n},\qquad y=2\sqrt{cB}.
$$
The diagonal series is bounded by multiplying the two full exponential series, with one differentiated and multiplied by $y$. Here $y=o(\ln n)$.
2. Otherwise split $d\ge1$ shared links of the second path into $b$ maximal runs, $t$ of which touch endpoints. With the positions fixed, each endpoint run is forced. Each internal run has at most $2j$ starts and directions along the planted path. Together they fix $d+b-t$ internal vertices. The other positions have at most $n^{l-1-d-b+t}$ choices, and the new links contribute $(c/n)^{l-d}$. Relative to $\bar W_j\bar W_l$ the resulting bound including the shared count is $d(B/c)^d(2j/n)^{b-t}$.
3. Use $d\le2^d$, $z=2B/c<1$ eventually and $v=z/(1-z)$. Summing positive lengths gives a factor $v$ per run. Allow two optional endpoint runs and any subset of $L$ internal start positions, even counting invalid overlaps. The total multiplier is at most $(1+v)^2(1+2Lv/n)^L-1=o(1)$. Since $\sum_j\bar W_j=K=O(1)$, this finishes the proof.

### What a single cut looks like

Let $E_+$ use future disappearances of current links in reflected order. Given the plain graph the two tests are independent with identical probabilities. The posterior variance result gives limiting probabilities $F^2,F(1-F),F(1-F),(1-F)^2$ for both, past only, future only and neither, with $F=F(x)$.

These also describe the empirical fractions of pairs in a typical single cut. To see concentration, apply the same Poisson variance inequality to any of the four fractions, now marking each point by both dates. Let $\Delta$ be the fraction of pairs whose status on either side changes on adding one link. Its integrated expectation is at most $2\sum_j jW_j=O(\ln n)$ by counting new paths containing that point. In each layer an affected pair must have at least one site reachable forward from the inserted activation. Each such descendant count is dominated by two independent geometric populations of parameter $e^{-c}$ added together. Except with probability at most $4\exp[-e^{-c}\lfloor n^{0.6}/2\rfloor]$, neither layer exceeds $n^{0.6}$ descendants. Then $\Delta\le4n^{-0.4}$. The integrated second moment is $o(1)$ by multiplying the first moment by this bound and charging the exceptional probability against total intensity $O(n\ln n)$.

At $x_*$ each fraction tends to **one quarter**. Half the pairs have an opportunity in exactly one direction. The same graph cannot say which. This is stronger than equality of two averages over reflected universes.

## 6. Can a rare visible bond repair the failure?

A fixed number of equally frequent age bins fails by Section 5. A single rare symbol can do better. Keep the same mean graph and give links two physical lifetimes. Set $h=1/2$. The fast type has weight $h$ and mean life one, the slow type weight $c-h$ and mean life $c^4$, for $c>1$. Each type with weight $w$ and mean lifetime $\ell$ arrives on a given pair at rate $w/(n\ell)$. Both follow the original reversible rule. Their types are visible and unchanged by reflection. Their combined age coordinate is

$$
 s=h(1-e^{-u})+(c-h)(1-e^{-u/c^4}).
$$

The untyped order distribution and $P_n(c)$ are unchanged. The fast label has probability $h/c$ but conditional probability tending to one at age zero. Thus $B$ is of order $c$, outside the impossibility result. This tests the scaling of the information in a clue. It does not show that every channel of that size works.

**A control with exactly the same visible snapshot law.** Keep the true lifetime species hidden. Give each link an independent visible colour at birth with probability $h/c$ of the rare colour. This preserves even the uncoloured dynamical process. The colours now have $B=1$. The advantage below disappears.

### How much can two endpoints learn?

Let a flag be one if an endpoint has **no** fast link. Absence has limiting probability $q=e^{-h}$. The two flags are asymptotically independent since only the direct pair is shared. Write $P=F(x)$ and let $p_1,p_2$ be the limiting hit probabilities conditional on absence at one specified end, or at both. Then

$$
 p_1=F(x-h/2),\qquad p_2=F(x-h).
\tag{8}
$$

**Why a type tests the earliest part of a search.** In $s$ coordinates compare the fast intensity to the indicator of $[0,h]$, omitting the common factor $1/n$. The masses both equal $h$. The excess on either side is at most

$$
 \delta=(h+3\ln c)/c^3 .
$$

Indeed, up to physical age $3\ln c$ there is at most $3\ln c/c^3$ slow mass. After that age there is at most $h/c^3$ fast mass. If the split at $s=h$ falls earlier, bound the early slow mass. If later, bound the late fast mass. The two errors have equal mass. Conditioning on absence simply removes the fast Poisson points incident to the relevant ends. Couple the remaining process to exact early suppression via the common part of the two intensities. For an increasing event its probability difference is bounded by the larger of the two *one-sided* extra probabilities. Each is at most $\delta$ per end. Hence with both ends suppressed the hit probability differs from $P_n(c-h)$ by at most $2\delta$. Neither search can move in the initial interval of length $h$.

**Only one end suppressed.** The other set grows until $h$ to a size converging to a geometric variable $M$ of parameter $e^{-h}$. This follows by thinning births with one forbidden site and a bounded time horizon. At each fixed population the omitted rate tends to zero, and the free Yule tail controls larger populations. After $h$, condition on $M=m$ and start the search from $(1,m)$. The proof of (7) applies with the second free process a sum of $m$ independent populations. Its normalized limit is a sum of $m$ independent unit exponentials. Explicitly its second moment after normalization is $m^2+m-me^{-s}$, so the product deficit and second moment errors in that proof are still $O_m(e^{3(c-h)}/n^2)$. Truncate the geometric tail and then remove the truncation. The sum of $M$ independent exponentials has Laplace transform $e^{-h}/(e^{-h}+t)$ at $t\ge0$. Its scale is $e^h$, cancelling half of the shift $2h$ in the exponent of $K$. This proves (8).

At $x=x_*$ guess yes when a fast contact is visible, otherwise no. A reader pooling both flags guesses yes if either sees one.

| Task | Limiting probability of success |
|---|---:|
| One reader using one flag, $P+q(1-2p_1)$ | 61.8230% |
| A reader pooling both flags, $P+q^2(1-2p_2)$ | 64.0043% |
| Both readers individually correct on the same trial, $P-2qp_1+q^2$ | 37.9579% |
| Best simultaneous success using just the two separate flags without communication | 50% |

For the last row the four flag cells $00,01,10,11$ have masses $((1-q)^2,q(1-q),q(1-q),q^2)$. Their joint masses with a true answer are

$$
 (P-2qp_1+q^2p_2,\ qp_1-q^2p_2,\ qp_1-q^2p_2,\ q^2p_2).
$$

Subtract to obtain the false cells. Each of two readers has four deterministic rules. Sum cells where both guesses equal the answer for all 16 pairs. Only the two strategies that always agree on a constant attain one half. All others score below 0.38. Randomization independent of the trial only mixes these strategies. This statement is restricted to the flags. A reader with more data has a different problem.

For a finite check, the probability of both flags being one is exactly $q_2=\exp[-(2n-3)h/n]$. Use the lower end of (7) for $P_n(c)$ and the upper end at $c-h$ plus $2\delta$ for the conditional hit probability. At $n=10^6$ the resulting lower bound on pooled accuracy is **60.0097%**. This is a comparison to constant decisions at finite size. The limit in Section 5 supplies no numerical finite upper bound of one half for a map-based classifier.

The repair costs a lifetime ratio of about 3,166 at this size and a readable physical type. Each type predicts residual life just as it predicts age. A clue to whether a route exists gives neither a record of its contents nor a common direction of time.

## 7. What if an activation really changes both recipients?

Consider the three surviving contacts $L,M,R$ on the chain $\ell,u,v,r$ with no other interactions during their formation. Test every activation order. Give each site one bit. This diagnostic adds gate roles and an independent fair mark $b$ on $M$. It deliberately grants the mechanism an event to transmit.

- On $M$ first replace $v$ by $v\oplus u$, then toggle both $u,v$ by $b$.
- On $L$ replace $\ell$ by $\ell\oplus u$. On $R$ replace $r$ by $r\oplus v$.
- Store the gate choice and mark on the link. On death apply its inverse to the current bits.

These gates permute the sixteen site states. The marked birth flux with uniform site bits equals its inverse death flux since the marked lifetime law balances and each output has exactly one preimage. This remains true with overlapping interactions. Undoing a complete history requires reversing the order as well.

**Intervention.** With inputs held fixed, changing $b$ changes both outer outputs exactly when $M$ was first, two of six equiprobable orders. Replace the two outer gates with identities and this response disappears. Yet for either fixed $b$, every order maps the uniform input onto the same uniform distribution with or without the outer gates. Even seeing all four terminal site bits gives zero information about $b$. Reading the mark itself would amount to direct access to the source.

**A separate repair.** Prepare all four inputs at zero and put $M$ first. Each outer site then reads $b$ exactly. This supplies four bits of preparation relative to the uniform law and a selected order. It is a sufficient construction with no claim of minimal cost. A permutation unitary on a maximally mixed four-qubit state gives the same failure of inference from those qubits. That observation uses established quantum mechanics and supplies no outcome rule.

## 8. Relation to prior work and checks

Random temporal graphs already separate static connection from chronological reachability. Casteigts and colleagues studied a specified ordered pair and other connectivity thresholds [U311](../evidence/sources/U.md#u311). Becker and colleagues treated large temporal components [U312](../evidence/sources/U.md#u312). Austin and colleagues studied random multiple labels and temporal motifs with order constraints [U313](../evidence/sources/U.md#u313). Here the event can be anywhere, path lengths grow, recipients can themselves be selected by the same process and the dates can be hidden.

The shape in Section 4 has a familiar origin. With $V_3$ another independent unit exponential, write $G_i=-\ln V_i$. Then $F(x)=\Pr(G_1+G_2-G_3\le2x-\ln 2)$. The same Gumbel combination appears in exponential mean-field shortest paths [U314](../evidence/sources/U.md#u314). The present law uses simultaneous growth and a joining hazard. Sharing a distribution with a distance problem gives no evidence of a shared microscopic ontology. The proofs here stand on their own within the stated assumptions. We make no claim of priority.

**Reproduction · E4.** No observations, fitted parameters or simulated histories enter the calculations. The [program](../experiments/contact_history.py) enumerates all 32,768 simple graphs on six sites to check the tree coefficients of (1), including counts by total edge number. The Poisson factor in (1) separately enforces multiplicity one. The program also enumerates all activation orders on paths through eight links, both senses and all phases of cycles through 24 sites, and the gate inputs, marks, orders and removals in Section 7.

For the finite chain use a Poisson proposal rate $n/3$ since the sum of the three effective rates is at most $n/3$ by the sum of pair products of $a,b,n-a-b$. Keep exact integer surviving weights over denominator $n^{2j}$ after $j$ proposals. Bound the omitted Poisson tail by its first term times a geometric sum, below $10^{-22}$ per test. Evaluate the exponential integral form $\Psi(K)=1-e^{1/K}E_1(1/K)/K$, bisection and other enclosures with Arb at 192 and 256 bits. Require common 12-place results with outward rounding on the recorded bounds.

The [separate verifier](../tools/verify.py) calculates the moments one component at a time, integrates the capped power in a uniform variable, propagates all possible event identifiers forward for up to five births on up to five sites, conditions on the actual count of contacts in the finite search, and integrates the mixture by quadrature. It also rescores the 16 decision pairs. These are internal cross-checks. The asymptotic proofs require mathematical review.

## 9. What survives across the eight directions?

| Direction | What changed | Strongest remaining rival or missing step |
|---|---|---|
| Structure and higher dimensions | Changing relations form disjoint trees and give a quantitative cost to their isolation. | A well-mixed graph already does this. No physical dimension, stable matter, metric or propagation speed follows. |
| Time | Ordered reachability has a threshold. A single cut can contain large populations with opposite one-sided opportunities. | Reversal preserves the distribution. A moving front supplies timing and an extra state. The origin of a clock and a thermodynamic arrow remain open. |
| Quantum observation | An intervention can change two outputs and leave them uninformative. | Uniform classical inputs and a maximally mixed quantum state both suffice. Definite outcomes and probabilities still need explanation. |
| Consciousness | A physical carrier and a successful decision have distinct tests. | No prediction about experience distinguishes this account from an unconscious relay. |
| Self and memory | The time since a body's last essential bond formed limits which fresh facts can reach it. | Inheritance through changing parts could evade this bound. No continuing identity has been derived. |
| Local access | Even the entire undated graph loses attribution. A rare kinetic clue improves local guesses. | Separate successful guesses, shared evidence and independent recovery on one trial differ. No additional dimension is required. |
| Causation and agency | Removing the relay preserves static observations but changes the response to intervention. | Feedback, choice of action and freedom of an agent have no derivation here. |
| Ontology | One history measure connects the supply of bodies, propagation and tests of a common past. | A stationary stochastic description, a time-reflected history and hidden microscopic mechanisms remain viable. |

**Assessment.** There is mathematical unity in the counting and growth law (E2), with standard point-process and branching results (E3) and finite checks (E4). The physical proposal that durable adjacency alone supplies a public past fails in this family. A coordinated motion or a lifetime hierarchy can rescue specific predictions under extra assumptions. No new physical observation (E1) discriminates between candidate cosmologies. The unification proposal remains conjectural (E6) and an interpretation of a unique experienced history remains philosophical (E7).

**Next discriminating test · E5 within a model.** Let bodies retain identity through bond replacement using only locally reversible encounters. Generate the candidate message from a distinguishable alternative at such an encounter. Keep every recipient selected by a rule fixed before reading. Measure how often several separate bodies each recover the same varied sequence across complete turnover, including failures to form or persist. Compare a rule that preserves the geometry and lifetime statistics while disconnecting the message, then score the entire reflected history. A positive rate of faithful new joint records after many renewals would evade the fixed-skeleton limit. An advantage for one temporal orientation must still be explained without selecting a boundary or supplying a common moving front.
