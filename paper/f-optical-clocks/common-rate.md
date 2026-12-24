# A common clock rate and worst-case precision

**Technical supplement F2, · E2, mathematical proposition E1, and published data · are applicable to relative scalars and linear measurements.**

The common reality must allow for the combination of different records into a consistent set of quantities. It is necessary to determine the additional precision obtained from the assembly. The following is strictly separated. The loop reveals a contradiction, even though it does not guarantee a more accurate estimation of a specific clock discrepancy.

## Can the following be simultaneously satisfied?

Any edge of a connected undirected graph is directed. Read $y_{ij}$ as $x_i-x_j$, reverse the sign, and scale by $u_{ij}=u_{ji}>0$. This section requires
$|y_{ij}-x_i+x_j|\le q u_{ij}$. $q\ge0$ is a unified multiple, and $u$ can be chosen as the standard deviation of each, but this step makes no probability assumption. If the map is not connected, the following fractions are used individually and freely move between them. Without error bounds, first verify the consistency of the self-positioning, then merge the known relative positions.

**Title F.1.** the minimum number of multiples that all compare to the same time is

$$
q_{\min}=\max_C\frac{|\sum_{ij\in C} y_{ij}|}{\sum_{ij\in C}u_{ij}},
$$

Only simple loops are taken; loops without are taken as zero. Give $q\ge q_{\min}$, any $x_i-x_j$ with the exact range

$$
\left[\max_{P:i\leadsto j}\sum_P(y-qu),\
 \min_{P:i\leadsto j}\sum_P(y+qu)\right].
$$

**Prove it.** is added to the ring, and the left is removed, and necessary condition is obtained. Each directed step $i\to j$ has length $y_{ij}+qu_{ij}$. In the opposite direction, one line is placed, and the sum of the two directions is $2qu_{ij}\ge0$. All closed loops are decomposed into simple cycles and retracing, and the condition excludes negative-length closed loops. Therefore, the shortest path exists and is a simple path. Fixed anchor $j$, making $x_k=d(k,j)$, triangle inequality $d(k,j)\le y_{kl}+qu_{kl}+d(l,j)$ and its reverse giving all constraints. This solution achieves the upper bound of relative to $j$ for each $k$. Reach the lower bound with $-d(j,k)$. The feasible region is convex, therefore every point in the middle can be achieved. Different anchor points provide extreme values that may not be simultaneously attainable by the same set of numbers. Proof.

