# R10 · Three-qubit test design

This is a proposal available for external review and discussion. No new experiments have been conducted, no external registration has been made, no contact with the laboratory, and no expenses have been incurred. The previous 20 ion archive only supports [Revisitation of the local motion component](complementary-observables.md) and does not include the path control bit for this scheme.

## 1: Same preparation, divided into three tasks.

Control a single qubit C and two qubits A and B. $AB$ single excite subspace $|01\rangle,|10\rangle$

$$
H/\hbar=J(XX+YY),\quad
 Z_L=(ZI-IZ)/2,\quad Y_L=(YX-XY)/2.
$$

Take the C 's X principal eigenvector and AB 's $|01\rangle$ as the initial state, and perform $\exp[-i Z_C\otimes H\tau/\hbar]$. The two-path state is given by:

$$
|\psi_\pm\rangle=\cos(2J\tau)|01\rangle\mp i\sin(2J\tau)|10\rangle .
$$

Take $4J\tau=\pi/4$. The intrinsic phase is fixed in the positive and negative directions prior to the experimental setup. The two opposing controlled operations must be performed within the positive time frame of the laboratory. If the same quantum state is prepared, the quantum predictions remain unchanged regardless of the chosen controlled gate.

1. **Interference.** tests $X_C$ without grouping any results according to AB. Theory $v=\cos(4J\tau)=1/\sqrt2$.
2. **The direction of the next motion.** measures $Z_C$, and on AB, measurements of XY or YX are made with equal probability, with the former resulting in the product of the two outcomes and the latter in the negative of the product. The binary variable is denoted as $N$, and its expected operator is $-Y_L$. Simultaneously save the original results for verification of the signs. $D=\langle Z_C N\rangle=\sin(4J\tau)=1/\sqrt2$. If the same positive value of $H$ is used in both states, and $d\langle Z_L\rangle/dt=4J\langle Y_L\rangle$, then the subsequent slopes will be $\mp4J\sin(4J\tau)$. A group of short reference evolution nuclear symbols should be added. If the Hamiltonian that changes sign with C is used in the preparation of conditions, the velocities of the two branches will be altered.
3. **Two direction markers.** detect $Z_C$, with another probability of choosing one of two lamps with light on effect

$$
M_{1,2}=\tfrac12[I-z Z_L\pm\sqrt{1-z^2}(-Y_L)],\qquad z=1/\sqrt3 .
$$

They can be read out in the rotational manner within the single exciton space. Report on $|00\rangle,|11\rangle$ in accordance with an independent and fair coin, and mark the leak. Two setups and unresponsive treatments must be fixed before the experiment. Pure state theory $s=0.584551,\ e=0.007201$. According to [R3 Definitions](noise.md), the combined event should not be calculated only when the light is on.

Randomly select the path measurement C and mark AB after each confirmation of preparation, with the result of the current round not being transmitted or received from the other party. If the hardware does not support isolation, the relevant conclusions should be evaluated only for consistency with the device model. The light in AB can be a joint measurement. When examining the local hidden state between two parties, it should be ensured that A and B can be separately read out and not interfere with each other within the direction and ZZ task.

## 2. Separate the three questions and select the sample size.

Each row in the table represents an independent candidate scheme. The false alarm threshold is one millionth, and the predicted detection rate is at least 90%. White noise is defined as a mixture of $1-R$ with $I_8/8$, used solely for calculating the detection rate. The calibration margin of the path instruments, $m$, is the upper limit for the null hypothesis, and the alternative frequency has been specified as ideal in the table. If the true alternative hypothesis is affected by calibration drift, the sample size must be recalculated using the modified probability. Different schemes cannot be continued to use the same single false positive threshold after selecting the data from the same batch.

|Tasks|Forecast R| $m$ |Multiplier coefficient $w$|Enough number of times|Row number|
|---|---:|---:|---:|---:|---:|
|Repetition of local ion motion criterion|Continue the original frequency| 0.02 | 0.04496021 | 3,173 | 27 |
|Two internal joint records.| 0.99 | 0.02 | 0.04025678 | 681 | 29 |
|Direction is not applicable for each lamp separately.| 0.99 | 0.01 | 0.01197604 | 16,261 | 5 |
|Same, noise increases.| 0.98 | 0.01 | 0.00901488 | 28,101 | 7 |
|Same term, approaching the limit.| 0.95 | 0.01 | 0.00116656 | 1,618,002 | 11 |
|Certification objective projection probability is greater than 80%.| 0.995 | 0.003 | 0.00503828 | 393,514 | 17 |
|Certification objective projection probability is greater than 80%.| 0.99 | 0.003 | 0.00131675 | 5,609,674 | 19 |
|Certification objective projection probability is greater than 95%.| 0.999 | 0.001 | 0.00148410 | 4,928,068 | 23 |

The value represents the minimum number of samples that can be guaranteed by this scheme, and is not a requirement that must be met in any experiment. Three classes of tasks have different strengths. The former only verified local motion and recording, while the latter required compatibility for readout and the strongest requirement of approaching the ideal quantum state. Blank results should be reported along with the actual error and the number of trials, and the failure to reach the threshold should not be interpreted as support for the opposite theory.

### How to score around the wheels.

