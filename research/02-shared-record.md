# Can one past record account for every later observation?

**Research note 2 · 24 December 2026 · v0.2.0-alpha.2**

[Charter](../paper/charter-v1.md) · [Assessment](../STATUS.md) · [Calculation](../experiments/shared_record.py) · [Results](../experiments/shared_record.json) · [Measurement study](https://github.com/CPTM511/time-observation-reality/issues/2) · [Report study](https://github.com/CPTM511/time-observation-reality/issues/4)

A complete history can describe a changing observer. Could an observer carry the relevant part of that history forward as a single classical record? Does the record they report actually cause their answer?

These questions have different answers even **for the same table of observations**. We construct a two-level clock for which every three of four binary observables admit a common classical record. All four together rule out such a record at the specified boundary. Yet an unrestricted static table reproduces every trial, even with adaptive choices. Two ways of generating a later report also agree exactly until we intervene on the memory that supposedly produces it.

This result changes how we assess [H₀](../paper/charter-v1.md). A candidate common foundation needs to specify which information can cross a boundary, how a clock couples to it and what an observer can do with it. A good fit to each part separately provides no guarantee that the same mechanism works throughout.

## 1. Which history is being tested?

**E2 · Finite representation argument.** Consider a finite sequence of controlled actions and recorded outcomes with finite alphabets. Assume a fixed causal order and consistent prefixes. For any fixed sequence of actions, the law of outcomes through step $t$ is independent of later actions. Each action specifies an operation with the same meaning across protocols. A controller may choose it from past records and fresh independent randomness.

From the prefix laws, divide the probability of each extended prefix by that of its predecessor to obtain kernels $K_t(y_t\mid h_{t-1},a_t)$, where $h$ includes all earlier actions and outcomes. Arbitrary kernels suffice on unreachable histories. For each possible node $(t,h,a)$ draw an entry once from its kernel, independently across nodes. Freeze the entire table before the controller acts. At the visited node, read the entry. The table distribution is independent of the controller's random seed.

At each step the visited entry is fresh conditional on the past. Multiplying the conditional probabilities reproduces the original law for every fixed or adaptive policy. Conversely, conditioning the records of such a table on each visited prefix produces sequential kernels, with the same policy independence under the stated assumptions. The proof only needs elementary functional representation [U95](../evidence/sources/U.md#u95).

A table can depend on the preparation action, grow exponentially, include the full past and treat a joint spatial operation as one node. It supplies neither a local relativistic model nor a unique coupling between unrealized alternatives. It cannot predict the controller's future choice. We have assumed an order and external interventions. Indefinite causal order, restrictions on possible controllers and the origin of time remain outside the proof. A coherent query on a table of alternatives is a different operation.

**E7 · Interpretation.** This equivalence concerns experimental records in a specified class. A static response table is a mathematical description. It does not establish that an entire universe exists timelessly, or that possibilities become real by conscious selection. To compare physical theories one must restrict what each representation is allowed to use.

## 2. Put a boundary inside a clock

**E3 · Quantum model.** Take a two-level clock with Hamiltonian $\hbar\omega Z/2$, where $X,Y,Z$ denote Pauli matrices and $\omega>0$. At elapsed time $\tau$ the equatorial Bloch vector rotates through $\omega\tau$. Work in the rotating frame with a calibrated independent phase reference. The three phase axes are separated by one third of a cycle,

$$
n_j=(\cos(2\pi j/3),\sin(2\pi j/3),0),\quad
N_j=n_j\cdot\sigma,\quad j=0,1,2 .
$$

These are alternative phase comparisons on identically prepared trials. Energy populations alone carry no tick phase. Absolute time, an arrow of time and an external spacetime metric cannot be inferred from these angles.

1. A trusted source sends one qubit. Its input is drawn from the two eigenstates of each of $Z,N_0,N_1,N_2$. The device receives no source label or preparation-dependent auxiliary system. Start every setting with the same apparatus law.
2. The device issues an early energy flag $a=\pm1$. Mark a boundary immediately afterwards. The classical hypothesis allows an arbitrarily large classical record at this boundary, possibly richer than the flag. No other preparation-dependent resource may reach the answer.
3. Only then draw a uniform independent query $j$. Return a binary answer $b$ to that phase question. A fixed randomized assignment for missing answers is permitted. Dropping trials, requesting another copy or allowing the setting to leak changes the test.

Write $c$ for the mean of the early flag times the source sign on the two equally weighted $Z$ inputs. Write $\eta_j$ for the mean of the late answer times the source sign on the two equally weighted $N_j$ inputs when asked $j$. Let $\eta$ be the average of the three $\eta_j$. These are balanced contrasts. The source labels are available only for scoring. Estimate the conditional means using the planned settings, keeping all outcomes. The adaptive policies in Section 1 are separate checks, outside this randomized scoring rule.

The classical hypothesis requires a **single quantum measurement** of the input with a classical outcome $\lambda$. All answers come from that outcome and the query. Any independent randomness can be sampled in advance, so the record may contain four signs $(a,b_0,b_1,b_2)$. The quantum alternative can keep the remaining qubit until the query arrives. [C.11](../appendix/C/11.md) instead uses two ports and a trusted clock at one end. The trust assumptions here apply to a single input.

## 3. A sharp common-record test

**E2 · Necessary inequality.** Write the effects of the common measurement as

$$
G_\lambda=w_\lambda(I+r_\lambda\cdot\sigma),\qquad
w_\lambda\ge0,\quad \sum_\lambda w_\lambda=1,\quad
\sum_\lambda w_\lambda r_\lambda=0,\quad \|r_\lambda\|\le1 .
$$

This follows from positivity and normalization on a qubit. Grouping records by four signs suffices even for continuous original outputs. On antipodal inputs, taking the signed average cancels all constant terms. Thus

$$
c=\sum_\lambda w_\lambda a_\lambda r_{\lambda,z},\qquad
\eta=\frac13\sum_\lambda w_\lambda r_\lambda\cdot\sum_j b_{\lambda j} n_j .
$$

The axes sum to zero. The inner signed sum is either zero or twice a unit vector up to sign. For all real $u,v$, each record contributes at most its weight times $\sqrt{u^2+v^2}$ to $uc+3v\eta/2$, by orthogonality of the energy and phase directions. Maximizing over unit $(u,v)$ yields

$$
\boxed{c^2+(3\eta/2)^2\le 1.}
$$

The test tolerates unequal contrasts and biased answers. At $u=0.6,v=0.8$ a fixed linear witness is $W=0.6c+1.2\eta\le1$. This form avoids selecting a direction after seeing data.

**E2 and E3 · Construction.** To specify the entire observed table, take the early effects $E_a=(I+acZ)/2$ and operators $K_a=\sqrt{E_a}$. Keep the post-measurement state. After the question measure $(I+bq N_j)/2$ with $0\le q\le1$. Since the diagonal entries of $K_a$ have product $\sqrt{1-c^2}/2$, the joint effects for each observable flag and response are

$$
F_{ajb}=K_a\frac{I+bq N_j}{2}K_a
=\frac{I+acZ+b\eta N_j}{4},\qquad \eta=q\sqrt{1-c^2}.
$$

Each table entry is $\operatorname{tr}(\rho F_{ajb})$ on state $\rho$. A common classical record can attain the bound by measuring the residual system **before** the query as follows.

For a set $J$ of $k$ phase questions, take one representative $s$ of each antipodal pair of sign strings. Put $d_s=\sum_{j\in J}s_j n_j$. With probability $q\|d_s\|/2^{k-1}$ measure along $d_s/\|d_s\|$, receiving sign $t$, and store $b_j=t s_j$. Skip zero vectors. If the weights total less than one, spend the remainder on fair independent signs. The resulting signed observable for question $j$ is $qN_j$, since the average of $s_i s_j$ over antipodal representatives is $\delta_{ij}$. This reproduces every $F_{ajb}$ for the included questions on **all** input states.

For three questions the lengths are $0,2,2,2$. The weights sum to $3q/2$, so $q=2/3$ attains the common bound for every $0\le c<1$. At $c=1$ use fair phase answers. Sign relabeling covers negative contrasts. For two questions the lengths are $1,\sqrt3$, so $q\le\sqrt3-1$ suffices. The planar construction is related to the established trine example [U97](../evidence/sources/U.md#u97).

## 4. Every proper subset can pass

Set $c=3/5$ and $q=7/10$. The late contrast is $\eta=14/25=0.56$. The following comparisons refer to the **same** sequential model. A separate classical explanation is allowed for each subset.

| Observables retained | Classical construction | Result |
|---|---|---|
| Flag and any two questions | Apply the two-question construction after the flag, since $0.70<\sqrt3-1$. | All three subsets reproduce even the joint flag and answer probabilities. |
| Three questions, flag ignored | Summing over the flag leaves visibility $0.56<2/3$. Use the three-question construction directly on the input. | All three phase observables share a parent. |
| Flag and all three questions | The largest common-record contrast is $8/15$. | The target exceeds it by $2/75$. The linear witness is **1.032**. |

All smaller subsets follow by forgetting outputs. The joint probabilities of two **unasked** phase questions are never required. The contradiction concerns whether one measurement before the choice could supply all the observed alternatives. Retaining a qubit through the boundary suffices to produce the table. This is a synthetic prediction, with no claim of an experimental violation.

**Why Section 1 survives.** For a known input label let $p(a)$ and $p(b\mid a,j)$ be the sequential probabilities. A simulator can sample a flag and three answers from $p(a)\prod_j p(b_j\mid a,j)$. This table works even when the choice depends on the flag. It uses a different distribution for each preparation. A physical device given just one qubit needs distributions of the form $\operatorname{tr}(\rho G_\lambda)$ from one fixed measurement. The witness proves that such a device cannot implement the unrestricted simulation here. A leaked source label restores the simulation. This is a precise difference between representing histories and physically accessing them.

## 5. Which part of the history reaches an observer?

**E2 · A second ambiguity survives the first test.** Suppose the answer $b$ is written to a designated memory $M$. A later observer reports a sign $R$ with independent flip probability $p$. Compare two mechanisms.

- The observer reads $M$.
- A separate copy of $b$ supplies the report. The observer ignores $M$.

Both yield the same complete passive law of inputs, flag, query, answer, memory and report, even if every trial is linked. Both give report contrast $(1-2p)\eta$. With $p=0.01$ the report alone together with the flag still gives $W=1.01856$. Even this violation fails to identify which memory caused the report.

Now randomly invert only $M$ after writing and before reading, keeping the answer log and the other path isolated. In the inverted arm the correlation $\mathbb E[bR]$ is $-0.98$ for the memory route and $+0.98$ for the copy. In the unchanged arm both give $+0.98$. This intervention distinguishes these two mechanisms if it is selective, effective and hidden from the reader. A cue announcing inversion, compensatory rewriting or another memory path invalidates that inference. A mixture or partial change calls for a broader model. These are proposed operations on a register. No human intervention was performed or authorized.

The existing [duration and passage study](../paper/README.md#direction-memory-and-experience) measures different variables. Its report pairs cannot be substituted for this clock's outcomes. Even if two independent studies each find a fair binary marginal in a common condition, equality, opposition and independence of the two bits all fit those marginals. A theory of felt passage must predict specified reports on the same trials under independently varied duration and memory access. The present discrimination task establishes no such mapping. A correct phase answer has no stipulated phenomenal content.

## 6. Consequences across the eight directions

| Direction and hypotheses | What changes | What would distinguish the remaining explanations? |
|---|---|---|
| Structure and dimensions · H01, H17 | The construction uses a two-level system in ordinary quantum theory. No extra spatial dimension is required. | Derive an independent propagation or clock effect from a proposed geometry. |
| Origin of time · H02, H04 | A table and a process agree for every allowed policy. Both assume an order. | Derive the order or locate a restriction on histories with a different measurable prediction. |
| Measurement and definiteness · H07, H08 | Classical access at one boundary can fail while all its proper subsets pass. | Test the full witness with calibrated preparations. Outcome uniqueness remains a separate question. |
| Consciousness · H03, H06, H09 | A device alone generates the entire effect. | Specify an independently assessed observer property whose removal changes a held-out prediction beyond reporting noise. |
| Memory and self · H05, H13 | An exact memory copy can hide the actual causal route. | Selectively change access and test the report. A causal route still leaves personal identity open. |
| Limits of observers · H10, H14 | A simulator with source labels has strictly different capabilities from a receiver of one qubit. | Audit access and check predictions across implementations with matched inputs. |
| Causation and agency · H11, H12 | Even adaptive actions can be represented in a frozen table. | Compare feasible interventions under specified resource limits. No signal to the past or verdict on free will follows. |
| Ontology · H15, H16, H18 | Neither an unrestricted table nor successful prediction singles out a unique underlying substance. | Require a physical restriction with a consequence that a rival theory cannot reproduce. |

**E6 · A missing physical link.** In the [clock and geometry proposal](../appendix/H/2.md), one could drive a displayed rate with the flag by setting $f_a(u)=1+a\epsilon\cos u$ and $A_a=f_a^{1/d}$ for $0<\epsilon<1$. A program can display exactly this rate with a fixed metric. The equations in Sections 2–5 never use $A_a$. Deleting that coupling leaves every prediction there unchanged. An independent material clock and a reference insensitive to the display must distinguish these accounts before geometry receives any support.

**Decision for the program.** Keep the unrestricted common foundation open. Reject the inference from separate successful fits to a common accessible record. The next high-value test is whether a proposed physical time signal adds predictive power for a later memory-dependent report once the displayed cue and an independent reference can disagree. First check whether existing public data actually contain the linked variables and interventions. Without those, derive rival predictions and record the missing evidence. A single record of reported duration cannot establish passage, subject identity or why experience exists.

## 7. Checks, failure conditions and prior work

**E4 · Synthetic replay.** Run `python experiments/shared_record.py` from the repository root with NumPy. The [program](../experiments/shared_record.py) verifies positivity, completeness and the joint effects of each construction. It checks the limiting common parent, enumerates all 16 sign assignments for the witness and tests the preparation-aware table on eight states and all nine deterministic query policies per state. Randomized policies are mixtures. The memory comparison uses rational probabilities. The [stored output](../experiments/shared_record.json) rounds numerical results to ten decimal places where needed. No sample of subjects, physical clocks or cosmological observations enters this calculation.

**Limits on a future test.** The gap is small. If a fraction $f$ of trials in every scoring stratum can use leaked labels, the mixture of the classical bound and the algebraic maximum 1.8 allows $W\le1+0.8f$. Four percent leakage can absorb the entire nominal witness gap. This is a sensitivity calculation under matched contamination fractions. Before collecting data, fix the witness, sampling, inclusion rules, source characterization, drift model and simultaneous uncertainty budget. A lower confidence bound must exceed the nuisance-adjusted ceiling. A null result can reflect noise. An excess first challenges the joint assumptions about inputs, the boundary and measurement rules.

**Prior work and scope.** [Li and El Gamal](https://arxiv.org/abs/1701.02827) give a stronger functional representation result. [Carmeli, Heinosaari and Toigo](https://arxiv.org/abs/1804.09693) relate delayed information to compatible measurements. [Andrejic and Kunjwal, Example 6](https://arxiv.org/pdf/2003.00785) give the planar thresholds after an axis relabeling. [Grinko and Uola](https://arxiv.org/abs/2407.07711) treat general binary qubit compatibility. [Mohan, Tavakoli and Brunner](https://arxiv.org/abs/1905.06726) analyze sequential access with quantum instruments. [Imai, Keele and Yamamoto](https://arxiv.org/abs/1011.1079) study assumptions for identifying mediation. Our contribution here is a worked comparison of the same clock statistics across history descriptions, physical access and report mechanisms. We claim no priority for a compatibility criterion or a new law of physics.
