# Can separate bodies recognize a common cause?

**Research note 37 · 30 December 2026 · v0.2.0-alpha.37**

[Figure](../figures/living-traces.svg) · [Program](../experiments/living_traces.py) · [Results](../experiments/living_traces.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

Imagine a piece of material breaking into fragments. Many fragments really did inherit a sign from one event. Change one input to that event and the signs on those fragments change together. Can an inhabitant who never saw the break work out what happened?

**The answer can be exactly as uncertain as a coin toss, even with every detached fragment in view.** We exhibit this failure at equilibrium, allow the bonds to change, and count the genuine copies among the lookalikes. We then give each potential fragment a small memory of just its own last two bonds.

In one deliberately large tree, two readers with these extra memories can **both** get the sign right with probability at least **94.88%**. Even an investigator who can also see the whole present network and every sign has **less than one chance in 300 million** of pointing to one particular detached pair that inherited the event. Recovering the content of a distributed record can be much easier than locating a genuine individual copy.

These are mathematical results for a specified event and two large regions. The interaction is collective, the example spends exponentially many sites, and the additional memories require a preparation. The process without them is reversible and has no preferred time direction.

![Two detached pairs with equal readings had different origins. The current agreements split into linked and unrelated cases. Additional local memories can reveal the event while individual origins remain uncertain.](../figures/living-traces.svg)

## 1. A candidate foundation and its possible defeat · E6

**Suppose the fundamental structure is an equilibrium of changing relations.** Elementary alternatives carry values and can bind, separate and exchange information reversibly. The primitive law specifies admissible relations, reversible changes and a probability measure on histories. A material body would be an enduring pattern of constraints that replaces its members. The cost of transmitting a disturbance along such patterns might define distances and a dimension. Recurrent changes might supply clocks. An event might acquire an effective past direction when several independent structures can retrieve it and use it in later actions.

On this conjecture the same protection that gives a body its identity could make a measurement result public. Feedback through records might allow an agent to preserve its capabilities and distinguish its own actions from outside changes. For quantum observations one would still need amplitudes, a probability rule and an explanation of definite reports. For consciousness there is a further missing connection between a physical history and having an experience.

**A way to defeat the proposal.** If binding and separation can produce many genuine carriers yet erase *all accessible evidence* of their common event, those operations alone cannot guarantee a public history. Look for a rival law with the same records after the transfer is removed. Then ask what a repair must supply, whether it can identify a particular carrier and whether the repaired record selects a temporal direction.

[Note 36](36-shared-distance.md) allowed readers to know which carriers qualified. Here that information is withheld. The first test permits arbitrary finite contact graphs. We then give the conjecture a favourable geometry with very many alternative carriers. Nothing in this test derives the allowed contacts, the sequence of updates or the observers.

## 2. A reversible process with no designated emitter · E2 and E3

On a finite undirected graph assign a sign $\sigma_i\in\{-1,1\}$ to each site and a bond bit $o_e$ to each allowed edge. A present bond requires equal signs. Give a compatible configuration probability proportional to

$$
 \prod_e a^{o_e}(1-a)^{1-o_e},\qquad 0<a<1. \tag{1}
$$

Incompatible configurations have zero weight. Conditional on the bonds, every connected component has one independent fair sign. Conditional on the signs, each equal edge is bonded independently with probability $a$ and all unequal edges are unbonded. This is the binary Edwards–Sokal coupling used in [cluster dynamics](../evidence/sources/U.md#u335).

Use the same three operations in each cycle, in the order $B,C,B$.

1. **Rearrange the bonds ($B$).** Independently on each equal edge, with probability $t$, exchange the bond with an auxiliary bit drawn with probability $a$ of being one. Leave unequal edges alone. The masks and the outgoing auxiliary bits are retained in the full description.
2. **Change the signs ($C$).** Each vertex carries an independent fair auxiliary sign $q_i$. On each connected component $K$ multiply every sign by $\prod_{i\in K}q_i$, keeping the auxiliary signs. This gives independent fresh component colours conditional on the bonds and the old visible state.
3. **Rearrange again ($B$).** Use independent auxiliaries with the same laws as in step 1.

Each operation on the enlarged state is an involution. The exchange preserves the product weight since the two bits have the same odds on an eligible edge. The sign change permutes equally weighted configurations. With the auxiliary variables integrated out, each kernel is self-adjoint for (1), hence so is $BCB$. The two exchanges trade places on reversal. Repeated updates use different entries of a stationary supply of auxiliaries. A finite window can use a finite tape and run backwards with the outgoing entries. Reusing the same few coins forever would give a different process. No blank memory or low-entropy starting slice is used in this base law. The measure, constraints and distribution of auxiliaries are inputs.

Call the bonds at the sign change $O$ and the final bonds $W$. Choose a site $v$ in advance for the test. The event value $X$ is the **new sign of its component**, which is also its final sign. It is fair given the old visible state and $O$. It is generally different from the individual input $q_v$. The global permutation reveals randomness already present in the auxiliary state.

**Which fragments inherited this event?** Hold all inputs fixed except for reversing $q_v$. Exactly the sites connected to $v$ by $O$ reverse sign. A pair counts as a genuine detached copy if both its members belonged to that old component and together form an isolated two-site component of $W$. In the tree test below both edges controlling this detachment have their endpoints in the old component. Both equalities survive the intervention, so the same pair remains detached. This avoids comparing different samples after changing the event.

**Remove the interaction.** Apply the sign change only on isolated vertices. This preserves the same equilibrium and reversibility. The input at $v$ then has no effect on any other sign. The two versions have the same law for the final snapshot, including the sign at $v$. They differ on paired inputs and on time correlations. Freshness conditional on the previous state need not survive removal.

**Physical price.** The step $C$ acts across a whole connected component at once. It would violate any fixed speed limit for arbitrarily large components in one fixed physical time step. A local implementation must allow time for signals to traverse the component and account for the control and storage. Changing $q_v$ and testing at graph distance $L$ before that travel time separates the two proposals. No such experiment is claimed here.

## 3. Why all the detached signs can tell us nothing · E2

Give a reader the entire current bond pattern $W$ and all the signs on **every** component of $W$ except the one containing $v$. Call this view $R$. Selection of components by $W$ alone is allowed. The last exchange preserves (1), and $X$ is still the sign at $v$. Conditional on $W$, that sign is fair and independent of all the others. Therefore

$$
 I(X;R)=0,\qquad \sup_f \Pr[f(R)=X]=1/2. \tag{2}
$$

This holds on graphs with loops, for any number of disjoint readers, and for different turnover probabilities on different bonds. It even survives revealing the outgoing exchange bits and masks of the final step. Their joint product law factors from the final configuration by the weight-preserving exchange. An outgoing bit alone cannot say if the edge was eligible for a swap. With just the detached signs, a joint guess cannot beat 50% probability of both being correct. Two readers can attain 50% by both always saying plus.

More generally, if the joint distribution of target and available view differs from this one by total variation $\epsilon$, every success probability changes by at most $\epsilon$. If the real target is a past sign that later changes with probability $\delta$, add at most $\delta$ by the union bound when using the current sign as its proxy. Thus the obstruction depends on the factorization and the target remaining present. Mechanical disconnection alone does not imply it. A record of the former bonds, an unobserved coupling or a nonstationary selection can violate the premises. Conditioning the sample on having a genuine copy is already a change of experiment.

## 4. How many genuine copies are hiding? · E2

Use a tree with two disjoint branching regions meeting at $v$. In each region there are $b$ children of $v$, then $b$ children per vertex down to level $n$, with one extra tip attached to each level-$n$ vertex. The two readers are assigned regions. A candidate body consists of the vertex at level $n$ and its tip. The rule that changes the bonds treats every equal edge alike. The audit takes advantage of this particular geometry.

On a tree each bond reduces the number of components by one. Summing (1) over signs therefore gives independent bonds with probability $\theta=a/(2-a)$, or $a=2\theta/(1+\theta)$. Given the sign of a parent, a child shares it if bonded and draws independently otherwise. This is a way to sample the equilibrium law from any root. It gives no physical time direction.

Let $D$ mean that the incoming edge of the candidate is now absent and its tip edge present. Let $F$ mean that both edges were present at the sign change. Write

$$
 d=n-1,\quad \beta=1-(1-a)t,\quad \gamma=at,\quad
 u=\Pr(D)=\theta(1-\theta),\quad
 z=\Pr(D,F)=\theta^2(1-a)t\beta. \tag{3}
$$

An old bond remains present with probability $\beta$. For $D,F$ the first bond must disappear and the second must remain. These probabilities are independent of the sign at the level-$d$ parent. On $D,F$ the pair has that parent's sign. On $D$ alone it agrees with the parent exactly half the time. For example, with $\theta=3/4$ and $t=1$, the genuine last two links contribute $z/u=18/49$ of all detached pairs. Other agreements contribute $1/2-18/49$. The rest disagree. The true local copies are hidden in a perfectly balanced population. Among the remaining detached pairs the signs are biased towards disagreement. The later selection of pairs by detachment creates this cancellation.

For a pair to copy the central event, the first $d$ bonds must also have been present. In one region the expected count is $b^n\theta^d z$. The chance of at least one copy in **each** region is $h_d^2$, where

$$
 h_0=1-(1-z)^b,\qquad h_{k+1}=1-(1-\theta h_k)^b. \tag{4}
$$

At a parent the $b$ trials are independent given its sign and their probabilities do not depend on that sign. Higher up, require one old bond and a successful subtree. The two regions are independent conditional on $X$. For fixed $t>0$, concavity of the recursion and its slope $b\theta$ at zero give positive limiting survival precisely when $b\theta>1$ for $b\ge2$. The map lies strictly below its tangent at positive arguments. Above threshold it crosses the diagonal once away from zero, attracting every positive starting value.

**Pay for choosing the event.** The tree has $N=1+2(\sum_{j=1}^n b^j+b^n)$ sites. There are on average $1+(N-1)(1-\theta)$ independent component events per update. Only the component containing $v$ can reach both regions. Pooling all component events over equilibrium trials gives a fraction

$$
 \frac{h_d^2}{1+(N-1)(1-\theta)} \tag{5}
$$

with a genuine copy in each specified region. This is a ratio of expected counts. Uniformly choosing a component within each trial is another sampling law. A geometry with only polynomially many candidate ends on a tree cannot rescue survival at fixed $\theta<1$ and growing distance, by the union bound over the unique paths. Networks with merging paths need a different argument.

## 5. Even a full snapshot seldom identifies one genuine pair · E2

Give an investigator $W$, **all signs including $X$**, and freedom to select any one detached terminal pair. Success requires both members to have responded to the specified input.

Conditional on the signs, the old bonds are independent Bernoulli variables on equal edges with parameter $a$. The exchange on such an edge has a symmetric equilibrium flow. Thus given the signs and $W$, the old bonds remain independent. An unequal edge was absent. An equal edge was present with probability $\beta$ if present now, and $\gamma$ if absent now. Since $\gamma\le\beta$, the posterior chance that any selected path was fully present is bounded by

$$
 P_{\rm pick}\ \le\ \gamma\beta^n . \tag{6}
$$

There are $n+1$ edges including the tip, with at least the incoming edge absent now. This is a bound *after* looking everywhere, so a search over many candidates cannot multiply it by their number. It concerns naming one pair on a single trial, scoring failure if none qualifies. An unlimited list is a different test.

**Can slower turnover solve the problem?** For uniform $t$ the right hand side of (6) peaks at $t_*=\min\{1,[(n+1)(1-a)]^{-1}\}$ by differentiation. For fixed $a<1$ the peak is asymptotic to $a/[e(1-a)n]$, where $e$ is Euler's number. Fast renewal obscures the former route. Slow renewal makes a present gap unlikely to have been a former bridge.

The order $1/n$ is attainable for $b\theta>1$. Use $W$ to follow any present path to level $d$ if one exists. Try the first candidate there, requiring $D$. The path exists with probability bounded away from zero by the recursion in (4) started at one. Conditional on that path, $D$ has probability $u$. Its sign agrees with the parent half the time. The posterior on agreement is exactly $\gamma\beta^n$. This gives a constant times (6) even using only the bonds to choose.

**A counterexample to extending that limit.** Hold all upper links and the tip bonds fixed during the last exchange and refresh only the incoming edges of the terminal pairs. On the same strategy the last posterior factor becomes $a$ and the other factors are one. The chance of selecting a genuine pair stays positive. This repair builds the cut locations into the dynamics. Equation (2) still holds. Picking a genuine pair with some probability does not tell the reader when the attempt worked.

## 6. Repair with a memory of the last two links · E2

Give every candidate pair one independent register with initial sign $B_i$ of mean $\rho_i\in[0,1]$. Just before the last exchange multiply it by $2F_i-1$ to produce a mark $M_i$. Here $F_i$ is the indicator that **both local bonds** were present. This operation is reversible given the bonds. The initial register distribution and placement are extra assumptions. Nothing stores the full route. Each reader gets the list of detached pairs in its region, their signs $S_i$ and their marks. Equivalently, each potential pair reports a missing observation or $(S_i,M_i)$. Readers do not receive the signs or bonds of the upper tree.

### A constructive bound

Take uniform $\rho>0$ and fixed $t>0$. For one candidate with parent sign $x$, let $Y_i=1_{D_i}S_iM_i$ with zero for a missing observation. Conditional on $x$ the unmarked detached sign has zero mean and $D,F$ contributes $zx$ before marking. Consequently

$$
 E[Y_i\mid x]=2\rho z x,\qquad E[Y_i^2\mid x]=u .
$$

The upper $d$ levels transmit signs with correlation $\theta$ per edge. Define $\lambda=b\theta^2$. Sum all reports in one region and normalize,

$$
 T=\frac{\sum_i Y_i}{2b\rho z(b\theta)^d},\qquad
 E[XT]=1,\qquad V=E[T^2]
 =\left(1+\frac{u/(4\rho^2 z^2)-1}{b}\right)\lambda^{-d}
 +(1-1/b)\sum_{k=0}^{d-1}\lambda^{-k}. \tag{7}
$$

At a level-$d$ parent, dividing its sum by $2b\rho z$ gives mean $x$ and second moment equal to the bracketed factor. At each level above, condition on the parent, sum the $b$ independent child estimates and divide by $b\theta$. The diagonal terms contribute the previous second moment divided by $\lambda$, the distinct pairs contribute $1-1/b$. Iteration proves (7).

With $m=E[X\mid\text{reports}]$, Cauchy–Schwarz gives $1=E[mT]^2\le E[m^2]V$. Since $|m|\ge m^2$, the best sign decision with fair ties has success

$$
 p=\frac{1+E|m|}{2}\ \ge\ \frac{1+1/V}{2}. \tag{8}
$$

The same lower bound holds if only the sum is provided, using its own conditional mean. It need not be attained by simply taking the sign of the sum. Symmetry makes the success independent of the true sign. Conditional independence between regions and independent tie breaking then give simultaneous success $p^2$ for the two separate decisions. All failures to form a pair are included.

### Necessary resources, including unequal preparation

The single-candidate channel can be computed without inferring the old path. For $s,m'\in\{-1,1\}$,

$$
 \Pr(D,S=s,M=m'\mid x)
 =\frac{u(1-\rho m')}{4}+\rho m' z\,1_{\{s=x\}} .
$$

The probability of absence is $1-u$. For a fair parent, summing the squared posterior mean times its observation probability gives

$$
 J(\rho)=\frac{4\rho^2 z^2 u}{u^2-\rho^2(2z-u)^2}
 \le \frac{zu}{u-z}\rho^2 . \tag{9}
$$

For two observations independent given the fair sign, with symmetric posterior means of fixed magnitudes $r,s$, their combined mean is $(x+y)/(1+xy)$ for signed means $x,y$. The joint observation law relative to the product of the marginal laws is $1+xy$. Averaging over the signs gives the combined second moment

$$
 \frac{r^2+s^2-2r^2s^2}{1-r^2s^2}
 \le r^2+s^2-r^2s^2.
$$

The difference is $r^2s^2(1-r^2)(1-s^2)/(1-r^2s^2)$, with the fully revealing case taken directly. Integrating the magnitudes under the product law gives the upper bound $I_1+I_2-I_1 I_2$ for individual second moments $I_1,I_2$. Passing through a parent edge multiplies the second moment by $\theta^2$. Iteration with the weaker sum bound gives

$$
 (2p-1)^2 \le E[m^2]\le \theta^{2d}\sum_i J(\rho_i)
 \le \theta^{2d}\frac{zu}{u-z}\sum_i\rho_i^2. \tag{10}
$$

Even revealing all level-$d$ signs would give no sustained advantage when $\lambda\le1$. Indeed the stronger combination bound then iterates $I\mapsto 1-(1-\theta^2 I)^b$ from one, which tends to zero by strict concavity. This covers the critical case. Thus $b\theta>1$ can keep genuine copies present while $b\theta^2\le1$ makes retrieval from the marked end observations asymptotically impossible.

**A sharp order for this repair.** For $\lambda>1$ and fixed $b,\theta,t$, maintaining some nonvanishing advantage requires $\sum_i\rho_i^2=\Omega(\theta^{-2d})$. Uniform $\rho=c\lambda^{-d/2}$ for constant $c>0$, capped at one, attains that order by (7)–(8). There are $b^{d+1}$ candidates per region. For independent binary registers the initial entropy deficit relative to fair registers, in bits, is

$$
 \Delta=\sum_i \left[1-h_2((1+\rho_i)/2)\right]
 =\Theta\!\left(\sum_i \rho_i^2\right).
$$

Indeed the ratio of each term to $\rho_i^2$ extends continuously to $1/(2\ln 2)$ at zero and is positive and finite through one. Here $h_2$ is binary entropy. Even if each memory begins arbitrarily close to fair, the required total deficit grows exponentially with distance. This is a preparation cost for independent local registers and these particular readouts. There is no general law here assigning energy or dissipation to a bit, or ruling out other codes.

**What the repair fails to do.** Reveal even the true last two bond states for every candidate along with the entire current network and all signs. The first $d$ old edges on any selected path remain conditionally independent with individual probabilities at most $\beta$. Thus

$$
 P_{\rm pick,\ marked}\le\beta^d . \tag{11}
$$

This still tends to zero at fixed $t>0$. Equations (8) and (11) concern the same ensemble. Correct aggregate inference need not furnish a reliable individual witness.

### An alternative that never stores the old bonds

After the last exchange, sample a *new* possible set of former bonds conditional on the current signs and $W$, using the posterior probabilities in section 5. Use these draws for the marks instead. The joint distribution of the entire current snapshot, $X$ and the marks is identical. The alternative uses access across the gaps and extra randomness. It shows why even the successful test cannot certify a mechanism. An independent history of the true contacts would discriminate. For an equal incoming edge that is now absent, the two independently drawn old statuses disagree with probability $2\gamma(1-\gamma)$. A noiseless memory of that edge alone would never disagree. For the actual two-link flag, condition also on an equal present tip edge and compare $F$ with the substitute. The disagreement probability is $2\gamma\beta(1-\gamma\beta)$.

## 7. Scale, direction and physical interpretation

The following entries use [the saved calculation](../experiments/living_traces.json), with $n=128$ and full exchange $t=1$. The bias is one unless otherwise specified.

| Test | $b=16,\ \theta=3/4$ | $b=2,\ \theta=3/5$ |
|---|---:|---:|
| Mean number of genuine pairs per region | $1.254\times10^{137}$ | $1.536\times10^9$ |
| Probability both regions contain one or more | $0.999999999534$ | $0.308642$ |
| Best individual sign accuracy from unmarked detached pairs | $1/2$ | $1/2$ |
| Best individual sign accuracy with the local flags | $\ge 0.97407$ | $\le 1/2+1.90\times10^{-10}$ |
| Chance to name one genuine pair, even with flags and full snapshot | $\le 3.15\times10^{-9}$ | $\le 1.36\times10^{-16}$ |
| Fraction of all component events reaching both assigned regions | $7.22\times10^{-155}$ | $3.78\times10^{-40}$ |

In the first tree, (8) gives joint success at least **94.88%**. With bias $4/3^{127}$, about $1.02\times10^{-60}$ per register, both still succeed at least **91.64%** of the time. Yet the sum of squared biases per region is about $1.39\times10^{34}$. With bias $1/9^{127}$ the individual advantage is below $1.62\times10^{-61}$. Varying the uniform exchange probability over its entire range leaves the **unmarked** selection bound (6) below 1.72% at this depth. These are finite recursions, not simulations of the roughly $5.54\times10^{154}$ individual sites.

**Could conditioning on success rescue unmarked reading?** Even if told that both regions have a genuine copy, an unmarked reader can succeed with probability at most $1/(2h_d^2)$. Apply the same decision outside that event and use (2) before conditioning. In the first example the conditional advantage is below $2.33\times10^{-10}$. Revealing *which* pairs qualify would change the data much more.

**Do the readers share a past?** They can agree on a fresh component sign with the extra resource. One sign does not encode an order of occurrences. At each new collective step the new component signs are fair conditional on the current bonds and all preceding visible states. Under the base law the old sign cannot be kept simply by letting the same pair survive. More generally the whole stationary movie has the same probability as its reverse, by detailed balance of $BCB$. With equal prior odds, even seeing that entire movie gives probability $1/2$ of guessing which orientation was supplied. The two sides can adopt a common convention. No prediction of an absolute orientation follows. Conditioning the auxiliary registers to be ready before writing treats one side of the event specially. Reversing the complete experiment also reverses that condition.

**Compatibility.** Bond weights have dimensionless odds $a/(1-a)$. An additive energy proportional to the number of bonds plus occupied exchange bits is conserved by the allowed swaps, and the sign update preserves the constraints. The auxiliary masks and sign controls can have their own fixed energies since the gates leave them unchanged. One can use energy per occupied bond or exchange bit $-k_{\rm B}T\ln[a/(1-a)]$ at reference temperature $T>0$. The independent bias resource is separate. The reversible permutation preserves fine-grained entropy. The graph supplies distance in edges, the protocol supplies time in cycles and no Lorentz-invariant geometry follows. The long-range collective operation evades the finite-speed premise of [note 36](36-shared-distance.md). Distinguishable classical signs are sufficient here. Extending the gates by linearity on a basis would supply neither a copying operation for arbitrary quantum states nor a rule selecting a unique experienced outcome.


## 8. What survives across the eight directions?

| Direction | Consequence of the test | Outstanding requirement |
|---|---|---|
| Structure and higher dimensions | The loss of information in detached signs needs no spatial embedding. Exponential branching lets an event reach many bodies. | The background graph and the two regions are given. No mechanism selects a dimension or yields a relativistic space. |
| Time | An equilibrium history can give many fragments a common intervention response. The same stationary law gives equal odds to the two orientations. | Produce ordered sequences, stable clocks and a shared thermodynamic direction without putting ready memories on one side. |
| Quantum observation | The distinction between inferring an outcome and identifying a carrier already arises for a classical binary variable. | The argument uses a joint distribution for all signs and bonds. It gives no collapse law or probabilities for incompatible tests. |
| Consciousness | A change in physical access can transform report accuracy even with no subject in the model. | No consequence about which reports are accompanied by experience follows. |
| Self and memory | Separate two-site structures arise by breaking and forming bonds. Local history registers restore an aggregate memory at calculable cost. | A transient component has no demonstrated self-repair, autonomy or continuing identity. |
| Local access | Existence, content and the ability to name one genuine copy obey different bounds. | Real readers must form and collect the signs within finite regions and finite time. |
| Causation and agency | Removing the component operation preserves the snapshot and abolishes distant response. A substitute memory can even reproduce the marked data. | Intervention control and an independent witness of the former bonds are assumed in the discrimination test. |
| Ontology | A reversible permutation can redistribute existing information into many material traces. | The snapshot cannot establish an underlying history uniquely. Neither a unique ontology nor the origin of experience follows. |

**Verdict.** Binding and turnover alone fail as a sufficient explanation of a shared past. An equilibrium law can generate many causally genuine, physically separate fragments without giving their combined readings any ability to decode the event. An extra physical memory can restore content while leaving individual ancestry uncertain. The common mathematical form survives this comparison. A common physical origin for space, time and internal observers remains conjectural. The further claim that a public record constitutes experienced reality remains philosophical (E7).

**Next decisive test.** Can the same finite-speed interaction both maintain a body and leave within it a physical difference between a former bond and a chance agreement? Seek a stationary system with loops, finite density and bounded local resources. Track an entire sequence of distinct ordinary events, including missed encounters. Let separated bodies find their own sources and compare their order. Remove the proposed mechanism while matching their instantaneous data, test independently witnessed earlier links, and repeat with all reservoirs reflected. A positive result must explain which premise of (2) fails and account for any resource replacing the prepared registers in (10).

## 9. Prior results and checks

- [Ullrich, pp. 2–3](https://arxiv.org/pdf/1202.6321) gives the spin and bond conditionals and the Swendsen–Wang update (U335). We use those established ingredients. The marked involution, two exchanges, detachment criterion and paired intervention specify the physical test separately.
- [Evans, Kenyon, Peres and Schulman](https://users.cms.caltech.edu/~schulman/Papers/evansKPS00Ising.pdf) describe the tree representation as independent clusters with fair signs and analyze reconstruction (U336). [Janson and Mossel](https://arxiv.org/abs/math/0406447) study noisy boundary observations (U337). The distinction between $b\theta$ and $b\theta^2$ is established. The new question here concerns the selected two-bond observation, distance-dependent preparation and the posterior chance of naming a true detached carrier.
- [Abbe and Boix Adserà](https://arxiv.org/abs/1902.02431) study subadditivity and information percolation (U338). Section 6 gives the elementary binary argument in full. Our comparison is targeted and makes no claim of historical priority.

**Tests.** The [program](../experiments/living_traces.py) sums exact equilibrium transition flows for an open three-site line and a triangle with the interaction active and removed. It checks all 144 and 224 paired sign inputs respectively in each version. It enumerates twelve two-edge channels with rational weights. The larger tree examples use 64 and 96 decimal digits with matching rounded outputs. [Separate checks](../tools/verify.py) enumerate a tree with two terminal pairs directly from spin weights at two turnover rates, check the old-bond posterior and the unmarked independence, and propagate the unnormalized signal and variance using 82 decimal digits. The [replay](../tools/replay.py) regenerates the numerical files. Quoted decimal bounds round outwards. The stated limits follow from the proofs.

These are conditional results (E2), using established ingredients (E3) and supported by finite computations (E4). They reach the charter's L9 type of mathematical investigation within the stated models. There is no new empirical observation (E1), independently conducted replication or external peer review. The general physical proposal remains at E6.
