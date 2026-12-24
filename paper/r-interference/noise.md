# R3 · Noise and experimental criteria

Add two actual restrictions to [Visibility criterion](common-fringes.md). The marker only responds in some trials. Even with the response, the quantum state may have already been mixed into uniform noise. We retain all trials, and seek the active selection setting that can endure the maximum limit. The entire text is composed of model predictions and numerical verification, without including new experimental observations.

**Direct conclusion.** takes the value 0.5 when the ideal fidelity is maximized for the two binary readings, and the measurement is performed along the direction that excludes the other path. At the level of maximum noise, the fidelity is set to $1/\sqrt2$, and the two axes are aligned to $(\pm\sqrt3/2,0,-1/2)$. The ideal gap is smaller, allowing for a higher proportion of allowable white noise.

|Marker response rate|Two reading methods|Three.|Four.|Eight.|All|
|---:|---:|---:|---:|---:|---:|
| 100% | 5.719% | 6.418% | 6.647% | 6.862% | 6.932% |
| 90% | 4.169% | 4.928% | 5.177% | 5.408% | 5.484% |
| 70% | 1.399% | 2.212% | 2.480% | 2.731% | 2.813% |
| 51% | 0.0049% | 0.434% | 0.639% | 0.843% | 0.912% |
| 40% |Cannot be separated| 0.033% | 0.123% | 0.243% | 0.288% |

The optimal design value for white noise critical ratio must be strictly less than this value for positive spacing, and close to the critical point requires multiple repetitions. This is an upper bound for the statistics retained in this paper, the specified noise model, and the loss model, and cannot be used as a universal limit for other guiding experiments. See [Full Table](results/noisy.csv), [The corresponding axis and brightness rate](results/noisy_axes.csv).

## 1 A two-setting test without marker calibration

Each time, the preparation is fixed first, followed by the selection of the following measurements. Interference only asks for X of the A path system, and $v=\langle X\rangle$. Record the task of selecting 1 or 2 with equal probability, and measure A while Z is being recorded. If 1 light on, positive, if 2 light on, negative. Decree

$$
s=\Pr(+,bright|1)+\Pr(-,bright|2),\quad
 e=\Pr(-,bright|1)+\Pr(+,bright|2).
$$

The probability of recording the task as correct, incorrect, or not illuminated is $s/2,e/2,1-(s+e)/2$. Unresponsive is counted as not lit. The definition must be established prior to the experiment, with the denominator including each trial that was specified for that setting.

In any classical record model of R1

$$
v+(\sqrt{s}-\sqrt e)^2\le1,\qquad
 W_u=v+(1-u)s+(1-u^{-1})e\le1,\quad u>0 .
$$

It can be shown that two settings can be swapped in half of the trials while inverting Z and maintaining X. This will transform any imbalanced prior into equal parts, while maintaining $v,s,e$ and preserving the model C. Two new tables present $s,e$ in reverse order. If $s+e\le1$ is a precise upper bound in the first equation, then R1. If $s+e>1$ makes the two lamps more tightly defined. The second equation is derived from the arithmetic-geometric mean and, when optimized for $u$, returns to the first equation. This argument also demonstrates that the two setups must be independent of the preparation and the response of the other, and that the operator cannot select the most favorable $u$ based on the observed data and report a single significance test.

**Simplest fixed test.** command $h=(u+u^{-1})/2-1,\ c=(u^{-1}-u)/2=\sqrt{h(h+2)}$, take $0<u<1$. For pure labeled pairs $(\pm\sqrt{1-f^2},0,f)$, let the two bright light axes be $(\pm\sqrt{1-z^2},0,-z)$. $s,e=(1-fz\pm\sqrt{(1-f^2)(1-z^2)})/2$ $z$ optimize, quantum prediction as

$$
W=f-h+\sqrt{h^2 f^2+c^2(1-f^2)} .
$$

It is also given by two binary quantum discriminants with different costs, allowing the number of dimensions of the label to exceed the upper bound. Optimize $f$ and $f^2=(h+2)/(2(2h+1))$.

$$
W_Q=\sqrt{(2h+1)(h+2)/2}-h .
$$

If $1-R$ is incorporated into the double-qubit white noise $I_4/4$ while maintaining the selected projection $W=R(W_Q+h)-h$. To maximize the allowable white noise, the optimal $h=1,\ u=2-\sqrt3$. $z=1/2,\ W_Q=3/\sqrt2-1,\ R_{\rm crit}=2\sqrt2/3$ at this time. If the worst-case offset margin is left at $\delta$, the required noise reduction is $W>1+\delta$.

## 2: From two to any number of readings.

**Assumption.** Test upper bound C does not itself require details of the markings. Design the following quantum counterpart experiment by limiting two equal, path, and label qubits, replacing the original state with $R\rho+(1-R)I_4/4$. Each reading is a binary projection, and the additional assumption regarding the non-responsive side in the contrast design is held constant, with probability $1-\eta$, retained as the third result. The path is always registered. Distinguishing these two layers is of particular importance; otherwise, the non-response cannot be discarded and reapplied as shown in the table.

