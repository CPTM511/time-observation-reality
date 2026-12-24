# S2 · Is there a single subjective clock?

**State the null hypothesis more precisely.** This is a clock that indicates a single hidden variable of a person at that moment. All individuals are subjected to the same fixed and monotonous reading method, which determines the ratio of estimated time to actual time, and also determines the speed rating. We allow two reading directions that are the same or opposite, without requiring linearity. This version is incompatible with the current data. Allowing for each person to have their own ruler, random errors, or readings depending on other conditions leads to different conclusions.

The data and sample changes in this study are presented in [S1](source-audit.md). The following is an exploratory recheck of the same anonymous data, not an independent replication.

## 1 does not need to be considered as an exception that can be calculated without curve fitting.

43 All individuals provide two responses. Note $x_i=\hat t_i/t_i$ as estimate time ratio, $p_i$ as passage-of-time report. Two variables, Spearman and −0.252, are rank-related with respect to −0.311 and −0.207 after omitting one row. If directly using the estimated number of seconds, it is approximately −0.444. [Rank correlation table](results/spearman.csv). These numbers do not indicate how many lines can be completely derived from a single order.

Each person is allowed to select $x_i$ in $[(1-e)x_i,(1+e)x_i]$, and the fast-slow report allows an error of $\pm h$. This is an error budget, not the standard deviation from data fitting. The fast-speed report with direction symbol $\eta=\pm1$, causing the target to become two coordinates not decreasing.

|Estimate time ratio relative tolerance|Slow down.|The maximum number of people who read it in contrast|Maximum number of compatible readings|There's still an exception to the choice of a more favourable direction.|
|---:|---:|---:|---:|---:|
| 0 | 0 | 11 | 10 | 32 |
| 5% | 0 | 13 | 12 | 30 |
| 10% | 0 | 15 | 15 | 28 |
| 20% | 0 | 20 | 18 | 23 |
| 20% | 1 | 27 | 23 | 16 |

If two records greater than 10 are changed to 10 in the widest line, the reverse direction will still accommodate up to 27 persons. After removing these two, the maximum number of people that can be accommodated in the opposite direction in group 41 is 26. Sensitivity only modifies how out-of-range records are processed, without altering the main sample.

**The verified and reproducible evidence.** A response provides a closed rectangle on a plane. If all the first coordinates of the i -th rectangle are strictly less than j, and all the second coordinates are strictly greater than j, then these two individuals cannot appear along the same non-decreasing path. In the direction of this, the conflict is propagating. In any completely ordered conflict set, at most one individual may be retained.

In reverse, if there are no conflicting pairs, combine the first coordinate's forced arrow and the second coordinate's forced arrow. There is no directed cycle. Otherwise, take the shortest cycle, and two adjacent identical arrows can be shortened by transitivity, hence the cycle must alternate and be at least four units long. Take two non-adjacent identical arrowheads $i\to j,k\to l$. The strict order of the interval implies at least one of $i\to l$ or $k\to j$, leading to a shorter cycle, which is a contradiction. In topological order of acyclic graphs, each coordinate is taken to be the maximum value of all lower bounds up to its current position, and this must be within the corresponding interval. Use this order to obtain two monotonic functions. Same readings may correspond to different hidden variables.

The actual calculation uses bipartite graph matching to determine candidate solutions, while generating two pieces of evidence. Take $e=20\%,h=1,\eta=-1$ as an example, [Construction table](results/primal.csv) lists the 27 rows that can be retained, and precisely rational coordinates, [Upper bound table](results/dual.csv) divides all 43 rows into 27 groups, where each group contains any two people who conflict, so that 28 people cannot be retained. The success of the optimizer is not dependent on the optimizer itself. [All budget and direction](results/monotone.csv) · [Calculation](one_clock.py)

**What is excluded?** is a fixed readout, universal, monotonous, and with limited error, and the true duration is only introduced through the above proportion. A general single internal mechanism can possess personal scale, prior knowledge, output error, and memory compression. When each person makes a single measurement, any pair of reported values can be fitted. 16 necessary exceptions refer to the fact that the model must allow at least 16 violations of its constraints, and it cannot be said that there are 16 individuals' experiences that are abnormal.

## 2: After noise, whether at least two input pathways are required?

On 42 common complete cases, place the real seconds and a constant into the benchmark matrix $Z$. Two results are listed as speed rating and estimated seconds, forming $Y$. Four input variables are the fall, foot movement, skin conductance, and heart rate, forming $X$. Test

$$
Y=ZB+XA+E,\qquad \operatorname{rank}(A)\le1 .
$$

The rank is at most 1, indicating that four variables influence the expected values of two reports through a linear combination outside of real time. The coefficients for the constants and the actual seconds can be different. It does not entail the hypothesis presented in Section 1.

