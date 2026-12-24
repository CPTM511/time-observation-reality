# R2 · Optimal direction for a finite set of readouts

The resources are **Different binary measurement settings number** and $k$, and each setting can be repeated many times. Continue [Two models for R1 and visibility](common-fringes.md). Without reversing the antipode, allow each setting to have a different deviation. Given that the fidelity of each reading method is at least $f$, what is the lowest upper bound on the classical visibility? Quantum models at least reach $f$ on the same table. The optimal table ensures that each term is equal to $f$, and thus, under fixed quantum upper bounds, the maximum difference is determined. Optimize $f$ to obtain the table below.

|Read $k$|Quantum Visibility|Classical recording limit|Maximum spacing|
|---:|---:|---:|---:|
| 1 |Any|Equal to the quantum upper limit| 0 |
| 2 | 0.500000 | 0.250000 | 0.250000 |
| 3 | 0.545328 | 0.264665 | 0.280663 |
| 4 | 0.559588 | 0.268936 | 0.290652 |
| 6 | 0.569320 | 0.271750 | 0.297570 |
| 8 | 0.572641 | 0.272691 | 0.299950 |
|All| 0.576848 | 0.273868 | 0.302980 |

Four reading methods have obtained approximately 96% of the ideal spacing for the infinite reading method. Excessive increases in settings will occupy the repeated occurrences for each variant. [Noise suppression and finite sample size](noise.md) uses another target. The above represents the derivation of this project, and the priority of the literature has not been confirmed. See [Itemized results](results/peaks.csv).

## 1: The formula for the optimal direction.

Take $0<f<1,\ D=\sqrt{1-f^2},\ r=\arcsin f$. Two marked states can take the vector Bloch and $(\pm D,0,f)$. In the direction
$(\cos x,0,-\sin x)$ double projection, light on probability

$$
p(x)=\tfrac12(1-f\sin x+D\cos x),\qquad
 q(x)=\tfrac12(1-f\sin x-D\cos x).
$$

There is root fidelity on $-r\le x\le r$ at $f$. Definitions

$$
w(m)=\sqrt{f^2-\sin^2 m},\qquad
 L(x,y)=2\sin((y-x)/2)\,w((x+y)/2).
$$

The agreement to use the points parameter $K(m)=\int_0^{\pi/2}(1-m\sin^2 v)^{-1/2}dv$ and $E(m)$ is the corresponding category II full ellipse component. Let $J_g(q)=g\operatorname{sn}(q K(g^2)\mid g^2)$ be defined as $J_g(q)=g\sin v$, where

$$
\int_0^v(1-g^2\sin^2 u)^{-1/2}du=q K(g^2).
$$

Some reference books use modulus, and in this work, the square of the modulus is used as the parameter in $K,E,\operatorname{sn}$.

When **Theorem.** and $k\ge2$ are true, take the unique $g\in(0,1)$ that satisfies $J_g(1-1/k)=f$. Sequentially taken.

$$
x_j=\arcsin J_g((2j-k-1)/k),\qquad j=1,\ldots,k .
$$

$x_1=-r,x_k=r$ The classical upper bound, $C_k$, and its derivative with respect to $f$, and all reading limits are given.