Each item is selected in a separate line. $X$ denotes the scoring axis, not the measurement axis. Multiply the wheels by $1+wX$, which has reached $10^6$ or report. All multipliers must be non-negative. Each selection task is assigned a new random number during each round of selection.

* **The data is not separately readable.** is allocated to interference, direction, and lamp according to 0.40, 0.20, and 0.40. The original score is $2x_C,\ z_C N,\ y$. light on in the light task and correct, light on and error, unlit and in order to pick $y=2\sqrt6-\sqrt3,-2\sqrt6-\sqrt3,\sqrt3$. Due to the equal probability of the two lamps, the conditional expectation of the last term is exactly $\sqrt6(s-e)+\sqrt3(1-s-e)$. The original score for each task is reduced by $4/3,2/3,2$, then divided by the task's allocation probability, and finally reduced by $m$. By [R8](separate-carriers.md), the expectations are not higher than zero for each round under null hypothesis.
* **Target projection.** is assigned only to 0.36 and 0.64 for interference and light. The original fraction was $x_C,y$, each minus $f=1/\sqrt2,\ \ell-f$, divided by the distribution probability, and finally reduced by $m$. To verify that the projected probability of the target is greater than $p_*$, use [R9](qubit-certification.md) and $\ell=2\sqrt2-(1-p_*)/(2\sqrt2+\sqrt7)$. This conclusion applies to experiments with fixed preparation and fixed measurement, or experiments that include known trial labels and whose spatial content includes the corresponding labels. If the reading method changes with the environment and the corresponding label is inaccessible during extraction, then it cannot be guaranteed that the same extraction channel exists based on the average score.
* **Repetition of the original ion criterion.** fixes 2.5 milliseconds, 19 and 18, and selects XY, YX, and ZZ with equal probability. XY product is inverted, and YX is not inverted. The first two sub- $g$ divides the correction multiplier by $\sqrt2$ and the third by $++,+-,-+,--$ and then by $-4,-1.25,-0.25,-0.8$. The first two classes, $X=3(g-0.25)-m$, and the third class, $X=3(g+0.5)-m$. The number of samples is directly predicted using the horizontal favorable frequency from the archived 4,612/6,000 and the vertical counts of 38, 316, 2149, and 497. Revalidation should be performed on independently prepared samples, and the original observations in the records cannot be repeated for the purpose of assessing the validity of the results.
* **Three qubits inside.** takes the C branch of the Z branch, retaining two branches, and then independently selects three local measurements of AB. The first two terms are divided by $\sqrt2$, with the first two terms each being represented by $z_C\,XY,-z_C\,YX$. Vertical four-cell to $-4,-0.125,-0.25,-8$, center from 0.25 to 0.375, and corresponding category III to 0.75. Branch information is used solely for post-event symbol processing. It is required that there be a common local record within each selected branch under the null hypothesis.

If the operator error measured by the path C is not greater than $\epsilon_X,\epsilon_Z$ for the actual X and Z relative to the target, the first two tasks are available separately
$m=2\epsilon_X+(1+\sqrt6)\epsilon_Z$ and $m=\epsilon_X+\sqrt6\epsilon_Z$. The result holds only if $\|M_1-M_2\|\le1$ and $\|N\|\le1$ are true. Adjustment for additional statistical uncertainty must be included in the total budget.

## 3: Comparison with failure conditions

1. The state of path C is completely phase-shifted, retaining the condition and the two lights. Prediction $v=0$, with the same direction contrast and two rows of the lamp table unchanged. If the coherence fraction remains large, the first step is to check for phase locking, inter-symbol interference, or data selection.
2. Take an independent binary quantum measurement result N, and another entity prepares a state that provides the same two possible flags. In the two-path condition, the coherence of the state is at most the product of the inner products of the two states. Allowing for carrier-related correlations, use the wider upper limit of R8. Can be verified separately for the two negative controls.
3. Only after the preparation, add the short pulse in the same direction; the controlled reverse preparation is separated. Change $J$ while keeping $J\tau$ constant, the dimensionless score remains unchanged, and the physical slope varies linearly with $J$. If the wave reading shows that the speed is entirely caused by the marking processing order, or if the reference phase is reversed by prediction, the motion explanation needs to be withdrawn.
4. Two identical actual samples, produced by previously marked mixed samples, should still maintain the same contrast, but the overall coherence should not be present. This step independently verifies whether a superposition has been actually prepared.

[32 trials](results/replication.csv) · [Each class of probability and the sequential factor.](results/replication_factors.csv) · [192 interval arithmetic verification](results/replication_bounds.csv) · [Running the code](replication.py) · [Independent equation](power_certificate.py). Each line of 2 simulations is used for verification, with the number of sufficient trials coming from [R4 's exponential probability bound](measurement-count.md). Prior to implementation, the following agreements must be supplemented with real platform data: successful preparation criteria, timestamp, calibration method, random source, non-response code, and open raw results.

**Restriction of the overall hypothesis.**, even if all three are true, can be explained by standard quantum mechanics. They support the same quantum degree of freedom to carry the motion direction and two messages readout, and cannot extrapolate from these readings alone consciousness, the cosmic organism or the only time-generation mechanism.
