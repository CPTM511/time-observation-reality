# Phase pulses and propagation laws

**Appendix I.2: Short-Time Inverse Problem, Single-Point Reconstruction, and Counterexamples to Noise Reconstruction**

[Density spectrum classification](density-spectrum.md) leaves the possibility of an overall negative sign. Here, the intervention is implemented with a clearly defined phase. The first option changed only one point and the second changed phase at two points and repeated five times. Assume that the spatial position, phase direction, and readout time of the door are precisely marked.

## 1: It is known that a segment occupies an arc.

One matrix $C_{ij}=\langle c_j^\dagger c_i\rangle$ is known and translation invariant. The initial state is at rest before measurement, and subsequent single-particle generators $H_{ij}=h_{i-j}$, $h_{-r}=\overline{h_r}$ allow for a superposition transition. Assume $h_r=0$ for all $|r|>R$, and fix $h_0=0$. The addition of a scalar does not affect the density. Finite-period chain with length $L>4R$. If only the local density is considered, a local phase reference must be agreed upon, and this is included in $C$ and the control labels.

When the continuous model occupies a segment of length $2k_F$ and center $q_c$, $j\ne0$ has $C_j=C_{j0}=e^{ijq_c}\sin(jk_F)/(\pi j)$. If $k_F/\pi$ is a reduced fraction, let the denominator be $q$, and all non-zero $q$ multiples are not visible from the initial coherent state. If there is no reason, then there is no distance that has disappeared. When the finite-period chain is filled with a continuous number of $m$ momentum, by geometric progression and analogy, $q=L/\gcd(L,m)$. The situation of the extremes and the extremes is excluded.

The non-zero distance of $C_j\ne0$ is denoted as visible distance. The following is a multi-digit structure that only needs to disappear from a distance and therefore applies to other translation invariant states with the same zero structure.

## 2 A single origin phase, two initial derivatives

Apply $e^{i\phi n_0}$, let $\alpha=e^{i\phi}-1,\ W=e^{-itH},\ w_j=W_{j0},\ g_j=(WC)_{j0}$. The phase is given by $D=I+\alpha|0\rangle\langle0|$ in the unified space. The local occupation change at the origin is given by:

$$
Y_j(t)=(W D C D^\dagger W^\dagger-C)_{jj}
=2\operatorname{Re}(\alpha w_j\overline{g_j})+
|\alpha|^2 C_0|w_j|^2.
\tag{12}
$$

Up to second order, $j\ne0$ is given by:

$$
\begin{aligned}
Y'_j(0)&=2\operatorname{Re}(-i\alpha h_j\overline C_j),\\
Y''_j(0)&=4\operatorname{Re}(\alpha h_j\overline{(HC)_{j0}})
-2\operatorname{Re}(\alpha(H^2)_{j0}\overline C_j)
+2|\alpha|^2C_0 |h_j|^2 .
\end{aligned}\tag{13}
$$

**Theorem I3.** takes $\phi=\pi/2$. If there is a non-zero transition on at least one visible distance, the first two initial derivatives at position $0<|j|\le2R$ can uniquely determine all $h_j$, leaving only the fixed site constants. If the vanishing distance is not considered, then first-order is sufficient. For non-homogeneous dispersion with strict single-segment filling, a non-zero visible transition must exist. Otherwise only $q$ times transition, energy spectrum will be the same after $2\pi/q$ and it is not possible to fill a non-empty anagram. Finite rings can shift the already occupied momentum by $L/q$ to refute the negation.

**Prove it.** is determined by $-i\alpha=1+i$, using the readings of the positive and negative points.
$$
h_j\overline C_j=
\{Y'_j+Y'_{-j}+i(Y'_{-j}-Y'_j)\}/4 .
$$

All coefficients of the apparent distance are known. Let $V$ be the maximum positive visibility distance with non-zero transition. Process the unknown distance $q$ in descending order of $r$, and take $j=V+r$. $j$ is visible, and $h_j=0$. Right now.

$$
(H^2)_{j0}\overline C_j=
\{Y''_j+Y''_{-j}+i(Y''_j-Y''_{-j})\}/4 .
$$

In convolution $\sum_l h_l h_{j-l}$, the two blind distances cannot be added to form a visible distance. Two visible terms are known. Non-zero mixed terms must have a blind distance of at least $r$, strictly greater than $r$, and exactly equal to $2h_V h_r$. Thus, it can be substituted into the shortest blind distance. Chain length condition excludes the convolutional loop. Proof.

**Half-filled special simplification.**: If the coefficients are all real, distinguish the two mirror images, let $O,E$ be the maximum non-zero odd distance and even distance. Take $\phi=\pi,j=O+E$, then

$$
\lim_{t\downarrow0} \frac{Y_j(t)}{t^2}
=4 h_O h_E C_j .
$$

