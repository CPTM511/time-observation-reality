# How many notions of time can one table of entropies support?

spacetime Rebuttal three · H01, H02, H04, H08, H17, H18 · 2026 Year 12 Month 23 Day

**The most valuable is a forecast that can fail.**: In the same physical system, can one predict, before any detection wave is emitted, the time required for a wave to travel from this region to that region and return?

We derived a conditionally related relation and independently allowed the wave packet to propagate in the microscopic quantum model, verifying the result. Subsequently, the two propagation processes were combined intentionally. Only one clock formula yields values that precisely fall between two actual propagation delays but do not correspond to any specific propagation process. By combining the data from three different temperatures, it is possible to reclassify them within the known model class.

**Evidentiary scope.** is an analytical derivation and microscale model calculation, E2, E3, and E4. Part of the inverse problem has been explored to L9. Without actual experiments, without deriving general relativity from fundamental theory, and without proving the existence of multiple time axes, the study remains incomplete. The term 'multiple times' refers only to different patterns of signal pathways and local clock markings. The thermal region entropy mixes with thermal fluctuations and quantum correlations, and cannot be treated as a pure entanglement quantity.

[Derivation and Distinctive Conditions](thermal-geometry.md) · [Microscopic model and re-calculation](reproducibility.md) · [Initial scheme and additional verification](design.md) · [The previous article's unbound state inversion.](../d-spacetime/entanglement-clock.md)

## One, from a position problem, obtaining a time forecast.

In one-dimensional space, the intrinsic distance $l$ is used to mark the position, and $N(l)>0$ simultaneously controls the rate of the local clock relative to the common coordinate and the propagation speed of the coordinate pattern. Take the signal at one. Remember.

$$
X(a,b)=\int_a^b \frac{dl}{N(l)},\qquad a<b.
$$

The real timer target is the time the local clock on the left side $\tau_a=2N(a)X$ and the right $\tau_b=2N(b)X$. It is assumed that there exists a material clock and its relationship with this pattern. The clocks are then changed to test the consequences.

The difference in entropy between two states in the same region, denoted as $Y$. An example is the state at temperature $T$ minus the ground state, or the state at temperature $2T$ minus the state at $T$. If, under a fixed physical structure, it only changes through a dimensionless quantity $T X$, i.e., $Y=\Phi(TX)$, and the selected response is non-zero, then direct differentiation yields.

$$
\boxed{\quad\tau_a=-2\,\frac{\partial_{\ln T}Y}{\partial_aY},\qquad
 \tau_b=2\,\frac{\partial_{\ln T}Y}{\partial_bY},\qquad
 \frac{N(a)}{N(b)}=-\frac{\partial_bY}{\partial_aY}.\quad} \tag{1}
$$

When changing the temperature scale, all non-zero temperature scales are scaled by the same proportion. This version does not require knowledge of the expression for $\Phi$, the central charge, or the absolute temperature scale. The magnitude of the relative temperature change and spatial displacement must be determined. If the output has undergone a fixed, monotonous transformation, and its derivative is non-zero, then the three ratios are unaffected.

**Where is the physical content?** The derivation itself is merely the chain rule. The key hypothesis is that the length involved in influencing local information during temperature control is equal to the optical length associated with the independent transmission of the signal, and that the clock used for reading is compatible with the propagation law. Between the thermal and ground states of one-dimensional conformal field theory, [Known single-zone results](https://arxiv.org/pdf/1608.01283#page=12) gives $Y=(c/3)\ln[\sinh(\pi TX)/(\pi TX)]$, and their difference vanishes upon local identification. Changing the medium or scale may result in the hypothesis failing.

A single equilibrium state's entire entropy table may also fail to recognize the speed of light, [The flat initial thermal state and the curved vacuum.](../d-spacetime/entanglement-clock.md) is an example. An additional controlled state change has been introduced. It provides additional information for distinguishing between material states and geometric backgrounds.

## Two different entropy formulas are not used to generate the answer.

The test object is the infinite free Fermi chain. The amplitude of particle movement between adjacent lattice points varies with position. We obtained results along three computational paths.

1. **From state to entropy.** computes the scattering integral for hot particles incident on half-infinite leads, and determines the reduced correlation matrix and eigenvalues for each interval. Compute the von Neumann entropy from the eigenvalues. The predictive program only sees the region entropy and its difference.
2. **From propagation to delay.** calculates the slope of the microscopic propagation amplitude phase near the half-filled Fermi energy, and determines the bidirectional group delay. Consider the propagation of a Gaussian wave packet through the Schrödinger equation for a finite chain, and extract the peak and centroid of the probability flow from six positions at the time of arrival. The propagation is divided into two directions, and the sum simulation immediately returns. The former is in the narrowband limit, and the latter contains a finite bandwidth and waveform distortion.
3. **From matter to the clock.** selects an independent two-point oscillation device with the same local amplitude of jump, using the splitting of the two energy levels as the frequency reference. It demonstrates a clear coupling assumption. The convention within the medium cannot replace the experimental verification of a static gravitational clock.

The jump modulation from the center to the far end is 35%. $m$ is the number of grid points for each macroscopic length unit, and when $m$ is increased, the temperature is adjusted in synchronization to maintain the product of the macroscopic temperature and length. Six positions consist of 15 segments and 30 directed time units. In each method, all directed data within the specified endpoint are taken as **Maximum relative error**. Space derivative takes a small step of $\pm0.005$ with four steps finite difference, logarithm temperature. Single-state preparation with an unbalanced heat source, multiple temperature control balances, different resource requirements.

| $m$ |Single-particle four-point round-trip error|clock-rate ratio error of single five points|Two-point temperature control error.|The temperature-controlled two-point velocity ratio error|
|---:|---:|---:|---:|---:|
| 4 |Unacceptable solution| 31.57% | 12.72% | 7.19% |
| 8 | 39.26% | 6.39% | 2.56% | 1.44% |
| 16 | 14.28% | 1.43% | 0.558% | 0.328% |
| 32 | 4.02% | 0.353% | 0.137% | 0.081% |
| 64 | 1.04% | 0.088% | 0.034% | 0.020% |

[Singlet basis state](results/micro.tsv) · [Temperature Control Table](results/two_site_summary.tsv) · [The entropy input and forecast in each direction.](results/two_site.tsv)

The 0.034% here refers to the relative delay in the microgroup. The peaks of the independent numerical propagation are characterized by different errors. When the main example $m=64$ occurs, the initial wave packet amplitudes are respectively 0.4, 1, and 1.6 macroscopic units, with maximum errors of **0.183%, 0.038%, 0.026%**. If you read the probability stream centroid, it is about 0.096%, 0.027%, 0.030%. These values include the "time used" in the evaluation. [wave packet by paragraph](results/pulse_comparison.tsv)

**Intensive competition benchmark.** If you know the full jump range in advance, the maximum error in the main case $m=64$ is about 0.0029%, which is more accurate than reverse americium. Only knowing six positions, using the trapezoidal method for integration, the error is approximately 3.50%. Assume complete flatness, with an error of approximately 27.0%. Thus, the value of the inverse is in predicting propagation from another class of data and verifying the compatibility of matter, state, and clock. The complete Hamiltonian is available, and the propagation can be calculated directly.

**Failure and constraints.** Under the same grid, the single-state method changes the temperature ratio of two heat sources from 0.4 to 0.95, and the round trip error at four points rises to 64.3%. If the endpoint titration is shifted during temperature control, then 0.034% becomes approximately 1.25% due to the additional derivative deviation. If the square of the local jump intensity is used as the new clock rate, the maximum error in the original forecast for the new clock is approximately 49.8%. Apply the low-temperature second-order approximation to all intervals, resulting in a main example error of approximately 41.5%. [Comparison table](results/simple_controls.tsv)
## Three, why do you read a clock that doesn't exist when you mix two physical processes?

Take two independent chains with spatial modulation 0 and 55%, both at the same temperature. Only the total entropy of each interval is surrendered. Since the state is a product state, the region entropy adds up. Set $w_p$ as the $p$ ratio of contribution to total temperature response. When the contributions are all positive, the expression (1) is used in the total entropy.

$$
\frac1{\tau_{\mathrm{eff}}}=\sum_p\frac{w_p}{\tau_p}.
$$

When the difference between the two times is sufficiently large, the weighted harmonic mean will be far from both values. Examples are taken from the 0 to 3 positions, and $m=64$ is counted according to the local clock specified. The bidirectional propagation time of two chains is **5.000 and 7.800**, yet the total entropy indicates **6.521**, and the relative distance to the nearest chain remains 16.4%. [Mixed sample](results/two_channels.tsv)

How to check? Change the temperature. For two conformal patterns with equal weights and known values, let the logarithmic coefficients be $\gamma=c_{\rm each}/3$. Measure the total entropy in each of the $T,2T,4T$ categories. Command $z_p=\pi T X_p$. The entropy difference between adjacent bands, when divided by $\gamma$, is exponentiated separately.

$$
P=\cosh z_1\cosh z_2,\qquad Q=\cosh(2z_1)\cosh(2z_2).
$$

$P^2$ and $(4P^2+1-Q)/2$ are exactly the product and sum of $\cosh^2 z_1,\cosh^2 z_2$, and the quadratic equation can solve for the two unordered optical lengths. If they are different, then the endpoint derivatives can be used to distinguish between the two propagation times. If the same, the two will be combined into a total weight, and this cannot be used to determine the number of microscopic sources.

The previous segment, divided into three temperature components, is denoted as **4.999 and 7.817**. Here, three temperature scales are used, $0.3,0.6,1.2$ (units $\pi mT$), differing from the mixed use of single-point local response input. 15 section has a feasible solution in 14 section, and 9 section satisfies that the error in both channels and in both directions is less than 1%. The rightmost discriminant is negative, and thus cannot be used to confidently assert the presence of real roots. Two identical chains did not yield acceptable separation results under the grid and three different temperatures. [Each segment is independently split.](results/separated.tsv)

## Four: Ensure the target interval is completely obscured before inspection.

This step was designed in response to a single segment failure. In each round, one entire segment of three temperature levels and their endpoint gradient is hidden, using the total entropy and rate of change from the other 14 segment. The optical length along each ordered path must be additive, and the five adjacent spans should be estimated first, followed by the estimation of six local slopes. Subsequently, predict the two different propagation times for the segment that had not been seen before. Use another pair of temperatures, $\sqrt{2}T,2\sqrt{2}T$, to evaluate the total entropy difference of the hidden region. The names of the two patterns can be exchanged in their entirety, and no preference should be given to any particular arrangement in relation to the answer.

|Situation, $m=64,\ \pi mT=0.3$|The number of segments where the two-channel forecast reaches 1%.|Maximum relative error in all timing.|No evidence of the total entropy difference in the average absolute error for a single channel.|Same term, two channels.|
|---|---:|---:|---:|---:|
|0 and 55% modulation| 15/15 | 0.5205% | 0.003155 | 0.00003984 |
|22% and 47% modulation| 14/15 | 1.033% | 0.0007454 | 0.00003435 |
|Same as 35% modulation.|Cannot be separated|Invisible second branch| 0.00005320 | 0.00005320 |
|A global slowdown, with a reversal of order during transit.| 14/15 | 1.010% | 0.001746 | 0.00006390 |

The rightmost interval where the discriminant failed to evaluate was left for the first line, with two positive forecasts designated as 2.005 and 1.800, and independent timing designated as 2.000 and 1.805. Raise to $\pi m T=0.6$, only the error in 1/15 is kept within 1% in the first row, with maximum error reaching 7.44%. Therefore, "can be separated" must specify the temperature and scale. When the channels are the same, the second set of entropy models can still fit the entropy, but the separation of local slopes fails. At this point, retain the simpler descriptions.

[All segment results sequentially](results/hidden.tsv) · [Group of failed cases summary](results/hidden_summary.tsv) · [The region assigned to inversion and the list of verification columns are provided.](results/hidden_input.tsv)

All wheels share the same chain and overlapping spatial data; 15 is the number of hidden intervals and cannot be treated as 15 independent experiments. Addition and finite mode numbers are themselves strong assumptions. Double-channel models required more parameters than single-channel models, hence the comparison was conducted on the temperature and position that were not involved in the fitting process. This result does not guarantee unique decomposition for any continuous spectrum, interaction pattern, or adjustable instrument response.

## Five. The location of the literature and the content that can be refuted.

- **Direct precedents.** [Bonnes, Pichler, Läuchli, 2013, and B, Section III, Table I](https://arxiv.org/pdf/1304.5340#page=4) has extracted speed information from the heat of the Hubbard chain Rényi ricium. One-quarter filled long volume terms determine the sum of the reciprocals of the two velocities, and cannot be separated independently. This is precisely the threshold that must be exceeded here. This work employs the nonlinear temperature variation within a finite interval and the endpoint gradient for the analytical separation of the two equal-weighted branches, under spatial non-uniform conditions, and for local timing and verification. No original interaction Hubbard data has been redone, much less the raw data is sufficient to separate the two speeds.
- **The model and tools are known.** and [Eisler and Zimborás](https://arxiv.org/pdf/1311.3327#page=2) have investigated the discontinuity in momentum occupation at different temperatures. [Tonni et al.](https://arxiv.org/pdf/1712.03557#page=13) discusses the relationship between position-dependent jumps and conformal factors. [Waintal et al.](https://arxiv.org/abs/2407.16257): A systematic discussion of open quantum transport. [Gustafson et al.](https://arxiv.org/abs/2103.06848) discusses the delay of wave packets and scattering phase shifts. We have adopted these mature ideas.
- When other conditions are retained for **Falsifiable consequences.**, changes in temperature, changes in signal wave species and changes in position can be tested for (1), independent channel plus and shared a transport geometry. If all errors are controlled, and the timing continues to deviate, then one should abandon the judgment that this physical system satisfies the set of common assumptions. If the same external clock is used to compare different modes, it can be observed that the local markings exactly cancel the overall speed difference.
- **What is missing?** has not yet aligned the true temperature of the laboratory, the regional entropy, the spatial calibration, the independent clock, and the multi-mode propagation simultaneously. No other studies have been subjected to external peer review. There is no evidence to suggest that consciousness reading has an independent effect on thermal response or signal timing. Remove the extra physical dimensions, the causal role of consciousness, or the assertion that "information created time," and full simulation still arises in low-dimensional quantum dynamics.

**The significance of the total problem.** A rule of information can predict a clock, but its physical meaning depends on what is being transmitted, which clock is moving, and how the state is switched. Successful predictions support the idea that certain observables share an effective structure. Distinguishing this form of shared ontology from common ontology requires independent verification across different material carriers, measurement methods, and scales.
