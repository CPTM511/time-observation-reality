# Proof at microscopic scales

Appendix A · within the model, with counterexamples E2, and numerical data listed separately E4 · 2026 on date 12 23.

This work is restricted to the infinite nearest neighbor half-filled free fermion chain. The point energy relation in continuous field theory, the known lattice model Hamiltonian order, and the positive derivation made in this study are respectively indicated. This work does not advocate the earliest proposed asymptotic formulation. The primary issue concerns how a given micro-preparation selects among its terms and when the deviation takes a definite sign.

## A1: finite size, exact relationship

### Assumptions

Natural logarithm is used. Lattice spacing, reference propagation speed $v_F$ and $\hbar$ are taken as 1 and $\{c_i,c_j^\dagger\}=\delta_{ij}$. On the infinite chain.

$$
H=-\tfrac12\sum_{j\in\mathbb Z}(c_j^\dagger c_{j+1}+c_{j+1}^\dagger c_j).
$$

Ground state is filled with $-\pi/2<k<\pi/2$, dispersion is $-\cos k$, and Fermi velocity is 1. The following text only uses local expectations and finite energy differences. The observation interval includes $j=0,\dots,N-1$. The lattice position is $j+1/2$, and the key between two adjacent lattice positions is an integer. Inter-zone compact to $\sigma_N$, its covariance

$$
C_{ij}=\int_{-\pi/2}^{\pi/2} e^{it(i-j)}\frac{dt}{2\pi}
=\begin{cases}1/2&i=j\\ \sin[\pi(i-j)/2]/[\pi(i-j)]&i\ne j.\end{cases}
$$

For any non-zero vector, the square integral of the triangular polynomial over any open arc is positive. Therefore, the logarithm is defined at the spectrum end, $0<C<I$. The Fermi-Fermi ground state satisfies Wick decomposition. Diagonalization of C results in the many-body states being independently distributed with probabilities $p_i$, since all regular order matrices are given by the determinant of these probabilities. So, why?

$$
-\ln\sigma_N=\mathrm{const}+\sum_{ij}h_{ij}c_i^\dagger c_j,\qquad
h=\ln(I-C)-\ln C.
$$

