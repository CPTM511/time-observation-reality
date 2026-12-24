# Clock-rate errors and counterexamples

[Main text and theorem](entanglement-clock.md) · [Code and Recalculation](reproducibility.md)

This appendix uses the model from the main text. All possible worlds are assumed to be consistent with the model's truth values. If the solution set is empty, it can be excluded from the combination of the model and the error budget. If the set is non-empty, it must still be independently verified for stability, dynamics, and instrument assumptions.

## 1 Why does increasing observation sometimes lead to worse results?

Give $p\ge5$ positions, write $D_{ij}=\partial_{l_i} S_{ij}$, and the $D$ on this page does not refer to the chiral distance in the main text. Builds a matrix $A,B$ for each unordered $e=\{i,j\}$ side, only non-zero columns at two ends. $A$ is filled with $D_{ij},D_{ji}$, and $B$ is filled with two identical items. Decree

$$
P=I-B(B^\top B)^{-1}B^\top,\qquad Y=PA.
$$

$B^\top B=(p-2)I+\mathbf1\mathbf1^\top$. All positions are moved by $\dot l_i=N_i$, $AN=Bq$, and $q_i=N_i g'_i$. Therefore $YN=0$. The five-point results of the main text demonstrate that a continuous, complete quadruple can compress the exact zero space to one dimension. At $p>5$, the four-tuples are added one by one.

For each quadruple, combine the three opposite sides and subtract the two pairs, and form the matrix $C$ acting on the sides. Item by item counting.

$$
C^\top C=(p-1)(p-2)P.
$$

Diagonal entry is $(p-2)(p-3)$, and the peer on both sides is $-(p-3)$ and 2 when separated. Thus, performing the same weighted least squares for all three types of differences is equivalent to the orthogonal elimination, and each edge is recorded only once. If only two types of noise are considered, the noisy weights will differ. If each line is normalized by its actual measured length, the small gradient within the long interval will be artificially elevated. Normalization is suitable for the case of relative noise similarity, and the control is over the absolute error.

[Design comparison](test-design.md) provides the sequence and criteria. [Sequential data](results/held_out.tsv) contains an estimated infinite error caused by the non-positive nature of the estimation. In the sixth group, the normalization by four-tuples achieved 1,977 times, the normalization of the entire group achieved 1,848 times, and both the normalization of the entire group and the orthogonal projection method achieved 2,208 times. Four entities share the same sample and target. The loss of the experiment is determined by the single maximum ratio error and the positivity, and is not reduced by the failure of the trial. This comparison does not account for all noise covariance.

## 2 provides an error guarantee that the truth is revealed before the error is detected.

Each observed value $D_{ij}$ differs from the true value by at most $\eta$, with the same unit of length. The corresponding projection matrix is denoted as $\widehat Y$. For any unit vector $z$,

$$
\|(\widehat Y-Y)z\|^2
 \le\eta^2\sum_{i<j} (|z_i|+|z_j|)^2
 \le2(p-1)\eta^2.
$$

Sets $\Delta=\eta\sqrt{2(p-1)}$, $\sigma_1\le\sigma_2$ to $\widehat Y$, the two smallest singular value, and $v$ to the smallest right vector, with a length of one.

- If $\sigma_1>\Delta$, reject the combination of the model and the error.
- If $\sigma_2\le\Delta$, then this boundary cannot provide a direction.
- Otherwise, any positive unit truth value $n$ and the angle $\theta$ between the undirected straight line $v$ satisfies.

$$
\sin^2\theta\le q^2=\frac{\Delta^2-\sigma_1^2}{\sigma_2^2-\sigma_1^2}.
$$

The proof involves decomposing $n$ along $v$ and its orthogonal complement, and comparing the lower bound of the spectrum of $\|\widehat Y n\|^2$ with that of $\Delta^2$. If the optional symbols allow $\min_i v_i>q$ to approach the true value in the positive direction. The length of the projection onto the orthogonal complement of the coordinate axes.

$$
\left|\frac{n_i}{v_i\cos\theta}-1\right|
 \le b_i=\frac{q\sqrt{1-v_i^2}}{v_i\sqrt{1-q^2}}<1.
$$

