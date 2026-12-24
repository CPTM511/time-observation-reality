# Q7 · How resolution changes the limit

[Q6](weak-coupling.md) is the change in the variance of the target, and the difference between the exact requirement and the finite precision when the coupling becomes weak. Now, even the movement is reduced. Is it possible to clearly determine **What precision begins to have an effect.**, **To what extent is the cost affected?**, and **How can motion be achieved to reach this limit?** simultaneously?

**Conclusions.**. In this model, the natural scale of the covariance tolerance for the endpoint is the square of the square root of the product of the coupling absolute value and the variance change. Its effect on the minimum entropy occurs first in the quartic term of the variance change. Only retaining the common second-order approximation will completely miss this difference. This example does not entail universal cosmic scale laws.

## 1 precisely states

Use the model and notation designated as Q6, let $s=t/T$, fix $T>0$ and $K>1$. Command $Q\downarrow0$, non-zero coupling $r\to r_0$, $|r_0|<1$. Endpoint requirement $|C_{12}(T)|\le\epsilon$, set

$$
\epsilon/(|r|Q^2)\to\alpha\in[0,\infty].
$$

Take the infimum over all bounded measurable diagonal control systems that allow endpoint jumps. Thermal energy is 1. The next mode only counts the drive period.

$$
\boxed{\displaystyle
 E(r,\epsilon)=\frac{\arcsin^2 Q}{2T}
 +\frac{Q^4}{2T}\big(F_0+D y_*^2-\ell y_*\big)+o(Q^4),
 \qquad y_*=\min\{\alpha,\ell/(2D)\}.}
$$

The coefficient is

$$
\begin{aligned}
 m&=1-r_0^2,\qquad \beta=2Tm,\qquad \nu=2T\sqrt m,\\
 H&=\tanh(\nu/2)/\nu,\quad J=(1-2H)/\nu^2,\quad
 I_1=\coth(\nu/2)/(2\nu)-1/\nu^2,\\
 F_0&=-\tfrac m4(1/12-I_1),\quad
 D=\nu\coth\nu+\beta+(1/\beta+H)^2/J,\quad
 \ell=(1+r_0^2)/\beta+1/2+\beta I_1 .
 \end{aligned}
$$

If the final relaxation to complete independence is included, by replacing $D$ with $D+Tr_0^2$ and incorporating $y_*$ within $D$. Relaxation time is not counted as $T$. The results do not include the power consumption of the controller, the migration rate varying with the state, or the degradation limit of $r_0=\pm1$.

## 2 Why can the global problem be reduced to a quadratic functional?

Note $X=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right), Z=\mathrm{diag}(-1,1), M=I+rX$. Let $\theta=\arcsin Q,\ q_0=\sin(\theta s)$ be the reference trajectory $C_0=I+q_0 Z$. Define $L=T(C^{-1}-K(t))$ and $L_0$ similarly. Prime denotes the derivative with respect to $s$. And...

$$
C'=MLC+CLM,\qquad
 T\Sigma-\theta^2/2=
 \tfrac{\theta^2}4\int_0^1\mathrm{tr}\, M(C-C_0)\,ds+
 \int_0^1\mathrm{tr}\big[(L-L_0)M(L-L_0)C\big]\,ds.
$$

This is the identity of [Q5](transient-correlations.md). The reference solution is strictly feasible at time $Q$, and the terminal covariance is zero.

**Exclude those that are far from the control.** Note $\Delta L=L-L_0$. The spectrum of Q6 ensures that $C,M$ and its inverse are bounded, and the last term is at least a normal number multiplied by $\|\Delta L\|_2^2$. From

$$
(C-C_0)'=M L_0(C-C_0)+(C-C_0)L_0 M+M\Delta L C+C\Delta L M
$$

The same initial value d $\|C-C_0\|_{H^1}\le c_1\|\Delta L\|_2$, using the Glenwall range and coefficient consistency. A column of paths within $o(Q^4)$ of the infimum of the cost. Compared to reference, get

$$
c_2\|\Delta L\|_2^2\le c_3 Q^2\|\Delta L\|_2+o(Q^4).
$$

So near-highest control must meet $\|\Delta L\|_2=O(Q^2)$, not just assume that optimal solution can be smoothed out.

**Zoom.** Write

$$
C=C_0+Q^2(pI+rgX+zZ).
$$

This section $p,g$ divides the same variable Q5 by $Q^2$. $p,z$ is bounded in $H^1$. $g'=p'-a g,\ a=T(1-r^2)(k_1+k_2)$, $g(0)=0$, $r\to0$, $g$ are consistent and bounded with respect to $H^1$. $K(t)=C^{-1}-L/T\to I$ is in the class of square-integrable functions, so $a\to\beta$.

Extract a subsequence such that $p,g,z$ weakly converges to $H^1$ and is consistent in convergence. Exceeding

$$
g'=p'-\beta g,\quad g(0)=0,\quad g(1)=y,\quad |y|\le\alpha,
 \qquad p(0)=p(1)=z(0)=z(1)=0 .
$$

If the weak limit of $\Delta L/Q^2$ is $R$, then $M_0R+RM_0=p'I+r_0 g' X+z' Z,\ M_0=I+r_0X$. $I,X$ commutes with $M_0$, and $ZX+XZ=0$. - Yes.

$$
2\operatorname{tr}(R M_0 R)
 =\frac{p'^2-2r_0^2p'g'+r_0^2g'^2}{1-r_0^2}+z'^2 .
$$

Even in the presence of $r_0=0$, the above scalar constraints must be preserved. The motion always has a non-zero coupling.

The bottom half continuity of the square equation, with the lower limit of $2(T\Sigma-\theta^2/2)/Q^4$ at least

