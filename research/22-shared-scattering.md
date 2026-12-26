# Can the force that binds matter give it a common past?

**Research note 22 · 26 December 2026 · v0.2.0-alpha.22**

[Charter](../paper/charter-v1.md) · [Issue 6](https://github.com/CPTM511/time-observation-reality/issues/6) · [Program](../experiments/shared_scattering.py) · [Results](../experiments/shared_scattering.json) · [Assessment](../STATUS.md)

Two distant systems remember the same event. They could carry copies prepared in advance. They could also have met the same messenger at different times. A sharper test is to change the messenger while keeping the readers unchanged, let it depart, and see whether each reader subsequently behaves differently because of what it retained.

**Candidate for a common law · E6.** Suppose the primitive world is a reversible self-interacting field. Long-lived concentrations of that field constitute matter. The very interaction that holds a concentration together changes its internal state in an encounter. Those changes survive separation, affect later interactions and eventually enable observers to form. If durable copies accumulate preferentially on the same side of encounters, they could give distant systems a common past without a fundamental time direction.

**One success and two failures.** In a classical field model the same nonlinear term supports stable localized pulses, writes one externally chosen bit into two disjoint pairs and makes each pair respond to its stored state in a later collision. No auxiliary recording gate is turned on. But independently random incoming orientations erase the ability to read this bit from the invariant polarization records, even with perfect instruments. And distinct orders of the same collisions can leave identical outgoing polarizations. Stable carriers do not by themselves generate a shared direction of memory or a complete history.

![The signal passes four pulses in two groups. Each group later collides. The number of preparations passing both changes drops from 4,096 to 2 when the permitted initial directions cover the whole sphere.](../figures/shared-scattering.svg)

**Scope.** [Note 21](21-internal-standards.md) removed the external clock and spatial grid but failed to bind material readers. This test restores a line, a continuous evolution parameter and a two-component field. It asks whether even with these advantages a single interaction can do the remaining work. The line and the field have no derivation from the matrix model. The examples describe waves in a specified geometry. They offer no derivation of three-dimensional space, gravity or a conscious observer.

## 1. One term for binding and exchange

In normalized units take the focusing Manakov equation for a classical column field $q(x,t)\in\mathbb C^2$ on the line,

$$
i q_t+q_{xx}+2(q^\dagger q)q=0 .
\tag{1}
$$

Assume smooth decaying data for the identities below. Complex conjugation and $t\mapsto-t$ reverse the motion. A common unitary change of the component axes changes no predictions about inner products. Writing $\rho=q^\dagger q$, the conserved quantities include

$$
M=\int \rho\,dx,\quad P=\operatorname{Im}\int q^\dagger q_x\,dx,\quad
H=\int(\|q_x\|^2-\rho^2)\,dx,\quad Q=\int qq^\dagger dx .
$$

Here $M=\operatorname{tr}Q$ is a wave norm, conventionally called mass. It is not a measured rest mass. The Hamiltonian variation gives (1). Translation and phase symmetry give momentum and norm conservation. In $\partial_t(qq^\dagger)$ the scalar nonlinear terms cancel and the remaining terms form a spatial derivative. Thus the entire two-by-two charge matrix $Q$ is conserved.

The exact moving pulse has the form

$$
q=a\,\operatorname{sech}[a(x-x_0-vt)]\,
e^{i[v(x-x_0)/2+(a^2-v^2/4)t+\phi]}p,\qquad p^\dagger p=1 .
\tag{2}
$$

It has $M=2a$, $P=av$ and $Q=2a\,pp^\dagger$. We refer to the ray $pp^\dagger$ as its polarization. A pulse of inverse width $a$ has a natural width $1/a$ and rest phase rate $a^2$. These are linked by (1). A phase rate requires a reference to function as a clock. We will use scattering shifts measured in pulse widths, which do not require a common phase origin. With dispersion coefficient one, $t$ scales as length squared, $a$ and $v$ as inverse length, and $H$ as inverse length cubed. The velocities are free parameters. The field equation has no relativistic speed limit.

### A binding identity · E2

For $M>0$ remove the center momentum by $\psi=e^{-iPx/M}q$ and write $F(x)=\int_{-\infty}^x\|\psi(y)\|^2dy$. Completing a square gives

$$
\boxed{\quad H-\frac{P^2}{M}+\frac{M^3}{12}
=\int\|\psi_x+(F-M/2)\psi\|^2dx\ \ge 0 .\quad}
\tag{3}
$$

The derivative term contributes $\int\|q_x\|^2dx-P^2/M$. The cross term integrates to $-\int\rho^2dx$ because $F'=\rho$. The remaining integral is $\int_0^M(u-M/2)^2du=M^3/12$. Equality requires a constant vector direction and $\rho'= (M-2F)\rho$, hence $\rho=F(M-F)$ with the integration constant fixed at the left end. Solving this logistic equation gives (2) at a fixed time with $a=M/2$.

The least energy in the rest frame is $-M^3/12$. Splitting into two infinitely separated fragments of norms $m$ and $M-m$ raises the minimum by $M m(M-m)/4$ for $0<m<M$. Relative kinetic energy raises it further. This gives a binding criterion for the whole pulse.

**Stability of the shape.** Let the right side of (3) be $\varepsilon$ and the vector inside the norm be $r$. The derivative of $\rho-F(M-F)$ is $2\operatorname{Re}(\psi^\dagger r)$. Integration and Cauchy–Schwarz give

$$
|\rho(x)-F(x)(M-F(x))|\le 2\sqrt{M\varepsilon}.
$$

At any median of the norm the peak is therefore at least $M^2/4-2\sqrt{M\varepsilon}$. More precisely consider any sequence at fixed positive mass with $\varepsilon\to0$, centered on a median. On each finite interval the scalar equation for $F$ differs uniformly from the logistic equation by a vanishing error. The integral inequality for the difference bounds it by the error times the interval length times an exponential in that length. Thus $F$ converges locally uniformly. A subsequence of $\psi(0)$ converges to a vector of length $M/2$. Solving the first-order equation for $\psi$ with $\|r\|_2\to0$ then gives local convergence to the solitary profile. Convergence of $F$ at both ends of large fixed intervals makes the norm in the tails uniformly small. The same first-order equation now gives convergence of the derivatives in $L^2$ as well. This proves closeness to the solitary orbit for small deficit by contradiction. Conservation makes the estimate uniform in time at fixed charges. This argument concerns orbital stability up to translation and internal direction. General work on coupled standing waves includes [U235](../evidence/sources/U.md#u235).

**What forms without an exact pulse?** Whenever $H-P^2/M<0$, complete dilution is impossible since $M\|\rho\|_\infty\ge\int\rho^2dx\ge P^2/M-H$. This strict condition survives small perturbations. It supplies neither a unique fragment nor an event recorder. Removing the entire attractive term gives the free equation. For integrable input its kernel has modulus $(4\pi|t|)^{-1/2}$, so the peak amplitude tends to zero.

A scalar input $B\,\operatorname{sech}(\beta x)p$ permits a stronger check. In the usual spatial scattering equations for $y=\beta x$, set $A=B/\beta$, $\kappa=A-1/2$. Direct substitution shows that

$$
f=e^{-y/2}\operatorname{sech}^{A}y,\qquad
g=-e^{y/2}\operatorname{sech}^{A}y
$$

solve $f'=\kappa f+A\operatorname{sech}(y)g$ and $g'=-A\operatorname{sech}(y)f-\kappa g$. Both are square integrable for $A>1/2$. With the standard inverse-scattering correspondence this discrete component gives a soliton of inverse width $2\beta\kappa=2B-\beta$ [U236](../evidence/sources/U.md#u236), [U237](../evidence/sources/U.md#u237). Taking $B=1.25$, $\beta=1.5$ predicts a unit-width component even though the launched profile is different. The initial mass is $25/12$, of which this component accounts for 2. The rest can disperse. This is an isolated-pulse calculation. In the integrable description the discrete eigenvalue was present all along. A visible concentration can emerge without creating a new spectral degree of freedom. The question of how often a universe makes such inputs is open.

## 2. Transfer by exactly the same field

The classical polarization scattering law and the use of pulses to transfer information are established results. See [U229](../evidence/sources/U.md#u229), [U230](../evidence/sources/U.md#u230) and [U231](../evidence/sources/U.md#u231). We use a column convention and drop unobservable overall phases.

Let a pulse of width parameter $a$ and speed $v$ overtake a pulse with $b$ and $w<v$. Let their incoming unit columns be $p,q$ and put

$$
d=(v-w)/2,\quad s=|p^\dagger q|^2,\quad
\ell=d^2+(a-b)^2,\quad T=\ell+4ab s .
$$

In this section $q$ is the second polarization. The separated outgoing rays are represented by $Up,Uq$ with

$$
U=\frac{d I+i[2a pp^\dagger+2b qq^\dagger-(a+b)I]}{\sqrt T}.
\tag{4}
$$

For example the numerator acting on $p$ gives $[d+i(a-b)]p+2ib q(q^\dagger p)$. The traceless Hermitian matrix in brackets squares to $[(a-b)^2+4ab s]I$ in two components, proving unitarity. Both rays rotate together and retain their overlap. The weighted sum of their projectors commutes with $U$ and remains fixed. This also makes the inverse explicit. The forward advance of the faster center relative to free extrapolation is

$$
a\,\Delta x_{\rm fast}
=\tfrac12\log\!\left(\frac{(\ell+4ab)T}{\ell^2}\right),
\qquad b\,\Delta x_{\rm slow}=-a\,\Delta x_{\rm fast}.
\tag{5}
$$

Here and in the displacement formulae the logarithm is natural. These are **asymptotic** scattering data. Applying the pair map successively is justified for isolated encounters and compatible with the many-soliton factorization theorem. We test the independent field evolution at finite separation below. Equation (5) uses input overlap, as in [U230, equations 3–7](../evidence/sources/U.md#u230). A convention mixing one incoming and one outgoing vector changes the appearance of the formula.

### How much record can one signal leave? · E2

Give each fresh receiver the same incoming ray $e$. It need not know the message. Write $z=1-|e^\dagger p|^2$ for the signal's fraction orthogonal to $e$. A new receiver with incoming ray $e$ acquires fraction $r=1-|e^\dagger Ue|^2$. Equation (4) and conservation give

$$
r=\frac{4a^2 z(1-z)}{d^2+(a+b)^2-4abz},
\quad az'=az-br,\quad
\frac{z'}{1-z'}=\frac{d^2+(a-b)^2}{d^2+(a+b)^2}\frac{z}{1-z}.
\tag{6}
$$

At $z=0$ and $z=1$ no polarization transfer occurs. The odds formula applies for $z<1$. For intermediate inputs the multiplicative factor is less than one. Successive encounters deplete the transferable fraction even when the signal itself stays bound. At very large relative speed the transfer decays as $d^{-2}$. The same parameters that fix a packet's mass and width enter both the transfer and the later displacement.

A single outgoing ray has no intrinsic orientation without a reference. Give a reader two equal-width pulses with outgoing rays $u,v$ and use the **relative** record

$$
C=1-|u^\dagger v|^2 .
$$

It is invariant under a common change of component axes, independent of the individual overall phases, and preserved through a mutual encounter by (4). The largest eigenvalue of $uu^\dagger+vv^\dagger$ is $1+\sqrt{1-C}$. Consequently the sum of the two orthogonal fractions relative to any $e$ is at least $1-\sqrt{1-C}$. For $k$ disjoint pairs with $C\ge c>0$ and initially aligned receivers of width parameter $b$, positivity and conservation imply

$$
\boxed{\quad k\,b(1-\sqrt{1-c})\le a z_{\rm in} .\quad}
\tag{7}
$$

This bound assumes the named signal is the only source of orthogonal norm in the interacting set. It is unaffected by subsequent mutual rotations inside a pair. Additional incoming signals, an initially excited medium, decreasing $b$ or better contrast sensitivity change the resource count. It bounds readable pairs at a specified contrast, not an abstract number of bits in a continuum.

## 3. Two disjoint records and a later physical response

Consider six pulses of inverse width one. There are no fixed detector or sender species. Their different roles below are established by their initial velocities, positions and polarizations. All evolve by (1) without switches after launch. The setup deliberately grants a signal and prepared receivers. It tests a capability, leaving their origin to be challenged separately.

| Pulse | Initial center | Velocity | Polarization at launch |
|---|---:|---:|---|
| Signal | 0 | 4 | $(\sqrt{1-z},\sqrt z)$ |
| A1 | 24 | −1 | $(1,0)$ |
| A2 | 80 | −3 | $(1,0)$ |
| B1 | 104 | 2 | $(1,0)$ |
| B2 | 288 | 0 | $(1,0)$ |
| Compensation | −24 | −4 | $(-\sqrt z,\sqrt{1-z})$ |

The challenge bit selects $z=0$ or $z=1/2$. Only the signal and an orthogonal, receding compensation pulse change. In the separated limit the total matrix charge is $2I+8ee^\dagger$, with $e=(1,0)^T$, in both cases. Norm, momentum and energy also match. We do not assume equality of the entire inverse-scattering data. This is a choice between two allowed preparations, not a derivation of a free decision by an observer. The distant compensation enforces a charge balance. It does not enter the forward encounters. Pulse tails are nonzero in a finite field simulation.

The signal passes A1 and A2, and later B1 and B2. In each group the faster member catches its partner after both have encountered the signal. The free trajectories give the first two writes near times 4.8 and 11.43, the A encounter at 28, the B writes near 52 and 72, and the B encounter at 92. Accounting for shifts changes these estimates. The A encounter commutes with the signal's subsequent B encounters because the sets of participating pulses are disjoint.

**What to measure.** Take the contrast of each pair once the signal has passed. The subsequent overtaking in that pair gives a physical readout. In both pairs the relative speed is two, so (5) becomes

$$
\Delta x_{\rm fast}(C)=\tfrac12\log[5(5-4C)],\qquad
\Delta x_{\rm fast}(0)-\Delta x_{\rm fast}(C)=-\tfrac12\log(1-4C/5).
\tag{8}
$$

The faster pulse shifts less when the stored difference is larger. One can infer the dimensionless shift by extrapolating the incoming and outgoing center lines in units of the same pulse width. The relative record is accessible to their own interaction without a laboratory polarization axis. A laboratory measuring the shift still needs position observations or an equivalent timing reference.

**Prediction and test.** For $z=1/2$ the remaining fractions in the messenger after each encounter are $0.378788,0.314910,0.084192,0.043946$. For the aligned alternative they stay at zero. For an independent evaluation of the angle, let $w$ be the ratio of second to first complex component of the messenger. In the equal-width case the new receiver ratio is $2iw/[d(1+|w|^2)+2i]$, and the messenger's outgoing ratio is $dw/(d+2i)$. For two receiver ratios $h,k$ the contrast is $|h-k|^2/[(1+|h|^2)(1+|k|^2)]$. These scalar equations generate the predictions checked by the offline verifier.

| Case | A contrast | B contrast | A advance | B advance |
|---|---:|---:|---:|---:|
| Aligned message, separated prediction | 0 | 0 | 1.609438 | 1.609438 |
| Aligned message, finest field run | 0.000000 | 0.000000 | 1.608931 | 1.610455 |
| Changed message, separated prediction | 0.041131 | 0.150535 | 1.592709 | 1.545278 |
| Changed message, finest field run | 0.041108 | 0.150536 | 1.593002 | 1.546004 |

The fixed decision rule reads one when $C>0.02$. The threshold was selected **after** the analytic prediction and before the field calculations. It is a calibrated demonstration, not an independent search for the optimal threshold. Both groups pass it. They are progressively farther apart. At $t=108$ the free center estimates put the group midpoints 468 width units apart. The two members within each group are themselves separating. Access to both members after that separation is an additional resource. The autonomous readout occurs at their encounter.

### Does the record cause the later response?

1. **Remove the writing encounter.** In the scattering comparison bypass just the signal-to-receiver maps, keeping the receiver interactions. A pair preserves its prior overlap. Neither readout changes with the message. Separate noninteracting copies of the medium for the signal and the readers implement this routing in the separated limit, preserving the additive charges. The routing is an alternative law.
2. **Leave a prearranged answer.** An archive could replay the original trajectories on a fixed trial. With the archive held fixed while changing the live source, its outputs stay fixed. The coupled system instead switches both answers. This conclusion needs independent control of the alternative preparation. A script allowed to know and change with every setting cannot be excluded from passive observations.
3. **Hold the approach fixed.** The signal also shifts positions. To isolate polarization, restart just two pulses at $-16,16$ with velocities $1,-1$, equal widths and equal initial center phases. Change only the relative ray, using $(1,0)$ and $(\sqrt{1-C},\sqrt C)$. For $C=0,C_A,C_B$ the measured advances are $1.609406$, $1.592678$, $1.545249$. Each is within $0.00004$ of (8). This control addresses a timing explanation of the shift. It is an intervention on the proposed memory variable, separate from the autonomous run.

An undisturbed isolated soliton has constant polarization. In the separated integrable sector the outgoing polarizations persist, and a common rotation in the pair's own readout preserves $C$. A further encounter with only one member can change it. For example applying the signal to just one initially aligned member already produces the nonzero $r$ in (6). We have a protected relative quantity for a specified set of encounters. We have no universal lifetime in a gas, bath or expanding universe.

## 4. Try to destroy the shared past

### What if no one aligned the readers?

A polarization ray in two complex dimensions is a point on a sphere. Write $\mu$ for the uniform rotation-invariant probability on that sphere. Each pair map (4) preserves the product measure $\mu\otimes\mu$. To see this, condition on $s$. The common rotation group acts transitively on ordered pairs at fixed overlap. Its invariant probability there is unique, obtained by applying a uniform common rotation to any representative. Equation (4) preserves $s$ and commutes with common rotations. It therefore preserves that conditional probability and the full product measure. Composing the maps preserves independent uniform rays for any fixed schedule in this model.

A sharper result applies to our two choices of messenger. Draw only the four receivers independently from $\mu$. Any two pure messenger rays are connected by a common rotation. Rotating all four inputs leaves their law unchanged. The entire vector of final **relative** contrasts is invariant under that rotation. The conditional law of the records must therefore be identical for the two messages. Even the optimal decision based on all these contrasts together succeeds with probability $1/2$ for equal priors. External axes, access to other channels, or messages encoded in a different invariant can change the question.

This result does not assume the receivers must see a weak interaction. On the contrary, random encounters can change the rays substantially. What fails is their use as an agreed reference for this bit.

### A preparation cost for redundant records · E2

Consider $m$ receivers with joint incoming ray distribution $\nu$ independent of the fair bit $X$. The messenger carries $X$ only in its own ray. The fixed scattering map acts on these $m+1$ rays. Exclude the receding compensation pulse from this set. For disjoint groups of outgoing receiver rays let $R_i$ be any local record invariant under common rotations. Let $e_i$ be the probability of incorrectly decoding $X$ from that record. In bits,

$$
\boxed{\quad\sum_i[1-h_2(e_i)]\le D_{\rm KL}(\nu\Vert\mu^{\otimes m}).\quad}
\tag{9}
$$

Here $h_2$ is the binary entropy function. The right side counts directional preparation and correlations relative to the independent uniform ensemble. It is not a thermodynamic heat cost.

**Proof.** Apply a common random unitary to the input for each fixed label. This changes no invariant readout. The messenger is now uniform. Conditional on its new ray, the receiver law is a mixture of rotated copies of $\nu$. Convexity and rotation invariance bound its relative entropy to the product uniform law by the original right side. By the chain rule the full rotated input satisfies the same bound for each label. Invertibility and product-measure preservation carry it to the output. Project to the records and use data processing. Their reference law under independent uniform outputs is a product $\prod_i Q_i$ since the groups are disjoint. For each label, divergence to that product is at least the sum of the individual divergences, the difference being total correlation. Averaging over labels gives

$$
\sum_i I(X:R_i)
\le\sum_i\mathbb E_X D_{\rm KL}(P_{R_i|X}\Vert Q_i)
\le D_{\rm KL}(\nu\Vert\mu^{\otimes m}).
$$

The first inequality drops $\sum_i D_{\rm KL}(P_{R_i}\Vert Q_i)$. Given a binary estimate and whether it is wrong, the true bit is known. Thus $H(X|R_i)\le h_2(e_i)$, proving (9). For background on these information inequalities see [U179](../evidence/sources/U.md#u179).

The bound is necessary and can be loose. Perfectly aligned delta distributions have infinite divergence. For independent uniform caps occupying fraction $\epsilon>0$ of the sphere, it is $m\log_2(1/\epsilon)$. Equations (7) and (9) charge different resources. The first charges transferred field norm against a fixed contrast target in an aligned preparation. The second charges useful references against decoding reliability without an external polarization axis.

### Paired perturbations · E4

For each cap size draw 4,096 sets of receiver rays. Hold all incoming rays of the readers fixed and change only the message and its compensation. A stringent pass requires **both** groups to answer zero in the first trial and **both** to answer one in the second.

| Allowed fraction of directions | Both correct for zero | Both correct for one | Same preparation correct for both choices |
|---:|---:|---:|---:|
| Exactly aligned | 4,096 | 4,096 | 4,096 |
| 0.001 | 4,096 | 4,096 | 4,096 |
| 0.01 | 3,278 | 3,517 | 2,825 |
| 0.1 | 130 | 3,364 | 99 |
| 1 | 2 | 3,957 | 2 |

The last row shows how counting successes on the changed message alone would mislead. The threshold almost always returns one. The two successes in the paired test are counterfactual switches for selected draws. They do not contradict the no-information result for a single trial with unknown random preparation. These are conditional synthetic counts using a particular rule. They are not predictions about the prevalence of observers. For a fixed axis and independent uniform rays, putting all four in a prescribed cap of fraction 0.001 has probability $10^{-12}$. This is the cost of that sufficient preparation, not a bound on all ways of forming a record.

### Can the reference be internal?

Yes, for the prepared example. Rotate **all six** incoming polarizations by the same uniformly drawn unitary, unknown to every reader. Every individual incoming ray now looks uniform for either message. Equivariance keeps both records and both shifts exactly as in section 3. The bit is in the relation between the source and the common reference. If the readers are jointly rotation invariant but the signal is set independently of their orientation, rotating the readers as a group gives the no-information argument again. Even perfect mutual alignment of the readers then fails for this encoding. The missing resource can be a relation among systems with individually featureless statistics. The rotated six-pulse construction correlates the messenger and readers conditional on the label, outside the independent preparation in (9).

Could repeated encounters make the reference? In a gas of independent uniform rays evolving by any fixed sequence of these pair maps, inspect a designated set of $m$ rays at one specified stage. The probability that every other ray lies within a cap of area fraction $\epsilon$ around the first is $\epsilon^{m-1}$. Condition on that first ray and use product invariance. For $L$ candidate sets and stages selected in advance, the probability of seeing it at least once is bounded by $\min(1,L\epsilon^{m-1})$ by the union bound, even for dependent stages. Four pulses with $\epsilon=0.001$ give $10^{-9}$ per inspection. This test requires no chosen laboratory axis. It says nothing about a different recording scheme, position-dependent selection, or a device that collects rare fluctuations using another memory. Count the number of opportunities before inferring rarity in a large universe.

## 5. The same event, the same chronology and the same arrow

**A shared cause.** In the prepared run one moving object encounters both groups. The two disjoint physical responses change with the earlier setting, and its removal blocks the change. This explains agreement about one variable when the groups later separate. Agreement at a single setting would also occur for two prearranged archives. The counterfactual comparison distinguishes the fixed archive under the stated controls.

**A missing order · E3 and E4.** Put three pulses in initial left-to-right order $0,1,2$ with speeds $4,1,-2$ and inverse widths $1.3,0.8,1.1$. Choose gaps $D,3D$ or $3D,D$ for large $D$. The two orders of well-separated crossings are

$$
(01),(02),(12) \qquad\text{and}\qquad (12),(02),(01).
$$

The first crossing changes, but the final polarization of **each labeled pulse** is identical in the asymptotic scattering description. This is an instance of the factorization result of [Tsuchida, theorem 5.4](../evidence/sources/U.md#u231). For 1,024 independent random triples of normalized complex columns, the largest absolute entry difference between final projectors was below $10^{-10}$ for the two schedules. Reading every outgoing polarization with arbitrary precision cannot retrieve this ordering in the ideal map. Positions, early samples and intervening probes can carry other evidence. The histories differ in their incoming gaps. There is no ambiguity in the inverse evolution of a full field state.

**A missing direction · E2.** For a scattering window define the signed change

$$
W=\sum_{i=A,B}\big(C_i^{\rm out}-C_i^{\rm in}\big).
$$

It tests growth of a specified contrast. It is neither entropy nor a universal definition of memory. In the aligned preparation with the changed signal, $W$ is about $+0.19167$. Conjugate the outgoing rays and reverse all velocities and the order of encounters. The matrix in square brackets in (4) is conserved by the collision, so the conjugated encounter acts as the inverse up to conjugation. Each group now loses exactly the contrast that it previously acquired. Both signs reverse together. The numerical inverse check restores the messenger and all four readers in every paired trial.

For a distribution of histories invariant under this reversal, every set of $W$ values has the probability of its negative. One example uses independent uniform input rays and equal weights for a schedule and its reverse, since the output law is again product uniform. A definite sign in **each** realization, or alignment of many signs inside one branch, remains possible in a symmetric ensemble. This symmetry alone establishes neither alignment nor its absence. In the selected trial the preparation puts two initially quiet readers on the same side of the passing signal. Its reverse starts with special correlations. No probability argument here favors either boundary condition.

There is a useful stronger check on alignment in the uniform ensemble. At any one specified stage, disjoint pairs have independent contrasts uniform on $[0,1]$. Conditional on the first ray in a pair, the area within contrast $c$ is $c$. Thus the chance that $k$ designated pairs all have contrast at most $c$ on the same side is $c^k$. Requiring that each also crosses the threshold in the other direction can only lower it. Allowing either side gives an upper bound $\min(1,2c^k)$. This bound is for a fixed record convention at two fixed stages. It does not assume independent changes across time. A universe can have many candidate regions and many possible conventions.

The model supplies a common parameter and freely separating centers. A collection of distinct velocities also separates at large negative times. Dispersion alone cannot decide which end of a history has readable evidence of the other. A common past needs a common causal reach, a record that survives and a way to discriminate the events in question. A shared thermodynamic direction would additionally require a dynamical or statistical explanation of why suitable recording conditions occur on the same temporal side in many regions.

## 6. How to challenge the calculation

### Direct field evolution · E4

The [program](../experiments/shared_scattering.py) includes a solver that does not apply the collision formula to evolve the field. Start with the sum of (2) at zero time and $\phi=0$, on the periodic interval $[-512,512)$. Apply a Fourier half step $e^{-ik^2\Delta t/2}$, a local step $e^{2i\rho\Delta t}$ and another Fourier half step. Here $k$ is the angular wavenumber. Consecutive half steps are combined. At time $t$, in a window of radius 8 around each free center, form $\Pi=\int qq^\dagger dx/\int\rho dx$ and the density-weighted centroid relative to the free center. Estimate contrast by $1-\operatorname{tr}(\Pi_1\Pi_2)$ and advance by the change of the faster centroid residual. Measure A at $18,40,108$ and B at $79,108$, using the first two readings of each for its advance. These windows are laboratory diagnostics. No internal clock or fully autonomous comparison of the two sites is assumed.

| Grid spacing | Time step | A, aligned | A, changed | B, aligned | B, changed |
|---:|---:|---:|---:|---:|---:|
| 0.25 | 0.02 | 1.600915 | 1.597172 | 1.625274 | 1.556654 |
| 0.125 | 0.01 | 1.607405 | 1.593892 | 1.613524 | 1.548200 |
| 0.125 | 0.005 | 1.608931 | 1.593002 | 1.610455 | 1.546004 |
| Separated prediction | | 1.609438 | 1.592709 | 1.609438 | 1.545278 |

These entries are advances in width units. The coarse run seriously underestimates the small difference at A. That finding motivated the third resolution and the isolated restart. At the finest resolution every advance is within $0.0011$ of its separated prediction, every sampled contrast within $0.000024$ and every final matrix $\Pi$ within $0.00018$ in Frobenius norm of the predicted projector. These are observed discrepancies. Tail overlap, finite windows, the periodic box and numerical error preclude interpreting them as rigorous error bounds. For the isolated restart in section 3 use $[-64,64)$, the finest spacing and step, and duration 32. Conjugating, evolving again and conjugating back gives relative field norm error below $10^{-7}$ for all three restarts.

**Stress test outside exact solitary input.** Replace every envelope at launch by $1.25\operatorname{sech}(1.5x)$ in its own centered coordinate. Keep velocities, settings, geometry and threshold. On both finer grids both pairs still give the correct binary answers. At the finest grid the final contrasts are $(0.000731,0.000834)$ and $(0.048114,0.142669)$. The largest final projector discrepancy from the original ideal prediction reaches $0.05681$ for the changed message. The measured energy drift is below $0.000067$ on this grid. The data support a threshold response for one deformation with radiation. They do not reproduce the ideal ray law to its former precision. The compensation and total norm now have the altered envelope normalization.

The [full numerical record](../experiments/shared_scattering.json) includes the field checks, paired counts and controls. The cap trials use random seed 220026, one uniform area fraction and one uniform azimuth per reader. The same draws are rescaled for the different cap sizes. The ordering test uses seed 220027 with independent normal real and imaginary parts before normalization. Pass counts are descriptive and coupled across settings. The [replay procedure](../REPRODUCING.md) compares saved field summaries rounded to eight decimals with absolute tolerance $2\times10^{-7}$ and requires identical other summaries. These are software reproducibility conditions, separate from the physical errors above.

### What the experiments already establish · E1

[Anastassiou and colleagues in 1999](../evidence/sources/U.md#u232) observed energy exchange between components in collisions of optical vector solitons. [Their 2001 experiment](../evidence/sources/U.md#u233) used successive collisions with a third soliton to carry information. Prepared logic operations have also been studied theoretically [U234](../evidence/sources/U.md#u234). These precedents motivate the use of material waves as signal carriers. This note claims no priority for vector switching, collision logic, pulse stability or factorized scattering. The questions added here concern two disjoint relative records, how much preparation they require, how their own dynamics reads them and which parts of history they miss.

### A prospective discrimination test · E5

A medium approximating (1) could test the relation between the **retained contrast and a later displacement**. First calibrate the width, dispersion, nonlinearity and velocities independently, measure losses and departures from the cubic law, and establish position errors on isolated paths. Set up the two-pulse restart before attempting the six-pulse experiment. Randomize the changes of polarization at fixed position, speed and center phase. Measure incoming overlap separately and infer center shifts by extrapolating the separated tracks. With the parameters of (8), the aligned shift exceeds the two changed shifts by about **0.01673 and 0.06416 widths**. A scalar model insensitive to internal orientation at fixed kinematics predicts zero difference in this control.

Before collecting comparison data, fix the admissible departures from the field law and the uncertainty budget. For instance require combined uncertainty intervals for the differences to have half-width below 0.008 widths, including systematic errors. If the intervals exclude the calibrated predictions, reject this quantitative account for that apparatus. If they include zero and the predicted change, the test is inconclusive. Repeat with a common rotation, with the messenger path removed, and with independent angular preparations. In the full test also measure the contrasts before the final encounters. A shift without the predicted contrast could reflect changed approach conditions. A failure in a saturating, lossy or anisotropic medium may diagnose the model of that medium. This proposal has no new laboratory data and implies no identification of space with an optical medium.

## 7. What would change the global judgment?

The strongest rival grants the same reversible dynamics and attributes the apparent common past to an unusual incoming state, a shared directional reference and a chosen experimental arrangement. **It survives every positive test here.** The aligned trial defeats a fixed disconnected replay under an independent intervention. It does not defeat this rival. The uniform ensemble defeats the stronger claim that the interaction and the existence of stable pulses alone guarantee readable common records for this encoding.

| Charter question | What this candidate supplies | What it still borrows or fails to explain |
|---|---|---|
| Structure and dimension | Energy, localization and scattering in one field | A spatial line, two internal components, a metric and a dispersive law. No origin of space, expansion, gravity or dimension |
| Time | A phase scale, pulse motion and a reversible sequence of encounters | An evolution parameter. No preferred boundary, universal clock, thermodynamic arrow or experience of passage |
| Measurement | A controlled classical alternative with a later physical response | No quantum outcome law, probability postulate or arbitrary quantum copying |
| Consciousness | A physical example of retention affecting subsequent behavior | No integration, report, experience criterion or evidence that a pulse is aware |
| Self and memory | A relative variable survives a specific class of encounters | Group membership is assigned. The two members separate. No bounded observer that maintains itself and learns repeatedly |
| Limits of local access | Invariant readout, resource bounds and inequivalent chronologies with equal final rays | Timing evidence and retained external standards can change what is accessible |
| Causation and agency | Changing the signal changes two later responses under matched charges | The choice of setting and the ability to compare trials are supplied. No account of free choice |
| Ontology | Stable objects can be described as states of one field | Equal records do not select a unique underlying world. A field ontology remains a proposal |

**Common mathematics, physical mechanism and ontology have different standing.** One nonlinear term really does enter both a binding bound and a physical channel in the same dynamics. The same pulse can play different roles. Calling all physical objects, observers and experience manifestations of such a field would require further premises and discriminating evidence. As an interpretation alone this is E7.

**Next proposal · E6.** A larger reversible system might sort internal orientations while exporting disorder into other modes. A bounded group could then rebuild a reference, use it to record multiple independent encounters and retain their order. The price would include correlations, a supply of usable capacity in the other modes and a reason why distant groups exploit that supply in the same direction. Equation (9) and the invariant product ensemble give concrete obstacles for any proposal confined to the present fixed sequence of ray maps.

A decisive next test would start without a labeled source, prealigned readers or selected temporal end. Count opportunities for groups to bind, acquire an internal reference, respond selectively to two events and distinguish their order after separation. Include failures and reversed histories under the same measure. Compare the actual number of successful regions with a model that grants only rare accidental preparation. Identify what carries away the missing information and whether a common orientation persists when one region is disturbed. Require a clock and distance standard in the dynamics before transferring any conclusion to a world with no external metric. Until those tests succeed, the result is a mechanism for a prepared common record and a counterexample to its automatic extension to observers and a common arrow.
