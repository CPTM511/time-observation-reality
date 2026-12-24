# Bounds on external records for twenty ions

**Appendix N5 Public Counting and Conditional Inference**
[Theorem and Reachable Example](memory-access.md) [The order of selection is analyzed.](record-test-plan.md) [Material Source and License](../b-ion-records/data/sources-and-licenses.md)

Before reading, the outside world has already retained any arbitrary quantum record of the ion. Only now is the decision to measure all ions in the X direction made independently, allowing external knowledge of this decision, but preventing direct contact with fresh measurement results. Can the outside guess all twenty correctly?

This is an **Upper bound on the predictive power of counterfactuals.**. The experiment did not include an observer in the process of guessing. This work also does not reconstruct one class of data from another class of successive facts. The archive provides Z statistical constraints, and quantum mechanics gives the upper limit that all compatible external records can achieve. The higher level of the limit is indicative of the fact that the outside world is becoming more and more certain.

## I. Information and conclusions

Use [Friis et al. original experiment](https://doi.org/10.1103/PhysRevX.8.021012) and [Kurmapu et al. subsequent papers](https://doi.org/10.1103/PRXQuantum.4.040345) in accordance with [Public records](https://doi.org/10.5281/zenodo.7697376). Only take the full Z settings at each time point. The file has been verified against [Appendix B](../b-ion-records/ion-reanalysis.md), and the initial state is 0101 … 01. This setting is chosen to prevent the misattribution of discrepancies from different accompanying measurements as properties of a common preparation.

|Nominal time ms|Frequency of records|Different numbers of strings observed.|Half of the upper limit|Sequential upper bound|Allow drift.|Drift and δ=1%|Drift and δ=5%|
|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1,300 | 47 | .03353 | .02439 | .01794 | .02889 | .07050 |
| 0.5 | 1,000 | 96 | .04928 | .03924 | .02149 | .03425 | .07982 |
| 1 | 1,000 | 228 | .10078 | .07853 | .05164 | .06713 | .12037 |
| 1.5 | 900 | 419 | .22205 | .20862 | .13199 | .15309 | .22613 |
| 2 | 1,000 | 648 | .38435 | .36073 | .27613 | .30615 | .39232 |
| 2.5 | 1,000 | 824 | .60345 | .52329 | .44501 | .47775 | .58499 |
| 3 | 700 | 659 | .74248 | .63555 | .62648 | .65722 | .74679 |
| 3.5 | 1,000 | 967 | .70110 | .59036 | .60790 | .64681 | .74916 |

The table presents probabilities, rounded up to the nearest bit when displayed. δ is the average total variance allowed between the actual Z distribution and the corresponding ideal Z distribution. 1% and 5% are pressure test conditions, not verified values of equipment errors. X Task still refers to the ideal complementary reading method. If the measurement of X may deviate from the ideal value, the combined error, including external records, must be constrained, and the marginal effect of X is insufficient to limit the leakage.

**The earliest moment**, 1,300 are observed only in 47 outcomes, and may include $2^{20}=1,048,576$ possibilities. Substituting the empirical frequency into N6 will yield 0.00000986. This number fills in all the possible cases that have not appeared and cannot be used as an upper bound for a finite sample. The upper bound, allowing drift and preserving the unconfirmed results, is 0.01794. The difference between them is over three orders of magnitude.

## II. Core Mathematics and Three Sampling Conditions

Real ideal Z is distributed as w, evenly as u. The greatest probability to be fully guessed by N6 is

$$
G(w)=\left(\sum_z\sqrt{w_z u_z}\right)^2.
$$

$a_z$ for each positive score determined, provided $\sum_z u_z/a_z=1$ and Cauchy inequality to $G(w)\le\sum_z w_z a_z$. This applies to the full output space. If $a_z=a_C$ is defined by type C, and $u_C=|C|/2^{20}$ is uniformly distributed, then it can be normalized. No assumption is made about the results within the same class.

**Half version.** selects non-negative contour h in half, in $\sum_C u_C h_C=1$ and in $a_C=[1/b+(1-1/b)h_C]^{-1}$. Use the half-sample of the bounded score function for the binary KL upper bound, and reverse the direction. Is the type of initial string, total number of excitation, deviation of the number of lattice points from the initial state, and the deviation of each alternating sublattice? Given the training type frequency f, the contour is proportional to $\sqrt{f_C/u_C}$. Parameter b has ten fixed options. The individual odd-couple task overlaps with the fractional upper bound distribution for $a_z a_{z\oplus l}\ge1$, in a variable $2\sqrt{xy}\le ax+y/a$. At each moment, the two-qubit and one-hundred-and-ninety-pair parity states are within correction. Total of 101,600 items, with 0.025 misjudged budget. If the file is filtered or sorted according to the output, the half-probability guarantee cannot be applied.

**Sequential version.** permutes the columns in the entire string with a fixed seed. Only select the same score from the list provided each time. Set $0\le a_j\le b<c$, if $G(w)\ge x$ is the same preparation independent repetitions, $\prod_j(c-a_j)/(c-x)$ is expected to be 1. Reversal of roles

$$
G(w)\le c-\exp\left({\sum_j\ln(c-a_j)-\ln(M/0.025)\over N}\right)
$$

At the same time, the upper bound. M=960 includes the time, type, and the selection of c. Half and this analysis are divided according to a fixed rule into 0.025. [Half result](results/summary.csv), [All parity](results/external.csv), [Sequential results](results/whole.csv).

**No sequential stabilization version is required.** This version was added after the first two analyses. Free 600 functions that have nothing to do with output order, the contour is just as much as

$$
t^{i+j}r^{|i-j|},\qquad u_{ij}=2^{-20}{10\choose i}{10\choose j}.
$$

i and j represent the number of lattice sites deviated from the alternating initial state for each sublattice. This shape is biased toward the initial state and the near-conservation region, and is used only as a statistical score, allowing any deviation from the true distribution. t, r, and b are listed in the grid points [Design records](record-test-plan.md) and [Calculation file](drift.py).

Set the actual collection order, with j rounds distributed as desired under the previous information conditions $w_j$, and as distributed as $p_j$. They can rely on the past. Command $\mu_j=\sum p_j(z)a_z$, $c=1.01b$. The product of the ratios for each fixed contour.

$$
M=\prod_j{c-a_{z_j}\over c-\mu_j}
$$

By successive elimination of conditional expectations, the mean is 1. Note $\bar w=N^{-1}\sum_j w_j$. If $G(\bar w)\ge x$, or $G(w_j)$ the average for each round of predictability is at least x and the average total variation at most δ, $\bar\mu\ge x-b\delta$. The arithmetic mean is greater than or equal to the geometric mean.

$$
M\ \ge\ E(x,\delta)=
 {\prod_j(c-a_{z_j})\over[c-\max(0,x-b\delta)]^N}.
$$

All the stylistic stylistics of the event were established simultaneously. For E equal rights, when it exceeds $8/0.005=1600$, the risk of any real value exceeding the equivalent upper limit at any of the eight moments is at most 0.005. All δ share the same group of M, so the pressure test can be interpreted simultaneously. The left side is completely symmetric with respect to the order of the records, and the derivation is valid only if there is a real chronological order. [There is a rational score and interval verification.](results/rigorous.csv) provides 24 endpoints, and each type is counted using integer values to determine the threshold on both sides of the arithmetic interval 128.

This stricter version is smaller because physical contours that match the data features are used and the evidence is brought together, and the assumption that the unreversely relaxed assumption always leads to stronger conclusions. The design of the outline occurs after reviewing the records, 0.005 is the nominal boundary for frozen rules, and cannot be corrected for all exploration actions. The original column may not be able to identify issues related to the actual selective filtering and whether the device has been modified before the base selection. If a record is derived only from the subgroup labeled "success in the experiment," the conclusion is applicable only to the specific preparation process that explicitly constrains this choice.

## III. The Boundary of Physical Explanation

1. When drift is allowed, the comparison is made by taking one cycle on the real preparation trajectory, with the prior history fixed, and the measurement of X is performed during the drift. If all previous measurements are changed to X, the preparation may be altered, and this cannot be used to forecast the entire alternative experiment.
2. Allow the opponent to hold all physical purification, therefore, if Z distribution indeed meets the condition, the external information, even when jointly calculated, remains restricted. The model needs to be modified if the outside world is able to contact the pulse analysis, fresh measurements or actual base leaks.
3. If changed to a single physical position, multiple relations, or all twenty positions, the optimal accurate rate cannot be interchanged. Initial moment, half of the single unit's upper bound is approximately 0.656–0.755, the total parity is approximately 0.661, and the full guess accuracy is approximately 0.0336. The latter is small and does not mean that each is randomly independent.
4. The proposition "the future has already been written" is interpreted as **There is a previous access record available, allowing the accurate output of any complete complementary result.**, and is directly restricted under these operations and quantum theoretical premises. If a variable is an inaccessible global boundary beyond the scope of quantum theory or a transcendental assertion that does not require prediction, then this test lacks validity. The probability bound gives no basis for inferring what a subject experiences.
