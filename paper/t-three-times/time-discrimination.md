# T1 · Why equally precise clocks differ at a three-way time readout

**Research findings**: If only local timekeeping sensitivity, optimal identification of any two moments, and single carrier readout capability are retained, it is still not possible to determine how accurate a multi-timepoint timekeeping is. The following example involves a third physical system required for time synchronization. All signal sources are separable. The discrepancy arises from the relative chirality of the two records, the combined operations that can be performed on them, and the limited phase reference. No consciousness, reverse causality, extra spatial dimensions, or new dynamics.

**Relationship with the previous**: The estimated difference between parallel and antiparallel spin has been studied. [The direction estimation on a specific circle.](https://arxiv.org/abs/quant-ph/0412101), [Parallel and anti-parallel collective and local numbers](https://arxiv.org/abs/quant-ph/0004035), [Separable measurement of anti-parallel spin states](https://arxiv.org/abs/quant-ph/0611201), and [Tri-state local discrimination](https://arxiv.org/abs/1304.1555) are direct comparisons. The optimal reading of a symmetric pure state is given in [Eldar and Forney](https://arxiv.org/abs/quant-ph/0005132). [Finite reference frame](https://arxiv.org/abs/0812.5040) and [Optimal phase reference](https://arxiv.org/abs/quant-ph/0009117) have mature tools. The precise difference of different measurement categories in **Noisy discrete time-keeping task**, the weakening of finite reference differences, and the reproducible combined forecast are all independently calculated. The priority of these complete formulas has not been confirmed. E2, E4, L1–L7, L9: verification only. L8: numerical verification.

## 1 is fixed in time, prepared, and can be done.

Let $D(\theta)=\operatorname{diag}(1,e^{i\theta})$ represent the phase rotation, $\theta=\omega t$, $\omega>0$ with units of radians per second. Set

$$
\rho_\theta=D(\theta)\begin{pmatrix}p&c\\c&1-p\end{pmatrix}D(\theta)^\dagger,\qquad
 c=\eta\sqrt{p(1-p)},\quad 0\le p,\eta\le1 .
$$

In each re- preparation experiment, the probability is selected for $k=0,\ldots,m-1$, phase $\theta_k=2\pi k/m$. Take $m\ge3$. Investigate two records.

$$
\rho^+_\theta=\rho_\theta\otimes\rho_\theta,\qquad
 \rho^-_\theta=\rho_\theta\otimes\rho_{-\theta}.
$$

Second, the second quantum bit's energy levels can be adjusted. Adding a constant can make both generators correspond to non-negative energy. Both evolve according to positive physical time, with the symbols indicating the phase direction. This work does not require the two average energies to be equal. Allows readout to know the preparation type, with the target being guessed k, wrong answer or missed detection minus zero.

**Two common quantities cannot distinguish between the two records.**: Provide an ideal phase reference. At every pair of selected candidate times, the two Bloch vectors of the second qubit, after taking the conjugate, retain their magnitude and angle. This reflection can be realized in the at most two-dimensional space formed by the two vectors, and the sign on the orthogonal complement is chosen to make the total transformation a positive rotation. The unitary transformation on the same quantum bit can simultaneously transform these two candidates. Therefore, all measurements, any prior distributions, and any loss functions can be simulated simultaneously. The rotation depends on the selected time. Three vectors that form a basis in three-dimensional space cannot be reflected by a single positive rotation. Secondly, the phase derivative with respect to a single qubit is orthogonal to the Bloch vector, and the symmetric logarithmic derivative is equal to the vector derivative multiplied by the Pauli matrix, which can be directly substituted into the definition. Two separate qubit Quantum Fisher messages for physical time are identical to $8c^2\omega^2$ and the range is a negative digon of seconds. Two equivalent conclusions are both addressed to the source with finite reference restriction **Before.**.

**Include the external synchronization.** support system R initial state is $\sum_{\ell=0}^{D-1}r_\ell|\ell\rangle$, $r_\ell\ge0,\sum r_\ell^2=1$. The fixed phase can be eliminated by a diagonal transformation. Unlike signals, R does not experience the measured delay. The phase origin difference between the transmitter and receiver, $\phi$, is uniformly unknown over a full circle. The component of R multiplied by $e^{i\ell\phi}$, the angle of the signal is changed to $\theta_k+\phi$, and the overall density matrix is averaged over $\phi$. At each independent reset, no auxiliary time reference is leaked. Definitions

$$
a=\sum_\ell r_\ell r_{\ell+1},\qquad b=\sum_\ell r_\ell r_{\ell+2},
$$

The boundary term is zero. The ideal reference frame is expressed in the limit of $a=b=1$. The separable method refers to the sum of products of positive operators on B and AR. It includes the treatment of classical information exchange between two locations, but **No, no.** treats all separable measurements as achievable at both locations.

## 2: Accurate timekeeping boundary

$P_{\rm sep}^{\pm}$ is the success rate of the above-mentioned symmetry supremum, $P_{\rm all}^{\pm}$ is the combined read supremum, $s=\sqrt{p^2+(1-p)^2}$. then

$$
\boxed{P_{\rm sep}^+=P_{\rm sep}^-=P_{\rm all}^+
   =\frac{1+2\sqrt2 ac+2bc^2}{m},\qquad
 P_{\rm all}^-=\frac{1+4acs+2bc^2}{m}.}
$$

So change the most excellent margin of orientation

$$
\Delta_m=\frac{4ac}{m}(s-1/\sqrt2).
$$

The difference is positive at $a>0,c>0,p\ne1/2$. Even if there are only two energy level coherence $b>0$ s, it is not possible to replace the adjacent energy level coherence s in this experiment. If there is no phase reference, both $a=b=0$ and $1/m$ can only be guessed. If only two scales are present, the angle $0,\pi$ remains unchanged after the rotation. The three different moduli m are no longer distinguishable and cannot be extrapolated from this formula.

## 3 Proof

**Union of the upper bound.** against orientation is fixed to X in B. In the following two models, the signals rotate according to the total excitation number $j=0,1,2$. The initial diagonal element of the second quantum bit becomes $1-p,p$. In base $00,01,10,11$, block 1 is the middle two. Due to the integration over the unknown origin, only the $\ell+j$ component of the matrix remains unchanged. Any measurement can be performed on these blocks by removing the off-diagonal terms, and the success rate remains unchanged. The average of the scale cycle group is taken, with each scale effect derived from the zero scale effect. Due to $m\ge3$, the three diagonal elements of each total block are multiplied by m and remain equal to zero. By Gram, it is equivalent to selecting two unit vectors for 00 and 11, and two orthogonal unit vectors for 01 and 10. The column does not exist and should be deleted directly.

Command $q=1-p$. When the reference amplitude is ignored, the signal density matrix points from 00 and 11 to the two middle rows vector, respectively

$$
(+)\quad c(p,p),\,c(q,q),\qquad
  (-)\quad c(p,q),\,c(p,q).
$$

The terms from 00 to 11 are all $c^2$. The contribution of each vector and Gram readings is a maximum of its parameters and the last of its own. In the two models, the vectors are in the same direction, and all upper bounds are simultaneously achieved. Take the middle two columns as the standard basis, and take the endpoints as $w_+=(1,1)/\sqrt2$ or $w_-=(p,q)/s$. Reintroduce the reference amplitude, sum over all blocks, with terms multiplied by a for spacing one and by b for spacing two. Non-diagonal items with conjugate to count twice. Diagonal contribution is 1. This leads to two combined optimal expressions. If the amplitude is zero or the block is incomplete, take the principal subblock of the same matrix.

**Why do you have the same line?** In unreversed coordinates, partially convert B to exchange two average sources, and R remains unchanged. The transposed separable effect remains a separable effect, and the probability inner product remains unchanged, hence the entire set of conditional probability tables for the separable readings is identical. They are restricted by the positive-clockwise optimal values. Even if all parts are transposed in a positive reading, the upper bound remains valid.

**Achieved.** command $|s_0\rangle=(|01\rangle+|10\rangle)/\sqrt2,\ |d_0\rangle=(|01\rangle-|10\rangle)/\sqrt2$. Ideal reference optimal seed multiplied by m is

$$
|u\rangle\langle u|+|d_0\rangle\langle d_0|,
 \qquad |u\rangle=|00\rangle+|s_0\rangle+|11\rangle .
$$

This is the average of the outer product of two unnormalized vectors, $|u\rangle\pm i|d_0\rangle$. The second-order amplitude determinant for each is $1-(1+i)(1-i)/2=0$, and they are all product vectors. Apply phase effect $|e_\alpha\rangle\langle e_\alpha|d\alpha/(2\pi)$ to R, where $|e_\alpha\rangle=\sum_\ell e^{i\ell\alpha}|\ell\rangle$. Given the measured value, rotate the signal according to the specified angle. After integration, the term $\ell+j$ is exactly preserved and the upper limit is achieved. The effect is completely separable. Negative spin is realized by the transposition of B. Positivity and completeness are guaranteed by the construction. Proof.

## 4 What parameters reveal the most differences?

Gives D, a to an Rayleigh -manufacturing array with zero angles and $1/2$ top-down adjacent. substituting finite difference equation for sine and zero additions at both ends, to maximize eigenvalue and normalization vector

$$
a_{\max}=\cos\frac{\pi}{D+1},\qquad
 r_\ell=\sqrt{\frac2{D+1}}\sin\frac{(\ell+1)\pi}{D+1}.
$$

This only optimizes the difference in two types of reading. There are b items that cannot be used in conjunction with the same optimal declaration regarding absolute success rate. Fix $\eta>0,a>0$, let $x=p(1-p)\in[0,1/4]$. The difference is proportional to $\sqrt x(\sqrt{1-2x}-1/\sqrt2)$. The zero of the directional derivative at the interior point is equivalent to $1-4x=\sqrt{(1-2x)/2}$, and the unique feasible solution is $(7-\sqrt{17})/32$. The boundary values are all zero. $p=0.9$ is close to the optimal.

|Fixed three scales, $p=0.9,\eta=0.9$|Unidirectional or mirror-image separable upper limit|Mirror-to-mirror optimal coupling|The percentage point difference.|
|---|---:|---:|---:|
|No reference| 33.33% | 33.33% | 0 |
|Two-level reference frame, equal amplitude| 46.06% | 49.63% | 3.57 |
|Five-level reference frame, sinusoidal amplitude| 58.21% | 64.40% | 6.19 |
|Ideal reference frame| 63.65% | 70.79% | 7.14 |

A cross-condition forecast involves changing the reference from two energy levels to five and adjusting the scale from three to four. If the signal, noise, and measurement optimality remain unchanged, the ratio of the new difference to the original difference is $3\sqrt3/4$. The calculation has eliminated $p,c$; the results of the two groups should not be fitted separately. Only when both optimal values achieve or have independent error certificates can the ratio be considered a direct testable equation.

## 5 leaves the quantum record for later reading.

When waiting for $\tau$, the reference is relative to two signals with zero-mean Gaussian phase perturbations and variance $2\gamma\tau$, $\gamma$, with units of per second. The Fourier coefficient of the phase distribution at distance h multiplied by the reference matrix element at distance $e^{-h^2\gamma\tau}$. In the above proof, the edge coefficients remain non-negative, and the optimal reading remains unchanged. And...

$$
a(\tau)=a(0)e^{-\gamma\tau},\qquad b(\tau)=b(0)e^{-4\gamma\tau},
 \qquad \Delta_m(\tau)=\Delta_m(0)e^{-\gamma\tau}.
$$

First, measure the decay of the phase memory, and then predict the timekeeping difference. If the decaying source emits two signals and a reference signal **Same as the original.** at random angles, these angles can be incorporated into the origin average, and the difference remains unchanged. The same single-piece noise spectrum, with different correlation methods, leads to different forecasts. Complete incoherence provides no available reference. The connection to [R6](../r-interference/record-and-motion.md) is that readability is limited by coherence. The timing reference and memory are assigned to specific physical systems.

## 6: Calculation and verifiable conditions

[Procedures](clock.py) uses Python 3.12, NumPy 2.3. Run python3 and -B clock.py after copying this directory. The data is assembled on the entire $4D$ -dimensional matrix, and the dual upper bound is constructed by the singular value decomposition of each off-diagonal edge. For the rank side $suv^\dagger$, add $suu^\dagger,svv^\dagger$ to each of the off-diagonal blocks and subtract the original off-diagonal matrix to obtain a positive semi-definite matrix. The block-diagonal terms remain constant across all scales, and when divided by m, they yield an upper bound on the success probability of any measurement that is jointly dominant over all prior states. The maximum value of [600: Parameters](results/rates.csv) to achieve, upper bound and formulae residual is less than $5\times10^{-16}$. [162 time-combined preorders](results/binary.csv): No limit on verification. There is [One to one hundred energy levels](results/levels.csv) and [Binomial distribution criterion](results/decision.csv). All of these are model calculations.

**Experimental plan.** is selected with five energy levels and three scales. If independent calibration ensures that the maximum success rate for all separable measurements is increased by at most 0.01, and that the specified joint reading performance decreases by at most 0.01, then the conservative zero hypothesis $P\le0.593$ is adopted as the target $P\ge0.634$. independent and identically distributed At least 748 times in 1,213, single false positive rates at most 0.049375, and target effectiveness at least 0.90014. Summation with integers, without normal approximation. Counting is restricted to the unique primary comparison and does not include the calibration cost for error bounds. Preparation, timing, and setting must be blind. In independent calibration, the average trace distance with prior state restrictions can be used to limit the probability deviation of any effect. If there is a confidence failure probability associated with the calibration process, an additional false alarm budget must be allocated. Trial-related, result-based screening, or reference leakage will render the criterion invalid.

Above the separable upper bound will exclude these types of measurements, and prior to investigating leaks outside the restricted dimensions, the following must be verified. It is not possible to independently refute the quantum theory below the joint optimal. If actual measurements and preparation are subject to independent error guarantees but continue to deviate from the reference in the absence of such guarantees, the original point distribution, correlation phase noise, and preparation model should be prioritized for inspection. No new experiments were conducted.

**No proof.** Here is a clock, preserved phase memory, and distinguishable observation operations, all defined by physical evolution parameters. It does not arise in the universe of timeless existence, and it does not include any premises concerning the subject's experience. An automatic counter can verify all formulas.

## 7: Counterexamples to the most easily misread conclusions.

**Finite reference frames can differ in their choices.** The rotation about the 1 axis is not necessarily equivalent to the original point average. Fix the preparation of the 4 -th section, use a sinusoidal reference with equal probability from $0,2\pi/3$, and a two-out-of-one success rate for the same directionality is 0.767533. The mirror direction is 0.787283. The signal and reference are first averaged in phase, and the optimal value is calculated using $1/2+\|\bar\rho_0-\bar\rho_1\|_1/4$. Therefore, to test "two out of three are identical, and one is different," one should compare with the ideal reference column, or establish a threshold independently for finite reference errors. The five-level scheme examines the difference between separate and combined reading methods under the same reference frame.

[Another calculation.](finite.py) is sequentially prepared in the original basis, and the average of $2D+9$ equally spaced origin points is taken. The highest non-zero harmonic does not exceed $D+1$, and the summation precisely realizes the continuous average. Apply the equivalent independent reference decoherence to the density matrix. Generate python3 and -B finite.py, and use [In the context of finite reference, the binary choice.](results/paired_finite.csv) and [216 group refers to delayed phenomena.](results/storage.csv) in the unprocessed state.
