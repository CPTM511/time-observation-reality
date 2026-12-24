# From changes in temperature to observable geometry

[Microscopic verification](entropy-table.md) 's mathematical appendix. The first two sections are applicable to response curves with scaling control. Sections III to V are limited to non- interaction models that can be added to each of the one-dimensional conformal thermal response models. Numerical work was implemented in one-dimensional single and double mode only. Higher-dimensional generalization and arbitrary finite channel parts are conditional proofs.

## 1: How to verify a single length assumption through data.

$s=\ln(T/T_*)$ controls the temperature, and $q$ represents the spatial coordinates of all endpoints. Let $Y(s,q)$ be twice continuously differentiable, and $Y_s\ne0$. Definition One Formulation

$$
\omega_i=\frac{\partial_{q_i}Y}{\partial_sY}.
$$

In any small open neighborhood, **The necessary and sufficient condition for the existence of $Y=\Phi(TX(q))$ and $X>0$ is that all $\omega_i$ are independent of $s$.**. Necessity arises from differentiation. Sufficiency is as follows. From $Y_i=\omega_i Y_s$, we have $Y_{is}=\omega_iY_{ss}$; by swapping $i,j$ with the partial derivative, we obtain $\partial_i\omega_j=\partial_j\omega_i$. Local potential function $\phi$ makes $\omega=d\phi$. In the coordinate system $u=s+\phi(q)$, the spatial partial derivatives are zero at a fixed $u$, and thus $Y=F(u)$. Take $X=e^\phi$ and include the constant into $\Phi$. On the connected domain, two $X$ s can differ by a global multiple. The global existence requires a closed integral of zero, and the same $u$ values are taken in all branches of $Y$.

For one-dimensional ordered regions, the variables $X(a,c)=X(a,b)+X(b,c)$ and positivity should be verified. The starting point may be taken as $X(a,b)=x(b)-x(a)$. If $x'>0$, take $N=1/x'$. As a result

$$
-\frac{2}{\omega_a}=2N(a)X,\qquad \frac{2}{\omega_b}=2N(b)X.
$$

Absolute $N$ and $X$ are each subject to their own normative freedom, and their product is not present. Only if this $N$ determines the clock and the spread will the two numbers be the real round trip time. No matter how precise the data fitting is, a single scale function can be provided by other mechanisms. For example, the dimensionless variable $T^p d$ does not satisfy the one-dimensional additivity for the defined length $X=d^{1/p}$. This requires independent verification.

Take $z=\pi TX,\ f(z)=\ln(\sinh z/z)$, $h(z)=zf'(z)=z\coth z-1$, $\gamma=c/3$ according to the script. The difference between the ground state and the thermal state is $Y=\gamma f(z)$.

1. If $\gamma$ is known, $f$ is strictly increasing on the positive axis, and thus $z$ is obtained, leading to $\tau_a=2\gamma h(z)/|Y_a|$. No change in thermal temperature.
2. If $\gamma$ is unknown, but $2T$ can be measured, then $Y_a(2T)/Y_a(T)=h(2z)/h(z)$ strictly decreases with $z$ from 4 to 2. Monotonicity is derived from the strict monotonic decrease of [The previous theorem 2](../d-spacetime/entanglement-clock.md) in $d\ln h/d\ln z$. Reversed, $\gamma=Y/f(z)$.
3. If $f$ is unknown, $\partial_sY$ can be used instead of $\gamma h(z)$. Change the ground state to the thermal state that is simultaneously scaled by the fixed temperature ratio. If only the cryogenic $h(z)\simeq2f(z)$ is used, get $\tau_a\simeq4Y/|Y_a|$. It requires that the entire segment has $z\ll1$, and that the microscopically large bandwidth is greater than the temperature.

The error is constrained by a small denominator. If the relative error of $Y_s,Y_a$ is at most $\eta_s,\eta_a<1$, then the relative error of the timing is at most $(\eta_s+\eta_a)/(1-\eta_a)$. The measured entropy error must first undergo two subtractions and a finite difference conversion. The unknown endpoint terms may not vanish as the temperature changes.

## 2 is extended to more movable directions.

In static, non-interacting metric.

$$
ds^2=-N(q)^2 dt^2+g_{ij}(q)dq^i dq^j
$$

, command $h_{ij}=g_{ij}/N^2$. If a non-diffusive mode indeed follows the shortest path in this optical geometric configuration, $X(a,b)=\operatorname{dist}_h(a,b)$. Region with no cut vertices and only one light. The endpoint of the optical arc, in the first order variation.
$h^{ij}X_{a_i}X_{a_j}=1$. Because of $h^{ij}=N^2g^{ij}$, so

$$
\boxed{\displaystyle
 \tau_{aba}=2N(a)X=\frac{2|\partial_sY|}
 {\sqrt{g^{ij}(a)\,\partial_{a_i}Y\,\partial_{a_j}Y}} .}
$$

