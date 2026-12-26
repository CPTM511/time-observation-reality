# Can expansion keep memories alive and distant observers in touch?

**Research note 24 · 26 December 2026 · v0.2.0-alpha.24**

[Charter](../paper/charter-v1.md) · [Issue 6](https://github.com/CPTM511/time-observation-reality/issues/6) · [Program](../experiments/expansion_repair.py) · [Numerical results](../experiments/expansion_repair.json) · [Assessment](../STATUS.md)

Suppose two communities preserve a fact while replacing every piece of material that originally held it. They also want to keep checking new events together. Could an expanding universe do both jobs by providing colder radiation into which each community can release the disorder caused by damage?

**Candidate foundation · E6.** A closed world consists of reversible interactions between long-lived bound structures and propagating field modes. Distances and durations would be inferred from light exchange relative to internal rods and clocks. A structure that can preserve the order of its encounters through physical turnover would have one prerequisite for a continuing self. Its record could control later actions. The growth of distances relative to rods could supply a shared thermodynamic direction by cooling the radiation field. Fresh signals from common causes could then supply a common history.

**A way to defeat the proposal.** Even grant the geometry, stable devices, quantum laws and a working repair procedure. If expansion makes it impossible to keep one old bit reliable and also keep distant systems within reach of arbitrary late events on finite resources, the stronger explanation fails. A rival attributes the apparent arrow to the preparation of incoming modes, the availability of external work and a particular relation between radiation and material scales.

**Result.** For a fixed finite memory subject to unannounced random losses at a sustained rate, the lower bound on its cumulative repair cost contains the same integral that determines how far light can go. If light retains unlimited comoving reach, the cost diverges in the stated thermal model. If the integral converges, sufficiently late events cannot reach specified remote partners. This result applies to arbitrary encodings, including quantum states of the memory holding a classical fact. It does not require an assumed heat cost per logical operation.

![The integral of inverse scale factor compares the cost of recurrent repair with the comoving reach of light. Three synthetic expansion laws illustrate the two alternatives.](../figures/expansion-repair.svg)

**What can escape.** Slowing the losses changes the result. We give an explicit sparse protocol that preserves an old order while receiving new ones at two sites, within a finite sum of locally paid radiation energies. It also needs growing apertures, increasingly long intervals between operations, control equipment and access to successively higher *comoving* frequencies. The sum charged in conformal energies diverges. This is a conditional counterexample to a broader impossibility claim. It leaves the physical origin of its resources open.

[Note 23](23-ordered-memory.md) found temporary records in a neutral reversible gas. The present attempt changes the underlying model. It asks whether the cooling and contact that those records lacked could be supplied by cosmic expansion. It does not derive a cosmological metric from the gas.

## 1. A memory whose parts can be lost

### What must remain accessible?

Let $Z$ be a fair classical bit indicating which of two event orders occurred. The memory is $M=M_1\cdots M_m$ with finite dimensions $d_i$ and $D=\prod_i d_i$. A decoder using $M$ alone has error at most $e<1/2$ before every loss. Include in $M$ any controller or reference retaining the answer. A fixed public schedule is allowed. For a random public schedule independent of $Z$, condition the entire argument on the schedule and average, keeping the stated conditional loss assumptions. An answer-bearing reference must enter the budget. If a distant archive supplies the old answer again, charge it explicitly as a resource.

Entropies in the derivation use natural logarithms. Put $S_n=S(M\mid Z)$ immediately before loss number $n$. For the classical label this is an average of ordinary von Neumann entropies. Let $h(e)=-e\ln e-(1-e)\ln(1-e)$, with zero terms taken by continuity. Data processing and binary decoding give

$$
\ln D-S_n\ \ge\ I(Z:M)\ \ge\ I_e=\ln 2-h(e)>0.
\tag{1}
$$

Indeed the decoder output and a bit saying whether it was wrong determine $Z$. The error indicator has entropy at most $h(e)$. This uses no copy of an unknown quantum state.

### Damage is a physical channel

Immediately after the checkpoint, a subset $B$ of constituents is replaced by independent maximally mixed systems of the same dimensions. The departing constituents become inaccessible. The mask $B$ is independent of the pre-loss state and label and is unknown when the encoding is chosen. Each site has marginal probability at least $\delta_n$ of being lost. The sites need not be lost independently. The repair can learn the mask afterward. For one uniformly random replacement $\delta_n=1/m$.

This channel can be implemented by reversible exchanges with other degrees of freedom. Irreversibility for the device arises from the restriction on later access. The imposed sequence of losses is a test of robustness. We do not derive damage rates from an expanding spacetime.

**Loss lemma · E2.** Let $S_n^+$ be the entropy of the damaged body conditional on the label and mask. Then

$$
S_n^+-S_n\ \ge\ \delta_n(\ln D-S_n)\ \ge\ \delta_n I_e .
\tag{2}
$$

**Proof.** For a fixed mask the new entropy equals $\sum_{i\in B}\ln d_i+S(M_{\bar B}\mid Z)$. In a fixed ordering expand the second term by the chain rule. Conditioning on the preceding surviving constituents gives entropy at least as large as conditioning on **all** preceding constituents, by strong subadditivity. Subtract the original chain rule. The gain is at least

$$
\sum_{i\in B}\big[\ln d_i-S(M_i\mid M_{<i},Z)\big].
$$

Each bracket is nonnegative by subadditivity and the dimension bound. Average over the independent mask. The brackets telescope to $\ln D-S_n$ after extracting the minimum marginal probability. The quantum conditional entropies may be negative. Only the deficits need to be nonnegative. The argument is related to [quantum Shearer inequalities and depolarization, U251](../evidence/sources/U.md#u251). A product memory with the one unbiased label in one site and all others independent maximally mixed saturates (2) for uniform loss. It has no redundancy to survive a loss of that site. Equality in the entropy estimate does not suffice for successful recovery.

### Charge the surroundings

Between losses allow a unitary on the body and an environment $E_n$ with reference Gibbs state $\gamma_n=\exp[-H_n/(k_B T_n)]/\mathcal Z_n$. The reference temperature $T_n>0$ is a **physical assumption** about what is available for the repair. Use the same bath Hamiltonian at the beginning and end of that contact. Put $Q_n$ equal to the mean energy increase of that bath during the contact, measured locally, including its sign. Work to drive a unitary can be supplied. Any additional memory, fuel providing an entropy sink or correlated data must be included. The departing damaged constituents cannot be used again for free.

For each value of $(Z,B)$ define the incoming credit in nats by relative entropy and then average,

$$
C_n=\mathbb E_{Z,B}\,D_{\rm KL}\left(\rho_{ME_n}^{\rm in}\,\Vert\,
                 \rho_M^{\rm in}\otimes\gamma_n\right).
$$

Here the states in the expectation are conditional on those values. The credit includes correlations with the damaged body, deviations from equilibrium, and a full reference copy of the answer if supplied in the environment. Independent thermal inputs have zero credit. We require finite entropy and energy differences, using finite systems or a limit in which the identities converge.

**Repair inequality · E2 using E3 quantum thermodynamics.** Define the outgoing divergence with the outgoing joint state and its outgoing marginal. Expanding each divergence gives $S(M)-S(ME_n)+\langle H_n\rangle/(k_B T_n)+\ln\mathcal Z_n$. The joint entropy is conserved by the unitary conditional on the label and mask. Subtracting the two expressions and discarding the nonnegative outgoing divergence gives

$$
\frac{Q_n}{k_B T_n}+C_n
\ge S_n^+-S_{n+1}
\ge \delta_n I_e+S_n-S_{n+1}.
\tag{3}
$$

Conditioning on the mask at the end can only reduce the entropy averaged given $Z$, so the inequality also holds if the mask is then forgotten. Unmodeled control information used at the next step cannot be hidden in a discarded mask. The uncorrelated special case is the [finite-reservoir Landauer identity, Q28](../evidence/sources/Q.md#q28). This comparison does not require erasing the old event. It prices the restoration of a body that loses parts.

For nonincreasing $T_n$, sum (3) after multiplying by $k_B T_n$. Write $[Q]_+=\max(0,Q)$. With a conservative, nonnegative accounting convention,

$$
\boxed{\displaystyle
\sum_{n=1}^{N}\big([Q_n]_+ + k_B T_n C_n\big)
\ge k_B I_e\sum_{n=1}^{N}\delta_n T_n-k_BT_1\ln D .
}
\tag{4}
$$

The entropy boundary term is $T_1 S_1+\sum_{n=2}^N(T_n-T_{n-1})S_n-T_NS_{N+1}\ge -T_1\ln D$. The inequality even holds with signed $Q_n$. Cold supplies, fresh prepared cells and correlations are resources in this convention. The left side has units of energy. It is neither a globally conserved cosmological energy nor necessarily the work drawn from a particular battery. If there is an inexhaustible incoming flux, the device can have an infinite cumulative throughput despite a small internal battery.

## 2. The same integral controls repair and light travel

Adopt a spatially flat simply connected FLRW spacetime extending to infinite proper time for comoving devices,

$$
ds^2=-c^2dt^2+a(t)^2d\mathbf x^2,\qquad a(t)>0,
$$

with nondecreasing dimensionless $a$ and comoving length coordinate $\mathbf x$. Grant an available radiation bath at $T(t)=T_0/a(t)$. For collisionless thermal radiation this follows from redshift of each photon frequency and preservation of the occupation at fixed comoving frequency. It does not imply a fixed supply of independent modes at every frequency, or account for backreaction, gravitational heating or horizon radiation.

For a comoving light path the maximum radial reach after emission at $t_e$ is

$$
R(t_e)=c\int_{t_e}^{\infty}\frac{dt}{a(t)} .
\tag{5}
$$

See [note 20, section 7](20-growing-space.md) and [U219](../evidence/sources/U.md#u219). Two partners separated by fixed comoving length $L>0$ can both receive a signal from a common new point event only if $2R(t_e)>L$. For a signal from one to the other require $R(t_e)>L$. Perfect optical equipment does not change these null inequalities.

**Joint obstruction · E2 under the preceding assumptions.** Suppose $t_n\to\infty$, with repair contacts spaced at most $\Delta$ apart in proper time and each constituent facing loss probability at least $\delta>0$ at each contact. Use $T_n=T(t_n)$ at those contacts. Assume a fixed finite body, a fixed nontrivial reliability and finite total resources on the left of (4). An indefinitely reliable old record and common access to arbitrarily late point events by the two comoving partners cannot coexist.

* If (5) diverges, monotonicity implies $\int_{t_1}^{t_{N+1}}dt/a(t)\le\Delta\sum_{n=1}^{N}1/a(t_n)$. The right side of (4) therefore diverges. The memory alone violates the finite budget.
* If (5) converges, $R(t_e)$ tends to zero. Eventually no new localized event can reach both partners. This does not prevent both from consulting earlier archives. Convergence removes this particular thermal lower-bound obstruction for regular, evenly spaced contacts. It does not construct a memory.

Equivalently, over any finite run the extra lower bound beyond the initial entropy allowance is at least $k_BT_0 I_e\delta/(c\Delta)$ times the comoving light distance traveled over that run. This is the common mathematical relationship. Physically, redshift lowers the price of entropy export while the light cone limits contact. These are different mechanisms with the same weight.

For $a(t)=(t/t_0)^p$ the dividing exponent is one. With contacts at $t_n=nt_0$, the following numbers use $N=10,000$. Reach is integrated from $t_0$ to $Nt_0$ and divided by $ct_0$. The thermal sum is divided by $T_0$.

| $p$ | Accumulated light distance | Thermal sum | Infinite-time result |
|---:|---:|---:|---|
| $2/3$ | 61.63304 | 62.18654 | Both diverge |
| $1$ | 9.21034 | 9.78761 | Both diverge logarithmically |
| $4/3$ | 2.86075 | 3.46169 | Both converge, reach approaches 3 |

### Try to evade the obstruction

**Predictable turnover.** Let two cells carry one protected bit and one disposable random value. If the replacement address is known before the encoding is chosen, move the protected bit into the other cell by a reversible swap. Alternate the lost cell. Both original constituents can leave, repeatedly, with no decrease in reliability and no dissipative repair in the ideal permutation. The state immediately before damage is now correlated with the choice of site to lose. The independent-mask premise fails. This counterexample excludes any general heat claim based solely on material replacement.

**A stable subspace or a larger body.** A protected constituent outside the loss model, reversible recapture of the departing material, or a growing supply of organized new cells changes (2) or (4). With one randomly chosen lost cell and growing population, even the minimum hazard may shrink. A persistent identity with no vulnerable degrees of freedom has not been ruled out.

**Slower damage.** The controlling sum is $\sum_n\delta_n/a(t_n)$. Unbounded proper-time gaps or decreasing damage rates can make it finite in a universe without a horizon. Hibernating the processor helps only if the environment also stops damaging the stored record often enough. A static world with a specially cooled bath can reduce the cost independently of geometry. The coincidence of the two integrals requires radiation cooling relative to the chosen clocks.

**Nearby partners.** Bound neighbors can have decreasing comoving separation. Moving closer changes the causal premise. Neither the age of the universe nor a large distance today proves future causal disconnection.

## 3. How an order can survive the loss of its original carriers

### A reversible record with a physical use

Here is a finite device. This example grants a functioning interaction, timing, material slots and a way to separate successive incoming pulses. It will allow us to distinguish several senses of having a past.

A block $x$ of three bits and a control $u$ start at zero. A pulse of type A complements every bit in $x$. B toggles $u$. C complements $x$ only when $u=1$. These are permutations even on arbitrary starting states. For the specified inputs,

$$
{\rm ABCA}\longmapsto (1,111),\qquad
{\rm ACBA}\longmapsto (1,000)
\tag{6}
$$

in the order $(u,x)$. Both words have the same inventory, duration and endpoints. The difference comes from the action of B on the subsequent response to C. The input pulses can leave. Keep the first block in a resident register by exchange. Use a separate working block for subsequent arrivals. Two controlled flips of a pointer by the two majorities report whether the new order differs from the old. The probe is itself a permutation on the joint system. With independent fair words this is one new binary answer per encounter. Retaining a comparison with a first event does not retain the entire intervening sequence. For $r$ independent fair binary events that can each be recalled from the same finite body with error at most $e$, the chain rule and (1) give $rI_e\le\ln D$. Indeed, conditioning on previous independent labels only improves each individual information bound.

**Remove the shared naming convention.** Suppose each receiver recognizes the repeated endpoint and distinguishes the two middle types but names them independently. Let $s_i$ be an unknown fair choice of which middle type toggles the control at site $i$. Its local order bit is $Y_{ij}=Z_j\oplus s_i$ for event $j$. A single output averaged over conventions tells an outsider nothing about $Z_j$. Yet

$$
Y_{i0}\oplus Y_{ij}=Z_0\oplus Z_j
\tag{7}
$$

holds at both sites. Each site can therefore preserve a *relation between orders* without any agreement about the names of the middle pulses. Apply (1)–(4) to the local bit in its own convention. This costs local stability of the response, even when the two devices are uncalibrated relative to each other. Swapping both middle orders, as happens on reversing both words, leaves (7) unchanged. Agreement on this fact alone has no temporal sign.

The following exact test uses all 64 assignments of the two word bits and four fair convention bits. Unused bits have the same multiplicity on both sides. It assumes clean processing to isolate the reference problem. The last row always sends the same second word, independently of the second challenge.

| Convention and delivery | First order named correctly at one site | Sites agree on change | Both answer the change correctly |
|---|---:|---:|---:|
| Independent names fixed locally | 32/64 | 64/64 | 64/64 |
| Names redrawn each time | 32/64 | 32/64 | 16/64 |
| Fixed names, second signal disconnected and replayed | 32/64 | 64/64 | 32/64 |

The first and third rows are equally convincing if we inspect only consensus. A fresh challenge separates them. This removes one shared reference. It still assumes local recognition, event boundaries, common delivery and retained conventions. It cannot explain why those exist.

### Restoring the resident register

Write $x$ uniquely as a majority $b$ and one of four error patterns $i$, where $x=bbb\oplus m_i$ and $m_i$ runs through $000,001,010,100$ in that order. Exchange $i$ for a two-bit environment value $z$. The outputs are $bbb\oplus m_z$ and $i$. This map is its own inverse. One arbitrary single-site replacement of a clean triple cannot change its majority. If $z=0$ the swap restores the entire triple. Inverting the process needs the departing constituents and the outgoing environment states. The internal device discards its access to both.

For two independent thermal oscillator modes of frequency $\nu$ define $\xi=h\nu/(k_BT)$, with $h$ Planck's constant. Each occupation has law $(1-e^{-\xi})e^{-n\xi}$ for integer $n\ge0$. The parity bit is independent of the quotient $\lfloor n/2\rfloor$ and has odd probability $p=1/(1+e^\xi)$. Swapping only the parities preserves the quotients. The probabilities of the incoming pair are

$$
(w_0,w_1,w_2,w_3)=((1-p)^2,p(1-p),p(1-p),p^2).
$$

The absolute change of energy in these two modes is at most $2h\nu$. The energy for any positive change comes from a drive. Register levels are taken degenerate. Implementing a parity-dependent permutation on all oscillator states is an idealization. We do not assume a free supply of pure bits at nonzero temperature.

**A sharp check on the repair · E2.** In a separate test give the device a hidden uniformly distributed pattern among the four possible $i$ for each fixed $b$. Permit access only to the triple and the two thermal parity bits. For fixed $b$, the nonzero input eigenvalues are $w_i/4$, each repeated four times, with zeros omitted or included by continuity. Exact restoration targets the rank-four subspace consisting of $bbb$ and arbitrary outgoing parity. A unitary can put at most the sum of the four largest eigenvalues there. In the eigenbasis, a rank-four projector has diagonal entries between zero and one adding to four. The bound is therefore $w_0$, attained by the exchange for either $b$. A different distribution of damage, an extra pure controller or access to more modes changes the optimization.

### Reliability is different from a clean appearance

Start clean. Replace a bit by a fresh fair bit, then perform the swap. Repeat with prescribed slot indices $j_t\in\{1,2,3\}$, independent of the thermal draws. Index 1 denotes the rightmost bit. After $m$ contacts, let $V_m$ be twice the probability of the original majority minus one. Then

$$
V_m=\prod_{t=1}^{m-1}\left[w_0(t)+w_{j_{t+1}}(t)\right].
\tag{8}
$$

For this formula $j_t$ indexes the slot in the mask list and order is read after repair. The first replacement is safe. At the next replacement the majority certainly survives if the last pattern was zero or precisely the slot being replaced. Otherwise the untouched pair disagree and the fresh fair bit randomizes the answer. The most recent pattern was drawn independently of the majority it accompanied. This proves (8) even when the prescribed choices repeat. The probability of the exact original triple at the last checkpoint is $w_0(m)(1+V_m)/2$. The probability of an exact triple at every checkpoint is $\prod_{t=1}^m w_0(t)$.

For $0\le p_t\le 1/2$ each factor in (8) is between $1/2$ and one, and its deficit from one lies between $p_t$ and $2p_t$. Hence limiting visibility is positive precisely when $\sum_t p_t$ converges, by comparison of the negative logarithms with the deficits. For $\xi_t=\alpha\ln(t+1)$ this requires $\alpha>1$. Constant nonzero noise eventually destroys the original answer in this procedure. Strong cooling can preserve it with high probability if the early error budget is small enough.

| Fixed $\xi$, nine cyclic replacements | Exact at every checkpoint | Exact at the last | Correct final majority |
|---:|---:|---:|---:|
| 0, uniform parity limit | 0.0000038 | 0.125488 | 0.501953 |
| 1 | 0.003557 | 0.279689 | 0.523325 |
| 2 | 0.101804 | 0.489294 | 0.630693 |
| 4 | 0.721301 | 0.877484 | 0.909921 |
| 8 | 0.993981 | 0.997489 | 0.998159 |

The first row is a limit on two bits. There is no normalized uniform distribution on all oscillator occupations. The table comes from propagation of all eight register probabilities. Equation (8) checks it separately.

**Complete enumerations · E2/E4.** For both words, three cyclic replacements and all three incoming parity pairs, all $2\cdot2^3\cdot4^3=1,024$ histories reverse exactly with their outputs. Weighting these paths equally, 16 remain clean throughout and 384 give the wrong final majority. With no repair all three original bits leave and only 8 of 16 word and replacement pairs give the original answer. Replaying a constant word also scores 8 of 16.

In the ideal clean-input limit we also tested every three-step sequence of unannounced slot choices and replacement values for both old and both new orders. All 864 histories restore the original triple, give the right comparison and reverse the resident exchanges. Only 624 preserve the old majority without repair. Of the 864, **192 actually replace all three constituents**. The others revisit at least one slot. The clean limit tests the mechanism. It does not show that a real reservoir supplies perfect modes.

**Remove every incoming resource.** If all available cells are independent maximally mixed, every controlled permutation on them leaves their joint distribution unchanged for each supplied word. More generally the maximally mixed state is invariant under each controlled unitary. No internal measurement can distinguish the two words in that ensemble. A word entering as prepared carriers that can be swapped into the receiver changes the premise. A typical equilibrium at fixed energy need not be maximally mixed on these factors. This control excludes one way of obtaining a record for free.

## 4. Even without a horizon, can a fresh challenge get through?

Low damage rates can defeat the first obstruction. Light travel alone gives no assurance of usable messages. We next ask what is possible if the same radiation law supplies both the cold modes and the incoming evidence.

### Measure expansion against matter

Let $\ell(t)$ be a local physical ruler and $u(t)=hc/\ell(t)$ an energy unit. Set $X(t)=a(t)\ell_0/\ell(t)$ with constant reference length $\ell_0$. A fixed local gap $g u(t)$ samples the radiation at

$$
\xi(t)=\frac{g hc}{\ell_0 k_B T_0} X(t).
\tag{9}
$$

If the material scale grows as $a$, cooling supplies **no improving parity bias** at fixed $g$. With fixed proper rods and an increasing scale factor it does. Equivalently, each fixed comoving mode stays at the same occupation. A device taking advantage of cooling successively selects modes of higher comoving frequency. The postulated scale of stable matter already does explanatory work.

### A bound for a direct optical link

Consider two comoving locations at separation $\chi>0$, scale factors $a_e,a_r$ at emission and reception, physical collecting areas $A_i=(K_i\ell_i)^2$ and launch wavelength $\lambda_e=c/\nu_e$. We use four-dimensional vacuum Maxwell propagation in conformal coordinates ([U249](../evidence/sources/U.md#u249)) followed by a scalar paraxial approximation. Each orthogonal narrow frequency and time block sees nearly constant geometry during its own local duration. There is no lens, gain, relay, scattering, previous copy of the challenge or feedback. Allow arbitrary encoding across the launched spatial modes, joint measurements and a preexisting receiver system, even entangled with the sender. Its marginal before the message is independent of the fresh bit.

In comoving coordinates the free Fresnel propagator between planes has kernel of modulus $1/[(\lambda_e/a_e)\chi]$, with quadratic phases. Its full-plane transform is unitary by Fourier normalization. Restrict it to the emitting and receiving pupils of coordinate areas $A_e/a_e^2$ and $A_r/a_r^2$. The integral of squared kernel modulus is $F^2$, where

$$
F=\frac{\sqrt{A_e A_r}}{\lambda_e a_r\chi}
 =\frac{\nu_e}{\nu_*},\qquad
\nu_*=\frac{c\,a_r\chi}{\sqrt{A_e A_r}} .
\tag{10}
$$

Every power transmissivity is at most the sum of the squared singular values and at most one. Hence $\eta\le\min(1,F^2)\le F$. The mean number of delivered signal photons for pure loss is bounded by $E_e/(h\nu_*)$ for mean launch energy $E_e$, even if the number of modes is arbitrarily large. Sum this bound over orthogonal blocks, using each block's own $\nu_*$. This follows by working in the singular modes of the passive channel. Correlations between blocks do not increase this expectation. See [U255](../evidence/sources/U.md#u255) and [U256](../evidence/sources/U.md#u256) for related mode analyses.

**How much can vacuum tell the observer?** For one bit value write $q$ for the probability that the received field is outside the joint vacuum sector. Use trace distance, one half of trace norm. The joint state of field and prior receiver is within

$$
\sqrt{q(1-q)}+q\ \le\ \sqrt{2q}
$$

of vacuum tensored with the unchanged receiver marginal. To see this, purify and split the pure state into vacuum and orthogonal components. Removing their off-diagonal terms costs $\sqrt{q(1-q)}$ in trace distance before partial trace, hence no more afterward. Replacing the nonvacuum part by vacuum while retaining its receiver marginal costs at most $q$. The final state is the same for either message by the no-signaling premise. Also $q$ cannot exceed the mean photon count. Apply the triangle inequality for the two equiprobable signals and concavity of the square root. The advantage $\epsilon=P_{\rm correct}-1/2$ is at most $\sqrt{2\bar N}$, with $\bar N$ the received count averaged over messages. Indeed any binary test has advantage at most half the trace distance between those messages.

An independent thermal background in the loss ports cannot improve this discrimination. Each thermal mode is a positive Gaussian mixture of coherent states. For mean number $n>0$ the density of the displacement $\alpha$ is $\exp(-|\alpha|^2/n)/(\pi n)$, as can be checked by integrating the coherent-state number expansion. Linear mixing then gives random displacements of the vacuum-loss output, a common channel contracting trace distance. This argument would fail for side information about noise correlated with the challenge.

Combining the bounds for one geometry gives

$$
\boxed{\displaystyle
\frac{E_e}{u_e}\ \ge\
\frac{\epsilon^2}{2}\,\frac{\chi}{\ell_0}
\frac{X_r}{K_e K_r} .
}
\tag{11}
$$

For many blocks the precise condition is $\sum_b E_{e,b}/(h\nu_{*,b})\ge\epsilon^2/2$. No minimum of one photon per bit is assumed. Limits on a single fresh decision differ from asymptotic information capacities such as [U257](../evidence/sources/U.md#u257).

With fixed proper rods and $K_i\le K_0 a_i^\sigma$ for $0\le\sigma\le 1/2$, $a_e\le a_r$ implies $X_r/(K_eK_r)\ge a_r^{1-2\sigma}/K_0^2$ for $\ell_i=\ell_0$. Thus even a universe with infinite optical travel distance cannot support infinitely many disjoint late transmissions of fixed positive advantage on a finite sum of launch energies under these assumptions. A block used to send many bits cannot be billed separately for every bit. The claim applies to successive fresh decisions, each drawn after the previous decision, with distinct transmission windows.

### Check whether the scaling is attainable

For square pupils, illuminate the emitting square uniformly with the quadratic phase removed and project onto the corresponding receiving mode. In coordinates rescaled to unit side the cross phase in each transverse direction is $-2\pi Fuv$. Integrating first over $v$ and then $u$, both in $[-1/2,1/2]$, gives

$$
\eta_{\rm flat}
=F^2\left[\frac{{\rm Si}(\pi F/2)}{\pi F/2}\right]^4,\qquad
{\rm Si}(x)=\int_0^x\frac{\sin t}{t}\,dt .
\tag{12}
$$

At $F=1$ the bracket is at least $1-\pi^2/72$ by $\sin t/t\ge 1-t^2/6$. Thus $\eta_{\rm flat}>1/2$ without numerical optimization. Direct quadrature gives 0.5799211273, compared with 0.6136666599 for the best singular mode. A fixed number of photons in one of two identified modes suffices for constant advantage. This attains the scale of (11) at fixed advantage up to constants. It says nothing about the optimal dependence on small $\epsilon$.

**Numerical failure retained · E4.** At $F=8$ the 16-point Gauss rule gives best-mode power 1.000000318, physically impossible. Both 32 and 64 points give 0.9999999994 at the saved precision. The checks retain the coarse result, compare against the integral in (12) by a separate series, and apply the contraction test to the finer grids. The lower bound on the usable $F=1$ channel comes from the analytic inequality.

## 5. A counterexample if the losses become sparse

**Different proposal · E2 for ideal channels, E6 as cosmology.** Let two remote devices suffer only a finite number of losses per increasingly rare encounter. Use ever larger collectors and schedule infrequent messages. We now construct an infinite sequence with a finite sum of locally measured launch and parity-exchange energy allowances. This construction deliberately changes the cadence in section 2 and the hardware in section 4. It is useful because a general claim that no expanding universe admits such a history would be too strong.

Take $a=(t/t_0)^{2/3}$, $\ell=\ell_0$, $u_0=hc/\ell_0=k_BT_0$ and a source at comoving distance $\chi=ct_0=2^{24}\ell_0$ from each of two receivers on opposite sides. Choose square pupils with $K=2^{12}a^\sigma$. For epochs $j=0,1,\ldots$, emit at $a_e=2^j$. Radial null travel gives $3(\sqrt{a_r}-\sqrt{a_e})=1$. At $F=1$, with $\nu_r=\nu_e a_e/a_r$, define

$$
a_r=(\sqrt{a_e}+1/3)^2,\qquad
y_e=\frac{h\nu_e}{u_0}=\frac{a_r}{(a_e a_r)^\sigma},\qquad
y_r=\frac{h\nu_r}{u_0}=\frac{a_e}{(a_e a_r)^\sigma},
\qquad
\xi_j=a_e y_e=a_r y_r=(a_e a_r)^{1-\sigma}.
\tag{13}
$$

For $1/2<\sigma<1$, both local photon energies fall as $2^{-(2\sigma-1)j}$ up to bounded factors. At the same time $\xi_j$ grows as $2^{2(1-\sigma)j}$. In these units both the wavelength divided by the pupil width and the width divided by the physical separation tend to zero. A fixed number of long, narrow-band packets can occupy a vanishing fraction of the interval between epochs, since their periods grow as $a_e^{2\sigma-1}$ and that interval grows as $a_e^{3/2}$. We use ideal orthogonal blocks at the specified central parameters. The strict transmission margin in (12) allows small perturbations. A physical model of finite packets would also have to bound cross-talk and timing errors over the infinite run.

### One stage of the construction

1. A designated emitter sends the same four-symbol word to both devices on distinct links. Select the middle order by a fresh bit independent of the receiving systems. Each of the eight transmitted symbols uses $j+8$ photons in one of three orthogonal modes. In the no-background case, missing the occupied mode has probability at most $2^{-(j+8)}$ by (12) and the binomial pure-loss law. Ideal detectors classify occupied modes. Giving a default answer on failure keeps every trial.
2. At each receiver exchange four fresh parity bits into the working control and triple, and one into a pointer. On the first epoch exchange the repaired working triple into the resident slot without using its old contents, regardless of whether the transmission succeeded. There is no conditional restart. In later epochs the working block reads the new order and the resident block retains the original. Apply the comparison (7) locally.
3. Budget three unannounced single-site replacements per protected triple per epoch after writing and before comparison, each followed by the two-parity repair. Use independent uniform addresses, fair replacement bits and two triples at each site. At startup the resident can be loaded from the repaired working triple and the initial comparison omitted. The resident is untouched during the long idle intervals. Each of its three sites is replaced eventually with probability one, since the probability that a given site escapes $m$ independent choices is $(2/3)^m$. The same holds repeatedly. The gate rules, hardware and local conventions are protected by assumption.

At most $4+1+2\cdot3\cdot2=17$ fresh parity bits per site are needed. The 24 effective optical noise modes and 34 local parity modes are granted as independent thermal modes with exponent $\xi_j$. The probability of a nonvacuum thermal mode is $e^{-\xi_j}$ and an odd parity has probability no greater. With no extra detector noise, a union bound on an error in either device at stage $j$, given correct previous stages, is

$$
8\,2^{-(j+8)}+58e^{-\xi_j}.
\tag{14}
$$

This is an upper bound and can exceed one at early epochs. For $1/2<\sigma<1$ its tail sum tends to zero. Choosing a fixed sufficiently late **starting epoch** before any trials gives arbitrarily high probability that both devices keep the old local answer and report every subsequent change correctly, over the entire infinite sequence. No success is selected after the fact. The result supplies a continuing stream of comparisons and one preserved event. It does not supply an infinite local archive, nonvanishing processing rate or a source-free world.

### What the finite sum leaves out

The radiation allowance in units of $u_0$ at each stage is

$$
B_j=8(j+8)y_e+34y_r .
\tag{15}
$$

The first term pays for launches. The second bounds the absolute oscillator energy changes at the two receivers. With $\sigma>1/2$ the series converges by comparison with a polynomial times a decreasing geometric sequence. In contrast the sum of the same allowances multiplied separately by their local scale factors, $\sum_j[8(j+8)+34]\xi_j$, diverges throughout the proposed range. Even the launch part alone diverges in these conformal units. There is no claim of a global conservation law equating these budgets.

The following simulated partial sums include the early unreliable epochs to make the resource comparisons reproducible. They are dimensionless and do not estimate the total energy of any real apparatus.

| $\sigma$ | Local sum through $j=127$ | Scale-weighted sum | Infinite schedule |
|---:|---:|---:|---|
| 0 | $3.76\times10^{41}$ | $4.29\times10^{79}$ | Fixed pupils fail the launch test |
| 1/2 | 77,630.16 | $3.76\times10^{41}$ | Local launch sum diverges |
| 3/4 | 397.45686 | $4.88\times10^{22}$ | Finite local radiation sum and improving thermal bias |
| 1 | 187.65996 | 77,568 | This frequency choice keeps $\xi=1$ and fails the repair test |

At $\sigma=1$ changing frequency could change the conclusion. The table tests one schedule. At fixed comoving frequency cutoff the protocol would eventually run out of the needed modes for $\sigma<1$. It uses increasingly large pupils, addressing, pulse preparation, ideal readout, retuning and controlled work. We have no finite construction cost, stability law for the idle registers, long-term error bound for the apparatus or derivation of these resources from the original reversible dynamics. Summing (15) is insufficient to establish those properties.

**Where did the common past enter?** The emitter sends one variable to both devices. Removing its coupling and substituting a common replay in section 3 preserves perfect agreement while destroying the fresh joint response. Inverting the actual exchanges requires returning precisely the departing, correlated states from the correct directions. The independent incoming modes assumption selects one side on which those correlations are absent. Expansion in the calculation is already on a chosen branch. A model of equally weighted expanding and contracting histories paired by reversal could reproduce the oriented construction and its inverse with equal weight. Such a pairing prohibits a preferred global sign but by itself does not prohibit relative alignment. The unresolved question is why independently formed structures would share the same side of that boundary.

## 6. What supports the argument?

### Relation to earlier work

**Astronomical observation · E1.** [De Martino and colleagues, U250](../evidence/sources/U.md#u250) used Planck maps and 481 X-ray-selected clusters. For $T(z)=T_0(1+z)^{1-\alpha}$ they reported $\alpha=-0.007\pm0.013$ and discussed a possible template bias of magnitude up to 0.02. This is consistent with the usual temperature relation in the sampled past. It cannot verify our extrapolation to the infinite future, the assumed availability of uncontaminated modes or the behavior of matter over such times. We have used the published result without refitting sky data.

**Established theory · E3.** The analysis draws on the cosmological limits studied by [Krauss and Starkman, U247](../evidence/sources/U.md#u247) and [Freese and Kinney, U248](../evidence/sources/U.md#u248). Intermittent activity, cooling and causal isolation have extensive precedents. Here a dormant bit can still be charged for physical losses even when the processor performs no deliberate operations. Related constraints on noisy reversible computation appear in [U252](../evidence/sources/U.md#u252). The entropy of error records, the use of ancillary systems and the thermodynamics of correction are established questions in [U253](../evidence/sources/U.md#u253) and [U254](../evidence/sources/U.md#u254). Restrictions on approaching pure states depend on the permitted resources ([U258](../evidence/sources/U.md#u258)).

**Contribution proposed for review · E2.** The specific combination to check is the minimum marginal loss bound conditional on an old classical fact, a telescoping thermal account with incoming correlations, and the common integral controlling continued causal contact. A second comparison uses the same dimensionless radiation scale in a parity repair and a direct optical bound, with an explicit protocol testing the boundary of both. None of the individual precedents is claimed as new. A priority claim would need a broader literature comparison. A static medium with an engineered sequence of thermal inputs and a programmed attenuator could reproduce the finite device statistics. Those statistics by themselves give no new evidence for cosmological expansion.

### Audit and prospective tests

[Program and parameters](../experiments/expansion_repair.py) · [Saved outputs](../experiments/expansion_repair.json) · [Independent formulas](../tools/verify.py) · [Replay environment](../REPRODUCING.md)

* **Small classical counterexample search.** Partition the vertices of the uniform three-bit cube into two equally likely labels in all 70 ways, including complements. Given a uniformly erased location, the conditional entropy gain in bits is the number of crossing edges divided by 12. Each pair along the lost direction is equally likely, and a crossing loses exactly one bit on that pair. The edge counts 4, 6, 8 and 12 occur 6, 32, 30 and 2 times. The minimum $1/3$ matches (2).
* **Quantum sensitivity check.** Seed 240026 generates 32 complex Gaussian matrices of size $8\times r$ for each $r=1,2,4,8$. Normalize $AA^\dagger$ by its trace. For each state compute all eight masked partial traces with independent site loss probabilities 0.20, 0.45 and 0.75. The smallest excess above the first inequality of (2) is 0.22216131 nats. Replacing one qubit of a pure product and of $(|000\rangle+|111\rangle)/\sqrt 2$ gives entropy gains of one and two bits respectively. These checks test implementation and entanglement sensitivity. Only the proof covers arbitrary encodings.
* **Schedules and optics.** The numerical run uses powers $2/3,1,4/3$, four cutoffs from 10 through 10,000, seven Fresnel parameters from $1/8$ to 8 and three quadrature sizes. The 128-stage sums check (13)–(15) independently of convergence arguments. Saved precision and replay tolerances are in the reproduction guide. All device and transport data in this study are synthetic.

**Prospective discriminator · E5.** Calibrate the oscillator parities independently of the order readout. Run nine replacements with the same address schedule, first at $\xi=2$, then at $\xi=4$. Include a control in which the temperature and gap both halve, so $\xi$ stays at 2. The swap mechanism predicts final majority success near 0.631, 0.910 and 0.631 respectively. Disable the swaps and retain the three full cycles of fair replacements. The prediction becomes 0.5. A device that passively stores a stable bit elsewhere can pass a recall test but need not follow the parity curve or this removal control. Measure the outgoing patterns as well in independent trials. A calibrated discrepancy outside a predefined preparation, channel and sampling error budget would reject this implementation. No such experiment has been run. Even agreement could not identify a unique origin of time.

## 7. Verdict on the proposed foundation

| Charter direction | What survives | What still has to be supplied |
|---|---|---|
| Structure and higher dimensions | Expansion relative to matter controls access to cold modes and the optical price of contact | A spacetime, three spatial dimensions, bound matter, a ruler and a radiation law were specified |
| Time | An order comparison survives turnover. Redshift and light travel impose a joint constraint | Local clocks, a branch of expansion and one-sided incoming statistics were selected. No universal orientation follows |
| Measurement and definite reality | The entropy bound includes entangled memories. The signal bound permits a prior quantum receiver | Measurement probabilities and the distinction between the two alternatives already enter. No selection of a unique outcome is derived |
| Conscious experience | None of the repair or agreement tests needs a phenomenal premise | Whether a system has experience and how that changes a prediction remain open |
| Self and memory | The same old answer can control a later comparison after every original carrier leaves | Protected control, finite roles, a retained convention and supplies are granted. An identity criterion and an autonomous observer remain open |
| Limits of local access | Independent middle-symbol names cancel. The reach bound applies even to very capable local decoders | Event segmentation and the class of accessible fields are assumed. An external view of the whole history is unavailable |
| Causation and agency | A new intervention separates a shared live cause from identical replayed reports | A source, intervention and probe are given. Neither agency nor the origin of novelty follows |
| Ontology | A reversible history can contain local loss, restoration and a common sequence of answers | The same finite records admit an engineered rival or a complete history description. Ontological unity is undetermined |

**What failed.** Under the assumptions of (4)–(5), expansion alone cannot fund reliable recurrent repair from finite cumulative resources while keeping arbitrarily late new common events accessible to separated comoving partners. The stronger claim that replacement itself forces dissipation fails for predictable losses. The broader claim that indefinite repair and communication are always incompatible fails for the sparse ideal protocol on its stated budget. There is no impossibility theorem here about all self-maintaining matter.

**What remains.** The common integral establishes a mathematical relation. The exchange and propagation calculations supply conditional physical mechanisms. Neither explains the preparation of the incoming side, spontaneous formation of the devices, or why there would be a subject for whom any record is a memory. Identifying continuity of experience with success of the probe would add a philosophical premise (E7) with no independent test here. The derivations, prior comparisons, reversals and prospective tests support review under the charter. Independent replication, external review and physical validation remain open.

**Next decisive comparison · E6.** Let the same interaction that binds a structure also determine its damage rate, its coupling to outgoing radiation and its capacity to generate detectable changes elsewhere. Do not prescribe a sequence of increasingly safe idle periods. In a theory that fixes all three rates, can the weighted loss sum stay finite while the material remains responsive to fresh causes over unbounded distances? Test the protected limit first. If suppressing the coupling that destroys records also prevents writing, repair or emission, that route to unification fails. If different transitions separate storage from response, count the preparation of the protecting sector and compare histories in both directions. A surviving model must explain why that protection, incoming asymmetry and common ancestry arise together without planting a transmitter or a blank past.
