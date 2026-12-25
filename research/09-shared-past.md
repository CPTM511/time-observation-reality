# If all records point one way, can two observers read the same past?

**Research note 9 · 25 December 2026 · v0.2.0-alpha.9**

[Foundations study](https://github.com/CPTM511/time-observation-reality/issues/6) · [Charter](../paper/charter-v1.md) · [Program](../experiments/shared_past.py) · [Results](../experiments/shared_past.json) · [Assessment](../STATUS.md)

**Candidate.** The universe is a set of reversible physical transformations within conserved sectors. The spectrum limits propagation. Interactions within a sector could direct the information about events to one temporal end. If this same mechanism gives separate observers records of the same events, it could help explain why they have a common past.

**Test that can defeat it.** Grant the candidate its strongest endpoint result. Even grant it a spatial division into two readers. Can they each answer the same fair yes-or-no question about an event with high accuracy, using only their respective fragments? Failure would break the proposed link from a single recording direction to shared evidence. It would leave the endpoint result intact.

**Result.** In a fully mixed two-qubit output ensemble with a common input, at least one reader has accuracy at most **75%**. For a specified uniform set of joint rotations and a pure input, the best possible lower of their two accuracies is exactly **60.3078%** to four decimal places. The full output has two bits of quantum mutual information with the setting in the second example. Access to those two bits as separate, reliable answers does not follow.

A constrained physical system changes the answer. At fixed dynamics and fixed event, one reader can keep 90% accuracy while the second reader changes from 50% to 90% merely by receiving a different carrier. In the latter arrangement both get the same wrong answer together. We derive the constraint that makes this possible and a further obstruction if every elementary operation must preserve it.

![Two readers in a constrained four-carrier system. Changing which carrier reaches the second reader changes accuracy at fixed event, dynamics and endpoint information.](../figures/shared-past.svg)

## 1. What the common structure already assumes

In a separate working model for collisions and radiation, total momentum $P$, additive charges $Q$ and an ordering parameter are supplied. Let $\Sigma_Q(P)$ be the lower edge of the energy spectrum. If distant systems can be combined with arbitrarily small extra energy, the edges are subadditive under addition of both charges and momenta. Adding a stationary charge or its cancelling partner gives

$$
\Sigma_0(P)-\Sigma_{-Q}(0)\le\Sigma_Q(P)\le\Sigma_0(P)+\Sigma_Q(0).
$$

Thus differences between these edges remain bounded at large momentum when both costs are finite. This constrains a common growth rate wherever it exists. A particle need not travel on that edge. Even the functions $\sqrt{1+p^2}$ and $(\sqrt{0.16+p^2}+\sqrt{2.56+p^2})/2$ have the same rest value and limiting slope but different curvatures at zero, 1 and 1.5625. These observations supply no universal spacetime metric.

A lower bound $H-u\cdot P\ge b_Q(u)$ has a second use. Suppose an asymptotically separable radiation band carries no selected charges, its photons have energies at least $\epsilon_0>0$ and speed $c>|u|$, and the remaining degrees of freedom still obey the bound. Then every counted photon contributes at least $\epsilon_0(1-|u|/c)$. Its mean number is bounded by the mean excess over $b_Q(u)$ divided by that cost. The excess for the whole isolated system is conserved. It can constrain radiation at **both** ends. Polarizations of the same momentum can encode different bits at the same energy. This motivates looking inside a degenerate sector.

This argument assumes translations, additive energies and an accessible radiation band. Neither the existence of space nor low initial correlations follow. The following test uses only the finite sector. It gives no special status to the laboratory input as the past.

## 2. Exactly what an endpoint theorem gives · E2

Let $\Pi$ project onto a sector of dimension $d>1$, and write $\tau=\Pi/d$. A classical event label $Y=y$ occurs with probability $p_y>0$. A reversible transformation sends $\rho_y$ to $\sigma_y=U_y\rho_y U_y^\dagger$ inside that sector. The label may include microscopic choices. The probability law is fixed. Define

$$
A=\sum_y p_y\rho_y,\quad B=\sum_y p_y\sigma_y,\quad
\bar h=\sum_y p_y S(\rho_y),\quad C=\log_2d-\bar h,
$$

$$
\chi_-=S(A)-\bar h,\qquad \chi_+=S(B)-\bar h .
$$

Entropies are in bits. These are quantum mutual informations with a classical label, often called Holevo quantities. $C$ is an entropy deficit. A label can have many more than $C$ bits. Individual observers need not extract $C$ bits in one trial.

Here are the two mixing assumptions from the polarization proposal, stated separately.

1. **Complete mixing on average.** For every sector operator $X$, $\sum_y p_y U_yXU_y^\dagger=\operatorname{Tr}(X)\tau$.
2. **Sensitivity in every traceless direction.** For each pair of nonzero traceless Hermitian sector operators $R,T$, at least one $y$ gives $\operatorname{Tr}(T U_y R U_y^\dagger)\ne0$.

With the first assumption, compare the true output at each label to $A_y=U_y A U_y^\dagger$. Averaging the relative entropies gives $\chi_-$. Forgetting the label gives $D(B\Vert\tau)$. The loss is

$$
\Delta=\chi_--D(B\Vert\tau)=\chi_-+\chi_+-C\ge0
$$

by joint convexity. Microscopic unitarity preserves distinguishability before discarding a label. Equality after discarding it is an additional hypothesis.

### Proof of the endpoint implication

Measure in an eigenbasis of $B$, of eigenvalues $\lambda_i$. Let $r(i|y),s(i|y)$ be the resulting probabilities from $\sigma_y,A_y$. Their averages are $\lambda_i$ and $1/d$. The measurement preserves the relative entropy of $B$ and $\tau$. By data processing and the classical chain rule,

$$
\Delta\ge\sum_i\lambda_i D(r(y|i)\Vert s(y|i))
\ge D(p_y\Vert p_y z_y),\qquad
z_y=d\,\operatorname{Tr}(B U_y A U_y^\dagger).
$$

The second step mixes both conditional laws with weights $\lambda_i$. The first mixture is $p_y$ and the second is $p_yz_y$. Zero-weight terms can be omitted. At $\Delta=0$, every $z_y=1$. Therefore $\operatorname{Tr}[(B-\tau) U_y(A-\tau)U_y^\dagger]=0$ for every label. Assumption 2 forces $A=\tau$ or $B=\tau$. Since $\chi_-+\chi_+=C$, one endpoint has zero label information and the other has $C$. At the zero end every conditional state is identical, by positivity and the equality condition of relative entropy. A common input or a common output suffices for equality by assumption 1 and its adjoint. For $C=0$ both ends are empty of label information.

Both orientations are allowed by this argument. It constrains information about $Y$ in the specified sector. It does not require that all parts of the low-information endpoint be uncorrelated with one another.

### A further limitation even for a global reader

Take the orientation with $\chi_-=0$ and common input $\rho$. If assumption 2 holds and $C>0$, a single use cannot reveal **any** nonconstant binary function of $Y$ perfectly, even to a reader of the entire output. Perfect discrimination would put the two classes in orthogonal supports. A nonzero Hermitian operator $T$ connecting the supports has zero expectation on every $\sigma_y$ and zero trace. Taking $R=\rho-\tau$ contradicts assumption 2. For a common output the inverse family obeys the same two tests with the roles exchanged.

## 3. A test with two readers · E2

Specify a fair bit $F=f(Y)$. Readers receive disjoint systems and use fixed local binary measurements. They receive no setting labels, auxiliary correlated reference, forwarded answers or postselected trials. They can know the protocol. Their error probabilities are $e_1,e_2$. They can be wrong together. Conditional independence is never required.

Denote by $a$ the probability that their answers agree, and by $q$ the agreement probability for **these same measurements** in the uniform sector state $\tau$. Write $d_2$ for binary relative entropy in bits. The union bound and measuring just the agreement indicator give

$$
a\ge 1-e_1-e_2,\qquad
d_2(a\Vert q)\le D(B\Vert\tau)=\chi_- -\Delta. \tag{1}
$$

If $1-e_1-e_2>q$, replace $a$ by that lower bound. This is also useful when $\Delta$ is unknown since it is nonnegative. If complete mixing is imperfect, use the reference $\sum_y p_y U_y A U_y^\dagger$ in place of $\tau$. Data processing still bounds the binary divergence by $\chi_-$. The original entropy identity with $\tau$ then need not hold.

**Two qubits.** Take one qubit per observer, with the full tensor product as the sector. Each can optimize separately. For a balanced binary task, the local difference of the two normalized mean states is traceless. If it is nonzero, projection onto its positive eigenvector maximizes success by diagonalizing that difference and keeping positive contributions. If it vanishes, the reader is at chance. Thus whenever both can beat chance, both optimal measurements can be chosen rank one with two outcomes. In $\tau=I/4$ their outcomes are independent and fair. Hence $q=1/2$.

For a common input, $B=\tau$, so $a=1/2$ at these optimal measurements. The sum of accuracies cannot exceed $3/2$. Even with the best choice of the fair question at least one reader is at or below 75%. This bound uses only assumption 1. It would be incorrect to impose $q=1/2$ on arbitrary biased measurements or on an arbitrary constrained sector.

The threshold is sharp for assumption 1 alone. Apply independent uniform single-qubit Pauli operations to $|00\rangle$. In the computational basis the result is two independent fair bits. Let the target equal the common result on agreement and use a fair phase choice from the setting to break a tie. Each reader succeeds with probability $3/4$. The rule for the target is fixed in advance. Pauli operations alone fail assumption 2. An arbitrarily small admixture of the joint group below restores sensitivity and approaches this threshold.

**Approximate case.** For both readers to reach 90% with complete mixing, (1) requires

$$
\chi_- \ge \Delta + 1-h_2(0.2) = \Delta + 0.2780719\ldots
$$

where $h_2$ is binary entropy. This is a necessary cost in input information about the full label. It has no units of energy. Alternatively, at zero input information the reference must itself give at least 80% agreement for the successful measurements. This is a way to identify which premise must change.

## 4. How large is the effect with full joint mixing? · E2 and E4

A unitary two-design matches the first two conjugation moments of a uniformly random unitary. Put $R=\rho-\tau$ and $P=\operatorname{Tr}\rho^2$. For orthogonal traceless observables $T_j$ normalized to $\operatorname{Tr}T_j^2=d$, the random variables $v_j=\operatorname{Tr}(T_j \sigma_Y)$ are orthogonal with equal second moment $(dP-1)/(d^2-1)$. To see this, twirl $R\otimes R$. By the two-copy unitary symmetry its average is a linear combination of the identity and the swap. Its trace is zero and its trace against the swap is $P-1/d$. Solving gives $(P-1/d)(\mathrm{Swap}-I/d)/(d^2-1)$. The same identity yields assumption 2 for nonzero traceless directions.

For a binary observable with eigenvalues in $[-1,1]$, subtracting its normalized trace leaves squared norm at most $d$. The scalar part has zero correlation with a fair target sign $G=(-1)^F$. Centered observables on disjoint tensor factors are orthogonal in the full sector. Applying the sum-of-squares projection inequality to $G$ and the $v_j$ gives

$$
\sum_j(1-2e_j)^2\le \frac{dP-1}{d^2-1}\le\frac1{d+1}. \tag{2}
$$

The single-reader bound permits a measurement of the whole system. The multiple-reader bound requires orthogonality in the actual sector. For two qubits and two local readers the smaller accuracy is at most $(1+1/\sqrt{10})/2$, about 65.81%. We can do better for a specific ensemble.

### Exact optimum for the two-qubit Clifford group

Use the uniform two-qubit Clifford group modulo phase on $|00\rangle$. Each of its 11,520 operations is a distinct label. The question is fixed before each trial, but we optimize it over **all** balanced partitions of the labels. With separate one-qubit measurements, the exact optimum of the smaller success probability is

$$
\boxed{\max_{f,\ \mathrm{readers}}\,\min(p_1,p_2)
=\frac12+\frac{\sqrt{17}}{40}=0.6030776406\ldots .} \tag{3}
$$

**Reduction.** The orbit has 60 pure states, each occurring 192 times. Of these, 36 are products of signed eigenstates of the three Pauli axes. The other 24 have maximally mixed single-qubit marginals. The [integer enumeration](../experiments/shared_past.py) starts from the generators $H,S$ on either qubit and a controlled flip. It represents their conjugations by signed permutations of the 15 traceless Pauli products. An action on this basis fixes a unitary up to scalar phase, and the orbit of the three terms $ZI,IZ,ZZ$ in $4|00\rangle\langle00|-I$ determines the output. The program verifies both moments on the basis, the counts and multiplicities. The second moment check includes all distinct pairs of input axes.

For product axes $i,j$ and independent signs $s,t$, define $a_{ij}=\mathbb E[Gs|i,j]$ and $b_{ij}=\mathbb E[Gt|i,j]$, averaging also over repeated labels. Then $|a_{ij}|+|b_{ij}|\le1$, since the expected absolute value of either $s+t$ or $s-t$ is one. Each of the nine axis pairs weighs $1/15$ in the whole orbit. The 24 other states contribute zero local Bloch vector. The optimal left and right biases $2p_j-1$ are therefore the lengths of the row-sum vector of $a$ and the column-sum vector of $b$, each divided by 15.

Set $x_{ij}=|a_{ij}|$. After the triangle inequality the squared biases times 225 are bounded by

$$
L=\sum_i\left(\sum_j x_{ij}\right)^2,\qquad
R'=\sum_j\left(\sum_i (1-x_{ij})\right)^2 .
$$

**Finite upper certificate.** Maximize $\min(L,R')$ over a unit cube in nine variables. There is an optimum with at most one fractional cell. If two cells are interior, restrict both gradients to those cells. Choose a nonzero direction perpendicular to the first gradient and choose its sign to have nonnegative dot product with the second. If the first vanishes any direction increasing the second weakly works. By convexity both values stay at least as large along this ray up to a face. Repeat until at most one cell remains.

Move that cell to the lower right by permuting rows and columns. For each of the $2^8$ remaining assignments, vary the last cell from zero to one. $L$ increases, $R'$ decreases and their difference is affine because the squared terms cancel. Test the crossing clamped to the interval. The maximum is $153/16$. The program uses exact fractions. The offline verifier separately checks the threshold on the full set of cube edges.

**Attainment.** Use the fractions

$$
x=\begin{pmatrix}1&1&1\\0&0&0\\0&0&3/4\end{pmatrix}.
$$

Within each signed product state assign the target sign $s$ to fraction $x_{ij}$ of its 192 labels and $t$ to the rest. Split each entangled state's labels evenly. This is a deterministic fair function of the setting. The row and complementary column sums are $(3,0,3/4)$ and $(2,2,5/4)$, both of squared length $153/16$. Choosing local spin measurements along those vectors attains (3). Requiring the target to be a function of the output state alone would disallow splitting repeated labels. The upper bound would still hold.

## 5. Can conserved quantities rescue agreement?

### A change of access that does · E2 and E4

Consider four two-state carriers, restricted to one excitation per pair. Encode two logical qubits by the isometry

$$
|a,b\rangle\longmapsto |a,1-a,b,1-b\rangle .
$$

The same encoding applies linearly to superpositions. Each pair has fixed energy if its two carriers have the same excitation gap. The allowed subspace has dimension four. Its uniform state is a product across pairs and is correlated within each pair. We assume arbitrary logical operations on this subspace, which can be extended by identity on the complement. This assumption imposes no realistic gate rates or optical implementation.

Use $|00\rangle$ in logical coordinates. Choose uniform products of Pauli operations with weight $1-\eta$ and the uniform joint Clifford group with weight $\eta$. Both families satisfy assumption 1 and any $\eta>0$ supplies assumption 2. For the full label $\chi_-=0$, $\chi_+=C=2$ and $\Delta=0$ throughout.

Fix one question for both routings. Within each family pair settings $U$ and $X_1U$ where $X_1$ flips the first logical bit. If the first logical computational result is certain, order the pair so that the first setting gives zero. Otherwise fix any order. Draw a pair, then a fair bit $F$ that chooses the setting in the pair. The readers know this rule and have no setting or pair label.

The first carrier reads $F$ exactly on the Pauli branch. On the Clifford branch, 2,304 of 11,520 settings have a definite first computational value. The other settings give a fair readout. The first reader's success is $1-2\eta/5$. The other logical qubit has the same reduced state for both choices of $F$ in each pair of settings. Any measurement of the second logical pair alone therefore gives at most 50%.

At $\eta=1/4$ compare the following allocations of the **same** state.

| Available systems | First reader | Second reader | Joint interpretation |
|---|---:|---:|---|
| Carriers 1 and 3, respectively | 90% | 50% | The second carrier selected here contains no target information. |
| Carriers 1 and 2, respectively, with the second reading inverted | 90% | 90% | They agree on every trial and both fail on 10%. |

The 90% values are for the specified measurements. The two readers in the last row are physically separate. Inside the sector they access the same logical observable. They do not provide independent corroboration of an event. Their agreement probability on $\tau$ already equals one. No contradiction with (1) or (3) arises.

### A single extensive conserved quantity usually buys much less in this model

Consider $N$ even two-state sites with $N/2$ excitations and no further constraint. The uniform sector has $d=\binom N{N/2}$ states. Any two sites have opposite occupations with probability $N/[2(N-1)]$. Every one-site state in this sector is diagonal in occupation after tracing out the other sites, since the corresponding states of the rest have different charges. A best binary decision on a site therefore uses occupation or its inverse, unless it is at chance. At zero input information and complete mixing the smaller success is at most

$$
\frac12+\frac{N}{4(N-1)}.
$$

At 100 sites this is about 75.25%. The aggregate constraint supplies little agreement for any fixed pair. Fixing a charge separately in every pair is a much stronger physical restriction.

### How many readers could share the same evidence?

Let the physical space have dimension $D_0$ before restriction to the sector. Take $r$ disjoint readers in this tensor product. The relative entropy of $B$ from the unrestricted uniform state is

$$
\log_2(D_0/d)+\chi_--\Delta .
$$

Local readout maps the unrestricted uniform state to a product of answer distributions. The relative entropy to this product dominates the total correlation $\sum_i H(X_i)-H(X_1,\ldots,X_r)$ of the actual answers, by subtracting the nonnegative marginal divergences. Conditional subadditivity shows that total correlation is at least $\sum_i I(F:X_i)-H(F)$. The binary error indicator gives $H(F|X_i)\le h_2(e_i)$. Consequently

$$
\boxed{\sum_{i=1}^r [1-h_2(e_i)]\le 1+\log_2(D_0/d)+\chi_- -\Delta .} \tag{4}
$$

At half filling $\log_2(D_0/d)=\tfrac12\log_2 N+O(1)$ by Stirling's formula. With common input the number of disjoint readers at a fixed advantage over chance can then grow at most logarithmically. The statement concerns full mixing of a single sector and one bit. Biasing the ensemble away from uniformity, carrying references into the readers or allowing a different dynamics changes the accounting.

## 6. Can local interactions actually write these records? · E2

A narrow sector alone can make (4) permissive. For instance take the two alternating occupation strings on an even ring. Each neighbour pair has opposite occupancy. In their two-dimensional span, every site can read the same logical bit after correcting the known alternation. A logical flip or identity controlled by a fair label writes to every site at once. Extra uniformly random logical phases make the operation family completely mixing on average. With common pure input this attains (4) at zero error for $r=N$. It lacks the second sensitivity assumption. Moreover, no operator supported on a strict subset of the sites has a nonzero matrix element between the two strings. An exact sector-preserving local circuit cannot perform that logical flip.

There is a quantitative extension which uses only assumption 1 and a common input. Take $r\ge2$ readers with disjoint, fixed, binary projective observables $O_i$ of eigenvalues $\pm1$. Suppose all errors for the same fair sign are at most $e<1/2$. Require each $U_y$ to be composed of $L_y$ gates. Each gate preserves the sector at every step and acts on at most $k<r$ of the reader regions. It may also act on degrees of freedom outside them. Then

$$
\boxed{ k\sqrt{\mathbb E L_y^2}\ \ge\ \frac{r(1-2e)}{4\sqrt e} } \qquad (0<e<1/2). \tag{5}
$$

Perfect agreement with the target is impossible under these conditions for any finite circuit. Gate count here measures individual operations. It does not specify elapsed time, circuit depth or cost in joules.

**Proof.** Work in the sector with normalized norm $\|T\|_{2,\tau}^2=\operatorname{Tr}(\tau T^\dagger T)$. Put $M_i=\Pi O_i\Pi$ and $M=\sum_i M_i/r$. The two readouts disagree with probability at most $2e$ on the mean state $B=\tau$. Compression can only reduce the squared norm, so

$$
\|M_i-M_j\|_{2,\tau}^2\le\operatorname{Tr}[\tau (O_i-O_j)^2]\le8e.
$$

For any gate $W$ there is an untouched reader $j$. Its compressed observable commutes with the gate because the gate preserves the sector. Thus $\|W^\dagger M_i W-M_i\|_{2,\tau}\le 2\|M_i-M_j\|_{2,\tau}$ for every affected reader. The other terms vanish. Averaging over readers and telescoping the conjugations along a circuit gives

$$
\|U_y^\dagger M U_y-M\|_{2,\tau}\le 4\sqrt{2e}\,kL_y/r.
$$

Write $M_0=M-\operatorname{Tr}(\tau M)\Pi$. The mean of the squared left side is exactly $2\|M_0\|_{2,\tau}^2$ by assumption 1 and its adjoint. Meanwhile the fair sign obeys

$$
1-2e\le \mathbb E[G\operatorname{Tr}(\sigma_Y M_0)]
\le \sqrt{\mathbb E\operatorname{Tr}(\sigma_Y M_0^2)}
=\|M_0\|_{2,\tau}.
$$

The squared expectation in each state is bounded by its second moment. Combining proves (5), with a direct contradiction at $e=0$. For 100 readers at 99% accuracy and gates touching at most two reader regions, the root mean square count must be at least 122.5. This is a necessary bound, with no claim that a circuit attains it.

**Ways around the bound.** Independent pairs evade the many-reader premise when one operation touches both of the only two readers. Interactions may leave a chosen sector temporarily. A coherent reference, a work source or an apparatus may expand that sector. Many-body interactions can reach all readers. Most directly, the averaged dynamics need not mix the entire sector. Conflating any of these cases with the theorem would misidentify the source of agreement.

## 7. What survives as a theory of the universe?

**Remove complete mixing.** Start $r$ registers in the same blank state, leave them there for event zero and flip each for event one. This is a reversible conditional operation. Every reader succeeds. For $r>1$ the averaged state occupies only two strings in the full $2^r$ space. It has a deficit of $r-1$ bits relative to the unrestricted uniform state. The input preparation and common control already supply special structure. Reversing the construction exchanges writing and erasure. An independent mechanism selecting low initial correlations would still be needed.

**Close the system.** A controlled unitary $\sum_y |y\rangle\langle y|\otimes U_y$ implements the model on a retained classical label and the carrier sector. Discarding the control reproduces every marginal used above. A reader allowed to inspect the control can learn the question directly. Counting it as part of the universe then removes the assertion that the **whole** initial universe contained no event information. Conservation of a closed system and equality after discarding the label are different requirements. In particular, the result depends on which degrees of freedom are treated as the event, reference, memory and reader.

| Direction | Consequence for the candidate |
|---|---|
| Space and dimension | The same logical dynamics give different predictions when different separated carriers are accessible. A theory must specify the physical subsystem division. A common spectral edge does not supply it. |
| Time | The extremal information condition is invariant under exchanging the ends and inverting the operations. It does not derive succession, duration, a thermodynamic arrow or a preferred past. |
| Quantum observation | A maximal Holevo quantity at one end can coexist with poor access to a shared binary fact. No collapse or unique actual outcome follows. |
| Consciousness | The inequalities apply even to automatic detectors. They give no sufficient condition for experience. |
| Self and memory | Two reliable reports can share the same error and the same physical observable. Their number does not count independent histories or subjects. |
| Observer limits | A single global measurement, separate measurements and access to the setting are different resources. No access to an extra temporal or spatial dimension is needed for the difference. |
| Causation and agency | Swapping which signal a reader receives tests access while keeping the interaction fixed. The controller and feasible interventions are supplied. |
| Ontology | The same observed agreement can come from preparation, a constraint or access to a shared variable. The calculation selects no unique ontology or experienced history. |

**Revised verdict.** The common mathematics relates entropy, symmetry and physical access. The conditional endpoint theorem survives. The claim that its mechanism by itself gives many observers reliable evidence of the same past fails. A constrained sector can help, yet constraints that guarantee common values may also prevent writing them locally. The competing explanation using a prepared, weakly mixed memory survives. A common physical cause of a universal metric, a low-correlation past and conscious experience remains open.

**Next decisive test.** Specify the allowed interactions, the conserved quantities, and the available local measurements independently of the desired records. Include the sources and physical references that make these operations possible. Predict both propagation between regions and the agreement baseline $q$ before selecting successful readers. Compare one conserved total with separately imposed constraints and with a common low-entropy preparation. Check whether many readers continue to work at growing separation when the imposed pairing, the external setting record and the prearranged blanks are removed. A fit that needs all three leaves the explanatory problem where it began.

## 8. Evidence, prior work and reproduction

**Scope.** Sections 2–6 give conditional arguments (E2), standard finite quantum consequences (E3) and finite calculations (E4). The strong common-origin proposal is E6. Ontological extensions are E7. The physical interpretation of the gates, exact symmetries and readout resources would need independent calibration. No observations, human data or real measurements are used. No priority claim or independent peer review is implied.

**Where this sits in the literature.** The starting hypotheses on spectral edges and polarization are restated here from the project's parallel analysis of collisions and radiation. This study extends the endpoint test to what separated observers can read. [Dereziński, Meissner and Napiórkowski](https://arxiv.org/abs/1111.0787) give a spectral precedent. [Hubert and Sebens](https://arxiv.org/abs/2205.14233) discuss a low-entropy boundary explanation of the radiation arrow. The data processing step uses [relative entropy monotonicity](https://arxiv.org/abs/1512.06117). The significance of the equality requirement is related to [quantum recovery](https://arxiv.org/abs/1505.04661).

[Blume-Kohout and Zurek](https://arxiv.org/abs/quant-ph/0505031) already contrasted typical states with states having many records. [Touil, Yan and Zurek](https://arxiv.org/abs/2503.14791) study agreement between readers of fragments. [Zhang and Chen](https://arxiv.org/abs/2611.11446) examine a different mechanism for record growth using a nonthermal reference. The present bounds require the particular mixing and preparation premises above. They do not oppose redundant recording in general.

[Dankert and colleagues](https://arxiv.org/abs/quant-ph/0606161) establish the Clifford two-design property. [Dall'Arno](https://arxiv.org/abs/1409.0341) studies the accessible information of designs. The criterion here optimizes the lower of two binary success rates. [Zanardi, Lidar and Lloyd](https://arxiv.org/abs/quant-ph/0308043) connect subsystem structure to observables. [Casini, Huerta and Rosabal](https://arxiv.org/abs/1312.1183) discuss the obstruction to factorization from constraints in gauge theory. [Girard, Cheng and Cao](https://arxiv.org/abs/2606.06588) connect objectivity to local recoverability. [Moudgalya and Motrunich](https://arxiv.org/abs/2108.10324) analyze operators preserved by each local gate. The constrained carriers here form a finite model with explicit tensor factors. No identification with a specific gauge theory is assumed.

**Offline checks.** Run `python3 experiments/shared_past.py` from the root with assertions enabled. The standard-library program requires no files or random seeds. It generates [the stored JSON](../experiments/shared_past.json) with the signed action and orbit checks, the exact cube certificate, an attaining assignment of the fair bit, the pairing experiment, sector sizes and the two-reader entropy cost. Small matrices use exactly representable integral entries, including imaginary units. Comparisons for the edge test and routing use integers and rational numbers. Only decimal reporting of square roots and logarithms needs rounding. [The verifier](../tools/verify.py) checks a separate certificate and [the replay](../REPRODUCING.md) reruns the program. Internal reproduction does not test whether these assumptions hold in the universe.
