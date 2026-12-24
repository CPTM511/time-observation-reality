# P3 · Direction information under different readouts

Technical Appendix E2 Mathematical Results, E4 Construction and Verification · [Intuitive two-class special cases and charts](biased-observer.md)

**Problem.** has multiple observers, possibly using different instruments or responding in different ways. Knowledge of the frequency in each direction of each read, but no combined record of them. Allow partial judgment to bypass the studied physical mechanism, and be aware of the total of the exception. Can we obtain a common hidden experiment that provides the minimum value of all convex information quantities? When the two directions can be interchanged at the source, it may be done. The results hold for any binary labeled system with the same structural configuration, and the direction is merely one of application.

## 1: The three-level assumption is distinguished.

The probability of each group of $g$ occurrences $w_g>0$ is not related to direction and is 1. Group names are available for the reader. A group contains multiple readings, $i$, and under the same hidden distribution, one is selected each time. The conditional distribution of $y$ given $p_{giy},q_{giy}$ is known. If the true joint distribution for multiple readings is known, the entire joint table should be treated as a single reading and the relevant correlations should not be discarded. It is not assumed that these pronunciations are physically feasible to implement simultaneously.

1. The hidden state in the ordinary part has a distribution of $P_g,Q_g$, satisfying $Q_g=(R_g)_*P_g,\ R_g^2=1$. Different pronunciations are random channels that result from the same state, and the channels can vary depending on the group and pronunciation. They must be the same in both directions.
2. Each direction within the group is allowed to have a portion of $\eta_g$ exceptions. Their report distributions are not constrained by conventional mechanisms and each reading method can be freely selected. Only specifies $\sum_g w_g\eta_g=\eta<1$. This is a pollution mixture model, and it cannot arbitrarily delete the most disadvantageous hidden states among the ordinary mechanisms and assume the remaining parts to be symmetric. Symmetry conditions directly require validity in the ordinary part.
3. Sets direction prior to half each, with all information volume counted only for the ordinary part and weighted by the original number of tests. Adjust each trial value to the result divided by $1-\eta$. Different groups may have different $P_g,Q_g$, and additional conditions must be imposed if the same physical law is to share parameters.

## 2 is given by a single line of distribution.

Defines average measurements for the ordinary part $M_g=(P_g+Q_g)/2$, symbolic posterior deviation

$$
S_g=\frac{dP_g-dQ_g}{dP_g+dQ_g}\in[-1,1].
$$

This indicates the difference in the posterior probability of the two directions after the observation. Reversal changes its sign while preserving $M_g$, thus ensuring symmetry in the distribution. Let $\lambda$ be the mixed measure of $|S_g|$ under the group weights $w_g(1-\eta_g)$, with total mass $1-\eta$. Use

$$
F_\lambda(t)=\int (s-t)_+\,\lambda(ds),\qquad 0\le t\le1 .
$$

The middle-point tilt jump of the line equals the mass of the point, and the reverse number of the last-slash is equal to the 1 mass. Remaining mass is placed at the origin. The tail mass can also be given by the single-sided derivative when the curve is not differentiable.

Calculated per group

$$
B_g(t)=\max_i\ \max_{(u,v)\in\{(p_{gi},q_{gi}),(q_{gi},p_{gi})\}}
       \sum_y[(1-t)u_y-(1+t)v_y]_+ .
$$

**Theorem.** Note $B=\sum_gw_g B_g$. In all permissible ordinary mechanisms, reading out, and exceptions assigned.

$$
F_{\min}(t)=[B(t)-\eta(1-t)]_+ .
$$

There exists a finite hidden model **Same as the original.** such that all $0\le t\le1$ take the same value. At the same time, minimize the integral $\int\phi(s)d\lambda$ of each non-convex function $\phi$. If the given is a fixed exception ratio per group, the corresponding result is first taken as the positive part and then summed.

Three direct applications are as follows. total variation with $\phi(s)=s$, the label mutual information with $1-H_2((1+s)/2)$, relative entropy with $2s\operatorname{artanh}s$. The last formula is derived symmetrically with respect to $P=(1+S)M,Q=(1-S)M$ and $S$, and is allowed to diverge when there is unilateral exclusive support. Convex functions are characterized by non-negative weighted $(s-t)_+$, linear terms, and constants, and thus the simultaneous minimality also applies to the extended real number limit.

