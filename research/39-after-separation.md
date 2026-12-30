# Can matter write a shared record and keep it after separation?

**Research note 39 · 30 December 2026 · v0.2.0-alpha.39**

[Figure](../figures/after-separation.svg) · [Program](../experiments/after_separation.py) · [Results](../experiments/after_separation.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

Two objects meet and bind. While they are together, a shared dial turns. They split, each carrying its own dial. Each can now move without reading the other's dial. Later, far apart, both can often tell us which half of the circle the pointer occupied when they separated.

**Who knew when to look?** In one two-dimensional example, among pairs that reach the required distance without rejoining by a scheduled inspection, both give the right answer **80.96%** of the time. Start instead at a random time when the two objects are separate. Even someone who sees the entire current system and knows the law has at most **50.431%** success in guessing the answer to that one question.

There is a second difficulty. Lock the shared dial throughout contact. Then the two objects were already in agreement before they joined. This change leaves the entire statistical record from a single split through the next detached journey intact. We give a test that distinguishes the histories if evidence from before the split is available.

![Changing the motion during contact alters whether the outgoing value is new. The detached readings have identical statistics. An inspection timed from the split and an untimed snapshot have different predictive power.](../figures/after-separation.svg)

## 1. The proposed foundation and its possible defeat · E6

**Suppose the primitive objects are local reversible changes and constraints on which changes can occur together.** Give complete histories an equilibrium weight with no preferred endpoint. Stable arrangements of changes would be matter. The cost and range of disturbing them might determine geometry, recurrent transitions might measure duration, and occasional contact might both renew the arrangements and write common memories into them. The direction in which such memories accumulate might define a common past.

A law of that kind would have to explain how separate records of a measurement become accessible, how feedback on them permits agency, and how a self can persist through turnover. It would still have to derive quantum outcome probabilities and say why anything is experienced. The proposal supplies no dimension, fundamental clock or conscious reader at the outset. The test model below supplies several of these physical structures explicitly. It tests a consequence of the proposal.

**What could defeat it?** If the same stability that stores a fact prevents a new fact from entering, a protected phase alone cannot do both jobs. Even if a change of motion solves the writing problem, the explanation of a common past fails if internal readers need a list of recent events to find the records or if the reversed account predicts the same evidence. An alternative foundation with a special boundary and a supply of prepared memories pays an explicit cost for that information. A stationary account needs to explain what replaces it.

[Note 37](37-living-traces.md) allowed fragments to separate and lost all evidence in their combined signs. [Note 38](38-fresh-events.md) allowed fresh, ordered readings at a distance, but both readers touched the same extended domain. Here the common material can disappear completely. We count opportunities to read it both from the event and from the present.

## 2. How much must the dynamics change at contact? · E2

A mark must be easy to change during contact and hard to change in storage. We first make this statement quantitative without choosing a dimension or a fixed duration.

Take a finite stationary Markov chain. It alternates between connected states $C$ and detached states $D$. A switch across the interface preserves a label $z$. There is one boundary state for each label on either side, and the stationary probability flux across each such link is $J\nu(z)$ **in each direction**. Here $\nu$ is a probability distribution of labels at switches, and $J$ is the total probability per step of a switch in one specified direction. Only positive-weight states and links are included. Every state can leave its side. Internal states, waits and returns to the boundary without switching are allowed.

Write $\pi_b$ for the conditional stationary distribution on side $b$ and $\tau_b=\Pr(b)/J$ for the mean number of steps there per visit, including the step out. The latter is time spent divided by number of departures. Let $K_b$ send a function of the exit label to its conditional mean given the entrance label. Both labels have distribution $\nu$. For a real mark $f$ with zero mean and unit variance under $\nu$, put

$$
 v_b=1-\langle f,K_b f\rangle_\nu
 =\tfrac12\,\mathbb E[(f_{\rm exit}-f_{\rm entry})^2].
$$

For an unbiased sign, $v_b/2$ is its probability of changing. A fresh fair sign requires $v_C=1$. Independence from the **full** entry and duration is stronger. Retention up to reunion requires small $v_D$. A value can change and change back, so this last test concerns endpoints only.

### A sharp comparison

Form $L_b$ with off-diagonal entries $-\pi_b(i)P(i,j)$ for distinct internal states of side $b$, including its boundary, and set the diagonal for zero row sums. Column sums vanish by flux balance. First take symmetric internal flows. Define the energy needed to impose a boundary pattern $f$ by

$$
 \mathcal G_b(f)=\min_{g|_{\partial b}=f} g^\top L_b g .
$$

The two interiors need not have the same shape. If $\mathcal G_C(f)\le\kappa\mathcal G_D(f)$ for **every** boundary pattern, put $H=\max(1,\kappa\tau_C/\tau_D)$. Then

$$
 \boxed{\displaystyle
 v_C\ \le\ \frac{H v_D}{1+(H-1)v_D}.}
 \tag{1}
$$

Thus to get $v_C\ge0.99$ and $v_D\le0.01$ requires a factor of at least **9,801** in conductance times mean duration. Comparable mobility and comparable exposure cannot give this contrast. When the interiors coincide, comparing individual edge flows already gives a sufficient comparison of the energies.

**Proof.** Suppress $b$. Let $W$ be diagonal with entries $\nu$ on the boundary and zero elsewhere, and extend $f$ by zeros to $F$. The first-step equations for the predicted exit mark $u$ are

$$
 (W+\tau L)u=WF,\qquad u|_{\partial b}=Kf .
 \tag{2}
$$

Indeed the conditional mass times the probability of exiting at $z$ is $\nu(z)/\tau$. Multiplication of the first-step equations by $\tau\pi_b(i)$ gives (2). Removing the interior by minimization gives the boundary matrix $T$ defined by $\mathcal G(f)=\langle f,T f\rangle_\nu$. In coordinates it is the Schur complement of $L$ divided row by row by $\nu$. The interior block is positive definite since every component reaches an exit. Hence $T$ is positive semidefinite in the $\nu$ inner product and $K=(I+\tau T)^{-1}$.

Inversion reverses positive definite order. This follows by conjugating the inequality with the inverse square root of the smaller matrix and inverting its eigenvalues. Thus $K_C\succeq(I+H\tau_D T_D)^{-1}$. In the spectral distribution of $\tau_D T_D$ weighted by $f$, set $y=x/(1+x)$ for eigenvalue $x$. The mean of $y$ is $v_D$. The upper bound for $v_C$ is the mean of $Hy/[1+(H-1)y]$, a concave function for $H\ge1$. Jensen's inequality gives (1). In particular $0\le v_b\le1$.

**Motion with a velocity.** Physical reversal can reverse a velocity, so symmetric internal flows are an extra assumption. Write $L=S+A$ for the symmetric and skew parts and $B=W+\tau S$. The symmetric part of $(B+\tau A)^{-1}$ equals

$$
 [B+\tau^2 A^\top B^{-1}A]^{-1}.
$$

To see this, factor out $B^{1/2}$ and average $(I\pm Z)^{-1}$ for $Z=\tau B^{-1/2}AB^{-1/2}$. The result between the inverse square roots is $(I-Z^2)^{-1}$. Here $B$ is positive definite by accessibility of exits. The scalar $\langle f,K f\rangle_\nu$ uses only this symmetric part in (2). Consequently (1) still holds if the comparison uses the energies of

$$
 L^{\rm eff}=S+\tau A^\top B^{-1}A .
$$

The extra term depends on the exits. Comparing just the rates of undirected moves can miss the effect of persistent motion.

### Equality without a common write

Let each side contain all four configurations of two signs with equal weights. Switch with probability $\sigma=1/256$ only at $++$ or $--$, preserving both signs. In $C$ redraw both independently with probability $c=99\sigma$. In $D$ redraw the first alone with probability $\delta=\sigma/99$ and the second alone with the same probability. These alternatives and switching are disjoint. Otherwise wait. The chain is symmetric. Both mean durations equal $2/\sigma$.

The sign on the two matching states extends harmonically by zero to the mismatches, by exchange and sign symmetry. Its two energies are $c/2$ and $\delta/2$ under the conditional uniform weights. Constants have zero energy, so the comparison factor is $c/\delta=9801$. Equation (2) gives correlations $\sigma/(\sigma+c)$ and $\sigma/(\sigma+\delta)$. The respective probabilities of changing are **49.5% and 0.5%**, attaining (1). A shared schedule and a test for equality selected the two outputs. Neither redraw transmitted its bit to the other. This example rules out inferring a common signal from a favourable change and retention score alone.

## 3. What can the whole present tell us? · E2

Now sample at an ordinary stationary time conditional only on being detached. Put all of the detached state at the reader's disposal. Set $u(i)$ equal to the conditional expectation of the **last split** mark given the present state $i$. Looking backward from $i$ reverses every internal flow by Bayes' rule. The exit flux on the backward path is the entrance flux on the forward path, equal to the same $J\nu$. Thus $u$ solves (2) on $D$ with $L_D^\top$ in place of $L_D$. Let $K_D^-$ be the corresponding boundary map. It is the adjoint of $K_D$ under $\nu$, since it interchanges the two ends of the same sampled visit. No symmetry of motion inside either phase is required.

Block exits by converting them to waits and average this reflecting chain with its stationary reverse on $D$. Let $\lambda$ be the spectral gap of that average, equivalently the best constant in $\lambda\,{\rm Var}_{\pi_D}(g)\le g^\top S_D g$. For several conserved sectors take the smallest sector gap and assume $u$ has zero conditional mean in each sector. This holds, for example, if a sign-exchanging symmetry acts within each sector. Write $\mathcal S_D=\mathbb E_{\pi_D} u^2$. Then

$$
 \boxed{\displaystyle
 \mathcal S_D\le \frac{v_D(1-v_D)}{\lambda\tau_D}
              \le \frac{1}{4\lambda\tau_D}.}
 \tag{3}
$$

**Proof.** The spectral gap gives $\lambda\mathcal S_D\le u^\top S_Du=u^\top L_D^\top u$. Multiply the backward version of (2) by $u^\top$. With $a=\langle f,K_D^- f\rangle_\nu=\langle f,K_D f\rangle_\nu=1-v_D$ this gives

$$
 \tau_D u^\top S_Du
 =a-\|K_D^-f\|_\nu^2\le a-a^2
$$

by Cauchy–Schwarz. This proves (3). For a sign, optimal success is $(1+\mathbb E|u|)/2\le(1+\sqrt{\mathcal S_D})/2$. A proposed internal trigger based on the present state can select a fraction $p$ of detached times. Even then the success bound is $(1+\sqrt{\mathcal S_D/p})/2$, capped at one, by applying Cauchy–Schwarz to the selected times. Randomized selection independent of the past given the present works the same way.

**Check with a current.** Use three equally weighted labels on each side. At every step switch sides without changing label with probability $1/2$, otherwise advance around a three-cycle in $D$ and retreat in $C$. If $P$ advances by one, $K_D=(4I+2P+P^2)/7$ by summing a geometric series. The past uses $P^\top$ instead. On centered marks $I+P+P^2=0$, so $a=5/14$ and $\mathcal S_D=1/7$. Here $\lambda=3/4$, $\tau_D=2$ and $\lambda\tau_D\mathcal S_D=42/196\le45/196=a(1-a)$. Past and future have different conditional laws even though the bound works in both directions.

This bound relates **how long the bodies are apart**, **how quickly they lose distinctions** and **whether an internal observer can recognize the last shared fact**. In a sequence with $\lambda\tau_D\to\infty$, every trigger that retains a positive fraction of times fails. A record elsewhere, a slow collective variable, a broken symmetry or a different law of returns could change this argument. Any physical age indicator belongs in the present state and can change its gap. An external instruction to look soon after a split uses more information than this state.

## 4. A reversible model with complete separation · E2

We test a repair. Let contact change how the same internal coordinate moves. A steady rotation during contact can explore the circle quickly. Once detached, the two coordinates wander slowly. No blank register, incoming message or special starting date is imposed. The test concerns retention at an independent delay. It does not require unchanged answers all the way to reunion as in (1).

Give each potential carrier a coordinate $z=(x,\theta)$, with $d\ge1$ spatial coordinates and a dial $\theta$, all periodic with $N$ values. Set $m=d+1$, $V=N^m$, and take $N\ge8$ divisible by four. The dial is an internal coordinate. It adds one matching condition for fusion. The model has a velocity $v=\pm1$ and the following two kinds of state.

* In $D$ there are two carriers with coordinates $z_A,z_B$. The first carries the inert $v$. With probability $1/2$ choose one carrier, one of its $m$ coordinates and a sign, all uniformly, and move by one unit. If $z_A=z_B$, allow a separate probability $h=1/4$ of joining as $C(z_A,v)$. Otherwise use the remaining probability to wait.
* In $C$ there is a single shared $z$ and the velocity $v$. Split with probability $\gamma=N^{-5/4}$ into $D(z,z,v)$. Conditional on staying, keep $x$ fixed. With probability $1/2$ advance the dial one step in direction $v$, with probability $b=1/N$ flip $v$, and otherwise wait.
* The **diffusive control** replaces the directed step by a fair choice of either direction, leaving flips intact. The **locked control** replaces the step with a wait. Everything about detached motion and fusion is unchanged.

One transition moves at most one lattice spacing. The fusion rule tests a coincidence locally and the split returns two equal coordinates at that location. Weight each detached state by one and each connected state by $h/\gamma$. Under reversal $R$ flip $v$. Every edge then satisfies

$$
 \pi(i)P(i,j)=\pi(Rj)P(Rj,Ri).
$$

For directed motion the reversed step has the opposite velocity. A flip reverses into itself, and at the interface the unnormalized flux is $h$ each way. The law is stationary and invariant on reversing complete paths with the velocity correction. Counting $2V^2$ detached and $2V$ connected states gives

$$
 J=\frac{h\gamma}{V\gamma+h},\qquad
 \tau_C=1/\gamma,\qquad \tau_D=V/h .
 \tag{4}
$$

**What this buys and costs.** There is one stationary law, with two kinds of motion. The potential carriers, their matching alphabet, the common zero of the dial, the split rule, a preferred spatial grid, a step counter and stochastic choices all enter the law. The separated carriers have distinct physical coordinates and no material link or signal between them. A common scheduler chooses which one moves. Conditioning on avoiding reunion also correlates the paths. Neither full statistical independence nor self-repair is claimed.

The equilibrium weight ratio could be represented by an energy difference $E_C-E_D=-k_{\rm B}T_{\rm bath}\log(h/\gamma)$ in contact with a bath. Changing size changes this ratio. A complete microscopic dynamics of the bath and all choices has yet to be supplied. Reversibility here is a statement about path probabilities. It does not prove that a deterministic, closed universe generates these probabilities or new information.

### A reader without a clock

Take $X=f(\theta)$ at the last split, where $f=+1$ on $0,\ldots,N/2-1$ and $-1$ elsewhere. It is a question about the outgoing state. The reflecting detached walk has eigenvalues given by averaging the cosines of its $2m$ Fourier coordinates with weight $1/(4m)$ each and adding $1/2$. Thus

$$
 \lambda=\frac{1-\cos(2\pi/N)}{4m},\qquad
 \mathcal S_D\le\frac{h}{4N^m\lambda}.
 \tag{5}
$$

Translation of both dials by half a turn reverses the mark within each velocity sector. In two spatial dimensions at $N=512$, (5) gives **at most 50.431%** for the best possible guess. It allows both positions, both complete dials, the velocity, the law and arbitrary computation. The rate of being right tends to one half in every fixed $d\ge2$ since $N^m\lambda$ grows as $N^{m-2}$. An extension requiring all $r$ detached carriers to coincide before fusion would have $\tau_D=V^{r-1}/h$ and gap $(1-\cos(2\pi/N))/(2rm)$ for the same single-move schedule. Adding copies by requiring a rarer joint encounter can make the problem worse.

In one spatial dimension $m=2$, and the first inequality of (3) is needed. The two-coordinate relative walk returns to zero infinitely often on the infinite lattice. Indeed its discounted return sum diverges logarithmically as the discount tends to one, as in section 6. With a nonzero chance of never returning, the strong Markov property would instead give a geometric number of visits with finite expectation. At every visit there is a fixed probability of fusion, so fusion eventually occurs almost surely. For any fixed step limit the torus has the same initial return statistics for sufficiently large $N$. The chance a uniform starting dial changes half within that limit tends to zero. First choose the limit to make nonfusion unlikely, then let $N$ grow. Thus $v_D\to0$, and (3) again gives $\mathcal S_D\to0$.

So **even near-perfect agreement at successive contacts** can coexist with losing the last shared value at a typical moment. Short returns dominate the contact count. Long journeys occupy most of the time. For a single carrier, common translation symmetry makes its absolute position and phase uniform at every detached age. The inert velocity is also independent of age. None of these single-carrier observations can select recent splits.

## 5. Can the contact actually write? · E2

Start at an equilibrium fusion and end at the next split. Let $T$ be the number of intervening nonsplit steps, with probability $\gamma(1-\gamma)^t$ at $t\ge0$. The entry state is uniform over $z,v$. Each of the three internal rules preserves that distribution conditional on every fixed $T$. Thus **the joint law of the duration, split state and entire following detached path through the next fusion is identical** under all three rules. This comparison excludes the entry and the intervening connected path. A sequence of successive contacts can reveal differences.

Hold the full entry and $T$ fixed. Independently redraw only the internal motion twice. For the two outgoing signs $X,X'$ define

$$
 \mathcal R=\mathbb E\!\left[\mathbb E[X\mid z_{\rm in},v_{\rm in},T]^2\right],
 \qquad
 \Pr(X\ne X')=\tfrac12(1-\mathcal R).
 \tag{6}
$$

Conditional independence proves the second identity. The optimal predictor using entry and duration succeeds with probability at most $(1+\sqrt{\mathcal R})/2$. Conditioning on duration removes apparent novelty due only to an unknown stopping time. The locked dial gives $\mathcal R=1$ exactly.

For $u_k=2\pi k/N$ the squared Fourier weights of the half-circle sign are $w_k=4/[N^2\sin^2(\pi k/N)]$ for odd $1\le k<N$ and zero otherwise, by summing the two half-circles as geometric sums. They add to one. On $e^{iu_k\theta}(x+i v y)$ the nonsplit transition acts on the coefficient pair by

$$
 B_k=\begin{pmatrix} a&-s\\ s&a-2b\end{pmatrix},
 \quad a=(1+\cos u_k)/2,\quad s=\sin(u_k)/2.
$$

Use $s=0$ in the diffusive control. Orthogonality of the angular modes and averaging both velocities give

$$
 \mathcal R=\sum_{k\ {\rm odd}}w_k\gamma\sum_{t\ge0}
       (1-\gamma)^t\,\|B_k^t(1,0)^\top\|^2 .
 \tag{7}
$$

For directed motion write $B_k=(a-b)I+Z$. Then $Z^2=-(s^2-b^2)I$. The odd modes have $|s|\ge2/N$ since $N$ is divisible by four. The two eigenvalues have squared modulus $a(1-2b)\le1-2b$. The ratio $\|Z\|/\sqrt{s^2-b^2}=(|s|+b)/\sqrt{s^2-b^2}$ is at most $\sqrt3$. Expanding the power into a cosine times $I$ and a sine times $Z/\sqrt{s^2-b^2}$ bounds the squared norm in (7) by $(1+\sqrt3)^2(1-2b)^t$. Hence $\mathcal R=O(N\gamma)\to0$.

In the diffusive control the root mean square displacement is $O(\gamma^{-1/2})=o(N)$. For a uniform entry angle and signed displacement $j$ independent of it the crossing probability is at most $2|j|/N$. The entry sign predicts the exit with vanishing error. Cauchy–Schwarz applied to that correlation gives $\mathcal R\to1$. Directed motion makes the outgoing sign new relative to the declared input. The origin of the random choices themselves remains open.

## 6. Inspect the carriers after a split · E2

We now give the reader a timing advantage. Start at a random split, independently draw a delay with probability $\mu q^t$ at $t\ge0$, where $\mu=N^{-3/2}$ and $q=1-\mu$. At inspection let $E$ require **no fusion** through that delay and cyclic separation along the first spatial axis of at least

$$
 \ell=\left\lceil \frac{1}{2\sqrt{m\mu}}\right\rceil .
$$

The readers report the halves of their own dials, $A$ and $B$. They do not read each other or the delay. The audit supplies the delay and decides eligibility. Write $F=\Pr(E,A=B=X)$. We want both $F$ and $F/\Pr(E)$. Correctness is evaluated at this inspection. No continuous storage up to reunion has been assumed.

### Relative motion and reunion

The relative coordinate $z_A-z_B$ starts at zero and, before accounting for fusion, follows a lazy walk $Q$ with wait probability $1/2$ and step probability $1/(4m)$ for each signed axis. Fusion removes $h$ from the wait at zero. To track the accumulated dial displacement of the first carrier, multiply each free step by $\exp(iu_k\Delta\theta_A)$. For frequencies $p_j=2\pi n_j/N$ this gives the Fourier multiplier

$$
 \widehat Q_k(p)=\frac12+
 \sum_{j=1}^d\frac{\cos p_j}{2m}
 +\frac{\cos(p_m+u_k)+\cos p_m}{4m}.
$$

The zero tilt gives the original walk. Define

$$
 G_k=\frac1V\sum_p\frac1{1-q\widehat Q_k(p)},\qquad D_k=1+qhG_k .
$$

For $M=I-q Q_k$ the relevant starting row of the killed resolvent is

$$
 \langle 0|(M+qh|0\rangle\langle0|)^{-1}
 =\langle0|M^{-1}/D_k .
$$

Multiplication by the matrix on the left verifies the identity because $\langle0|M^{-1}|0\rangle=G_k$. This sums **all** returns before the inspection. Survival alone has probability $1/D_0$.

Let $c=q/(2m)$, $\delta=\mu+qB_0$ for a nonnegative offset $B_0$, $r=\sqrt{\delta(\delta+2c)}$ and $u=c/(\delta+c+r)$. The distant part of the one-coordinate sum is

$$
 \begin{aligned}
 H(B_0)&=\frac{\mu}{N}\sum_{p_1}\sum_{j=\ell}^{N-\ell}
 \frac{\cos(p_1 j)}{\delta+c(1-\cos p_1)}\\
 &=\frac{2\mu u^\ell(1-u^{N-2\ell+1})}
 {(1-u)r(1-u^N)} .
 \end{aligned}
 \tag{8}
$$

The inverse on the line is $u^{|j|}/r$, as substitution in the three-term difference equation verifies. Summing its periodic images gives $(u^j+u^{N-j})/[r(1-u^N)]$ on the cycle. Summing over the specified distances yields (8).

### Two kinds of correlation

Averaging over the uniform common dial turns a product of two signs into the Fourier sum of their displacement difference with weights $w_k$. For $AB$ this difference is the relative dial itself. Its Fourier offset is $b_k=(1-\cos u_k)/(2m)$ and there is no path tilt. For $AX$ it is the first carrier's own displacement. The tilt changes both the offset and the return sum. Summing over the unrestricted coordinates selects their zero modes after the tilt. Exchange symmetry of the detached motion gives the same answer for $BX$. Therefore

$$
 \begin{aligned}
 \Pr(E)&=H(0)/D_0,\\
 \mathbb E[AB\,\mathbf1_E]&=\sum_{k\ {\rm odd}}w_k H(b_k)/D_0,\\
 \mathbb E[AX\,\mathbf1_E]&=\sum_{k\ {\rm odd}}w_k H(b_k/2)/D_k,\\
 F&=\tfrac14\{\Pr(E)+\mathbb E[AB\,\mathbf1_E]+2\mathbb E[AX\,\mathbf1_E]\}.
 \end{aligned}
 \tag{9}
$$

The last line expands $(1+AX)(1+BX)/4$. Multiplying separate accuracy estimates would discard shared errors and selection by reunion.

### Limits at growing distance

For $B_0=0$, $1-u\sim2\sqrt{m\mu}$, $u^\ell\to e^{-1}$ and $u^N\to0$. Thus $H(0)\to e^{-1}$. Near zero frequency the denominator of $G_0$ is asymptotic to $\mu+|p|^2/(4m)$. The logarithmic derivative of the integrand in norm is bounded by a constant times $\mu^{-1/2}$, using $1-\cos p$ comparable to $p^2$ on $[-\pi,\pi]$. Each grid cell therefore changes the integrand by a relative $O(1/(N\sqrt\mu))=o(1)$. This justifies replacing the sum by the normalized integral even at the singularity.

For $m=2$, radial integration of $1/(\mu+|p|^2/8)$ with measure $d^2p/(2\pi)^2$ gives $G_0\sim(2/\pi)\log(1/\mu)$. Taylor errors of order $|p|^4+\mu |p|^2$ in the denominator contribute a bounded integral. For $m\ge3$ the singularity is integrable and $G_0$ has a finite positive limit. Consequently

* In one spatial dimension $\Pr(E)$ is of order $1/\log N$.
* In every fixed spatial dimension $d\ge2$, $\Pr(E)$ tends to a positive constant.
* In **all** these cases $F/\Pr(E)\to1$. Each carrier's free dial displacement has mean absolute value $O(1/\sqrt\mu)$ by its second moment. Removing paths by fusion cannot increase the unconditioned error mass. A union bound for both half-circle crossings gives $\Pr(E)-F=O(1/(N\sqrt\mu))=o(\Pr(E))$.

For a paired test of writing and reading, use two internal motions as in (6), then give them the **same** detached moves and delay. Translation cancels out of the relative trajectory. Eligibility is identical and independent of whether $X$ changed. Conditional on $E$, the probability that the answer changes and both carriers correctly report their own answer on **both** runs is at least

$$
 \max\{0,(1-\mathcal R)/2-2(1-F/\Pr(E))\}.
 \tag{10}
$$

This is a union bound, with a limit of one half for directed motion and zero for the other two rules. It distinguishes sensitivity to what happened during contact from two carriers simply repeating old answers. It is a paired intervention on the model. An isolated reader receives no such second run.

## 7. What the numbers count · E4

The following are rounded probabilities computed from (4)–(9). The change column reports (6) for directed motion. The next four columns are the same for **all three** contact rules. The final column is a ceiling for an optimal single guess from the full current detached state at a stationary time.

| Spatial dimensions | $N$ | Distance | Changed on replay | Still detached | Also far | Both right given both tests | Both tests and both right per split | Untimed ceiling |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 128 | 14 | 43.17% | 42.05% | 15.40% | 67.77% | 10.43% | 57.96% |
| 2 | 128 | 11 | 43.17% | 57.60% | 22.12% | 73.52% | 16.26% | 50.86% |
| 3 | 128 | 10 | 43.17% | 61.84% | 22.75% | 76.80% | 17.47% | 50.09% |
| 2 | 512 | 32 | 44.72% | 57.13% | 20.73% | 80.96% | 16.78% | 50.43% |
| 1 | 2,048 | 108 | 46.06% | 32.89% | 12.11% | 83.65% | 10.13% | 57.96% |

For $N=512$ in two dimensions the mean contact lasts about 2,435 steps and the mean inspection delay about 11,584. Replaying the same entry and duration changes the answer **44.715%** of the time with directed motion, **13.609%** with diffusion and **zero** with the locked dial. Equation (10) already guarantees more than **6.64%** successful paired changes among eligible cases with directed motion. The probability of a split per step is $1.863\times10^{-9}$. The expected number of successful scheduled readings per step, crediting one independent audit to each split, is $JF=3.126\times10^{-10}$.

This model contains only one potential pair as the volume grows. At a stationary time the probability that any split occurred in the preceding $\lceil1/\mu\rceil$ steps is at most $J\lceil1/\mu\rceil$, about **0.00216%** in that example. This last bound uses a fixed deadline, distinct from the random audit delay. Neither long-range accuracy after a selected event nor the dimension threshold proves abundant records at fixed density.

As a small check, for $N=8,d=1$ the full prediction problem reduces to 512 triples of spatial difference and two absolute dial readings. The separate velocity and absolute spatial origin do not influence future fusion. Solving the first-step equations in rational arithmetic gives optimal untimed success **52.89275%**. Equation (5) gives the looser ceiling **58.16602%**.

## 8. Does agreement select a common past?

In the example, $L_D^\top=L_D$. The backward and forward versions of (2) are identical for every boundary function. The conditional distributions of the last split label and the next fusion label given the complete current detached state therefore agree. The more general bound (3) alone would not imply this symmetry. Given that state, past and future paths are also conditionally independent. Even an auditor with both labels in random order cannot tell which one came first from these data, apart from an arbitrary convention for ties. The reflected version of the timed experiment looks **back from a fusion** and has exactly the same scores. The forward protocol chose which end to start from.

This conclusion is specific to the symmetry, state description and sampling rule. A stationary universe could in principle contain regions with opposite local arrows. Our test gives no process by which internal regions acquire one orientation, keep consecutive records of different events and agree on that orientation with distant regions.

| Direction | What survived the comparison | What a foundation still has to explain |
|---|---|---|
| Structure and higher dimensions | The relevant dimension for return includes the matching dial. Two spatial dimensions already allow a positive limiting fraction of distant readings per split. | The lattice and matching rule are imposed. This gives no selection of three large dimensions, geometry or gravity. |
| Time | A contact can make a new outgoing sign. Timing relative to a switch and sampling a stationary present give radically different answers. | The step, rate ratios, delay and outgoing direction are inputs. There is no thermodynamic arrow. |
| Quantum observation | Redundant access to a classical outcome can be tested separately from its origin. | No quantum measurement law, Born probabilities or reason for definite outcomes follows. The quantum restrictions in [note 38](38-fresh-events.md) still apply in their own domain. |
| Consciousness | All accuracy and reversal tests can be defined without a subject. | Neither the presence nor the absence of experience can be inferred from these scores. |
| Self and memory | Independent carriers can outlive a shared connected state and carry a value separately. | The dial, possible carriers and split map persist by assumption. There is no repair, autobiography or criterion of personal identity. |
| Local access | Two local signs can work at an increasing distance. At ordinary times even both complete states can be uninformative. | No reader certifies which meeting was responsible or knows when to look. |
| Causation and agency | A paired change inside contact can reach both separated readers. Removing rotation preserves the whole single detached journey in distribution. | The protocol supplies the intervention and compares two histories. No internal chooser or autonomous experiment has been derived. |
| Ontology | Reversible stochastic paths support contact, release and storage without a preferred initial date. | The measure, modes of motion and source of stochasticity remain inputs. Novelty relative to a subsystem does not establish creation of fundamental degrees of freedom. |

**Verdict on unity.** A common mathematical relation survives. Equations (1) and (3) link access to a fact with dynamics, residence times and sampling under explicit hypotheses. The blanket claim that equilibrium forbids fresh, separated records fails for a directed outgoing question with a timing cue. The stronger claim that stability and shared marks suffice for an accessible common past also fails. The motion during contact is a candidate physical mechanism within the model. A witness from across the contact is essential to distinguish it from the locked control. No physical observation selects this mechanism for our universe. Identifying such histories with subjective experience would require a further premise (E7).

**Next decisive test.** At fixed density, can the same finite-speed interaction assemble and repair carriers and generate an internal indicator of the age and origin of a record? Count a positive fraction of ordinary times, allow the carriers to turn over, require two successive events in order and penalize false attributions to other meetings. Include any physical clock or witness in the state used in (3). Compare with locked contact, unrelated matching histories and the time-reversed protocol. For a balanced sign at a selection fraction $p$ and success $1/2+\epsilon$, (3) requires $\lambda\tau_D\le1/(16p\epsilon^2)$ under its assumptions. A genuine escape must show which slow mode, symmetry change or extra physical resource supplies this difference.

## 9. Sources and independent checks

[Deshpande and colleagues](https://arxiv.org/abs/1702.04950) discuss the trade between speed, reliability and energetic cost for a controlled bit (U345). Here both phase changes are spontaneous. [Dörfler and Bullo](https://arxiv.org/abs/1102.2950) describe elimination of interior vertices in electrical networks (U343). [Duncan, Lelièvre and Pavliotis](https://arxiv.org/abs/1506.04934) give the symmetric inverse identity in Lemma 3 (U344). We use these ingredients to compare entrance and exit data, then test what a reader at an ordinary time can recover.

[Apers, Ticozzi and Sarlette](https://arxiv.org/abs/1705.08253) discuss faster mixing on a cycle with a velocity (U346). [Abad and colleagues](https://arxiv.org/abs/1711.00955) use lattice Green functions for diffusion with trapping (U347). Our calculations keep a partially reactive return, distance and two distinct phase correlations together. These are precedents for the methods (E3). The literature check is targeted and carries no claim of priority.

The [program](../experiments/after_separation.py) checks every positive flux against its reversed partner for all three contact rules on one-dimensional lattices of sizes 4, 6 and 8 with a rational test rate $\gamma=1/7$. It solves the small untimed problem in signed symmetry classes, then substitutes into every ungrouped equation. For the larger tables it sums (7) with a four-dimensional linear solve and (9) by integrating one coordinate analytically. Odd tilts shift the angular grid by half a cell. The [verifier](../tools/verify.py) checks the equality example by first steps, diagonalizes the two velocity modes and independently evaluates the Green functions by integrating the exponential of the denominator over positive times. It computes the distance test by Fourier summation, directly advances the smallest killed walk, and iterates all 512 untimed equations without grouping. Floating comparisons of the main table use relative tolerance $3\times10^{-8}$ with an absolute floor of $10^{-18}$. These comparisons check numerical consistency. They do not certify intervals. The [replay](../tools/replay.py) regenerates the [saved results](../experiments/after_separation.json).

The bounds and examples are conditional mathematical results (E2) addressing the charter's L9 question. The tables are numerical evidence (E4). The proposed foundation remains a conjecture (E6). This study adds no observational data, outside replication or external peer review.
