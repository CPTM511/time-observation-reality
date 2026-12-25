# Can expansion give observers a past?

**Research note 15 · 25 December 2026 · v0.2.0-alpha.15**

[Charter](../paper/charter-v1.md) · [Question 6](https://github.com/CPTM511/time-observation-reality/issues/6) · [Calculation](../experiments/relational_expansion.py) · [Results](../experiments/relational_expansion.json) · [Assessment](../STATUS.md)

Imagine a universe with no first moment. Its parts attract at long distances and resist compression at short distances. Can this one interaction assemble matter, send news and give distant observers the same past? Would the demand that all three last pick out three spatial dimensions?

**Proposal · E6.** The same term in a reversible law that restores a disturbed bond could make the squared size of an unconfined universe strictly convex. On either side of its smallest size, the expansion could carry disturbances between surviving objects. If those objects can accumulate records, a common direction might be inferred internally. We try to defeat each step.

**What works.** A single pair law admits stable bonds and forces a unique minimum of size on every nonnegative-energy history. The result uses no chosen initial end. In prepared examples of full spatial rank two, three and four, the same interaction transfers a local binary choice to two distant pairs. With calibrated readers both pairs retain evidence on either side of the minimum.

**What fails.** Under the history measure below, in a specified dilute limit the typical zero-energy system has just **one** enduring pair. It is already bound at the minimum and stays bound in both directions. The other particles escape. A common direction of increasing size survives while a population of material recorders fails to appear. At fixed positive energy even the pair disappears in this limit. The law conserves spatial rank. Its simplest version also predicts the wrong sign for a measured orbital shift.

![The ranking of three spatial dimensions changes when the maximum allowed bond size changes. A prepared signal can be read on both branches.](../figures/relational-expansion.svg)

## 1. The universe being tested

[Note 14](14-observer-dimension.md) showed how a passive channel capable of removing heat could still fail to carry a fixed rate of fresh information to arbitrarily large distances. A reversible device on a line succeeded only with a supplied flow of inputs or stored references. Try a closed, unconfined system instead. A particle can bind, carry a disturbance or leave the neighborhood. There are no permanent source and receiver species, cold bath or incoming stream.

We distinguish four tests.

1. **Matter.** Does the law support a local structure of bounded size for arbitrarily long times? How often do several disjoint structures coexist?
2. **Signal.** Can a localized variation at fixed global conserved quantities be recognized from two distant local states across a range of reading times?
3. **Arrow.** Do the parts share a direction of increasing size? Can they identify it using local evidence? Is there a sustained excess of records on one side of an event?
4. **Selection.** Do the answers single out rank three when the force and the cost of preparation are kept fixed?

A pair is a minimal mechanical memory candidate. A single binary comparison is a weak test for a signal. Neither gives an account of life or experience. Requiring two disjoint bound pairs for two material recorders is a stated criterion for this model. Other sorts of observers might have other requirements.

### Relations first

Take $N$ identical unit masses. Describe a state by a positive semidefinite matrix $S$ of inner products among relative positions and velocities in the center-of-mass frame. For calculations factor $S=ZZ^\top$, with the rows of $Z$ given by the $N$ centered positions $Q$ followed by the $N$ velocities $V$. Both sets sum to zero. Pair distances follow from the position block by $r_{ij}^2=S_{ii}+S_{jj}-2S_{ij}$.

For a central pair potential $U(r)$, define a symmetric matrix $A$ with off-diagonal entries $-U'(r_{ij})/r_{ij}$ and zero row sums. Write

$$
M(S)=\begin{pmatrix}0&I_N\\-A&0\end{pmatrix},
\qquad
\dot S=M(S)S+S M(S)^\top .
$$

The rule refers to no coordinate grid, number of axes or nearest-neighbor graph. In a factorization it is exactly $\dot Q=V$, $\dot V=-AQ$. The ordinary mechanical description makes the same predictions for all of these relations. This use of invariants has established precedents [Dullin, U181](../evidence/sources/U.md#u181).

**A first falsification · E2.** Along a regular trajectory let $\dot F=M(S)F$ with $F(0)=I$. Then $S(t)=F(t)S(0)F(t)^\top$ with $F$ invertible. The joint rank $d$ is conserved. It is the least Euclidean dimension supporting all the positions and velocities. The position rank alone can fall at an instant. A dimension-free equation can preserve precisely the information one hoped it would explain.

The model assumes Euclidean inner products, identifiable particles, a differentiable time parameter up to reversal, quadratic inertia and instantaneous forces between every pair. It derives no metric signature, clock rate or light cone. No probability on ranks follows from the equation. All counts below are conditional on a specified rank.

## 2. A common coefficient for bonds and expansion · E2

Consider

$$
U(r)=\frac{h}{r^2}-\frac{g}{r^\alpha},
\qquad g,h>0,\quad 0<\alpha<2.
$$

At $\alpha=1$ this has the familiar Kratzer form [U182](../evidence/sources/U.md#u182). The general exponent is a hypothesis. There is an intrinsic length. This already departs from scale-free Newtonian gravitation.

Let $K$ be total kinetic energy, $E=K+\sum_{i<j}U(r_{ij})$, $I=\sum_i |q_i|^2=N^{-1}\sum_{i<j}r_{ij}^2$ and $D=\sum_i q_i\cdot v_i=\dot I/2$. Direct differentiation gives

$$
\dot D=2E+\sum_{i<j}W(r_{ij}),\qquad
W(r)=-2U(r)-rU'(r)=(2-\alpha)g r^{-\alpha}.
$$

For an isolated pair of reduced mass $\mu$, the squared frequency of radial oscillations around a circular orbit at fixed angular momentum, or at the zero-angular-momentum minimum, is

$$
\mu\omega_r^2=U''(r)+3U'(r)/r.
$$

The centrifugal curvature gives the second term at a circular solution. Consequently

$$
\boxed{\quad \mu r^2\omega_r^2=-r W'(r)=\alpha W(r).\quad}
$$

The first equality holds for general smooth central forces at such radii. Demanding that the last proportionality hold as a functional identity forces $W=C r^{-\alpha}$. Solving $(r^2 U)'=-rW$ yields the stated two-term potential. The term $h/r^2$ drops out of both tests. Its positive sign is an additional physical choice needed here to avoid collapse.

The minimum is at $r_0=(2h/\alpha g)^{1/(2-\alpha)}$. A negative pair energy prevents escape in isolation. The repulsive core bounds every pair potential from below and sends it to positive infinity at zero separation. At finite total energy and fixed $N$, all speeds are bounded and no pair can collide at zero distance. Solutions extend to all real times.

### A common geometric direction without a first instant

For $E\ge0$, $\dot D>0$ everywhere. A zero of $D$ must occur. If $D$ were positive for all times, $I$ would stay bounded to the past and therefore $W$ would have a positive lower bound there, forcing $D$ to become negative. The reversed argument excludes a permanently negative $D$. There is exactly one crossing, at which $I$ is minimal. On each branch $I$ grows without bound away from it. $D$ can order the trajectory even when an external time orientation is withheld.

This extends a familiar unconfined-system argument to the chosen core. [Barbour, Koslowski and Mercati](https://arxiv.org/abs/1409.0917) study the gravitational arrow using shape complexity. Their [discussion of Janus points](https://arxiv.org/abs/1604.03956) motivates using a crossing in place of an initial end. Here the monotone observable uses absolute scale. We have proved no monotonicity of shape complexity, entropy, knowledge or experience. A local reader with access only to a bond cannot evaluate $D$.

### Does this already select three?

Only with an added law. If the attractive tail must come from an unscreened isotropic flux in integer dimension $d>2$, its potential has $\alpha=d-2$. The interval $0<\alpha<2$ then leaves $d=3$. The flux assumption supplies the link. The same potential with $\alpha=1$ makes sense in every rank tested below. At $d=2$ the usual logarithmic potential lies outside this family. The derivation excludes neither alternative field laws nor other mechanisms of binding.

## 3. Which complete histories receive most weight?

A minimum of size is guaranteed. A low-entropy preparation there is a different claim. We count histories before looking for potential observers. This choice matters in an unbounded phase space [U184](../evidence/sources/U.md#u184), [U185](../evidence/sources/U.md#u185), [U186](../evidence/sources/U.md#u186).

Use orthonormal centered coordinates, $m=d(N-1)$ per configuration. Count each trajectory by its Liouville flux through $D=0$, retaining $\sqrt I\le R$ at that crossing. The unnormalized measure is

$$
\mathbf 1_{\sqrt I\le R}\,
\delta(H-E)\,\delta(D)\,\dot D\ dQ\,dV .
$$

The factor $\dot D$ cancels the time a trajectory spends traversing a thin layer around the section. It is positive here. Arrow reversal has equal weight. Removing the doubling for the two orientations changes no reported probability. A cutoff on the minimum size is explicit. $R$ imposes no wall during evolution. This is a probability only after normalization at finite $R$. There is no uniform probability on all histories.

Use either unrestricted angular momentum or componentwise zero angular momentum $J=Q^\top V-V^\top Q=0$ by inserting delta functions for its independent components. Denote the number of angular constraints by $\ell=0$ or $d(d-1)/2$. Define

$$
k=m-\ell,\qquad p=(k-1)/2,\qquad
B(Q)=
\begin{cases}
1 & \text{unrestricted},\\
\displaystyle\prod_{i<j}(\lambda_i+\lambda_j)^{1/2} & J=0,
\end{cases}
$$

where the $\lambda_i$ are eigenvalues of $Q^\top Q$. In principal axes the velocity constraints for distinct rotations are orthogonal and have squared lengths $\lambda_i+\lambda_j$. The dilation constraint is perpendicular to all rotations with length $|Q|=\sqrt I$. Integrating over the remaining velocity sphere gives the position density, up to a constant independent of $Q$ and $E$,

$$
\boxed{\quad
\frac{(2E+\sum W)\,[E-\sum U]_+^{p-1}}{|Q| B(Q)}
\quad (0<|Q|\le R).\quad}
$$

Here $[x]_+=\max(x,0)$. Conditional velocities are uniform in the permitted directions at the required kinetic energy. This uses the measure induced from Cartesian mechanics, including its weighting of shapes. Rotating or relabeling a configuration changes none of the tests.

We take $N$ fixed, $d\ge2$, $N\ge d+3$ and $\alpha p>d$ in what follows. In particular these hold for seven bodies, $d=2,3,4$ and $\alpha=1$ with either angular convention. The limit $R\to\infty$ is a dilute limit. A growing universe at fixed density could give a different answer.

## 4. A single surviving pair · E2

**Conditional result.** At $E=0$, with probability tending to one there is one pair at a finite separation scale at the crossing. The other separations grow on the scale $R$. With probability tending to one that pair stays bound on both branches and all other bodies separate from it and each other. At any fixed $E>0$, the limiting configuration instead consists entirely of scattering bodies. The conclusions concern a fixed finite number of particles in the preceding measure.

The distinction is between scales. The finite pair has a distribution with an unbounded tail. Its probability of lying below any *specified* distance need not approach one. The proof also shows that the pair typically survives through the crossing. Capture as a formation mechanism remains open.

### Counting the two contributions

Write $Z_R(E)$ for the integral of the boxed density. For a specified pair change to one vector $x=(q_i-q_j)/\sqrt 2$ and the orthogonal remaining rows $Y$ in the centered configuration. Define

$$
A=\int_{|Q|\le1}\frac{dQ}{|Q|B(Q)},\qquad
C={N\choose 2}2^{-d/2}
\int_{|Y|\le1}\frac{dY}{|Y|B(Y)}
\int_{\mathbb R^d} W(|z|)[-U(|z|)]_+^{p-1}\,dz .
$$

In $B(Y)$ use the same formula on the remaining rows. To see finiteness when $J=0$, let $\sigma_i$ be the singular values of $Y$ in decreasing order and $a_i$ the successive column lengths after orthogonal projection away from preceding columns. Then

$$
B(Y)\ge\prod_{i=1}^{d-1}\prod_{j=1}^i\sigma_j
\ge\prod_{i=1}^{d-1}\prod_{j=1}^i a_j,\qquad |Y|\ge a_1.
$$

The second inequality uses the maximal volume expansion of an $i$-frame. Integrate the columns successively in a unit ball, starting with the last. The radial density for $a_i$ is bounded by a constant times $a_i^{n-i}$ for $n=N-2$ rows. The largest required inverse power is $d$ on $a_1$, including the norm. All integrals are finite for $n\ge d+1$. The same bound applies to $Q$. The vector integral vanishes inside the zero of $U$ and has an integrable tail proportional to $r^{d-1-\alpha p}$.

For fixed $e\ge0$ take $E_R=e R^{-d/p}$, with units set by the potential. Then

$$
\boxed{\quad
\lim_{R\to\infty} R^{-(k-1-d)}Z_R(E_R)= C+2 A e^p .
\quad}
$$

The $C$ term is the weight of the single-pair configurations. The $2 A e^p$ term is the weight of fully dispersed configurations.

**Proof.** Fix a large separation $M$ in the potential's length units.

1. Partition configurations with minimum separation at most $M$ by their closest pair. Ties have measure zero. Hold $z=\sqrt2 x$ fixed and put $Y=R Y'$. For almost every $Y'$ all other separations grow proportionally to $R$. The Jacobian and denominator together yield $2^{-d/2}R^{k-1-d}$. The remaining denominator tends to $|Y'| B(Y')$. Since adding a row increases the Gram matrix in positive order, its reciprocal is dominated by $1/(|Y'| B(Y'))$. The potential has a finite lower bound, so admissible configurations at bounded energy have a uniform minimum separation and bounded kinetic energy. Dominated convergence gives $C$ truncated to $|z|\le M$. The set with two or more bounded separations contributes zero at this order, including triples.
2. In the region where all separations exceed $\eta R$ for fixed $\eta>0$, rescale every row by $R$. The product in the numerator, multiplied by $R^d$, tends to $2e^p$, since $\alpha>d/p$. Integration and then $\eta\downarrow0$ give $2A e^p$.
3. Between those regions, let $r$ be the shortest separation. The numerator is bounded by a constant times $E_R^p+r^{-\alpha p}$. The energy part after scaling is bounded by a constant times the $A$ integral over configurations with a separation below $\eta$. This vanishes as $\eta\downarrow0$. The remaining term is bounded by a constant times the finite $Y'$ integral times $\int_M^\infty r^{d-1-\alpha p}dr$. It vanishes as $M$ grows. This also excludes an uncounted intermediate population.

At fixed $E>0$ the same full rescaling gives $Z_R(E)/R^{k-1}\to 2AE^p$ by dominated convergence. The available kinetic energy and $\dot D$ are bounded uniformly at fixed energy, and almost every rescaled configuration has only diverging separations. A bounded smooth prior on an interval of nonnegative energies with positive mass above zero gives the dispersed limit as well, if applied to the unnormalized flux before the common normalization. Zero energy is a consequential choice of sector.

The limiting probability of the compact component at the crossover is $C/(C+2Ae^p)$. By changing the approach to zero energy one obtains different mixtures under the very same interaction. The history measure is part of the proposed explanation.

### An explicit distribution and a misleading preference for three

Let $r_c=(h/g)^{1/(2-\alpha)}$ be the zero of $U$. Conditional on the compact component, the radial weight is proportional to $r^{d-1}W(r)[-U(r)]_+^{p-1}dr$. Substituting $X=(r_c/r)^{2-\alpha}$ gives

$$
X\sim\operatorname{Beta}\left(\frac{\alpha p-d}{2-\alpha},p\right).
$$

At $N=7$, $g=h=\alpha=1$, $E=0$ and $J=0$, the pair minimum is $r_0=2$. The exact limiting probabilities below are rounded. Each column asks how often the pair at the crossing fits inside the indicated separation.

| Spatial rank | At most $r_0$ | At most $2r_0$ | At most $4r_0$ |
|---|---:|---:|---:|
| 2 | **22.66%** | 75.64% | 95.37% |
| 3 | 17.19% | **77.59%** | 97.25% |
| 4 | 12.37% | 75.70% | **97.47%** |

At the middle threshold even the ranking depends on how angular momentum is treated. With unrestricted angular momentum the probabilities become 79.96%, 86.74% and 90.90%. None of these is a probability for the rank itself. Choosing a favorable threshold after looking at the table would manufacture a dimension preference.

### Why the pair persists over all time

The preceding integral describes one section. Persistence needs a dynamical argument.

In the compact component the relative velocity row $w=(v_i-v_j)/\sqrt2$ becomes unconstrained by dilation and rotation in the limit. Divide the constraints by $R$. The row $x/R$ vanishes and the remaining rows are generically full rank. The uniform sphere of velocities therefore puts the fraction

$$
\frac{|w|^2}{2K}\ \Longrightarrow\
\operatorname{Beta}\left(\frac d2,\frac{k-1-d}{2}\right)
$$

in the pair's internal motion. This follows by normalizing independent Gaussian coordinates on the allowed subspace. Since $K\to-U(r)$ and the fraction is strictly less than one almost surely, its limiting internal energy is strictly negative. The other particles and pair center have relative velocities of order one.

Treat the pair center as a single cluster and the remaining bodies as singleton clusters. In the dispersed component all clusters are singletons. For almost every limiting configuration the free relative lines of each two clusters miss one another in rescaled coordinates. Indeed, the projection onto their relative velocity has a continuous density. Choose a centered row basis whose first available external row measures that separation. The remaining rows generically span $d$ dimensions since $N-3\ge d$. They can solve the dilation and rotation constraints for arbitrary values of the chosen velocity row. The projection of the velocity sphere is consequently absolutely continuous. In $d\ge2$ parallelism to a nonzero separation is a null event.

For clarity, first restrict to a set of probability arbitrarily close to one, with finite pair size, negative internal energy bounded away from zero where applicable, and a common $c>0$ such that every free separation exceeds $c(R+|t|)$ for both signs of time. This last bound follows from nonzero relative speeds and nonparallelism, by taking the minimum over finitely many lines. The constants may depend on the discarded probability. This argument uses fixed positive energy for the dispersed case and zero energy for the compact case.

Continue the exact motion while external separations exceed half this bound and the pair retains half its energy margin. Its size stays bounded since $U$ tends to zero. All external forces are $O((R+|t|)^{-1-\alpha})$. Their time integral in either direction is $O(R^{-\alpha})$. This controls cluster velocity errors, and the internal energy drift by the external differential force times the bounded relative speed. The center displacement error is at most $O(|t|R^{-\alpha})$. For sufficiently large $R$ these estimates strictly improve the assumed margins. Continuation gives the bounds for all times. Removing the arbitrarily small exception proves the stated probability limit.

Consequently, on each branch all external cluster separations eventually grow in its outward direction. The limiting velocities exist and are distinct. Yet a fixed-size variation preserving the pair center and keeping its energy safely negative can change a distant escaping body's velocity by at most $O(R^{-\alpha})$ in these separated histories. This limits a velocity readout at fixed resolution. A claim about all possible observation protocols would require more.

The tendency of attractive systems to favor a close pair is familiar [Chavanis, U187](../evidence/sources/U.md#u187). The counting here concerns unconfined histories with a lower bound on pair energy, a specified flux, and a large **outer** cutoff. It is distinct from increasing binding energy without bound at small distances.

## 5. Can two distant pairs actually record a fresh choice? · E4

The probability limit leaves open whether the same law can ever carry news. We deliberately prepare two readers, keep the interaction unchanged and test how much preparation we have supplied. The numerical protocol is exploratory. It tests finite survival and counterfactual sensitivity. It provides no estimate of the prevalence of observers.

### One local variation at fixed global charges

Use the seven-body system with $\alpha=g=h=1$. Before subtracting the center of mass, put a source triple at $(-6,0),(0,0),(6,0)$ and two reader centers at $(-70,8),(70,8)$. Each reader consists of two particles at unit offsets on opposite sides of its center. The bond axes are initially horizontal. For rank three tilt the left bond to the unit direction $(\sqrt{1-0.4^2},0,0.4)$. For rank four keep that tilt in the third direction and tilt the right bond by the same amount in the fourth. The initial position matrices have their stated full ranks. All configurations have two unexcited bonds with internal energy $-1/4$.

Give the triple horizontal velocities $(-1,0,1)$ and transverse velocities $0.08\,s(1,-2,1)$ for $s=\pm1$. Give both members of the left reader horizontal velocity $3/70$ and both on the right $-3/70$. Multiply every velocity by the same positive factor that sets $E=0$. Its value is independent of $s$. The motion has zero total momentum, zero angular momentum in every plane and $D=0$. Changing the sign affects only the central triple. The reader states are initially identical in the two alternatives.

This intervention compares two legal states on the crossing. In a closed deterministic history it also changes the other branch. It is a new bit relative to the local states of the readers there. An external choice with the entire past held fixed is not assumed.

### Reading the two branches

Each pair reads the local energy above its minimum,

$$
L=\tfrac14|v_i-v_j|^2+U(r_{ij})+\tfrac14 .
$$

At every integer sample $100\le |t|\le300$ the following ranges cover both readers and all three ranks. We round the outer ranges conservatively.

| Branch | Source choice | Range of $L$ |
|---|---:|---:|
| Positive | $+1$ | 0.003343 to 0.003683 |
| Positive | $-1$ | 0 to 0.000037 |
| Negative | $+1$ | 0 to 0.000007 |
| Negative | $-1$ | 0.000735 to 0.001114 |

On the positive branch an energy excess above 0.002 identifies $+1$. On the negative branch an excess above 0.0003 identifies $-1$. Both rules work at all 201 sample times for both readers at every rank. The stronger first threshold alone misses the weaker branch. A device with an unknown branch and a single uncalibrated low reading can confuse the two inputs. The separate decoders and their timing window were chosen after examining trajectories.

**Take away the branch label.** Restrict a reader to three bins separated by 0.0003 and 0.002. The two source choices and two sides of the crossing have equal prior weights in this diagnostic. The high bin identifies the positive branch with $s=+1$. The middle bin identifies the negative branch with $s=-1$. The low bin contains the other two alternatives with equal weights. Consequently either reader can infer the choice with best success $3/4$ from this coarse reading. Both readers together still score $3/4$ because their bins coincide. This conclusion survives additive errors up to $10^{-4}$ in the energy units. It is specific to these bins and this prior. It gives no optimality claim for more precise observations.

There is a second hidden convention. The prepared triple is moving horizontally apart in the chosen positive coordinate direction at the crossing. Give each complete trajectory and its velocity reverse equal weight too. Keep the input label $s$ attached to its reversed counterpart. The energy readings at coordinate times $+t$ and $-t$ then have identical distributions, even jointly for both readers. The best inference of the **coordinate sign** is exactly $1/2$, even with full precision, while the coarse input score stays $3/4$. The two sides remain physically distinguishable relative to the source motion in some trials. An absolute orientation and an arrow of local memory are separate questions.

In particular **both branches carry evidence about the same central variation**. Reversing every velocity at the crossing interchanges the branches. Leaving the state unchanged and reading backwards does not provide an independent stream of messages. The location of the preparation distinguishes the two sides of a record relative to that crossing. The result does not orient a whole universe.

Nearest sampled approaches of the two outer source particles to their respective reader centers occur at 63 or 66 time units on the positive branch and 83 or 86 on the negative branch. With all triple-to-reader interactions removed, changing $s$ has no detectable effect on either reader at the tested tolerance. Removing those terms changes the Hamiltonian, so this control tests coupling alone. The two laws can have different total energies at the same starting state. The original force extends to infinity. A close encounter and a travel time do not imply a strict signal speed.

**Selection and numerical checks.** An initial planar search varied the transverse factor over 0.02 to 0.20 in increments of 0.02, plus 0.24 and 0.28. At 0.12 and 0.14 one sign even gave positive pair energy during the sampled evolution. We explored 0.08 and 0.16 with extra coordinates and retained 0.08 for the equal-length bonds above. This is an existence demonstration. For the final choice all sampled pair energies remain negative over $|t|\le300$. An adaptive eighth-order integration with relative tolerance $10^{-10}$ and absolute tolerance $10^{-12}$ and a second, fixed-step velocity Verlet calculation with step $1/40$ give the same decisions. The largest reading difference in the decision window is below $1.2\times10^{-6}$. Reversal of initial velocities and integration with reversed time reproduce the original positions and reversed velocities. These checks leave the intervals between samples and the unlimited future unverified for this prepared example.

### How much preparation did this require? · E2

Keep even the specially arranged positions. Randomize the velocities uniformly at the same $E=0$, total momentum zero, $D=0$ and $J=0$. Require both bonds initially within $\epsilon=10^{-4}$ of their minima. Take the two orthonormal directions in velocity space that stretch the respective bonds radially, with opposite unit vectors divided by $\sqrt2$ on their endpoints. They are orthogonal to translations and rotations. Their inner products with the position vector are each $\sqrt2$. Projecting off dilation leaves a two-vector Gram matrix with eigenvalues $1,1-4/I$.

For both bonds to be ready, the sum of the squared projections on the original two directions must be at most $4\epsilon$. The fraction of the allowed velocity norm in the projected plane is $\operatorname{Beta}(1,(k-3)/2)$. Hence, when the fraction inside the parentheses lies in $[0,1]$,

$$
\Pr(\text{both ready}\mid Q,E,D,J)
\le 1-\left(1-\frac{2\epsilon}{K(1-4/I)}\right)^{(k-3)/2}.
$$

The upper bounds are **0.0761%, 0.1142% and 0.1427%** for ranks two, three and four, rounded upward. They already grant the geometry and ignore all transverse readiness requirements. These bound one chosen preparation. They do not bound every way of building a reader.

## 6. The physical force fails a sign test

A shared coefficient for expansion and bond stiffness leaves part of the potential completely invisible. We can ask an independent physical question. Which way should the point of closest approach of a bound orbit turn?

### Original proposal · E2 against E1

Apply the $\alpha=1$ potential as a proposed complete classical two-body explanation. Write $u=1/r$, $B=L_{\rm ang}^2/(2\mu)>0$ and use polar angle $\phi$. The radial energy is

$$
E_{\rm pair}=B(du/d\phi)^2+(B+h)u^2-gu.
$$

The oscillation period in angle is $2\pi\sqrt{B/(B+h)}$. For every positive $h$, the periapse shift per radial cycle is **negative**, at every eccentricity with two distinct turning points.

The [GRAVITY Collaboration study of S2](https://arxiv.org/abs/2004.07187) reports **prograde** precession near the Galactic center, about 12 arcminutes per orbit in their analysis, with fitted Schwarzschild scale $1.10\pm0.19$. The proposed bare force gives the opposite sign. It fails as a stand-alone explanation of the reported advance. This is a retrospective comparison with a published orbital inference. We did not fit raw astrometry, test the collaboration's nuisance parameters or derive a confidence level for a different potential. A small correction in a relativistic theory would need its own test.

### Repair and a sharper degeneracy · E2 and E4

Give both candidate forces the same new repulsive core and vary the signed inverse-square term,

$$
U_b(r)=-g/r+b/r^2+c/r^3,\quad c>0,\qquad
W_b=g/r+c/r^3,\qquad
\mu r^2\omega_r^2=g/r+3c/r^3 .
$$

The formula for the expansion rate at specified $E$ and separations and the radial stiffness at a given circular radius are independent of $b$. The full many-body trajectories can still differ. The single constant of proportionality from Section 2 is lost. The core keeps the system regular and the same large-distance decay allows the single-pair argument for $p>d$, with a different radial density.

Now compare eccentric orbits with the same inverse turning radii $u_a<u_p$. Their effective radial potential depends only on the combination

$$
B+b=K_*=\frac{g-c(u_a^2+u_au_p+u_p^2)}{u_a+u_p}.
$$

As long as $B=K_*-b>0$, the two orbits have the same energy and the same entire radial history in physical time if started at periapse. They differ in angular momentum. Factoring the radial polynomial and putting $u(\psi)=(u_p+u_a+(u_p-u_a)\cos\psi)/2$ gives the angle between consecutive periapses,

$$
\Phi=2\int_0^\pi
\sqrt{\frac{K_*-b}{K_*+c(u_a+u_p+u(\psi))}}\,d\psi .
$$

Positive $b$ gives retrograde motion. For $b< -c(u_a+2u_p)$ and $K_*>0$ the shift is prograde. As a numerical check take $g=c=1$, $u_p=0.001$ and $u_a=3u_p/47$. At $b=+1$ and $-1$ the shifts are respectively $-0.00334834$ and $+0.00333590$ radians. These radii are synthetic. No scale was inferred from S2.

Thus **two exactly identical histories of separation can hide opposite directions of orbital precession**. An angular observation or an independent measurement of angular momentum breaks this degeneracy. The repair introduces another short-distance term and a free coefficient. Obtaining the desired sign after looking at S2 gives no evidence for the repair over general relativity.

## 7. Finite checks and reproducibility · E4

The [program](../experiments/relational_expansion.py) and [results](../experiments/relational_expansion.json) include the trajectory tests, the independent radial integrals, and a finite-volume check of the counting argument. We used importance sampling to test the position law at finite cutoff. The analytical limits come from Section 4.

For each rank and $R=10^4,10^6$, use 65,536 proposals at seed $R+d$ in 16 equal blocks. Half are uniform inside the centered ball. For the other half select one pair and sample its radius $r=2X/(1-X)$ with $X\sim\operatorname{Beta}(d,p-d)$ using the **unrestricted** $p$. Use a uniform direction and draw the remaining orthonormal rows $Y$ uniformly in their ball of radius $R$. Proposals outside the full ball carry zero weight. Permutation symmetry permits fixing the proposed pair label while evaluating the mixture density over every label. This shortcut is restricted to permutation-invariant outputs.

More explicitly, let $S_j$ denote the area of the unit sphere in $j$ coordinates and $V_j=S_j/j$. Relative to uniform volume inside the ball the mixed proposal density is

$$
\frac12\left(1+
\frac{R^d V_m 2^{d/2}}{V_{m-d} S_d 2^d \operatorname{Beta}(d,p-d)}
\frac{1}{\binom N2}\sum_{i<j}(1+r_{ij}/2)^{-p}\right).
$$

Divide the position density by this factor and normalize by the sum of weights. For the zero-angular-momentum estimates a constant factor $R^\ell$ cancels. Use the same positions for the four energy and angular comparisons at each scale. For unrestricted angular momentum, $A=S_m/(m-1)$ and the radial integral in $C$ is $S_d\operatorname{Beta}(p-d,p)$ in the chosen units. The crossover uses $e=(C/2A)^{1/p}$, predicting equal component weights in the limit.

| Rank | $R=10^6$, zero energy | Limit | $R=10^6$, also $J=0$ | Limit | Crossover at $R=10^6$ | Crossover limit |
|---|---:|---:|---:|---:|---:|---:|
| 2 | 79.84% | 79.96% | 75.53% | 75.64% | 40.59% | 39.98% |
| 3 | 86.12% | 86.74% | 77.04% | 77.59% | 44.84% | 43.37% |
| 4 | 90.62% | 90.90% | 75.64% | 75.70% | 48.35% | 45.45% |

The event is **any separation at most four at the crossing**. The table does not count permanent records. At $E=1$ the corresponding probability tends to zero. The crossover is still visibly changing with the cutoff. The 4D, $J=0$, $R=10^4$ run is particularly unstable. Its weight-based effective count is only 81 and omitting a single block gives estimates ranging from 63.54% to 72.94%. We retain that run in the results. Block deletion measures sensitivity. It provides no confidence interval. The finite samples cannot certify a rare-event rate or the limiting dynamical theorem.

No raw experimental data, observed observer populations or estimates of cosmological prior odds enter the calculation. The derivations and two numerical implementations have been checked within this project. Independent replication and a priority assessment remain open.

## 8. What the candidate explains at each level

| Charter direction | Result and limit |
|---|---|
| Structure and higher dimensions | A relational equation preserves rank. Several ranks carry bonds and signals. No measure on dimensions emerges. |
| Time | The sign of change of size aligns for escaping clusters sufficiently far along a branch. A local clock or a thermodynamic direction needs more. |
| Quantum observation | The comparison is classical. It says nothing about the probabilities or uniqueness of outcomes in a quantum theory. |
| Consciousness | Bond energy can encode a bit. The subject who might experience that bit is unexplained. |
| Self and memory | Long-lived matter and a history of fresh records have different requirements. Finite-time retention of one answer supplies no theory of identity. |
| Limits of a local observer | A radial history can hide the sign of precession. A bond readout can hide which branch it belongs to. |
| Causation and agency | A difference confined to three central particles changes two distant readings at matched conserved quantities. The origin of a choice is assumed. |
| Ontology | The Gram and ordinary mechanical descriptions agree on their invariant observations. Neither assigns probabilities to realities or selects this one. |

**Mathematical unity.** Bond stiffness and the acceleration of the total size are related by a derivative. Their common blind spot is exactly an inverse-square term in the potential. Angular motion can reveal it.

**Physical unity.** The same law can bind and transmit under preparation. Its natural history count in this limit favors too few independent structures. The gravitational sign test also rules out taking the simplest potential literally as the whole observed interaction. Geometry alone cannot supply an entropy budget or an explanation of useful records.

**Ontological unity.** An unconfined universe provides a credible example of a common direction of size without a prescribed first instant. The choice of a nonnegative energy sector, a flux measure and its cutoff still matters. The result cannot establish that experience requires a particular number of dimensions.

### A sharper successor · E6

The next possibility is that a growing universe continually **forms new bound regions while existing regions separate**. Newly bound regions might convert binding energy into escaping signals, creating local opportunities to record events. Two rates now matter. How often do new structures form, and how quickly do previously connected structures lose contact?

Compare histories with growing particle number at fixed mean density, holding the short-distance physics fixed. Specify how the long-range energy and the distribution of total angular momentum scale before counting histories. Test a second way of regulating the same ensemble. Count actual capture, escaping carriers, and independently readable messages per surviving structure per local clock cycle. Compare both branches with an ordinary expanding gas containing prepared detectors. A mere collection of primordial bound pairs, or breakup without repeatable reception, fails the proposal. The central unresolved question is why recording should become common among the structures that survive.
