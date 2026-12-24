# What must a universe contain to have an inside?

**Research note 3 · 24 December 2026 · v0.2.0-alpha.3**

[Charter](../paper/charter-v1.md) · [Open challenge](https://github.com/CPTM511/time-observation-reality/issues/6) · [Code](../experiments/whole_state.py) · [Results](../experiments/whole_state.json)

Imagine being given the complete quantum state of a finite universe, with every reference to place, time and observer removed. Can we recover where one physical system ends and another begins? Can one of them write a record in the other?

**Verdict.** A single state can supply a mathematical flow. Under the symmetry and uniqueness requirements below, it cannot also select a finite collection of fixed, mutually communicating regions. Even if we accept several possible descriptions of the regions, two connected chains with the very same abstract state and flow disagree on whether an endpoint can signal to the other. Adding a distinguished family of possible changes can recover the regions in this example. We can also make that recovery fail.

These are conditional results in finite quantum theory. The ambition is to eliminate weak foundations before appealing to cosmology or subjective experience.

## 1. Two conjectures and a rival

**S · The state suffices (E6).** The physical input is a finite complex Hilbert space and one strictly positive density operator $\rho$ of trace one. All changes of basis are descriptive. No tensor factors, spatial coordinates, external time, preferred observer, or control labels are given. The same rule must pick a flow and a unique finite set of persistent subsystems, up to reordering and basis changes within each. The rule must commute with a change of description.

The proposed chain of explanation is ambitious. A flow relates alternatives. Direct influence defines neighbors. Propagating changes create records, redundant records stabilize agreement, and networks that use their own records to condition later actions become candidate observers. An additional conjecture would identify a unified subject with a maximal network of mutually available records. This last step owes us a criterion for mutual availability, a timescale and a test distinguishing one subject from cooperating subjects. We will test an earlier necessity. Can the first two steps support any communication at all?

**V · The state and its possible variations (E6).** The primitive object also includes a distinguished set of nearby states. Their relative directions might define elementary operations before anyone has named a place or a clock. A real theory must specify what privileges these variations.

**D · Independent dynamics (E3).** Take the subsystems, Hamiltonian and preparation as separate inputs. This familiar rival can reproduce every successful finite example below. Unification earns empirical support only if its extra restrictions survive tests outside the construction.

### A test of sufficiency

Let $X$ denote a fully specified candidate world, $O(X)$ the data the proposal keeps, and $F(X)$ a prediction invariant under the allowed relabelings. A deterministic rule $F=f\circ O$ exists precisely when

$$
O(X_1)=O(X_2)\quad\Longrightarrow\quad F(X_1)=F(X_2).
$$

Necessity follows by substitution. For sufficiency, choose any representative for each value in the range of $O$. The condition makes its answer independent of that choice. For stochastic theories use a predicted distribution as the target. Existence alone gives neither a useful algorithm nor a physical law.

This criterion adapts an earlier question about recovering experience from observable reports. Here the target is the capacity to transmit a change. We grant the theory the entire abstract state, far more than a record of the history actually sampled. A counterexample tests whether an input suffices across the proposed class of worlds. A new law that excludes one of the worlds must be judged separately.

## 2. Give the state a flow first

**E2 · Conditional characterization.** Grant a continuous Hermitian generator $K(\rho)$ modulo a scalar, covariant under all unitaries. Assume this rule works in all finite dimensions and independently prepared systems compose in the same time parameter,

$$
K(\rho\otimes\sigma)=K(\rho)\otimes I+I\otimes K(\sigma)
\quad\text{modulo } I .
$$

This composition axiom already grants a concept of independent composition for the purpose of constraining a law. It supplies no particular decomposition of our universe.

Choose the traceless representative. Every unitary that preserves the state must preserve the generator, so it is scalar on each eigenspace. For eigenvalues $p_i,p_j$ append a two-level system with weights proportional to $(p_j,p_i)$. The two product eigenvalues $p_i p_j/(p_i+p_j)$ coincide. Additivity then implies that the generator difference $k_i-k_j$ equals the second ancillary level minus the first. It depends only on $p_i/p_j$. Call this continuous function $g$. Three weights proportional to $(xy,y,1)$ give $g(xy)=g(x)+g(y)$. Applied to $g(e^t)$, additivity fixes rational multiples of its value at one, and continuity extends to real $t$. Thus

$$
K=-\kappa\log\rho\quad\text{modulo } I .
$$

Conversely, this form satisfies both axioms. The zero choice gives no flow. Choose units and orientation so $\kappa=1$ and write $U_s=e^{-isK}$. This is a finite version of a state-dependent modular flow up to sign convention, related to [Connes and Rovelli](../evidence/sources/T.md#t17). The axioms grant a one-parameter unitary law. They do not derive time from nothing.

Both $s$ and $K$ are dimensionless. A conversion to seconds requires a physical calibration. The maximally mixed state gives trivial evolution. A pure global state lies outside the logarithm's domain. Restricting to its one-dimensional support gives no internal dynamics there. A faithful reduced state would require specifying an observable algebra first.

## 3. Why the same rule cannot locate communicating regions

**E2 · Obstruction.** Represent a region by an algebra of observable matrices $\mathcal A_i$. Suppose distinct regions commute at the reference slice and the state selects a unique finite unordered set of these algebras covariantly. Assume a nonempty channel of influence means that for some $i\ne j$, a unitary $V_i$ in region $i$ can alter the later expectation of some observable $B_j$ in region $j$.

Every $U_s$ preserves $\rho$. Covariance therefore makes conjugation by $U_s$ permute the selected algebras. The path of each algebra is continuous as a path of finite-dimensional subspaces. A continuous path in a finite set is constant. Hence $U_s^\dagger B_j U_s$ belongs to $\mathcal A_j$ at every $s$, and

$$
V_i^\dagger U_s^\dagger B_j U_s V_i=U_s^\dagger B_j U_s .
$$

The equality holds in every probe state, even an entangled one. The proposed influence is impossible. The argument works for any continuous flow in the symmetry group of the input. It does not require the logarithm or a nondegenerate spectrum.

**Scope.** What fails is the conjunction of an invariant input, an equivariant unique finite collection of fixed commuting regions and interregional influence under that symmetry flow. A continuous family of spacetime regions, a choice conditional on a physical reference, stochastic symmetry breaking or a whole equivalence class of decompositions changes the premises. A stationary universe may still contain relational correlations. No claim is made against quantum field theory, thermal time in general, or a timeless higher-dimensional whole.

## 4. Can we accept any equally local decomposition?

**E2–E4 · Counterexample.** Use three two-level factors as candidate descriptions. Let $X_i,Y_i,Z_i$ be Pauli matrices on site $i$ and $n_i=(I-Z_i)/2$. For each generator take $\rho=e^{-K}/\mathrm{tr}(e^{-K})$. Ignore additive constants.

$$
\begin{aligned}
K_0 &=2n_1+3n_2+4n_3,\\
K_D &=2n_1+3(I-Z_1 Z_2)/2+4(I-Z_2 Z_3)/2,\\
K_T &=3\sum_i n_i+\frac{1}{2\sqrt{2}}\sum_{i=1}^2(X_iX_{i+1}+Y_iY_{i+1}).
\end{aligned}
$$

All three have the simple spectrum $(0,2,3,4,5,6,7,9)$. The first gives subset sums. The second replaces three bits by the first bit and two successive differences modulo two, a bijection. For the third, total excitation number $N=\sum_i n_i$ is conserved. In the single-excitation basis its matrix is $3I+L$ with $L$ the three-node path adjacency divided by $\sqrt{2}$. The normalized eigenvectors of $L$ are $(1,\pm\sqrt{2},1)/2$ and $(1,0,-1)/\sqrt{2}$ with eigenvalues $\pm1,0$. The one-hole sector gives $6I+L$. The two remaining energies are 0 and 9.

Matching ordered eigenbases therefore identifies each pair $(\rho,K)$ with the very same abstract pair. Pull the site algebras back along those maps. Only the choices of what counts as a site differ. A simultaneous change of basis of **all** objects preserves every prediction.

Both $K_D$ and $K_T$ have just the edges 1–2 and 2–3. Test whether a single operation at one endpoint can affect the other under uninterrupted evolution, with no relay operation. The target is invariant under exchanging the endpoints and changing local bases.

- For $K_D$, the two edge terms commute. In the Heisenberg evolution of any site 3 observable the terms supported only on 1 and 2 cancel. Its support never reaches site 1. The reverse direction also vanishes. Static correlations can still exist.
- For $K_T$, $e^{-i\pi L}$ is minus the endpoint reversal matrix. The one-particle and one-hole sectors each reverse up to a phase. Thus $U_\pi^\dagger n_3 U_\pi=n_1$ on the full space. A bit prepared at site 1 can reach site 3.

Even fixing the connected interaction graph and excluding spectral degeneracy leaves different causal capacities. This disproves sufficiency of the abstract state plus that graph over this class. It leaves open a law favoring one decomposition and generic uniqueness results under stronger restrictions.

**Quantitative check.** Freeze the generator of the reference state while comparing an $X_1$ pulse to no pulse. The pulse can supply energy. Recomputing the generator after every pulse would define a different theory. At $s=\pi$, the change in the probability of finding site 3 excited is zero for the first two models. For the transfer model it equals $1-2\langle n_1\rangle$. Define $x=e^{-2}, y=e^{-3}, z=e^{-4}$. In the one-excitation sector the site 1 weights are $(1,2,1)/4$. In the one-hole sector take the complementary weights for the missing excitation. Including the fully occupied sector gives

$$
\langle n_1\rangle=
\frac{x+2y+z+3xy+2xz+3yz+4xyz}{4(1+x)(1+y)(1+z)} .
$$

Equivalently it is the weighted sum of $x/(1+x),y/(1+y),z/(1+z)$ with weights $(1,2,1)/4$. The predicted difference is **0.8839795608**. This is an exact model comparison up to rounding. It is not an astronomical observation.

## 5. A proposed repair from physically possible variations

**E6 with an E2 reconstruction.** Replace the single input by a reference state and an unlabeled family of alternatives $\rho_a$. Form the real span of their centered log differences,

$$
\mathcal V=\mathrm{span}_{\mathbb R}\{\mathrm{center}(\log\rho-\log\rho_a)\},\qquad
\mathrm{center}(B)=B-I\,\mathrm{tr}(B)/\dim\mathcal H .
$$

Require that the elementary directions close under $i[A,B]$ and split into commuting simple ideals. In the three-site demonstration set $\rho_a\propto\exp[-K-0.2D_a]$, with the nine $D_a$ arbitrary orthogonal mixtures of the nine single-site Pauli axes. No location labels, ordering, time series or response measurements are used for reconstruction. This choice deliberately puts independent variation into the inputs.

1. Centering recovers $0.2D_a$ exactly, including when $D_a$ and $K$ fail to commute. The span is three copies of the spin Lie algebra. Its minimal nonzero ideals are exactly the three local triples. If an ideal has a component on a site, bracketing with that site's triple isolates a nonzero component, and further brackets generate the triple. This proves uniqueness up to permutation here.
2. Each triple together with the identity generates a full two-by-two matrix algebra. The three algebras commute and their products span the 64-dimensional matrix space. This is the setting of [observable-induced subsystems](../evidence/sources/U.md#u103). The variation family now supplies the structure missing in Section 3.
3. Join sites $i,j$ when $[[K,A_i],B_j]\ne0$ for some local operators. For these pair Hamiltonians only the edge coupling contributes. Each nonzero coupling has Pauli axes that give a nonzero double commutator. This recovers the interaction graph. It still leaves the long-range transfer test to be computed.

### A prediction insensitive to hidden axis names

For orthonormal traceless endpoint triples $A_a,B_b$ with normalized trace inner product, form

$$
M_{ba}(s)=\tfrac18\operatorname{tr}(U_s^\dagger B_b U_s A_a).
$$

This maps a small endpoint polarization on a maximally mixed probe to the other endpoint's polarization. Rotating either triple only multiplies $M$ by orthogonal matrices. At $\pi$ the singular values are $(0,0,0)$ for the diagonal chain and $(1,0,0)$ for the transfer chain. In the latter model the excitation sectors with 0, 1, 2 and 3 excitations acquire reversal phases $(1,1,-1,-1)$. The longitudinal component transfers exactly. For either transverse component the phases for adding one excitation alternate with the number of occupied spectator sites, averaging to zero over the four spectator configurations. This is a transfer of one observable direction under this probe. No claim of perfect transmission of every qubit state in a mixed background follows.

The replay hides the global basis and mixes all nine directions. It diagonalizes the squared adjoint action of one generic variation. On a local triple this acts as a rotation generator before squaring, with a zero axis and a two-dimensional plane of equal singular values. Distinct nonzero local speeds separate the planes. Bracketing their orthonormal basis vectors retrieves the missing axes. Equal speeds require another variation. Twelve synthetic cases reproduce the graph sizes and endpoint spectra. These are consistency checks using generated inputs. The dynamics were built into the construction. No independent experiment has validated this prediction.

### Try to break the repair

**Which changes are elementary?** Add two directions $Z_1Z_2,Z_2Z_3$ and close under brackets. Local rotations give all nine two-site Pauli products per edge. Bracketing overlapping products with different axes at site 2 generates all 27 three-site products. Bracketing these with a matching middle axis and a differing first axis on edge 1–2 produces all nine endpoint products. Together the 9 local, 27 pair and 27 triple directions exhaust the 63 traceless directions. The full algebra is simple. The three minimal ideals disappear under this rule.

Even arbitrarily weak nonzero additions produce that exact closure. Retaining costs, distinguishing elementary from composite operations or preserving the original list could help. Each requires a further physical principle. Inferring a preferred family from already localized laboratories would be circular as an explanation of space.

**Which state sets time?** A second failure affects both proposals. Suppose *every* stationary state of the same apparatus is eligible to set its physical time up to one conversion factor. Compare $e^{-K_T}$ and $e^{-K_T-N}$ after normalization. Both are stationary under $K_T$. Their inferred vacuum-to-one-excitation gaps are $(2,3,4)$ and $(3,4,5)$. One time conversion cannot preserve the outer frequency ratio, which changes from $2$ to $5/3$. This test needs probes connecting number sectors and a phase reference. Number-conserving probes alone miss the extra term. A theory selecting one special cosmic state escapes this objection but must specify that selection independently.

## 6. What survives at the scale of the universe?

| Charter direction | Consequence for the proposed foundation |
|---|---|
| Geometry and higher dimensions | V can recover a graph given structured alternatives. No unique physical dimension, metric, gravity or relativistic light cone follows. |
| Time and its arrow | S supplies a dimensionless flow. The reference state and its entropy are stationary. Records need preparation and an account of asymmetric boundary conditions. |
| Measurement and definiteness | Propagation can write a bit. The Born rule is assumed. Neither a unique realized outcome nor collapse is derived. |
| Consciousness | The transfer spectrum describes accessible changes. No equation yet links these directions to the presence or quality of experience. |
| Memory and self | Reversible transfer allows later retrieval and recurrence. Lasting memory, personal identity and the number of subjects require further criteria. |
| Observer limits | The allowed comparisons matter. Observers restricted to number-conserving probes cannot detect the extra generator in the second test. |
| Causation and agency | A capacity to respond can distinguish worlds even when their abstract stationary state agrees. An operation is assumed available. Free will is unresolved. |
| Ontology | A common algebraic language survives. A common physical mechanism and a unique underlying substance remain unestablished. |

**E1 context and E3 limits.** [Fukuhara et al.](../evidence/sources/U.md#u105) prepared and followed a mobile spin impurity in an optical lattice. Such experiments give an operational meaning to propagation between specified sites. Laboratory addressing provides those sites. The experiment cannot decide how a universe acquires its own divisions. These finite Hamiltonians conserve their generators between pulses. They are nonrelativistic, lack a continuum or classical gravity limit, and do not establish thermodynamic irreversibility. In particular an interaction graph is no substitute for a Lorentzian spacetime.

**Removing the unifying assumption.** Starting with the three Hamiltonians and ordinary quantum mechanics reproduces all endpoint predictions. A reference Gibbs state can always be written for a given finite Hamiltonian. Reversing that formula provides no independent evidence of a cosmic origin. The value of V is a conditional reconstruction and a concrete failure condition. It does not yet beat D.

**Next decisive question.** Can a law independent of prior spacetime select a restricted family of possible variations and an asymmetric boundary condition together? Demand that it predict both the spread of interventions and the orientation of persistent records without fitting either. A rival producing the same propagation with opposite record orientation would defeat that stronger claim. A theory explaining functional records would still need a separate argument about subjective experience.

## 7. Precedents and reproducibility

[Connes and Rovelli](../evidence/sources/T.md#t17) motivate state-dependent time. [Chua](../evidence/sources/T.md#t19) examines circularity. [Cotler, Penington and Ranard](../evidence/sources/U.md#u101) study when locality is generically recoverable from spectra. [Stoica](../evidence/sources/U.md#u102) raises nonuniqueness objections. Literal selection and uniqueness modulo symmetries differ. The special examples here do not settle genericity. [Zanardi, Lidar and Lloyd](../evidence/sources/U.md#u103) derive subsystems from accessible algebras. [Christandl et al.](../evidence/sources/U.md#u104) develop engineered spin transfer. We claim no priority for those mechanisms.

The program's earlier investigations of causal boundaries, unrealized alternatives, distinguishability and cross-person prediction motivated the sufficiency criterion and the singular-value comparison. All arguments used here are given above. No private transcripts, participant records or behavioral estimates enter the proof.

Run `python experiments/whole_state.py` with NumPy and assertions enabled. The seed is 314159. Matrix checks use absolute tolerance $2\times10^{-10}$, with explicit separation thresholds in the [code](../experiments/whole_state.py). The algebra closure is enumerated exactly using Pauli products up to phase. The [output](../experiments/whole_state.json) reports rounded synthetic values. E2 applies to the conditional proofs, E4 to these replay checks, E6 to the proposed physical extension and E7 to ontological interpretation. The finite examples reach the charter's numerical stage L8. The cosmic proposal has no empirical validation or independently established novelty.