## 3 Proof

### First, solve a system of equations when no exceptions occur.

Remove the subscript $g$. The posterior prediction after reading $i$ is $s_y=(p_y-q_y)/(p_y+q_y)$, with probability $m_y=(p_y+q_y)/2$, and $m_y=0$ is ignored. The model must have $s_y=\mathbb E[S|Y=y]$. $(x-t)_+$ Condition Jensen Disparities, then symmetry

$$
F_\lambda(t)=2\mathbb E(S-t)_+
 \ \ge\ 2\sum_y m_y(s_y-t)_+
 \ =\ \sum_y[(1-t)p_y-(1+t)q_y]_+ .
$$

In like manner to $-S$. $B_g$ is a common lower bound.

Conversely, $B_g$ is finite, convex in segments, non-increasing, and zero at 1. For $t\ge0$, a sum only activates $p_y>q_y$ 's letters, and the local slope may be less than −1. However, $t=0$ has the same two directions, activates the pool to be refractioned, and the sum of two directions is absolute value and at most 2. The right derivative of the maximum is the larger of the two, hence $B'_g(0+)\ge-1$. All other positions are guaranteed by convexity. Thus, the unit mass of $|S|$ distribution can be restored in accordance with §2, and each positive amplitude is equally divided between the two symbols. Negative zero-mean constraint is satisfied, since for any $X$ and $\mathbb E(X+t)_+=t+\mathbb E(-X-t)_+$ with zero mean.

**Why must there be an output channel.** is a discrete, signed distribution denoted by $(s_j,\ell_j)$. The joint mass $\pi_{jy}\ge0$, with the sum per row equal to $\ell_j$, and the sum per column equal to $m_y$, and the first-order moment within each column equal to $m_y s_y$. If not feasible, limited linear programming separation is given $\alpha_j+\beta_y+\gamma_y s_j\ge0$ and
$\sum\ell_j\alpha_j+\sum_y m_y(\beta_y+\gamma_y s_y)<0$.
The convex function $f(s)=\max_y(-\beta_y-\gamma_y s)$ has an average value at the source that is not less than the output average, as it is the sum of a linear function and a non-negative convex function. $\alpha_j\ge f(s_j)$, $\beta_y+\gamma_y s_y\ge-f(s_y)$, Paradox. $K(y|s_j)=\pi_{jy}/\ell_j$ is obtained by using $P_j=(1+s_j)\ell_j,Q_j=(1-s_j)\ell_j$. Each pronunciation can be constructed in this manner, with the source distribution remaining constant, and the inversion swapping the two symbols. The result is valid without exception.

