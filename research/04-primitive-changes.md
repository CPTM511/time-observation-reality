# Can one law of possible change give a universe its parts and its arrow?

**Research note 4 · 24 December 2026 · v0.2.0-alpha.4**

[Charter](../paper/charter-v1.md) · [Foundations challenge](https://github.com/CPTM511/time-observation-reality/issues/6) · [Proof checks](../experiments/primitive_changes.py) · [Results](../experiments/primitive_changes.json) · [Assessment](../STATUS.md)

**Conjecture.** Before assigning locations or dates, specify how sensitive every possible observable is to elementary change. Use this one response law to set the relative cost of every physical transformation. Its symmetries might reveal the parts of the universe. Its shortest paths might supply time. The spread of readable records might then orient those paths and identify internal observers.

**Verdict.** The proposal succeeds in part and fails as a complete theory. In a finite class the response determines the elementary directions, a weighted graph, how many successive interactions are needed to convey influence, and, with a testable assumption about joint resources, the least cost of writing records. It fails to select an actual evolution or orient it. Even after supplying an initially blank memory bank, the individual records can change in opposite directions. An independent ion experiment also challenges a particular rule for eliminating coherent alternatives. The presence and unity of subjective experience remain undetermined.

![Three memories become more accurate and a fourth less accurate while total correlation increases.](../figures/record-directions.svg)

*Analytic example from Section 5. All four devices start blank. The curves measure the ability to recover one bit. The same readout accuracy hides opposite rates of change.*

## 1. What is given and what would refute it?

[Note 3](03-whole-state.md) added a list of allowed variations to a state. Closing that list under all compositions could wipe out the original division into parts. The unresolved question was how to distinguish direct changes from changes that need several operations without first choosing a spatial decomposition.

**Proposal Q (E6).** Assume the finite matrix algebra of quantum observables, its product, the usual rules for states and probabilities, and a dimensionless nonnegative quadratic response $Q(A)$ on Hermitian matrices. It measures the summed squared infinitesimal sensitivity of $A$. Its input has no site labels, reference state, time orientation or prescribed history. The response is a substantive physical input. A theory of why nature selects that response is still needed.

We test three successively stronger claims.

1. **Structure.** After all site labels and local axes have been hidden, the response should still pick out elementary variation and interacting regions. A physically different split giving the same response defeats uniqueness.
2. **Duration.** The response that fixes single directions should predict the joint cost of making several independent copies of one classical bit. A different optimum under matched constraints defeats the proposed cost law.
3. **Direction and experience.** The law should distinguish recording from unrecording and identify which collections of records belong to one subject. If the same law supports opposite record directions, a further principle must enter. If identical readable records admit different global states, assigning one experienced outcome requires additional argument.

The main rival gives the sites, dynamics, initial conditions and resource restrictions separately. It can imitate any one of our constructions. The test is whether one independently calibrated rule constrains all the others.

## 2. Recovering the elementary directions

### 2.1 Inverting an untimed response (E2)

Write $d$ for Hilbert-space dimension and use $\langle A,B\rangle=\mathrm{tr}(A^\dagger B)/d$. Polarize $Q$ to obtain the self-adjoint map $\mathcal R$ with $Q(A)=\langle A,\mathcal R(A)\rangle$. Extend the map complex linearly. Require that for some traceless orthonormal Hermitian $F_a$ and positive $\lambda_a$,

$$
\mathcal R(A)=\frac14\sum_a \lambda_a[F_a,[F_a,A]],
\qquad Q(A)=\frac14\sum_a\lambda_a\|[F_a,A]\|_2^2 .
$$

The norm uses the normalized trace. The formula describes how much conjugating an observable can change it. It is a constraint on $Q$. For instance, a form positive on the identity fails. The expression is also a familiar double commutator in open-system physics. We use it as a static response, without postulating irreversible evolution by this map.

Define $|\Omega\rangle=d^{-1/2}\sum_i|ii\rangle$, $|F\rangle\rangle=(F\otimes I)|\Omega\rangle$, $\Pi=I-|\Omega\rangle\langle\Omega|$ and $J=(\mathcal R\otimes\mathrm{id})(|\Omega\rangle\langle\Omega|)$. Then

$$
\boxed{\Gamma=-2\Pi J\Pi=\sum_a\lambda_a |F_a\rangle\rangle\langle\langle F_a|.}
$$

To see this, expand each double commutator. Left or right multiplication by $F_a^2$ leaves an $\Omega$ on one side of the corresponding outer product, killed by projection. The middle term gives $-2|F_a\rangle\rangle\langle\langle F_a|$ before the factor $1/4$. This is a projected Choi construction [U106](../evidence/sources/U.md#u106). Check positivity, the existence of a Hermitian eigenbasis and reconstruction of the full map. Projection alone could discard extra terms.

Thus the response fixes a **space** of direct generators $\mathcal P=\mathrm{range}\,\Gamma$ on the real Hermitian subspace and their weights. Within a degenerate eigenspace there is no unique list of elementary axes. An overall rescaling of $Q$ rescales all lengths below. All physical basis changes act on the response as well as on the observables.

**What would be calibrated?** For a probe $A\mapsto e^{itB}Ae^{-itB}$, the negative second derivative at zero is $[B,[B,A]]$. Averaging these curvatures over separately applied, normalized perturbations with stated weights gives $4\mathcal R$. The probe parameter $t$ here labels displacement, not laboratory time. An empirical application would need a physically justified ensemble, a calibration of amplitudes and enough probes to determine the full quadratic form. Those requirements might already encode spatial structure. A change of coordinates alone never provides that input.

### What if the bare Hilbert space chooses the rule?

Suppose there is no extra input at all, so every unitary conjugation must preserve $Q$. By the inversion formula it preserves $\Gamma$. Every nonzero eigenspace of $\Gamma$ on traceless Hermitian matrices would then be invariant under all conjugations. Take any nonzero element in it and diagonalize. Subtract the matrix obtained by exchanging two unequal eigenvalues. Up to scale the difference is a diagonal matrix with entries $1,-1$ and zeros. Permutations give every diagonal difference. Rotating each two-dimensional plane gives the real and imaginary off-diagonal Pauli axes. These span the full traceless space with the diagonal differences.

Consequently $\Gamma$ is either zero or a positive scalar on the entire traceless space. In the former case nothing moves. In the latter every direction is elementary at the same cost per unit of normalized Hilbert–Schmidt norm. A law extracting a **proper** elementary space must explain a symmetry distinction, for example through a state, a constraint or a symmetry-breaking selection rule. Covariance under a basis change is compatible with such a distinction. Invariance of one fixed, featureless input under every basis change is much stronger.

### 2.2 A law of composition (E6), and what it implies (E2)

The proposed physical postulate gives the following length to an admissible path. Use any increasing path label $u$, with $dU/du=-iK(u)U$ and $K(u)\in\mathcal P$. Overall scalar phases are ignored.

$$
L=\int \sqrt{\langle K,\Gamma^+K\rangle}\,du
=\int\sqrt{\sum_a k_a(u)^2/\lambda_a}\,du,
\qquad K=\sum_a k_a F_a .
$$

Here $\Gamma^+$ is the inverse on its range. Outside the range direct motion is forbidden. This restriction is essential since the pseudoinverse by itself assigns zero there. Piecewise continuous controls and concatenation are allowed. The quadratic sharing of resources between simultaneous directions is a **new assumption**. Section 4 tests its effect. Quantum control geometry provides precedents [U107](../evidence/sources/U.md#u107).

Call a traceless direction $B$ elementary if $I-i\epsilon B+o(\epsilon)$ can be reached at length $O(|\epsilon|)$. This is equivalent to $B\in\mathcal P$.

- A straight pulse proves sufficiency.
- In finite dimension $\int\|K\|_{\rm op}\,du\le\sqrt{d\lambda_{\max}}L$. Expanding the ordered product, the terms after the linear one have norm bounded by $e^x-1-x$ with $x=\int\|K\|_{\rm op}\,du$. Projection onto the complement of $\mathcal P$ therefore leaves only $O(L^2)$ to first nonzero order. A target with a nonzero perpendicular component needs at least order $\sqrt{|\epsilon|}$.

Four pulses $e^{-itA}e^{-itB}e^{itA}e^{itB}$ give $I-t^2[A,B]+O(t^3)$. They can realize a bracket direction to leading order at cost $O(\sqrt{|\epsilon|})$ by taking $t=\sqrt{|\epsilon|}$ and choosing the order. Such a direction is derived if it lies outside the direct space. Some directions may be unreachable altogether.

**Scale matters.** An arbitrarily weak direct channel with weight $\delta^2>0$ makes its unit axis elementary under this limiting definition. The direct cost is $|\epsilon|/\delta$. A bracket route of cost $c\sqrt{|\epsilon|}$ may still be cheaper above the crossover $c^2\delta^2$ in its range of validity. Exact rank cannot be inferred from an experimental upper limit on a small eigenvalue.

## 3. When do spatial neighbors emerge? (E2–E4)

**Test class.** Suppose a representation exists by $n$ qubits on a connected simple undirected graph. On each edge $ij$ the nine products of single-site Pauli matrices have common covariance eigenvalue $g_{ij}^2>0$. All other directions have zero weight. The weights can differ across edges. This is a strong model of pair interactions. The representation is used to generate and prove the examples. The reconstruction sees only $\mathcal R$ on a full matrix algebra.

Here a pair operation is elementary, but an isolated rotation can be derived. For example $[X_iX_j,Y_iX_j]=2iZ_i$. The apparent size of an operation depends on how a system is partitioned. The small-cost test can be posed before that choice.

### 3.1 The symmetry algebra locates sites

Compute the traceless Hermitian $X$ for which the linear map $A\mapsto i[X,A]$ commutes with $\Gamma$. These generate the continuous changes of basis preserving the response. For a connected graph with $n\ge4$ this Lie algebra is **exactly** the direct sum of the $n$ local spin algebras.

**Proof.** Local rotations preserve each entire edge space, so they qualify. For the converse expand $X$ in Pauli strings. A qualifying $X$ must send the direct space into itself under the bracket. Take a nonzero string supported on $S$ with $2\le |S|< n$. Connectivity gives an edge crossing from $S$ to its complement. Choose an edge Pauli product with a different axis at the common site. Its commutator with the string is nonzero and supported on $|S|+1$ sites, outside the direct space. For a full-support string choose any edge, matching the axis at one end and differing at the other. The commutator has support $n-1\ge3$. For each fixed test product, multiplication by that product is one-to-one on Pauli strings up to phase, so no other coefficient cancels the offending term. This excludes all nonlocal strings. $\square$

The minimal nonzero ideals of that algebra are the individual triples. Bracketing with one local triple isolates any nonzero component on it and generates the whole triple. The triples plus the identity generate the commuting matrix factors, as in [U103](../evidence/sources/U.md#u103). Site names and axes remain free. This recovers an unordered set of subsystems, without naming a preferred axis at any site.

**A failure at three sites.** In an equally weighted triangle the direct space is all 27 two-site directions. Every full three-site string brackets a two-site string to zero or another two-site string. Its adjoint action is skew and therefore also preserves the orthogonal complement. The symmetry dimension is $9+27=36$ instead of 9. Exponentiating a three-site string generically mixes a single-site observable with a three-site one while preserving the input. This gives inequivalent embedded site choices modulo local rotations and permutations. Treating every input symmetry as gauge leaves no distinguished embedding. Odd Pauli interactions have related algebraic properties [U108](../evidence/sources/U.md#u108).

### 3.2 The same response locates edges

Write $q_S=Q(P_S)$ for a Pauli string on support $S$. An edge meeting $S$ once contributes six anticommuting products. An edge inside $S$ contributes four. Every anticommuting product contributes its weight, hence

$$
q_S=6\sum_{ij\ {\rm crossing}\ S}g_{ij}^2+4\sum_{ij\ {\rm inside}\ S}g_{ij}^2,
\qquad
\boxed{g_{ij}^2=\frac{q_i+q_j-q_{ij}}8} .
$$

The shorthand $q_{ij}$ means response of a two-site product. A negative recovered weight or a mismatch on larger supports defeats this model. A full check must also exclude unexplained off-diagonal terms. For example, on any recovered triple $q_{ijk}=q_{ij}+q_{ik}+q_{jk}-q_i-q_j-q_k$.

In the [replay](../experiments/primitive_changes.py) a random complex basis change hides the sites. A weighted star, a path and a complete graph on four sites each give 12 symmetry directions. The recovered weights agree up to permutation. The triangle gives 36. Three favorable cases and one adverse case were chosen for their different structures. They are synthetic consistency checks, with no claim about the frequency of such responses in nature.

### 3.3 Causal capacity and its limit

The shortest graph distance from $i$ to $j$ equals the smallest number of nested brackets with direct generators needed for an observable at $i$ to fail to commute with some observable at $j$. Each nonzero bracket can extend support by at most one adjacent site. Conversely along a shortest path, choose each new edge product to anticommute at the current end and introduce a nonidentity factor at the next. The final string fails to commute with a suitable terminal probe.

This gives an unoriented order of possible influence. An expansion in a small path amplitude cannot show a distant response below that order. Its leading coefficient can vanish for a particular history. A discrete distance alone supplies neither a relativistic light cone nor three spatial dimensions. The rank of the direct space is $9|E|$ for edge set $E$. It counts operator directions, not spatial dimensions.

**A second obstruction.** If a unique traceless Hamiltonian were assigned covariantly by this $Q$ alone, every independent local rotation preserving $Q$ would have to preserve it. The only matrices commuting with all those rotations are scalars, as is seen by expanding in Pauli strings. The traceless choice is zero. The same symmetry that locates the sites prevents a unique nontrivial autonomous generator. A chosen state, a probability law on histories, or symmetry breaking could help. Each adds a premise. This complements the stationary-state obstruction in [note 3](03-whole-state.md).

## 4. A quantitative bridge from geometry to information

**E2 · Minimum length of redundant recording.** Use a star with a central sign $b=\pm1$ of equal prior probability, encoded by $Z_0$, and $m$ blank leaf qubits. Start the leaves in a product of known pure states independent of $b$. Demand that the central observable be conserved throughout, $[K(u),Z_0]=0$. Use no extra interactions, feedback, preexisting correlations, free pulses or ancillary systems. In this model the allowed generator and path length reduce to

$$
K=Z_0\sum_j h_j\cdot\sigma_j,\qquad
L=\int\sqrt{\sum_j\|h_j\|^2/g_j^2}\,du .
$$

Let $p_j$ be the required success probability for recovering the central sign by an optimal measurement of leaf $j$ alone. The two conditional pure states have trace distance $D_j=\sqrt{1-|\langle\psi_{j+}|\psi_{j-}\rangle|^2}$ and optimal success $(1+D_j)/2$ by binary quantum discrimination. For $1/2\le p_j\le1$,

$$
\boxed{L_{\min}=\frac12\sqrt{\sum_j\frac{\arcsin^2(2p_j-1)}{g_j^2}}.}
$$

**Proof.** Conditional on $b$, leaf $j$ rotates under $b h_j\cdot\sigma_j$. Its speed in the pure-state angle $\arccos|\langle\psi|\phi\rangle|$ is the generator's standard deviation, at most $\|h_j\|$. Equivalently, half the Bloch-sphere angular speed is at most $\|h_j\|$. The two states start together. Their final separation is at most twice the integrated speed bound. Therefore $2\int\|h_j\|du\ge\arcsin(2p_j-1)$. The triangle inequality for the integral of the vector with components $\|h_j\|/g_j$ yields the lower bound. For equality take each blank along $+Z$ in its own axes, use constant $X_j$ rotations with integrated strength $\arcsin(2p_j-1)/2$ over a common unit interval, and stop at the first target. Every bound is tight. $\square$

This is the cost of copying one classical sign into separately readable carriers. It is not a cloning protocol for unknown quantum states. For perfect copies the single and pair responses predict $L_{\min}=(\pi/4)\sqrt{\sum_j 1/g_j^2}$. At gains $1,1/2,1/3$ the length is **2.9386908396**. A maximally mixed blank stays mixed under both conditional rotations and carries no bit. Accessible variation by itself cannot supply prepared memory.

### A test the theory can lose (E5)

Two rivals can have the same single-axis calibration and the same response to probes applied separately. Replace the Euclidean norm on simultaneous leaf efforts by their sum or maximum. The same proof works for each of these norms. At equal gains the least cost relative to one perfect copy is

| Simultaneous resource rule | One leaf | Four leaves | $m$ leaves |
|---|---:|---:|---:|
| Sum of efforts | 1 | 4 | $m$ |
| Quadratic sharing, proposal Q | 1 | 2 | $\sqrt m$ |
| Independent per-leaf limits | 1 | 1 | 1 |

To test this physically, calibrate an **independent** budget or a common maximum speed per laboratory second on single axes. Predict the accessible set of simultaneous rates without refitting. Verify the interaction terms, initial states, conservation of the source sign, target error and absence of other channels. A faster feasible protocol below the lower bound would reject the law under those conditions. A slow implementation by itself cannot refute an optimum. If the apparatus enforces a quadratic budget by design, it merely implements the premise. Computing the cost using the proposed formula and treating the result as a measurement would be circular. No such independent calibration is reported here.

## 5. Can the same law pick a time direction?

**E2 · Reversal test.** Length is independent of a monotone path label and unchanged by reversing the path with generator $-K$. Thus an elapsed length can be assigned without an external clock, but the law permits the reverse of every recording. It says nothing about how long a system waits at rest. Identifying this length with relativistic proper time would need additional physics.

A stronger matched comparison keeps even the **generator** fixed. Take $K=Z_0\sum_j k X_j$ with $k>0$ and blanks at $u=0$. Write $v=2ku$. The conditional leaf Bloch vectors and the optimal contrast are

$$
r_{j|b}=(0,-b\sin v,\cos v),\qquad D_j=|\sin v|.
$$

At $v=\pm\pi/4$ the two histories have identical $Q$, identical propagation capabilities, identical one-site density matrices and the same readout accuracy. For increasing $u$ all readouts improve in one case and decline in the other. The two whole states **do** differ. The correlation $\langle Z_0Y_j\rangle=-\sin v$ exposes the missing sign. Supplying that correlation resolves this local ambiguity given a generator and an orientation convention. The example claims no two different futures from the same complete state and deterministic law.

The processes on either side of the blank slice make records as one moves away from it. They do not demonstrate messages from the future. A sustained record is possible if after a perfect write the conditional coupling is kept along the stored $Y$ axis, which preserves its probabilities. That switch is extra control. Uninterrupted $X$ coupling instead produces a recurrence. The reverse path may require special correlations. A typicality claim about large irreversible environments would require a measure on boundaries and perturbations [T21](../evidence/sources/T.md#t21), [T22](../evidence/sources/T.md#t22), [F03](../evidence/sources/F.md#f03).

### A stronger rescue fails even with a common blank boundary

Suppose an initially uncorrelated source and four blank memories are stipulated. Perhaps increasing total correlation then guarantees every memory points the same way. Choose three couplings $k$ and one $2k$, held constant. Use a classical mixture of the two source signs. Measure the total correlation in nats by $\mathcal T=\sum_i S(\rho_i)-S(\rho)$, including the source. The global entropy and source entropy remain $\ln 2$. With $h(p)=-p\ln p-(1-p)\ln(1-p)$ and $f(v)=h((1+\cos v)/2)$,

$$
\mathcal T=3f(v)+f(2v),\qquad f'(v)=\sin v\,\mathrm{artanh}(\cos v).
$$

At $v=\pi/3$ every optimal readout succeeds with probability $(2+\sqrt3)/4\approx0.933013$. Yet

$$
(D'_1,D'_2,D'_3,D'_4)=(1/2,1/2,1/2,-1),\qquad
\mathcal T'=\frac{\sqrt3\ln 3}{4}>0 .
$$

Derivatives here use $v$. Total correlation increases all the way from the blank boundary to this point. Up to $\pi/4$ both terms increase. Between $\pi/4$ and $\pi/3$, the positive term $3f'(v)$ is at least $(3/\sqrt2)\mathrm{artanh}(1/2)$ while the opposing magnitude $2|f'(2v)|$ is at most $2\,\mathrm{artanh}(1/2)$. The sign separation persists on an open interval. It is not an equality artifact.

**What failed?** Growth of total correlation cannot guarantee that every local record improves, even with a common preparation. This is a statement about a reversible information flow. Total correlation is not entropy production. A fading record alone says nothing about a reversal of subjective time or of the thermodynamic arrow.

## 6. Would enough records force a single outcome?

### Coherent and dephased copies (E2–E3)

Start the root in $|{+x}\rangle$ and write perfect copies using the same generator as above. Compare the resulting pure state with the state dephased in the two root branches. The branches are orthogonal at every site. Tracing out **any one site** kills the off-diagonal term. All proper subsystems agree exactly. Nevertheless $X_0\prod_j Z_j$ commutes with each writing term, has initial expectation one, and has expectation zero after branch dephasing. The whole retains an observable distinction that all the individual records miss. Spin-environment models provide a close precedent [U110](../evidence/sources/U.md#u110).

### A retrospective experimental challenge (E1, E2, E4)

To give one strong version of the proposal a chance to fail, suppose **agreement alone** forces immediate, complete loss of coherence at a fixed threshold $p$. For each component of the ensemble just before readout define

$$
P=\rho_{0^N,0^N}+\rho_{1^N,1^N},\qquad C=2|\rho_{0^N,1^N}| .
$$

Fix $0<p<1$. The specific rule is $P\ge p\Rightarrow C=0$ in the tested basis. This is more restrictive than a requirement for irreversible, macroscopic or conscious records. Agreement includes trivial constant outputs. It is a deliberately testable surrogate.

Allow heterogeneous preparations with the same mixture across population and parity settings. Positivity gives $C_i\le P_i$ for each component. For $P_i<p$, $P_i\le p(1-P_i)/(1-p)$. For $P_i\ge p$ the rule sets $C_i=0$. Linearity of populations and convexity of the absolute coherence therefore give the ensemble ceiling

$$
\boxed{C\le \min\!\left(P,\frac{p}{1-p}(1-P)\right)} .
$$

This avoids assuming that the aggregate population is the population of each component. More generally, if a component at or above threshold may retain $C_i\le rP_i$ with $0\le r\le1$, apply the previous argument to the excess over $rP_i$. The resulting inequality is

$$
C\le rP+(1-r)\min\!\left(P,\frac{p}{1-p}(1-P)\right).
$$

[Monz et al., Table I](https://arxiv.org/pdf/1009.6126v2#page=2) give $P=0.960\pm0.004$ and $C=0.929\pm0.008$ for five trapped ions. The latter is inferred from parity oscillations. We chose this column to match one source plus four carriers by size only. Their gate sequence is different. The five-ion state does not test our proposed control geometry. This comparison and the illustrative 90% threshold are retrospective.

| Five-ion comparison | Agreement | Coherence | Maximum coherence if $p=0.90$ and $r=0$ | Required minimum $r$ |
|---|---:|---:|---:|---:|
| Published central values | 0.960 | 0.929 | 0.360 | 0.9483 |
| Both inputs reduced by three reported standard deviations | 0.948 | 0.905 | 0.468 | 0.9104 |

The threshold scan is analytic. The strict rule conflicts with central values for $p<C/(1-P+C)=929/969$ and with the shifted values for $p<905/957$. The shift is a sensitivity check, not a confidence region or significance estimate. It does not cover all setting dependence, calibration bias or state reconstruction errors. We used [four published summary numbers](../experiments/monz_five.json), with no trial-level refit.

Under the stated measurement assumptions, high agreement alone fails as this trigger. The result cannot exclude a collapse process requiring a different basis, persistence, environmental isolation loss, a later time or an additional physical condition. It establishes neither an ontology of branches nor an effect of conscious observation.

## 7. What kind of observer can this law explain?

**A functional proposal and its failure (E2, E6, E7).** Suppose the connected components of possible influence define subjects, and a common growth of readable records defines their present. A connected star has the same response and propagation capacities when its state is maximally mixed. Every unitary leaves the maximally mixed state unchanged. The closed unitary model then yields no distinguishable writing of an externally chosen sign by a unitary acting on that state alone. The prepared star does. Topology cannot even predict this functional difference. The four-memory example also defeats the proposed universal agreement of local record slopes.

A stronger functional conjecture would call a collection one observer only if separate inputs can jointly change a later action in a way unavailable to either part alone. For independent fair binary inputs $x,y$, setting the action to their parity gives each part alone chance success and the joint device perfect success. Two separate agents can reproduce this with a single communicated bit, and a reversible gate can implement it without any model of experience. This is a test of joint access. Even its success cannot count subjects without another constraint.

A narrower candidate would need a physical state, a persistent boundary, a rule for using records to select future actions and a separately testable link to experience. The present model assumes interventions and lacks an internal agent choosing them. One can add either one subject label for the star or a separate label per memory without changing any predicted observation. Until the labels constrain a measurement or follow from independently justified premises, they are unconstrained interpretations. We have not shown that consciousness is reducible, irreducible, absent or necessary.

| Direction | Result for the common foundation | Missing test or input |
|---|---|---|
| Structure and dimensions | Recovers a weighted graph in a restricted class. | Recover a spacetime metric, dimension and gravitational dynamics without inserting them. |
| Time | Reparametrization-invariant length and reversible record paths. | Select an actual history and explain clock calibration, an arrow and cosmological boundary conditions. |
| Measurement | Agreement can coexist with global coherence. | Derive outcome probabilities and the status of a unique event. |
| Conscious experience | Response and connectedness underdetermine even operational writing. | Predict something about experience beyond preparation, access and report. |
| Memory and self | A sharp cost for separate retrieval of a classical sign. | Explain persistent identity through copying, erasure and branching. |
| Observer limits | Proper subsystems can miss a global observable. | Specify which collective operations an internal observer can implement. |
| Causation and agency | A graph distance fixes the earliest possible bracket order. | Derive internal intervention choices and a relativistic propagation limit. |
| Ontology | A single form relates several constraints. | Explain why this form and resource rule should govern nature. |

**Adversarial verdict.** A static response on matrix space contains substantial structure. Nothing here derives that input from a featureless Hilbert space. Metrics related to factorization have precedents [U109](../evidence/sources/U.md#u109). The contribution of this study is a joint test of primitive directions, geometry, recording cost and orientation with explicit counterexamples. Priority is unassessed. The assumed symmetry, finite dimension and access to an exact response limit applicability. The model does not supply relativity, a classical continuum limit or a law of conserved physical energy for externally controlled pulses. Between fixed pulses a time-independent generator is conserved. Independent quantum dynamics on stipulated sites reproduces the examples. Adding Q has yet to earn independent empirical support.

**Next attempt to falsify a broader theory.** Replace a single selected evolution by a probability law on whole histories. Require it to predict the privileged variation spectrum and the frequency of long-lived, mutually consistent records without labelling an initial end. Compare the odds of each history with its reverse, conditioned only on reversal-even observations. If both the prior and the conditioning data respect reversal, the odds are equal by pairing each history with its reverse. A theory must then explain either a physical source of asymmetry or why internal observers orient themselves locally within a symmetric ensemble. A one-sided boundary put in by hand is a rival explanation. Distinguish those accounts before treating observers as a source of time.

## 8. Replay and limits

Run `python experiments/primitive_changes.py` in the pinned [core environment](../REPRODUCING.md). The [replay](../experiments/primitive_changes.json) uses seed 271828. It inverts each scrambled response by projected Choi matrix, solves for the normalizer of the direct subspace, and checks that its entire traceless basis preserves the weighted covariance. If the latter check failed the normalizer alone would overestimate the symmetry. A generic element splits the local triples by their distinct adjoint frequencies as in note 3. All permutations are allowed in comparing the recovered graphs. The code checks larger-support responses and tests the exceptional triangle.

The star calculation directly exponentiates finite matrices, traces the missing sites and estimates the four readout slopes with a centered step of $10^{-5}$ radians. Matrix comparisons use absolute tolerance $10^{-8}$. Numerical rank tests assume exact synthetic input with roundoff and a cutoff of $10^{-9}$. The ion comparison uses rational arithmetic on published rounded numbers. The [plot](../tools/record_figure.py) uses analytic curves, converting nats to bits. The finite constructions reach L8 in the charter. The full physical proposal remains conjectural and has not received independent review.