**Limited sample calibration.** Assume fixed design and independent identical covariance matrix for binary normal errors. To project $Z$ to project in $P$ into the remaining four entered span space, $R$ to project to the full model residual space. Command $H=Y^\top P Y,\ S=Y^\top RY$. Defines $\lambda_2=\min_{v\ne0} v^\top H v/(v^\top S v)$, $r_2=\sqrt{\lambda_2/(1+\lambda_2)}$.

Under the first-order zero assumption, the result space can be subjected to an invertible transformation to whiten the error and make the second column mean zero in the input space. This transformation preserves the smallest generalized eigenvalue. Let the columns be $a,b$. Only use the input projection section to take $u$ and make $\|P(b+ua)\|^2$ the smallest. Given $Pa$, which is the square root of the Euclidean norm of an independent standard Gaussian vector, distributed as $\chi^2_3$. Given all input projections, $\|R(b+ua)\|^2/(1+u^2)$ is independent of these projections and follows distribution $\chi^2_{36}$. This particular linear combination is greater than or equal to the minimum value. For all signals within the null hypothesis, the intensity is defined as follows.

$$
\Pr(\lambda_2\ge x)\le\Pr(F_{3,36}\ge12x).
$$

If only fixed-zero direction is used without fitting, a looser $F_{4,36}$ bound is obtained. The argument is a direct application of the Gaussian subspace projection, and does not advocate for the development of a general rank test.

**Results within the model.** conforms to the specified time standard as agreed in advance, $r_1=0.5423,r_2=0.4488,\lambda_2=0.25223$. Conservative p value 0.0419. A hundred thousand times parameter bootstrapping using a rank-one fitted model is approximately 0.0292. If only the Gaussian, linear, and original scale specifications are accepted, it would be reasonable to question a common pathway.

|Change in the scale of reporting|Second Typical Correlation|Conservative p value|Parameter self-starting value p|
|---|---:|---:|---:|
|Original seconds| 0.449 | 0.0419 | 0.0292 |
|Timescale| 0.392 | 0.1076 | 0.0813 |
|Logarithm of estimated and actual time| 0.431 | 0.0575 | 0.0347 |
|variable for each| 0.375 | 0.1367 | 0.1103 |

At the original second count, each time one person is omitted, the conservative p value ranges from 0.0237 to 0.1106, and in 42 instances, 29 are below 0.05. Eliminate two high scores or truncate them to 10; this will not independently eliminate the original scale signal. The rank specification does not satisfy the exact Gaussian assumption, and p is used only as an approximate sensitivity indicator. Data re-use, scale selection, and significance thresholds are insufficient to establish new universal mechanisms.

**How is self-referential defined?** If $w$ is the smallest broad eigenvector, make the full model input factor $\hat A$. First-order fitting uses $\hat A-\hat A w w^\top S/(w^\top S w)$ for re-estimation of the reference terms. It makes $w$ zero. For any given zero direction, the residual covariance determinant is minimized by $1+w^\top H w/(w^\top S w)$, and the fit is equal. The covariance estimate is obtained by dividing the residual sum of squares by the number of samples, and then whitening and rotating it to a unique non-zero signal. The simulation involves a four-row, two-column projection Gaussian matrix and an 36 -row, two-column independent residual Gaussian matrix. The system was scanned at different signal intensities. Use person-by-person random sign flipping for residual boosting, with original second-counted specifications adjusted by 0.0095–0.0195. In the regime of small samples, it lacks the finite-sample guarantees provided by the Gaussian bounds.

[Rank test and bootstrapping](dimension.py) · [Main Table](results/rank.csv) · [Signal sensitivity](results/rank_signal.csv) · [Delete one line.](results/rank_drop.csv) · [Rechecking.](sensitivity.py) · [Sign change self-boost](results/wild.csv)

**Can we predict new individuals?** In each case, the model predicts a slow average absolute error 2.325, allowing two access routes 2.135, average training 2.003. The estimated seconds correspond to 143.55, 139.32, and 147.31 seconds. Combined fitting has improved the error, but it has not been proven to predict the perception of speed in strangers. See [The result is left.](results/rank_predict.csv).

## 3 How to make the next study more discriminating power?

Each individual should be asked to provide estimates of time and judgments of duration under different, known durations, with no dependence on the same action. Fix each individual's monotonic reading curve by adjusting the training conditions. Then, without seeing the stimulation and duration, cross-manosure event density and time attention to test whether the sequencing overlaps exceed individual double measurement errors. Additionally, the order of reporting speed and time should be balanced to prevent the second report from becoming the first's conversion. If the results remain within the region permissible by the monotonous common reading method, the dual pathway hypothesis is weakened. Stable overflow should be excluded first by ruling out the scale, memory, and attention mechanisms, and then discussing the temporal experience. The recommendation has not been implemented, and only public materials are currently being used.

**Conclusion strength.** The versions determined by the same ideal scale directly are restricted by counterexamples. Two reports require completely different physical clocks, evidence is insufficient. There is no independent causal explanation for why humans experience flow.