$$
\int_0^1 (p+r_0^2g+2\mathrm{tr}(RM_0 R))\,ds .
$$

Optimal $z=0$. Substitute $p=g+\beta\int_0^s g(v)dv$ to obtain the constraint $\int_0^1 g=-y/\beta$. Command $x=s-1/2,\ B=1+r_0^2+\beta/2$. Only a small minimization remains.

$$
\mathcal J(g)=\int_0^1\left[g'^2+\nu^2g^2+(B-\beta x)g\right]ds+\beta y^2 .
$$

The terminal term arises from $2\beta\int g'g=\beta y^2$. If it is omitted, the finite-difference forecasts will be altered.

## 3 Solve this scalar problem and prove reachability.

Remember

$$
u(s)=\frac{\sinh(\nu s)}{\sinh\nu},\quad
 \psi(s)=\frac{1-\cosh(\nu x)/\cosh(\nu/2)}{\nu^2},\quad
 \phi(s)=\frac{x-\sinh(\nu x)/(2\sinh(\nu/2))}{\nu^2}.
$$

For the operator $\mathcal L=-d^2/ds^2+\nu^2$, the images of the three are $0,1,x$. $\psi,\phi$ is zero, and $\int u=H,\ \int\psi=J,\ \int x u=I_1,\ \int\phi=0$. Give $y$, the only tiny function

$$
g_y=\frac{\beta}{2}\phi+y\left(u-\frac{1/\beta+H}{J}\psi\right).
$$

The endpoints and integral satisfy the requirements. Any allowable difference at both ends is zero and the integral is zero; by partial integration, the first-order term vanishes, and the remaining part is a strictly positive definite quadratic form. Reverting using $\int x\phi=(1/12-I_1)/\nu^2>0$, we obtain $F_0+Dy^2-\ell y$. $\ell,D>0$, therefore, the optimal $y$ is as described in Section 1.

**Realize the limit solution as a real equation.** takes $y_Q=\min\{\epsilon/(|r|Q^2),\ell/(2D)\}$. Compute the coefficient in $g_{y_Q}$ using actual $r$, with the original $g_{\rm raw}=Q^2[g_{y_Q}+\zeta s(1-s)]$ and $q=q_0$ fixed. Equation based on Q5 section 2 to remove $p_{\rm raw}$ and two-way controls from $p_{\rm raw}(0)=0$ and to change to a constant 2 time constant to match $T$. $p_{\rm raw}(1)/Q^2$ smooth-twice extension at $Q=0$, 0 at $\zeta=0$, and derivative for $\zeta$ is $\beta/6>0$. The implicit function theorem provides $\zeta\to0$ such that each small $Q$ endpoint satisfies the exact diagonal element. $g_{\rm raw}$ satisfies the tolerance on both ends. The resulting stiffness approaches 1, hence not reaching the boundary. For these smooth controls, the above weak limit can be replaced by a strong limit, achieving the established lower bound. The extra terms during relaxation are obtained by expanding $-\log(1-r^2Q^4y^2/(1-Q^2))/2$.

## 4 Two limits and three independent checks

If $r\to0$ and the tolerance ratio approach infinity, then $F_0-\ell^2/(4D)=-1/48$ is obtained. Exactly coincides with the fourth-order expansion of the non-coupled minimum, $2(2-\sqrt{1-Q}-\sqrt{1+Q})/T$. In contrast, when strict independence is required, $F_0>-1/48$ is obtained. The quadratic terms are equal, and the quartic terms are separated. The critical value $y_*^{\rm unconstrained}$ is equal to Q6 at the time when $r_0=0$ is equal to $\lim_{Q\to0}\chi/Q^2$. The latter can be directly obtained from the integral of $W_*\to e^{-2T(1-s)}$.

[Re-calculation program](resolve.py) performed three examinations.

1. [24 coefficient envelope](results/quartic_certificate.csv) uses 160 arithmetic to check the signs, zero coupling limit, and independent integral expressions. 0 represents the approximation from non-zero coupling.
2. [60: Minimum value](results/quartic_elements.csv) solves the piecewise linear minimization problem with integral constraints on a uniform grid, without incorporating the analytic minimum function into the matrix. 64, 256, and 1024 are approximately equal to $1.59\times10^{-5},9.94\times10^{-7},6.22\times10^{-8}$ in terms of their maximum absolute difference. The direct integration of the unsimplified functional yields the maximum deviation $3.0\times10^{-15}$.
3. [252: A constructed path](results/quartic.csv) reverse calculation of actual control, re-integrate the three covariance equations and recompute entropy production, with maximum deviation at endpoints, curves, and entropy production. $1.69\times10^{-13}$. Each path provides a numerical verification of a feasible construction, without asserting that an exact optimal solution has been obtained when the finite $Q$ is not satisfied.

At **The reverse is not to be ignored.** and $T=100/419,r=0.49,y=0$, the limit correction coefficient is approximately −0.00004550. If $Q=0.01$, construct the normalized correction path −0.00004561, if $Q=2/7$, approximate −0.00013443. The subject is very close, yet the correction differs by about three times. Cannot directly use the fourth-order approximation as a precise forecast for parameter 5.

**The connection to the overall problem.** A quantitative relationship has emerged between physical connection strength, control time limit, record precision, and dissipation cost. It depends on white noise, known time units, and allowable control, without producing these premises. The relationship between information and thermodynamic time remains insufficient for explaining the origin of physical time, the nature of a single quantum outcome, or the first-person experience. The contributions are the asymptotic theorems of specific constraints and precision thresholds. Background is referred to in [Q4](minimum-dissipation.md), and it is not advocated that the first invention has been confirmed.