$$
\boxed{\quad C_k=\tfrac12\sum_{j=1}^{k-1}L(x_j,x_{j+1}),\qquad
 C'_k=kJ_g(1/k),\qquad C_\infty=E(f^2)-(1-f^2)K(f^2).\quad}
$$

$C_1=f$. $f=0,1$ takes a continuous limit on both ends. Symmetry ensures that, if there is a credible commitment to the reversal of the symmetry, then only $2k$ of the optimal angles in the $k$ optimal readings may be taken, with the optimal value being $C_{2k}$. Without this commitment, the other half requires a practical test.

## 2 converts any binary reading into a support line.

Switching on and off the lights exchanges $p\ge q$. Here's a watch R1 of $H(t)$ Zero, $-2t$ and $p-q-(p+q)t$ Three straight lines. Any allowable table can read the pure state of the same pair of inner products $f$. All lines are located in

$$
G(t)=\sqrt{D^2+f^2t^2}-t,\quad -1\le t\le1
$$

Down there. Directly proved as the sum of the positive eigenvalues of $(1-t)\rho_+-(1+t)\rho_-$, maximizing the effect of two-variable. The two eigenvalues are $-t\pm\sqrt{D^2+f^2t^2}$. This is the standard binary quantum discrimination.

Any line allowed to be subject to a line by point of an $G$, with the two minimum gaps, with the end point being single derivative. The elevation of a straight line to a tangent can still be determined by physical methods, with the point of contact $t=(D/f)\tan x$ and the tangent line $D\cos x-(1-f\sin x)t$. Increase the convex order by increasing the slope, and decrease or maintain $V_C$. Therefore, only $k$ angles need to be optimized. An additional distinct point can be introduced to strictly increase the envelope on the open interval, strictly decrease the expectation of the strictly concave function $\sqrt{1-t^2}$, and thus the optimal design does not require repeating the cut-off.

For increasing angles, the adjacent line intersects at $t=(D/f)\tan((x+y)/2)$, and the mass corresponding to R1 is $f(\sin y-\sin x)/2$. Multiply by $\sqrt{1-t^2}$ to obtain $L/2$. The contributions at the leftmost, rightmost, and baseline intersections are respectively $(f+\sin x_1)/2,(f-\sin x_k)/2$. Therefore, the general design satisfies.

$$
2V_C=2f+\sin x_1-\sin x_k+\sum_jL(x_j,x_{j+1}).
$$

## 3 Why are these angles considered globally optimal?

Write $m=(x+y)/2,\ \delta=(y-x)/2,\ x<y$. Directly differentiating.

$$
\partial_{\sin y} L=\frac{f^2\cos\delta-\sin m\sin y}{w(m)\cos y}.
$$

The absolute value of the derivative is less than 1. The split-square square minus molecule square equals
$D^2(f^2\cos^2\delta-\sin^2m)>0$, because $|m|+\delta\le r$. Similarly, on the left. Therefore, the two outer angles are strictly improved at $-r,+r$.

Set $u(x)=\operatorname{artanh}((D/f)\tan x)$. The midpoint of the region $y$ is different from the midpoint of the region $m_-,m_+$. This can be written as $f\cosh u(m)-D\tan y\sinh u(m)$. The derivative of the interval on the right with respect to the left is the negative of the corresponding expression. First-order conditions are equivalent to

$$
2u(y)=u(m_-)+u(m_+).
$$

Reutilization
\(
 \sinh(u(y)-u(m))=fD\sin(y-m)/[w(y)w(m)]
\)
Each string shares a constant.

$$
\lambda=\frac{\sin((y-x)/2)}{w((x+y)/2)}.
$$

It strictly increases with the right end and strictly decreases with the left end. The symbols to be verified after differentiation are $f^2\cos\delta-\sin m\sin y>0$ and the expression obtained by replacing $y$ with $x$, both derived from $|\sin m|<f\cos\delta$. The maximum on the entire interval is 1. If two different constants begin from the same leftmost angle, then each subsequent angle for the larger constant is strictly larger, and neither can reach the rightmost angle at the $k$ -th angle. Closed sets must contain extreme points, and points with repeated values and points with non-terminating values have been excluded, therefore the found solution is unique and optimal. Refraction remains a decomposition, with the right-and-right symmetry being rolled out. This uniqueness is for the geometry of the line, not for quantum state to achieve the only.

## 4 Why do elliptic functions appear?

The simplification of the string condition yields.

$$
(1+\lambda^2)\cos x\cos y+(1-\lambda^2)\sin x\sin y
      =1+(1-2f^2)\lambda^2 .
$$

Command $g^2=f^2(1+D^2\lambda^2)$. The square of the partial derivative of the left-hand side with respect to $y$ is equal to $4\lambda^2(g^2-\sin^2 x)$, and the expression for $x$ is exchanged with $x,y$. There are lines along the same $\lambda$ curve

$$
\frac{dy}{\sqrt{g^2-\sin^2 y}}=\frac{dx}{\sqrt{g^2-\sin^2 x}} .
$$

Let $A(x)$ be the corresponding integral from 0 to $x$, and $A(y)-A(x)$ is invariant along the curve. Due to the strict monotonicity mentioned above, the curve is a continuous graph within the feasible domain, crossing the symmetric chord. The symmetry of the string endpoint is $\pm\arcsin(f\lambda)$, and the distance is $2B,\ B=A(\arcsin(f\lambda))$. When $k=2$ is left with this string, the conclusion follows directly.

Replace $\sin x=g\sin v$ by [Jacobi addition formula](https://dlmf.nist.gov/22.8) available $\mathrm{sn}(K-B)=\mathrm{cn}(B)/\mathrm{dn}(B)$, with parameters $g^2$. And...

$$
[g\,\mathrm{sn}(K-B)]^2=\frac{g^2-f^2\lambda^2}{1-f^2\lambda^2}=f^2 .
$$

$A(r)=K-B$ therefore. While $k-1$ string gives $A(r)=(k-1)B$, thus leading to $B=K/k$. This provides all angles in the theorem, $f\lambda=J_g(1/k)$. For fixed $0<q<1$, $J_g(q)$ is strictly increased from 0 to 1, because the integral density after normalization increases with $g$, with an increment of likelihood ratio, with the points moving to the right and with $K$ spreading at 1. Therefore, solving $g$ is a monotonic single-variable problem.

## 5: Maximum spacing and the marginal gain from increased reading.

First-order derivative of the angle is canceled, each term $\partial_f L=2f\lambda$. At the right end, $y=r$ and $\partial_{\sin y}L=f\exp[-u(m)]=f\lambda$. The last equation comes from $\exp[-2u(m)]=\sin(r-m)/\sin(r+m)$ and $r-m=\delta$. The left end has the same net contribution, therefore $C'_k=k f\lambda$. This is a strictly increasing function from 0 to $k$, hence the optimal $f$ is uniquely determined by $kJ_g(1/k)=1$. For example, $k=2$ gives $C_2=f^2$.

All tangent lines form $G$, and the integral of the slope jump includes the endpoints $\sqrt{1-t^2}=0$. Inline $t=(D/f)\tan x$, $G''(t)dt=f\cos x\,dx$, yes

$$
C_\infty=\tfrac12\int_{-1}^1\sqrt{1-t^2}\,G''(t)\,dt
         =\int_0^r w(x)dx
         = E(f^2)-(1-f^2)K(f^2).
$$

The dense accumulation of tangent lines is given the same limit. Even though there are many outputs from a single reading, any event is subject to $G$, and thus, the infinite reading process holds the same validity for any finite result set. By [The derivative of the complete elliptic integral.](https://dlmf.nist.gov/19.4), $C'_\infty=fK(f^2)$. Global maximum spacing $0.302979872762\ldots$ occurs at $f=0.576847932623\ldots$.

**Asymptotic accuracy.** is fixed at $f<1$, then

$$
C_k=C_\infty+\frac{f^2(1-f^2)K(f^2)^3}{6k^2}+O(k^{-4}).
$$

To demonstrate, write $K=K(f^2)$. Substitution of $\sin x=f\lambda z$ gives

$$
B=\lambda\int_0^1\frac{dz}{\sqrt{(1-f^2\lambda^2 z^2)(1+(D^2-z^2)\lambda^2)}}
  =\lambda+\frac{2f^2-1}{3}\lambda^3+O(\lambda^5).
$$

$K(g^2)=K+\frac12 C_\infty\lambda^2+O(\lambda^4)$. On $0\le f\le f_0<1$, $g^2\le f_0^2(2-f_0^2)<1$, and $B$ is at least $\lambda/\sqrt2$, therefore $\lambda=O(k^{-1})$; the above expansion is consistent within this range. Substitute $k B=K(g^2)$ into the equation.

$$
C'_k=fK+\frac{f}{k^2}\left(\frac{C_\infty K^2}2+\frac{(1-2f^2)K^3}3\right)+O(k^{-4}) .
$$

Brackets multiplied by $f$ are exactly derivative of $f^2D^2 K^3/6$. Both sides are marked by zero points. The $k$ is a set number; if the number of strings is changed to $k-1$, the leading coefficient remains the same, but the higher-order residuals increase.

## 6 Cross-validation and boundary conditions

1. [Cut the line to push](design.py) moves from center to line, and uses a last-chord error to reach $\lambda$. Construct posterior lines for 120 combinations using two rows of tables, ensuring an absolute difference of at most $5.28\times10^{-14}$ from the maximum absolute value formula, and include 1 to 1024 settings and a verification of the reversal commitment. See [Angle](results/angles.csv) and [Optimal value](results/optimal.csv). [String number normalization](results/limit.csv) is retained for the initial limit check.
2. [Another algorithm](elliptic.py) Independently produces an angle from an ellipse function, 112 the maximum deviation in the group and string method $3.47\times10^{-14}$, within the value fraction and resolution derivative error $8.38\times10^{-8}$. The relative deviation of 1024 settings using $k^2$ recovery is lower than $1.82\times10^{-6}$. See [Numerical records](results/elliptic.csv).
3. For each of the 2 to 6 settings, treat all the on/off states of the $2^k$ types as unknown common records, and determine the distribution of $x_b,y_b$ on the two paths, matching the marginal distributions, and maximizing $\sum_b t_b$, subject to $\|(x_b-y_b,2t_b)\|\le x_b+y_b$. Allowing the random numbers to be drawn in advance for each variant, this discretization is lossless. Fully unutilized linear or angular optimality. Optimal tables, random angles, arbitrary tables, and tables with zero grids are 160 in number. The maximum deviation from second-order cone solutions and linear methods is $7.33\times10^{-9}$, as detailed in [Case-based error](results/direct.csv). The value is double precision, there is a float error, and it cannot replace the symbol certificate.

The conclusion depends on reliable qubits, identical preparation, and single-round marginal comparison. It does not restrict any classical simulator that is not constrained by quantum complementarity. The priority of optimality still requires verification against the literature on statistical experiments, finite quantum measurements, quantum guidance, and elliptic curve integrals. There are already [Quantum verification region's conical approximation](https://arxiv.org/abs/2309.16153) -plus problems. No claim of originality is made here.
