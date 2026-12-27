# Can one encounter create two bodies and a memory in each?

**Research note 29 · 27 December 2026 · v0.2.0-alpha.29**

[Charter](../paper/charter-v1.md) · [Assessment](../STATUS.md) · [Program](../experiments/loop_records.py) · [Results](../experiments/loop_records.json) · [Issue 6](https://github.com/CPTM511/time-observation-reality/issues/6)

**Candidate foundation · E6.** Suppose the universe consists of changing connections between local frames. No frame is the standard for the others. A closed path can hold a fact that survives changes of every local convention. If a single reversible encounter turns one path into two, it could produce two material objects and give each an account of the encounter. A succession of such events might generate both spatial separation and the direction in which a community remembers.

**What would defeat it?** If the unselected law gives the second object no evidence about the indicated event, the strong proposal fails even if both objects react to the event. If protecting the records also protects an equally good account in the other temporal direction, we must look elsewhere for a common arrow. Compare with prior correlations, a replay disconnected from the event, ordinary thermal order and the complete time reverse.

**Result.** One reversible change can produce two disjoint carriers of the same invariant bit. Success requires a constraint on the parent. We prove a general limit on how often a whole common history can occur among systems with independent readings before selection. We then give the material its own reversible mechanism for recovering from damage. It greatly improves the accuracy of reading an eligible record. It leaves the constraint on origin intact. A small amount of correlated damage defeats the repair.

![A neutral loop can split into two independent carriers of a common bit. The chart distinguishes repair of individual errors from a reversal of every route at once.](../figures/loop-records.svg)

[Note 26](26-disjoint-records.md) obtained disjoint records with a prescribed reaction alphabet. [Note 27](27-common-history.md) bounded communication through a separator. [Note 28](28-shared-ancestry.md) found compatible ancestry on a tree but failed to preserve distant information with noisy single paths. Here the carriers are components of a changing graph. There is no assigned recorder or selected first date. We charge for choosing the right contacts, surviving long enough to read them and protecting information in the material. The results concern conditional proofs and synthetic calculations. They are not estimates of how often records form in our universe.

## 1. How much can agreement cost?

### Three meanings of independence

Separate physical supports allow two readings. Statistical independence **given the event** means that knowing one record adds no information about the other once the event is specified. Statistical independence **before selecting events** is a different, stronger condition in the example below. A successful broadcast generally destroys this last property. Treating two separate observers as unconditionally independent merely because they are far apart would invalidate the argument.

### A bound that does not require the loop model · E2

Fix a sampling procedure, a readout time and $k\ge 2$ readers. Let $Y_i$ be their answers in an alphabet of size $D\ge 2$. Include failures in the underlying trial population. One can assign an extra erasure symbol. In this population suppose the answers have a product distribution. On a subset $S$ of probability $\eta>0$, suppose the event $X$ is uniform over the $D$ possibilities. Require, for **each** $x$,

$$
\Pr(Y_1=\cdots=Y_k=x\mid S,X=x)\ge 1-\delta .
$$

The selection rule may even use the answers. Writing $p_i(x)=\Pr(Y_i=x)$ gives

$$
\frac{\eta(1-\delta)}{D}\le \prod_i p_i(x)
\quad\Longrightarrow\quad
\boxed{\eta(1-\delta)\le D^{1-k}}. \tag{1}
$$

Multiply the first inequalities over $x$ and use $\prod_x p_i(x)\le D^{-D}$ by arithmetic and geometric means. A binary history of $m$ fair independent events has $D=2^m$. With two readers and ten bits, perfect common histories occupy at most one trial in 1,024. A single shared bit in ten readers has a ceiling of one trial in 512. The power of $D$ comes from the number of alternatives that must *all* be handled. A constant prediction about a dominant event does not face this test.

**Sharpness and its price.** Let $X$ and $k-1$ masks be independent fair words of $m$ bits. Keep $X$ and add it modulo two to each mask bit by bit. This is a permutation of the inputs. The resulting words are independent before selection. Exactly when all masks were zero the words are identical to $X$. The selection is invariant under a change of $X$ with the masks held fixed. Choosing the masks ahead of time would spend the same $(k-1)m$ bits of preparation relative to the uniform law. This construction supplies its registers. The next section gives a two-body example without blank output registers.

**Allow unequal errors.** In the selected ensemble let $e_i$ be the error of estimating $X$ from answer $i$, replacing an erasure by a word using that reader alone. All logarithms in this paragraph are base two. Write $P$ for the unselected product law on these estimates and $Q$ for the selected law. Since $Q(y)\le P(y)/\eta$, total correlation and the decoding inequality give

$$
\begin{aligned}
\log_2(1/\eta)&\ge D_{\rm KL}(Q\Vert P)
\ge \sum_i H_Q(Y_i)-H_Q(Y_1,\ldots,Y_k)\\
&\ge \sum_i I_Q(X;Y_i)-H_Q(X)\\
&\ge (k-1)\log_2 D-\sum_i [h_2(e_i)+e_i\log_2(D-1)]. \tag{2}
\end{aligned}
$$

The second inequality drops the nonnegative marginal divergences. The third follows by bounding the joint entropy by $H_Q(X)+\sum_i H_Q(Y_i\mid X)$. For the last, encode an error flag and, on error, the correct one of at most $D-1$ other words. Here $h_2$ is binary entropy. No independence conditional on $X$ is needed. See [U286](../evidence/sources/U.md#u286) and [U179](../evidence/sources/U.md#u179) for the ingredients.

**Strongest escape.** A shared physical cause can correlate the unselected readings. If their joint law is at most $C$ times a product law pointwise, the right side of (1) becomes $C D^{1-k}$ and (2) gains $\log_2 C$ on its left. This follows by the same domination arguments. Perfectly correlated fair outputs can have $C=D^{k-1}$ and $\eta=1$. A stable common phase can supply such a bit without identifying a *new* event. Conversely a fresh broadcast can do it as well. Distinguishing those cases requires an intervention. If a search over bodies, dates or decoders is allowed, its outputs need a fresh check of the product premise. One cannot substitute an adaptively chosen pair for a fixed pair in (1).

## 2. A universe of changing connections

### The physical assumptions

Take $n$ equivalent sites. Each points to one successor $\sigma(i)$ and has one predecessor. An outgoing link has a binary sign $a_i$. All additions of signs below are modulo two. Changing the convention at each site by $g_i$ changes the description to

$$
a_i\longmapsto a_i\oplus g_i\oplus g_{\sigma(i)}.
$$

An object's support is one connected cycle. Its invariant bit, or holonomy, is $H(C)=\bigoplus_{i\in C}a_i$. A transported binary frame comes back unchanged for $H=0$ and reversed for $H=1$. On an open arc a sequence of frame changes removes any pattern of signs. On a cycle the same procedure leaves the parity on the last link. Thus the parity is the only sign information on a single bare cycle available without an extra reference. Parallel links will add physical comparisons.

We use a uniform permutation and fair independent link signs in the labelled description. All site labels can be permuted together without changing the predictions. This measure weights descriptions, including the multiplicity of gauge copies. It is a choice. Uniform sampling of distinct unlabelled physical graphs would require a new calculation. The bare law conserves total parity and the mixture includes both values. We assume stationarity, with no low-entropy boundary condition. Stationarity does not establish that a particular universe samples this mixture.

At a contact choose two distinct ordered tails $i,j$ uniformly. A temporary connection has sign $b$ transforming by $g_i\oplus g_j$. Exchange the two outgoing ends and set

$$
\sigma'(i)=\sigma(j),\quad \sigma'(j)=\sigma(i),\qquad
a'_i=a_j\oplus b,\quad a'_j=a_i\oplus b. \tag{3}
$$

Everything else stays put. The same move with the same $b$ undoes it. Substitution verifies covariance under every change of frame. It preserves the uniform law. There is no pre-existing spatial embedding or metric speed. Degree, the opportunity for any pair to meet, and the ordering of proposals are substantial inputs. The one-dimensional form of a long cycle follows from the degree constraint. It tells us nothing yet about three-dimensional space.

For any finite test the sequence of contact choices and their fair signs can be included in the microstate on a circular list, with a reversible shift between entries. Reversing the order and undoing every encounter gives the inverse. No choices need be erased. The independent draws describe a window before reuse. An invariant distribution of such lists supplies randomness, an ordering resource and a contact mechanism. The model has no distinguished sender but has not explained the origin of these resources. With a prescribed choice list the sequence is deterministic. The repeated list also gives a finite cyclic rival to a supply of perpetually new choices.

### A single encounter as a source · E2

If the two tails are on one cycle, the move splits it. Call the old arc from $j$ up to but excluding $i$ the first arc. Its transport closed by the temporary connection is an observable **before** the exchange,

$$
E=b\oplus\bigoplus_{v\ {\rm on\ first\ arc}}a_v .
$$

Let $P$ be the parity of the entire parent. Denote the new cycles through $i,j$ by $A,B$. The two arcs close separately, giving

$$
H(A)=E,\qquad H(B)=E\oplus P. \tag{4}
$$

The ordering identifies the challenge in the analysis. Swapping the marked ends exchanges the candidate event bits. In the successful case they coincide. The event is a relational fact about the contact and an arc. Calling $b$ alone a locally emitted, absolute message would violate the frame symmetry.

* **Change only the contact.** Flipping $b$ flips both answers, even for an odd parent. Holding the other inputs fixed gives a genuine counterfactual response.
* **Sample all splits.** $P$ and $E$ are independent fair bits at fixed geometry. Each combination of output parities has probability $1/4$. The second component alone cannot decode the first closure any better than chance, even with access to all its signs.
* **Require $P=0$.** Both are correct. At fixed resulting geometry and given $E$, the complete output link words are independent uniform words subject to their respective parity constraints. To see this, use the bijection (3) for a fixed $b$. Conditioning fixes one separate parity per word. This claim concerns the two interiors. Sizes, membership, contact times and survival can still be correlated.
* **Make the selection physical.** Permit a split only for an even parent and a merger only for equal incoming parities. The test has the same result on both sides of the move by (4). Otherwise do nothing. This is an involution preserving the same ensemble. Every actual split now has the right bit in both bodies. Reading the entire parent, or having a reliable auxiliary parity available at contact, is an added nonlocal capability. A proper subset missing even one independent sign cannot perform the test. Conditioning the analysis on even parents is cheaper on paper than building this gate.

At fixed splitting geometry the even fraction $1/2$ attains (1) for two readers of one bit. Copies have a source here because we checked the change of the contact. To remove its effect, give both laws a second independent contact sign with the same transformation and route (3) through that second sign in the control. Keep testing the first closure. All passive output statistics, including perfect agreement on even parents, are identical. In the control the two answers together predict the designated bit with probability $1/2$. They no longer respond to its isolated reversal.

### Can a single exact law for the whole universe supply the missing bit?

Impose total parity zero in the bare law. For any proper parent an outside fair sign absorbs the constraint, so the parent is still even with probability $1/2$. A parent covering all sites is certainly even. Its probability is $1/n$, since there are $(n-1)!$ full cycles. Its daughters will be touched by the very next proposal with certainty. Thus this global constraint helps exactly the births that cannot pass the following test of isolation. This is a counterexample to inferring useful local redundancy from a conservation law alone.

## 3. The same motion makes and breaks bodies

**Test · E2.** Start at a proposal chosen in advance. Count a success opportunity when an even parent splits and no further pair touches either daughter until both can be read. Give each an ideal probe which advances one link per subsequent proposal interval. Require $\max(a,c)$ further proposals to miss both, for ordered lengths $a,c$. Both lengths must be at most $L$. We ask for the original supports to stay intact. A technology that follows a moving boundary or reads in parallel faces another test.

The cycle containing the first marked site has uniform size $s=1,\ldots,n$. There are $\binom{n-1}{s-1}(s-1)!(n-s)!=(n-1)!$ permutations at each size. The second mark occupies each of its other positions with probability $1/(n-1)$, before conditioning on a split. Each ordered pair $a,c\ge1$ with $a+c\le n$ therefore occurs with probability $1/[n(n-1)]$. Splitting has probability $1/2$ and an even split has probability $1/4$. The chance per proposal that the latter is also available for both tours is

$$
q_s=\frac{(n-s)(n-s-1)}{n(n-1)},\qquad
G_n(L)=\frac{1}{2n(n-1)}
\sum_{\substack{1\le a,c\le L\\ a+c\le n}}
q_{a+c}^{\max(a,c)}. \tag{5}
$$

The same formula counts even splits without a gate and actual splits with the parity gate. We exclude even a rejected proposal touching a daughter. The quantities count opportunities to read, before asking whether the answers contain errors. A gate that measures the parent slowly would require its own survival calculation.

**Asymptotic scale.** With $a=x\sqrt n$, $c=y\sqrt n$ the summand tends to $\exp[-2(x+y)\max(x,y)]$. Since $q_s\le e^{-2s/n}$, the summand is at most $e^{-s^2/n}$. Summing over the at most $s-1$ pairs at each $s$ controls the tails of the rescaled sums. Thus

$$
\begin{aligned}
\lim_{n\to\infty} nG_n(n)
&=\frac12\int_0^\infty\int_0^\infty e^{-2(x+y)\max(x,y)}\,dy\,dx\\
&=\int_0^\infty \frac{e^{-2x^2}-e^{-4x^2}}{2x}\,dx
=\frac{\ln 2}{4}. \tag{6}
\end{aligned}
$$

For the last equality integrate $x e^{-t x^2}/2$ over $2\le t\le4$ and then over $x$. For fixed $L$, $G_n(L)\sim L^2/(2n^2)$. For $L=\lfloor z\sqrt n\rfloor$ the first integral has both upper limits $z$. A nonvanishing fraction of all eligible long tours requires a reading range of order $\sqrt n$.

At $n=10^6$ the unlimited value is about $1.729\times10^{-7}$ per proposal, even though one in four proposals creates a correct pair at birth. Limiting each tour to 1,000 links gives $1.617\times10^{-7}$. There are $n$ proposal opportunities in $n$ intervals. A vanishing probability **per contact** is compatible with a finite expected count on that longer scale. It gives no universal waiting time without the proposal rate and dependence structure.

**Change the clock.** With a fixed speed $v>0$ replace the exponent by $\lceil\max(a,c)/v\rceil$. The limiting coefficient in (6) becomes $v\ln(2)/4$ by rescaling both coordinates. Reading every link instantly at birth gives $1/4$ without the delay. These different laws expose the assumption about how comparisons compete with structural changes.

## 4. Can the material repair itself?

### Why one path fails

A single unknown physical reversal of one sign changes the record. A detector confined to a proper open subset of a bare loop has no frame-independent syndrome for that error. Even the whole bare loop, without a reference for its former sign, sees another allowed word. Give each link one independent chance $p/2$ of flipping per interval. An ideal probe reading one distinct link at each time $s=1,\dots,L$ has probability

$$
A_L^{\rm bare}=\frac{1+(1-p)^{L(L+1)/2}}{2}
$$

of recovering the birth bit. Each sampled link contributes its independent sign correlation $(1-p)^s$. A reversible implementation uses a fair activation switch and a thermal bit of prevalence $p$ as controls that remain unchanged. This matches the probability of an uphill attempt on a clean bundle below **per elementary attempt**. It does not give a bare link the extra physical material or the $r$ attempts of a bundle.

### A distinct proposal with redundant routes · E2

Replace each link by an odd number $r=2h+1$ of parallel routes. All transform with the same two endpoint frames. In (3) move a bundle as a unit, adding the same contact sign to each route. Its majority transforms like the bare sign. Differences within the bundle are invariant. Assign energy $\Delta d$ to a bundle with $d$ routes in the minority. The two majority values have equal energy. This interaction can compare all routes on one link. It is additional physics, including an increasing number of jointly compared variables when $r$ grows.

Take the stationary Gibbs distribution with independent bundles at fixed wiring. Let $p=1/(1+e^{\beta\Delta})$, $0<p\le 1/2$. The majority is fair and independent of the minority count, whose distribution is

$$
\rho_d=\frac{\binom rd p^d(1-p)^{r-d}}{\sum_{j=0}^h\binom rj p^j(1-p)^{r-j}},
\qquad 0\le d\le h. \tag{7}
$$

The contact exchanges whole bundles and preserves energy. All birth statements still apply to their majorities. In particular, alignment among parallel routes creates **no bias** toward an even parent.

Between consecutive contacts, give each bundle $r$ elementary attempts. Each is idle with probability $1/2$. Otherwise pick a route uniformly and propose to flip it. Include a fresh two-level cell of energy $\Delta z$, with $\Pr(z=1)=p$. If the minority count would be $d'$, perform the flip and set $z'=z+d-d'$ exactly when $z'\in\{0,1\}$. Otherwise keep both. This microstep is an energy-preserving involution including the cell. The same chosen route undoes an accepted step. A defect can disappear by exciting the cell. The reverse creates a defect. No outside estimator detects and corrects a preferred word.

The combined model has a time-independent equilibrium distribution. We assume a sequence of available thermal cells, indices and switches, independent before use. Over $T$ intervals the direct construction allocates $nrT$ cell positions, including idle attempts, and stores their outgoing states. It neither refreshes a finite bath forever nor supplies an autonomous source of probe motion. The bare law uses only (3). A claim that the bare law itself has produced matter with this energy function would be false.

### Exact reading probability

Write $T$ for a signed transition matrix on minority counts. Count paths with one change of majority with a minus sign. The ordinary downward, upward and majority-crossing probabilities in one attempt are

$$
l_d=\frac{d(1-p)}{2r},\qquad
u_d=\frac{(r-d)p}{2r}\mathbf1_{d<h},\qquad
w_d=\frac{r-d}{2r}\mathbf1_{d=h}.
$$

The nonzero bands of $T$ are $l_d,1-l_d-u_d-2w_d,u_d$ in columns $d-1,d,d+1$, omitting out-of-range columns. The middle entry includes both unchanged trials and the negative term for a crossing at fixed $d=h$. With column vector $\mathbf1$ of ones, define

$$
C_s=\rho^{\mathsf T} T^{rs}\mathbf1,\qquad
A_L=\frac{1+\prod_{s=1}^L C_s}{2}. \tag{8}
$$

The first expression is the autocorrelation of a bundle majority after $s$ intervals. Conditioning on the birth parities affects the starting majorities, but neither the independent minority counts nor the subsequent distribution of errors relative to those majorities. Multiplying one contribution for each distinct sampled link proves the second expression. The probe transports a comparison round the loop, keeping the same local conventions across the tour. We grant it an accurate accumulator and a way to recognize its return. The model does not build that reader.

All entries of $T$ are nonnegative and the row sums are at most one. Thus $C_s$ decreases weakly. At fixed $r$ and $p>0$ every state can reach the last row where there is strict loss, so a power has maximum row sum below one. Any fixed bundle eventually loses the event. Conditional on the two lengths, an even birth and structural survival, errors in the two readings are independent and both are right with probability $A_a A_c$. The 99% requirement below applies **separately** to each. It guarantees at least 98.01% joint accuracy on those trials.

### How much additional structure suffices?

The equilibrium probability of changing majority in one attempted step is $f_r=\rho_h(h+1)/(2r)$. If there is no crossing before the relevant sample of any link, the tour is correct. A union bound gives

$$
1-A_L\le r f_r\,\frac{L(L+1)}2. \tag{9}
$$

For fixed $0<p<1/2$ the denominator of (7) is at least $1/2$ by comparison to a fair binomial. Using $\binom rh\le 2^r$ gives $f_r\le K_p[2\sqrt{p(1-p)}]^r$ for a finite constant depending only on $p$. Hence for $L$ proportional to $\sqrt n$, an odd width at least $(1+\epsilon)\ln n/|\ln(2\sqrt{p(1-p)})|$ suffices for vanishing error as $n$ grows, for every fixed $\epsilon>0$. This is a sufficient scaling. It gives no lower bound on the optimal architecture.

With a fixed finite width, a fixed positive accuracy margin above chance limits $L$ to a constant, reducing usable opportunities to order $n^{-2}$ if at least one length qualifies. With the added logarithmic width the same criterion admits order $n^{-1}$ in (5). This change in scaling is the strongest positive result of the repair model. It still leaves the birth and isolation requirements.

### Defeat the repair

Independently for each bundle and interval, reverse **every** route together with probability $u$ after thermal updates. This reversible operation costs zero in the assumed energy. It leaves every internal comparison unchanged. With $0\le u\le1/2$, (8) changes to

$$
2A_L(u)-1=(2A_L(0)-1)(1-2u)^{L(L+1)/2}. \tag{10}
$$

A fixed positive $u$ now limits the tour even with arbitrarily many parallel routes. A local majority cannot diagnose a reversal of the very convention that all routes share relative to the next site. The shock physically changes one bundle. A gauge change at a site would affect all incident links and leave the loop parity unchanged. Its whole-loop effect is measurable.

**Numerical comparison · E4.** Fix $n=10^6$. The final column counts even births per billion proposals in expectation, requiring both tours to stay intact and each to achieve at least 99% accuracy, with a cap of 1,000 links. For a qualifying length use (5). This column does not count actual joint successes. Accuracies are rounded and the last column is truncated from the [saved calculations](../experiments/loop_records.json).

| Routes | $p$ | $u$ | Accuracy at 1,000 | Largest qualifying length up to 1,000 | Opportunities per billion |
|---:|---:|---:|---:|---:|---:|
| 15 | 0.10 | 0 | 50.000% | 7 | 0.024 |
| 27 | 0.10 | 0 | 71.412% | 153 | 11.299 |
| 33 | 0.10 | 0 | 97.831% | 674 | 124.795 |
| 39 | 0.10 | 0 | 99.887% | 1,000 | 161.671 |
| 45 | 0.10 | 0 | 99.994% | 1,000 | 161.671 |
| 45 | 0.25 | 0 | 50.000% | 4 | 0.007 |
| 45 | 0.50 | 0 | 50.000% | 0 | 0 |
| 45 | 0.10 | 0.001 | 50.000% | 4 | 0.007 |

At $r=39$ even the conservative (9) certifies 1,000 links. Removing the energy preference at $p=1/2$ while keeping all 45 routes removes the benefit. The bare comparison at $p=0.1$ gives 95% for one link. Extending the number of routes cannot beat the bound $[1+0.998^{L(L+1)/2}]/2$ in the last row. Quoted decimal floors in the last column discard less than 0.001 opportunities per billion. In particular 0.007 is a lower truncation, not a claim of that exact frequency.

## 5. What can point to a shared past?

**Exact reverse · E2.** The stationary weight of each microscopic history is the weight of its reverse with the inverse operations in reverse order. For a contact this follows by counting both sides of (3) with identical proposal weights. For a thermal change the product of the Gibbs weights of bundle and cell is unchanged by the energy exchange. The switches, route indices and ordered pairs have the same probabilities in reverse order. Comparing histories requires reversing the full order of substeps, including the location of the contact within the observation window. A clock that always declares the contact first could otherwise provide the answer.

An even split followed by two untouched tours maps to the same two tours leading to a merger of equal parities. A comparison at distance $s$ from the contact is paired with the same comparison at distance $s$ on the other side in the reversed experiment. The two components are equally good traces of a past closure and indicators of a future closure **in the matched ensembles**. For a present interior snapshot at the paired cut, reverse-even data have identical conditional distributions in the two experiments. With equal prior odds their best success probability for picking the temporal orientation is $1/2$. A probe log with a known initialization date or an unreflected time stamp is outside this observation class.

An observer told which operation was a birth can of course order events relative to it. A locally chosen direction could also be shared in some histories of a symmetric law. Equal reversed weights alone do not forbid such domains. The model fails to supply an internal distinction between the matched accounts, or a reason to align many such choices across separate encounters. It also supplies no guarantee that two successful copies will ever meet to compare results.

**A quantum check · E2.** A permutation of the complete labelled microstates acts unitarily on their orthogonal basis states when the cells and schedule are retained. On two orthogonal eligible input alternatives the live operation can put their distinguishing labels in disjoint components. For a superposition $\alpha|x_0\rangle+\beta|x_1\rangle$, linearity gives $\alpha|y_0\rangle+\beta|y_1\rangle$. Each alternative has a different parity in each component. Tracing out the second therefore removes the off-diagonal term for the first. A product of two arbitrary copies of the input superposition would contain cross-label terms absent from this expression. The argument assumes a basis and a quantum state rule. It neither derives the Born probabilities nor selects a single outcome. The passive classical tests above could all be reproduced with a diagonal mixture. Inferring a quantum origin from them would be unjustified.

**Strongest rival.** Ordinary collective order in two pieces of matter, a common inherited reference and a reversible list of scheduled encounters reproduce persistence and passive agreement. The control in Section 2 gives the same entire passive evolution of the material if one exchanges the roles of the two independent contact lists throughout. It disagrees about which list carries the tested fact. No account here explains why a specified list is the right one from the records alone. More broadly, an ordinary broadcast can violate the product premise of (1), and a driven apparatus can break the time symmetry of Section 5. Those are serious alternatives with physical resources to explain.

## 6. How to check and challenge the calculation

**Prior work.** Splitting and merging permutation cycles has an established theory [U283](../evidence/sources/U.md#u283). Signed cycle parity and signed transpositions are standard [U284](../evidence/sources/U.md#u284). Gauge invariance of closed products [U285](../evidence/sources/U.md#u285), total correlation [U286](../evidence/sources/U.md#u286), reversible spin updates with local energy storage [U287](../evidence/sources/U.md#u287), quantum codes [U288](../evidence/sources/U.md#u288) and collective magnetic order [U289](../evidence/sources/U.md#u289) have different established settings. The energy in (7) is linear in the minority count. Using a Curie–Weiss transition time or a surface-code threshold in (8) would give the wrong physical model. The selection test, the contact intervention and the combination of access and repair are derived here. No priority claim is made.

**Reproduction · E4.** Run `python experiments/loop_records.py` and compare the output to [the saved JSON](../experiments/loop_records.json). Run `python tools/verify.py` for a second implementation of the population dynamics and `python tools/replay.py --peaks` for the selected project replay. See [reproduction instructions](../REPRODUCING.md). No input data, random seed, fitted parameter or outside simulator enters this calculation.

* Every permutation, binary sign word and contact sign is tested through six sites, for one ordered pair by relabelling symmetry. At six sites 92,160 trials give 46,080 splits and 23,040 even splits. The check covers inversion, the parity gate, all generators of local frame changes, control independence and all ordered lengths. Separate finite product tables test equality in (1).
* Every route configuration through odd width nine is tested against both cell values at every proposed route. The checks invert the exchanges, conserve energy, test frame reversal and recover the three bands in (8). The independent verifier evolves the full count of ones from a positive initial majority. It uses ordinary probabilities and keeps both majority sectors.
* In (5) sum at fixed $s$ using a geometric series. The first power is $\lceil s/2\rceil$, counted twice except for equal lengths. The last is $\min(s-1,L)$. The omitted tail beyond $10\sqrt n$ is less than $10^{-43}$ after normalization by the bound in Section 3. Computations use positive arithmetic with upward and downward rounding at 42 decimal digits. Both bounds must give the same stored floor at $10^{-12}$. For (8) the product is nonincreasing. Once it falls below $10^{-18}$ the accuracy floor is exactly $0.5$ at that precision. The second implementation checks small length sums with fractions and larger ones via differences of powers. Agreement is internal verification, pending independent replication.

**Potential disproof · E5.** A product population and balanced selected word beating (1) under the stated scoring would invalidate the proof. Check all the discarded trials first. In the physical model, measure the frequency of untouched tours separately from read accuracy, randomize only the designated contact, and distinguish single-route disturbances from bundle reversals. With independent shocks at $u=0.001$, a one-sample-per-link majority tour of five links cannot reach 99% birth accuracy even with perfect thermal protection. Success under independently verified conditions would refute that description of the channel. A reader comparing extra paths or detecting a shock elsewhere would instead reveal the missing resource. No experiment has been run. No observation of the universe currently identifies these degrees of freedom, their update rate or this thermal ensemble.

## 7. Verdict across the research program

| Direction | What the model connects | What it leaves open |
|---|---|---|
| Underlying structure and dimensions | Rewiring changes both adjacency and the number of separate objects. The same rate limits their availability. | Valence, universal contact access and parallel routes are supplied. Distance between separate cycles, a three-dimensional continuum and stable particles are missing. |
| Time | A tour competes with disruption. Forward and reflected accounts have a precise comparison. | Proposals already have an order and an assumed rate relative to the probe. Neither a cosmic arrow nor comparable internal clocks follow. |
| Quantum measurement | Orthogonal alternatives can be separately readable and lose local interference. | No Born rule, outcome selection or specifically quantum prediction from the classical record statistics. |
| Conscious experience | A physical restriction on the facts an ideal reader can learn. | There is no account of subjective experience, its unity or its duration. |
| Self and memory | A persisting invariant can tolerate turnover of its microscopic signs. | The model protects one fact. It does not bind successive events to one enduring subject or decide identity after fission. |
| Higher dimensions and access | A reader restricted to an open arc misses an observable available on a loop. | Changing access gives no evidence for an extra spatial dimension or a higher observer. |
| Agency and the future | Varying a contact distinguishes causal response from a passive replay. | The comparison is performed by the investigator. The origin of an autonomous intervention and the asymmetry of choice remain open. |
| Ontology | Selection and a genuine gate can yield the same eligible birth statistics. | Equal observed data do not select an underlying reality. The global choice of measure and the existence of a material gate need evidence. |

**Three judgments.** Mathematical unity survives in a limited form. The number of independently accessible alternatives, selection probability, changes of geometry and accuracy obey quantitative constraints. A single physical change can both separate carriers and distribute a conditional fact. Lasting protection here uses an extra interaction and specific error structure. The strong proposal that reconnection alone explains a shared growing past and its orientation fails. A common ontology for matter, time and experience remains unestablished.

**Next decisive comparison · E6.** Allow short closed paths made of the same changing connections to overlap. Can local comparisons then identify both a good parent and a whole-bundle reversal without reading a distant arc or supplying a catalogue of checks? Require two separate structures to retain a sequence of independently varied events, including their order. Count all candidate sites, the cost of creating and updating the comparisons, and the odds of the reflected sequence. Compare with ordinary inherited order at the same total resources. A positive result must distinguish fresh history and account for the direction of access from inside the system.
