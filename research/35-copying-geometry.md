# What kind of space can carry reversible copies?

**Research note 35 · 29 December 2026 · v0.2.0-alpha.35**

[Figure](../figures/copying-geometry.svg) · [Program](../experiments/copying_geometry.py) · [Numerical results](../experiments/copying_geometry.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

**Could the same local interactions hold bodies together, spread the news and let distant bodies agree on a past?** We test a universe in which every replacement takes its state directly from one neighbour or generates a fresh value. The stationary law must allow the same histories in reverse. No special initial slice is selected.

A striking difference appears even on a line where the rule works. Look at two sites 1,000 steps apart. With one choice of noise their readings descend from the very same event about **99%** of the time. Now pick a new event before seeing any descendants. Even with unlimited time and a free choice of recipients, the probability it ever leaves two simultaneous copies that far apart is **below 0.1%**. Rare families of copies occupy a disproportionate share of the places and times we can sample.

The rule also places severe restrictions on possible spatial relations. A binary field can use a ring. A three-valued field on that same ring can violate reversibility in just four moves. On large cubic grids we calculate how much even the best reversible replacement must change the odds. On the surviving line, spatial patterns can give a weak indication of relative age. Two regions may still share eight causes and have very little chance of placing them in order. The same evidence is available on reflection.

![The geometry of reversible copying, the chance of ever spreading a chosen event and the chance of finding shared causes at a stationary instant.](../figures/copying-geometry.svg)

## 1. A candidate foundation and its possible defeat · E6

Suppose the universe consists of interchangeable units and reversible changes in their relations. A body would be a persistent pattern sustained by those changes as its material turns over. Contact would define proximity. The cost of transmitting a change could define distance. Relative progress of local changes might give clocks. Information would reside in which alternatives can be distinguished after a substitution. Older events might leave wider patterns, so several patterns of matter might reconstruct the same order without receiving a date. Recurrent use of those records could support feedback and a continuing self.

This leaves major debts. Why would readers identify one temporal side as past? Where would interference, incompatible questions and probabilities for individual outcomes come from? Why would any such process feel like something? We cannot count retention, successful feedback or a stable name as an explanation of experience.

**What could defeat it?** If a local transfer that preserves information cannot operate reversibly in an extended network with branching paths, that transfer cannot be the whole foundation. Even in a surviving geometry, success requires more than equal readings. Select an occurrence before it spreads, vary it, cut its transmission, replace the recipients' material and test order independently at both ends. If comparable histories exist on both temporal sides, the proposed source of a common direction fails.

[Note 34](34-renewed-bodies.md) achieved reliable common content with global contact, exceptionally long lifetimes and a separate handoff. Here we give up the global donor pool. We grant continuing positions so a failure cannot be blamed on the disappearance of a recipient. This is a concession on the emergence of matter. We vary the allowed contacts, then ask how much history this favourable model can supply. The strongest rival in the geometric test may use an arbitrary equilibrium interaction involving the entire system.

## 2. What counts as a reversible transfer? · E2 and E3

Take a finite set of positions. At a renewal, position $i$ receives a replacement with label $a$ among $q\ge2$ possibilities, with probability

$$
 p_i(a\mid x_{-i})=
 \frac{\alpha_{ia}+\sum_{j\ne i} w_{ij}\mathbf 1\{x_j=a\}}
 {\sum_c\alpha_{ic}+\sum_{j\ne i} w_{ij}}. \tag{1}
$$

Every $\alpha_{ia}>0$ and $w_{ij}\ge0$. The weights can be unequal or directed. The positive renewal rate may depend on the other positions and must be independent of the label being replaced. A renewal can return the same label. In the homogeneous case each site renews at rate one, copies a uniformly selected neighbour with probability $0<\mu<1$ and otherwise draws a uniform value locally with probability $\epsilon=1-\mu$. Isolated sites draw locally.

There is no distinguished sender, reader or initial time. We supply a graph of roles, an alphabet, a random source in the form of local draws, a probability law and continuous stochastic time. A draw is an event even if it repeats the previous sign. Reading its causal ancestry requires the proposal history. We use statistical time reversal of stationary paths with time-even labels. A closed, deterministic, invertible microscopic dynamics would require a separate derivation.

Let $\pi$ have full support. Detailed balance for the two directions of a single replacement forces

$$
 \frac{\pi(x_i=a,x_{-i})}{\pi(x_i=b,x_{-i})}
 =\frac{p_i(a\mid x_{-i})}{p_i(b\mid x_{-i})}. \tag{2}
$$

Consequently a change at $j$ in the log odds at $i$ must equal the corresponding change at $i$ in the log odds at $j$. Both are the same mixed difference of $\log\pi$. All such rectangles suffice. Integrate the log ratios along a path from a fixed reference configuration. The rectangles allow interchange of adjacent changes on different sites. Successive changes on the same site telescope. The result depends only on the endpoint and gives a positive joint law after normalization. This is a form of the [cycle criterion](https://arxiv.org/abs/2003.05779v2) (U327).

**The participants in a renewal.** When (2) holds there is a local construction of reversible marked paths. Let $u_c$ be the normalized probability of a proposal channel $c$, either a particular neighbour or a particular local draw. Given the surroundings, the sum over channels producing label $x$ is $p_x$. For an update from $x$ to $y$, sample a channel $c$ producing $y$ in the ordinary draw and a return channel $a$ producing $x$ with conditional weight $u_a/p_x$. The stationary weight with the surroundings and renewal rate factored out is

$$
 p_x u_c\frac{u_a}{p_x}=u_cu_a.
$$

It is symmetric when the channels exchange roles. This charges an extra conditional choice. Keeping a single physical donor fixed under reflection can fail even if (2) holds, as in [note 34](34-renewed-bodies.md). The proofs of impossibility below already apply before imposing any constraint on return channels.

## 3. The contact graph is constrained by the alphabet · E2

**Classification.** On each connected component, (1) with detailed balance permits only the following undirected supports.

| Labels | Possible connected supports with adjustable parameters |
|---|---|
| Two | Complete graph, path or simple cycle, including the single site |
| Three or more | Complete graph only. On each component of size at least two, rescaling individual rows gives one common vector of base weights and one common contact weight. |

For a **fixed common** copying probability and uniform local draws the entire list is complete graphs plus binary cycles. A path of three or more sites then fails. The general binary list describes which supports admit some parameters. For specified parameters the rectangle test remains necessary and sufficient.

**Proof.** Positive influence must be reciprocal. Changing $j$ from $b$ to $a$ strictly increases the log odds for $a$ over $b$ at $i$ if $w_{ij}>0$. Its mixed difference at $j$ would be zero if $w_{ji}=0$. On an edge $ij$, with $u_c$ now denoting total weight at $i$ from neighbours of colour $c$ other than $j$, the increment is

$$
 \log\left(1+\frac{w_{ij}}{\alpha_{ia}+u_a}\right)
 +\log\left(1+\frac{w_{ij}}{\alpha_{ib}+u_b}\right). \tag{3}
$$

For three or more colours suppose $k$ touches $i$ but does not touch $j$, with $k\ne j$. Change $k$ from a third colour to $a$. The first term decreases strictly, the second is unchanged, and neither term of the corresponding expression at $j$ changes. This contradicts the rectangle test. Every component is therefore complete.

Set all other sites to a third colour. For every pair $a,b$ the sum of the two single-colour terms in (3) with $u_a=u_b=0$ agrees across the edge. With at least three colours these pair sums determine every individual term by adding two sums and subtracting the third. Thus $w_{ij}/\alpha_{ia}=w_{ji}/\alpha_{ja}$ for every $a$. Rescale each row so its base weights have sum one. All rows in the component now share the same base vector and edge weights are symmetric. Change a third site $k$ to $a$ and compare (3) again. Strict monotonicity gives $w_{ik}=w_{jk}$. Triangles enforce a common weight $w$ throughout. For sufficiency use the joint weight

$$
 \pi(x)\ \propto\ \prod_a\prod_{\ell=0}^{n_a(x)-1}(\alpha_a+\ell w),
$$

where $n_a$ counts labels. Its single-site ratios are (2).

For two colours put $S=\sum_{k\ne i,j}w_{ik}$, $u_a=u$ and $u_b=S-u$. Expression (3) is strictly convex in $u$ and symmetric about the point where the two denominators agree. Indeed $\log(1+w/t)$ has second derivative $w(2t+w)/(t^2(t+w)^2)>0$. An exclusive neighbour $k$ would require equal values at $u$ and $u+w_{ik}$ for every background with $k$ initially in $b$. Their midpoint must be the symmetry point. Any further neighbour of $i$ would move that midpoint. Hence $i$ has degree two and $\alpha_{ia}=\alpha_{ib}$.

At a vertex of degree at least three, every pair of neighbours must therefore be adjacent. Each neighbour then also has degree at least three and its own neighbours form a complete graph. This prevents any edge leaving the first closed neighbourhood. Components of maximum degree two are paths, cycles or isolated vertices.

For sufficiency on paths and cycles use the weight $\exp(J\sum_{ij}\sigma_i\sigma_j)$ over undirected edges, $\sigma_i=\pm1$, $J>0$. The conditional mean is $\tanh(J\sum_{j\sim i}\sigma_j)$. This equals the average neighbour sign times $\tanh(2J)$ at degree two and times $\tanh J$ at an endpoint. At fixed common $\mu$ a degree-one endpoint would have twice the mixed increment of the adjacent degree-two site. This explains the sensitivity to opening a ring observed by [Caddeo and Lubetzky](https://arxiv.org/pdf/2507.16188#page=2) (U326). The binary line uses the familiar [Glauber interaction](https://doi.org/10.1063/1.1703954) (U328).

**Hidden motion and changing geometry.** Suppose a larger stationary time-reversal invariant process projects to time-even labels and a time-even graph. The mean stationary flux between any two visible states equals its reverse by pairing reflected paths, including any reversal of hidden velocities. Divide by the probability of the starting visible state to define effective rates. For transitions at a fixed graph that change just one label, (2) still follows if those effective rates obey (1), even when the visible process has memory. This argument requires full support at that graph and finite fluxes. Simultaneous rewiring, forbidden configurations, time-odd observables or rates conditional on more than the visible state can change the question.

## 4. A four-step check on a published claim · E2 and E4

[Hase, Tomé and de Oliveira (2010)](https://doi.org/10.1103/PhysRevE.82.011133) (U324) give the transition rate in Eq. (3) and extend a reversibility statement to one dimension after Eq. (10). See the [journal text, p. 011133-3](https://fig.if.usp.br/~oliveira/PRE_82_011133_2010.pdf#page=3) and [preprint, p. 4](https://arxiv.org/pdf/1002.1842#page=4). The unrestricted one-dimensional statement needs a qualification for $q\ge3$. Take a periodic line of four positions and write $a=(1-\mu)/q$, $b=\mu/2$. Follow

$$
 0002\ \to\ 0102\ \to\ 0112\ \to\ 0012\ \to\ 0002.
$$

The product of the four rates is $a(a+b)^3$. The reverse product is $a^2(a+b)(a+2b)$. Their ratio exceeds one by $b^2/[a(a+2b)]$. The same discrepancy works on a longer line with the two outer neighbours held at 0 and 2. For $q=3,\ \mu=3/4$, picking a site uniformly gives numerators $(2,11,11,11)$ and $(2,11,2,20)$ over 96. The ratio is **121/40**. The exact stationary solution for all 81 states has nonzero currents on **264 of 324** undirected single-change edges.

This check concerns only the scope of that statement. The binary chain survives. The published higher-dimensional failure of detailed balance and the correlation calculations are separate issues. [Hase and colleagues (2006)](https://arxiv.org/abs/cond-mat/0602318) (U325) already treated the binary lattice obstruction. We make no priority claim.

The program uses the edge rectangle test at $\mu=3/4$ for every connected labelled simple graph through six vertices. One failed rectangle suffices to reject a graph. Colour permutation fixes the first change to $0\to1$.

| Sites | Connected graphs | Binary passes | Three-colour passes |
|---:|---:|---:|---:|
| 2 | 1 | 1 | 1 |
| 3 | 4 | 1 | 1 |
| 4 | 38 | 4 | 1 |
| 5 | 728 | 13 | 1 |
| 6 | 26,704 | 61 | 1 |

These are combinatorial counts. No probability measure over possible universes has been inferred.

## 5. How much must a reversible three-dimensional law change? · E2 and E4

A single failed cycle might signal a tiny discrepancy. Allow **any** positive equilibrium distribution, even with nonlocal many-body interactions, on a periodic binary cubic grid. Let $h=k-3$ where $k$ of the six neighbours are positive. The desired log forward to backward flip-rate ratio for a change from minus to plus is

$$
 F_h=\log\frac{3+\mu h}{3-\mu h}.
$$

For axial length $L\ge4$ even and both transverse sizes multiples of ten, let $E_L$ be the infimum over those distributions of the **largest absolute error** in this log ratio over all configurations and sites. Use natural logarithms. We obtain

$$
 E-\frac{F_3-2F_2+F_1}{5L}\ \le E_L\le E,
 \qquad E=\frac{2F_3-3F_2}{5}. \tag{4}
$$

The limit is sharp, including along cubic tori of side divisible by ten. This is a worst-case criterion. It gives no lower bound on typical error under a particular distribution.

**Upper bound and a repair.** The Ising interaction of section 3 has log ratio $4Jh$. Choose $J=(F_3+F_2)/20$. Errors at $h=2,3$ have opposite signs and magnitude $E$. Strict convexity on the positive side puts $F_1$ below $4J$. The other required inequality is $F_3-4F_2+5F_1\ge0$. Expand $F_h=2\sum_{j=1,3,\ldots}(\mu h/3)^j/j$. The factors $3^j-4\cdot 2^j+5$ vanish at 1 and 3 and are positive thereafter. Oddness covers the remaining cases. This repair responds nonlinearly to the collective neighbourhood. A single randomly chosen donor no longer describes it.

**Lower bound against every rival.** Log ratios from any joint law sum to zero around a closed path. Start with all signs negative. Change every sign to positive in the order below, then to negative in the very same order. The desired signed log ratios add equally on both passes. Thus their mean on one pass bounds the maximum absolute error from below.

1. Mark the columns parallel to $x$ satisfying $y+2z=0\bmod 5$. The four transverse steps change the residue by $1,-1,2,-2$. Thus every unmarked site touches exactly one marked column transversely. No two marked columns touch transversely.
2. Visit all marked sites in order of increasing $x$. In each column there are zero neighbours already changed at its first site, one at each interior site and two at the last.
3. Visit the unmarked sites of odd coordinate sum, then those of even sum. These classes have equal sizes. Each odd site has one previously changed neighbour. Each even site has six.

For transverse size $10\times10$ the histogram from zero to six neighbours already changed is $(20,60L-40,20,0,0,0,40L)$. Larger transverse sections repeat it. Multiply by $F_{k-3}$, sum and divide by $100L$ to get the left side of (4). This leaves no room for a better limiting uniform fit even by changing interactions arbitrarily far away.

| Copy probability | Lower bound, $L=1000$, rounded down | Limiting error $E$ | Limiting worst odds factor $\exp E$ |
|---:|---:|---:|---:|
| 0.5 | 0.02354 | 0.02356 | 1.024 |
| 0.75 | 0.11914 | 0.11920 | 1.127 |
| 0.9 | 0.34584 | 0.34600 | 1.413 |
| 0.99 | 1.16538 | 1.16595 | 3.209 |
| 0.9999 | 2.99438 | 2.99586 | 20.002 |

**Another repair.** Put three independent binary fields on the grid. Let each copy only along one of the three axes. The product of reversible chains is reversible and the union of all allowed edges is cubic. Follow a single changed draw, however, and its two transverse coordinates are invariant under every possible copy. It can never go around a corner. A preassigned decomposition into axes and a coupling between fields would be additional ingredients. Neither this example nor (4) selects our spatial dimension.

## 6. Follow an event in both directions · E2 and E3

Take the infinite binary line, rate one, in the stationary Ising law of section 3. Write

$$
 \rho=\tanh J,\qquad \mu=\frac{2\rho}{1+\rho^2},\qquad
 \epsilon=\frac{(1-\rho)^2}{1+\rho^2}.
$$

Generate a snapshot with one fair anchor sign and independent products of adjacent signs of mean $\rho$ on both sides. The conditional probabilities are exactly (1). There is no specially prepared time. Low noise supplies strong alignment throughout the stationary population. In particular the entropy per additional sign in bits is the binary entropy of $(1-\rho)/2$, very small for the long ranges below. The ordered regime has a price even without a low-entropy initial boundary.

**Which event?** Follow incoming copy proposals backwards to the first fresh draw. Changing that draw's value while holding all later ordinary proposals fixed flips every descendant and only those descendants. Two sites have the same origin if these paths terminate at the very same draw. Matching signs alone are insufficient. This use of merging paths with termination follows the [noisy voter construction](https://arxiv.org/abs/2112.01478) (U321).

### Start with the two records

Each path jumps left or right at total rate $\mu$ and terminates at rate $\epsilon$. Until they meet, the two paths are independent. After they meet they coincide. Write $H$ for the time to meet if neither terminates, starting at distance $D$. Its Laplace transform solves the first-step recurrence

$$
 (s+2\mu)L_D(s)=\mu[L_{D-1}(s)+L_{D+1}(s)],\qquad L_0=1.
$$

For $s>0$ boundedness selects

$$
 L_D(s)=R(s)^D,\qquad
 R(s)=1+\frac{s}{2\mu}-\sqrt{\left(1+\frac{s}{2\mu}\right)^2-1}.
$$

Both paths must survive to $H$. Thereafter the remaining age is exponential of rate $\epsilon$. Conditional on sharing, the mean time to meet is $-\partial_s\log L_D(s)$ evaluated at $2\epsilon$. Hence

$$
 \Pr(\text{same origin})=L_D(2\epsilon)=\rho^D,\qquad
 \Pr(\text{same sign})=\frac{1+\rho^D}{2},\qquad
 \mathbb E[T\mid\text{same origin}]=
 \frac1\epsilon+\frac{D}{2\sqrt{1-\mu^2}}. \tag{5}
$$

If $\xi=-1/\log\rho$ grows, the first term alone is asymptotic to $2\xi^2$. For $D>0$ the probability of sharing an event younger than $t$ is at most $t\epsilon\rho^D\le 4t/(e^2D^2)$. Use $1-\rho\le-\log\rho$ and maximize $u^2e^{-Du}$. Long range can come with very old news.

### Start with one occurrence

Pick a typical fresh draw at the origin before any later proposals, independently of its future. Let $S_D$ mean that **at some later instant** two of its actual descendants are at least $D$ steps apart. Allow a search everywhere over the whole future. Then

$$
 \Pr(S_D)\le \frac{1}{D+1}. \tag{6}
$$

To see this, keep all copy arrows and suppress all subsequent fresh draws. Membership in the original family can only increase under this coupling. Its enlarged set is an interval until extinction. Each boundary moves out or in at rate $\mu/2$ per direction. Even at size one the total upward and downward rates are each $\mu$. This is the classical one-dimensional voter interval argument ([Durrett, chapter 7, section 7.2](https://sites.math.duke.edu/~rtd/DoG/Chapter7.pdf#page=6), U329). Starting at size one, the fair walk hits $n=D+1$ before zero with probability $1/n$, by solving the linear difference equation with endpoint values zero and one. A span of at least $D$ in the real process requires that hit in the enlarged one.

For a lower bound insist on **no** fresh draw inside the family before the hit. At size $k$ the extra failure rate is $k\epsilon$. With $f_0=0,f_1=1$ solve

$$
 f_{k+1}-f_k=f_k-f_{k-1}+k(\epsilon/\mu)f_k,\qquad
 \frac1{f_n}\le\Pr(S_D)\le\frac1n. \tag{7}
$$

The normalized solution $f_k/f_n$ gives this stricter success probability from $k$. The bounds meet as noise vanishes at fixed $D$. A useful simpler lower bound is $1/n-(\epsilon/\mu)(n^2-1)/12$. The expected time spent at $k$ before absorption from one is $(n-k)/(\mu n)$, obtained by solving the discrete Poisson equation with a unit source at one. Multiply by $k\epsilon$ and by the remaining success probability $k/n$, sum, and use $1-e^{-x}\le x$.

For $\rho=0.99999$ and $D=1000$, (5) gives $0.99004978$ whereas (7) puts the prospective chance between **0.0009948383864753** and **$1/1001$**. In eight independent layers, choosing one fresh draw per layer independently of subsequent transmission gives probability at most $1001^{-8}<10^{-24}$ that all eight ever achieve this spread, even at eight different times. A retrospective test of eight shared roots at the two fixed tips gives **92.31%**. This comparison implements the selection concern of [note 28](28-shared-ancestry.md) in a spatially extended process.

### Why the answers differ

Let $N_D(t)$ count positions $i$ for which both $i$ and $i+D$ descend from the chosen draw at age $t$. In stationarity,

$$
 \epsilon\,\mathbb E\!\left[\int_0^\infty N_D(t)\,dt\right]=\rho^D. \tag{8}
$$

Count all possible common draws for one fixed pair now. There is exactly one on success and none otherwise. Draws occur at rate $\epsilon$ per site. Condition on one at site $j$ and age $t$, leaving subsequent independent proposals unchanged. Translate to the origin, sum over $j$ and integrate over $t$. All terms are nonnegative. This gives the left side, and (5) gives the right side. The integral vanishes off $S_D$. Each ordered pair here has a fixed separation and a designated left endpoint. In the numerical example its mean conditional on spread is at least **$1.98\times10^{13}$** in units of number of pairs times time, by (6). A snapshot weights events by how many suitable pairs they occupy and for how long. A sample of new events gives each occurrence one vote.

## 7. Can the spread itself tell time? · E2 and E4

Take two independent binary layers. In each layer the target is the age $T$ of the actual draw behind position zero. Ask which of those two draws happened earlier. The reader receives the current signs at zero and at $D$ in both layers. It has no timestamps or proposal history. Prefer the layer whose two signs agree if the other pair disagrees. Break ties fairly.

The sign product has conditional mean

$$
 K_D(t)=\mathbb E[e^{-\epsilon H}\mathbf 1\{H<t\}\mid D]
 \quad\text{given }T=t.
$$

The first path's survival up to its draw is now fixed. Its motions are independent of the termination clock. The probe still has to survive until meeting, which must occur before $t$. Distinct roots have independent signs. Thus $K_D$ is nondecreasing. At $D=0$ use $K_0(t)=1$ for $t>0$.

Given the ages, the score is one half plus a quarter of the difference in $K$ between older and younger. The minimum of two independent exponential ages has survival $e^{-2\epsilon t}$, and the maximum has survival $2e^{-\epsilon t}-e^{-2\epsilon t}$. Integrate both against the meeting law with its probe survival factor to obtain

$$
 A_D=\frac12+\frac12\big[\rho^D-R(3\epsilon)^D\big]. \tag{9}
$$

This rule is optimal for these four signs. With fair independent anchors their only age dependence is in the two products. Agreement raises the likelihood of older ages and identical products leave the two ages exchangeable. At $\rho=0.99$ the score is **50.11%** for $D=1$, **53.72%** for $D=90$ and **50.53%** for $D=400$. Almost uniform signs remove local contrasts. Very distant signs lose contact.

In the scaling $\rho=e^{-c/D}$ with $D\to\infty$, the exponent $-\log R(3\epsilon)$ equals $\operatorname{arcosh}(1+3\epsilon/(2\mu))\sim\sqrt{3/2}\ c/D$. Thus the score tends to $(1+e^{-c}-e^{-kc})/2$ with $k=\sqrt{3/2}$. Its maximum in this scaling occurs at $c=\log k/(k-1)$ and is **53.7227%**. This is a positive test for a specific age signal. A larger region may contain more information.

### Insist on complete replacement without imports

Take a fixed interval of $b\ge2$ sites. Over a final window $w>0$ require every site to renew at least once, no fresh draw and no donor from outside. In each layer independent Poisson thinning gives

$$
 G_b=e^{-(b\epsilon+\mu)w}
 (1-e^{-\mu w/2})^2(1-e^{-\mu w})^{b-2}. \tag{10}
$$

There are two forbidden outside contacts at rate $\mu/2$ each, and $b$ forbidden local draws at rate $\epsilon$ each. The endpoints have permitted rate $\mu/2$ and interiors $\mu$. The probability for $r$ disjoint intervals and $m$ independent layers is $G_b^{rm}$ with equal window and size, since restrictions refer to proposals at the receiving sites. These are separate layers with independent renewal times. Replacement means a renewed site in one layer. The model grants a persistent position and does not generate the matter occupying it.

For $x=e^{-\mu w/2}$ we have $G_b\le x^2(1-x)^2(1-x^2)^{b-2}$. The derivative of its logarithm vanishes precisely at $1-x-bx^2=0$. The maximum is asymptotic to $1/(eb)$, approached with vanishing noise and the corresponding window. This costs a great deal for many layers. The criterion protects every lineage against incoming updates over the window. Many less restrictive notions of storage could be easier.

Within an eligible layer trace the observed endpoints to their ancestors at the start of the window, separated by $D_0\in[0,b-1]$. They may coincide. The earlier process is independent of the window's proposals. Both layers add the same $w$ to the target ages. Conditional on the proposals, the two distances may differ. The score conditional on ages is linear in the difference of the two sign products in expectation. Each layer is equally likely to have the older target. Averaging therefore gives $1/2$ plus one quarter of the **sum** of $\rho^{D_0}-R(3\epsilon)^{D_0}$ for the two layers. Upon averaging the windows this is $\mathbb E[A_{D_0}]$.

With $w=\log(b-1)$ and $\rho=e^{-c/(b-1)}$, (10) is asymptotic to $1/(eb)$. The probability of either endpoint moving more than $a>w$ steps in one eligible layer is bounded by

$$
 B=\frac{2(ew/a)^a}{G_b}.
$$

Before conditioning, the number of backward moves is dominated by a Poisson count of mean $w$. Apply its exponential tail bound and divide by the eligibility probability. Take $a=\lceil\sqrt{b}\rceil$ to get $D_0/(b-1)\to1$ in conditional probability. Boundedness then gives the same limit as (9).

For $b=4097$, $w=\log4096$, $\rho=4499/4500$ and $a=60$, both layers qualify with probability between $7.5632500373\times10^{-9}$ and $7.5632500374\times10^{-9}$. Within each eligible layer $B<8.53\times10^{-22}$. The minimum of $\rho^j-R(3\epsilon)^j$ on the retained range $3976\le j\le4096$ occurs at an endpoint since the difference has a single maximum. On failure the difference is still nonnegative. The conditional score is at least **53.7219%**. This rare test preserves information through replacement without a prepared uniform block. It selects surviving roots by descent. It gives no guarantee of retaining a specified message from the start of the window.

## 8. What can two separate readers reconstruct? · E2 and E4

Place two tips at distance $d>0$. Each reader sees the $b$ signs extending outwards from its own tip including that tip, in each of $m$ independent layers. There is no communication. Readers may have agreed on rules, coordinates, layer labels and distribution in advance. Fix independent public randomness first. Even this common reference is a concession. The task is to return the entire order of the $m$ causes behind the tips. The event $C$ requires **actual common descent in every layer**. Define

$$
 M=m!,\qquad P=\Pr(C)=\rho^{dm},\qquad
 g=\left(\frac{1+\rho^d}2\right)^m,\qquad
 W=\left(\frac{1+\rho}2\right)^{m(b-1)}.
$$

Here $g$ is the probability the two tip words match, and $W$ the probability of no sign change in any of one reader's outward intervals. Given $C$, the order is uniform among $M$ possibilities by independent, identically distributed layers and continuous ages. The fair tip word is independent of that order.

**Short regions.** Replace each outward interval by repetitions of its tip sign. This simulated reader has success $1/M$ conditional on $C$. Its input differs from the original only if a wall occurs in the real region, with conditional probability at most $(1-W)/P$. Thus either reader, and hence also the event of both correct, has success at most

$$
 \frac1M+\frac{1-W}{P}. \tag{11}
$$

**Arbitrarily large outward regions.** Even the two entire disjoint outward half-lines are subject to

$$
 \Pr(\text{both correct}\mid C)\le\sqrt{\frac{g}{PM}}. \tag{12}
$$

Fix a tip word $v$. Before conditioning on ancestry, the stationary outward fields given both tips equal to $v$ are independent. This follows from independent bond signs. Let $l_j,r_j$ be the two output probabilities for order $j$ under those local laws. The mass of correct joint answers for $j$, $C$ and word $v$ is bounded by both $2^{-m}P/M$ and $2^{-m}g l_j r_j$. Bound the minimum by their geometric mean, sum over $j$ using $\sum_j\sqrt{l_jr_j}\le1$, then over $v$, and divide by $P$. This avoids taking the fields to be independent **after** selecting a common history.

At fixed $v$ and fixed public randomness the minimum conditional success across orders is at most $g/(PM)$, since some $\sqrt{l_jr_j}\le1/M$. The qualification matters. Strategies can favour different answers as the public word changes. Equation (12) applies to average joint success, including shared randomness independent of the process.

### Require both regions to replace every unit

Condition also on the no-import turnover of section 7 for both outward intervals in all layers. Let $P_*$ be the probability of $C$ given these windows. Then

$$
 P_-=\rho^{m(d+2b-2)}\le P_*\le P,\qquad
 \Pr(\text{tip words agree}\mid\text{windows})\le g. \tag{13}
$$

Given the window proposals, the earlier tip ancestors are separated by a distance in $[d,d+2b-2]$ in each layer. Apply (5) and average. Identical independent layers still give uniform order independent of the common tip word after averaging. The reversal of nearest-neighbour copying paths cannot exchange their spatial order. Paths merge when they meet. Thus all other ancestors of one region are outward of its earlier tip ancestor or coincide with it. If the earlier interval was uniform, the terminal one is uniform too. Equation (11) holds with $P_-$ in place of $P$ for terminal readings.

For (12), fix the two schedules temporarily. The outward ancestor signs are drawn from two independent outward fields given the two earlier tip words. Their distributions on each side depend only on the local schedule. The probability of the two words equalling $v$ is at most $2^{-m}g$. Hence the joint output mass for $j$ and these matching tips is at most $2^{-m}g$ times a product of local output probabilities. Average the product over the two **independent** eligible schedules. It still factors. The ancestry and order bound after averaging is $2^{-m}P_*/M$. The same geometric mean proof gives (12) with $P_-$ in the denominator, including any additional outward observations beyond the intervals at the earlier cut. Keep the short-region bound for terminal readings only.

| Test at $\rho=0.99999$, $d=1000$, $b=100$, $m=8$ | Ordinary instant | Given strict turnover on both sides |
|---|---:|---:|
| All eight roots shared | 92.3116% | At least 90.8608% |
| Both exact, given shared roots, 100 sites per side | At most 0.4307% | At most 0.4375% |
| Both exact, given shared roots, even with extended outward access | At most 0.5081% | At most 0.5122% |
| Worst order at fixed common word and public randomness | At most 0.002582% | At most 0.002623% |

The extended-access bound is uniform in length for the ordinary test. The turnover extension uses the earlier outward fields just specified. The first row is a probability of provenance. The other rows are upper bounds on ordering, conditional on that provenance. Guessing one fixed permutation gives $1/40320$. These bounds leave room for improvements over guessing.

**The cost cannot be omitted.** The chance of all sixteen qualifying intervals is below $5.325\times10^{-41}$ by (10), even optimizing the window and noise for the bound. The ordinary result uses no such selection. Its conditional mean age per shared root is over 20 **billion** renewal time units. Persistent roles, suppressed noise and rare windows are all substantial assumptions. The two regions are disjoint. Their records have strong statistical dependence and no autonomous error correction has been demonstrated.

## 9. Controls, reversal and scope

**Cut the named event.** Generate two independent fair signs at every fresh draw. In the original process propagate the first. In the control propagate only the second. The entire visible path law and the age signal in (9) are unchanged. Changing the first sign now has zero effect, whereas it previously changed every descendant. This removes causal dependence on the designated value while retaining the event times. To remove even their dates, use an independent proposal movie with the same stationary law and keep the original targets. The original order, given common descent in the original history, is then independent of the output and success falls to $1/M$. At a single time the independent-bond construction of section 6 reproduces all spatial observations without even simulating a copy. The intervention tests require access beyond an undated snapshot. No laboratory test was carried out.

**Reverse all the contacts.** With the return channels in section 2, the reflected sequence has precisely the forward law. Following the new incoming proposals in the reflected movie gives the same success probabilities for dating and shared roots. The no-import condition must also be reflected with the marks. It need not hold for both choices on the same sample. In a fair mixture of the two orientations, any rule using only a time-even snapshot has identical data distributions for the two choices and orientation success exactly $1/2$. This excludes a preferred direction inferred that way. It does not exclude two oppositely oriented sectors, or relative alignment of clocks conditional on belonging to one sector. We have derived no mechanism creating or selecting such a sector.

**Physical limits.** Time is in units of one mean update interval at a site. Distance is in edges, energies in the Ising weights are dimensionless, and all probability bounds are dimensionless. At $\mu=0$ labels renew independently and the contact restrictions disappear. At $\mu=1$ the fresh origins and full support assumptions break down. These limits cannot be substituted directly into the stationary age formulas. The continuous-time chain permits arbitrarily many successive jumps in any positive interval with nonzero probability. It supplies no strict relativistic speed limit. No conserved energy, reservoir dynamics, gravitational field, quantum amplitudes or thermodynamic price for physically replacing the units has been derived. Exact time symmetry here concerns probabilities. A deterministic reversible realization that also restores all local resources remains open.

## 10. What survives across the eight directions?

| Direction | Result of the test | Remaining rival or missing step |
|---|---|---|
| Underlying structure and dimensions | One-donor replacement with positive local noise severely restricts contact graphs. Even an arbitrary equilibrium fit incurs (4). | Many-neighbour interactions escape the obstruction. An evolving graph and the dimension of actual space remain unexplained. |
| Time | Signs contain a weak relative-age signal. Common content leaves order largely inaccessible in (11) and (12). | Time is a parameter. Full reflection gives equal scores. A common orientation still needs a mechanism. |
| Quantum observation | A single classical alternative can affect several disjoint material readings. | The model assumes classical labels and gives no probabilities for incompatible quantum tests or explanation of a definite outcome. |
| Consciousness | All results follow without a variable for experience. | No criterion distinguishes a feeling of time from a matching computation. |
| Self and memory | A lineage can persist when every occupant of a region changes. | The interval is externally identified. Independent formation, repair, continuity of a subject and affordable turnover remain open. |
| Local access | A present pair can have an old common cause with probability near one. | Most new events fail to spread. A static field reproduces every snapshot. |
| Causation and agency | Changing a named draw distinguishes transmission from the substitute. | Interventions and benchmarks are supplied. No internal system chooses actions on the basis of these records. |
| Ontology | The same rates connect proximity, copying, age and selection of visible events. | A shared statistical description leaves the underlying entities and the reality of temporal passage undecided. |

**Verdict.** The proposed local copying law fails as a complete foundation even after we grant the carriers. The geometric obstruction, finite cycle, selection identity and age bounds are conditional mathematical results (E2) drawing on established processes (E3). The checks below are numerical evidence for their implementation (E4). There is no new physical observation (E1). The larger hypothesis that a common interaction can produce matter and public history remains open (E6). Claims about identity or subjective passage remain philosophical (E7).

**Next discriminating test · E5 within a proposed model.** Can an interaction that responds collectively to its neighbours create its own separated, stable regions and pass a signal around corners? Define regions by their dynamics before varying an event. Follow both copies through complete local turnover, including failures to form regions, and score the order of independently chosen events against the reflected history. Compare an interaction with the same stationary geometry and the proposed route disconnected. A sharp test is whether the probability of distributing a typical fresh event over growing distances can stay positive while the density of fresh draws, the cost per update and the lifetime of an unmaintained record stay finite. Count changes in any sustaining resources. A static correlated field, an imposed clock or a low-noise limit that drives the rate of new events to zero would leave the proposal incomplete.

## Reproduction and source notes

The [program](../experiments/copying_geometry.py) uses integer rectangles, an exact rational stationary solve and periodic sweeps with 400 to 100,000 positions. It repeats the numerical formulas with Arb at 192 and 288 bits. Published numerical bounds round outwards. The [independent checks](../tools/verify.py) count connected labelled graphs by component size, allocate the 96 possible ring updates per state directly, verify every stationary flow, compare cubic slope intervals, close the set of replacement maps through five sites, bracket the meeting recurrence with two distant boundary values and check the prospective lower bound using successive hitting probabilities. The [replay](../tools/replay.py) regenerates the [complete results](../experiments/copying_geometry.json). All inputs are mathematical. No simulation data were selected for agreement. These are internal checks and have not undergone independent peer review.

For prior work and limitations see [U321](../evidence/sources/U.md#u321), [U324](../evidence/sources/U.md#u324), [U325](../evidence/sources/U.md#u325), [U326](../evidence/sources/U.md#u326), [U327](../evidence/sources/U.md#u327), [U328](../evidence/sources/U.md#u328) and [U329](../evidence/sources/U.md#u329). The comparison focuses on the specified rates, stationary reversibility, one-dimensional ancestry and elementary voter intervals. It is a targeted prior-art check. The claims stand or fall by the arguments and reproducible counterexamples above.
