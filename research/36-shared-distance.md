# How often can a new event leave two distant records?

**Research note 36 · 29 December 2026 · v0.2.0-alpha.36**

[Figure](../figures/shared-distance.svg) · [Program](../experiments/shared_distance.py) · [Numerical results](../experiments/shared_distance.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

Imagine a collision that sends two witnesses apart. Each passes its record to a different moving particle. By the time we take a picture neither original particle is carrying the record at the two locations we inspect. Can both replacements tell us what happened? How often could that work across a universe?

**Two results pull in different directions.** A reversible local gas can send an appreciable fraction of its collision records arbitrarily far if the gas becomes correspondingly dilute and its transmission errors fall. In one example the two replacements recover the correct value **99.996%** of the time when both arrive at the required distance on schedule. Count all collisions, including missed arrivals, and just **1.83%** pass that test.

A constraint survives much more general interactions. With a finite propagation speed and bounded mutual information per unit dividing surface, the rate per unit volume of independently readable, sufficiently accurate pairs of fresh records at separation $D$ falls at least as fast as **$1/D^2$** under the conditions below. This counts different facts. Keeping many copies of one old fact can be much easier. The example realizes the inverse-square scaling. It still gives no preferred temporal direction.

![Separation after a collision, how earlier spatial cuts constrain the rate of distant records, and what happens when the two energy scales change.](../figures/shared-distance.svg)

## 1. A candidate foundation and a way to defeat it · E6

**Perhaps material bodies and the shared past are both persistent patterns of reversible scattering.** The primitive objects would be interchangeable degrees of freedom, possible collective encounters and a measure on complete histories invariant under reversal. A graph of possible influence could supply proximity. Propagation costs might give a metric. Recurrent encounters could provide clocks. If new distinctions leave durable traces in separate patterns, internal systems might agree about their sequence and use those memories in feedback. A continuing self might depend on such feedback surviving changes of material.

This conjecture owes us a mechanism selecting a common temporal orientation. It also owes us quantum phases, probabilities for definite reports, an account of agency and some reason why any record should be experienced. A shared mathematical construction by itself cannot settle any of these questions.

**Possible defeat.** If a high density of independent events can influence a distant population but very few can be independently identified there, scattering alone fails as a general explanation of a public past. Test this even when the carriers can change, the information can be encoded collectively, and the readers are given the route. Compare the same moving structures with the transfer removed. Require a separate ordering test and reflect all the histories.

[Note 35](35-copying-geometry.md) found a severe obstruction to assigning each renewal one donor. Here the bound allows arbitrary collective dynamics in a specified causal geometry. The example changes the donor law completely. It uses a line to test whether the bound is attainable. It grants the geometry and a clock, and leaves their emergence as a separate problem.

## 2. Count what must already be shared · E2

### At one time, with any contact geometry

Fix a finite history window and a structural description $S=s$. It can specify changing contacts, the locations and dates of occurrences, and which carriers reach a required separation. Work throughout with the **conditional** law given $s$. All entropies use bits. A public schedule can be valuable side information. If it reveals an answer or creates correlations, the corresponding conditional entropies and mutual informations must change too.

At a cut in time let $A,B$ be disjoint physical systems. Charge a list $J$ of distinct binary facts to this pair only if the following conditions hold.

1. The facts $X_J$ already have a joint classical distribution with the systems at this time.
2. For each fact, one later report can be obtained from $A$ alone and another from $B$ alone, given $s$. These are local decoding channels preserving the respective joint laws with the fact. They may use different operations for different queries. All private memories, references and relevant incoming resources must be included in the regions. An uncatalogued later signal from outside invalidates the charge.
3. Each fact is counted once at this cut and partition, even if it has many reports. Let $e_{i,A},e_{i,B}$ be the respective error probabilities. A failed read can be scored with a local guess. If failures are excluded by a structural condition, apply the inequality under that condition and include the probability of qualifying in rates.

For deterministic circuits, containment of the backward cones of the two reports suffices for condition 2. For stochastic dynamics one also needs the conditional independence of the missing inputs from the fact given the local state, or another explicit proof of the channels. For a quantum system require a classical label jointly defined with the state and valid local quantum channels. Postselecting future measurements can break these premises.

Let $\Delta_J=|J|-H(X_J\mid s)$ and $h_2$ denote binary entropy. Then

$$
 \sum_{i\in J}\big[1-h_2(e_{i,A})-h_2(e_{i,B})\big]-\Delta_J
 \ \le\ I(A:B\mid s). \tag{1}
$$

**Proof.** Suppress the fixed $s$. By the chain rule,
$I(A:B)=I(X_J:A)+I(X_J:B)-I(X_J:AB)+I(A:B\mid X_J)$.
The last term is nonnegative and $I(X_J:AB)\le H(X_J)$ for a classical label. Each conditional entropy $H(X_J\mid A)$ is at most the sum of the individual ones. By data processing each of those is at most the entropy of its binary error indicator. The other side obeys the same bound. This is the local argument of [note 19](19-renewing-records.md), using standard [information inequalities](../evidence/sources/U.md#u179). Its application below concerns a different list of events at each partition **and** each time.

For arbitrary evolving relations one can sum (1) over any collection of pairs of regions and times. On the left, count how many of these tests each fact passes, and subtract every entropy shortfall. On the right use the same collection of mutual informations. The result does not require an embedding or independent cuts. It has predictive content only if the correlations can be bounded independently. A distance law needs further geometry.

### From causal cones to a distance law

Use a line of cells and synchronous layers with dependence of range at most one per layer. An event has two point reports at one time, separated by $D$ edges. At $k$ layers earlier the two cones are contained in intervals of radius $k$. For each integer $g\ge1$ use regions ending at $x$ and starting at $x+g$. The number of boundaries $x$ that still place the full cones on opposite sides is at least $(D-g+1-2k)_+$, where $z_+=\max(z,0)$. Count only times from the event through its report. Assume the elapsed time is at least $\lfloor(D-1)/2\rfloor$, as required for a local intervention initially on adjacent cells to affect both outputs. Retain the full relevant time window. For $D\ge g$ the guaranteed count is

$$
 F_g(D)=\sum_{k\ge0}(D-g+1-2k)_+
       =\left\lfloor\frac{(D-g+2)^2}{4}\right\rfloor. \tag{2}
$$

Set $F_g(D)=0$ for $D<g$. Every report is charged at just one selected delivery time for this bound. If both records then stay readable at separation at least $D$ on $W$ further layers, the count increases by at least $W(D-g+1)_+$. For extended readers measure the gap between their nearest edges. A due date chosen by reading the answer itself requires a new conditional test.

Suppose each list charged together consists of fair independent bits given $s$, and each side's conditional error is at most $e_0$ with $w=1-2h_2(e_0)>0$ and $e_0<1/2$. Let $B_g$ bound the average of $I(A:B\mid s)$ per such boundary and layer, including the average over schedules. In a box with $N$ sites and $T$ layers, sum (1) over boundaries and times and divide by $NT$. Include only deliveries with the necessary cones and birth times covered by the test. If $\lambda_D$ is the mean number of qualifying distinct events per site per layer with separation at least $D$, then

$$
 \boxed{\lambda_D\,w\,F_g(D)\ \le\ B_g.} \tag{3}
$$

There is no need to assume that events at all dates are independent. Independence is needed among those charged to the **same** partition at the same time. For correlated or biased lists retain $\Delta_J$ in (1). If the error varies, use each actual weight. The limit in a stationary system can be taken by counting events with bounded delays in larger boxes and then increasing the delay bound. The bound at $g=1$ gives $\lambda_D\le4 B_1/(wD^2)$. If $B_g$ decays rapidly, the choice $g=D$ can be much stronger.

**Why the square?** At delivery there are about $D$ different ways to divide the two copies. Moving backwards in time, that number drops by at most two per layer until the cones touch. The triangle has area of order $D^2$. This counts a necessary stock of shared information on successive cuts. It makes no assertion that an extra bit is erased or dissipated on each cut.

**More dimensions.** On an open cubic lattice in $d$ dimensions, use every coordinate plane and $g=1$. If the mean mutual information per unit cross section is at most $B$ in each direction, the summed right side per unit volume per layer is at most $dB$. For a displacement $z$, the charge is at least $\sum_j F_1(|z_j|)\ge\|z\|_2^2/4$. Hence $\lambda_D wD^2\le4dB$ for Euclidean separation at least $D$. Collective coding, corners and changes of carrier are allowed. With speed $v$ replace $2k$ in (2) by $2vk$ in lattice units and adjust the elapsed time. The leading cost is then $D^2/(4v)$. This does not single out three dimensions.

For local finite-temperature Gibbs states an area bound can follow from the interaction across a boundary ([Wolf et al.](https://arxiv.org/abs/0704.3906), U206). It must apply to the ensemble actually used. A bounded state dimension by itself does not suffice. For instance, a line whose two halves store identical lists of independent bits has mutual information proportional to its length across the middle cut. The [mirror construction in note 27](27-common-history.md) shows how such a resource can persist. Sorting a history by a hidden list of answers can also change (1) dramatically. These are genuine ways to violate premises of the rate inference.

## 3. A reversible law with no assigned sources or readers · E2

### Local states and one update

Take a line. At each layer act on disjoint bonds, alternating even and odd left endpoints. At a cell a vacancy carries one sign and an occupied cell carries two port signs and a phase bit. The alphabet has ten states. Write them as $(l,r,u)$, with $l=r$ and $u=*$ for a vacancy. All signs are binary. The star in the program is represented by $-1$.

For neighbours $(l,a,u),(b,r,v)$ put $d=a\oplus b$. Exchange occupations, preserve the exterior signs $l,r$ and the mismatch $d$ on this bond. Use the following map, with $X=u\oplus v$ in the last row.

| Occupations before | Left output | Right output |
|---|---|---|
| 00 | Unchanged | Unchanged |
| 10 | $(l,l,*)$ | $(l\oplus d,r,u)$ |
| 01 | $(l,r\oplus d,v)$ | $(r,r,*)$ |
| 11 | $(l,X,a\oplus v)$ | $(X\oplus d,r,v)$ |

The last row exchanges the inward left sign with the parity of the phases while keeping $v$. Each gate is an involution. Exterior signs remain unchanged, so **every bond mismatch in the line is conserved**, including those outside the active gates. Signal dependence has speed at most one cell per layer. The alternating schedule and the asymmetry of the left and right ports are inputs.

A collision is an update of type 11. The event we ask about is a relation between its incoming phases. Flipping just $u$ before the collision flips both new inward signs and leaves both output phases unchanged. No external message is inserted during the ordinary dynamics. A fully specified microstate determines the event. It can be unpredictable from the old gap signs without being a newly created microscopic degree of freedom.

### Equilibrium and its cost

Assign energy $\Delta>0$ per occupied cell and $J\ge0$ per mismatched bond. The law conserves both counts. Use the stationary Gibbs distribution at inverse temperature $\beta$ and the infinite-line limit. Define

$$
 p=\frac{4}{4+e^{\beta\Delta}},\quad q=1-p,\qquad
 \eta=\frac1{1+e^{\beta J}},\qquad \kappa=1-2\eta. \tag{4}
$$

These are the occupancy probability, vacancy probability, mismatch probability and mean bond sign in the $\pm1$ convention. To derive them, fix the occupancy and mismatch strings on an open segment. Choose the first port freely. Each vacant cell passes its left value to its right, each occupied one permits a new right value and a free phase. Across a bond the mismatch determines the next left value. There are $2\cdot4^n$ possibilities for $n$ occupied cells. Weighting by the energy gives independent occupations and independent mismatches with (4), also independent of each other. Every allowed assignment at those fixed counts and patterns is equally likely. A layer bijects the fibres at fixed mismatches as it permutes the occupations. This proves stationarity, also conditional on the entire occupancy motion with the corresponding time-dependent occupation pattern. A uniform random parity of the starting layer gives a stationary extended process.

No date is singled out for special preparation. There are strong constraints in the ensemble. The dynamics cannot anneal a single broken bond. In the perfect case $\eta=0$ the histories are restricted to an ordered sector. A large $\beta$ also suppresses the number of carriers. This supplies no explanation of why a universe would have the required order.

### What is exchanged?

Occupation bits move on straight rays because every gate swaps them. At a two-particle collision the rays pass through each other. The left and right boundaries of the interval between **neighbouring ranks** change which rays carry them. An exterior collision transfers the facing mark to the incoming ray while the previous ray departs. The rule preserves the order of the ranks as an alternative account of identity. It produces many intervals with no designated locations or duration. It does not bind atoms into persistent autonomous observers.

Passing material can be made operational by attaching a passive tag to each occupied ray and exchanging tags at every gate along with the occupations. This test leaves the sign dynamics unchanged. A tag with $K$ equiprobable values multiplies the occupancy weight by $K$ if it is included in equilibrium counting. Comparing at the same $p$ requires adjusting that weight. With no such tracer, reflecting rank identities give identical observations. The turnover statements below concern replacement of **both incoming rays**, with this explicit ambiguity about material identity.

## 4. A space and time accounting identity · E2

Choose an ordinary collision before inspecting its subsequent history. Put its bond at $(0,1)$ and its outgoing layer at time zero. Let $a,b$ be the times at which the next incoming rays from outside first replace the left and right carriers of this gap. The available exterior positions on the outgoing slice are $1-2i$ on the left and $2i$ on the right, $i\ge1$. Their initial occupations are independent Bernoulli variables of parameter $p$. Thus $a,b$ are independent with $\Pr(a=i)=p q^{i-1}$.

Until the next collision of the two ranks, the positions are

$$
 L_t=\max(-t,1+t-2a),\qquad R_t=\min(1+t,2b-t),
 \qquad 0\le t<a+b. \tag{5}
$$

For example, on the left the original ray travels to $-t$ until the exterior ray starting at $1-2a$ crosses it. The latter then occupies the inner rank. No later ray from that side can overtake it. The same argument on the right gives the minimum. The two new rays collide at $t=a+b$.

Let $M=\min(a,b)$ and $Z=|a-b|$. The width $D_t=R_t-L_t$ takes the odd values from 1 through $2M-1$ in increasing order, the value $2M$ for $Z$ layers, and the odd values in reverse order. At $a=3,b=6$ the widths are $1,3,5,6,6,6,5,3,1$. The sum and the largest separation **after both transfers** are

$$
 \sum_{t=0}^{a+b-1}D_t=2M^2+2MZ=2ab,\qquad
 \max_{t\ge\max(a,b),\,t<a+b}D_t=2M-1. \tag{6}
$$

### All cuts can be occupied

At a fixed time condition on the complete occupancy motion. For regions ending at $x$ and starting at $x+g$, an occupied site strictly inside the missing interval separates the two sign fields. Its two ports are independent fair bits and its phase is independent too. With no such site, the facing boundary signs differ by the parity of $g$ independent bond mismatches. The rest of the two regions is generated independently given those boundary signs. Hence the mean conditional mutual information is exactly

$$
 B_g=q^{g-1}\left[1-h_2\left(\frac{1-\kappa^g}{2}\right)\right]. \tag{7}
$$

This geometry averages over all cuts. It charges the entire region between the apparent carriers, including the signs at vacancies. The gap is full of potential physical evidence.

In the perfect sector every position in an open gap carries its current collision sign on the relevant port. One collision occurs on average per $2/p^2$ cells times layers, since half of the bonds are active per layer. The following identity holds for every $g\ge1$.

$$
 \frac{p^2}{2}\ \mathbb E\!\left[\sum_{t=0}^{a+b-1}(D_t-g+1)_+\right]
 =q^{g-1}. \tag{8}
$$

One proof counts the cuts in (7) with no interior occupant. Each belongs to a unique open gap whose last collision exists almost surely. Alternatively the mean number of layers at width $2i-1$ is $2\Pr(M\ge i)=2q^{2i-2}$. At width $2i$ it is
$2p^2q^{2i-2}\sum_{z\ge1}z q^z=2q^{2i-1}$.
Sum $2q^{j-1}(j-g+1)$ over widths $j\ge g$. At $g=1$, (6) gives the same check immediately.

For $\eta=0$ the equality uses the entire available bit on every occupied cut. Each cut is charged for one current fact, so reusing older microscopic bits at other dates causes no overcount of simultaneous information. This saturates the accounting of **all** readable layers. The triangular lower count for one selected delivery in (2) is smaller. We claim the sharp exponent for (3), without claiming its optimal constant.

### An event selected before it spreads

Use a target separation $D=2m-1$, $m\ge2$. Both original carriers must have passed the record on. By (6) the geometric opportunity occurs precisely when $a,b\ge m$. At $\eta=0$ every such trial yields two correct readings. The probability per collision and the number per site per layer are

$$
 P_{\rm reach}=q^{2m-2},\qquad
 \lambda_{\rm reach}=\frac{p^2}{2}q^{2m-2}. \tag{9}
$$

At fixed $p>0$ the probability falls exponentially. Optimizing the **rate** over $p$ gives $p=1/m$ by logarithmic differentiation. Then $P_{\rm reach}\to e^{-2}$ and $m^2\lambda_{\rm reach}\to e^{-2}/2$. Detector locations are supplied by the trajectory and the test can use the time of the second transfer. Below we remove that choice of time.

This differs from the prospective bound $1/(D+1)$ for a single copying family in [note 35](35-copying-geometry.md). The approaching particles here guarantee a pair of moving boundaries. They transport a relation through an ordered medium. The frequency of new encounters falls when the carriers are diluted. The earlier bound does not extend to this collective mechanism.

## 5. One temperature controls both rarity and readability · E2 and E4

### Fix the clock before the collision

Inspect exactly $2m-1$ layers after the birth. Require both handoffs, no closing collision yet and distance at least $2m-1$. By (5) these conditions are precisely

$$
 a=m+x,\quad b=m+y,\qquad
 0\le x,y<m,\qquad x+y\ge m-1. \tag{10}
$$

Indeed $a,b\le 2m-1$ and $a+b\ge3m-1$ imply the two lower bounds. Final positions are $-2x$ and $1+2y$. Define
$Z_m(r)=\sum_{x,y\text{ in }(10)} r^{x+y}$.
Group terms by $x+y$ to obtain

$$
 Z_m(r)=r^{m-1}\sum_{j=0}^{m-1}(m-j)r^j
       =r^{m-1}\frac{m-(m+1)r+r^{m+1}}{(1-r)^2}.
$$

Use the finite sum at $r=1$. The qualifying fraction of **all collisions** is

$$
 P_{\rm fixed}=p^2 q^{2m-2} Z_m(q)
 =q^{3m-3}(p+q^{m+1})\quad\text{when }p=1/m, \tag{11}
$$

and tends to $e^{-4}$. A missed opportunity counts as failure. No inspection of the signs enters this test.

### Alter the incoming fact and follow its two traces

At the collision the left inward port is $X$. Along a gap the sign is transported through every vacant cell. Each traversed bond flips it if and only if the bond has a mismatch. Backtracking cancels a pair of flips. At any open time the port at $L_t$ or $R_t$ therefore equals $X$ plus the parity of the defects between position zero and that position, modulo two. This follows directly by induction through a single hop. At an exterior collision the inner port stays fixed. These identities continue to hold after the material transfer.

With the same trajectories and defects, changing $u$ flips **both** ports on every eligible trial, including the trials where neither gives an accurate estimate. At (10) the sets of defects on the two paths are disjoint. Conditional on the route and $X$ the two readout errors are independent. The marginal accuracies at fixed $x,y$ are

$$
 s_L(x)=\frac{1+\kappa^{2x}}2,\qquad s_R(y)=\frac{1+\kappa^{1+2y}}2. \tag{12}
$$

These are optimal even giving each side its entire outward half-line at the read time. At fixed occupancies the Gibbs law makes the outward data independent of the internal mismatches given the local facing sign. The relation between $X$ and that sign is a binary symmetric channel. Hence the two outward regions factor given $X$ and the route. Their errors can be correlated when routes are averaged. The score below is for both **individual accuracy maximizing** rules. Enforcing agreement with one prearranged constant would yield 50% joint success for a fair bit while learning nothing.

Let $A=\mathbb E[\kappa^{2x}]$ and $B=\mathbb E[\kappa^{2(x+y)}]$ in (10) with weights $q^{x+y}/Z_m(q)$. Then the chance both inward signs equal $X$ among qualifying trials is

$$
 C=\frac{1+(1+\kappa)A+\kappa B}{4},\qquad
 B=\frac{Z_m(q\kappa^2)}{Z_m(q)}.
$$

Summing first over $y$ gives
$A=q^{m-1}[G_m(\kappa^2)-qG_m(q\kappa^2)]/[p Z_m(q)]$
where $G_m(r)=\sum_{j=0}^{m-1}r^j$. The corresponding chance per collision is $P_{\rm fixed}C$. The rate per site per layer has the additional factor $p^2/2$.

### A threshold between the two energy scales

Keep $J/\Delta=r$ fixed. Set $\beta\Delta=\log[4(m-1)]$ to realize $p=1/m$. This compares a family of equilibria. It gives no autonomous rule for setting a temperature in response to a desired distance. Now $\eta=1/(1+[4(m-1)]^r)$. In the limit $m\to\infty$,

$$
 C\longrightarrow
 \begin{cases}
 1/4 & 0\le r<1,\\
 0.5924987726\ldots & r=1,\\
 1 & r>1 .
 \end{cases} \tag{13}
$$

To verify this, rescale $(x,y)$ by $m$. The limiting density on $0\le u,v\le1,\ u+v\ge1$ is proportional to $e^{-u-v}$, with normalizing integral $e^{-2}$. For $r>1$ the expected number of defects on either path tends to zero. For $0<r<1$ any positive rescaled length loses its parity bias, since $\log\kappa\sim-2\eta$. At $r=0$ every nonempty path loses it exactly. The edges have zero limiting weight. At $r=1$, $\kappa^{2x}\to e^{-u}$. Integrating with the normalized density gives $A\to e(1-e^{-1})^2/2$ and $B\to(1+e^{-2})/4$. Substitution gives the middle value. These bounded sums also justify the limit by excluding a thin edge strip and then shrinking its width to zero.

| Minimum distance | Ever reach after both transfers | Eligible at fixed time | Both correct if eligible, $r=1/2$ | $r=1$ | $r=2$ |
|---:|---:|---:|---:|---:|---:|
| 7 | 17.798% | 3.659% | 34.323% | 57.610% | 94.391% |
| 31 | 14.426% | 2.171% | 27.436% | 58.928% | 98.920% |
| 127 | 13.748% | 1.911% | 25.584% | 59.174% | 99.745% |
| 511 | 13.587% | 1.851% | 25.140% | 59.231% | 99.937% |
| 8,191 | 13.537% | 1.833% | 25.008% | 59.249% | 99.996% |

At distance 8,191 and $r=2$, $P_{\rm fixed}C=0.01832708\ldots$ and the rate is about $5.46\times10^{-10}$ per site per layer. In the high-fidelity regime one can restrict to routes with uniformly small errors since each path in (10) crosses at most $2m-1$ bonds. At $r=1/2$ the per-side accuracies are about 50.008%, even though the intervention reaches both ports every time they qualify. This is an explicit difference between causal influence and usable evidence.

**A separate repair.** Give each reader the parity of the defects on its own path. Both can correct perfectly at any temperature. This assumes a reference for the original location and an extra calibrated bit per path. The frozen defects make calibration reusable. The model has no process by which both readers acquire that knowledge for free. Changing the defect dynamics could invalidate the repair as well as the threshold.

## 6. Can both sides tell which transfer happened first? · E2

The two handoffs are genuine local contacts with third particles. Sample a typical occupied rank at a stationary time and its next occupied neighbour to the right. Take the left rank's position as a local origin for sampling, with a uniformly chosen layer parity. Require inward velocities and separation at least $2m-1$. Inward means both handoffs have happened since the last collision of these ranks. At odd separations the two velocities are opposed and the inward orientation occurs half the time. Since nearest-neighbour separation has law $p q^{j-1}$, the qualifying probability per sampled gap is

$$
 \frac12\sum_{i=m}^\infty p q^{2i-2}
 =\frac{q^{2m-2}}{2(2-p)}. \tag{14}
$$

This is an ordinary time sample. It differs from choosing a collision first. We tell both sides they qualify and ask only about strict temporal order, rejecting ties explicitly.

### What each side knows

Let $U=t-a$ and $V=t-b$ be the elapsed times since the left and right transfers. The nearest left-going ray on the outside of the left boundary is exactly $2U+1$ cells away. It is the outgoing ray from the original collision. The other eligible left-going rays were farther away and move with the same velocity. Equation (5) gives the stated distance. The right side similarly obtains $2V+1$. Each observer needs only its own outward field and the velocity convention.

Conversely, given the inward positions on this slice, the exterior occupations are independent Bernoulli trials on both sides, so

$$
 \Pr(U=j)=\Pr(V=j)=p q^j,\quad j\ge0,\qquad
 U\ \text{and}\ V\ \text{independent},\qquad
 \tau=\Pr(U=V)=\frac p{2-p}. \tag{15}
$$

All other outward occupations amount to independent local randomness conditional on the first hit. The sign and phase distributions outside the gap can be generated from the two tip signs and independent local draws. The tip signs can be generated from randomness independent of $U,V$ at fixed gap width by stationarity. Thus, even if the width and arbitrary shared randomness independent of the ages are supplied, no further test on the two outward halves can improve on a pair of strategies using $U,V$ and shared coins. The parties cannot communicate. Neither is given the original collision position, its date or a contemporaneous voice from the other side.

### Exact optimum

A reader votes for its own transfer as earlier when its elapsed time is large. Put $k$ equal to the nonnegative integer with $q^k$ nearest $1/2$ and set $z=q^k$. For $0<p<1$ the best simultaneous and individual accuracies conditional on unequal ages are

$$
 P_{\rm both}=\frac{2z(1-z)}{1-\tau},\qquad
 P_{\rm one}=\frac{1+P_{\rm both}}{2}. \tag{16}
$$

**Proof.** Fix shared and private coins. For any opposing strategy the unconditional mass won by claiming the larger age at $u$ is proportional to the probability the other age is below $u$ and the other votes for the smaller age. This mass is nondecreasing. The mass won by claiming the smaller age is nonincreasing. We can therefore replace one strategy by a threshold without losing success, then the other. This includes always and never.

Let the two threshold tails be $x=q^h\le y=q^j$, with zero allowed at infinity. Divide ages into those below $j$, between $j$ and $h-1$, and at least $h$. Summing the winning pairs gives, before dividing by $1-\tau$,

$$
 x(1-y)+y(1-y)+x(y-x)
 +\frac{(y-x)^2-\sum_{i=j}^{h-1}(p q^i)^2}{2}
 =\frac{1-(x+y-1)^2-\sum_{i=j}^{h-1}(p q^i)^2}{2}.
$$

If both tails lie on one side of $1/2$, the squared term is at least $4(z-1/2)^2$. If they straddle $1/2$, the sum includes the square of the full jump across $1/2$, also at least that large. Equal thresholds at $k$ achieve the bound. For a single observer choose the larger age when $1-q^u\ge q^{u+1}$, the very same threshold. On nonties equal thresholds yield two correct answers if the ages straddle the threshold and exactly one correct otherwise. Symmetry gives the second formula.

At $p=1/4096$, $k=2839$. About **3.385%** of stationary gaps meet the inward and distance requirements in (14) for $m=4096$. Ties account for about **0.0122%** of those. On strict trials the individual optimum is **75.003%** and the joint optimum **50.006%**. These refer to ordering the two transfers. The near-perfect value readout of section 5 concerns a different question and a different sampling rule.

**Counterexample to a broader impossibility claim.** Trigger the inspection precisely at the second handoff, on a strict trial with $a,b\ge m$. One elapsed time is zero and the other positive. Each observer tests just the next exterior slot of the relevant velocity. Both now answer correctly with certainty. The trigger supplies information about the other side's timing. A probability of one under this condition cannot be assigned to ordinary observations. If the readers instead communicate the two distances, they can order every nontie even at an ordinary inward cut. Communication is another extra resource.

## 7. Remove the mechanism and reverse the film

**A rival with the same visible organization.** Change only the 11 row to the identity. All occupation paths, conservation laws and stationary snapshot distributions remain identical. At a designated collision the incoming parity now has zero effect on the facing signs when one phase is varied. Under the inert rule the two individual phases stay with their ranks, and neither side alone knows their parity. Each side's best success for the event value is $1/2$. The ordering test in section 6 still works exactly as before. It uses geometry and motion. A time series with the designated interaction visible, or the paired intervention, distinguishes the two mechanisms. A snapshot alone cannot do so.

**Counterfactual reporting test · E5 inside the model.** Fix the incident occupations, all defects and all bits except $u$ at one collision. Compare the two histories with the same waiting rule (10). The live gate predicts a change to both marks on every eligible pair. The inert gate predicts zero. The live gate alone does not predict readable values until the statistics of transmission are specified. This test assumes preparation and access to the named collision. We have no physical identification of these ports, no efficiency calibration and no experimental data for this law.

**Which way does a record point?** If $U_f$ is the layer at parity $f$, the extended step maps $(x,f)$ to $(U_f x,1-f)$. The involution $\Theta(x,f)=(x,1-f)$ conjugates the step to its inverse because $U_f^2=1$. The stationary ensemble is invariant under $\Theta$. Every stated experiment has the same statistics with the whole protocol reflected, including which side of a collision supplies the phases. In the perfect sector an open gap remembers the parity entering its last collision. It also gives the parity **leaving its next collision**, since the next 11 gate writes the old sign into the outgoing phase parity. The parity entering the next collision is a different variable.

An inward sample maps to an outward sample on reflection. A velocity cue can distinguish contraction from expansion once an orientation convention is supplied. It cannot decide why one of two reflected ways of using the record should be the physical past. This argument does not exclude observers who align inside a spontaneously selected sector. No such sector or internal comparison process was derived.

**Information and physical units.** All energy factors are dimensionless products with $\beta$. Distances and times here are integer cells and layers. The velocity bound becomes one cell spacing per layer duration in physical units. The gate preserves its assigned energy and the full finite-state entropy. A finite ring of $N$ cells with its layer parity has at most $2\cdot10^N$ states, so no trace from it contains more than $1+N\log_2 10$ bits of joint uncertainty. At $p=0$ there are no collisions. At $p=1$ every gap closes before any large spread and the strict order test has only ties. At $\eta=1/2$ a nonempty uncalibrated path erases the parity bias. The energy is a model assignment with extensive conserved quantities. The law has a preferred lattice frame and no continuum Lorentz symmetry, gravitational dynamics or quantum measurement rule. Extending a permutation to a unitary on basis states does not produce an explanation of quantum outcomes.

## 8. What survives across the eight directions?

| Direction | What changed | What remains |
|---|---|---|
| Underlying structure and dimensions | A count of causal regions yields a rate constraint before a dimension is chosen. Euclidean slabs give the same inverse-square exponent in any fixed dimension under the stated area assumption. | A graph, metric and speed still enter the geometric interpretation. No selection of three dimensions follows. |
| Time | The same motions that preserve a sign give local age clues and an exact limit on separate order judgments. | Layer order is given. The symmetric histories and the change of inspection time defeat an automatic shared arrow. |
| Quantum observation | The bound permits jointly classical outcomes held in quantum regions, even with different readouts for different questions. | The example is classical. No probabilities for noncommuting alternatives or unique outcomes have been derived. |
| Consciousness | The apparent dating skill has an explicit account in terms of motion and selection. | No subjective report or criterion of experience is predicted. |
| Self and memory | The sign survives replacement of the two original rays, even though rank identity can give another description. | A continuing port, a conserved rank and an autonomous self-maintaining object are different requirements. |
| Local access | A finite fraction of collisions can reach distant replacements while the volume rate falls quadratically. A readable fact can disappear while the perturbation survives. | The benchmark supplies eligibility. The recipients cannot certify their shared origin from the marks alone. |
| Causation and agency | Removing the transfer leaves equilibrium and ordering intact but destroys local evidence for the parity. | An external test varies the incident phase. No agent chooses or maintains the test. |
| Ontology | One local reversible rule relates traffic, temporary records, clocks and information costs. | The same snapshots admit a different dynamics and two conventions for matter identity. The accounting identity does not fix what exists fundamentally. |

**Verdict.** The broad conjecture that collective scattering by itself yields abundant verifiable distant histories fails under the rate premises. A restricted positive result survives. Two local records of a collision can remain reliable after both incident carriers have changed. High fidelity at growing distance in this construction uses dilution, low defect density and a persistent gap structure. The common mathematical form is stronger than the support for a common physical mechanism. A shared ontology and any interpretation as personal identity remain open (E6 and E7).

**Next decisive comparison.** Can a system produce its own mobile bound objects, erase and rebuild the links that protect them, and still leave two independently identifiable records? Give the defects a finite lifetime and let the contact geometry change through the same energy-conserving moves as the carriers. Keep the density of ordinary local events and the number of degrees of freedom per unit volume fixed. Count locally recognized origins without a supplied route. Test whether a claimed evasion of (3) spends extra interface correlation, uses correlated facts, changes the causal distance, or draws on an uncounted record. Compare equal-time alternatives with the binding or the transfer disabled and the fully reflected history. An increase in transport alone would fail this test.

## 9. Relation to prior work and reproducibility

- [Riedel, Zurek and Zwolak](https://arxiv.org/abs/1312.0331) discuss redundant records of consistent quantum histories (U330). We assume a legitimate joint classical target before using (1). We cannot infer such a target from arbitrary quantum alternatives.
- [Kull, Allard Guérin and Brukner](https://arxiv.org/abs/1807.09187) bound quantum correlations for operations in spacetime regions (U331). [Grover](https://arxiv.org/abs/1401.1059) studies communication cost involving bits and distance (U332). Equations (1)–(3) instead sum the simultaneous need for two accessible copies over earlier spatial partitions. The sum concerns a stock of correlations. No energy per bit-distance is assumed.
- [Medenjak, Klobas and Prosen](https://arxiv.org/abs/1705.04636) use reversible staggered hard-core lattice motion (U333). The mapping between crossing trajectories and reflecting identities is familiar in hard-particle dynamics, for example [Kundu, Dhar and Sabhapandit](https://arxiv.org/abs/1909.01698) (U334). Here the internal port exchange, conserved transmission defects and handoff game are specified separately. The prior-art comparison is targeted and carries no priority claim.

**Checks and evidence.** The [program](../experiments/shared_distance.py) checks all 100 two-cell inputs with the gate active and removed, reverses two layers on every four-cell ring state at both starting parities, and tests 512 pairs of histories differing in one phase over 4,608 paired cuts. It checks (8) with rational arithmetic and repeats all displayed numerical families at 192 and 288 bits with Arb rounding checks. The [separate verifier](../tools/verify.py) enumerates open chain Gibbs weights and noisy paths, counts cuts, directly sums the transfer times by suffixes at 68 decimal digits, and checks best responses to all deterministic strategies for four finite order games. The [replay](../tools/replay.py) regenerates the [results](../experiments/shared_distance.json). No external dataset was used.

The bounds and construction are conditional derivations (E2, with established ingredients E3). Finite calculations (E4) check their implementation. We reach the charter's L9 type of mathematical investigation for the conditional limit and counterexamples, with an explicit physical compatibility audit but no identification with an observed system. There is no new physical observation (E1) or external peer review.