$g$ must be given by an independent intrinsic scale. Multiple-path, non-orthogonal signal patterns, time variation, and non-reversible propagation will render this equation invalid.

If the inherent space ruler is unknown, it can be obtained from an $\omega$ integral in a continuous $X$ and spreads along the diagonal square

$$
X(a,b)^2=h_{ij}(a)(b-a)^i(b-a)^j+O(\|b-a\|^3).
$$

Therefore, $-\tfrac12\partial_{a_i}\partial_{b_j}X^2|_{a=b}$ provides the optical metric with a positive coefficient. The degenerate ratio of $Y_s=0$ at the diagonal must be determined after restoring $X$ in the non-overlapping neighborhood, followed by smooth extension. This is necessary local recovery. Further, the distance in the metric should be equal to the recovered $X$ in the non-local region. If only parameter $u\mapsto q(u)$ can be controlled, the matrix is the return of the Jacobian $J^\top hJ$ with rank $\operatorname{rank}J$. It only recognizes movable independent directions and cannot exclude dimensions that have not been coupled in.

This equation does not prove that the entropy of a higher-dimensional region obeys a single distance scaling. In the higher-dimensional region, there are typically shapes, boundaries, and additional scales, requiring the identification of truly satisfying double-point or region observations. [Optical metric and null geodesic](https://arxiv.org/pdf/0809.1571#page=3) and [The metric tensor is recovered with a limit of square law in distance.](https://arxiv.org/pdf/2111.12724#page=3) are known geometric facts; this study attempts to integrate them with integrability across temperatures, material clocks, and independent propagation forecasts.

## 3 Why do various modes appear to be the same in time?

Suppose the contributions of independent modes add,

$$
Y(T,a,b)=\sum_{p=1}^n\gamma_p f(\pi T X_p),\quad \gamma_p>0.
$$

Each $X_p=\int_a^b N_p^{-1}\,dl$ Command $\tau_{pa}=2N_p(a) X_p$. then

$$
-\frac{Y_a}{2Y_s}=\sum_p\frac{w_p}{\tau_{pa}},\qquad
 w_p=\frac{\gamma_p h(\pi T X_p)}{\sum_j\gamma_j h(\pi T X_j)} .
$$

The total is reversed in a single mode, yielding a weighted harmonic average of local round-trip times. When two $X$ are different, the weight ratio follows a strict monotonic relation with temperature. The proof is identical to that in the preceding section. If the apparent time differs between the two local round-trip times, then the apparent time will vary with temperature. Temperature changes will expose a portion of the mixed mechanism.

There are two unresolved ambiguities. The optical length is exactly the same on the selected interval, and the weight ratio is fixed. II. $N_2(l)=\lambda N_1(l)$, the optical length decreases in proportion, and the local clock rates up in proportion; the two round-trip times are completely identical. Comparing two signals simultaneously on the same reference clock eliminates the second form of ambiguity. If the clock itself has no independent calibration, whether its frequency should be adjusted according to $\lambda$ remains an unresolved assumption.

## 4 The three-temperature formulae of two equal-weight patterns and the misclassification condition

Let $\gamma$ be the same for both. Allow unknown single-point or interval constants, but require that these constants remain unchanged during a temperature change. Command $z_i=\pi T X_i$,

$$
A=\frac{S(2T)-S(T)}{\gamma},\qquad B=\frac{S(4T)-S(2T)}{\gamma}.
$$

By $f(2z)-f(z)=\ln\cosh z$ and the hyperbolic double-angle formula,

$$
e^A=\cosh z_1\cosh z_2,\qquad
 e^B=\cosh(2z_1)\cosh(2z_2).
$$

Let $p_i=\operatorname{sech}^2 z_i$, which are two terms with relatively stable numerical values.

$$
p_1p_2=e^{-2A},\qquad p_1+p_2=(4+e^{-2A}-e^{B-2A})/2
$$

Solve the quadratic equation. The value must be positive and less than one. The discriminant being negative indicates incompatibility between the observed data and the precise model, and should be addressed by verifying the truncation and error terms. When two curves coincide, they cannot be separated by a first-order change. If strictly different, differentiate $a,b$ separately.

$$
\begin{pmatrix}
 \tanh z_1&\tanh z_2\\2\tanh(2z_1)&2\tanh(2z_2)
 \end{pmatrix}
 \binom{\partial_l z_1}{\partial_l z_2}
 =\binom{\partial_l A}{\partial_l B}.
$$

The second row divided by the corresponding element in the first row is $4/(1+\tanh^2 z_i)$, strictly monotonic, so the matrix is invertible. The two times of recovery are $2 z_p/|\partial_l z_p|$. All calculations do not use absolute temperature. The endpoint derivative should satisfy left negative and right positive.

When **Pathological origin.** optical path length is close, $\cosh(z+d)\cosh(z-d)=\cosh^2 z+\sinh^2 d$ and the first-level split signal disappears, only two steps can see differences. High temperature or long-distance will cause both columns to tend toward $(1,2)^\top$, while low temperature or short intervals will cause both columns to move along $(1,4)^\top$. This explains why a single temperature window is often insufficient, but it would be incorrect to attribute specific grid point results entirely to a pathological condition. It also contains curvature, short-range, and differential deviations.

**Can the names of the different intervals be combined?**, in one dimension, if the disorder of two optical intervals is known, the mean must be added along an ordered path. Sets two optical coordinates for each location to $x_{1i},x_{2i}$, pick up $u_i=(x_{1i}-x_{2i})/2$. The absolute value of the range of an ordered array should equal $|u_i-u_j|$. Use the farthest two points as anchors to determine whether the object can be recovered on a straight line, thereby restoring $u_i$ to its original position and overall symmetry. After the mean is recombined, both must be strictly increasing. If velocities at different positions cross, treating the faster one as the first branch indefinitely would result in an incorrect model. Microscopic exclusion trials directly fit the positive increment for each individual trial, utilizing all unobstructed intervals for arrangement.

## 5 more mode mathematical upper limit

### Given the same pattern number and weights, finite forecast.

This is a complete construction under precise data, without minimizing the temperature setting, and without considering the exponential increase in sample numbers as a feasible trial. Given $n$ positive $z_i$, let $M=2^{n-1}$. Take a positive integer $m=1,\dots,M$, and measure the total entropy of $mT$ and $2mT$.

$$
P_m=\exp\{[S(2mT)-S(mT)]/\gamma\}
 =\prod_i\cosh(m z_i)
 =\frac1M\sum_{\epsilon_1=1,\,\epsilon_{i>1}=\pm1}
 \cosh\left(m\sum_i\epsilon_i z_i\right).
$$

The final form involves expanding the exponent and pairing the reciprocal terms. Note $u_\epsilon=\cosh(\sum_i\epsilon_i z_i)$. The polynomial $T_m$ satisfies $T_m(\cosh x)=\cosh(mx)$, with $2^{m-1}u^m$ being the leading term. From $P_1,\ldots,P_M$, the first $M$ of the first $u_\epsilon$ powers of the first $M$ terms can be derived by Newton's identities. So all real number $t$,

$$
\prod_i\cosh(t z_i)
 =M^{-1}\sum_\epsilon \cosh(t\,\operatorname{arcosh}u_\epsilon)
$$

Known. Take logarithms and start at zero, and the coefficients for every number of times are not zero. $\sum_i z_i^{2k}$ to $k=n$ is used again to determine all positive $z_i$ to the order using the Newton constant equation. Non-zero coefficients come from [Hyperbolic functions have an Euler product.](https://dlmf.nist.gov/4.36), and each term is a positive number with alternating signs. The same $z_i$ can be restored multiple times, but its individual endpoint slopes cannot be distinguished from this first-order response. The isolated single root can be tracked continuously in the neighborhood. This construction is valid only for the model itself; if the high temperature exits the conformal region, it may fail.

### The weight is unknown, the cooler method

Incorporate the temperature scale into $z_i$ using a common dimensionless scaling factor $t\to0$. Euler product

$$
f(tz)=\sum_{k\ge1}\frac{(-1)^{k+1}\zeta(2k)}{k\pi^{2k}}(tz)^{2k},
 \qquad |tz|<\pi .
$$

The low-temperature coefficient provides $m_k=\sum_i\gamma_i z_i^{2k}$. After merging nodes of the same length, if there are $r$ different positive nodes $y_i=z_i^2$, then

$$
H_{jk}=m_{j+k+1}=
 [V\,\operatorname{diag}(\gamma_i y_i)\,V^\top]_{jk},
 \quad V_{ji}=y_i^j,\quad j,k=0,\ldots,r-1 .
$$

$H$ positive definite. Use $m_1,\ldots,m_{2r}$ to solve $\sum_{j=0}^{r-1}a_jm_{j+k+1}=-m_{r+k+1}$, $k=0,\ldots,r-1$. The polynomial $p(y)=y^r+\sum a_j y^j$ is zero on all $y_i$, which is a result of the invertibility of the Vandermonde matrix. Solve the linear equations to obtain $\gamma_i$. When the number of nodes is unknown, the last term in the positive-weight model, after increasing the matrix to $r+1$, is $m_{2r+1}$. The detection of a near-zero singular value cannot be directly considered as an exact rank reduction. If the weight is fixed with the position, $\partial_a m_k/(2k)=\sum_i\gamma_i z_i^{2k-1}\partial_a z_i$, the slash is also removed from the root.

This implementation uses classical [Prony -type rectangular inversion](https://www-user.tu-chemnitz.de/~potts/paper/prony.pdf), and the new question is regarding which temperature responses provide these moments, and what timing constraints they can limit. At the same length, the total weight is generally observed. The number of patterns, the number of independent fields, and the spatial dimension of the physical world are all logically distinct from the number of subjects.
