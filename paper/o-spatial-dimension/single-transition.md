# O2 · A single transition scale

**An answer that is falsifiable.** If the additional attenuation is restricted to a smooth transition, allowing the overall calibration to drift with a power-law dependence on distance, then any five distinct precise distance points are sufficient to determine the model. Only when the four o'clock mark is reached, regardless of the distance between the four o'clock points, as long as it satisfies strict convexity, it can always be fitted with any large asymptotic exponent. When the five-point equation is taken, the entire model group can also be directly denied by a single variable. Every point is an exact function value and its true x-coordinate. Five actual events do not possess this precision.

Derivation is given in [O1 's propagation model and observational constraints](multimessenger.md). [O3](multiple-scales.md) Remove the premise of "a single turn". The natural logarithm is used. Cosmological factors only enter the horizontal axis $t=\ln[x/((1+z)\,100\,\mathrm{Mpc})]$.

## 1: Any precise critical number at different distances.

$$
h(t)=\log(y/x)=a+ct+bF_{n,r}(t),\quad
 F_{n,r}(t)=n^{-1}\log(1+e^{n(t-r)}),
 \quad r=\ln(R_c/(100\,\mathrm{Mpc})).
$$

$n,b>0$, $D=4+2b$. Let $q=0$ represent $a=c=0$, $q=1$ represent only $a$ is unknown, and $q=2$ represent that $a,c$ is unknown. Power-law drift is an anti-interference term that can be positive or negative. $t_i$ increment, $h_i=h(t_i)$, $s_i=(h_{i+1}-h_i)/(t_{i+1}-t_i)$.

|Disturbance parameter $q$|Only number of points required to identify|necessary and sufficient condition when less data|All desirable $b$ s less|
|---|---:|---|---|
| 0 | 3 | $0<h_1<h_2$ | $(s_1,\infty)$ |
| 1 | 4 | $0<s_1<s_2$ | $(s_2,\infty)$ |
| 2 | 5 | $s_1<s_2<s_3$ | $(s_3-s_1,\infty)$ |

The determination relates only to the functional group mentioned above. If $b=0$, the remaining is a constant or affine model, and the transition position and width lose their significance. The table indicates that the exact critical values are unique whenever a solution exists, and some data sets do not have a solution.

**Sufficiency proof.** is the difference between two first derivatives, equal to a constant difference plus the difference of two logistic functions. Cancel the two positive denominators, leaving the exponent as $0,n,n',n+n'$. $q\le1$ is often omitted. Any $k$ distinct real exponents, when combined linearly, have at most $k-1$ real zeros, including multiplicity. Take the derivative with respect to Rolle and apply the first-index theorem. Thus, the derivative has at most 2, 2, and 3 zeros. The function difference is zero at point $3+q$, and the derivative difference has zero points between adjacent points. At $q=0$ hours, the two curves are zero negative and must have derivative zero points before the first intersection unless they have been constant. All three cases force the same derivative. The two-sided limit gives $c,b$, and logit is obtained by normalizing $n,r$. At any point, $a$ is given. If the common $n$ is known in advance, the exponential terms can be merged, and $2+q$ is sufficient.

**Necessity and a complete feasible set with a little less.** is strictly less than or equal to $0<F'<1$, $F''>0$, and immediately has a strict lower bound in the table. It is shown that each value within the interval is attainable.

1. $q=0$. Take $w>0$. Let

$$
n=\frac{\log(e^{w h_2}-1)-\log(e^{w h_1}-1)}{t_2-t_1},\qquad
 b=n/w,\qquad r=t_1-\log(e^{wh_1}-1)/n.
$$

Two points coincide exactly. As $w$ approaches infinity, $b$ continuously approaches $s_1$.

2. $q=1$. $g(t)=\sigma(n(t-r))$, $m_i$ is the average value of the $g$ adjacent areas in the $i$. Only $m_2/m_1=s_2/s_1$ is required, then take $b=s_2/m_2$ and add a constant. At fixed $n$, an increase in $r$ will result in a greater relative weight on the right interval compared to the left, leading to an increase in the ratio. The limiting values are the ratio of the mean values in the two intervals, 1 and $e^{nt}$. The former increases strictly to infinity with respect to $n$. Therefore, there exists a critical $n_*>0$, and each $n>n_*$ has a unique $r(n)$ and is continuous. When $n\downarrow n_*$ is true, $r\to+\infty$ follows, therefore $b\to\infty$. When $n\to\infty$ approaches logistic, the system approaches a step function. Allows two fixed $r$ positions to fit the ratio target from the first segment on both sides, and monotonicity allows $r(n)$ to be absorbed. So $m_2\to1$, $b\to s_2$.

3. $q=2$. Let $\Delta_i=m_{i+1}-m_i=\int\phi_i(t)g'(t)\,dt$ be the piecewise linear tent function with values at $\phi_i$, $t_i,t_{i+1},t_{i+2}$, and 0, 1, 0, and zero outside. The partition integral leads to this equation. Just...

$$
\Delta_2/\Delta_1=(s_3-s_2)/(s_2-s_1),\qquad
 b=(s_3-s_1)/(\Delta_1+\Delta_2).
$$

Recover $c$ from the first slope and $a$ from the first point. Similarly, the ratio increases strictly with $r$. The two ends of the limit were derived by $e^{-nt}$ and $e^{nt}$ cents of each tent ratio, the former with $n$ was reduced to strictly zero and the latter rose to infinite. At the limit of $n=0$, the two are equal to the ratio of areas. All $n>n_*\ge0$ have a unique continuous solution. If $n_*>0$, then $r$ escapes to one side at infinity, $\Delta_i\to0$. If $n_*=0$, directly use $g'\le n/4$. Both have $b\to\infty$. At the top, $g'$ approaches the unit mass at $r$. The ratio between the two tents in the middle interval increases from zero to infinity, and their sum is 1. The fixed-point method confines $r$ within the corresponding position of the intermediate interval, hence $b\to s_3-s_1$. Continuity gap interval. Proof.

The details of the monotonicity of the ratio are as follows. If the right and left weight is $v,u$, the $y>x$, $v(y)u(x)-v(x)u(y)\ge0$, is strict on the point of the positive measure. Two tents increase and decrease respectively in the overlapping region and satisfy this property. The two-shift $K_2,K_1$ nuclear if $K_2/K_1$ is strictly incremented, the difference between the two-part cross-check is equal to the difference in weights mentioned before $y>x$ credits multiplied by $K_2(y)K_1(x)-K_2(x)K_1(y)$, which is positive. The second-order derivative of the logarithm of $g,g'$ is $-n^2g(1-g)$, $-2n^2g(1-g)$, and thus, when moving to the right, it satisfies this condition. The exponential tilt is directly satisfied. The result shows that the interval is not equal.
## 2: Verification and construction of closed intervals with equal logarithmic spacing.

This section is numbered $i=0$ and $t_i=t_0+i d,\ d>0$. Take $3+q$ measurements at height $q$, resulting in three numbers $U,V,W$. Command $P(z)=e^z-1,\ M(z)=1-e^{-z}$. The following conditions together constitute both necessary and sufficient conditions.

- All three are positive, and **$V^2>UW$**.
- $q=0,1$ also requires $U<V<W$.
- $q=0$ also requires $U+W>2V$.

The corresponding single-variable equation has a unique positive root, $w=n/b$. Table $u=wU,v=wV,z=wW$.

| $q$ |equation|
|---|---|
| 0 | $P(v)^2=P(u)P(z)$ |
| 1 | $P(v)M(v)=M(u)P(z)$ |
| 2 | $M(v)^2=P(u)P(z)$ |

**Necessity.**, $F'$, and $F''$ are strictly log-concave. $F$ is also strictly concave, since it has $\log(1+x)<x$ for $x=e^{n(t-r)}>0$. First difference is the integral of $F'$ over an interval, and second difference is the integral of $F''$ over two intervals. The integral over the interval preserves the strict logarithmic concavity. Specifically, if $k>0$ is strictly log-concave, and for any $s>0$, $k(x+s)/k(x)$, the latter is strictly decreasing. The $[t,t+d]$ -weighted average at $k$ strictly decreases as the window shifts to the right, ensuring the integral remains strictly logarithmically concave. The rest of the positivity and monotonicity are derived directly. The equation can be derived by reverse calculation.

**Existence and counteraction.** The first entry for each equation left-right reduction near zero is $w^2(V^2-UW)>0$, and at infinity it is strictly negative. Take any positive root.

- At time $q=0$, $P(wh_i)$ is a strictly increasing geometric progression. The ratio of $Q$ is $n=\log Q/d,\ r=t_0-\log P(wh_0)/n$.
- $q=1$ at the time, the first finite difference of $Z_i=\exp[w(h_i-h_0)]$ is geometric, because the equation is $(Z_2-Z_1)^2=(Z_1-Z_0)(Z_3-Z_2)$. Command $Q=(Z_2-Z_1)/(Z_1-Z_0)$, $B=(Z_1-Z_0)/(Q-1)$, $A=1-B$. Strictly increasing first-order height difference gives $Z_2>Z_1^2$, hence $Q>Z_1>1,\ 0<B<1$. $Z_i=A+B Q^i$, so $n=\log Q/d,\ r=t_0+\log(A/B)/n,\ a=h_0+\log A/w$.
- At time $q=2$, let $p_1,p_2,p_3$ be the inverse square root of $P(u),P(v),P(z)$. The equation is equivalent to $p_1p_3=p_2^2+1$. Set

$$
k=\operatorname{arcosh}\frac{p_1+p_3}{2p_2},\qquad
 l=\operatorname{arsinh}\frac{p_3-p_1}{2}.
$$

$k>0$ and $p_i=\cosh[l+(i-2)k]/\sinh k$ can be directly verified by addition and multiplication. Take $n=2k/d,\ r=t_2-2l/n$. Because...

$$
e^{n(F(t-d)-2F(t)+F(t+d))}-1
   =\frac{\sinh^2(nd/2)}{\cosh^2(n(t-r)/2)},
$$

All second-order difference restoration. The residual difference is an affine function, given by $a,c$.

Use $b=n/w$ for all three scenarios. Each positive root gives rise to a model, and the uniqueness of proposition 1 excludes multiple positive roots. For the extra observation points, use parameter extrapolation or verify the consistency of parameters in adjacent windows. A sole inspection of the inequality is insufficient.

## 3 can truly distinguish what?

[Counterexample program](dimension.py) synthesizes five relative distances 40, 200, 800, 1800, and 3600 Mpc. Real value $D=5,R_c=250$ Mpc, $n=2,a=c=0$. Using only the first few points in the table, set $D$ to 6.

|Number of points known| $q$ | $R_c$ Mpc | $n$ | $e^a$ | $c$ |The next point is a little bit more than a relative.|
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 0 | 397.25 | 1.9193 | 1 | 0 | +24.11% |
| 3 | 1 | 658.62 | 1.3557 | .9900 | 0 | +18.72% |
| 4 | 2 | 98.30 | .8233 | .4310 | −.4083 | +2.23% |

The last line requires a large absolute calibration offset and tilt; if these are excluded by independent instrument calibration, it would not be applicable. [18 equivalent fitting](results/alternatives.csv) · [Point by Point prediction](results/predictions.csv) · [450 local sensitivity check](results/local.csv). When all events are at a distance much smaller than or much larger than $R_c$, even with sufficient points, the minimum singular value of the sensitivity matrix may still be very small. The condition number of the coordinate $(\log b,\log n,r,a,c)$ depends on the unit, and the space indicates that an unreliable analytical solution was obtained under the floating-point precision setting.

**The synthesis of the family of counterexamples.** takes $t=-2,-1,0,1,2$, each of which is $b=1/4,n=12,r=\pm1$. Second finite difference is about 0.22112, 0.02888, 0.22112, violating the square lower limit of the median value. If each point pair has a common absolute upper bound for the height error $\epsilon$, and each second difference does not exceed $4\epsilon$. If both the left and right sides are positive, then...

$$
(V+4\epsilon)^2<(U-4\epsilon)(W-4\epsilon),
$$

Even with any affine drift, there is no single-turnover model within the error region. The critical value is approximately 0.02403 (conservative estimate: $\epsilon<0.024$). The x-axis must be accurately specified or incorporated into the error, and the actual same electromagnetic distance entering both axes will result in correlated errors. Independent error bars cannot automatically form a joint confidence interval.

[High-precision inverse calculation program](equal.py) of 192 synthetic model, restored parameters via 90 decimal operations and predicting two additional points, is compared directly with a double-precision calculation, with the maximum difference $2.7\times10^{-15}$. [Sequential results](results/equal.csv) · [Double peak rejection example](results/twoturn.csv). Run python dimension.py and python equal.py in this directory. The verification of the construction, relying solely on the analytical proof of uniqueness. The positive contribution is the establishment of identifiable conditions and rejection criteria for a family of functions, yet no empirical five-point tests have been conducted to reject a single turn, and consequently, the number of dimensions of the universe cannot be determined.