**Five-point example.** and [Enter](wisconsin_pair.py) are processed as positive for the frequency difference of [Zheng et al. supplement Table 1](https://arxiv.org/pdf/2207.07145#page=53). The following units are $10^{-19}$. Print values with two decimal places are precisely handled as integers and fractions. Unilateral frequency difference and uncertainty no longer provide additional significant figures.

- Five points have four free clock differences and six independent ring constraints. Simple undirected cycles have ten triangles, fifteen quadrilaterals, and twelve pentagons. [tightest loop](results/cycles.tsv) is $1\to3\to5\to4\to1$. Directed and $7.23+6.22-2.52-7.91=3.02$, uncertainty and $2.18+2.19+2.02+2.52=8.91$. $q_{\min}=302/891$ therefore. [Rational number witness](results/witness.tsv) is available for substitution at all listed anchor points.
- Request $x_i-x_j=h_{ij}\theta$, $h_{ij}=0.25(j-i)$ cm, $i<j$. Each measurement provides a interval centered at $d_e=y_e/h_e$ and with a radius of $q s_e=q u_e/h_e$. All intersections are equivalent to $\max_{e,f}(d_e-d_f)/(s_e+s_f)\le q$. The tight pair is 2–3 and 1–4, and $613/849$ is obtained. When a fixed slope is required, $\max_e |y_e-h_e\theta|/u_e$ is directly taken. [Each tolerance interval is feasible.](results/slope_bounds.tsv).
- If only $i$ 's clock is still faster than $j$ 's, it must be strictly greater than zero. First, let the non-positive $q$ be $\max\{q_{\min},\max_P \sum_P y/\sum_Pu\}$. The minimum threshold of [Full Table](results/ordering.tsv) is 3–4 's $2.04/1.96=51/49$. $q=1$ is still at least 0.08. The direct lower bound of 1–5 is $11.96-2.93=9.03$, and it is increased to 9.08 through 1–3–5. The additional readings indeed reduce the [Some feasible region](results/rate_bounds.tsv) within the given observation.
- The printing process allows each frequency difference and scale to move a maximum of 0.005. If all rounding is done in the same direction, the numerator and denominator of the critical ring 3.02/8.91 can change at most by 0.02. The direct strict monotonous order of 3–4 is still maintained at least with 0.07 remaining at $q=1$. The hard boundary model is in effect simultaneously for all ten edges, and the ten marginal confidence intervals cannot be interpreted as a single combined confidence level.

## II. From linear estimates to any estimates

This is the consistency check after the observation. What is the required root mean square error before sampling? Two questions use different error models, and the answers are not required to be the same.

Consider $Y=B x+\eta+\epsilon$ and $x\in\mathbb R^p$ without bound, and the objective $a^\top x$. It is known that $\eta$ is zero-mean, with covariance $AA^\top$, $\epsilon$ is zero-mean and each term has a standard deviation of $u_e\ge0$, and the two groups are mutually uncorrelated. Allow any distribution that is jointly Gaussian within the region of support of $\epsilon$, provided that all conditions of the matrix condition are satisfied. The known independent parts may be required only to be unrelated to the unknown parts. This section uses the mean squared error, allowing for biased, nonlinear estimates and the introduction of additional independent random numbers.

**Title F.2.**: All estimated quantities have a minimum worst-case root mean square error with respect to $x$ and the error distribution.

$$
\mathcal D(a)=\min_{B^\top w=a}
 \sqrt{\|A^\top w\|_2^2+\left(\sum_e u_e|w_e|\right)^2}.
 \tag{1}
$$

Take $+\infty$ when binding is not feasible. Equivalent lower bound is witnessed.

$$
\mathcal D(a)=
 \max_{v,r,s}\{a^\top v:
 Bv=Ar+\operatorname{diag}(u)s,\quad
 \|r\|_2^2+\|s\|_\infty^2\le1\}.
 \tag{2}
$$

At the right end, the upper limit is unbounded. The model does not require $B$ to be full rank or $AA^\top$ to be invertible.

**Prove, first step.** If $a\notin{\rm im}\,B^\top$, the object may be pushed to an arbitrary mass in the direction of a $\ker B$ identically distributed. Otherwise, take $w^\top Y$, which is unbiased with respect to all $x$. Statistical error is not correlated with the unknown part. The latter is not more than $\sum_e u_e|w_e|$ along $w$, making each item saturated by the same random amount of $\operatorname{sign}(w_e)u_e$ multiplied by the same unit. The sign of the zeroth-order term is arbitrary. This proves the linear upper bound.

**Second step.** command $K=\{Ar+\operatorname{diag}(u)s:\|r\|_2^2+\|s\|_\infty^2\le1\}$. It is a tight, convex, and centrally symmetric set. Select the two paradigms extremum and the two-dimensional Cauchy variant, which supports function $h_K(w)=\max_{k\in K}w^\top k$ is the root of mode (1). $h_K$ is uniformly continuous on the entire space. Minimize it, subject to constraint $B^\top w=a$, the Lagrangian function is $h_K(w)+a^\top v-w^\top Bv$. The lower bound of $w$ is $a^\top v$ when $Bv\in K$ is satisfied, otherwise it is strictly negative infinity. Finite-dimensional convex duality is devoid of gaps, as the affine constraints are feasible and the objective is continuously differentiable everywhere. The zero space quotient of $h_K$ can be considered, at which the objective becomes a norm, the affine image is closed, and the minimum is achieved. $K\cap{\rm im}\,B$ is tight and $a^\top v$ is dependent on $Bv$, dual is also reached. Therefore, the equation (2) holds.

**Third step, eliminate all better nonlinear rules.** The discretionary solution of option (2), order $\beta=\|s\|_\infty$, $\gamma=s/\beta$ if $\beta>0$, otherwise $\gamma=0$. The parameters are restricted to $x=t v$, at least as easily. More comprehensive Gaussian data is given to the observer.

$$
W_1=rt+G,\qquad W_2=\beta t+Z,
$$

$G,Z$ is an independent standard Gaussian vector and a scalar. From these data, the simulation can be performed.

$$
\widetilde Y=A W_1+\operatorname{diag}(u)\gamma W_2+
 \operatorname{diag}\left(u_e\sqrt{1-\gamma_e^2}\right)H,
$$

$H$ is an independent standard Gaussian vector. The mean is exactly $tBv$, and the variance of each part of the unknown correlation is exactly $u_e^2$. This is an allowed error, and the simulation does not require knowledge of $t$. If there are rules that can obtain smaller and worse risks from $Y$, the same assurance can be obtained with more data if the simulation is followed by the use of it.

Place a zero-mean normal prior with variance $R^2$ on $t$. posterior variance for $a^\top x=(a^\top v)t$ when squared is finished

$$
\frac{(a^\top v)^2}{R^{-2}+\|r\|_2^2+\beta^2}
 \ge \frac{(a^\top v)^2}{R^{-2}+1}.
$$

Under squared loss, any rule's average risk is at least the average of the posterior variance, and the worst-case risk is not less than the average. Let $R\to\infty$, and take the best dual witness, i.e., matching with the first step. Even if the opponents must take the two groups of errors as independent, the construction remains applicable. Proof.

If the mean of an unknown system can be arbitrarily drifted, if there is a reliable prior for $x$, if the error covariance of the boundary is subject to additional constraints, or if the comparison must be estimated simultaneously, then the conclusion cannot be directly copied. (1) for each **Assign** scalar target, with a different distribution of the worst.

### Special case F.2a path and error

Take $A=0$, $B$ as the graph association matrix (line relativity), with the target $x_i-x_j$. then

$$
\mathcal D(e_i-e_j)=\operatorname{dist}_{u}(i,j).
$$

Take any shortest path and sum it with a sign, providing an upper bound. Take $v_k=\operatorname{dist}_{u}(k,j)$, by triangle inequality $|v_l-v_k|\le u_{lk}$, giving the equivalent of (2). Zero-scale edge can be merged. The risk of the discontinuous component is infinite. The shortest path is **Standard deviation** long. It is known that the minimum variance in the independent case is given by the inverse of the weighted Laplacian matrix in the identifiable direction, with the resistance of the edges representing the variance, and typically benefiting from multiple parallel paths. Two assumptions cannot be mixed.

In the five-point example, each direct edge, when summed by standard deviation, has already been accounted for as the shortest. This provides a resolution to the apparent contradiction. Additional comparisons can be used to narrow the boundary (e.g., 1–5). It is not possible to guarantee a smaller worst-case mean square error in all repeated measurements with known only marginal variances.

### Exception F.2b requires how many independent components.

Let $y_e=h_e\theta+\text{error}$, where all $h_e$ are directed as positive. The total standard deviation is $\sigma_e>0$, and it is assumed that each term has the same proportion of known variance $f$, with the remaining terms allowed to be arbitrarily correlated. Equivalent to taking $A=\sqrt{f}\operatorname{diag}(\sigma)$, $u=\sqrt{1-f}\,\sigma$. Change to $t_e=h_e/\sigma_e,\ z_e=w_e\sigma_e$, squared with (1)

$$
\min_{t^\top z=1} f\sum z_e^2+(1-f)\left(\sum |z_e|\right)^2 .
$$

$z\ge0$ can be taken, since the normalization after taking the absolute value does not increase the target. At the first-order critical point and zero-weight edge derivative, $0<f\le1$

$$
z_e=\frac{(t_e-\tau)_+}{\sum_i t_i(t_i-\tau)_+},
 \qquad f\tau=(1-f)\sum_i(t_i-\tau)_+ .
$$

Specifically, the equation is $fz_e+(1-f)\sum z_i=\lambda t_e$ for the weight set and not less than the right to the left of zero. The sum of $z_e$ is equal to $\lambda=\mathcal D^2>0$, therefore the threshold is $(1-f)\sum z_i/\lambda$. threshold equations drop to the right and change between 0 and $\max t_i$ to solve the only. If $f=0$ requires only the maximum $t_i$ edge and parallel assignments are allowed. If $f=1$ is an ordinary inverse variance estimate.

Arrange $t_e$ in descending order and $t_1>t_2$. Only when the optimal edge enters, $\tau=(1-f)t_1$, therefore **Strictly better than the best single-sided.** is exactly.
$f>1-t_2/t_1$. Example $t_1=1/2.93,\ t_2=0.75/2.50$, critical value 0.121. The common variance ratio is only used to determine experimental design requirements and cannot be estimated from ten summary values. Even when exceeding the threshold, the gain is still small when close to it.

|The independent variance ratio is known.|Positive weight edge|Worst root mean square error|The gradient obtained by using the corresponding weights.|
|---:|---:|---:|---:|
|0 or 0.121| 1 | 2.930 | 11.960 |
| 0.15 | 3 | 2.925 | 11.904 |
| 0.50 | 3 | 2.588 | 11.581 |
| 0.75 | 6 | 2.175 | 11.810 |
| 1 | 10 | 1.393 | 11.961 |

Gradient and error units $10^{-19}/{\rm cm}$. If the last line's independent weights are fixed and the error is arbitrarily correlated, the worst-case error is 4.130. [Table of numbers](results/robust_slope.tsv) and [Linear weights and Gaussian lower bounds witness](results/robust_slope_certificate.tsv). The formal results of the author are evaluated using sequential information and additional error terms, unaffected by the constraints of "only ten marginal variances." This table does not replace the error bar in the original text.

## III. Examples, Assignments, and Refutable Points

1. The closed loop has been explicitly illustrated in studies of the light clock, such as [NIST: Overview of the discussion on loop closures.](https://tf.nist.gov/general/pdf/3351.pdf#page=13). F.1 is the direct application of [Difference constraint and negative cycle](https://ocw.mit.edu/courses/6-046j-design-and-analysis-of-algorithms-spring-2015/312f4a419009b58f8147b75975db4347_MIT6_046JS15_lec11.pdf#page=6). All rings are accounted for in these readings, indicating this is the current work.
2. [Barooah and Hespanha](https://www.iitg.ac.in/pbarooah/publications/PB_JH_TSP_08.pdf) studied relative measurement and resistor networks. [Cocci and Plagborg-Møller, §3.1–3.2](https://arxiv.org/pdf/2109.08109#page=11) provides the worst-case standard error for the worst-case linear combination, with absolute value optimization and sparse selection. (1) already has the equivalent method in the linear part of $A=0$. The integration of known and unknown components should also be referenced to [Split covariance intersection study](https://arxiv.org/abs/2307.14741) and [Related components promotion](https://arxiv.org/abs/2501.07915).
3. The incremental value is given explicitly in the Gaussian simulation under the same finite-dimensional model, and an explicit upper bound for any estimation rule, as well as a dual witness related to the known error matrix and the common share threshold, and specific data verification. There is a wide range of min-max estimates and convex duality theory, without excluding the equivalent theorem, **Not advocating the above general approach**.
4. The empirical significance depends on which error directions are physically realizable. For example, the deviation of the same atomic group must be taken as the difference at the nodes, and cannot be consistently assigned to arbitrary edges. The restriction of this structure will narrow the error set. If actual measurements can estimate the covariance, adjust the clock, or separate the calibration of different components, then $A,u,B$ should be updated. These results constrain the ability to infer physical quantities from the records, without determining the number of subjects, the spatial dimension, or the ontology.
