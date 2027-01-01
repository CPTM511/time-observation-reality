# Can matter tell how old its records are?

**Research note 47 · 1 January 2027 · v0.2.0-alpha.47**

[Figure](../figures/age-order.svg) · [Calculation](../experiments/age_order.py) · [Results](../experiments/age_order.json) · [Reproduction](../REPRODUCING.md) · [Discussion](https://github.com/CPTM511/time-observation-reality/issues/6)

Suppose three objects form, experience two collisions and separate their readings. Can each recover the two facts and their order without comparing notes? What lets any of them trust that account?

In one reversible model, **each of the three can read both facts, and all three get the order right together with probability above 91.41%**, given a particular start for each collision. That qualification matters. At the dial size used here, only about $5.69\times10^{-24}$ of stationary snapshots meet all the conditions. Even a pair in the most promising local state has probability below $1.264\times10^{-16}$ of being in that class of histories.

A much bigger sample gives a sharper test. Count the last two actual interactions, one on each channel, without selecting the starting positions. Give an observer every final dial position, the order and even two of the three outgoing reports per interaction. **Both incoming bits are still independent fair coins for that observer.** The transformation is invertible. The missing information is in a relation between the reports.

There is also a general obstruction. Under ordinary detailed balance, a single complete state can date an ongoing visit within a factor of 1.1 on fewer than **7.422%** of inspections under the conditions below. Yet an unmoving label can put two visits in the right order over **98%** of the time. These questions need different tests.

![Two collisions can write the same facts in three pairs given suitable starting positions. A larger dial improves the guarantee of correct order while the eligible fraction of histories falls steeply.](../figures/age-order.svg)

## 1. A proposed foundation and what would defeat it · E6

**Suppose the elementary objects are reversible relations with recurrent internal motion.** Overlap of relations might supply a notion of proximity. A persistent cycle might constitute a particle and simultaneously act as its clock. When cycles interact, a fact previously accessible only in the whole might appear in several bodies. Perhaps the side from which each body can read the same sequence of facts defines their shared past.

On this account the public part of a quantum observation would consist in the repeated accessibility of a compatible distinction. Records might guide the next action of a cycle and sustain a sense of personal continuity. Neither unique outcomes nor conscious experience follow from that description. A physical theory would also have to predict a metric, the allowed interactions, the probability law and why any particular history is experienced.

**Failure test.** [Note 46](46-collision-order-and-evidence.md) could detect overlap while missing the distinction between before and after. Give each body two distinguishable facts and no supplied date. If it can place them in order without a running clock, ordering alone fails to identify the proposed origin of time. If clocks work only on histories the bodies cannot recognize, the mechanism fails to explain a typical common past. Finally, reverse the histories and ask whether the same law prefers one orientation.

We first allow a reader the entire present state. We then build clocks into a changing collection of pairs, remove their motion, remove their special preparation and compare another mechanism that keeps order. The model supplies elementary degrees of freedom and stochastic dynamics. It tests a consequence of the proposal under generous assumptions. It does not derive matter from a featureless set.

## 2. Dating a visit from one inspection · E2

Imagine looking at a bond while it exists. Let $A$ be its age and $B$ the time until it breaks. In another application these are the times since the last crossing of a reference mark and until the next. Fix the definition of a visit before inspecting the history.

Use a two-sided stationary finite-state continuous-time Markov chain, with complete state $X$ at time zero. Physical time reversal applies an involution $\theta$ to the state and reverses the path. Assume invariance under this operation. Ordinary detailed balance has $\theta x=x$ for every state. A momentum can instead change sign. The state includes any relevant hidden variables.

* Inspect at an ordinary time within a visit to a fixed reversal-invariant set $D$. A visit runs from entry to the next exit. This only conditions on $X\in D$.
* Alternatively inspect at an ordinary time between consecutive marks of a stationary simple process of marked transitions. The mark must be detectable at the transition and preserved under physical reversal. Independent marks can be attached to distinguish different moves with the same endpoints.
* Require positive finite intensity, finite surrounding intervals almost surely and finite second moments of their log ages. There is no given start, observed trajectory or selection by a future outcome. All expectations below use the inspection law. Stationary mixtures are allowed when these assumptions hold in the sampled components.

Let $Z=\ln(A/t_0)$ and $W=\ln(B/t_0)$ for an arbitrary time unit $t_0$. Write $m(x)=\mathbb E[Z\mid X=x]$ and $m_o=(m-m\circ\theta)/2$. The best mean squared error for estimating $Z$ from this one state is

$$
R_X=\inf_f\mathbb E[(Z-f(X))^2]=\mathbb E[\operatorname{Var}(Z\mid X)].
$$

**Identity.** The risk and the part of the prediction that changes sign under reversal obey

$$
\boxed{R_X+2\mathbb E[m_o(X)^2]=\frac{\pi^2}{6}.} \tag{1}
$$

In particular, the optimal error under ordinary detailed balance is exactly $\pi^2/6$, independent of the number of internal states, the rates and the definition of the set. This is a multiplicative loss expressed in natural logarithms. It allows different predicted ages for different states.

**Proof.** Let $L=A+B$. Time sampling weights each interval of length $\ell$ by $\ell$, and within that interval the fraction $U=A/L$ is uniform on $(0,1)$. To see this, integrate an arbitrary test function $g(L,A/L)$ over the time spent in one interval. The contribution is $\ell\int_0^1g(\ell,u)\,du$. Average over stationary entries and divide by the mean visit duration. This is the inspection formula from [Palm inversion](https://arxiv.org/abs/1605.02715). It needs no independence between consecutive intervals.

Thus $Z-W=\ln(U/(1-U))$ has characteristic function

$$
\Phi(s)=\int_0^1 u^{is}(1-u)^{-is}\,du
=\Gamma(1+is)\Gamma(1-is)=\frac{\pi s}{\sinh(\pi s)} .
$$

The beta integral and reflection formula give the last two steps. Expanding at zero yields $\mathbb E[(Z-W)^2]=\pi^2/3$. The Markov property makes $Z$ and $W$ independent given $X$. Reversal gives $\mathbb E[W\mid X=x]=m(\theta x)$ and equal mean conditional variances. Expanding the same second moment conditional on $X$ gives $2R_X+4\mathbb E[m_o^2]$, proving (1).

**What if the velocity is hidden?** For any readout $f$ invariant under $\theta$, the excess risk over $R_X$ is $\mathbb E[(m-f)^2]\ge\mathbb E[m_o^2]$ by orthogonality of the even and odd parts. Therefore

$$
R_{\rm even}\ \ge\ \frac{\pi^2}{12}+\frac{R_X}{2}.
\tag{2}
$$

A readout that retains the whole orbit $\{X,\theta X\}$ attains equality. Simply dropping a velocity from the description does not turn the remaining process into an ordinary reversible Markov chain.

### A probability bound that cannot be blamed on a few large errors

For ordinary detailed balance, let $\phi_x(s)=\mathbb E[e^{isZ}\mid X=x]$. The conditional distributions of $Z,W$ coincide. Conditional independence gives

$$
\mathbb E|\phi_X(s)|^2=\Phi(s).
$$

Consequently $\mathbb E|\phi_X(s)|\le\sqrt{\Phi(s)}$, which is integrable in $s$. Fourier inversion bounds the maximum conditional density by $(2\pi)^{-1}\int|\phi_x(s)|\,ds$ for almost every $x$. Integrate over a window of width $2h$ centered anywhere chosen from $X$ and average. Private randomization cannot improve the bound. For every positive age estimate $\widehat A(X)$,

$$
\Pr\{|\ln(\widehat A/A)|\le h\}\le Ch,\qquad
C=\frac1\pi\int_{\mathbb R}\sqrt{\frac{\pi s}{\sinh(\pi s)}}\,ds
=\frac{4}{\pi^{3/2}}\sum_{j\ge0}\frac{\binom{2j}{j}4^{-j}}{(4j+1)^{3/2}}.
\tag{3}
$$

For the series, put $u=\pi|s|$ and expand $\sqrt{2u}\exp(-u/2)(1-\exp(-2u))^{-1/2}$. The terms are nonnegative. The ratio of successive central binomial coefficients after division by $4^j$ is $(2j+1)/(2j+2)$. Induction bounds the resulting coefficients by $(3j+1)^{-1/2}$. The tail of the sum after index $J$ is at most $1/(8\sqrt3 J)$ by comparison with the integral of $x^{-2}$.

With $J=128$, $\pi>3.14159$ and the 21-term alternating upper bound on $\ln(1.1)$, (3) gives **less than 0.07422** for $A/1.1\le\widehat A\le1.1A$. For a single exponential age the optimal probability is about **0.0700193**. In units of its mean, the best window $[x,1.21x]$ maximizes $e^{-x}-e^{-1.21x}$ at $x=\ln(1.21)/0.21$. The upper bound makes no claim of optimality.

These statements concern a running interval at ordinary inspection. A prepared clock started at a known date, a record of all its ticks, a target chosen after seeing the trace, momentum-sensitive readings and general quantum dynamics require separate arguments.

## 3. A clockless rival can excel at ordering · E2

Take two independent copies of the inspected system. Define $S=\operatorname{sgn}(A_1-A_2)$, $S'=\operatorname{sgn}(B_1-B_2)$ and $a=\mathbb E[S\mid X_1,X_2]$. Ties have probability zero. Kendall's rank correlation between age and remaining life is $\tau=\mathbb E[SS']$.

For ordinary detailed balance, conditional independence and reversal give $\tau=\mathbb E[a^2]$. The best order prediction based on the two current states has success probability $p_*=(1+\mathbb E|a|)/2$. Thus

$$
\frac{1+\tau}{2}\le p_*\le \frac{1+\sqrt{\tau}}2 .
\tag{4}
$$

Use $a^2\le|a|$ and Cauchy–Schwarz. With odd variables the same argument gives $\tau=\mathbb E[a(a\circ\theta)]=\|a_e\|_2^2-\|a_o\|_2^2$ for simultaneous reversal of the two states. Negative rank correlation is possible then.

**A rival with the whole same age and remaining-life distribution.** For an ordinary reversible chain visiting $D$, let $Q_D$ be the generator killed on exit, retaining the original diagonal, and $\pi_D$ the stationary law conditioned on $D$. By stationarity the probability of staying inside throughout $[-a,b]$, divided by the stationary weight of $D$, is

$$
\Pr(A>a,B>b)=\langle 1,e^{(a+b)Q_D}1\rangle_{\pi_D}
=\sum_j w_j e^{-r_j(a+b)} .
$$

The killed generator is self-adjoint. The $w_j$ are squared projection lengths of the constant function, sum to one, and the contributing decay rates $r_j$ are positive since visits end almost surely. This is the spectral argument for [completely monotone hitting times](https://www.stat.berkeley.edu/users/aldous/RWG/Book_Ralph/Ch3.S5.html). It identifies the joint law as a mixture of pairs of independent exponentials with the same rate. Hence

$$
\tau=\sum_{i,j}w_i w_j\left(\frac{r_i-r_j}{r_i+r_j}\right)^2 .
$$

Build a hub with exits to fixed labels $j$ at rates $w_j r_j$, with return rates $r_j$ and no other transitions. Balance assigns half the probability to the hub and $w_j/2$ to each label. Conditional on being away from the hub the joint law above is exact. The label never changes during a visit. Its optimal order score is

$$
p_{\rm fixed}=\frac12+\frac12\sum_{i,j}w_iw_j\frac{|r_i-r_j|}{r_i+r_j}.
$$

The slower class tends to be both older and longer lived. For 32 equally represented classes at inspection with $r_j=100^j$ for $0\le j<32$, the score is **98.3769%** to four decimal places rounded down. This deliberately uses a range of 62 decades. There is no physical estimate of such a range here. The equivalence concerns the ages and residual lifetimes. The two systems may differ in their internal trajectories and their optimal state-based decisions. The frozen rival predicts the future ranking just as accurately. Its success gives no direction to time.

## 4. What physical motion can rescue · E2

Give a wheel $n$ positions $q=0,\ldots,n-1$ and persistent velocity $v=\pm1$. At rate one it moves to $q+v$ modulo $n$. Use the uniform stationary mixture of the two senses of rotation. A marked step passes the seam between $n-1$ and 0. Physical reversal fixes $q$ and flips $v$. Define the position measured along the motion by

$$
k=\begin{cases}q & v=+1,\\ n-1-q & v=-1.\end{cases}
$$

Then $k$ increments modulo $n$ and reverses to $n-1-k$. A seam crossing is the step from $k=n-1$ to 0, including for $n=2$. No universal direction of rotation has been selected.

Conditional on $k$, count the exponential holding times back to the last mark and forward to the next. At ordinary inspection the elapsed and remaining portions of the current exponential holding time are themselves independent exponentials. Thus $A\sim\operatorname{Gamma}(k+1,1)$ and $B\sim\operatorname{Gamma}(n-k,1)$, independently given the state. For shape $j$, differentiating the log of $\mathbb E[A^s]=\Gamma(j+s)/\Gamma(j)$ twice at zero gives log variance $\psi_1(j)$. The gamma recurrence gives $\psi_1(j+1)=\psi_1(j)-1/j^2$ with $\psi_1(1)=\pi^2/6$. Averaging over the dial yields

$$
R_n=\frac1n\sum_{j=1}^n\psi_1(j)=\frac{H_n}{n}+\psi_1(n+1)
\sim\frac{\ln n+\gamma+1}{n},
$$

where $H_j$ is the harmonic sum, $H_0=0$, and $\gamma$ is Euler's constant. Equation (1) provides an independent calculation using $m(k)=H_k-\gamma$ in rate-one units.

| Positions | Log error with direction of motion | Log error from position alone |
|---:|---:|---:|
| 8 | 0.457244 | 1.051089 |
| 64 | 0.089627 | 0.867280 |
| 1,024 | 0.008309 | 0.826621 |
| 4,096 | 0.002416 | 0.823675 |

These are mean squared errors. A position specifies the reversal orbit, so (2) is sharp. A wheel can be an excellent age estimator in a stationary universe provided its direction of motion can be read. This example supplies a cycle, a reference seam and persistent motion. It concerns time since a mark, not yet the time of a second body's encounter.

## 5. Can two facts reach three independently readable bodies? · E2

### One autonomous stochastic law

Use six interchangeable units. Each has $(q,v,b)$ with an extra bit $b$. The graph is a directed matching. No pair, sender, clock reading or event time is fixed initially. Run the following single, time-independent generator in stationarity, with rates relative to the free step rate.

1. Each wheel steps at rate one. A velocity may flip at rate one while its unit is unmatched. Motion leaves the bit alone.
2. For each ordered pair of distinct units, toggle that directed edge at rate $d=\lambda/9$ if present or if both endpoints are free. Otherwise the proposal does nothing. A body is a bound pair. Its tail supplies port A and its head port B.
3. When all three pairs exist, each port has a collective proposal at rate $g=\lambda/3$. A proposal acts on the three wheels of that port by the rule below. Both ports obey exactly the same rule. The ordering of the three participants is arbitrary.

One can equivalently pick proposals from a fixed list weighted by these rates, including rejections. The total attempt rate is $6+6+30d+2g$. Independent exponential times at that rate embed the sequence in continuous time. The stationary snapshot and order calculations for the pairs are unchanged if only the ordered proposal sequence is retained. The dating experiment in sections 2–4 uses actual continuous durations. Neither formulation derives succession itself. Stochastic reversibility here means invariance of histories under physical reversal. The stochastic state transition alone does not specify a deterministic closed universe.

**Physical costs.** The graph has no spatial embedding. It permits any free units to bind and provides direct three-way access across pairs. This is a strong nonlocal resource. The units, direction of an edge, common dial convention, rates, stable bits and interaction law are inputs. Pair formation is spontaneous under that law. Neither atom formation, a propagation speed, internal repair nor a shared coordinate system in our universe has been derived. Disjoint partners can be read separately. They cease to be statistically independent after conditioning on a successful history.

### The reversible interaction

Use $p(b)=b_1\oplus b_2\oplus b_3$ for parity. A proposal takes a regular stride of two on each of its three wheels, leaving bits unchanged, **unless** all three positions lie in $\{n-2,n-1\}$. In that band write $u_i=k_i-(n-2)$ and use

$$
c_i=u_i\oplus p(b),\qquad w_i=b_i\oplus p(c),\qquad
k_i'=1-w_i,\qquad b_i'=c_i .
\tag{5}
$$

Call this case a collision. The bit to recover is $x=p(b)$ at the input. No single participant has this bit in general. Complementing any one incoming bit, with the positions fixed, changes every output bit. The map has a causal effect even where the decoder below fails.

The transformation $(u,b)\mapsto(w,c)$ is an involution. Reapply it to get $w_i\oplus p(c)=b_i$ and $c_i\oplus p(b)=u_i$. The special band maps onto the entire output band $\{0,1\}^3$ just as a regular stride would. Outside it, the stride has disjoint image. Reversal takes $k_i'=1-w_i$ back to $n-2+w_i$. Thus for the full move $F$, $\theta F\theta=F^{-1}$. Single free steps obey the same relation. Bond toggles and unmatched flips are symmetric. The uniform law on directed matchings times independent uniform wheel states is stationary and invariant under physical reversal. This also follows by conditioning on the graph and proposal sequence alone, which leaves a composition of permutations on the internal states.

If the three offsets are zero at contact, (5) writes $x$ into every $c_i$. For uniform inputs, the four even-parity values of $w$ are equiprobable and independent of $x$. The information distinguishing the eight inputs is conserved in the pair $(w,c)$. A strict subset of the input bits carried no information about $x$ on these trials. The fact was latent in the whole. No additional information was created by the permutation.

### The strongest test removes the favorable start

Inspect at a random time with a complete matching. Use the current spell of uninterrupted matching, which began at the last attachment that completed it. Two versions of the experiment distinguish a missed collision from a collision whose record is unreadable.

**Last actual collision on each port.** Require only that both ports have had at least one collision during this spell. Allow every number of proposals. Give the reader all dial positions and velocities, the order of the collisions, even their postcollision positions, and two specified final bits per port. Withhold just one bit per port. The choices of which bits to withhold are fixed independently of the hidden values.

**Claim.** Each incoming parity at the respective last collision is fair given this information, and the two are conditionally independent. The best joint score for the two facts is **1/4**.

**Proof.** Fix the graph, port proposals and free-step schedule, and specify the indices of the two last collisions. Before imposing that these are the last, the inputs at the two specified proposals are independent uniform, since the port sets are disjoint throughout the spell. Earlier collisions may occur without restriction. Given entry into the band, $(u,b)$ is uniform on 64 choices. Bijectivity makes $(w,c)$ uniform there too. Whether another collision occurs before inspection depends only on $w$ and the subsequent steps up to the first such occurrence. Conditioning on no later collision leaves all three $c$ bits fair and independent at each port. They are the final bits. Inverting (5),

$$
x=p(w)\oplus p(c).
$$

Changing just the withheld bit toggles $x$ while preserving every supplied datum. The two changes can be made independently. Averaging over admissible schedules proves the claim. This argument would fail if a record of the previous positions were also supplied. The hidden correlations are real. With the three bits and the postcollision positions all together, the same equation gives the answer exactly.

**Last proposal on each port, including regular strides.** Require only at least one proposal per port and ask about the incoming parity at each last proposal and which proposal came first. No schedule or cross-pair data go to the local reader. Conditional on any such schedule the present state is product uniform. In a regular stride the missing input bits are fair. In the band use the proof above. The two parities are conditionally fair even for a reader with one pair. Port symmetry makes the order fair, and no present local state changes those odds. The score for both facts and order is exactly **1/8** at optimum. Selective reporting based on that state does not help. This second test includes attempts that did no writing.

## 6. Pay for the starting positions · E2

Define $E$ before looking at the answers. At an ordinary snapshot the matching must be complete, there must have been **exactly one** proposal per port since the last completion, and each must have found all three of its offsets zero just before acting. No order, input bit or future success is selected. A reader sees only its own pair. It reports the two current bits and assigns the greater position $k$ to the older collision. A tie is counted as a failure for the guarantee.

### How often does this opportunity occur?

With $j$ directed bonds there are $6!/((6-2j)!\,j!)$ matchings, giving counts $1,30,180,120$. A complete matching ends at rate $h=3d=g$. Looking backward in stationarity its age $T$ has density $h e^{-hT}$. Given $T$, the two proposal counts are independent Poisson variables with mean $gT$. Hence

$$
\begin{aligned}
\Pr(\text{at least one per port}\mid\text{complete})
  &=1-\frac{2h}{h+g}+\frac{h}{h+2g}=\frac13,\\
\Pr(\text{one each}\mid\text{complete})
  &=\int_0^\infty h e^{-(h+2g)t}(gt)^2\,dt
    =\frac{2hg^2}{(h+2g)^3}=\frac{2}{27}.
\end{aligned}
$$

The factor of two already includes the two orders. Equivalently the first three relevant events going backward must be A, B, breakup or B, A, breakup, each word of probability $1/27$. Each port hits the chosen offsets with probability $n^{-3}$ independently of its proposal time and of the other port. This follows from uniform states at completion and independent free motion. Consequently

$$
\boxed{\Pr(E)=\frac{120}{331}\frac{2}{27n^6}.} \tag{6}
$$

The broader last-proposal test covers $40/331$ of all snapshots. For the last-actual-collision test the snapshot mass lies between $(120/331)(2/27)(2/n)^6$ and $(120/331)2(2/n)^6$. The lower bound counts only one proposal per port. For the upper bound count all pairs of proposals, one per port, and use $g^2\mathbb E[T^2]=2$ and the uniform position law for each specified pair. A collision itself is rare here.

### Can a pair recognize that opportunity?

Grant a specified directed pair knowledge of its bond, its two ports and all of its internal state. The other four units have $1+12+12=25$ possible matchings, of which 12 are complete. Given $E$, both bits are fair and independent of the output positions, since $w$ is independent of $x$ at each prepared contact. Velocities are also fair and independent in motion coordinates. Subsequent steps preserve these independences. Only the two positions can raise the likelihood relative to a uniform local state. Their likelihood ratio is at most $n^2$. Bayes' rule gives, for every such local reading $s$,

$$
\Pr(E\mid s,\text{specified bond present})\le
\frac{12}{25}\frac{2}{27n^4}.
\tag{7}
$$

If the entire matching is supplied, replace $12/25$ by 1. The bound concerns this sufficient history, not every imaginable reason why a guess might be right. The blind tests in section 5 address accuracy on the broader populations directly.

### Can all three keep the order as well as the facts?

Given $E$, the two facts and order are three independent fair bits. The positions after each collision are 0 or 1. For labelled collision ages $a,b>0$, the unnormalized density conditional on a complete matching, before the constant factor for the offsets, is

$$
\int_{\max(a,b)}^\infty h g^2 e^{-(h+2g)t}\,dt
=\frac{hg^2}{h+2g} e^{-(h+2g)\max(a,b)} .
$$

Divide by $2/27$ and use $\lambda=h+2g$. The labelled density is $\lambda^2 e^{-\lambda\max(a,b)}/2$. Write the younger age as $Y$ and the gap as $G$. Summing both orders gives independent $Y,G\sim\operatorname{Exp}(\lambda)$. This derivation never chooses a minimum gap.

For one pair let $N_o,N_y$ count its free steps since the older and younger collision respectively. Given the ages these are independent Poisson counts of means $Y+G,Y$. Conditioning on the starting positions does not bias the subsequent free steps. The following sufficient test works for **every** input word, including single-bit changes to either collision,

$$
N_o-N_y\ge2,\qquad N_o\le n-2.
\tag{8}
$$

The initial difference is at worst $-1$, so (8) precludes a tie and any wrap. The stored bits persist through free steps. Requiring (8) for all three pairs certifies the full report. The following calculation retains the dependence between pairs from their shared ages.

Write $D=N_o-N_y=J+L$. The older wheel alone takes $J$ steps in the gap. Mixing a Poisson count over the exponential gap gives $\Pr(J=j)=(1-q)q^j$ for $j\ge0$, with $q=1/(1+\lambda)$ here. During the common time $Y$ the difference $L$ of two independent counts has characteristic function $\lambda/(\lambda+2-2\cos t)$. Summing the geometric series in both signs gives

$$
\Pr(L=j)=\frac{1-r}{1+r}r^{|j|},\qquad
r=\frac{2+\lambda-\sqrt{\lambda^2+4\lambda}}{2}.
$$

The two contributions are independent. For $J=0$ use $\Pr(L\le1)=1-r^2/(1+r)$. For $J=j\ge1$ use $\Pr(L\le1-j)=r^{j-1}/(1+r)$. The older count is a sum of two independent geometric variables. Therefore

$$
\begin{aligned}
F&=\Pr(D\le1)=(1-q)\left(1-\frac{r^2}{1+r}
       +\frac{q}{(1+r)(1-qr)}\right),\\
W&=\Pr(N_o\ge n-1)=q^{n-1}\big[1+(n-1)(1-q)\big],\\
\max(F,W)&\le \Pr(\text{any failure of (8)}\mid E)\le 3(F+W).
\end{aligned}
\tag{9}
$$

The last line follows by inclusion of each failure event and the union bound. Failure of this sufficient test need not give a wrong answer.

| Positions $n$ | Rate $\lambda=\log_2(n)/n$ | All three correct given $E$, at least | $E$ among all snapshots, approximately | Local ceiling (7), rounded up |
|---:|---:|---:|---:|---:|
| 64 | 3/32 | 34.03% | $3.91\times10^{-13}$ | $2.12\times10^{-9}$ |
| 256 | 1/32 | 67.74% | $9.54\times10^{-17}$ | $8.28\times10^{-12}$ |
| 1,024 | 5/512 | 83.52% | $2.33\times10^{-20}$ | $3.24\times10^{-14}$ |
| 4,096 | 3/1024 | 91.41% | $5.69\times10^{-24}$ | $1.264\times10^{-16}$ |
| 16,384 | 7/8192 | 95.48% | $1.39\times10^{-27}$ | $4.94\times10^{-19}$ |

The rates slow bond turnover and collective proposals together as the dial grows. The entries are model probabilities at a time, not frequencies per second. At $n=4096$ the two error terms are about 0.0285493 and 0.00008129. Histories certified by (8) inside $E$ occupy at least $5.198\times10^{-24}$ of all snapshots.

**Cost of making this particular guarantee reliable.** Even optimizing $\lambda$, the smallest probability of failing the joint test (8) is of order $\sqrt{\ln n/n}$. Indeed, $1-r\sim\sqrt{\lambda}$, so $F\sim\sqrt{\lambda}/2$ near zero. Away from zero $F$ is positive, continuous and tends to one at infinity. If $\lambda\ge\ln n/(4n)$, this gives the claimed lower order. Otherwise $W\ge e^{-\lambda n}>n^{-1/4}$, which is larger asymptotically. Choosing $\lambda=\log_2(n)/n$ gives $W=O((1+\ln n)n^{-1/\ln 2})$ and the matching upper order by (9). Hence to reach small failure probability $\epsilon$ the smallest usable dial has order $\ln(1/\epsilon)/\epsilon^2$. The highest eligible mass (6) under this certificate then has order $\epsilon^{12}/\ln^6(1/\epsilon)$. This is a property of the stated sufficient test and starting condition. A different decoder or a different physical mechanism could evade this cost.

## 7. Three controls and a reversal · E2

**Remove the transfer.** On the special band use $c=u,\ w=b$ in place of (5). This is again an involution in the reflected coordinates. The stationary law and the frequency of $E$ are unchanged. At the selected start the bit reports are constant. A local position can depend on one input bit, but a single pair has no information about either incoming parity. This removes genuine sharing without removing the clocks.

**Stop the hands.** Turn off the rate-one steps and keep (5), the graph and the same stationary ensemble. The probability (6) is unchanged. Both facts remain exact on $E$. The two proposals act on disjoint sets and commute. Even a joint reader of all six units scores only 1/2 for their order given $E$. The motion was doing real work in the original comparison.

**Replace the clock with a different kind of memory.** Keep the hands stopped, take $n=2$, and add one three-state variable per pair. Choose it uniformly on formation and discard it at breakup. Equivalently each of the three labelled edges attaches at rate $d/3$ and detaches at rate $d$, in balance with conditional uniform labels. Proposal A transposes 0 and 1 on every current pair, and B transposes 0 and 2. These involutions act on a separate variable, commute with (5) individually and preserve physical reversibility. They do not commute with each other.

Given $E$ and three initial zero labels, A followed by B leaves 1 everywhere and B followed by A leaves 2. Every pair reads the facts and order perfectly with no motion between events. This favorable class has mass

$$
\frac{120}{331}\frac{2}{27}\frac1{2^6}\frac1{27}=\frac5{321732}.
$$

That comparison buys an extra memory, two distinct couplings and a further prepared sector. With uniform initial labels retained, either word leaves independent uniform labels and the score for order returns to 1/2. Removing the transpositions gives the same chance score even on zero starts. Order can be stored through successive changes without estimating a duration.

**Reverse the movie.** The stationary history law pairs each forward cylinder of trajectories with an equally probable physically reversed cylinder. For the prepared collision, reverse entry has offsets $w$, generally different from zero. A zero-start writer becomes a device that consumes three matching bits and restores the input differences. The history selection $E$ and its reverse are different tests. Their unconditional probabilities agree. A reversal-odd statistic has zero stationary mean. This permits individual histories with a pronounced orientation and even local agreement on an orientation. It supplies no reason for typical distant records to agree about one past. A mean of zero by itself would also be consistent with two large ordered sectors of opposite sign. The failure of local decoding in section 5 gives additional evidence specific to this model.

## 8. What survives across the eight questions

| Question | Recurrence as a foundation | Rival or missing test |
|---|---|---|
| Structure and dimensions | A graph can select disjoint pairs with no spatial embedding. | The collective rule reaches all three immediately. Derive persistence and locality without providing the ports, dial or graph moves. |
| Time | A velocity-sensitive state can date a mark. Three bodies can retain ordered facts on selected histories. | Fixed labels rank lifetimes. Noncommuting changes retain order. Neither selects an arrow. |
| Quantum observation | Classical reversibility already allows multiple copies of a compatible distinction. | The phase constraint of [note 46](46-collision-order-and-evidence.md) remains. This calculation neither chooses a quantum outcome nor predicts Born weights. |
| Consciousness | A local calculation can produce a report. | The model provides no observable that distinguishes a reporting mechanism with experience from one without it. |
| Self and memory | An intact bond supplies a finite interval of continuity. | Identity is lost at breakup. Persistence through repair and replacement remains untested here. |
| Limits of local access | Omitting one bit hides a parity even with every position known. | The whole contains the missing answer. Additional time records or correlated matter could change the limit. |
| Causation and agency | A change of either incoming parity changes all three corresponding bits. | The intervention is defined by the analyst. The pairs do not choose actions or repair their own readiness. |
| Ontology | An ensemble of whole histories and a stochastic update law can give these same readings. | The distinctions are redistributed. No inference about creation of possibilities, actualization or the uniqueness of this world follows. |

**Verdict.** The strong proposal that the motion maintaining a body suffices to give it a readable common past fails in this model. The narrower statement that reversible motion can store order alongside independently readable effects survives with an explicit cost. A correlated equilibrium, a low-entropy boundary or a physical process that continually prepares usable records are different candidates. They must explain the correlations or supply the preparation budget.

**Decisive next test · E5.** Can the interaction that binds matter itself supply recognizable readiness without carrying the answer in advance? Define a declaration using only a currently bound body's state, before matching it against any distant partner. Count every declaration, including false starts. Require a nonvanishing fraction of ordinary observations, both alternative inputs at fixed readiness, success on two successive events after the bodies separate and accurate local predictions that the others can also read them. Compare against frozen correlations at formation, a version with the writing interaction removed and the reversed ensemble. In a family with growing separation and record lifetime, a vanishing declaration rate or equal performance without writing defeats that rescue. The [product-law limit in note 41](41-return-times.md) explains why merely enlarging these independent dials is unlikely to solve it.

## 9. Evidence, prior work and checks

* [Marklof](https://arxiv.org/abs/1605.02715) gives a stationary point-process inversion formula (U386). [Nair and Sankaran](https://doi.org/10.1007/s40300-014-0045-0) study the joint recurrence-time distribution in renewal theory (U387). The uniform inspection fraction is used here even with dependent successive visits.
* [Aldous and Fill](https://www.stat.berkeley.edu/users/aldous/RWG/Book_Ralph/Ch3.S5.html) give the spectral argument behind the exponential mixture (U388). [Spinney and Ford](https://arxiv.org/abs/1201.0904) explain why physical reversal must account for odd variables (U297).
* [Prech et al.](https://arxiv.org/abs/2406.19450) address elapsed time from an untimed sequence of visited states (U389). [Erker et al.](https://arxiv.org/abs/1609.06704) analyze autonomous clocks and their recorded ticks (T45). Equations (1)–(3) ask for the unknown age of a surrounding interval from one state. They do not bound an observer given a trace. No claim of historical priority is made.
* **E2** covers the conditional proofs and explicit counterexamples. **E4** covers the finite arithmetic. The [program](../experiments/age_order.py) uses rational enclosures, integer square roots at scale $10^{32}$ and outward rounding for the directional bounds. Other displayed values are rounded. The [separate check](../tools/verify.py) enumerates directed matchings, works backward from output bits, checks reflection at additional dial sizes, computes log risk from conditional means, conditions on signed noise to recompute the margin failure and sums the negative binomial from zero to check the wrap tail. The [replay](../tools/replay.py) regenerates the entire result file. No random sampling or external data are used.
* The proposed foundation remains **E6**. Interpreting a distribution of histories as a world is **E7**. These are internal checks, with no new E1 observation, outside replication or peer review.
