# Q6 · Endpoint precision and weak coupling

Consider two particles. Require them to adjust the variance of each particle separately to the specified value, starting from independent thermal equilibrium. If the terminal remains strictly independent, then the minimal dissipation may not approach complete decoupling even if the coupling is made infinitely weak. If the end covariance is less than a fixed positive tolerance, then under the given conditions, the answer will approach a completely uncoupled value.

The difference arises from the need for a small quantity to be precisely counteracted. **The measurement of the instrument does not alter the equation. The variable is the extent to which the residual related issues are allowed to remain.** The nature of the optimal control problem. There is no need to assume mutation triggered by observation, nor to posit a causal relationship between consciousness and physical effects.

## 1 Theorem and Key Quantities

Using [Q5 Symbol and Equations](transient-correlations.md), $t\in[0,T]$, $0<Q<1$, initial state $I$, final diagonal element exactly $1-Q,1+Q$, and covariance $c(T)=C_{12}(T)$ satisfying $|c(T)|\le\epsilon$. The center remains stationary, with only two diagonal control points, $0\le k_i\le K$, and finite $K>1$. The initial and final equilibrium stiffnesses are available. Jump without immediately changing variational cloth. Let $E(r,\epsilon)$ denote the dimensionalless total entropy production of all feasible motions. If there is no feasible motion with infinite positive value. Initial phase of driving, final discussion of relaxation.

Command $s=t/T,\ A=\sqrt{1-Q},\ B=\sqrt{1+Q},\ d=2-A-B>0$,

$$
b_1(s)=1+(A-1)s,\qquad b_2(s)=1+(B-1)s,\qquad
 k_i^*(t)=b_i^{-2}-\dot b_i/b_i.
$$

Assume that the two $k_i^*$ are fully within the controlled range. In the absence of coupling, the standard deviation $b_i$ is the only optimal, and the cost $E_0=2d/T$. This is the time integral of the square of the rate of entropy production. Definitions

$$
p_*=(b_1^2+b_2^2)/2-1=-d\,s(1-s),\qquad
 W_*(s)=\frac{AB}{b_1b_2}
 \exp\!\left[-T(1-s)\left(\frac1{Ab_1}+\frac1{Bb_2}\right)\right],
\quad
 \chi=d\int_0^1 (2s-1)W_*(s)\,ds>0 .
$$

**Limitation of resolution at the end point.** couples to a column of zero and non-zero values, provided that $\epsilon/|r|\to\alpha\in[0,\infty]$.

* $\alpha\ge\chi$ $E(r,\epsilon)\to E_0$.
* $\alpha<\chi$ $\liminf E(r,\epsilon)>E_0$.

Specialy, when any tolerance is allowed and the coupling tends to zero, it returns to $E_0$. First, require exact independence, then let the coupling vanish, leaving a strict positive difference. To compare the two iterative limit points, the second limit can be expressed in the lower limit form, without assuming the continuous dependence of the optimal control on the parameters. $Q,T,K$ is fixed. If $Q$ approaches zero, the gap will decrease, see [Next article](resolution.md).

## 2 Proof

**Even with a small coupling, the integral condition still exists.** command $p=(C_{11}+C_{22})/2-1,\ g=c/r,\ a=(1-r^2)(k_1+k_2)$. By $\dot g=\dot p-a g$,

$$
g(T)=\int_0^T W(t)\dot p(t)\,dt=-\int_0^T W(t)a(t)p(t)\,dt,
 \qquad W(t)=\exp[-\int_t^T a(v)dv].
$$

It includes $p(0)=p(T)=0$. Substitute the standard deviation of the straight line and $r=0$ to obtain $W_*$ and $\chi$. Strictly positive sign comes from $p_*<0$ and $a_*>0$. For $r=0$ itself, $c$ is zero, and this condition cannot be used to divide by $r$.

**Any motion approaching the uncoupled minimum cost is characterized by the same residual.** Write $\sigma_i=\sqrt{C_{ii}}$, $\rho=c/(\sigma_1\sigma_2)$. Flow velocity $v=M(C^{-1}-K(t))X$, $\dot\sigma_i=\mathbb E[v_i X_i]/\sigma_i$. Let $\mathbb E[v^\top M^{-1}v]$ be the Euclidean norm, and perform an orthogonal projection on these two linear readings. Represents vector as $M e_i X_i/\sigma_i$, Gram as 1 and non-division as $r\rho$. So...

$$
\dot\Sigma\ge
 \dot{\boldsymbol\sigma}^{\top}
 \begin{pmatrix}1&r\rho\\r\rho&1\end{pmatrix}^{-1}
 \dot{\boldsymbol\sigma}
 \ge\frac{\|\dot{\boldsymbol\sigma}\|^2}{1+|r\rho|}.
$$