ground state C and h are real symmetric matrices. The related matrix method is described in [Peschel 2003](https://arxiv.org/abs/cond-mat/0212631).

For strictly internal non-zero real phase variables $\phi_j$, take $U=\prod_j e^{i\phi_j n_j}$. The increase in energy during the phase gate preparation is due to external input, and subsequent free evolution is conserved. The two states immediately after preparation are compared here. The time cost is defined by theoretical distinguishability and does not describe the preparation duration. Decree

$$
D_N=D(U\sigma_N U^\dagger\Vert\sigma_N),\quad
e_j=C_1[1-\cos(\phi_j-\phi_{j-1})],\quad E=\sum_j e_j,\quad C_1=1/\pi.
$$

The entropy is removed because of the unitary variation. Substitute $\langle c_i^\dagger c_j\rangle$ into the two generating elements.

$$
D_N=-2\sum_{i<j}h_{ij}C_{ij}[1-\cos(\phi_i-\phi_j)],\qquad
D_{\rm geom}=2\pi\sum_{j=1}^{N-1}e_j\,j(N-j)/N. \tag{A1}
$$

First equation is an identity. Equation two defines the continuous geometric reference frame, treating the energy on each key as concentrated at the center of the key. The symmetric pulse at position x is equal to $[x(N-x)-\operatorname{Var}_e(j)]/N$ after dividing by $2\pi E$. Energy is zero, and the ratio is not taken. Relative entropy is non-negative, and the sign of a single remote term can be negative. The monotonicity of relative entropy in the trace sense cannot be used to compare D in nested regions.

### A1: Any static fit obstacle

Let each observed edge in the undirected simple graph G be designated as $g_{ij}(1-\cos(\phi_i-\phi_j))$, with non-zero weight known. Phase can be independently selected, allowing a fixed common phase reference. Objective: $F=\sum_{i<j}a_{ij}[1-\cos(\phi_i-\phi_j)]$. F can be uniquely determined on the **All** phase by these inputs if and only if all non-edge $a_{ij}$ are zero.

Sufficiency is derived by addition. The missing edge of the necessity is ij, with phases $(\theta,\theta)$ and $(\theta,-\theta)$ at the two ends, and zero elsewhere. If a reference point must be fixed, subtract the phase at that reference point. Each observation edge has the same cosine, and the difference between F is $a_{ij}(1-\cos 2\theta)$. Let $\theta=\pi/2$ be proved. If several boundary grid points are fixed in the same phase, they should be combined into a single vertex, and the repeated edge coefficients in the target should be merged and the self-loops removed. The repeated observation of weights shall be retained only with one non-zero reading. Other preparatory groups that are not independently changeable are not included in this proposition.

For the formalism given in A1, the spectra of all subsystems and the full occupation basis distribution are invariant during preparation, and the addition of this information does not alter the proof. The 2 -th and 5 -th grid points in the eighth interval provide a strict counterexample. [Only rational number certificates](rational_witness.py) gives

$$
-0.050897751390 < D_{\rm different}-D_{\rm same} < -0.050897751389 .
$$

Here's $a_{25}=-2h_{25}C_{25}$. The precision of the certificate is not dependent on any large-scale limits, as described in the following section's commutation matrix. Any single-valued predictor's two largest absolute errors are at least 0.0254488756945. Increase the particle current through all adjacent bonds to obtain the sine of each phase difference, and multiply them along the chain to recover the phase difference modulo $2\pi$. This is only a sufficient reading scheme. If only a fixed finite set of phases is compared, less information is required.

### Exact spectral calculation and invariance

Defines zero-diagonal Jacobi matrix $T$, and the j key is $j(N-j)$. After expanding the difference $[T,C]_{ij}$, let $r=i-j$, which includes the common factor $N-1-i-j$ and the combination $(r-1)C_{r-1}+(r+1)C_{r+1}=0$. At the endpoints, use virtual edge weights 0. The off-diagonal elements of the internal matrix T are positive, and the eigenvectors are at most one-dimensional with the first coordinate non-zero. Therefore, the two share an orthogonal eigenvector basis. The interlaced symbol matrix $J_{jj}=(-1)^j$ causes $JTJ=-T$, $JCJ=I-C$, and $JhJ=-h$. The positive root of T, with the coordinate fixed at 1, yields the vector v; $p=\sum C_{0j}v_j$ can be determined. The negative root of the h is the same as the odd distance element, which is offset by the odd distance. If there are no roots, then $p=1/2$ is false. This demonstrates the symbols and pairing rules used in the two computational programs.

Code and direct multi-body calculation with high precision are presented in [Reproduction Note](reproducibility.md). This section only uses ordinary Fermi statistics. The preservation of uniqueness is subject to re-evaluation after the inclusion of phase symbols, current, or quantum coherences in the accessible input.

## A2 provides an estimate of the matrix that is sufficient for the exchange of limits.

[Eisler and Peschel 2017, the equation 14 to 26](https://arxiv.org/pdf/1703.08126) has given the spectral parameter relations and long-range matrix elements of the chain. The following should be completed uniformly and explicitly, specifying the steps for transitioning from ordered eigenvalues to operators and local perturbations. The use of the determinant asymptotic theorem is given in [Charlier and Claeys, theorem 2.1 and expression 2.8 to 2.15](https://arxiv.org/pdf/1604.08399). Provide the derivation to prevent interpreting a fixed-number asymptotic relationship as a full-spectrum consistent error bound.

Remember $Y_N=2T/N^2$, the spectra in $[-1,1]$, this is the line and boundary. The continuous function defined by the odd extension.

$$
f(B)=\int_0^B\sqrt{\frac{B-y}{y(1-y^2)}}\,dy\quad(0\le B\le1),\qquad f(-B)=-f(B).
$$

It is strictly increasing, $f(1)=2\ln(1+\sqrt2)$. We use the following conclusions.

$$
\left\|-h/N-f(Y_N)\right\|_{\mathrm{op}}\longrightarrow0. \tag{A2}
$$

### First step: The order of the two spectra is indeed the same.

Temporarily change the filling arc to $[-\omega,\omega]$, where $0<\omega<\pi$. Change the diagonal elements of T to $2(j-m)^2\cos\omega$, where $m=(N-1)/2$. From
$(r-1)C_{r-1}+(r+1)C_{r+1}=2r\cos\omega\,C_r$
The two matrices still commute. T still has a simple spectrum. If v is its original vector, $\Phi(t)=\sum_j v_j e^{i(j-m)t}$, then the guide is provided item by item

$$
2[(\cos t-\cos\omega)\Phi'(t)]'+2m(m+1)\cos t\,\Phi(t)=\lambda\Phi(t).
$$

If $\Phi$ has an k zero point in $\omega$, $k\ge1$, the lowest-order term of the equation is $-2\sin\omega\,k^2$ multiplied by the first non-zero Taylor coefficient and $(t-\omega)^{k-1}$, leading to a contradiction. Therefore, it is non-zero at the arc end.

For any non-integer circular arc, the T and C can be used as common conjugate points to translate the center of the arc. Keep the left end fixed, and change the right end. At this point, the quantity $C'$ is the outer product of vector Fourier divided by $2\pi$. If an eigenvalue for C is the same on two different T lines, a differential $[T,C]=0$, take matrix element between two lines to get $(\lambda_i-\lambda_j)C'_{ij}=0$. However, the projections at both endpoints are non-zero, leading to a contradiction. This demonstrates that C is not degenerate, and thus the pairing order within the open interval cannot be interchanged.

At the $\omega\downarrow0$ limit, press C eigenvalue from size to small number $j=0,\ldots,N-1$. By very small extreme principle, on subspace with coordinates polynomial $1,l,\dots,l^{j-1}$ orthogonal, Fourier polynomial is zero for j before the point of origin and j eigenvalue is $O(\omega^{2j+1})$. Take a convergent subsequence of normalized eigenvectors. For j vector, the $t=\omega s$ substituting integral and Fourier polynomial $L^2(ds)$ in $[-1,1]$ is $O(\omega^j)$. The remaining terms after removing the j order still satisfy the boundary condition. The limited number of polynomial coefficients are controlled by their $L^2$ parameters, so that all the rules below j are zero. Apply orthogonal polynomials in descending order of degree, the extremal vector is precisely the discrete orthogonal polynomial of each degree. N is fixed.

At the time of taking $\omega=0$, the effect of T on the leading term of the polynomial j is given by $2m(m+1)-j(j+1)$, derived directly from the second difference expansion. Self-adjointness ensures that orthogonal polynomials are successive eigenfunctions. Thus, the larger eigenvalue C corresponds to the larger eigenvalue T. Back to half-filled, $-h/N$ is arranged in this order.

### Step two: the experience spectrum distribution

Extract the eigenvalues of $Y_N$ in equal weights. Fix k, expand $N^{-1}\operatorname{tr}(Y_N^k)$ as a closed loop of length k. The proportion of the starting point at a distance less than k from each end tends to zero. All steps from the starting point $i/N\to u$ converge to $2u(1-u)$. The odd steps are closed, even steps have $\binom{k}{k/2}$. Riemann and the polynomial approximation in the vicinity of the limit spectrum are explained.

$$
Y=4U(1-U)\cos Q,\quad U\sim{\rm Unif}(0,1),\quad Q\sim {\rm Unif}(0,\pi)
$$

The distribution of U and Q is independent. For $0<B<1$, first compute the product of U and then set $y=\cos Q$.

$$
\Pr(Y>B)=\frac1\pi\int_B^1\sqrt{\frac{y-B}{y(1-y^2)}}\,dy=:\kappa(B). \tag{A3}
$$

Let the eigenvalues of C be p and $\xi=N^{-1}\ln[p/(1-p)]$. Toeplitz determinant for $e^{-Nx}$ on half-circle and 1 on the rest

$$
F_N(x)=N^{-2}\ln\det[I-C+e^{-Nx}C],\quad
-F_N'(x)=\frac1N\sum_p\frac1{1+e^{N(x-\xi)}} .
$$

Move the circle half a week and get Charlier with Claeys theorem 2.1 $L=\pi/2$. It provides $F_N(x)\to-\int_0^x\Omega_t\,dt$. The following parameters are verified to prevent the introduction of double or complementary arcs.

According to the formulae 2.12 to 2.15, in the coordinate system of the penalty arc $\cos\theta>0$, the equilibrium measure is pushed to $y=\cos\theta$. Support is $[-1,0]\cup[B,1]$, where $B=\cos T_{\rm arc}$, density.

$$
p_B(y)=\frac1\pi\sqrt{\frac{|y-B|}{|y|(1-y^2)}} .
$$

The mass of the penalty arc is $\Omega_x=\kappa(B)$. Due to the symmetry of the two angles, the double logarithmic potential on the circle is transformed into $V_B(a)=\int\ln(2|a-y|)\,p_B(y)\,dy$. The potential difference on the two supports is $V_B(B)-V_B(0)=x$. To calculate the margin, take

$$
G(z)=\sqrt{\frac{z-B}{z(z^2-1)}}
$$

In the regions beyond the two supports, the solution satisfies $G(z)\sim 1/z$. The difference between the upper and lower boundary values is $-2\pi i p_B$. The singularity at the endpoint is at most the inverse square root of Cauchy, and the integral around the edge yields $G(z)=\int p_B(y)/(z-y)\,dy$. Take a positive value on $0<a<B$, therefore $x=\int_0^B G(a)\,da=f(B)$. This step can also be verified by checking the implicit equations from the original text.

Function $F_N$ is convex, and differentiable at $0<x<f(1)$. Clip with left and right wire derivative Available $-F_N'(x)\to\kappa(f^{-1}(x))$. A smooth step function at position $x\pm\delta$ with an upper and lower error bound of $e^{-N\delta}$, and let $\delta\downarrow0$ be defined. Therefore, the positive half-axis of $\xi$ is internally convergent to the tail distribution of $f(Y)$. From the interlacing symmetry and $\kappa(0)=1/2,\kappa(1)=0$, the full distribution of weak convergence is obtained.

### Step three. Exclude spectrometers and raise to operator

For any polynomial in the unit coefficient vector P, let $n=N-1$, and let $p=\int_{-\pi/2}^{\pi/2}|P(e^{it})|^2dt/(2\pi)$. Take

$$
Q(\cos t)=\big(|P(e^{it})|^2+|P(e^{-it})|^2\big)/2.
$$

This is a non-negative real polynomial of degree at most n, with circular mean 1. So $\int_0^1 Q(y)dy\le \pi p$. If n≥1, Markov polynomial derivative is given on $[0,1]$ in the variable mode $\|Q'\|_\infty\le2n^2\|Q\|_\infty$. Within at least a interval of length $1/(4n^2)$ on the side of the maximum point, Q achieves at least half of its maximum value, therefore $\sup_{[0,1]}Q\le8\pi n^2p$. Using the extremum of the interval of the polynomial Chebyshev, transform the affine $[0,1]$ into $[-1,1]$.

$$
1\le\sup_{[-1,1]}Q\le8\pi n^2p\,T_n(3)\le8\pi n^2p(3+2\sqrt2)^n .
$$

$T_n(3)$ denotes the polynomial value of Chebyshev, excluding the previous matrix. Complementary semicircle applies to the same boundary. This leads to $|\xi|\le f(1)+O(\ln N/N)$. The spectrum point of N=1 is zero.

Two empirical distribution weak $\xi$ and $f(Y_N)$ spectrums are absorbed to the same distribution, with distribution function continuously and with a strict increment between the support closed areas. No outliers exist that are distant from the support. Divide the extreme distribution into equal parts, with each quantile point converging, and the internal order statistics lying between adjacent quantile points. By the consistency of the inverse distribution function and the endpoint bounds, the maximum difference of the non-increasing point sequences tends to zero. The first step has ensured the sequential matching of eigenvalues, leading to the equation A2. This result only accounts for the scaling operator error of $o(1)$, and does not provide an absolute error for the unscaled h.

## A3: The deviation of the fixed microprobe and its sign

Command $x/N\to u\in(0,1)$, $z=u(1-u)$. Select a fixed, finite support phase sequence and shift it to the vicinity of x. Let $w_j=e^{i\phi_j}-1$ be non-equal. The second-order perturbation can be directly taken as the real sequence $w_j=v_j$, corresponding to $\phi_j=\theta v_j,\theta\to0$, and taking the second-order coefficient. Definitions

$$
L_r=\tfrac12\sum_{j\in\mathbb Z}|w_{j+r}-w_j|^2,\quad E=C_1L_1,\quad
s(k)=1-\cos k,\quad \nu(dk)=\frac{|\widehat w(k)|^2s(k)}{2\pi L_1}\,dk,\quad -\pi\le k\le\pi .
$$

Parseval equation provides that $\nu$ is a probability measure. Again.

$$
A_m=\binom{2m}{m}\binom{4m}{2m}/[16^m(2m+1)],\qquad
\Phi(t)=\sum_{m\ge0}A_m t^m,\qquad
\gamma=\int s\,d\nu=\frac{\sum_j|w_{j+1}-2w_j+w_{j-1}|^2}{2\sum_j|w_{j+1}-w_j|^2}.
$$

The $\Phi$ in this section is the real power series. It is independent of the Fourier polynomial used in the A2 proof.

### A2: The precise limit of the exact shape.

Under these assumptions,

$$
\mathcal U_w(z):=\lim_{N\to\infty}\frac{D_N}{2\pi E\,Nz}
=\int\nu(dk)\frac{1}{s(k)}\int_0^{s(k)}\Phi\!\left(4z^2 t(2-t)\right)dt. \tag{A4}
$$

$s=0$ is taken as a continuous value 1. At $0<z\le1/4$, the function is strictly greater than 1 and strictly increases with z. - And there's a little more.

$$
\frac{\gamma z^2}{3}\le\mathcal U_w(z)-1
\le16\left(\frac{4\ln(1+\sqrt2)}{\pi}-1\right)\gamma z^2. \tag{A5}
$$

**Prove it.** is set to $y=Bt$ and expanded $(1-B^2t^2)^{-1/2}$ in $f(B)$. Division of item by volume Beta function, get
$f(2\lambda)=\pi\sum_{m\ge0}A_m\lambda^{2m+1}$.
Positive series $\lambda=1/2$ converges and $\Phi(1/4)=4\ln(1+\sqrt2)/\pi$, therefore consistent absolute convergence on both sides of the interval. From equation A2, replace $-h/N$ with the matrix form of this series. When a limited support is fixed, the error in each line involved multiplied by C is absolute and can be Cauchy–Schwarz by operator error multiplied $\|C\|\le1$. Only limited rows or columns are included, and phase as a consequence bounded, truncation polynomial, the limit N and the order truncation become inexhaustible. Second-order perturbation is analogous. This control does not assume that an infinite number of grid points exist locally.

The one-step limit value for fixed number of $2m+1$, matrix $T/N^2$ in the selected position is z, and the number of paths at r is
$b_{mr}=\binom{2m+1}{m-(r-1)/2}$, only positive odd numbers $r\le2m+1$. Type A1 into

$$
\mathcal U_w(z)=\sum_{m\ge0} A_m z^{2m}
\sum_{r=1,3,\dots,2m+1} b_{mr}
\frac{\sin(\pi r/2)}r\,\frac{L_r}{L_1}.
$$

Take the real part at $a=\pi/2-k$ and symmetrize it at $(e^{ia}+e^{-ia})^{2m+1}$.

$$
\sum_{r>0} b_{mr}\sin(\pi r/2)\sin(rk)=4^m\sin^{2m+1}k .
$$

The integral from 0 to k, followed by the setting of $t=1-\cos k$, results in $4^m\int_0^{s(k)}[t(2-t)]^m dt$ on the right side. Substitute $L_r=\int|\widehat w(k)|^2(1-\cos rk)dk/(2\pi)$ into the equation to obtain A4. Each step is limited and converted to a non-negative component, and the limits can be reduced to single-single aorta.

$A_0=1,A_1=1/4$. A correction of $z^2\int(s-s^2/3)d\nu$ is not less than $\gamma z^2/3$ on $0\le s\le2$. Non-equivalent finite sequences result in $\gamma>0$ being non-negative, and strict monotonicity is thereby obtained. Top bound cut with a positive function on $[0,1/4]$
$\Phi(a)-1\le 4a(\Phi(1/4)-1)$, then using $t(2-t)\le2t$, gives the equation A5. Proof.

### Two direct implications that can be refuted.

1. For the two windows of the same preparation, scale the positions and windows in proportion, and let the two dimensionless positions be $z,z'$. then

$$
\lim\frac{R_K}{R_x}=\frac{\mathcal U_w(z')}{\mathcal U_w(z)}.
$$

ratio error equals $z'-z$ and necessary and sufficient condition equal to zero is $z'=z$. This allows both absolute deviations to be zero while the ratio is exactly correct. This is the limit of **Relative to geometric reference points**. To replace the entropy reference, it is necessary to have an asymptotic expression for the corresponding interval entropy. For half-filled chains, it is known that $S_N=(\ln N)/3+\mathrm{const}+o(1)$, see [Jin and Korepin](https://arxiv.org/abs/quant-ph/0304108). Under the above fixed probe and internal position, all relevant lengths diverge, hence the ratio of the two benchmarks approaches 1.
2. If the region is taken in the limit of infinite extent for each fixed probe, and the probe is changed, then A5 gives the values of $\mathcal U_w(z)\to1$, **if and only if**, and $\gamma\to0$ at a fixed internal position. For example, sampling from nontrivial to the pulse of the smooth function $w_j=W(j/a)$, with $\gamma=O(a^{-2})$, by Riemann and instantaneous by finite difference. This study employs sequential limits. The first simulation exhibits a simultaneous change in $a=N/8$, which is not included in this proof. The scaling error in equation A2 is insufficient to exchange the growth of support with the disappearance of E. There is no basis for the assertion that the simultaneous limit has been proven, as stated in the limited table.

### Double grid closed-form and error control

When adjacent cells have the same non-zero phase, $L_r/L_1=2$ holds for $r>1$, and $\gamma=1$. Compute the term r=1 by first subtracting one unit at 2, and use the value of the integral from the previous section at $k=\pi/2$.

$$
\mathcal U_{\rm pair}(z)=\sum_{m=0}^\infty
q_m\left[\frac{2}{(2m+1)^2}-\frac{p_m^2}{m+1}\right]\,(16z^2)^m
=1+\tfrac7{12}z^2+\cdots,
\quad p_m=\binom{2m}{m}/4^m,\quad q_m=p_{2m}.
$$

The ratio of adjacent terms is $p_m\le(3m+1)^{-1/2}$. Parentheses are open, this is the sequential positivity of equation A4, which can be directly substituted into the upper bound. Keep to $m=M\ge1$, using $q_m\le(6m)^{-1/2}$ and power series integral bounds, the neglected quantity is in $0$ and.

$$
\frac{(16z^2)^M}{3\sqrt6\,M^{3/2}}
$$

Between. At the center, use 100000 order; other positions are to be filled with 450 order. Use the arithmetic of the tail to derive [Number Table](results/anchors.csv). The maximum deviation of the central absolute response is approximately +5.57348%, and the ratio deviation of the main group expanded window tends to −2.97503%. In this model, the difference mentioned above will not be eliminated even if the observation area is arbitrarily expanded as long as the probe remains on two squares.

## A4: Opposition review and scope

- **Math.** results rely on published Toeplitz determinant theories, regular fixed support assumptions and free Fermi structures. Critical order, spectrum end, and limit exchange have been respectively argued. Finite counterexamples do not require reference to the determinant theorem. The results do not provide a unified conclusion regarding activity support, edge states at the points of interaction, finite temperature, or materials with interactions.
- **Physics.** The real Hamiltonian contains only nearest-neighbor terms. The remote effect is considered as the negative logarithm of the reference state, and cannot be directly used as a physical remote effect. Large window is not equal to preparation of low momentum. Using a current to correct the phase will eliminate the static ambiguity in this case.
- **Experience.**: The reported values are calculations for the infinite chain reduced state, without being marked as physical experiments. Actual experimental verification requires control of initial state purity, finite temperature, state preparation, measurement window, phase error, and spectral end deviation. Without these records, general entanglement experiments cannot be used to claim the verified form A4.
- **Philosophy.** imposes restrictions only on the set of variables available to the observer. There is no space for derivation, a unique objective result, or subjective time. Any additional ontological hypotheses are omitted, and the calculation remains valid.

A1 and A2 involve L4 to L8 within the given model, and the unified operator estimation and probe series are attempted as candidates for L9. The conditional proof of E2 is separated from the original priority. Existing literature includes long-range correction terms, low-energy continuous limit, and related temperature relations. The key focus of this paper is the fixed preparation of positive definiteness, symbol, and bidirectional error bound. Uncompleted coverage of all equivalent expressions, and lacking external peer review.

## Subsequent developments

Appendix J, dated the same day, updated the applicability of this article from A2 to A4. The proofs are distinguished by the following notation. The error bound for the entire spectrum after scaling is of the order of log [Direct spectral estimation](../j-common-clock/spectrum.md) divided by N. Further [Transition zone and tail control](../j-common-clock/smooth-perturbations.md) covers the limits of the main group, backup group, smooth pulse, and window expansion that have not been resolved in this paper. The fixed non-zero deviation remains unchanged.