The distant early signal inverts in phase in conjunction with all even-distant coefficient. Without a dipole moment, the candidate would coincide. For the most recent neighbourhood plus adjacent model, the primary textual (4) entry is easier to read.

### 2.1 When can you use no guidance

**Theorem I4.** is fixed with a finite $R,C$, and the Euclidean norm of the transition coefficient vector $v$ is known to have a positive lower bound. There exists an $t_0>0$ such that, for any fixed $0<t<t_0$, the measurement of the occupation change in two delayed states at $t,2t$ is sufficient to uniquely determine all transitions. If the magnitude of the matrix element on the maximum possible visible distance $V_{\max}$ has a positive lower bound, then one can measure $t$ with a delay. All results are precise readings. Existence of constants such that the original occupation error is amplified to at most $O(t^{-2})$, and non-zero elements of $C$ or negligible visible transitions are not given a unified constant.

**Prove it.** The derivative mapping has a consistent lower bound. The coefficient vector for the blind distance is $z$. The first order of all visible points derivative to $v$ is linear injection, and second order derivative can be written as $P(v)+T(v)z$, because the volume of blind distance and blind distance in mode (13) is zero in the visible point. $T(v)$ has real and imaginary parts. As long as $v\ne0$, the maximum distance of I3 indicates that $T(v)$ has no core. By compactness, the minimal singular value is positive and consistent with the prescribed set. Control the difference of $v$ between the two models, and use the boundedness of $P,T$ and $z$ to control the difference of $z$, leading to a certain $m>0$ such that the derivative mapping outputs a distance at least $m$ times the input distance.

Subsequently, the derivative is mapped into a linear combination of actual measurements.

$$
\left(\frac{4Y(t)-Y(2t)}{2t},\
\frac{Y(2t)-2Y(t)}{t^2}\right).
$$

The difference between the combination and the derivative mapping, as a function of the coefficient vector, is equal to Lipschitz, and $O(t)$ is a constant. For example, $\operatorname{ad}_H(A)=[H,A]$ on the sphere with parameter set $2\|H\|\le B$. The difference between the $n$ th order nested commutator of the two models acting on $DCD^\dagger$ is at most $2nB^{n-1}\|\Delta H\|$, derived by successive substitution and $\|C\|\le1$. So the difference between the three steps is the most.
$2|t|(e^{B|t|}-1-B|t|)\|\Delta H\|$.
Due to $\|\Delta H\|\le2\sqrt R\,\|\Delta h\|_2$ (only positive distances), two times can be substituted. Let $t$ be less than $m/2$ to preserve a monic and consistent inverse.

If $V_{\max}$ is known to be non-zero, then the minimum blind distance $q$ is such that $V_{\max}+q>R$ holds. All backward points are outside the direct transition range, hence the first-order term is zero. $Y_j(t)/t$ for the visible point range, $2Y_j(t)/t^2$ for the external regeneration point, same certificate. At this point, skip the second group if there is no blind distance. Proof.

**Important distinction.** proves that the comparison is between two exact finite-time models. It does not guarantee the direct use of finite differences as a derivative can be unbiasedly recovered, nor does it guarantee that any numerical optimizer will find the correct solution. The actual design involves trade-offs between high-order truncation error, instrument noise amplification, and large delay ambiguities. In [Pressure testing](results/delays.csv), the median number of six single-time sets of zero noises to be added to the initial delay in 2 to fit the maximum coefficient error is approximately 0.492. The error reaches approximately 47 when the delay 0.005 and the standard deviation of the additional occupied noise $10^{-4}$ are considered. This number reveals the failure in solving and cannot be used to determine whether a genuine transition is large or unsolvable in information theory.

## 3 Another issue is the fixed time but varying initial mask.

Now, $\theta,-\theta$, $\theta_l=2\pi l/5$, and $0\le l<5$ may be added simultaneously at the origin and at point $r$. Let $n_j^{(r)}(t;\theta_l)$ represent the occupation number. The matrix form of the diagonal phase terms, (12), before expansion, strictly gives the five-point discrete Fourier projection.

$$
\frac15\sum_{l=0}^4 e^{-2i\theta_l}n_j^{(r)}(t;\theta_l)
=C_{0r}\,w_j\overline{w_{j-r}}.
\tag{14}
$$

The remaining terms contain only $0,\pm1,-2$ harmonics. This group of projections is guaranteed to be computable, and it is not proven to be the minimal number.

### 3.1 The uniqueness of the infinite chain in the absence of noise

The physical colour of the **Theorem I5.** unlimited translation invariant chain is continuous and cycled. $C_{01}\ne0$ Known. Take a fixed $t>0$ and if each $w_j(t)$ is not zero, the only full density map for $r=1$ alone is to give the whole color spread to a constant. The precision must be taken to infinity, and it cannot be directly applied to a finite window.