After integration, $\int\|\dot{\boldsymbol\sigma}\|^2=E_0+\int\|\dot{\boldsymbol\sigma}-\dot b\|^2$ is eliminated by the endpoints. Thus, the lower limit of $r\to0$ is at least $E_0$. If there is a subbar that tends to $E_0$, the standard deviation is straight below the first step to build the paradigm and the same paradigm. The diagonal equation.

$$
k_i=(1-\dot C_{ii}/2-r k_j c)/C_{ii},\qquad j\ne i,
$$

Converges in the square-integrable norm to $k_i^*$. Thus, $g(T)\to\chi$ excludes $\alpha<\chi$, and such a subsequence exists.

**Achievement and critical equality.**: Given two smooth, nearly parallel paths $v_i$, solve for $b_i^2$.

$$
\begin{pmatrix}v_1&r^2g\\r^2g&v_2\end{pmatrix}
 \binom{k_1}{k_2}=\binom{1-\dot v_1/2}{1-\dot v_2/2},\qquad
 \dot g=\dot p-(1-r^2)(k_1+k_2)g,\quad g(0)=0 .
$$

The ordinary differential equations are regular in the vicinity of $r=0$, and the solution is continuous and smooth, depending on $r^2$. Due to the strict margin of stiffness, the feasible $r$ is sufficiently small. By $v_i=b_i^2$, we obtain $c(T)=r\chi+O(r^3)$, and the cost approaches $E_0$. This proves $\alpha>\chi$.

To process $\alpha=\chi$, add two variations simultaneously $u h(t)$ and $h$ to the internal non-negative glucose. Let $a_*=k_1^*+k_2^*,\ F(t)=\int_0^t W_*\dot p_*\,dv$, where each function is evaluated at its actual time. The extension of $r=0$, yes

$$
\frac{d g(T)}{du}\bigg|_{0}=
 \int_0^T h\left[-W_*a_*+F\sum_i b_i^{-4}
                  -\tfrac12 W_*\dot p_*\sum_i b_i^{-2}\right]dt .
$$

This is the result of substituting $\delta a=-h\sum_i b_i^{-4}-\frac12(d/dt)(h\sum_i b_i^{-2})$ and performing a partial integration. The square brackets are $-2 W_*(0)<0$ at the starting point, so that the $g(T)$ can be drastically reduced when supported by internal small blocks close to the starting point. By the implicit function theorem, any modifications that approach zero can compensate for any excess that tends to zero. The cost continues to approach $E_0$.

## 3 is not be eliminated by a better controllable lower bound.

Note $R=|r|>0,\ l=(1-R)/(K(1+R)),\ U=1/(1-R)+2T$. For $H=M^{-1/2}CM^{-1/2}$, the equation is $\dot H=2I-PH-HP,\ P=M^{1/2}K(t)M^{1/2}$. Comparing the principal and characteristic values in the directions of minimum and maximum.

$$
I/[K(1+R)]\preceq H(t)\preceq (1/(1-R)+2t)I .
$$

Thus, $l\le C_{ii}\le U$, and by $g(t)=p(t)-\int_0^t e^{-\int_v^t a}a(v)p(v)dv$, we obtain.

$$
|r\rho|\le\gamma=\min\{R,2R^2\max(U-1,1-l)/l\}.
$$

The integral of $(\log\det C)'=2\operatorname{tr} H^{-1}-2(k_1+k_2)$ is obtained.

$$
S=\int_0^T(k_1+k_2)\,dt\ge S_0=\log(1+2(1-R)T)-\tfrac12\log(1-Q^2).
$$

The weight $W'=aW$ total mass is at least $w_0=1-\exp[-(1-R^2)S_0]$ and the height is not greater than $2K(1-R^2)$. Command $z=w_0/[2K(1-R^2)T]$. $0<z\le1$ when feasible. Under normalization weights, the mean of $s(1-s)$ is at least $z(3-z)/12$, since placing the maximum allowable density on each end of the length $z/2$ is most advantageous in minimizing the mean.

Note $\delta=\sup_t\|\boldsymbol\sigma-b\|$. There exists an $|p-p_*|\le\sqrt2\delta+\delta^2/2$ such that the norm of the entire line is less than or equal to $\sqrt2$. The terminal constraint thus provides.

$$
m_0=\left[d z(3-z)/12-\epsilon/(R w_0)\right]_+,\qquad
 \delta\ge\sqrt{2+2m_0}-\sqrt2.
$$

Use zero finite difference at both ends not to make Cauchy inequality on $[0,t]$ and $[t,T]$, get $\int\|\dot{\boldsymbol\sigma}-\dot b\|^2\ge4\delta^2/T$. Merge

$$
\boxed{\ E(r,\epsilon)\ \ge\
 \frac{E_0+4(\sqrt{2+2m_0}-\sqrt2)^2/T}{1+\gamma}\ } .
