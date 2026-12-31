# Did the event write the records?

**Research note 45 · 1 January 2027 · v0.2.0-alpha.45**

[Figure](../figures/writing-repair.svg) · [Calculation](../experiments/writing_repair.py) · [Results](../experiments/writing_repair.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

Three pieces of matter separate after an encounter. Each carries the same answer. A later signal overwrites the three exposed ends. Cut off the original source, wait, and the earlier answer returns to all three ends. How strong is the evidence that the first encounter wrote anything?

**Even successful repair can conceal an encounter that transmitted nothing.** In a reversible model, deleting every internal change during contact preserves the full distribution at separation, the duration of contact and the results of subsequent damage and repair. The pieces that are most likely to meet already agree.

We derive a limit on writing either of two alternatives into the same material at equilibrium. We also find a way through the limit. A controlled change in which encounters go ahead allows three separately formed chains to acquire and repair the same fresh bit. In one example, at least **65.93%** of physically eligible trials work across all four combinations of two signals under the specified coupling of trials. Only about **one proposal in 5.79 billion** is eligible. The intervention supplies a detectable direction of time.

![Three spontaneously formed chains may already agree at admission. Forced admission tests actual transfer, local recovery and the cost in eligible opportunities.](../figures/writing-repair.svg)

## 1. A candidate foundation and a reason to reject it · E6

**Suppose the universe is a weighted set of histories of reversible changes in elementary relations.** Overlap of changes determines which relations interact. Persistent groups that restore their own relations after damage constitute matter. Their recurrent internal changes could serve as clocks. A signal would be a difference that survives transfer between groups. A shared past might arise if the same interactions that hold the groups together preserve one side of an encounter in each of them.

A common metric, a preferred end of history, a permanent source and a conscious reader have no primitive role in this proposal. A theory of public quantum outcomes would still have to specify the alternatives, their weights and when different observers can independently read them. Feedback from an archive could guide action. Continuity of the group could supply part of a model of selfhood. Neither proposal specifies why a physical history is experienced.

**A consequence that could defeat the proposal.** If repair at equilibrium is enough to explain a common past, material able to restore an old answer should also be able to acquire either answer through an ordinary encounter. Change the input while keeping the prior material fixed. Count refused encounters. If admission merely selects pre-existing agreement, remove all transmission and compare the entire distribution after separation. If we can rescue writing, test where the direction of the rescue enters.

[Note 44](44-reliable-past.md) showed that even the original objects can repeatedly lose a mark and get it back from the population. Here the original source becomes inaccessible, a second signal destroys every exposed copy, and restoration must occur within each separate object. We first allow arbitrary internal structure. Only then do we ask whether real changes of connectivity can supply suitable objects.

## 2. A limit on passive writing · E2

### Decide what is being counted

Take a potential encounter with common background $w$ and a fair alternative $x\in\{+,-\}$. The background has law $\mu$ independent of $x$. Include in $w$ the material configuration, the proposed participants and any other conditions needed to repeat the comparison. The probability of admission is $g_x(w)$. On admission, the encounter returns a background $v$ according to $K_x(w,dv)$. A failed admission cannot count as successful recording.

For each input, let $A_x$ be the set of return states in which the required reports all say $x$. Abstention, missing bodies and disagreement can count as failures under both inputs. The two sets must be disjoint. The reader must have no direct access to $x$. It may use a later independent pulse, delay or randomized operation. Fix that external random seed first, so the same readout function can be applied to either endpoint. Extra trajectory requirements only lower the success probability.

Define the admitted mass $r_x$, mean admission probability $R$ and observed accuracy $q$ by

$$
 r_x=\int g_x\,d\mu,\qquad R=(r_++r_-)/2,\qquad
 q=\frac{\sum_x\int g_x(w) K_x(w,A_x)\,d\mu(w)}{2R}.
$$

Assume $R>0$. Pair the two experiments at the same $w$. Let $B$ be the probability per proposal that **both** would admit and **both** would return the respective correct answers. Write $\eta=B/R$. This counts the fraction of ordinary accepted trials for which the other input would also work, in the chosen coupling. Report $B$ as well when admissions are rare.

Two separate experiments need not determine their joint counterfactual probability. The upper bound

$$
 B\le\int\min_x\{g_x(w)K_x(w,A_x)\}\,d\mu(w)
 \tag{1}
$$

holds for every coupling. At a fixed $w$ intersect two success events to get this bound. Their joint probability is at least the sum of their marginal probabilities minus one. These are the elementary marginal bounds used in [Tian and Pearl, equation 14](https://arxiv.org/pdf/1301.3898#page=3) (U374). Here admission is part of the outcome. Comparing successful admissions separately on each side can compare two almost disjoint populations.

### What counts as a passive encounter?

Consider a finite, stationary continuous-time Markov process satisfying ordinary detailed balance. All relevant state variables are even under time reversal. The boundary states have the form $(x,w)$. On entry into the contact region the input label is retained until first exit, and the same boundary identification is used on return. Arbitrary hidden changes, internal repair, assembly and breakage may occur inside. Every accessible contact ends almost surely. We sample **all** entries through the specified boundary with their stationary rates. No selection on success, dwell time or an interior event is permitted.

This permits many proposals and internal variables. If participants are chosen at random, retain their identities as port labels through the encounter and reverse the same ports. A common state-independent proposal rate and an independent fair input give the measure above. Equivalently one may use unnormalized equilibrium fluxes with a common reference measure. A fixed observation time, a trajectory with velocities reversed, an input consumed in the encounter and a first event chosen by searching the future need separate justification.

### The return law is more restrictive than symmetry alone

At fixed input let $C_{wi}$ be the equilibrium conductance from boundary $w$ to interior state $i$, the equilibrium weight times its jump rate. In a common normalization its row sums are $\mu(w)g_x(w)$. Let $L$ be the interior conductance Laplacian with killing on exit. Its diagonal includes all conductances out of each interior state. The off-diagonals are minus the internal conductances. Discard unreachable components. Its quadratic form is the sum of weighted squared differences on internal edges and weighted squares at exits. It is positive definite.

For any boundary data $f$, the expected value at exit starting from each interior state solves $Lu=C^\mathsf{T}f$ by first-step conditioning. Consequently the unnormalized joint law of entry and return is

$$
 J_x(w,v)=\mu(w)g_x(w)K_x(w,v),\qquad
 J_x=C L^{-1} C^\mathsf{T}.
 \tag{2}
$$

This includes returns to the same state. Deleting the diagonal as one might when forming a generator would invalidate the next step. See [Beltrán and Landim, section 6](https://arxiv.org/pdf/0910.4088#page=37) (U371) for the related trace process. Equation (2) gives symmetry, equal endpoint marginals and a **positive semidefinite** matrix.

Let $p_x$ be the fraction of entries in $A_x$ among admissions for input $x$. It is also the fraction of returns in $A_x$. Positive semidefiniteness applied to $\mathbf1_{A_x}-p_x$ gives $J_x(A_x,A_x)\ge r_x p_x^2$. Thus the mass entering from outside the correct set and leaving inside satisfies

$$
 J_x(A_x^c,A_x)\le r_x p_x(1-p_x).
$$

For a given $w$ at least one of the two correct sets excludes $w$. Any paired success must therefore contain at least one crossing of this type. Sum the two crossing bounds, divide by $R$ and use concavity with weights $r_x/(2R)$. The same argument averages over independent readout seeds. We obtain

$$
 \boxed{\eta\le 2q(1-q)\le \tfrac12.}
 \tag{3}
$$

If extra path tests are imposed on $B$, use the unfiltered endpoint accuracy in $q$. If one input never enters, $B=0$. The result needs neither a product law for the material nor a predetermined location for the bodies. It remains valid if the readout reconstructs the answer from a damaged object. For $M$ equally likely labels, disjoint success sets and success required for every label, each paired success needs at least $M-1$ crossings. The analogous ceiling is $M q(1-q)/(M-1)$.

High observational accuracy can make the bound much tighter. At 99% accuracy the most favorable possible fraction in (3) is **1.98%**. With completely unbiased entry, $g_+=g_-$, the return background has the same law for both inputs. Even an optimal reader then has $q\le 1/2$. These statements concern a specified way of writing, not the impossibility of memories at equilibrium.

### Check the scope with two rival return laws

**Rapid mixing.** Let a single binary report start fair. Always admit. While the contact is open, refresh the report at rate $k$ with a fair coin and release at rate one. Conditional on at least one refresh, couple the last coin to equal $x$ or $-x$ using a common fair sign. This yields $\eta=k/[2(k+1)]$ and approaches $1/2$. Coupling the same reports to identical coins regardless of $x$ instead gives zero. Both have identical marginal experiments. The ceiling is sharp as a supremum for the broad coupling question. Success in this particular coupling supplies no statistical evidence for a physical influence.

**Deterministic reversible scattering.** Equal entry and exit laws alone give $\eta\le\min(q,2(1-q))\le 2/3$, since the mass crossing in cannot exceed the incorrect entry mass. Take a fair prior report and a fair auxiliary bit. For each $x$, admit both auxiliary values when already correct and only value zero when wrong. There are three equally likely ports. Swap the wrong port with correct port one and leave correct port zero fixed. This is an involution. At auxiliary value zero both experiments work, so $B=1/2$, $R=3/4$ and $\eta=2/3$. This return matrix has a negative eigenvalue. Reversible microscopic laws can lie outside (3). This example still requires the input label to survive the encounter.

## 3. Let matter and a possible source form in the same gas · E2

Give each of $N$ interchangeable units a sign and two distinct ports. A bond runs from an available output to an available input. All pairs are possible. Self-loops and two-cycles are allowed. Each configuration $G$ is a partial injection, so its connected components are paths and rings. An isolated unit is a path of length one, with length measured in units. A free input identifies a path's head. A ring has none.

For the detached gas assign the stationary weight

$$
 \mu_D(G,s)\ \propto\ 2^{-N}\prod_{i\to j\in G} z(1+\rho s_i s_j),
 \qquad z>0,\quad 0<\rho<1.
 \tag{4}
$$

At rate $d$ per existing bond delete it. Create each compatible bond at rate $dz(1+\rho s_i s_j)$. At rate one per unit resample its sign conditional on the rest with (4). A self-loop has constant sign weight. These rules obey detailed balance. Every bond can break and the detached gas is irreducible. Thus no particular assembly, blank memory, initial magnetization or global compatibility of signs has been prepared. Conditional on the graph, different paths have independent signs with fair heads. The lengths compete for the same material. There is no claim of statistical independence of the lengths or of every event in the formation histories.

The chain and ring decomposition is classical [combinatorics of partial injections](https://arxiv.org/abs/math/0511431) (U375). [Wittmer and colleagues](https://arxiv.org/abs/cond-mat/0006465) (U376) studied competition between chains and rings in equilibrium polymers. Equation (4) uses a different, nonspatial model. Port valence already favors one-dimensional structures. The model gives an interaction graph and graph distance. It does not derive the observed spatial dimension, a limiting speed in a metric, or material constituents from nothing.

**Propose a contact.** At total rate $a$ in the detached gas draw an ordered quadruple of distinct units uniformly. The first must be a singleton and the other three must have free inputs. Otherwise the proposal fails. Free inputs necessarily belong to three separate paths. The singleton's sign $x$ is a candidate signal. No unit has a permanent role. Every isolated unit receives independent fair signs at rate one.

Admit an eligible tuple with probability

$$
 g_x(s)=\prod_{j=1}^3\frac{1+\rho x s_{j1}}{1+\rho}.
 \tag{5}
$$

Here $s_{j1}$ is the sign at head $j$. Reserve both singleton ports and the three head inputs during contact. Hold $x$ fixed. All unrestricted bond moves continue and all other signs update with the original weight multiplied by (5). Thus each head sees the same type of interaction with the singleton as with a neighbour. Release the contact at constant rate $b$, returning the participants and their unchanged port identities to the detached gas. A single simultaneous four-unit contact and at most one active contact in the gas are assumptions.

For each eligible tuple the active weight relative to the detached one is $a g_x/[b(N)_4]$, with $(N)_4=N(N-1)(N-2)(N-3)$. This proves detailed balance across entry and exit and for all allowed interior changes. The stochastic model is reversible in distribution. A deterministic microscopic universe including all random inputs and a clock has not been constructed.

## 4. An exact ambiguity about what caused the records · E2

At entry the three head signs independently match $x$ with conditional probability $p=(1+\rho)/2$. The mean admission probability given eligibility is $R_e=(1+\rho)^{-3}$. At exit the joint distribution is identical. For $\rho=0.9999999$ all three match at either specified endpoint with probability $p^3=0.999999850000007499999875$. This is a marginal statement about each endpoint.

**Delete all transmission.** Freeze every internal variable during the encounter. Keep (5), the exponentially distributed holding time and the release. The frozen law obeys the same balance equations. The distribution at entry is invariant for the full internal dynamics, and release is independent of that dynamics. Therefore for **every** contact duration the two models give the same distribution of the entire release state, including the donor. They also give the same distribution under every common test started from release alone, including isolation, damage and local repair. They can disagree on a comparison of both endpoints or successive contacts.

**Change the donor on the same material.** Before any reader is specified, (1) already gives a stronger ceiling in this gas. Integrate just the smaller admission probability. The normalized overlap of the two tilted three-head distributions equals twice the probability of a wrong majority under either tilt. With $e=1-p$,

$$
 \eta\le\frac{\mathbb E[\min(g_+,g_-)\mid\text{eligible}]}{R_e}
 =2\left[e^3+3(1-e)e^2\right]=1.49999995\times10^{-14}.
 \tag{6}
$$

This upper bound counts denied encounters. It is not a claim that an artificially opened contact would transmit poorly. A directly observable implication is that among ordinary admissions the proportion starting with a majority opposed to the donor can be at most half (6). No internal healing mechanism can turn more of those admissions into demonstrations of correcting an initially wrong majority.

**Remove the bias while retaining equilibrium.** Write $\ell=[(1-\rho)/(1+\rho)]^3$. Admit at the same probability $\ell$ for every eligible background and release at rate $b\ell/g_x$ evaluated at the current heads. This keeps the active weight and the interior interactions exactly as before. Now entry and exit are both unbiased. The chance of all three heads matching at release falls to $1/8$. Waiting longer on the favored configurations changes their occupancy, not the unbiased exit distribution. The absolute rates of this control are extremely low. Multiplying both boundary rates by the same factor preserves this conclusion.

## 5. A controlled rescue with real damage · E2, E4, E5

Start from a proposal in the detached stationary gas. For **every** eligible tuple admit the contact, leaving the interior and the original release rate $b$ unchanged. This deliberately breaks the equilibrium prescription at entry. We compare a single intervention on the original gas. A repeated drive could change the distribution of future opportunities.

1. Use both possible signs of the same singleton, with the same initial material. Hold that sign only during the contact. Check the three exposed heads just before separation.
2. At release disable further contacts, remove access to the donor and overwrite the donor and all three heads with a second, independently variable value $y$. This destroys the entire exposed copy even when the new value happens to be the same. Test the opposite sign as well.
3. Allow ordinary internal heat-bath updates. Inspect the **overwritten head itself** after an independent exponential delay of rate $c$. Score a success only when all three heads carried $x$ before overwrite and return $x$ afterward. Require the same paths throughout. Charge every proposed bond move during the contact or delay as a failure, even proposals elsewhere. No other path can resupply the old sign on a credited trial.

The single donor, each reading and the comparison are defined without a permanent identity for the units. The gate, overwriting operation, isolation and readout timing are external controls. The experiment does not ask the paths to retain $y$ too. It asks whether a later common event can destroy their exposed evidence without destroying all internal dependence on the first event.

### The spin calculation

Fix the graph initially and compare with the process in which graph changes are suppressed. For a path of $n\ge2$ units, write $m_i$ for the expected sign of site $i$. With the donor at site zero, the contact equations are

$$
 \dot m_i=-m_i+h(m_{i-1}+m_{i+1})\quad(1\le i<n),\quad
 m_0=x,\qquad \dot m_n=-m_n+\rho m_{n-1},\quad
 h=\frac{\rho}{1+\rho^2}.
 \tag{7}
$$

Multiply the two adjacent factors in (4) and normalize the probabilities for the two values of the sign. The conditional mean is $h$ times the sum of its neighbours. At a free end it is $\rho$ times the single neighbour. Each site updates at rate one. This is the linear closure of the [Glauber chain](https://doi.org/10.1063/1.1703954) (U328), also described by [Godrèche and Luck](https://arxiv.org/pdf/cond-mat/9911348#page=2) (U377). Here the endpoints switch rules. After release site one becomes a free end.

Use $x=+1$ and zero initial means. For an exponential contact of rate $b$ replace the time derivative by $b$ times the stopped mean minus $b$ times its initial value, by integration by parts. Define

$$
 A_0(t)=1,\quad A_1(t)=(1+t)/\rho,\qquad
 A_{j+1}(t)=(1+t)A_j(t)/h-A_{j-1}(t).
$$

Back substitution from the free end gives $u_i=A_{n-i}(b)/A_n(b)$ at release. Write $w_n=u_1$. In the ordinary admitted gas the corresponding means are $\rho^i$ because the initial path is already in the tilted equilibrium. Averaging the subsequent free evolution to an exponential inspection time gives weights

$$
 W_i=\frac{c\,d_i A_{n-i}(c)}
 {(1+c)A_{n-1}(c)-\rho A_{n-2}(c)},\qquad
 d_1=d_n=1,\quad d_i=\rho/h\ \ (1<i<n).
$$

Indeed the first column of the inverse stopped matrix follows the same free-end recurrence with a unit source at the first site. Multiplying by the reversible weights $d_i$ gives its first row. Multiplying by $c$ converts the inverse to a stopped expectation. Put

$$
 m_n^*=\sum_{i=2}^n W_i u_i,\quad f_n=\sum_{i=2}^n W_i\rho^i,
 \quad t_n=W_1 .
 \tag{8}
$$

The final head mean is $x m_n^*+y t_n$ for forced admission and $x f_n+y t_n$ for ordinary admission. A singleton deserves special treatment. It has no residual copy after damage. Its four coefficients are $w_1=\rho/(1+b)$, $m_1^*=f_1=0$ and $t_1=c/(1+c)$ because a free singleton is refreshed at rate one.

**Tests that remove the mechanism.** In the forced experiment freeze the interior during contact or remove the donor interaction. The initial material is identical in the two branches. Using the same update randomness, both produce identical answers for opposite inputs. If we instead freeze the heads after damage, they simply report $y$. Both tests give zero success across the two inputs. For a successful pair in the coupled process, no path can have become identical across the two inputs after separation and later diverged. Each has the same internal updates and no further access to the donor. This proves continuing physical dependence in that coupling. It does not prove continuous readability at the head, which was erased by design.

### How many opportunities does this gas produce?

Let $Z_m^{(k)}$ be the total detached weight for $m$ specified units with $k$ named inputs required to be free, summing signs with the normalization in (4). A path of $n$ units contributes $z^{n-1}$ after averaging signs. A ring contributes $z^n(1+\rho^n)$ because only the empty product and the full ring survive sign averaging. This formula includes a self-loop. Use the falling factorial $(m)_j$ and $Z_0^{(0)}=1$. Choose the component of a specified unit, or the path starting at the first specified head. Then

$$
\begin{aligned}
 Z_m^{(0)}&=\sum_{n=1}^m (m-1)_{n-1}
  \left[n z^{n-1}+z^n(1+\rho^n)\right] Z_{m-n}^{(0)},\\
 Z_m^{(k)}&=\sum_{n=1}^{m-k+1}(m-k)_{n-1} z^{n-1} Z_{m-n}^{(k-1)} \quad(k\ge1).
\end{aligned}
 \tag{9}
$$

The factor $n$ counts positions of the distinguished unit on an open path. Requiring a specified singleton removes that unit with weight one. Thus the probability of eligibility and the conditional length law of one of the three paths are

$$
 P_e=\frac{Z_{N-1}^{(3)}}{Z_N^{(0)}},\qquad
 \Pr(n\mid\text{eligible})=
 \frac{(N-4)_{n-1}z^{n-1}Z_{N-1-n}^{(2)}}{Z_{N-1}^{(3)}}.
 \tag{10}
$$

The same length law holds at passive admission because $R_e$ is independent of length. With one active contact allowed, the passive stationary flux is $a P_e R_e/(1+aP_eR_e/b)$. There is no assumption of independent proposals in time. Long material lifetimes can cause long gaps between favorable configurations. The inverse probability per proposal need not be the waiting time from an arbitrary state.

### Charge the gas for turnover, stale input and failed repair

Use independent proposal clocks of total rate at most $H=d(N+2zN^2)$ for all bond changes, thinning by compatibility and sign. Use the same proposal clocks and contact and inspection times in all comparisons. The probability charged for graph proposals is at most $\delta=H(1/b+1/c)$. The no-change spin calculation can be coupled to the true law up to the first such proposal. We subtract this loss without conditioning the stopping times on success.

For a fresh input require at least one isolated donor refresh in the preceding 16 units with no contact or bond proposals throughout that window. This is a certificate of a fresh local sign, even if the sign happened to repeat. Looking backward from a detached stationary state gives the same process by reversibility. In a construction with constant-rate attempted updates, rejected proposals are self-transitions and the isolated refresh kernel is itself reversible. The reverse no-proposal probability and the chance of a refresh give a failure probability at most

$$
 \epsilon=16(a+H)+1/8{,}000{,}000
$$

using $\exp(-16)<1/8{,}000{,}000$. The bound is uniform given an eligible endpoint and hence also valid after the gate bias. For paired interventions vary the last refresh, keeping the unaffected material fixed. The prior window belongs to the equilibrium history before the one controlled intervention.

Use bars for averages over (10), including length one. For the passive gas, with a fair second signal, a union bound gives at least

$$
 P_{\rm ordinary}\ge 1-\tfrac32[(1-\rho)+(1-\bar f)]-\delta-\epsilon
 \tag{11}
$$

per actual admission for getting all three answers right both before damage and after repair, with fresh input and persistent paths. This is still compatible with a wholly frozen contact.

For forced admission and any fixed $y$, sum the failure probabilities for $x=+$ and $x=-$. For each chain their initial reading contributes $1-\bar w$ and their final reading contributes $1-\overline{m^*}$. The term in $y$ cancels. For a stronger test use the same uniform random numbers at every heat-bath update as $y$ varies. Conditional resampling is increasing in every neighbour. For each $x$ the adverse case is $y=-x$. Success in those two cases suffices for success on all four input combinations. Hence, per eligible proposal,

$$
\begin{aligned}
 B_2&\ge 1-3[(1-\bar w)+(1-\overline{m^*})]-\delta-\epsilon,\\
 B_4&\ge 1-3[(1-\bar w)+(1-\overline{m^*})+\bar t]-\delta-\epsilon.
\end{aligned}
 \tag{12}
$$

The second line uses a specified physical coupling of hypothetical trials. The first line needs no assumption of independent errors or monotonicity of the readouts. The clock and graph failure events used for the common subtraction are shared. The common pulse and the two global times make a product of marginal success probabilities inappropriate.

### Numerical comparison

Use $N=257$, $\rho=1-10^{-7}$, $a=c=10^{-5}$, $b=10^{-6}$ and $d=10^{-16}$. These are exploratory choices with very strong alignment, long encounters and extraordinarily slow bond turnover. The unit of time gives one expected sign update per unconstrained site. Here $a$ is the rate of proposed contacts while detached. Round lower bounds down.

| Bond activity $z$ | Eligible fraction of proposals | Ordinary accuracy after both checks, per admission | Forced $B_2$ | Forced $B_4$ | Forced $B_4$ per **all** proposals |
|---|---:|---:|---:|---:|---:|
| 1 | $6.446\times10^{-7}$ | ≥75.90% | ≥51.73% | ≥24.39% | ≥$1.572\times10^{-7}$ |
| 5 | $9.292\times10^{-9}$ | ≥85.56% | ≥70.87% | ≥53.02% | ≥$4.927\times10^{-9}$ |
| 20 | $1.7264\times10^{-10}$ | ≥89.80% | ≥79.10% | ≥65.93% | ≥$1.138\times10^{-10}$ |

The strongest conditional example is also the least accessible. At $z=20$ the passive flux is about $2.16\times10^{-16}$ contacts per time unit. The conditional result for the controlled trial is compatible with exceedingly rare success in the population. The bounds are sufficient guarantees, not estimates of the true optimum. They do not order the actual success rates for different activities.

## 6. Where does the direction of time enter? · E2, E5

Compare a contact movie with its exact reflection, with equal prior odds. Exclude the later imposed damage and any preceding freshness checks. In the passive experiment every path is matched by its reverse at identical weight. Even a reader of the entire movie succeeds only half the time.

For the forced experiment the entry density relative to the passive one is $R_e/g_x$. Write $s$ and $s'$ for the boundary signs. Cancel the passive path weight against its reverse to find

$$
 \log\frac{P_F(\omega)}{P_F(\omega^{\rm rev})}
 =\log\frac{g_x(s')}{g_x(s)}
 =\operatorname{atanh}(\rho)\,x\sum_{j=1}^3(s'_{j1}-s_{j1}).
 \tag{13}
$$

This is a test of distinguishability of histories in the sense discussed by [Parrondo, Van den Broeck and Kawai](https://arxiv.org/abs/0904.1573) (T20). We do not identify it with a measured heat cost. The relative entropy of the forced entrance law from the passive entrance law is $-\tfrac32\log(1-\rho^2)$ nats, obtained by averaging $\log(R_e/g_x)$ under three independent fair heads. The detached gas was in equilibrium. Switching on a contact without its ordinary selection bias prepares an atypical distribution **for the coupled interaction**.

**Three levels of access.** Under forced admission the probability that all heads match the donor starts at $1/8$ and ends at least at $L=1-\tfrac32(1-\bar w)-H/b$. The probability they agree with each other starts at $1/4$ and ends at least at $L$. If only the final displayed frame is checked, declare forward when it passes the corresponding agreement test. The reverse movie ends at the original start. At $z=20$ this gives the following success rates.

| Information available | Passive movie | Forced movie |
|---|---:|---:|
| Donor and three head signs | 50% | ≥93.73% |
| Three head signs with donor hidden | 50% | ≥87.48% |
| One head's two endpoint signs with donor hidden | 50% | **Exactly 50%** |

The last equality follows from global sign symmetry. The pairs $(+,-)$ and $(-,+)$ are equally probable, and equal pairs are their own reflections. It holds even when the other heads jointly carry strong evidence for an orientation. This is a restriction on two signs. A full local time series, other internal sites or a separate clock might do better. The three-head test assumes access to the joint reports and a way to compare signs. No such central reader is built into a path.

Thus an orientation can reside in **correlations between records** while each individual endpoint pair contains no directional information. A common direction inferred by pooling data is a weaker achievement than three separated observers independently knowing the direction. Even this pooled effect here is supplied by the choice of contact ensemble. The frozen rival also loses it under forced admission, since both endpoints then coincide.

## 7. What survives across the eight directions?

| Direction | Consequence for the foundation | Remaining test |
|---|---|---|
| 1. Structure and dimension | One weight governs connectivity and alignment. Independent path signs emerge conditional on the graph. | Explain ports, admissible encounters, distance, spatial dimension and the observed forms of matter. No metric separates these paths. |
| 2. Time | Passive histories have no statistically preferred orientation. Preparing the contact supplies a strong arrow in joint readings. | Obtain a clock and independent local orientation without an externally chosen start or common test. |
| 3. Quantum measurement | Several records can agree, survive damage and still be compatible with zero transmission during contact. | Derive the measurement dynamics, probability law and definiteness. The paired-input test is classical and assumes jointly specified alternatives. |
| 4. Conscious experience | The different levels of directional access are properties of physical reports alone. | Find an independently testable consequence of an account of experience. No variable here measures it. |
| 5. Self and memory | A path can restore its own overwritten head from remaining internal evidence. | Show persistence through substantial turnover and simultaneous retention of a sequence. Intact links for a long time are costly here. |
| 6. Observer access | The three-head record distinguishes orientation while any single head's two endpoint signs fail. | Derive a reader capable of comparing reports, remembering the comparison and discovering provenance from within. |
| 7. Causation and choice | Intervention on admission separates writing from selection. A second intervention isolates repair. | Include the apparatus, its resources and its choice of intervention in the closed history. |
| 8. Ontology | Identical reports and recovery can accompany different physical histories. | Derive a history measure and an account of why a particular history is experienced. Neither follows from a successful readout. |

**Verdict.** Passive repair alone fails as a sufficient explanation of the reliable writing of either input under (3). This rules out a route to the proposed foundation, including arbitrary hidden repair within that class. It leaves open reversible scattering, inputs created or consumed inside encounters, multiple ports with different reversed labels, initial resources, long-range order and quantum histories. The controlled rescue demonstrates local repair and genuine sensitivity using the same interaction. Its timing and admission bias explain the directional evidence. They are still assumptions. A common mathematical description survives. The calculations establish no common origin of matter, subjective time and consciousness.

**Next decisive test.** Replace the preserved donor with a sign created in the interior of a collision and carried away by distinct outgoing structures. Require an equally explicit reverse experiment in which the incoming structures are selected without knowing the sign. Track all material and control variables. Can each separated body recover the event **and** distinguish local order from its own retained history, before the bodies pool anything? Count the opportunities in both temporal directions and remove transmission while retaining the collision statistics. A single reversible exchange of an unobserved incoming sign can masquerade as the creation of information. Comparing complete incoming states and the fate of the outgoing donor is essential.

## 8. Reproduction and limits of the evidence

The [program](../experiments/writing_repair.py) uses integers for (9) after scaling weights by $10^{7m}$ and rational arithmetic for (7)–(8) at each length from 1 to 254. It rounds each bounded response down at 27 decimal places before mixing and adds an outward unit for the adverse damage term. The [saved results](../experiments/writing_repair.json) display 24 decimal places, with upper bounds rounded up. All numerical examples are exploratory model calculations. No samples were selected from observations.

The [separate verifier](../tools/verify.py) uses a different counting argument. Expand the ring factor $1+\rho^n$ by marking a subset of complete rings. Their $j$ vertices form an arbitrary permutation avoiding the $k$ free inputs. On the remaining vertices choose the domain and range of size $i$ and a bijection. This gives

$$
 Z_m^{(k)}
 =\sum_{j=0}^{m-k}\binom{m-k}{j} j!(\rho z)^j
 \sum_{i=0}^{m-k-j}\binom{m-j}{i}\binom{m-k-j}{i}i! z^i .
$$

The verifier solves the stopped equations by tridiagonal elimination at 72 decimal digits. It also builds all 16 sign states of a four-unit path from their conditional probabilities, checks detailed balance, solves the full probability evolution for both donor signs and both overwrites, and checks the results against the reduced equations. This independent implementation exposed a singleton error during development. A damaged singleton can forget the second signal before inspection. The corrected coefficient is included in all results. High-precision agreement checks the calculation, while the rational arithmetic supplies the bounds.

The sources [U371](../evidence/sources/U.md#u371) and [U374–U377](../evidence/sources/U.md#u374) identify prior theory and the scope of its use. The study makes no priority claim for the return construction, bounds from marginal probabilities, spin dynamics, combinatorics or time-reversal method. Equations with stated hypotheses are conditional mathematics (E2), evaluated examples are computations (E4), and the proposed controls distinguish specific models (E5). The foundation remains a conjecture (E6). The interpretation of experience and reality remains philosophical here (E7). No new experimental data, replication by another group or external peer review are claimed.
