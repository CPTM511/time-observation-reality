# What can local records tell us about reality?

[Home](../README.md) · [English research brief (PDF)](time-observation-reality-en.pdf) · [Evidence register](../evidence/README.md) · [Reproduction guide](../REPRODUCING.md)

**Research overview · 24 December 2026**

This English synthesis draws on the working paper of 23 December and the subsequent technical companion. The original manuscripts retain their own numbering. All of the results below are provisional. The numerical checks were conducted within the project.

## Abstract

Consider an observer who can record only certain aspects of the world. Which features of spacetime, dynamics and personal history are then determined? We compare models that agree on the permitted observations and ask whether the quantity of interest can vary within that class. A conditional theorem links a rule for combining records to Lorentzian duration. A four-dimensional example shows that identical two-event records can hide substantially different maximal durations. A joint measurement on three quantum clocks can recover a distinction almost entirely lost to phase readings. A cosmological extrapolation of one candidate fails, while its revision fits a distance table even after removal of the proposed coupling. A separate test of paired human reports restricts a shared-scale model of subjective time. The results identify concrete limits on inference and leave the origin of experience open.

## The inverse problem

A candidate $\omega$ contains both a physical model and a specification of preparation. Let $F_O(\omega)$ be the family of outcome distributions indexed by the procedures available to observer $O$. Outcomes include missed detections and rejected trials. For a passive archive, we use the observed distribution and keep any selection rule explicit. An observational association alone cannot justify a claim about intervention.

Define two candidates as equivalent for $O$ if their full families of distributions agree. The quantity $T$ can be reconstructed in principle exactly when it is constant on each equivalence class.

**Proof.** If a function of the records gives $T$, equal records have equal images. Conversely, if $T$ is constant on each class, assign its common value to the corresponding family of records. That assignment is well-defined. The argument makes no promise about stability, sample size or computational cost.

If observations constrain $F_O$ only to an uncertainty region $\mathcal B$, the appropriate target is the set

$$
\mathcal T(\mathcal B)=\{T(\omega)\mid F_O(\omega)\in\mathcal B\}.
$$

Two useful outputs are a pair of compatible models with different target values and an upper bound on how far those values can differ. These answer different questions. A new measurement is especially useful when its predicted ranges separate the surviving candidates.

## From records to duration

In the finite-dimensional construction, two paths use effects $E_i^\pm=t_i I\pm A_i$ with Hermitian $A_i$ drawn from a real linear space and $t_i>\lVert A_i\rVert$. A complete window satisfies $\sum_i A_i=0$. Normalize both sets of effects by $\sum_i t_i$. Combining windows means choosing between them on the same input in proportion to their total intensities, while retaining the origin of each label.

The unnormalized in-phase signal guaranteed across all input states is

$$
W=\min_\rho \sum_i\left\lVert\sqrt{E_i^+}\,\rho\,\sqrt{E_i^-}\right\rVert_1.
$$

For this model, exact additivity over complete windows requires a common nonzero reducing subspace $S$ on which every allowed $A$ obeys $(A|_S)^2=\lVert A\rVert^2 I_S$. On that subspace the operator norm comes from an inner product, and

$$
W=\sum_i\sqrt{t_i^2-\lVert A_i\rVert^2}.
$$

**Why the common subspace matters.** Each out-and-back pair has a lower bound on its contribution. Equality for every finite list of such pairs requires a state that saturates each bound in the list. Compactness of the state space then gives a state saturating all of them. Its support supplies the subspace. Conversely, the normalized projector onto that subspace saturates every term.

The expression has the form of Lorentzian duration. Interpreting it as the reading of a material clock requires physical calibration. The model already assumes directed steps, compatible labels and the quantum probability rule. It does not generate an ordering from an unordered collection of events.

[Record model M.2](../appendix/M/2.md) · [Theorem M.3](../appendix/M/3.md) · [Physical identification H.2](../appendix/H/2.md)

## Three clocks

In the four-dimensional example, two models agree on the background metric, stress tensor, total physical volume and light cones. Draw two independent events by physical volume. Both candidates induce the same distribution of relative coordinates and causal order. Between the two designated slices their maximal proper times satisfy

$$
1.8584 \leq D_+/D_- \leq 1.8691.
$$

