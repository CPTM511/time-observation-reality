# Exact distances and classical realizations

**M2: Geometric conclusions from limited data and strict numerical proof**
[Experimental background, symbols, and restrictions](superconducting-qubits.md) [Statistical review](hidden-dimension.md) [recomputation](reproducibility.md)

## One five-layer reachable set

Use [Classical memory hierarchy](https://arxiv.org/abs/2307.11905) as is and add PPT as an external relaxation. All levels retain the measured subsystem. The "classical" only restricts between the two segments and extra memory outside the measured system. Let $\rho$ be the traceless process matrix.

1. Product process M. Two fixed, completely positive definite channel paths, $\rho=X\otimes Y$. Each Choi matrix is normalized to trace 1.
2. Shared classical switch MM. Pre-select a pair of channels according to probability $w_a$. No label needs to be issued separately based on actual input.
3. Classical memory CM. The first segment is a quantum instrument that can select the classical label a from the second segment's channel. Equivalent notation

$$
\rho=\sum_a X_a\otimes Y_a,\qquad X_a,Y_a\succeq0,\qquad
 \sum_a{\rm Tr}_{2}X_a=I/2,\quad {\rm Tr}_{4}Y_a=I/2.
$$

If there is another ${\rm Tr}_{2}X_a=w_a I/2$, then MM has been achieved. Here, $X_a$ contains weights.
4. PPT. $\rho$ and $\rho^{\Gamma_{12}}$ are positive semi-definite. All processes that are separable across segments are included in this set. Do not consider the reverse attribution as known.
5. General process Q. Only require positivity, normalization, and two causal trace constraints.

So ${\rm M}\subseteq{\rm MM}\subseteq{\rm CM}\subseteq{\rm PPT}\subseteq{\rm Q}$. Each model uses the same set of ideal preparation and readout effects. If the common signposts are allowed to vary with the program, the boundaries must be re-derived.

## Two, just set the penalty for which error to punish.

Let $p_z$ be the four-cell frequency of each actual program z. Comparison

$$
t({\cal C})=\min_{\rho\in{\cal C}}\max_{z=1}^{324}
 \tfrac12\|p_z-P_z(\rho)\|_1.
$$

The total variation per line is the maximum probability difference among all events in that line. This standard simultaneously protects all configurations, at the cost of a single exception being able to dominate the sorting. The following table presents probability units. The middle two columns are strictly optimal or extended to the final position. "Equal" holds on precisely rational numbers. The classical lower bound is given without a statement of minimality regarding the number of labels.

|Group| Q | PPT |CM Construction|MM Construction|
|---|---:|---:|---:|---:|
| 0 | 383/4608 |Wait.|Wait, 3|Wait, 6|
| 1 | [0.0130618,0.0130622] | [0.0135482,0.0135484] | ≤0.014036, 13 | — |
| 2 | 211/16000 | [0.0134946,0.0134948] | ≤0.013938, 22 | — |
| 3 | 117/8000 |Wait.|Wait, 9| — |
| 4 | [0.0150527,0.0150529] | [0.0155232,0.0155237] | ≤0.015901, 22 | — |
| 5 | 49/3200 |Wait.|Wait, 2|Wait, 4|
| 6 | 211/16000 |Wait.|Wait, 6|Wait, 10|
| 7 | 101/8000 |Wait.|Wait, 4|Wait, 10|
| 8 | 113/9600 |Wait.|Wait, 10| — |
| 9 | 11/800 |Wait.|Wait, 2|Wait, 10|

[The general process and PPT are fully divided.](results/certificates.csv) [Thirteen explicit implementations](results/classical.csv) [Each group's lower bound of product.](results/products.csv). The blank indicates that the corresponding implementation was not provided in this calculation.

### Example 1: It can be proven by two lines only that a lower bound exists.

0 of the group differs in two early positive sign proportions $1532/9216$. Any common early marginal deviation from one of them is at least half the difference, i.e., $383/4608$. [Six-branch shared switch](classical-certificates/0-MM-6.json) is within the total variation pressure at all other rows. From MM to Q, each layer reaches the same optimal value. This lower bound represents the difficulties encountered in the device or the statistical aspect, and does not provide a witness for coherence.

Let us consider the single product. Fix the first symbol as m, and fix the second nominal preparation and measurement. The probability of zero in the latter section should be equal to q. Let the frequency of the branch related to the i -th program be $a_i$, where the probability of the last positive condition is $b_i$. The function with amplitude 1, ${\bf1}_{m_i}({\bf1}_{n=0}-q)$, and model expectation zero, and empirical expectation $a_i(b_i-q)$. Two different target symbols may be selected as long as they are rotated appropriately to achieve the same nominal preparation. Optimize q.

$$
t({\rm M})\ \ge\
 \frac{a_i a_j}{a_i+a_j}|b_i-b_j|.
$$

Two branches for preparing $X+$ and measuring X, with counts (6941,598) and (5255,2454), respectively. Substitute $3472681/35131392=0.09884837\ldots>383/4608$. Thus, under this standard, the shared switch significantly improves the fixed product. Group 6 has been strictly improved. A group without a feasible optimal MM example cannot be used to assert that MM is infeasible.

### Example 2: Six-line combined restriction

Group 8 fixes initial state $X-$. In the order of $00,01,10,11$, the 1 in the mask indicates the inclusion of the event. The following three columns correspond to the first measurement, the actual rotation label, and the second measurement.

|Procedures|Mask|Event count|
|---|---|---:|
| Y, X+, Y | 0011 | 3771 |
| Y, Z+, X | 1110 | 5958 |
| Y, Z−, X | 1000 | 2036 |
| Z, Y+, Z | 0011 | 3867 |
| Z, Z+, X | 1101 | 5911 |
| Z, Z−, X | 0100 | 1892 |

The sum of the six probability terms in an ideal process is constant, 3. Intuitively, the first three lines present 1 plus the sum of the first measurement result, followed by the preparation of $Z-$ and measurement of X to obtain a positive probability. The second group of three lines presents the probability of 1 plus the same preparation of X with a negative sign. The sum of the two is 3. You can also add six lines $L_i$ directly below, with 204 coefficients zero per item. The measured total is $23435/8000$, so the single-line maximum deviation is at least $565/(6\times8000)=113/9600$. [Ten branching instruments](classical-certificates/8-CM-10.json) Achieved. These are the linear compatibility constraints for different nominal operations, exceeding simple early marginal checks. [All short certificates](results/affine.csv)

## III. How to verify all upper and lower bounds

After removing the fixed Pauli components, write 204 free coefficients as c and $|c_a|\le1$. For each program, construct an integer $L_i$ for each non-trivial event 14, such that the forecasted event probability is $(k_i+L_i c)/4$, where $k_i$ denotes the number of selected cells. Take $R_i=4p_i-k_i$. The objective is to minimize $\max_i(L_i c-R_i)/4$.

Let $F_{ja}$ be the real symmetric embedding of the Pauli matrices. j=0 uses the original matrix, j=1 uses a partial transpose. The real embedding writes the complex matrix M as a block diagonal matrix with the real part in the lower left and the imaginary part in the upper right with a negative value. The positive becomes $I+\sum_a c_a F_{ja}\succeq0$. The general process only checks j=0.

**Upward.** stores a rational number c, and the maximum error is determined by checking the direct trace and each positive constraint sequentially. The classical realization stores $X_a,Y_a$ in 16 Pauli components, and during matrix expansion, it is divided by 4. Directly verify the trace, positivity, and branching of two sets, and read back the tensor product into 204 coefficients. All archived candidates are strictly positive definite matrices, and thus, the Sylvester criterion can be used to sequentially calculate the integer principal submatrices. Strictly positive definite is a convenient property of these certificates, and the domain of optimization includes singular semi-positive definite matrices.

**Down bounds.** is assigned a non-negative weight $\lambda_i$, and the sum is non-zero. Any real symmetric positive semi-definite $Z_j$. Decree

$$
r_a=4(L^\mathsf T\lambda)_a-\sum_j{\rm Tr}(Z_j F_{ja}).
$$

The trace inner product of two positive semi-definite matrices is non-negative, $4\lambda^\mathsf T L c\ge -\sum_j{\rm Tr}Z_j-\|r\|_1$. The maximum lower bound under weighted average.

$$
t\ge \frac{-4\lambda^\mathsf T R-\sum_j{\rm Tr}Z_j-\|r\|_1}
 {16\sum_i\lambda_i}.
$$

Zero Z and $r=0$, as stated in the above certificate. The numerical values for the other group allow for residual terms, and the penalty term already includes it. All 20 intervals have a width less than $4.1\times10^{-7}$. [Integer check](exact.py) does not invoke the optimizer. [Classical inspection](classical.py) is not dependent on the path leading to the candidate decomposition. If the test only obtains an approximate maximum, it cannot replace the equality sign with a small floating-point error.

## A different question

Only the worst configuration determines the score. If each grid in every setting is included in the loss, the answer would change. A takes single rows in L, $b=4p-\mathbf1$, and the average error of all cells is as

$$
{\|Ac-b\|^2\over16\times1296}.
$$

Any v has $\|Ac-b\|^2\ge 2v^\mathsf T(Ac-b)-\|v\|^2$. As in the preceding text, let $r_a=2(A^\mathsf T v)_a-\sum_j{\rm Tr}(Z_j F_{ja})$. Under Molecular Line

$$
-2v^\mathsf T b-\|v\|^2-\sum_j{\rm Tr}Z_j-\|r\|_1.
$$

Candidature residual for v and then for integer validation. All 20 optimal root mean square errors are contained within an interval of width less than $8.5\times10^{-9}$. **Ten groups are strictly superior to Q and PPT.**, therefore, strictly dominates all CM. Group 0 is approximately 0.021696 and 0.021768, and Group 8 is 0.003871 and 0.003924. The difference between each group is less than or equal to 0.00008. A precise description of the geometric positions of these samples does not imply a true probability estimation at this level of precision. [Rational square boundary](results/rms.csv) and [Verification procedure](rms.py).

**Revised forecast.** Each program equality is sought for the minimum mean resolution of Q and PPT at half, and is compared with another potential readout -relevant bit model. Latent variable likelihood estimation allows for different instrument responses, with the three training rules being distinct. $e_o$ for each observation of the other half uses four Brier for $\|e_o-p\|^2$ losses, crosses two ways. Each item in the table is the two-sided average of PPT loss minus Q loss multiplied by $10^6$. Positive numbers are advantageous for Q.

|Group| 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|Poor| 8.094 | −2.647 | −1.355 | −2.378 | −0.034 | −1.340 | −0.759 | −4.349 | −0.857 | −4.726 |

20 directions in which only 4 are advantageous for Q. Use the product rule from [Direct statistical testing](hidden-dimension.md) for each pair of fixed predictions p and q to obtain $g_o=\|q\|^2-\|p\|^2-2(q_o-p_o)$. Under the null hypothesis that the mean difference is not greater than zero, fix the betting proportion for the fixed training side, and ensure that each factor $1+\lambda g_o$ is positive. 600 times, total 0.005 correction. There is no single direction in which Q and PPT individually exceed limits. The training and validation sets for the two directions are interchanged, and the scores are not considered as independent.

The latent variable model exhibits lower loss in the Q direction compared to 20, and lower loss in the PPT direction compared to 18. Six individual items passed the strict criteria, with two fits achieved in each of the two directions for group 0, and two fits achieved in one direction for group 4. However, the data from group 0 strongly disprove the exact validity of the potential model. **The approximation with smaller error can still be an incorrect physical description.** [Complete prediction difference](results/risk.csv)

These phenomena are consistent with the reduction of fitting noise and the improper modeling of equipment errors. Cannot be determined from the geometric sorting of the sample or a single random split of the segment. Forecasts with cross-date, cross-calibration, and truly independent re-creation will have greater discriminative power.