Write $r=Rf,\ d=R\sqrt{1-f^2}$. Interference is $r$, and the two conditions marked Bloch vector are $(\pm d,0,r)$. Given the original visibility $f$, any binary table of any original state is dominated by [R2 's tangent plane.](optimal-direction.md). White noise transforms each non-trivial straight line into the original line multiplied by $R$ and then subtracted by $(1-R)t$, still under the same pair of pure white noise-induced tangents. Any arbitrary binary measurement in quantum mechanics can be viewed as first performing its eigenprojector and then randomly reporting the result, and thus cannot lower the optimal classical upper bound. Read All Up as

$$
\max\{-2t,0,\sqrt{d^2+r^2t^2}-t\}.
$$

The same result of increased response is contributed by $(1-\eta)(-2t)_+$ in each method, hence the classical upper bound is transformed from $C$ to $1-\eta+\eta C$, with the extra mass placed at the posterior difference zero. This equation assumes that non-response and on/off states can be distinguished. At the symmetric optimal condition, the non-responsive states are incorporated into the same boundary.

**Special case.**: Two optimal reading axes have $|z|=r/(1+\sqrt{1-R^2})$. Return to R1

$$
C_2=1-\frac{d^2}{1+\sqrt{1-R^2}}.
$$

Maximizing $R f-1+\eta(1-C_2)$ is a univariate quadratic optimization problem. If $\eta\le1/2$ is not separated. If $\eta>1/2$, at the critical point.

$$
\boxed{\ R_{\rm crit}=\frac{\sqrt{8\eta}}{2\eta+1},\qquad
 f_{\rm crit}=\frac1{\sqrt{2\eta}},\qquad |z|_{\rm crit}=\frac1{2\eta}.\ }
$$

Exactly at the critical point, it is balanced. Replace the noise, for example, by allowing phase diffusion while maintaining all paths unchanged, the discriminant becomes directly $\gamma f>1-\eta+\eta C_k(1,f)$, and $\gamma$ represents the coherence preservation ratio. At this point, two readings, full response, and $f=1/2$ only require $\gamma>1/2$. Therefore, the ability to tolerate a certain level of noise cannot be separated from specific physical models.

## 3: The analytical solution for the optimal angle with noise.

Let $0<R,f<1$, using the same notation as R2 for $w,L$ and elliptic functions.

$$
F(\psi|m)=\int_0^\psi (1-m\sin^2 v)^{-1/2}dv.
$$

Give integer $k\ge2$, request only $g\in(0,1)$, make

$$
B=F(\arcsin R\mid g^2)/k,\qquad
 a=g\,\operatorname{sn}(B\mid g^2),\qquad
 f=g\,\operatorname{cn}(B\mid g^2)/\operatorname{dn}(B\mid g^2).
$$

The most elegant angles

$$
x_j=\arcsin[g\,\operatorname{sn}((2j-k-1)B\mid g^2)],\qquad 1\le j\le k .
$$

They determine the probability of the lights being on, denoted as $p_j,q_j=(1-r\sin x_j\pm d\cos x_j)/2$. If a setting inverts the on-off state, the measurement axis is inverted. Write $s_*=\sin x_k,\ A(s)=\sqrt{(s-r)^2+(1-R^2)(1-s^2)}$. Ignoring the classical upper limit and the derivative of the previous terms.

$$
\boxed{\quad C_k(R,f)=A(s_*)+\frac{R}{2}\sum_{j<k}L(x_j,x_{j+1}),\qquad
 \partial_f C_k(R,f)=kR a .\quad}
$$

$k=1$ directly takes $x=0,\ C_1=\sqrt{1-d^2}$. $R=1$ returns R2. The result of continuous reading is

$$
C_\infty(R,f)=\sqrt{(1-R^2)(1-r^2)}
          +R\int_0^{\arcsin r}w(x)dx,\qquad
 \partial_f C_\infty=Rf F(\arcsin R\mid f^2).
$$

This provides a common limit for any orthogonal projection method. All discrimination lines are dominated by the two baseline points outside the integral endpoint.

### Proof

The arc of the **First, determine the allowable contact points.** outsourcing is only above the baseline in $|t|\le d/\sqrt{1-r^2}$. It is known from $t=(\sqrt{1-f^2}/f)\tan x$ that $|x|\le\arcsin r$. Lines outside the range of contact can be elevated by the tangent at the nearest endpoint, and the rest of the points are governed by the baseline. Consider only the different tangents in this interval; the repeated points can still be strictly improved. From the slope jumps of the piecewise linear curve,

$$
2C=A(-\sin x_1)+A(\sin x_k)+R\sum L(x_j,x_{j+1}) .
$$

The $A$ term at the endpoint is exactly from the left and right baseline and should not be set to zero.

**The optimal angle must lie within the open interval.** If the rightmost point is $y=\arcsin r$, let the midpoint of the previous chord be $m$. Right-hand derivative divided by $R$, written as

$$
\frac{R\sin y-f}{A(\sin y)}
  + \frac{w(y)}{\cos y}\cosh(u(y)-u(m)),\qquad
 u(x)=\operatorname{artanh}\!\left(\frac{\sqrt{1-f^2}}{f}\tan x\right).
$$

The first of the two is equal to $-w(y)/\cos y$ and the second is more stringent, so the right-to-left shift can be improved. Similarly, on the left.

**First-order condition.** has the same $\lambda=\sin((y-x)/2)/w((x+y)/2)$ as R2, denoted by $a=f\lambda$. The rightmost derivative is zero, using

$$
(f-Rs)^2(1-s^2)-(f^2-s^2)A(s)^2=(1-f^2)(s-r)^2
$$

From the hyperbolic sine difference formula of R2, we obtain $r-s=a A(s)$. The left end is substituted with $-\sin x_1$ in the same equation. Function $(r-s)/\sqrt{1-s^2}$ is strictly decreasing in $[-r,r]$, and the opposite at both ends, and $s=s_*>0$.

**Long steps.** is equal to R2, let $g^2=f^2+(1-f^2)a^2$, the spacing between the chords on the integral coordinates is $2B$, where $g\,\mathrm{sn}(B)=a$. So $s=g\,\mathrm{sn}((k-1)B)$. $s<r<f$ Guarantee $kB<K(g^2)$. Solve $r-s=aA(s)$ for $R$ such that $R f\ge s$ is satisfied.

$$
R=\frac{fs(1-a^2)+a\sqrt{1-s^2}\sqrt{g^2-s^2}}{g^2-a^2s^2}
   =\operatorname{sn}(kB\mid g^2).
$$

The next step is [Jacobi addition formula](https://dlmf.nist.gov/22.8). As shown in the theorem, $B$. The normalized integral density exhibits an increasing likelihood for $g$, and $F(\arcsin R|g^2)/K(g^2)$ decreases with $g$. Thus, $f=J_g(1-B/K)$ strictly increases with respect to $g$ from 0 to 1. The existence of an optimal solution on a compact set, with the first-order condition specifying only this set of angles, implies global optimality. The same quantile monotonicity applies to the interval $[0,\arcsin R]$, and $a$ strictly increases with $g$.

**derivative.**. The derivative with respect to the optimal angle is zero. Fixed angle, $\partial_f A=R(r-s)/A=R a$, derivative contribution of $R a$ for each string. Therefore, the total is $k R a$. In the infinite reading method, the arc of $H$ has $(1-r^2)/2$ 's posterior mass at both ends, and the integral within the arc is R2, leading to the above equation. Directly differentiating, the two terms at the endpoints cancel each other.

## 4 Experimental feasibility and reverse checking

* Fix $R,\eta$, to maximize $R f-1+\eta(1-C_k)$, only require $\eta k a=1$. If $f\to1$ is not reached at that value, the optimal spacing is $R-1$, and C cannot be excluded. White noise is zero if and only if $\eta>1/k$ is positive. This loss threshold has been previously reported in the field of quantum guidance, see [Bennet et al.](https://arxiv.org/abs/1111.0739) and [Skrzypczyk and Cavalcanti](https://arxiv.org/abs/1502.04926). The additional content here is an examination of the optimal angle and residual deviation when the path coherence and direction margin are retained.
* Fix the original table, and lower $R$ equivalent to introducing independent noise without information in the marked reading, and lower $V$ as well. Thus, the optimal spacing is monotonically increasing with $R$, and the positive spacing is restricted to the high side of the critical value. $R=1$ at the time of $\eta>1/k$ cannot alone guarantee separation for any non-zero white noise.
* [Computational program](imperfection.py) Dismantling of ellipse with direct line(s) posterior compares [Item 756](results/mixed.csv) with extreme pure state and up to 512 settings with maximum difference(s) within $1.34\times10^{-9}$. The derivative and central difference are within $1.31\times10^{-7}$ error. Another 336 mixed state combination, starting from the homogenous and random angles, [Continuous optimization](results/continuous_angles.csv), the better decomposition of two initial value to the closed maximum advantage difference within $3.39\times10^{-13}$. The calculation is performed with finite precision, and no strict interval certificate is made.
* **Failure conditions of actual instruments.**. If only those that satisfy counting, lighting of lamps according to phase, or predictable settings of measurement devices are retained, then the upper bound of the zero hypothesis is no longer explained. If the noise is not double-qubit white noise, use the experimental condition table to calculate the bound on R1, and prohibit using the threshold based solely on the estimated overall fidelity. The specific implementation and calibration procedures are described in [How many measurements are required for a single experiment?](measurement-count.md).