To distinguish the candidates, prepare three 508-level clocks with an unknown common phase. The two hypotheses have equal priors. If $\Delta$ is the trace distance of the joint quantum states, the optimal success probability is $(1+\Delta)/2$. After a fixed classical readout, replace $\Delta$ with the total variation distance of the resulting distributions.

| Access to the three clocks | Distinguishability | Success probability |
|---|---:|---:|
| One ideal phase measurement per clock, all outcomes retained | Total variation below 0.001362 | At most 50.069% |
| Full coherence and a joint measurement | Trace distance between 0.5490409814 and 0.5490409829 | About 77.452% |

The common phase average leaves blocks indexed by total energy. The computation rounds the unnormalized weights down on a $2^{66}$ grid, forms integer polynomials with and without signs and cubes them to obtain the three-copy sectors. Integer square roots bound the sum over sectors. A correction covers the initial rounding error.

The phase result applies to the specified readout. It does not bound every possible local strategy. Nor does the example establish a universal three-clock threshold. In a smaller construction with $q=7$, both preparations coincide.

[H.23](../appendix/H/23.md) · [Integer calculation](../experiments/arc_cert.py) · [Stored certificates](../experiments/arc_cert.json)

## Finite access

When the receiver captures only a short window of the same wave and retains all loss flags, the three-copy trace distance lies between $6.8271\times10^{-35}$ and $6.8272\times10^{-35}$. Under that restriction even the best joint measurement has negligible advantage. A limit on collecting the state and a limit on measuring a collected state are different constraints.

A separate study asks which of **three times** was chosen. Two signals rotate in opposite directions with a finite phase reference. With a five-level reference, separable measurements succeed at most 58.21% of the time and the best joint measurement reaches 64.40%. With no reference both give one third. The hypotheses and baselines differ from the two-model task above.

[Short aperture H.29](../appendix/H/29.md) · [Window calculation](../experiments/arc_window.py) · [Study T results](%E4%B8%89%E6%97%B6%E5%88%BB%E7%9A%84%E8%AE%B0%E5%BD%95/%E7%BB%93%E6%9E%9C/levels.csv)

## The distance test

When two Lorentzian metrics share their null cones and time-like sides, they are conformally related. Write $\widehat g=A^2g$ with $A>0$. Uniform sampling in physical volume yields a relative density $A^d$ in $d$ spacetime dimensions. Identifying this density with a specified phase probability density $f$ gives $A=f^{1/d}$. The volume argument alone provides no reason for the phase distribution to equal the sampling density.

For the first late-time model, take $d=4$, $B=1000$ and a common comoving acoustic ruler. At the three low redshifts in the test the model implies

$$
\frac{D_M}{D_H}\geq F(z)=z(1+z)\left(1-\frac{\sqrt3}{8B}-\frac{9}{32B^2z}\right).
$$

The reported transverse and radial distances share a ruler scale that cancels in the ratio. For each distance pair with covariance $V$, evaluate the contrast $F D_H-D_M$ and its variance $V_{MM}+F^2V_{HH}-2F V_{MH}$. The selected pairs have zero cross-block covariance in the archived table. Adding the squared positive standardized contrasts gives a joint distance after taking the square root.

| Redshift | Ratio of means | Model floor | Standardized contrast |
|---:|---:|---:|---:|
| 0.510 | 0.6215 | 0.7699 | 7.493 |
| 0.706 | 0.8918 | 1.2042 | 12.125 |
| 0.934 | 1.2230 | 1.8060 | 23.066 |

The distance to the relaxed region is 27.114779, above the six-dimensional Gaussian 95% radius of 3.548463. This is a retrospective compatibility check under the stated assumptions. The radius is a joint-region threshold. No discovery significance is assigned.

The revision changes the expansion history. At $\Omega_m=0.30$ the six-redshift fit without the new response has distance 3.200700 in twelve dimensions, below the corresponding radius 4.58542. At fixed scale the new response moves the prediction by less than $2.25\times10^{-6}$ in the whitened norm. The measurement therefore offers little leverage on the proposed physical link.

**A control that matters.** Let the detector efficiency vary in proportion to $f$ while the material clock rate stays fixed. This reproduces the event statistics. The models can diverge on an independently calibrated comparison of two stationary clocks. Unknown source strength and unconstrained clock drift could erase the distinction again.

