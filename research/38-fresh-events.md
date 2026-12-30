# Can two moving boundaries remember a genuinely new event?

**Research note 38 · 30 December 2026 · v0.2.0-alpha.38**

[Figure](../figures/fresh-events.svg) · [Program](../experiments/event_memory.py) · [Results](../experiments/event_memory.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

Two boundaries collide and move apart. A colour spreads between them. At opposite sides of a ring, each boundary carries enough local evidence to report **the last two colours in the right order**. No one handed either reader a list of events or a blank register.

Now change the question. **Did the colour change in the collision?** Even the whole present ring can do no better than a coin toss. Both questions concerned something unpredictable just before the encounter. Only the second question refers to exactly the same fact when we run the movie backwards.

We give a general explanation for this difference. We also bound the lifetime of new information in a broad class of stationary classical and quantum systems. We then break one assumption of the bound while keeping a time-reversal symmetry. The ring shows what this buys and what it costs. Occasional changes of direction can preserve a convincing sense of which trace is newer while destroying most genuine two-event histories.

![A collision writes a colour between two moving walls. The order of surviving colours stays easy to infer even as the true preceding write is overwritten.](../figures/fresh-events.svg)

## 1. A foundation to test · E6

**Perhaps a universe is a stationary distribution over whole histories of reversible local encounters.** Persistent patterns of exchange could be matter. The reach of controlled changes could supply a geometry. Recurring encounters could give duration. Suppose motion can organize into a common orientation and the very process sustaining the patterns can make fresh events readable in that orientation. Many such patterns could then describe a common past.

This is a proposal about what the interactions must accomplish. Repeated access to an outcome might support public evidence for a measurement. Feedback on those records might support action and the continuity of a self through replacement. The proposal still owes us a derivation of the geometry and clocks, quantum probabilities and definite outcomes, and an account of why any history has a subject who experiences it.

**Potential defeat.** If a whole universe cannot retain a fresh distinction even with unlimited access to its later state, bigger readers cannot help. Conversely, if moving readers can recover the distinction, ask whether the definition of the event already picked a side of time. Test an interaction with no transfer, a law with the same stationary states but different timing, and a history with all velocities reversed.

[Note 37](37-living-traces.md) obtained separate fragments and lost all information in their combined signs. Its collective operation could span the whole system in one step. Here the example moves information at most one site per step. It trades physical detachment for local access at the two ends of the same extended structure. This trade matters to the verdict.

## 2. Ask the same question on reversal · E2

Fix a segment of a stationary classical process with states $S_0,S_1$ at its ends. The segment can include many steps. Include all variables needed for the future to be independent of the earlier history given $S_1$. Require the **marked** segment law to be invariant under a reversal $\Theta$ that interchanges the ends and reverses any velocities. A test restricted to a class of segments must satisfy this symmetry under the restriction as well.

Let $W$ be a finite-valued fact about the segment. Let $V$ be the answer to the same rule on the reversed segment, with a fixed invertible relabelling if needed. For example one can reverse the order of a word or exchange the signs of a directed current. Let $G(W\mid A)$ denote optimal guessing probability from $A$. For any later report $R$ obtained through $S_1$,

$$
 \begin{aligned}
 G(W\mid R)&\le G(W\mid S_0)+\Pr(W\ne V),\\
 I(W;R)&\le I(W;S_0)+H(W\mid V).
 \end{aligned} \tag{1}
$$

**Proof.** Use the guess for $W$ as a guess for $V$. The success indicators can differ only on disagreement. Reversal gives $G(V\mid S_1)=G(W\mid S_0)$. For information, add $V$ to the target, apply the chain rule and bound the additional term by $H(W\mid V)$. Reversal gives $I(V;S_1)=I(W;S_0)$. Both arguments use data processing from $S_1$.

Call a fact **fresh relative to the input state** if its conditional law given $S_0$ is its prior. A reversal-invariant fresh fact leaves zero readable information through $S_1$. For a uniform $m$-bit word to be fresh and then perfectly recoverable, (1) requires $H(W\mid V)=m$. The forward and reversed answers must be independent. Two separate readers cannot overcome this restriction. The statements concern a fixed target and a fixed physical description. A locally surprising fact may already be predictable somewhere else.

**A sharp example.** Swap a fair sign $A$ with an independent fair sign $B$. Retain the new sign in the system and let the other output go. For the outgoing colour $W=B$, reversal returns $V=A$. The disagreement probability is $1/2$ and the new sign is known exactly. For the change indicator represented by $AB$, reversal returns $AB$. Its prior is fair conditional on $A$ and its posterior remains fair conditional on $B$. If both exchange partners are counted as part of the initial state then neither question is fresh. If the outgoing partner later returns, the reduced Markov description must be rechecked.

### The quantum version of the same-event test

Use a finite-dimensional instrument, a set of completely positive maps $\mathcal M_w$ that sum to a trace-preserving channel $\mathcal M$. The retained system has a full-rank stationary state $\rho$. A branch has effect $E_w=\mathcal M_w^*(I)$, with star denoting the trace adjoint. Its probability is independent of **every** input state exactly when $E_w=p_w I$. The stationary reverse branch, in the convention of [Crooks](../evidence/sources/U.md#u339), is

$$
 \widetilde{\mathcal M}_w(B)
 =\rho^{1/2}\mathcal M_w^*(\rho^{-1/2}B\rho^{-1/2})\rho^{1/2}.
$$

Suppose reversal takes each branch to the same instrument up to permuting its labels and a physical reversal of coordinates preserving $\rho$. Then $\widetilde{\mathcal M}_w(\rho)=\rho^{1/2}E_w\rho^{1/2}=p_w\rho$. Every corresponding forward output is likewise proportional to $\rho$. Even an optimal joint measurement on the retained output has only the prior. This uses branch symmetry, which does not follow from symmetry of the summed channel. For instance the four qubit maps with Kraus operators $|b\rangle\langle a|/\sqrt2$ at $I/2$ interchange $a,b$ on reversal. Grouping by whether $a=b$ gives the invariant question. Grouping by $b$ gives the outgoing sign.

The instrument label is an audit variable. If a physical pointer or an environment containing that label is accessible, include it in the retained state and recheck stationarity, reversal and freshness. These assumptions are restrictive. No general ban on the recording of quantum measurements follows.

## 3. How long can a new distinction remain readable? · E2

Even for events defined by their outputs, a second restriction appears. Use a **fixed**, stationary, finite-state Markov transition. Denote its action on functions by $P f(x)=E[f(S_1)\mid S_0=x]$ and its adjoint in the stationary inner product by $P^\dagger$. Work on the support of the stationary law. A mark $Y$ of the first step satisfies

$$
 E[Y\mid S_0]=0,\qquad E[Y^2]=1.
$$

Define the readable fraction at delay $k$ after the step by

$$
 M_k=\|E[Y\mid S_{1+k}]\|_2^2
 =\sup_{\|f\|_2\le1} |E[Y f(S_{1+k})]|^2 .
$$

Thus $M_k$ is the best squared correlation with any function of a single later snapshot. It permits a different readout at every delay. For a fair sign, optimal accuracy is at most $(1+\sqrt{M_k})/2$ by Cauchy–Schwarz. A visible report cannot improve the bound by discarding parts of the state.

**Result.** If $P$ is normal, meaning $P^\dagger P=PP^\dagger$, then

$$
 \boxed{\quad \sum_{k\ge0} M_k\le1,\qquad
 M_k\le \frac{k^k}{(k+1)^{k+1}}\quad(k\ge1).\quad} \tag{2}
$$

Ordinary detailed balance is sufficient. Neither rapid mixing, a gap bounded away from zero, nor independence of components is assumed. For a fair new sign at delays 1, 64 and 128, the accuracy ceilings are 75%, 53.78% and 52.68% respectively, rounded upwards. The sum constrains repeated access to **one** distinction. It does not add over different facts.

**Proof.** Write $h=E[Y\mid S_1]$ and $D=I-P^\dagger P$. Stationarity and conditional expectation make $P$ a contraction. For every $f$,

$$
 |\langle h,f\rangle|^2
 =|E[Y(f(S_1)-Pf(S_0))]|^2
 \le \|f\|^2-\|Pf\|^2
 =\langle f,D f\rangle .
$$

Consequently $h=D^{1/2}u$ for some $\|u\|\le1$. Indeed $h$ vanishes on the kernel of $D$ and inserting the inverse of $D$ on its support applied to $h$ proves the norm bound. By the Markov property $M_k=\|(P^\dagger)^k h\|^2$. Normality permits an orthonormal eigenbasis after complexification. Put $x_j=|\lambda_j(P)|^2\in[0,1]$. Then

$$
 M_k=\sum_j |u_j|^2 (1-x_j)x_j^k . \tag{3}
$$

Sum the geometric series, with unit modes contributing zero. Maximizing a single term at $x=k/(k+1)$ gives (2). The same calculation bounds each reader and the chance that both are correct by the individual ceiling.

**Sharpness and selection.** For a symmetric binary chain with $E[S_1\mid S_0]=cS_0$, $0\le c<1$, the standardized residual $(S_1-c S_0)/\sqrt{1-c^2}$ has $M_k=(1-c^2)c^{2k}$. This saturates the sum and, for a suitable $c$, any one delayed bound. The residual is conditionally centred. Its full distribution need not be independent of the input. We make no sharpness claim for binary accuracy.

For a qualifying step $E$ of probability $r$, let $X$ be a fair sign conditional on eligibility and on the prior state. Use $Y=1_E X/\sqrt r$. A snapshot guess with conditional accuracy $p$ gives $r(2p-1)^2\le M_k$. If eligibility can itself be recognized with certainty from the snapshot, multiply the guess by $1_E/\sqrt r$ and obtain $(2p-1)^2\le M_k$. Selecting cases by information about later outcomes requires a fresh proof of the Markov and centring hypotheses.

### Quantum observables give the same bound

For the preceding instrument write $P=\mathcal M^*$ on Hermitian observables with real inner product $\langle A,B\rangle_\rho=\operatorname{Re}\operatorname{Tr}(\rho AB)$. Use its adjoint **in this metric** in the normality assumption. The branch values $y$ have $\sum_y yE_y=0$ and $\sum_y y^2\operatorname{Tr}(\rho E_y)=1$. A fair input-independent sign qualifies. For $h$ defined by $\langle h,A\rangle_\rho=\sum_y y\operatorname{Tr}[\mathcal M_y(\rho)A]$, we again have

$$
 |\langle h,A\rangle_\rho|^2 \le \|A\|_\rho^2-\|P A\|_\rho^2 . \tag{4}
$$

To verify this, use the isometry $V$ stacking the Kraus operators with orthogonal branch and Kraus indices. Let $Z$ be the diagonal mark on that index, with identities on the output understood. Then $V^*ZV=0$ and $V^*(A\otimes I)V=PA$. Take the Hilbert–Schmidt inner product of $ZV\rho^{1/2}$ with $[(A\otimes I)V-VPA]\rho^{1/2}$. The first vector has unit norm. The squared norm of the second is the right side of (4) by stationarity. Their inner product is the desired correlation. This also proves contraction.

Define $M_k$ by the supremum over Hermitian readouts of unit root mean square as above. Equations (2)–(3) now follow unchanged. A two-answer measurement gives a difference of effects with operator norm at most one, hence the accuracy bound also applies. This proof does not require joint measurements at different times. Normality in this metric and symmetry of the marked branches in section 2 are different assumptions.

**Numerical check.** Measure the input qubit along $Z$ with result $s=\pm1$. Independently choose $b=\pm1$ fairly and prepare the state with Bloch vector $(b/3,0,s/2+b/3)$. Its squared length is at most $29/36$. These preparations need not commute. The average channel retains only half the $Z$ component and fixes $I/2$. Its observable action is diagonal in the Pauli basis. For mark $b$, the initial correlation vector in that basis is $(1/3,0,1/3)$. Thus $M_0=2/9$, $M_k=4^{-k}/9$ for $k\ge1$ and the total is $7/27$. The new sign is carried by a directional preparation, so the invariant-branch test does not prohibit this memory.


## 4. A finite-speed counterexample with velocities · E2

We now keep microscopic reversibility and change the relation between the forward and adjoint dynamics. A particle's velocity changes sign when the movie is reversed. With odd variables it is possible to have $P^\dagger=RPR$ for an involution $R$ and still have $P^\dagger P\ne PP^\dagger$.

### The equilibrium and the update

On a ring of $N=2L$ sites, $L\ge2$, put a sign $s_i$ on each site and a wall bit $w_i$ on the edge to $i+1$. An edge without a wall requires equal signs. A wall permits either sign relation. Give a compatible configuration weight $\alpha^m$, $m=\sum_i w_i$, and include a fair parity $c$ in the state. Conditional on the walls, each connected interval has an independent fair sign. The wall count is conserved. If $m>0$ there are $2^m$ sign choices. At zero walls there are two. Write

$$
 p=\frac{2\alpha}{1+2\alpha},\qquad q=1-p .
$$

The wall law is independent Bernoulli sampling of parameter $p$ with the weight of the empty ring doubled and the whole law divided by $1+q^N$. Thus $p$ is a parameter before the empty-ring correction.

In a forward tick $K$, update sites $i$ of parity $c$ together. Each exchanges its left and right wall bits. The sign rule uses the old bits.

| Left, right | New sign at the active site |
|---|---|
| 0, 0 | Keep its sign. |
| 1, 0 | Take its left neighbour's sign. |
| 0, 1 | Take its right neighbour's sign. |
| 1, 1 | Exchange its sign with a fair auxiliary sign. This is a collision. |

Then flip $c$. Only the active signs change. The two single-wall rows undo one another because the unblocked neighbour fixes the old sign. The exchange row is its own inverse with the outgoing auxiliary retained. At fixed parity the layer preserves the equilibrium weight and is self-adjoint after summing over independent auxiliaries. The wall count gives an energy $m\Delta$ with $\alpha=\exp[-\Delta/(k_{\rm B}T)]$ for an assigned wall energy $\Delta$ and temperature $T>0$. The signs are energetically degenerate.

Let $R$ flip $c$ without changing the fields. This reverses the nominal velocity of each wall since its next active neighbour changes sides. Reversing the order of layer and parity flip gives $K^\dagger=RKR$. The visible Markov process uses independent fair exchange partners at each step. On a finite time window one can store all incoming and outgoing partners and apply the inverse gates exactly. In that enlarged description the new signs were present on the tape. Stationarity provides no preferred starting date. The line, hard constraint, synchronized alternating schedule and supply of partners are physical assumptions.

**Control.** Suppress only the exchange at collisions. The positions, energy, stationarity and entire one-time distribution survive. Changing a candidate auxiliary sign then changes neither reader. In the active model the same change at contact reaches both sides. The response travels at most one lattice spacing per tick. The interval kinematics is related to [note 36](36-shared-distance.md). Here the visible record is a fresh exchange with an unobserved degree of freedom. The new tests concern stationarity, reversal and the sequence accessible without a supplied route.

### Two consecutive events with no date labels

Consider the invariant sector with exactly two walls on edges of opposite parity. They move in opposite directions, meeting every $L$ steps, alternately at two antipodal sites. At contact a one-site interval receives a fresh sign. It expands while the other interval contracts. Its sign survives the next collision and is replaced at the following one.

Each wall sees just its two adjacent signs and the side towards which it is due to move. Read **behind first, ahead second**. Behind lies the expanding interval with the newest colour. Ahead lies the contracting interval with the preceding colour. Both walls return the same ordered pair. Even if the values happen to coincide, two independent changes of the respective inputs affect the corresponding entries separately. A single flip of an input sign at the first collision changes both readings of that sign throughout its $2L$-snapshot lifetime.

At phase $j=0,\ldots,L-1$ since the last forward write, the expanding interval has length $2j+1$. The shorter distance between the walls is $\min(2j+1,2L-2j-1)$. Large separation therefore occurs on an ordinary fraction of snapshots. The two neighbourhoods are disjoint at the large separations used below, but their signs are constrained along the intervening domains. They cannot be assigned independently while fixing those domains. The readers are local tests on the field. They are not autonomous measuring organisms.

**Check (2) directly.** Fix a site $i$ and a stationary step within this sector. Let $E$ be a collision there. Its probability is $r=1/(2L^2)$ since the two wall positions have $L^2$ possibilities and one parity is active. Take $Y=1_E X/\sqrt r$ with $X$ the incoming fair auxiliary sign written onto the ring. This tests one fixed update, including times when no such collision happens. Forward wall motion is a permutation. At each delay the current geometry tells the whole-ring reader whether $E$ occurred. The colour at $i$ remains $X$ through delay $2L-1$. The next exchange there removes it. Thus

$$
 M_k=1\quad(0\le k<2L),\qquad M_k=0\quad(k\ge2L). \tag{5}
$$

The sum is $2L$. In particular $K$ cannot be normal. Compare with (2) for the same normalization. Perfect **local** reading of the latest pair and **global** recognition of a dated occurrence in (5) are different tests.

At the very same encounter, the product of old and new signs answers whether the sign changed. This mark is fresh and invariant under reversal. The old sign on the one-site interval is independent of the rest and is carried out on the exchanged partner. Even knowing that the encounter took place, no observation of the later ring can predict that product above chance. The collision selection respects the marked reversal in (1).

## 5. Can a convincing chronology survive a change of timing? · E2 and E4

Keep the same equilibrium and choose at each step

$$
 P_\epsilon=(1-\epsilon)K+\epsilon K^\dagger,\qquad
 0\le\epsilon\le1/2 . \tag{6}
$$

A reverse step flips parity first and then uses that parity's layer with fresh exchange partners. Both signs of step use the same rule at contact. The choice is a supplied common scheduling variable independent of the fields. It does not transmit an event value, but a physical model must still explain its coordination. Every version satisfies $P_\epsilon^\dagger=RP_\epsilon R$. At $1/2$ the kernel is self-adjoint, so the lifetime bound applies without reversing velocities. Merely adding an odd coordinate cannot guarantee an extended memory.

### Score the origins separately from the values

Keep the opposite-wall sector. Each reader orders the adjacent signs by the **nominal** forward velocity. A reverse step may have written the opposite entry. A second visit to the same contact may have overwritten the penultimate event. We score the two most recent actual collisions, including such repeats.

At a stationary snapshot, $j$ indexes the length $2j+1$ on the nominal trailing side. It is uniform on $0,\ldots,L-1$ before imposing distance. It is a geometric index. With reversals it no longer measures elapsed time. The two signs are fair and independent given the geometry. Looking backwards until the last contact, $j$ steps left with probability $1-\epsilon$ and right with probability $\epsilon$. A left exit from zero means the trailing entry was written last. A right exit from $L-1$ means the leading entry was written last. These probabilities follow from the adjoint in (6), since both component kernels preserve the same measure.

Let $a_j$ be the left exit probability. Solve $a_j=(1-\epsilon)a_{j-1}+\epsilon a_{j+1}$ with $a_{-1}=1,a_L=0$. For $r_0=\epsilon/(1-\epsilon)$,

$$
 a_j=\frac{1-r_0^{L-j}}{1-r_0^{L+1}}
 \quad(\epsilon<1/2),\qquad
 a_j=\frac{L-j}{L+1}\quad(\epsilon=1/2). \tag{7}
$$

The formula satisfies both boundary conditions and the recursion. Absorption occurs almost surely since a run of $L$ left steps suffices. Use a symmetric set of accepted phases and write $m$ for the average of $a_j$ on it.

Immediately after a left exit in the backward walk the preceding interval is entered at index $L-1$. To find the other writing site before a repeat, the backward walk must exit left again. After a right exit it starts at zero and must exit right. Hence

$$
 A=m a_{L-1},\qquad B=(1-m)(1-a_0). \tag{8}
$$

Here $m$ is the probability of correctly locating the latest write, $A$ the probability both entries have the correct **origins in order**, and $B$ the probability of two genuine origins in the opposite order. A repeated write at the trailing contact has probability $m-A$. A repeat at the leading contact has probability $1-m-B$.

Readers can get lucky. For a reversed pair they succeed if the signs coincide. After a trailing repeat they must guess one erased sign. After a leading repeat they need both the right coincidence and the erased sign. The probability both readers report the two correct **values in order** is

$$
 p_{\rm values}=A+B/2+(m-A)/2+(1-m-B)/4. \tag{9}
$$

Both use the same rule and see the same ordered signs, so this probability is common to the two readers. Squaring it would count the same success twice.

For $L=128$ take all snapshots with wall separation at least 64 edges, exactly half of this sector. Percentages below are rounded. The displayed 100% entries at positive $\epsilon$ are strictly below one before rounding.

| Reverse step probability | Latest located | Both origins in order | Both values correct |
|---:|---:|---:|---:|
| 0% | 100% | 100% | 100% |
| 10% | 100% | 88.89% | 94.44% |
| 25% | 100% | 66.67% | 83.33% |
| 45% | 99.99% | 18.18% | 59.09% |
| 49% | 90.70% | 3.58% | 49.46% |
| 50% | 50% | 0.39% | 37.79% |

For fixed $\epsilon<1/2$ and increasing $L$, the distance restriction keeps $j$ away from both ends. Then $m\to1$ but $A\to(1-2\epsilon)/(1-\epsilon)$. At $1/2$ one gets $A=B=1/[2(L+1)]$. Thus agreement on where to look for the newest event can approach certainty while the chance of retaining its actual predecessor is as small as desired.

**The arrow test.** Forward motion at $\epsilon=0$ lets both readers name the recent outgoing values. They cannot name the next two independent incoming exchange bits above $1/4$ joint word accuracy. On reversal, the incoming and outgoing roles interchange. The reversed movie is equally probable with the parity flipped, and the reversed protocol has the same success. Reversing the question with the movie matters. For a sign-change event the asymmetry disappears altogether. There is a usable relative chronology for specified outputs, without a selected thermodynamic orientation.


## 6. How often does the useful configuration occur? · E2

The two-wall calculation uses a conserved sector. The law does not drive arbitrary states into it. To count the selection, return to the whole stationary mixture. For a specified active site the collision probability is $p^2/(1+q^N)$. Of those collisions, the fraction in the two-wall sector is $q^{N-2}$. There are $L^2$ possible opposite-parity wall pairs. The sector probability and the chance that a given opposite-parity pair is exactly the pair present are respectively

$$
 L^2 f(p),\qquad f(p)=\frac{p^2 q^{N-2}}{1+q^N}. \tag{10}
$$

For a pair sampled uniformly from opposite-parity edges at the required distance, the unconditional chance of both **true origins in order** with the stated local rule is $f(p)A$. With more walls two different edges cannot be adjacent to the same two distinct intervals, and so cannot both hold the same two distinct writes in this test. Missing walls also fail. The readers get no indicator certifying this sector. The two-wall calculation scores how well the memories work when the structure is present.

Maximizing $f$ gives $Lp=1+q^N$, obtained by differentiating its logarithm. The left side increases and the right side decreases. At fixed $p>0$ the probability falls exponentially with $L$. At the optimum $p$ is of order $1/L$ and $f$ is of order $1/L^2$. Taking $p$ smaller can increase the fraction of collisions in the useful sector while decreasing the number of collisions.

| Ring of 256 sites | Fraction of collisions in the sector | Chance the ring is in the sector | Chance per specified opposite pair, $\epsilon=0$ |
|---|---:|---:|---:|
| $p=0.1$ | $2.39\times10^{-12}$ | $3.91\times10^{-10}$ | $2.39\times10^{-14}$ |
| $p$ maximizing (10), about 0.008656 | 10.99% | 12.18% | $7.43\times10^{-6}$ |
| $p=0.01/128$ | 98.04% | $4.95\times10^{-5}$ | $3.02\times10^{-9}$ |

These are ensemble fractions. A single ring conserves its number of walls, so time averaging within a ring cannot generate the mixture. Taking $p$ of order $1/L$ at growing size requires changing the energy to temperature ratio. The ring spends strong spatial order and coordinated updates. It has no special starting date and no initially blank register, yet it does not explain the origin of this order.

## 7. What survives across the eight directions?

| Direction | What the comparison established | What is still owed |
|---|---|---|
| Structure and higher dimensions | The memory bound is independent of spatial dimension. A line can support two moving readouts at finite signal speed. | The ring, its hard constraints and its timing are imposed. No derivation of dimension or spacetime follows. |
| Time | Velocities can support order judgments within a reversible law. Remembering two surviving values differs from remembering consecutive events. | A choice of outgoing branch enters the successful question. There is no selection of a global arrow or physical unit of duration. |
| Quantum observation | The same variance bound covers normal quantum channels. A fresh label invariant under branch reversal leaves no trace in the specified stationary output. | An instrument and the Born rule are assumed. We have no explanation of definite experience or an outcome rule for the universe. |
| Consciousness | The model can produce agreement and a measurable chronology without invoking experience. | Nothing in the tests establishes a subject or a feeling of passage. |
| Self and memory | Moving boundaries retain values while the material sites adjacent to them change. | A conserved boundary is a weak model of identity. It cannot repair itself or restore lost records. |
| Local access | Two small, disjoint neighbourhoods recover an ordered pair in a selected sector. The global record can persist for $2L$ snapshots. | Both read the same extended domains. This leaves the harder problem of independent bodies that can certify their histories. |
| Causation and agency | Exchanging an input changes both records. Removing exchange preserves every snapshot distribution. | Perturbations are imposed by the audit. No agent chooses them. |
| Ontology | A single distinction can be genuinely new to a subsystem and already determined on the enlarged state. | Internal surprise gives no proof that the universe created a degree of freedom. A shared mathematical form does not identify the ultimate constituents. |

**Verdict.** The claim that stationarity and microscopic reversibility preclude prolonged recall fails. A narrower obstruction survives for normal evolution of the retained state. Velocity reversal provides a counterexample to the broader claim, and the requirement to identify the *same fact* on reversal gives an independent restriction. Neither a global thermodynamic arrow nor a common ontology follows. A proposed identity between ordered physical reports and conscious experience remains an open philosophical claim (E7).

**Next decisive test.** Can a finite-speed interaction generate the moving structures, let them separate from the common domain and protect a sequence of ordinary events at fixed density? Allow the number of carriers to change and resolve the controllers and exchange partners. Require both bodies to tell a genuine contact from coincidence using only their own local records. Compare with a process that never transfers the event and a movie reversed with the correct physical variables. If (2) appears violated, first test whether the retained state is Markov, whether its dynamics is normal and whether the fact was already predictable. If (1) appears violated, audit the label under reversal and every conditioning step.

## 8. Prior results, physical limits and reproduction

**Prior work.** [Ganguli, Huh and Sompolinsky](https://ganguli-gang.stanford.edu/pdf/08.Memory.pdf) derive the same spectral factors and a unit sum for the Fisher memory curve of a linear network with normal connectivity, equations 4–5 (U340). We use a stationary transition acting on **all observables** and a conditionally centred event. Equations (2)–(4) compare arbitrary later decoders in this setting, including quantum readouts. [Temme and colleagues](https://arxiv.org/abs/1005.2358) discuss the choice of metric in quantum detailed balance (U341). [Crooks](https://arxiv.org/abs/0706.3749) supplies the stationary reverse used in section 2 (U339).

[Syed and colleagues](https://arxiv.org/abs/1905.02939) study deterministic versus random even–odd schedules in parallel tempering (U342). [Spinney and Ford](https://arxiv.org/abs/1201.0904) discuss odd variables in physical time reversal (U297). [Wolpert and Kipper](https://arxiv.org/abs/2309.10927) distinguish types of physical memories (U137). Here we combine the event definition, memory lifetime, the origin of two successive entries and the cost of selecting the two readers. The literature comparison is targeted. No priority claim is made.

**Physical scope.** This is a classical lattice with a preferred frame and a separate finite-dimensional quantum bound. Its propagation limit in physical units would be the lattice spacing divided by the tick duration. No Lorentz symmetry, gravity or common origin of the two theories has been derived. In the enlarged collision model the reversible permutations preserve fine-grained entropy. An indefinitely fresh supply of partners needs an unbounded reservoir or a new argument about returns. The state used for the bound must include all relevant retained records. Applying the bound after discarding a correlated reservoir that later affects the system could give a false violation.

**Checks.** The [program](../experiments/event_memory.py) inverts every enlarged input on rings of 4, 6 and 8 sites with exchange on and off. It tests paired interventions and 43,936 ordered readings along two-wall trajectories. It propagates signed probability through complete finite transition matrices in the selected sector. [Separate checks](../tools/verify.py) obtain the same memory curves by moving weight until it exits a finite interval. The two endpoints represent overwriting the original colour. They also propagate the qubit densities directly, solve the exit equations by tridiagonal elimination, enumerate matched answers including accidental agreements, and check the stationary optimum by Newton iteration. Decimal calculations at 64 and 96 digits agree after rounding to the [reported precision](../experiments/event_memory.json). The [core replay](../tools/replay.py) regenerates the file.

These are conditional proofs and counterexamples (E2) with established ingredients (E3) and finite numerical checks (E4). They address the charter's L9 type of mathematical question under the stated assumptions. The foundation remains a conjecture (E6). No new observations, outside replication or external peer review are claimed.
