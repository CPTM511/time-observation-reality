# R4 · How many measurements does one test require?

**An example directly applicable for design.** If the path is mixed with the mark in two qubit 2% white noise, the marker response rate 90% and the fractions of 0.005 are set aside for the calibration error of the route instrument, the following group scenario 6 is used **80,094** sufficient to allow the model to predict a detection probability of at least 90%, The false alarm probability is restricted to within one millionth. Any fixed-length test for the same allocation and observation classification must satisfy at least **29,226**. There is still room for improvement between the bounds. This is the design and simulation of the study, without conducting new quantum experiments.

|Programme|white noise|Response rate marker|Calibration margin|Essential lower bound|Sufficient upper bound|The detection rate during the upper bound simulation.|
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 0% | 100% | 0 | 2,789 | 5,262 | 98.49% |
| 2 | 1% | 100% | 0 | 5,500 | 12,077 | 98.55% |
| 3 | 3% | 100% | 0 | 20,994 | 47,023 | 98.48% |
| 4 | 5% | 100% | 0 | 343,384 | 775,343 | 98.40% |
| 5 | 1% | 90% | 0 | 11,730 | 26,012 | 98.41% |
| 6 | 2% | 90% | 0.005 | 29,226 | 80,094 | 98.40% |
| 7 | 3% | 90% | 0.005 | 111,622 | 384,660 | 98.38% |
| 8 | 1% | 80% | 0.005 | 38,266 | 110,344 | 98.43% |
| 9 | 1% | 70% | 0.001 | 620,262 | 1,793,010 | 98.53% |

Each line represents a single experiment, selected in advance. If multiple attempts are made and a favorable outcome is selected, the total false positive probability must be allocated. The probability mentioned above does not include the probability of failure of the calibration proof, which, if determined statistically, would need to be incorporated into the total error budget separately. White noise and loss are specified alternative predictions; the detection rate ensures change when the true state deviates. Internal counting refers to the trials that are independently defined as starting conditions and recorded at each cycle, excluding unsuccessful attempts and calibration work prior to the failure of the preparation.

## 1 executes the 6 group.

