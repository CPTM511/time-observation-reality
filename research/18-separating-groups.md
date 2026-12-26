# Can distant survivors keep sharing news?

**Research note 18 · 26 December 2026 · v0.2.0-alpha.18**

[Charter](../paper/charter-v1.md) · [Issue 6](https://github.com/CPTM511/time-observation-reality/issues/6) · [Program](../experiments/separating_groups.py) · [Results](../experiments/separating_groups.json) · [Assessment](../STATUS.md)

**Candidate · E6.** A common past could keep growing in a universe of widely separated systems if their mutual interaction never really turns off. Suppose the same reversible interaction binds matter, supports clocks and lets a change in one system accumulate as a measurable quantum phase in another. At separation proportional to time, a potential proportional to inverse distance contributes a phase growing like $\log t$. An observer with enough time might keep learning new things about a distant world, however faint the interaction becomes.

**A way to defeat the proposal.** Grant the observers perfect coherence, arbitrarily long waiting, shared memories and even prior entanglement. Introduce a fresh choice on one side, independent of the shared past. Can the other side tell which choice was made? If deleting all coupling that depends jointly on the two systems leaves every late answer essentially unchanged, the accumulated phase cannot explain a continually updated common past.

**Two results.** First, the classical law in [note 17](17-history-volume.md) supports two permanently bound pairs on an open set of complete histories in two, three and four dimensions. More generally, in a finite zero-energy universe of this kind, persistent compact matter forces a split into at least two groups separating linearly in time. The other group can consist entirely of escaping particles.

Second, in a **separate quantum communication model** confined to those moving groups, the part of the force law that can carry a new choice has a finite remaining action. The best binary advantage over guessing tends to zero as the choice is made later, even if the receiver can wait forever. In a controlled counterexample, letting each apparatus grow almost as fast as the distance between the groups restores two successive perfect readings. That growth violates the unforced mechanical scaling within a single group.

![Surviving pairs in three ranks, a shrinking advantage for fixed receivers and the cost of restoring a fresh bit with growing receivers.](../figures/separating-groups.svg)

These results concern communication **between** separating groups. A community living inside a single bound group could continue to exchange news. Records of events before separation could survive in many groups. Neither possibility requires a universal direction of memory.

## 1. What is assumed about a universe?

Take complete histories of relative positions and velocities, represented by their scalar products. The joint rank gives the least Euclidean dimension supporting those data. The mechanical law preserves that rank, as shown in [note 15](15-relational-expansion.md). This uses a notion of distance, a continuous time parameter up to reversal, identical particles and quadratic inertia. A rank, a statistical rule for histories and the distinction between available and unavailable interventions are separate inputs.

The first model is classical. It has a common minimum of size, two outward branches and stable isolated bonds. The second model puts quantum degrees of freedom inside regions following the resulting large-scale motion, and uses the same pair potential as a phase generator. This step assumes a tensor product for the groups, the Born rule and the standard quantum dynamics of local operations. We have no derivation of those postulates, of a unique outcome, or of the classical trajectories from a universal quantum state.

In this proposal a lasting internal memory would support repeated comparison of new events with older ones. An agent would need to produce a variable, use the response and maintain its own organization. A persisting self would require a criterion for continuity through those changes. No property of a gravitational phase alone implies conscious experience. Our test concerns an earlier prerequisite for the strong proposal, the possibility of continually refreshing a shared record across expanding space.

The alternative is a collection of increasingly autonomous systems. Older common causes can correlate them perfectly. Their local processors and clocks can keep running. Silence about new events can therefore coexist with apparently excellent agreement about the past.

## 2. What permanent matter forces the rest of the universe to do · E2

Take finite $N$, fixed positive integer rank $d$, centered unit masses and total energy zero. The two potentials are

$$
u_2(r)=\tfrac12 r^{-2}-r^{-1},\qquad
u_3(r)=r^{-3}-r^{-2}-r^{-1}.
$$

Both have a stable minimum at unit separation. Neither is a relativistic theory. The first fails the [orbital sign test](../evidence/sources/U.md#u188) as a complete theory of gravity. With $I=\sum_i |q_i|^2$ and $D=\dot I/2$,

$$
\dot D=\sum_{i<j} W_p(r_{ij}),\qquad
W_2(r)=1/r,\quad W_3(r)=1/r+1/r^3 .
$$

At fixed $N$ the finite well depth and repulsive core bound all speeds and impose a positive minimum separation on the energy shell. The trajectories exist for all times. Positive $\dot D$, bounded away from zero at bounded size, gives one minimum of $I$. Start $t=0$ there and use increasing $t$ on either arm.

### A split determined by the motion

For a fixed number of particles, each label has a limiting vector $c_i$ such that

$$
q_i(t)=c_i t+O(t^{2/3}).
$$

The limit is of $q_i(t)/t$. An internal orbital velocity can oscillate forever. Put labels with the same vector into one group. Then either

1. **All $c_i$ vanish.** For every fixed finite distance $a$, the time in $[0,T]$ during which even one pair lies within $a$ is $O_a(T^{1/3})$. No compact group of two or more particles can persist.
2. **There are at least two different vectors.** Distinct groups separate linearly. At least one group has limiting internal energy strictly below zero. From some time onward there is always a pair of bounded separation in that group, although its identity can change.

This is a statement about each history, before any choice of probability measure or observer. The residual power $2/3$ and the clustering by limiting velocities have classical precedents, especially [Marchal and Saari, Theorem 1](../evidence/sources/U.md#u199) and [Dereziński, Theorem 3.1](../evidence/sources/U.md#u200). We give a direct proof for these cores. The subsequent operational test uses the size of a whole group, including possible internal expansion.

### Deriving the limiting vectors

Fix a coordinate and order its values $x_1\ge\cdots\ge x_N$ at each time, changing the order when necessary. Let $S_k$ be the sum of the first $k$, with $S_0=S_N=0$. This is the maximum of finitely many smooth subset sums. The sequence is concave in $k$ and

$$
x_k-x_{k+1}=2S_k-S_{k-1}-S_{k+1}.
$$

Where that gap is at least $h\ge1$, the top subset is locally fixed. Forces among its members cancel. All remaining distances across the gap are at least $h$, so $|S_k''|\le C/h^2$.

Define $L_k=\limsup_{t\to\infty} S_k(t)/t$, finite by the speed bound. Let $U_k$ be the least concave majorant of these finitely many values, with zero endpoints. At every strict interior vertex $k$, $U_k=L_k$ and $2U_k-U_{k-1}-U_{k+1}>0$. For all sufficiently small $\epsilon>0$ and late times when $S_k/t\ge U_k-2\epsilon$, the gap is at least a positive constant times $t$. This uses the eventual upper bounds $S_{k\pm1}/t\le U_{k\pm1}+\epsilon$.

If $S_k/t$ ever rises through $U_k-\epsilon$ sufficiently late at time $s$, then $S_k'(s)\ge U_k-\epsilon$. As long as the larger band holds, the maximum subsequent loss of slope is $C\int_s^\infty t^{-2}\,dt=C/s<\epsilon$. This prevents downward exit from the band. If there is no such late crossing the limsup already forces eventual membership. Thus $S_k/t\to U_k$ at every vertex. Between vertices, concavity gives the matching lower bound by interpolation. All sorted coordinates divided by $t$ converge by subtraction.

Whenever two limiting sorted coordinates differ, the corresponding gap is eventually linear, so labels cannot switch across it. Within each tied block the limits agree. Applying this to a coordinate basis gives a vector $c_i$ for each fixed label. The argument includes the case in which the majorant is identically zero.

### Bounding the size of a group

For a group of size $n\ge2$ subtract its center and form the same ordered sums $s_k$ in one coordinate. Put

$$
g(t)=\max_{1\le k<n}\frac{s_k(t)}{k(n-k)}.
$$

Then $g=o(t)$. At an active index the internal gap is at least $2g$, by the second difference of $k(n-k)$. The external acceleration is $O(t^{-2})$ since distinct groups already have different limiting velocities. On any late interval where $g\ge1$, the active functions therefore have second derivative bounded below by $-C/g^2-C/t^2$.

For precision, on an interval where $g\ge A t^{2/3}$ with $A\ge1$, the inverse-square estimate holds locally for every potentially maximizing subset, with a harmless larger constant. At each point the other finitely many subsets are strictly below the maximum and can be excluded in a neighborhood. Adding a common function of second derivative $C A^{-2}t^{-4/3}+C t^{-2}$ makes the local maximum convex. Local convexity gives the same one-sided slope bound across all switches.

Choose $A$ large enough that the barrier starts above $g$ at a fixed late time. At a first upward contact at $s$, the right slope is at least $(2A/3)s^{-1/3}$. Its possible subsequent loss above the barrier is at most $3C A^{-2}s^{-1/3}+C/s$. More precisely, the barrier itself has second derivative $-(2A/9)t^{-4/3}$, strictly below the lower bound on the active second derivatives for sufficiently large $A$. Thus the difference is strictly convex above contact and cannot return below zero. At contact the same local bound holds with $A/2$ by continuity, which also covers a tangency. The resulting strictly positive lower bound on the eventual slope contradicts $g=o(t)$. Consequently $g=O(t^{2/3})$. This controls each coordinate of every internal displacement.

The center acceleration is $O(t^{-2})$. Its velocity tends to the group's vector $c$ with error $O(t^{-1})$, so its position is $ct+O(\log t)$. Combining the two estimates proves the displayed power, also for singleton groups.

### Compact matter and energy

If every $c_i=0$, then $I=O(t^{4/3})$. Convexity gives $2D(T)\le [I(2T)-I(T)]/T=O(T^{1/3})$. Whenever a pair lies within $a$, $\dot D\ge 1/a$. The total duration of those times is at most $aD(T)$.

Otherwise the zero total momentum implies at least two groups. For group $G$ let $E_G$ be its kinetic energy relative to its own center plus its internal potential. Its derivative is the work of the external forces against the internal velocities. Subtracting a common acceleration leaves the derivative unchanged. The force gradient between groups is $O(t^{-3})$, so the spread of external accelerations across a group is $O(t^{-7/3})$. The speed bound gives

$$
E_G(t)=E_G^\infty+O(t^{-4/3}),\qquad
0=\sum_G E_G^\infty+\tfrac12\sum_G |G|\,|c_G|^2 .
$$

At least one $E_G^\infty$ is negative. Its potential sum must stay below a strictly negative constant at all sufficiently late times. Since each potential tends to zero at infinity, some pair in it must remain within a fixed range at each such time. This need not be a working clock. For a group of uniformly bounded diameter the work estimate improves to $O(t^{-2})$ remaining change in internal energy. This is a mechanical bound on an energy record. Tiny frequency changes can still accumulate in a classical phase.

## 3. Two permanent pairs with positive history weight · E2

Here permanence can be proved for the **same** labels. Work with four particles and a proposed matching into two dimers. Suppose at an outward checkpoint their lengths are $r_1,r_2$, their internal energies are $e_i=|\Delta v_i|^2/4+u_p(r_i)$ and $D\ge0$. Define the excitation $w_i=\sqrt{e_i-u_p(1)}$. Choose a radius $b>1$ and put

$$
A=\sqrt{I-b^2},\quad B=2/b,\quad
M_p=\frac{h_p b}{(1-b/A)^3 A(D+A\sqrt B)},\qquad h_2=2,\quad h_3=11/4 .
$$

**Sufficient test.** Require $A-b>1$ for the first core or $A-b>2$ for the second. If

$$
\max_i w_i+M_p < \sqrt{u_p(b)-u_p(1)},
$$

both lengths stay below $b$ forever in that outward direction.

Indeed, while both remain below $b$, $\dot D\ge B$ and the squared center separation is $I-(r_1^2+r_2^2)/2$. At elapsed time $s$ cross distances, including along the segments inside either pair, are at least

$$
g(s)=(1-b/A)\sqrt{A^2+2Ds+Bs^2}.
$$

The radial and transverse Hessian eigenvalues are $u_p''$ and $u_p'/r$. Their magnitudes are at most $h_p/r^3$ in the allowed range, directly by differentiation. The two external masses therefore give a difference of accelerations at most $2h_p b/g(s)^3$. Since $\dot e_i=\Delta v_i\cdot\Delta F_i^{\rm ext}/2$ and $|\Delta v_i|\le2w_i$, the increase in $w_i$ is bounded by the integral of $h_p b/g(s)^3$. This also holds at zero by regularizing the square root. The identity

$$
\int_0^\infty\frac{ds}{(A^2+2Ds+Bs^2)^{3/2}}
=\frac{1}{A(D+A\sqrt B)}
$$

gives $M_p$. It follows by differentiation, with the equality case $D=A\sqrt B$ obtained by continuity. The strict inequality rules out a first exit.

For a concrete open set, take two dimers of length one, each at internal rest at $D=0$. Put their centers at distance $\sqrt{30.75}$ so $I=31.75$. Give the centers opposite velocities perpendicular to their separation. All cross energies are negative at these distances. The relative speed can be chosen to make $H=0$ since the center kinetic energy is half the squared relative speed. Take $b=1.5$.

| Potential | Maximum allowed increase from the work estimate | Excitation at the escape radius |
|---|---:|---:|
| $u_2$ | 0.232234 or less | above 0.235702 |
| $u_3$ | 0.319321 or less | above 0.430331 |

The inequality holds in **both** directions and persists on an open patch of the regular crossing surface. The separation, two bond axes and center velocity can span any of ranks two to four. The size is strictly inside the cutoff $I\le4N^{1+2/d}$ for all three ranks at $N=4$. The crossing flux is positive on this patch with angular momentum unrestricted. This establishes positive probability for that finite population. It gives no uniform lower bound as $N$ increases and uses no assumption of zero angular momentum.

In these histories the two centers separate linearly by the result in Section 2. As a mechanical control, keep exactly the same crossing data and turn off the forces. A free pair stays compact forever only if its two velocities agree. The unperturbed example at internal rest would therefore give a misleading success even in the control. In its open neighborhood exact relative rest has measure zero under the smooth crossing flux, while interacting permanence survives. The control changes the Hamiltonian after preparation. It does not resample a free zero-energy ensemble.

## 4. How often did a sufficient test succeed? · E4

We sampled the same normalized crossing flux as in [note 17](17-history-volume.md), now with $N=4$, $p=2$, unrestricted angular momentum and the full size cutoff. For each rank draw 256 independent histories, before selecting any survivors. Both arms share a draw. The sampling law, seeds, grid of radii, times and two solver settings were fixed before the draws. The analytical example above uses a separately chosen configuration.

### Rejection rule

Use $m=3d$ centered configuration coordinates. Normalize centered independent Gaussian rows to a uniform direction. Set $|Q|=4\cdot4^{1/d} U^{1/(m-1)}$ for uniform $U$ in the unit interval. This includes the factor $1/|Q|$ from imposing $D=0$. With $x_e=1/r_e$ on the six edges, let $w=\sum x_e$ and $K=w-\sum x_e^2/2$. Accept with probability

$$
\frac{w}{12}\left(\frac{K_+}{3}\right)^{(m-3)/2}.
$$

The radial velocity constraint leaves a sphere in $m-1$ coordinates and the energy delta gives this exponent. The crossing speed is $w$. On $K>0$, Cauchy–Schwarz gives $w^2\le6\sum x_e^2<12w$, and $K\le3$ by finite well depth. This is exact rejection sampling in real arithmetic. Draw independent Gaussian velocity rows, subtract their mean, project off $Q$ and normalize to speed $\sqrt{2K}$. The seeds are $260018+d$. Keep the first 256 accepted in each rank.

### Counting both arms

Apply the sufficient test to all three matchings, at times $0,4,16,64,128$ outward from the crossing, using

$$
b\in\{1.5,2,3,4,6,8,12,16,24,32,48,64,96,128,192,256\}.
$$

The program subtracts a further $10^{-7}$ from the permitted excitation. Integrate with DOP853 at relative tolerances $10^{-8}$ and $10^{-10}$, absolute tolerances one hundredth as large. Require a matching that passes at both precisions on the same arm. Count a history once if either arm qualifies.

| Rank | At 0 or 4 | By 16 | By 64 | By 128 | Both arms by 128 | Unclassified on both by 128 |
|---|---:|---:|---:|---:|---:|---:|
| 2 | 0 | 1 | 18 | 32 | 7 | 224 |
| 3 | 0 | 0 | 7 | 16 | 3 | 240 |
| 4 | 0 | 0 | 5 | 14 | 3 | 242 |

At the last checkpoint the fractions with at least one success were 12.50%, 6.25% and 5.47%. Approximate marginal 95% [Wilson intervals](../evidence/sources/U.md#u205) for the **detected fractions** are 9.0–17.1%, 3.9–9.9% and 3.3–9.0%, respectively. We used $(\hat p+z^2/(2n)\pm z\sqrt{\hat p(1-\hat p)/n+z^2/(4n^2)})/(1+z^2/n)$ with $z=1.96$, $n=256$. There was no correction for multiple comparisons. The size cutoffs themselves vary with dimension. This comparison cannot identify a preferred dimension.

All first qualifying checkpoints and matching identities agreed across the two solver settings. The largest absolute changes in components of energy, momentum and angular momentum at checkpoints were below $10^{-6}$ and $10^{-8}$ respectively for the two settings. These diagnostics are not validated enclosures of the states. The permanent-pair implication is rigorous for exact data. The counts are numerical. Many surviving systems could fail this sufficient test even with exact integration. A late first success dates our ability to bound future disturbances. The pairing could predate the minimum of size.

The [results](../experiments/separating_groups.json) keep one hexadecimal digit per arm per draw for each integration. Zero means unclassified. A positive value $3j+m$ identifies zero-based time index $j$ and matching $m=1,2,3$ in order 12–34, 13–24, 14–23. Flags for both orientations allow the sampling unit and all cumulative counts to be reconstructed.

## 5. How much new information can cross the split? · E2 under quantum assumptions

### The proposed channel and its strongest removal control

Consider one side of a cut consisting of one or more entire velocity groups. Include **all** remaining groups on the other side. For $t\ge T$, let every material label have a position operator supported within radius $w(t)$ of $c_i t$. Use a finite number of labels and distinct velocities across the cut with minimum difference $v_*>0$. Within one group we give its systems arbitrary joint processing. For this comparison we grant the same freedom to each whole side, so possible cooperation and relays on that side are included.

The only cross-cut interaction consists of the pair potentials $u_p$ acting on commuting position coordinates, with no additional field, travelling carrier or classical communication channel. The support condition applies throughout, under both message choices and the reference dynamics. One realization uses bounded time-dependent position operators on fixed local Hilbert spaces. Assume the propagators exist. This is an effective quantum model of localized alternatives. Section 2 supplies a natural size scale for classical trajectories in a fixed velocity sector. It does **not** prove support confinement for arbitrary quantum wave packets or after an intervention that changes a limiting velocity.

The source learns a fair, independent bit at $T$. It may encode it by any local trace-preserving operation. The initial systems can be correlated or entangled before the choice. We allow local ancillas, coherent control and all later readings, with no postselection on a hidden outcome. A recorded transcript can be included in the receiver's final state. The receiver can use adaptive operations on its own records. All local operations can be dilated to local unitaries with extra registers, or handled by trace-distance contraction.

For a cross pair write $F(x,y)=u_p(|R+x-y|)$ with $R=(c_i-c_j)t$ and displacements $x,y$ from the reference centers. The same reference paths and masses are used for both choices. Remove only the joint remainder

$$
W_{ij}(x,y)= F(x,y)-F(x,0)-F(0,y)+F(0,0).
$$

The retained terms comprise a scalar and separate local potentials. They include the full divergent leading phase, and even the phase changes depending on one side alone. They generate product evolution across the cut. In this control no trace-preserving choice on the source side can change the receiver's reduced state, even with prior entanglement.

### A bound uniform in all future waiting times

Let $W=\sum W_{ij}$ across the cut. For $2w(t)\le v_*t/2$ and late enough times, a double integral of the mixed derivative implies

$$
\|W_{ij}\|\le C\frac{w(t)^2}{(v_*t)^3}.
$$

Indeed every distance on the interpolation rectangle is at least $v_*t/2$, and the Hessian of the radial potential decays as inverse distance cubed. The spectral bound for this multiplication operator is uniform over the allowed configurations. The constant can depend on the law and the number of labels when summed.

In the interaction picture of the control, integrate the evolution equation once. For either message the norm difference of the two unitaries up to any $t_f$ is at most

$$
\Lambda(T,t_f)=\frac{1}{\hbar}\int_T^{t_f}\|W(t)\|\,dt .
$$

The same inequality survives arbitrary identical local gates in the full and reference protocols for a given message, by unitarity between gates. Applying it to a purification and discarding unavailable systems bounds the trace distance from the reference receiver by $\Lambda$. Here trace distance is half the trace norm of the difference. The two reference receiver states coincide. The triangle inequality bounds the distance between the two actual receiver states by $2\Lambda$. For a fair binary input the optimal success advantage is half that distance, by projecting the difference onto its positive spectrum. Thus

$$
\boxed{\displaystyle
\sup_{t_f\ge T}\left(P_{\rm guess}-\tfrac12\right)
\le\min\left\{\tfrac12,\frac{C}{\hbar v_*^3}
\int_T^\infty\frac{w(t)^2}{t^3}\,dt\right\}.
}
$$

This single bound includes the entire sequence of attempted readings. Independent repetitions using more particles change the physical resources. Dividing a fixed interaction into more operations does not increase the integral.

At $w(t)\le C_0 t^{2/3}$ the advantage is $O(T^{-2/3})$. In a tube of fixed width it is $O(T^{-2})$. For a bounded group whose center drifts by $O(\log t)$ from $ct$, one can use a message-independent moving reference center if supplied. Using $ct$ alone gives $O(T^{-2}\log^2 T)$ in that case. For any $w=O(t^\gamma)$ with $\gamma<1$, increasing the waiting time cannot rescue a fixed nonzero advantage at arbitrarily late starting times.

This result holds for fixed finite resources and velocities. There is no uniform estimate over arbitrarily small $v_*$ or an increasing particle count. For a fixed distribution over admissible sectors with finite constants almost surely, the **mean** advantage tends to zero by bounded convergence. Conditioning separately at each $T$ on ever more nearly co-moving systems can change that conclusion.

### A sharper test for centered systems

Suppose each side consists of groups of fixed total mass whose displacement first moments around the chosen centers vanish identically in **every** configuration. For unit masses $\sum_i x_i=0$ within each group. Constant and local terms can again be retained in the control. Sum a cross interaction over all labels from two groups. Apply the Taylor remainder after order one in $x$ and then in $y$. Terms linear in either variable vanish on summation, including those multiplying arbitrary functions of the other variable. The remaining mixed remainder contains two derivatives in each variable. Since $\|\nabla^4 u_p\|\le C/r^5$ at large $r$,

$$
\|W_{\rm groups}(t)\|\le C\frac{w(t)^4}{(v_*t)^5}.
$$

The advantage is now $O(T^{-4/3})$ at the mechanical width and $O(T^{-4})$ at fixed width. This extra cancellation requires control of the centers, beyond conservation of the center of the whole universe. A movable external reference or a displaced laboratory changes the premise.

The long-range phase issue is familiar in [Dollard's Coulomb scattering theory](../evidence/sources/U.md#u201). Cancellation of a mass dipole when the full apparatus is included is discussed by [Belenchia and colleagues](../evidence/sources/U.md#u202). [Acín](../evidence/sources/U.md#u203) analyzes discrimination of unitaries, and [Bravyi](../evidence/sources/U.md#u204) bounds entanglement generation by interactions. Distinguishability of a new controlled choice, entanglement generation and absolute phase accumulation are different questions. The comparison here joins a particular classical separation scale to a bound on all subsequent message readings. We make no priority claim.

## 6. A counterexample if the apparatus can grow · E2 and E4

A bare requirement that each apparatus occupy a vanishing **fraction** of the separation is too weak. The following channel has no message-dependent center displacement and no additional messenger.

Place two controlled dimers on a line with centers separated by $R=t$. At either center allow two configurations, offsets $\pm a(t)$ or $\pm2a(t)$. Put the source into configuration zero or one according to the bit. The receiver begins in an equal coherent superposition of its two configurations. The four basis energies $V_{ij}$ are sums of $u_2$ over the four cross pairs for configurations $i,j$. Include any local energy terms, which cancel from

$$
\Delta=V_{11}-V_{10}-V_{01}+V_{00}.
$$

Set $\hbar=1$. After time evolution the two possible relative phases at the receiver differ by $\theta=\int_T^{t_f}\Delta\,dt$ up to sign. Their pure-state overlap in magnitude is $|\cos(\theta/2)|$. The best success advantage is $|\sin(\theta/2)|/2$. Replacing $V_{ij}$ by $V_{i0}+V_{0j}-V_{00}$ gives exactly zero advantage at every time. This control retains arbitrary local clock phases.

For $z=a/t<1/4$ define

$$
S(z)=2\sum_{k=2}^\infty
\left(4^{2k}-2\cdot3^{2k}+2^{2k}-2\right) z^{2k}.
$$

For offsets of magnitudes $b,c$ the four signed differences are $\pm(b+c),\pm(b-c)$. Expand their inverse distances geometrically. Odd powers cancel. In the mixed difference the constant and quadratic powers also cancel. The fourth power has coefficient 216. The inverse-square term contributes an extra factor $2k+1$ at order $2k$. Hence

$$
\Delta(t)=-\frac{S(z)}{t}+\frac{S(z)+zS'(z)}{2t^2},\qquad
S(z)=216z^4+O(z^6).
$$

### Fixed size

Set $a=1/2$. Then $T^4|\int_T^\infty\Delta\,dt|\to 27/8$. Thus the centered bound has the sharp time power in this controlled channel. The sign of $\Delta$ is negative throughout these test windows. For example, at $z\le1/32$ the ratio $(S+zS')/S$ is below 6, as follows by summing each geometric series. The remaining phase is much smaller than $\pi$ and use of the entire tail gives the supremum of the advantage.

| Start $T$ | Remaining phase times $T^4$ | Best advantage over one half |
|---:|---:|---:|
| 16 | 2.99835 | $1.144\times10^{-5}$ |
| 32 | 3.17655 | $7.573\times10^{-7}$ |
| 64 | 3.27281 | $4.877\times10^{-8}$ |
| 128 | 3.32310 | $3.095\times10^{-9}$ |
| 256 | 3.34884 | $1.949\times10^{-10}$ |

The advantage remains positive at finite $T$. There is no exact last instant of influence or relativistic horizon here.

### A vanishing relative size that restores perfect transfer

Now supply

$$
a(t)=\frac{t}{4(\log t)^\delta},\qquad \delta>0 .
$$

The fractional size tends to zero. Yet $|\Delta|\sim (216/256)/[t(\log t)^{4\delta}]$. For $\delta>1/4$ the remaining joint phase tends to zero. For $0<\delta\le1/4$ it diverges with eventual fixed sign. At any sufficiently late start there is then a finite end time with phase difference $\pi$. The receiver states are orthogonal. With a supplied blank local register, the reader can transfer the first answer to that register, prepare its receiving degree of freedom again and receive a second fresh bit. The two answers can be read together with unit ideal success. Nothing requires the receiver to know the bit in advance.

The limiting case $\delta=1/4$ illustrates the time cost. The program solves for successive changes of phase by $\pi$, integrating in $\log(\log t/\log T)$ to avoid overflow. Entries below are **natural logarithms of times** in the model's units.

| Start | First retained answer | Second retained answer |
|---:|---:|---:|
| 16 | 314.44 | 11,174.01 |
| 64 | 1,867.16 | 72,678.82 |
| 256 | 8,943.58 | 360,055.88 |

This counterexample spends unbounded physical size, control of two coherent configurations, precise timing and isolation. The two members at a center would have equal limiting velocity and separation growing faster than $t^{2/3}$. Section 2 rules that out for the unforced finite mechanical solution. The device explicitly supplies that missing motion. It also supplies calibration, fresh input and memory. It does not establish a spontaneous source or an entropy arrow.

The numerical checks compare the mixed phase formula with the four direct energies at nine finite parameter combinations, remove the joint dependence, and integrate the fixed-size tail by quadrature and by its series. The two methods agree to relative error below $10^{-12}$ at the five starts. For the widening apparatus the integrator checks the phase residual below $10^{-10}$ in the same coordinate used by the solver. The independent replay check uses a geometric series in the logarithm of time. The unbounded-transfer conclusion follows analytically from the divergent integral.

## 7. What this changes for a unified theory

| Charter direction | Surviving claim and exposed gap |
|---|---|
| Underlying structure and dimensions | Permanent pairs exist in ranks two through four. Separation and phase loss work in any fixed finite rank under the premises. Neither test selects three or derives Euclidean space. |
| Time | A mechanical minimum defines two outward arms. Both lose the ability to communicate across distinct velocity groups. Old memories could point inward on either arm. The sign of writing, internal clock calibration and subjective passage remain open. |
| Quantum observation | The sharp example distinguishes a measurable relative phase from a diverging common phase. The calculation assumes unitary dynamics and Born probabilities. It gives no mechanism selecting one definite outcome. |
| Consciousness | A receiver's discrimination ability bounds one possible input to a subject. It cannot identify which processes have experience. |
| Self and memory | A group can last indefinitely and become increasingly inaccessible to another. Physical persistence need not include successful updating, repair, identity or a supply of blank memory. |
| Limits of local access | Even pooling all receivers and keeping all transcripts cannot recover a fixed late advantage under the width bound. Common earlier records may still be perfectly readable. |
| Causality and agency | A fresh choice distinguishes a communication link from inherited correlation. The source and local control are granted. A particle that changes velocity group, a transmitted field or backreaction outside the support assumption demands a new test. |
| Ontology | One complete history can contain multiple increasingly independent communities. Their future isolation does not select an interpretation of quantum mechanics or a unique reality out of possible histories. |

**Mathematical result.** A familiar separation estimate, the virial identity and a bound on the joint part of the quantum generator imply a restriction on arbitrarily late messages. The explicit growing-apparatus example shows why a quantitative size law is essential.

**Physical mechanism.** An inverse-distance interaction can bind matter and accumulate a large phase. The part depending on both the choice and the receiver can be far smaller. Removing it leaves a model of synchronized ancestral records with no fresh communication. The result is conditional on the communication model. We have neither quantized the full gravitational system nor derived its localization. A massless radiative field, free carriers, changed limiting velocities and an infinite population are genuine alternatives.

**Empirical boundary.** The counts use synthetic histories. No astronomical timing result here tests this channel. A discriminating test of the model would vary late source settings independently, compare the receiver's conditional phase after subtracting single-system terms, and independently bound displacements, timing, drift, extraneous channels and coherence time. For the controlled fixed-size dimer the remaining signal scales as $T^{-4}$. A reproducible larger asymptotic advantage under the same calibrated bounds would challenge the model. Establishing only a large accumulated phase would leave the factorized control viable.

**Next decisive question.** Can a single surviving group, with no supplied outside clock, fresh bits or initialized memory, sustain records of one event after another? The strongest rival is a bounded recurrent system whose readers agree because they repeat old correlations. Test an internal source whose output cannot be predicted from a reader's earlier records, vary it at fixed conserved charges, and count how long two separately accessible memories can recover successive innovations. Compare with an isolated replay prepared with the same early correlations. A universally bounded capacity would move the burden to an expanding accessible environment or a different foundational law. Positive evidence would still need a reason that the readers agree on which direction holds the past.

[Reproduction guide](../REPRODUCING.md) · [Evidence register](../evidence/README.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)