This is a special case of the Blackwell comparison and the least common upper bound in binary statistical experiments, see [Bertschinger and Rauh, §4, and the proposition 16.](https://arxiv.org/pdf/1401.3146). The addition of the involution condition here incorporates all readings after the label exchange into a common upper bound.

### Step two. Fixed group exception rate.

Only one reading is considered, with the total mass of $e$ removed from the two non-negative residuals, the unnormalized ordinary part is $p'\le p,q'\le q$. Any positive part and sum can decrease by at most $e(1-t)$, since reducing the subtrahend can only increase the positive part, and the maximum loss from the positive sign is its total amount. Thus, the lower bound is $[B_g(t)-e(1-t)]_+$.

If $e\ge\mathrm{TV}(p,q)$, then the total mass is proportionally preserved in the smaller of the two quantities **All thresholds simultaneously achieved.** and $1-e$. If $e<\mathrm{TV}$, remove the quality of $q=0$ from $p$ and then cut the maximum part of $p/q$ to the common ceiling $k\ge1$, then take $p'_y=\min(p_y,k q_y)$. If only a portion of the unique mass is removed, the rest remains unchanged. Subtract the highest portion of $q/p$ from $q$. The positions of the two-directional cuts do not coincide, and the cuts do not cause any reversal of any symbol.

For $\theta=(1+t)/(1-t)\ge1$, if the height is reduced by $k>\theta$, all the positive mass removed is subtracted from $p-\theta q>0$, resulting in an exact reduction of $e$. If $k\le\theta$, then all positive excesses are eliminated. Unique mass and endpoint $t=1$ take the limit directly. Return to $1-t$, and each positive part and expression is truncated according to the same rule. All readings are treated separately, and the remaining portion is divided by $1-e$ as per the first step. If $e=1$ is directly removed from the group. Likelihood ratio correction and robust hypothesis testing, as well as density interval theory, have direct precedents, as indicated in [Fauß and Zoubir](https://arxiv.org/abs/1510.04524) and [Checkout for steadyness](https://arxiv.org/abs/2105.09836).

### Third step: Allocate budget to all groups that share a common budget.

Take the square and summation, no less than summation and get the square. The key to ensuring that each threshold is set to the lower value is to use the same allocation for each group at the same partition point. Set

$$
b_g(t)=B_g(t)/(1-t),\quad
 b_g(1)=\lim_{t\uparrow1} b_g(t).
$$

$b_g$ is continuous and non-increasing on [0,1]. Since $B_g$ is a convex function, the slope of the secant at the endpoint is monotonically increasing, or can be seen directly by dividing the positive part by $1-t$. Command $b=\sum_gw_g b_g$.

* If $b(1)\le\eta\le b(0)$, select $t_0$ common to $b(t_0)=\eta$, assign $\eta_g=b_g(t_0)$ to each group. All residual quantities are non-negative in $t<t_0$ and non-positive in $t>t_0$, hence equal everywhere.
* If $\eta<b(1)$, then $b_g(1)$ is allocated in proportion to each group, so that all residuals remain non-negative.
* If $\eta>b(0)$, define each group $\eta_g=b_g(0)$, and distribute the excess budget according to the remaining capacity. All groups have an ordinary mechanism that does not contain directional information.

This proves that all threshold values and all convex information quantities share a single optimal allocation. If the initial constraint is "at most" $\eta$, the normal portion can be uniformly distributed into the exception, and the information cost does not increase in total when the original quantity is weighted.

### When can the hypothesis be tested and refuted?

If a specific physical subsystem is assumed to be the sole source of all measured outcomes, and has been restricted in its symmetry-conditional posterior distribution through independent experimental constraints, then any $t$ occurrence occurs.

$$
F_{\rm source}(t)<[B(t)-\eta(1-t)]_+
$$

The pathway model may be excluded provided that the source quantity is normalized by the ordinary part mass and the error interval does not intersect. Conversely, each threshold of the overall system is satisfied, indicating no violation of this lower bound. If the sources are fixed in groups, the relationship within each group should be verified, as well as the dynamic realizability, quantum measurement compatibility, and device constraints. Allow an abstract random channel to be more permissive than a given physical path.

## 4 Digital Verification and Boundary Claim

[Rational numbers are realized.](envelope.py) retains the exact values of all points, measures, budgets, and truncation heights when the input is rational. Entropy and relative entropy finally become floating-point numbers. [Another calculation.](challenge.py) evaluates 90 random input and 11 boundary inputs that are completely coinciding, mutually exclusive, or partially overlapping, under 5 conditions. linear programming Considers the hidden mass of each group, the combined mass of each reading and output as unknown, binding the normal mass of the output of both positive and negative groups to no greater than quantitative, and requires only that the normal mass weight of all groups be equal to $1-\eta$. No budget allocation or trimming rules were input to the planner. The grid includes both the candidate support points and additional points, making it a means for evaluating the independent finite feasibility and optimality of the given structure; it cannot be used as a standalone proof of the global lower bound. The calculation of relative entropy must be carried out by omitting the points of complete unilateral support, and the cases of these points are recorded as having no finite solution.

[505 comparison item](results/linear_program.csv) in 39 The item belongs to the above relative entropy No limited border situation. The maximum absolute difference of the finite solution is approximately $2.02\times10^{-14}$. For each pronunciation in each group, first perform smoothing, then restore the rational numbers, and proceed with the rational points in order. Run python challenge.py and python video.py.

**Possible contributions and limitations.** binary experiment comparison, convex order, symmetric entropy bound, and robust detection have matured theoretical frameworks. The candidate increment is to place the minimum inverse experiment of the multi-readable method, the quality of the common exceptions per group and the cross-group budget on the same arithmetical line, giving the construction that simultaneously reaches the boundary and applying it to a reviewable limited-direction record. These formulas have not been excluded from appearing in other terms. Any new common mechanism that only reiterates the mathematical relationship lacks proof of its greater explanatory power compared to the classical random reading.
