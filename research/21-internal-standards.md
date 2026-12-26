# Can an expanding universe count its own degrees of freedom?

**Research note 21 · 26 December 2026 · v0.2.0-alpha.21**

[Charter](../paper/charter-v1.md) · [Issue 6](https://github.com/CPTM511/time-observation-reality/issues/6) · [Program](../experiments/internal_standards.py) · [Results](../experiments/internal_standards.json) · [Assessment](../STATUS.md)

A distant laboratory resolves more signals than it could before. Did its world gain physical degrees of freedom? Did the laboratory gain access to a different part of its world? Or did its clock improve? The last possibility matters especially when the clock must be made of the same material as everything it measures.

**Candidate for the whole universe · E6.** Suppose the primitive facts are changes of relations, with no external spatial axes, tick, sender or privileged observer. A common reversible law might make parts of this structure serve as one another's physical standards. Their relative motion could generate effective forces, growing distances, clocks and a shared distinction between past and future. The strongest prediction is that once such standards exist, the same law should also make some of them stable recorders of new events and orient those records consistently.

**The prediction fails.** A single fully unframed matrix loses the apparent force. Two matrices can recover spectral repulsion, a measure of overall expansion and an internal time coordinate. An exact identity ties the interaction to the possible disagreement between their times of minimum size. The two parts generically turn around at different times. They lack a mechanism to bind stable readers and communicate a new choice. Even a common direction of late expansion would leave the origin of memory unexplained.

**An experimental distinction survives.** We give two quantum communication models whose ordinary readings have identical statistics after a specified random relabeling. One uses a four-dimensional signal and a better phase reference. The other uses a six-dimensional signal. Removing relative phase at unchanged energy populations separates their predictions. This can rule out a specified limit on the signal. A stronger comparison, using a fixed set of possible sites, preserves the entire internal dynamics including the reference. No internal test distinguishes two descriptions related in that way.

![A total size grows while one component contracts. A separate eight-message experiment separates two initially matched readouts by removing relative phase.](../figures/internal-standards.svg)

The first model tests the origin of standards. The second result concerns the equivalence of two quantum descriptions. The third is a proposed experiment for inequivalent rivals. We have no derivation of the quantum apparatus from the first model. That missing link is part of the result.

## 1. Remove the frame before looking for a force

[Note 20](20-growing-space.md) gave a junction an instruction to insert a particular quantum state on every tick. It admitted a fixed-register alternative. Here the mechanical candidate starts with neither a junction nor prescribed pairs. We first test whether a system with no external frame can provide its own.

### One matrix · E2

Let a configuration be a traceless Hermitian $n\times n$ matrix $X$. Its eigenvalues are real, sum to zero and require no choice of basis. Choose the positive metric $\langle X,Y\rangle=\operatorname{tr}(XY)$. If only a **constant** basis change is redundant, free motion $X=A+\tau P$ can have an evolving spectrum with nonzero acceleration. This familiar matrix description of Calogero dynamics is reviewed in [U220](../evidence/sources/U.md#u220).

Now impose a stronger premise. Allow a different basis at every parameter value. Introduce a freely varied anti-Hermitian connection $\Omega$ in the velocity $X'-[\Omega,X]$. Its variation forces $[X,P]=0$, as derived for the pair below. On a parameter interval one can set the connection to zero. Then $P$ is constant, $[A,P]=0$, and simultaneous diagonalization makes all spectral paths straight. Sorting them can introduce corners at crossings. Those corners are changes of labeling. **The stronger symmetry removes the proposed interaction.**

The distinction is physical. Quotienting a fixed global rotation of a complete history permits a conserved angular momentum. Varying a connection without a source sets the associated total angular momentum to zero. An extra charge would be another input.

### The repair has a price

Give the same configuration space two components $X_1,X_2$, and let both the matrix basis and the two component axes be freely chosen along the path. With a real antisymmetric $2\times2$ connection $W$, a positive lapse $e$ and $E>0$, take

$$
B_a=X'_a-[\Omega,X_a]-\sum_b W_{ab}X_b,\qquad
\mathcal S=\int d\lambda\left(\frac{1}{2e}\sum_a \langle B_a,B_a\rangle+eE\right).
\tag{1}
$$

Here $\lambda$ merely labels points. Changing the rate of traversal changes $e$ so that $e\,d\lambda$ is unchanged for an increasing reparametrization. Time reversal reverses momenta and connection velocities. Eliminating $e$ gives the Jacobi length $\int\sqrt{2E\sum_a\|B_a\|^2}\,d\lambda$, following the general relational strategy in [U221](../evidence/sources/U.md#u221). The norm on Hermitian matrices is the Hilbert–Schmidt norm. We use its complex extension $\|J\|^2=\operatorname{tr}(J^\dagger J)$ for commutators.

Put $P_a=B_a/e$. Varying $e$ fixes $\sum_a\|P_a\|^2=2E$. The term in $\delta\Omega$ is $-\operatorname{tr}(\delta\Omega\sum_a[X_a,P_a])$ by cyclicity. The independent entry of $\delta W$ multiplies $\langle X_1,P_2\rangle-\langle X_2,P_1\rangle$. Hence

$$
[X_1,P_1]+[X_2,P_2]=0,\qquad
\langle X_1,P_2\rangle=\langle X_2,P_1\rangle .
\tag{2}
$$

Variation of $X_a$ with fixed endpoints makes $P$ covariantly constant. On an open interval choose parallel bases, in which both connections vanish. Writing $d\tau=e\,d\lambda$ gives $X_a=A_a+\tau P_a$ with constant $P_a$. Both conditions in (2) are preserved. Opposite individual matrix charges $J_a=[A_a,P_a]$ are now allowed. There is no background spatial manifold, force potential, initial signal or measuring device in (1). There **is** an assumed matrix algebra, finite order $n$, a doublet, a metric, continuous paths, fixed kinetic norm and a rule of variation. Taking two components has not explained why those components exist.

### Which parts can be identified without naming them?

The velocity Gram matrix $G_{ab}=\langle P_a,P_b\rangle$ transforms by orthogonal conjugation. Use its principal axes throughout, ordered by eigenvalues $g_1>g_2>0$. The sign of either axis is arbitrary. Squared sizes, the two dilation rates and unordered absolute spectral gaps do not depend on those signs. Degenerate $G$ supplies no such unique axes and a zero eigenvalue supplies no running standard there. We exclude those cases when referring to individual channels.

For a simple eigenvalue $x_i$ of one component, use its instantaneous eigenbasis and denote the entries of its velocity there by $p_{ij}$. Differentiating the eigenvector equation and projecting onto $j\ne i$ gives $\langle j|\dot i\rangle=p_{ji}/(x_i-x_j)$. Since the velocity is constant in the parallel frame,

$$
\dot x_i=p_{ii},\qquad
\ddot x_i=2\sum_{j\ne i}\frac{|p_{ij}|^2}{x_i-x_j}
=2\sum_{j\ne i}\frac{|J_{ij}|^2}{(x_i-x_j)^3}.
\tag{3}
$$

The second equality uses $J_{ij}=(x_i-x_j)p_{ij}$. The terms repel in each ordered pair and cancel from total acceleration. In this moving basis the entries of the charge can vary. Constant pairwise couplings would require extra conditions. The interpretation of a spectral gap as a spatial length is a hypothesis. The spectrum is already on a real line. Two matrices need not commute, so their eigenvalues do not in general supply simultaneous coordinates of particles in a plane.

**Smallest example in this family.** For $n=2$ traceless Hermitian matrices correspond to ordinary three-vectors in a normalized Pauli basis. Commutators correspond to a common nonzero multiple of the cross product. Put the two velocity vectors along the first and second axes, with magnitudes $a>b>0$. Equation (2) first kills the third components of both offsets. For $u$ the second component of $A_1$ and $v$ the first of $A_2$, its two equations give $au=bv$ and $bu=av$. Thus $u=v=0$. Each matrix commutes with its own momentum. At order three the example in section 3 has nonzero charges. This threshold concerns this representation with a nondegenerate velocity Gram matrix. It says nothing about the number of spatial dimensions in nature.

## 2. A clock, a minimum and an exact cost of disagreement

Define $I_a=\|X_a\|^2$, $D_a=\langle X_a,P_a\rangle$, $I=I_1+I_2$, $D=D_1+D_2$. The equations give $\dot D=2E$ and $\dot I=2D$. Set the origin of the affine parameter at $D=0$. Then

$$
\tau=\frac{D}{2E},\qquad I=I_*+2E\tau^2,\qquad
D_a=g_a(\tau-\tau_a),\qquad I_a=\|C_a\|^2+g_a(\tau-\tau_a)^2,
\tag{4}
$$

where $\tau_a=-\langle A_a,P_a\rangle/g_a$ and $C_a=A_a+\tau_aP_a$. Both components together fix an intrinsic parameter. Each component separately gives an affine reading $D_a/g_a$ with the same rate and an offset. **Equal rates need not mean equal origins.** Reading the total parameter requires global information. In a reparametrization-invariant description $D$ varies along an orbit. The invariant comparison asks for one quantity at a specified value of another, for example $I_1$ at a given $D_2/g_2$. These observables are no substitute for a constructed local ticking device. The signs reverse on reversing traversal. The scale is fixed by $E$ and the metric. With unit inertia $I$ has units of length squared, $D$ of length squared per time and $g_a$ of squared speed.

### How much can the minima differ? · E2

Let $\Pi_{a,p}$ project onto a distinct eigenvalue $p$ of $P_a$. Resolve $C_a$ into blocks in this decomposition and put

$$
K_a=\sum_{p\ne q}
\frac{\|\Pi_{a,p}J_a\Pi_{a,q}\|^2}{(p-q)^2},
\qquad
R_a=\sum_p\|\Pi_{a,p} C_a\Pi_{a,p}\|^2 .
$$

The first sum counts ordered pairs. Off-diagonal blocks of $J_a$ equal $(q-p)$ times the corresponding blocks of $C_a$. Orthogonality of the blocks gives $K_a+R_a=\|C_a\|^2$, including at a degenerate velocity. Since $g_1\tau_1+g_2\tau_2=0$, evaluating (4) at zero gives the identity

$$
\boxed{\ I_*=
\frac{g_1g_2}{g_1+g_2}(\tau_1-\tau_2)^2
+K_1+K_2+R_1+R_2\ } .
\tag{5}
$$

All five terms have units of length squared and are nonnegative. At fixed minimum size and speeds, the noncommuting parts that support spectral interactions bound the possible offset. Dropping $R_1+R_2$ gives a sharp inequality, with equality in the example below. Even knowing just the spectral diameters $s_a$ of the momenta gives $K_a\ge\|J_a\|^2/s_a^2$. The relation restricts what can coexist. It provides no dynamical attraction toward synchronization.

Write $\delta=\langle A_1,P_1\rangle=-\langle A_2,P_2\rangle$. At the global minimum the rates have opposite signs unless $\delta=0$. This is generic in a precise conditional sense. Hold the two orthogonal velocities fixed. The allowed offsets form a real linear subspace subject to (2) and $D=0$. It contains

$$
H=(P_1/g_1,-P_2/g_2).
$$

Moving along $H$ changes $\delta$ by the displacement coefficient, without changing either charge. Thus simultaneous turnaround lies in a proper hyperplane, of zero measure for any absolutely continuous distribution on that subspace. The same conclusion holds on a positive-radius sphere with its area measure, including the one-dimensional subspace case where neither of its two sphere points has zero displacement. The probability statement is conditional on this geometry and ensemble. It supplies no measure on all universes.

There is also a matched alternative. Reflect the offsets by $A_a\mapsto A_a+2\tau_aP_a$. This keeps both $g_a$, both charges, both individual sizes at zero and the entire total size curve. It reverses both individual rates at zero. Knowledge of the complete global expansion curve cannot tell which component turned first. In either history all moving channels eventually grow on a sufficiently late outward branch. Eventual geometric agreement supplies no asymmetric law of memory formation.

## 3. A counterexample with a measurable force

Let $F$ have ones in positions $(1,2)$ and $(2,1)$ and zeros elsewhere. In model units take

$$
P_1=\operatorname{diag}(2,0,-2),\quad P_2=\operatorname{diag}(1,-2,1),\quad
A_1=P_1+F,\quad A_2=-\tfrac43 P_2-\tfrac23 F .
$$

The two momenta are orthogonal. The commutators have opposite entries of magnitude two in the first block, and the second condition in (2) holds. Hence $g_1=8$, $g_2=6$, $E=7$ and

$$
I_1=8(\tau+1)^2+2,\quad
I_2=6(\tau-4/3)^2+8/9,\quad
I=194/9+14\tau^2 .
$$

The first minimum is at $-1$, the second at $4/3$. The terms on the right of (5) are $56/3$, $2$, $8/9$, $0$, $0$. For $0<\tau<4/3$ the whole grows while the second part shrinks. This strict disagreement persists under small allowed perturbations away from the boundaries.

The charge has a two-dimensional support that picks out the interacting block without using a coordinate name. Its two eigenvalue gaps are

$$
r_1=\sqrt{4(\tau+1)^2+4},\qquad
r_2=\sqrt{9(\tau-4/3)^2+16/9}.
$$

Differentiation gives $r_1^3\ddot r_1=r_2^3\ddot r_2=16$. The equality concerns these two blocks with constant charges, including where the spectator eigenvalue passes a block level. Formula (3) only applies directly at simple eigenvalues. The fixed block calculation avoids the degeneracy. Removing both off-diagonal offsets gives piecewise straight gaps instead.

**Does a force carry news?** Shift $A_1$ by $P_1/2$ at fixed momenta and $A_2$. This preserves energy, (2) and both charges. The first encounter occurs half a unit earlier at a given second-channel clock reading. The entire second-channel history as a function of $D_2/g_2$ is unchanged. Comparing by the re-centered global minimum would move the second clock's origin and could masquerade as a response. The variation compares allowed complete histories. A physical actuator capable of making it locally remains to be derived. The opposite charges enforce a shared constraint, but the specified timing information has no channel to the other component.

**Where are the observers?** For a simple velocity spectrum, diagonalize $P_a$. Along either arm the eigenvalues of $P_a+A_a/\tau$ approach those of $P_a$ with deviations at most $\|A_a\|_{\rm op}/|\tau|$ by the variational eigenvalue bound. Hence different asymptotic slopes separate without bound. In particular there is no indefinitely bound pair of levels in either component for generic velocities. Repeated slopes are exceptional and can support bounded gaps without establishing a working clock or writer. The channels themselves are global variables. We have derived neither stable localized matter nor observers with disjoint memory, nor causal signaling between those observers. The law fails an important part of its intended job.

### Stress test · E4

The [program](../experiments/internal_standards.py) generated 256 constrained histories at each of three matrix orders. It sampled no physical data. For each order it draws two independent Gaussian vectors in an orthonormal traceless Hermitian basis, rotates to ordered velocity axes and normalizes their combined squared norm to 14. A fresh Gaussian offset is projected perpendicular to the infinitesimal common unitary orbit of the velocity pair, its two-axis rotation and the overall velocity. These are exactly the linear conditions (2) and $D=0$. Normalize to $I_*=14$. The seed is $210026+n$ for NumPy's default generator. There are no rejected draws.

| Matrix order | Nonzero interaction term | Opposite dilation signs at $-1/4$ | At $+1/4$ | Mean fraction of minimum size in the first term of (5) |
|---:|---:|---:|---:|---:|
| 2 | 0/256 | 228 | 224 | 1.0000 |
| 3 | 256/256 | 132 | 143 | 0.1649 |
| 4 | 256/256 | 84 | 92 | 0.0754 |

The fraction has an independent check. The projection of $A$ onto $H$ has squared norm $\delta^2(1/g_1+1/g_2)$, exactly the first term in (5). The constraint matrix had rank $n^2+1$ for these samples, leaving $n^2-3$ real coordinates. Spherical symmetry gives expected fractions $1$, $1/6$ and $1/13$ respectively. A change of ensemble can change the table. The hyperplane argument and the explicit history do not rely on its frequencies.

The simulation checks both charge constraints, the reflection, the sum in (5), the two time orders, and the spectral identity $\sum_i(\dot x_i^2+x_i\ddot x_i)=g_a$. It classifies $K_1+K_2>10^{-9}$ as nonzero. The projector split uses a $10^{-10}$ gap tolerance. Matrix identities use absolute tolerance $2\times10^{-9}$. Eight time points for the explicit example also pass a five-point second derivative check of both gap forces with interval $0.001$ and tolerance $10^{-4}$ on the product $r^3\ddot r$. The exact calculation supplies the proof.

## 4. A stronger rival to the birth of degrees of freedom

The mechanical test above is classical. To ask what even an ideal quantum observer could decide, now grant arbitrary internal clocks, memories and experiments. A dimension count needs three separate meanings.

* The **occupied** degrees are those present in the current configuration.
* The **accessible** degrees are those the permitted interventions and measurements can distinguish.
* The **total** state space includes all admissible configurations and their possible superpositions.

A change of the first two need not establish any change of the third. [Note 20](20-growing-space.md) simulated bounded experiments by padding a larger register with clean sites and allowing an external controller. The next result keeps a single autonomous generator and its term supports.

### Equivalence with the same energy and allowed interactions · E2

Suppose the possible sites have names in a finite set $\Lambda$, without needing any background distance. A site's internal space when present is $\mathcal K_i$. A description in terms of changing subsets and a description in terms of fixed positions with a vacancy state are related by

$$
\mathcal H_{\rm subsets}=\bigoplus_{S\subseteq\Lambda}\bigotimes_{i\in S}\mathcal K_i
\ \simeq\
\mathcal H_{\rm slots}=\bigotimes_{i\in\Lambda}
(\mathbb C|\varnothing\rangle_i\oplus\mathcal K_i).
\tag{6}
$$

The empty product is one dimensional. Define $J$ by placing active states at their named sites and the unique vacancy everywhere else. Different subsets map to orthogonal sectors. Expanding the tensor product on the right exhausts the image. Thus $J$ is unitary. A vacancy contains no prewritten answer. For $m$ possible sites of active dimension $d$, both descriptions have dimension $(1+d)^m$.

Assume a term supported on $F\subseteq\Lambda$ acts on the active-subset states of $F$ and as identity on the outside subset and its contents, with the same coefficients for every outside configuration. The decomposition across $F$ and its complement factorizes $J$ into the corresponding two maps. Hence $JH_FJ^\dagger$ has the **same support** and spectrum. Conjugating each term gives $\widetilde H=JHJ^\dagger$ with the same interaction order, energies, norm and coupling constants. A conserved operator and a Hamiltonian constraint transform the same way. If addresses are countable, the basis correspondence also works on the finite-occupation completion with the vacuum as reference. Unbounded generators then require corresponding self-adjoint domains. The finite proof needs no such extension.

For a density operator, clock effect and recorded outcome, transform all three by $J$. Cyclicity of trace preserves probabilities and hence conditional probabilities wherever the conditioning event has positive weight. For a measurement with several operations replace each Kraus operator $L$ by $JLJ^\dagger$. Every branch of any adaptive sequence then transforms by $J$, by induction. Internal controllers, their batteries and their memory can all be included. If the time label is itself relational, use joint clock and record probabilities. No external timetable or repeated initialization is needed to implement the equivalence.

**Consequence.** This pair of rivals gives zero statistical distance for every allowed experiment, at all times. It is an equivalence of physical descriptions within the stipulated algebra. It does not rule out a theory in which the set of possibilities, allowed operations or energy spectrum changes in a way no such representation preserves. Site names can themselves be substantial extra structure. Support on two names alone gives no finite signal speed in a spatial metric. Anonymous creation, topology-dependent notions of locality, extra vacuum energy, gravity sourced by dormant modes and additional internal states accessible in nominal vacancies all require separate analysis. See [U222](../evidence/sources/U.md#u222) and [U223](../evidence/sources/U.md#u223) for related graph problems with different assumptions.

### An interacting check without a controller

Allow two active levels with excitation energies $\Delta$ and $2\Delta$ and a vacancy with zero excitation energy. Each ordered pair of different names admits the process $|2,\varnothing\rangle\leftrightarrow |1,1\rangle$ with real amplitude $g$. The sum of these terms is $gV$. It commutes with total bare excitation energy $H_0$. The complete Hamiltonian $H_0+gV$ is the same under (6). The coupling is invariant under permutation of the names and assumes all pairs can interact.

In the energy-$2\Delta$ sector let $u$ be the uniform normalized superposition of one upper excitation and $v$ that of two lower excitations on distinct sites. Each single excitation is incident on $m-1$ unordered pairs and each pair on two single excitations. Normalization gives $Vu=\sqrt{2(m-1)}v$ and the reverse relation. Starting in $u$ at parameter zero,

$$
\langle N_{\rm occupied}\rangle=1+\sin^2\left(g\sqrt{2(m-1)}\,s/\hbar\right).
\tag{7}
$$

The number of occupied systems increases and decreases. It cannot tell the two descriptions apart. The computation constructs both Hamiltonians independently for two, three and four possible sites, verifies each matrix identity, and follows the full state at five phases through the return. This example assumes a prepared state, an evolution parameter and an interaction. It gives neither lasting spatial expansion nor an arrow. Its purpose is to defeat an inference from actual physical activation to fundamental creation.

## 5. A test that can fail when the rivals differ

Consider a narrower claim. The accessible signal space has **Hilbert dimension** at most $D$, and the only phase reference available in the readout is a specified finite system. The laboratory wants to distinguish a larger accessible signal from a better reference. We now grant a preparation and a receiver explicitly. This section tests the limits of an experiment, independently of whether the universe in (1) could build it.

### No external time standard

Let $M$ messages be equally likely. The signal has energy bands $j\Delta$ of dimensions $d_j$, total $D=\sum_j d_j\le M$. Every message has the same probabilities $w_j$ in these bands, with $\sum_j w_j=1$. A reference has nondegenerate levels $k\Delta$, $0\le k<L$, and amplitudes $c_k$ with $\sum_k|c_k|^2=1$. Set $c_k=0$ elsewhere. Take units where the common ground energy is zero.

In some common phase convention the input for each label $x$ is a product of its signal state and the same reference. Average this product over the **joint** unknown time origin. Equivalently, delete coherence between different *total* energies. This keeps correlations inside a total-energy sector. Only measurements commuting with total energy are allowed. There is no additional entangled receiver, timing channel, label-dependent arrival pattern or hidden phase source. Shared classical settings independent of $x$ are permitted if the promises hold conditionally on them. Absolute phase averaging and energy-conserving readout are established principles [U224](../evidence/sources/U.md#u224), [U225](../evidence/sources/U.md#u225). Preparing a relative phase is still a physical resource.

### Sharp success probability · E2 under these promises

For specified band dimensions, weights and pure reference, the largest single-use guessing probability is

$$
\boxed{\quad
P_{\rm max}=\frac{1}{M}\sum_s
\left(\sum_j \sqrt{d_j w_j}\,|c_{s-j}|\right)^2 .
\quad}
\tag{8}
$$

**Upper bound.** Within total energy $s\Delta$, band $j$ has the signal's $d_j$ directions tensored with the one allowed reference level $s-j$. The input's block there has trace $a_j^2=w_j|c_{s-j}|^2$. Suppress $s$ in the notation. Let $E_x$ be the positive measurement effect for guess $x$ in the sector, and $b_{xj}=\operatorname{tr}(\Pi_j E_x)$ for its projection onto this band. By completeness $\sum_x b_{xj}=d_j$ for an available band. Terms with $a_j=0$ may be dropped.

For the subnormalized input $\rho_x$ in this sector, factor the success probability as $\|\sqrt{E_x}\sqrt{\rho_x}\|_{\rm HS}^2$. Insert the band projections between the square roots. The triangle inequality and $\|\sqrt{E_x}\Pi_j\|_{\rm op}\le\sqrt{b_{xj}}$ bound this by $(\sum_j a_j\sqrt{b_{xj}})^2$. Sum over $x$ and use Cauchy–Schwarz on each product of two square roots. The result is at most $(\sum_j a_j\sqrt{d_j})^2$. Dividing by $M$ and adding the sectors proves the bound, including mixed signal inputs.

**Attainment.** Assign each signal basis vector $i$ a distinct row of the $M$-point unitary Fourier matrix $F$. For label $x$ prepare entries $\sqrt{Mw_j/d_j}\,F_{ix}$ in band $j$. These have the required norm in every band. In sector $s$ use the columns of the restricted Fourier matrix as measurement vectors with row phases chosen to match $c_{s-j}$. Their outer products sum to the identity because the selected rows are orthonormal. The squared amplitude of a correct outcome in this sector is $(\sum_j\sqrt{d_jw_j}|c_{s-j}|)^2/M$. The effects operate inside fixed total energy. This establishes (8) without assuming a classical clock at the detector.

Define $v_j=\sqrt{d_jw_j}$, zero outside the bands. For variable reference amplitudes the maximum is the top eigenvalue of the real symmetric matrix $T_{kl}=M^{-1}\sum_j v_jv_{j+k-l}$, $0\le k,l<L$. Expand (8) to obtain this quadratic form. Its entries are nonnegative, so taking absolute values cannot lower the optimum. For exactly two bands,

$$
P_{\rm max}(L)=\frac{v_0^2+v_1^2+2v_0v_1\cos(\pi/(L+1))}{M}.
\tag{9}
$$

Indeed the matrix is tridiagonal with constant diagonals. Substitution of the sine vectors with zero endpoints gives the largest eigenvalue at the first harmonic and the normalized profile $c_k=\sqrt{2/(L+1)}\sin(\pi(k+1)/(L+1))$. The finite-ladder cosine factor is known [U225, Appendix E](../evidence/sources/U.md#u225). With more bands the sine vector need not be optimal. At $L=1$ no adjacent coherence is available. As $L$ increases, the two-band limit is $(v_0+v_1)^2/M\le D/M$. If one band has no weight, the clock offers no advantage. None of these dimension bounds counts distinct pure states as orthogonal simply because they have different amplitudes.

### Disrupt the alignment without changing the energy

Dephase the signal across bands, for example by applying either identity or a sign flip on the upper band with equal probabilities and withholding the choice in the two-band case. The operators commute with the energy. The test changes neither band probabilities nor the reference populations. The measurement can retain the same within-band effects. Summing the diagonal contributions in the proof gives the sharp bound

$$
P_{\rm dephased}\le\frac{\sum_j d_j w_j}{M}.
\tag{10}
$$

A fully dephased reference has the same effect in this setting. With two equally weighted bands, a score above $D/(2M)$ rules out that dimension ceiling **under the product and calibration assumptions**. Conversely, dropping the balance premise permits a four-dimensional system concentrated in one degenerate band to reach $4/8$ by encoding four orthogonal alternatives twice each. The phase erasure prevents the detector from quietly using a better relative standard to pass the test. It does not test the total number of degrees in an entire world. See [U226](../evidence/sources/U.md#u226) and [U227](../evidence/sources/U.md#u227) for the importance of physical assumptions in communication tests.

### Two explanations of exactly the same ordinary table

Take $M=8$, equal band weights and a two-level reference with equal energy populations. Use the Fourier preparations and sector measurements. In A the reference has equal coherent amplitudes before joint averaging. In B remove its coherence. Both models have the same total-energy probabilities $(1/4,1/2,1/4)$. Neither has a readable absolute phase. The dimensions count independent quantum state directions. They have no identification with spatial axes.

| Candidate | Signal dimensions | Ordinary success | Signal dephased |
|---|---:|---:|---:|
| A · smaller carrier with a relative phase standard | $2+2$ | 37.5% | 25% |
| B · larger carrier without that coherence | $3+3$ | 37.5% | 37.5% |

A common uniform permutation of message names and decoded answers in each run, with the key discarded before tabulation, makes the **whole ordinary conditional table** identical. Each diagonal entry is $3/8$, and each off-diagonal entry is $(1-3/8)/7=5/56$. This follows from the transitivity of permutations on ordered unequal pairs. It was checked by averaging all 40,320 permutations. These claims concern the marginalized table. Retaining the key or changing the preparation set supplies additional data. No such relabeling is required for the success bound.

If an earlier score was 25% and a later one 37.5%, improving only the phase standard in A suffices. Once the signal is dephased, continued performance at 37.5% would exclude all four-dimensional carriers satisfying the premises, including an arbitrarily good independent reference. In the ideal limit (10) requires at least six accessible dimensions at 37.5%. This conclusion says nothing about whether those six dimensions existed earlier.

**Attack on our own test.** Let a four-dimensional signal have two bands of dimension two. Add a hidden degenerate two-level memory at the receiver. In each band encode $x\bmod 4$ by one of four orthogonal Bell states shared between the within-band qubit and that memory, mixing the two band choices equally. Both the entire signal marginal and the memory marginal are independent of $x$. A joint Bell reading identifies two of the three challenge bits. Guessing the remaining bit gives **50%** even after dephasing. This violates the product premise while passing all marginal energy checks. No inference of dimension from these scores alone can exclude this alternative. The preparation and independence of the receiver must be defended separately.

### A prospective internal experiment · E5

One laboratory would generate the uniform labels and send one system per trial. A second would apply the phase intervention after emission and store the answer before learning the true label. They would compare sealed logs after reception. They need a physical channel, a source of settings independent of the devices, stable memories and enough causal contact to verify results. The test requires a shared definition of the energy bands and a relative phase in the coherent arm. It does not require an external clock to announce the emission phase.

First audit any possible extra degrees held jointly, classical timing leakage, state-dependent loss, correlations with the chosen label, reset history and residual coherence. Include losses as failed trials and do not select trials based on the result. If there is no way to justify these controls, report the dimension inference as inconclusive. A setup that can communicate only once with no means to compare later records cannot implement this protocol.

For a concrete design, run 1,024 independent trials in each condition. Use the ordinary condition to check the assumed baseline and the dephased condition for the primary decision. For the two specified alternatives with the promised controls, classify at least 320 correct dephased answers as the higher-score result. The exact binomial false-positive probability at $p=1/4$ is $3.79\times10^{-6}$. The false-negative probability at $p=3/8$ is $1.25\times10^{-5}$. If the two success probabilities can shift by at most 0.01 in the unfavorable direction, either error is bounded by

$$
\exp[-2\cdot1024(1/16-0.01)^2]<0.00354
$$

by [Hoeffding's inequality, U228](../evidence/sources/U.md#u228). The error budget must be established independently. These numbers describe discrimination of two cases with separated scores. They do not give a confidence bound of six dimensions at the decision threshold. Device memory, an uncontrolled ancilla or a larger systematic shift can invalidate the calculation. No such experiment was performed here.

## 6. Verification, limits and the next attempt

**Numerical audit · E4.** The [saved results](../experiments/internal_standards.json) include the mechanical checks of section 3, the independently constructed subset and slot generators of section 4, and 22 readout settings. The latter include both two-band layouts at $L=1,2,3,5$ in coherent and dephased cases, and two three-band layouts $(1,2,1)$, $(1,3,2)$ with weights $(0.2,0.3,0.5)$ at $L=2,4,6$. All use eight labels. The calculation builds each sector measurement, checks completeness and column probabilities, compares with the convolution in (8), and computes the optimal reference score separately from the eigenvalues of $T$. For $(1,3,2)$ at length four the sine profile gives 0.5901844380 versus an optimum of 0.5914729942. The binary cosine formula cannot simply be extrapolated. The program also assembles the assisted counterexample and evaluates the binomial tails by integer sums. The [independent code checks](../tools/verify.py) use an exact rational recurrence for those tails. Reported model scalars are rounded to ten decimal places and binomial probabilities to eight significant digits. [Reproduction instructions](../REPRODUCING.md).

**Physical audit.** Equation (1) is a classical model with a positive configuration metric. Its reversible evolution conserves the imposed norm and gauge charges. No Lorentzian light cone, three-dimensional space, stress tensor, Newtonian attraction, entropy gradient or bound material observer follows. A growing value of $I$ would require a physical rod and signal protocol to qualify as cosmological expansion. The quantum examples assume Hilbert space, unitarity and Born probabilities. The proposed intervention tests receiver resources. It leaves the selection of a cosmological history open. No new empirical observations enter this study.

**Relation to earlier work.** Jacobi mechanics, matrix reduction, two-sided minima [U183](../evidence/sources/U.md#u183), changes of occupation representation, reference frames and energy-constrained measurements all have substantial precedents. Our specific tests combine the simultaneous basis and component constraints, the decomposition in (5), the control at a fixed second reading, and a finite-reference band calculation with a matched table and an explicit side-system attack. We claim no priority for the general mechanisms or for the mathematical tools. The mechanics and the quantum example do not yet form a single physical theory.

| Charter direction | What survives | What the result cannot supply |
|---|---|---|
| Structure and dimensions | Relations in a matrix pair can support spectral forces. More occupied sites can be represented on a fixed carrier. | A spectral line is no derivation of space. Matrix order, site names and measured Hilbert dimension have different meanings. |
| Time | One monotone global variable and two equal-rate readings exist. Their origins can differ under the same constraints. | A reproducible local clock, a direction of record formation and a common thermodynamic arrow. |
| Quantum observation | A calibrated phase intervention distinguishes two resource models. | No choice of a unique outcome or history is derived. |
| Consciousness | A change in access can alter reports without any premise about consciousness. | No reason that a particular process has an experience. |
| Self and memory | An observer's accessible memory can serve as a hidden resource in a dimension test. | Persistent, self-maintaining recorders inside the proposed mechanics. |
| Limits of access | Exactly equivalent encodings preserve all relational experiments. | The complete carrier or access beyond the allowed measurements. |
| Causation and agency | A shared charge can survive a timing change that produces no response in the second channel. | An internal source of independent, controllable settings and a theory of choice. |
| Ontology | Some proposed distinctions between creation and revelation reduce to a choice of representation. | Whether our Universe belongs to this class, and why one history is experienced. |

**Mathematical unity.** A single constraint on changing relations links the minimum size, spectral coupling and timing offsets. The operational calculation separately relates dimension, phase alignment and the number of distinguishable messages. Equating the two dimensions would be unjustified.

**Physical unity.** The mechanical candidate lacks the ingredients to carry out its own proposed test. A change of reference can restore an effective force or improve a reading. It cannot by itself provide the missing storage, signal exchange or stable observer. The stronger hypothesis is rejected for this law.

**Ontological limit · E7.** A meaningful rival must change a prediction. Rewriting the same state space as occupied subsets or fixed slots changes none. If a specific model assigns a separately measurable energy cost, gravitational response or forbidden coupling to unoccupied possibilities, it has introduced new physics that can in principle be challenged. An unlimited inaccessible substrate with no such consequences remains underdetermined.

**Next challenge · E6.** Permit a genuine exchange interaction between internal standards. Require that the same invariant responsible for binding a finite subsystem also predict a signal delay and the lifetime of a record in that subsystem. Use those bound subsystems to compare events without referring to the global dilation. Then check the reversed history and remove the interaction at matched conserved quantities. The crucial result would be a robust joint prediction for material rods, causal reach and a shared memory direction that a mere change of representation cannot explain.

[Reproduction](../REPRODUCING.md) · [Evidence](../evidence/README.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)