**Prove it.**: If another column $w'_j$ produces the same adjacent product, the proportion $w'_j/w_j$ is the same at all points, and the modulus is $y,y^{-1}$ in even and odd positions respectively. Excluding the common phase. Command $f(q)=e^{-it\varepsilon(q)}$, $E=[f(q)+f(q+\pi)]/2,\ O=[f(q)-f(q+\pi)]/2$. These continuous functions extract even and odd distances. Two sets of unitary propagation.

$$
|E|^2+|O|^2=1,\quad
y^2|E|^2+y^{-2}|O|^2=1,\quad
\operatorname{Re}(E\overline O)=0 .
$$

If $y\ne1$, then $|E|,|O|$ is a non-zero constant. $O/E$ is continuous on the circle and can only take two opposite purely imaginary values, hence a constant. However, the scale changed after $\pi$, in contradiction. So $y=1$. $f$ is known to the overall phase. The difference in the real dispersion curves, denoted as $2\pi/t$, is a constant on the connected circle. Proof.

The colour of type (1) spreads at $\lambda\ge0$ only at $q=\pi$ and at $\lambda<0$ only at $q=0$. For each $j$, $w_j(t)$ is an entire function. Take imaginary time to concentrate the weights at this unique extremum, divide the $j$ term by the 0 term, and the limit becomes a phase with modulus one, hence it is not identically zero. Each zero-point collection for $j$ is available at most and when combined at most. The existence of this reason provides no lower bound in numerical terms.

**Actual fragility.** If the trailing error is not controlled when dividing sequentially by adjacent products. In the 2,046 grid window simulation, the numerical value of each product is less than $2.8\times10^{-16}$ in error. In the 336 group window, delay and noise configuration, 117 failed to obtain a reliable non-zero divide or positive scale, while the rest remained to be subject to significant errors. See for example [Five-phase experiment](results/five_phase.csv). One cannot consider a candidate selected numerically as a success in restoration.

### 3.2 The finite ring where the amplitude is not divided by a distant amplitude

Half-filled ring $L=4l+2$ measures five images using each odd spacing $1,3,\ldots,L/2$. Reverse spacing by conjugate peacefully gets. All $C_{0r}$ are non-zero, and the expression (14) directly forms the matrix $Z=w_{\rm even} w_{\rm odd}^\dagger$. Command $P=\|w_{\rm even}\|_2^2$. At the measurement time satisfying $t\,\operatorname{diam}(H)<\pi/2$, all spectral phases lie on an arc of length less than $\pi/2$, hence $|w_0|>1/\sqrt2$ and $P>1/2$. If there is at least one non-zero odd distance transition, then the odd block cannot be all zero, otherwise $f(q)=f(q+\pi)$. The short arc condition will then force all odd distance transitions to disappear. And...

$$
P=\tfrac12(1+\sqrt{1-4\|Z\|_2^2}).
$$

Take the left and right singular vectors with non-zero singular values, multiply them by $\sqrt P,\sqrt{1-P}$, and obtain the column $w$ at the common phase. Apply Fourier transformation, then compute the principal value differences of each spectral phase relative to the same reference momentum, ensuring that the short arc does not exhibit $2\pi$ mode overlap. This implies the determination of all discrete energy differences.

The method is not divided by an unknown pointwise weak amplitude. It still requires $C$ calibration and is sensitive in the case of $\|Z\|$ being too small or approaching 1/2. If the single error is no more than $\epsilon$, the error in the half-filled case is no more than $|C_{0r}|\ge1/L$, and the matrix error operator norm caused by the sequential division is no more than $L^2\epsilon/2$, this upper bound indicates that increasing the ring also incurs a cost. [Numerical records](results/cross.csv) covers four times the amplitude of complex transition rings in 24. When additional noise is absent, the maximum spectral error is less than $3.16\times10^{-13}$. The maximum spectral error is approximately 0.124 when the error is uniformly distributed over $\pm10^{-4}$.

## 4 is related to the existing methods.

Short-term derivative learning has been investigated by [Zubida et al.](https://arxiv.org/abs/2108.08824), and local quenching spectroscopy has been studied by [Villa et al.](https://arxiv.org/abs/2007.08381). Reconstructing the initial state from density records under the given dynamics can be referenced to [Gluza and Eisert](https://arxiv.org/abs/2005.09000). The unknown quantity is the dynamics itself, with the initial state being a correlation as input. The condition is an accurate one-size-fits-all evolution, a shift of symmetry and known masks. Interactions, unknown mixing channels, time-varying parameters, and non-unitary readouts may all render the above inversion invalid.

[Return to the propagation counterexample](counterpropagation.md) · [Re-calculation and Evidence](replication.md)
