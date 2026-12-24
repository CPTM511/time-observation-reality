# Q4 · Motion with the least dissipation

If two particles **At every instant, the system is statistically independent.** are kept, the strength of any non-zero coupling edge will not appear in the shortest time or lowest dissipation of this class of motions. At the nominal parameters of Figure [Dago et al.](https://doi.org/10.21468/SciPostPhys.9.5.064) and 5, let the allowable stiffness interval be $[0,2.5]$. The dimensionless total entropy production can be reduced to 0.175888 by the three-term interpolation at 0.213618. The next number is a lower bound for this class of motions in the specified model. Allowing for intermediate correlation will change the conclusion. All numerical values are based on model forecasts and do not include measurement noise from the optical well or computational and controller energy consumption.

## General solution

Using the connected bipartite graph [Q3](hidden-motion.md), at least two points. Fix the initial and final independent equilibrium distribution using diagonal stiffness $L_i\le k_i\le H_i$, allowing for segmental continuous control with start and end points. Positive margin end must be

$$
v_i(q)=v_i(0)+m_i\eta_i q,\quad q=0,Q,\qquad Q>0 .
$$

When necessary, change the sign of $\eta_i,q$. Both ends are in the boundary so that the $\dot q=0$ points within the zone are feasible. $k_i=(1-\eta_i\dot q/2)/v_i$ is the common upper bound for all positive velocities.

$$
c(q)=\min\left\{\min_{\eta_i=+1}2(1-L_i v_i(q)),\
 \min_{\eta_i=-1}2(H_i v_i(q)-1)\right\}.
$$

It is the lower envelope of a finite number of affine lines. At time $c(Q)=0$, the situation reaches an infinite time. If $c>0$ has

$$
T_{\min}=\int_0^Q\frac{dq}{c(q)},\quad
 G(q)=\sum_i\frac{m_i}{4v_i(q)},\qquad
 \Sigma=\int_0^T G(q)\dot q^2\,d\tau .
$$

**Optimal law.** Given $T>T_{\min}$, take the unique $\lambda>0$ such that

$$
w(q)=\min\{c(q),\lambda/\sqrt{G(q)}\},\quad
 \int_0^Q\frac{dq}{w(q)}=T.
$$

$\dot q=w(q)$ is globally optimal, $\Sigma_{\min}=\int_0^Q G(q)w(q)dq$. $w=c$ when $T=T_{\min}$. If the speed limit has never taken effect, $\Sigma_{\min}=(\int_0^Q\sqrt G\,dq)^2/T$.

**Prove that time travel is allowed.** integral $\dot q/c(q)\le1$, extending the original function by constant values outside the interval, yields the time lower bound. When $\lambda$ is adjusted, time decreases continuously and strictly from infinity to a finite value. Command $h=Gw+\lambda^2/w$. For any feasible speed $y$ in the interval.

$$
Gy^2+\lambda^2-hy=(y-w)(Gy-\lambda^2/w)\ge0.
$$

The free segment is square, and both the speed limit segment are non-positive. $h$ is left zero between blocks and the equation is still in place. When you are looking at any linear entry on the right of path integral, $\int h\dot q=\int_0^Q h\,dq$ looks only at the endpoint. Only when proceeding throughout in accordance with $w$ is it considered equal. The shortest time case takes any $\lambda\ge\max c\sqrt G$. Therefore, returning, waiting, or crossing the boundary and returning cannot improve the situation. For each connected component of the independent variables, under the same time limit, they can be optimized separately and then summed.

If the endpoint velocities are forced to be continuous and zero at time $c>0,T>T_{\min}$, then $w$ can be smoothly reduced to zero over a very short interval at both ends. Any remaining time can be slightly accelerated to compensate. For example, reducing the speed by the square root of the distance from the endpoint allows the endpoint to reach within a finite time. The total entropy production tends to the value mentioned above. Only the lower limit exists. $T=T_{\min}$ is typically not feasible for continuous static start-up. If there is another limit to the laser rate of change, it needs to be re-scaled.

## The closed-form and numerical verification of two-body systems.

Take $m_i=v_i(0)=1,\ \eta=(-1,1)$. End of $Q=1-1/k_f$. If only non-negative stiffness is required, take $c=2$.

$$
G=\frac{1}{2(1-q^2)},\quad
 T_{\min}=Q/2,\qquad T_{\rm geo}=\frac{\arcsin Q}{2}.
$$

The $T_{\min}$ explanation of the free interpolation column of [Q1: Speedometer](results/speed.csv). If $T\ge T_{\rm geo}$, then

$$
q(\tau)=\sin(\tau\arcsin Q/T),\qquad
 \Sigma_{\min}=\frac{(\arcsin Q)^2}{2T}.
$$

With the common upper limit $K>1/(1-Q)$, $c=\min(2,2[K(1-q)-1])$. $\alpha=\sqrt2\lambda$, the actual speed is the smallest of $2,2[K(1-q)-1],\alpha\sqrt{1-q^2}$. The root can be determined by the two endpoints inward. The three individual time functions are denoted by $q/2,-\log[K(1-q)-1]/(2K),\arcsin(q)/\alpha$, and the entropy production function is denoted by $\operatorname{artanh}q,K\log(1+q)-\operatorname{artanh}q,\alpha\arcsin(q)/2$.

Now take $Q=2/7,K=2.5$, corresponding to $T_{\min}=0.1482324$, $T_{\rm geo}=0.1767012$. The latter equals $\arcsin Q/\min_{q\in[0,Q]}[c(q)/\sqrt{1-q^2}]$, and the minimum occurs at one of the endpoints.

|Time frame|Save the lower limit.|Enter the maximum value for speed limit|
|---:|---:|---:|
| 0.15 | 0.2798535 | 0.2805211 |
| 0.16 | 0.2623627 | 0.2624860 |
| 0.17 | 0.2469296 | 0.2469358 |
| $1/4.19$ | 0.1758879 | 0.1758879 |

The theoretical three-plug value of the last line relative to 5 decreases by about 17.66%. The control in this figure has stationary endpoints, and the optimal solution for comparison allows for stiffness jumps. The continuous stationary endpoints are approached in accordance with the method described. Cannot be treated as the original apparatus' measured energy savings or the overall minimum dissipation.

[Segmentation and direct integration procedures.](speed.py) is independently checked for the time integral, entropy production integral, and trilinear covariance equation on [205 parameters](results/bounded.csv), with the maximum absolute deviation approximately equal to $5.4\times10^{-15},6.7\times10^{-16},2.4\times10^{-12}$. [Segmentation Details](results/zones.csv) points to the table with starting line numbers, and adjacent rule blocks can be merged. [Three-point interpolation comparison](results/interpolation.csv) Not included in savings if the border has been crossed.

## The boundary of previous results.

[Schmiedl and Seifert](https://arxiv.org/abs/cond-mat/0701554) provides classical finite-time optimization and endpoint jump. [Plata et al.](https://arxiv.org/abs/1812.09557) discusses the stiffness limit of a single well. [Abiuso et al.](https://arxiv.org/abs/2203.00764) studies multi-dimensional quadratic systems and covariance geometry. [Monter et al.'s preprint](https://arxiv.org/abs/2603.16205) discusses the transport and circulation of particles with interactions. Here, the constraints are constant migration rate, fixed center, independent at each moment, and diagonal stiffness. The scalar variational method is the standard approach, and the derived expression on the bipartite graph, compared with the relaxed independent constraints, is the focus of this study. No prior claim of priority.

**Revisiting the unification problem.** The lower bound of time must be specified with available control and maintained information structure. Only the information distance to the endpoint does not determine the achievable time. Even with the complete distribution evolution, one must know the diagonal scaling of the migration rate for physical time. No derivation of the nature of time or subjective passage.