According to [R3 's two-setting test.](noise.md), select $f=0.72618,\ z=0.59338$. First, independently verify the instrument path. Each round of pre-confirmation preparation is followed by an independent random measurement of path X with probability $\alpha=0.40092$, while the remaining rounds are equally distributed between the two marked reading methods and measured path Z. Take $u=0.20106,\ t=0.693,\ w=0.01025,\ \delta=0.005$. Each result is recorded as one of five categories, multiplied by the following factors. The demonstrated value has been rounded, and the formal calculation uses the design parameters specified in the formula and table.

|Results|Approximate multiplier|
|---|---:|
|Coherent reading +1| 1.007849 |
|Coherent reading −1| 0.956716 |
|Signal light-up, determine correct path| 1.022001 |
|Signal light-up, error path detection| 0.858687 |
|Marker not illuminated or not responding| 0.994662 |

The product is triggered from 1 to $10^6$. Logarithmic summation can be used. Below the threshold, it is considered insufficient evidence. Negative rounds cannot be omitted, and the entire batch of parameters cannot be replaced based on the results of the first half. Two marker configurations correspond to opposite paths. If results cannot be provided on the side of the path, new rules need to be defined in advance and the instrument community recalculated.

## 2: How does calibration enter the null hypothesis?

Set $h=(u+u^{-1})/2-1,\ c=(u^{-1}-u)/2$. Given the records, the two flashing lights of the marker indicate a determinable $m_1,m_2\in\{0,1\}$, and the random answers are mixed. operator for path side control

$$
X-h(m_1+m_2)I+c(m_1-m_2)Z .
$$

If the actual operator differs from the target operator by at most $\epsilon_X,\epsilon_Z$ in the operator norm, then take $\delta=\epsilon_X+|c|\epsilon_Z$ as a conservative estimate. If it is possible to determine that both are unbiased quantum bit projections, and the absolute value of the dot product of the axes is at most $b$, then the largest eigenvalue is given exactly.

$$
\delta=\sqrt{1+c^2+2|c|b}-(1+h).
$$

Group 6 corresponds to a deviation of at most $0.310918^\circ$, and should be rounded down to leave a remainder. This is only the acceptable condition and does not imply that any instrument has this precision. The constraints must be verified for each round in which the axis may change in conjunction with the setup, environment, or recording. [Inexact measurement in quantum guidance studies](https://arxiv.org/abs/2308.15356) provides the background for adjacent problems.

## 3 false positive and leak control separately

Make coherence read $x=\pm1$, and mark task score $y$ in turn $2(1-u), 2(1-u^{-1}), 0$. Two factors are:

$$
F_X=1+\frac{w}{\alpha}(x-t),\qquad
 F_B=1+\frac{w}{1-\alpha}(y-1-\delta+t).
$$

Design ensures all factors are strictly positive. If, under the given full prior information, the null hypothesis is not rejected, then the conditional expectation is $1+w(W_u-1-\delta)\le1$. The product is non-negative supermartingale, and the Ville inequality provides that the probability of crossing the threshold at any given time does not exceed $10^{-6}$. No assumption is made about the instrument being memoryless. The conclusion depends on the independent generation post-preparation, with no setting leakage on both sides. See [Safe sequential inference review](https://arxiv.org/abs/2210.01948) and [Forecast comparison of quantum tests](https://arxiv.org/abs/1108.2468).

The detection rate assumes alternative distribution $P$ with the same number of independent rounds. R3 $s,e$ times the response rate, yes

$$
P=(\alpha(1+Rf)/2,\ \alpha(1-Rf)/2,\ (1-\alpha)s/2,\
 (1-\alpha)e/2,\ (1-\alpha)(1-(s+e)/2)).
$$

Here $s,e=\eta(1-Rfz\pm R\sqrt{(1-f^2)(1-z^2)})/2$. Allow $\tau>0$ and $E_P F^{-\tau}<1$, Markov Distinguishing gives the probability that the end of the $N$ will still be below threshold $10^{6\tau}(E_P F^{-\tau})^N$. As a result,

$$
N=\left\lceil\frac{6\tau\ln10+\ln10}{-\ln(E_P F^{-\tau})}\right\rceil
$$

This is sufficient. The internal parameters were searched for independently of actual observational values and then rounded to a finite number of decimal places. This set of settings is sufficient, but it has not been proven to be globally optimal.

**Required number of times.** provides an explicit zero distribution $Q$, let $s_0=b_0/(1+u_0^2),e_0=u_0^2s_0,\ v_0=1-s_0(1-u_0)^2$, as per the five grids above. The equality of R1 is achieved by constructing it as such. Each $b_0,u_0$ sees [Parameter table](results/trials.csv). Any fixed length test based on these five cells compresss the $N$ round results to a no or no rejection, data processing variable requirement

$$
N\ge\frac{0.9\ln(0.9/10^{-6})+0.1\ln(0.1/(1-10^{-6}))}{D(P\Vert Q)} .
$$

Even if the stopping criterion is allowed to be terminated before the given upper limit, the subsequent data can be compensated for and ignored, thereby maintaining the same hard limit on the number of trials. This number cannot be interpreted as any adaptive setting, any obtainable data, or any average stopping time.

## 4 Review

[Design and Simulation](shots.py) performs 50,000 independent simulations for each proposed sample size. [Simulated recording](results/power.csv) shows that the number of times the threshold logarithm is obtained by directly dividing the log of the average growth rate is typically only about half, therefore cannot be used to guarantee 90%. Strict upper and lower bounds are recalculated using [192 interval arithmetic](bounds.py) from the paper decimal. [Verify the certificates](results/bound_certificate.csv) contains the interval before rounding, the minimum multiplier, and the angular condition. Before rounding, the values at the ends of the 6 group were 29,225.399625 … and 80,093.719815 …. [Each result multiplier and alternative probability](results/factors.csv) is to be verified.