Let the maximum and second maximum of $b_i$ be denoted as $b_{(1)},b_{(2)}$, then all $|(v_i/v_j)/(n_i/n_j)-1|$ are simultaneously at most.
$(1+b_{(2)})/(1-b_{(1)})-1$. If positive weight cannot be confirmed, the press is suspended.

This is the deterministic condition boundary, not treating the Gaussian standard deviation as a rigid upper limit. The second batch of simulations uses bounded uniform error for each component, and reserves $10^{-11}$ numerical slack for floating-point calculations. Group 3,600 achieved 1% in accordance with the rule described in Group 1,550, and this is consistent with the truth value. Other samples may also be accurate, but the boundary cannot be confirmed. Floating-point singular values are not enclosed in an interval; this will be further verified using fractional arithmetic in the following section.

## 3: tighter feasible region and rational number certificate

Let the unknown relative speed be denoted as $n_i$, and fix $n_j=1$. Introduce any real endpoint variable $u_i$. Consider all the differences.

$$
\big|n_i\widehat D_{ik}+n_k\widehat D_{ki}-u_i-u_k\big|
       \le\eta(n_i+n_k),\qquad n_i\ge0. \tag{1}
$$

When the error on each end of the edge can be freely distributed over the interval, (1) exactly characterizes the closed relaxation set that can repair the linear equation $An=Bu$. The weighted sum of two independent intervals can take the entire right range. The model of special relativity, which is strictly positive, must satisfy additional conditions such as specific entropy functions, spatial derivatives, and transport equations. The following circles are the closest to this larger collection and do not claim to be the most restrictive of all physical constraints.

Maximize $n_i$ sequentially. The inverse upper bound gives the lower bound when taken to the reciprocal. For each exact rational linear programming problem $\max c^\top x,\ A_0x\le b$, the program saves a set of row numbers $I$. Solve independently

$$
A_{0,I}x=b_I,\qquad A_{0,I}^\top y=c.
$$

Only when all original constraints are satisfied, $y\ge0$, and the original and dual values are the same, can the optimal value be accepted. No success marker from a floating-point optimizer.

**Computable input.** six places $x_i=i\ln 2/2,\ i=0,\ldots,5$, with velocity $1,6/5,4/5,3/2,3/4,9/10$, and smooth interpolation is possible between the points. $c=1,r=2,s=1$. Let $h=2^{|i-j|}$, the truth value of the derivative is

$$
D_{ij}=\frac{i-1}{17}
 +\frac{\operatorname{sgn}(i-j)}{6N_i}
 \left[2\frac{h^2+1}{h^2-1}+\frac{h+1}{h-1}\right].
$$

Each item is added with $\eta[((19i+37j+11ij+6)\bmod53)-26]/27$. The error budget for the three categories is $10^{-8},10^{-6},10^{-5}$. The relative proportion of the upper bound exceeding the true value is strictly less than $0.00168\%,0.168\%,1.69\%$ for all 30 directed speed ratios. All truth values are covered by the upper and lower bounds.

Increase the derivative $\widehat D_{23}$ by $1/20$. Fix $n_0=1$, and uniformly add the left-hand sides of all constraints (including non-negative constraints) with a slack variable $\delta$, and maximize $\delta$. All three exact best values are strictly less than zero, so there is no budget-compliant percentage group. The three lines in $i=-1$ of the certificate indicate this check. [Complete rational number result](results/linear_bounds.tsv) can be verified without re-optimization.

## 4: Which failures cannot be discovered by the above boundary.

If the real state is not stable at multiple times but precisely replicates the entire spatial data of a given stable state at the selected time, the method will unequivocally provide the clock rate of that stable state. No matter how good the static residual and error bound are, this cannot be discovered. Independent time recording and propagation observation fulfill different tasks. One must not directly consider the estimation error of entropy in multiple repeated experiments as a derivative error. If the central difference method, with an absolute error in entropy of at most $\epsilon$, displacement of $\pm h$, and absolute value of the third-order spatial derivative at most $B_3$, then

$$
\eta\le\epsilon/h+B_3h^2/6.
$$

When these upper bounds are known, the selection of $h=(3\epsilon/B_3)^{1/3}$ will minimize the right end, and must avoid crossing the adjacent endpoint and satisfy continuous approximation. Report the uncontrolled truncation error when the independent $B_3$ is not present.
