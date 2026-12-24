# Batch size and resolution

**Technical Paper H.3: Mathematical Appendix - Finite Extensibility and Response Error of the Symbolic Binomial Distribution**

Use $N,k,a,d_{N,k}$ from [Randomly selected experimental data](reverse-dynamics.md). The purpose is to distinguish between two issues. Which counter-directional explanations remain valid under precise data? At the point of exact equivalence failure, what is the minimum distance that the closest countermodel can reduce? All of the following are derived from finite model calculations or explicitly defined sequence limits.

## One. Precise feasibility

$\mu_{N,a}$ is the binomial distribution for $N,(1+a)/2$, for writing $\mathcal L_{N,a}=2\mu_{N,0}-\mu_{N,a}$. This is a signed measure of total mass one. (20) requires a true probability distribution over $0,\ldots,N$, identical to the expectation on all polynomials with degree not exceeding $k$. The factorial moment polynomials form a basis. Decree

$$
R_{N,k}(a)=
\max_{\substack{f\ne0,\ \deg f\le k\\ f(0),\ldots,f(N)\ge0}}
\frac{\mathbb E_{\mu_{N,a}} f}{\mathbb E_{\mu_{N,0}} f}.
\tag{23}
$$

The condition is equivalent to $R_{N,k}(a)\le2$. A direction is given by non-negativity, and the other direction separates the target vector from the convex hull of a finite set of matrix vectors. Normalize the denominator to 1, the coefficient set is compact, since each point's function value is bounded, and any $k+1$ points determine the polynomial. Independently flipping each bit with a fixed probability can reduce any bias $a$ to $a'\in[0,a]$, while maintaining fairness and non-negativity. The operator is closed in the space of symmetric polynomials of degree $\le k$ and can be observed by multiplying each order of different index products by $(a'/a)^j$. So the (23) with $a$ is set to $[0,a_*(N,k)]$ and the endpoint is closed.

**Known as a discrete evidence.** has $k$ distinct integer zeros. Fewer than $k$ particles can be subjected to retained zero-point and normalized non-zero direction perturbations, violating the extremal condition. In reverse, $k$ normalized zero-point polynomial is uniquely determined. The feasible shape is proportional to a constant with a proportional difference.

$$
f(x)=x^b(N-x)^c g(x)g(x-1),\qquad
b,c\in\{0,1\},\quad 2m+b+c=k,\quad \deg g=m .
\tag{24}
$$

Because of the simple root variable, there must be even numbers of internal zero segments, with an additional end root left in the endpoint, which is divided into adjacent groups. $g$ is the left root of each pair. The pole criterion is given in [Liggett, Steif, and Tóth, Theorem 1.16, and Section 4](https://arxiv.org/pdf/math/0512191), and the discrete rectangular work is given in [Infusino et al.](https://arxiv.org/abs/1504.02989). Another representative issue with the use of two rights and adjacent roots is the maximum probability of [Peled, Yadin and Yehudayoff](https://arxiv.org/abs/0801.0059) studying a limited independence full-fledged event. The ratio of two binomial expectations is compared, with different objective functions.

**Two endpoint checks.** If $k=N$, all probabilities are determined, the most stringent constraint comes from positive definite events, $a_*=2^{1/N}-1$. If $k=2$, the positive mean value calculated by first and second order moments is $N(1-a)/2$, and the variance is $N[1-(2N-1)a^2]/4$. The decimal part of this mean is denoted as $r$. The minimum variance with equal mean is achieved by adjacent points $r(1-r)$, and the maximum variance is achieved by mixing $0,N$, not exceeding this maximum value. Two distributions, when mixed, yield all the intermediate values. The exact number required is therefore

$$
N[1-(2N-1)a^2]\ge4r(1-r).
\tag{25}
$$

If only $k=1$ is allowed, then the batch can be independently adjusted to $-a$, without constraints.

## II. Critical Value Law

**Theorem H8.** An upper triangular shift matrix with $D_m$ indicates a column $0,\ldots,m$, with $(i,i+1)$ position only as $\sqrt{i+1}$. For each $m\ge1$, $c_m>0$ is defined as follows.

$$
\|\exp(c_m D_m)\|_2^2=2 ,
$$

The norm is equal to the largest singular value. then

$$
\begin{aligned}
\sqrt N\,a_*(N,k)&\longrightarrow c_{\lfloor k/2\rfloor},
&& k\ge2\text{ fixed},\\
a_*(N,k)\sqrt{k(2N-k)}&\longrightarrow\log 2,
&& k\to\infty,\quad k\le N .
\end{aligned}\tag{26}
$$

The second line does not assume a limit for $k/N$. First line: $c_1=1/\sqrt2$, $c_2\simeq0.4028370$, $c_3\simeq0.2980048$, $c_4\simeq0.2432046$. When the matrix is positive definite, its transpose multiplied by itself has all elements positive, and the elements strictly increase with the parameter. The largest eigenvalue strictly increases and becomes unbounded in the end. Increasing the truncation order corresponds to including the original main block and adding positive coupling, hence $c_m$ is strictly decreasing.

### 2.1 Biasing and step-leveling

In the space of $n$ independent symbols $Z_i=\pm1$, the positive numbers are $X$. The standardized symbol under the mean $a$ is $(Z_i-a)/\sqrt{1-a^2}$. The sum of the products of $j$ different standardized symbols divided by $\sqrt{\binom nj}$ is denoted as $e_j^{(a)}(X)$. The orthogonality of the product leads to normalized orthogonal polynomials. Let $0\le j\le m$ be the polynomial expressed as a fair coefficient vector $v$, and let $Tv$ be the polynomial expressed as an unfair coefficient vector.

$$
\begin{aligned}
T&=\operatorname{diag}((1-a^2)^{i/2})\exp(a M),\\
M_{i,i+1}&=\sqrt{(i+1)(n-i)} .
\end{aligned}\tag{27}
$$

The convention that all other matrix elements are zero applies only to $M$. The coefficients from the $j$ column to the $i$ row are expanded in sequence, $Z_i=a+\sqrt{1-a^2}\,Z_i'$.
$(1-a^2)^{i/2}a^{j-i}\binom{n-i}{j-i}\sqrt{\binom ni/\binom nj}$ equals (27). Specifically, let $m=\lfloor k/2\rfloor,n=N$ denote the experiment, and let $f=g^2$ denote the trial.

$$
R_{N,k}(a)\ge\|T\|_2^2.
\tag{28}
$$

To control the equation (24), remove the endpoint factors. The ratio of the bias to the fair expectation is increased by a factor of $(1+a)^b(1-a)^c$, the effective length is modified to $n=N-b-c$, and the variables are reduced by $b$. The translated passage is: "The translated $g$ is still denoted as $g$." Compute $g(X-1)$ in the biased norm basis. Decree

$$
B_{i,i+1}=\sqrt{\frac{i+1}{n-i}},\qquad
s=\sqrt{\frac{1-a}{1+a}},\quad r=1/s .
$$

Generative $\sum_j\sqrt{\binom nj} e_j^{(a)}(X)z^j=(1+sz)^X(1-rz)^{n-X}$ is multiplied by $(1-rz)/(1+sz)$ after subtracting $X$. So the shift in coefficient space is $S_a=(I-rB)(I+sB)^{-1}$. Using its symmetric part $W_a$

$$
\begin{aligned}
W_a&=(I+sB)^{-T}
\left[I+\tfrac{s-r}{2}(B+B^T)-B^TB\right]\,(I+sB)^{-1},\\
\mathbb E_{\mu_{n,a}}g(X)g(X-1)&=v^T T^T W_a T v .
\end{aligned}\tag{29}
$$

A generative method with a stepwise generation has been clearly exemplified, see [Osmonaj, 2026 preprint, proof of 9 page lemma 6.1](https://doi.org/10.5281/zenodo.25167832) and [Chen, preprint §9.1](https://hexagonmath.org/pdf/2612.04923v1#page=18). Here, we compare the quadratic forms under two different biases, with the truncation series growing in proportion to the total length.

$\|B\|<1$ when $m\le n/2$. Let $C=(I-B^TB)^{1/2}(I+B)^{-1}$, then $W_0=C^TC$ is positive definite. After (24) has exhausted all its possibilities, $v$ can be relaxed to any non-zero vector to obtain an upper bound.

$$
R_{N,k}(a)\le
\max_{b,c}(1+a)^b(1-a)^c
\lambda_{\max}(C^{-T}T^T W_a T C^{-1}).
\tag{30}
$$

Each $(b,c)$ is used in accordance with its corresponding $n,m$. Liberalization is only for upper-class use. $g(X)g(X-1)$ is not necessarily non-negative on the integer grid.

### 2.2: Fixed joint scale

Command $a=t/\sqrt N$. For each fixed size of matrix (28) and (30), $B\to0$, $C,W_a\to I$, and $T\to\exp(tD_m)$. The maximum allowable $m$ is $\lfloor k/2\rfloor$, and the smaller matrix corresponds to the main block. Thus, there is a common limit between the two worlds. By strict monotonicity and the squeeze theorem, the first line is (26).

### 2.3 's combined scale of growth

Order $a=t/\sqrt{k(2N-k)}$, $t>0$ to be fixed. A subsequence having a limit in any subsequence of $k/N$. For all allowable endpoint selections, $m\to\infty$.

$$
a\|M\|=a\sqrt{m(n-m+1)}\longrightarrow t/2,\qquad
ma^2\longrightarrow0 .
$$

Thus, the diagonal elements of (27) converge to the identity, and $\|\exp(aM)\|\le e^{a\|M\|}$. Let the unit vectors be equal in magnitude and positive in the last $\lfloor\sqrt m\rfloor$ positions, and zero elsewhere. For any fixed integer $j$, it tends to move with $(aM)^j$ itself inner product $(t/2)^j$ as the percentage of the lost endpoint is zero and the ratio of all transfer rights to maximum power within the window is consistent 1. First, truncate the exponential series at a fixed order, and then use the non-negativity to increase the truncated order, leading to the lower bound of (28) approaching $e^t$.

If $k/N\to1$, then the maximum value of the binomial likelihood is $(1+a)^N\to e^t$, which directly gives the matching upper bound. Other subsequences have $m/n\le1/2-\delta$, and $\delta>0$ eventually becomes true. At this time, $\|B\|$ is consistent with 1, $\|C\|,\|C^{-1}\|$ is bounded and consistent, and equation (29) provides $W_a-W_0=O(a)$. Control the effect of $C$ on the weighted shift, as a fixed condition number would lose the constant term in front.

Write $D=(I-B^TB)^{1/2}$, $D_{ii}=\sqrt{1-i/(n-i+1)}$, the difference between adjacent terms is $O_\delta(1/n)$, therefore $\|[M,D]\|=O_\delta(1)$. $[M,B]$ Only the second diagonal is likely to be non-zero, its elements absolute value
$\sqrt{(i+1)(i+2)/[(n-i)(n-i-1)]}$ is bounded and uniformly continuous. Using the commutation relation for the inverse matrix, we obtain $\|[M,C]\|=O_\delta(1)$. And...

$$
\|CT C^{-1}\|\le(1+o(1))
\exp\{a\|M\|+O_\delta(a)\}\le e^{t/2}+o(1).
$$

In equation (30), replacing $W_a$ with $W_0$ only affects $o(1)$, and the endpoint factors tend toward 1. The upper bound is also $e^t+o(1)$. All subsequential limits are equal; compare the value of $t$ with that of $\log2$, and obtain the expression (26) on the second line. Proof.

### 2.4 's critical point cannot be considered only as the main term.

When $k=2$ is true, $a=1/\sqrt{2N}$ is taken, and the left side of (25) is $1/2$. For example, $N=2m^2$, average $m^2-m/2$. $m$ is feasible when even, and not feasible when odd. Therefore, the equality of the middle term does not determine the judgment of the finite model. The following applies the precision law only between two adjacent critical points.

## Three, after the exact equivalent disappearance, still needs how much higher precision?

The order $\gamma_t$ is the mean $t$, the difference 1 normal distribution, $\mathcal L_t=2\gamma_0-\gamma_t$, the writing $\mathcal L_t(f)$ indicates a score of polynomial. Fix $t>0$, let $a=t/\sqrt N$. Let $c_0=\infty$, and let $r$ satisfy $c_r<t<c_{r-1}$. Definitions

$$
\Delta_r(t)=-\min_{g\,\text{first one},\ \deg g=r}\mathcal L_t(g^2),\qquad
B_j=\tfrac12\,\mathbb E_{\rm fair}|Z_1+\cdots+Z_j| .
$$

$B_j$ is one half of the absolute value average of an independent and fair symbol, and is used in conjunction with the shift matrix from the previous section.

If $k$ is fixed, then $\Delta_r(t)>0$ holds, and **Theorem H9: Worst resolution.** is fixed.

$$
\begin{aligned}
k<2r&:\qquad d_{N,k}(a)=0\quad\text{eventually},\\
k\ge2r&:\qquad d_{N,k}(a)=\Theta_{k,t}(N^{-r}),\\
k=2r&:\qquad
\lim_{N\to\infty} N^r d_{N,2r}(a)= B_{2r}\Delta_r(t).
\end{aligned}\tag{31}
$$

The conclusion of $k<2r$ is derived from equation (26) and the individual case. The definition of $\Delta_r$ is strictly positive, as the matrix obtained by substituting the polynomial variable from $x$ to $x+t$ in the Hermite normative polynomial basis is $\exp(tD_r)$, which can be derived from the generating function $\exp(xz-z^2/2)$. Therefore, $\mathcal L_t(g^2)$ is strictly positive definite up to order $r-1$, and has a negative direction up to order $r$. This direction must have a non-zero leading term. The leading term is strictly convex and finite-dimensional in the normalized form.

### 3.1 can determine which rectangles are present.

$\eta_j$ randomly samples $Z$ multiplied expectations for $j$ different units for reverse models, $e_j=\eta_j+a^j$. Write $Y=(2X_N-N)/\sqrt N$. When $X_N$ is given, the average of all $j$ different product symbols multiplied by $N^{j/2}$ is denoted as $F_j(Y)$. Yes.
$F_0=1,F_1=Y$, and

$$
Y F_j=(1-j/N) F_{j+1}+jF_{j-1}.
\tag{32}
$$

This is to distinguish whether the index is included when the general symbol is multiplied into the average product. For signed target $\mathcal L_{N,a}$, $\mathbb E F_j=-t^j$ ($j\ge1$). Further $N^{j/2}e_j$ to the reverse model. Therefore, the target for any fixed sub polynomial is expected to move to $\mathcal L_t$ by coefficient, without any need to assume the normal state of the tail. The coefficient of $Y^j$ is $\prod_{i=0}^{j-1}(1-i/N)\to1$ before $F_j$, and the other low-order coefficients are bounded.

If the maximum difference between all the readings of the reverse model and the forward model is $d'$, then

$$
d'\ge B_j |e_j|\qquad (1\le j\le k).
\tag{33}
$$

To verify, group the input $j$ by parity, randomly permute the results into the upper half and lower half of the total output symbols, and, if necessary, distribute the zero values evenly. Then reverse the allocation of the two halves. The mean number of symbols in the two groups of outputs is denoted as $\pm2B_j$. In the difference between the opposite and the opposite, the input energy item is removed when comparing the two distributions. The difference between the two averages is $2B_j|e_j|$, and therefore at least one of the expressions reaches (33). Operations other than permutations do not lower the upper bound.

In reverse, take a diagonal, commutative preparation. If the previous $k-1$ step $e_j$ is zero, $k$ bits enter the sum of the probability of two models minus a two-fold equitable distribution, just $2^{-k}e_k\prod_i Z_i$, which is the result of a direct expansion of the binary instruction function. $k\ge2$ contributes zero to the total input energy. For any output unitary, the maximum absolute response difference $B_k|e_k|$ is achieved in the equation (33).

### 3.2 Bottom

Consider any sequence of readings that achieves the $O(N^{-r})$ difference, and if such a sequence does not exist, the lower bound is automatically satisfied. From equation (33), $j\le2r$, and $e_j=O(N^{-r})$. The first polynomial achieving $-\Delta_r(t)$ is $g$, and the square expectation of the opposite is calculated by (32).

$$
0\le\mathbb E_{\rm reverse} g(Y)^2
=-\Delta_r(t)+N^r e_{2r}+o(1).
$$

The correction terms below $2r$ are eliminated due to $N^{j/2-r}\to0$. $\liminf N^r d_{N,k}\ge B_{2r}\Delta_r(t)$ therefore. This argument remains valid for the preparation of quantum coherence, as only diagonal distributions are used in the permutation gates.

### 3.3 -matching structure

Allows $\epsilon>0$. $2r-1$ step $e_j=0$ before being requested and specifying $e_{2r}=(\Delta_r(t)+\epsilon)N^{-r}$. From equation (32), these requirements are equivalent to the first $2r$ moments of $Y$. The limit is given only to the highest moment in the linear functional $\mathcal L_t$ by an amount $\Delta_r(t)+\epsilon$. By minimization, the square of any real polynomial of degree at most $r$, which is non-zero, is strictly positive in the limit. The real one polynomial of each full-scale axis is two sum of squares of real polynomial, which is sufficient to decomposition the conjugate root and retrieve the polynomial from the occasional hard root. Thus, the functional space of extreme function is strictly positive on all non-zero, real-axis non-negative polynomials of degree at most $2r$.

These grids can ultimately be realized by some fixed bounded interval containing $Y$. Otherwise, take an increasing interval $[-L,L]$ and a sufficiently large counterexample $N_L$, so that the grid becomes increasingly dense in each fixed subinterval. There exist at most $2r$ polynomials with a unit-norm coefficient vector, separated by a finite convex hull, which are non-negative on all grid points in the corresponding interval, yet take negative values on the target matrix. Take a convergent subsequence, the limit polynomial is non-zero and non-negative on the real axis, and the functional evaluated at the limit is not greater than zero, leading to a contradiction.

Place the true probability mass on these grid points and uniformly distribute them under the given total. If $k=2r$, the upper bound is obtained from the equality in equation (33), and let $\epsilon\downarrow0$. If $k>2r$ is fixed, due to the bounded support and the sum (32), there is a higher-order $\eta_j=O(N^{-j/2})$. The probability of each $k$ binary string is expressed as a linear combination of all subset symbol products, with the deviation from the signed target being at most $O_{k,t}(N^{-r})$. The normalization energy change of the door is bounded, hence the same-order upper bound holds. Proof.

### 3.4: Finite parameters and independent verifiable distance

Each line uses a different bias $a=t/\sqrt N$, and this cannot be used as evidence for the proposition that "the more the control, the worse the result." At the same $N,a$, the greater the allowable control, the smaller the distance of equation (22).

| $k$ | $t$ | $B_k\Delta_{k/2}$ |$N=10^4$ at $N^{k/2}d_{N,k}$ 's external surface.|
|---:|---:|---:|---:|
| 2 | 1 | $1/2$ | [0.49019, 0.50001] |
| 4 | $1/2$ | $27/16$ | [1.60426, 1.68778] |
| 6 | $1/3$ | $22585/5616$ | [3.77423, 4.02228] |
| 8 | $1/4$ | $955325245/227217408$ | [3.95643, 4.19689] |

The lower bound in the table is given by the first minimum of finite $N$. Express the square as $\sum_j b_j F_j$, let the target expectation be $-q<0$, and the expression (33) is given.

$$
d_{N,k}\ge\frac{q}{\sum_{j=1}^k |b_j|N^{j/2}/B_j}.
$$

The upper bound uses integer pairs of real roots of adjacent polynomial factors as candidate supports, directly solving for mass, and sequentially verifying non-negativity and probability for each type of string. The approximation is used only for finding support. Without assuming these points are valid, the program will terminate when it encounters an invalid situation. [Distance, distribution, and first-order coefficient are precisely recorded.](results/precision.csv).

## IV. The Validity Range of the Conclusion

These critical values are specifically designed for uniform sampling in the same-energy-gap models, with given positive independent predictions, allowing arbitrary reverse correlations, and retaining the difference between the initial and final average energies. They did not provide the distribution of the measurement noise, and they did not estimate the resources required for preparing $N$ units. Variation, sequential reading, non-uniform addressing, same batch of continuous measurements, or mutual interactions may all potentially alter the problem. If the conclusion is applied to real equipment, the independence of the sample, the sampling mechanism, the calibration of the gates, the energy measurement, and its uncertainty must be verified item by item.

[Back to the specific experiment.](reverse-dynamics.md) · [Recalculation, literature, and priority right boundary](replication.md)
