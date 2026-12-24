# Reanalysis of the ion experiment

Empirical Appendix B · 20 Reanalysis of Public Ion Experiments, Two-body Dynamics and Unmeasured Information Boundary · 23 December 2026

**The outcome depends on what is recorded and the reference direction used.** On a public 20 ion chain, the phase agreement and the Hamiltonian check by the author 's simulators can limit the next direction of staggered magneticization by readings obtained at the same moment and times preparation. No associated events were detected and the most unfavorable value is taken. The conservative interval between 2.0 and 2.5 excludes zero slope, and the six sampling points between 1.0 and 3.5 of the fine distribution are excluded zero. The overall error of the 96 fractions listed in each of the two categories is controlled.

There are two restrictions. First, the experiment employs measurements with known physical evolution equations, and no physical time is produced arbitrarily from static records. Second, statistically incompatible readings have been observed when the same ion is measured in a different group. All of the following physical inferences explicitly state dependence on joint preparation and calibration. No independent proof has been provided that the equipment noise is below the required upper limit.

## B1 Data and temporal order

[Original experiment](https://doi.org/10.1103/PhysRevX.8.021012) tracks the readout after the alternating arrangement of ion spins. [Subsequent state reconstruction studies](https://doi.org/10.1103/PRXQuantum.4.040345) provides [Original table and theoretical simulation](https://zenodo.org/records/7697376). This report uses original experimental counts. The theoretical state provided by the author is treated as a standalone competing model. Details are available in [Sign-off, license, extraction, and sequence.](data/sources-and-licenses.md).

At each nominal time interval, there are 27 measurement configurations, where measurements at three specific points are repeated every three locations. The actual number of times a primary file is indexed to the time of the original file, 8 the actual number of times set at each time is 1300, 1000, 1000, 900, 1000, 1000, 700, 1000, total **213300** the full twenty-digit readings. The paper describes 1000 trials per setting. Our counts use the actual archived row lengths. 8×27 's histogram has been cross-verified with the frequency counts previously stored by the author. The specific relationship between the original paper and the archived records remains undetermined.

This is **Retrospective review of published materials**. The first three-logarithm interaction test will be designed into a local file before its results are analyzed. [Test design](raw-data-plan.md) · [Two-body correspondence](two-body-control.md) · [Direction determination](direction-plan.md) · [The selection process of the rate of change.](rate-design.md). The three subsequent results each indicate what was observed. No external pre-registration or new experiment. The 1% error control below is a clearly listed tester and cannot be interpreted as a single 1% confirmation of all options for this item.

## B2 how many relationships have been recorded?

At the given time and configuration, take the continuous three digits. Let 0 and 1 be $+1,-1$, and obtain $x,y,z$. Allow each eight-square table to have different constants, three single terms, and three double product terms. Is it necessary to include three multiplicative terms?

$$
\ln p(x,y,z)=a_0+a_1x+a_2y+a_3z+b_{12}xy+b_{23}yz+b_{13}xz+qxyz.
$$

In the case of positive probability, $8q=\theta=\sum xyz\ln p(x,y,z)$. If $q=0$, the eight-cell distribution is represented by a constant, a single-term, and a double-term logarithmic model. This assumption allows for strong pairwise correlation and does not require independence.

### Conditional precise verification

Let $s_v=(-1)^{\#1(v)}$ denote the parity symbol of the triple v. For each table, fix all two-dimensional edge counts, starting from the measured table n, and the remaining table must be $n_v+s_v t$. t is a non-negative integer that ensures the non-negativity of all cells. This can be directly verified by completing each two-dimensional edge table row by row and column by column. Given these margins, the independent and identically distributed polynomial distribution gives rise to

$$
\Pr_\theta(t\mid\text{marginal})=
\frac{e^{\theta t}/\prod_v(n_v+s_vt)!}
{\sum_l e^{\theta l}/\prod_v(n_v+s_vl)!}.
$$

Constants, main effects, and all two-way interactions. $\theta=0$ as null hypothesis with live measurements on both sides, with smaller end probabilities multiplied by two and cut to 1. Only one possible case is designated as 1. Invert the tail probability of each $\theta$ with equal signs on both sides. See [Agresti provides a review of the review of exact contingency tables.](https://alanagresti.com/articles/agresti_1992.pdf).

|Item|Results|Explanation|
|---|---:|---|
|All times, settings, and starting points|3888|8×27×18, overlapping, not independent|
|Edge fixed without degree of freedom|122|Still remaining in the denominator.|
|Bonferroni, whole group 0.01|325|Item by Item $p\le0.01/3888$|
|Holm step, same whole clan|326|Auxiliary comparison|
|Each consecutive 100 column is fixed at the edge.|313|Within the group, stability is maintained, and each group may have different lower-order parameters.|
|Two Bonferroni s reject.|305|The stability assessment of the same data set.|
|The front and back halves are each subjected to the same threshold.|75|Effectiveness decreases, and cannot be considered as independent repeated experiments.|

The number of samples verified at each moment is 0, 0, 15, 38, 52, 59, 48, and 113. At each instant, the frequency of occurrences, the distribution of signals, and the number of testable tables are different; therefore, these numbers cannot be regarded as physical quantities that grow with time. An 35424 double-conditional test was performed for single bit and three bit -cell frequencies in the first and second half of the file sequence, which was not rejected under whole 0.01. This result cannot rule out drift, continuous correlation, common preparation error, or file reordering. When partitioned by the 100 column, the conditional zero distribution of each convolutional group is still evaluated as the total count relative to the central condition of the two-sided rule.

**Revisable strongest example.** is called 3.5 ms, 10 line settings, starting 0, all numbered from 0. X, Z, and X axes. The first and last entries in the table are the row and column labels, and the numerical values represent the counts.

|The middle one|First|Last 0|Last 1|
|---|---|---:|---:|
| 0 | 0 | 173 | 38 |
| 0 | 1 | 43 | 165 |
| 1 | 0 | 156 | 140 |
| 1 | 1 | 145 | 140 |

The same number of 338/419 at the end of the intermediate record 0 is approximately 80.7%. At the time of recording 1, 296/581 occupied 50.9%. Two-layer advantage compared to 16.238 is $\hat\theta=2.78733$. Condition p approximates $2.52\times10^{-22}$, and 3888 approximates $9.79\times10^{-19}$. Sync 99% confidence interval vs. $\theta$ is [1.3790, 4.2713], showing values rounded. The four fractions, half-and odd, are in the same direction of deviation, block p about $7.12\times10^{-23}$.

If these three classical records are stored as diagonal reference states, the product coefficients in the negative logarithm are $-\theta/8$. Prepare two inputs, each with equal probability on four even or four odd feet. All single and double occupancy distributions, as well as the spectra of each subsystem, are identical. The difference in relative entropy with respect to the reference record is $-\theta/4$, and the dominant interval is approximately [−1.068, −0.345]. This inference is derived from the count of E1 and E2 equations for **Output record**. The ionized state is not uniquely determined outside this basis.

### Two competitive interpretations that can't be ignored.

**Hiding a single ordinary binary variable is sufficient to fit any positive probability table.**, $h=\pm1$, and $a h(1+x+y+z)$ are included in the joint logarithmic probability. This has only one and two roles. After the summation eliminates h, the three new coefficients are:

$$
q(a)=\big[\ln\cosh(4a)-4\ln\cosh(2a)\big]/8.
$$

The derivative of $a>0$ at $\tfrac12\tanh4a-\tanh2a<0$ is 0, decreasing to negative infinity. Invert a visible variable to change its sign. After q is selected, the remaining low-order terms are directly added, resulting in a strictly positive table. All 3663 tables without any blank spaces have been numerically reconstructed, with an absolute maximum error below $8\times10^{-16}$, including all 325 main results. It selects parameters for each different table without providing a shared time evolution. See the relevant transformations in [Yoshioka, Akagi and Katsura](https://arxiv.org/abs/1812.05269).

**Two-body quantum exchange is sufficient to generate three-dimensional signals.** takes $H/\hbar=g(X_1X_2+Y_1Y_2+X_2X_3+Y_2Y_3)/2$ in three spins, starting from $|010\rangle$. The intermediate state within the single excitation subspace is coupled only with the symmetric superposition states at the two ends, resulting in $\sqrt2g$. The probability of observing XZX after reading 0 is $\sin^2(\sqrt2gt)$, and the results on X are identical. When 1 is reached, the two ends are independent and uniform. If the endpoint is read wrong, the relevant amplitude is left with $\eta=(1-2e_1)(1-2e_3)$, when both layers have positive probability and $|\eta|<1$ has $\theta=4\operatorname{artanh}\eta$. This example illustrates how association is generated, excluding the experimental results involving 20 ions. The values vary when the middle is noised, the associated misunderstandings are allowed.

## B3 can be predicted across window two-body model.

### From existing theoretical states, verify the actual calculation conventions.

The literature employs the XY exchange representation under the strong field approximation. Strictly exchangeable preserves the excitation number. The weight of the vector in the 3.5 milliseconds sector is 0.99981317, and the remaining is approximately 0.0187%. This suggests that the original simulation should be verified for its complete representation. Directly from the given parameters, the following convention is re-established: all eight saved game times are fully reproduced.

$$
H/\hbar=\sum_{i=0}^{19}(B+B_i)Z_i+2\sum_{i<j}J_{ij}X_iX_j,\qquad
|\psi(0)\rangle=|0101\cdots01\rangle .
$$

Here, the parameter matrix i=0 corresponds to the binary least significant bit, and $B=5000\pi\,{\rm s}^{-1}$. The highest-order bit in the table is placed in the previous order, and J and the local field are in reverse order. The integer representation of the alternating initial state is 349525. The convention for summing over $i<j$ is applicable only for 2. The determination of these choices through time units and vector calculations cannot be used to guarantee that all parameters of the actual hardware are free from error.

the H Keep global Z parity, in $2^{19}$ Viper sector, using Walsh Convert Calculator X Item, Calculate in base Z Item, Expand Chebyshev Time Evolution. Let $R$ be greater than the sum of all normed elements, and let $z=Rt$ be preserved while 1310 is in the order of the elements. The generating function of Bessel on the circle of radius $e^s$ is $|J_n(z)|\le \exp(z\sinh s-ns)$, hence the tail and upper bound are $2\exp(z\sinh s-(m+1)s)/(1-e^{-s})$, and $s=\operatorname{arcosh}((m+1)/z_{\max})$ is taken. The upper bound is non-float error-free and is only controllable. The maximum difference of vectors in the residual and archive, below $5.67\times10^{-12}$, and the maximum difference of elements in the continuous three-dimensional reduced matrix below $4.17\times10^{-14}$. Changes in the order of indices, the sign of the field, or the deletion of coefficient 2 clearly deteriorate the result. [Recomputed records](results/dynamics_check.txt)

### The success or failure of the same dynamical system.

For each theoretical three-dimensional reduced state and corresponding setup, calculate the eight-fold probability Born. Take the logarithmic interaction of $\theta_{\rm sim}$ and revert to the conditional distribution of B2. Repeat each grid with a conservative bilateral binary test, multiplied by $8\times3888$ to control the entire population. The following table assumes that each individual is independently flipped with a fixed probability, and four cases are reported, with the optimal one not being considered as the pre-defined value.

|Each individual makes an error.|325 Zhang Zhong direction coincides.|Conditional distribution incompatibility|At least one incompatibility, t>0 of 3402 instances.|t>0: The total variation in the median.|
|---|---:|---:|---:|---:|
| 0 | 321 | 33 / 3546 | 249 | 0.0557 |
| 1% | 321 | 15 / 3888 | 105 | 0.0533 |
| 2% | 321 | 13 / 3888 | 89 | 0.0524 |
| 5% | 321 | 13 / 3888 | 264 | 0.0602 |

When the misread is absent, the initial state contains 342 particles in the theoretical zero-probability grid, directly violating the support set. They did not enter the condition requiring a finite number of checks, and the threshold is still divided by 3888. Three types of noise settings cover all grid points. The four opposite-directional results are denoted by (time index, setting, start) (3,15,16), (4,11,0), (4,15,16), (4,21,16), with each endpoint containing both X and Y. Strongest XZX case without misinterpretation of 3.652, approximately 2% reversed 3.011. Directional consistency is the description quantity of the selected strong signal, and 321/325 should not be treated as a new sample for predicting accuracy.

Compared to a model with no three logarithms at all, the theory of non-modification of parameters prediction is the sum of the table conditions log-likelihood in t>0 is approximately 8322, and if each setting leaves only the starting point 0 is approximately 483. Repeated use of the same data across tables should not be treated as independent likelihood ratios. The conclusion is that two-body dynamics account for and explain a significant portion of the recorded structural features. The simple unification error rate remains unable to explain all distributions.

### There is a contradiction between different configurations.

According to the author's rotation convention, correct the negative Y direction. At the same nominal time and position, compare the readings of the same uniaxial in different configurations of the same local axis. For each pair of positions 1 and 2, compare them sequentially. The success of merging is evaluated using a double-sided hypergeometric tail, with the overall denominator 36288. Under the conditions of common preparation, identical local measurement, and independent repetition, **49 is incompatibile.**, where single point 22, adjacent 19, and one apart 8. The most prominent example is at 1 milliseconds, with 22 set, first Y corrected to 582/1000, and the rest 3561/8000, differing by 13.6875 percent. If the sign of the axis is neglected, the rejected value is 2523.

These anomalies may originate from drift preparation, readout interferences, implementation errors of the axes, or other setup deviations. One cannot solely conclude that physical causation transcends the measured region. B2: Each is analyzed individually without requiring that each setting shares a single quantum state. The dynamic explanation of the next section is to be listed as outlined, and the values presented should be verified to be consistent with a single state.

## Can B4 evolutions with the same length and the opposite symbol be distinguished?

The initial state and the real Hamiltonian satisfy $\rho(-t)=\rho(t)^*$, where the asterisk denotes term-by-term conjugation in the prescribed basis. The spectrum is the same for any subset system under conjugation or its reverse. Therefore, the entanglement entropy of any subset, the probability of real measurement operators, and the energy are all the same. The result for a single Y is inverted equivalent to the conjugate of the projection in that direction. From the experimenter's perspective, only when the phase direction of the calibration marked by Y is determined can the comparison of these two symbols be made. If the directional reference is also reversed, all relative conclusions remain unchanged.

At a given time, under the global settings, and for three consecutive positions, predict the eight-cell probability $p_+,p_-$ for each of the two theoretical states. Each result v is transformed into.

$$
g(v)=\operatorname{sign}(p_+(v)-p_-(v)).
$$

The absolute difference is less than or equal to $10^{-12}$ when 0 is recorded. $p_-$ is the table obtained by inverting all Y bits in the table $p_+$. g is flipped, hence the theoretical mean is $\pm\operatorname{TV}(p_+,p_-)$. Select the three largest groups of the theory total variation in each row, with the values that are most left-to-left. Use all 3888 candidate windows for correction. For independent repetition, the mean radius is taken as $\sqrt{2\ln(2\times3888/0.01)/n}$, since the single g is within [−1,1]. The test is in a comparative direction and the statistical interval does not test the eight-digit probability for accuracy in each detail.

|The properties of the setup|Lines|Results|
|---|---:|---|
|Initial moment or without the direction signal.| 132 |Two forecasts are identical, g is always zero.|
|0.5 milliseconds of directional signal| 12 |5 row is completely on the positive side, 7 row contains zero.|
|1.0 to 3.5 milliseconds have a directional signal.| 72 |Each interval in the row is completely in the positive side.|
|Total directional signals.| 84 |77 is positive, 0 is negative. All intervals in 84 are excluded from ideal negative forecasts and include ideal positive forecasts.|

Configuration without Y is only symbolic. Sets containing only Y and Z also utilize the global Z parity, and the expected value of Y with an odd number of occurrences is zero. 77: The points for the front and back halves remain positive. They belong to the sensitivity analysis of the same samples that are repeatedly used.

For example, 3.5 ms sets 23 starting 17, measures YYX. Forecast mean ±0.639, with 818 positive and 182 negative observations, and mean 0.636, with an interval of [0.471,0.801]. If the total variation of the observed distribution and direction is $\epsilon$, then the mean absolute value is at most $2\epsilon$, and thus, a gap of at least 0.236 is required for compatibility with this interval. If Y direction is renamed entirely, the two forecasts are exchanged. This is not an indication of an absolute direction in the universe, nor does it address the issue of experimental time reversal or the violation of time-reversal symmetry in fundamental laws. For physical spin, the standard anti-orthogonal time reversal involves the transformation of spin and external fields. This section compares only two evolution signs under the same H.

## B5 gives an observable rate of change at the same time interval.

Relative entropy gives the "degree of distinguishability". The instantaneous rate of change of a physical quantity requires a dynamical specification. This section examines a specific relationship. Represent the highest-indexed identifier as $J_{ij}$, which denotes the parameter matrix that has been reversed in order. Interlacing Magnetisation

$$
M=\frac1{20}\sum_{i=0}^{19}(-1)^i Z_i .
$$

The spectrum is at [−1,1]. For the common state $\rho$ prepared at a given time, if the evolution is performed according to B3 's H, then...

$$
\dot m=\frac{d}{dt}\langle M\rangle_\rho
=\operatorname{tr}(\rho V),\qquad
V=\frac{i}{\hbar}[H,M]=\frac4{20}\sum_{i\ne j}(-1)^iJ_{ij}Y_iX_j. \tag{B1}
$$

This is a direct result of $[X,Z]=-2iY$. Its unit is per second. On the left, the local instantaneous slope, and on the right, the expectation at the same instant. No difference, smoothing, or interpolation using adjacent time intervals was employed. Different preparations must be re-made under the same conditions, and a single measurement cannot provide a complete picture.

### Can the undetected part of 1 reverse the result?

Each of the three axes that can be set to repeat the 20 position cycle. If $i\equiv j\pmod 3$, the same measurement cannot be used to read i using Y, and also cannot be used to read j using X. There are three attempts in each of the 27 configurations. Let $V_{\rm miss}$ be the unknown variable, and $V_{\rm obs}=V-V_{\rm miss}$. If the absolute values of the missing terms are summed, the result is an upper bound of approximately 232.921 per second. The constraint of quantum states on different terms can be improved.

Three residue classes, 7, 7, and 6, are mutually disjoint. For each group of positions where the alternating symbols are negative, use the conjugate of X to make the sign of Y uniform. Another rotation about the Z axis by an angle of $-\pi/4$, resulting in $Y_iX_j+X_iY_j$ becoming $X_iX_j-Y_iY_j$. It only inverts the two simultaneously when the two are identical, with matrix elements 2. Coupling is positive, so each group is converted into a real symmetric non-negative matrix, with edge weight $8J_{ij}/20$.

Non-negative matrix A and strict vector w, $\|A\|_{\rm op}\le\max_i(Aw)_i/w_i$, because A is symmetrical and absolute lines and limits are changed to an w -regular similarity. Each weight is rounded up to the nearest integer multiple of $10^{-9}$, and the comparison by component remains an upper bound. Take the positive vector of $(20I+A)^{90}\mathbf1$ and eliminate the common denominator, recalculating the upper bound as an integer ratio. Adding all three groups and rounding outward gives

$$
|\operatorname{tr}(\rho V_{\rm miss})|\le131.71832\ {\rm s}^{-1}. \tag{B2}
$$

Use the YX matrix directly diagonalized, resulting in 131.7182918. This estimate is made using the state **The worst-case quantum state in all possible quantum states.**, without using the theoretical state to fill in the missing readings. Round-off errors should be calculated separately for the publicly disclosed coupling numbers.

### 2 From the original sample to the measurable part

At each moment, there are 12 configurations involving both X and Y, denoted as b. A complete record converted into

$$
W_b=\frac4{60}\sum_{i\in Y_b,j\in X_b}(-1)^i J_{ij} y_i x_j,\qquad
A_b=\frac4{60}\sum_{i\in Y_b,j\in X_b}|J_{ij}| .
$$

Of which $y_i,x_j=\pm1$, lower case y first sign. The 3 in the denominator prevents double-counting of the same ordered pair. $|W_b|\le A_b$, $\sum A_b\approx1152.856\,{\rm s}^{-1}$ per row. Treat each measurement as an individual sample, and assume no independence between pairs of collaborators.

If the mean score of each row corresponds to the target expected value under the same state, then $\sum_b\mathbb EW_b=\operatorname{tr}(\rho V_{\rm obs})$. Add each row interval directly, and adjust the value of B2 outwardly. The following two primary schemes are not required to be independent across different lines.

- **Intervals with only the range.** has n independent and identically distributed repetitions, let $\alpha=0.01/(2\times96)$ be the row radius with $A_b\sqrt{2\ln(1/\alpha)/n}$ as the radius. The selected 96 means are applicable simultaneously to the joint domain.
- **Interval of sample distribution.** and $X=W_b/A_b$ are fixed-weight mixture of $\lambda=0.05,0.10,\ldots,0.95$. At each step, when the mean value after the previous records is at least u,

$$
L(u)=\frac1{19}\sum_\lambda\prod_{\ell=1}^n
\left[1-\lambda+\lambda\frac{1-X_\ell}{1-u}\right]
$$

Non-negative and the expected value does not exceed 1. Due to the condition expectation of each multiplicative factor being at most 1, the iterative expectation is valid. For fixed real mean values, Markov ranges give $L(u)\ge1/\alpha$ probabilities up to $\alpha$. L is monotonic and invertible with an upper bound. Replace $-X$ with the lower bound. Take the joint boundary on the left side of 96. This method allows for the fixation of mean sequences, and does not support arbitrary drift. Methodology background is presented in [Waudby-Smith and Ramdas](https://arxiv.org/abs/2010.09686). The project has only proceeded to evaluate the point values and sample fluctuations before selecting this comparison, and it must be retained for its exploratory nature.

### 3: Experimental measurement range.

The units in the table are per second, and the limits are displayed to 0.1. Measurable quantities are obtained from experimental readings. Both sets contain the worst value of the undetected item. The rightmost column, derived from the parameters provided by the author, is for reference only and is not used to narrow the interval.

|Nominal time (milliseconds)|Measurable quantity average|Only the range is used.|Utilize the distribution|Theoretical full value|
|---:|---:|---:|---:|---:|
| 0.0 | 3.7 | [−270.1,277.4] | [−158.2,165.6] | 0.0 |
| 0.5 | −101.3 | [−394.9,192.3] | [−267.2,64.4] | −108.8 |
| 1.0 | −185.2 | [−478.9,108.4] | [−350.8,−20.2] | −209.5 |
| 1.5 | −258.5 | [−560.9,43.9] | [−426.7,−91.1] | −294.3 |
| 2.0 | −308.1 | [−601.7,−14.4] | [−472.8,−143.7] | −355.4 |
| 2.5 | −325.0 | [−618.6,−31.3] | [−489.7,−160.8] | −386.8 |
| 3.0 | −318.8 | [−644.1,6.4] | [−490.1,−146.3] | −385.3 |
| 3.5 | −274.9 | [−568.5,18.7] | [−440.8,−109.4] | −351.5 |

[Instantaneous, unrounded results.](results/rates.csv) maintains the additional assumption that each row is independently weighted. It also excludes zero at six points. Three schemes cannot confirm the sign of the first two points. Even when all six points are decreasing, this does not prove strict monotonicity between the sampling points.

**Consistency, calibration, and the empty set.** For each time, the author 's theoretical state is mixed in proportionally to $\lambda$, leaving the remaining full mixed state, leaving 12 theoretical scores within the distribution range of this section. At all times, there is such a proportion, with the eight places even being shared by 0.93. This structure only proves that the permitted collection of 12 specified mean values is not empty. It does not eliminate the contradiction in the 49 term of B3, and does not prove that the real device uses this noise.

Let the expected system error per row be at most $2A_b\epsilon$, and if the total variation of the complete distribution across rows is at most $\epsilon$, this condition is automatically satisfied. The dynamic slope error is allowed to be at most $\delta$ per second. Increase the upper endpoint by $2\epsilon\sum A_b+\delta$, provided it remains negative. For example, 2.5 milliseconds, there is a distribution of 160.808 per second. When $\delta=0$ is satisfied, $\epsilon<0.06974$ is sufficient. The residual is only 31.347, and $\epsilon<0.01359$ is sufficient. **These two are sufficient in tolerance, and not yet verified instrument errors.** inaccurate H, weak dissipation, and different settings preparation differences can be used together to exhaust the remaining amount.

### 4 What limits do you have on "time is generated by information"?

If $\sigma$ commutes with H, then $\operatorname{tr}(\sigma V)=0$. The absolute value of the negative upper endpoint of any feasible common state $\rho$ is d. Since $\operatorname{tr}(\sigma V_{\rm obs})$ is at least negative, it follows that $|\operatorname{tr}[(\rho-\sigma)V_{\rm obs}]|\ge d$. And...

$$
\tfrac12\|\rho-\sigma\|_1\ \ge\ d/(2\sum_b A_b).
$$

2.5 milliseconds distribution method provides approximately 0.06974 under the condition of no additional systematic error. Correspondingly, if the reference is such as $\rho$, the flow of the negative logarithm that it produces will remain constant and cannot be multiplied by just one constant equal to the true free evolution of the moment. For non-full necessary condition s, use "with H commute " first, without defining a limited logarithm on zero eigenvalue. The following is the **Using the current non-equilibrium static negative logarithm to describe its actual change.** version of the test. Other reference states, relative clocks, or constrained subalgebras must be investigated separately.

H02, H03, H04, H08, and H17 differ here in detail. Limited records may carry symbolic changes under calibration. Taking the entire phase reference conjugate, or retaining only the sub-system spectrum, would result in the loss of this direction. This result does not judge whether the universe requires an external clock, nor does it combine statistical direction, the thermodynamic arrow, and subjective passage. For H07, H09, and H16, no conscious variables were used, and no conscious causal terms are required in the prediction.

[All review steps](reproducibility.md) · [First-round quantum chain counterexample](../a-geometry/first-results.md) · [Formal agreement](../charter-v1.md)

**Evidentiary characteristics.** E1 is the public experimental count and its reanalysis under the given conditions. E2 refers to statistical identities, hidden variables, and upper bounds on unmeasured quantities. E3 is the dynamical behavior under the given Hamiltonian, and Born is the probability. E4 is the comparison of the repeated calculation simulation and the model. The strongest results are limited to the verification of L8 and conditional mathematical propositions, and have not undergone independent external peer review.

## More testing.

Keep the original calculation of B5. [The precise worst-case error of the unknown quantity, and the result after magnetization recording, and a supplementary test method.](reversal.md) shows that the error bound for the unknown state is achievable. A new measurement constraint is introduced at each instant, recalculating the error according to 104. The distribution method adds an additional 0.5 milliseconds of conditional negative slope at one location, while the range method remains at two locations. This extension does not include a new experimental investigation.
