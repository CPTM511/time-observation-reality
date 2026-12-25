# Can a signal create the matter that records it?

**Research note 16 · 25 December 2026 · v0.2.0-alpha.16**

[Charter](../paper/charter-v1.md) · [Question 6](https://github.com/CPTM511/time-observation-reality/issues/6) · [Program](../experiments/expansion_signals.py) · [Results](../experiments/expansion_signals.json) · [Assessment](../STATUS.md)

**Candidate · E6.** An expanding universe might continually form its own recorders. A passing particle could carry energy away from two unbound particles, leave them bound, and encode news of a distant event in the depth of the new bond. If one interaction did all three jobs, the rate of capture might select a spatial dimension and align the time direction of memories.

**An existence result.** We find a reversible seven-body mechanism in which one local variation creates two distinguishable distant records in newly bound pairs. The same readout works in two, three and four spatial dimensions. A larger example contains simultaneous capture and release while its overall size increases.

**The obstacle.** The mechanism exploits a close pass whose distance shrinks as the messenger speed grows. With a fixed minimum separation, an expanding three-dimensional system at controlled density cannot transfer a bounded local perturbation to a distant material reader at fixed resolution within its dense interval. This result allows arbitrarily fast particles. Even when close passes are allowed, an encounter and a stable record have different probabilities.

**Why three remains tempting.** Three dimensions balance two powers of population size in the simplest model. Both the available number of bond cycles in our upper bound and a gas estimate of strong encounters per crossing stay of order one. Requiring that the encounter leave a bound record breaks this argument for an uncorrelated hot gas. Changing the short-distance force also changes the balance.

![A prepared choice produces disjoint energy ranges in two new bonds. Moving the targets or removing the coupling prevents capture.](../figures/capture-signals.svg)

## 1. From an unbounded universe to a local record

[Note 15](15-relational-expansion.md) held the particle count fixed while increasing the available size. The specified zero-energy history measure then favored one enduring pair. The two successful recorders in a separate example had already been assembled. Here we change both conditions.

The primitive data are inner products of relative positions and velocities of identical unit masses. Euclidean geometry and a differentiable time parameter are assumed. The equations are reversible and preserve the joint rank $d$. They supply no distribution over ranks. The minimum of squared size can give two outward directions. Oscillating bonds could provide internal clocks and carrier encounters could support memories. Identifiable interventions are a prerequisite for testing choices. A mechanism for quantum outcomes, autonomy, a continuing self and the experience of remembering would still be required.

**Defeat conditions.** A strong version needs a growing population of material readers, a usable supply of distinct signals and a common direction of writing. Survival only in carefully aimed collisions, or equally possible writing and unwriting during expansion, would defeat a claim of automatic production. We compare expanding systems at controlled density, prepared mechanical encounters, and an ordinary gas without the proposed correlations. The conclusions have different scopes.

Measure length in units of the isolated equilibrium separation. The two pair potentials in the calculations are

$$
u_2(r)=\frac{1}{2r^2}-\frac1r,\qquad
u_3(r)=\frac1{r^3}-\frac1{r^2}-\frac1r .
$$

The subscript is the leading inverse power in the repulsive core. Both have a minimum at one. The first is the original law in rescaled units. Its use is a test of a mechanism. As a complete gravity theory it predicts the wrong sign for the [reported precession of S2](https://arxiv.org/abs/2004.07187). The second is the example with a revised core from note 15. Neither is calibrated to our universe.

If the physical potential is $A_N u(r/\ell)$ with fixed length $\ell$ and arbitrary positive energy scale $A_N$, the time unit is $\ell/\sqrt{A_N}$. Varying the overall strength with $N$ changes the physical rate of **every** clock in the model. We measure time in these units and use the isolated bond as a reference clock. Statements about fixed resolution and speed below use the corresponding dimensionless units.

## 2. The time available to build a record · E2

Work in the center-of-mass frame. Set $I=\sum_i |q_i|^2$, $D=\dot I/2$ and $E$ equal to the total energy there. For both cores the virial term $W=-2u-ru'$ is at least $1/r$. It is $1/r$ for $u_2$ and $1/r+1/r^3$ for $u_3$. Thus at $E\ge0$,

$$
\ddot I=4E+2\sum_{i<j} W(r_{ij})>0 .
$$

The same bounded-speed and no-collision argument as in note 15 gives complete trajectories and one minimum of $I$. Define the dense interval by $I/N\le R^2$ where $R=\lambda N^{1/d}$ and $\lambda>0$ is fixed. This controls root mean square radius. It does not ensure uniform density or constrain a dense subcluster after distant particles escape.

There are $N(N-1)/2$ separations with mean square $2I/(N-1)$. Jensen's inequality for the inverse square root gives throughout this interval

$$
\ddot I\ge\frac{N^2}{\sqrt 2 R}(1-1/N)^{3/2}.
$$

Integrate from the minimum, allowing either time direction. The length on **each** side is at most

$$
\boxed{\quad T_*=\left[\frac{2\sqrt2 R^3}{N(1-1/N)^{3/2}}\right]^{1/2}.\quad}
$$

For a zero-angular-momentum small oscillation the reduced mass is $1/2$. The frequencies for $u_2,u_3$ are $\sqrt2,\sqrt8$. At $\lambda=1$ and $d=3$ the limiting upper bounds are 0.379 and 0.757 cycles per side, respectively. These numbers depend on the density convention. The absence of a growing number of cycles at fixed $\lambda$ is more informative. This upper bound describes a global interval. A microscopic collision can be much faster.

More generally, a tail with $W\ge c r^{-\alpha}$ gives $T_*=O(N^{(2+\alpha-d)/(2d)})$ by the same argument. A change of the common normalization of the potential cannot remove this exponent in bond units. For negative total energy or confinement the positive lower bound can fail. After the dense interval, separately bound objects can continue operating. The estimate concerns the period available to the whole population together.

## 3. A moving reader can miss even an arbitrarily fast signal · E2

### Claim and scope

Take either potential in **three dimensions** on a common time interval of length $T\le2T_*$. Compare two histories whose initial data differ only on a set $S$ of material labels. Use one inertial frame and the same times. Let $X_i=|\delta q_i|$, $V_i=|\delta v_i|$ and suppose $\sum_i(X_i(0)+V_i(0))$ is bounded independently of $N$. Suppose every pair separation in each history stays above a fixed $a>0$ on the interval. The constant can be smaller than the equilibrium length.

Define the distance of label $i$ from the changed labels by

$$
d_i=\min_{j\in S}\sup_{0\le t\le T}|q_i(t)-q_j(t)|
$$

using the first history. In particular it is at least the initial distance to the nearest changed label. Then

$$
\boxed{\quad
\sum_i\sup_t(X_i+V_i)\le N^{o(1)},\qquad
\max_i d_i\sup_t(X_i+V_i)\le N^{o(1)} .
\quad}
$$

Here $N^{o(1)}$ denotes a bound growing more slowly than every fixed positive power of $N$. Hence a material group of bounded size initially at distance at least $N^\eta$, $\eta>0$, has a vanishing response in its full position and velocity history. A readout that still works under a fixed nonzero adversarial error in those quantities cannot distinguish the alternatives there. At most $N^{o(1)}$ disjoint groups can each gather an order-one sum of differences, even without the distance condition.

The force acts instantly. The claim limits robust **response** at a material receiver. It gives no relativistic front. A traveling source reading its own state, an apparatus absorbing the courier as part of its readout, an ideal measurement with unlimited precision or a discontinuous external intervention during the interval requires a separate model. The most important possible escape is the gap $a$. We remove it in Section 5.

### Step 1. Control the sum of the changes

Write $\rho(r)=r^{-3}+r^{-4}+r^{-5}$. For the central vector forces $f$ in either model,

$$
|f(x)-f(y)|\le C[\rho(|x|)+\rho(|y|)]\,|x-y|.
$$

For each term $x/|x|^s$ this follows by separating the change in length from that in direction and using the smaller endpoint radius. The straight segment between endpoints may pass through zero. The estimate uses only the endpoints.

Let $w_{ij}$ be the positive coefficient in this inequality for the two pair vectors in the two histories, with $w_{ii}=0$. It is symmetric. Packing nonoverlapping balls of radius $a/2$ gives a lower bound $c a j^{1/3}$ on the distance to the $j$th closest neighbor. Thus all row and column sums are $O_a(1+\log N)$. Choose $b\ge1$ with $b^2=C_a(1+\log N)$ dominating them. Enlarge the constant once to ensure for each relative vector $z=q_i-q_j$ within either history

$$
|\ddot z|\le b^2 |z|.
$$

Indeed each third body contributes a force difference at two positions, bounded by the two associated rows, and the mutual force divided by distance is bounded for $r\ge a$.

Set $Y_i=bX_i+V_i$. Using upper derivatives or the integral form of the equations,

$$
\dot Y_i\le bY_i+b^{-1}\sum_j w_{ij}(Y_i+Y_j).
$$

Summing gives a growth rate at most $3b$. Integrating the nonnegative right hand side for each label before summing its maximum yields

$$
\sum_i\sup_t Y_i(t)\le e^{3bT}\sum_i Y_i(0)=P.
$$

In three dimensions $T=O(1)$ and $P=N^{o(1)}$. This proof uses no cap on the speed of any individual particle.

### Step 2. A bound on visits by a fast particle

Put $M=\sup_t|z(t)|$ for one pair. A label cannot remain near another for long and also move far away under the preceding relative acceleration bound. More precisely, for any $s>1$,

$$
M\int_0^T |z(t)|^{-s}\,dt
\le C_{s,a}(1+bT)e^{bT}/b .
$$

To prove this, partition time into at most $1+bT$ intervals of length at most $1/b$. If two times in one interval have $|z|\le H$ and are $\tau$ apart, the deviation from the chord is at most $\tau^2\sup|\ddot z|/8$ between them. This is the integral bound for a twice differentiable curve with fixed endpoints. Therefore $\sup|z|\le 2H$ between the times. The speed at the earlier time is at most $2H/\tau+2b^2H\tau\le4H/\tau$. Propagating $b|z|+|\dot z|$ in either time direction gives $M\le 5H e^{bT}/(b\tau)$. The measure of times in that interval with $|z|\le H$ is at most the resulting upper bound on $\tau$. Sum the intervals and integrate the measure of these sublevel sets against $sH^{-s-1}dH$ from $a$ to infinity.

### Step 3. Weight the comparison by actual separation

Write $M_{ij}=\sup_t|q_i-q_j|$ in the first trajectory. The analogous maximum in the other differs by at most $2P/b$. Step 2 and the fixed gap imply

$$
B=\max_{i\ne j}\int_0^T M_{ij} w_{ij}(t)\,dt
\le C_a[(1+bT)e^{bT}/b+TP/b]=N^{o(1)} .
$$

The maxima $M_{ij}$ obey the triangle inequality, so $d_i\le d_j+M_{ij}$. Multiply the inequality for $Y_i$ by $d_i$. For $H(t)=\max_i d_iY_i(t)$ the initial term vanishes, and the part containing $M_{ij}$ after integration is at most $BP/b$ by Step 1. Hence

$$
H(t)\le 3b\int_0^t H(u)\,du+BP/b
\le e^{3bt} BP/b
$$

where the last bound is the integral Gronwall estimate for $H$. This proves the distant-reader claim. The constants can be very large. No useful finite instrument range follows without evaluating them.

[Classical lattice bounds](../evidence/sources/U.md#u189) and [long-range perturbation estimates](../evidence/sources/U.md#u190) motivate the comparison. [Mean-field work on the Vlasov–Poisson system](../evidence/sources/U.md#u191) uses related logarithmic control with probabilistic hypotheses and a cutoff. Here the labels themselves move, the comparison is deterministic and the gap is a hypothesis on two actual histories. We give the argument so the distinctions can be checked, without claiming priority.

## 4. Would most histories already contain local readers? · E2 and E4

We now need a measure. Use the [crossing flux of note 15](15-relational-expansion.md), conditional on the positions at $D=0$. Fix $E=0$ and total momentum zero. Either allow unrestricted angular momentum or set every component to zero. The velocity distribution is uniform on the sphere of allowed directions with squared radius $2K$. The flux factor $\dot D$ depends only on the positions and the fixed energy.

**Claim.** For $u_2$ in three dimensions, suppose the configurations have fixed minimum spacing $a$, $I/N\le\lambda^2 N^{2/3}$ and arbitrary weights within these restrictions. The expected number of pairs within a fixed distance $L$ with negative internal two-body energy at this crossing is $O(1)$ as $N$ grows. This is an upper bound on a candidate population at one instant. It does not count future capture or guarantee dynamical persistence.

Indeed, the inverse-distance attraction sums to at least order $N^{5/3}$ by Jensen's inequality. Packing bounds it above by the same order and the repulsive term by $O_a(N^{4/3})$. Consequently $K$ is of order $N^{5/3}$. For $u_3$ the extra inverse cube term sums to $O_a(N\log N)$ and the same conclusion holds. The constants in these statements are independent of the shape under the stated restrictions.

For an edge $e=(i,j)$ of the distance-$L$ graph, let $T_e v=(v_i-v_j)/\sqrt 2$ and let $C$ project onto the forbidden velocity directions. At most seven directions are removed by translation, dilation and rotations. The graph degree is bounded by a constant from packing. Hence

$$
\sum_e\operatorname{tr}(T_e C T_e^\top)
=\operatorname{tr}\!\left(C\sum_eT_e^\top T_e\right)=O(1).
$$

The sum inside is half the graph Laplacian on each coordinate, with norm at most the maximum degree. All but $O(1)$ edges therefore have $T_e(I-C)T_e^\top\ge I_3/2$. The relative velocity on each such edge is a projection from a sphere of dimension parameter $m=3N-O(1)$ followed by a linear map with singular values at least $1/\sqrt2$. The three-coordinate density of a sphere of radius $\sqrt{2K}$ is bounded by $\Gamma(m/2)/[\Gamma((m-3)/2)(2\pi K)^{3/2}]$. The resulting density after the linear map is at most $O((N/K)^{3/2})=O(N^{-1})$. Negative internal energy requires $|T_e v|$ bounded, because the potential has a finite lower bound. Sum over $O(N)$ edges and include the possible exceptional edges. In particular the chance of a fixed positive fraction of particles participating tends to zero.

This argument survives any change of cutoff or position weighting **within** the regular class with the same conditional velocities. It does not show that the full crossing law puts most of its weight there. If close clusters dominate, precisely this premise must be revisited.

### A finite family with a known geometry

Place the particles on a centered unit cubic grid of side $s$ with $N=s^3$. This is a conditional check, with the grid supplied. Count only nearest neighbors at the crossing under $u_2$. The grid has $I=N(s^2-1)/4$ and $3(s-1)s^2$ such edges. Kinetic energy equals minus the total potential, computed by summing displacements $(i,j,k)$ with multiplicity $(s-|i|)(s-|j|)(s-|k|)$ and dividing the ordered sum by two.

On an edge, the projected squared lengths along and across the bond are $1-1/(2I)$ and $1-3f/(4I)$, respectively, with $f=1$ at zero angular momentum and $f=0$ otherwise. Translation drops out, the dilation direction projects along the edge and the squared norm of each rotation generator is $2I/3$. If $x$ is the cosine of the angle of a uniform three-dimensional projection relative to the bond, write

$$
\lambda(x)=1-\frac{x^2}{2I}-\frac{3f(1-x^2)}{4I}.
$$

The squared length fraction of the three projected coordinates before this rescaling has the beta law with parameters $3/2,(3N-7-3f)/2$. Integrate its cumulative probability at $1/(2K\lambda(x))$ over uniform $x\in[-1,1]$. Multiplying by the number of edges gives the following expected counts.

| Particles | Angular momentum unrestricted | Angular momentum zero |
|---:|---:|---:|
| 64 | 1.93546 | 1.89574 |
| 512 | 1.82824 | 1.82307 |
| 4,096 | 1.72521 | 1.72458 |
| 32,768 | 1.66675 | 1.66667 |
| 262,144 | 1.63637 | 1.63636 |
| 2,097,152 | 1.62095 | 1.62095 |

These are quadratures of marginal probabilities. We did not evolve two million particles or assume that neighboring edges are independent.

## 5. An encounter that both binds and writes

Allow a close approach. In the following counterexample the number of particles is seven, the source distance and speed increase together, and the gap tends to zero. It tests the physical mechanism outside the hypotheses of the growing-population bound.

### A local perturbation that respects the global charges

Use $u_2$ in dimensionless units. A source triple starts at $x=-6,0,6$, all other coordinates zero. Give it horizontal velocities $(-V,0,V)$. The only choice, $\sigma=\pm1$, changes the transverse velocities to

$$
\frac{\sigma}{\sqrt V}\left(\tfrac12,-1,\tfrac12\right).
$$

Both alternatives have identical total momentum, angular momentum, energy and dilation. The momentum and angular momentum vanish. Source labels and velocities are otherwise the same. This varies a local state in two admissible histories. It presupposes no independent power to change a deterministic history with its entire past held fixed.

Near each of $x=\pm(6+V)$ put two particles that would **separate** in isolation. To specify the timing exactly, describe their nominal isolated state at $t=1$, then evolve each isolated pair to $t=0$. The lower member at the nominal encounter has transverse position $1.5/\sqrt V$ along $y$ and no other offset. Its partner is one equilibrium length away in direction $n$. Their center is at rest. Their relative velocity is $1.5n$, separating. The internal energy is $1.5^2/4-1/2=1/16>0$. The initial separation and radial speed are about 1.13523 and $-1.49051$. All forces act from time zero in the actual calculation.

In rank two both directions $n$ point along $y$. In rank three the left pair has $n_y=\sqrt{0.96}$ and $n_z=0.2$. In rank four keep this tilt and give the right pair the same tilt toward the fourth axis. The starting positions span the indicated dimensions. Neither pair contains the input at the start.

### Why the high-speed limit gives a finite signal · E2

The nominal transverse offset at the passage is $b=\beta/\sqrt V$ with $\beta=1.5-\sigma/2$, so $\beta$ is one or two. At short distances the repulsive acceleration is $x/|x|^4$. Its integral across the pass on the lower member gives a kick along positive $y$,

$$
k(\beta)=
\int_{-\infty}^{\infty}\frac{b\,dt}{[(Vt)^2+b^2]^2}
=\frac{\pi}{2 V b^2}=\frac{\pi}{2\beta^2}.
$$

The inverse-distance attraction contributes only $O(1/(Vb))$. A change of velocity of order one is a vanishing fraction of courier speed. Its effect on the internal energy of the receiving pair is finite.

For the limiting argument, keep $|t-1|\le M V^{-3/2}$ with $M$ fixed and large. Before this window the longitudinal distance from the nominal pass grows as $V|1-t|$. Integrating an inverse-cube acceleration from the outer region to this window gives an incoming velocity correction $O(M^{-2})$ and a position correction $O(V^{-3/2}/M)$ from that term. The inverse-square acceleration contributes $O(V^{-1/2}/M)$ to velocity and $O(V^{-2}\log V)$ to position. Interactions during departure from the central triple give the courier an additional $O(1/V)$ velocity and position error by the encounter. The other reader particle stays a finite transverse distance away. The isolated pair has a positive gap on this finite interval. Its smooth internal force multiplies the position estimates by a bounded factor. These estimates close by continuation with longitudinal distance at least half the nominal distance outside the window on approach, for large $V$ at fixed $M$.

Inside, rescale separation by $\sqrt V$ and time by $V^{3/2}$. The unperturbed relative path is a straight line of offset $\beta$. On bounded rescaled intervals the acceleration changes rescaled position by $O_M(V^{-1})$, since the physical acceleration is $O_M(V^{3/2})$. The limiting gap is nonzero in those variables. Integration gives the truncated kick. On departure the omitted impulse is again $O(M^{-2})+o(1)$ by the same longitudinal estimate. Take $V$ large first and then $M$ large.

The internal energy left in each new pair tends to

$$
\boxed{\quad E_{\rm new}=\frac1{16}-\frac34 n_y k(\beta)+\frac14 k(\beta)^2 .\quad}
$$

For both orientations the two energy ranges are negative and separated by the same threshold $-0.32$. At $n_y=1$ the values are approximately $-0.49875$ and $-0.19347$. The energy goes into the outgoing motion and other degrees of freedom. No dissipation term or blank binary register was inserted.

The strict energy margin also gives an increasing period of retention. After the passage at $t=2$ the external bodies are order $V$ away from either pair. The couriers continue outward with speed $V+O(1)$, while the two pair centers and middle source body have bounded speeds. For $2\le t\le cV$ at sufficiently small fixed $c>0$, continue while the external gaps exceed a fixed fraction of $V$ and the pair energies stay inside their margins. The cores bound internal speed and size there. External accelerations and the rate of change of pair energy are $O(V^{-2})$, giving $O(1/V)$ total drift. Center displacements of the slow groups are at most $O(cV)$ and the fast particles keep receding. These bounds improve the continuation margins. This gives long storage of **one** bit in a sequence of increasingly energetic, precisely aimed systems.

### Numerical tests · E4

The [program](../experiments/expansion_signals.py) integrates all 21 interactions. It checks both readers, two choices and three ranks at each of five speeds. Read times are $2,4,\ldots,42$. The table gives the largest absolute difference between any reading at that speed and its predicted limiting energy, using the correct orientation of each bond.

| Speed | Largest energy error | Minimum binding depth across all readings, rounded down |
|---:|---:|---:|
| 64 | 0.06798 | 0.121 |
| 256 | 0.03458 | 0.153 |
| 1,024 | 0.01734 | 0.170 |
| 4,096 | 0.00867 | 0.179 |
| 16,384 | 0.00433 | 0.183 |

Both pairs read the same bit at every one of the 21 sampled times in each of the 30 histories. The threshold was set between the analytically predicted ranges. The repeated readings are correlated. The adaptive DOP853 integration uses relative tolerance $4\times10^{-11}$ and absolute tolerance $4\times10^{-13}$, with a restart at the nominal pass. At speed 1,024 an RK45 calculation agrees on both energy extrema to within $10^{-6}$ in each case. The small relative drift in the large total energy alone would be a poor check on the small bond energies.

**Remove the mechanism.** At speed 1,024 cut the forces between the source triple and the other four bodies. Both pairs retain positive internal energy above 0.06 throughout the sampled reading window. This control changes the Hamiltonian. Keep every interaction and shift the targets transversely by one length instead. Both pairs again stay above 0.06 at the readings. The incoming geometry matters as much as the readout.

The energy cost scales as $V^2$ in bond units, the tolerance in transverse alignment as $V^{-1/2}$, and the angular tolerance at launch as $V^{-3/2}$. These are resources required by this construction. This construction supplies incoming positions and velocities with very particular correlations. Its material record is an energy difference. It includes neither an internal apparatus to report that difference nor repeated independent messages.

## 6. Does a balance of rates select three dimensions?

### A conditional way to get three · E3 and E6

Consider a comparison gas at fixed number density and crossing length $R\asymp N^{1/d}$. With an attractive $r^{-\alpha}$ potential and regular spacing, the scale of kinetic energy per particle at zero energy is $N/R^\alpha$ when the core contributes a lower order term to the total energy. For the two explicit potentials this holds in ranks two through four by packing. Take the characteristic relative speed

$$
V_N\asymp (N/R^\alpha)^{1/2}.
$$

Then the crossing time $R/V_N$ has the same exponent as the upper bound for the available time. A fast passage with repulsive core $r^{-p}$ imparts an order-one kick at $b\asymp V_N^{-1/p}$. Indeed the integral of the transverse force on a straight path scales as $1/(V_N b^p)$. At that offset the potential divided by the incoming kinetic energy is $O(V_N^{-1})$. An annulus of fixed relative width around this offset samples a transverse volume proportional to $b^{d-1}$.

For uniform uncorrelated targets the mean number of such passages during one crossing therefore scales as

$$
\Lambda\asymp R V_N^{-(d-1)/p}
\asymp N^{[2p-(d-1)(d-\alpha)]/(2pd)}.
$$

This is a geometric and impulse estimate in a competing gas model. It counts encounters in the specified band of kicks. The distribution of closest approaches under the full force remains open.

Make the **additional conjecture** that the powers of $N$ must vanish for both the time bound and this encounter count. Then

$$
d=\alpha+2,\qquad p=d-1 .
$$

If the core is also required to make no contribution to $W=-2u-ru'$ on its own, this forces $p=2$. Together these requirements give **$d=3,\ \alpha=1$**. The cancellation of the inverse-square term that hid information about orbital angles in [note 15](15-relational-expansion.md) has reappeared in the dimension argument.

There are three immediate attacks. The time bound is one-sided. Having more time or more encounters could be useful. The revised force with $p=3$ has the same time exponent and gives $\Lambda\asymp N^{1/9}$ in three dimensions. Most importantly, a collision need not leave a record.

### A hit without a record · E2 under a rival population law

Test the candidate against a hot gas in which the particle receiving a kick needs a companion within a fixed radius to form a bond. Assume the expected number of candidate companions per encounter is bounded. Given the hit and the final velocity of the struck particle, each candidate companion's conditional velocity density is bounded by $C V_N^{-d}$. This is a strong independence or spread assumption. An uncorrelated gas with velocities drawn from a fixed smooth bounded density rescaled by $V_N$ satisfies it in the instantaneous kick comparison. A co-moving stream or a dynamically focused three-body encounter need not.

Negative relative energy requires the companion velocity to lie inside a ball of fixed radius $2\sqrt{-\min u}$ around the final velocity of the struck particle. Hence the conditional probability of successful binding is at most a constant times $V_N^{-d}$, even if the kick was perfectly chosen. A union bound over candidates and expectation over the passage count give

$$
\mathbb E[\text{new local bonds from the counted encounters per crossing}]
\ \le\ C'\Lambda V_N^{-d}.
$$

For $d=3,\alpha=1,p=2$ the encounter estimate is constant and this bound falls as **$1/N$ per traversing messenger**. Even $O(N)$ such messengers have only an order-one upper bound on the expected total from this mechanism. With $p=3$ the per-messenger bound falls as $N^{-8/9}$. These bounds concern prompt capture at the specified fast encounters. They leave open slow interactions, collective cooling, preexisting substructure and resonant triples. We have not propagated the conditional independence premise from the flux measure through a real crossing.

We can quantify the price of departing from this rival. Let $q$ be the success probability under the reference encounter law and $s$ under a different law on the same event space. If $q\le C V_N^{-d}$, data processing to the indicator of success gives in bits

$$
D_{\rm KL}(P\Vert Q)\ge s\log_2(1/q)-h_2(s)
\ge s\,d\log_2 V_N-s\log_2 C-h_2(s).
$$

At the three-dimensional balance a fixed success fraction therefore needs a divergence growing at least as $s\log_2 N-O(1)$ per comparison with this reference. A deterministic correlation generated by the dynamics could supply such a departure. The inequality measures statistical distinguishability. It gives no energy in joules, no universal lower bound on the entropy of an initial universe and no right to add the costs of dependent encounters.

### Physical precedents and limits

[Atallah and colleagues](https://arxiv.org/abs/2402.12429) simulate binary formation from initially unbound bodies. [Ginat and Perets](https://arxiv.org/abs/2404.08040) analyze formation in a stellar population. [Banik and van den Bosch](https://arxiv.org/abs/2010.06632) examine impulsive encounters beyond the distant tide approximation. Energy exchange and capture by a third body are established ideas. The constructed near pass here uses a **repulsive** singular core and the record is a calibrated binary alternative. Astrophysical formation rates do not validate this channel. No new observations were taken. No claim of priority is made.

## 7. A common direction of size with opposite local histories

Could increasing size force local matter to write in the same direction? Construct two well-separated copies of the seven-body experiment. Start one at its original preparation time $t=0$ and the other at the first copy's state at $t=2$ with velocities reversed. Here the time origin is a chosen preparation, distinct from the minimum of the entire universe. Put the copies at transverse offsets $\pm L/2$, moving apart at unit speed each. Use **all** pair forces across and within the two groups.

For fixed packet speed and finite duration, intergroup accelerations are $O(L^{-2})$. The isolated histories have positive minimum gaps over this interval. Continuous dependence of solutions on the added forces therefore preserves the strict energy margins for large enough $L$. The contribution to initial $D$ from the separating centers grows linearly with $L$. The total energy is positive and $D$ remains positive. Size increases throughout.

At $L=20{,}000$ and speed 64, in all six rank and choice combinations, initial $D$ exceeds 120,000. In one region both pair energies move from above 0.06 to below $-0.1$. In the other both move from below $-0.1$ to above 0.06. The two groups exhibit opposite changes in binding on the **same expanding branch**.

This is an intentionally prepared reverse experiment. It defeats a universal implication from expansion to the direction of capture. It does not estimate the frequency of reverse preparations. Unbinding can disperse the evidence into departing particles. It does not erase the microscopic state. The trials are not evidence for opposite subjective experiences of time.

## 8. Where the proposal stands

| Charter direction | Result and remaining gap |
|---|---|
| Structure and dimensions | A pair of scaling conditions selects three only with extra premises. Aimed capture works at ranks two through four. The equation still preserves rank. |
| Time | The length of the dense era is bounded in local bond cycles. Expansion can coexist with both capture and release. |
| Quantum observations | Classical copying of a binary distinction gives neither Born probabilities nor a mechanism selecting one outcome. |
| Consciousness | A bound pair has a readable variable. No implication about subjective experience follows. |
| Self and memory | A new bond can retain a bit for a growing time. A continuing reader that updates its memory and maintains identity has yet to be constructed. |
| Limits of local access | Under a uniform separation condition even a moving material reader has a vanishing response at large initial range in three dimensions. A close encounter evades the premise. |
| Causality and agency | A localized intervention at equal global charges changes two outcomes. The source is prepared, and the model has no finite fundamental signal speed or account of who chooses the alternative. |
| Ontology | Complete histories, a conditional flux law and a comparison gas answer distinct questions. No probability that this particular universe or observer exists follows. |

**Mathematical unity.** One potential controls the virial time, a propagation estimate and formation by capture. The inverse-square core gives a special balance of exponents. That balance concerns an opportunity to interact.

**Physical mechanism.** A signal can create its own material records without initially bound detectors in this model. Order moves into the preparation of incoming velocities, target geometry and synchronized arrival. The controlled-density argument leaves a sharp unresolved alternative. A cold local velocity distribution could arise from the same dynamics, or it could be additional preparation disguised as a natural input.

**Ontological unity.** Neither alternative yet explains why one law, one observed history or a conscious subject exists. A theory of a shared past also needs many opportunities for later readers to check earlier records.

**Next decisive test.** Start with complete histories and count the approach velocities of actual neighbors just before the first capture and at later independent arrivals. Compare the probability of a velocity match to that from shuffling the companions while preserving the local one-particle distribution and conserved quantities. Include both time directions, the unsuccessful trials and post-capture survival. A dynamically generated population with narrow relative velocities would invalidate the hot-gas bound's premise. If comparable success requires selecting prepared incoming groups, the missing resource is still the origin of their correlations.

[Reproduce the checks](../REPRODUCING.md) · [Evidence ledger](../evidence/README.md) · [Open discussion](https://github.com/CPTM511/time-observation-reality/issues/6)