[DESI DR2 inputs](../evidence/sources/G.md#g24) · [First model](../appendix/H/31.md) · [Revised fit](../appendix/H/33.md) · [Control models](../appendix/H/35.md)

## Hidden directions

Three sections of a synthetic light beam allow the assumed four-dimensional model to fit each pair of sections separately while failing on all three together. A fifth dimension with one unobserved transverse direction can restore consistency. Under the specified coupling bound, the required tolerance on its log-radius is about 0.405%. Requiring the full beam to avoid a focus for another affine unit increases that tolerance to about 2.414%.

The stronger constraint presumes information about all transverse directions. If the experiment observes only the visible block, it cannot certify that premise. An unknown coupling can also imitate a change in dimension. This example specifies an experimental requirement and supplies no detection of an extra dimension.

[Three-section example](../appendix/K/11.md) · [Hidden deformation](../appendix/K/13c.md) · [Numerical bounds](../experiments/beam_hidden_cert.py)

## Direction, memory and experience

In the thermal models of study Q, two systems can agree on all one-time distributions and rates of mean entropy production while differing in how easily a reader distinguishes forward from reverse paths. Changing the prior can even reverse their ranking. A physical reverse protocol has to be defined before making this comparison. A video played backward need not implement that protocol.

Study S tests a different question with [anonymized reports from Fairclough, Ogden and Baker](https://doi.org/10.24377/LJMU.d.00000195). Of 44 rows, 43 contain both a duration estimate and a rating of the passage of time. For each row place a rectangle around the estimated-to-actual duration ratio and the passage rating. Either orientation of the rating scale is allowed. A shared monotone model requires a nondecreasing chain through the retained rectangles.

| Error allowance | Same orientation | Opposite orientation |
|---|---:|---:|
| Exact answers | 10 of 43 | 11 of 43 |
| Ratio within 10%, rating within 1 point | 21 of 43 | 26 of 43 |
| Ratio within 20%, rating within 1 point | 23 of 43 | 27 of 43 |

A feasible chain witnesses the reported count. A partition of the observations into groups of pairwise incompatible rectangles proves that at most one member of each group can enter a chain. The counts match. The tolerances are assumptions in a sensitivity analysis. One report pair per person cannot rule out individual calibration, additional noise or a single latent process with more flexible readouts.

A similar distinction arises in personal identity. Two symmetric successors may inherit the same classical archive. A rule that uses only that archive cannot select one successor while respecting the exchange symmetry. The argument restricts criteria for personal continuation. It offers no count of subjects and no explanation of why either successor has an experience.

[Study Q](%E7%89%A9%E7%90%86%E8%BD%A8%E8%BF%B9%E4%B8%AD%E7%9A%84%E6%96%B9%E5%90%91/%E8%80%97%E6%95%A3%E7%9B%B8%E5%90%8C%E8%B0%81%E6%9B%B4%E5%AE%B9%E6%98%93%E5%88%A4%E6%96%AD%E6%96%B9%E5%90%91.md) · [Feasible chains](%E6%97%B6%E9%97%B4%E6%84%9F%E4%B8%8E%E6%97%B6%E9%95%BF/%E7%BB%93%E6%9E%9C/primal.csv) · [Exclusion certificates](%E6%97%B6%E9%97%B4%E6%84%9F%E4%B8%8E%E6%97%B6%E9%95%BF/%E7%BB%93%E6%9E%9C/dual.csv) · [Personal identity](../evidence/claims/H05.md)

## Evidence standards

The research charter treats the following as categories of support. They do not represent confidence scores.

| Code | What it records |
|---|---|
| E1 | An experiment or observation with traceable materials and conditions |
| E2 | A mathematical argument under explicit hypotheses |
| E3 | A consequence of an established theory within its domain |
| E4 | A numerical result tied to inputs, parameters, algorithms and tolerances |
| E5 | A falsifiable candidate with a prediction that separates rival models |
| E6 | An unverified conjecture with its missing evidence stated |
| E7 | A philosophical proposition with explicit assumptions and limits on testability |

The next step toward a common physical mechanism is a prediction across independently calibrated observables. A claim of shared ontology would additionally need a principle that constrains experience in a way competing theories cannot reproduce. The project has yet to establish either claim.

[Current assessment](../STATUS.md) · [Study guide A to T](STUDIES.md) · [Original working paper in Chinese](working-paper-20261223.pdf) · [Original research charter](%E7%A0%94%E7%A9%B6%E7%BA%A6%E5%AE%9A-V1.0.md) · [Technical sections](../appendix/README.md)
