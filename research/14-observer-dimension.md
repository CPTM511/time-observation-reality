# Do observers need three dimensions?

**Research note 14 · 25 December 2026 · v0.2.0-alpha.14**

[Foundations question](https://github.com/CPTM511/time-observation-reality/issues/6) · [Charter](../paper/charter-v1.md) · [Program](../experiments/observer_dimension.py) · [Results](../experiments/observer_dimension.json) · [Assessment](../STATUS.md)

A universe with a readable past must let something survive, learn and leave evidence. Could those demands explain why we experience three large spatial dimensions, why matter interacts as it does, and why memories point one way?

**Candidate · E6.** Suppose the same relations govern the binding of matter, the removal of waste heat and the transport of evidence. A world that can keep making and sharing new records should occupy a narrow range of possible geometries. Perhaps the range contains just our world.

**First success.** For ordinary diffusion, a particular central force and a particular kind of distant measurement, two bounds meet at $2<d<4$. Three is the only integer left. We obtain a quantitative relation between orbital stability, the evidence for a steady source and a limit on communicating new information.

**Decisive failure.** A steady sign and a succession of new events place different demands on matter. In the noisy diffusive model, the very condition that lets a persistent source dispose of heat makes the maximum information per unit of input available arbitrarily far away tend to zero. This holds on networks with **no assigned dimension**, even if the receivers pool their entire histories. A different, reversible one-dimensional mechanism sustains useful records at a cost. Observers alone do not select three dimensions in these tests.

![Doubling the radius in the three-dimensional continuum model doubles the squared signal relative to independent noise for a steady source. It halves the evidence for a local transfer and halves the rate bound for new information at fixed input budget.](../figures/observer-dimension.svg)

## 1. Define the observer before testing the universe

[Note 13](13-collision-order.md) produced a clock by counting encounters. The same process could write and then erase a conserved fact. We now ask for **fresh evidence**. A new bit must be unpredictable from the recipient's prior records. Varying it with the past fixed must change what the recipient can learn. A device must retain evidence across a delay and be able to discriminate alternatives from its local state. Several devices must be able to check the same event. We count unscheduled readings and failures.

These are operational tests of a physical recorder. They do not define life, agency or experience. A reversible closed system can expose information that was inaccessible to its parts without increasing the entropy of its full microscopic distribution. A fixed device with $B$ binary cells cannot store an unlimited independent history. For $k$ independent fair bits recoverable with mean error $\epsilon<1/2$, the information requirement is at least $k[1-h_2(\epsilon)]$ bits, where $h_2$ is binary entropy. It cannot exceed $B$. Long-lived recording therefore needs replacement, export, compression of predictable structure or growing storage.

We test a **stronger** demand as well. Could the same compact region send fresh independent events to arbitrarily remote readers at a positive rate uniform in distance, with a bounded input budget and no repeaters? This is useful for challenging a universal passive mechanism. It is a stronger condition than human observers need. A finite universe, a finite horizon or rare astronomical events need not meet it.

## 2. A route to exactly three · E2 and E3

Take a common positive response operator $L$. For this section use its isotropic continuum form $-\kappa\nabla^2$ in $d$ spatial dimensions, with $\kappa>0$. Give every physical emitter a finite core. Only the long-distance scaling matters. Let $G=L^{-1}$ denote the steady response with loss at infinity where this exists.

### A lower bound from heat

A small device releases heat at a fixed positive rate. It rests in a medium with no local sink, bulk flow or other transport channel. The impulse returning to the device falls as $t^{-d/2}$ at long times. Under constant heating the accumulated temperature increment is bounded only if

$$
\int_1^\infty t^{-d/2}\,dt<\infty
\quad\Longleftrightarrow\quad d>2.
$$

At two dimensions the growth is logarithmic. This condition concerns dissipation in the stated bath. [Reeb and Wolf, Q28](../evidence/sources/Q.md#q28) give thermodynamic conditions for the cost of erasure. A constant heat load for every possible observer does not follow from their result. Finite operating time, a cold boundary, radiation or directed cooling can all alter the bound.

### An upper bound from binding

Make the separate hypothesis that attraction uses this same static Green function, with ordinary quadratic kinetic energy. At $d>2$, $G(r)$ is proportional to $r^{2-d}$. The inward force magnitude is $F(r)=a r^{1-d}$ with $a>0$. For a circular orbit of radius $r$ let $\Omega$ be its angular frequency and $\omega_r$ the frequency of a small radial perturbation at fixed angular momentum. Differentiating the centrifugal term plus the potential twice gives

$$
\Omega^2=\frac{F(r)}{\mu r},\qquad
\frac{\omega_r^2}{\Omega^2}=3+\frac{r F'(r)}{F(r)}=4-d,
$$

where $\mu$ is the reduced mass. Positive radial stiffness requires $d<4$. At four the restoring term vanishes. Together with steady cooling this selects $d=3$ among integers.

The higher-dimensional orbit argument has a long history [U174](../evidence/sources/U.md#u174), [U176](../evidence/sources/U.md#u176). A local minimum of a short-range potential can bind in other dimensions. An observer need not contain a Kepler orbit. [Scargill, U175](../evidence/sources/U.md#u175) tests alternative forces and networks in two spatial dimensions. Giving a separate law to binding removes this upper bound from the common operator.

### An upper bound from reading a sign

Hold a source at one of two opposite amplitudes. Let a reader pool the field in a shell $R\le r\le 2R$ at one time. Assume a fixed density of independent equal-variance measurement errors. The squared separation of either mean from zero in noise units, denoted $J$, is proportional to

$$
J_{\rm source}(R)\ \propto\ \int_R^{2R}r^{d-1}(r^{2-d})^2\,dr
\ \propto\ R^{4-d}.
$$

For fair signs with Gaussian noise, optimal success is $\Phi(\sqrt J)$, with $\Phi$ the standard normal cumulative distribution. At $d=4$ the integral is $\log 2$, a constant. Requiring error to vanish with growing radius once again gives $d<4$. Requiring some fixed advantage over guessing would also admit four. The shell reader is extravagant. Its size grows as $R^d$.

**First control.** Replace injection by a transfer between nearby sites. The two contributions cancel to leading order. A nonzero dipole falls as $r^{1-d}$. Its squared shell evidence scales as $R^{2-d}$ and falls even in three dimensions. A material rearrangement need not be a net source.

**Second control.** Keep the mean and change the noise. For an equilibrium field with covariance $\theta G$ the observations are correlated. Section 3 shows that even the *whole exterior* can then have vanishing evidence for a steady sign. Adding more measurements does not make them independent.

## 3. A limit without assuming spatial dimension · E2

### One operator, two equilibrium laws

Use any finite connected network of symmetric positive conductances, with at least one link to a fixed reservoir. Let $L$ be its grounded Laplacian. The diagonal is the total conductance at a site, including the reservoir. Off-diagonal entries are minus the corresponding conductances. Set $G=L^{-1}$. Take a step $\delta$ satisfying $0<\delta\le 1/(2\max_i L_{ii})$ and $P=I-\delta L$. Then $P$ has nonnegative entries, row sums at most one and eigenvalues in $[0,1)$. One step of influence crosses at most one edge.

With a source at any tested site $o$, use

$$
X_{n+1}=P X_n+\delta e_o j_n+\eta_n .
$$

Here $e_o$ selects the site, $j_n$ is the imposed signal and $\eta_n$ is fresh centered Gaussian noise. Before the signal the field is stationary and independent of it. The two laws below satisfy $C=PCP^\top+\operatorname{Cov}(\eta_n)$. Each undriven process is reversible in distribution because $P$ commutes with $C$.

| Noise per step | Stationary covariance $C$ | Interpretation |
|---|---|---|
| $\theta\delta(I+P)$ | $\theta G$ | A field whose fluctuations are correlated by its static response |
| $2\theta\delta L$ | $2\theta(I+P)^{-1}$ | Random edge currents, equal and opposite at their two ends, with exchange at the reservoir |

The second covariance lies between $\theta I$ and $2\theta I$. It preserves the shell exponents for independent noise up to constant factors. It gives us a finite-speed test of the apparently favorable case. Both rules give the same mean signal. A measured mean alone cannot select between them.

### The quantity that controls remote evidence

Hide a finite region $D$ containing $o$. Give the receiver **every site** in the exterior $E$. Let $L_D=L_{DD}$ keep its original diagonal, so leaving $D$ loses the signal in this restricted calculation. Write $G_D=L_D^{-1}$ and define

$$
\Delta_D=G_{oo}-(G_D)_{oo}.
$$

This difference measures how much of the source's steady response at home came from paths that left $D$ and returned. Indeed $G=\delta\sum_{n\ge0}P^n$ and the restricted sum uses $P_{DD}$. Increasing $D$ removes progressively more paths from the difference.

Put $h=-L_{ED}G_D e_o$, with $e_o$ now restricted to $D$. It is nonnegative. Extend $G_D e_o$ by zeros outside $D$. Applying $L$ to this extension gives $e_o-h$, with $h$ supported on $E$. Thus

$$
G_{Eo}=G_{EE}h,\qquad
\Delta_D=h^\top G_{Eo}=h^\top G_{EE}h.
$$

For the first noise law, a steady sign $\pm a$ has exterior squared separation from zero $a^2G_{oE}G_{EE}^{-1}G_{Eo}/\theta=a^2\Delta_D/\theta$. This is the promised correlated-noise control. The underlying conditioning identity is familiar from [Gaussian free fields, U177](../evidence/sources/U.md#u177).

### All times and all exterior readers

**Claim.** For the second noise law, let a random message $W$ choose a finite drive $j$ without feedback, independently of the noise. Allow the receiver the entire exterior trajectory, including the transient after the drive stops. Measure mutual information in nats. Then

$$
\boxed{\displaystyle
 I(W;X_E^{\rm all})\ \le\
 \frac{\Delta_D}{4\theta}\,\mathbb E\!\left[\delta\sum_n j_n^2\right].}
$$

The bracket is an input norm. Converting it to joules would require a physical model of the sender. The bound gives the receiver free clocks, aggregation, memory and arbitrarily late decoding. It assumes no second channel, no unknown initial correlations with the message and no forwarding devices inside the medium.

**Proof.** For a fixed drive, evolve its deterministic mean with absorption at the edge of $D$. Extend that restricted solution by zeros. Subtract it from the full mean. The residual is identical to the full signal everywhere in $E$ and obeys the original update with a replacement drive on $E$,

$$
q_n=\sum_{k\ge0}H_k j_{n-1-k},\qquad
H_k=-\delta L_{ED}(P_{DD})^k e_o,\qquad \sum_k H_k=h .
$$

The coefficients are nonnegative. This gives a second way to generate the exact exterior probability law. Add $\delta q_n$ to the Gaussian innovations on the full network. Translation of a Gaussian by $v$ with covariance $\Sigma$ costs $\tfrac12v^\top\Sigma^{-1}v$ in relative entropy. Summing independent innovations costs $\delta\sum_n q_n^\top G q_n/(4\theta)$.

Each coordinate satisfies $\lVert q_i\rVert_2\le h_i\lVert j\rVert_2$ in the time index. Every entry of $G$ is nonnegative. Cauchy–Schwarz on each pair of coordinates gives

$$
\sum_n q_n^\top G q_n\le h^\top G_{EE}h\sum_n j_n^2.
$$

Discarding the interior cannot increase relative entropy. Averaging divergence from the undriven exterior law bounds mutual information from above, since the difference is the divergence of the message mixture from that same law. The argument holds on increasing finite observation intervals and hence for the entire history. The Gaussian and information inequalities are standard [U178](../evidence/sources/U.md#u178), [U179](../evidence/sources/U.md#u179).

**Why this coefficient is sharp.** Hold $j_n=a$ for $n_0$ steps, with duration $T=n_0\delta$. Observe just the time integral $\delta\sum_{n=1}^{n_0} h^\top X_{E,n}$. Its mean shift is asymptotic to $aT\Delta_D$. Its variance is asymptotic to $2\theta T\Delta_D$, because the stationary covariance summed over positive and negative lags times $\delta$ is $2\theta G$. The scalar divergence relative to zero drive approaches $a^2T\Delta_D/(4\theta)$ in ratio. This proves sharpness for divergence per squared input. A single held binary sign still carries at most one bit. No communication capacity equality is being asserted.

### The obstruction to an unlimited shared history

For $k$ independent fair message bits recovered at mean bit error $\epsilon<1/2$ and mean square drive at most $B$ over duration $T$, binary estimation bounds give

$$
\frac{k}{T}\le
\frac{B\,\Delta_D}{4\theta\ln 2\,[1-h_2(\epsilon)]}.
$$

This follows by bounding each conditional bit entropy by its binary error entropy and using concavity. No spatial dimension occurs.

Now exhaust an infinite locally finite network with bounded rates by finite grounded networks. Where the return sum $G_{oo}$ is finite, the restricted return sums increase to it, so $\Delta_D\to0$ as $D$ expands. For a fixed $D$, finite-network bounds pass first to every finite set of exterior sites and times, then to their increasing union. Equivalently the nonnegative return series supplies the same bound on finite Gaussian projections. This uses the stationary limit of the grounded fields and no additional random constant mode.

**The same finiteness condition that permits bounded steady heating forces the uniform remote information rate to vanish in this passive channel.** If the return sum diverges, the steady cooling test already fails. This rules out the conjunction for the proposed common medium across dimensions. It leaves open slow communication, finite distances and separate active carriers. It also applies to a drive at any fixed finite set of sites with bounded total squared input. For a profile $f$ on that set, superpose the replacement drives and replace $\Delta_D$ by $(\sum_i |f_i|\sqrt{\Delta_D(i)})^2$ using the triangle inequality in the path norm.

## 4. A joint prediction that could fail

For a radial source of unit total strength, supported strictly inside a sphere of radius $R$, the exterior solution in the continuum of Section 2 is $c_d r^{2-d}$, where $S_{d-1}$ is the area of the unit sphere and

$$
c_d=\frac{1}{\kappa(d-2)S_{d-1}} .
$$

Grounding the sphere subtracts the constant $c_d R^{2-d}$ inside. This is the unique harmonic extension of the lost boundary value. The difference in the source response is therefore $\Delta(R)=c_d R^{2-d}$.

There is a discrete realization of exactly this coefficient. Use concentric shells with a positive inner core radius. Connect successive radii $r_i,r_{i+1}$ by a link of resistance $c_d(r_i^{2-d}-r_{i+1}^{2-d})$, the steady radial resistance obtained by integrating $1/(\kappa S_{d-1} r^{d-1})$. Ground a finite outer shell at $R_b$. The resistance lost by grounding at $R$ instead is $c_d(R^{2-d}-R_b^{2-d})$ by telescoping. Section 3 applies before taking $R_b$ large. The step can depend on the finite system. This computes a radial coefficient without evaluating a continuum white noise field at a point. The chain by itself has no angular detectors.

A useful separate check is a pure dipole $f=-\mathbf p\cdot\nabla\rho$ for a smooth radial core $\rho$ of unit integral. The boundary potential is $\mathbf p\cdot x/(\kappa S_{d-1}R^d)$. This expression is already harmonic inside. Pairing it with $f$ gives

$$
\langle f,(G-G_D)f\rangle
=\frac{|\mathbf p|^2}{\kappa S_{d-1}R^d}.
$$

This is the **static** difference for a signed source. The degree-one `response_gap_ratio` in the results is its ratio upon doubling $R$. The sharp broadband proof in Section 3 used positivity. For arbitrary signed sources we have only used the weaker norm bound there.

Under the common continuum response, ordinary inertia and a fixed density of independent shell measurements, three dimensionless quantities must agree for a net source,

$$
\boxed{\displaystyle
\frac{\omega_r^2}{\Omega^2}
=\frac{d\log J_{\rm source}}{d\log R}
=2+\frac{d\log\Delta}{d\log R}
=4-d.}
$$

In three dimensions, doubling the range **doubles** squared evidence for a held source, **halves** it for a transfer and **halves** the upper bound for a fresh stream from the original source at the same input budget. A larger shell can gather many traces of a sign that has had time to settle. Replacing that sign continually costs time and input. The rate bound need not be attainable by a particular code.

This offers a test of the joint assumptions. Measure the restoring frequency, noise covariance and response to a calibrated steady input separately. Then predict the response lost to a grounded boundary at a second radius without refitting the force or the noise. Disagreement outside finite-size and calibration errors would reject the package. Agreement could also arise from three separately postulated laws with the same spatial scaling.

The distinction matters for dimensional selection. The return probability tests a **spectral dimension** when it has a power law. Counting instruments tests volume growth. Inferring a force from flux assumes an isotropic area law and a kinetic term. Equating these dimensions and restricting them to integers are extra assumptions. The interval $(2,4)$ contains a continuum of noninteger exponents. Neither the graph bound nor the orbit calculation derives a particular graph, the particle spectrum or the interactions of the Standard Model.

## 5. Can a line support a shared past?

The negative result could be misread as an impossibility for low-dimensional observers. Try a reversible interaction and allow directed transport. The following counterexample has one extended dimension, no special first instant, and a conspicuous resource at its spatial boundaries.

### A fact born at an encounter

Two arms of a line meet at a junction. Each has three inward and three outward binary lanes. At each contact the left arm supplies $(A,C,D)$ and the right arm $(B,E,F)$. $A,B$ are independent fair bits. Each of the four flags $C,D,E,F$ independently equals one with probability $p$, where $0<p\le1/2$. The inputs are independent across contacts. Define $Y=A\oplus B$ and scatter as follows,

$$
(A,C,D)\ ,\ (B,E,F)
\ \longmapsto\
(A,C\oplus Y,D\oplus Y)\ ,\ (B,E\oplus Y,F\oplus Y).
$$

The gate is its own inverse. Flipping either incoming data bit with all earlier encounters fixed flips every outgoing flag. Neither arm alone knows $Y$ before the encounter. Even the joint history of previous encounters leaves one bit of uncertainty. The complete pair of incoming data already fixes the answer. This is new information relative to the local histories, with no creation of microscopic entropy.

Each output travels one cell per contact. A local stretch of $k$ cells holds the last $k$ packets and exports the oldest. At distance $r$ on either arm the corresponding output appears after $r$ steps. At equal ranges the two readers can compare the same event. Unequal ranges require a known offset. No rare choice of reading phase is needed. The junction, lanes, packet alignment, transport rule and means of reading are stipulated. Counting contacts supplies a unit, while the matched arrival cadence is an input.

### What the readers can learn

A reader receiving just its outgoing packet has two noisy copies of $Y$ and an individually uninformative data bit. Agreement of the copies favors their common value, disagreement is a tie. The best success probability is $1-p$. Reading the first flag alone attains it. The probability both first flags are correct is $(1-p)^2$. With the writing interaction removed each arm retains only its own input and scores $1/2$.

Consider the stationary history law with the streams present at every integer contact, mixed equally with its time reverse. Reversal exchanges the two directions of propagation and runs the involution backwards. This ensemble has no preferred time orientation. Within a sample, can a local device identify the direction from the ordered feed to the records?

Give it a window of $k$ flags from one rail in each direction, with the rails physically distinguishable and their roles hidden. Choose the one with fewer ones as the feed and break ties fairly. The two counts have independent laws $U\sim{\rm Bin}(k,p)$ and $V\sim{\rm Bin}(k,1/2)$. The independent fair $Y$ masks each corresponding flag, even when positions in the two windows refer to the same encounter. Hence

$$
e_k=\Pr(U>V)+\tfrac12\Pr(U=V),\qquad
P_{\rm read}=(1-e_k)(1-p)+e_k/2 .
$$

The second formula uses a separate target encounter outside the calibration windows. The wrong rail gives a fair guess about the event. One implementation reads a spatial window of passing packets on both rails and tests a disjoint packet. It needs no supplied sign for an external time coordinate. The device has been given the comparison rule and access to the rails. This identifies the record-bearing side relative to the junction. It does not synchronize remote clocks.

| Probability a flag begins at one | Best with the output identified | Both first reports correct | Individual score after 32 calibration pairs | Input entropy deficit per contact |
|---|---:|---:|---:|---:|
| 0.10 | 90% | 81% | 89.997% | 2.1240 bits |
| 0.25 | 75% | 56.25% | 74.550% | 0.7549 bits |
| 0.50 | 50% | 25% | 50% | 0 bits |

At $p=0.1$, $e_{32}$ is about $0.00008636$. Without assuming the two classification errors are independent, both first reports after calibration are correct with probability at least $0.81-2e_{32}$. This calculation averages over the specified history law. It is a statement about an inference rule in an ideal model.

**An attack on the need for bias.** Give each reader its matching inward flag as well as the returned flag. Then $C\oplus(C\oplus Y)=Y$ on the left and $E\oplus(E\oplus Y)=Y$ on the right. Both recover the fact perfectly even at $p=1/2$. They need a memory or a reference path spanning the round trip of $2r$ and an association between the packets. The comparison works in either order. In the fair case the two boundary ensembles are identical under reversal, so it gives no evidence for a preferred direction. Recovering a fact, recognizing a record from one side alone and orienting a history are three different tasks.

### Where the arrow entered

The joint input entropy is $2+4h_2(p)$ bits per contact. The gate preserves it. Every individual output bit is fair. The difference between the sum of output marginal entropies and their joint entropy is therefore $4[1-h_2(p)]$ bits. The incoming statistical order has become correlation. This is an accounting identity for the chosen gate. It gives neither a minimum energy nor an explanation of the incoming distribution.

An infinite line can keep presenting new inputs because its ends supply them indefinitely. Close the two arms so that each packet returns after the same $P$ contacts and nothing else touches it. Every packet is transformed once per lap, so after $2P$ contacts the whole state returns exactly. This closure does not sustain independent news. The open model trades the prepared blank memory in [note 13](13-collision-order.md) for traffic with a special distribution. The absence of a special first instant does not remove the boundary condition.

This one-dimensional example defeats a necessity claim for **local recorders** allowed these resources. It neither satisfies the passive diffusion assumptions nor constructs a living observer. Ordinary wires, a gate and an ordered supply reproduce all the successful predictions.

## 6. Checks and contact with physics

### Numerical attacks · E4

The [program](../experiments/observer_dimension.py) uses constructed inputs, with [saved results](../experiments/observer_dimension.json). There are no sampled histories or fitted physical parameters.

- We hide successively larger balls around a specified site on a path, a weighted branching network, a weighted cycle, a cube, a square patch and a network with intersecting circuits. For 23 cuts we check six frequencies in each of two time models. All **276** tests satisfy the bound. The checks use exact fractions before rounding the displayed frequency ratios to twelve decimal places.
- For a separate test take $L_{11}=1$, $L_{22}=2$, $L_{12}=L_{21}=-1$, $\delta=1/4$ and $\theta=1$. Drive the first site and sum observations at the second. With 8, 128 and 2,048 steps, the divergence inferred from this sum reaches 12.71%, 88.69% and 99.29% of the bound. These percentages measure tightness of an inequality. They are unrelated to classification accuracy.
- We enumerate all 64 inputs to the junction, both single-data-bit interventions, all local readout patterns and three choices of $p$. We compare retaining and dropping the reference and bypassing the gate. With return periods 8, 18 and 66 the closed queue restores the original state after 16, 36 and 132 contacts, respectively. The [verifier](../tools/verify.py) computes direction errors independently by multiplying probability polynomials.

For reproducibility the frequency calculation uses $R_z=(L+z I)^{-1}$, $H=(R_z e_o)_E$ and $S=(R_z L R_z^*)_{EE}$. It checks

$$
0\le H^*S^{-1}H\le \Delta_D .
$$

These quantities omit the common noise scale. At zero frequency equality at the upper end follows from the identity for $h$. The sampled values are $w=0,1/8,1/2,1,2,8$. Continuous relaxation uses $z=iw$, for which the positive replacement kernel is $-L_{ED}\exp(-tL_D)e_o$ at $t\ge0$, with the same integral $h$. The discrete process uses $z=(e^{i\alpha}-1)/\delta$ with $\tan(\alpha/2)=w$. These are two parameterizations. Equal labels need not mean equal physical frequencies.

For $D=\{o\}$ the full precision matrix is $L+2\operatorname{Re}(z)I+|z|^2G$. Eliminating the missing component of the response subtracts $|1+\bar z G_{oo}|^2/(L_{oo}+2\operatorname{Re}z+|z|^2G_{oo})$ from $G_{oo}$. Thus the independent check of the normalized gain on 72 cases is

$$
\frac{H^*S^{-1}H}{\Delta_D}
=\frac{L_{oo}}{L_{oo}+2\operatorname{Re}z+|z|^2G_{oo}} .
$$

### What has been measured · E1

[Lee and colleagues, G07](https://arxiv.org/abs/2002.11761) report consistency with Newtonian gravity over separations of 52 micrometers to 3.0 millimeters. [Pardo and colleagues, U23](https://arxiv.org/abs/1801.08160) combine gravitational and electromagnetic distance information from GW170817. Under their leakage model, the inferred spacetime dimension is close to four. These results restrict particular deviations from familiar propagation. Neither tests the proposed connection to the entropy of memory. They cannot exclude every hidden dimension.

[Bryant and Machta, U180](https://arxiv.org/abs/2205.15356) study the physical costs of sending information across cellular distances in several noisy media. Their calculation motivates a comparison at matched physical cost. Our all-exterior bound gives the receiver much more access and uses a squared drive norm. A comparison in joules would require including sender impedance, receivers, amplification and storage. No new experimental data were analyzed. We make no claim of priority for the mathematical methods.

## 7. What survives at the scale of the whole question?

One necessity is weaker and more general than a law of force. Suppose a bit is varied independently of everything outside a region. If the later exterior record is a function only of the previous exterior and independent noise, its distribution is identical for both choices. Even a perfectly correlated past cannot transmit this fresh intervention. Sharing it requires a coupling across each cut separating production from reception, or a failure of the independence premise. This criterion allows many dynamics.

| Charter direction | What the test changes |
|---|---|
| Structure and dimensions | Three survives a restrictive intersection. Changing the force, heat bath or meaning of a signal breaks the selection argument. |
| Time | A reversible history ensemble can have identifiable record sides within a sector. The biased supply and comparable delays still require explanation. |
| Quantum measurement | The examples concern classical messages. Copying a readable bit leaves the origin and probabilities of individual quantum outcomes open. |
| Consciousness | The ability to answer an intervention test provides no criterion for experience. |
| Self and memory | Keeping an input reference changes the accessible past. Finite storage limits how much independent history one device can retain. |
| Limits of local access | Even granting every exterior reading has a cost bound in the passive channel. High state dimension alone supplies no extra route. |
| Causation and agency | The junction is sensitive to either input. The experiments assume controlled variation and give no explanation of who can choose it. |
| Ontology | Conditioning on a recorder does not assign probabilities to laws, worlds, conscious subjects or this particular history. |

**Mathematical unity** survives as a common response coefficient and a conditional relation among measurable exponents. **Physical unity** fails for one passive mechanism asked to cool and send unlimited news at a rate independent of range. Stable matter, temperature control and signal carriers may require different modes of one dynamics. **Ontological unity** remains undecided. Even a proven necessary condition would not determine a probability for this world without a measure on alternatives and an explicit rule for sampling observers.

### A stronger successor to try to disprove · E6

A single reversible microscopic interaction may support three sorts of motion in the same state of matter. Long-lived bound structures could hold references, directed disturbances could carry new comparisons and spreading fluctuations could remove waste heat. A common gradient of available free energy might then align the record sides of distant observers. The central prediction should relate the three motions even when their speeds differ.

Start with a closed family of histories. Specify the counting measure before looking for recorders. Infer dimension separately from volume growth, heat return and force response. Use the same parameters to predict the delay, error and lifetime of a new common record at distances left out of calibration. Include the fraction of all histories and reading positions that work. Reverse the histories and randomize the putative resource while preserving the conserved quantities. Compare ordinary carriers and supplied memory at matched cost.

If separate wires plus a prepared supply reproduce every prediction, the proposed unity has no distinct empirical support. If different spatial dimensions sustain the same tasks at matched cost, the selection claim fails. If recording works only by selecting a rare ordered boundary, the origin of the arrow remains the main unanswered question.