$$

This boundary is generally not tight. In the case of exact independence, it provides a computable strict positive difference at $R\to0^+$. Do not consider the right limit here as the lower bound for $r=0$.

## 4: The numerical value under the two acceptance requirements for the same target.

Let $Q=2/7,T=100/419,K=2.5$ be within the control range of [Q4](minimum-dissipation.md). Use 200 arithmetic to envelope the integral and the lower bound. The numerical values are rounded to the display precision.

|Question|Dimensionless entropy production or threshold|
|---|---:|
|Uncoupled reachable minimum $E_0$| 0.175580494 |
|Non-zero coupling and strictly independent endpoint, lower limit under the asymptotic regime of coupling tending to zero.| 0.175596692 |
|Non-zero coupled and fully independent reachable minimum value| 0.175887922 |
|Critical value of tolerance relative to $\vert r\vert $ is $\chi$.| 0.0014314360471 |

For example, $r=0.001$. If the absolute covariance at the endpoint is allowed to be $1.5\times10^{-6}$, the direct path yields approximately $1.431435\times10^{-6}$ entropy, and the entropy production is approximately 0.17558049345. Any precise and independent scheme consumes at least 0.17559614609. The former is a numerical integration of the equation, and the latter has an analytical boundary and interval verification. If the final fixed equilibrium stiffness is allowed to relax completely, and the divergence $-\tfrac12\log[1-c(T)^2/(1-Q^2)]$ is added, which is approximately $1.12\times10^{-12}$. This is an additional relaxation cost, and the time spent is not included in the original schedule. It vanishes in the weak-coupling limit, without altering the 1 conclusion.

[Procedures](precision.py) · [The area of the integral and lower boundary](results/precision_certificate.csv) · [60: Equation verification](results/precision.csv) · [420 Subsection](results/precision_bounds.csv). The lower and increment binding indicators for $r=0$ are used specifically for **Limit from the non-zero coupling side**, and free is the best value for the point. After the stiffness is rebuilt, integrate the three-dimensional equations and check the variance, covariance, and heat, ensuring that the maximum deviation does not exceed $10^{-13}$.

## 5 test.

An idea of great advantage for the current apparatus. Both particles at the terminal can simultaneously read the mean, variance, and coordinate direction, which are precisely known, and each reset is independent. Only by the finish line can distinguish $c=0$ from $c=1.431436\times10^{-6}$. If false positive rate is at most 5%, the detection rate is at least 90%, and the minimum independent sample size for the optimal test is $n_*$.

$$
3\,838\,281\,441\,655\ \le n_*\le\ 3\,838\,363\,889\,360 .
$$

About **3.84 trillion separate-to-finish readings**. This is an ideal discrimination problem with a predetermined direction and a single endpoint, without claiming that trajectory measurement also requires the same quantity. The two photonic position readings of the archive are not the paired positions of these two particles.

**Rechecking method.** After standardization command $\rho=c/\sqrt{1-Q^2}>0$, divide the sum of the two coordinates by $\sqrt2$, and mark them as $U,V$. For the simple assumption, the likelihood ratio test is ordered in ascending order by $[U^2/(1+\rho)-V^2/(1-\rho)]/2$. Select the next single average and standard deviation to $0,1$, and the next null hypothesis to $-\rho/(1-\rho^2),\sqrt{1+\rho^2}/(1-\rho^2)$. Any such centralized independent Gaussian square-weighted sums, when standardized to fourth-order moments, are at most 15, and the fourth-order moments can be expanded to obtain, hence the third-order absolute moments are at most $\sqrt{15}$. By [Shevtsova Berry–Esseen boundary](https://arxiv.org/abs/1111.6554), the cumulative distribution error does not exceed $e_n=2/\sqrt n$. Let $z_u$ represent the standard normal quantile.

$$
\sqrt n\,\rho\ge \sqrt{1+\rho^2}\ z_{0.95\pm e_n}
                    +(1-\rho^2)z_{0.90\pm e_n}.
$$

Deduction sign is necessary condition and plus sufficient condition. An inclusion-elimination necessary condition is used for the lower bound, and a sufficient condition is used for the upper bound, with interval calculations separately verifying failure and success. More data can be discarded, and the optimal attainability is monotonically increasing with the number of samples. Do not treat the asymptotic normal approximation as an exact result. [Code](endpoint_power.py) · [Ten-degree precision comparison.](results/endpoint_power.csv)

**Constraints on the main research problem.** Finite precision affects the theories and optimal control that observers can exclude from actual choices. It is possible to precisely determine the physical consequences of information limits and to highlight why experiments that only consider the endpoint are difficult to obtain. It is not possible to infer that subjective consciousness generated the measured physical state from this model. Controlled background and source are described in [Q4](minimum-dissipation.md). Theorem was independently derived and has not been subject to external peer review.
