# Can a universe fill itself with recorders?

**Research note 17 · 26 December 2026 · v0.2.0-alpha.17**

[Charter](../paper/charter-v1.md) · [Issue 6](https://github.com/CPTM511/time-observation-reality/issues/6) · [Program](../experiments/history_volume.py) · [Results](../experiments/history_volume.json) · [Assessment](../STATUS.md)

**Candidate · E6.** A universe could be a complete reversible history of relations. The same attraction and short-range repulsion could make stable matter, carry disturbances and give two expanding branches on which new material memories accumulate. Perhaps three spatial dimensions stand out because only there can an ordinary history sustain many independent receivers at once.

**What could defeat it?** Aimed encounters already work in [two, three and four dimensions](16-capture-signals.md). The strong proposal needs them to become common without aiming. Give the proposal every advantage. Allow arbitrarily close encounters consistent with energy conservation, all choices of partners and the most favorable reading time on either expanding branch. Even before asking for a signal, can a fixed fraction of the particles form separate compact pairs with small relative speeds at the same time?

**Answer under one explicit way of counting histories · E2.** The probability tends to zero in every fixed positive integer dimension tested by the proof. We obtain its leading logarithm. In three dimensions, if we ask for one pair per ten particles, the log probability is $-(0.15+o(1))N\log N$. The time at comparable overall density also shrinks in units of an isolated bond clock. The argument allows the dynamics to generate arbitrary correlations after the minimum of size.

**A surprise about selection.** If we condition on this very weak sign of available matter and give each allowed dimension fixed positive prior weight, the smallest dimension in a finite menu wins in the limit. Adding the requirement of long-lived, autonomous observers could change that ranking completely. Scarcity of a population says little about the existence of one observer.

![The leading cost of simultaneous slow pairs grows with rank from two to four. The time available shrinks at rank three. In an eight-body trial some bonds form but no receiver passes the repeated signal test.](../figures/history-volume.svg)

## 1. What the law supplies

The primitive variables are the scalar products among relative positions and velocities of $N$ identical classical particles. Euclidean inner products, a differentiable time parameter up to reversal and quadratic inertia are inputs. The minimum dimension of a Euclidean realization is the joint rank $d$. The Gram evolution in [note 15](15-relational-expansion.md) preserves it. We can compare ranks without putting a preferred rank in the equation. To assign probabilities across them requires another assumption.

Use unit masses, zero total momentum, centered positions $Q$ and velocities $V$. The two pair laws from [note 16](16-capture-signals.md) are

$$
u_2(r)=\frac{1}{2r^2}-\frac{1}{r},\qquad
u_3(r)=\frac{1}{r^3}-\frac{1}{r^2}-\frac{1}{r}.
$$

Here $p=2,3$ labels the leading core power, independent of $d$. The long-range term stays the same even on a line. An inverse-square force derived from a specified field equation in three dimensions would be a different premise. Both potentials have a minimum at unit separation. Their small-oscillation frequencies there are $\sqrt{2}$ and $\sqrt{8}$. The first force already fails the sign of the [S2 orbital test](../evidence/sources/U.md#u188) as a complete account of gravity. The second is a separate trial law. Neither has a finite fundamental signal cone.

Set the total energy $H=|V|^2/2+\sum_{i<j}u_p(r_{ij})$ to zero. Norms on matrices are Euclidean over all entries. Write $K=-\sum u_p$, which equals the kinetic energy on this shell, $I=|Q|^2$ and $D=Q\cdot V$. Then

$$
\dot I=2D,\qquad \dot D=\sum_{i<j} W_p(r_{ij}),\qquad
W_p=-2u_p-ru_p',\qquad W_2=r^{-1},\quad W_3=r^{-1}+r^{-3}.
$$

Both $W_p$ are positive and at least $-2u_p/3$. For the second law use $2r^{-2}\le r^{-1}+r^{-3}$. In particular $\ddot I\ge 4K/3$. Finite potential depth and the diverging positive core bound the speed and exclude collisions at fixed $N$. The trajectories are complete. In a bounded size range $\dot D$ has a positive lower bound. If $D$ never crossed zero, moving toward smaller $I$ would therefore force a crossing. Each history has one minimum and two outward directions.

This gives a common direction **of size change** on each branch. It has supplied neither increasing thermodynamic entropy nor a rule for deciding which signals an observer calls memories. In a reversible closed model information about the exact starting state is retained by the full trajectory. A locally readable new message requires a variable unknown to a reader, physical transfer and a durable distinction. A new value of a global time parameter supplies none of these by itself.

## 2. Which histories count?

At $D=0$ impose $\sqrt{I/N}\le 2N^{1/d}$. Count oriented trajectories by the transverse Liouville flux

$$
d\nu=\mathbf 1_{I\le 4N^{1+2/d}}\,
\delta(H)\,\delta(D)\,\dot D\, dQ\,dV,\qquad
P=\nu/Z,\quad Z=\int d\nu.
$$

Use orthonormal coordinates on the centered subspace. We also study the law with the additional deltas for the independent entries of $J=Q^\top V-V^\top Q=0$. Both orientations have equal weight. Counting them together gives the same answers for the symmetric events below. There is no wall in the dynamics.

Search both arms up to $\sqrt{I/N}=3N^{1/d}$. Call this the **dense interval**. It controls the global root mean square radius. It permits voids, clumps, rapid encounters and later bound islands after the global cutoff. A minimum with limited size, zero energy, the force law and a choice of volume are substantial assumptions. We have selected no low-entropy end of time, no special velocities and no minimum interparticle gap independent of $N$. We have no unique probability on all universes.

The strongest rival is an ordinary selection effect. A few particles can store a large negative potential energy. The other degrees of freedom then have a much larger velocity volume. Counting such histories could reward precisely the motions least suited to keeping local memories. This possibility has antecedents in gravitational statistical mechanics. [Chavanis, Rosier and Sire](../evidence/sources/U.md#u195) discuss dense cores and halos. [Laliena](../evidence/sources/U.md#u196) examines divergent gravitational thermodynamic limits. [Destri and de Vega](../evidence/sources/U.md#u197) treat collapse with a short-distance cutoff. Here we use neither thermal equilibrium nor a relaxation model. We test the flux of unconfined solutions with a repulsive singularity. For the distinction between gravitational and entropy arrows see [Lazarovici and Reichert](../evidence/sources/U.md#u185).

## 3. A joint prediction for material pairs and time · E2

Fix $0<f<1/2$ and $k=\lceil fN\rceil$. Let $A$ mean that **at a single instant somewhere in the dense interval** there are $k$ disjoint pairs with

$$
r_{ij}\le3,\qquad |v_i-v_j|\le2.
$$

Let $A_b$ also require negative internal energy by a margin, $|v_i-v_j|^2/4+u_p(r_{ij})\le-0.1$, on each of the same pairs. These are instantaneous tests. External particles can break a bond. Any collection of $k$ disjoint groups each containing a compact, slow pair gives a witness to $A$ with appropriate fixed cutoffs. A collective field memory or a few exceptional subsystems need not satisfy this criterion.

Define a scale $L_N$ for kinetic energy per particle, up to factors subleading in its logarithm,

$$
L_N=
\begin{cases}
(\log N)^{p/(p-1)} & d=1,\\
N^{1-(p/d-1)_+/(p-1)} & d\ge2 .
\end{cases}
$$

All logarithms in the proof are natural. For either angular ensemble and either event $B=A,A_b$,

$$
\boxed{\displaystyle
\log P(B)=-\left(\frac{df}{2}+o(1)\right)N\log L_N .
}
$$

If $T_+$ and $T_-$ are the durations from the minimum to the two outer cutoffs, then simultaneously with probability tending to one, in the sense of logarithmic exponents,

$$
\boxed{\displaystyle T_\pm=N^{1/d}L_N^{-1/2+o(1)}.}
$$

For example, the second statement means the ratio $\log(T_\pm/N^{1/d})/\log L_N$ converges in probability to $-1/2$. Multiplying the entire potential by a common positive factor rescales all bond clocks as well as $T_\pm$. It leaves these comparisons in bond units intact.

| Rank | Core | $L_N$ | Leading cost $-\log P(B)/(fN)$ | Time per arm in bond units, leading powers |
|---|---|---|---|---|
| 1 | 2 | $(\log N)^2$ | $\log\log N$ | $N/\log N$ |
| 1 | 3 | $(\log N)^{3/2}$ | $3\log\log N/4$ | $N/(\log N)^{3/4}$ |
| 2 | 2 | $N$ | $\log N$ | $N^0$ |
| 2 | 3 | $N^{3/4}$ | $3\log N/4$ | $N^{1/8}$ |
| 3 | either | $N$ | $3\log N/2$ | $N^{-1/6}$ |
| 4 | either | $N$ | $2\log N$ | $N^{-1/4}$ |
| $d>4$ fixed | either | $N$ | $d\log N/2$ | $N^{1/d-1/2}$ |

A zero power allows logarithmic changes. The estimates give no useful small-system probabilities without error terms. In three dimensions even the typical **duration** tends to zero on this scale. Suppose disjoint recorders form at different times on one arm and each retains its slow compact witness for at least one fixed positive duration after formation. Once the arm is shorter than that duration, all those witnesses must overlap at the exit. The probability of a fixed fraction doing this tends to zero. The exact rate above applies to the instantaneous witness. Long-lived storage and repeated reception have additional requirements.

## 4. Why a small group can change the whole count

### A uniform upper bound on energy

We show $K\le C N L_N$. Constants may depend on $d,p$ and the fixed thresholds. For $2\le p\le d$ finite well depth suffices. In the remaining cases use $u_p(r)\ge c r^{-p}-C/r$ for some $c>0$.

On a line, sort the positions and call the consecutive gaps $g_i$. By Cauchy–Schwarz, the inverse length of an interval of $j$ gaps is at most $j^{-2}$ times the sum of the inverse gaps in it. Each gap appears at most $j$ times. Summing over $j$ bounds the attraction by $C\log N\sum_i g_i^{-1}$. Subtract $c\sum_i g_i^{-p}$ and maximize separately over every gap to get $C N(\log N)^{p/(p-1)}$.

For $p>d\ge2$ let $a_i$ be the nearest-neighbor distance at point $i$ and $M=\sum_i a_i^{-p}$. The repulsive sum is at least $M/2$. Spread each mass uniformly over a ball of radius $a_i/4$. The balls are disjoint. Cross distances are at most $3/2$ times their original values. The resulting density obeys

$$
\int \rho=N,\qquad \int \rho^2\le C\sum_i a_i^{-d}
\le C N^{1-d/p}M^{d/p}.
$$

The inverse-distance integral over this density dominates the discrete attraction up to a constant. Split the integral at distance $h$. For the near part use $\int \rho(x)\rho(x+z)\,dx\le\int \rho^2$. The far part is at most $N^2/h$. Minimizing the sum gives

$$
\sum_{i<j}r_{ij}^{-1}
\le C\inf_{h>0}\left(h^{d-1}\int\rho^2+N^2/h\right)
\le C N^{2-1/d-1/p}M^{1/p}.
$$

Maximizing this last term minus $cM$ gives the claimed power. Independently $u_p\ge c' r^{-p}-C'$ and $H=0$ imply $r_{\min}\ge c''N^{-2/p}$. Thus total speed is $O(N)$ and every acceleration is $O(N^4)$, even in the closest allowed encounters. Within the size cutoffs $\dot D$ has polynomial upper and inverse bounds, the latter from $W_p\ge1/r$. These rough estimates will let us search continuously in time.

### A large set of positions attaining the exponent

Put $m_c=\lfloor N/\log N\rfloor$ particles into a cube of side $b$ for $d\ge2$. Use a grid with spacing comparable to $b/m_c^{1/d}$ and independent jitter boxes a small fixed fraction of the spacing. The attractive sum is at least $c m_c^2/b$. Summing lattice shells, with at most $Cj^{d-1}$ sites at distance of order $j$ spacings in a shell of unit thickness, bounds the core sum by

$$
C b^{-p}
\begin{cases}
m_c^2 & p<d,\\
m_c^2\log m_c & p=d,\\
m_c^{1+p/d} & p>d .
\end{cases}
$$

These are familiar inverse-power energy scales, compare [Hardin and Saff](../evidence/sources/U.md#u198). Choose $b$ a sufficiently large constant times $1$, $(\log m_c)^{1/(p-1)}$ or $m_c^{(p/d-1)/(p-1)}$ respectively. The repulsion then costs less than half the guaranteed attraction. The extra attractive term in $u_3$ only helps.

For $d=1$ take $m_c=\lfloor N/\log\log N\rfloor$ and spacing $s=C(\log m_c)^{-1/(p-1)}$. The attraction is at least $c m_c\log m_c/s$ and the repulsion at most $C' m_c/s^p$. A sufficiently large fixed spacing coefficient again works. In each case $m_c=o(N)$ and the negative potential energy obtained is at least $N L_N^{1-o(1)}$. The construction demonstrates enough volume. It does not establish a unique typical density profile.

Fill the remaining slots with $k$ pairs of separation near one and $N-m_c-2k$ singles. Here is an explicit packing for any fixed $d$. Center a grid of $\lceil N^{1/d}\rceil$ sites per axis with pitch $h=(\lceil\sqrt d\rceil+1/2)^{-1}$. Use one site per pair or single. Place a pair's second slot one unit along axis one. The shift is a half-integer number of pitches, so distinct slots stay at least $h/2$ apart before jitter. Omit sites within a fixed buffer of the small cube, including potential shifted sites. This removes $o(N)$ possible sites. For fixed $f>0$ the spare $k$ sites suffice. For the normalization with no pair requirements simply use the same construction with a fixed positive fraction of double slots and no velocity restriction. Jitter each outside slot by less than $h/100$. The cutoff at the minimum holds for all sufficiently large $N$ after centering. The positive part of the outside potential costs only $O(N)$ by fixed separation and bounded range of that part. Cross terms with the core can be kept nonpositive.

Assign the labels freely, giving $N!$ disjoint boxes before centering. The log volume lost to the small internal boxes is at most $O(m_c\log N)$ for $d\ge2$ and $O(m_c\log\log N)$ on the line. Both are $O(N)$. The other slots cost $O(N)$ in log volume. Integrating out the orthonormal translation coordinate loses at most a polynomial factor since all positions lie in a box of polynomial side. Thus the centered configurations have log volume at least $N\log N-O(N)$. Each has an admissible matching available. We only need one such matching per configuration. Dividing all counts by the identical-particle factorial would cancel in the probability.

## 5. Counting histories without assuming independent neighbors

### The flux at the minimum

Let $m=d(N-1)$ and let $\ell$ be zero or $d(d-1)/2$ according to the angular constraint. In principal axes angular rows in velocity space are orthogonal, with squared lengths $\lambda_i+\lambda_j$ for the eigenvalues of $Q^\top Q$. Write $B(Q)=1$ if unrestricted, otherwise $B(Q)=\prod_{i<j}(\lambda_i+\lambda_j)^{1/2}$. The radial row has length $|Q|$ and is orthogonal to all angular rows. Define

$$
F_s(K)=\int_{\mathbb R^s}\delta(|v|^2/2-K)\,dv
=\frac{2\pi^{s/2}}{\Gamma(s/2)}(2K)^{s/2-1},\qquad K>0.
$$

Set it to zero for negative $K$. The position density at the crossing is $\dot D F_{m-\ell-1}(K)/(|Q|B(Q))$ inside the cutoff. For the invariant energy shell away from the section it is $F_{m-\ell}(K)/B(Q)$. We use the regular delta measure, with no extra mass on singular lower-rank strata.

Here are the volume estimates needed even close to rank loss.

* A ball of radius $C N^{1/2+1/d}$ in $d(N-j)-O(1)$ dimensions has log volume $(N-j)\log N+O(N)$ by Stirling's formula for $0\le j\le k$. Each fixed matching contributes $k$ orthogonal relative rows $(q_i-q_j)/\sqrt{2}$. Restricting each to a ball of fixed radius leaves at most $(N-k)\log N+O(N)$ log volume.
* The inverse angular and radial factors preserve these upper bounds. Keep $d+1$ unrestricted rows $Z_0$ after the orthogonal change of coordinates in label space. Since $Q^\top Q\succeq Z_0^\top Z_0$, we can bound the inverses using $Z_0$ alone. Let $a_j$ now denote the distance of column $j$ of $Z_0$ from the preceding span. The product of the first $i$ singular values in decreasing order bounds the volume of the first $i$ columns from above. Multiplying for $i=1,\ldots,d-1$ gives $B(Z_0)\ge\prod_j a_j^{d-j}$ in the constrained case. Also $|Z_0|\ge a_1$. The successive perpendicular radial elements contain $a_j^{d+1-j}\,da_j$. This absorbs both inverse factors at zero. Integrating these finitely many coordinates out to the polynomial cutoff costs only a polynomial. The remaining ball has the stated exponent. For lower bounds all direct denominators are at most polynomial.
* For $s=d(N-j)-O(1)$ and $K\le C N L_N$, Stirling gives $\log F_s(K)\le d(N-j)\log L_N/2+O(N)$. When $K\ge N L_N^{1-o(1)}$ the matching lower bound holds to $o(N\log L_N)$.

Combining the unrestricted upper estimates with the preceding position construction proves

$$
\log Z=N\log N+\frac{dN}{2}\log L_N+o(N\log L_N).
$$

Keeping the position error at $O(N)$ matters on the line, where the kinetic contribution is only of order $N\log\log N$.

### Lower bound for the stronger witness

For one available matching in the position construction, let $F$ be its $dk$-dimensional subspace of relative velocities. Let $L$ be the allowed velocity subspace including the radial and possible angular constraints. Decompose $L=G\oplus G^\perp_L$ with $G$ the orthogonal projection of $F$ onto $L$. Its dimension lies between $dk-\ell-1$ and $dk$. All relative velocities vanish on $G^\perp_L$.

We need a volume at least $\exp(-O(N))$ in $G$ with every relative component small and squared norm $O(N)$. The subspace $U=F\cap L$ has fixed or smaller codimension in $F$ and lies in $G$. Slice a small cube in the relative coordinates along translates of $U$. Its projection on the at most $\ell+1$ orthogonal coordinates has polynomial volume, so one slice has volume at least the cube volume divided by a polynomial. Translate that slice by one of its points into $U$. All component bounds at most double. In the remaining $O(1)$ directions of $G$ add a ball of sufficiently small fixed radius. This proves the volume assertion without any conditioning estimate on the projection. Choosing the cube and ball small enough enforces $A_b$ on every double slot.

The remaining velocity sphere in $G^\perp_L$ has dimension parameter $d(N-k)-O(1)$ and loses at most $O(N)$ kinetic energy. Since $L_N\to\infty$, the lower sphere estimate applies. Together with the positions and the flux normalization it gives

$$
\log P(A_b)\ge -\frac{dk}{2}\log L_N-o(N\log L_N).
$$

These favorable witnesses may already be bound at the minimum. No lower bound on the rate of **new** memories is implied.

### Upper bound even with a free choice of time

Choose a witnessing time on each successful trajectory, for instance the earliest in the closed search interval. Advance by any amount between zero and $N^{-6}$. The bounds on speed and acceleration preserve the same matching with relaxed cutoffs $r\le4$, relative speed at most $3$ and root mean square radius at most $4N^{1/d}$. The extra time can extend beyond the search interval.

The invariant shell volume in these coordinates is exactly crossing flux times elapsed time. Indeed, along an orbit $dD/dt=\dot D>0$, so integrating $\delta(D)\dot D$ counts its crossing once. Hamiltonian flow preserves volume and the energy and angular constraints. The unique crossing prevents overlaps between distinct trajectory coordinates. Consequently the flux of successful histories is bounded above by $N^6$ times the shell volume of the relaxed event. Arbitrarily many returns or a favorable choice of arm cannot evade this estimate.

For a fixed matching the relaxed positions have log volume at most $(N-k)\log N+O(N)$ including the angular Jacobian. In the shell velocity kernel the intersection with $F$ has dimension at least $dk-\ell$. The norm of the velocity projection there is at most $C\sqrt{k}$. Its ball has log volume $O(N)$, and integrating over it leaves a sphere factor with log at most $d(N-k)\log L_N/2+O(N)$. Finally the number of matchings is

$$
\frac{N!}{(N-2k)!\,2^k k!}\le \frac{N^{2k}}{k!},\qquad
\log(\text{count})\le k\log N+O(N).
$$

Choosing partners compensates the leading spatial cost. It leaves the relative velocity cost intact. Subtract $\log Z$ to obtain the upper bound on $P(A)$, which completes the two-sided result. No distribution for incoming companions has been inserted at a later time.

### Duration of the dense interval

For any fixed $0<\eta<1$, repeat the thickening argument for a visit to $K\le N L_N^{1-\eta}$. Since $|\dot K|\le |V||\dot V|=O(N^{11/2})$, on the thickened interval $K\le 2N L_N^{1-\eta}$. Use the unrestricted position bound and the smaller velocity sphere to get

$$
\log P\left(\inf_{\text{dense interval}} K\le N L_N^{1-\eta}\right)
\le-\left(\frac{d\eta}{2}+o(1)\right)N\log L_N .
$$

On the complement integrate $\ddot I\ge4K/3$ from $D=0$ to get $T_\pm\le C N^{1/d}L_N^{-(1-\eta)/2}$. To reach either exit, $|Q|$ must increase by at least $N^{1/2+1/d}$ and $|V|\le C\sqrt{N L_N}$. This gives the reverse time inequality with exponent $-1/2$. Let $\eta$ be arbitrarily small. In contrast to a velocity estimate at just the minimum, this controls both entire arms up to the stated ceiling.

## 6. Can the proposal be rescued?

**Remove the concentrating configurations · E2.** As a separate preparation, impose $r_{\min}\ge a$ at the minimum and require the same gap at the witnessing instant, for any sufficiently small fixed $a>0$. No gap is required in between. Repeat the proof with

$$
L_N^{\rm reg}=\begin{cases}
\log N & d=1,\\
N^{1-1/d} & d\ge 2.
\end{cases}
$$

Indeed the $j$th neighbor of any point has distance at least $c a j^{1/d}$ by packing. This bounds the attraction by $C N L_N^{\rm reg}$ even after relaxing the gap to $a/2$ in the time thickening. Conversely use the double-slot grid alone for the lower bound. At $d\ge2$ the cutoff guarantees an inverse-distance sum at least $c N^{2-1/d}$, while the repulsive sum is at most $C N\sum_{j\le N}j^{-p/d}=o(N^{2-1/d})$. On the line the single slots and pair anchors along a contiguous grid already supply order $N\log N$ attraction and the core sum is $O(N)$.

Thus the same pair probability formula holds conditionally with $L_N^{\rm reg}$. In three dimensions the coefficient of $fN\log N$ falls from $3/2$ to $1$. The preparation itself costs $(1/2+o(1))N\log N$ in negative log probability, by the ratio of the two normalizations. If the gap is imposed only at the minimum and then lost, this conditional argument gives no such later bound. The distinction matters when invoking a homogeneous early universe.

**Give cold histories more weight · E2.** Let another prior $Q_*$ put probability $s$ on the witness, with relative entropy measured in bits. Grouping the two measures by success and failure and using nonnegative conditional divergence gives

$$
D_{\rm KL}(Q_*\Vert P)\ge s\log_2(1/P(A))-h_2(s)
=s\left(\frac{df}{2}+o(1)\right) N\log_2 L_N-h_2(s),
$$

where $h_2$ is binary entropy. A prior change of smaller order cannot make this event typical. Conditioning on success attains the bound for $s=1$. This is a measure of statistical selection relative to the stated flux, with no conversion to heat, complexity of a law or thermodynamic entropy of the universe. A singular prior or new dynamical degrees of freedom require their own justification.

**Let the records select the dimension · E2.** Fix a finite menu of ranks and any strictly positive prior weights independent of $N$. Normalize the history measure separately at each rank, use the same $p,f$ and condition on $A$ or $A_b$. Posterior odds are prior odds times the ratio of event probabilities. On the line the log cost grows as $N\log\log N$, strictly more slowly than at any fixed higher rank. For $d\ge2$ the coefficients of $fN\log N$ increase strictly with $d$. Thus the conditional mass tends to one on the smallest allowed rank. In particular **two wins over three and four even if one is excluded**. The result also holds with the regular preparations just described.

This is a counterexample to selecting three by material opportunity alone. A line with an impenetrable core even preserves the order of particles. The capacity to route and process new messages could favor a different rank. Replacing $A$ by the existence of a functioning observer involves an unknown conditional probability at each rank. It can reverse the comparison. We do not extrapolate to a growing rank, an unbounded menu, or a prior weighting observer lifetimes.

## 7. Is a newly bound pair already a working receiver? · E4

We made a separate finite test of that leap. The protocol below was fixed before drawing the trajectories. The one-dimensional asymptotic extension and the comparison of rank weights are analytical follow-ups. There are no observations of real systems in this diagnostic.

### How the 256 histories were drawn

Use $N=8,d=3,p=2$ with unrestricted angular momentum. The crossing radius is $\sqrt{I/N}\le2=N^{1/3}$, a narrower cutoff than in the theorem. This test uses fixed forecast times without an exit filter. It cannot estimate a large-$N$ exponent.

For $m=21$ draw a uniform direction on the centered position sphere by centering and normalizing Gaussian rows. Draw $|Q|=2\sqrt N\,U^{1/(m-1)}$ with $U$ uniform on the unit interval. This absorbs the factor $1/|Q|$. With $x_e=1/r_e$ for each of $M=28$ edges, write $w=\sum x_e$ and $K=w-\sum x_e^2/2$. Accept with probability

$$
\frac{w}{2M}\left(\frac{K_+}{M/2}\right)^9 .
$$

This is an exact rejection rule in real arithmetic. Positive $K$ implies $w^2\le M\sum x_e^2<2Mw$, and each summand in $K$ is at most $1/2$. The exponent is $(m-3)/2$. Project a second centered Gaussian off $Q$ and normalize to speed $\sqrt{2K}$. The seed 172905 yielded 262 accepted states in 65,536 proposals in whole batches. Keep the first 256, use both orientations and analyze all starts, including failures. No successful paths were used to choose a threshold.

### What counts as an arrival

At outward times $s=0,0.5$ on each arm compare three forecasts.

1. Continue the original law.
2. At fixed positions apply a random orthogonal rotation or reflection to the velocity rows in the label subspace perpendicular to the constant vector and the three columns of $Q$. Use the invariant distribution there, then evolve normally. This preserves total momentum, $Q^\top V$, $V^\top V$, angular momentum, energy and dilation. At the crossing it preserves the conditional velocity law exactly. At the later time it disrupts particular assignments and retains second moments. It can change the local velocity histogram. It gives a partial control for correlations.
3. At the same start as the first forecast remove all forces. Still apply the original energy formula as a geometric score to the moving points. A passing score in this control exposes a false indication of binding under that score alone. Free particles cannot capture one another.

Count all inward approaches with $1\le r\le2$ and relative speed at most one at the start. Independently count all initially nonnegative internal energies that meet the $-0.1$ energy and radius-three bounds at each delay $0.5,0.625,0.75,0.875,1$. Call this a **capture score**. The approach count is a diagnostic, never an eligibility filter. Sampled binding can be transient.

A source consists of labels 1, 2 and 3 chosen in advance. The first bit either leaves their velocities intact or reflects the residual perpendicular to their mean translation, rotation and dilation components at the current positions. The two inputs preserve the total charges, $D$ and all other particles' instantaneous states. The receiver must be one of the ten outside pairs. It must pass the capture score under both inputs. Energy ranges at delays $0.75,0.875,1$ must be separated by at least 0.05. No universal ordering or code is required. The reader gets the benefit of a different calibration for each history.

At delay one apply the same choice again to the same triple. Require the same receiver under all four choices to satisfy the energy and radius bounds at delays $1.5,1.75,2$ from the first start, and all four energy ranges to have gaps of at least 0.05. This tests retention of the first and receipt of the second distinction together. The stronger shared test requires two disjoint successful receivers under the same choices. A supplied second intervention grants a source, a clock and control over its timing. Even success would leave the origin of those resources unresolved.

### Every outcome, including the controls

Entries count pair occurrences over 512 oriented trials for each start. In the final row the unit is an oriented trial with two disjoint receivers. The same pair can contribute at both starts. Each column group is correlated within each of the 256 histories.

| Test | Law at 0 | Rotated | Free | Law at 0.5 | Rotated | Free |
|---|---:|---:|---:|---:|---:|---:|
| Initially negative energy | 1,786 | 1,746 | 1,786 | 1,846 | 1,745 | 1,846 |
| Inward approach | 160 | 137 | 160 | 144 | 134 | 144 |
| Capture score | 44 | 49 | 5 | 40 | 36 | 0 |
| Outside pair under both inputs | 10 | 12 | 1 | 13 | 8 | 0 |
| One readable bit | 0 | 2 | 0 | 1 | 2 | 0 |
| Both bits retained | 0 | 0 | 0 | 0 | 0 | 0 |
| Two disjoint receivers retaining both | 0 | 0 | 0 | 0 | 0 | 0 |

At the first start the 44 scores under the law came from 36 histories. At the later start the 40 came from 34. The differences from the rotated control were $-5$ and $+4$ with estimated standard errors of 10.46 and 8.26 counts. For per-history differences $z_i$ summed across the two arms, the estimated variance of the total is $256(\sum z_i^2-(\sum z_i)^2/256)/255$. A later excess of 101 initially negative energies has standard error 50.55. It is exploratory across multiple comparisons. We find no clear evidence here that the evolved correlations improve new capture. The rotation leaves many correlations intact, and the two forecasts have low power to detect small differences.

No original history passed the two-bit test on either arm at either start. For the precise combined test, independence across histories and exact classification would give a one-sided 95% upper limit of $1-0.05^{1/256}=0.01163$ on the probability of any such success in a new draw. This follows by solving $(1-q)^{256}=0.05$. It is a sampling bound for this protocol, with no allowance for systematic integration or model errors. Dividing by the number of edges, orientations or starts would exaggerate the precision.

[The replay](../experiments/history_volume.py) runs DOP853 at relative tolerances $2\times10^{-9}$ and $2\times10^{-11}$ with absolute tolerance one hundredth as large. The recorded counts, numbers of successful histories and sums of squared differences agree at both settings. It checks the conserved charges at sampled times and the invariants of the interventions. Agreement of these summaries does not certify the continuous trajectories between samples. The file also evaluates the compressed grid energy gain $K$ for side counts 4, 8 and 16 at ranks one through four, with spacing set by the construction and coefficient eight. It groups displacements by multiplicity and checks the smallest grids against explicit pairs. The [saved results](../experiments/history_volume.json) are synthetic. No parameter was fit to external data.

## 8. What survives across the eight directions?

| Charter direction | What changed | What could still work |
|---|---|---|
| Structure and dimensions | Fixed-rank laws give a hierarchy of costs. Conditioning on the pair witness favors the smallest offered rank. | A physically derived rule for rank or for sustained communication could change the ranking. |
| Time | The same kinetic scale controls the scarcity of compact co-motion and the typical duration at global density. Both arms obey the bound. | Local clocks could run long after the global cutoff. The orientation of their memories needs a separate mechanism. |
| Quantum observation | The classical comparison distinguishes a stored value from a transient energy score. | A quantum theory still needs a measurement rule, probabilities and a treatment of definite outcomes. |
| Consciousness | No measured variable or theorem here identifies experience. | A bridge from a physical process to a discriminating prediction about experience remains absent. |
| Self and memory | Retaining two successive inputs is stronger than binding. The finite trial found no two-bit success. | A persisting individual could use a changing collective substrate. |
| Limits of access | The proof grants a global search over times and partners. Even then many simultaneous local witnesses are rare. | A sparse internal reader may have a very different conditional environment. No higher-dimensional perspective is inferred. |
| Causality and agency | Removing the force leaves a few spurious scores. Supplied choices and charge conservation alone do not establish agency. | A source emerging inside the same dynamics could send fresh information and react to a reply. |
| Ontology | A symmetric law and a normalized measure on solutions have different explanatory roles. | No selection of our actual history, unique observer or ontology follows. |

**Mathematical result.** The same phase volume controls two quantities, how much relative motion must be restricted and how long the global dense interval lasts. Allowing close encounters and all later correlations fails to restore a positive fraction of ordinary material readers under this measure.

**Physical interpretation.** Stable isolated bonds, targeted transfer and common expansion coexist as possibilities. Widespread autonomous accumulation of shared memories does not follow. The theorem is strongest about a population at comparable global density. A locally bound group can become dynamically old while the rest of its universe expands away.

**Next test of the foundation.** Does a typical complete history leave even one communicating group after global dilution? Count disjoint groups that remain bound, exchange two independently generated disturbances and keep mutually readable records for a growing number of their own cycles. Normalize over all histories before conditioning on a surviving group. Compare with dynamically isolated groups and a control in which the observed correlations were present before separation. If freezing cross-group interactions preserves all readable distinctions, common preparation can account for the apparent shared past. A nonvanishing probability of genuinely new exchange would rescue a sparse universe from this population objection. It would still need a common memory orientation and an independent prediction selecting the rank.

[Reproduction guide](../REPRODUCING.md) · [Evidence ledger](../evidence/README.md) · [Open discussion](https://github.com/CPTM511/time-observation-reality/issues/6)
