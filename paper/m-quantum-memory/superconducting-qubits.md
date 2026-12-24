# What did the superconducting qubit retain?

**M1 Independent reanalysis of the actual archive 2026 years 12 months 23 days**
Associated with H03, H07, H08, H11, H17. Readers may directly access [Exact distance](classical-realization.md), [Conditioned rank and statistical](hidden-dimension.md), and [Rechecking entrance](reproducibility.md) from this article. [Analysis plan](analysis-plan.md) recorded the additional testing after the data was observed.

**Conclusions.** Between the two evolutions, even if the first symbol is told to the subsequent observer, the early setup still helps in predicting the last recorded value. The ability to retrieve early information, the need for additional physical degrees of freedom, and the requirement that these degrees of freedom remain quantum coherent are respectively evidenced by different proofs. We found evidence from the previous layer in the public archives and provided a dimension bound under the restricted information pathways. The most deficient evidence for advancing the conclusion to the third layer is an independent constraint on actual measurements, read-out errors, and cross-wheel variations.

## First, verify what has been repeated exactly.

[Giarmatzi et al., Quantum 9, 1952 (2025)](https://doi.org/10.22331/q-2025-12-18-1952) used a facility from the University of Queensland (UQ) and IBM Perth to report non-Markovian evolution between two superconducting qubits and quantum correlations. [Manuscript, Page 4–6, Appendix](https://arxiv.org/pdf/2308.00750) and [Original file by the author](https://github.com/Christina-Giar/NMN-tomo) provide the input for the re-calculation. This work follows the author's program conventions. Index 0 is two paragraphs of UQ each of 97 ns. 1 to 9 to IBM 21.333, 24.889 and 28.444 ns combined, with the preceding paragraph to be a slow indicator. All decimal values in the following are the original values as stated in the current re-calculation or explicitly marked.

A setting includes the preparation of s (six fermionic eigenstates with symbolic signs), the first measurement x, subsequent rotation u, and the final measurement y. Each is given a binary symbol m and n. After the first measurement, a fixed rotation is employed. If m=1, then the nominal preparation state is flipped. The author assigned the record to the row in which label q was prepared. Real program to restore file sheet T is

$$
C(s,x,u,y,m,n)=T(s,x,u\oplus m,y,m,n).
$$

Only the axial sign is reversed. This permutation is its own inverse. Using it to revert the table to an unequal commitment of the physical post-state as an ideal eigenstate. The distinction becomes particularly important when mispronouncing m.

|Source|Group count|Each program group|Trials per procedure|Total number of rows in the grouped data set|Actual total amount|
|---|---:|---:|---:|---:|---:|
| UQ | 1 | 324 | 9,216 | 8,189–10,243 | 2,985,984 |
| IBM | 9 | 324 | 8,000 | 7,805–8,195 | 23,328,000 |

3,240 programs were all restored to their respective fixed counts. Reverse permutation is identical to the original. The files total **26,313,984**, which are four cells in aggregate, with no sequential time series. The experimental section of the paper describes $2^{14}$ times, and the subsequent text and the self-assessment method mention 8,000. We can only verify the number of times these two documents are reversible, and cannot use this to determine whether any data remains after the complete collection or retention rules have been applied. Details are available in [Group by Group](results/program.csv).

### First, the anomaly that can be directly verified.

Fix UQ at $s=X+,x=Y$. The number of first positive signs is 6,879 when the subsequent program is $Y+,X$, and 5,347 when it is $X-,X$. Both 9,216 times, **First reading difference is 16.6233 percentage points.**. If the early segment does not change in program with the late segment, the two true probabilities should be equal. If the true distribution differs from the given distribution by at most r (total variation), and the true probability difference is at most 2r.

Under the assumption of independent programs, independent repetitions, and identical distribution, use two Hoeffding boundaries for the same $10\times18\times {18\choose2}=27,540$, and provide residual capacity for six-family tests and two marginal tests. The upper bound of this error is 0.042181, so the conservative lower bound of r is **0.062026 Around**. UQ 18 early settings, 13 through the boundary, and 16 through two-sided Fisher correction. Group nine IBM failed both of these tests. [Original pairing](results/early.csv) is used with a single aperture, and [Strictly consolidated.](results/early6.csv) is used with the same aperture.

During the preliminary compilation of the program, batch execution of different programs, or during calibration of drift, the late-stage tag is related to the physical state of the early-stage instrument. No records indicate that subsequent operations were independently randomized after the first reading was frozen, and thus, this difference cannot be used as evidence of an effect that would influence the past. If any drift occurs between the programs, the nominal statistical boundary must be reinterpreted.

### Is there an upper limit on the magnitude of the error?

Treat the estimated value in Table 4 as a constant exact confusion rate during each trial. The probability of correctly reading the positive and negative signs is IBM, 0.976, and 0.973. No matter what the true positive rate is, the probability of reporting a positive result should fall within [0.027, 0.976]. After itemizing the 18 follow-up settings, nine sets of extreme values are at 0.99044–0.99263 and very small values at 0.01022–0.01240. Use two parallel KL endings for the 180 early set, each group remaining above at least 0.0132. [Results](results/calibration.csv)

Table 4 is an estimate used by the original author for uncertainty simulation, and it outlines the unaccounted systematic errors. The following is excluded as treating the table as a unified and precise mechanism for generating these files. Independent calibration records, pre-processing signals, and each threshold may be altered.

## II. Rehabilitation of quantum processes and inspection of the re-establishment of reliance on treatment

Normalization process $\rho=W/4$, in the order of first input, first output, second input, second output. With $P_\alpha=\sigma_i^\mathsf T\otimes\sigma_j\otimes\sigma_k^\mathsf T\otimes\sigma_l$ as the basis, $\rho=\sum c_\alpha P_\alpha/16$. The general process requires $\rho\succeq0$, and the equal coefficient is 1. When $l=I$ and $k\ne I$ or $l=k=j=I$, the corresponding coefficients are zero. The condition of the equivalent is

$$
{\rm Tr}_{4}\rho=\rho_{12}\otimes I_3/2,\qquad
 {\rm Tr}_{2}\rho_{12}=I_1/2 .
$$

In the ideal setting, the probability for each grid is the product of the four projections contracted along $\rho$, multiplied by 4, and the input projections are transposed. Constructing Pauli components with signed probability differences and equal probability components using positive and negative probability values. Estimate with noise, then project into the aforementioned process set. This work investigates the recent Frobenius norm solution, verifying the original feasibility, duality positivity, and complementary conditions independently. Definitions

$$
D=S(\rho_{12})+S(\rho_{34})-S(\rho),\qquad
 \mathcal N=\sum_{\lambda_j(\rho^{\Gamma_{12}})<0}|\lambda_j|.
$$

Entropy takes natural logarithm. The negative part of the ideal real process is sufficient to witness cross-segment entanglement. Positive part transposition (PPT) is only a necessary condition for separability. The positive numbers obtained by projecting the noisy data still require statistical evaluation and calibration checks. [Observation Principle](https://arxiv.org/abs/1811.03722) and [The levels of memory models](https://arxiv.org/abs/2307.11905) have been reported in the literature.

|UQ: Processing method| D |Negative|
|---|---:|---:|
|Paper Table 1| 0.2318 | 0.0215 |
|Grouping the axes, Z is given to the identity element.| 0.230116 | 0.021657 |
|As above, replace X with the new axis.| 0.221639 | 0.010635 |
|As above, replace Y with the new axis.| 0.216848 | 0.015978 |
|As above, three-axis average| 0.199129 | 0.009343 |
|Average of three axes by total number of applications| 0.198875 | 0.008736 |

These eight treatments apply to noiseless, constraint-satisfying inputs that yield the same answer. In the experimental results, the denominator of the grouped rows is a random number. The use of it to separate each cell from the actual number of repeats is different from the denominator effect. The second denominator is kept in actual program normalization, and the lines that are not forced to recombine exactly sum to 1.

The Python output of the author's notebook is slightly different from the sequence marked as Julia. Table 1 has 20 central values consistent with the latter to four decimal places; a note in the notebook mentions the use of Python central value. Our Z axis group re-calculation and stored Python output maximum absolute difference is D approximately $2.18\times10^{-5}$, negative $2.94\times10^{-6}$. Cannot be determined solely from the archive regarding the cause of the discrepancy in the central values. This reconstruction did not replicate the complete self-check error procedure of the original author. [Two sets of values](raw/paired-reports.csv), [Sequential differences](results/published.csv), [All 80 inversions](results/projection.csv).

## III. How to interpret the seemingly contradictory three answers

1. **In the worst-case scenario.**: Seven out of ten groups exhibit an explicit classical memory process, achieving the exact optimal error of general quantum processes. Five groups need only draw a pair of channel. The errors of the three other groups of general models are strictly smaller. [Integer proof](classical-realization.md)
2. **In terms of the square of the mean of all cells.**: The general process for allowing cross-segment entanglement within the ten groups has strict internal sample advantages. But half of the data is used for fitting and the other half for evaluation, with the two-way average of IBM subject to the constraint of adding PPT yielding lower error. Each individual direction's corresponding algorithm has failed the strict prediction difference test. UQ Two-way average remains generally lower. [Two sets of loss and prediction](classical-realization.md#a-different-question)
3. **Direct verification of the ideal process itself**, all groups showed a mismatch with a general positive process. Only PPT will miss this event. After the classical bit is no longer required for specific measurement axes, the conditional probability matrix still needs to express more than one classical bit. If the initial state is allowed to carry information and propagate it down, the scope of the explanation is further modified. [Statistics and simulations](hidden-dimension.md)

These three conclusions correspond to the three issues of empirical distance, out-of-sample prediction, and model compatibility. They can simultaneously be satisfied. Especially, when the model predicted victory over the competitors, while being excluded in other statistical measures, this is logically consistent. Both may have overlooked important factors that influence probability.

## IV. How to Transform Disputes into Subsequent Experiments

- After the first record of hardware freeze, extract the second segment of the program from an independent random source. Record each selection moment, pulse compilation version, original readout, actual execution order, and batch. Randomly interweave subsequent programs with the same early setting. If the early differences are significantly reduced, prioritize checking the compilation and time drift.
- Alternating the post-measurement rotation, independent requalification, and bit replacement under the same physical delay. Unmeasure the incomplete reset rate and the disturbance on the environment. If the cross-segment signal only follows the preserved bits, prioritize the residual post-state. Only in cases where the residual is still present after calibration can there be a justification for a thorough investigation of the common environment.
- Separate the calibrated and verified samples. Check for feasible solutions in the general model and exclude all classical candidate solutions simultaneously. Reserve a single batch of dates or a single block of time for prediction, without substituting cross-time revalidation with random fragmentation of the same archive. [Non-Markovian manifold tomography](https://arxiv.org/abs/2307.14696) may be used to review the measurement itself. List the complete disturbance range, noting that the results may not be distinguishable.

**Constraints on the unification problem.** Physical records are formed by automatic devices even when no one is sequentially reading them. It is impossible to determine whether an agent has experienced consciousness-triggered collapse. The more direct discovery regarding the structure of time is that the number of early distinctions that can be read from the latter part depends on the position at which the information pathway is interrupted and which symbol is allowed to be transmitted downward. Any theory that attempts to infer time, the observer, or the structure of subjective reality from the number of records must specify, in detail, what it predicts regarding both the change in time and the change in the observer.

This is an exploratory reanalysis, and no external peer review has been conducted. Unidentified hardware errors, batch-to-batch variations, and multiple inspections are facts identified after reviewing the records, which limit the scope of possible explanations for the evidence.
