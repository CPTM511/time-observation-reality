# The inverse problem for density spectra

**Appendix I.1: Free Fermi Sea, First Two Frequency Moments, and Remaining Symmetry**

[Counterexamples for two chains.](counterpropagation.md) leaves a question open. Only a coincidence exists between the two measurements, or can they be classified exhaustively?

**Check the new boundary.**: The particle-hole representation of the dynamic structural factor is a standard result, as exemplified in [Pereira, near the 3 section.](https://arxiv.org/pdf/0706.4327#page=5). Learning from dynamic structural factors and their frequency torque Hamiltonian has a direct precedent, [Paul, Schuster and Alicea](https://arxiv.org/abs/2611.15859) proposing high temperatures, strong fields and fluctuations dissipation programmes. Determining the locality of the Hamiltonian via a single eigenstate can be referred to as [Qi and Ranard](https://arxiv.org/abs/1712.01850). The specific problem addressed in this paper is a known filled arc of free fermions at absolute zero temperature. Only allow density measurements, derive the global solution under known arcs, and analyze the stability of separation of odd and even jumps on finite cycles. The following text does not require a disjunctive assessment of the aforementioned precedents.

## 1: infinite chain, only small positive momentum transfer.

Real, real-analytic, $2\pi$ -periodic dispersion $\varepsilon(q)$. It is not required to be an even function. Zero temperature occupies a known arc $(q_L,q_R)$, where the energy is strictly less than the chemical, except for the endpoint, where the power is more than $0<q_R-q_L<2\pi$. Equivalent momentum origin can be first fixed. If the position of the arc is unknown, the density reading alone cannot distinguish between the total volume equals, and a regular selection must be added.

The structural factor with no elastic peak at positive frequencies.
$$
S(p,\omega)=\int_{-\pi}^{\pi}\frac{dq}{2\pi}n(q)[1-n(q+p)]\,
\delta\big(\omega-\varepsilon(q+p)+\varepsilon(q)\big),\qquad
M_j(p)=2\pi\int_0^\infty \omega^j S(p,\omega)\,d\omega .
$$

$M_1,M_2$ is a function of $p$. The required data includes frequency scale, and an external clock has been used. The formula is derived from density Fourier fractions that bring a particle from $q$ to $q+p$, which only takes up the empty state and contributes to each other's orthogonal. Yeah.
$0<p<\min(q_R-q_L,2\pi-q_R+q_L)$, only the length $p$ near the right end participates in the transition. Take

$$
A(x)=\frac{\varepsilon(q_R+x)-\varepsilon(q_R-x)}2,
\quad B(x)=\frac{\varepsilon(q_R+x)+\varepsilon(q_R-x)}2-\varepsilon(q_R).
$$

**Theorem I1.** knows $M_1,M_2$ on any open interval touching 0 at a nonzero momentum, and beyond a constant, the dispersion is at most two. The value is not equal to half. At half-filling, another candidate is $-\varepsilon(2q_R-q)$, plus an arbitrary constant. If $B=0$, then two candidate particles coincide. If $B$ is non-zero, then no further distinction can be made between any even-order central density correlations.

**Prove it.** denotes the final momentum as $q_R+x$, and the initial momentum as $q_R-(p-x)$. $A(x)+A(p-x)$ in energy differentials for $x=p/2$ symmetry, $B(x)-B(p-x)$ objection. The cross product is zero. So...

$$
\begin{aligned}
M_1'(p)&=2A(p),\\
F(p)&=M_2(p)-\int_0^p[A(x)+A(p-x)]^2\,dx\\
&=\int_0^p[B(x)-B(p-x)]^2\,dx .
\end{aligned}\tag{6}
$$

If two candidates, $B,\tilde B$, provide the same $F$, let $u=B-\tilde B,v=B+\tilde B$.
$\int_0^p[u(x)-u(p-x)][v(x)-v(p-x)]\,dx=0$.
If neither is zero, the first non-zero Taylor item is $r,s\ge1$ because it is not constant at the point of origin. The coefficient of $p^{r+s+1}$ in the above expression is equal to the product of two non-zero leading coefficients.

$$
\int_0^1[y^r-(1-y)^r][y^s-(1-y)^s]\,dy>0
$$

The positive integral factor, therefore, cannot be zero. So $B=\pm\tilde B$. The analytic continuation to the full band. Negative corresponds to a reflection about $q_R$ followed by a change in the energy sign. To ensure that the original entire segment remains in its original position, it must be equal to the supplementary arc, i.e., exactly half-filled. At this time, the real-space particle-hole transformation $c_j\mapsto e^{2iq_R j}c_j^\dagger$ preserves the occupation state and inverts the central density, and the remaining discussion is derived from the main text (2).

Two restrictions cannot be omitted. Only a few **Limited** derivative s near zero are known, and the random parsing function cannot normally be restored. If only the function is infinitely differentiable, then the dispersive effects can be modified within the region outside the endpoints, while the occupation remains unchanged, and all transitions within small momentum intervals are unaffected. The uniqueness of the analytic extension is not guaranteed to ensure the stability of noisy data.

## 2: Evenly symmetric, half-filled, and known finite transition distance.

Take $\varepsilon(q)=c_0+\sum_{r=1}^R c_r\cos(rq)$, Fermi points to $\pm\pi/2$, and make $M=\lfloor R/2\rfloor$. The constants of variation do not affect the equation (6). Write in this section

$$
A(x)=\sum_{r\le R,\ r\ {\rm odd}} a_r\sin(rx),\quad
a_r=(-1)^{(r+1)/2}c_r,\qquad
B(x)=\sum_{m=1}^M b_m\cos(2mx),\quad b_m=(-1)^m c_{2m}.
$$

$B$ differs from the one defined in the previous section by a constant. Take $J>\max(R,4M)$ and $p_j=j\pi/J,\ 0\le j\le J$. Two types of available data are available.

- **Continuous belt.** takes the infinite chain frequency in the above grid, and the formulas $\delta=0$ and $\delta/\sin(r\delta)\to1/r$ are satisfied.
- **Finite ring.** $L=2J$, $J$ odd. With periodic boundary conditions, the two Fermi points are not on the allowed momenta. $\delta=\pi/J$. Replace each integral with the midpoint sum using weights $\delta$ and $x_l=(l+1/2)\delta,\ 0\le l<j$. This is the exact particle-hole spectrum of the ring, without approximating the numerical values as physical laws for finite systems.

**Theorem I2.**: Both classes of grid data uniquely determine all odd-distance coefficients and the equivalence class of even-distance coefficient vectors under overall negation.

**Construction and proof.** is directly given by the first moment.

$$
M_1(p)=\sum_{r\ {\rm odd}}a_r\frac{\delta}{\sin(r\delta/2)}(1-\cos rp).
\tag{7}
$$

Using the half-wave rectified cosine orthogonality to find all $a_r$. According to equation (6) or the midpoint, and subtract the known portion. Amounts received are satisfied

$$
\begin{aligned}
F(p)+F(\pi-p)&=\pi\sum_{m=1}^M b_m^2(1-\cos 2mp),\\
F(p)-p\sum_{m=1}^M b_m^2(1-\cos 2mp)
&=\sum_{\ell=1}^{2M} d_\ell\sin(2\ell p).
\end{aligned}\tag{8}
$$

The first line combines the parity of $B$ and the periodicity of $\pi$ to form a complete period of $\int_0^\pi[B(x)-B(p-x)]^2dx$, using orthogonality. The midpoint and the same principle hold. Second line can be verified item by item. Bilinear form
$\mathcal B(f,g)=\int_0^p[f(x)-f(p-x)][g(x)-g(p-x)]dx$ is written in the middle of $\cos(2mx)$. Cross-check $s_m=\sin(2mp)$, $m>n$

$$
\mathcal B_{mn}=\frac{\delta}{2}
\left[
\frac{s_{m+n}-s_m-s_n}{\sin((m+n)\delta)}
+\frac{s_{m-n}-s_m+s_n}{\sin((m-n)\delta)}
\right].
\tag{9}
$$

Diagonal List
$p(1-\cos(2mp))+\delta(s_{2m}-2s_m)/(2\sin(2m\delta))$.
This is the sum of the cosines. Discrete cases are used.
$\delta\sum_{l<j}\cos(2r x_l)=\delta\sin(2r p_j)/(2\sin(r\delta))$. Each cross column in $F$ is counted as $2b_m b_n$.

The grid is sufficient to invert the cosine and sine of the expression (8) separately. First obtain $b_m^2$, then obtain all $d_\ell$. If $b$ is zero, then the task is completed. Otherwise, let $L_0$ be the largest non-zero index, and choose the sign of $b_{L_0}$ arbitrarily. The sine terms of all $\ell>L_0$ are only due to the sum frequency contribution.

$$
d_\ell=\frac{\delta}{2\sin(\ell\delta)}
\sum_{m+n=\ell} b_m b_n .
\tag{10}
$$

From $\ell=2L_0-1$ to $L_0+1$ gradually. $2b_{L_0}b_{\ell-L_0}$ is only known at each time, so the remaining coefficients are determined in turn. The reversal of the sign of all even distance terms does not affect the reading. Proof.

### 2.1 Identifies the rank and error.

Extends $b b^T$ to any physical symmetry matrix where the observational linear map is 1 and $M\ge2$ $3M-3$ at $M=1$. The following is proven. The first line of (8) isolates $M$ diagonal terms. The cross-column contains only the sine frequency of $1,\ldots,2M-1$. The first step of the extension to successive $p$ is zero in 0. In finite rings, the value at $p=\delta$ is zero, as there is only one point. The use of a third-order derivative at 0 is zero, as each cosine difference is $O(p^2)$ and the integral of the product is $O(p^5)$. This provides two independent linear constraints, hence the rank is at most $2M-3$. In reverse, select a distinct positive indicator for each $3,\ldots,2M-1$. From equation (9), they have different maximum frequencies and are linearly independent.

At **Direct consequence.** separation distances $M\le3$, the entire matrix can be linearly determined, and the maximum positive eigenvalue is used to restore the vector and determine its direction, which is indefinite. $M\ge4$: The relaxation of this step does not affect the uniqueness of the original rank-one constraint, and the unique sign class can still be determined.

Let $G(b)$ be the entire $F$ grid vector. Fixed $M,J$, with $\kappa>0$

$$
\|G(b)-G(b')\|_2\ge
\kappa\|b-b'\|_2\|b+b'\|_2 .
\tag{11}
$$

Any non-zero two-dimensional vectors $u,v$ provide a non-zero $\mathcal B(u,v)$. If it is zero, then $b=(u+v)/2,b'=(v-u)/2$ and I2 contradict each other. Prove the minimum on the direct product of two unit spheres. After ignoring the overall sign, the vector error is at most the square root of the data error divided by $\kappa$. When at a distance $b=0$, switch to local linear boundary. Approaching zero, the second-order symmetry, the square root cannot be consistent. The conclusion refers to the table after removing the contribution of the odd distance. The error in the quadrature must first be processed by the formula (7) and the known quadratic terms. It is not guaranteed that $\kappa$ possesses a unified lower bound when the upper limit is increased.

### 2.2 reveals the issues in the actual calculation.

[260 example](results/moments.csv) includes 240 finite cycles and 20 direct continuous integrals. The coefficient deviation within the same symbol class is within $1.95\times10^{-9}$. The maximum difference between the two mirrors is less than $2.67\times10^{-15}$. For [10 G and 18 G](results/many_moments.csv), the Hamiltonian and density models are also constructed directly in the complete fixed particle number space with 252 and 48,620 configurations, respectively. The maximum difference between the frequency modulation and the single-particle program is less than $2.46\times10^{-13}$.

**The recursive method may amplify small errors.** is subjected to a six-order model with $(c_1,\dots,c_6)=(-1,0.125,0.026,0.04,0,-0.000006)$, and independent normal error terms of standard deviation $10^{-11}$ are added to each rectangle and each grid point. In the same group of 60 simulations, the maximum coefficient error is compared under the better side's overall sign.

|Methods|The median.|Maximum value|
|---|---:|---:|
|Divide by the last term in the recurrence relation.| 6.19 | 25.15 |
|Linear matrix solution and projection| $6.68\times10^{-11}$ | $2.54\times10^{-10}$ |

Complete [25 group pressure test](results/unstable.csv) retains such failures. The large coefficient in the first line is typically no longer consistent with the assumed conditions; the actual fitting should re-examine the occupation, all low-frequency terms, and residuals. The applicability of the second algorithm is based on the full rank of $M=3$, and this accuracy is not extended to long-distance, high-dimensional, experimental noise, or unknown interactions.

## When is 3 when there is insufficient input?

Multiple can belts, multiple occupied arcs, limited temperature, non- translation invariant or interaction will change (6). The observation window truncation directly affects the second-order moment. The intensity, frequency resolution, spectral line background, and covariance of the moment must be estimated separately. This theorem does not guarantee the recovery of any material using a few scattering peaks with finite noise. Its value is to compress a specific physical unknown quantity into a symmetry that can be eliminated by an additional intervention.

[How is a phase pulse represented by a symbol?](phase-pulses.md) · [Recalculation and precedent](replication.md)
