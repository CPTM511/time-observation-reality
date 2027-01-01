# What must remain between two records of the same event?

**Research note 48 · 1 January 2027 · v0.2.0-alpha.48**

[Figure](../figures/between-records.svg) · [Model](../experiments/between_records.py) · [Results](../experiments/between_records.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

A pulse passes two observatories. Each keeps a reliable record, and the material in between returns to its old state. Can a universe in local equilibrium produce that situation repeatedly?

**In a large class of equilibrium models, every region that screens the two sides from one another must still be able to answer the question.** This includes knowing when the two sides have a valid record. The result allows false reports, silence, arbitrarily complicated local searches and a quantum system in the middle. It concerns statistical screening. Empty space in a drawing need not screen all physical degrees of freedom.

We also find a reversible model in which three separate groups can make trustworthy declarations. A contact occurs at a fluctuating location. Two changes choose two bits and their order. The material grows by making bonds and can split into many groups. In one regime, on **46.11% of all snapshots** three different groups retain the two original events together. When any one of the three locations issues a report, the probability of joint success is at least **93.19%**.

There is a price. The bonds can break while the order between the groups remains intact. Allow additional independent intervals of order and the mechanism becomes fragile. And the very same reports predict a corresponding future loss of order as well as they describe its past formation.

![Three components remain in a single ordered interval. Identical snapshots accompany different probabilities of keeping the original history. Independent boundaries reduce agreement.](../figures/between-records.svg)

## 1. A candidate universe and the test that could defeat it · E6

**Suppose the primitives are local compatibility rules and reversible changes of compatible states.** The smallest sets that screen other sets from one another might identify a geometry of interaction. Persistent regions of order could constitute matter. Their formation and breakup could provide internal dates. A distinction that spreads through a region and comes to guide several independent actions might become a public fact. Perhaps the direction in which records accumulate would supply a shared past.

Such a picture might explain the repeatability of some quantum reports. It owes an explanation of probabilities and definite outcomes. Feedback on records might support agency, and keeping a history through replacement of parts might contribute to continuity of a self. Neither argument explains experience. The primitives supply a distribution on histories and allowed changes. Deriving a physical metric or a notion of succession would be further work.

**Risky prediction.** Let objects survive separation and declare locally that they can recover the same new ordered facts. Can the intermediate matter completely forget those facts while the objects remain in the proposed equilibrium? Failure would force a choice. Retain a physical record in the intervening degrees of freedom, find correlations beyond the proposed local equilibrium, or give up a high rate of trustworthy declarations. Then try to reproduce the same observations after turning off the writing of new facts.

[Note 27](27-common-history.md) bounded the number of possible histories from the size of a separator. [Note 36](36-shared-distance.md) charged a cost to propagation across space. [Note 47](47-age-and-order.md) produced excellent timing on selected histories that the bodies could hardly recognize. Here the question is what a measurement on the **actual intervening system** could say about this particular history, including whether the declarations should be trusted.

## 2. Can the middle tell when the records are good? · E2

### Define the audit before looking

Choose $r\ge2$ disjoint regions $A_1,\ldots,A_r$. At one ordinary inspection each region independently processes its own state. It can find a body inside itself, inspect a clock, report a word or remain silent. Write the report as $Y_i$, with silence denoted by $\bot$. The rules do not consult one another. Include the physical source of any shared randomness in the model.

Fix a test for a genuine joint success $G$. It requires all reports to be present, correct and equal. It can also require that the structures be distinct, the reported events be the original ones, and the evidence have survived intervening disturbances. Let $T$ equal the reported word on $G$ and $\bot$ otherwise. This is a bookkeeping target for the investigator. It need never be computed by the bodies. Put

$$
c=\Pr(G),\qquad d_i=\Pr(Y_i\ne\bot),\qquad
d=\frac{1}{r}\sum_i d_i .
$$

A randomly timed observation passes at rate $c$ per inspection. When region $i$ speaks, the probability of the full success is $c/d_i$ for $d_i>0$. The average fraction of observations on which a region speaks without full success is $d-c$. A correct individual recollection on a day when another object fails still counts against a claim about **all** the records.

### A sharp bound for a classical separator

Let $S$ screen the regions, meaning that given $S$ their present states are independent. It suffices that the reports are conditionally independent. A classical equilibrium with a product of local weights has this property if removing $S$ separates the regions in the graph of all factors. Fix $S$ and sum out each remaining component separately. Include hard constraints, links, shared references and global sectors in that check. We make **no** independence assumption after conditioning on success or on the actual event.

There is a decision using $S$ alone with error

$$
\boxed{\quad \Pr(\widehat T_S\ne T)\le
K_r(d-c),\qquad K_r=\frac{1}{2^{1-1/r}-1}.\quad}
\tag{1}
$$

For two readers $K_2=1+\sqrt2$. For three $K_3\simeq1.70241$. The bound can be capped at one. There is no penalty for the size of the vocabulary. If declarations are rare, a prediction of perpetual silence succeeds most of the time. The improvement over that prediction matters. For $c>0$, the conditional probability of missing or misreading a true success is at most $K_r(d-c)/c$. The same numerator bounds the unconditional probability of a false positive.

**Proof.** Fix $S=s$. For each nonsilent word $j$ set $z_j=\Pr(T=j\mid s)$ and $p_{ij}=\Pr(Y_i=j\mid s)$. By the audit rule and screening,

$$
z_j\le\prod_i p_{ij},\qquad
d(s)-c(s)\ge\sum_j\big(z_j^{1/r}-z_j\big),
$$

where the second step uses the arithmetic and geometric means. If every $z_j\le 1/2$, each summand is at least $(2^{1-1/r}-1)z_j$. Guessing silence makes error $c(s)$. If some $z_j>1/2$, guess that word. The function $z^{1/r}-z$ is concave. Its chord from $1/2$ to 1 gives a lower bound $(2^{1-1/r}-1)(1-z)$ on that interval. The error is $1-z_j$. Average over $s$.

**Sharpness.** With constant $S$, each region independently says yes with probability $2^{-1/r}$, otherwise staying silent. The joint target is yes exactly when all speak. Its two values are equiprobable, hence the minimum error is $1/2$. Equation (1) gives equality. Mixing this example with a perfectly silent sector labelled by $S$ makes the test arbitrarily rare without changing the optimal coefficient. This is sharpness for the general audit, with no claim that such a target is a newly written history.

**Geometric consequence.** Apply (1) separately to every complete cut between two fixed reports. Each cut has its own decoder for the same target. For disjoint cuts the expected fraction of wrong decoders is at most the right side of (1), even without independence of their errors. This does not guarantee that every location on a higher-dimensional surface knows the answer. It may take the entire surface. Nor does such access identify a causal path. The common cause could predate both objects.

## 3. Quantum records and the price of a blank middle · E2 and E3

Let $A_1,\ldots,A_r,S$ be finite quantum systems before the reports. Define conditional total correlation in bits by

$$
\mathcal C(A_1:\cdots:A_r\mid S)
=\sum_i H(A_i\mid S)-H(A_1\cdots A_r\mid S)
=\sum_{i=2}^r I(A_i:A_{<i}\mid S).
$$

Here $H$ is von Neumann entropy or Shannon entropy on classical registers. The chain rule and strong subadditivity give nonnegativity. Local channels on the $A_i$ cannot increase the sum, by data processing on each term. See [Yang et al.](https://arxiv.org/abs/0704.2236). Require a joint classical audit of the chosen reports and the history, compatible with leaving $S$ available for measurement. In particular, we do not assign truth values to incompatible quantum histories.

**When $\mathcal C=0$, (1) still holds for a measurement on $S$.** To see this, split off $A_1$ using

$$
\mathcal C=I(A_1:A_{2:r}\mid S)+\mathcal C(A_2:\cdots:A_r\mid S).
$$

Both terms vanish. By the [equality structure of strong subadditivity](https://arxiv.org/abs/quant-ph/0304007), the support of $S$ decomposes into orthogonal blocks $S_L^z\otimes S_R^z$ such that within each block the state factors across $A_1S_L^z$ and $S_R^z A_{2:r}$. Measure the block index. In the second term the conditional total correlation is the average over blocks of that for $A_{2:r}$ given $S_R^z$. The unused factor cancels. Each nonzero block therefore has zero residual total correlation. Recurse. The resulting classical index on $S$ makes the outer reports independent given that index. Apply (1) without requiring the audit variable to factor. This gives an existence result for a possibly collective measurement.

A Gibbs state of commuting local terms with the required graph separation is an example by [Brown and Poulin, Theorem 3](https://arxiv.org/abs/1206.0755). General noncommuting thermal states, arbitrary entangled states and restricted measurement capabilities need separate treatment.

### What if screening is imperfect?

Write $h$ for binary entropy. Let $L=\sum_i d_i h(c/d_i)$ with zero contributions from silent regions. Then

$$
\boxed{\quad (r-1) H(T\mid S)\ \le\ \mathcal C(A_1:\cdots:A_r\mid S)+L .\quad}
\tag{2}
$$

**Proof.** Given a silent $Y_i$, $T$ is certainly silent. Given a report it is either that report or silence. Concavity of $h$ gives $H(T\mid Y_i)\le d_i h(c/d_i)$. In the expansion of $\mathcal C(Y_1:\cdots:Y_r\mid S)$, substitute

$$
H(Y_i\mid S)=H(T\mid S)+H(Y_i\mid TS)-H(T\mid Y_i S).
$$

Use the same identity for the joint string. The residual conditional total correlation given $TS$ and the conditional entropy of the classical target given the whole string and $S$ are nonnegative. Also $H(T\mid Y_i S)\le H(T\mid Y_i)$. Data processing on the regions finishes the proof.

The probability of optimally guessing $T$ from quantum $S$ is at least $2^{-H(T\mid S)}$ by the [operational meaning of conditional min-entropy](https://arxiv.org/abs/0807.1338) and $H_{\min}\le H$. For the latter inequality, $\rho_{TS}\le 2^{-a}I_T\otimes\tau_S$ implies by operator monotonicity of the logarithm that $a\le H(T\mid S)-D(\rho_S\Vert\tau_S)$. Optimize over normalized $\tau_S$. Equation (2) thus also supplies a measurement guarantee for imperfect screening. It need not be as strong as (1) at exact screening.

### If the middle really has forgotten

Suppose $S$ has zero information about $T$, including the occurrence of success. For $M$ equally represented verified words, $H(T\mid S)=h(c)+c\log_2 M$. If $S$ retains just the occurrence flag, use $c\log_2 M$ instead. If there is partial information, subtract $I(T:S)$ from the full entropy. Independence concerns the complete system $S$. An unsuccessful search by one detector cannot establish it.

For any **full-rank** reference $\sigma$ with exact screening,

$$
D(\rho\Vert\sigma)\ \ge\ \mathcal C_\rho
\ \ge\ (r-1)H(T\mid S)-L .
\tag{3}
$$

The two-party relative entropy bound is due to [Ibinson, Linden and Winter](https://arxiv.org/abs/quant-ph/0611057). For completeness, the direct-sum structure gives $\log\sigma_{ABS}=\log\sigma_{AS}+\log\sigma_{BS}-\log\sigma_S$ on the full space with identity extensions understood. Each earlier marginal of an exactly screened state has the corresponding property, by the vanishing chain rule terms. Iterate and substitute in the relative entropy to get

$$
D(\rho\Vert\sigma)=\mathcal C_\rho+
\sum_i D(\rho_{A_iS}\Vert\sigma_{A_iS})-(r-1)D(\rho_S\Vert\sigma_S).
$$

Each summand dominates the final marginal divergence by data processing. If the reference is the Gibbs state of the full Hamiltonian at temperature $\mathcal T>0$, the excess free energy is $k_{\rm B}\mathcal T\ln 2$ times the divergence in bits. For a marginal reference one can first use monotonicity from the full state. This is a state cost relative to a specified reference. It is neither a heat production rate nor a minimum expenditure on every reading.

**Example.** Three regions always report. Suppose 95% of inspections verify both binary facts and their order in all three, uniformly across eight words. If the joint separating system carries no information on the audit target, (3) requires at least $2(0.95)(3)-h(0.95)>5.4136$ bits of relative entropy. At perfect success the cost is six bits for the same single history.

**A repair that reaches the perfect bound.** Supply an eight-state word uniformly at the first location and two blank eight-state registers. The intervening registers are independent uniform. Use nearest-neighbour swaps to bring the word next to each target, add it modulo eight into that register and undo the transport swaps. The current word passes through earlier targets on the way to later ones. Undoing the swaps restores those targets too. Each target now holds the word. The intervening registers are unchanged and independent of it. Under a uniform reference the initial and final divergences are both six bits. Every step is a permutation. The model supplies the word, blanks, routing and schedule. It shows exactly how separated archives with a blank middle can evade the equilibrium conclusion. Running the circuit backwards consumes the copies and recovers the blanks.

## 4. Can equilibrium make a fresh, recognizable history? · E2

The bounds do not answer whether a world can spontaneously arrange all the required correlations. We try a particularly favorable local law. It has **one ordered interval** whose endpoints can move. Section 7 tests the cost of allowing a second one.

### The states and the two events

Use a line of $N$ cells with a fixed left boundary $L$ and right boundary $R$. Either phase can occupy a cell. A transition between phases can also contain a single partial state $P_x$ or an interval of completed states $C_j$. The entire list of strings is

$$
L^i R^{N-i},\qquad
L^i P_x R^{N-i-1},\qquad
L^i C_j^k R^{N-i-k}\quad(k\ge1)
$$

with nonnegative exponents. A partial label $x$ specifies which of two channels A or B changed first and the bit produced, four possibilities. The second change supplies the other channel's bit $v$. The completed word $j=(x,v)$ has eight possibilities. Reversing the arrival order while fixing the bit on each named channel gives a different word.

This list follows from nearest-neighbour constraints. $L$ may precede any symbol, $P_x$ must precede $R$, $C_j$ may precede itself or $R$, and $R$ must precede $R$. The boundary symbols are outside the $N$ cells. In particular the prohibited reset from $R$ to $L$ enforces a single interval. This hard constraint will be crucial.

Measure time in units of a bare endpoint retraction rate. Positive $\alpha,\gamma$ are dimensionless. The following rates define one autonomous continuous-time Markov generator. There is no choice of a starting date.

| Move | Rate | Reverse |
|---|---:|---:|
| With neighbours $L,R$, change the middle $L$ to $R$ | 1 | 1 |
| With neighbours $L,R$, change either middle phase to a specified $P_x$ | $1/4$ per $x$ | 1 to each phase |
| Change $P_x$ to a specified $C_{(x,v)}$ | $\gamma/2$ per $v$ | $\gamma$ when the completed cell is alone |
| Extend either end of a completed interval by one matching cell if there is room | $\alpha$ per available end | 1 per end for length at least two |

Every step is local. An empty interface can wander throughout the line. On any assembly attempt the first channel and its bit are uniform even at fixed interface and attempted site. The second bit is fair at fixed prefix when completion occurs. Their values never affect subsequent growth rates. No object retains a source word before the first event. Stochastic transition choices supply the alternatives. A deterministic microscopic explanation of these choices would require additional structure.

The weights of the three displayed kinds of individual strings are respectively $1,1/4,\alpha^{k-1}/8$. Each rate times its input weight equals its reverse rate times the output weight. Every string can reach an empty one and every interface can move, so the finite chain is irreducible. Its partition sum is

$$
Z_N=2N+1+\sum_{k=1}^N(N-k+1)\alpha^{k-1}.
\tag{4}
$$

These weights factor on the chain. For example, transitions from $L$ into $P_x$ or $C_j$ contribute $1/4$ or $1/8$ and identical adjacent completed cells contribute $\alpha$. All other allowed factors are one. Forbidden factors are zero. Equation (1) thus applies to an intervening site. The full-rank reference in (3) is a separate assumption.

### What counts as remembering the originals?

An episode begins when an empty interface acquires a prefix and ends when it next returns to an empty interface. Its events are the prefix change and the **first** completion during that episode. If completion never happens, there is no word. The process can undo completion, return to a prefix, then complete again with the same or a different bit. A replacement that happens to be identical is counted as a failure of origin.

Observe the stationary chain at an ordinary time. A cell speaks whenever it is completed, giving its current word. For the moment inspect three fixed positions $m-s,m,m+s$ where $N$ is odd, $m=(N+1)/2$ and $s>0$ is an integer with all three positions inside. These are audit locations, with no role in the transition rules.

**A useful consequence of reversal.** Conditional on any current completed string, go backward until the interval retracts to a prefix. This happens almost surely. The next jump backward from that prefix goes to an empty state at total rate 2 or to a completed cell at total rate $\gamma$. The probability that the current completion was the first in its episode is exactly

$$
\beta=\frac{2}{2+\gamma}.
\tag{5}
$$

This probability does not depend on how big the interval is, where it began or what its label says. If the completion is a replacement, the first second-channel bit agrees with the current one with probability $1/2$. Thus the probability that the word is *right* at an occupied cell is $(1+\beta)/2$, while the probability that it is the *original* is $\beta$.

### Count every inspection

At $\alpha=1$, $Z_N=(N^2+5N+2)/2$. Each possible completed interval, summing over the eight words, has weight one. There are $i(N-i+1)$ intervals covering position $i$. There are $(m-s)^2$ covering all three. Therefore

$$
d_i=\frac{i(N-i+1)}{Z_N},\quad
c=\beta\frac{(m-s)^2}{Z_N},\qquad
\min_i\frac{c}{d_i}=\beta\left(1-\frac{s}{m}\right)^2 .
\tag{6}
$$

In (6) the minimum ranges over the three inspection sites. All rejected attempts, empty states, partial states, missed readers and retractions remain in the denominator. This first audit requires three occupied sites and original events. It does not yet require three separate bodies.

At $N=1001$, $s=10$, $\gamma=1/50$, the fraction passing is **47.4066%** to the shown precision. Every local declaration predicts joint success with probability at least **95.09%**. The middle cell can predict the audit of all three by giving its word when active and silence otherwise. Its error is $d_m-c\simeq0.02444$. Equation (1) applied to the two outside reports, with success also requiring the middle to speak, gives an error bound of 0.05854 rounded up.

## 5. Let the material split into distinct bodies · E2 and E4

A single interval spanning three sites could be just one object. Give every adjacent pair of completed cells a physical bond that can form and break. A material body is a connected component of these bonds with at least two cells. There are no permanent identities. We ask for the origin of the record in each **current** body. We do not assume that the same constituents have survived since the events.

At equilibrium conditional on the completed interval, each internal bond is present independently with probability $0<p<1$. The following changes to the generator realize that law.

* Each eligible bond forms at rate $\nu p$ and breaks at rate $\nu(1-p)$ with $\nu>0$.
* An extension **always** binds the new cell and writes the same word through the new bond, still at rate $\alpha$. A terminal cell can retract only with its bond present, at rate $1/p$. Retraction removes that bond. At length one the original transition back to a prefix still applies.

For extension the equilibrium weight ratio is $\alpha p$, precisely the ratio of the new rates. Bond flips balance by the ratio $p/(1-p)$. Summing over bonds returns (4) exactly. Retraction can wait for a bond to re-form and the chain is still irreducible. Tracing a completion back through the prefix gives (5) unchanged. There is no fresh writing across an open gap. **The equal-word constraint remains across an open bond.** This ordered medium distinguishes physical disconnection of the bodies from statistical independence. It is the significant additional resource of the model.

A location speaks if it has at least one bond. This decision needs only its own incident bonds and word. Charge a failure whenever two locations belong to the same component. Also charge every lost origin as before. Write $a=m-s$, $b=1-(1-p)^2$ and $u=b-(b-p)/a$. For $s\ge3$ the exact probabilities are

$$
\begin{aligned}
d_i&=\frac{(i-1)(N-i)b+(N-1)p}{Z_N},\\
c&=\beta\frac{a^2}{Z_N}\left(bu^2-2up^s+p^{2s}\right).
\end{aligned}
\tag{7}
$$

**Proof.** Among intervals containing $i$, exactly $(i-1)(N-i)$ have neighbours on both sides, $N-1$ have exactly one neighbour and the remaining singleton cannot speak. Given coverage of all three, the left endpoint is uniform over $a$ choices and the right endpoint independently over $a$ choices. An outside location speaks with probability $u$, the middle with probability $b$. They use disjoint incident bonds. A whole gap is connected with probability $p^s$. That already ensures the two corresponding sites speak. The remaining outside site speaks independently with probability $u$. Subtract these cases for both gaps and add back the double subtraction $p^{2s}$. Multiply by (5).

For $N=10001$, spacing $s=100$, $\alpha=\nu=1$, the following are probabilities in the stationary ensemble, in percent.

| Bond probability $p$ | Rate $\gamma$ | Middle speaks | Three distinct bodies retain originals | Lowest joint success given one speaks |
|---:|---:|---:|---:|---:|
| 0.90 | 0.02 | 49.48 | 46.11 | 93.19 |
| 0.90 | 2 | 49.48 | 23.29 | 47.06 |
| 0.90 | 20 | 49.48 | 4.23 | 8.56 |
| 0.999 | 0.02 | 49.98 | 0.43 | 0.86 |

The first three rows have **identical distributions of every present physical variable**, even at the level of the complete chain. The history of the records differs. A reader needs a calibrated law to infer the probability of retaining an origin. The last row tests stronger binding. At this fixed spacing the readers are often parts of the same body.

For fixed $p$ and $s/N\to\delta\in(0,1/2)$ the first two expressions below follow directly from (7),

$$
c\longrightarrow\beta b^3(1/2-\delta)^2\,2,\qquad
\frac{c}{d_m}\longrightarrow\beta b^2(1-2\delta)^2 .
\tag{8}
$$

Thus the opportunity fraction need not vanish as the distance grows. With $r=3$ use as $S$ the union of two complete cuts, one in each gap outside the report supports. If their joint state contained no information on the audit while the first row's rates and uniform words were preserved, (3) would require more than **4.227 bits** of divergence from any full-rank exactly screening reference. The actual model leaves information across both gaps.

### Does the event do the writing?

Keep the interface, attempted sites, lifetimes and all bond choices fixed. Change the first bit, the second bit or the channel order while holding the two named channel values fixed. The move rates are label-independent, so the paired trajectories have the same eligibility. On every verified history the corresponding change appears in each of the three words. Removing extension makes separated readings from a common nucleus impossible. That removal also changes the reachable sizes.

**A rival that preserves every snapshot.** Set the pair of rates between a prefix and a singleton to zero. Draw from the same stationary mixture. Existing completed intervals can still change size and bonds can turn over. The old word now persists throughout each completed trajectory and the system cannot write any new two-event word. The present law and agreement probabilities stay the same. The mixture has acquired disconnected sectors and inherited information. A measurement of the first completion followed by a controlled change at fixed opportunities, or the observation of genuine returns to empty and subsequent new words, defeats this rival. An arbitrary collection of static photographs does not.

**What about a common arrow?** Given the complete current state, past and future are independent and have the same law outward from the cut. A successful formation in one direction corresponds to losing the two facts in reverse order in the other. The probability of passing the original audit **and** the mirrored future test is $\beta c$, about **45.66%** of all inspections in the first row. The order A then B is readable even though the same record predicts a coming loss of B then A. A preference for one temporal orientation has not been derived. Short-lived asymmetric fluctuations or two symmetry-related sectors are consistent with reversal in general.

## 6. How often does an entirely new history get through? · E2 and E4

Many inspections can land in a single long episode. Count each episode at most once, on its first attainment of simultaneous success **before its first completion is undone**. In particular, a repeated word in a later episode is a new history. At $\alpha=1$, fixed positive $\gamma$ and $s/N\to\delta\in(0,1/6)$ the successful episode rate is of order $N^{-2}$. This holds with the separate-body test for any fixed $0<p<1$ and $\nu>0$. The statement concerns growth of the entire system at fixed fractional spacing.

### First count visits of the ordered interval

Use the model without the bond requirement. The stationary flux out of the empty states into a given prefix site, summing its two possible empty neighbours and the four labels, is $2/Z_N$. From the prefix the probability of completing before returning to empty is $\gamma/(2+\gamma)$. First completions thus start uniformly at total rate $\gamma\beta N/Z_N$. This counts every failed prefix through the actual stationary flux.

After first completion, track the endpoints $[l,r]$ of the interval. Each eligible change by one cell has rate one. A singleton can additionally return to a prefix at rate $\gamma$. Wire all those returns to a source at potential zero, with conductance $\gamma$ to each singleton. Give each edge between intervals conductance one. Wire all intervals covering the three sites to a target at potential one. The harmonic potential $u(l,r)$ is the probability of hitting the target before the prefix. The source current is $C=\gamma\sum_j u(j,j)$. The desired rate $J$ is

$$
J=\frac{\beta C}{Z_N},\qquad
\frac{2s+1}{4s+1/\gamma}\ \le C\ \le\ \frac{2N}{2s+2/\gamma}
\quad(6s<N).
\tag{9}
$$

**Lower bound.** The conductance is the minimum over such potentials of the sum over unoriented edges of conductance times squared drop. Indeed the harmonic solution has zero cross term with perturbations vanishing at both terminals, and summing potential times net current gives its energy. This is the [capacity principle](https://arxiv.org/abs/0910.4088). Deleting edges decreases that minimum. For each starting site $j$ from $m-s$ through $m+s$, expand alternately left and right until reaching the target. The paths fit because $6s<N$. They are disjoint before reaching the target, since at fixed length the endpoints determine $j$. Each has resistance at most $1/\gamma+4s$. Add their conductances in parallel.

**Upper bound.** Every successful path must attain length $2s+1$. At lengths $1\le k\le2s+1$ the function

$$
f(k)=\frac{k-1+2/\gamma}{2s+2/\gamma}
$$

is one at the required length and is harmonic for two growth and two retraction moves in the interior. At length one it satisfies $2[f(2)-f(1)]-\gamma f(1)=0$. Missing growth moves at the walls only lower its generator. Stopping at return or the required length gives $u(j,j)\le f(1)$ and the upper bound. These two estimates together prove the scaling.

For a finite check, at $N=13$, $s=2$ the probability of coverage given a first completion is about 89.53% for $\gamma=1/50$ and 8.93% for $\gamma=2$. The direct hitting equations and an independent reduction of the electrical network agree as rational numbers. Neither probability is a stationary fraction.

### Put the bonds back

First keep the same coverage target, allowing any bond configuration. In the network enlarged by the bonds, give each interval with bond string $e$ its conditional product weight $\mu(e)$, and each edge the corresponding weight times rate. At a singleton the bond string is empty. Let $C'$ be the new conductance. Then

$$
\frac{C}{K}\le C'\le C,\qquad
K=\max\left(2,\frac{4(1-p)}{\nu p}\right).
\tag{10}
$$

**Proof.** A potential independent of the bonds has exactly the old energy, proving the upper bound. Conversely average a potential on each interval over its bond weights. For an extension from $X$ to $Y$, compare the average at $X$ first to that at $Y$ with the new bond forced on, then to the full average at $Y$. By Jensen's inequality and $(a+b)^2\le2(a^2+b^2)$, the squared difference is bounded by twice the mean squared extension drop plus

$$
2(1-p)^2\,\mathbb E_{\rm other\ bonds}[(f_Y(1)-f_Y(0))^2].
$$

The corresponding bond-flip energy has coefficient $\nu p(1-p)$. Each terminal bond can be counted at most twice, with the double use at length two. The return edges have unchanged energy. Sum and minimize to obtain (10).

Now require distinct nonsingleton components. This can only lower the rate. Once the interval first covers the sites, forbid all endpoint proposals for one time unit. It suffices to suppress two rate-one growth attempts and two rate-$1/p$ retraction attempts. Use independent rate-$\nu$ refreshes that set a bond to present with probability $p$, which realizes exactly the flip rates. Require at least one refresh of each of five prescribed bonds. End with one incident bond present per location and one absent bond inside each gap. These can be distinct when $s\ge3$. The probability is at least

$$
e^{-2-2/p}(1-e^{-\nu})^5 p^3(1-p)^2>0.
$$

This constant is conservative and independent of $N$. Multiplying the coverage lower bound by it, and keeping the coverage upper bound, proves the claimed order for newly successful episodes. Together with (8), this implies total time spent in success per successful episode grows as $N^2$ on average. That time can be interrupted by failures.

**How much of the same matter survives?** At any success select one present bond incident on each location and one absent bond in each gap. Suppress breaks of the three present bonds and proposals to peel either end of any of them. The interval then cannot retract through the two interior gaps. Suppress formation at the two chosen breaks as well. The three two-cell cores remain distinct and retain their words throughout time $t$ with conditional probability at least

$$
\exp\{-t[3\nu(1-p)+6/p+2\nu p]\}.
$$

This uses independent potential moves, including proposals that would have been rejected. Components may gain or lose other members. No increasing lifetime for the same intact bodies follows from increasing the lifetime of the fact.

## 7. Try to break the common medium · E2 and E4

### Change the cost of extending an interval

For fixed $\alpha<1$ the weight of intervals spanning a distance $2s$ is at most $N\alpha^{2s}/(1-\alpha)$. Divide by (4). Their fraction vanishes exponentially at fixed positive $s/N$. For $\alpha>1$, $Z_N\ge\alpha^{N-1}$, so the rate $\gamma\beta N/Z_N$ of even starting new words is exponentially small. The balanced case $\alpha=1$ is special. This competition between lifetime and replacement is related to the distinction between power-law and exponential time scales in [models of phase coexistence](https://arxiv.org/abs/2407.07832). Here we count successful new histories.

### Permit additional intervals

The most consequential constraint was forbidding $R$ followed by $L$. Relax the single-interval law at $\alpha=1$ by allowing a cut on any interior edge. A cut ends one piece with its own right boundary and starts an independent piece with its own left boundary. For a set of cuts dividing the chain into lengths $n_1,\ldots,n_{k+1}$, assign total weight

$$
\kappa^k\prod_{a=1}^{k+1} Z_{n_a}.
\tag{11}
$$

Here $\kappa$ is a relative weight per cut, **not** a cut probability. Bonds do not span cuts. This is a change to the equilibrium ensemble. We give agreement bounds valid regardless of the dynamics realizing it, without asserting a rate for that modified process.

**An inverse cubic scale.** If $\kappa N^3\to0$, the probability of any cut vanishes. Inserting one into a part of size $n$ changes its weight by $\kappa Z_iZ_{n-i}/Z_n\le\kappa Z_N$. Sum over all subsets of the $N-1$ edges. The excess over the uncut weight, in units of that weight, is at most $(1+\kappa Z_N)^{N-1}-1$.

Conversely let $\kappa N^3\to\infty$ and take any one gap between two sites at fixed positive fractional spacing. Start from any partition with no cut in that gap. There are order $N$ insertion positions in its middle half. Each produces two lengths of order $N$, so the inserted weight is at least a constant times $\kappa N^2$ times the old weight. All resulting partitions have just one cut in the gap and uniquely recover their original partition by removing it. Hence the no-cut probability there is $O(1/(\kappa N^3))$. Apply this to both gaps. The scale can also be seen in the ratio of total one-cut to zero-cut weight,

$$
\frac{\kappa}{Z_N}\sum_{i=1}^{N-1}Z_i Z_{N-i}\ \sim\ \frac{\kappa N^3}{60},
$$

using $Z_i\sim i^2/2$ and $\int_0^1 x^2(1-x)^2\,dx=1/30$. These bounds locate the crossover scale. They give no sharp phase transition at a particular finite coefficient.

When both gaps are cut, conditional on the partition and on which locations speak, the three reported words are independent uniform choices. Even agreement then has probability $1/64$ given three declarations. Thus at a nonvanishing declaration rate, joint precision given one declaration has limit superior at most **1/64** for the specified local word rule when $\kappa N^3\to\infty$. This remains an upper bound with any additional origin test. A different readout that always says the same word would have to face a separate test of balanced, genuine new inputs.

**Finite sensitivity check.** Use the three *cell* reports of section 4 at $N=1001$, $s=10$. The table shows an upper bound from agreement alone, before tests of origin or disconnection.

| Cut weight $\kappa$ | Probability of no cut anywhere | All three agree given the middle speaks |
|---:|---:|---:|
| 0 | 1 | 96.048% |
| $10^{-10}$ | 0.99830 | 96.042% |
| $10^{-8}$ | 0.85045 | 95.474% |
| $10^{-6}$ | 0.00614 | 81.738% |
| $10^{-4}$ | $3.21\times10^{-18}$ | 38.313% |
| $10^{-2}$ | $9.79\times10^{-108}$ | 1.083% |

To reproduce the calculation, let $M$ be the 14-symbol weight matrix specified below (4). Between physical cells replace $M_{ab}$ by $M_{ab}+\kappa M_{aR}M_{Lb}$. The extra term inserts a cut. Keep the outside boundary factors unchanged. Project onto a fixed completed symbol at all required locations and multiply by eight for agreement. Divide by the unrestricted sum for a probability. This is a transfer-matrix calculation, with no simulation of rare histories.

For any **fixed** $\kappa>0$ the matrix is strictly positive. The leading eigenvalue then dominates its large powers by Perron–Frobenius, giving factorization at large gaps for fixed-size windows away from the endpoints. The explicit cut argument also covers a weight tending to zero with system size. The sensitivity to forbidden transitions is consistent with the warning in [Cuesta and Sánchez](https://arxiv.org/abs/cond-mat/0306354) about one-dimensional models with hard constraints.

## 8. What survives across the eight questions

| Direction | What the calculation supports | What could still change the assessment |
|---|---|---|
| Structure and dimensions | Statistical screening predicts where a record must still be recoverable. The law can form distinct bonded pieces. | We supplied a line, end conditions and allowed transitions. Statistical cuts need not identify a unique metric, dimension or locality of influence. |
| Time | Ordered changes are readable at positive stationary yield. New successful episodes become slower with distance. | The same mechanism predicts the reverse loss. A common orientation would need a physical asymmetry or a demonstrable symmetry-breaking sector. |
| Quantum observation | A measurement on a quantum separator can predict a joint classical audit under exact screening. | The result assumes a compatible record. It explains neither why a particular outcome occurs nor the probability rule. |
| Consciousness | The reports can be produced by equilibrium matter without a premise about experience. | No test here distinguishes a conscious reporter from an equally informative mechanism. |
| Self and memory | The history can persist as bonds turn over. Three material cores can survive for a finite interval. | The identity of each body throughout the entire episode is unproved. No self-repair or personal identity criterion is supplied. |
| Limits on observers | A local declaration can be well calibrated. Every statistical separator also contains evidence of the target. | The optimal measurement can be inaccessible to a physical inhabitant. A static image does not identify the calibration. |
| Causation and agency | Varying either event or their order at fixed opportunities changes every verified copy. | Inherited correlations match every one-time distribution. No feedback policy chooses the changes. |
| Ontology | A stationary law on histories and a stochastic local generator give the same inspection statistics. | A distribution of possible histories does not explain why one is experienced. No claim of creation of fundamental information follows. |

**Judgment on unity.** The mathematical relation is between trustworthy agreement, screening and retained information. One physical model supplies formation, writing and loss with the same set of reversible moves. It succeeds by keeping an ordered medium. The stronger claim that separated matter can repeatedly retain reliable shared records while every intervening degree of freedom forgets fails under exact screening, subject to the quantitative error allowances above. The reversible register example refutes an extension of that claim to arbitrary states. Neither result selects an ontology.

### A discriminating test · E5

Fix the sites and declarations before examining the intermediate state. Count $c,d_i$ from independently audited histories, including all missed events. Use a separate sample or a specified microscopic state law to assess the **best** decoding from a complete cut. If its minimum error exceeds (1) with uncertainty included, either the supposed cut misses a common degree of freedom, the reports had a shared resource outside the model, or exact screening fails. One poor decoder does not suffice. In the quantum case bound the optimum over joint measurements, and check whether a classical audit can coexist with the required state.

In the interval model, change only $\gamma$ or compare the frozen mixture. The stationary distributions agree. Tracking the first event through a loss and a later replacement separates the predictions in section 5. Checking the next erasure as well as the previous writing tests the proposed arrow. A design using a dated external log would test the model without deriving the origin of that log.

**Next decisive question.** Can a local reversible world with many independently forming domains produce fresh, stable records after *every* separating region loses access to their contents? A prepared supply of blank states can pay the cost in (3) once. A candidate foundation must explain the source and regeneration of that resource, or demonstrate an alternative correlation structure. Count its entire cycle, including waste and reverse histories. Compare a cosmological boundary condition with a stationary phase and with correlations that persist beyond every proposed local cut. Require a difference in observable predictions before interpreting any of them as a shared temporal direction.

## 9. Evidence and limits

* **Mathematics · E2.** Equations (1)–(3) concern specified systems, reports and a compatible target. [Hayden et al.](https://arxiv.org/abs/quant-ph/0304007) (U390), [Brown and Poulin](https://arxiv.org/abs/1206.0755) (U391), [Yang et al.](https://arxiv.org/abs/0704.2236) (U392), [Ibinson et al.](https://arxiv.org/abs/quant-ph/0611057) (U393) and [König et al.](https://arxiv.org/abs/0807.1338) (U394) supply the quantum tools. The specific audit with silence and origin failures, the sharp factor in (1) and the interval comparisons are derived here. We make no claim of priority.
* **Physics · E3.** The free energy identity also appears in [Bruschi et al.](https://arxiv.org/abs/1409.4647) (U397). The specific laws here are classical stochastic models with a reversible stationary measure. The dynamics allows arbitrarily many local jumps in a finite time with small probability. It supplies neither an exact relativistic speed limit nor microscopic energy bookkeeping for a closed universe. Local equilibrium without a specified factorization does not imply exact screening. A conserved global charge, a shared reference, an inaccessible field or a noncommuting interaction can change the answer.
* **Computation · E4.** The [program](../experiments/between_records.py) checks detailed balance on a six-site chain at three biases and two activation rates, single-site screening, the seven-site bond graph, two first-hit networks, the 14-symbol transfer calculation and all 512 input and intermediate choices for the five-register repair. The [verifier](../tools/verify.py) uses a separate string grammar, network reduction, enumeration of gap endpoints and a five-class integer recursion. It also checks the inequality on a finite grid of declaration and audit probabilities. The proofs cover the unenumerated cases. Displayed nonrational numbers use decimal arithmetic with at least 60 digits in the checks and shorter rounded values in the [saved results](../experiments/between_records.json). Regenerate with the [reproduction guide](../REPRODUCING.md).
* **Alternatives and scope.** [Cuesta and Sánchez](https://arxiv.org/abs/cond-mat/0306354) (U395) and [Ptaszyński and Esposito](https://arxiv.org/abs/2407.07832) (U396) describe relevant equilibrium and kinetic precedents. The one-interval grammar, measurement rule and allowed defects matter to our scaling results. No new observation, external replication or peer review is claimed. A fundamental theory based on these rules remains **E6**, and interpreting a record as an experienced past remains **E7**.
