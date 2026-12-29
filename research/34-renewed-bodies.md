# Can a body remember an event after replacing every part?

**Research note 34 · 29 December 2026 · v0.2.0-alpha.34**

[Figure](../figures/renewed-bodies.svg) · [Program](../experiments/renewed_bodies.py) · [Numerical results](../experiments/renewed_bodies.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

Three objects have replaced all their material. Each now displays the same eight answers. Did the objects already exist when those eight events happened? Did the same events cause the answers? Could the objects agree on their order?

In one reversible model the three objects agree **98.84%** of the time when sampled from a sufficiently large population. Keep the distribution of every visible snapshot exactly fixed and change just the rate of formation and dissolution relative to replacement. The chance that all eight answers have common causes during the lives of all three objects, followed by complete replacement, can go from **below $2.52\times10^{-11}$ to above 96.79%**. That high score allows repeated imports. Forbid them during the final turnover and the original rule fails completely. A separate mechanism that preserves the word during a substitution achieves about **69.1%** at the same lifetime scaling after optimizing the update rate and window. The objects still have only **one chance in 40,320** of recovering the order of eight distinct causes from their readings.

![The same distribution of readings can hide inherited information or information acquired during a body's life. A lifetime curve and a reversal test compare them.](../figures/renewed-bodies.svg)

## 1. A candidate for the universe and a test that could defeat it · E6

**Perhaps matter is the continuity of an interaction through replacement of its parts.** Take interchangeable units, relations and reversible changes of those relations as primitive. A geometry might arise from the cost of passing an influence between persistent patterns. Recurrent changes could supply durations. Information would consist of alternatives that make a difference to subsequent interactions. If one encounter could enter many such histories in a recoverable order, the patterns might collectively distinguish their past. Feedback through those records could support action and a continuing self. The proposal leaves open how to obtain quantum interference, the probabilities of definite reports and any subjective experience of time.

**Possible defeat.** An answer may predate the object. Several objects may carry a long-lived common label, be unable to date any change, or have equally strong evidence for the reflected future. A process that looks reversible could even have a one-way rule hidden in the identities of the participants. Test all four possibilities. Change an actual event and then disconnect that event from the writing process. Count ordinary snapshots, including failures to form enough objects.

[Note 33](33-contact-history.md) found a sharp limit for objects defined by their current bonds. A two-site object in that model ceased to exist when its bond broke. Here a single encounter can replace one member while the other stays. We can follow a body through many such changes. [Note 32](32-assembly-order.md) explicitly carried a module's previous mark through a substitution. In the initial rule here the old mark need never be consulted to choose the new one. Section 7 tests what changes when a local handoff is allowed. The continuing body and the ancestry of the information can take different paths.

## 2. What the law gives us and what it costs

Take an odd number $n$ of equivalent units. A configuration is a partial matching. A unit is either free or bound to one other unit. A bond bears $m$ distinguishable binary properties. Call a bound pair a **body**. It is a minimal example of disjoint material support. The word is on the relation and is accessible to a reader of that one body. There is no assigned partner, external writer, spatial grid, selected initial state or special date of observation.

One continuous-time transition law has three kinds of move. Use mean time between replacements of a surviving body as the unit of time.

| Move | Rate | What happens |
|---|---:|---|
| Formation | $d/n$ per pair of free units | Join the units and draw a new word. |
| Dissolution | $d$ per body | Release both units. The body ends. |
| Replacement | 1 per body | Keep a randomly chosen member and bind it to a uniformly chosen free unit. Return the other member to the pool and draw a new word. |

Odd $n$ ensures at least one free unit for replacement. The entering member is chosen before the old one is released. Thus every replacement changes the bond. A trajectory continues only through actual overlapping contacts. A dissolution followed by formation on the same units starts a different body. This rule for following an object uses the trajectory. A single photograph cannot in general recover it.

**How a new word arises.** For each property independently use all $l$ other bonds, excluding the bond being updated. Each other bond has weight one. Two local alternatives at the encounter have weights $\theta/2,\theta/2$, with $\theta>0$. Choose one possibility in proportion to weight. A chosen bond transmits its bit. A chosen local alternative generates its bit, 0 or 1. Call the latter event an **innovation** even if it lands on the previous value. All choices of whether and whom to copy are independent of the values. This distinction will let us change one innovation without reselecting its descendants.

A bit can be followed backwards through the particular contacts that supplied it. A chain ends at the first encountered innovation. Call that event its **origin**. A source is identified by this dynamics. No particular site is designated as the source. Two equal bits need not have the same origin. A chain that ends at one common innovation gives an operational prediction about an intervention there.

**Inputs still supplied.** Binding is restricted to pairs. The word alphabet, readout convention, replacement rule, common stochastic time, random alternatives and access to donors at any distance are all assumptions. The model assumes that a replacement can always find a free partner. We have no derivation of a binding force or of active repair after dissolution. This is a reversible probability law on histories. An invertible microscopic account of the randomness would require additional degrees of freedom or an entire history. There is no low-entropy first slice. The stationary measure itself contains substantial correlations.

## 3. Reversibility down to the choice of a source · E2

Let $K$ be the number of bonds and $F=n-2K$. Give each matching with $k$ bonds probability proportional to $n^{-k}$. The marginal weights of $K$ are

$$
 w_k=\frac{n!}{(n-2k)!\,k!\,(2n)^k},\qquad
 \frac{w_{k+1}}{w_k}=\frac{(n-2k)(n-2k-1)}{2n(k+1)} .
\tag{1}
$$

Formation and dissolution balance edge by edge. Replacement has rate $1/(2F)$ for a specified retained unit and entrant, identical in reverse. The number of bonds concentrates around $\kappa n$ with $\kappa=(3-\sqrt5)/4$. Indeed the ratio decreases, crosses one near the smaller root of $(1-2\kappa)^2=2\kappa$, and stays bounded away from one on either side of any fixed neighbourhood of that root. Summing the resulting geometric tails gives exponential concentration. This is a mean-field monomer–dimer count [U318](../evidence/sources/U.md#u318).

For one property, give a particular assignment with $j$ ones among $k$ bonds conditional probability

$$
 \pi_k(x)=\frac{(\theta/2)^{\overline j}(\theta/2)^{\overline{k-j}}}
 {\theta^{\overline k}},\qquad
 a^{\overline s}=\prod_{i=0}^{s-1}(a+i).
\tag{2}
$$

Multiply independently over properties. The ratio upon adding a one to $l$ other bonds with $j$ ones is $(j+\theta/2)/(l+\theta)$. The two possible ratios sum to one. This proves normalization starting at the empty matching, consistency under deletion, and agreement with the rule for drawing a bit. The same distribution results from drawing one bias from a symmetric beta law of parameters $\theta/2,\theta/2$ for each property and then drawing independent bits given those biases [U319](../evidence/sources/U.md#u319). Thus even the equilibrium readings have a rival explanation involving a latent common parameter.

For a replacement the old and new words have the same conditional law given the other bonds. Averaging over the channels gives detailed balance on visible states. The product of (1) at the matching level and (2) is stationary for **every** positive $d$. With all rates positive any matching can dissolve and be rebuilt with any words. This rules out a need to select a special invariant sector in this finite process.

### Which participants reverse?

For one property write $w(c)$ for the normalized probability of a particular source choice $c$, $b(c)$ for its bit, and $p_x=\sum_{c:b(c)=x}w(c)$. For a replacement of $x$ by $y$, draw an incoming source $c$ without restriction. Also draw a return choice $a$ from the choices consistent with the departing value $x$. With $b(a)=x,b(c)=y$, the stationary flux factor is

$$
 p_x\, w(c)\,\frac{w(a)}{p_x}=w(c)w(a)
 =p_y\, w(a)\,\frac{w(c)}{p_y}.
\tag{3}
$$

Reversal exchanges the two choices and interchanges the departing and entering units. On a formation draw only the incoming choice. On dissolution draw only the return choice conditional on the deleted bit. The same cancellation applies. Include the geometry rates and multiply over properties to obtain detailed balance for the full marked process. The return choice does not affect the forward word. Its role in the reflected history is essential.

This construction has a cost. It allows a second participant or channel and conditional sampling from the population. One can draw proposals until the old value is matched. The mean number of proposals given the other bonds, averaged over the old bit, is $\sum_x p_x/p_x=2$ per property. The worst conditional mean can reach $2(l+\theta)/\theta$. Charging an actual time per search would modify the timing assumptions.

### A tempting single-partner law fails

In a replacement with $k\ge2$, nominate just one other bond uniformly. Copy its value with probability $1-\mu$ and otherwise take a fair innovation, where $\mu=\theta/(k-1+\theta)$. Even the complete movie of the matchings and their bits has the same law as before. Now reveal the nominee, without revealing whether it was used, and require the **same** nominee under reversal.

For one property the relative entropy of the stationary forward and reflected replacement observations at fixed $k$, in nats, is

$$
 D_k=\frac12\left(\frac{\theta}{1+\theta}-\mu\right)
       \ln\frac{2-\mu}{\mu}.
\tag{4}
$$

The expected log ratio of the two stationary state weights vanishes because both cuts have the same distribution. The nominee agrees with the new value with probability $1-\mu/2$ and with the old value with probability $1-\theta/[2(1+\theta)]$ from (2). Multiply this difference by the log odds of writing the nominee's bit. This proves (4). It vanishes at $k=2$ and is strictly positive for $k>2$. Revealing which donor was approached can expose a direction lost from the state trajectory. This is a comparison of marked probabilities. Inferring physical heat production would require a thermodynamic model [U323](../evidence/sources/U.md#u323), [T20](../evidence/sources/T.md#t20).

There is also a locality obstruction. Consider a resolved transition changing just one bit. Suppose the same set of consulted bonds is used under reversal, both directional rates depend only on them and the moving participants, and some other bond remains unexamined. Hold $k$ and all consulted values fixed. Changing the unseen bit changes the equilibrium ratio $(j+\theta/2)/(k-1-j+\theta/2)$ for a flip from zero to one. The two rates stay fixed, contradicting detailed balance for that channel whenever its rate is positive. This argument allows no hidden state carrying a count. The paired construction in (3) has a conditional normalization that depends on the population. A microscopic local account remains open.

## 4. How much information really comes from one event?

Choose $r\ge2$ distinct bodies uniformly at a stationary cut before reading anything. A cut with $K<r$ fails the population test. First condition on having enough. For one property, the probabilities of a common origin and of equal values are respectively

$$
 q_r=\prod_{j=1}^{r-1}\frac{j}{j+\theta},
 \qquad
 g_r=\prod_{j=1}^{r-1}\frac{j+\theta/2}{j+\theta}.
\tag{5}
$$

The second formula follows from (2) by considering the two constant assignments. For the first, temporarily attach a unique identity to each innovation in the analysis. A copied value inherits that identity. These identities are never available to a reader.

Consider the partition of a set of bonds by origin. A particular partition into blocks of sizes $s_1,\ldots,s_b$ has weight

$$
 \frac{\theta^b\prod_{i=1}^b(s_i-1)!}{\theta^{\overline k}} .
$$

On insertion the new member forms a singleton with probability $\theta/(k+\theta)$ or joins a block with probability $s_i/(k+\theta)$. Summing over its possibilities proves consistency under deletion and hence under delete-and-replace. This is the classical Ewens partition [U320](../evidence/sources/U.md#u320). The transition schedule for the geometry is independent of the marks. Given that schedule, these partition laws propagate separately for every property. In the stationary construction one can start at the last empty matching, which is reached almost surely in a finite irreducible chain. This argument identifies the partition with actual descent even if that visit is extremely remote. It requires no preparation at an empty state. One block on $r$ draws gives $q_r$.

Thus the probability all $m$ properties have a common origin **within each property** is $q_r^m$, and the probability all words agree is $g_r^m$. Different properties may originate in different events. Section 6 will require distinct encounters.

| Innovation weight | Three identical eight-bit words | All eight origins shared by the three | Mean age of one shared origin in the clock below |
|---:|---:|---:|---:|
| $1/512$ | 98.8364% | 97.6854% | 512.666 |
| $1/32$ | 83.2006% | 69.0592% | 32.649 |
| $1/4$ | 27.2491% | 6.5388% | 4.548 |
| $1$ | 2.3283% | 0.01524% | 1.361 |

The high agreement uses strong equilibrium correlations. At $\theta=1/512$, given agreement, the probability of common origins without any age requirement is about 98.8354%. The formula contains no $d$. The histories can still differ sharply in whether the recipients already existed.

### The age of an origin

Trace a single property backwards from the sampled bodies. The active lines are the distinct bonds still needed to explain the present answers. At a reversed replacement or dissolution of an active bond the choice that supplied the forward value has the unrestricted distribution after marginalizing the values. This follows directly by drawing the forward arrows independently of contents conditional on the geometry. Future choices of ancestry reveal no earlier bit values. When $a$ lines are active, each jumps at rate $1+d$. A donor on another active line merges the two. An innovation before all the lines meet rules out a common origin. A donor outside the set moves a line and preserves the count. This is the coalescing ancestry of a noisy voter process [U321](../evidence/sources/U.md#u321), [U322](../evidence/sources/U.md#u322).

For backward physical duration $t$ use the increasing coordinate

$$
 u(t)=\int_0^t\frac{1+d}{K(s)-1+\theta}\,ds
\tag{6}
$$

up to resolution. Here $K(s)$ is the count at backward age $s$ and is at least one while tracing. In $u$ units the merger rate is $a(a-1)$ and the innovation rate $a\theta$. These are constant until the next count change or resolution, even while $K$ varies. The winning probabilities reproduce (5). Conditional on success, the age in $u$ units has law

$$
 S=\sum_{a=1}^{r} Z_a,\qquad
 Z_a\ \text{independent exponential with rate }\lambda_a=a(a-1+\theta).
\tag{7}
$$

The exponential race time is independent of its winner. The last wait alone has mean $1/\theta$. This explains why high agreement can come with very old information. The coordinate in (6) is a tool for the calculation. It is unavailable to a body that sees only its own word. At finite size the ages for different properties can be correlated through the common replacement schedule.

## 5. Did the recipients already exist? · E2

Use the following success event $C$ at an ordinary cut.

1. There are at least $r$ bodies. Select $r$ before consulting their words.
2. Each of the $m$ properties comes from one common innovation for all $r$ bodies. The $m$ innovations occur in distinct encounters, strictly after all those bodies formed.
3. At each of those encounters, just after writing, none of the $2r$ units in the present sample belonged to any of the selected bodies or to the writing body. A unit may leave the pool and return later. The test demands genuinely disjoint material at the specified readings and origins.

The bodies can be tracked continuously by the retained member at every replacement. A current member absent at the origin must have entered subsequently. We require full turnover of the recipients after even the youngest origin. We allow paths through other bodies. A record can be temporarily elsewhere in the population before arriving at its present recipient.

**A general speed limit for this law.** For any $w>0$, $L>1$, let $B$ bound the chance that the population falls below $L$ during the last $w$ units of time, including too few bodies at the cut. Then

$$
 \Pr(C)\le B+e^{-rdw}
       +r!\left(\frac{(1+d)w}{L-1}\right)^{r-1}.
\tag{8}
$$

If the oldest origin is more than $w$ back, all $r$ present bodies must have survived for at least $w$. Their first backwards dissolution has rate $rd$. Otherwise the first property alone must have made $r-1$ mergers before $w$. Until a population exit their rates are at most $a(a-1)(1+d)/(L-1)$ at count $a$, regardless of $\theta$. Integrate their product over the ordered time simplex of volume $w^{r-1}/(r-1)!$. Stopping at the first exit justifies using this rate bound without conditioning on future population sizes.

When $nd\to\infty$, take $w=\sqrt{n/d}$ and $L$ a fixed fraction below $\kappa n$. For bounded $d$ the second and third terms vanish. The exponentially small population tail controls exits over this polynomial interval by the argument below. In particular, at fixed dissolution rate the probability tends to zero **even if the innovation weight is tuned with population size**.

### The transition when lifetime grows with population

Let $nd\to b\ge0$, $d>0$ and keep $r,m,\theta$ fixed. Then

$$
 \boxed{\lim_{n\to\infty}\Pr(C)
 =q_r^m\,\mathbb E\exp[-r b\kappa\max(S_1,\ldots,S_m)]}
\tag{9}
$$

for independent copies of (7). The expected number of body formations per unit time in the whole population tends to $b\kappa$ by stationary flux $d\,\mathbb E K$. The cost is particularly apparent per unit of matter. Formation per unit tends to zero.

**Why the independent clocks in (9) are valid.** On any fixed interval of time scaled by $\kappa n$, the fraction $K/n$ stays within any prescribed positive tolerance of $\kappa$ with probability tending to one. The stationary tail is exponential by (1). The expected number of exits is bounded by interval length times the population jump rate bound $nd$ times the stationary mass at or beyond the exit, by reversibility. The resulting error vanishes.

Track the counts of unresolved lines for each property. Stop on losing any sampled body or failing any property. While the population stays in range, the rates per scaled time of each merger and innovation converge uniformly as the tolerance shrinks to the rates used in (7). The rate of losing a sampled body tends to $rb\kappa$. Even if two lines of different properties occupy the same bond, a proposal resolves or merges both with probability $O(n^{-2})$ by independent channel choices. At most $mr$ bonds carry lines. Such coincidences have vanishing probability on this time scale. A simultaneous cohort loss and count change is also negligible since the loss rate is $O(1/n)$ and the conditional count-change probability is $O(1/n)$ in physical time.

These bounds suffice without assuming independence of the line locations. For each effective transition use a common dominating Poisson clock and accept at the appropriate conditional rate. The probability of different acceptances from the limiting clocks on a bounded scaled interval is bounded by its length times the sum of rate errors plus the coincidence and exit probabilities. The limiting races therefore run independently, including the clock for first cohort loss. After a large fixed interval the probability of any still unresolved race tends to zero by (7) or the corresponding earlier failure. This gives the factor involving the **oldest** origin.

To check the material condition first exclude an arbitrarily short initial interval in scaled time. The limiting successful origins have continuous positive ages. On the corresponding physical interval of length proportional to $n$, each surviving body makes arbitrarily many substitutions with high probability. The conditional member estimate in Section 6 then gives a vanishing chance of any forbidden overlap at the finitely many origins. Sending the excluded scaled duration to zero completes the proof.

| $b$ for $d=b/n$ | Limiting mean formations per time unit | Limiting success for three bodies and eight properties |
|---:|---:|---:|
| 0, approached through positive rates | 0 | 97.6854% |
| 0.000001 | 0.000000191 | 97.6075% |
| 0.0001 | 0.0000191 | 90.2544% |
| 0.01 | 0.00191 | 0.6385% |
| 0.1 | 0.0191 | 0.00000225% |

Here $\theta=1/512$. At exactly zero formation and dissolution the population sectors are disconnected. The first row is a limit from positive rates. High probabilities for selected groups do not measure the number of independent innovations available per unit time.

## 6. A finite comparison with no limiting approximation · E2 and E4

Fix $n=1{,}000{,}000{,}001$, $r=3$, $m=8$, $\theta=1/512$. Let $L=\lfloor n/8\rfloor$, $H=\lceil n/4\rceil$, $w=128$ and $T=2500n$. Compare $d=1$ with $d=1/(10^6 n)$. All probabilities below include the risk of too few bodies.

**Population.** Set $j=\lfloor n/6\rfloor$ and $h=\lceil 2n/9\rceil$. The ratio in (1) is at least $5/4$ through index $j-1$ and at most $3/4$ from index $h$. The stationary probability at or below $L$ or at or above $H$ is bounded by

$$
 5(4/5)^{j-L}+4(3/4)^{H-h}\le 9(4/5)^{1600}.
$$

For $d\le1$ the total rate of population changes is at most $n$. By equality of stationary entrance and exit fluxes, multiply the tail bound by $1+nT$ to cover any visit to the exceptional set over $T$. This is less than $10^{-30}$. Write $B=10^{-30}$.

**Ordinary lifetime.** Substitute $d=1$ in (8). Even one shared origin of the first property during all three lives has probability at most $0.000000000025166$.

**Long lifetime.** Start from $q_r^m$ and subtract the following failure bounds for the slow law. A union bound avoids assuming independence.

| Failure | Probability cap |
|---|---|
| Population leaves range or the initial sample fails | $B$ |
| A sampled body dissolves going backwards through $T$ | $rdT$ |
| A successful origin lies beyond $T$ | $mr\exp(-2\theta T/n)$ |
| A successful origin is younger than $w$ | $m\theta(1+d)w/(L-1)$ |
| Two origin events coincide before $T$ | $r\binom m2(1+d)T(\theta/(L-1))^2$ |
| Too few replacements in the recent interval | $r\Pr(\mathrm{Poisson}(w)<40)$ |
| Forbidden overlap of constituents at the origins | $2r^2\,2^{-40}+4rm(r+1)/(n-2H)$ |

For the late term, as long as a line is active, $u(T)\ge2T/n$ since $K\le n/2$ and $\theta<1$. Separate the last exponential of rate $\theta$ in (7). At argument $\theta$ the moment generating function of the other waits is bounded by $\prod_{a=2}^r a/(a-1)=r$ since $\lambda_a\ge a\theta$. The recent term bounds the intensity of the final innovation while exactly one line remains. For coincidences each pair of properties has at most $r$ common occupied bonds and needs two independent innovation choices at the same proposal. These rate estimates stop at population exit.

**A check on actual turnover.** Trace backwards, naming each continuing bond by its history of overlapping replacements. Expose the population schedule, which bodies change, and all donor and innovation indices. Leave hidden which endpoint is released and which free unit enters. These latter choices stay uniform because none of the exposed choices uses the individual names. A surviving sampled body has a rate-one substitution clock. Extend this clock after any loss when bounding the Poisson lower tail. The loss itself is already charged.

After 40 replacements the probability that any of the original $2r$ units stays continuously in a sampled body is at most $2r^2\,2^{-40}$ by the successive half chances and a union bound. A returned unit requires a separate estimate. At a specified earlier step, a given unit enters a particular changing bond with probability at most $1/(n-2H)$. Each further replacement halves its survival probability. At a newly formed bond the corresponding bound is $2/(n-2H)$. The recurrence $p'\le p/2+1/(n-2H)$ keeps the contribution from new entries below $2/(n-2H)$. A bond outside the original cohort starts with none of the current sample's units. The bound applies even to an origin time chosen by the exposed ancestry. Sum over $2r$ present units, $m$ origins and at most $r+1$ relevant bonds per origin. This proves the final term. It permits reuse elsewhere in the finite pool.

The resulting bounds are

$$
 \Pr(C\mid d=1)<2.52\times10^{-11},\qquad
 \Pr(C\mid d=1/(10^6n))>0.9679754 .
\tag{10}
$$

The mean life in the slow example exceeds $10^{15}$ replacement time units. The entire population then forms between $1.2499\times10^{-7}$ and $2.5001\times10^{-7}$ new bodies per time unit. This is a large assumed separation of rates. We did not derive such protection. The result is a counterexample to a claim that total turnover by itself forbids recording. It gives no reason to expect this success in ordinary matter.

### A much smaller exact test

For one property, drop the final replacement requirement and retain the requirement of a common origin strictly within the joint lives. Let the backward state be $(k,a,i)$ with $a$ active lines, $i$ on the $r$ tracked bodies. There are $k-r-a+i$ other inactive bodies. A reverse formation at rate $d\binom{n-2k}{2}/n$ adds one inactive body. Dissolving any cohort member at total rate $rd$ loses. Dissolving an inactive outsider removes it.

An active line on the cohort updates at rate one. An active outsider updates at rate one and also at rate $d$ upon reverse dissolution, reducing $k$ by one in the latter case. Remove the old line from its position. Of the donor choices with denominator $k-1+\theta$, weight $a-1$ merges with a surviving active line, $r-i$ moves to an inactive tracked body and $k-r-a+i$ moves to an inactive outsider. Weight $\theta$ succeeds for $a=1$ and fails otherwise. A dissolution ending a tracked body takes precedence over any mark at its birth.

Set the expected next change in success probability to zero with boundary values zero and one. Eventual absorption follows from the positive cohort loss rate. Solve the finite rational equations and average the values at $(k,r,r)$ against the normalized weights (1), assigning zero to $k<r$. For $n=11,r=3,\theta=2/3$ the probabilities at $d=1,1/10,1/1000$ are respectively 0.00134336, 0.04368427 and 0.13844539. The [certificate](../experiments/renewed_bodies.json) gives each rational value. A second check labels the bonds and sums over individual donor choices at every feasible subset.

## 7. Can a body keep the record without importing it again?

There is a serious loophole in (10). An object could drop its entire word many times and receive the right answers again just before we read it. Indeed, in the original rule *every* replacement redraws the word from outside the departing relation. No part of the previous word is needed for that draw. The high value in (10) establishes transmission through a population. It cannot establish continuous storage inside each body.

**A stricter test.** Require $C$ and a final interval of length $w>0$ on which all three bodies already have their answers, accept no new word, remain in existence and replace all their material. The union of their members at the start of this interval must be disjoint from the union at its end. Require all origins to be older than this interval. Other systems may read these bodies. We only forbid incoming updates of the words. The original rule has probability **zero** of passing, since turnover forces an update.

### A separate repair and its price

At each replacement redraw the whole word with probability $s$. Otherwise let the retained unit pass the existing word into the new relation unchanged. Mark this choice in the history. Such a transfer is reversed by the same transfer and preserves the visible equilibrium law. It requires a specific protected path through the shared member. This is an additional mechanism. In particular it assumes exact preservation during a handoff. It does not explain how a noisy material would implement it.

For fixed $0<s<1$, $w>0$ and $nd\to b>0$, let $A(b)$ denote the right side of (9). Then the limiting probability for the strict test is

$$
 \boxed{A(b/s)\,G(s,w),\qquad
 G(s,w)=\left[e^{-sw}(1-e^{-(1-s)w/2})^2\right]^r.}
\tag{11}
$$

Replacements that retain the word leave each line on the same continuing body. After dropping these transitions from the ancestry and measuring time in units of $1/s$, the redrawing law has dissolution rate $d/s$. Hence the factor $A(b/s)$. In the final window the first death probability is at most $rdw$, which vanishes. The probability of no redraw is $e^{-rsw}$. The other replacements occur at rate $1-s$ independently on each body. For each of its two positions the chance of at least one substitution is $1-e^{-(1-s)w/2}$ by Poisson splitting. The positions follow the old and new members through an exchange and have no physical labels. The probability that an expelled member returns to the chosen group within fixed $w$ vanishes by the member bound in Section 6.

To justify the product, run this last window backwards first. Conditional on the geometry at its older end, the earlier ancestry starts with $r$ distinct bonds. The limiting count rates in Section 5 are uniform for the typical population range, independently of which bonds remain. The chance of population exit remains negligible even when intersected with a successful final window. The ancestry and window requirements ignore all bit values. The older origin overlap estimate still applies, since time to any successful origin grows on the population scale. This proves (11).

Maximizing over the length of the window gives

$$
 w_*(s)=\frac{2\ln(1/s)}{1-s},\qquad
 G_*(s)=\big[s^{2s/(1-s)}(1-s)^2\big]^r .
\tag{12}
$$

Differentiate the logarithm in (11). The optimum satisfies $e^{-(1-s)w/2}=s$ and is interior for $0<s<1$. As $s$ increases, $G_*$ decreases by pointwise monotonicity of $G$. The lifetime factor $A(b/s)$ increases. At $s=0$ replacement never imports a word, so the sampled bodies cannot acquire a shared origin after their births. At $s=1$ no complete turnover is possible without an import.

**A bound over all fixed settings.** Keep the slow lifetime scaling $b=10^{-6}$ of (10). Even with perfect handoff, after optimizing both $s$ and $w$ the strict test has limiting probability between **69.0624% and 69.1564%**. The lower bound uses $s=(348/2048)^3\approx0.00490623$ and $w_*\approx10.68693$. For the upper bound split $[0,1]$ at $s_j=(j/2048)^3$. On each interval multiply the lifetime factor at the right endpoint by $G_*$ at the left, taking $G_*(0)=1$. The maximum of these outward bounds covers the continuum without a smoothness assumption. The envelope concerns (11) at fixed parameters. It is no universal bound on storage by other rules.

**Buy more time.** Choose $s=10^{-5}$ and lower $d$ further to $s/(10^6 n)$. At the same finite $n$ and $w=128$, success exceeds **96.41%** even in the strict test. In Section 6 extend the outer horizon to $T/s$. The population jump rates scale by $s$, so the exit budget is unchanged. In the ancestry and tie bounds replace $1+d$ of the original example by $s+d=s(1+1/(10^6 n))$. The recent-origin term can only decrease. Cohort loss over the extended horizon has the old cap. Total substitution still has rate one. Subtract $rsw$ for any redraw in the final window and $4r^2/(n-2H)$ for returned units at its older end. The bound on uninterrupted membership already covered the last window. From the previous rounded lower bound this gives

$$
 0.967975418357370-rsw-\frac{4r^2}{n-2H}>0.96413534 .
$$

Mean lifetime now exceeds $10^{20}$ substitutions. This rescue separates the source of long-lived identity from the rate of handoff by assumption. Whether one local physical interaction could produce both time scales is unresolved.


## 8. Do the answers identify an event, an order or a past?

### Change the cause

In the successful cases, fix the geometry, every forward donor choice and every innovation location. Invert one of the common innovation bits. Each of the $r$ bodies changes exactly that entry, since each copying path ends at that source. There is no need for a simultaneous intervention on the readers. Return choices in (3) must be generated consistently with the changed history. This is a comparison between alternatives in the forward model.

The origin is selected by tracing the sampled answers. Its value was never used in the selection. This asks whether **some** common innovation explains each property. It does not ask what fraction of the population receives a particular event nominated in advance. A useful check is the overall rate of innovation. At $k>0$ each property has mean incoming innovation flux $k(1+d)\theta/(k-1+\theta)$ at a cut counted by its *post-transition* population, using the reverse replacement and dissolution rates. Average with the stationary weights. For small $d$ and large $n$ this approaches $\theta$ per unit time per property, across the whole population. Less frequent innovation makes consensus easier.

**Remove the coupling.** Give the local encounter two independent fair alternatives with the same statistics. Designate the first as the physical input under test and make the writing rule use the second. The observed sequence of words, donor indices, apparent agreement and geometry has exactly the same law, excluding direct access to those two alternatives. In the disconnected case changing the first alternative has no effect. Conditional on the shared routes, the chance of recovering all $m$ designated values from the copied substitutes is $2^{-m}$. At $m=8$ only 256 of 65,536 ordered input and substitute pairs match. No fixed substitute passes both the original and an inverted input. A still simpler simulation draws each new bit from the probability in (2) using the count alone. It reproduces the visible process without any particular donor. A statement of actual origin needs a specified coupling or an intervention.

**Does a fresh choice always change something?** A fresh fair bit can equal the old one. If all eight origins are replacements, asking in addition that every origin change the previous value at the writing body costs a factor $2^{-8}$. Condition on the geometry and copy choices, without seeing the fair outcomes. At a specified origin the old bit is fixed by earlier choices in that property, while the new bit is independent and fair. Different properties have independent draws. The strong success probability in (10) concerns causally variable contents, including repetitions.

**Disturb the copying.** Add local innovation weight $\epsilon n$ to each conditional update and change its reverse consistently. The equilibrium law (2) changes with it. For any fixed $\epsilon>0$ the common-origin probability is now $O(n^{-m(r-1)})$ by (5). At the size in (10), $\epsilon=10^{-6}$ gives an upper bound of $2.51\times10^{-46}$. This tiny weight per unit gives a nonvanishing chance of spontaneous replacement of information at each copy in a large population. The long-lived objects still exist. Descent of the whole word fails. This perturbation replaces ancestry, even when the redrawn bit happens to agree.

### The missing chronology

On $C$, let $\Pi$ be the true order of the $m$ labelled origin encounters. The eligibility test treats all properties alike and uses no bit values. Permuting property names leaves the probability of each ordering the same. Conditional on geometry, copy choices and origin locations, the $m$ common values are independent fair bits. The sample's words therefore give no information about $\Pi$. Even pooling them gives

$$
 \Pr(\widehat\Pi=\Pi\mid C)\le\frac{1}{m!}.
\tag{13}
$$

The target distinguishes the events by which property they generated. This is stronger than guessing a string of zeroes and ones with repeated values. Neither the full sequence of observed renewals nor dated interactions are supplied to the readers. The claim is about their terminal words. A convention that one property is read first cannot establish which was written first.

**A separate repair.** Allow an extra physical register with $D$ possible readings, available jointly in addition to the words. For each word there are $m!$ equally probable orders. Summing over readings gives success at most $\min(1,D/m!)$, since each reading can contribute at most $1/m!$ to an optimal decision. Perfect recovery of eight events needs at least 40,320 distinguishable additional states, or 16 binary places at fixed length. Supplying the actual permutation attains the counting bound. This says nothing about whether the law can generate or maintain such a register. A record of the most recent replacement dates would date the carriers, whereas the ancestry can extend much further back.

### The same objects can pass both temporal tests

Apply the complete test $C$ on the reflected history, exchanging the two choices in (3). Keep the very same group. Let $p$ be the probability of success conditional on the entire current configuration and group, zero when the group cannot be formed. In a stationary Markov process the histories on opposite sides are conditionally independent given that state. The marks belong to transitions and are sampled as in (3). Reflection gives the same conditional success probability on each side. Thus

$$
 \Pr(C_{\rm past}\cap C_{\rm reflected})=\mathbb E[p^2]
 \ge(\mathbb E p)^2>0.9369764
\tag{14}
$$

in the slow example. The strict finite handoff example passes both sides with probability above 92.95% by the same argument. Each set of origins produces the very same terminal word when read in its own orientation. No observer at the cut has been given the future innovations of the **forward** process. The reverse sources are return choices for that process. A number describing both directions is meaningful only after specifying precisely what reverses.

### Population versus one history

The finite probabilities average over stationary cuts and groups sampled within them. They imply a weaker statement about individual cuts. Let $A$ be the fraction of eligible groups passing the full history test at a given cut, counting zero if there are too few bodies. Then $\Pr(A<0.9)\le(1-\mathbb E A)/0.1<0.321$ in the slow example. One must not take 96.79% as a lower bound on every cut, or convert the claims into independent votes from three readers. A single error before their lines split can affect all of them.

## 9. Prior work, calculation and checks

Partial matchings on a complete graph, exchangeable draws from a Pólya urn, the Ewens partition, voter duality and neutral population models are established ingredients [U318](../evidence/sources/U.md#u318)–[U322](../evidence/sources/U.md#u322). In particular equation (5) is familiar from models of common descent. There is also extensive work on the distinction between visible and resolved dynamics in studies of irreversibility [U323](../evidence/sources/U.md#u323), [T20](../evidence/sources/T.md#t20). We make no priority claim. The question pursued here is how those ingredients interact when bodies form, their membership changes, their lives end, and the source must be varied or reversed while a group is tested for a shared history.

**Numerical procedure · E4.** The [program](../experiments/renewed_bodies.py) enumerates the labelled matchings for one property at $n=3,5,7$ and checks rational fluxes in both directions with $\theta=2/3,d=3/5$. It sums over equivalent partner choices by symmetry. At $n=7$ there are 1,303 states and 76,524 directed marked transitions counted with multiplicity. It constructs origin partitions through seven draws, solves the 11-unit finite problem, tests the substitute words, and calculates the finite bounds. No data were fitted and no histories were sampled.

For (9) write $G$ for the distribution function of (7). Partial fractions of the product of exponential Laplace transforms give

$$
 G(t)=1-\sum_a e^{-\lambda_a t}
 \prod_{j\ne a}\frac{\lambda_j}{\lambda_j-\lambda_a}.
$$

For $z=rb\kappa>0$ integrate $z e^{-zt}G(t)^m$ over positive time. Each term $c e^{-ut}$ of the expanded power contributes $cz/(z+u)$. At $z=0$ the expectation is one. The calculation uses exact fractions and Arb enclosures at 192 and 288 bits, with outward rounding on the published bounds.

The [independent implementation in the verifier](../tools/verify.py) checks the limiting probability by an alternative race. With $c_a$ properties still at count $a$, total effective rate including failure is $z+\sum_a c_a\lambda_a$. In the numerator a success step moves one count $a$ to $a-1$ at rate $c_a a(a-1)$ for $a>1$, or finishes the last line at rate $c_1\theta$. Recurse from the empty list with value one. It repeats the race and the separate turnover calculation on all 2,048 grid intervals used to bound (11). It also checks the rational certificates by individual donor indices, recomputes finite errors in decimal arithmetic, and verifies the counts and reversal comparison. See the [reproduction guide](../REPRODUCING.md). These are internal checks. Neither physical implementation nor external replication is claimed.

## 10. What survives across the eight directions?

| Direction | What the test established | What remains open |
|---|---|---|
| Underlying structure and dimensions | A relation can persist through a succession of different material supports. | Access to any free unit and any donor is supplied. There is no dimension, physical distance, speed or force law. |
| Time | The duration of a body and the age of a fact can differ by orders of magnitude. | A common stochastic parameter and a large lifetime ratio are inputs. Equations (13) and (14) defeat automatic chronology and orientation. |
| Quantum observation | Several disjoint systems can carry the same classical alternative with a specified counterfactual response. | There is no derivation of quantum amplitudes, incompatible tests, outcome probabilities or a unique outcome. |
| Consciousness | Copying and answering can occur in a system with no model of awareness. | No observation of subjective experience follows. |
| Self and memory | Continuous material overlap and informational descent are separately measurable. | Tracking by overlap is an operational choice. It gives no criterion for a continuing subject. |
| Local access | One body can read all the common values on a successful trial. | A local word cannot certify provenance, order or temporal side. Independently readable records can share errors. |
| Causation and agency | A controlled change of one innovation distinguishes a real transmission from an independent substitute. | No autonomous agent chooses that intervention. Contact identities can conceal extra assumptions about reversal. |
| Ontology | A single stochastic generator connects formation, persistence, information and the cost of renewed records. | A count-based simulator has the same visible histories. Statistical unity cannot decide what fundamentally exists. |

**Verdict.** The joint lifetime law, finite counterexample and reversal comparison are conditional mathematics (E2) using established probability theory (E3) and numerical checks (E4). No new physical observation (E1) has been made. The conjecture that renewal can sustain several disjoint, causally responsive records survives under demanding conditions. The stronger proposal that renewal by itself generates their time order and a common arrow fails. A universal foundation remains conjectural (E6). The identification of a persistent relation with a subject remains philosophical (E7).

**Next discriminating test · E5 within a proposed model.** Can *one local interaction* protect a continuing body, produce ordered records and pay for reversible transmission? Replace the global donor draw and the small independent dissolution parameter with exchanges among actually adjacent units. Require formation, replacement and propagation to follow from those same rates. Select recipients before reading and count correct order across complete turnover, including losses. Keep a control with identical visible motion that disconnects the designated event. Reverse the resolved contacts. A durable record of order that still reads equally well on both sides would leave the arrow problem open.
